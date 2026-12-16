CREATE OR REPLACE FUNCTION schule.loesung_sicht(a schule.aufgabe)
 RETURNS jsonb
 LANGUAGE sql
 IMMUTABLE
 SET search_path TO ''
AS $function$
  select case when a.antworttyp = 'bedingung'
    then jsonb_build_object('beispiel', a.loesung->'beispiel',
                            'bedingungen', coalesce((select jsonb_agg(b->>'name' order by o) from jsonb_array_elements(a.loesung->'bedingungen') with ordinality t(b, o)), '[]'::jsonb))
    else a.loesung end
$function$
