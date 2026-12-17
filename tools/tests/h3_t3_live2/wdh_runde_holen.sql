CREATE OR REPLACE FUNCTION schule.wdh_runde_holen(p_l bigint, p_tag date)
 RETURNS void
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_neu boolean;
begin
  perform schule.wdh_runde_sperre(p_l);
  v_neu := not exists (select 1 from schule.wdh_runde where lernender_id = p_l and tag = p_tag);
  perform schule.wdh_runde_holen_np0(p_l, p_tag);
  if v_neu then perform schule.np_runde_ergaenzen(p_l, p_tag); end if;   -- NP-RUNDE: nur bei neuer Runde, nur mit besprochenen Etappen
end $function$
