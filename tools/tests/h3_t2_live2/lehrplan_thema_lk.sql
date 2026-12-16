CREATE OR REPLACE FUNCTION schule.lehrplan_thema_lk(p_r jsonb, p_thema bigint, p_kind bigint, p_kindsicht boolean)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
AS $function$
declare v_sa text; v_zw text; v_kk jsonb := '{}'::jsonb; v_e bigint := schule.thema_einheit(p_thema);
begin
  if p_kind is not null then
    v_kk := schule.thema_klassen_kind(p_thema, p_kind);
    select coalesce(l.schulart, 'gym_by'), schule.kind_zweig(coalesce(l.schulart, 'gym_by'), l.zweig) into v_sa, v_zw from schule.lernender l where l.id = p_kind;
  end if;
  if p_kindsicht then
    return p_r || v_kk || schule.thema_teil_json(p_thema) || jsonb_build_object(
      'baut_auf', (select coalesce(jsonb_agg(jsonb_build_object('thema_id', v.braucht_id, 'titel', tb.unterthema, 'art', v.art,
                     'klasse', (select g.klasse_ab from schule.thema_lage g where g.thema_id = v.braucht_id and g.lernziel is null and g.schulart = v_sa and g.zweig = v_zw)) order by v.braucht_id), '[]'::jsonb)
                     from schule.voraussetzung v join schule.thema tb on tb.id = v.braucht_id where v.thema_id = p_thema));
  end if;
  return p_r || v_kk || schule.thema_teil_json(p_thema) || jsonb_strip_nulls(jsonb_build_object(
    'klassen', schule.thema_klassen(p_thema),
    'etappen_titel', (select jsonb_object_agg(q->>'lernziel', q->>'titel') from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) q where e.id = v_e),
    -- Voraussetzungen mit ihrer frühesten Klasse je Schulart/Zweig; verstoss: liegt später als dieses Thema
    'baut_auf', (select coalesce(jsonb_agg(jsonb_build_object('thema_id', v.braucht_id, 'titel', tb.unterthema, 'art', v.art,
                   'klassen', (select coalesce(jsonb_object_agg(g.schulart || '/' || g.zweig, g.klasse_ab), '{}'::jsonb) from schule.thema_lage g
                                where g.thema_id = v.braucht_id and g.lernziel is null),
                   'verstoss', (select coalesce(jsonb_agg(g.schulart || '/' || g.zweig order by g.schulart, g.zweig), '[]'::jsonb) from schule.thema_lage g
                                 join schule.thema_lage h on h.thema_id = p_thema and h.lernziel is null and h.schulart = g.schulart and h.zweig = g.zweig
                                where g.thema_id = v.braucht_id and g.lernziel is null and g.klasse_ab > h.klasse_ab)) order by v.braucht_id), '[]'::jsonb)
                   from schule.voraussetzung v join schule.thema tb on tb.id = v.braucht_id where v.thema_id = p_thema),
    -- spätere Klassen mit den Etappen, die dort verlangt werden
    'weiter_in', (select coalesce(jsonb_object_agg(w.schulart || '/' || w.zweig, w.j), '{}'::jsonb) from (
                    select k.schulart, k.zweig, jsonb_agg(jsonb_strip_nulls(jsonb_build_object('klasse', k.klasse, 'etappen', to_jsonb(k.etappen),
                             'ganzes_thema', case when k.ganzes_thema then true end, 'etappen_unbekannt', case when k.etappen_unbekannt then true end)) order by k.klasse) j
                      from schule.thema_lage_klasse k where k.thema_id = p_thema and k.rolle = 'weitergefuehrt' group by 1, 2) w)));
end $function$
