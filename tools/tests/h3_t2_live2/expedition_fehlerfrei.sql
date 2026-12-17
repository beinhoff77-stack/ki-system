CREATE OR REPLACE FUNCTION schule.expedition_fehlerfrei(p_l bigint, p_x bigint)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select count(*) > 0 and bool_and(coalesce(
           (select v.richtig and coalesce(v.hilfe, 0) = 0 and coalesce(v.anlauf, 1) = 1
              from schule.versuch v where v.lernender_id = p_l and v.aufgabe_id = a.id and v.testsitzung_id is null order by v.am, v.id limit 1), false))
    from schule.aufgabe a where a.expedition_id = p_x and a.freigegeben;
$function$
