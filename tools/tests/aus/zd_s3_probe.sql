-- ZD-S3 „Zieldatum mit festem Grundtempo“ (Probelauf – rollt am Ende ALLES zurück).
-- >>> ZUERST: die zwei Konstanten c_bedingungen_md5_ziel_1/_2 (erste Zeilen nach „declare“) müssen die Fingerabdrücke der belegten Ziele tragen
--     (select id, lernender_id, md5(bedingungen::text) from schule.ziel where id in (1, 2) order by id;). Mit Platzhalter bricht das Paket sofort ab.
-- >>> REIHENFOLGE: App 0.99.3 zuerst live, dann ZD-S3. Die ausgelieferte 0.99.2 zeigt nach ZD-S3 das Grundtempo-Prognosedatum und liest daneben das
--     gemessene Tempo als „zurzeit“; erst 0.99.3 unterscheidet über prognose_art = 'grundtempo'.
-- Erzeugt von tools/tests/zd_s3_einspielen.py – nicht von Hand ändern. Test: tools/tests/zd_s3_test.py. Schnittstelle: inhalte/plan/zd-s3-schnittstelle.md.
-- Voraussetzung: ZD-S2 (20261215_zd_s2_start_tag.sql) eingespielt. WAS:
--   schule.ziel: neue Spalten grund_tempo (numeric, Etappen je Lerntag), grund_offen (int), grund_lerntage (numeric), grund_tag (date) – einmal bestimmt beim Setzen
--     (neues Ziel, neu_zaehlen, anderes Zieldatum, andere Bedingungen, andere Lerntage je Woche). Vorhandene Ziele: belegte Anfangsdaten, gebunden an
--     Ziel-ID/Kind-ID 1/1 und 2/2 und an den Fingerabdruck ihrer Bedingungen; sonst Abbruch.
--   schule.ziel_rechnen_aus(bigint, schule.ziel, jsonb, timestamp with time zone, text): Hauptfelder (prognose_datum, tage_abstand, lage, grund, tempo) aus dem Grundtempo: noch nötige Lerntage = offen ÷ Grundtempo,
--     Prognose = der entsprechende Tag ohne Pause ab heute; keine Anlaufzeit. Neu: prognose_art 'grundtempo', grundtempo, lerntage_noetig, prognosen.grundtempo (mit tempo_seit_start);
--     tempo bleibt das gemessene Tempo (wie bisher). Zieldatum vorbei und nicht erreicht: immer hinterher (zieldatum_vorbei), auch ohne Grundtempo/Datum.
--   api.schule_ziel_setzen(text, jsonb): Grundtempo bestimmen und speichern (Antwort: grund_neu).  api.schule_ziel_vorschau(text, jsonb): dieselbe Regel, schreibt nichts.  api.schule_ziel_lesen(text, jsonb): Verlauf mit Grundtempo.
-- Geändert (prosrc-md5 alt -> neu; neu -> nichts; sonst Abbruch):
--   schule.ziel_rechnen_aus(bigint, schule.ziel, jsonb, timestamp with time zone, text)  3b8c275fba7d7ab598ec3d699505879b -> 2582b7466dbadd14f091b31371476b70
--   api.schule_ziel_setzen(text, jsonb)  fe12ccf1de593abd64e3a3caaf905c89 -> bbf3d6cba9ffe16e29cc9fd91ee17fa5
--   api.schule_ziel_vorschau(text, jsonb)  ba2aa129dff2da250ac44e701fcbeed7 -> 2e58ebacf3cc19d663ac4ee93f69664e
--   api.schule_ziel_lesen(text, jsonb)  aa58c0ec52169d20aeff0315f816b6ee -> f58125aaf88e8b895d3b8bab9d2616f9
-- Kein DROP, kein DELETE, keine Änderung an tempo_art (Prüfregel bleibt). Eine do-Anweisung = eine Transaktion; lock_timeout 3 s, statement_timeout 120 s.
do $zd3$
declare
  c_bedingungen_md5_ziel_1 constant text := '3c39dc9161dc5029369b8719b670236e';   -- Ziel-ID 1 / Kind-ID 1: md5(bedingungen::text)
  c_bedingungen_md5_ziel_2 constant text := 'a7974eec0bade6b60d996927148fd1e5';   -- Ziel-ID 2 / Kind-ID 2: md5(bedingungen::text)
  m_alt_0 constant text := '3b8c275fba7d7ab598ec3d699505879b'; m_neu_0 constant text := '2582b7466dbadd14f091b31371476b70';
  m_alt_1 constant text := 'fe12ccf1de593abd64e3a3caaf905c89'; m_neu_1 constant text := 'bbf3d6cba9ffe16e29cc9fd91ee17fa5';
  m_alt_2 constant text := 'ba2aa129dff2da250ac44e701fcbeed7'; m_neu_2 constant text := '2e58ebacf3cc19d663ac4ee93f69664e';
  m_alt_3 constant text := 'aa58c0ec52169d20aeff0315f816b6ee'; m_neu_3 constant text := 'f58125aaf88e8b895d3b8bab9d2616f9';
  fehler text[] := '{}'; z_f text[] := '{}'; z_sp text; d text; r record; n_neu int; n_alt int; n_z int := 0; n_nach int := 0; v_a jsonb; v_l bigint; v_kurz text := '';
  v_vorher jsonb; v_nachher jsonb; v_zeit timestamptz; v_off int; v_fr int;
