CREATE OR REPLACE FUNCTION schule.np_runde_ab()
 RETURNS date
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$ select (select (r.wert #>> '{}')::date from schule.regel r where r.schluessel = 'cockpit_np_runde_ab') $function$
