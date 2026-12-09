CREATE OR REPLACE FUNCTION schule.kind_gruppe(p_l bigint)
 RETURNS text
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select case coalesce(l.schulart, 'gym_by') when 'gym_by' then 'gym_by' else schule.kind_zweig(l.schulart, l.zweig) end
    from schule.lernender l where l.id = p_l;
$function$;
