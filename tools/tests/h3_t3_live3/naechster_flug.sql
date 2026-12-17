CREATE OR REPLACE FUNCTION schule.naechster_flug(p_l bigint, p_ausser bigint DEFAULT NULL::bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  -- Plan-Reihenfolge: Orte nach position, Flüge nach block_thema.reihenfolge; übersprungen: abgewählt, „kann schon“ (Ort oder Flug), „kann er – aber wiederholen“,
  -- ohne geprüften Flug, erledigt, der gerade abgeschlossene Flug. Orte „fertig“ oder „entfernt“ zählen nicht.
  select schule.flug_karte(p_l, n.block_id, n.thema_id)
    from (select r.block_id, bt.thema_id from schule.route r join schule.block_thema bt on bt.block_id = r.block_id
           where r.lernender_id = p_l and r.art = 'normal' and r.status not in ('entfernt', 'fertig') and not r.kann_schon
             and not (bt.thema_id = any(r.ausgelassen)) and not (bt.thema_id = any(r.kann_schon_themen)) and not (bt.thema_id = any(coalesce(r.kann_wdh_themen, '{}')))
             and bt.thema_id is distinct from p_ausser
             and schule.thema_einheit(bt.thema_id) is not null and schule.thema_stand(p_l, bt.thema_id) <> 'erledigt' and not schule.zusatz_eingeplant(p_l, bt.thema_id) /* ZP-S */
           order by r.position, bt.reihenfolge, bt.thema_id limit 1) n;
$function$
