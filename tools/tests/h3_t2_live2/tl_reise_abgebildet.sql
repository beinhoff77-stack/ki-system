CREATE OR REPLACE FUNCTION schule.tl_reise_abgebildet(p jsonb)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce(p, '{}'::jsonb) - 'optionen' || jsonb_build_object('optionen', coalesce((
    select jsonb_agg(o - 'visum_fehlt' || jsonb_build_object('visum_fehlt', coalesce((
             select jsonb_agg(distinct jsonb_build_object('ort', coalesce((select b1.titel from schule.block b0 join schule.block b1 on b1.id = schule.tl_ort_stamm(b0.id)
                                                                             where b0.titel = f->>'ort' limit 1), f->>'ort'), 'kontinent', f->'kontinent'))
               from jsonb_array_elements(coalesce(o->'visum_fehlt', '[]'::jsonb)) f), '[]'::jsonb)) order by ord)
      from jsonb_array_elements(coalesce(p->'optionen', '[]'::jsonb)) with ordinality x(o, ord)
     where schule.tl_ort_stamm((o->>'ort_id')::bigint) = (o->>'ort_id')::bigint), '[]'::jsonb));
$function$
