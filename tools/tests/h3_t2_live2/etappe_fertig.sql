CREATE OR REPLACE FUNCTION schule.etappe_fertig(k schule.karte_stand, p_status text)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce(k.sitzt, false) or (k.sitzt_am is null and coalesce(p_status in ('nachgewiesen', 'korrigiert', 'gesichert'), false));
$function$
