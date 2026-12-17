CREATE OR REPLACE FUNCTION schule.thema_familie(p_thema bigint)
 RETURNS bigint
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$ select coalesce((select coalesce(t.teil_stamm, t.id) from schule.thema t where t.id = p_thema), p_thema) $function$
