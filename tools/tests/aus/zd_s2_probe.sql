-- ZD-S2 „Ab dem Setzen zählen“: Tempo eines Ziels erst ab dem Starttag, neutrale Lage 'gestartet', seit_start und soll_ist (Probelauf – rollt am Ende ALLES zurück).
-- Erzeugt von tools/tests/zd_s2_einspielen.py – nicht von Hand ändern. Test: tools/tests/zd_s2_test.py. Schnittstelle: inhalte/plan/zd-s1-schnittstelle.md (Abschnitt ZD-S2).
-- Voraussetzung: ZD-S1 Fassung 7 (live). WAS:
--   schule.ziel: neue Spalten start_tag (date, Tag des Setzens bzw. des ausdrücklichen Neubeginns, Zone des Kindes) und start_offen (offene Etappen
--   beim Start, von der ersten Pflege festgehalten). Vorhandene Ziele: start_tag = Tag von „am“ (Setzen) in der Zone des Kindes; start_offen beim
--   Pflegen am Ende dieses Pakets.
--   schule.ziel_rechnen_aus(bigint, schule.ziel, jsonb, timestamp with time zone, text): Tempo nur aus Lerntagen/Landungen ab dem Starttag; zu wenig Grundlage seit dem Start (< mindest_lerntage Lerntage, bei „woche“
--     zusätzlich < 7 Tage ohne Pause) -> keine Prognose, Lage 'gestartet' (Grund 'seit_start_zu_wenig'); neue Felder start_tag, seit_start, soll_ist.
--   schule.ziel_pflegen(bigint, timestamp with time zone): hält start_offen bei der ersten Pflege fest.
--   api.schule_ziel_setzen(text, jsonb): neues Ziel -> start_tag = heute; Ändern zählt nur mit neu_zaehlen = true neu (Standard: nicht).
--   api.schule_ziel_vorschau(text, jsonb): Vorschau nach derselben Regel; tempo_bisher (letzte Wochen/Lerntage ohne Starttag) nur als Information für den Leiter.
--   api.schule_ziel_lesen(text, jsonb): Verlauf mit start_tag, start_offen.
-- Geändert (prosrc-md5 alt -> neu; neu -> nichts; sonst Abbruch):
--   schule.ziel_rechnen_aus(bigint, schule.ziel, jsonb, timestamp with time zone, text)  d985af23785c57ef9e09aac2806fa9fb -> 14d370cfb8e6e351bc20e106023a717a
--   schule.ziel_pflegen(bigint, timestamp with time zone)  c0903f828b895f3e65dc7ecfbe63dd79 -> 5bc92f63085059bc3ec6f6e4e72c8e8d
--   api.schule_ziel_setzen(text, jsonb)  75e092086e65513d5f201cfca504b0af -> 8018e69c6d5145f07a97c04ad9ee75bd
--   api.schule_ziel_vorschau(text, jsonb)  0bee33fe19f84dda84dccf44aa529295 -> 9d758e46ebee6e520e1bb65e348393f5
--   api.schule_ziel_lesen(text, jsonb)  b16cace1d80bc35456848e71eae70869 -> ebf0991d5969e14fb98a3eed682c1ee3
-- Startphase (Gegenprüfung 1337): am Starttag immer neutral; sonst über die GESAMTE Zeit seit dem Start geprüft (nicht im rollenden Fenster);
--   der gespeicherte Starttag wird nie zurückdatiert. Soll/Ist ab start_offen_am (Tag des Festhaltens; neu bei Neubeginn oder anderen Bedingungen).
-- Gegenprüfung 1339: Am Starttag ist ein offenes Ziel ausnahmslos neutral ('gestartet'), auch wenn bis zum Zieldatum nur Pausen liegen
--   (dann noetig_je_lerntag null und keine_lerntage_bis_ziel = true); ab dem Tag danach 'hinterher' (keine_lerntage_mehr); erreicht bleibt 'geschafft'.
--   Neue Spalte start_umfang (Umfang in Etappen beim Festhalten): neue/entfallene Etappen der Inhalte verschieben die Soll/Ist-Basis, nicht das Ist.
-- Kein DROP, kein DELETE. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s, statement_timeout 120 s. Beim Einspielen: alle aktuellen Ziele gepflegt
-- (beim Zweitlauf nicht).
do $zd2$
declare
  m_alt_0 constant text := 'd985af23785c57ef9e09aac2806fa9fb'; m_neu_0 constant text := '14d370cfb8e6e351bc20e106023a717a';
  m_alt_1 constant text := 'c0903f828b895f3e65dc7ecfbe63dd79'; m_neu_1 constant text := '5bc92f63085059bc3ec6f6e4e72c8e8d';
  m_alt_2 constant text := '75e092086e65513d5f201cfca504b0af'; m_neu_2 constant text := '8018e69c6d5145f07a97c04ad9ee75bd';
  m_alt_3 constant text := '0bee33fe19f84dda84dccf44aa529295'; m_neu_3 constant text := '9d758e46ebee6e520e1bb65e348393f5';
  m_alt_4 constant text := 'b16cace1d80bc35456848e71eae70869'; m_neu_4 constant text := 'ebf0991d5969e14fb98a3eed682c1ee3';
  fehler text[] := '{}'; z_f text[] := '{}'; z_sp text; d text; r record; n_neu int; n_alt int; n_z int := 0; v_a jsonb; v_l bigint; v_kurz text := '';
  v_vorher jsonb; v_nachher jsonb;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.ziel') is null or to_regclass('schule.ziel_cache') is null then fehler := fehler || text 'ZD-S1 fehlt (schule.ziel / ziel_cache)'; end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.ziel_rechnen_aus(bigint, schule.ziel, jsonb, timestamp with time zone, text)');
  z_f := z_f || case when d = m_alt_0 then 'alt' when d = m_neu_0 then 'neu' else 'sonst' end;
  if d is null or (d <> m_alt_0 and d <> m_neu_0) then fehler := fehler || format('%s hat nicht den geprüften Stand (md5 %s, erwartet %s oder %s)', 'schule.ziel_rechnen_aus(bigint, schule.ziel, jsonb, timestamp with time zone, text)', d, m_alt_0, m_neu_0); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.ziel_pflegen(bigint, timestamp with time zone)');
  z_f := z_f || case when d = m_alt_1 then 'alt' when d = m_neu_1 then 'neu' else 'sonst' end;
  if d is null or (d <> m_alt_1 and d <> m_neu_1) then fehler := fehler || format('%s hat nicht den geprüften Stand (md5 %s, erwartet %s oder %s)', 'schule.ziel_pflegen(bigint, timestamp with time zone)', d, m_alt_1, m_neu_1); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('api.schule_ziel_setzen(text, jsonb)');
  z_f := z_f || case when d = m_alt_2 then 'alt' when d = m_neu_2 then 'neu' else 'sonst' end;
  if d is null or (d <> m_alt_2 and d <> m_neu_2) then fehler := fehler || format('%s hat nicht den geprüften Stand (md5 %s, erwartet %s oder %s)', 'api.schule_ziel_setzen(text, jsonb)', d, m_alt_2, m_neu_2); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('api.schule_ziel_vorschau(text, jsonb)');
  z_f := z_f || case when d = m_alt_3 then 'alt' when d = m_neu_3 then 'neu' else 'sonst' end;
  if d is null or (d <> m_alt_3 and d <> m_neu_3) then fehler := fehler || format('%s hat nicht den geprüften Stand (md5 %s, erwartet %s oder %s)', 'api.schule_ziel_vorschau(text, jsonb)', d, m_alt_3, m_neu_3); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('api.schule_ziel_lesen(text, jsonb)');
  z_f := z_f || case when d = m_alt_4 then 'alt' when d = m_neu_4 then 'neu' else 'sonst' end;
  if d is null or (d <> m_alt_4 and d <> m_neu_4) then fehler := fehler || format('%s hat nicht den geprüften Stand (md5 %s, erwartet %s oder %s)', 'api.schule_ziel_lesen(text, jsonb)', d, m_alt_4, m_neu_4); end if;
  z_sp := case (select count(*) from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'ziel' and c.column_name in ('start_tag', 'start_offen', 'start_offen_am', 'start_umfang'))
            when 0 then 'alt' when 4 then 'neu' else 'sonst' end;
  if z_sp = 'sonst' then fehler := fehler || text 'nur ein Teil der Spalten schule.ziel.start_tag / start_offen / start_offen_am / start_umfang vorhanden'; end if;
  if cardinality(fehler) = 0 then
    n_neu := (select count(*) from unnest(z_f || z_sp) x where x = 'neu');
    n_alt := (select count(*) from unnest(z_f || z_sp) x where x = 'alt');
    if n_neu > 0 and n_alt > 0 then fehler := fehler || format('Zwischenzustand: Funktionen %s, Spalten %s', array_to_string(z_f, ','), z_sp); end if;
  end if;
  if cardinality(fehler) > 0 then raise exception 'ZD-S2 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;

  v_vorher := (select coalesce(jsonb_object_agg(z.id::text, jsonb_build_object('lage', a->>'lage', 'grund', a->>'grund', 'prognose', a->>'prognose_datum',
                     'offen', a->'offene_etappen', 'noetig', a->'noetig_je_lerntag', 'start', a->>'start_tag', 'seit_start', a->'seit_start')), '{}'::jsonb)
             from schule.ziel z cross join lateral (select schule.ziel_abruf(z.lernender_id) a) x where z.status <> 'abgeloest');
  if n_alt = 0 then
    v_kurz := 'schon eingespielt, nichts geändert';
  else
    execute 'alter table schule.ziel add column start_tag date, add column start_offen integer, add column start_offen_am date, add column start_umfang integer';
    execute $zdx$update schule.ziel z set start_tag = (z.am at time zone coalesce(l.zeitzone, 'UTC'))::date
                   from schule.lernender l where l.id = z.lernender_id$zdx$;
    execute 'alter table schule.ziel alter column start_tag set not null';
    execute $zdx$comment on column schule.ziel.start_tag is 'ZD-S2: Tag des Setzens bzw. des ausdrücklichen Neubeginns (Zone des Kindes) – das Tempo zählt erst ab hier'$zdx$;
    execute $zdx$comment on column schule.ziel.start_offen is 'ZD-S2: offene Etappen beim Festhalten (erste Pflege nach Setzen, Neubeginn oder geänderten Bedingungen) – Grundlage für soll_ist'$zdx$;
    execute $zdx$comment on column schule.ziel.start_offen_am is 'ZD-S2: Tag, an dem start_offen festgehalten wurde – ab hier läuft das Soll von soll_ist'$zdx$;
    execute $zdx$comment on column schule.ziel.start_umfang is 'ZD-S2: Umfang des Ziels in Etappen beim Festhalten von start_offen – neue/entfallene Etappen danach verschieben die Soll/Ist-Basis, nicht das Ist'$zdx$;
    execute $zdx$create or replace function schule.ziel_rechnen_aus(p_l bigint, z schule.ziel, p_pausen jsonb, p_zeit timestamp with time zone, p_zone text)
 returns jsonb language plpgsql stable set search_path to ''