begin
  if c_bedingungen_md5_ziel_1 !~ '^[0-9a-f]{32}$' then
    raise exception 'ZD-S3 ABBRUCH – nichts geändert: Fingerabdruck der Bedingungen für Ziel 1 / Kind 1 fehlt (Konstante c_bedingungen_md5_ziel_1 = %). Bitte eintragen: select id, lernender_id, md5(bedingungen::text) from schule.ziel where id in (1, 2) order by id;', c_bedingungen_md5_ziel_1; end if;
  if c_bedingungen_md5_ziel_2 !~ '^[0-9a-f]{32}$' then
    raise exception 'ZD-S3 ABBRUCH – nichts geändert: Fingerabdruck der Bedingungen für Ziel 2 / Kind 2 fehlt (Konstante c_bedingungen_md5_ziel_2 = %). Bitte eintragen: select id, lernender_id, md5(bedingungen::text) from schule.ziel where id in (1, 2) order by id;', c_bedingungen_md5_ziel_2; end if;
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.ziel') is null or to_regclass('schule.ziel_cache') is null then fehler := fehler || text 'ZD-S1 fehlt (schule.ziel / ziel_cache)'; end if;
  if not exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'ziel' and c.column_name = 'start_tag') then
    fehler := fehler || text 'ZD-S2 fehlt (schule.ziel.start_tag)'; end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.ziel_rechnen_aus(bigint, schule.ziel, jsonb, timestamp with time zone, text)');
  z_f := z_f || case when d = m_alt_0 then 'alt' when d = m_neu_0 then 'neu' else 'sonst' end;
  if d is null or (d <> m_alt_0 and d <> m_neu_0) then fehler := fehler || format('%s hat nicht den geprüften Stand (md5 %s, erwartet %s oder %s)', 'schule.ziel_rechnen_aus(bigint, schule.ziel, jsonb, timestamp with time zone, text)', d, m_alt_0, m_neu_0); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('api.schule_ziel_setzen(text, jsonb)');
  z_f := z_f || case when d = m_alt_1 then 'alt' when d = m_neu_1 then 'neu' else 'sonst' end;
  if d is null or (d <> m_alt_1 and d <> m_neu_1) then fehler := fehler || format('%s hat nicht den geprüften Stand (md5 %s, erwartet %s oder %s)', 'api.schule_ziel_setzen(text, jsonb)', d, m_alt_1, m_neu_1); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('api.schule_ziel_vorschau(text, jsonb)');
  z_f := z_f || case when d = m_alt_2 then 'alt' when d = m_neu_2 then 'neu' else 'sonst' end;
  if d is null or (d <> m_alt_2 and d <> m_neu_2) then fehler := fehler || format('%s hat nicht den geprüften Stand (md5 %s, erwartet %s oder %s)', 'api.schule_ziel_vorschau(text, jsonb)', d, m_alt_2, m_neu_2); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('api.schule_ziel_lesen(text, jsonb)');
  z_f := z_f || case when d = m_alt_3 then 'alt' when d = m_neu_3 then 'neu' else 'sonst' end;
  if d is null or (d <> m_alt_3 and d <> m_neu_3) then fehler := fehler || format('%s hat nicht den geprüften Stand (md5 %s, erwartet %s oder %s)', 'api.schule_ziel_lesen(text, jsonb)', d, m_alt_3, m_neu_3); end if;
  z_sp := case (select count(*) from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'ziel' and c.column_name in ('grund_tempo', 'grund_offen', 'grund_lerntage', 'grund_tag'))
            when 0 then 'alt' when 4 then 'neu' else 'sonst' end;
  if z_sp = 'sonst' then fehler := fehler || text 'Spalten grund_* nur teilweise vorhanden'; end if;
  if cardinality(fehler) = 0 then
    n_neu := (select count(*) from unnest(z_f || z_sp) x where x = 'neu');
    n_alt := (select count(*) from unnest(z_f || z_sp) x where x = 'alt');
    if n_neu > 0 and n_alt > 0 then fehler := fehler || format('Zwischenzustand: Funktionen %s, Spalten %s', array_to_string(z_f, ','), z_sp); end if;
  end if;
  if cardinality(fehler) > 0 then raise exception 'ZD-S3 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;

  v_vorher := (select coalesce(jsonb_object_agg(z.lernender_id::text, jsonb_build_object('lage', a->>'lage', 'prognose', a->>'prognose_datum',
                     'offen', a->'offene_etappen', 'noetig', a->'noetig_je_lerntag', 'grundtempo', a->'grundtempo'->'etappen_je_lerntag')), '{}'::jsonb)
             from schule.ziel z cross join lateral (select schule.ziel_abruf(z.lernender_id) a) x where z.status <> 'abgeloest');
  if n_alt > 0 then
    execute 'alter table schule.ziel add column grund_tempo numeric, add column grund_offen integer, add column grund_lerntage numeric, add column grund_tag date';
    execute $zdx$comment on column schule.ziel.grund_tempo is 'ZD-S3: festes Grundtempo (Etappen je Lerntag) = grund_offen ÷ grund_lerntage; null = nicht bestimmbar'$zdx$;
    execute $zdx$comment on column schule.ziel.grund_offen is 'ZD-S3: offene Etappen am Tag der Bestimmung (grund_tag)'$zdx$;
    execute $zdx$comment on column schule.ziel.grund_lerntage is 'ZD-S3: Lerntage von grund_tag bis zum Zieldatum (Tage ohne Pause × n/7) am Tag der Bestimmung'$zdx$;
    execute $zdx$comment on column schule.ziel.grund_tag is 'ZD-S3: Tag, an dem das Grundtempo bestimmt wurde (Zone des Kindes); null = noch nicht bestimmt'$zdx$;
    execute $zdx$create or replace function schule.ziel_rechnen_aus(p_l bigint, z schule.ziel, p_pausen jsonb, p_zeit timestamp with time zone, p_zone text)
 returns jsonb language plpgsql stable set search_path to ''
as $function$
declare v_heute date; v_tz text; v_b jsonb; v_voll int := 0; v_teil int := 0; v_rest int := 0; v_offen int;
  v_erreicht int; v_gesamt int; v_ohne int; v_frei int; v_verbl numeric; v_noetig_lt numeric; v_art text; v_p jsonb := '{}'::jsonb; v_tl date[];
  v_n_tage int; v_n_land int; v_von date; v_tage_ohne_pause int; v_je_lt numeric; v_je_wo numeric; v_schritte int; v_prog date; v_abstand int;
  v_lage text; v_grund text; v_k jsonb; v_pm datemultirange; v_n numeric := z.lerntage_woche::numeric / 7; v_status text; v_gesichert boolean;
  v_geschafft_am date; v_start date; v_seit_lt int; v_seit_land int; v_seit_frei int;
  v_gt numeric; v_g_offen int; v_g_lt numeric; v_g_tag date; v_f_lt numeric; v_f_k int; v_f_prog date; v_f_abstand int; v_f_lage text; v_f_grund text; v_f_horizont boolean := false; v_g_weil text;
  v_jemals boolean := exists (select 1 from schule.lerntag d where d.lernender_id = p_l and d.fach = 'Mathematik');
