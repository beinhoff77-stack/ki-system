CREATE OR REPLACE FUNCTION schule.pflicht_lernziele(p_l bigint, p_e bigint)
 RETURNS text[]
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
AS $function$
  -- T2: null = keine Pflichtliste festgelegt (Aufrufer fallen wie bisher auf „alle Etappen“ zurück);
  --     '{}' = ausdrücklich leer: KEINE Pflicht-Etappe (freiwilliger Zusatz, kein Pflicht-Test, kein Stempel, keine 100 Sterne)
declare v_b jsonb; v_k text; v_x jsonb;
begin
  select e.inhalt->'bewertung' into v_b from schule.einheit e where e.id = p_e;
  if not found then return null; end if;
  for v_k in select u.k from unnest(schule.pflicht_schluessel(p_l)) with ordinality u(k, o) order by u.o loop
    v_x := v_b#>array['pflicht_je_schulart', v_k];
    if jsonb_typeof(v_x) = 'array' then return array(select jsonb_array_elements_text(v_x)); end if;
  end loop;
  v_x := v_b->'lernziele_pflicht';
  if jsonb_typeof(v_x) = 'array' then return array(select jsonb_array_elements_text(v_x)); end if;
  return null;
end $function$;
