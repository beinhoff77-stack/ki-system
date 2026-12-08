CREATE OR REPLACE FUNCTION schule.ist_lern(p_schluessel text)
 RETURNS boolean
 LANGUAGE sql
 IMMUTABLE
AS $function$ select coalesce(left(p_schluessel, 5) = 'lern:', false) $function$;
