CREATE OR REPLACE FUNCTION schule.nachbessern_folge_noetig(p_einheit bigint, p_lz text)
 RETURNS integer
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select least(3, schule.karte_ziel(p_einheit, p_lz));
$function$;
