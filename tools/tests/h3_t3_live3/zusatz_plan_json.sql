CREATE OR REPLACE FUNCTION schule.zusatz_plan_json(p_l bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce(jsonb_agg(jsonb_build_object('route_id', r.id, 'block_id', r.block_id, 'position', r.position, 'status', r.status,
           'thema_id', bt.thema_id, 'einheit_id', schule.thema_einheit(bt.thema_id),
           'etappen', cardinality(schule.etappen_alle(schule.thema_einheit(bt.thema_id))),
           'gelandet', (select count(*) from schule.karte_stand k where k.lernender_id = p_l and k.einheit_id = schule.thema_einheit(bt.thema_id)
                          and k.sitzt and k.lernziel = any(schule.etappen_alle(schule.thema_einheit(bt.thema_id)))),
           'geschafft', z.am is not null, 'geschafft_am', z.am, 'sterne', z.sterne) order by r.position, bt.reihenfolge), '[]'::jsonb)
    from schule.route r join schule.block_thema bt on bt.block_id = r.block_id
    left join schule.zusatz_geschafft z on z.lernender_id = p_l and z.thema_id = bt.thema_id
   where r.lernender_id = p_l and r.art = 'normal' and r.status <> 'entfernt' and schule.zusatz_eingeplant(p_l, bt.thema_id);
$function$
