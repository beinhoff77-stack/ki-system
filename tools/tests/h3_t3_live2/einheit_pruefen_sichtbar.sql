CREATE OR REPLACE FUNCTION schule.einheit_pruefen_sichtbar(p_schluessel text, p_lernender bigint, p_einheit bigint)
 RETURNS void
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare v_status text; v_test boolean;
begin
  select status into v_status from schule.einheit where id = p_einheit;
  if v_status is null then raise exception 'Einheit nicht gefunden' using errcode = 'P0001'; end if;
  if v_status in ('geprueft','freigegeben') then return; end if;
  select ist_test into v_test from schule.lernender where id = p_lernender;
  if coalesce(v_test, false) and schule.ist_leiter(p_schluessel) then return; end if;
  raise exception 'Diese Einheit ist noch nicht freigegeben' using errcode = 'P0001';
end $function$
