CREATE OR REPLACE FUNCTION schule.etappe_jetzt(p_l bigint, p_e bigint)
 RETURNS integer
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select min(et.nr)::int from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality et(x, nr)
   where e.id = p_e
     and not exists (select 1 from schule.karte_stand k where k.lernender_id = p_l and k.einheit_id = e.id and k.lernziel = et.x->>'lernziel' and k.sitzt);
$function$
