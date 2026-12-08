CREATE OR REPLACE FUNCTION schule.ist_plan(r schule.route)
 RETURNS boolean
 LANGUAGE sql
 IMMUTABLE
AS $function$ select r.art = 'normal' and r.status <> 'entfernt' and coalesce(r.geaendert_von, '') not in ('claude', 'system') $function$;
