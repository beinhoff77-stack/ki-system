CREATE OR REPLACE FUNCTION api.schule_reise_karte(p_schluessel text, p_daten jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare v_l bigint := nullif(p_daten->>'lernender_id', '')::bigint;
begin
  perform schule.zugriff(p_schluessel, v_l);
  if not exists (select 1 from schule.lernender where id = v_l and aktiv) then raise exception 'Kind nicht gefunden' using errcode = 'P0001'; end if;
  return jsonb_build_object('ok', true, 'lernender_id', v_l) || schule.ueb_s1_karte(schule.ist_leiter(p_schluessel), v_l); /* UEB-S1 */
end $function$;
