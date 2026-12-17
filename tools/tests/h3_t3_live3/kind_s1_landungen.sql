CREATE OR REPLACE FUNCTION schule.kind_s1_landungen(p_l bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
  -- KIND-S1: je Etappe die GESPEICHERTEN Landungen: {"<einheit_id>": {"<lernziel>": [ … ]}}. Gespeichert ist nur die letzte Landung je Etappe
  -- (karte_stand.sitzt_am, landung_art, landung, gesetzt_am, wdh_gesetzt_am); frühere Landungen derselben Etappe gibt es in keiner Tabelle
  -- (wird nicht rekonstruiert). eigene = selbst gelandet (Regel wie ZD-S2), gesetzt = „Kann er“ gesetzt.
  select coalesce(jsonb_object_agg(q.e, q.j), '{}'::jsonb) from (
    select ks.einheit_id::text e, jsonb_object_agg(ks.lernziel, jsonb_build_array(jsonb_strip_nulls(jsonb_build_object(
             'am', ks.sitzt_am, 'tag', schule.lern_datum(p_l, ks.sitzt_am), 'art', ks.landung_art,
             'eigene', ks.gesetzt_am is null and ks.landung_art is not null and (ks.landung->>'am') is not null and (ks.landung->>'am')::timestamptz = ks.sitzt_am,
             'gesetzt_am', ks.gesetzt_am, 'wdh_gesetzt_am', ks.wdh_gesetzt_am, 'landung', ks.landung)))) j
      from schule.karte_stand ks where ks.lernender_id = p_l and ks.sitzt and ks.sitzt_am is not null
     group by ks.einheit_id) q;
$function$
