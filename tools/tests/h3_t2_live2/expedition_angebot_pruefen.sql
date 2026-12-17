CREATE OR REPLACE FUNCTION schule.expedition_angebot_pruefen(p_l bigint, p_thema bigint DEFAULT NULL::bigint)
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  -- STAFFEL: höchstens eine Freigabe je N Lerntage
  return schule.expedition_staffel_nachziehen(p_l);
end $function$