begin
  if z.zieldatum is null or z.bedingungen is null then return null; end if;
  v_tz := coalesce(p_zone, 'UTC');   -- Zeitzone des Kindes vom Aufrufer (einmal je Vorgang gelesen), nicht erneut aus der Tabelle
  v_heute := (p_zeit at time zone v_tz)::date;
  v_start := coalesce(z.start_tag, v_heute);   -- ZD-S2: Tempo zählt erst ab dem gespeicherten Starttag (nie zurückdatiert; liegt er nach heute, ist die Zeit seit Start leer)
  v_pm := case when p_pausen is null
               then (select coalesce(range_agg(daterange(p.von, p.bis, '[]')), '{}'::datemultirange) from schule.pause p where p.lernender_id = p_l and p.geloescht_am is null)
               else (select coalesce(range_agg(daterange((x->>'von')::date, (x->>'bis')::date, '[]')), '{}'::datemultirange) from jsonb_array_elements(p_pausen) x) end;
  -- ZD-S2: Startphase über die GESAMTE Zeit seit dem Start (nicht über das rollende Fenster); am Starttag selbst immer
  select count(*) into v_seit_lt from schule.lerntag d where d.lernender_id = p_l and d.fach = 'Mathematik' and d.datum between v_start and v_heute;
  v_seit_frei := schule.ziel_freie_tage(v_start, v_heute, v_pm);
  -- Flüge je Bedingung (Pflicht-Flüge mit Inhalt der Schulart und Klasse, SJ-S3) und offene Etappen
  with x as (select f.schulart, f.klasse, f.thema_id, f.etappen, f.gelandet from schule.schuljahr_fluege_alle(p_l, false) f where f.mit_einheit and f.pflicht),
  b as (select t.o::int nr, t.e->>'schulart' sa, (t.e->>'klasse')::int kl, (t.e->>'prozent')::int soll
          from jsonb_array_elements(z.bedingungen) with ordinality t(e, o)),
  bt as (select b.nr, x.thema_id from b join x on x.schulart = b.sa and x.klasse = b.kl),
  th as (select distinct on (x.thema_id) x.thema_id, greatest(0, x.etappen - x.gelandet) offen from x order by x.thema_id),
  bs as (select b.nr, b.sa, b.kl, b.soll, coalesce(sum(x.etappen), 0)::int e, coalesce(sum(x.gelandet), 0)::int g, count(x.thema_id)::int n
           from b left join x on x.schulart = b.sa and x.klasse = b.kl group by b.nr, b.sa, b.kl, b.soll),
  bd as (select bs.*, (bs.soll * bs.e + 99) / 100 ziel_et, greatest(0, (bs.soll * bs.e + 99) / 100 - bs.g) fehlt from bs),
  u as (select distinct bt.thema_id from bt join bd on bd.nr = bt.nr where bd.soll = 100 and bd.fehlt > 0),
  tl as (select bd.nr, greatest(0, bd.fehlt - coalesce((select sum(th.offen) from th where th.thema_id in (select bt.thema_id from bt where bt.nr = bd.nr)
                                                                                 and th.thema_id in (select u.thema_id from u)), 0))::int r
           from bd where bd.soll < 100 and bd.fehlt > 0)
  select (select coalesce(sum(th.offen), 0)::int from th where th.thema_id in (select u.thema_id from u)),
         (select coalesce(sum(tl.r), 0)::int from tl),
         (select coalesce(sum(th.offen), 0)::int from th where th.thema_id in (select bt.thema_id from bt join tl on tl.nr = bt.nr)
                                                           and th.thema_id not in (select u.thema_id from u)),
         (select coalesce(jsonb_agg(jsonb_build_object('schulart', bd.sa, 'klasse', bd.kl, 'myp_jahr', case when bd.sa = 'ib_myp' then bd.kl - 5 end,
                    'soll_prozent', bd.soll, 'ist_prozent', case when bd.e > 0 then round(100.0 * bd.g / bd.e)::int end,
                    'fluege', bd.n, 'etappen_gesamt', bd.e, 'etappen_gelandet', bd.g, 'etappen_ziel', bd.ziel_et, 'etappen_fehlen', bd.fehlt,
                    'ohne_pflicht', bd.e = 0, 'erfuellt', bd.fehlt = 0) order by bd.nr), '[]'::jsonb) from bd)
    into v_voll, v_teil, v_rest, v_b;
  v_offen := v_voll + least(v_teil, v_rest);
  v_gesamt := jsonb_array_length(v_b);
  select count(*) filter (where (j->>'erfuellt')::boolean), count(*) filter (where (j->>'ohne_pflicht')::boolean) into v_erreicht, v_ohne
    from jsonb_array_elements(v_b) j;
  -- Status: gespeichert erreicht bleibt erreicht; aktiv und jetzt alles erfüllt = erreicht (noch nicht festgehalten)
  if z.status = 'erreicht' then v_status := 'erreicht'; v_gesichert := true; v_geschafft_am := z.erreicht_am;
  elsif v_offen = 0 then v_status := 'erreicht'; v_gesichert := false; v_geschafft_am := v_heute;
  else v_status := coalesce(z.status, 'aktiv'); v_gesichert := false; end if;
  -- verbleibende Lerntage: Tage ohne Pause von heute bis zum Zieldatum × n/7
  v_frei := schule.ziel_freie_tage(v_heute, z.zieldatum, v_pm);
  v_verbl := round(v_frei * v_n, 1);
  v_noetig_lt := case when v_status <> 'erreicht' and v_offen > 0 and v_frei > 0 then round(v_offen / (v_frei * v_n), 1) end;
  -- beide Tempo-Arten (Kind-Feld: nur die eingestellte, Lehrer-Feld: beide)
  foreach v_art in array array['lerntag', 'woche'] loop
    v_prog := null; v_abstand := null; v_grund := null; v_je_lt := null; v_je_wo := null; v_schritte := null; v_n_land := 0; v_tage_ohne_pause := null;
    if v_art = 'lerntag' then   -- die letzten n Lerntage (Tage mit Versuch, schule.lerntag)
      v_tl := array(select d.datum from schule.lerntag d where d.lernender_id = p_l and d.fach = 'Mathematik' and d.datum <= v_heute
                       and d.datum >= v_start   -- ZD-S2: nur Lerntage ab dem Starttag
                     order by d.datum desc limit z.tempo_lerntage);
      v_von := (select min(x) from unnest(v_tl) x);
    else                        -- die letzten n Kalenderwochen bis heute, Pausentage ausgenommen
      v_von := greatest(v_heute - 7 * z.tempo_wochen + 1, v_start);   -- ZD-S2: Fenster beginnt frühestens am Starttag
      v_tage_ohne_pause := schule.ziel_freie_tage(v_von, v_heute, v_pm);
      v_tl := array(select d.datum from schule.lerntag d where d.lernender_id = p_l and d.fach = 'Mathematik' and d.datum between v_von and v_heute
                       and not (d.datum <@ v_pm));
    end if;
    v_n_tage := coalesce(cardinality(v_tl), 0);
    select count(*) into v_n_land from schule.karte_stand k
     where k.lernender_id = p_l and k.sitzt and k.gesetzt_am is null and k.landung_art is not null
       and (k.landung->>'am') is not null and (k.landung->>'am')::timestamptz = k.sitzt_am
       and (k.sitzt_am at time zone v_tz)::date = any(v_tl);
    if v_art = 'lerntag' then
      if v_n_tage > 0 then v_je_lt := v_n_land::numeric / v_n_tage; v_je_wo := v_je_lt * z.lerntage_woche; end if;
    elsif v_tage_ohne_pause > 0 then
      v_je_wo := v_n_land::numeric / (v_tage_ohne_pause / 7.0); v_je_lt := v_je_wo / z.lerntage_woche;
    end if;
    if v_status = 'erreicht' then null;                                   -- geschafft: keine Prognose
    elsif v_heute <= v_start then v_grund := 'seit_start_zu_wenig';   -- ZD-S2: am Starttag immer neutral – vor allem anderen (auch wenn bis zum Ziel nur Pausen)
    elsif v_frei = 0 then v_grund := 'keine_lerntage_mehr';   -- ab dem Tag nach dem Start: hinterher               -- Zieldatum vorbei oder nur noch Pausen: keine Prognose
    elsif v_seit_lt < z.mindest_lerntage
       or (v_art = 'woche' and v_seit_frei < 7) then v_grund := 'seit_start_zu_wenig';   -- ZD-S2: Startphase (gesamte Zeit seit Start)
    elsif v_n_land = 0 and exists (select 1 from schule.karte_stand k where k.lernender_id = p_l and k.sitzt and k.gesetzt_am is null and k.landung_art is not null
                      and (k.landung->>'am')::timestamptz = k.sitzt_am and (k.sitzt_am at time zone v_tz)::date between v_start and v_heute)
      then v_grund := 'keine_landung_im_fenster';   -- ZD-S2: seit Start gelandet, im aktuellen Fenster nicht: kein Tempo, keine Prognose
    elsif v_n_land = 0 then v_grund := 'keine_landung';
    else   -- k-ter Tag ohne Pause ab heute; je Tag schafft das Kind je_woche ÷ 7
      v_schritte := ceil(v_offen / (v_je_wo / 7))::int;
      v_prog := schule.ziel_nter_freier_tag(v_heute, v_schritte, v_pm, v_heute + 1500);
      if v_prog is null then v_grund := 'zu_weit'; else v_abstand := v_prog - z.zieldatum; end if;
    end if;
    v_lage := case when v_status = 'erreicht' then 'geschafft'
                   when v_grund = 'seit_start_zu_wenig' then 'gestartet'                    -- ZD-S2: neutral, keine Prognose
                   when v_grund in ('keine_lerntage_mehr', 'keine_landung', 'keine_landung_im_fenster') then 'hinterher'
                   when v_prog is null then 'keine_prognose'
                   when v_abstand < -z.schwelle_tage then 'schneller' when v_abstand > z.schwelle_tage then 'hinterher' else 'im_plan' end;
    v_p := v_p || jsonb_build_object(v_art, jsonb_build_object('tempo_art', v_art, 'prognose_datum', v_prog, 'tage_abstand', v_abstand, 'lage', v_lage, 'grund', v_grund,
      'tempo', jsonb_build_object('etappen_je_lerntag', round(v_je_lt, 1), 'etappen_je_woche', round(v_je_wo, 1), 'landungen', v_n_land, 'lerntage', v_n_tage,
                                  'von', v_von, 'bis', v_heute, 'fenster', case when v_art = 'lerntag' then z.tempo_lerntage else z.tempo_wochen end,
                                  'fenster_einheit', case when v_art = 'lerntag' then 'lerntage' else 'wochen' end, 'tage_ohne_pause', v_tage_ohne_pause),
      'tage_ohne_pause_noetig', v_schritte));
  end loop;
  -- ZD-S2: eigene Landungen seit dem Start (ein Soll/Ist gibt es in dieser Fassung nicht)
  select count(*) into v_seit_land from schule.karte_stand k
   where k.lernender_id = p_l and k.sitzt and k.gesetzt_am is null and k.landung_art is not null
     and (k.landung->>'am') is not null and (k.landung->>'am')::timestamptz = k.sitzt_am
     and (k.sitzt_am at time zone v_tz)::date between v_start and v_heute;
  -- ZD-S3: festes Grundtempo (Etappen je Lerntag) – gespeichert beim Setzen; ohne gespeicherten Wert (Vorschau, neues Ziel) aus dem Stand von heute
  if z.grund_tag is not null then
    v_gt := z.grund_tempo; v_g_offen := z.grund_offen; v_g_lt := z.grund_lerntage; v_g_tag := z.grund_tag;
  else
    v_g_tag := v_heute; v_g_offen := v_offen; v_g_lt := round(v_frei * v_n, 2);
    v_gt := case when v_status <> 'erreicht' and v_offen > 0 and v_frei > 0 then v_offen / (v_frei * v_n) end;   -- gleiche Rechnung wie beim Setzen
  end if;
  -- Gegenprüfung 1361: Reihenfolge erreicht -> abgelaufen (unabhängig vom Grundtempo; Ankunftsdatum darf leer sein) -> kein Grundtempo -> Horizont -> Schwelle
  if v_status <> 'erreicht' and v_gt > 0 then
    v_f_lt := v_offen / v_gt;                                            -- noch nötige Lerntage
    v_f_k := ceil(round(v_offen * 7 / (v_gt * z.lerntage_woche), 6))::int;   -- Tage ohne Pause (je Tag n/7 Lerntag), aufgerundet; round(…, 6) gegen Rechenreste
    v_f_prog := schule.ziel_nter_freier_tag(v_heute, v_f_k, v_pm, v_heute + 1500);
    v_f_horizont := v_f_prog is null;                                    -- jenseits von 1500 Tagen: kein Datum
    v_f_abstand := v_f_prog - z.zieldatum;
  end if;
  v_f_grund := case when v_status = 'erreicht' then null
                    when z.zieldatum < v_heute then 'zieldatum_vorbei'
                    when v_gt is null or v_gt <= 0 then 'kein_grundtempo'
                    when v_f_horizont then 'zu_weit' end;
  v_f_lage := case when v_status = 'erreicht' then 'geschafft'
                   when v_f_grund = 'zieldatum_vorbei' then 'hinterher'   -- Zieldatum vorbei, nicht erreicht: immer hinterher (auch innerhalb der Schwelle, auch ohne Datum)
                   when v_f_prog is null then 'keine_prognose'
                   when v_f_abstand < -z.schwelle_tage then 'schneller' when v_f_abstand > z.schwelle_tage then 'hinterher' else 'im_plan' end;
  -- nicht bestimmbar: Grund beim Festlegen (historisch) – getrennt von keine_lerntage_bis_ziel (Zustand heute)
  v_g_weil := case when v_gt is null or v_gt <= 0 then case when coalesce(v_g_lt, 0) = 0 then 'keine_lerntage_bis_ziel' when coalesce(v_g_offen, 0) = 0 then 'nichts_offen' end end;
  v_p := v_p || jsonb_build_object('grundtempo', jsonb_build_object('tempo_art', 'grundtempo', 'prognose_datum', v_f_prog, 'tage_abstand', v_f_abstand, 'lage', v_f_lage,
    'grund', v_f_grund, 'jenseits_horizont', v_f_horizont,
    'grundtempo', jsonb_build_object('etappen_je_lerntag', round(v_gt, 6), 'etappen_je_woche', round(v_gt * z.lerntage_woche, 6)),
    'lerntage_noetig', round(v_f_lt, 1), 'tage_ohne_pause_noetig', v_f_k,
    'tempo_seit_start', case when v_seit_lt > 0 then round(v_seit_land::numeric / v_seit_lt, 1) end));   -- Zahl oder null; nur Information (Lehrer-Feld)
  v_k := v_p->'grundtempo';   -- ZD-S3: Hauptfelder prognose_datum, tage_abstand, lage, grund aus dem Grundtempo; tempo bleibt das gemessene (Gegenprüfung 1359)
  return jsonb_build_object(
    'ziel_id', z.id, 'titel', z.titel, 'status', v_status, 'start_tag', v_start,
    'seit_start', jsonb_build_object('lerntage', v_seit_lt, 'landungen', v_seit_land, 'tage_ohne_pause', v_seit_frei), 'erreicht_gesichert', v_gesichert, 'zieldatum', z.zieldatum, 'tempo_art', z.tempo_art,
    'prognose_datum', v_k->'prognose_datum', 'tage_abstand', v_k->'tage_abstand', 'lage', v_k->'lage', 'grund', v_k->'grund', 'tempo', v_p->z.tempo_art->'tempo',   /* gemessen wie bisher (alte Clients) */
    'geschafft_am', v_geschafft_am, 'prognose_art', 'grundtempo', 'lerntage_noetig', v_k->'lerntage_noetig',
    'grundtempo', jsonb_build_object('etappen_je_lerntag', round(v_gt, 6), 'offen_am_start', v_g_offen, 'lerntage', v_g_lt, 'tag', v_g_tag,
                                     'gespeichert', z.grund_tag is not null, 'nicht_bestimmbar_weil', v_g_weil),
    'offene_etappen', v_offen, 'wieder_offen', case when v_status = 'erreicht' then v_offen else 0 end,
    'offene_etappen_teile', jsonb_build_object('voll', v_voll, 'teilweise', least(v_teil, v_rest)),
    'verbleibende_tage_ohne_pause', v_frei, 'keine_lerntage_bis_ziel', v_frei = 0, 'verbleibende_lerntage', v_verbl, 'noetig_je_lerntag', v_noetig_lt,
    'kalender', jsonb_build_object('lerntage_woche', z.lerntage_woche, 'schwelle_tage', z.schwelle_tage, 'mindest_lerntage', z.mindest_lerntage,
                                   'pausen', (select coalesce(jsonb_agg(jsonb_build_object('von', lower(r), 'bis', upper(r) - 1) order by lower(r)), '[]'::jsonb)
                                                from unnest(v_pm) r where upper(r) - 1 >= v_heute)),
    'bedingungen', v_b, 'bedingungen_erfuellt', v_erreicht, 'bedingungen_gesamt', v_gesamt, 'bedingungen_ohne_pflicht', v_ohne,
    'alle_erfuellt', v_offen = 0, 'heute', v_heute, 'gerechnet_am', p_zeit, 'stand_tag', v_heute,
    'prognosen', v_p,
    'regel', 'Prozent je Bedingung wie schuljahr_stand.schularten (Etappen der Pflicht-Flüge der Klasse im Lehrplan der Schulart). Offene Etappen: Bedingungen mit 100 % = alle offenen Etappen ihrer Flüge, ein Flug zählt einmal; Bedingungen unter 100 % = fehlende Etappen bis zur Schwelle (aufgerundet) abzüglich der offenen Etappen ihrer Flüge, die schon in den 100-%-Bedingungen stehen; diese Reste werden addiert, höchstens bis zu den übrigen offenen Etappen ihrer Flüge. Kalender: jeder Tag außerhalb der Pausen zählt als n/7 Lerntag (n = Lerntage je Woche). verbleibende_lerntage = Tage ohne Pause von heute bis zum Zieldatum × n/7; noetig_je_lerntag = offene Etappen ÷ verbleibende_lerntage. Tempo ''lerntag'' = eigene Landungen an den letzten Lerntagen (Tage mit Versuch) ÷ Zahl dieser Lerntage; Tempo ''woche'' = eigene Landungen der letzten Kalenderwochen ÷ (Tage ohne Pause ÷ 7). Prognose = der Tag ohne Pause (ab heute), an dem die offenen Etappen bei diesem Tempo gelandet sind. Keine Tage ohne Pause mehr bis zum Zieldatum: hinterher ohne Prognose. Ohne Tempo bei einem Kind, das schon gelernt hat: hinterher ohne Prognose. Erreicht: geschafft, keine Prognose. ZD-S2: Das Tempo zählt erst ab dem Starttag (Tag des Setzens bzw. des ausdrücklichen Neubeginns, Zone des Kindes): Lerntage und eigene Landungen vor dem Starttag zählen nicht. Solange seit dem Start weniger als mindest_lerntage Lerntage liegen (bei Tempo je Woche zusätzlich weniger als 7 Tage ohne Pause), gibt es keine Prognose und die neutrale Lage ''gestartet''. ZD-S3: Das voraussichtliche Enddatum folgt dem festen Grundtempo des Ziels (Etappen je Lerntag) = offene Etappen beim Setzen ÷ Lerntage vom Setzen bis zum Zieldatum (Tage ohne Pause × n/7); neu bestimmt nur bei neuem Ziel, Neubeginn (neu_zaehlen) oder geändertem Zieldatum, geänderten Bedingungen oder Lerntagen je Woche. Noch nötige Lerntage = offene Etappen jetzt ÷ Grundtempo; Prognose = der Tag ohne Pause ab heute, an dem diese Lerntage erreicht sind (je Tag ohne Pause n/7 Lerntag, aufgerundet auf ganze Tage). Gilt ab dem ersten Tag. Das gemessene Tempo seit dem Start und die Prognosen nach Lerntagen/Wochen stehen nur als Information unter prognosen.');
