CREATE OR REPLACE FUNCTION schule.thema_klassen_alle(p_schulart text DEFAULT NULL::text, p_zweig text DEFAULT NULL::text, p_kurz boolean DEFAULT false)
 RETURNS TABLE(thema_id bigint, j jsonb)
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select s.thema_id, coalesce(jsonb_object_agg(s.schulart, s.j), '{}'::jsonb) from (
    select z.thema_id, z.schulart, jsonb_object_agg(z.zweig, z.j) j from (
      select k.thema_id, k.schulart, k.zweig, jsonb_agg(jsonb_strip_nulls(jsonb_build_object('klasse', k.klasse, 'rolle', k.rolle,
               'route_start', case when k.klasse = k.klasse_route then true end,
               'etappen', to_jsonb(k.etappen),
               'ganzes_thema', case when k.ganzes_thema then true end,
               'etappen_unbekannt', case when k.etappen_unbekannt then true end,
               'rolle_lehrplan', case when not p_kurz then to_jsonb(k.rolle_lehrplan) end,
               'lernbereiche', case when not p_kurz then k.lernbereiche end,
               'stunden', case when not p_kurz then (select sum((l->>'stunden')::numeric) from jsonb_array_elements(k.lernbereiche) l) end,
               'nur_klasse_fest', case when not p_kurz and k.nur_klasse_fest then true end)) order by k.klasse) j
        from schule.thema_lage_klasse k
       where (p_schulart is null or k.schulart = p_schulart) and (p_zweig is null or k.zweig = p_zweig)
       group by 1, 2, 3) z group by 1, 2) s group by 1;
$function$
