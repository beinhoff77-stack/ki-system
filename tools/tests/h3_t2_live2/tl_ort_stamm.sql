CREATE OR REPLACE FUNCTION schule.tl_ort_stamm(p_block bigint)
 RETURNS bigint
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce((select coalesce(e.block_id, (select bt2.block_id from schule.block_thema bt2 where bt2.thema_id = t.teil_stamm order by bt2.reihenfolge limit 1))
                     from schule.block_thema bt join schule.thema t on t.id = bt.thema_id and t.teil_nr > 1
                     left join schule.einheit e on e.id = schule.thema_einheit(t.teil_stamm)
                    where bt.block_id = p_block limit 1), p_block);
$function$
