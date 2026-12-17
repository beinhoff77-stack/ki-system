CREATE OR REPLACE FUNCTION schule.expedition_angebot_json(p_l bigint, p_x bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select jsonb_build_object('angeboten_am', a.angeboten_am, 'spaeter_am', a.spaeter_am, 'spaeter_bis', a.spaeter_bis,
                            'ausgeblendet', coalesce(a.spaeter_bis >= schule.kind_heute(p_l), false))
    from (select 1) d left join schule.expedition_angebot a on a.lernender_id = p_l and a.expedition_id = p_x;
$function$
