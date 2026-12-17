CREATE OR REPLACE FUNCTION schule.expedition_sichtbar(p_lernender bigint, x schule.expedition)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select x.status in ('geprueft', 'freigegeben') or (x.status = 'entwurf' and coalesce((select ist_test from schule.lernender where id = p_lernender), false));
$function$
