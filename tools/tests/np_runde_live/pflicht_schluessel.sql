CREATE OR REPLACE FUNCTION schule.pflicht_schluessel(p_l bigint)
 RETURNS text[]
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  -- Reihenfolge: Gruppe (rs_I, rs_II_III, myp_standard …; kind_zweig aus LK-S), dann Schulart (gym_by, rs_by, ib_myp)
  select array[schule.kind_gruppe(p_l), coalesce(l.schulart, 'gym_by')] from schule.lernender l where l.id = p_l;
$function$;
