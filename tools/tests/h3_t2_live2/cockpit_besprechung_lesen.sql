CREATE OR REPLACE FUNCTION schule.cockpit_besprechung_lesen(p_l bigint, p_b bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
declare v_b schule.cockpit_besprechung;
begin
  if p_b is null then select * into v_b from schule.cockpit_besprechung b where b.lernender_id = p_l and b.abgelegt_am is null;
  else select * into v_b from schule.cockpit_besprechung b where b.id = p_b and b.lernender_id = p_l;
       if v_b.id is null then raise exception 'Besprechung nicht gefunden' using errcode = 'P0001'; end if; end if;
  return jsonb_build_object('ok', true, 'stand', 2, 'lernender_id', p_l,
    'besprechung', case when v_b.id is not null then jsonb_strip_nulls(jsonb_build_object('id', v_b.id, 'angelegt_am', v_b.angelegt_am, 'von', v_b.von,
      'abgelegt_am', v_b.abgelegt_am, 'offen', v_b.abgelegt_am is null,
      'zuletzt_angelegt', v_b.id = (select max(b.id) from schule.cockpit_besprechung b where b.lernender_id = p_l and b.aufgeloest_am is null),
      'leer_aufgeloest', case when v_b.aufgeloest_am is not null then true end,   -- COCKPIT-S4
      'etappen', (select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object(
          'einheit_id', x.einheit_id, 'lernziel', x.lernziel, 'hinzugefuegt_am', x.hinzugefuegt_am, 'stufe', x.stufe,
          'flug', (select coalesce(t.unterthema, t.schluessel) from schule.einheit e join schule.thema t on t.id = e.thema_id where e.id = x.einheit_id),
          'titel', (select q->>'titel' from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) q where e.id = x.einheit_id and q->>'lernziel' = x.lernziel limit 1),
          'kann', (select y.kann from schule.einheit e join schule.etappe_text y on y.thema_id = e.thema_id and y.lernziel = x.lernziel where e.id = x.einheit_id),
          'erklaerung', jsonb_build_object('einheit_id', x.einheit_id, 'lernziel', x.lernziel),
          'besprochen_am', x.besprochen_am, 'besprochen_von', x.besprochen_von,
          'zuruecknehmbar', x.besprochen_am is not null and v_b.id = (select max(b.id) from schule.cockpit_besprechung b where b.lernender_id = p_l and b.aufgeloest_am is null)
                            and not schule.cockpit_np_seither(p_l, x.einheit_id, x.lernziel, x.besprochen_am),
          'nachpruefung', case when x.besprochen_am is not null then schule.cockpit_nachpruefung(p_l, x.einheit_id, x.lernziel, x.besprochen_am, x.stufe, array_remove(x.fehler_aufgaben || x.neue_aufgabe_id, null)) end,
          -- Fehler-Aufgaben: dieselbe Aufgabe OHNE Antwort des Kindes, mit Lösung und Lösungsweg (zum Aufklappen) und Regel-Kennung
          'fehler_aufgaben', (select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object('id', a.id, 'antworttyp', a.antworttyp, 'frage', a.frage, 'antworten', a.antworten,
                                  'stufe', f.stufe, 'falsch', f.falsch, 'selbst_berichtigt', f.selbst_berichtigt, 'zuletzt', f.zuletzt,
                                  'loesung', schule.loesung_sicht(a), 'loesungsweg', a.loesungsweg,
                                  'regel', (select r.regel from schule.aufgabe_regel r where r.aufgabe_id = a.id)))
                                  order by f.zuletzt desc, a.id), '[]'::jsonb)
                                from schule.cockpit_fehler_aufgaben(p_l, x.einheit_id, x.lernziel,
                                       (select max(y.besprochen_am) from schule.cockpit_besprechung_etappe y where y.lernender_id = p_l and y.einheit_id = x.einheit_id
                                           and y.lernziel = x.lernziel and y.besprochen_am is not null and y.entfernt_am is null and y.id <> x.id
                                           and y.besprochen_am < coalesce(x.besprochen_am, 'infinity')),
                                       x.besprochen_am) f join schule.aufgabe a on a.id = f.aufgabe_id),
          'neue_aufgabe', (select jsonb_strip_nulls(jsonb_build_object('id', a.id, 'antworttyp', a.antworttyp, 'frage', a.frage, 'antworten', a.antworten,
                                  'stufe', a.stufe, 'loesung', schule.loesung_sicht(a), 'loesungsweg', a.loesungsweg, 'schon_gesehen_am', x.neue_gesehen_am))
                             from schule.aufgabe a where a.id = x.neue_aufgabe_id)))
          order by x.hinzugefuegt_am, x.id), '[]'::jsonb)
          from schule.cockpit_besprechung_etappe x where x.besprechung_id = v_b.id and x.entfernt_am is null))) end,
    'fruehere', (select coalesce(jsonb_agg(jsonb_build_object('id', b.id, 'angelegt_am', b.angelegt_am, 'abgelegt_am', b.abgelegt_am,
                   'etappen', (select count(*) from schule.cockpit_besprechung_etappe x where x.besprechung_id = b.id and x.entfernt_am is null),
                   'besprochen', (select count(*) from schule.cockpit_besprechung_etappe x where x.besprechung_id = b.id and x.entfernt_am is null and x.besprochen_am is not null))
                   order by b.id desc), '[]'::jsonb)
                   from schule.cockpit_besprechung b where b.lernender_id = p_l and b.abgelegt_am is not null and b.aufgeloest_am is null));
end $function$
