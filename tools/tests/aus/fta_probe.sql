-- FT-A „Flugtest erst, wenn alle Etappen geschafft sind“ (Probelauf – rollt am Ende ALLES zurück).
-- Erzeugt von tools/tests/fta_einspielen.py – nicht von Hand ändern. Test: tools/tests/fta_test.py. Schnittstelle: inhalte/plan/fta-schnittstelle.md.
-- Voraussetzung: VTEST-S (live). WAS:
--   neu schule.test_bereit(bigint, bigint): die eine Regel (nur lesen) – Flugtest erst, wenn ALLE Etappen der Einheit (Pflicht und Kür) geschafft sind; Nachtragstest erst, wenn alle
--     neuen Pflicht-Etappen geschafft sind; wieder geöffnete Etappen gelten nicht; Etappen ohne landbare Übungsaufgabe sperren nicht.
--   schule.test_starten_intern(bigint, jsonb): art 'bereit' = nur lesen (Antwort ok + test_bereit …); art 'blocktest' ohne laufende Sitzung und mit offenen Etappen ->
--     ok false, grund 'etappen_offen', offene_etappen [{lernziel, titel, pflicht, wieder_offen}], keine Sitzung. Korrektur, Nachtest, laufende Sitzungen: wie bisher.
-- Geändert (prosrc-md5 alt -> neu; neu -> nichts; sonst Abbruch):
--   schule.test_starten_intern(bigint, jsonb)  fd87f0545441a31dd83d309d8dc73867 -> 4c310a915ec15a6149dfecb1813ab3f3
--   neu schule.test_bereit(bigint, bigint)  1fb5c3d3edbd474450e2f606dd3cd039
-- Kein DROP, kein DELETE, keine Daten geändert. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s, statement_timeout 120 s.
do $fta$
declare
  m_alt constant text := 'fd87f0545441a31dd83d309d8dc73867'; m_neu constant text := '4c310a915ec15a6149dfecb1813ab3f3'; m_tb constant text := '1fb5c3d3edbd474450e2f606dd3cd039';
  fehler text[] := '{}'; z_ts text; z_tb text; d text; e_vor text; r record; v_b jsonb; v_r jsonb; n_p int := 0; v_kurz text := ''; v_ein text; v_gesperrt jsonb;
  v_l bigint; v_l2 bigint; v_e bigint; v_e2 bigint; v_x bigint; v_lz text; v_ts bigint; v_fall text; v_ok boolean; v_gleich boolean; n_ok int := 0; v_falsch text[] := '{}'; v_nicht text[] := '{}';
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  foreach d in array array['schule.testsitzung', 'schule.lernziel_stand', 'schule.karte_stand', 'schule.einheit', 'schule.aufgabe'] loop
    if to_regclass(d) is null then fehler := fehler || format('Tabelle fehlt: %s', d); end if;
  end loop;
  foreach d in array array['schule.etappe_fertig(schule.karte_stand, text)', 'schule.flug_ohne_test(bigint, bigint)', 'schule.pflicht_lernziele(bigint, bigint)',
                           'schule.aufgabe_zaehlt(schule.aufgabe)', 'schule.lernziele_anlegen(bigint, bigint)'] loop
    if to_regprocedure(d) is null then fehler := fehler || format('Funktion fehlt: %s', d); end if;
  end loop;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.test_starten_intern(bigint, jsonb)');
  z_ts := case when d = m_alt then 'alt' when d = m_neu then 'neu' else 'sonst' end;
  if z_ts = 'sonst' then fehler := fehler || format('test_starten_intern hat nicht den geprüften Stand (md5 %s, erwartet %s oder %s)', d, m_alt, m_neu); end if;
  e_vor := (select concat_ws('|', l.lanname, p.provolatile, p.prosecdef, pg_get_function_result(p.oid), pg_get_function_arguments(p.oid), coalesce(p.proconfig::text, ''), coalesce(p.proacl::text, '')) from pg_proc p join pg_language l on l.oid = p.prolang where p.oid = to_regprocedure('schule.test_starten_intern(bigint, jsonb)'));
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.test_bereit(bigint, bigint)');
  z_tb := case when d is null then 'alt' when d = m_tb then 'neu' else 'sonst' end;
  if z_tb = 'sonst' then fehler := fehler || format('test_bereit ist vorhanden, aber nicht im neuen Stand (md5 %s)', d); end if;
  if cardinality(fehler) = 0 and z_ts <> z_tb then fehler := fehler || format('Zwischenzustand: test_starten_intern %s, test_bereit %s', z_ts, z_tb); end if;
  if cardinality(fehler) > 0 then raise exception 'FT-A ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;

  if z_ts = 'neu' then
    v_kurz := 'schon eingespielt, nichts geändert;'; v_ein := v_kurz;
  else
    execute $ftx$create or replace function schule.test_bereit(p_l bigint, p_e bigint)
 returns jsonb language plpgsql stable set search_path to ''
