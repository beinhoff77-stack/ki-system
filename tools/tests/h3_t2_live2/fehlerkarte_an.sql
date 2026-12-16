CREATE OR REPLACE FUNCTION schule.fehlerkarte_an(p_l bigint)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select case schule.fehlerkarte_regel('fehlerkarten_an', 0)
           when 1 then true
           when 2 then coalesce((select l.ist_test from schule.lernender l where l.id = p_l), false)
           else false end;
$function$
