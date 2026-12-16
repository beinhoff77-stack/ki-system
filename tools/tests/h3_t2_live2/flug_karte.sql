CREATE OR REPLACE FUNCTION schule.flug_karte(p_l bigint, p_block bigint, p_thema bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select jsonb_build_object('thema_id', t.id, 'einheit_id', e.id, 'titel', t.unterthema, 'gebiet', t.block, 'kurz', t.kurz,
           'block_id', b.id, 'ort', b.stadt, 'land', b.land, 'flug', schule.flug_im_ort(p_l, b.id, t.id),
           'etappen', jsonb_array_length(coalesce(e.inhalt->'etappen', '[]'::jsonb)),
           'erste_etappe', (select jsonb_build_object('lernziel', et->>'lernziel', 'titel', et->>'titel') from jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality x(et, nr) order by x.nr limit 1))
    from schule.thema t join schule.block b on b.id = p_block
    left join schule.einheit e on e.id = schule.thema_einheit(t.id)
   where t.id = p_thema;
$function$
