CREATE OR REPLACE FUNCTION schule.lehrplan_zuordnung_json()
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce(jsonb_object_agg(a.schulart, a.j), '{}'::jsonb) from (
    select b.schulart, jsonb_object_agg(b.zweig, b.j) j from (
      select c.schulart, c.zweig, jsonb_object_agg(c.klasse::text, c.j) j from (
        select x.schulart, x.zweig, x.klasse, jsonb_build_object('stunden', sum(x.stunden), 'stunden_zugeordnet', sum(x.stunden_zugeordnet),
                 'lernbereiche', jsonb_agg(jsonb_build_object('eintrag_id', x.eintrag_id, 'pfad', x.pfad, 'titel', x.lernbereich, 'stunden', x.stunden,
                   'punkte', x.punkte, 'punkte_mit_thema', x.punkte_mit_thema, 'stunden_zugeordnet', x.stunden_zugeordnet) order by x.reihenfolge, x.eintrag_id)) j
          from schule.lehrplan_abdeckung x group by 1, 2, 3) c group by 1, 2) b group by 1) a;
$function$
