CREATE OR REPLACE FUNCTION schule.karte_verstehen_pflicht(k schule.karte_stand, p_l bigint, p_einheit bigint, p_lz text)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select case when not schule.verstehen_an(p_l, 'verstehen_landung_an') then false
              when k.sitzt_am is not null or coalesce(k.sitzt, false) then false
              else schule.karte_verstehen_noetig(p_einheit, p_lz) end;
$function$;
