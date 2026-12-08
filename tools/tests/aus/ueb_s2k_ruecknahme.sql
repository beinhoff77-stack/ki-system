-- STATUS: vorbereitet, NICHT zur Einspielung freigegeben. Betrifft die Kind-Ansicht (reise_karte) und den zentralen Regelleser (wd_regel). Auslöser wären nur von Hand geschriebene unbrauchbare Werte
-- in einheit.inhalt, thema.klasse_fest bzw. schule.regel (heute gibt es keinen, laut SELECT-Vergleich). Erst nach ausdrücklicher Freigabe durch den Projektleiter einspielen.
-- UEB-S2K RÜCKNAHME – die sechs Funktionen zurück im bisherigen (live) Wortlaut (md5(prosrc) NEU -> ALT, siehe ueb_s2k_einspielen.sql).
-- Erzeugt von tools/tests/ueb_s2k_einspielen.py. Bleiben (kein DROP): schule.ueb_ganz, schule.ueb_zaehler_zahl, schule.ueb_zeit – danach ungenutzt. Unabhängig von UEB-S3.
-- Weiche je Funktion: NEU -> zurück; ALT -> nichts; sonst Abbruch ohne Änderung. Eine do-Anweisung, lock_timeout 3 s. Kein DROP, kein DELETE.
do $ub2kr$
declare fehler text[] := '{}'; zs text; n_z int := 0;
begin
  perform set_config('lock_timeout', '3s', true);
  zs := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.reise_karte(bigint)'));
  if zs is null then fehler := fehler || text 'schule.reise_karte(bigint) fehlt'; elsif zs not in ('d184a52c555000f4cb02938057711108', 'd7a3435adbf84012d047132fb66fe50a') then fehler := fehler || text 'schule.reise_karte(bigint) weder im UEB-S2K- noch im UEB-S2-Stand'; end if;
  zs := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.rk_d_basis(bigint)'));
  if zs is null then fehler := fehler || text 'schule.rk_d_basis(bigint) fehlt'; elsif zs not in ('78e8b1bf137e02c19c71611f82cbb5c5', '3508f92d73c60ec404f339692b80c65b') then fehler := fehler || text 'schule.rk_d_basis(bigint) weder im UEB-S2K- noch im UEB-S2-Stand'; end if;
  zs := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.nachbessern(bigint)'));
  if zs is null then fehler := fehler || text 'schule.nachbessern(bigint) fehlt'; elsif zs not in ('23cb3b644299bd6fdf2fd272272cd457', 'ade8c7fa67ad1d49bc4270ecdde6ee89') then fehler := fehler || text 'schule.nachbessern(bigint) weder im UEB-S2K- noch im UEB-S2-Stand'; end if;
  zs := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.etappen_alle(bigint)'));
  if zs is null then fehler := fehler || text 'schule.etappen_alle(bigint) fehlt'; elsif zs not in ('95833c2b87553eb04bfece721d2d470c', 'bdef056786b316314e622e99ef1fe92a') then fehler := fehler || text 'schule.etappen_alle(bigint) weder im UEB-S2K- noch im UEB-S2-Stand'; end if;
  zs := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.stufe_etappen(bigint, bigint)'));
  if zs is null then fehler := fehler || text 'schule.stufe_etappen(bigint, bigint) fehlt'; elsif zs not in ('2d54ec0a422780bdb2573020ac23880e', 'fcf2e8e6eaca11f593c8b76f934e3c66') then fehler := fehler || text 'schule.stufe_etappen(bigint, bigint) weder im UEB-S2K- noch im UEB-S2-Stand'; end if;
  zs := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.wd_regel(text, integer)'));
  if zs is null then fehler := fehler || text 'schule.wd_regel(text, integer) fehlt'; elsif zs not in ('b2d44c0c13fcdc65e88fec2d60ed4d8c', 'b2e045da0269f7c06d0c89e96fea1dcf') then fehler := fehler || text 'schule.wd_regel(text, integer) weder im UEB-S2K- noch im UEB-S2-Stand'; end if;
  if cardinality(fehler) > 0 then raise exception 'UEB-S2K RÜCKNAHME ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.reise_karte(bigint)')) = 'd184a52c555000f4cb02938057711108' then
    execute $ux$CREATE OR REPLACE FUNCTION schule.reise_karte(p_l bigint)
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
end $function$
$ux$;
    n_z := n_z + 1;
  end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.reise_karte(bigint)')) <> 'd7a3435adbf84012d047132fb66fe50a' then raise exception 'UEB-S2K RÜCKNAHME ABBRUCH – nichts geändert: schule.reise_karte(bigint) nicht zurückgestellt'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.rk_d_basis(bigint)')) = '78e8b1bf137e02c19c71611f82cbb5c5' then
    execute $ux$CREATE OR REPLACE FUNCTION schule.rk_d_basis(p_l bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
AS $function$
declare v_sa text; v_kl int; v_gr text; v_plus int; v_t bigint[]; v_visum jsonb; v_lage_f jsonb; v_abg jsonb;
begin
  select coalesce(l.schulart, 'gym_by'), l.klasse, schule.kind_gruppe(l.id) into v_sa, v_kl, v_gr from schule.lernender l where l.id = p_l;
  v_plus := case when v_sa = 'ib_myp' then 5 else 0 end;
  select coalesce(array_agg(distinct rl.thema_id), '{}') into v_t from schule.reise_land rl where rl.art = 'flug' and rl.thema_id is not null;
  -- Visum je Thema: fehlende Voraussetzungs-Orte (wie schule.reiseoptionen)
  select coalesce(jsonb_object_agg(x.thema_id::text, x.fehlt), '{}'::jsonb) into v_visum from (
    select t.thema_id, jsonb_agg(distinct jsonb_build_object('block_id', bb.id, 'ort', bb.titel, 'kontinent', kk.titel)) fehlt
      from unnest(v_t) t(thema_id) join schule.block_thema bt on bt.thema_id = t.thema_id
      join schule.v_ort_visum v on v.ort_id = bt.block_id and v.gruppe = v_gr
      join schule.block bb on bb.id = v.braucht_ort_id left join schule.kontinent kk on kk.id = bb.kontinent_id
     where not exists (select 1 from schule.route r where r.lernender_id = p_l and r.block_id = v.braucht_ort_id and (r.status = 'fertig' or r.kann_schon))
       and not exists (select 1 from schule.visum_uebergang u where u.lernender_id = p_l and u.block_id = v.braucht_ort_id)
     group by t.thema_id) x;
  -- Klasse je Flug: Klasse des Themas in der Schulart des Kindes (dieselbe Quelle wie schule.thema_jahrgang, hier für alle Flüge auf einmal;
  -- feste Klasse thema.klasse_fest geht vor; IB: MYP-Jahr + 5)
  select coalesce(jsonb_object_agg(t.id::text, coalesce((t.klasse_fest->>v_sa)::int, j.jahr) + v_plus) filter (where coalesce((t.klasse_fest->>v_sa)::int, j.jahr) is not null), '{}'::jsonb)
    into v_lage_f
    from schule.thema t
    left join (select z.thema_id, min(q.jahr_von)::int jahr from schule.zuordnung z join schule.eintrag e on e.id = z.eintrag_id join schule.quelle q on q.id = e.quelle_id
                where z.thema_id = any(v_t) and q.aktiv and q.rolle = 'basis' and not e.archiviert and q.schulart = v_sa group by z.thema_id) j on j.thema_id = t.id
   where t.id = any(v_t);

  -- abgelegt (Etappen und Flüge)
  select coalesce(jsonb_object_agg(a.bezug, a.am), '{}'::jsonb) into v_abg from schule.abgelegt a where a.lernender_id = p_l and a.art in ('etappe', 'flug');
  return jsonb_build_object('klasse', v_kl, 'visum', v_visum, 'lage_flug', v_lage_f, 'abgelegt', v_abg);
end $function$
$ux$;
    n_z := n_z + 1;
  end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.rk_d_basis(bigint)')) <> '3508f92d73c60ec404f339692b80c65b' then raise exception 'UEB-S2K RÜCKNAHME ABBRUCH – nichts geändert: schule.rk_d_basis(bigint) nicht zurückgestellt'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.nachbessern(bigint)')) = '23cb3b644299bd6fdf2fd272272cd457' then
    execute $ux$CREATE OR REPLACE FUNCTION schule.nachbessern(p_l bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce(jsonb_agg(jsonb_build_object(
           'thema_id', e.thema_id, 'titel', t.unterthema, 'einheit_id', k.einheit_id, 'block_id', e.block_id, 'stadt', b.stadt,
           'lernziel', k.lernziel, 'etappe_nr', et.nr, 'etappe', et.titel,
           'pflicht', pf.l is null or k.lernziel = any(pf.l),
           'wieder_offen_seit', coalesce(k.geoeffnet_am, k.zuletzt),
           'folge', least(coalesce(k.folge, 0), n.noetig), 'folge_noetig', n.noetig, 'noch', greatest(n.noetig - coalesce(k.folge, 0), 0),
           'ort_fertig', exists (select 1 from schule.route r where r.lernender_id = p_l and r.block_id = e.block_id and r.art = 'normal' and r.status = 'fertig'),
           'gesetzt', case when schule.thema_kann_schon(p_l, e.thema_id) then 'komplett' when schule.thema_kann_wdh(p_l, e.thema_id) then 'wiederholen'
                           when k.gesetzt_am is not null then 'etappe' end)
           order by coalesce(k.geoeffnet_am, k.zuletzt), e.thema_id, et.nr), '[]'::jsonb)
    from schule.karte_stand k
    join schule.einheit e on e.id = k.einheit_id and e.id = schule.thema_einheit(e.thema_id)
    join schule.thema t on t.id = e.thema_id
    left join schule.block b on b.id = e.block_id
    cross join lateral (select x->>'titel' titel, o::int nr from jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality q(x, o)
                         where x->>'lernziel' = k.lernziel limit 1) et
    cross join lateral (select schule.nachbessern_folge_noetig(k.einheit_id, k.lernziel) noetig) n -- NB-S2: gemeinsame Quelle mit karte_buchen
    cross join lateral (select schule.pflicht_lernziele(p_l, k.einheit_id) l) pf
   where k.lernender_id = p_l and not k.sitzt and k.sitzt_am is not null;
$function$
$ux$;
    n_z := n_z + 1;
  end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.nachbessern(bigint)')) <> 'ade8c7fa67ad1d49bc4270ecdde6ee89' then raise exception 'UEB-S2K RÜCKNAHME ABBRUCH – nichts geändert: schule.nachbessern(bigint) nicht zurückgestellt'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.etappen_alle(bigint)')) = '95833c2b87553eb04bfece721d2d470c' then
    execute $ux$CREATE OR REPLACE FUNCTION schule.etappen_alle(p_e bigint)
 RETURNS text[]
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$ select array(select x->>'lernziel' from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) x where e.id = p_e) $function$
$ux$;
    n_z := n_z + 1;
  end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.etappen_alle(bigint)')) <> 'bdef056786b316314e622e99ef1fe92a' then raise exception 'UEB-S2K RÜCKNAHME ABBRUCH – nichts geändert: schule.etappen_alle(bigint) nicht zurückgestellt'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.stufe_etappen(bigint, bigint)')) = '2d54ec0a422780bdb2573020ac23880e' then
    execute $ux$CREATE OR REPLACE FUNCTION schule.stufe_etappen(p_l bigint, p_e bigint)
 RETURNS text[]
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
AS $function$
declare v_kat text[]; v_pf text[];
begin
  v_kat := array(select x->>'lernziel' from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) x where e.id = p_e);
  v_pf := schule.pflicht_lernziele(p_l, p_e);
  if v_pf is null then return v_kat; end if;                                          -- keine Liste festgelegt: alle Etappen
  return array(select x from unnest(v_kat) x where x = any(v_pf));                    -- A2: ausdrücklich leer → keine (Kür zählt nicht)
