CREATE OR REPLACE FUNCTION schule.cockpit_besprochen_stand(p_l bigint)
 RETURNS TABLE(einheit_id bigint, lernziel text, besprechung_id bigint, besprochen_am timestamp with time zone, stufe smallint, neue_aufgabe_id bigint, anzahl integer, np jsonb, neuer_fehler boolean, fehler_aufgaben bigint[])
 LANGUAGE sql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
  -- je Etappe der LETZTE Vermerk „Besprochen“ (nicht entfernt) mit Nachprüfung und ob seither ein neuer endgültiger Fehler kam
  with x as (select distinct on (e.einheit_id, e.lernziel) e.einheit_id, e.lernziel, e.besprechung_id, e.besprochen_am, e.stufe, e.neue_aufgabe_id, e.fehler_aufgaben,
                    (select count(*)::int from schule.cockpit_besprechung_etappe y where y.lernender_id = p_l and y.einheit_id = e.einheit_id
                        and y.lernziel = e.lernziel and y.besprochen_am is not null and y.entfernt_am is null) anzahl
               from schule.cockpit_besprechung_etappe e
              where e.lernender_id = p_l and e.besprochen_am is not null and e.entfernt_am is null
              order by e.einheit_id, e.lernziel, e.besprochen_am desc, e.id desc)
  select x.einheit_id, x.lernziel, x.besprechung_id, x.besprochen_am, x.stufe, x.neue_aufgabe_id, x.anzahl,
         schule.cockpit_nachpruefung(p_l, x.einheit_id, x.lernziel, x.besprochen_am, x.stufe, array_remove(x.fehler_aufgaben || x.neue_aufgabe_id, null)),
         exists (select 1 from schule.cockpit_bearbeitungen(p_l, schule.lern_datum(p_l, x.besprochen_am)) b
                  where b.einheit_id = x.einheit_id and b.lernziel = x.lernziel and b.falsch and b.am > x.besprochen_am),
         x.fehler_aufgaben
    from x;
$function$;
