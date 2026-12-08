CREATE OR REPLACE FUNCTION schule.wer_tn(p_schluessel text)
 RETURNS bigint
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare v bigint;
begin
  if schule.ist_lern(p_schluessel) then select -i.login_id into v from schule.lern_ich(p_schluessel) i; return v; end if;
  return council.zugang(p_schluessel, 'teilnehmen');
end $function$;
