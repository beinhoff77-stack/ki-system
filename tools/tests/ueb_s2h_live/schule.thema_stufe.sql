CREATE OR REPLACE FUNCTION schule.thema_stufe(p_l bigint, p_thema bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
AS $function$
declare v_e bigint := schule.thema_einheit(p_thema); v_r schule.route; v_n int := 0; v_gel int := 0; v_sich int := 0; v_beg int := 0; v_wo int := 0;
  v_wmin int; v_bis int; v_rr boolean; v_test boolean := false; v_ges text; v_implan boolean; v_stufe text; v_et text[]; -- LZ-S
  v_zp boolean := false; -- ZP-S
begin
  select r.* into v_r from schule.route r join schule.block_thema bt on bt.block_id = r.block_id and bt.thema_id = p_thema
   where r.lernender_id = p_l and r.art = 'normal' and r.status <> 'entfernt' order by r.id limit 1;
  v_implan := v_r.id is not null and not (p_thema = any(v_r.ausgelassen));
  v_ges := case when schule.thema_kann_schon(p_l, p_thema) then 'komplett' when schule.thema_kann_wdh(p_l, p_thema) then 'wiederholen' end;
  if v_e is not null then
    v_zp := schule.zusatz_eingeplant(p_l, p_thema);   -- ZP-S: eingeplanter Zusatz zählt über alle Etappen
    v_et := case when v_zp then schule.etappen_alle(v_e) else schule.stufe_etappen(p_l, v_e) end; v_n := cardinality(v_et); -- TL-S 6: Etappen der Regel (LZ-S: einmal)
    select count(*) filter (where k.sitzt), count(*) filter (where schule.karte_sicher(k)),
           count(*) filter (where k.sitzt or k.sitzt_am is not null or coalesce(k.richtig, 0) + coalesce(k.falsch, 0) > 0),
           count(*) filter (where not k.sitzt and k.sitzt_am is not null), min(k.wdh_stufe) filter (where k.sitzt), min(schule.karte_wdh_in(k)) filter (where k.sitzt)
      into v_gel, v_sich, v_beg, v_wo, v_wmin, v_bis
      from schule.karte_stand k
     where k.lernender_id = p_l and k.einheit_id = v_e
       and k.lernziel = any(v_et); -- TL-S 6 (LZ-S)
    if v_ges is null then
      v_test := exists (select 1 from schule.testsitzung t where t.lernender_id = p_l and t.einheit_id = v_e and t.status = 'laeuft')
             or exists (select 1 from schule.lernziel_stand s where s.lernender_id = p_l and s.einheit_id = v_e and s.pflicht /* TL-S: nur Pflicht */ and s.status = 'fehler')
             or (v_n > 0 and v_gel = v_n and coalesce(cardinality(schule.pflicht_lernziele(p_l, v_e)), 1) > 0 /* TL-S: ohne Pflicht kein Zwangstest */ and (not exists (select 1 from schule.testsitzung t where t.lernender_id = p_l and t.einheit_id = v_e and t.art = 'blocktest' and t.status = 'abgeschlossen')
                                                 or exists (select 1 from schule.lernziel_stand s where s.lernender_id = p_l and s.einheit_id = v_e and s.pflicht and s.status = 'offen'))); -- I-5: offener Nachtragstest
    end if;
  end if;
  v_rr := exists (select 1 from schule.route r join schule.block_thema bt on bt.block_id = r.block_id and bt.thema_id = p_thema
                   where r.lernender_id = p_l and r.art = 'rueckreise' and r.status not in ('fertig', 'entfernt'));
  v_stufe := case
    when v_ges = 'komplett' then 'komplett'
    when v_wo > 0 or v_rr then 'dran'
    when v_n > 0 and v_sich = v_n then 'komplett'
    when v_test then 'dran'
    when v_ges = 'wiederholen' or (v_n > 0 and v_gel = v_n) then 'wiederholung'
    when v_beg > 0 then 'dran'
    when v_implan then 'kommt'
    else 'nicht_im_plan' end;
  return jsonb_build_object('stufe', v_stufe,
    'zeichen', case v_stufe when 'komplett' then '◉' when 'wiederholung' then '↻' when 'dran' then '▶' when 'kommt' then '○' else '+' end,
    'gesetzt', v_ges, 'im_plan', v_implan, 'etappen', v_n, 'begonnen', v_beg, 'gelandet', v_gel, 'sicher', v_sich, 'wieder_offen', v_wo,
    'wdh_stufe_min', v_wmin, 'wdh_nr', case when v_wmin is null then null else least(v_wmin + 1, 5) end, 'naechste_in', v_bis,
    'hinweis', case when v_ges = 'komplett' and v_wo > 0 then 'rueckfall' end, 'rueckreise', v_rr, 'test_offen', v_test, 'ohne_test', v_ges = 'wiederholen')
    || case when v_zp then jsonb_build_object('zusatz', true, 'zusatz_eingeplant', true,
         'zusatz_geschafft', exists (select 1 from schule.zusatz_geschafft z where z.lernender_id = p_l and z.thema_id = p_thema)) else '{}'::jsonb end; -- ZP-S
end $function$;
