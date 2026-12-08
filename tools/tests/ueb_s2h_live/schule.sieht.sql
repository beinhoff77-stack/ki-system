CREATE OR REPLACE FUNCTION schule.sieht(p_schluessel text, p_lernender bigint)
 RETURNS boolean
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare v_tn bigint;
begin
  if schule.ist_lern(p_schluessel) then
    return exists (select 1 from schule.lern_ich(p_schluessel) i where i.rolle in ('eltern','lehrer') or i.lernender_id = p_lernender);
  end if;
  v_tn := council.zugang(p_schluessel, 'teilnehmen');
  return schule.ist_leiter(p_schluessel) or exists (select 1 from schule.zugang g where g.lernender_id = p_lernender and g.nutzer_ref = 'tn:' || v_tn);
end $function$;
