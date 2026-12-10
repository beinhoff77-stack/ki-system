CREATE OR REPLACE FUNCTION schule.versuch_hilfe_merken()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
begin
  perform set_config('schule.antwort_hilfe', coalesce(new.hilfe, 0)::text, true);
  return new;
end $function$;
