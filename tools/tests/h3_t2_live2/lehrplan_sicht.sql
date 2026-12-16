CREATE OR REPLACE FUNCTION schule.lehrplan_sicht(p_schluessel text, p_daten jsonb)
 RETURNS bigint
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare v_l bigint := nullif(p_daten->>'lernender_id', '')::bigint;
begin
  perform schule.wer_tn(p_schluessel);
  if schule.ist_leiter(p_schluessel) then return null; end if;
  if schule.ist_lern(p_schluessel) then select i.lernender_id into v_l from schule.lern_ich(p_schluessel) i; end if;
  if v_l is null then raise exception 'Kind fehlt' using errcode = 'P0001'; end if;
  perform schule.zugriff(p_schluessel, v_l);
  return v_l;
end $function$
