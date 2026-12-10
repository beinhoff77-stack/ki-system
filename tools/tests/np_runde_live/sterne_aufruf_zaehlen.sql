CREATE OR REPLACE FUNCTION schule.sterne_aufruf_zaehlen()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v text := current_setting('schule.aufruf_sterne', true);
begin
  if coalesce(v, '') <> '' then perform set_config('schule.aufruf_sterne', (v::bigint + new.menge)::text, true); end if;
  return new;
end $function$;
