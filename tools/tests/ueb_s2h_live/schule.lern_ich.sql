CREATE OR REPLACE FUNCTION schule.lern_ich(p_schluessel text)
 RETURNS TABLE(login_id bigint, rolle text, lernender_id bigint, name text)
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if p_schluessel is null or left(p_schluessel, 5) <> 'lern:' then return; end if;
  return query select l.id, l.rolle, l.lernender_id, l.name
    from schule.lern_sitzung s join schule.lern_login l on l.id = s.login_id
   where s.token_hash = substr(p_schluessel, 6) and s.laeuft_ab > now() and l.aktiv;
  if not found then raise exception 'Nicht angemeldet' using errcode = 'P0001'; end if;
end $function$;
