CREATE OR REPLACE FUNCTION schule.thema_klasse_fuer(p_jahrgang jsonb, p_sa text)
 RETURNS jsonb
 LANGUAGE sql
 IMMUTABLE
 SET search_path TO ''
AS $function$
  select case
    when p_jahrgang ? p_sa and p_sa <> 'ib_myp' then jsonb_build_object('klasse', (p_jahrgang->>p_sa)::int)
    when p_sa = 'ib_myp' and p_jahrgang ? 'ib_myp' then jsonb_build_object('klasse', (p_jahrgang->>'ib_myp')::int + 5)
    when p_jahrgang ? (case p_sa when 'gym_by' then 'rs_by' else 'gym_by' end) then jsonb_build_object('klasse', (p_jahrgang->>(case p_sa when 'gym_by' then 'rs_by' else 'gym_by' end))::int, 'eingeordnet', true)
    when p_jahrgang ? 'gym_by' then jsonb_build_object('klasse', (p_jahrgang->>'gym_by')::int, 'eingeordnet', true)
    when p_jahrgang ? 'ib_myp' then jsonb_build_object('klasse', (p_jahrgang->>'ib_myp')::int + 5, 'eingeordnet', true)
    else jsonb_build_object('eingeordnet', true) end;
$function$
