CREATE OR REPLACE FUNCTION schule.aufgabe_anwenden(a schule.aufgabe)
 RETURNS boolean
 LANGUAGE sql
 IMMUTABLE
 SET search_path TO ''
AS $function$
  select coalesce(a.typ in ('einkleidung', 'transfer', 'pruefung'), false);
$function$;