as $function$
declare v_heute date; v_tz text; v_b jsonb; v_voll int := 0; v_teil int := 0; v_rest int := 0; v_offen int;
  v_erreicht int; v_gesamt int; v_ohne int; v_frei int; v_verbl numeric; v_noetig_lt numeric; v_art text; v_p jsonb := '{}'::jsonb; v_tl date[];
  v_n_tage int; v_n_land int; v_von date; v_tage_ohne_pause int; v_je_lt numeric; v_je_wo numeric; v_schritte int; v_prog date; v_abstand int;
  v_lage text; v_grund text; v_k jsonb; v_pm datemultirange; v_n numeric := z.lerntage_woche::numeric / 7; v_status text; v_gesichert boolean;
  v_geschafft_am date; v_start date; v_seit_lt int; v_seit_land int; v_seit_frei int; v_start_offen int; v_ges_frei int; v_verg_frei int; v_soll int;
  v_basis_tag date; v_umfang int; v_umfang_diff int; v_offen_basis int;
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
                    'ohne_pflicht', bd.e = 0, 'erfuellt', bd.fehlt = 0) order by bd.nr), '[]'::jsonb) from bd),
         -- ZD-S2: Umfang des Ziels (Etappen der Flüge aller 100-%-Bedingungen, ein Flug einmal, + Ziel-Etappen der Teil-Bedingungen) –
         -- ändert sich nur durch neue/entfallene Etappen, nicht durch Landungen; hält soll_ist bei Inhaltsänderungen stimmig
         (select coalesce((select sum(t.etappen) from (select distinct on (x.thema_id) x.thema_id, x.etappen from x
                            where x.thema_id in (select bt.thema_id from bt join b on b.nr = bt.nr where b.soll = 100) order by x.thema_id) t), 0)
               + coalesce((select sum(bd.ziel_et) from bd where bd.soll < 100), 0))::int
    into v_voll, v_teil, v_rest, v_b, v_umfang;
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
  v_k := v_p->z.tempo_art;
  -- ZD-S2: seit dem Start und Soll-Ist (gleichmäßiges Tempo über die Tage ohne Pause vom Start bis zum Zieldatum)
  select count(*) into v_seit_land from schule.karte_stand k
   where k.lernender_id = p_l and k.sitzt and k.gesetzt_am is null and k.landung_art is not null
     and (k.landung->>'am') is not null and (k.landung->>'am')::timestamptz = k.sitzt_am
     and (k.sitzt_am at time zone v_tz)::date between v_start and v_heute;
  v_start_offen := coalesce(z.start_offen, v_offen);
  v_umfang_diff := case when z.start_offen is null then 0 else v_umfang - coalesce(z.start_umfang, v_umfang) end;   -- neue (+) / entfallene (−) Etappen seit der Basis
  v_offen_basis := greatest(0, v_start_offen + v_umfang_diff);   -- Basis, mitgezogen um die Umfangsänderung
  v_basis_tag := case when z.start_offen is null then v_heute else coalesce(z.start_offen_am, v_start) end;   -- Soll/Ist ab dem Tag, an dem start_offen festgehalten wurde
  v_ges_frei := schule.ziel_freie_tage(v_basis_tag, z.zieldatum, v_pm);
  v_verg_frei := schule.ziel_freie_tage(v_basis_tag, least(v_heute - 1, z.zieldatum), v_pm);
  v_soll := case when v_ges_frei > 0 then least(v_offen_basis, round(v_offen_basis::numeric * v_verg_frei / v_ges_frei)::int) end;
  return jsonb_build_object(
    'ziel_id', z.id, 'titel', z.titel, 'status', v_status, 'start_tag', v_start,
    'seit_start', jsonb_build_object('lerntage', v_seit_lt, 'landungen', v_seit_land, 'tage_ohne_pause', v_seit_frei),
    'soll_ist', jsonb_build_object('basis_tag', v_basis_tag, 'start_offen', v_start_offen, 'umfang_aenderung', v_umfang_diff, 'umfang', v_umfang,
                                   'soll_bis_heute', v_soll, 'ist_bis_heute', v_offen_basis - v_offen,
                                   'differenz', case when v_soll is not null then (v_offen_basis - v_offen) - v_soll end,
                                   'tage_ohne_pause_gesamt', v_ges_frei, 'tage_ohne_pause_vergangen', v_verg_frei), 'erreicht_gesichert', v_gesichert, 'zieldatum', z.zieldatum, 'tempo_art', z.tempo_art,
    'prognose_datum', v_k->'prognose_datum', 'tage_abstand', v_k->'tage_abstand', 'lage', v_k->'lage', 'grund', v_k->'grund', 'tempo', v_k->'tempo',
    'geschafft_am', v_geschafft_am,
    'offene_etappen', v_offen, 'wieder_offen', case when v_status = 'erreicht' then v_offen else 0 end,
    'offene_etappen_teile', jsonb_build_object('voll', v_voll, 'teilweise', least(v_teil, v_rest)),
    'verbleibende_tage_ohne_pause', v_frei, 'keine_lerntage_bis_ziel', v_frei = 0, 'verbleibende_lerntage', v_verbl, 'noetig_je_lerntag', v_noetig_lt,
    'kalender', jsonb_build_object('lerntage_woche', z.lerntage_woche, 'schwelle_tage', z.schwelle_tage, 'mindest_lerntage', z.mindest_lerntage,
                                   'pausen', (select coalesce(jsonb_agg(jsonb_build_object('von', lower(r), 'bis', upper(r) - 1) order by lower(r)), '[]'::jsonb)
                                                from unnest(v_pm) r where upper(r) - 1 >= v_heute)),
    'bedingungen', v_b, 'bedingungen_erfuellt', v_erreicht, 'bedingungen_gesamt', v_gesamt, 'bedingungen_ohne_pflicht', v_ohne,
    'alle_erfuellt', v_offen = 0, 'heute', v_heute, 'gerechnet_am', p_zeit, 'stand_tag', v_heute,
    'prognosen', v_p,
    'regel', 'Prozent je Bedingung wie schuljahr_stand.schularten (Etappen der Pflicht-Flüge der Klasse im Lehrplan der Schulart). Offene Etappen: Bedingungen mit 100 % = alle offenen Etappen ihrer Flüge, ein Flug zählt einmal; Bedingungen unter 100 % = fehlende Etappen bis zur Schwelle (aufgerundet) abzüglich der offenen Etappen ihrer Flüge, die schon in den 100-%-Bedingungen stehen; diese Reste werden addiert, höchstens bis zu den übrigen offenen Etappen ihrer Flüge. Kalender: jeder Tag außerhalb der Pausen zählt als n/7 Lerntag (n = Lerntage je Woche). verbleibende_lerntage = Tage ohne Pause von heute bis zum Zieldatum × n/7; noetig_je_lerntag = offene Etappen ÷ verbleibende_lerntage. Tempo ''lerntag'' = eigene Landungen an den letzten Lerntagen (Tage mit Versuch) ÷ Zahl dieser Lerntage; Tempo ''woche'' = eigene Landungen der letzten Kalenderwochen ÷ (Tage ohne Pause ÷ 7). Prognose = der Tag ohne Pause (ab heute), an dem die offenen Etappen bei diesem Tempo gelandet sind. Keine Tage ohne Pause mehr bis zum Zieldatum: hinterher ohne Prognose. Ohne Tempo bei einem Kind, das schon gelernt hat: hinterher ohne Prognose. Erreicht: geschafft, keine Prognose. ZD-S2: Das Tempo zählt erst ab dem Starttag (Tag des Setzens bzw. des ausdrücklichen Neubeginns, Zone des Kindes): Lerntage und eigene Landungen vor dem Starttag zählen nicht. Solange seit dem Start weniger als mindest_lerntage Lerntage liegen (bei Tempo je Woche zusätzlich weniger als 7 Tage ohne Pause), gibt es keine Prognose und die neutrale Lage ''gestartet''. soll_ist: Etappen, die seit dem Start bei gleichmäßigem Tempo (Tage ohne Pause vom Start bis zum Zieldatum) bis gestern hätten wegfallen sollen, gegen die tatsächlich weggefallenen offenen Etappen.');
