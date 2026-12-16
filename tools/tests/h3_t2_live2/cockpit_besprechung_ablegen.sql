CREATE OR REPLACE FUNCTION schule.cockpit_besprechung_ablegen(p_b bigint)
 RETURNS boolean
 LANGUAGE sql
 SET search_path TO ''
AS $function$
  -- abgelegt, wenn die Besprechung Etappen hat und alle besprochen sind (kein automatisches Ablegen nach Zeit)
  update schule.cockpit_besprechung b set abgelegt_am = now()
   where b.id = p_b and b.abgelegt_am is null
     and exists (select 1 from schule.cockpit_besprechung_etappe x where x.besprechung_id = p_b and x.entfernt_am is null)
     and not exists (select 1 from schule.cockpit_besprechung_etappe x where x.besprechung_id = p_b and x.entfernt_am is null and x.besprochen_am is null)
  returning b.abgelegt_am is not null;
$function$
