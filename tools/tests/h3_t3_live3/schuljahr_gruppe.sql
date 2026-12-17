CREATE OR REPLACE FUNCTION schule.schuljahr_gruppe(p_l bigint, p_sa text)
 RETURNS text
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select case when p_sa = coalesce(l.schulart, 'gym_by') then schule.kind_gruppe(l.id)
              when p_sa = 'gym_by' then 'gym_by'
              else schule.kind_zweig(p_sa, null) end
    from schule.lernender l where l.id = p_l;
$function$
