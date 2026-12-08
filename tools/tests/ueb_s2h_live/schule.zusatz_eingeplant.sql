CREATE OR REPLACE FUNCTION schule.zusatz_eingeplant(p_l bigint, p_thema bigint)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce((select schule.kind_gruppe(p_l) = any(t.zusatz) from schule.thema t where t.id = p_thema), false)
     and exists (select 1 from schule.route r join schule.block_thema bt on bt.block_id = r.block_id and bt.thema_id = p_thema
                  where r.lernender_id = p_l and r.art = 'normal' and r.status <> 'entfernt'
                    and (schule.ist_plan(r) or r.status = 'fertig')
                    and not (p_thema = any(coalesce(r.ausgelassen, '{}'))));
$function$;
