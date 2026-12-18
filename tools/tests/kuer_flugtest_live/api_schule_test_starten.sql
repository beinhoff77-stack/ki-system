CREATE OR REPLACE FUNCTION api.schule_test_starten(p_schluessel text, p_daten jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare v_l bigint := (p_daten->>'lernender_id')::bigint;
begin perform schule.zugriff(p_schluessel, v_l);
  perform schule.einheit_pruefen_sichtbar(p_schluessel, v_l, (p_daten->>'einheit_id')::bigint);
  return schule.test_starten_intern(v_l, p_daten); end $function$
