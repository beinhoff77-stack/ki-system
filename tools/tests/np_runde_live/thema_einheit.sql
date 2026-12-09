CREATE OR REPLACE FUNCTION schule.thema_einheit(p_thema bigint)
 RETURNS bigint
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select e.id from schule.einheit e where e.thema_id = p_thema and e.status in ('geprueft', 'freigegeben') order by e.version desc limit 1;
$function$;
