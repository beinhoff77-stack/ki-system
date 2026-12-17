CREATE OR REPLACE FUNCTION schule.cockpit_s3_flug(p_l bigint, p_e bigint, p_thema bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
-- COCKPIT-S3: Stand eines Flugs. Eine Wahrheit mit Reisekarte und Lehrplan-Matrix: schule.thema_stufe (Stufe, Etappen, gelandet, test_offen);
-- fertig = Stufe komplett oder wiederholung (wie schule.lehrplan_schuljahr/SJ-S). fertig_am = Stempel (schule.flug_erstabschluss, wie reise_karte),
-- sonst „Kann er“-Datum (schule.kind_s1_flug_gesetzt, KIND-S1), sonst null. null, wenn der Flug nicht die Einheit seines Themas ist.
-- Fortschritt = gelandet von etappen_gesamt (keine Etappennummer: freie Reihenfolge, Setzen, Wiederöffnen; Gegenprüfung 1400).
declare v_st jsonb; v_fertig boolean; v_test boolean; v_n int; v_g int; v_am timestamptz; v_q text; v_ges jsonb;
begin
  if p_thema is null or schule.thema_einheit(p_thema) is distinct from p_e then return null; end if;
  v_st := schule.thema_stufe(p_l, p_thema);
  v_n := coalesce((v_st->>'etappen')::int, 0); v_g := coalesce((v_st->>'gelandet')::int, 0);
  v_fertig := coalesce(v_st->>'stufe' in ('komplett', 'wiederholung'), false);
  v_test := not v_fertig and coalesce((v_st->>'test_offen')::boolean, false);
  if v_fertig then
    select fe.am into v_am from schule.flug_erstabschluss fe where fe.lernender_id = p_l and fe.einheit_id = p_e;
    if v_am is not null then v_q := 'flugtest';
    else
      v_ges := schule.kind_s1_flug_gesetzt(p_l, p_e);
      v_am := coalesce((v_ges->>'kann_schon_am')::timestamptz, (v_ges->>'wdh_gesetzt_am')::timestamptz);
      if v_am is not null then v_q := 'gesetzt'; end if;
    end if;
  end if;
  return jsonb_build_object('art', case when v_fertig then 'fertig' when v_test then 'flugtest_offen' else 'bei_etappe' end,
    'etappen_gesamt', v_n, 'gelandet', v_g, 'stufe', v_st->>'stufe',
    'fertig_am', case when v_am is not null then schule.lern_datum(p_l, v_am) end, 'fertig_quelle', v_q);
end $function$
