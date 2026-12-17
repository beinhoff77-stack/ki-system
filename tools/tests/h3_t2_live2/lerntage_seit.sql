CREATE OR REPLACE FUNCTION schule.lerntage_seit(p_lernender bigint, p_seit timestamp with time zone)
 RETURNS integer
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select count(*)::int from schule.lerntag l
  where l.lernender_id = p_lernender and l.fach = 'Mathematik'
    and (l.datum::timestamp at time zone l.zeitzone) > p_seit;
$function$
