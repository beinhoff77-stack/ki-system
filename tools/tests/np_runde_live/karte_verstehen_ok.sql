CREATE OR REPLACE FUNCTION schule.karte_verstehen_ok(k schule.karte_stand)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select exists (select 1 from jsonb_object_keys(coalesce(k.gezaehlt, '{}'::jsonb)) x join schule.aufgabe a on a.id = x::bigint
                  where schule.aufgabe_verstehen(a) and schule.aufgabe_zaehlt(a));
$function$;
