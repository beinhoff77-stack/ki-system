CREATE OR REPLACE FUNCTION schule.ueb_zeit(p text)
 RETURNS timestamp with time zone
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
AS $function$
-- UEB-S2H: Zeitpunkt aus einem gespeicherten Text (ISO-Form JJJJ-MM-TT...), sonst NULL; wirft nie (auch nicht bei 2026-13-45 oder zu großem Jahr).
begin
  if p is null or p !~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}' then return null; end if;
  return p::timestamptz;
exception when others then
  return null;
end;
$function$
