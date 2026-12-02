-- WD-6 „Wiederholung gezielt“ (Probelauf – rollt am Ende ALLES zurück).
-- Erzeugt von tools/tests/wd6_einspielen.py – nicht von Hand ändern. Test: tools/tests/wd6_test.py. Schnittstelle: inhalte/plan/wd6-schnittstelle.md.
-- Voraussetzung: FB-S, WD-S 4 (live). Umfang nach Entscheidung des Nutzers: KEIN Erlass. WAS:
--   1. schule.mischkarten_waehlen(bigint, bigint, integer): fällige Etappen zuerst, flugübergreifend, die am längsten fälligen zuerst (faellig_am, Stufe, Etappe – wie wdh_runde_holen).
--      schule.mischkarten(bigint, bigint, integer): Ausgaben eines früheren Lerntags verfallen; Antwort in VERBINDLICHER Reihenfolge mit rang, faellig und dem Takt (misch_jede, misch_ab, stau).
--   2. neu schule.misch_takt(bigint): Stau = fällige − im Check-in > misch_stau_ab; dann jede misch_jede_stau-te (3) Bordkarte, ab misch_ab_stau (0) gelandeten Etappen.
--   3. neu schule.versuch_test_wdh() + Trigger versuch_test_wdh (after insert on schule.versuch, nur Testversuche): richtige Testaufgabe (1. Versuch, ohne Tipp, Testart in
--      wdh_test_arten = Flugtest/Nachtragstest) bringt die gelandete Etappe IMMER eine Stufe nach vorn (fällig: bestandene Wiederholung mit Sternen/Ablegen;
--      nicht fällig: nur Sprung, ohne Sterne; letzte Stufe und nicht fällig: nichts); je Etappe und Testsitzung einmal.
--   4. Check-in kleiner: wdh_runde_max 12 -> 8, wdh_runde_max_bis_kl6 10 -> 6 (alt -> neu, neu -> nichts, sonst Abbruch). wdh_runde_min (6) bleibt.
--      Rücknahme: update schule.regel set wert = '12' where schluessel = 'wdh_runde_max'; update schule.regel set wert = '10' where schluessel = 'wdh_runde_max_bis_kl6';
--   Neue Regeln (fehlen -> anlegen): misch_jede_stau 3, misch_stau_ab 0, misch_ab_stau 0, wdh_test_arten ["blocktest"] (zuschaltbar nachtest, korrektur).
-- Geändert (prosrc-md5 alt -> neu; neu -> nichts; sonst Abbruch):
--   schule.mischkarten_waehlen(bigint, bigint, integer)  27cd8e750a8cb324168da53eeb351a69 -> 1691aea3d4286dd6391d048e03249777
--   schule.mischkarten(bigint, bigint, integer)  b5674cbb53d0636617275c3b833596d9 -> 15854001fb57605fa0355f3cc7df1283
--   neu schule.misch_takt(bigint)  16cf788f92bb3e894e9d50478abc2bc0
--   neu schule.versuch_test_wdh()  fc68d0cf14c87b3fddecdbd2f0bae6e6
-- Unverändert (Bezug): karte_wdh_ereignis, karte_buchen, misch_buchen, versuch_karte, wdh_runde_holen, wdh_runde_groesse, misch_gueltig, wdh_aufgabe_waehlen.
-- Kein DROP, kein DELETE. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s, statement_timeout 120 s.
do $wd6$
declare
  m_alt_0 constant text := '27cd8e750a8cb324168da53eeb351a69'; m_neu_0 constant text := '1691aea3d4286dd6391d048e03249777';
  m_alt_1 constant text := 'b5674cbb53d0636617275c3b833596d9'; m_neu_1 constant text := '15854001fb57605fa0355f3cc7df1283';
  m_fn_0 constant text := '16cf788f92bb3e894e9d50478abc2bc0';
  m_fn_1 constant text := 'fc68d0cf14c87b3fddecdbd2f0bae6e6';
  fehler text[] := '{}'; z_f text[] := '{}'; z_tr text; d text; r record; v_k schule.karte_stand; n_neu int; n_alt int; n_l int := 0; n_bad int; n_regel int := 0;
  e_vor jsonb := '{}'; v_t jsonb; v_m jsonb; v_kurz text := ''; v_vorher jsonb; v_nachher jsonb;
  v_l bigint; v_a bigint; v_e bigint; v_lz text; v_fall text; v_ts bigint; v_ctx text; n_st int;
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
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.misch_takt(bigint)');
  z_f := z_f || case when d is null then 'alt' when d = m_fn_0 then 'neu' else 'sonst' end;
  if d is not null and d <> m_fn_0 then fehler := fehler || format('%s ist vorhanden, aber nicht im neuen Stand (md5 %s)', 'schule.misch_takt(bigint)', d); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.versuch_test_wdh()');
  z_f := z_f || case when d is null then 'alt' when d = m_fn_1 then 'neu' else 'sonst' end;
  if d is not null and d <> m_fn_1 then fehler := fehler || format('%s ist vorhanden, aber nicht im neuen Stand (md5 %s)', 'schule.versuch_test_wdh()', d); end if;
  z_tr := (select case when t.oid is null then 'alt' when t.tgfoid = to_regprocedure('schule.versuch_test_wdh()') and t.tgenabled <> 'D' then 'neu' else 'sonst' end
               from (select 1) x left join pg_trigger t on t.tgrelid = 'schule.versuch'::regclass and t.tgname = 'versuch_test_wdh' and not t.tgisinternal);
  if z_tr = 'sonst' then fehler := fehler || text 'Trigger versuch_test_wdh vorhanden, aber nicht auf schule.versuch_test_wdh() oder abgeschaltet'; end if;
  if cardinality(fehler) = 0 then
    n_neu := (select count(*) from unnest(z_f || z_tr) x where x = 'neu');
    n_alt := (select count(*) from unnest(z_f || z_tr) x where x = 'alt');
    if n_neu > 0 and n_alt > 0 then fehler := fehler || format('Zwischenzustand: Funktionen %s, Trigger %s', array_to_string(z_f, ','), z_tr); end if;
  end if;
  -- neue Regeln: fehlen -> anlegen; vorhanden -> gültig?
  for r in select g.k, g.lo, g.hi, x.wert from (values
    ('misch_jede_stau', '3'::jsonb, 1, 20, 'WD-6: bei Stau (fällige Wiederholungen über dem Check-in) jede n-te Bordkarte als Mischkarte (alle Klassen)'),
    ('misch_stau_ab', '0'::jsonb, 0, 99, 'WD-6: Stau, wenn fällige − im Check-in (offene Etappen der heutigen Runde; vor der Runde: Rundengröße) größer als dieser Wert'),
    ('misch_ab_stau', '0'::jsonb, 0, 20, 'WD-6: bei Stau Mischkarten schon ab so vielen gelandeten Etappen im Flug (ohne Stau gilt misch_ab_gelandet)'),
    ('wdh_test_arten', '["blocktest"]'::jsonb, null::int, null::int, 'WD-6: Testarten, deren richtige Aufgabe (1. Versuch, ohne Tipp) eine gelandete Etappe eine Wiederholungsstufe nach vorn bringt (blocktest = Flugtest und Nachtragstest; zuschaltbar nachtest, korrektur); [] = aus')) g(k, w, lo, hi, h) join schule.regel x on x.schluessel = g.k loop
    if r.lo is null then
      if jsonb_typeof(r.wert) is distinct from 'array' or exists (select 1 from jsonb_array_elements(r.wert) y where jsonb_typeof(y) <> 'string' or not (y #>> '{}') = any(array['blocktest', 'korrektur', 'nachtest'])) then
        fehler := fehler || format('Regel %s hat einen ungültigen Wert %s (erlaubt: Liste aus %s)', r.k, r.wert, array['blocktest', 'korrektur', 'nachtest']); end if;
    elsif jsonb_typeof(r.wert) is distinct from 'number' or (r.wert #>> '{}')::numeric not between r.lo and r.hi or (r.wert #>> '{}')::numeric <> trunc((r.wert #>> '{}')::numeric) then
      fehler := fehler || format('Regel %s hat einen ungültigen Wert %s (erlaubt ganze Zahl %s–%s)', r.k, r.wert, r.lo, r.hi); end if;
  end loop;
  -- Check-in-Obergrenzen: alt -> neu, neu -> nichts, sonst Abbruch (Rücknahme: alte Werte zurücksetzen)
  for r in select x.k, x.alt, x.neu, g.wert from (values ('wdh_runde_max', 12, 8), ('wdh_runde_max_bis_kl6', 10, 6)) x(k, alt, neu) left join schule.regel g on g.schluessel = x.k loop
    if r.wert is null or jsonb_typeof(r.wert) <> 'number' or (r.wert #>> '{}')::numeric not in (r.alt, r.neu) then
      fehler := fehler || format('Regel %s hat den Wert %s (erwartet %s oder %s)', r.k, r.wert, r.alt, r.neu); end if;
  end loop;
  if schule.wd_regel('wdh_runde_min', 6) > 6 then fehler := fehler || format('wdh_runde_min %s größer als die neue Obergrenze', schule.wd_regel('wdh_runde_min', 6)); end if;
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
    ('wdh_test_arten', '["blocktest"]'::jsonb, null::int, null::int, 'WD-6: Testarten, deren richtige Aufgabe (1. Versuch, ohne Tipp) eine gelandete Etappe eine Wiederholungsstufe nach vorn bringt (blocktest = Flugtest und Nachtragstest; zuschaltbar nachtest, korrektur); [] = aus')) g(k, w, lo, hi, h) order by g.k on conflict (schluessel) do nothing;
  get diagnostics n_regel = row_count;
  update schule.regel set wert = '8'::jsonb where schluessel = 'wdh_runde_max' and wert = '12'::jsonb;
  get diagnostics n_bad = row_count; n_regel := n_regel + n_bad;
  update schule.regel set wert = '6'::jsonb where schluessel = 'wdh_runde_max_bis_kl6' and wert = '10'::jsonb;
  get diagnostics n_bad = row_count; n_regel := n_regel + n_bad;
  if n_alt = 0 then
    v_kurz := 'Funktionen und Trigger schon eingespielt, nichts geändert;';
  else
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
declare a schule.aufgabe; v_art text; v_zeit timestamptz := now();
begin
  -- WD-6: richtige Testaufgabe (1. Versuch, ohne Tipp) aus einer Testart der Liste wdh_test_arten bringt eine GELANDETE Etappe IMMER eine Wiederholungsstufe
  --       nach vorn (Entscheidung des Nutzers), neuer Abstand ab heute. Fällig: das ist eine bestandene Wiederholung (Sterne, nach der fünften abgelegt –
  --       bucht der Trigger karte_wdh_ereignis). Nicht fällig: nur der Sprung, ohne Sterne; auf der letzten Stufe und nicht fällig: nichts (kein vorzeitiges Ablegen).
  --       Höchstens ein Sprung je Etappe und Testsitzung. Falsch, mit Tipp oder im 2. Versuch: nichts (ein Test verschlechtert den Takt nie).
  --       Nachweis/lernziel_stand bucht der Test wie bisher.
  if not coalesce(new.richtig, false) or coalesce(new.hilfe, 0) <> 0 or coalesce(new.anlauf, 1) <> 1 then return new; end if;
  select t.art into v_art from schule.testsitzung t where t.id = new.testsitzung_id;
  if v_art is null or not coalesce((select r.wert from schule.regel r where r.schluessel = 'wdh_test_arten') ? v_art, false) then return new; end if;
  select * into a from schule.aufgabe x where x.id = new.aufgabe_id;
  if a.id is null or a.pool not in ('test', 'korrektur', 'sicherung') or not schule.aufgabe_zaehlt(a) then return new; end if;   -- Heft (zaehlt = nein) nie
  -- je Etappe und Testsitzung höchstens ein Sprung (schon eine richtige eigene Antwort dieser Sitzung auf dieselbe Etappe)
  if exists (select 1 from schule.versuch v join schule.aufgabe x on x.id = v.aufgabe_id
              where v.testsitzung_id = new.testsitzung_id and v.id <> new.id and v.richtig and coalesce(v.hilfe, 0) = 0 and coalesce(v.anlauf, 1) = 1
                and x.einheit_id = a.einheit_id and x.variante_gruppe = a.variante_gruppe) then return new; end if;
  -- Buchung wie misch_buchen (WD-3) bei „richtig, selbst“, ohne Mischkarten-Beleg; zusätzlich für nicht fällige Etappen (dann ohne Sterne: der Trigger
  -- karte_wdh_ereignis wertet nur fällige als Wiederholung)
  update schule.karte_stand k set richtig = k.richtig + 1, zuletzt = v_zeit, wdh_fehler = 0, wdh_stufe = least(k.wdh_stufe + 1, 4),
         faellig_am = v_zeit + (array[1, 3, 7, 14, 30])[least(k.wdh_stufe + 1, 4) + 1] * interval '1 day',
         wdh_ab = v_zeit, wdh_lerntage = (array[1, 3, 7, 14, 30])[least(k.wdh_stufe + 1, 4) + 1]
   where k.lernender_id = new.lernender_id and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe and k.sitzt
     and (k.wdh_ab is not null or k.faellig_am is not null) and (schule.karte_faellig(k) or k.wdh_stufe < 4);   -- abgelegt (ohne Takt) oder letzte Stufe und nicht fällig: nichts
  perform set_config('schule.wdh_karte', '', true);      -- der Merker ist nur für Übungs-Versuche (sterne_aus_versuch)
  perform set_config('schule.wdh_ergebnis', '', true);   -- die Antwort des Tests bleibt wie bisher (keine Wiederholungs-Einblendung)
  return new;
end $function$
$wdx$;
    execute $wdx$revoke all on function schule.versuch_test_wdh() from public$wdx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $wdx$revoke all on function schule.versuch_test_wdh() from anon$wdx$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $wdx$revoke all on function schule.versuch_test_wdh() from authenticated$wdx$; end if;
    execute $wdx$comment on function schule.versuch_test_wdh() is 'WD-6: richtige Testaufgabe (1. Versuch, ohne Tipp, Testart in wdh_test_arten) bringt die gelandete Etappe eine Wiederholungsstufe nach vorn (fällig = bestandene Wiederholung mit Sterne/Ablegen; nicht fällig = nur Sprung; letzte Stufe nicht fällig = nichts; je Etappe und Testsitzung einmal)'$wdx$;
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
    execute $wdx$create trigger versuch_test_wdh after insert on schule.versuch for each row when (new.testsitzung_id is not null) execute function schule.versuch_test_wdh()$wdx$;
    execute $wdx$comment on trigger versuch_test_wdh on schule.versuch is 'WD-6: richtige Testaufgabe auf fälliger Etappe = bestandene Wiederholung'$wdx$;
    v_kurz := 'eingespielt;';
  end if;
  v_kurz := v_kurz || format(' Regeln angelegt: %s;', n_regel);
  if (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.mischkarten_waehlen(bigint, bigint, integer)')) is distinct from m_neu_0
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.mischkarten(bigint, bigint, integer)')) is distinct from m_neu_1
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.misch_takt(bigint)')) is distinct from m_fn_0
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.versuch_test_wdh()')) is distinct from m_fn_1
     or (select concat_ws('|', l.lanname, p.provolatile, p.prosecdef, pg_get_function_result(p.oid), pg_get_function_arguments(p.oid), coalesce(p.proconfig::text, ''), coalesce(p.proacl::text, '')) from pg_proc p join pg_language l on l.oid = p.prolang where p.oid = to_regprocedure('schule.mischkarten_waehlen(bigint, bigint, integer)')) is distinct from e_vor->>'schule.mischkarten_waehlen(bigint, bigint, integer)'
     or (select concat_ws('|', l.lanname, p.provolatile, p.prosecdef, pg_get_function_result(p.oid), pg_get_function_arguments(p.oid), coalesce(p.proconfig::text, ''), coalesce(p.proacl::text, '')) from pg_proc p join pg_language l on l.oid = p.prolang where p.oid = to_regprocedure('schule.mischkarten(bigint, bigint, integer)')) is distinct from e_vor->>'schule.mischkarten(bigint, bigint, integer)' then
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
                and a.pool in ('test', 'korrektur', 'sicherung') and schule.aufgabe_zaehlt(a)))), '{}'::jsonb)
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
    v_kurz := v_kurz || format(' Lernender %s: %s Mischkarten, davon fällig %s;', r.id, jsonb_array_length(v_m),
                (select count(*) from jsonb_array_elements(v_m) x where (x->>'faellig')::boolean));
  end loop;
  -- (d) Testaufgabe am Testkind (nur in dieser Transaktion): Etappe gelandet; fällig + Flugtest richtig -> Stufe 0 -> 1 (3 Lerntage) mit Wiederholungs-Sternen;
  --     nicht fällig + Flugtest richtig -> Stufe 0 -> 1 ohne Sterne; Flugtest falsch und Korrektur richtig -> Takt unverändert
  select l.id into v_l from schule.lernender l where l.ist_test order by l.id limit 1;
  select a.id, a.einheit_id, a.variante_gruppe into v_a, v_e, v_lz from schule.aufgabe a join schule.einheit e on e.id = a.einheit_id
   where v_l is not null and a.pool = 'test' and a.freigegeben and schule.aufgabe_zaehlt(a) and e.status in ('geprueft', 'freigegeben')
   order by a.einheit_id, a.variante_gruppe, a.id limit 1;
  if v_a is null then
    v_kurz := v_kurz || ' Testaufgabe am Testkind nicht geprüft (kein Testkind oder keine Test-Aufgabe);';
  else
    foreach v_fall in array array['korrektur_richtig', 'blocktest_falsch', 'blocktest_richtig', 'blocktest_nichtfaellig'] loop
      insert into schule.karte_stand (lernender_id, einheit_id, lernziel) values (v_l, v_e, v_lz) on conflict do nothing;
      update schule.karte_stand set sitzt = true, sitzt_am = now() - interval '3 days', wdh_stufe = 0, wdh_fehler = 0, wdh_ab = now() - interval '3 days',
             wdh_lerntage = null, faellig_am = now() + case when v_fall = 'blocktest_nichtfaellig' then interval '5 days' else interval '-1 day' end, geoeffnet_am = null
       where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
      select count(*) into n_st from schule.sterne s where s.lernender_id = v_l and s.grund = 'wdh';
      begin   -- nur die Anlage von Testsitzung und Versuch ist abgesichert (Spalten des Live-Stands); Fehler aus WD-6 brechen ab (siehe unten)
        insert into schule.testsitzung (lernender_id, einheit_id, art, status) values (v_l, v_e, split_part(v_fall, '_', 1), 'laufend') returning id into v_ts;
        insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, testsitzung_id)
        values (v_l, v_a, v_fall <> 'blocktest_falsch', 0, 1, v_ts);
      exception when others then
        get stacked diagnostics v_ctx = pg_exception_context;
        if v_ctx like '%versuch_test_wdh%' or v_ctx like '%karte_wdh_ereignis%' then
          raise exception 'WD-6 PROBELAUF ABBRUCH: Testaufgabe (%): % / %', v_fall, sqlerrm, v_ctx; end if;
        v_kurz := v_kurz || format(' Testaufgabe am Testkind nicht geprüft (Anlage %s: %s);', v_fall, sqlerrm);
        exit;
      end;
      select * into v_k from schule.karte_stand where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
      if (v_fall in ('blocktest_richtig', 'blocktest_nichtfaellig') and ((v_k.wdh_stufe, v_k.wdh_lerntage) is distinct from (1, 3::smallint) or schule.karte_faellig(v_k)
            or (select count(*) from schule.sterne s where s.lernender_id = v_l and s.grund = 'wdh') <> n_st + case when v_fall = 'blocktest_richtig' then 1 else 0 end))
         or (v_fall in ('korrektur_richtig', 'blocktest_falsch') and ((v_k.wdh_stufe, v_k.wdh_lerntage) is distinct from (0, null::smallint) or not schule.karte_faellig(v_k))) then
        raise exception 'WD-6 PROBELAUF ABBRUCH: Testaufgabe % ergibt Stufe %, Lerntage %, fällig %', v_fall, v_k.wdh_stufe, v_k.wdh_lerntage, schule.karte_faellig(v_k); end if;
      if v_fall = 'blocktest_nichtfaellig' then v_kurz := v_kurz || ' Testaufgabe am Testkind: Korrektur/falsch ohne Wirkung, Flugtest richtig: fällig = Wiederholung bestanden, nicht fällig = Sprung ohne Sterne;'; end if;
    end loop;
  end if;
  raise exception 'WD-6 PROBELAUF bestanden – {Änderung: %, Lernende geprüft: %, vorher: %, nachher: %}%  ALLES zurückgerollt (nichts eingespielt)', case when n_alt = 0 then 'war schon eingespielt' else 'angewandt' end, n_l, v_vorher, v_nachher, v_kurz;
end $wd6$;