end $function$
$ux$;
    n_z := n_z + 1;
  end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.stufe_etappen(bigint, bigint)')) <> 'fcf2e8e6eaca11f593c8b76f934e3c66' then raise exception 'UEB-S2K RÜCKNAHME ABBRUCH – nichts geändert: schule.stufe_etappen(bigint, bigint) nicht zurückgestellt'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.wd_regel(text, integer)')) = 'b2d44c0c13fcdc65e88fec2d60ed4d8c' then
    execute $ux$CREATE OR REPLACE FUNCTION schule.wd_regel(p text, p_std integer)
 RETURNS integer
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce((select case when jsonb_typeof(r.wert) = 'number' and (r.wert #>> '{}')::numeric = trunc((r.wert #>> '{}')::numeric)
                          then (r.wert #>> '{}')::numeric::int else (r.wert #>> '{}')::int end
                    from schule.regel r where r.schluessel = p), p_std);
$function$
$ux$;
    n_z := n_z + 1;
  end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.wd_regel(text, integer)')) <> 'b2e045da0269f7c06d0c89e96fea1dcf' then raise exception 'UEB-S2K RÜCKNAHME ABBRUCH – nichts geändert: schule.wd_regel(text, integer) nicht zurückgestellt'; end if;
  raise notice 'UEB-S2K Rücknahme: % Funktionen zurückgestellt (0 = war schon zurückgenommen)', n_z;
end $ub2kr$;
