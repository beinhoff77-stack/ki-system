-- ÜBERHOLT durch stufe3_regel_einschalten_v3.sql (Einschalten) – diese Datei prüft die Liste fest auf 380 Zeilen und bricht nach der Etappe aufteilen (383 Zeilen) ab: nichts geändert.
-- STUFE3-REGEL EINSCHALTEN – Schalter stufe3_nicht_schwer_an 0 -> 1 (Einspielen).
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
  raise notice 'STUFE3-REGEL EINSCHALTEN %', v_kurz;
end $s3e$;
