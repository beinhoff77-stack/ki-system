CREATE OR REPLACE FUNCTION schule.ueb_s2_wdh_tage(p_l bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
  -- UEB-S2: wdh_tage von UEB-S1 (unverändert) mit echtem schleifen_anzahl und schleifen[] (höchstens 20) aus schule.ueb_s2_schleifen.
  with s as materialized (select schule.ueb_s2_schleifen(p_l) v)
  select schule.ueb_s1_wdh_tage(p_l) || jsonb_build_object('schleifen_anzahl', s.v->'anzahl', 'schleifen', s.v->'liste') from s;
$function$;
