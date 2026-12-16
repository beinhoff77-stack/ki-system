CREATE OR REPLACE FUNCTION schule.expedition_spaeter(p_l bigint, p_x bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare v_h date := schule.kind_heute(p_l);
begin
  update schule.expedition_angebot set spaeter_am = now(), spaeter_bis = v_h where lernender_id = p_l and expedition_id = p_x;
  if not found then raise exception 'Expedition ist nicht angeboten' using errcode = 'P0001'; end if;
  return jsonb_build_object('expedition_id', p_x, 'spaeter_bis', v_h);
end $function$
