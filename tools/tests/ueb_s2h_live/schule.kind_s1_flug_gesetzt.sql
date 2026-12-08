CREATE OR REPLACE FUNCTION schule.kind_s1_flug_gesetzt(p_l bigint, p_e bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
  -- KIND-S1: wann „Kann er“ (gesetzt) bzw. „Kann er – aber wiederholen“ für einen Flug gesetzt wurde, soweit gespeichert: frühestes gesetzt_am bzw.
  -- wdh_gesetzt_am der Etappen des Flugs. Etappen, die schon vorher saßen, bekommen beim „Kann er“ kein gesetzt_am – ist keine Etappe gesetzt, null.
  select jsonb_build_object('kann_schon_am', min(ks.gesetzt_am), 'wdh_gesetzt_am', min(ks.wdh_gesetzt_am))
    from schule.karte_stand ks where ks.lernender_id = p_l and ks.einheit_id = p_e;
$function$;