end
$function$
$zdx$;
    execute $zdx$create or replace function api.schule_ziel_setzen(p_schluessel text, p_daten jsonb)
 returns jsonb language plpgsql security definer set search_path to ''
as $function$
declare v_l bigint := nullif(p_daten->>'lernender_id', '')::bigint; v_id bigint := nullif(p_daten->>'ziel_id', '')::bigint; v_wer text;
  v_alt schule.ziel; v_basis schule.ziel; z schule.ziel; v_zeit timestamptz; v_heute date; v_neu boolean;
  v_zone text; v_grund boolean; zz schule.ziel; r jsonb; v_off int; v_fr int;
begin
  perform schule.wer_tn(p_schluessel);
  if not schule.ist_leiter(p_schluessel) then raise exception 'Nur Eltern oder Lehrer' using errcode = 'P0001'; end if;
  if v_l is null or not exists (select 1 from schule.lernender l where l.id = v_l) then raise exception 'Kind nicht gefunden' using errcode = 'P0001'; end if;
  v_wer := 'tn:' || schule.zugriff(p_schluessel, v_l);
  perform 1 from schule.lernender where id = v_l for update;   -- Setzen, Ablösen und Pflegen für dasselbe Kind nacheinander
  v_zeit := clock_timestamp();                                 -- EIN fachlicher Zeitpunkt nach der Sperre: Prüfung, Ablage, erste Rechnung
  v_zone := coalesce((select l.zeitzone from schule.lernender l where l.id = v_l), 'UTC');
  v_heute := (v_zeit at time zone v_zone)::date;
  select * into v_alt from schule.ziel where lernender_id = v_l and status <> 'abgeloest';
  if v_id is not null and v_alt.id is distinct from v_id then
    raise exception 'Ziel % ist nicht das aktuelle Ziel dieses Kindes', v_id using errcode = 'P0001'; end if;
  if v_id is not null and v_alt.status = 'erreicht' then
    raise exception 'Das Ziel ist schon erreicht – bitte ein neues Ziel anlegen' using errcode = 'P0001'; end if;
  if v_id is null then   -- neues Ziel: Einstellungen (nicht Datum/Bedingungen/Titel) vom bisherigen übernehmen, sonst Standard
    v_basis.lerntage_woche := v_alt.lerntage_woche; v_basis.tempo_art := v_alt.tempo_art; v_basis.tempo_lerntage := v_alt.tempo_lerntage;
    v_basis.tempo_wochen := v_alt.tempo_wochen; v_basis.mindest_lerntage := v_alt.mindest_lerntage; v_basis.schwelle_tage := v_alt.schwelle_tage;
  else
    v_basis := v_alt;
  end if;
  z := schule.ziel_eingabe(v_l, p_daten, v_basis, v_heute);
  if p_daten ? 'neu_zaehlen' and jsonb_typeof(p_daten->'neu_zaehlen') <> 'boolean' then
    raise exception 'neu_zaehlen: true oder false' using errcode = 'P0001'; end if;
  v_neu := v_id is null or coalesce((p_daten->>'neu_zaehlen')::boolean, false);   -- ZD-S2: neues Ziel zählt immer neu; Ändern nur auf Wunsch
  v_grund := v_id is null or v_neu or z.zieldatum is distinct from v_alt.zieldatum or z.bedingungen is distinct from v_alt.bedingungen
             or z.lerntage_woche is distinct from v_alt.lerntage_woche;   -- ZD-S3: Grundtempo neu bestimmen
  if v_id is not null then   -- aktives Ziel ändern (wirkt sofort auf die Rechnung)
    update schule.ziel set zieldatum = z.zieldatum, bedingungen = z.bedingungen, titel = z.titel, lerntage_woche = z.lerntage_woche, tempo_art = z.tempo_art,
      tempo_lerntage = z.tempo_lerntage, tempo_wochen = z.tempo_wochen, mindest_lerntage = z.mindest_lerntage, schwelle_tage = z.schwelle_tage,
      start_tag = case when v_neu then v_heute else start_tag end,   -- ZD-S2
      geaendert_am = v_zeit, geaendert_von = v_wer
     where id = v_id;
  else                       -- neues Ziel: das bisherige (aktiv oder erreicht) wird abgelöst, nicht gelöscht
    update schule.ziel set status = 'abgeloest', abgeloest_am = v_zeit, geaendert_von = v_wer where id = v_alt.id;
    insert into schule.ziel (lernender_id, titel, zieldatum, bedingungen, lerntage_woche, tempo_art, tempo_lerntage, tempo_wochen, mindest_lerntage, schwelle_tage, wer, am, start_tag)
    values (v_l, z.titel, z.zieldatum, z.bedingungen, z.lerntage_woche, z.tempo_art, z.tempo_lerntage, z.tempo_wochen, z.mindest_lerntage, z.schwelle_tage, v_wer, v_zeit, v_heute)
    returning id into v_id;
  end if;
  if v_grund then   -- ZD-S3: Grundtempo aus dem Stand von jetzt, gleiche Rechnung wie in ziel_rechnen_aus, einmal gespeichert
    select * into zz from schule.ziel where id = v_id;
    zz.grund_tag := null; zz.grund_tempo := null; zz.grund_offen := null; zz.grund_lerntage := null;
    r := schule.ziel_rechnen_aus(v_l, zz, null, v_zeit, v_zone);
    v_off := (r->>'offene_etappen')::int; v_fr := (r->>'verbleibende_tage_ohne_pause')::int;
    update schule.ziel set grund_tag = v_heute, grund_offen = v_off, grund_lerntage = round(v_fr * (zz.lerntage_woche::numeric / 7), 2),
      grund_tempo = case when r->>'status' <> 'erreicht' and v_off > 0 and v_fr > 0 then v_off / (v_fr * (zz.lerntage_woche::numeric / 7)) end
     where id = v_id;
  end if;
  return jsonb_build_object('ok', true, 'ziel_id', v_id, 'neu_gezaehlt', v_neu, 'grund_neu', v_grund, 'abgeloest', case when p_daten->>'ziel_id' is null then v_alt.id end,
    'heute', v_heute, 'spaetestes_zieldatum', (v_heute + interval '5 years')::date, 'ziel', schule.ziel_pflegen(v_l, v_zeit));
