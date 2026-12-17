CREATE OR REPLACE FUNCTION schule.einheit_von_aufgabe(p_aufgabe bigint)
 RETURNS bigint
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$ select einheit_id from schule.aufgabe where id = p_aufgabe $function$
