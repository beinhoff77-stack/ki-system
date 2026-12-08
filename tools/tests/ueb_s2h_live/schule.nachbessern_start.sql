CREATE OR REPLACE FUNCTION schule.nachbessern_start(p_kont jsonb, p_nb jsonb)
 RETURNS jsonb
 LANGUAGE sql
 IMMUTABLE
 SET search_path TO ''
AS $function$
  select jsonb_build_object('thema_id', x.f->'thema_id', 'kontinent_id', x.k->'id', 'land', x.f->'land', 'iso', x.f->'iso', 'titel', x.f->'titel',
           'grund', 'nachbessern',
           'stadt', coalesce((select jsonb_build_object('nr', s->'nr', 'name', s->'name', 'lernziel', s->'lernziel', 'pflicht', s->'pflicht')
                                from jsonb_array_elements(x.f->'staedte') s where s->>'lernziel' = nb.n->>'lernziel' limit 1),
                             jsonb_build_object('lernziel', nb.n->'lernziel', 'pflicht', nb.n->'pflicht')),
           'staedte', jsonb_array_length(coalesce(x.f->'staedte', '[]'::jsonb)),
           'einheit_id', nb.n->'einheit_id', 'etappe', nb.n->'etappe', 'folge', nb.n->'folge', 'folge_noetig', nb.n->'folge_noetig')
    from jsonb_array_elements(coalesce(p_nb, '[]'::jsonb)) with ordinality nb(n, o)
    cross join lateral (select k, f from jsonb_array_elements(p_kont) k, jsonb_array_elements(k->'fluege') f
                         where f->>'thema_id' = nb.n->>'thema_id' limit 1) x
   order by nb.o limit 1;
$function$;