end
$function$
$zdx$;
    execute $zdx$create or replace function schule.ziel_pflegen(p_l bigint, p_zeit timestamp with time zone default null)
 returns jsonb language plpgsql volatile set search_path to ''
as $function$
declare z schule.ziel; r jsonb; v_zeit timestamptz; v_tz text;
begin
  select coalesce(l.zeitzone, 'UTC') into v_tz from schule.lernender l where l.id = p_l for update;
  v_zeit := coalesce(p_zeit, clock_timestamp());   -- fachlicher Zeitpunkt NACH Erwerb der Sperre (oder der des aufrufenden Vorgangs, z. B. Setzen)
  select * into z from schule.ziel where lernender_id = p_l and status <> 'abgeloest';
  if not found then return null; end if;
  r := schule.ziel_rechnen_aus(p_l, z, null, v_zeit, v_tz);   -- Zone unter der Sperre gelesen
  if z.start_offen is null then   -- ZD-S2: offene Etappen beim Start festhalten (erste Pflege nach Setzen/Neubeginn)
    update schule.ziel set start_offen = (r->'soll_ist'->>'start_offen')::int, start_offen_am = (r->>'stand_tag')::date,
                           start_umfang = (r->'soll_ist'->>'umfang')::int where id = z.id;
  end if;
  if z.status = 'aktiv' and r->>'status' = 'erreicht' then
    update schule.ziel set status = 'erreicht', erreicht_am = (r->>'geschafft_am')::date where id = z.id and status = 'aktiv';
    r := r || jsonb_build_object('erreicht_gesichert', true);
  end if;
  insert into schule.ziel_cache (lernender_id, ziel_id, ergebnis, gerechnet_am, stand_tag)
  values (p_l, z.id, r - 'gerechnet_am' - 'stand_tag', (r->>'gerechnet_am')::timestamptz, (r->>'stand_tag')::date)
    on conflict (lernender_id) do update set ziel_id = excluded.ziel_id, ergebnis = excluded.ergebnis, gerechnet_am = excluded.gerechnet_am, stand_tag = excluded.stand_tag;
  -- stand_heute: Regel wie im Abruf – stand_tag = Ortsdatum beim Ausliefern (Kalendertag, nicht Aktualität)
  return r || jsonb_build_object('stand_heute', (r->>'stand_tag')::date = (clock_timestamp() at time zone coalesce(v_tz, 'UTC'))::date);
