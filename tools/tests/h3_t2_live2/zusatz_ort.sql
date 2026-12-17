CREATE OR REPLACE FUNCTION schule.zusatz_ort(p_l bigint, p_block bigint)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select exists (select 1 from schule.block_thema bt where bt.block_id = p_block and schule.zusatz_eingeplant(p_l, bt.thema_id))
     and not exists (select 1 from schule.block_thema bt join schule.thema t on t.id = bt.thema_id
                      where bt.block_id = p_block and schule.thema_einheit(t.id) is not null
                        and not coalesce(schule.kind_gruppe(p_l) = any(t.zusatz), false)
                        and not exists (select 1 from schule.route r where r.lernender_id = p_l and r.block_id = p_block and r.art = 'normal'
                                          and r.status <> 'entfernt' and t.id = any(coalesce(r.ausgelassen, '{}'))));
$function$