end
$function$
$zdx$;
    execute $zdx$create or replace function api.schule_ziel_vorschau(p_schluessel text, p_daten jsonb)
 returns jsonb language plpgsql security definer set search_path to ''
as $function$
declare v_l bigint := nullif(p_daten->>'lernender_id', '')::bigint; v_id bigint := nullif(p_daten->>'ziel_id', '')::bigint; v_wer text;
  v_alt schule.ziel; v_basis schule.ziel; z schule.ziel; v_p jsonb := p_daten->'pausen'; v_x jsonb; v_zeit timestamptz := clock_timestamp(); v_heute date; v_zone text; v_neu boolean; zb schule.ziel; v_grund boolean;
begin
  perform schule.wer_tn(p_schluessel);
  if not schule.ist_leiter(p_schluessel) then raise exception 'Nur Eltern oder Lehrer' using errcode = 'P0001'; end if;
  if v_l is null or not exists (select 1 from schule.lernender l where l.id = v_l) then raise exception 'Kind nicht gefunden' using errcode = 'P0001'; end if;
  v_wer := 'tn:' || schule.zugriff(p_schluessel, v_l);
  v_zone := coalesce((select l.zeitzone from schule.lernender l where l.id = v_l), 'UTC');   -- Zeitzone EINMAL je Vorgang
  v_heute := (v_zeit at time zone v_zone)::date;                                            -- EIN fachlicher Zeitpunkt
  select * into v_alt from schule.ziel where lernender_id = v_l and status <> 'abgeloest';
  if v_p is not null then
    if jsonb_typeof(v_p) <> 'array' or jsonb_array_length(v_p) > 50 then raise exception 'pausen: Liste [{von, bis}]' using errcode = 'P0001'; end if;
    for v_x in select * from jsonb_array_elements(v_p) loop
      if coalesce(v_x->>'von', '') !~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' or coalesce(v_x->>'bis', '') !~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' then
        raise exception 'pausen: von/bis als JJJJ-MM-TT' using errcode = 'P0001'; end if;
      if (v_x->>'bis')::date < (v_x->>'von')::date or (v_x->>'bis')::date - (v_x->>'von')::date > 366 then
        raise exception 'pausen: bis nicht vor von, höchstens 366 Tage' using errcode = 'P0001'; end if;
    end loop;
  end if;
  if v_id is not null and v_alt.id is distinct from v_id then
    raise exception 'Ziel % ist nicht das aktuelle Ziel dieses Kindes', v_id using errcode = 'P0001'; end if;
  if v_id is not null and v_alt.status = 'erreicht' then
    raise exception 'Das Ziel ist schon erreicht – bitte ein neues Ziel anlegen' using errcode = 'P0001'; end if;
  if v_id is null then   -- neues Ziel: Einstellungen (nicht Datum/Bedingungen/Titel) vom bisherigen übernehmen, sonst Standard
    v_basis.lerntage_woche := v_alt.lerntage_woche; v_basis.tempo_art := v_alt.tempo_art; v_basis.tempo_lerntage := v_alt.tempo_lerntage;
    v_basis.tempo_wochen := v_alt.tempo_wochen; v_basis.mindest_lerntage := v_alt.mindest_lerntage; v_basis.schwelle_tage := v_alt.schwelle_tage;
  else
    v_basis := v_alt;
  end if;
  z := schule.ziel_eingabe(v_l, p_daten, v_basis, v_heute);
  if p_daten ? 'neu_zaehlen' and jsonb_typeof(p_daten->'neu_zaehlen') <> 'boolean' then
    raise exception 'neu_zaehlen: true oder false' using errcode = 'P0001'; end if;
  v_neu := v_id is null or coalesce((p_daten->>'neu_zaehlen')::boolean, false);   -- ZD-S2: neues Ziel zählt immer neu; Ändern nur auf Wunsch
  if v_neu then z.start_tag := v_heute; end if;   -- wie Setzen: Zählung beginnt heute
  v_grund := v_id is null or v_neu or z.zieldatum is distinct from v_alt.zieldatum or z.bedingungen is distinct from v_alt.bedingungen
             or z.lerntage_woche is distinct from v_alt.lerntage_woche;   -- ZD-S3: wie Setzen
  if v_grund then z.grund_tag := null; z.grund_tempo := null; z.grund_offen := null; z.grund_lerntage := null; end if;   -- aus dem Stand von heute
  z.id := v_id;
  zb := z; zb.start_tag := date '1900-01-01';   -- nur Information für den Leiter: bisheriges Tempo ohne Starttag (geht in nichts ein)
  return jsonb_build_object('ok', true, 'vorschau', true, 'heute', v_heute, 'spaetestes_zieldatum', (v_heute + interval '5 years')::date,
    'neu_gezaehlt', v_neu, 'grund_neu', v_grund,
    'tempo_bisher', (select jsonb_build_object('lerntag', rb->'prognosen'->'lerntag'->'tempo', 'woche', rb->'prognosen'->'woche'->'tempo')
                       from (select schule.ziel_rechnen_aus(v_l, zb, v_p, v_zeit, v_zone) rb) y),
    'ziel', (select r || jsonb_build_object('stand_heute', (r->>'stand_tag')::date = (clock_timestamp() at time zone v_zone)::date)
               from (select schule.ziel_rechnen_aus(v_l, z, v_p, v_zeit, v_zone) r) x));   -- stand_heute: Regel wie in der Pflege
