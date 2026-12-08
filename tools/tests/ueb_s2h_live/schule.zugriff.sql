CREATE OR REPLACE FUNCTION schule.zugriff(p_schluessel text, p_lernender bigint)
 RETURNS bigint
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare v_tn bigint;
begin
  v_tn := schule.wer_tn(p_schluessel);
  if schule.sieht(p_schluessel, p_lernender) then return v_tn; end if;
  raise exception 'Kein Zugriff auf diesen Lernenden' using errcode = 'P0001';
end $function$;
