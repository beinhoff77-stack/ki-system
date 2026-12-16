CREATE OR REPLACE FUNCTION schule.thema_klassen_kind(p_thema bigint, p_kind bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
AS $function$
declare v_sa text; v_zw text; v_e bigint := schule.thema_einheit(p_thema); v_alle text[]; v jsonb;
begin
  select coalesce(l.schulart, 'gym_by'), schule.kind_zweig(coalesce(l.schulart, 'gym_by'), l.zweig) into v_sa, v_zw from schule.lernender l where l.id = p_kind;
  select array_agg(q->>'lernziel') into v_alle from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) q where e.id = v_e;
  select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object('klasse', x.klasse, 'rolle', x.rolle, 'route_start', case when x.klasse = x.klasse_route then true end,
           'etappen', to_jsonb(x.verlangt), 'ganzes_thema', case when x.ganzes_thema then true end,
           'etappen_unbekannt', case when x.etappen_unbekannt then true end,
           'etappen_verlangt', cardinality(x.verlangt),
           'etappen_erledigt', case when x.verlangt is not null then (select count(*) from schule.karte_stand ks where ks.lernender_id = p_kind and ks.einheit_id = v_e
                                     and (ks.sitzt or ks.gesetzt_am is not null) and ks.lernziel = any(x.verlangt)) end)) order by x.klasse), '[]'::jsonb)
    into v
    from (select k.*, case when k.ganzes_thema then v_alle else k.etappen end verlangt
            from schule.thema_lage_klasse k where k.thema_id = p_thema and k.schulart = v_sa and k.zweig = v_zw) x;
  return jsonb_build_object('zweig', v_zw, 'klassen_kind', v);
end $function$
