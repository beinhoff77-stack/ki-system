CREATE OR REPLACE FUNCTION schule.flug_nachtest(p_lernender bigint, p_einheit bigint)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select case when schule.flug_ohne_test(p_lernender, p_einheit) then null -- LB-3: entfällt
    else exists (select 1 from schule.testsitzung t where t.lernender_id = p_lernender and t.einheit_id = p_einheit and t.art = 'nachtest' and t.ergebnis = 'bestanden') end;
$function$
