-- WD-6 „Wiederholung gezielt“ (Probelauf – rollt am Ende ALLES zurück).
-- Erzeugt von tools/tests/wd6_einspielen.py – nicht von Hand ändern. Test: tools/tests/wd6_test.py. Schnittstelle: inhalte/plan/wd6-schnittstelle.md.
-- Voraussetzung: FB-S, WD-S 4 (live). WAS:
--   1. schule.mischkarten_waehlen(bigint, bigint, integer): fällige Etappen zuerst, flugübergreifend, die am längsten fälligen zuerst (faellig_am, Stufe, Etappe – wie wdh_runde_holen).
--      schule.mischkarten(bigint, bigint, integer): Ausgaben eines früheren Lerntags verfallen; Antwort in VERBINDLICHER Reihenfolge mit rang, faellig und dem Takt (misch_jede, misch_ab, stau).
--   2. neu schule.misch_takt(bigint): Stau = fällige − im Check-in > misch_stau_ab; dann jede misch_jede_stau-te (3) Bordkarte, ab misch_ab_stau (0) gelandeten Etappen.
--   3. neu schule.versuch_test_wdh() + Trigger versuch_test_wdh (after insert on schule.versuch, nur Testversuche): richtige Testaufgabe (1. Versuch, ohne Tipp, Testart in
--      wdh_test_arten = Flugtest/Nachtragstest) bringt die gelandete Etappe IMMER eine Stufe nach vorn (fällig: bestandene Wiederholung mit Sternen/Ablegen;
--      nicht fällig: nur Sprung, ohne Sterne; letzte Stufe und nicht fällig: nichts); je Etappe und Testsitzung einmal.
--   5. schule.karte_wdh_ereignis(): Erlass – erste fällige Wiederholung bestanden nach direkter eigener Landung: 2 entfallen (Stufe 3, 14 Lerntage), nach sauberer
--      (nicht „wieder gelandet“): 1 (Stufe 2, 7). Obergrenze wdh_spruenge_max (2) übersprungene Wiederholungen je Landung (Erlass + Flugtest-Sprünge nicht
--      fälliger Etappen), Zähler wdh_sprung; Vermerk wdh_erlass (erlassen, bestanden, art, weg checkin|misch|test, am, sterne). Neue Landung/Wiederöffnen: zurück.
--      Erlassene Wiederholungen: Sterne gutgeschrieben (wdh_erlass_sterne 1; 0 = aus). Keine Rückwirkung: bestehende Karten {"vor_wd6": true}, außer die erste
--      Wiederholung seit der Landung steht noch aus. Neue Spalten schule.karte_stand.wdh_erlass (jsonb), wdh_sprung (smallint, 0).
--   4. Check-in: unverändert (wdh_runde_* werden nicht angefasst; der Probelauf weist die Rundengröße je Lernendem aus).
--   Neue Regeln (fehlen -> anlegen): misch_jede_stau 3, misch_stau_ab 0, misch_ab_stau 0, wdh_test_arten ["blocktest"] (zuschaltbar nachtest, korrektur),
--   wdh_erlass_direkt 2, wdh_erlass_sauber 1, wdh_spruenge_max 2, wdh_erlass_sterne 1.
-- Geändert (prosrc-md5 alt -> neu; neu -> nichts; sonst Abbruch):
--   schule.mischkarten_waehlen(bigint, bigint, integer)  27cd8e750a8cb324168da53eeb351a69 -> 1691aea3d4286dd6391d048e03249777
--   schule.mischkarten(bigint, bigint, integer)  b5674cbb53d0636617275c3b833596d9 -> 15854001fb57605fa0355f3cc7df1283
--   schule.karte_wdh_ereignis()  d196779c69bfb9bfd719438be574f80e -> 80e2d20d3df01cae6795a2be342f19ad
--   neu schule.misch_takt(bigint)  16cf788f92bb3e894e9d50478abc2bc0
--   neu schule.versuch_test_wdh()  d58ca6d2cb624445e0384cae0d7e895c
-- Unverändert (Bezug): karte_buchen, misch_buchen, versuch_karte, wdh_runde_holen, wdh_runde_groesse, misch_gueltig, wdh_aufgabe_waehlen.
-- Kein DROP, kein DELETE. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s, statement_timeout 120 s.
do $wd6$
declare
  m_alt_0 constant text := '27cd8e750a8cb324168da53eeb351a69'; m_neu_0 constant text := '1691aea3d4286dd6391d048e03249777';
  m_alt_1 constant text := 'b5674cbb53d0636617275c3b833596d9'; m_neu_1 constant text := '15854001fb57605fa0355f3cc7df1283';
  m_alt_2 constant text := 'd196779c69bfb9bfd719438be574f80e'; m_neu_2 constant text := '80e2d20d3df01cae6795a2be342f19ad';
  m_fn_0 constant text := '16cf788f92bb3e894e9d50478abc2bc0';
  m_fn_1 constant text := 'd58ca6d2cb624445e0384cae0d7e895c';
  fehler text[] := '{}'; z_f text[] := '{}'; z_tr text; z_sp text; z_tab text; n_vor int := 0; d text; r record; v_k schule.karte_stand; n_neu int; n_alt int; n_l int := 0; n_bad int; n_regel int := 0;
  e_vor jsonb := '{}'; v_t jsonb; v_m jsonb; v_kurz text := ''; v_vorher jsonb; v_nachher jsonb;
  v_l bigint; v_a bigint; v_at bigint; v_at2 bigint; v_vid bigint; v_st int; n_mk int := 0; n_mkf int := 0; v_e bigint; v_lz text; v_fall text; v_ts bigint; v_ctx text; n_st int; v_i int; v_t0 timestamptz;
  v_soll text; v_ist text; n_fall int := 0;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  foreach d in array array['schule.karte_stand', 'schule.misch_ausgabe', 'schule.wdh_runde', 'schule.wdh_runde_etappe', 'schule.regel', 'schule.sterne',
                           'schule.versuch', 'schule.testsitzung', 'schule.aufgabe'] loop
    if to_regclass(d) is null then fehler := fehler || format('Tabelle fehlt: %s', d); end if;
  end loop;
  for r in select * from (values ('versuch', 'testsitzung_id'), ('versuch', 'hilfe'), ('versuch', 'anlauf'), ('testsitzung', 'art'), ('aufgabe', 'pool'),
                                 ('aufgabe', 'zaehlt'), ('karte_stand', 'misch_ok_am'), ('karte_stand', 'wdh_ab'), ('karte_stand', 'wdh_lerntage')) x(t, s) loop
    if not exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = r.t and c.column_name = r.s) then
      fehler := fehler || format('Spalte fehlt: schule.%s.%s', r.t, r.s); end if;
  end loop;
  foreach d in array array['schule.wd_regel(text, integer)', 'schule.wdh_runde_groesse(bigint, integer)', 'schule.heute_tag(bigint)', 'schule.aufgabe_zaehlt(schule.aufgabe)',
                           'schule.lern_datum(bigint, timestamp with time zone)', 'schule.karte_faellig(schule.karte_stand)', 'schule.karte_wdh_ereignis()'] loop
    if to_regprocedure(d) is null then fehler := fehler || format('Funktion fehlt: %s', d); end if;
  end loop;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.mischkarten_waehlen(bigint, bigint, integer)');
  z_f := z_f || case when d = m_alt_0 then 'alt' when d = m_neu_0 then 'neu' else 'sonst' end;
  if d is null or (d <> m_alt_0 and d <> m_neu_0) then fehler := fehler || format('%s hat nicht den geprüften Stand (md5 %s, erwartet %s oder %s)', 'schule.mischkarten_waehlen(bigint, bigint, integer)', d, m_alt_0, m_neu_0); end if;
  e_vor := e_vor || jsonb_build_object('schule.mischkarten_waehlen(bigint, bigint, integer)', (select concat_ws('|', l.lanname, p.provolatile, p.prosecdef, pg_get_function_result(p.oid), pg_get_function_arguments(p.oid), coalesce(p.proconfig::text, ''), coalesce(p.proacl::text, '')) from pg_proc p join pg_language l on l.oid = p.prolang where p.oid = to_regprocedure('schule.mischkarten_waehlen(bigint, bigint, integer)')));
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.mischkarten(bigint, bigint, integer)');
  z_f := z_f || case when d = m_alt_1 then 'alt' when d = m_neu_1 then 'neu' else 'sonst' end;
  if d is null or (d <> m_alt_1 and d <> m_neu_1) then fehler := fehler || format('%s hat nicht den geprüften Stand (md5 %s, erwartet %s oder %s)', 'schule.mischkarten(bigint, bigint, integer)', d, m_alt_1, m_neu_1); end if;
  e_vor := e_vor || jsonb_build_object('schule.mischkarten(bigint, bigint, integer)', (select concat_ws('|', l.lanname, p.provolatile, p.prosecdef, pg_get_function_result(p.oid), pg_get_function_arguments(p.oid), coalesce(p.proconfig::text, ''), coalesce(p.proacl::text, '')) from pg_proc p join pg_language l on l.oid = p.prolang where p.oid = to_regprocedure('schule.mischkarten(bigint, bigint, integer)')));
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.karte_wdh_ereignis()');
  z_f := z_f || case when d = m_alt_2 then 'alt' when d = m_neu_2 then 'neu' else 'sonst' end;
  if d is null or (d <> m_alt_2 and d <> m_neu_2) then fehler := fehler || format('%s hat nicht den geprüften Stand (md5 %s, erwartet %s oder %s)', 'schule.karte_wdh_ereignis()', d, m_alt_2, m_neu_2); end if;
  e_vor := e_vor || jsonb_build_object('schule.karte_wdh_ereignis()', (select concat_ws('|', l.lanname, p.provolatile, p.prosecdef, pg_get_function_result(p.oid), pg_get_function_arguments(p.oid), coalesce(p.proconfig::text, ''), coalesce(p.proacl::text, '')) from pg_proc p join pg_language l on l.oid = p.prolang where p.oid = to_regprocedure('schule.karte_wdh_ereignis()')));
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.misch_takt(bigint)');
  z_f := z_f || case when d is null then 'alt' when d = m_fn_0 then 'neu' else 'sonst' end;
  if d is not null and d <> m_fn_0 then fehler := fehler || format('%s ist vorhanden, aber nicht im neuen Stand (md5 %s)', 'schule.misch_takt(bigint)', d); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.versuch_test_wdh()');
  z_f := z_f || case when d is null then 'alt' when d = m_fn_1 then 'neu' else 'sonst' end;
  if d is not null and d <> m_fn_1 then fehler := fehler || format('%s ist vorhanden, aber nicht im neuen Stand (md5 %s)', 'schule.versuch_test_wdh()', d); end if;
  z_tr := (select case when t.oid is null then 'alt' when t.tgfoid = to_regprocedure('schule.versuch_test_wdh()') and t.tgenabled <> 'D' then 'neu' else 'sonst' end
               from (select 1) x left join pg_trigger t on t.tgrelid = 'schule.versuch'::regclass and t.tgname = 'versuch_test_wdh' and not t.tgisinternal);
  if z_tr = 'sonst' then fehler := fehler || text 'Trigger versuch_test_wdh vorhanden, aber nicht auf schule.versuch_test_wdh() oder abgeschaltet'; end if;
  z_sp := case (select count(*) from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'karte_stand'
                  and ((c.column_name = 'wdh_erlass' and c.data_type = 'jsonb') or (c.column_name = 'wdh_sprung' and c.data_type = 'smallint' and c.is_nullable = 'NO')))
            when 0 then 'alt' when 2 then 'neu' else 'sonst' end;
  if z_sp = 'sonst' then fehler := fehler || text 'Spalten wdh_erlass/wdh_sprung nur teilweise oder anders vorhanden'; end if;
  z_tab := case when to_regclass('schule.wdh_test_sprung') is null then 'alt'
                when (select string_agg(c.column_name || ':' || c.data_type, ',' order by c.ordinal_position) from information_schema.columns c
                       where c.table_schema = 'schule' and c.table_name = 'wdh_test_sprung')
                     = 'testsitzung_id:bigint,einheit_id:bigint,lernziel:text,versuch_id:bigint,am:timestamp with time zone'
                 and (select string_agg(at.attname, ',' order by array_position(c.conkey, at.attnum)) from pg_constraint c
                        join pg_attribute at on at.attrelid = c.conrelid and at.attnum = any(c.conkey)
                       where c.conrelid = to_regclass('schule.wdh_test_sprung') and c.contype = 'p') = 'testsitzung_id,einheit_id,lernziel'   -- Gegenprüfung 1353
                then 'neu' else 'sonst' end;
  if z_tab = 'sonst' then fehler := fehler || text 'Tabelle schule.wdh_test_sprung vorhanden, aber anders gebaut'; end if;
  if cardinality(fehler) = 0 then
    n_neu := (select count(*) from unnest(z_f || z_tr || z_sp || z_tab) x where x = 'neu');
    n_alt := (select count(*) from unnest(z_f || z_tr || z_sp || z_tab) x where x = 'alt');
    if n_neu > 0 and n_alt > 0 then fehler := fehler || format('Zwischenzustand: Funktionen %s, Trigger %s, Spalten %s, Tabelle %s', array_to_string(z_f, ','), z_tr, z_sp, z_tab); end if;
  end if;
  -- neue Regeln: fehlen -> anlegen; vorhanden -> gültig?
  for r in select g.k, g.lo, g.hi, x.wert from (values
    ('misch_jede_stau', '3'::jsonb, 1, 20, 'WD-6: bei Stau (fällige Wiederholungen über dem Check-in) jede n-te Bordkarte als Mischkarte (alle Klassen)'),
    ('misch_stau_ab', '0'::jsonb, 0, 99, 'WD-6: Stau, wenn fällige − im Check-in (offene Etappen der heutigen Runde; vor der Runde: Rundengröße) größer als dieser Wert'),
    ('misch_ab_stau', '0'::jsonb, 0, 20, 'WD-6: bei Stau Mischkarten schon ab so vielen gelandeten Etappen im Flug (ohne Stau gilt misch_ab_gelandet)'),
    ('wdh_test_arten', '["blocktest"]'::jsonb, null::int, null::int, 'WD-6: Testarten, deren richtige Aufgabe (1. Versuch, ohne Tipp) eine gelandete Etappe eine Wiederholungsstufe nach vorn bringt (blocktest = Flugtest und Nachtragstest; zuschaltbar nachtest, korrektur); [] = aus'),
    ('wdh_erlass_direkt', '2'::jsonb, 0, 2, 'WD-6 Erlass: direkt gelandet + erste fällige Wiederholung bestanden -> so viele Wiederholungen entfallen (0 = aus)'),
    ('wdh_erlass_sauber', '1'::jsonb, 0, 2, 'WD-6 Erlass: sauber gelandet (nicht „wieder gelandet“) + erste fällige Wiederholung bestanden -> so viele entfallen (0 = aus)'),
    ('wdh_spruenge_max', '2'::jsonb, 0, 4, 'WD-6: höchstens so viele übersprungene Wiederholungen je Landung (Erlass + Flugtest-Sprünge nicht fälliger Etappen zusammen)'),
    ('wdh_erlass_sterne', '1'::jsonb, 0, 1, 'WD-6: 1 = für erlassene Wiederholungen die Wiederholungs-Sterne gutschreiben (Bonus für saubere Arbeit), 0 = nicht')) g(k, w, lo, hi, h) join schule.regel x on x.schluessel = g.k loop
    if r.lo is null then
      if jsonb_typeof(r.wert) is distinct from 'array' or exists (select 1 from jsonb_array_elements(r.wert) y where jsonb_typeof(y) <> 'string' or not (y #>> '{}') = any(array['blocktest', 'korrektur', 'nachtest'])) then
        fehler := fehler || format('Regel %s hat einen ungültigen Wert %s (erlaubt: Liste aus %s)', r.k, r.wert, array['blocktest', 'korrektur', 'nachtest']); end if;
    elsif jsonb_typeof(r.wert) is distinct from 'number' or (r.wert #>> '{}')::numeric not between r.lo and r.hi or (r.wert #>> '{}')::numeric <> trunc((r.wert #>> '{}')::numeric) then
      fehler := fehler || format('Regel %s hat einen ungültigen Wert %s (erlaubt ganze Zahl %s–%s)', r.k, r.wert, r.lo, r.hi); end if;
  end loop;
  if cardinality(fehler) > 0 then raise exception 'WD-6 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;

  v_vorher := (select coalesce(jsonb_object_agg(l.id::text, jsonb_build_object('faellig', (select count(*)::int from schule.karte_stand k where k.lernender_id = l.id and schule.karte_faellig(k)),
                  'runde_heute', (select w.ziel from schule.wdh_runde w where w.lernender_id = l.id and w.tag = schule.heute_tag(l.id)),
                  'rundengroesse', schule.wdh_runde_groesse(l.id, (select count(*)::int from schule.karte_stand k where k.lernender_id = l.id and schule.karte_faellig(k))),
                  'misch', case when e.e is not null then (select jsonb_agg(jsonb_build_object('f', (x.j->>'faellig')::boolean, 'q', x.j->>'quelle',
                                     'tage', (select (now()::date - k.faellig_am::date) from schule.aufgabe a join schule.karte_stand k
                                                on k.lernender_id = l.id and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe
                                               where a.id = (x.j->>'id')::bigint and (x.j->>'faellig')::boolean)) order by x.nr)
                  from jsonb_array_elements(schule.mischkarten_waehlen(l.id, e.e, 6)) with ordinality x(j, nr)) end)), '{}'::jsonb)
             from schule.lernender l cross join lateral (select (select a.einheit_id from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id
                                where v.lernender_id = l.id order by v.am desc, v.id desc limit 1) e) e);
  insert into schule.regel (schluessel, wert, hinweis) select g.k, g.w, g.h from (values
    ('misch_jede_stau', '3'::jsonb, 1, 20, 'WD-6: bei Stau (fällige Wiederholungen über dem Check-in) jede n-te Bordkarte als Mischkarte (alle Klassen)'),
    ('misch_stau_ab', '0'::jsonb, 0, 99, 'WD-6: Stau, wenn fällige − im Check-in (offene Etappen der heutigen Runde; vor der Runde: Rundengröße) größer als dieser Wert'),
    ('misch_ab_stau', '0'::jsonb, 0, 20, 'WD-6: bei Stau Mischkarten schon ab so vielen gelandeten Etappen im Flug (ohne Stau gilt misch_ab_gelandet)'),
    ('wdh_test_arten', '["blocktest"]'::jsonb, null::int, null::int, 'WD-6: Testarten, deren richtige Aufgabe (1. Versuch, ohne Tipp) eine gelandete Etappe eine Wiederholungsstufe nach vorn bringt (blocktest = Flugtest und Nachtragstest; zuschaltbar nachtest, korrektur); [] = aus'),
    ('wdh_erlass_direkt', '2'::jsonb, 0, 2, 'WD-6 Erlass: direkt gelandet + erste fällige Wiederholung bestanden -> so viele Wiederholungen entfallen (0 = aus)'),
    ('wdh_erlass_sauber', '1'::jsonb, 0, 2, 'WD-6 Erlass: sauber gelandet (nicht „wieder gelandet“) + erste fällige Wiederholung bestanden -> so viele entfallen (0 = aus)'),
    ('wdh_spruenge_max', '2'::jsonb, 0, 4, 'WD-6: höchstens so viele übersprungene Wiederholungen je Landung (Erlass + Flugtest-Sprünge nicht fälliger Etappen zusammen)'),
    ('wdh_erlass_sterne', '1'::jsonb, 0, 1, 'WD-6: 1 = für erlassene Wiederholungen die Wiederholungs-Sterne gutschreiben (Bonus für saubere Arbeit), 0 = nicht')) g(k, w, lo, hi, h) order by g.k on conflict (schluessel) do nothing;
  get diagnostics n_regel = row_count;
  if n_alt = 0 then
    v_kurz := 'Funktionen und Trigger schon eingespielt, nichts geändert;';
  else
    -- Spalten: bestehende Karten bekommen den Vermerk {"vor_wd6": true} (kein Erlass rückwirkend); offen bleibt er nur, wo die erste Wiederholung seit
    -- der Landung noch aussteht (Stufe 0, kein Fehler, Takt seit der Landung unberührt). Neue Landungen setzen ihn ohnehin zurück (Trigger).
    execute $wdx$alter table schule.karte_stand add column wdh_erlass jsonb default '{"vor_wd6": true}'::jsonb$wdx$;
    execute $wdx$alter table schule.karte_stand alter column wdh_erlass set default null$wdx$;
    execute $wdx$alter table schule.karte_stand add column wdh_sprung smallint not null default 0$wdx$;
    execute $wdx$comment on column schule.karte_stand.wdh_erlass is 'WD-6: Ausgang der ersten fälligen Wiederholung seit der Landung (erlassen 0–2, bestanden, art, weg checkin|misch|test, am, sterne); null = steht noch aus; vor_wd6 = vor WD-6 schon wiederholt (kein Erlass)'$wdx$;
    execute $wdx$comment on column schule.karte_stand.wdh_sprung is 'WD-6: übersprungene Wiederholungen seit der Landung (Erlass + Flugtest-Sprünge nicht fälliger Etappen), höchstens wdh_spruenge_max'$wdx$;
    update schule.karte_stand set wdh_erlass = null
     where sitzt and sitzt_am is not null and wdh_stufe = 0 and wdh_fehler = 0 and wdh_ab is not distinct from sitzt_am;
    get diagnostics n_vor = row_count;
    -- Vermerk „Test-Sprung gebucht“ je Testsitzung und Etappe (Gegenprüfung 1351: dauerhaft eindeutig, unabhängig von späteren Antwortänderungen)
    execute $wdx$create table schule.wdh_test_sprung (testsitzung_id bigint not null references schule.testsitzung(id), einheit_id bigint not null,
      lernziel text not null, versuch_id bigint, am timestamptz not null default now(), primary key (testsitzung_id, einheit_id, lernziel))$wdx$;
    execute $wdx$comment on table schule.wdh_test_sprung is 'WD-6: je Testsitzung und Etappe höchstens eine Wiederholungs-Buchung durch eine Testaufgabe (erste richtige Erstantwort; bleibt, auch wenn die Antwort später geändert wird)'$wdx$;
    execute 'alter table schule.wdh_test_sprung enable row level security';
    execute 'revoke all on table schule.wdh_test_sprung from public';
    if exists (select 1 from pg_roles where rolname = 'anon') then execute 'revoke all on table schule.wdh_test_sprung from anon'; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute 'revoke all on table schule.wdh_test_sprung from authenticated'; end if;
    execute $wdx$create or replace function schule.misch_takt(p_l bigint)
 returns jsonb language sql stable set search_path to ''
as $function$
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
$wdx$;
    execute $wdx$revoke all on function schule.misch_takt(bigint) from public$wdx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $wdx$revoke all on function schule.misch_takt(bigint) from anon$wdx$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $wdx$revoke all on function schule.misch_takt(bigint) from authenticated$wdx$; end if;
    execute $wdx$comment on function schule.misch_takt(bigint) is 'WD-6: Mischkarten-Takt dieses Abrufs: stau = fällige − im Check-in (offene Etappen der heutigen Runde; vor der Runde: Rundengröße) > misch_stau_ab; jede = misch_jede_stau bei Stau, sonst misch_jede(_bis_kl6); ab = misch_ab_stau bei Stau, sonst misch_ab_gelandet'$wdx$;
    execute $wdx$create or replace function schule.versuch_test_wdh()
 returns trigger language plpgsql set search_path to ''
as $function$
declare a schule.aufgabe; v_art text; v_zeit timestamptz := now(); v_n int;
begin
  -- WD-6: richtige Testaufgabe (1. Versuch, ohne Tipp) aus einer Testart der Liste wdh_test_arten bringt eine GELANDETE Etappe IMMER eine Wiederholungsstufe
  --       nach vorn (Entscheidung des Nutzers), neuer Abstand ab heute. Fällig: das ist eine bestandene Wiederholung (Sterne, nach der fünften abgelegt –
  --       bucht der Trigger karte_wdh_ereignis). Nicht fällig: nur der Sprung, ohne Sterne; auf der letzten Stufe und nicht fällig: nichts (kein vorzeitiges Ablegen).
  --       Höchstens ein Sprung je Etappe und Testsitzung. Der Sprung einer NICHT fälligen Etappe zählt als übersprungene Wiederholung (wdh_sprung) und
  --       entfällt, wenn wdh_spruenge_max je Landung erreicht ist (Erlass + Sprünge zusammen). Falsch, mit Tipp oder 2. Versuch: nichts.
  --       Nachweis/lernziel_stand bucht der Test wie bisher.
  if not coalesce(new.richtig, false) or coalesce(new.hilfe, 0) <> 0 or coalesce(new.anlauf, 1) <> 1 then return new; end if;
  select t.art into v_art from schule.testsitzung t where t.id = new.testsitzung_id;
  if v_art is null or not coalesce((select r.wert from schule.regel r where r.schluessel = 'wdh_test_arten') ? v_art, false) then return new; end if;
  select * into a from schule.aufgabe x where x.id = new.aufgabe_id;
  if a.id is null or a.pool not in ('test', 'korrektur', 'sicherung') or not schule.aufgabe_zaehlt(a) then return new; end if;   -- Heft (zaehlt = nein) nie
  -- je Etappe und Testsitzung höchstens EINE Buchung – dauerhaft (Gegenprüfung 1351): Vermerk in schule.wdh_test_sprung, unabhängig davon, ob die Antwort
  -- später geändert wird. Es zählt die ERSTE Antwort einer Testkarte: der Trigger läuft nur beim Anlegen der Zeile (after insert), nicht wenn
  -- test_antwort_intern eine vorhandene Zeile mit einer geänderten Antwort überschreibt.
  -- Gegenprüfung 1353: Der Vermerk entsteht NUR, wenn wirklich gebucht wird – zusammen mit der Buchung: erst die Karte der Etappe sperren (gleichzeitige
  -- Antworten derselben Etappe warten), dann den Vermerk prüfen, buchen und nur bei einer gebuchten Zeile den Vermerk anlegen.
  perform 1 from schule.karte_stand k where k.lernender_id = new.lernender_id and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe for update;
  if exists (select 1 from schule.wdh_test_sprung j where j.testsitzung_id = new.testsitzung_id and j.einheit_id = a.einheit_id and j.lernziel = a.variante_gruppe) then
    return new; end if;
  -- Buchung wie misch_buchen (WD-3) bei „richtig, selbst“, ohne Mischkarten-Beleg; zusätzlich für nicht fällige Etappen (dann ohne Sterne: der Trigger
  -- karte_wdh_ereignis wertet nur fällige als Wiederholung)
  perform set_config('schule.wdh_weg', 'test', true);   -- für den Erlass-Vermerk (Weg der ersten Wiederholung)
  update schule.karte_stand k set richtig = k.richtig + 1, zuletzt = v_zeit, wdh_fehler = 0, wdh_stufe = least(k.wdh_stufe + 1, 4),
         faellig_am = v_zeit + (array[1, 3, 7, 14, 30])[least(k.wdh_stufe + 1, 4) + 1] * interval '1 day',
         wdh_ab = v_zeit, wdh_lerntage = (array[1, 3, 7, 14, 30])[least(k.wdh_stufe + 1, 4) + 1],
         wdh_sprung = k.wdh_sprung + case when schule.karte_faellig(k) then 0 else 1 end
   where k.lernender_id = new.lernender_id and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe and k.sitzt
     and (k.wdh_ab is not null or k.faellig_am is not null)                                        -- abgelegt (ohne Takt): nichts
     and (schule.karte_faellig(k) or (k.wdh_stufe < 4 and k.wdh_sprung < schule.wd_regel('wdh_spruenge_max', 2)));   -- nicht fällig: nur unter der Obergrenze
  get diagnostics v_n = row_count;
  perform set_config('schule.wdh_weg', '', true);
  if v_n > 0 then   -- gebucht: jetzt den Vermerk (in derselben Transaktion wie die Buchung)
    insert into schule.wdh_test_sprung (testsitzung_id, einheit_id, lernziel, versuch_id) values (new.testsitzung_id, a.einheit_id, a.variante_gruppe, new.id);
  end if;
  perform set_config('schule.wdh_karte', '', true);      -- der Merker ist nur für Übungs-Versuche (sterne_aus_versuch)
  perform set_config('schule.wdh_ergebnis', '', true);   -- die Antwort des Tests bleibt wie bisher (keine Wiederholungs-Einblendung)
  return new;
end $function$
$wdx$;
    execute $wdx$revoke all on function schule.versuch_test_wdh() from public$wdx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $wdx$revoke all on function schule.versuch_test_wdh() from anon$wdx$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $wdx$revoke all on function schule.versuch_test_wdh() from authenticated$wdx$; end if;
    execute $wdx$comment on function schule.versuch_test_wdh() is 'WD-6: richtige Testaufgabe (1. Versuch, ohne Tipp, Testart in wdh_test_arten) bringt die gelandete Etappe eine Wiederholungsstufe nach vorn (fällig = bestandene Wiederholung mit Sterne/Ablegen; nicht fällig = nur Sprung bis wdh_spruenge_max je Landung; letzte Stufe nicht fällig = nichts; je Etappe und Testsitzung einmal, Vermerk wdh_test_sprung; es zählt die erste Antwort einer Testkarte)'$wdx$;
    execute $wdx$create or replace function schule.mischkarten_waehlen(p_lernender bigint, p_einheit bigint, p_anzahl integer default 8)
 returns jsonb language sql volatile set search_path to ''
as $function$
  with ich as (select coalesce(ist_test, false) test from schule.lernender where id = p_lernender),
  hier as (select b.kontinent_id from schule.einheit e join schule.block b on b.id = e.block_id where e.id = p_einheit),
  kand as (
    select k.einheit_id, k.lernziel, e.inhalt, b.stadt, schule.karte_faellig(k) faellig, k.faellig_am, k.wdh_stufe, -- WD-3; WD-6: Alter der Fälligkeit
           case when k.einheit_id = p_einheit then 'flug' when b.kontinent_id = (select kontinent_id from hier) then 'kontinent' else 'aelter' end quelle,
           schule.wdh_aufgabe_waehlen(p_lernender, k.einheit_id, k.lernziel, true) aufgabe_id -- WD-S 3: frisch, nie aus den letzten 3 Lerntagen
      from schule.karte_stand k join schule.einheit e on e.id = k.einheit_id join schule.block b on b.id = e.block_id
     where k.lernender_id = p_lernender and k.sitzt
       and not schule.etappe_heute_beantwortet(p_lernender, k.einheit_id, k.lernziel) -- WD-S 3: keine Etappe von heute
       and (e.status in ('geprueft', 'freigegeben') or (e.status = 'entwurf' and (select test from ich))))
  select coalesce(jsonb_agg(x.j order by x.vorrang, x.f_am nulls first, x.f_stufe, x.f_e, x.f_lz, x.rang, x.zufall), '[]'::jsonb) from (
    select schule.aufgabe_anzeige(a, true) || jsonb_build_object('einheit_id', kand.einheit_id, 'quelle', kand.quelle, 'faellig', kand.faellig, 'stadt', kand.stadt,
             'etappe', (select et->>'titel' from jsonb_array_elements(kand.inhalt->'etappen') et where et->>'lernziel' = kand.lernziel limit 1)) j,
           case when kand.faellig then 0 else 1 end vorrang, case kand.quelle when 'flug' then 1 when 'kontinent' then 2 else 3 end rang, random() zufall,
           -- WD-6: fällige flugübergreifend, die am längsten fälligen zuerst (faellig_am, Stufe, Etappe – wie wdh_runde_holen); sonst wie bisher
           case when kand.faellig then kand.faellig_am end f_am, case when kand.faellig then kand.wdh_stufe end f_stufe,
           case when kand.faellig then kand.einheit_id end f_e, case when kand.faellig then kand.lernziel end f_lz
      from kand join schule.aufgabe a on a.id = kand.aufgabe_id
     order by vorrang, f_am nulls first, f_stufe, f_e, f_lz, rang, zufall limit p_anzahl) x;
$function$
$wdx$;
    execute $wdx$create or replace function schule.mischkarten(p_lernender bigint, p_einheit bigint, p_anzahl integer default 8)
 returns jsonb language plpgsql set search_path to ''
as $function$
declare v_lz text; v_ids bigint[] := '{}'; v_neu jsonb; v_x jsonb; v_etappen text[] := '{}'; v_test boolean; v_takt jsonb;
begin
  select coalesce(l.ist_test, false) into v_test from schule.lernender l where l.id = p_lernender;
  -- 1. verfallen markieren: anderer Flug, älter als 24 Stunden, oder nicht mehr gültig
  update schule.misch_ausgabe m set verfallen_am = now()
   where m.lernender_id = p_lernender and m.eingeloest_am is null and m.verfallen_am is null
     and (m.einheit_id is distinct from p_einheit or m.ausgegeben_am < now() - interval '24 hours'
          or schule.lern_datum(p_lernender, m.ausgegeben_am) < schule.heute_tag(p_lernender) -- WD-6: Ausgabe von einem früheren Lerntag (heute ist anderes fällig)
          or exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = m.aufgabe_id and (not schule.fehlerkarte_an(p_lernender) or v.am >= m.ausgegeben_am)) -- WD-S 3: schon beantwortet; FB-S: bei eingeschalteten Fehler-Bordkarten nur seit der Ausgabe
          or exists (select 1 from schule.aufgabe a where a.id = m.aufgabe_id and schule.etappe_heute_beantwortet(p_lernender, a.einheit_id, a.variante_gruppe)) -- WD-S 3: Etappe heute schon dran
          or not exists (select 1 from schule.aufgabe a join schule.einheit e on e.id = a.einheit_id
                          join schule.karte_stand k on k.lernender_id = p_lernender and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe and k.sitzt
                          where a.id = m.aufgabe_id and a.pool = 'uebung' and a.stufe in (2, 3) and a.freigegeben
                            and (e.status in ('geprueft', 'freigegeben') or (e.status = 'entwurf' and v_test))));
  -- 2. dieselben Karten wieder ausgeben (je Etappe höchstens eine, älteste Ausgabe zuerst)
  select coalesce(array_agg(q.aufgabe_id order by q.ausgegeben_am, q.id), '{}'), coalesce(array_agg(q.etappe order by q.ausgegeben_am, q.id), '{}')
    into v_ids, v_etappen
    from (select distinct on (a.einheit_id, a.variante_gruppe) m.id, m.aufgabe_id, m.ausgegeben_am, a.einheit_id || '/' || a.variante_gruppe etappe
            from schule.misch_ausgabe m join schule.aufgabe a on a.id = m.aufgabe_id
           where m.lernender_id = p_lernender and m.einheit_id = p_einheit and m.eingeloest_am is null and m.verfallen_am is null
           order by a.einheit_id, a.variante_gruppe, m.ausgegeben_am, m.id) q;
  if cardinality(v_ids) > p_anzahl then v_ids := v_ids[1:p_anzahl]; end if;
  -- 3. auffüllen, wenn weniger als gewünscht offen sind – nur aus Etappen, die noch keine offene Karte haben
  if cardinality(v_ids) < p_anzahl then
    v_neu := schule.mischkarten_waehlen(p_lernender, p_einheit, 50);
    select et.x->>'lernziel' into v_lz from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality et(x, nr)
     where e.id = p_einheit and not exists (select 1 from schule.karte_stand k where k.lernender_id = p_lernender and k.einheit_id = e.id and k.lernziel = et.x->>'lernziel' and k.sitzt)
     order by et.nr limit 1;
    for v_x in select y.j from jsonb_array_elements(v_neu) with ordinality y(j, nr) order by y.nr loop
      exit when cardinality(v_ids) >= p_anzahl;
      continue when (v_x->>'id')::bigint = any(v_ids)
        or ((v_x->>'einheit_id') || '/' || (select a.variante_gruppe from schule.aufgabe a where a.id = (v_x->>'id')::bigint)) = any(v_etappen);
      v_ids := v_ids || (v_x->>'id')::bigint;
      v_etappen := v_etappen || ((v_x->>'einheit_id') || '/' || (select a.variante_gruppe from schule.aufgabe a where a.id = (v_x->>'id')::bigint));
      insert into schule.misch_ausgabe(lernender_id, aufgabe_id, einheit_id, lernziel) values (p_lernender, (v_x->>'id')::bigint, p_einheit, v_lz)
      on conflict (lernender_id, aufgabe_id) where eingeloest_am is null
      do update set ausgegeben_am = now(), verfallen_am = null, einheit_id = excluded.einheit_id, lernziel = excluded.lernziel;
    end loop;
  end if;
  -- 4. Antwort (Anzeige der Bordkarte + einheit_id, quelle, stadt, etappe) in VERBINDLICHER Reihenfolge (WD-6): fällige zuerst, die am längsten fälligen
  --    zuerst (faellig_am, Stufe, Etappe – wie mischkarten_waehlen), danach dieser Flug, dieser Kontinent, älter. Je Karte: rang (1..n), faellig und der Takt
  --    dieses Abrufs (misch_jede, misch_ab, stau aus schule.misch_takt). Die App nimmt die Karten in der Reihenfolge von rang.
  v_takt := schule.misch_takt(p_lernender);
  return (select coalesce(jsonb_agg(z.j || jsonb_build_object('rang', z.pos, 'faellig', z.vorrang = 0, 'misch_jede', v_takt->'jede', 'misch_ab', v_takt->'ab',
                                                              'stau', v_takt->'stau') order by z.pos), '[]'::jsonb) from (
    select y.*, row_number() over (order by y.vorrang, y.f_am nulls first, y.f_stufe, y.f_e, y.f_lz, y.rang, y.nr) pos from (
    select schule.aufgabe_anzeige(a, true) || jsonb_build_object('einheit_id', a.einheit_id,
             'quelle', case when a.einheit_id = p_einheit then 'flug' when b.kontinent_id = (select b2.kontinent_id from schule.einheit e2 join schule.block b2 on b2.id = e2.block_id where e2.id = p_einheit) then 'kontinent' else 'aelter' end,
             'stadt', b.stadt,
             'etappe', (select et->>'titel' from jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) et where et->>'lernziel' = a.variante_gruppe limit 1)) j,
           case when a.einheit_id = p_einheit then 1 when b.kontinent_id = (select b2.kontinent_id from schule.einheit e2 join schule.block b2 on b2.id = e2.block_id where e2.id = p_einheit) then 2 else 3 end rang,
           u.nr, case when f.ja then 0 else 1 end vorrang, -- WD-3
           case when f.ja then k.faellig_am end f_am, case when f.ja then k.wdh_stufe end f_stufe, case when f.ja then a.einheit_id end f_e, case when f.ja then a.variante_gruppe end f_lz
      from unnest(v_ids) with ordinality u(id, nr) join schule.aufgabe a on a.id = u.id join schule.einheit e on e.id = a.einheit_id join schule.block b on b.id = e.block_id
      left join schule.karte_stand k on k.lernender_id = p_lernender and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe
      cross join lateral (select k.lernender_id is not null and coalesce(schule.karte_faellig(k), false) ja) f) y) z);
end $function$
$wdx$;
    execute $wdx$create or replace function schule.karte_wdh_ereignis()
 returns trigger language plpgsql set search_path to ''
as $function$
declare v_bestanden boolean; v_sterne int := 0; v_beginn text; v_abgelegt jsonb; v_erg jsonb; v_tag date;
  v_erst boolean := false; v_erl int; v_erl_sterne int; -- WD-6
  v_hilfe boolean := coalesce(nullif(current_setting('schule.antwort_hilfe', true), ''), '0')::int > 0;
  v_nur_selbst boolean := coalesce((select (r.wert #>> '{}')::boolean from schule.regel r where r.schluessel = 'wdh_nur_selbst'), true);
begin
  -- WD-6: neue Landung, Wiederöffnen oder Rücknahme -> Erlass-Vermerk und Sprung-Zähler beginnen neu
  if new.sitzt is distinct from old.sitzt or new.sitzt_am is distinct from old.sitzt_am then new.wdh_erlass := null; new.wdh_sprung := 0; end if;
  -- Rückfall nach dem Ablegen: kommt eine abgelegte Etappe wieder in den Takt (Fehler beim Üben, falsche Mischkarte, Nachtest), dann mit Stufe 2 am nächsten Lerntag
  if old.sitzt and new.sitzt and old.wdh_ab is null and old.faellig_am is null and old.wdh_lerntage is null and new.wdh_ab is not null
     and exists (select 1 from schule.abgelegt g where g.lernender_id = new.lernender_id and g.bezug = 'etappe:' || new.einheit_id || ':' || new.lernziel) then
    new.wdh_stufe := 2; new.wdh_lerntage := 1; new.faellig_am := new.wdh_ab + interval '1 day';
  end if;
  if new.richtig <= old.richtig and new.falsch <= old.falsch then return new; end if;   -- keine Antwort
  -- WD-2: Antwort auf eine Etappe der heutigen Runde → bearbeitet (richtig oder falsch)
  v_tag := schule.heute_tag(new.lernender_id);
  update schule.wdh_runde_etappe set bearbeitet_am = now()
   where lernender_id = new.lernender_id and tag = v_tag and einheit_id = new.einheit_id and lernziel = new.lernziel and bearbeitet_am is null;
  if found then perform schule.wdh_runde_pruefen(new.lernender_id, v_tag); end if;
  if not old.sitzt or not schule.karte_faellig(old) then return new; end if;               -- keine Wiederholung
  -- WD-S 3: Mischkarte ohne gültige Ausgabe – nicht als Wiederholung buchen (Takt bleibt wie vorher)
  if coalesce(current_setting('schule.kein_wdh', true), '') = '1' then
    new.wdh_stufe := old.wdh_stufe; new.faellig_am := old.faellig_am; new.wdh_ab := old.wdh_ab; new.wdh_lerntage := old.wdh_lerntage;
    new.wdh_fehler := old.wdh_fehler; new.sitzt := old.sitzt; new.geoeffnet_am := old.geoeffnet_am;
    return new;
  end if;
  -- WD-6: erste fällige Wiederholung seit der Landung (noch kein Vermerk) – egal ob Check-in, Mischkarte oder Flugtest; Ausgang wird vermerkt
  --       (falsch, mit Tipp oder 2. Versuch = nicht bestanden: kein Erlass). Ein Flugtest-Sprung einer NICHT fälligen Etappe zählt nicht als erste Wiederholung.
  v_erst := old.wdh_erlass is null and old.sitzt_am is not null;
  if v_erst then
    new.wdh_erlass := jsonb_build_object('erlassen', 0, 'bestanden', false, 'art', old.landung_art, 'am', now(),
      'weg', case when coalesce(current_setting('schule.wdh_weg', true), '') = 'test' then 'test'
                  when new.misch_ok_am is distinct from old.misch_ok_am or coalesce(current_setting('schule.misch_ausgang', true), '') like '%:t' then 'misch'
                  else 'checkin' end);
  end if;
  -- WD-S 3/4: richtig mit Tipp oder im zweiten Versuch – kein Fortschritt, kein Fehler, keine Sterne, am nächsten Lerntag wieder
  if new.richtig > old.richtig and v_hilfe and v_nur_selbst then
    new.wdh_stufe := old.wdh_stufe; new.wdh_fehler := old.wdh_fehler; new.sitzt := old.sitzt;
    new.wdh_ab := now(); new.wdh_lerntage := 1; new.faellig_am := now() + interval '1 day';
    perform set_config('schule.wdh_ergebnis', jsonb_build_object('bestanden', false, 'sterne', 0, 'stufe_neu', new.wdh_stufe, 'naechste_in', 1,
                                                                  'einheit_id', new.einheit_id, 'lernziel', new.lernziel, 'mit_hilfe', true)::text, true);
    perform set_config('schule.wdh_karte', new.einheit_id || '/' || new.lernziel, true);  -- WD-S 4: mit Hilfe 0 Sterne (auch keine Übungssterne)
    return new;
  end if;
  v_bestanden := new.richtig > old.richtig and new.sitzt and new.wdh_fehler = 0 and new.wdh_ab is distinct from old.wdh_ab
                 and new.wdh_stufe = least(old.wdh_stufe + 1, 4);
  if v_bestanden then
    v_beginn := coalesce(extract(epoch from coalesce(old.wdh_ab, old.faellig_am))::bigint::text, 'x');
    insert into schule.sterne (lernender_id, menge, grund, bezug)
    values (new.lernender_id, schule.wd_regel('sterne_wdh_richtig', 10), 'wdh', 'wdh:' || new.einheit_id || ':' || new.lernziel || ':' || v_beginn)
    on conflict do nothing returning menge into v_sterne;
    perform set_config('schule.wdh_karte', new.einheit_id || '/' || new.lernziel, true);  -- sterne_aus_versuch: für diesen Versuch keine 'uebung'-Sterne
    -- WD-6 Erlass: erste fällige Wiederholung bestanden nach direkter (wdh_erlass_direkt, 2) bzw. sauberer (wdh_erlass_sauber, 1) EIGENER Landung –
    --   nicht „wieder gelandet“, nicht gesetzt, ohne Landungsart nie. Obergrenze: übersprungene Wiederholungen je Landung (wdh_sprung) höchstens wdh_spruenge_max;
    --   die Stufe springt, Abstand nach dem Takt der neuen Stufe ab heute. Erlassene Wiederholungen: Sterne gutschreiben, wenn wdh_erlass_sterne = 1.
    if v_erst then
      new.wdh_erlass := new.wdh_erlass || jsonb_build_object('bestanden', true);
      v_erl := case when old.gesetzt_am is null and old.wdh_gesetzt_am is null and not coalesce((old.landung->>'wieder_gelandet')::boolean, false)
                         and (old.landung->>'am')::timestamptz is not distinct from old.sitzt_am
                    then case old.landung_art when 'direkt' then schule.wd_regel('wdh_erlass_direkt', 2) when 'sauber' then schule.wd_regel('wdh_erlass_sauber', 1) end end;
      v_erl := least(greatest(coalesce(v_erl, 0), 0), greatest(schule.wd_regel('wdh_spruenge_max', 2) - coalesce(old.wdh_sprung, 0), 0), 4 - new.wdh_stufe);
      if v_erl > 0 then
        new.wdh_stufe := new.wdh_stufe + v_erl; new.wdh_lerntage := (array[1, 3, 7, 14, 30])[new.wdh_stufe + 1];
        new.faellig_am := new.wdh_ab + new.wdh_lerntage * interval '1 day'; new.wdh_sprung := coalesce(old.wdh_sprung, 0) + v_erl;
        new.wdh_erlass := new.wdh_erlass || jsonb_build_object('erlassen', v_erl);
        if schule.wd_regel('wdh_erlass_sterne', 1) = 1 then
          insert into schule.sterne (lernender_id, menge, grund, bezug)
          values (new.lernender_id, schule.wd_regel('sterne_wdh_richtig', 10) * v_erl, 'wdh', 'wdh_erlass:' || new.einheit_id || ':' || new.lernziel || ':' || v_beginn)
          on conflict do nothing returning menge into v_erl_sterne;
          v_sterne := coalesce(v_sterne, 0) + coalesce(v_erl_sterne, 0);
          new.wdh_erlass := new.wdh_erlass || jsonb_build_object('sterne', coalesce(v_erl_sterne, 0));
        end if;
      else v_erl := null; end if;
    end if;
    if old.wdh_stufe >= 4 then                                                             -- fünfte Wiederholung (30 Lerntage) bestanden: abgelegt
      new.faellig_am := null; new.wdh_ab := null; new.wdh_lerntage := null;
      v_abgelegt := schule.wdh_ablegen(new.lernender_id, new.einheit_id, new.lernziel);
    end if;
  end if;
  v_erg := jsonb_strip_nulls(jsonb_build_object('bestanden', v_bestanden, 'sterne', coalesce(v_sterne, 0), 'stufe_neu', new.wdh_stufe,
             'naechste_in', case when new.sitzt then new.wdh_lerntage end, 'einheit_id', new.einheit_id, 'lernziel', new.lernziel, 'abgelegt', v_abgelegt, 'erlassen', v_erl));
  perform set_config('schule.wdh_ergebnis', v_erg::text, true);
  return new;
end $function$
$wdx$;
    execute $wdx$create trigger versuch_test_wdh after insert on schule.versuch for each row when (new.testsitzung_id is not null) execute function schule.versuch_test_wdh()$wdx$;
    execute $wdx$comment on trigger versuch_test_wdh on schule.versuch is 'WD-6: richtige Testaufgabe auf fälliger Etappe = bestandene Wiederholung'$wdx$;
    v_kurz := format('eingespielt; Erlass-Anspruch offen bei %s Karten;', n_vor);
  end if;
  v_kurz := v_kurz || format(' Regeln angelegt: %s;', n_regel);
  if (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.mischkarten_waehlen(bigint, bigint, integer)')) is distinct from m_neu_0
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.mischkarten(bigint, bigint, integer)')) is distinct from m_neu_1
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.karte_wdh_ereignis()')) is distinct from m_neu_2
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.misch_takt(bigint)')) is distinct from m_fn_0
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.versuch_test_wdh()')) is distinct from m_fn_1
     or (select concat_ws('|', l.lanname, p.provolatile, p.prosecdef, pg_get_function_result(p.oid), pg_get_function_arguments(p.oid), coalesce(p.proconfig::text, ''), coalesce(p.proacl::text, '')) from pg_proc p join pg_language l on l.oid = p.prolang where p.oid = to_regprocedure('schule.mischkarten_waehlen(bigint, bigint, integer)')) is distinct from e_vor->>'schule.mischkarten_waehlen(bigint, bigint, integer)'
     or (select concat_ws('|', l.lanname, p.provolatile, p.prosecdef, pg_get_function_result(p.oid), pg_get_function_arguments(p.oid), coalesce(p.proconfig::text, ''), coalesce(p.proacl::text, '')) from pg_proc p join pg_language l on l.oid = p.prolang where p.oid = to_regprocedure('schule.mischkarten(bigint, bigint, integer)')) is distinct from e_vor->>'schule.mischkarten(bigint, bigint, integer)'
     or (select concat_ws('|', l.lanname, p.provolatile, p.prosecdef, pg_get_function_result(p.oid), pg_get_function_arguments(p.oid), coalesce(p.proconfig::text, ''), coalesce(p.proacl::text, '')) from pg_proc p join pg_language l on l.oid = p.prolang where p.oid = to_regprocedure('schule.karte_wdh_ereignis()')) is distinct from e_vor->>'schule.karte_wdh_ereignis()'
     or (select count(*) from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'karte_stand' and c.column_name in ('wdh_erlass', 'wdh_sprung')) <> 2 then
    raise exception 'WD-6 ABBRUCH – nichts geändert: Änderung nicht vollständig angekommen (md5 oder Eigenschaften)'; end if;
  v_nachher := (select coalesce(jsonb_object_agg(l.id::text, jsonb_build_object('faellig', (select count(*)::int from schule.karte_stand k where k.lernender_id = l.id and schule.karte_faellig(k)),
                  'runde_heute', (select w.ziel from schule.wdh_runde w where w.lernender_id = l.id and w.tag = schule.heute_tag(l.id)),
                  'rundengroesse', schule.wdh_runde_groesse(l.id, (select count(*)::int from schule.karte_stand k where k.lernender_id = l.id and schule.karte_faellig(k))),
                  'takt', schule.misch_takt(l.id),
                  'misch', case when e.e is not null then (select jsonb_agg(jsonb_build_object('f', (x.j->>'faellig')::boolean, 'q', x.j->>'quelle',
                                     'tage', (select (now()::date - k.faellig_am::date) from schule.aufgabe a join schule.karte_stand k
                                                on k.lernender_id = l.id and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe
                                               where a.id = (x.j->>'id')::bigint and (x.j->>'faellig')::boolean)) order by x.nr)
                  from jsonb_array_elements(schule.mischkarten_waehlen(l.id, e.e, 6)) with ordinality x(j, nr)) end,
                  'test_28_tage', (select jsonb_build_object('richtig_selbst', count(*), 'auf_gelandeter_etappe', count(*) filter (where k.sitzt_am <= v.am),
                   'davon_heute_faellig_naeherung', count(*) filter (where k.sitzt_am <= v.am and k.sitzt and schule.karte_faellig(k)))
               from schule.versuch v join schule.testsitzung t on t.id = v.testsitzung_id join schule.aufgabe a on a.id = v.aufgabe_id
               left join schule.karte_stand k on k.lernender_id = v.lernender_id and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe
              where v.lernender_id = l.id and v.am >= now() - interval '28 days' and v.richtig and coalesce(v.hilfe, 0) = 0 and coalesce(v.anlauf, 1) = 1
                and coalesce((select rg.wert from schule.regel rg where rg.schluessel = 'wdh_test_arten') ? t.art, false)
                and a.pool in ('test', 'korrektur', 'sicherung') and schule.aufgabe_zaehlt(a)),
                  'erlass', (select jsonb_build_object(
                   'anspruch_offen', jsonb_build_object('direkt', count(*) filter (where k.landung_art = 'direkt' and k.wdh_erlass is null),
                                                        'sauber', count(*) filter (where k.landung_art = 'sauber' and k.wdh_erlass is null)),
                   'rueckwirkung_betraefe', jsonb_build_object(
                     'direkt', count(*) filter (where k.landung_art = 'direkt' and k.wdh_erlass ? 'vor_wd6' and k.wdh_stufe in (1, 2) and k.wdh_fehler = 0 and exists (select 1 from schule.sterne s where s.lernender_id = k.lernender_id and s.grund = 'wdh' and s.bezug = 'wdh:' || k.einheit_id || ':' || k.lernziel || ':' || extract(epoch from k.sitzt_am)::bigint::text)),
                     'sauber', count(*) filter (where k.landung_art = 'sauber' and k.wdh_erlass ? 'vor_wd6' and k.wdh_stufe = 1 and k.wdh_fehler = 0 and exists (select 1 from schule.sterne s where s.lernender_id = k.lernender_id and s.grund = 'wdh' and s.bezug = 'wdh:' || k.einheit_id || ':' || k.lernziel || ':' || extract(epoch from k.sitzt_am)::bigint::text))))
               from schule.karte_stand k where k.lernender_id = l.id and k.sitzt and k.gesetzt_am is null and k.wdh_gesetzt_am is null and k.landung_art in ('direkt', 'sauber')
                     and not coalesce((k.landung->>'wieder_gelandet')::boolean, false) and (k.landung->>'am')::timestamptz is not distinct from k.sitzt_am))), '{}'::jsonb)
             from schule.lernender l cross join lateral (select (select a.einheit_id from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id
                                where v.lernender_id = l.id order by v.am desc, v.id desc limit 1) e) e);

  -- ---------- Selbstprüfung (beide Pakete) ----------
  -- (a) Trigger hängen an: karte_wdh_ereignis an karte_stand (unverändert nötig), versuch_test_wdh an versuch
  if not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.karte_stand'::regclass and not t.tgisinternal and t.tgenabled <> 'D'
                   and t.tgfoid = to_regprocedure('schule.karte_wdh_ereignis()')) then
    raise exception 'WD-6 ABBRUCH – nichts geändert: Trigger karte_wdh_ereignis an karte_stand fehlt oder ist abgeschaltet'; end if;
  if (select case when t.oid is null then 'alt' when t.tgfoid = to_regprocedure('schule.versuch_test_wdh()') and t.tgenabled <> 'D' then 'neu' else 'sonst' end
               from (select 1) x left join pg_trigger t on t.tgrelid = 'schule.versuch'::regclass and t.tgname = 'versuch_test_wdh' and not t.tgisinternal) <> 'neu' then raise exception 'WD-6 ABBRUCH – nichts geändert: Trigger versuch_test_wdh nicht angekommen'; end if;
  -- (b) je Lernendem: Takt gültig; Mischkarten-Auswahl: fällige vor nicht fälligen, fällige nach faellig_am aufsteigend
  for r in select l.id, e.e from schule.lernender l cross join lateral (select (select a.einheit_id from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id
                                where v.lernender_id = l.id order by v.am desc, v.id desc limit 1) e) e loop
    v_t := schule.misch_takt(r.id);
    if v_t is null or (v_t->>'jede')::int < 1 or (v_t->>'ab')::int < 0 or jsonb_typeof(v_t->'stau') <> 'boolean'
       or ((v_t->>'stau')::boolean and (v_t->>'jede')::int <> schule.wd_regel('misch_jede_stau', 3)) then
      raise exception 'WD-6 ABBRUCH – nichts geändert: misch_takt für Lernenden % unstimmig: %', r.id, v_t; end if;
    if r.e is not null then
      select count(*) into n_bad from (
        select (x.j->>'faellig')::boolean f, lag((x.j->>'faellig')::boolean) over (order by x.nr) pf, k.faellig_am fa, lag(k.faellig_am) over (order by x.nr) pfa
          from jsonb_array_elements(schule.mischkarten_waehlen(r.id, r.e, 50)) with ordinality x(j, nr) join schule.aufgabe a on a.id = (x.j->>'id')::bigint
          join schule.karte_stand k on k.lernender_id = r.id and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe) y
       where (y.f and not y.pf) or (y.f and y.pf and y.fa < y.pfa);
      if n_bad > 0 then raise exception 'WD-6 ABBRUCH – nichts geändert: Mischkarten-Reihenfolge für Lernenden % nicht „fällige, älteste zuerst“', r.id; end if;
    end if;
    n_l := n_l + 1;
  end loop;
  declare v_kern text[] := '{}'; begin   -- nur Probelauf: Kernfälle, die nicht geprüft werden konnten

  -- ---------- nur Probelauf (ändert Daten NUR in dieser Transaktion) ----------
  -- (c) mischkarten je Lernendem (schreibt Ausgaben – wird zurückgerollt): rang 1..n lückenlos, fällige zuerst, Takt an jeder Karte
  for r in select l.id, e.e from schule.lernender l cross join lateral (select (select a.einheit_id from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id
                                where v.lernender_id = l.id order by v.am desc, v.id desc limit 1) e) e where e.e is not null loop
    v_m := schule.mischkarten(r.id, r.e);
    v_t := schule.misch_takt(r.id);
    if exists (select 1 from jsonb_array_elements(v_m) with ordinality x(j, nr)
                where (x.j->>'rang')::int <> x.nr or x.j->'misch_jede' <> v_t->'jede' or x.j->'misch_ab' <> v_t->'ab' or x.j->'stau' <> v_t->'stau'
                   or jsonb_typeof(x.j->'faellig') <> 'boolean')
       or exists (select 1 from jsonb_array_elements(v_m) with ordinality x(j, nr), jsonb_array_elements(v_m) with ordinality y(j, nr)
                   where x.nr < y.nr and not (x.j->>'faellig')::boolean and (y.j->>'faellig')::boolean) then
      raise exception 'WD-6 PROBELAUF ABBRUCH: mischkarten für Lernenden % (rang/faellig/Takt): %', r.id, v_m; end if;
    n_mk := n_mk + jsonb_array_length(v_m); n_mkf := n_mkf + (select count(*) from jsonb_array_elements(v_m) x where (x->>'faellig')::boolean);
  end loop;
  v_kurz := v_kurz || format(' Mischkarten %s, davon fällig %s;', n_mk, n_mkf);
  -- (d) Erlass und Flugtest am Testkind (nur in dieser Transaktion), je Fall frisch gelandet vor 3 Tagen; erwartet (Stufe, Lerntage, erlassen, Sprünge, +Sterne-Zeilen):
  --     direkt (3,14,2,2,+2), sauber (2,7,1,1,+2), sturm (1,3,0,0,+1), wieder gelandet (1,3,0,0,+1), Mischkarte direkt (3,14,2,2,+2, Weg misch),
  --     erste Wiederholung falsch (0,1,0,0,+0), Flugtest vor der ersten Wiederholung (nicht fällig: 0->1, Sprung 1) und danach erste Wiederholung bestanden
  --     (direkt, Obergrenze 2: nur 1 erlassen -> 3,14,1,2,+2), Flugtest fällig (sturm: 1,3,0,0,+1, Weg test), Flugtest nicht fällig (1,3,-,1,+0),
  --     Korrektur richtig / Flugtest falsch (0,-,-,0,+0)
  select l.id into v_l from schule.lernender l where l.ist_test order by l.id limit 1;
  select a.id, t.id, a.einheit_id, a.variante_gruppe into v_a, v_at, v_e, v_lz
    from schule.aufgabe a join schule.einheit e on e.id = a.einheit_id
    join schule.aufgabe t on t.einheit_id = a.einheit_id and t.variante_gruppe = a.variante_gruppe and t.pool = 'test' and t.freigegeben and schule.aufgabe_zaehlt(t)
   where v_l is not null and a.pool = 'uebung' and a.freigegeben and schule.aufgabe_zaehlt(a) and a.stufe in (2, 3) and e.status in ('geprueft', 'freigegeben')
   order by (select count(*) from schule.aufgabe y where y.einheit_id = a.einheit_id and y.variante_gruppe = a.variante_gruppe and y.pool in ('test', 'korrektur')
               and y.freigegeben and schule.aufgabe_zaehlt(y)) > 1 desc, a.einheit_id, a.variante_gruppe, a.id, t.id limit 1;
  -- zweite Testkarte derselben Etappe (für die Antwortänderungs-Fälle)
  select y.id into v_at2 from schule.aufgabe y where v_a is not null and y.einheit_id = v_e and y.variante_gruppe = v_lz and y.id <> v_at and y.pool in ('test', 'korrektur')
     and y.freigegeben and schule.aufgabe_zaehlt(y) order by (y.pool = 'test') desc, y.id limit 1;
  if v_a is null then
    v_kurz := v_kurz || ' Erlass/Flugtest am Testkind nicht geprüft (kein Testkind oder keine Etappe mit Übungs- und Testaufgabe);';
    v_kern := v_kern || 'alle Testkind-Fälle'::text;
  else
    perform set_config('schule.antwort_hilfe', '0', true);
    v_i := 0;
    foreach v_fall in array array['direkt', 'sauber', 'sturm', 'wieder', 'misch', 'falsch', 'test_dann_erlass', 'blocktest_faellig', 'blocktest_nichtfaellig',
                                  'korrektur_richtig', 'blocktest_falsch', 'richtig_dann_falsch', 'falsch_dann_richtig', 'erst_nicht_gelandet'] loop
      if v_fall in ('richtig_dann_falsch', 'falsch_dann_richtig', 'erst_nicht_gelandet') and v_at2 is null then
        v_kurz := v_kurz || format(' Fall %s nicht geprüft (keine zweite Testkarte);', v_fall); v_kern := v_kern || v_fall; continue; end if;
      v_i := v_i + 1;
      v_t0 := now() - interval '3 days' - v_i * interval '1 minute';
      insert into schule.karte_stand (lernender_id, einheit_id, lernziel) values (v_l, v_e, v_lz) on conflict do nothing;
      update schule.karte_stand set sitzt = true, sitzt_am = v_t0, gesetzt_am = null, wdh_gesetzt_am = null, wdh_stufe = 0, wdh_fehler = 0, wdh_ab = v_t0,
             wdh_lerntage = null, geoeffnet_am = null, wdh_erlass = null, wdh_sprung = 0,
             faellig_am = now() + case when v_fall in ('test_dann_erlass', 'blocktest_nichtfaellig') then interval '5 days' else interval '-1 day' end,
             landung_art = case when v_fall in ('direkt', 'misch', 'test_dann_erlass') then 'direkt' when v_fall in ('sauber', 'wieder') then 'sauber' else 'sturm' end,
             landung = jsonb_build_object('am', v_t0, 'wieder_gelandet', v_fall = 'wieder')
       where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
      select count(*) into n_st from schule.sterne s where s.lernender_id = v_l and s.grund = 'wdh';
      perform set_config('schule.misch_ausgang', '', true);
      if v_fall in ('direkt', 'sauber', 'sturm', 'wieder', 'falsch') then
        perform schule.karte_buchen(v_l, v_a, v_fall <> 'falsch', 0::smallint, now());
      elsif v_fall = 'misch' then
        update schule.misch_ausgabe set verfallen_am = now() where lernender_id = v_l and aufgabe_id = v_a and eingeloest_am is null and verfallen_am is null;
        insert into schule.misch_ausgabe (lernender_id, aufgabe_id, einheit_id, lernziel) values (v_l, v_a, v_e, v_lz)
        on conflict (lernender_id, aufgabe_id) where eingeloest_am is null do update set ausgegeben_am = now(), verfallen_am = null;
        perform schule.misch_buchen(v_l, v_a, true, 0::smallint, now());
      else
        begin   -- nur die Anlage von Testsitzung und Versuch ist abgesichert (Spalten des Live-Stands); Fehler aus WD-6 brechen ab (siehe unten)
          insert into schule.testsitzung (lernender_id, art, block_id, thema_id, einheit_id, aufgaben, status, punkte_max, gestartet_am)
          select v_l, case when v_fall = 'korrektur_richtig' then 'korrektur' else 'blocktest' end, x.block_id, x.thema_id, x.id, array[v_at] || coalesce(v_at2, v_at),
                 'laeuft', 2, now() from schule.einheit x where x.id = v_e
          returning id into v_ts;
          if v_fall = 'erst_nicht_gelandet' then   -- Gegenprüfung 1353: beim ersten richtigen Test-Versuch sitzt die Etappe nicht
            update schule.karte_stand set sitzt = false where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz; end if;
          insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, testsitzung_id, client_id, antwort)   -- live: client_id NOT NULL
          values (v_l, v_at, v_fall not in ('blocktest_falsch', 'falsch_dann_richtig'), 0, 1, v_ts, 'wd6-probe-' || v_fall || '-1', '"0"'::jsonb) returning id into v_vid;
        exception when others then
          get stacked diagnostics v_ctx = pg_exception_context;
          -- nur der innerste Rahmen zählt (der Kontext enthält sonst den ganzen Pakettext, in dem beide Namen vorkommen)
          if split_part(v_ctx, E'\n', 1) ~ '(versuch_test_wdh|karte_wdh_ereignis)' then
            raise exception 'WD-6 PROBELAUF ABBRUCH: Fall % (Testaufgabe): % / %', v_fall, sqlerrm, v_ctx; end if;
          v_kurz := v_kurz || format(' Fall %s nicht geprüft (Anlage Testsitzung/Versuch: %s);', v_fall, left(sqlerrm, 80));
          v_kern := v_kern || v_fall;
          continue;
        end;
        if v_fall = 'erst_nicht_gelandet' then
          -- kein Vermerk, keine Buchung; dann wieder gelandet und fällig: eine andere Karte derselben laufenden Sitzung bucht
          if exists (select 1 from schule.wdh_test_sprung j where j.testsitzung_id = v_ts) then
            raise exception 'WD-6 PROBELAUF ABBRUCH: Fall % – Vermerk ohne Buchung', v_fall; end if;
          update schule.karte_stand set sitzt = true, sitzt_am = clock_timestamp() - interval '3 days', wdh_stufe = 0, wdh_fehler = 0,
                 wdh_ab = clock_timestamp() - interval '3 days', wdh_lerntage = null, faellig_am = now() - interval '1 day'
           where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
          insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, testsitzung_id, client_id, antwort)
          values (v_l, v_at2, true, 0, 1, v_ts, 'wd6-probe-' || v_fall || '-2', '"0"'::jsonb);
          if (select count(*) from schule.wdh_test_sprung j where j.testsitzung_id = v_ts) <> 1 then
            raise exception 'WD-6 PROBELAUF ABBRUCH: Fall % – nach der Buchung kein Vermerk', v_fall; end if;
        end if;
        if v_fall in ('richtig_dann_falsch', 'falsch_dann_richtig') then
          -- Antwort geändert (wie test_antwort_intern im Konfliktzweig: vorhandene Zeile überschreiben), dann zweite Karte derselben Etappe richtig
          select wdh_stufe into v_st from schule.karte_stand where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
          update schule.versuch set richtig = (v_fall = 'falsch_dann_richtig'), antwort = '"geaendert"'::jsonb, am = clock_timestamp() where id = v_vid;
          if (select wdh_stufe from schule.karte_stand where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz) <> v_st then
            raise exception 'WD-6 PROBELAUF ABBRUCH: Fall % – die geänderte Antwort hat den Takt bewegt', v_fall; end if;
          insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, testsitzung_id, client_id, antwort)
          values (v_l, v_at2, true, 0, 1, v_ts, 'wd6-probe-' || v_fall || '-2', '"0"'::jsonb);
        end if;
        if v_fall = 'test_dann_erlass' then   -- jetzt wird die Etappe fällig, die erste Wiederholung im Check-in bestanden
          update schule.karte_stand set wdh_lerntage = null, faellig_am = now() - interval '1 minute' where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
          perform schule.karte_buchen(v_l, v_a, true, 0::smallint, clock_timestamp());   -- eigene Zeit (der Flugtest-Sprung hat now() dieser Transaktion)
        end if;
      end if;
      select * into v_k from schule.karte_stand where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
      v_soll := case v_fall when 'direkt' then '3|14|2|2|2|checkin' when 'sauber' then '2|7|1|1|2|checkin' when 'sturm' then '1|3|0|0|1|checkin'
                  when 'wieder' then '1|3|0|0|1|checkin' when 'misch' then '3|14|2|2|2|misch' when 'falsch' then '0|1|0|0|0|checkin'
                  when 'test_dann_erlass' then '3|14|1|2|2|checkin' when 'blocktest_faellig' then '1|3|0|0|1|test'
                  when 'richtig_dann_falsch' then '1|3|0|0|1|test' when 'falsch_dann_richtig' then '1|3|0|0|1|test' when 'erst_nicht_gelandet' then '1|3|0|0|1|test' when 'blocktest_nichtfaellig' then '1|3|-|1|0|-'
                  else '0|-|-|0|0|-' end;
      v_ist := concat_ws('|', v_k.wdh_stufe, coalesce(v_k.wdh_lerntage::text, '-'), coalesce(v_k.wdh_erlass->>'erlassen', '-'), v_k.wdh_sprung,
                         (select count(*) from schule.sterne s where s.lernender_id = v_l and s.grund = 'wdh') - n_st, coalesce(v_k.wdh_erlass->>'weg', '-'));
      if v_ist is distinct from v_soll then
        raise exception 'WD-6 PROBELAUF ABBRUCH: Fall % ergibt % (Stufe|Lerntage|erlassen|Sprünge|+Sterne|Weg), erwartet %; Vermerk %', v_fall, v_ist, v_soll, v_k.wdh_erlass; end if;
      n_fall := n_fall + 1;
    end loop;
    v_kurz := v_kurz || format(' Erlass/Flugtest am Testkind: %s Fälle wie erwartet;', n_fall);
  end if;
  raise notice 'WD-6 Probe-Bericht – vorher: %; nachher: %;%', v_vorher, v_nachher, v_kurz;   -- voller Bericht (lang) als NOTICE
  -- ein Kernfall ungeprüft (Test-Sprung, Eindeutigkeit je Sitzung/Etappe, Richtungswechsel) = NICHT vollständig (Gegenprüfung 1351)
  raise exception '%', left(format('WD-6 PROBELAUF %s – %s, %s Lernende geprüft;%s Bericht als NOTICE – ALLES zurückgerollt (nichts eingespielt)', case when cardinality(v_kern) > 0 then 'NICHT vollständig (Kernfälle ungeprüft: ' || array_to_string(v_kern, ', ') || ')' else 'bestanden' end, case when n_alt = 0 then 'war schon eingespielt' else 'angewandt' end, n_l, v_kurz), 590);
  end;
end $wd6$;
