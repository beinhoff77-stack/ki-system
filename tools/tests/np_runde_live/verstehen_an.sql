CREATE OR REPLACE FUNCTION schule.verstehen_an(p_l bigint, p_schalter text)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select case schule.verstehen_regel(p_schalter, 0)
           when 1 then true
           when 2 then coalesce((select l.ist_test from schule.lernender l where l.id = p_l), false)
           else false end;
$function$;