as $function$
declare e schule.einheit; v_lauf boolean; v_ohne boolean; v_block boolean; v_pf text[]; v_liste text[]; v_je_sa boolean; v_art text; v_offen jsonb; v_ohne_uebung jsonb; v_n int;
begin
  -- FT-A: Flugtest (art blocktest, noch kein abgeschlossener) erst, wenn ALLE Etappen der Einheit (inhalt.etappen dieses Teils, Pflicht und Kür) geschafft sind;
  --       Nachtragstest (Flugtest schon abgeschlossen) erst, wenn alle NEUEN Pflicht-Etappen (lernziel_stand 'offen') geschafft sind.
  --       geschafft = schule.etappe_fertig (sitzt; oder nie gelandet und im Test nachgewiesen/korrigiert/gesichert) – wie „fertig“ in etappen_stand.
  --       Eine nach Wiederholungsfehlern wieder geöffnete Etappe (sitzt = false, sitzt_am gesetzt) ist NICHT geschafft (erst Nachbessern).
  --       Etappen ohne freigegebene, zählende Übungsaufgabe können nicht landen: sie sperren nicht (Liste ohne_uebung).
  select * into e from schule.einheit x where x.id = p_e;
  if e.id is null then return null; end if;
  v_lauf := exists (select 1 from schule.testsitzung t where t.lernender_id = p_l and t.einheit_id = p_e and t.status = 'laeuft');
  v_ohne := coalesce(schule.flug_ohne_test(p_l, p_e), false);
  v_block := exists (select 1 from schule.testsitzung t where t.lernender_id = p_l and t.einheit_id = p_e and t.art = 'blocktest' and t.status = 'abgeschlossen');
  v_pf := coalesce(schule.pflicht_lernziele(p_l, p_e), '{}');
  -- Gegenprüfung 1353: Pflicht/Kür so, wie sie NACH lernziele_anlegen (läuft beim Start zuerst) gälte – ohne zu schreiben. Dieselbe Regel wie dort:
  --   Zeilen für alle Lernziele der Listen (Gruppe/Schulart, lernziele_pflicht, lernziele_vertiefung) fehlen -> neu mit pflicht = in v_pf, Status 'offen';
  --   bestehende Zeilen werden nur bei Einheiten mit Listen je Schulart/Gruppe abgeglichen; sonst bleibt die gespeicherte Pflicht.
  v_je_sa := jsonb_typeof(e.inhalt#>'{bewertung,pflicht_je_schulart}') = 'object' and e.inhalt#>'{bewertung,pflicht_je_schulart}' <> '{}'::jsonb;
  v_liste := array(select distinct x from (select unnest(v_pf) x
                                           union all select jsonb_array_elements_text(coalesce(e.inhalt#>'{bewertung,lernziele_pflicht}', '[]'::jsonb))
                                           union all select jsonb_array_elements_text(coalesce(e.inhalt#>'{bewertung,lernziele_vertiefung}', '[]'::jsonb))) y);
  with eff as (select coalesce(s.lernziel, li.lz) lz,
                      case when s.lernziel is null then li.lz = any(v_pf) when v_je_sa and li.lz is not null then li.lz = any(v_pf) else s.pflicht end pflicht,
                      coalesce(s.status, 'offen') status, s.status status_gespeichert
                 from (select * from schule.lernziel_stand x where x.lernender_id = p_l and x.einheit_id = p_e) s
                 full join (select unnest(v_liste) lz) li on li.lz = s.lernziel),
  et as (select o.x->>'lernziel' lz, coalesce(nullif(o.x->>'titel', ''), o.x->>'lernziel') titel, o.nr
                from jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality o(x, nr) where coalesce(o.x->>'lernziel', '') <> ''),
  z as (select et.lz, et.titel, et.nr,
               exists (select 1 from schule.aufgabe a where a.einheit_id = p_e and a.variante_gruppe = et.lz and a.pool = 'uebung' and a.freigegeben
                         and schule.aufgabe_zaehlt(a)) uebbar,
               coalesce(s.pflicht, false) pflicht, coalesce(s.status, 'offen') status,
               coalesce(schule.etappe_fertig(k, s.status_gespeichert), false) fertig, not coalesce(k.sitzt, false) and k.sitzt_am is not null wieder_offen
          from et
          left join eff s on s.lz = et.lz
          left join schule.karte_stand k on k.lernender_id = p_l and k.einheit_id = p_e and k.lernziel = et.lz),
  w as (select z.* from z where case when v_block then z.pflicht and z.status = 'offen' else true end)
  select count(*),   -- Gegenprüfung 1351: alle Kandidaten zählen für die Testart (auch ohne Übung), wie der Start
         coalesce(jsonb_agg(jsonb_build_object('lernziel', w.lz, 'titel', w.titel, 'pflicht', w.pflicht, 'wieder_offen', w.wieder_offen) order by w.nr)
                    filter (where w.uebbar and not w.fertig), '[]'::jsonb),
         coalesce(jsonb_agg(w.lz order by w.nr) filter (where not w.uebbar), '[]'::jsonb)
    into v_n, v_offen, v_ohne_uebung from w;
  -- Testart GENAU wie test_starten_intern: kein abgeschlossener Flugtest -> Flugtest; sonst Nachtragstest, sobald es (nach dem Pflicht-Abgleich) eine
  -- offene Pflicht-Zeile gibt – auch für Lernziele außerhalb des Katalogs; sonst keiner (Start: „schon abgeschlossen“)
  v_art := case when not v_block then 'blocktest'
                when v_n > 0 or exists (select 1 from schule.lernziel_stand x where x.lernender_id = p_l and x.einheit_id = p_e and x.status = 'offen'
                                          and case when v_je_sa and x.lernziel = any(v_liste) then x.lernziel = any(v_pf) else x.pflicht end)
                             or exists (select 1 from unnest(v_liste) li(lz) where li.lz = any(v_pf)
                                          and not exists (select 1 from schule.lernziel_stand x where x.lernender_id = p_l and x.einheit_id = p_e and x.lernziel = li.lz))
                  then 'nachtrag' end;
  return jsonb_build_object('test_bereit', not v_lauf and not v_ohne and v_art is not null and jsonb_array_length(v_offen) = 0,
    'test_art', v_art, 'laeuft', v_lauf, 'ohne_test', v_ohne, 'blocktest_fertig', v_block, 'offene_etappen', v_offen, 'ohne_uebung', v_ohne_uebung);
end $function$
$ftx$;
    execute $ftx$revoke all on function schule.test_bereit(bigint, bigint) from public$ftx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ftx$revoke all on function schule.test_bereit(bigint, bigint) from anon$ftx$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ftx$revoke all on function schule.test_bereit(bigint, bigint) from authenticated$ftx$; end if;
    execute $ftx$comment on function schule.test_bereit(bigint, bigint) is 'FT-A: ob der Flugtest (alle Etappen der Einheit geschafft) bzw. der Nachtragstest (alle neuen Pflicht-Etappen geschafft) starten darf; test_bereit, test_art (blocktest|nachtrag|null), laeuft, ohne_test, blocktest_fertig, offene_etappen [{lernziel, titel, pflicht, wieder_offen}], ohne_uebung'$ftx$;
    execute $ftx$create or replace function schule.test_starten_intern(p_lernender bigint, p_daten jsonb)
 returns jsonb language plpgsql set search_path to ''
as $function$
declare v_einheit bigint := (p_daten->>'einheit_id')::bigint; v_art text := coalesce(p_daten->>'art','blocktest');
  e schule.einheit; t schule.testsitzung; v_ids bigint[] := '{}'; v_leer text[] := '{}'; v_nf jsonb := '[]'; r record; v_aid bigint; v_runde smallint; v_ns jsonb; v_sel bigint[]; v_je int; /* NT-S */ v_vt boolean; v_ev boolean; v_g boolean; /* VTEST-S */ v_fta jsonb; /* FT-A */
begin
  if v_art = 'bereit' then -- FT-A: nur lesen (keine Sitzung, keine Lernziele, keine Sperre) – dieselbe Regel wie beim Start
    v_fta := schule.test_bereit(p_lernender, v_einheit);
    if v_fta is null then raise exception 'Einheit nicht gefunden' using errcode = 'P0001'; end if;
    return jsonb_build_object('ok', true) || v_fta;
  end if;
  if v_art not in ('blocktest','korrektur','nachtest') then raise exception 'Unbekannte Testart' using errcode = 'P0001'; end if;
  select * into e from schule.einheit where id = v_einheit;
  if e.id is null then raise exception 'Einheit nicht gefunden' using errcode = 'P0001'; end if;
  perform schule.lernziele_anlegen(p_lernender, v_einheit);
  perform schule.offene_entscheiden(p_lernender); -- I-3/H2: offene erste Anläufe über 30 Minuten entscheiden
  perform pg_advisory_xact_lock(hashtext('schule_test'), p_lernender::int);
  v_vt := schule.verstehen_an(p_lernender, 'verstehen_test_an'); -- VTEST-S: Schalter verstehen_test_an (0 aus, 1 alle, 2 nur Testkind); aus = alles wie bisher

  select * into t from schule.testsitzung where lernender_id = p_lernender and einheit_id = v_einheit and status = 'laeuft' order by id desc limit 1;
  if t.id is null and v_art in ('blocktest', 'nachtest') and schule.flug_ohne_test(p_lernender, v_einheit) then -- LB-3
    return jsonb_build_object('ok', false, 'grund', 'nichts_zu_testen', 'gesetzt', true, 'vorrat_erschoepft', '[]'::jsonb, 'noch_nicht_faellig', '[]'::jsonb);
  end if;
  if t.id is null and v_art = 'blocktest' then -- FT-A: Flugtest/Nachtragstest erst, wenn die Etappen geschafft sind (laufende Sitzung: wie bisher weiter)
    v_fta := schule.test_bereit(p_lernender, v_einheit);
    if jsonb_array_length(coalesce(v_fta->'offene_etappen', '[]'::jsonb)) > 0 then
      return jsonb_build_object('ok', false, 'grund', 'etappen_offen', 'offene_etappen', v_fta->'offene_etappen', 'test_art', v_fta->'test_art',
                                'vorrat_erschoepft', '[]'::jsonb, 'noch_nicht_faellig', '[]'::jsonb);
    end if;
  end if;
  if t.id is null then
    if v_art = 'blocktest' then
      if exists (select 1 from schule.testsitzung where lernender_id = p_lernender and einheit_id = v_einheit and art = 'blocktest' and status = 'abgeschlossen') then
        -- W177 Nachtragstest: nach dem Flugtest neu hinzugekommene Pflicht-Etappen (Status 'offen') nachträglich testen
        if not exists (select 1 from schule.lernziel_stand s where s.lernender_id = p_lernender and s.einheit_id = v_einheit and s.pflicht and s.status = 'offen') then
          raise exception 'Der Blocktest ist schon abgeschlossen. Weiter mit Korrektur oder Nachtest.' using errcode = 'P0001';
        end if;
        for r in select s.lernziel from schule.lernziel_stand s where s.lernender_id = p_lernender and s.einheit_id = v_einheit and s.pflicht and s.status = 'offen' order by s.lernziel loop
          if v_vt then -- VTEST-S (a): Verstehens-Etappe = hat eine freigegebene Test-Aufgabe, die eine alte ersetzt (aufgabe_vtest.ersetzt_test)
            v_ev := exists (select 1 from schule.aufgabe a join schule.aufgabe_vtest k on k.aufgabe_id = a.id where a.einheit_id = v_einheit and a.variante_gruppe = r.lernziel
                              and a.pool = 'test' and a.freigegeben and k.ersetzt_test is not null);
            select a.id into v_aid from schule.aufgabe a
              where a.einheit_id = v_einheit and a.variante_gruppe = r.lernziel and a.pool in ('test', 'korrektur') and a.freigegeben
                and not exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id)
                and not exists (select 1 from schule.testsitzung x where x.lernender_id = p_lernender and a.id = any(x.aufgaben))
                and not (v_ev and a.pool = 'test' and not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id and k.ersetzt_test is not null))
              order by (v_ev and schule.aufgabe_verstehen(a)) desc, (a.pool = 'test') desc, a.reihenfolge, a.id limit 1;
          else
          select a.id into v_aid from schule.aufgabe a
            where a.einheit_id = v_einheit and a.variante_gruppe = r.lernziel and a.pool in ('test', 'korrektur') and a.freigegeben and not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id) /* VTEST-S: bisheriger Modus ohne die neuen Aufgaben (Nachtragstest) */
              and not exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id)
              and not exists (select 1 from schule.testsitzung x where x.lernender_id = p_lernender and a.id = any(x.aufgaben))
            order by (a.pool = 'test') desc, a.reihenfolge limit 1;
          end if; -- VTEST-S (a) Nachtragstest
          if v_aid is null then v_leer := v_leer || r.lernziel; else v_ids := v_ids || v_aid; end if;
          v_aid := null;
        end loop;
        if cardinality(v_leer) > 0 then
          return jsonb_build_object('ok', false, 'grund', 'vorrat_erschoepft', 'vorrat_erschoepft', to_jsonb(v_leer), 'noch_nicht_faellig', '[]'::jsonb);
        end if;
      else
        if v_vt then -- VTEST-S (a): Verstehens-Etappe -> nur ihre erste ersetzende Test-Aufgabe; sonst alle bisherigen Test-Aufgaben der Etappe
          select coalesce(array_agg(q.id order by q.nr, q.reihenfolge, q.id), '{}') into v_ids from (
            select a.id, a.reihenfolge, coalesce(et.nr, 2147483647) nr, k.ersetzt_test is not null ist_v, k.aufgabe_id is not null ist_neu,
                   bool_or(k.ersetzt_test is not null) over (partition by a.variante_gruppe) ev,
                   row_number() over (partition by a.variante_gruppe, k.ersetzt_test is not null order by a.reihenfolge, a.id) rn
              from schule.aufgabe a
              left join schule.aufgabe_vtest k on k.aufgabe_id = a.id
              left join (select o.x->>'lernziel' lz, min(o.nr) nr from jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality o(x, nr) group by 1) et
                on et.lz = a.variante_gruppe
             where a.einheit_id = v_einheit and a.pool = 'test' and a.freigegeben) q
           where case when q.ev then q.ist_v and q.rn = 1 else not q.ist_neu end;
        else
        select coalesce(array_agg(a.id order by a.reihenfolge), '{}') into v_ids from schule.aufgabe a where a.einheit_id = v_einheit and a.pool = 'test' and a.freigegeben and not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id) /* VTEST-S: bisheriger Modus ohne die neuen Aufgaben */;
        end if; -- VTEST-S (a) Flugtest
      end if;
    elsif v_art = 'nachtest' then
      v_ns := schule.nachtest_stand(p_lernender, v_einheit);
      if not (v_ns->>'faellig')::boolean then
        return jsonb_build_object('ok', false, 'grund', case v_ns->>'grund' when 'noch_nicht_faellig' then 'noch_nicht_faellig' when 'erst_korrektur' then 'erst_korrektur' else 'nichts_zu_testen' end,
          'nachtest', v_ns, 'vorrat_erschoepft', '[]'::jsonb,
          'noch_nicht_faellig', case when v_ns->>'grund' = 'noch_nicht_faellig' then jsonb_build_array(jsonb_build_object('lernziel', 'einheit',
             'lerntage_seit', v_ns->'lerntage_seit', 'lerntage_noetig', v_ns->'lerntage_noetig')) else '[]'::jsonb end);
      end if;
      v_runde := (v_ns->>'runde')::smallint;
      v_je := schule.nachtest_je_etappe((select count(*)::int from schule.lernziel_stand s where s.lernender_id = p_lernender and s.einheit_id = v_einheit and s.pflicht)); -- NT-S
      for r in select s.lernziel from schule.lernziel_stand s where s.lernender_id = p_lernender and s.einheit_id = v_einheit and s.pflicht order by s.lernziel loop
        v_sel := schule.nachtest_auswahl(p_lernender, v_einheit, r.lernziel, v_je); -- NT-S: Menge je Etappe nach der Regel
        if cardinality(v_sel) <> v_je then v_leer := v_leer || r.lernziel; else v_ids := v_ids || v_sel; end if; -- NT-S 2: genau v_je, sonst kein Start
        v_aid := null;
      end loop;
      if cardinality(v_leer) > 0 then
        return jsonb_build_object('ok', false, 'grund', 'vorrat_erschoepft', 'vorrat_erschoepft', to_jsonb(v_leer), 'noch_nicht_faellig', '[]'::jsonb, 'nachtest', v_ns);
      end if;
    else
      for r in select s.lernziel from schule.lernziel_stand s where s.lernender_id = p_lernender and s.einheit_id = v_einheit and s.status = 'fehler' order by s.lernziel loop
        if v_vt then -- VTEST-S (b): 1. ungesehen und gleiche Art, 2. nur bei Verstehen: schon gestellte Verstehens-Korrektur (am längsten her), 3. ungesehen andere Art
          v_g := schule.verstehen_korrektur_art(p_lernender, v_einheit, r.lernziel);
          select q.id into v_aid from (
            select a.id, a.reihenfolge, schule.aufgabe_verstehen(a) ist_v,
                   not exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id)
                       and not exists (select 1 from schule.testsitzung x where x.lernender_id = p_lernender and a.id = any(x.aufgaben)) neu,
                   greatest((select max(v.am) from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id),
                            (select max(x.gestartet_am) from schule.testsitzung x where x.lernender_id = p_lernender and a.id = any(x.aufgaben))) zuletzt
              from schule.aufgabe a
             where a.einheit_id = v_einheit and a.variante_gruppe = r.lernziel and a.pool = 'korrektur' and a.freigegeben) q
           where q.neu or (v_g and q.ist_v)
           order by case when q.neu and (v_g is null or q.ist_v = v_g) then 0 when not q.neu then 1 else 2 end, q.zuletzt nulls first, q.reihenfolge, q.id limit 1;
        else
        select a.id into v_aid from schule.aufgabe a
          where a.einheit_id = v_einheit and a.variante_gruppe = r.lernziel and a.pool = 'korrektur' and a.freigegeben and not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id) /* VTEST-S: bisheriger Modus ohne die neuen Aufgaben (Korrektur) */
            and not exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id)
            and not exists (select 1 from schule.testsitzung x where x.lernender_id = p_lernender and a.id = any(x.aufgaben))
          order by a.reihenfolge limit 1;
        end if; -- VTEST-S (b) Korrektur
        if v_aid is null then v_leer := v_leer || r.lernziel; else v_ids := v_ids || v_aid; end if;
        v_aid := null;
      end loop;
    end if;
    if cardinality(v_ids) = 0 then
      return jsonb_build_object('ok', false, 'grund', case when cardinality(v_leer) > 0 then 'vorrat_erschoepft' else 'nichts_zu_testen' end,
        'vorrat_erschoepft', to_jsonb(v_leer), 'noch_nicht_faellig', v_nf);
    end if;
    insert into schule.testsitzung(lernender_id, art, block_id, thema_id, einheit_id, nachtest_runde, aufgaben, status, punkte_max, regel_version, gestartet_am)
    values (p_lernender, v_art, e.block_id, e.thema_id, v_einheit, v_runde, v_ids, 'laeuft', cardinality(v_ids),
            coalesce((select (wert #>> '{}')::int from schule.regel where schluessel = 'regel_version'), 1), now())
    returning * into t;
  end if;

  return jsonb_build_object('ok', true, 'sitzung_id', t.id, 'art', t.art, 'nachtest_runde', t.nachtest_runde, 'vorrat_erschoepft', to_jsonb(v_leer), 'noch_nicht_faellig', v_nf,
    'aufgaben', (select coalesce(jsonb_agg(schule.aufgabe_anzeige(a, false) order by array_position(t.aufgaben, a.id)), '[]') from schule.aufgabe a where a.id = any(t.aufgaben)),
    'beantwortet', (select coalesce(jsonb_agg(v.aufgabe_id), '[]') from schule.versuch v where v.testsitzung_id = t.id));
end $function$
$ftx$;
    v_kurz := 'eingespielt;'; v_ein := v_kurz;
  end if;
  v_kurz := '';
  if (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.test_starten_intern(bigint, jsonb)')) is distinct from m_neu
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.test_bereit(bigint, bigint)')) is distinct from m_tb
     or (select concat_ws('|', l.lanname, p.provolatile, p.prosecdef, pg_get_function_result(p.oid), pg_get_function_arguments(p.oid), coalesce(p.proconfig::text, ''), coalesce(p.proacl::text, '')) from pg_proc p join pg_language l on l.oid = p.prolang where p.oid = to_regprocedure('schule.test_starten_intern(bigint, jsonb)')) is distinct from e_vor then
    raise exception 'FT-A ABBRUCH – nichts geändert: Änderung nicht vollständig angekommen (md5 oder Eigenschaften)'; end if;

  -- ---------- Selbstprüfung (beide Pakete): test_bereit für jede (Kind, Einheit) mit Lernständen läuft und ist stimmig ----------
  for r in select distinct s.lernender_id l, s.einheit_id e from schule.lernziel_stand s join schule.einheit x on x.id = s.einheit_id loop
    v_b := schule.test_bereit(r.l, r.e);
    if v_b is null or jsonb_typeof(v_b->'test_bereit') <> 'boolean' or jsonb_typeof(v_b->'offene_etappen') <> 'array'
       or ((v_b->>'test_bereit')::boolean and (jsonb_array_length(v_b->'offene_etappen') > 0 or (v_b->>'laeuft')::boolean or (v_b->>'ohne_test')::boolean)) then
      raise exception 'FT-A ABBRUCH – nichts geändert: test_bereit(%, %) unstimmig: %', r.l, r.e, v_b; end if;
    n_p := n_p + 1;
  end loop;

  v_gesperrt := (select coalesce(jsonb_object_agg(q.l, q.v), '{}'::jsonb) from (
     select x.l, jsonb_agg(jsonb_build_object('e', x.e, 'offen', (select jsonb_agg(o->>'lernziel') from jsonb_array_elements(x.b->'offene_etappen') o)) order by x.e) v
       from (select y.l, y.e, schule.test_bereit(y.l, y.e) b,
                    (select coalesce(bool_and(schule.etappe_fertig(k, s.status)), false) and count(*) > 0
                       from schule.lernziel_stand s left join schule.karte_stand k on k.lernender_id = s.lernender_id and k.einheit_id = s.einheit_id and k.lernziel = s.lernziel
                      where s.lernender_id = y.l and s.einheit_id = y.e and s.pflicht) pflicht_fertig,
                    exists (select 1 from schule.lernziel_stand s where s.lernender_id = y.l and s.einheit_id = y.e and s.pflicht and s.status = 'offen') neu_offen
               from (select distinct s.lernender_id l, s.einheit_id e from schule.lernziel_stand s join schule.lernender ln on ln.id = s.lernender_id) y) x
      where not (x.b->>'laeuft')::boolean and not (x.b->>'ohne_test')::boolean and not (x.b->>'test_bereit')::boolean
        and ((not (x.b->>'blocktest_fertig')::boolean and x.pflicht_fertig) or ((x.b->>'blocktest_fertig')::boolean and x.neu_offen))
      group by x.l) q);
  declare v_kern text[] := '{}'; v_lzn text; v_weg text; begin   -- nur Probelauf

  -- ---------- nur Probelauf: Fälle am Testkind (jede Änderung nur in einer Untertransaktion, danach ohnehin alles zurückgerollt) ----------
  select l.id into v_l from schule.lernender l where l.ist_test order by l.id limit 1;
  -- Einheit: freigegeben, mind. 3 Etappen, jede mit zählender Übungs- und Testaufgabe, Testkind ohne Testsitzung dort; geteilt bevorzugt in Fall 5 (eigene Suche)
  select x.id into v_e from schule.einheit x
   where v_l is not null and x.status = 'freigegeben' and jsonb_array_length(coalesce(x.inhalt->'etappen', '[]'::jsonb)) >= 3
     and not exists (select 1 from schule.testsitzung t where t.lernender_id = v_l and t.einheit_id = x.id)
     and not coalesce(schule.flug_ohne_test(v_l, x.id), false)
     and not exists (select 1 from jsonb_array_elements(x.inhalt->'etappen') o
                      where not exists (select 1 from schule.aufgabe a where a.einheit_id = x.id and a.variante_gruppe = o->>'lernziel' and a.pool = 'uebung' and a.freigegeben and schule.aufgabe_zaehlt(a))
                         or not exists (select 1 from schule.aufgabe a where a.einheit_id = x.id and a.variante_gruppe = o->>'lernziel' and a.pool = 'test' and a.freigegeben))
   order by (select t.teil_nr from schule.thema t where t.id = x.thema_id) nulls first, x.id limit 1;
  select x.id into v_e2 from schule.einheit x join schule.thema t on t.id = x.thema_id
   where v_l is not null and x.status = 'freigegeben' and coalesce(t.teil_nr, 1) > 1 and jsonb_array_length(coalesce(x.inhalt->'etappen', '[]'::jsonb)) >= 1
     and not exists (select 1 from schule.testsitzung s where s.lernender_id = v_l and s.einheit_id = x.id) and not coalesce(schule.flug_ohne_test(v_l, x.id), false)
   order by x.id limit 1;
  if v_e is null then
    v_kurz := ', Fälle am Testkind nicht geprüft (kein Testkind/keine passende Einheit)'; v_kern := v_kern || 'alle Testkind-Fälle'::text;
  else
    foreach v_fall in array array['alle_sitzen', 'kuer_offen', 'pflicht_offen', 'wieder_offen', 'geteilt', 'nachtrag_ungeuebt', 'nachtrag_gelandet', 'laufend', 'nachtrag_ohne_uebung',
                                  'gruppe_gelandet', 'gruppe_offen'] loop
      begin
        v_x := case when v_fall = 'geteilt' then v_e2 else v_e end; v_lzn := null;
        if v_x is null then raise exception 'FTA_NICHT|kein geteilter Flug'; end if;
        if v_fall in ('gruppe_gelandet', 'gruppe_offen') then
          -- Gegenprüfung 1353: Pflicht laut aktueller Gruppenliste, gespeicherte Zeile noch Kür. Dafür eine KOPIE der Einheit als Entwurf (neue Version) mit
          -- pflicht_je_schulart[Gruppe des Testkinds] = alle Etappen und je einer Übungs- und Testkarte der letzten Etappe – nur in dieser Untertransaktion
          v_x := (select max(x.id) + 1000 from schule.einheit x);
          select o->>'lernziel' into v_lzn from schule.einheit x, jsonb_array_elements(x.inhalt->'etappen') with ordinality q(o, nr) where x.id = v_e order by q.nr desc limit 1;
          insert into schule.einheit overriding system value
          select (jsonb_populate_record(null::schule.einheit, to_jsonb(x) || jsonb_build_object('id', v_x, 'status', 'entwurf',
                    'version', (select coalesce(max(y.version), 0) + 1 from schule.einheit y where y.thema_id = x.thema_id),
                    'inhalt', x.inhalt || jsonb_build_object('bewertung', coalesce(x.inhalt->'bewertung', '{}'::jsonb) || jsonb_build_object('pflicht_je_schulart',
                                jsonb_build_object((schule.pflicht_schluessel(v_l))[1], (select jsonb_agg(o->'lernziel') from jsonb_array_elements(x.inhalt->'etappen') o))))))).*
            from schule.einheit x where x.id = v_e;
          insert into schule.aufgabe overriding system value
          select (jsonb_populate_record(null::schule.aufgabe, to_jsonb(a) || jsonb_build_object('id', (select max(y.id) from schule.aufgabe y) + a.nr, 'einheit_id', v_x))).*
            from (select a.*, row_number() over (order by a.pool) nr from (
                    (select * from schule.aufgabe a where a.einheit_id = v_e and a.variante_gruppe = v_lzn and a.pool = 'uebung' and a.freigegeben and schule.aufgabe_zaehlt(a) order by a.id limit 1)
                    union all
                    (select * from schule.aufgabe a where a.einheit_id = v_e and a.variante_gruppe = v_lzn and a.pool = 'test' and a.freigegeben order by a.id limit 1)) a) a;
          v_weg := 'Kopie';
        end if;
        if v_fall = 'nachtrag_ohne_uebung' then   -- Gegenprüfung 1351: neue Pflicht-Etappe OHNE zählende Übung, aber mit verfügbarer Test-/Korrekturkarte
          -- (a) live vorhanden (nur lesen an den Aufgaben): Etappe ohne zählende freigegebene Übung, mit ungesehener freigegebener Test-/Korrekturkarte
          select x.id, o->>'lernziel' into v_x, v_lzn from schule.einheit x, jsonb_array_elements(coalesce(x.inhalt->'etappen', '[]'::jsonb)) o
           where x.status in ('geprueft', 'freigegeben') and not exists (select 1 from schule.testsitzung t where t.lernender_id = v_l and t.einheit_id = x.id)
             and not coalesce(schule.flug_ohne_test(v_l, x.id), false)
             and not exists (select 1 from schule.aufgabe a where a.einheit_id = x.id and a.variante_gruppe = o->>'lernziel' and a.pool = 'uebung' and a.freigegeben and schule.aufgabe_zaehlt(a))
             and exists (select 1 from schule.aufgabe a where a.einheit_id = x.id and a.variante_gruppe = o->>'lernziel' and a.pool in ('test', 'korrektur') and a.freigegeben
                           and not exists (select 1 from schule.versuch v where v.lernender_id = v_l and v.aufgabe_id = a.id))
           order by x.id limit 1;
          v_weg := 'live';
          if v_x is null then
            -- (b) sonst eine KOPIE der Einheit als Entwurf mit neuer Version (live: unique (thema_id, version); nur eine freigegebene je Thema) und einer
            --     Test-/Korrekturkarte der letzten Etappe – nur in dieser Untertransaktion. Der Teststart nimmt die Einheit über ihre id (nicht über
            --     thema_einheit); Pflicht/Kür kommt aus ihrem eigenen Inhalt, „ohne Test“ aus dem Thema (wie beim Original).
            v_x := (select max(x.id) + 1000 from schule.einheit x);
            select o->>'lernziel' into v_lzn from schule.einheit x, jsonb_array_elements(x.inhalt->'etappen') with ordinality q(o, nr) where x.id = v_e order by q.nr desc limit 1;
            insert into schule.einheit overriding system value
            select (jsonb_populate_record(null::schule.einheit, to_jsonb(x) || jsonb_build_object('id', v_x, 'status', 'entwurf',
                     'version', (select coalesce(max(y.version), 0) + 1 from schule.einheit y where y.thema_id = x.thema_id)))).* from schule.einheit x where x.id = v_e;
            insert into schule.aufgabe overriding system value
            select (jsonb_populate_record(null::schule.aufgabe, to_jsonb(a) || jsonb_build_object('id', (select max(y.id) + 1 from schule.aufgabe y), 'einheit_id', v_x))).*
              from schule.aufgabe a where a.einheit_id = v_e and a.variante_gruppe = v_lzn and a.pool in ('test', 'korrektur') and a.freigegeben
             order by (a.pool = 'test') desc, a.id limit 1;   -- eine Karte genügt
            v_weg := 'Kopie';
          end if;
        end if;
        perform schule.lernziele_anlegen(v_l, v_x);
        -- alle Etappen gelandet (eigene Landung vor 3 Tagen)
        insert into schule.karte_stand (lernender_id, einheit_id, lernziel)
        select v_l, v_x, o->>'lernziel' from schule.einheit x, jsonb_array_elements(x.inhalt->'etappen') o where x.id = v_x on conflict do nothing;
        update schule.karte_stand set sitzt = true, sitzt_am = now() - interval '3 days', gesetzt_am = null, geoeffnet_am = null
         where lernender_id = v_l and einheit_id = v_x;
        select o->>'lernziel' into v_lz from schule.einheit x, jsonb_array_elements(x.inhalt->'etappen') with ordinality q(o, nr) where x.id = v_x order by q.nr desc limit 1;
        if v_lzn is not null then v_lz := v_lzn; end if;
        update schule.lernziel_stand set pflicht = (v_fall <> 'kuer_offen') where lernender_id = v_l and einheit_id = v_x and lernziel = v_lz;
        if not found then insert into schule.lernziel_stand (lernender_id, einheit_id, lernziel, status, pflicht) values (v_l, v_x, v_lz, 'offen', v_fall <> 'kuer_offen'); end if;
        if v_fall = 'kuer_offen' then
          update schule.karte_stand set sitzt = false, sitzt_am = null where lernender_id = v_l and einheit_id = v_x and lernziel = v_lz;
        elsif v_fall = 'pflicht_offen' then
          update schule.karte_stand set sitzt = false, sitzt_am = null where lernender_id = v_l and einheit_id = v_x and lernziel = v_lz;
        elsif v_fall = 'wieder_offen' then
          update schule.karte_stand set sitzt = false, geoeffnet_am = now() where lernender_id = v_l and einheit_id = v_x and lernziel = v_lz;
        elsif v_fall in ('nachtrag_ungeuebt', 'nachtrag_gelandet', 'laufend', 'nachtrag_ohne_uebung', 'gruppe_gelandet', 'gruppe_offen') then
          insert into schule.testsitzung (lernender_id, art, block_id, thema_id, einheit_id, aufgaben, status, punkte_max, gestartet_am)
          select v_l, 'blocktest', x.block_id, x.thema_id, x.id, '{}', case when v_fall = 'laufend' then 'laeuft' else 'abgeschlossen' end, 0, now() - interval '2 days'
            from schule.einheit x where x.id = v_x returning id into v_ts;
          if v_fall <> 'laufend' then
            update schule.testsitzung set abgeschlossen_am = now() - interval '2 days' where id = v_ts;
            update schule.lernziel_stand set status = 'nachgewiesen' where lernender_id = v_l and einheit_id = v_x;
            update schule.lernziel_stand set status = 'offen', pflicht = true where lernender_id = v_l and einheit_id = v_x and lernziel = v_lz;   -- neue Pflicht-Etappe
          end if;
          update schule.karte_stand set sitzt = (v_fall in ('nachtrag_gelandet', 'gruppe_gelandet')),
                 sitzt_am = case when v_fall in ('nachtrag_gelandet', 'gruppe_gelandet') then now() end
           where lernender_id = v_l and einheit_id = v_x and lernziel = v_lz;
          if v_fall in ('gruppe_gelandet', 'gruppe_offen') then   -- gespeicherte Zeile veraltet: Kür (die aktuelle Gruppenliste sagt Pflicht)
            update schule.lernziel_stand set pflicht = false where lernender_id = v_l and einheit_id = v_x and lernziel = v_lz;
            if (select pflicht from schule.lernziel_stand where lernender_id = v_l and einheit_id = v_x and lernziel = v_lz) then
              raise exception 'FTA_NICHT|Zeile nicht auf Kür setzbar'; end if;
          end if;
        end if;
        v_b := schule.test_starten_intern(v_l, jsonb_build_object('einheit_id', v_x, 'art', 'bereit'));
        v_r := schule.test_starten_intern(v_l, jsonb_build_object('einheit_id', v_x, 'art', 'blocktest'));
        -- in JEDEM Fall: Auskunft und Start entscheiden gleich (Sperre genau dann, wenn die Auskunft offene Etappen nennt und keine Sitzung läuft)
        v_gleich := (coalesce(v_r->>'grund', '') = 'etappen_offen') = (jsonb_array_length(v_b->'offene_etappen') > 0 and not (v_b->>'laeuft')::boolean)
                    and (not (v_b->>'test_bereit')::boolean or coalesce(v_r->>'grund', '') <> 'etappen_offen')
                    and (v_b->>'test_art' is not distinct from v_r->>'test_art' or coalesce(v_r->>'grund', '') <> 'etappen_offen');
        v_ok := v_gleich and case v_fall
          when 'alle_sitzen' then (v_b->>'test_bereit')::boolean and v_b->>'test_art' = 'blocktest' and (v_r->>'ok')::boolean
          when 'geteilt' then (v_b->>'test_bereit')::boolean and ((v_r->>'ok')::boolean or v_r->>'grund' = 'vorrat_erschoepft' or v_r->>'grund' = 'nichts_zu_testen')
          when 'kuer_offen' then not (v_b->>'test_bereit')::boolean and v_r->>'grund' = 'etappen_offen'
                                 and v_r->'offene_etappen'->0->>'lernziel' = v_lz and not (v_r->'offene_etappen'->0->>'pflicht')::boolean
          when 'pflicht_offen' then v_r->>'grund' = 'etappen_offen' and v_r->'offene_etappen'->0->>'lernziel' = v_lz and jsonb_array_length(v_r->'offene_etappen') = 1
          when 'wieder_offen' then v_r->>'grund' = 'etappen_offen' and (v_r->'offene_etappen'->0->>'wieder_offen')::boolean
          when 'nachtrag_ungeuebt' then v_b->>'test_art' = 'nachtrag' and v_r->>'grund' = 'etappen_offen' and v_r->>'test_art' = 'nachtrag'
          when 'nachtrag_gelandet' then (v_b->>'test_bereit')::boolean and v_b->>'test_art' = 'nachtrag'
                                        and ((v_r->>'ok')::boolean and jsonb_array_length(v_r->'aufgaben') = 1 or v_r->>'grund' = 'vorrat_erschoepft')
          when 'laufend' then (v_b->>'laeuft')::boolean and (v_r->>'ok')::boolean and (v_r->>'sitzung_id')::bigint = v_ts
          when 'gruppe_gelandet' then (v_b->>'test_bereit')::boolean and v_b->>'test_art' = 'nachtrag'
                                      and ((v_r->>'ok')::boolean and jsonb_array_length(v_r->'aufgaben') >= 1 or v_r->>'grund' = 'vorrat_erschoepft')
          when 'gruppe_offen' then not (v_b->>'test_bereit')::boolean and v_b->>'test_art' = 'nachtrag' and v_b->'offene_etappen'->0->>'lernziel' = v_lz
                                   and (v_b->'offene_etappen'->0->>'pflicht')::boolean and v_r->>'grund' = 'etappen_offen' and v_r->>'test_art' = 'nachtrag'
                                   and v_r->'offene_etappen'->0->>'lernziel' = v_lz
          when 'nachtrag_ohne_uebung' then (v_b->>'test_bereit')::boolean and v_b->>'test_art' = 'nachtrag' and v_b->'ohne_uebung' ? v_lz
                                           and ((v_r->>'ok')::boolean or v_r->>'grund' = 'vorrat_erschoepft') end;
        if v_ok then raise exception 'FTA_OK|%', coalesce(v_weg, ''); end if;
        raise exception 'FTA_FALSCH|%|bereit %|start %', v_fall, v_b, v_r;
      exception when others then
        if sqlerrm like 'FTA_OK|%' then n_ok := n_ok + 1;
          if v_fall = 'nachtrag_ohne_uebung' then v_kurz := v_kurz || format(' (Etappe ohne Übung: %s)', split_part(sqlerrm, '|', 2)); end if;
        elsif sqlerrm like 'FTA_FALSCH|%' then v_falsch := v_falsch || left(sqlerrm, 400);
        else v_nicht := v_nicht || (v_fall || ': ' || left(replace(sqlerrm, 'FTA_NICHT|', ''), 60)); v_kern := v_kern || v_fall; end if;
      end;
    end loop;
  end if;
  if true then
    -- „kann er – wiederholen“: ein vorhandener Flug ohne Test (irgendein Kind, nur lesen)
    select s.lernender_id, s.einheit_id into v_l2, v_x from schule.lernziel_stand s where schule.flug_ohne_test(s.lernender_id, s.einheit_id) limit 1;
    if v_x is not null then
      v_b := schule.test_bereit(v_l2, v_x);
      if (v_b->>'test_bereit')::boolean or not (v_b->>'ohne_test')::boolean then v_falsch := v_falsch || ('ohne_test: ' || v_b::text); else n_ok := n_ok + 1; end if;
    else v_nicht := v_nicht || 'ohne_test: kein Flug'::text; end if;
    if cardinality(v_falsch) > 0 then raise exception 'FT-A PROBELAUF ABBRUCH: %', left(array_to_string(v_falsch, ' / '), 1500); end if;
  end if;
  -- ein Kernfall ungeprüft = NICHT vollständig (Gegenprüfung 1351)
  raise exception '%', left(format('FT-A PROBELAUF %s – %s Fälle ok%s%s; %s Paare geprüft; heute Test möglich, nach FT-A gesperrt (Kind: Einheit/offene Etappen): %s – ALLES zurückgerollt',
    case when cardinality(v_kern) > 0 then 'NICHT vollständig (Kernfälle ungeprüft: ' || array_to_string(v_kern, ', ') || ')' else 'bestanden' end,
    n_ok, v_kurz, case when cardinality(v_nicht) > 0 then ', nicht geprüft: ' || array_to_string(v_nicht, ', ') else '' end, n_p, v_gesperrt::text), 590);
  end;
end $fta$;
