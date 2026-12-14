-- Nachbau-Ergaenzung (lokales PostgreSQL, NICHTS davon laeuft auf der echten Datenbank): die Reisekarte.
-- ECHTER Funktionstext schule.reise_karte(bigint) (pg_get_functiondef der echten Datenbank, 14.12.2026, nur SELECT; keine Namen, keine Lern- oder Kinderdaten, keine Schluessel).
-- Der Test vergleicht md5(pg_get_functiondef) mit dem Wert der echten Datenbank (eb7a1063a13a9eece37d67e16bedaa70).
-- STAND-INS (nicht echt): die Hilfsfunktionen und Tabellen des Kontinente-Teils (leer: keine Kontinente, keine Fluege), damit der Antarktis-Teil (reise_station, reise_station_expedition, expedition) mit dem echten Text laeuft.
set search_path = '';
create table schule.kontinent (id bigint primary key, schluessel text, titel text, zusatz boolean, reihenfolge int);
create table schule.reise_kontinent (kontinent_id bigint, reise text, reihenfolge int);
create table schule.reise_quelle (schluessel text, was text, quelle text, lizenz text, link text);
create function schule.rk_d_basis(p_l bigint) returns jsonb language sql stable set search_path to '' as $$ select '{}'::jsonb $$;
create function schule.nachbessern(p_l bigint) returns jsonb language sql stable set search_path to '' as $$ select '{}'::jsonb $$;
create function schule.nachbessern_start(p_k jsonb, p_n jsonb) returns jsonb language sql stable set search_path to '' as $$ select null::jsonb $$;

