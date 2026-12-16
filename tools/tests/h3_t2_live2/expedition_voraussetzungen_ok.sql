CREATE OR REPLACE FUNCTION schule.expedition_voraussetzungen_ok(p_lernender bigint, x schule.expedition)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select jsonb_array_length(x.voraussetzungen) > 0 and not exists (
    select 1 from jsonb_array_elements(x.voraussetzungen) v
     where not exists (select 1 from schule.karte_stand k join schule.einheit e on e.id = k.einheit_id join schule.thema t on t.id = e.thema_id
                        where k.lernender_id = p_lernender and k.sitzt and k.lernziel = v->>'lernziel'
                          and coalesce(t.teil_stamm, t.id) = schule.thema_familie((v->>'thema_id')::bigint)));   -- RD-S 2: Familie statt Thema
$function$
