CREATE OR REPLACE FUNCTION schule.stufe_etappen(p_l bigint, p_e bigint)
 RETURNS text[]
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
AS $function$
declare v_kat text[]; v_pf text[];
begin
  v_kat := array(select x->>'lernziel' from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) x where e.id = p_e);
  v_pf := schule.pflicht_lernziele(p_l, p_e);
  if v_pf is null then return v_kat; end if;                                          -- keine Liste festgelegt: alle Etappen
  return array(select x from unnest(v_kat) x where x = any(v_pf));                    -- A2: ausdrücklich leer → keine (Kür zählt nicht)
end $function$;