end
$function$
$zdx$;
    execute $zdx$create or replace function api.schule_ziel_setzen(p_schluessel text, p_daten jsonb)
 returns jsonb language plpgsql security definer set search_path to ''
as $function$
declare v_l bigint := nullif(p_daten->>'lernender_id', '')::bigint; v_id bigint := nullif(p_daten->>'ziel_id', '')::bigint; v_wer text;
  v_alt schule.ziel; v_basis schule.ziel; z schule.ziel; v_zeit timestamptz; v_heute date; v_neu boolean;
begin
  perform schule.wer_tn(p_schluessel);
  if not schule.ist_leiter(p_schluessel) then raise exception 'Nur Eltern oder Lehrer' using errcode = 'P0001'; end if;
  if v_l is null or not exists (select 1 from schule.lernender l where l.id = v_l) then raise exception 'Kind nicht gefunden' using errcode = 'P0001'; end if;
  v_wer := 'tn:' || schule.zugriff(p_schluessel, v_l);
  perform 1 from schule.lernender where id = v_l for update;   -- Setzen, Ablösen und Pflegen für dasselbe Kind nacheinander
  v_zeit := clock_timestamp();                                 -- EIN fachlicher Zeitpunkt nach der Sperre: Prüfung, Ablage, erste Rechnung
  v_heute := (v_zeit at time zone coalesce((select l.zeitzone from schule.lernender l where l.id = v_l), 'UTC'))::date;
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
  if v_id is not null then   -- aktives Ziel ändern (wirkt sofort auf die Rechnung)
    update schule.ziel set zieldatum = z.zieldatum, bedingungen = z.bedingungen, titel = z.titel, lerntage_woche = z.lerntage_woche, tempo_art = z.tempo_art,
      tempo_lerntage = z.tempo_lerntage, tempo_wochen = z.tempo_wochen, mindest_lerntage = z.mindest_lerntage, schwelle_tage = z.schwelle_tage,
      start_tag = case when v_neu then v_heute else start_tag end,   -- ZD-S2
      start_offen = case when v_neu or bedingungen is distinct from z.bedingungen then null else start_offen end,       -- Soll/Ist-Basis neu bei Neubeginn oder anderem Umfang
      start_offen_am = case when v_neu or bedingungen is distinct from z.bedingungen then null else start_offen_am end,
      start_umfang = case when v_neu or bedingungen is distinct from z.bedingungen then null else start_umfang end,
      geaendert_am = v_zeit, geaendert_von = v_wer
     where id = v_id;
  else                       -- neues Ziel: das bisherige (aktiv oder erreicht) wird abgelöst, nicht gelöscht
    update schule.ziel set status = 'abgeloest', abgeloest_am = v_zeit, geaendert_von = v_wer where id = v_alt.id;
    insert into schule.ziel (lernender_id, titel, zieldatum, bedingungen, lerntage_woche, tempo_art, tempo_lerntage, tempo_wochen, mindest_lerntage, schwelle_tage, wer, am, start_tag)
    values (v_l, z.titel, z.zieldatum, z.bedingungen, z.lerntage_woche, z.tempo_art, z.tempo_lerntage, z.tempo_wochen, z.mindest_lerntage, z.schwelle_tage, v_wer, v_zeit, v_heute)
    returning id into v_id;
  end if;
  return jsonb_build_object('ok', true, 'ziel_id', v_id, 'neu_gezaehlt', v_neu, 'abgeloest', case when p_daten->>'ziel_id' is null then v_alt.id end,
    'heute', v_heute, 'spaetestes_zieldatum', (v_heute + interval '5 years')::date, 'ziel', schule.ziel_pflegen(v_l, v_zeit));
