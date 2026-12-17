CREATE OR REPLACE FUNCTION schule.misch_takt(p_l bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  with f as (select count(*)::int n from schule.karte_stand k where k.lernender_id = p_l and schule.karte_faellig(k)),
  r as (select w.ziel from schule.wdh_runde w where w.lernender_id = p_l and w.tag = schule.heute_tag(p_l)),
  o as (select count(*)::int n from schule.wdh_runde_etappe x
          join schule.karte_stand k on k.lernender_id = x.lernender_id and k.einheit_id = x.einheit_id and k.lernziel = x.lernziel
         where x.lernender_id = p_l and x.tag = schule.heute_tag(p_l) and x.bearbeitet_am is null and schule.karte_faellig(k)),
  u as (select f.n faellig, case when exists (select 1 from r) then (select o.n from o) else schule.wdh_runde_groesse(p_l, f.n) end im_checkin,
               coalesce((select l.klasse from schule.lernender l where l.id = p_l), 99) <= 6 klein from f),
  s as (select u.*, u.faellig - u.im_checkin > schule.wd_regel('misch_stau_ab', 0) stau from u)
  select jsonb_build_object('stau', s.stau, 'faellig', s.faellig, 'im_checkin', s.im_checkin, 'ueberhang', greatest(s.faellig - s.im_checkin, 0),
           'jede', case when s.stau then schule.wd_regel('misch_jede_stau', 3) when s.klein then schule.wd_regel('misch_jede_bis_kl6', 6)
                        else schule.wd_regel('misch_jede', 4) end,
           'ab', case when s.stau then schule.wd_regel('misch_ab_stau', 0) else schule.wd_regel('misch_ab_gelandet', 3) end)
    from s;
$function$