end
$function$
$zdx$;
    execute $zdx$create or replace function api.schule_ziel_lesen(p_schluessel text, p_daten jsonb)
 returns jsonb language plpgsql security definer set search_path to ''
as $function$
declare v_l bigint := nullif(p_daten->>'lernender_id', '')::bigint; v_wer text; v_zeit timestamptz := clock_timestamp(); v_heute date; v_zone text;
begin
  perform schule.wer_tn(p_schluessel);
  if not schule.ist_leiter(p_schluessel) then raise exception 'Nur Eltern oder Lehrer' using errcode = 'P0001'; end if;
  if v_l is null or not exists (select 1 from schule.lernender l where l.id = v_l) then raise exception 'Kind nicht gefunden' using errcode = 'P0001'; end if;
  v_wer := 'tn:' || schule.zugriff(p_schluessel, v_l);
  v_zone := coalesce((select l.zeitzone from schule.lernender l where l.id = v_l), 'UTC');   -- Zeitzone EINMAL je Vorgang
  v_heute := (v_zeit at time zone v_zone)::date;                                            -- EIN Zeitpunkt für Grenzen und stand_heute
  -- die Antwort ist EINE Anweisung (ein Snapshot): Ziel, Verlauf und Pausen passen zueinander
  return jsonb_build_object('ok', true,
    'heute', v_heute, 'spaetestes_zieldatum', (v_heute + interval '5 years')::date,   -- Grenzen für das Zieldatum (Setzen prüft mit seinem eigenen Zeitpunkt)
    'ziel', schule.ziel_abruf(v_l, v_zeit, v_zone),
    'verlauf', (select coalesce(jsonb_agg(jsonb_build_object('ziel_id', z.id, 'titel', z.titel, 'status', z.status, 'zieldatum', z.zieldatum,
                  'bedingungen', z.bedingungen, 'start_tag', z.start_tag, 'grund_tempo', round(z.grund_tempo, 2), 'grund_offen', z.grund_offen, 'grund_lerntage', z.grund_lerntage,
                  'grund_tag', z.grund_tag, 'erreicht_am', z.erreicht_am, 'abgeloest_am', z.abgeloest_am, 'lerntage_woche', z.lerntage_woche,
                  'tempo_art', z.tempo_art, 'tempo_lerntage', z.tempo_lerntage, 'tempo_wochen', z.tempo_wochen, 'mindest_lerntage', z.mindest_lerntage,
                  'schwelle_tage', z.schwelle_tage, 'am', z.am, 'geaendert_am', z.geaendert_am) order by z.id desc), '[]'::jsonb)
                  from schule.ziel z where z.lernender_id = v_l),
    'standard', jsonb_build_object('lerntage_woche', 5, 'tempo_art', 'woche', 'tempo_lerntage', 10, 'tempo_wochen', 4, 'mindest_lerntage', 3, 'schwelle_tage', 5),
    'pausen', (select coalesce(jsonb_agg(jsonb_build_object('id', p.id, 'von', p.von, 'bis', p.bis, 'grund', p.grund) order by p.von), '[]'::jsonb)
                 from schule.pause p where p.lernender_id = v_l and p.geloescht_am is null));
