CREATE OR REPLACE FUNCTION schule.cockpit_neue_aufgabe(p_l bigint, p_e bigint, p_lz text, p_stufe smallint, p_ohne bigint[])
 RETURNS TABLE(aufgabe_id bigint, gesehen_am timestamp with time zone)
 LANGUAGE sql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
  -- „Neue Aufgabe“ für die Besprechung: gleiche Etappe, Übung, freigegeben, zählend, Stufe >= Fehlerstufe, nicht unter den Fehler-Aufgaben;
  -- vom Kind noch nie beantwortet (niedrigste Stufe, dann id); gibt es keine, die am längsten nicht gesehene (mit Datum)
  select a.id, (select max(v.am) from schule.versuch v where v.lernender_id = p_l and v.aufgabe_id = a.id)
    from schule.aufgabe a
   where a.einheit_id = p_e and a.variante_gruppe = p_lz and a.pool = 'uebung' and a.freigegeben and schule.aufgabe_zaehlt(a)
     and least(greatest(coalesce(a.stufe, 2), 1), 3) >= p_stufe and not (a.id = any(coalesce(p_ohne, '{}')))
   order by (select max(v.am) from schule.versuch v where v.lernender_id = p_l and v.aufgabe_id = a.id) nulls first, a.stufe, a.id
   limit 1;
$function$
