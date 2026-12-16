CREATE OR REPLACE FUNCTION schule.cockpit_fehler_aufgaben(p_l bigint, p_e bigint, p_lz text, p_nach timestamp with time zone, p_bis timestamp with time zone)
 RETURNS TABLE(aufgabe_id bigint, stufe smallint, falsch integer, selbst_berichtigt integer, zuletzt timestamp with time zone)
 LANGUAGE sql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
  -- Fehler-Aufgaben einer Etappe zwischen dem letzten früheren „Besprochen“ (p_nach) und p_bis (null = jetzt): endgültig falsch oder selbst berichtigt
  select b.aufgabe_id, max(b.stufe)::smallint, (count(*) filter (where b.falsch))::int, (count(*) filter (where b.selbst_berichtigt))::int, max(b.am)
    from schule.cockpit_bearbeitungen(p_l, coalesce(schule.lern_datum(p_l, p_nach), date '2000-01-01')) b
   where b.einheit_id = p_e and b.lernziel = p_lz and (b.falsch or b.selbst_berichtigt)
     and (p_nach is null or b.am > p_nach) and (p_bis is null or b.am <= p_bis)
   group by b.aufgabe_id;
$function$
