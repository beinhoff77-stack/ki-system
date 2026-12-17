CREATE OR REPLACE FUNCTION schule.zusatz_plan_abgleich(p_l bigint, p_thema bigint DEFAULT NULL::bigint, p_wieder_auf bigint[] DEFAULT '{}'::bigint[])
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare v_n int := 0; v_t bigint;
begin
  for v_t in select distinct bt.thema_id from schule.route r join schule.block_thema bt on bt.block_id = r.block_id
              where r.lernender_id = p_l and r.art = 'normal' and r.status <> 'entfernt' and (p_thema is null or bt.thema_id = p_thema)
                and schule.zusatz_eingeplant(p_l, bt.thema_id) loop
    if schule.zusatz_geschafft_buchen(p_l, v_t) then v_n := v_n + 1; end if;
  end loop;
  if cardinality(p_wieder_auf) > 0 then
    update schule.route r set status = 'offen', geaendert_am = now(), revision = r.revision + 1
     where r.lernender_id = p_l and r.art = 'normal' and r.status = 'fertig' and r.block_id = any(p_wieder_auf)
       and not coalesce((schule.ort_stand(p_l, r.block_id)->>'abgeschlossen')::boolean, false);
  end if;
  return v_n;
end $function$
