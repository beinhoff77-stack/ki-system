-- ÜBERHOLT durch stufe3_regel_einschalten_v3.sql (Einschalten) – diese Datei prüft die Liste fest auf 380 Zeilen und bricht nach der Etappe aufteilen (383 Zeilen) ab: nichts geändert.
-- STUFE3-REGEL EINSCHALTEN – Schalter stufe3_nicht_schwer_an 0 -> 1 (Probelauf – rollt am Ende ALLES zurück).
-- Erzeugt von tools/tests/stufe3_regel_einspielen.py. NUR NACH: STUFE3-REGEL eingespielt (Schalter 0) UND App mit schwer_zaehlt live (Urteil 1391).
-- Voraussetzung hart geprüft: Tabelle mit 380 Einträgen, schule.aufgabe_schwer_zaehlt(schule.aufgabe) md5 c8c707366e80947727af5009f51aea27, schule.stufe3_uebungen_markieren(jsonb) md5 078031833c786be696294455eaf76959,
--   karte_buchen und einheit_lesen_intern im STUFE3-REGEL-Stand (Zurückersetzen ergibt den gebundenen Stand).
-- Weiche: Wert 0 -> 1; Wert 1 -> nichts; sonst Abbruch. Ändert NUR die eine Zeile in schule.regel. Rücknahme: Wert wieder 0 (gleiche Zeile).
-- Kein DROP, kein DELETE. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s.
do $s3e$
declare
  fehler text[] := '{}'; d_kb text; d_el text; v_w jsonb; n int; n_neu int; v_kurz text; v_l bigint; v_a bigint; v_b bigint; v_j jsonb; v_nicht text := '';
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.aufgabe_nicht_schwer') is null or to_regprocedure('schule.aufgabe_schwer_zaehlt(schule.aufgabe)') is null or to_regprocedure('schule.stufe3_uebungen_markieren(jsonb)') is null then
    raise exception 'STUFE3-REGEL EINSCHALTEN ABBRUCH – nichts geändert: STUFE3-REGEL ist nicht eingespielt'; end if;
  d_kb := (select p.prosrc from pg_proc p where p.oid = to_regprocedure('schule.karte_buchen(bigint, bigint, boolean, smallint, timestamp with time zone)'));
  d_el := (select p.prosrc from pg_proc p where p.oid = to_regprocedure('schule.einheit_lesen_intern(bigint, bigint)'));
  if (select count(*) from schule.aufgabe_nicht_schwer) <> 380 then fehler := fehler || text 'Tabelle nicht mit 380 Einträgen'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.aufgabe_schwer_zaehlt(schule.aufgabe)')) <> 'c8c707366e80947727af5009f51aea27' then fehler := fehler || text 'schule.aufgabe_schwer_zaehlt(schule.aufgabe) nicht im geprüften Stand'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.stufe3_uebungen_markieren(jsonb)')) <> '078031833c786be696294455eaf76959' then fehler := fehler || text 'schule.stufe3_uebungen_markieren(jsonb) nicht im geprüften Stand'; end if;
  if ((length(d_kb) - length(replace(d_kb, 'if a.stufe = 3 and (a.typ is null or a.typ in (''rueckwaerts'', ''verknuepfen'', ''begruenden'', ''fehler'', ''transfer'', ''parameter'', ''pruefung'')) and schule.aufgabe_schwer_zaehlt(a) then k.schwer_ok := true; end if; -- STUFE3-REGEL', ''))) / 224) <> 1 or md5(replace(d_kb, 'if a.stufe = 3 and (a.typ is null or a.typ in (''rueckwaerts'', ''verknuepfen'', ''begruenden'', ''fehler'', ''transfer'', ''parameter'', ''pruefung'')) and schule.aufgabe_schwer_zaehlt(a) then k.schwer_ok := true; end if; -- STUFE3-REGEL', 'if a.stufe = 3 and (a.typ is null or a.typ in (''rueckwaerts'', ''verknuepfen'', ''begruenden'', ''fehler'', ''transfer'', ''parameter'', ''pruefung'')) then k.schwer_ok := true; end if;')) <> '28265ece5fe8745fd0d985a1a4312488' then
    fehler := fehler || format('karte_buchen nicht im STUFE3-REGEL-Stand (md5 %s)', md5(d_kb)); end if;
  if ((length(d_el) - length(replace(d_el, '''uebungen'', schule.stufe3_uebungen_markieren(v_ueb),', ''))) / 52) <> 1 or position('''uebungen'', v_ueb,' in d_el) > 0 or md5(replace(d_el, '''uebungen'', schule.stufe3_uebungen_markieren(v_ueb),', '''uebungen'', v_ueb,')) <> '842c0310caf98465077cae45738db520' then
    fehler := fehler || format('einheit_lesen_intern liefert schwer_zaehlt nicht (md5 %s)', md5(d_el)); end if;
  v_w := (select r.wert from schule.regel r where r.schluessel = 'stufe3_nicht_schwer_an');
  if v_w is null or v_w not in ('0'::jsonb, '1'::jsonb) then fehler := fehler || format('Regel stufe3_nicht_schwer_an fehlt oder unerwarteter Wert %s', v_w); end if;
  if cardinality(fehler) > 0 then raise exception 'STUFE3-REGEL EINSCHALTEN ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  if v_w = '1'::jsonb then v_kurz := 'schon eingeschaltet, nichts geändert';
  else
    update schule.regel set wert = '1'::jsonb where schluessel = 'stufe3_nicht_schwer_an' and wert = '0'::jsonb;
    get diagnostics n = row_count;
    if n <> 1 then raise exception 'STUFE3-REGEL EINSCHALTEN ABBRUCH – nichts geändert: Regel nicht genau einmal geändert'; end if;
    v_kurz := 'eingeschaltet';
  end if;
  -- Selbstprüfung: Regel wirkt
  if schule.wd_regel('stufe3_nicht_schwer_an', 0) <> 1 then raise exception 'STUFE3-REGEL EINSCHALTEN ABBRUCH – nichts geändert: Schalter nicht 1'; end if;
  select count(*) filter (where not schule.aufgabe_schwer_zaehlt(a)), count(*) filter (where schule.aufgabe_schwer_zaehlt(a))
    into n, n_neu from schule.aufgabe_nicht_schwer x join schule.aufgabe a on a.id = x.aufgabe_id where a.stufe = 3 and (a.typ is null or a.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung'));
  if n <> (select count(*) from schule.aufgabe_nicht_schwer x join schule.aufgabe a on a.id = x.aufgabe_id where a.stufe = 3 and (a.typ is null or a.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung')) and exists (select 1 from schule.aufgabe b where b.einheit_id = a.einheit_id and b.variante_gruppe = a.variante_gruppe and b.pool = 'uebung' and b.freigegeben
                        and schule.aufgabe_zaehlt(b) and b.stufe = 3 and (b.typ is null or b.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung'))
                        and not exists (select 1 from schule.aufgabe_nicht_schwer m where m.aufgabe_id = b.id))) then
    raise exception 'STUFE3-REGEL EINSCHALTEN ABBRUCH – nichts geändert: Wirkung passt nicht zur Schutzregel'; end if;
  v_kurz := format('%s; Schalter %s; %s gelistet, davon zählen %s nicht mehr als schwer, %s weiter (Schutzregel oder kein schwerer Typ)',
                   v_kurz, schule.wd_regel('stufe3_nicht_schwer_an', 0), (select count(*) from schule.aufgabe_nicht_schwer), n, n_neu);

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
  if v_a is null then v_nicht := 'Wirkung (kein Testkind oder keine passende Aufgabe)';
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
                 and k.lernziel = a.variante_gruppe) then raise exception 'S3_FALSCH|Schalter 1: gelistete Aufgabe % hat schwer_ok gesetzt', v_a; end if;
      perform schule.karte_buchen(v_l, v_b, true, 0::smallint, clock_timestamp());
      raise exception 'S3_OK|%', case when (select k.schwer_ok from schule.karte_stand k join schule.aufgabe a on a.id = v_a where k.lernender_id = v_l and k.einheit_id = a.einheit_id
                 and k.lernziel = a.variante_gruppe) then 'ja' else 'nein' end;
    exception when others then
      if sqlerrm like 'S3_FALSCH|%' then raise exception 'STUFE3-REGEL EINSCHALTEN PROBELAUF ABBRUCH: %', sqlerrm;
      elsif sqlerrm = 'S3_OK|ja' then null;
      elsif sqlerrm = 'S3_OK|nein' then v_nicht := 'Schalter 1: verbleibende schwere Aufgabe setzte schwer_ok nicht (Karte nicht offen?)';
      elsif sqlerrm like 'S3_NICHT|%' then v_nicht := substr(sqlerrm, 10, 100);
      else v_nicht := 'Wirkung: ' || left(sqlerrm, 100); end if;
    end;
  end if;
  raise exception '%', left(format('STUFE3-REGEL EINSCHALTEN PROBELAUF %s – %s – ALLES zurückgerollt (nichts eingespielt)',
    case when v_nicht = '' then 'bestanden' else 'NICHT vollständig (nicht geprüft: ' || v_nicht || ')' end, v_kurz), 590);
end $s3e$;