CREATE OR REPLACE FUNCTION schule.reise_karte(p_l bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
declare v_gr text := schule.kind_gruppe(p_l); v_kont jsonb := '[]'; v_fl jsonb; v_st jsonb; v_k record; v_f record; v_s record;
  v_e bigint; v_pf text[]; v_stufe jsonb; v_stand text; v_pfl boolean; v_zus boolean; v_platz int; v_golden boolean; v_stempel timestamptz;
  v_n int; v_gesch int; v_nzus int; v_start jsonb; v_rang int; v_best int := 2147483647; v_offen jsonb; v_zp boolean; -- ZP-S
  v_rk jsonb; v_rk_vf jsonb; v_rk_ab int; v_rk_gr text; v_rk_fort boolean; -- RK-D
begin
  v_rk := schule.rk_d_basis(p_l); -- RK-D
  for v_k in select k.id, k.schluessel, k.titel, k.zusatz, k.reihenfolge, rk.reise
               from schule.kontinent k join schule.reise_kontinent rk on rk.kontinent_id = k.id order by rk.reihenfolge, k.id loop
    v_fl := '[]'; v_n := 0; v_gesch := 0; v_nzus := 0;
    for v_f in select l.*, t.unterthema titel, t.untertitel, t.teil_nr, t.teil_von, t.teil_stamm, coalesce(v_gr = any(t.zusatz), false) zus,
                      (select bt.reihenfolge from schule.block_thema bt where bt.thema_id = l.thema_id order by bt.block_id limit 1) bt_folge
                 from schule.reise_land l join schule.thema t on t.id = l.thema_id
                where l.art = 'flug' and l.kontinent_id = v_k.id and schule.thema_einheit(l.thema_id) is not null
                order by l.reihenfolge, l.id loop
      v_e := schule.thema_einheit(v_f.thema_id);
      v_pf := schule.pflicht_lernziele(p_l, v_e);
      v_stufe := schule.thema_stufe(p_l, v_f.thema_id); v_zp := coalesce((v_stufe->>'zusatz_eingeplant')::boolean, false); -- ZP-S
      select min(r.position) into v_platz from schule.route r join schule.block_thema bt on bt.block_id = r.block_id and bt.thema_id = v_f.thema_id
       where r.lernender_id = p_l and r.art = 'normal' and r.status <> 'entfernt' and not (v_f.thema_id = any(coalesce(r.ausgelassen, '{}')));
      select fe.am into v_stempel from schule.flug_erstabschluss fe where fe.lernender_id = p_l and fe.einheit_id = v_e;
      v_golden := (v_stufe->>'etappen')::int > 0 and (v_stufe->>'sicher')::int = (v_stufe->>'etappen')::int;
      v_rk_vf := coalesce(v_rk->'visum'->(v_f.thema_id::text), '[]'::jsonb); -- RK-D
      v_rk_ab := (v_rk->'lage_flug'->>(v_f.thema_id::text))::int;
      v_rk_fort := v_stempel is not null or coalesce(v_golden, false) or v_stufe->>'gesetzt' is not null or coalesce(v_stufe->>'stufe', '') in ('dran', 'wiederholung', 'komplett');
      v_rk_gr := case when not v_rk_fort and jsonb_array_length(v_rk_vf) > 0 then 'visum'
                      when not v_rk_fort and not coalesce((v_stufe->>'im_plan')::boolean, false) and v_rk_ab > (v_rk->>'klasse')::int then 'klasse' end;
      v_st := '[]'; v_offen := null;
      for v_s in select s.name, s.breite, s.laenge, s.geonames_id, s.lernziel, et.nr, et.titel, ks
                   from schule.reise_stadt s
                   join (select x->>'lernziel' lz, x->>'titel' titel, o::int nr from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]')) with ordinality q(x, o)
                          where e.id = v_e) et on et.lz = s.lernziel
                   left join schule.karte_stand ks on ks.lernender_id = p_l and ks.einheit_id = v_e and ks.lernziel = s.lernziel
                  where s.art = 'etappe' and s.thema_id = v_f.thema_id order by et.nr loop
        v_stand := schule.reise_etappe_stand(v_s.ks);
        v_pfl := v_pf is null or v_s.lernziel = any(v_pf);
        v_st := v_st || (jsonb_build_object('nr', v_s.nr, 'name', v_s.name, 'breite', v_s.breite, 'laenge', v_s.laenge,
                                           'lernziel', v_s.lernziel, 'titel', v_s.titel, 'pflicht', v_pfl, 'stand', v_stand)
                                    || case when v_zp then jsonb_build_object('zaehlt', true) else '{}'::jsonb end -- ZP-S
                                    || jsonb_build_object('gesperrt', v_rk_gr is not null and v_stand = 'offen', 'gesperrt_grund', case when v_stand = 'offen' then v_rk_gr end,
                                         'ab_klasse', v_rk_ab, 'abgelegt', v_rk->'abgelegt' ? ('etappe:' || v_e || ':' || v_s.lernziel),
                                         'abgelegt_am', v_rk->'abgelegt'->>('etappe:' || v_e || ':' || v_s.lernziel))); -- RK-D
        if v_stand not in ('gelandet', 'sicher') and (v_offen is null or (v_pfl and not (v_offen->>'pflicht')::boolean)) then
          v_offen := jsonb_build_object('nr', v_s.nr, 'name', v_s.name, 'lernziel', v_s.lernziel, 'pflicht', v_pfl);
        end if;
      end loop;
      -- nächster Start: zuerst ein Flug „dran“, sonst der nächste „kommt“ im Plan; je nach Platz im Plan, dann Reihenfolge im Ort
      v_rang := case v_stufe->>'stufe' when 'dran' then 0 when 'kommt' then 1000000 end;
      if v_rang is not null and not v_f.zus then
        v_rang := v_rang + coalesce(v_platz, 99999) * 10 + coalesce(v_f.bt_folge, 9);
        if v_rang < v_best then
          v_best := v_rang;
          v_start := jsonb_build_object('thema_id', v_f.thema_id, 'kontinent_id', v_k.id, 'land', v_f.name, 'iso', v_f.iso, 'titel', v_f.titel,
                       'grund', v_stufe->>'stufe', 'stadt', coalesce(v_offen, (v_st->0) - array['breite', 'laenge', 'titel', 'stand', 'gesperrt', 'gesperrt_grund', 'ab_klasse', 'abgelegt', 'abgelegt_am']) /* RK-D: bisheriges Feldset */,
                       'staedte', jsonb_array_length(v_st));
        end if;
      end if;
      if v_f.zus then v_nzus := v_nzus + 1; else
        v_n := v_n + 1;
        if v_stufe->>'stufe' in ('komplett', 'wiederholung') then v_gesch := v_gesch + 1; end if;
      end if;
      v_fl := v_fl || jsonb_build_object(
        'thema_id', v_f.thema_id, 'flug', v_f.flug_schluessel, 'titel', v_f.titel, 'untertitel', v_f.untertitel,
        'teil', v_f.teil_nr, 'teil_von', v_f.teil_von, 'teil_stamm', v_f.teil_stamm,
        'land', v_f.name, 'iso', v_f.iso, 'region', v_f.region,
        'mitte', jsonb_build_object('breite', v_f.mitte_breite, 'laenge', v_f.mitte_laenge),
        'hauptstadt', jsonb_build_object('name', v_f.hauptstadt_name, 'breite', v_f.hauptstadt_breite, 'laenge', v_f.hauptstadt_laenge),
        'hauptort', v_f.hauptort,
        'kurzflug', v_f.kurzflug, 'insel_ausnahme', v_f.insel_ausnahme, 'nachbarteil', v_f.nachbarteil,
        'stufe', v_stufe->>'stufe', 'zeichen', v_stufe->>'zeichen', 'gesetzt', v_stufe->>'gesetzt',
        'stempel', v_stempel is not null, 'stempel_am', v_stempel, 'golden', v_golden, 'test_offen', coalesce((v_stufe->>'test_offen')::boolean, false), /* KIND-S1 */
        'kann_schon_am', schule.kind_s1_flug_gesetzt(p_l, v_e)->'kann_schon_am', 'wdh_gesetzt_am', schule.kind_s1_flug_gesetzt(p_l, v_e)->'wdh_gesetzt_am',
        'im_plan', (v_stufe->>'im_plan')::boolean, 'plan_platz', v_platz, 'zusatz', v_f.zus, 'zusatz_eingeplant', v_zp, 'zusatz_geschafft', coalesce((v_stufe->>'zusatz_geschafft')::boolean, false), -- ZP-S
       
        'etappen', (v_stufe->>'etappen')::int, 'gelandet', (v_stufe->>'gelandet')::int, 'sicher', (v_stufe->>'sicher')::int,
        'staedte', v_st,
        'gesperrt', v_rk_gr is not null, 'gesperrt_grund', v_rk_gr, 'ab_klasse', v_rk_ab, 'visum_fehlt', v_rk_vf, 'abgelegt', v_rk->'abgelegt' ? ('flug:' || v_f.thema_id)); -- RK-D
    end loop;
    v_kont := v_kont || jsonb_build_object('id', v_k.id, 'schluessel', v_k.schluessel, 'themengebiet', v_k.titel, 'reise', v_k.reise, 'zusatz', v_k.zusatz,
                          'laender', v_n, 'geschafft', v_gesch, 'zusatz_laender', v_nzus, 'fluege', v_fl);
  end loop;
  return jsonb_build_object('gruppe', v_gr, 'kontinente', v_kont, 'naechster_start', coalesce(schule.nachbessern_start(v_kont, schule.nachbessern(p_l)), v_start), 'nachbessern', schule.nachbessern(p_l), /* NB-S */
    'antarktis', jsonb_build_object('stationen', (select coalesce(jsonb_agg(jsonb_build_object('name', st.name, 'betreiber', st.betreiber, 'breite', st.breite, 'laenge', st.laenge,
                                     'expeditionen', (select jsonb_agg(x.schluessel order by x.schluessel) from schule.reise_station_expedition se join schule.expedition x on x.id = se.expedition_id
                                                       where se.station_id = st.id)) order by st.name), '[]') from schule.reise_station st)),
    'quellen', (select coalesce(jsonb_agg(jsonb_build_object('was', q.was, 'quelle', q.quelle, 'lizenz', q.lizenz, 'link', q.link) order by q.schluessel), '[]') from schule.reise_quelle q));
end $function$;
