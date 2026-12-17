CREATE OR REPLACE FUNCTION schule.flug_im_ort(p_l bigint, p_block bigint, p_thema bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  with aus as (select coalesce((select r.ausgelassen from schule.route r where r.lernender_id = p_l and r.block_id = p_block and r.art = 'normal' and r.status <> 'entfernt'
                                 order by r.id limit 1), '{}'::bigint[]) l),
  f as (select bt.thema_id, row_number() over (order by bt.reihenfolge, bt.thema_id) nr
          from schule.block_thema bt, aus where bt.block_id = p_block and not (bt.thema_id = any(aus.l)))
  select jsonb_build_object('nr', (select f.nr from f where f.thema_id = p_thema), 'von', (select count(*) from f));
$function$
