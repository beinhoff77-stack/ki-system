CREATE OR REPLACE FUNCTION schule.wdh_aufgabe_waehlen(p_l bigint, p_e bigint, p_lz text, p_misch boolean)
 RETURNS bigint
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v bigint;
begin
  select r.np_aufgabe_id into v from schule.wdh_runde_etappe r where not p_misch and r.np_aufgabe_id is not null and r.bearbeitet_am is null
     and r.lernender_id = p_l and r.tag = schule.heute_tag(p_l) and r.einheit_id = p_e and r.lernziel = p_lz;
  return coalesce(v, schule.wdh_aufgabe_waehlen_np0(p_l, p_e, p_lz, p_misch));
end $function$
