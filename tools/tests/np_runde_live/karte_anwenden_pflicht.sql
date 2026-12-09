CREATE OR REPLACE FUNCTION schule.karte_anwenden_pflicht(k schule.karte_stand, p_einheit bigint, p_lz text)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select schule.wd_regel('anwenden_pflicht', 0) = 1
     and k.sitzt_am is null and not coalesce(k.sitzt, false) and schule.karte_anwenden_noetig(p_einheit, p_lz);
$function$;
