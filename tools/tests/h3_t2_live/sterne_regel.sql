CREATE OR REPLACE FUNCTION schule.sterne_regel(p text)
 RETURNS integer
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce((select case when jsonb_typeof(wert) = 'number' and (wert #>> '{}')::numeric = trunc((wert #>> '{}')::numeric)
                          then (wert #>> '{}')::numeric::int else (wert #>> '{}')::int end
                    from schule.regel where schluessel = p), 0) $function$