end
$function$
$zdx$;
    execute $zdx$create or replace function api.schule_ziel_vorschau(p_schluessel text, p_daten jsonb)
 returns jsonb language plpgsql security definer set search_path to ''
as $function$
declare v_l bigint := nullif(p_daten->>'lernender_id', '')::bigint; v_id bigint := nullif(p_daten->>'ziel_id', '')::bigint; v_wer text;
  v_alt schule.ziel; v_basis schule.ziel; z schule.ziel; v_p jsonb := p_daten->'pausen'; v_x jsonb; v_zeit timestamptz := clock_timestamp(); v_heute date; v_zone text; v_neu boolean; zb schule.ziel;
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
  if v_neu or z.bedingungen is distinct from v_alt.bedingungen then z.start_offen := null; z.start_offen_am := null; z.start_umfang := null; end if;   -- wie Setzen: Soll/Ist-Basis
  z.id := v_id;
  zb := z; zb.start_tag := date '1900-01-01';   -- nur Information für den Leiter: bisheriges Tempo ohne Starttag (geht in nichts ein)
  return jsonb_build_object('ok', true, 'vorschau', true, 'heute', v_heute, 'spaetestes_zieldatum', (v_heute + interval '5 years')::date,
    'neu_gezaehlt', v_neu,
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
                  'bedingungen', z.bedingungen, 'start_tag', z.start_tag, 'start_offen', z.start_offen, 'start_offen_am', z.start_offen_am, 'start_umfang', z.start_umfang, 'erreicht_am', z.erreicht_am, 'abgeloest_am', z.abgeloest_am, 'lerntage_woche', z.lerntage_woche,
                  'tempo_art', z.tempo_art, 'tempo_lerntage', z.tempo_lerntage, 'tempo_wochen', z.tempo_wochen, 'mindest_lerntage', z.mindest_lerntage,
                  'schwelle_tage', z.schwelle_tage, 'am', z.am, 'geaendert_am', z.geaendert_am) order by z.id desc), '[]'::jsonb)
                  from schule.ziel z where z.lernender_id = v_l),
    'standard', jsonb_build_object('lerntage_woche', 5, 'tempo_art', 'woche', 'tempo_lerntage', 10, 'tempo_wochen', 4, 'mindest_lerntage', 3, 'schwelle_tage', 5),
    'pausen', (select coalesce(jsonb_agg(jsonb_build_object('id', p.id, 'von', p.von, 'bis', p.bis, 'grund', p.grund) order by p.von), '[]'::jsonb)
                 from schule.pause p where p.lernender_id = v_l and p.geloescht_am is null));
