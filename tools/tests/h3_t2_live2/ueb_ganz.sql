CREATE OR REPLACE FUNCTION schule.ueb_ganz(p text)
 RETURNS integer
 LANGUAGE sql
 IMMUTABLE
 SET search_path TO ''
AS $function$
  -- UEB-S2H: ganze Zahl aus einem gespeicherten Text, nur wenn es 1 bis 7 Ziffern sind (0 bis 9 999 999); sonst NULL. Kein Fehler, nie ein Überlauf.
  select case when p ~ '^[0-9]{1,7}$' then p::int end;
$function$
