CREATE OR REPLACE FUNCTION schule.aufgabe_zaehlt(a schule.aufgabe)
 RETURNS boolean
 LANGUAGE sql
 IMMUTABLE
 SET search_path TO ''
AS $function$
  select a.zaehlt is distinct from 'nein';
$function$;