end
$function$
$zdx$;
    v_kurz := 'eingespielt';
  end if;
  if (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.ziel_rechnen_aus(bigint, schule.ziel, jsonb, timestamp with time zone, text)')) is distinct from m_neu_0
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.ziel_pflegen(bigint, timestamp with time zone)')) is distinct from m_neu_1
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('api.schule_ziel_setzen(text, jsonb)')) is distinct from m_neu_2
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('api.schule_ziel_vorschau(text, jsonb)')) is distinct from m_neu_3
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('api.schule_ziel_lesen(text, jsonb)')) is distinct from m_neu_4 then
    raise exception 'ZD-S2 ABBRUCH – nichts geändert: Änderung nicht vollständig angekommen'; end if;
  -- nur beim Einspielen: alle aktuellen Ziele pflegen (der gepflegte Stand folgt sofort der neuen Regel); beim Zweitlauf nichts schreiben
  if n_alt > 0 then
    for r in select z.lernender_id from schule.ziel z where z.status <> 'abgeloest' order by z.lernender_id loop
      perform schule.ziel_pflegen(r.lernender_id);
    end loop;
  end if;
  v_nachher := (select coalesce(jsonb_object_agg(z.id::text, jsonb_build_object('lage', a->>'lage', 'grund', a->>'grund', 'prognose', a->>'prognose_datum',
                     'offen', a->'offene_etappen', 'noetig', a->'noetig_je_lerntag', 'start', a->>'start_tag', 'seit_start', a->'seit_start')), '{}'::jsonb)
             from schule.ziel z cross join lateral (select schule.ziel_abruf(z.lernender_id) a) x where z.status <> 'abgeloest');

  -- ---------- Selbstprüfung (beide Pakete): jedes aktuelle Ziel hat start_tag, ist gepflegt und folgt der neuen Regel ----------
  for r in select z.* , coalesce(l.zeitzone, 'UTC') tz from schule.ziel z join schule.lernender l on l.id = z.lernender_id where z.status <> 'abgeloest' loop
    v_a := schule.ziel_abruf(r.lernender_id);
    if r.start_tag is null or v_a is null or v_a->>'start_tag' is null or v_a->'seit_start' is null or v_a->'soll_ist' is null
       or (v_a->>'start_tag')::date <> r.start_tag then
      raise exception 'ZD-S2 ABBRUCH – nichts geändert: Ziel %: Starttag/Felder fehlen', r.id; end if;
    if v_a->>'lage' = 'hinterher' and coalesce(v_a->>'grund', '') not in ('keine_lerntage_mehr', 'keine_landung', 'keine_landung_im_fenster', '')
       or (v_a->>'grund' = 'seit_start_zu_wenig') <> (v_a->>'lage' = 'gestartet') then
      raise exception 'ZD-S2 ABBRUCH – nichts geändert: Ziel %: Lage % / Grund % unstimmig', r.id, v_a->>'lage', v_a->>'grund'; end if;
    if (v_a->'tempo'->>'von')::date < r.start_tag
       or (schule.kind_heute(r.lernender_id) <= r.start_tag and v_a->>'lage' not in ('gestartet', 'geschafft')) then   -- am Starttag ausnahmslos neutral (außer geschafft)
      raise exception 'ZD-S2 ABBRUCH – nichts geändert: Ziel %: Tempo-Fenster vor dem Starttag oder am Starttag nicht neutral', r.id; end if;
    n_z := n_z + 1;
  end loop;

  -- ---------- nur Probelauf: ein Ziel NUR in dieser Transaktion für ein Kind ohne aktuelles Ziel (Testkind bevorzugt): Start heute -> gestartet ----------
  select l.id into v_l from schule.lernender l
   where l.klasse is not null and not exists (select 1 from schule.ziel z where z.lernender_id = l.id and z.status <> 'abgeloest')
   order by l.ist_test desc, l.id limit 1;
  if v_l is not null then
    insert into schule.ziel (lernender_id, titel, zieldatum, bedingungen, wer, start_tag)
    select v_l, 'Probe', schule.kind_heute(v_l) + 60, jsonb_build_array(jsonb_build_object('schulart', coalesce(l.schulart, 'gym_by'),
             'klasse', greatest(l.klasse, case when l.schulart = 'ib_myp' then 6 else 5 end), 'prozent', 100)), 'ZD-S2 Probe', schule.kind_heute(v_l)
      from schule.lernender l where l.id = v_l;
    v_a := schule.ziel_pflegen(v_l);
    if (v_a->>'start_tag')::date <> schule.kind_heute(v_l) or v_a->>'lage' not in ('gestartet', 'geschafft')
       or v_a->>'prognose_datum' is not null and v_a->>'lage' = 'gestartet' or (v_a->'soll_ist'->>'ist_bis_heute')::int <> 0
       or (select start_offen from schule.ziel where lernender_id = v_l and status <> 'abgeloest') is distinct from (v_a->>'offene_etappen')::int then
      raise exception 'ZD-S2 PROBELAUF ABBRUCH: Probe-Ziel (Start heute) nicht neutral: %', v_a; end if;
    v_kurz := v_kurz || format(' Probe-Ziel Kind-ID %s: lage %s, nötig %s je Lerntag;', v_l, v_a->>'lage', v_a->>'noetig_je_lerntag');
  end if;
  raise exception 'ZD-S2 PROBELAUF bestanden – {Änderung: %, Ziele geprüft: %, vorher: %, nachher: %}%  ALLES zurückgerollt (nichts eingespielt)', case when n_alt = 0 then 'war schon eingespielt' else 'angewandt' end, n_z, v_vorher, v_nachher, v_kurz;
end $zd2$;
