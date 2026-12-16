CREATE OR REPLACE FUNCTION schule.cockpit_np_karten(p_l bigint, p_einheit bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
  select case when schule.wd_regel('cockpit_np_runde', 0) = 1 then '[]'::jsonb else schule.cockpit_np_karten_np0(p_l, p_einheit) end;
$function$
