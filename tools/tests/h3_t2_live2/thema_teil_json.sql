CREATE OR REPLACE FUNCTION schule.thema_teil_json(p_thema bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select case when t.teil_von is null then '{}'::jsonb
              else jsonb_build_object('teil', jsonb_strip_nulls(jsonb_build_object('nr', t.teil_nr, 'von', t.teil_von, 'stamm', t.teil_stamm,
                     'untertitel', t.untertitel, 'zusatz', to_jsonb(t.zusatz)))) end
    from schule.thema t where t.id = p_thema;
$function$
