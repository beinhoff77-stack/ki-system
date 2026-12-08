CREATE OR REPLACE FUNCTION schule.flug_ohne_test(p_l bigint, p_einheit bigint)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce(schule.thema_kann_wdh(p_l, (select e.thema_id from schule.einheit e where e.id = p_einheit)), false)
      or coalesce(schule.zusatz_eingeplant(p_l, (select e.thema_id from schule.einheit e where e.id = p_einheit)), false);   -- ZP-S
$function$;