end
$function$
$zdx$;
  end if;
  if (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.ziel_rechnen_aus(bigint, schule.ziel, jsonb, timestamp with time zone, text)')) is distinct from m_neu_0
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('api.schule_ziel_setzen(text, jsonb)')) is distinct from m_neu_1
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('api.schule_ziel_vorschau(text, jsonb)')) is distinct from m_neu_2
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('api.schule_ziel_lesen(text, jsonb)')) is distinct from m_neu_3 then
    raise exception 'ZD-S3 ABBRUCH – nichts geändert: Änderung nicht vollständig angekommen'; end if;
  if n_alt > 0 then

    -- Gegenprüfung 1359/1361: Grundtempo der bestehenden Ziele aus den belegten Anfangsdaten, gebunden an Ziel-ID/Kind-ID und Bedingungen
    for r in select z.*, coalesce(l.zeitzone, 'UTC') tz, a.kind, a.offen, a.bed_md5
               from schule.ziel z join schule.lernender l on l.id = z.lernender_id
               left join (values (1, 1, 142, c_bedingungen_md5_ziel_1), (2, 2, 166, c_bedingungen_md5_ziel_2)) a(ziel, kind, offen, bed_md5) on a.ziel = z.id
              where z.status <> 'abgeloest' order by z.id loop
      if r.kind is null or r.kind <> r.lernender_id or r.status <> 'aktiv' or r.start_tag <> date '2026-12-02'
         or r.zieldatum <> date '2027-02-28' or r.lerntage_woche <> 5 or md5(r.bedingungen::text) <> r.bed_md5 then
        raise exception 'ZD-S3 ABBRUCH – nichts geändert: aktuelles Ziel % (Kind-ID %) ist nicht eines der belegten Ziele 1/1, 2/2 (Ziel/Kind) oder weicht ab (Status %, Start %, Zieldatum %, Lerntage je Woche %, Bedingungen md5 %) – Grundtempo wird nicht still neu gerechnet',
          r.id, r.lernender_id, r.status, r.start_tag, r.zieldatum, r.lerntage_woche, md5(r.bedingungen::text);
      end if;
      update schule.ziel set grund_tag = date '2026-12-02', grund_offen = r.offen, grund_lerntage = round(89 * 5 / 7.0, 2),
        grund_tempo = r.offen::numeric * 7 / (89 * 5)
       where id = r.id;
      n_nach := n_nach + 1;
    end loop;
    if n_nach <> 2 then
      raise exception 'ZD-S3 ABBRUCH – nichts geändert: erwartet die 2 belegten Ziele 1/1, 2/2 (Ziel/Kind), gefunden % aktuelle Ziele (ersetzt oder abgelöst?)', n_nach; end if;

    for r in select z.lernender_id from schule.ziel z where z.status <> 'abgeloest' order by z.lernender_id loop
      perform schule.ziel_pflegen(r.lernender_id);
    end loop;
  end if;
  v_nachher := (select coalesce(jsonb_object_agg(z.lernender_id::text, jsonb_build_object('lage', a->>'lage', 'prognose', a->>'prognose_datum',
                     'offen', a->'offene_etappen', 'noetig', a->'noetig_je_lerntag', 'grundtempo', a->'grundtempo'->'etappen_je_lerntag')), '{}'::jsonb)
             from schule.ziel z cross join lateral (select schule.ziel_abruf(z.lernender_id) a) x where z.status <> 'abgeloest');

  -- ---------- Selbstprüfung (beide Pakete): jedes aktuelle Ziel hat ein Grundtempo-Feld, ist gepflegt und folgt der neuen Regel ----------
  for r in select z.*, coalesce(l.zeitzone, 'UTC') tz from schule.ziel z join schule.lernender l on l.id = z.lernender_id where z.status <> 'abgeloest' order by z.lernender_id loop
    v_a := schule.ziel_abruf(r.lernender_id);
    if r.grund_tag is null or v_a is null or v_a->>'prognose_art' is distinct from 'grundtempo' or v_a->'grundtempo' is null
       or v_a->>'lage' not in ('geschafft', 'schneller', 'im_plan', 'hinterher', 'keine_prognose')
       or v_a->>'lage' is distinct from v_a->'prognosen'->'grundtempo'->>'lage' or v_a->'prognosen'->'grundtempo'->'tempo_seit_start' is null
       or v_a->'tempo' is distinct from v_a->'prognosen'->(r.tempo_art)->'tempo' then
      raise exception 'ZD-S3 ABBRUCH – nichts geändert: Ziel %: Felder/Lage unstimmig (%)', r.id, left(v_a::text, 300); end if;
    if v_a->>'status' <> 'erreicht' and r.grund_tempo > 0 and v_a->>'prognose_datum' is null
       and not coalesce((v_a->'prognosen'->'grundtempo'->>'jenseits_horizont')::boolean, false) then   -- ohne Datum nur jenseits des Horizonts
      raise exception 'ZD-S3 ABBRUCH – nichts geändert: Ziel %: Grundtempo ohne Prognose', r.id; end if;
    -- am Tag der Bestimmung liegt die Prognose bei unverändertem Stand genau am letzten Tag ohne Pause bis zum Zieldatum (nie danach)
    if v_a->>'status' <> 'erreicht' and r.grund_tempo is not null and r.grund_tag = (v_a->>'heute')::date and (v_a->>'offene_etappen')::int = r.grund_offen
       and (v_a->>'prognose_datum')::date > r.zieldatum then
      raise exception 'ZD-S3 ABBRUCH – nichts geändert: Ziel %: Prognose am Bestimmungstag nach dem Zieldatum', r.id; end if;
    n_z := n_z + 1;
    -- Grundtempo ungerundet (6 Stellen) und wie die App es zeigt (1 Nachkommastelle, wie noetig_je_lerntag); vorher angezeigt: noetig_je_lerntag vor dem Einspielen
    v_kurz := v_kurz || format(' Kind-ID %s: Grundtempo %s (App %s; vorher nötig %s) = offen %s ÷ Lerntage %s, jetzt offen %s, Prognose alt %s/%s → neu %s/%s;', r.lernender_id,
      coalesce(replace(round(r.grund_tempo, 6)::text, '.', ','), '–'), coalesce(replace(round(r.grund_tempo, 1)::text, '.', ','), '–'),
      coalesce(replace(v_vorher->r.lernender_id::text->>'noetig', '.', ','), '–'), r.grund_offen, replace(r.grund_lerntage::text, '.', ','), v_a->>'offene_etappen',
      coalesce(v_vorher->r.lernender_id::text->>'prognose', '–'), coalesce(v_vorher->r.lernender_id::text->>'lage', '–'),
      coalesce(v_a->>'prognose_datum', '–'), v_a->>'lage');
  end loop;

  -- ---------- nur Probelauf (Untertransaktion): ein Ziel NUR hier für ein Kind ohne aktuelles Ziel (Testkind bevorzugt): ab dem ersten Tag eine Prognose ----------
  select l.id into v_l from schule.lernender l
   where l.klasse is not null and not exists (select 1 from schule.ziel z where z.lernender_id = l.id and z.status <> 'abgeloest')
   order by l.ist_test desc, l.id limit 1;
  if v_l is not null then
    begin
      insert into schule.ziel (lernender_id, titel, zieldatum, bedingungen, wer, start_tag)
      select v_l, 'Probe', schule.kind_heute(v_l) + 60, jsonb_build_array(jsonb_build_object('schulart', coalesce(l.schulart, 'gym_by'),
               'klasse', greatest(l.klasse, case when l.schulart = 'ib_myp' then 6 else 5 end), 'prozent', 100)), 'ZD-S3 Probe', schule.kind_heute(v_l)
        from schule.lernender l where l.id = v_l;
      v_a := schule.ziel_pflegen(v_l);
      if v_a->>'lage' not in ('im_plan', 'geschafft') or (v_a->>'lage' = 'im_plan' and ((v_a->>'prognose_datum')::date > (v_a->>'zieldatum')::date
         or v_a->'grundtempo'->>'etappen_je_lerntag' is null)) then
        raise exception 'ZD-S3 PROBELAUF ABBRUCH: Probe-Ziel (Start heute) nicht im Plan: %', left(v_a::text, 300); end if;
      v_kurz := v_kurz || format(' Probe-Ziel Kind-ID %s: %s, Grundtempo %s;', v_l, v_a->>'lage', replace(v_a->'grundtempo'->>'etappen_je_lerntag', '.', ','));
      raise exception using errcode = 'ZD3PR', message = 'Probe-Ziel zurück';
    exception when sqlstate 'ZD3PR' then null;   -- nur das Probe-Ziel zurückrollen
    end;
  end if;
  raise exception 'ZD-S3 PROBELAUF bestanden – Änderung %, % Ziele geprüft;%  ALLES zurückgerollt (nichts eingespielt)', case when n_alt = 0 then 'war schon eingespielt' else 'angewandt' end, n_z, left(v_kurz, 520);
end $zd3$;
