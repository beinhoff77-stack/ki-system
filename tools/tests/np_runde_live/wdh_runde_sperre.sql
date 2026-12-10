CREATE OR REPLACE FUNCTION schule.wdh_runde_sperre(p_l bigint)
 RETURNS void
 LANGUAGE sql
 SET search_path TO ''
AS $function$ select pg_advisory_xact_lock(hashtext('schule.wdh_runde'), p_l::int); $function$;
