CREATE OR REPLACE FUNCTION schule.cockpit_nachpruefung_np0(p_l bigint, p_e bigint, p_lz text, p_seit timestamp with time zone, p_stufe smallint, p_ohne bigint[])
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
-- Nachprüfung einer besprochenen Etappe (rechnet aus den Antworten, schreibt nichts). Gezählt werden nach „Besprochen“, in der Reihenfolge, in der
-- Antworten endgültig werden, Erstantworten (1. Anlauf bzw. Testantwort, nie der 2. Anlauf) auf ANDERE Aufgaben derselben Etappe aus der Menge
-- schule.cockpit_np_aufgabe (p_ohne = Fehler-Aufgaben der Besprechung und Neue Aufgabe) – jede Stufe, gleich über welchen Weg. p_stufe nur mitgegeben.
-- Gegenprüfung 1372:
--   - Wertung = Erstwert beim Eintragen (schule.cockpit_np_erstwert), nicht der heutige Stand der Zeile;
--   - Testantworten erst, wenn die Testsitzung abgeschlossen ist; Zeitpunkt und Lerntag = Abschluss der Sitzung (laufende Tests zählen nicht);
--   - Antwort mit Tipp wird ausgelassen (zählt weder richtig noch falsch);
--   - Gegenprüfung 1374: Zeit = Ereigniszeit des Erstwerts (nach dem Eintragen genommen, nicht Transaktionsbeginn); leere Server-Zeilen unbeantworteter
--     Testaufgaben (srv:leer, ohne antwort) werden ausgelassen – weder gezählt noch falsch noch „heute“.
-- Je Lerntag höchstens eine, jede Aufgabe einmal. Ergebnis, sobald es feststeht: cockpit_nachpruefung_richtig richtige -> bestanden; so viele falsche,
-- dass das nicht mehr erreichbar ist -> nicht_bestanden; sonst offen (überfällig nach cockpit_nachpruefung_lerntage). zu_wenige_aufgaben: „bestanden“ mit
-- den übrigen Aufgaben nicht mehr erreichbar – bleibt offen, nie stillschweigend bestanden.
declare v_soll int := schule.wd_regel('cockpit_nachpruefung_anzahl', 3); v_frist int := schule.wd_regel('cockpit_nachpruefung_lerntage', 10);
  v_noetig int; v_falsch_max int; r record; v_tage date[] := '{}'; v_aufg bigint[] := '{}'; v_ant jsonb := '[]'::jsonb; v_ok int := 0; v_n int := 0;
  v_verf int; v_lt int; v_status text := 'offen'; v_ende timestamptz; v_heute date := schule.heute_tag(p_l); v_heute_n int := 0; v_tipp int := 0;
begin
  v_noetig := least(greatest(schule.wd_regel('cockpit_nachpruefung_richtig', 2), 1), v_soll);
  v_falsch_max := v_soll - v_noetig + 1;   -- so viele falsche: „bestanden“ nicht mehr erreichbar
  select count(*)::int into v_verf from schule.aufgabe x
   where x.einheit_id = p_e and x.variante_gruppe = p_lz and schule.cockpit_np_aufgabe(x, p_ohne);
  for r in select v.id, v.aufgabe_id, w.zeit, schule.lern_datum(p_l, w.zeit) tag, w.richtig, w.hilfe, v.testsitzung_id is not null test
             from schule.versuch v join schule.aufgabe x on x.id = v.aufgabe_id
             join schule.cockpit_np_erstwert ew on ew.versuch_id = v.id      -- 1378: nur Antworten mit Erstwert (Zeilen von vor dem Einspielen zählen nie)
             left join schule.testsitzung t on t.id = v.testsitzung_id
             cross join lateral (select case when v.testsitzung_id is null then ew.am else t.abgeschlossen_am end zeit,
                                        ew.richtig, coalesce(ew.hilfe, 0) hilfe, coalesce(ew.anlauf, 1) anlauf, ew.am, ew.leer) w
            where v.lernender_id = p_l and x.einheit_id = p_e and x.variante_gruppe = p_lz and w.am > p_seit and w.anlauf <> 2 and not w.leer
              and schule.cockpit_np_aufgabe(x, p_ohne)
              and (v.testsitzung_id is null or (t.status = 'abgeschlossen' and t.abgeschlossen_am is not null))
            order by w.zeit, v.id loop
    exit when v_status <> 'offen';
    if r.hilfe > 0 then v_tipp := v_tipp + 1; continue; end if;   -- mit Tipp: ausgelassen
    continue when r.tag = any(v_tage) or r.aufgabe_id = any(v_aufg);
    v_tage := v_tage || r.tag; v_aufg := v_aufg || r.aufgabe_id; v_n := v_n + 1;
    if r.richtig then v_ok := v_ok + 1; end if;
    if r.tag = v_heute then v_heute_n := v_heute_n + 1; end if;
    v_ant := v_ant || jsonb_build_object('versuch_id', r.id, 'aufgabe_id', r.aufgabe_id, 'tag', r.tag, 'richtig', r.richtig, 'test', r.test);
    if v_ok >= v_noetig then v_status := 'bestanden'; v_ende := r.zeit;
    elsif v_n - v_ok >= v_falsch_max then v_status := 'nicht_bestanden'; v_ende := r.zeit; end if;
  end loop;
  select count(*)::int into v_lt from schule.lerntag d where d.lernender_id = p_l and d.fach = 'Mathematik'
     and d.datum >= schule.lern_datum(p_l, p_seit) and d.datum <= v_heute;
  return jsonb_build_object('soll', v_soll, 'richtig_noetig', v_noetig, 'falsch_grenze', v_falsch_max, 'gezaehlt', v_n, 'richtig', v_ok, 'falsch', v_n - v_ok,
           'status', v_status, 'entschieden_am', v_ende, 'fehlerstufe', p_stufe, 'frist_lerntage', v_frist, 'lerntage_seit', v_lt,
           'ueberfaellig', v_status = 'offen' and v_lt > v_frist, 'heute', v_heute_n, 'antworten', v_ant, 'mit_tipp_ausgelassen', v_tipp,
           'aufgaben_verfuegbar', v_verf, 'zu_wenige_aufgaben', v_status = 'offen' and greatest(v_verf - v_n, 0) < v_noetig - v_ok);
end $function$
