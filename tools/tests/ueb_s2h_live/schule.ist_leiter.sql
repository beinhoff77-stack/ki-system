CREATE OR REPLACE FUNCTION schule.ist_leiter(p_schluessel text)
 RETURNS boolean
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if schule.ist_lern(p_schluessel) then
    return exists (select 1 from schule.lern_ich(p_schluessel) i where i.rolle in ('eltern','lehrer'));
  end if;
  return exists (select 1 from council.zugaenge z where z.schluessel_hash = p_schluessel and z.aktiv and 'leiten' = any(z.rechte));
end $function$;
