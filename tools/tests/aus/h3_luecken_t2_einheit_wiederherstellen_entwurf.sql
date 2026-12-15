-- H3-T2: ENTWURF (nicht eingespielt, nicht freigegeben): Zeile schule.einheit (19 oder 67) aus der gesicherten JSON-Zeile zurückschreiben.
-- Gedacht als Notausgang, falls die Rücknahme des ETAPPE-Pakets gesperrt ist; ERSETZT NICHT das Rücknahme-Paket: zurückgeschrieben wird NUR die Zeile schule.einheit
-- (Inhalt mit der neuen Etappe, Kann-Satz, Stadt, Aufgaben, Regeln und Kinderdaten bleiben, wie sie sind).
-- Vor dem Gebrauch zwei Platzhalter ersetzen (reiner Textersatz, sonst nichts ändern):
--   __JSON__  = Wert der Spalte zeile_json aus h3_luecken_t2_sicherung_abfragen.sql (S1), unverändert
--   __MD5__   = Wert der Spalte md5_json derselben Zeile
-- Ablauf in EINER Transaktion; jede Prüfung bricht mit Ausnahme ab und lässt alles unverändert:
--   Platzhalter ersetzt? JSON passt zum md5? Einheit 19 oder 67? keine laufende Testsitzung der Einheit? Zeile vorhanden?
--   Status wie das ETAPPE-Paket kurz freigegeben -> geprueft (Schutz gegen Änderung freigegebener Einheiten), alle Spalten außer id und status aus dem JSON,
--   Status zuletzt aus dem JSON; danach muss md5(to_jsonb(Zeile)::text) genau __MD5__ sein, sonst Ausnahme (Transaktion wird zurückgerollt).
begin;
set local statement_timeout = '60s';
set local lock_timeout = '3s';
do $w$
declare v_json jsonb := $json$__JSON__$json$::jsonb; v_md5 text := '__MD5__'; v_id bigint; v_cols text; v_neu text;
begin
  if v_md5 !~ '^[0-9a-f]{32}$' then raise exception 'H3-T2-WIEDERHERSTELLEN ABBRUCH: Platzhalter __MD5__ nicht ersetzt'; end if;
  if md5(v_json::text) <> v_md5 then raise exception 'H3-T2-WIEDERHERSTELLEN ABBRUCH: JSON passt nicht zum md5 (Text verändert?)'; end if;
  v_id := (v_json->>'id')::bigint;
  if v_id is null or v_id not in (19, 67) then raise exception 'H3-T2-WIEDERHERSTELLEN ABBRUCH: nur Einheit 19 oder 67'; end if;
  if exists (select 1 from schule.testsitzung t where t.einheit_id = v_id and t.status = 'laeuft') then
    raise exception 'H3-T2-WIEDERHERSTELLEN ABBRUCH: laufende Testsitzung in Einheit % (nur in einer Lernpause)', v_id;
  end if;
  perform 1 from schule.einheit e where e.id = v_id for update;
  if not found then raise exception 'H3-T2-WIEDERHERSTELLEN ABBRUCH: Zeile fehlt'; end if;
  select string_agg(quote_ident(a.attname), ', ' order by a.attnum) into v_cols from pg_attribute a
   where a.attrelid = 'schule.einheit'::regclass and a.attnum > 0 and not a.attisdropped and a.attgenerated = '' and a.attidentity <> 'a' and a.attname not in ('id', 'status');
  if (select count(*) from jsonb_object_keys(v_json)) <> (select count(*) from pg_attribute a where a.attrelid = 'schule.einheit'::regclass and a.attnum > 0 and not a.attisdropped) then
    raise exception 'H3-T2-WIEDERHERSTELLEN ABBRUCH: JSON hat nicht alle Spalten der Tabelle';
  end if;
  update schule.einheit set status = 'geprueft' where id = v_id and status = 'freigegeben';
  execute format('update schule.einheit e set (%1$s) = (select %1$s from jsonb_populate_record(null::schule.einheit, $1) r) where e.id = $2', v_cols) using v_json, v_id;
  update schule.einheit set status = v_json->>'status' where id = v_id;
  select md5(to_jsonb(e)::text) into v_neu from schule.einheit e where e.id = v_id;
  if v_neu is distinct from v_md5 then raise exception 'H3-T2-WIEDERHERSTELLEN ABBRUCH: Zeile nicht md5-gleich (%), zurückgerollt', v_neu; end if;
  raise notice 'H3-T2-WIEDERHERSTELLEN: Einheit % zurückgeschrieben, md5 gleich %', v_id, v_md5;
end $w$;
commit;
