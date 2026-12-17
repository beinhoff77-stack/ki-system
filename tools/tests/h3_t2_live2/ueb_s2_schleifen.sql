CREATE OR REPLACE FUNCTION schule.ueb_s2_schleifen(p_l bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
  -- UEB-S2: Etappen in einer Schleife: für mindestens eine Wiederholung 3 oder mehr Fragen laut Zähler (richtig + falsch + tipp aus karte_stand.wdh_fragen) ODER wieder aufgegangen
  --   (geoeffnet_am gesetzt oder landung.wieder_gelandet), und NICHT abgelegt (abgelegt = gelandet, Stufe 4, kein wdh_ab/wdh_lerntage/faellig_am; eine gerade offene Etappe ist nicht abgelegt).
  --   {anzahl, liste [{einheit_id, lernziel, grund fragen|wieder_auf|beides, fragen_max}] höchstens 20, beides zuerst}. Der Zähler gilt seit WDH-R2 und wird nie zurückgesetzt.
  with s as (
    select ks.einheit_id, ks.lernziel,
           coalesce((select max(coalesce(schule.ueb_zaehler_zahl(x.value->'richtig') + schule.ueb_zaehler_zahl(x.value->'falsch') + schule.ueb_zaehler_zahl(x.value->'tipp'), 0))
                       from jsonb_each(case when jsonb_typeof(ks.wdh_fragen) = 'object' then ks.wdh_fragen else '{}'::jsonb end) x where jsonb_typeof(x.value) = 'object'), 0) fmax,
           (ks.geoeffnet_am is not null or coalesce(ks.landung->>'wieder_gelandet', 'false') = 'true') wieder
      from schule.karte_stand ks
     where ks.lernender_id = p_l and not (ks.sitzt and ks.wdh_ab is null and ks.wdh_lerntage is null and ks.faellig_am is null and ks.wdh_stufe >= 4)),
  t as (select s.*, case when s.fmax >= 3 and s.wieder then 'beides' when s.fmax >= 3 then 'fragen' else 'wieder_auf' end grund from s where s.fmax >= 3 or s.wieder)
  select jsonb_build_object('anzahl', (select count(*) from t),
           'liste', coalesce((select jsonb_agg(jsonb_build_object('einheit_id', q.einheit_id, 'lernziel', q.lernziel, 'grund', q.grund, 'fragen_max', q.fmax) order by q.o, q.einheit_id, q.lernziel)
                                from (select t.*, case t.grund when 'beides' then 0 else 1 end o from t order by case t.grund when 'beides' then 0 else 1 end, t.einheit_id, t.lernziel limit 20) q), '[]'::jsonb));
$function$
