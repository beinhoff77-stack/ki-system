-- STUFE3-REGEL EINSCHALTEN v3 (Probe = dieselbe Datei mit v_probe := true): wie v2 (Schalter 0 -> 1), Liste = 380 Basiszeilen (md5) + 0 oder 3 H3T1-Zeilen. Erzeuger stufe3_einschalten_v3.py.
-- Eine do-Anweisung = eine Transaktion; lock_timeout 3 s; kein DROP, kein DELETE. Rücknahme: stufe3_regel_zuruecksetzen_v2.sql.
do $s3e$
declare
  v_probe boolean := false;
  fehler text[] := '{}'; v_fehlt text; d_kb text; d_el text; v_w jsonb; v_z text; n int; n_neu int; v_kurz text; v_l bigint; v_a bigint; v_b bigint; v_j jsonb;
  v_rev0 int; v_kat0 int; v_rest0 text; v_reg0 text; v_prot0 int;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_fehlt := (select string_agg(b.n, ', ') from (values ('aufgabe', to_regclass('schule.aufgabe')::oid), ('einheit', to_regclass('schule.einheit')::oid), ('karte_stand', to_regclass('schule.karte_stand')::oid), ('aufgabe_nicht_schwer', to_regclass('schule.aufgabe_nicht_schwer')::oid), ('regel', to_regclass('schule.regel')::oid), ('regel_katalog', to_regclass('schule.regel_katalog')::oid), ('regel_protokoll', to_regclass('schule.regel_protokoll')::oid), ('karte_buchen', to_regprocedure('schule.karte_buchen(bigint,bigint,boolean,smallint,timestamptz)')::oid), ('einheit_lesen_intern', to_regprocedure('schule.einheit_lesen_intern(bigint,bigint)')::oid), ('aufgabe_schwer_zaehlt', to_regprocedure('schule.aufgabe_schwer_zaehlt(schule.aufgabe)')::oid), ('stufe3_uebungen_markieren', to_regprocedure('schule.stufe3_uebungen_markieren(jsonb)')::oid), ('aufgabe_zaehlt', to_regprocedure('schule.aufgabe_zaehlt(schule.aufgabe)')::oid), ('wd_regel', to_regprocedure('schule.wd_regel(text, integer)')::oid), ('einst_lesen', to_regprocedure('schule.einst_lesen()')::oid), ('einst_regel_geaendert', to_regprocedure('schule.einst_regel_geaendert()')::oid)) b(n, o) where b.o is null);
  if v_fehlt is not null then raise exception 'STUFE3-REGEL EINSCHALTEN ABBRUCH – nichts geändert: fehlt: %', v_fehlt; end if;
  v_w := (select r.wert from schule.regel r where r.schluessel = 'stufe3_nicht_schwer_an');
  d_kb := (select p.prosrc from pg_proc p where p.oid = to_regprocedure('schule.karte_buchen(bigint, bigint, boolean, smallint, timestamp with time zone)'));
  d_el := (select p.prosrc from pg_proc p where p.oid = to_regprocedure('schule.einheit_lesen_intern(bigint, bigint)'));
  if (select count(*) || '|' || md5(string_agg(n.aufgabe_id || n.schluessel || coalesce(n.grund, '') || n.quelle, ';' order by n.aufgabe_id)) from schule.aufgabe_nicht_schwer n where n.schluessel not like 'H3T1:%') is distinct from '380|425f55cdada4a0a91c99d9e5f82ee955' then fehler := fehler || text 'Basis der Liste (380) nicht wie geprüft'; end if;
  if (select coalesce(string_agg(n.schluessel || '@' || a.einheit_id || '@' || a.reihenfolge, ';' order by a.reihenfolge), '') from schule.aufgabe_nicht_schwer n join schule.aufgabe a on a.id = n.aufgabe_id where n.schluessel like 'H3T1:%') is distinct from (case when exists (select 1 from schule.aufgabe a where a.einheit_id = 9 and a.variante_gruppe = 'aufteilen' and a.freigegeben) then 'H3T1:bruch.brueche#381@9@381;H3T1:bruch.brueche#382@9@382;H3T1:bruch.brueche#384@9@384' else '' end) then fehler := fehler || text 'H3T1-Zeilen nicht wie erwartet'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.aufgabe_schwer_zaehlt(schule.aufgabe)')) is distinct from 'c8c707366e80947727af5009f51aea27' then fehler := fehler || text 'schule.aufgabe_schwer_zaehlt(schule.aufgabe) nicht im geprüften Stand'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.stufe3_uebungen_markieren(jsonb)')) is distinct from '078031833c786be696294455eaf76959' then fehler := fehler || text 'schule.stufe3_uebungen_markieren(jsonb) nicht im geprüften Stand'; end if;
  if md5(d_kb) is distinct from '090da56fe3d62ca19dfee8716dd552ef' or ((length(d_kb) - length(replace(d_kb, 'if a.stufe = 3 and (a.typ is null or a.typ in (''rueckwaerts'', ''verknuepfen'', ''begruenden'', ''fehler'', ''transfer'', ''parameter'', ''pruefung'')) and schule.aufgabe_schwer_zaehlt(a) then k.schwer_ok := true; end if; -- STUFE3-REGEL', ''))) / 224) is distinct from 1 then fehler := fehler || format('karte_buchen nicht im Stand EINST-WDH2 (md5 %s)', md5(d_kb)); end if;
  if md5(d_el) is distinct from 'dbd307ddf4c1b6701103edffc6307f01' or ((length(d_el) - length(replace(d_el, '''uebungen'', schule.stufe3_uebungen_markieren(v_ueb),', ''))) / 52) is distinct from 1 or coalesce(position('''uebungen'', v_ueb,' in d_el), 1) > 0 then fehler := fehler || format('einheit_lesen_intern nicht im geprüften Stand (md5 %s)', md5(d_el)); end if;
  if v_w is null or v_w not in ('0'::jsonb, '1'::jsonb) then fehler := fehler || format('Regel stufe3_nicht_schwer_an fehlt oder unerwarteter Wert %s', v_w); end if;
  if cardinality(fehler) > 0 then raise exception 'STUFE3-REGEL EINSCHALTEN ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  if exists (select 1 from (values ('schule.einst_lesen()', '5f28b5757c2c35c5814626710917db4a'), ('schule.einst_regel_geaendert()', '6a5f10cd9d5cdd43f068fea30ad622b9')) b(f, m) where (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(b.f)) is distinct from b.m)
     or (select count(*) from pg_trigger t where t.tgrelid = 'schule.regel'::regclass and t.tgname = 'regel_einst_revision' and t.tgenabled = 'O' and not t.tgisinternal and t.tgfoid = to_regprocedure('schule.einst_regel_geaendert()')
         and pg_get_triggerdef(t.oid) = 'CREATE TRIGGER regel_einst_revision AFTER INSERT OR DELETE OR UPDATE ON schule.regel FOR EACH ROW EXECUTE FUNCTION schule.einst_regel_geaendert()') is distinct from 1
     or exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel_katalog'::regclass and not t.tgisinternal) then
    raise exception 'STUFE3-REGEL EINSCHALTEN ABBRUCH – nichts geändert: Einstellungs-Funktionen oder Auslöser regel_einst_revision nicht im geprüften Stand'; end if;
  perform pg_advisory_xact_lock(hashtext('schule.regel_einstellungen'));
  perform 1 from schule.regel_katalog c where c.schluessel = 'stufe3_nicht_schwer_an' for update;
  if (select count(*) from schule.regel_katalog c where c.schluessel = 'stufe3_nicht_schwer_an' and not c.schreibbar and c.einstellbar = 'nein-gesperrt') is distinct from 1 then
    raise exception 'STUFE3-REGEL EINSCHALTEN ABBRUCH – nichts geändert: Katalogzeile stufe3_nicht_schwer_an fehlt oder ist nicht gesperrt'; end if;
  v_z := case (select md5((to_jsonb(c) - 'revision' - 'geaendert_am')::text) from schule.regel_katalog c where c.schluessel = 'stufe3_nicht_schwer_an') when 'e1189b113014a20ebc24270c9060e825' then 'alt' when '4cb3621e86dc5d58627d5582d269d8ff' then 'neu' else 'abweichend' end;
  if v_z is distinct from 'alt' and v_z is distinct from 'neu' then raise exception 'STUFE3-REGEL EINSCHALTEN ABBRUCH – nichts geändert: Katalogzeile stufe3_nicht_schwer_an weder wie live (12.12.2026) noch wie vom Paket'; end if;
  v_rev0 := (select c.revision from schule.regel_katalog c where c.schluessel = 'stufe3_nicht_schwer_an'); v_kat0 := (select count(*) from schule.regel_katalog); v_rest0 := (select md5(coalesce(string_agg(to_jsonb(c)::text, '|' order by c.schluessel collate "C"), '')) from schule.regel_katalog c where c.schluessel is distinct from 'stufe3_nicht_schwer_an'); v_reg0 := (select md5(coalesce(string_agg(r.schluessel || '=' || r.wert::text || '=' || coalesce(r.hinweis, ''), '|' order by r.schluessel collate "C"), '')) from schule.regel r where r.schluessel is distinct from 'stufe3_nicht_schwer_an'); v_prot0 := (select count(*) from schule.regel_protokoll p where p.schluessel = 'stufe3_nicht_schwer_an');
  if v_w is not distinct from '1'::jsonb and v_z is not distinct from 'neu' then v_kurz := 'schon eingeschaltet, nichts geändert';
  elsif v_w is not distinct from '1'::jsonb or v_z is not distinct from 'neu' then raise exception 'STUFE3-REGEL EINSCHALTEN ABBRUCH – nichts geändert: Schalter und Katalogtext passen nicht zusammen (Schalter %, Text %)', v_w, v_z;
  else
    update schule.regel set wert = '1'::jsonb where schluessel = 'stufe3_nicht_schwer_an' and wert = '0'::jsonb;
    get diagnostics n = row_count;
    if n is distinct from 1 then raise exception 'STUFE3-REGEL EINSCHALTEN ABBRUCH – nichts geändert: Regel nicht genau einmal geändert'; end if;
    update schule.regel_katalog c set info = c.info || jsonb_build_object('heutiger_wert', 1, 'begruendung', 'Eingeschaltet (Wert 1) über das eigene Einschalt-Paket, nicht über die Seite (laut Gegenprüfung 1403); gesperrt, kein Zurücksetzen über die Seite. Zurück auf 0 nur über das eigene Rücknahme-Paket.') where c.schluessel = 'stufe3_nicht_schwer_an' and c.info->>'begruendung' = 'Inzwischen live mit Wert 0. Einschalten läuft über ein eigenes Paket, nicht über die Seite (laut Gegenprüfung 1403); gesperrt, kein Zurücksetzen.';
    get diagnostics n = row_count;
    if n is distinct from 1 then raise exception 'STUFE3-REGEL EINSCHALTEN ABBRUCH – nichts geändert: Katalogzeile nicht genau einmal geändert'; end if;
    if (select c.revision from schule.regel_katalog c where c.schluessel = 'stufe3_nicht_schwer_an') is distinct from v_rev0 + 1 or (select count(*) from schule.regel_protokoll p where p.schluessel = 'stufe3_nicht_schwer_an') is distinct from v_prot0 + 1 or (select count(*) from schule.regel_katalog) is distinct from v_kat0 or (select md5(coalesce(string_agg(to_jsonb(c)::text, '|' order by c.schluessel collate "C"), '')) from schule.regel_katalog c where c.schluessel is distinct from 'stufe3_nicht_schwer_an') is distinct from v_rest0 or (select md5(coalesce(string_agg(r.schluessel || '=' || r.wert::text || '=' || coalesce(r.hinweis, ''), '|' order by r.schluessel collate "C"), '')) from schule.regel r where r.schluessel is distinct from 'stufe3_nicht_schwer_an') is distinct from v_reg0 or (select md5((to_jsonb(c) - 'revision' - 'geaendert_am')::text) from schule.regel_katalog c where c.schluessel = 'stufe3_nicht_schwer_an') is distinct from '4cb3621e86dc5d58627d5582d269d8ff'
       or not exists (select 1 from schule.regel_protokoll p where p.schluessel = 'stufe3_nicht_schwer_an' and p.alt = '{"w": 0}'::jsonb and p.neu = '{"w": 1}'::jsonb and p.revision_nachher = v_rev0 + 1 and p.im_katalog) then
      raise exception 'STUFE3-REGEL EINSCHALTEN ABBRUCH – nichts geändert: Selbstprüfung (Revision +1, Protokoll, Katalog-Rest, Regel-Rest, neue Zeile) nicht bestanden'; end if;
    v_kurz := 'eingeschaltet';
  end if;
  -- Selbstprüfung: Regel wirkt, Seiten-Lesefunktion zeigt den neuen Text
  if schule.wd_regel('stufe3_nicht_schwer_an', 0) is distinct from 1 then raise exception 'STUFE3-REGEL EINSCHALTEN ABBRUCH – nichts geändert: Schalter nicht 1'; end if;
  if (select count(*) from jsonb_array_elements(schule.einst_lesen()->'regeln') e where e->>'schluessel' = 'stufe3_nicht_schwer_an' and e->'wert' = '1'::jsonb and e->'heutiger_wert' = '1'::jsonb and e->>'begruendung' = 'Eingeschaltet (Wert 1) über das eigene Einschalt-Paket, nicht über die Seite (laut Gegenprüfung 1403); gesperrt, kein Zurücksetzen über die Seite. Zurück auf 0 nur über das eigene Rücknahme-Paket.') is distinct from 1 then
    raise exception 'STUFE3-REGEL EINSCHALTEN ABBRUCH – nichts geändert: die Seiten-Lesefunktion zeigt Wert und Text nicht wie erwartet'; end if;
  select count(*) filter (where not schule.aufgabe_schwer_zaehlt(a)), count(*) filter (where schule.aufgabe_schwer_zaehlt(a))
    into n, n_neu from schule.aufgabe_nicht_schwer x join schule.aufgabe a on a.id = x.aufgabe_id where a.stufe = 3 and (a.typ is null or a.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung'));
  if n is distinct from (select count(*) from schule.aufgabe_nicht_schwer x join schule.aufgabe a on a.id = x.aufgabe_id where a.stufe = 3 and (a.typ is null or a.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung')) and exists (select 1 from schule.aufgabe b where b.einheit_id = a.einheit_id and b.variante_gruppe = a.variante_gruppe and b.pool = 'uebung' and b.freigegeben
                        and schule.aufgabe_zaehlt(b) and b.stufe = 3 and (b.typ is null or b.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung'))
                        and not exists (select 1 from schule.aufgabe_nicht_schwer m where m.aufgabe_id = b.id))) then
    raise exception 'STUFE3-REGEL EINSCHALTEN ABBRUCH – nichts geändert: Wirkung passt nicht zur Schutzregel'; end if;
  v_kurz := format('%s; Schalter %s; %s gelistet, davon zählen %s nicht mehr als schwer, %s weiter (Schutzregel oder kein schwerer Typ)',
                   v_kurz, schule.wd_regel('stufe3_nicht_schwer_an', 0), (select count(*) from schule.aufgabe_nicht_schwer), n, n_neu);
  if v_probe then

  -- nur Probelauf: Testkind, gelistete Aufgabe v_a einer freigegebenen Etappe mit verbleibender echter schwerer Aufgabe v_b (Untertransaktion, Schalter hin und her)
  select l.id into v_l from schule.lernender l where l.ist_test and l.aktiv order by l.id limit 1;
  select x.aufgabe_id, (select b.id from schule.aufgabe b where b.einheit_id = a.einheit_id and b.variante_gruppe = a.variante_gruppe and b.pool = 'uebung'
                          and b.freigegeben and schule.aufgabe_zaehlt(b) and b.stufe = 3 and (b.typ is null or b.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung'))
                          and not exists (select 1 from schule.aufgabe_nicht_schwer m where m.aufgabe_id = b.id) order by b.id limit 1)
    into v_a, v_b
    from schule.aufgabe_nicht_schwer x join schule.aufgabe a on a.id = x.aufgabe_id join schule.einheit e on e.id = a.einheit_id
   where v_l is not null and a.pool = 'uebung' and a.freigegeben and schule.aufgabe_zaehlt(a) and a.stufe = 3 and (a.typ is null or a.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung')) and exists (select 1 from schule.aufgabe b where b.einheit_id = a.einheit_id and b.variante_gruppe = a.variante_gruppe and b.pool = 'uebung' and b.freigegeben
                        and schule.aufgabe_zaehlt(b) and b.stufe = 3 and (b.typ is null or b.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung'))
                        and not exists (select 1 from schule.aufgabe_nicht_schwer m where m.aufgabe_id = b.id))
     and e.status in ('geprueft', 'freigegeben')
   order by x.aufgabe_id limit 1;
  if v_a is null or v_b is null then raise exception 'STUFE3-REGEL EINSCHALTEN PROBELAUF ABBRUCH – nichts geändert: Wirkungsprobe nicht möglich (%)', 'kein Testkind oder keine passende Aufgabe';
  else
    begin
      insert into schule.karte_stand (lernender_id, einheit_id, lernziel) select v_l, a.einheit_id, a.variante_gruppe from schule.aufgabe a where a.id = v_a
        on conflict (lernender_id, einheit_id, lernziel) do nothing;
      -- Schalter 0: Feld da, gelistete Aufgabe zählt noch (true), karte_buchen wie bisher
      update schule.regel set wert = '0'::jsonb where schluessel = 'stufe3_nicht_schwer_an';
      v_j := schule.einheit_lesen_intern(v_l, (select a.einheit_id from schule.aufgabe a where a.id = v_a));
      if jsonb_typeof(v_j->'uebungen') is distinct from 'array' then raise exception 'S3_NICHT|einheit_lesen_intern ohne uebungen (%)', left(v_j::text, 60); end if;
      if exists (select 1 from jsonb_array_elements(v_j->'uebungen') u where jsonb_typeof(u->'schwer_zaehlt') is distinct from 'boolean') then
        raise exception 'S3_FALSCH|uebungen ohne Feld schwer_zaehlt'; end if;
      if (select u->'schwer_zaehlt' from jsonb_array_elements(v_j->'uebungen') u where u->>'id' = v_a::text limit 1) is distinct from 'true'::jsonb then raise exception 'S3_FALSCH|Schalter 0: schwer_zaehlt der gelisteten Aufgabe nicht true'; end if;
      update schule.karte_stand k set sitzt = false, schwer_ok = false, gezaehlt = '{}'::jsonb from schule.aufgabe a
       where a.id = v_a and k.lernender_id = v_l and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe;
      perform schule.karte_buchen(v_l, v_a, true, 0::smallint, clock_timestamp());
      if not coalesce((select k.schwer_ok from schule.karte_stand k join schule.aufgabe a on a.id = v_a where k.lernender_id = v_l and k.einheit_id = a.einheit_id
                 and k.lernziel = a.variante_gruppe), false) then raise exception 'S3_NICHT|Schalter 0: karte_buchen setzte schwer_ok nicht (Karte im Probe-Fall nicht offen?)'; end if;
      -- Schalter 1: gelistete false, verbleibende true; karte_buchen folgt dem Feld
      update schule.regel set wert = '1'::jsonb where schluessel = 'stufe3_nicht_schwer_an';
      v_j := schule.einheit_lesen_intern(v_l, (select a.einheit_id from schule.aufgabe a where a.id = v_a));
      if jsonb_typeof(v_j->'uebungen') is distinct from 'array' then raise exception 'S3_NICHT|einheit_lesen_intern ohne uebungen (%)', left(v_j::text, 60); end if;
      if exists (select 1 from jsonb_array_elements(v_j->'uebungen') u where jsonb_typeof(u->'schwer_zaehlt') is distinct from 'boolean') then
        raise exception 'S3_FALSCH|uebungen ohne Feld schwer_zaehlt'; end if;
      if (select u->'schwer_zaehlt' from jsonb_array_elements(v_j->'uebungen') u where u->>'id' = v_a::text limit 1) is distinct from 'false'::jsonb or (select u->'schwer_zaehlt' from jsonb_array_elements(v_j->'uebungen') u where u->>'id' = v_b::text limit 1) is distinct from 'true'::jsonb then
        raise exception 'S3_FALSCH|Schalter 1: schwer_zaehlt gelistet %, verbleibend %', (select u->'schwer_zaehlt' from jsonb_array_elements(v_j->'uebungen') u where u->>'id' = v_a::text limit 1), (select u->'schwer_zaehlt' from jsonb_array_elements(v_j->'uebungen') u where u->>'id' = v_b::text limit 1); end if;
      update schule.karte_stand k set sitzt = false, schwer_ok = false, gezaehlt = '{}'::jsonb from schule.aufgabe a
       where a.id = v_a and k.lernender_id = v_l and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe;
      perform schule.karte_buchen(v_l, v_a, true, 0::smallint, clock_timestamp());
      if (select k.schwer_ok from schule.karte_stand k join schule.aufgabe a on a.id = v_a where k.lernender_id = v_l and k.einheit_id = a.einheit_id
                 and k.lernziel = a.variante_gruppe) is distinct from false then raise exception 'S3_FALSCH|Schalter 1: gelistete Aufgabe % hat schwer_ok gesetzt', v_a; end if;
      perform schule.karte_buchen(v_l, v_b, true, 0::smallint, clock_timestamp());
      raise exception 'S3_OK|%', case when (select k.schwer_ok from schule.karte_stand k join schule.aufgabe a on a.id = v_a where k.lernender_id = v_l and k.einheit_id = a.einheit_id
                 and k.lernziel = a.variante_gruppe) then 'ja' else 'nein' end;
    exception when others then
      if sqlerrm like 'S3_FALSCH|%' then raise exception 'STUFE3-REGEL EINSCHALTEN PROBELAUF ABBRUCH – nichts geändert: %', sqlerrm;
      elsif sqlerrm = 'S3_OK|ja' then null;
      elsif sqlerrm = 'S3_OK|nein' then raise exception 'STUFE3-REGEL EINSCHALTEN PROBELAUF ABBRUCH – nichts geändert: Wirkungsprobe nicht möglich (%)', 'verbleibende schwere Aufgabe setzte schwer_ok nicht';
      elsif sqlerrm like 'S3_NICHT|%' then raise exception 'STUFE3-REGEL EINSCHALTEN PROBELAUF ABBRUCH – nichts geändert: Wirkungsprobe nicht möglich (%)', substr(sqlerrm, 10, 100);
      else raise exception 'STUFE3-REGEL EINSCHALTEN PROBELAUF ABBRUCH – nichts geändert: Wirkungsprobe nicht möglich (%)', left(sqlerrm, 100); end if;
    end;
  end if;
  raise exception 'STUFE3-REGEL EINSCHALTEN PROBELAUF bestanden – % – ALLES zurückgerollt (nichts eingespielt)', left(v_kurz, 400);
  end if;
  raise notice 'STUFE3-REGEL EINSCHALTEN %', v_kurz;
end $s3e$;
