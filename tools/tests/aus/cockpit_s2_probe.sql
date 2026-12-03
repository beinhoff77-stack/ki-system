-- COCKPIT-S2 – Lehrer-Cockpit „Was wackelt“, Schritt 2: Besprechung, Besprochen, Nachprüfung (Probelauf – rollt am Ende ALLES zurück).
-- Erzeugt von tools/tests/cockpit_s2_einspielen.py – nicht von Hand ändern. Test: tools/tests/cockpit_s2_test.py. Schnittstelle: inhalte/plan/cockpit-schnittstelle.md.
-- Voraussetzung: COCKPIT-S1 (live), WD-6 (live; schule.mischkarten_waehlen md5 1691aea3d4286dd6391d048e03249777 bleibt UNVERÄNDERT).
-- Neu: Tabellen schule.cockpit_besprechung, schule.cockpit_besprechung_etappe, schule.cockpit_np_ausgabe, schule.cockpit_np_erstwert, schule.cockpit_anfrage; Funktionen (md5 prosrc):
--   schule.cockpit_np_aufgabe(schule.aufgabe, bigint[])  963136c77e03406632b7fe98776ccda0
--   schule.cockpit_versuch_erstwert()  90c0a900fa7fce102f24ec7b736c3280
--   schule.cockpit_np_seither(bigint, bigint, text, timestamp with time zone)  9d5aa9ce948392b89e8ee1ca4b7448aa
--   schule.cockpit_nachpruefung(bigint, bigint, text, timestamp with time zone, smallint, bigint[])  9bc59733d448a4bb0cc3428e1b1d7e43
--   schule.cockpit_besprochen_stand(bigint)  0f71a11c532d715db3cc90cf53569150
--   schule.cockpit_np_karten(bigint, bigint)  e8a21e173f87fe237e8e59d78d64bfbc
--   schule.cockpit_neue_aufgabe(bigint, bigint, text, smallint, bigint[])  dd514b45626339d3216b6fa54c270904
--   schule.cockpit_fehler_aufgaben(bigint, bigint, text, timestamp with time zone, timestamp with time zone)  e0c1e14a2d6e557dfd7db8d28cb71230
--   schule.cockpit_besprechung_ablegen(bigint)  c00e996aff65349f68bc1e4549ac4a6d
--   schule.cockpit_besprechung_etappe_setzen(bigint, bigint, text, boolean, text)  de68c83a9c09e423f66072b4e0ec16b5
--   schule.cockpit_besprochen_setzen(bigint, bigint, bigint, text, boolean, text)  9ce6a0fb61968dbf4f2a935ac6d9f98f
--   schule.cockpit_besprechung_lesen(bigint, bigint)  22ad96ae26222728547c8bac835abd00
--   api.schule_cockpit_besprechung_lesen(text, jsonb)  f6b95cfe9e90ca4fddf6fd766c7af4b3
--   api.schule_cockpit_besprechung_etappe(text, jsonb)  c9de98bea32c5ef36de6819a342b6663
--   api.schule_cockpit_besprochen(text, jsonb)  9e596fdd18ad0774b63efd98d989e240
-- Geändert (prosrc-md5 alt -> neu; neu -> nichts; sonst Abbruch):
--   schule.cockpit_lesen(bigint)  511cbac0b61350129d4e5e9459ea1972 -> 12ab7e2d22446b70baba35b1265f46bd
--   schule.mischkarten(bigint, bigint, integer)  15854001fb57605fa0355f3cc7df1283 -> 80b789692ad6c1dc2ae53adab1280cb9
-- Regeln (schule.regel, nur angelegt, wenn sie fehlen): cockpit_nachpruefung_anzahl = 3, cockpit_nachpruefung_richtig = 2, cockpit_nachpruefung_lerntage = 10, cockpit_nachpruefung_je_lerntag = 3
-- schule.mischkarten: Nachprüfungskarten werden nur dann vorangestellt (Vorrang vor fällig), wenn es besprochene Etappen gibt; sonst läuft jeder
-- Schritt wie bisher. Selbstprüfung: je aktivem Kind Ausgabe von mischkarten vorher = nachher (gleicher Zufallsstart, Untertransaktionen).
-- Kein DROP, kein DELETE. Genau ein neuer Trigger: cockpit_versuch_erstwert (AFTER INSERT auf schule.versuch, nimmt keine Sperre).
-- Eine do-Anweisung = eine Transaktion; lock_timeout 3 s, statement_timeout 120 s.
do $ck2$
declare
  n_0 constant text := '963136c77e03406632b7fe98776ccda0';
  n_1 constant text := '90c0a900fa7fce102f24ec7b736c3280';
  n_2 constant text := '9d5aa9ce948392b89e8ee1ca4b7448aa';
  n_3 constant text := '9bc59733d448a4bb0cc3428e1b1d7e43';
  n_4 constant text := '0f71a11c532d715db3cc90cf53569150';
  n_5 constant text := 'e8a21e173f87fe237e8e59d78d64bfbc';
  n_6 constant text := 'dd514b45626339d3216b6fa54c270904';
  n_7 constant text := 'e0c1e14a2d6e557dfd7db8d28cb71230';
  n_8 constant text := 'c00e996aff65349f68bc1e4549ac4a6d';
  n_9 constant text := 'de68c83a9c09e423f66072b4e0ec16b5';
  n_10 constant text := '9ce6a0fb61968dbf4f2a935ac6d9f98f';
  n_11 constant text := '22ad96ae26222728547c8bac835abd00';
  n_12 constant text := 'f6b95cfe9e90ca4fddf6fd766c7af4b3';
  n_13 constant text := 'c9de98bea32c5ef36de6819a342b6663';
  n_14 constant text := '9e596fdd18ad0774b63efd98d989e240';
  g_alt_0 constant text := '511cbac0b61350129d4e5e9459ea1972'; g_neu_0 constant text := '12ab7e2d22446b70baba35b1265f46bd';
  g_alt_1 constant text := '15854001fb57605fa0355f3cc7df1283'; g_neu_1 constant text := '80b789692ad6c1dc2ae53adab1280cb9';
  m_mw constant text := '1691aea3d4286dd6391d048e03249777';
  fehler text[] := '{}'; z text[] := '{}'; d text; r record; n_alt int; n_neu int; v_kurz text := ''; v_c jsonb; n_k int := 0; v_zahlen text := '';
  v_fp text; v_ma text; n_ma int := 0; v_t0 timestamptz; v_ms text := ''; v_x jsonb; v_l bigint; v_e bigint; v_lz text; v_b bigint; v_ok int := 0; v_nicht text[] := '{}'; n_regel int := 0; n_mk int := 0; n_mk_gleich int := 0;
  v_mk_vorher jsonb := '{}'::jsonb; v_mk_nachher jsonb := '{}'::jsonb;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  foreach d in array array['schule.cockpit_bearbeitungen(bigint, date)', 'schule.cockpit_fenster(bigint)', 'schule.wd_regel(text, integer)', 'schule.lern_datum(bigint, timestamp with time zone)', 'schule.heute_tag(bigint)', 'schule.loesung_sicht(schule.aufgabe)', 'schule.aufgabe_zaehlt(schule.aufgabe)', 'schule.aufgabe_anzeige(schule.aufgabe, boolean)', 'schule.karte_faellig(schule.karte_stand)', 'schule.etappe_heute_beantwortet(bigint, bigint, text)', 'schule.misch_takt(bigint)', 'schule.wer_tn(text)', 'schule.ist_leiter(text)', 'schule.zugriff(text, bigint)', 'schule.ww_von(text)'] loop
    if to_regprocedure(d) is null then fehler := fehler || format('Voraussetzung fehlt: %s', d); end if;
  end loop;
  if to_regclass('schule.cockpit_beobachten') is null then fehler := fehler || text 'COCKPIT-S1 fehlt'; end if;
  if to_regclass('schule.aufgabe_regel') is null or to_regclass('schule.etappe_text') is null then fehler := fehler || text 'Voraussetzung fehlt: schule.aufgabe_regel (RB-S) / schule.etappe_text'; end if;
  if (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.mischkarten_waehlen(bigint, bigint, integer)')) is distinct from m_mw then
    fehler := fehler || text 'schule.mischkarten_waehlen hat nicht den geprüften Stand (WD-6)'; end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.cockpit_np_aufgabe(schule.aufgabe, bigint[])');
  z := z || case when d is null then 'alt' when d = n_0 then 'neu' else 'sonst' end;
  if d is not null and d <> n_0 then fehler := fehler || format('%s ist vorhanden, aber nicht im neuen Stand (md5 %s)', 'schule.cockpit_np_aufgabe(schule.aufgabe, bigint[])', d); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.cockpit_versuch_erstwert()');
  z := z || case when d is null then 'alt' when d = n_1 then 'neu' else 'sonst' end;
  if d is not null and d <> n_1 then fehler := fehler || format('%s ist vorhanden, aber nicht im neuen Stand (md5 %s)', 'schule.cockpit_versuch_erstwert()', d); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.cockpit_np_seither(bigint, bigint, text, timestamp with time zone)');
  z := z || case when d is null then 'alt' when d = n_2 then 'neu' else 'sonst' end;
  if d is not null and d <> n_2 then fehler := fehler || format('%s ist vorhanden, aber nicht im neuen Stand (md5 %s)', 'schule.cockpit_np_seither(bigint, bigint, text, timestamp with time zone)', d); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.cockpit_nachpruefung(bigint, bigint, text, timestamp with time zone, smallint, bigint[])');
  z := z || case when d is null then 'alt' when d = n_3 then 'neu' else 'sonst' end;
  if d is not null and d <> n_3 then fehler := fehler || format('%s ist vorhanden, aber nicht im neuen Stand (md5 %s)', 'schule.cockpit_nachpruefung(bigint, bigint, text, timestamp with time zone, smallint, bigint[])', d); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.cockpit_besprochen_stand(bigint)');
  z := z || case when d is null then 'alt' when d = n_4 then 'neu' else 'sonst' end;
  if d is not null and d <> n_4 then fehler := fehler || format('%s ist vorhanden, aber nicht im neuen Stand (md5 %s)', 'schule.cockpit_besprochen_stand(bigint)', d); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.cockpit_np_karten(bigint, bigint)');
  z := z || case when d is null then 'alt' when d = n_5 then 'neu' else 'sonst' end;
  if d is not null and d <> n_5 then fehler := fehler || format('%s ist vorhanden, aber nicht im neuen Stand (md5 %s)', 'schule.cockpit_np_karten(bigint, bigint)', d); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.cockpit_neue_aufgabe(bigint, bigint, text, smallint, bigint[])');
  z := z || case when d is null then 'alt' when d = n_6 then 'neu' else 'sonst' end;
  if d is not null and d <> n_6 then fehler := fehler || format('%s ist vorhanden, aber nicht im neuen Stand (md5 %s)', 'schule.cockpit_neue_aufgabe(bigint, bigint, text, smallint, bigint[])', d); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.cockpit_fehler_aufgaben(bigint, bigint, text, timestamp with time zone, timestamp with time zone)');
  z := z || case when d is null then 'alt' when d = n_7 then 'neu' else 'sonst' end;
  if d is not null and d <> n_7 then fehler := fehler || format('%s ist vorhanden, aber nicht im neuen Stand (md5 %s)', 'schule.cockpit_fehler_aufgaben(bigint, bigint, text, timestamp with time zone, timestamp with time zone)', d); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.cockpit_besprechung_ablegen(bigint)');
  z := z || case when d is null then 'alt' when d = n_8 then 'neu' else 'sonst' end;
  if d is not null and d <> n_8 then fehler := fehler || format('%s ist vorhanden, aber nicht im neuen Stand (md5 %s)', 'schule.cockpit_besprechung_ablegen(bigint)', d); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.cockpit_besprechung_etappe_setzen(bigint, bigint, text, boolean, text)');
  z := z || case when d is null then 'alt' when d = n_9 then 'neu' else 'sonst' end;
  if d is not null and d <> n_9 then fehler := fehler || format('%s ist vorhanden, aber nicht im neuen Stand (md5 %s)', 'schule.cockpit_besprechung_etappe_setzen(bigint, bigint, text, boolean, text)', d); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.cockpit_besprochen_setzen(bigint, bigint, bigint, text, boolean, text)');
  z := z || case when d is null then 'alt' when d = n_10 then 'neu' else 'sonst' end;
  if d is not null and d <> n_10 then fehler := fehler || format('%s ist vorhanden, aber nicht im neuen Stand (md5 %s)', 'schule.cockpit_besprochen_setzen(bigint, bigint, bigint, text, boolean, text)', d); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.cockpit_besprechung_lesen(bigint, bigint)');
  z := z || case when d is null then 'alt' when d = n_11 then 'neu' else 'sonst' end;
  if d is not null and d <> n_11 then fehler := fehler || format('%s ist vorhanden, aber nicht im neuen Stand (md5 %s)', 'schule.cockpit_besprechung_lesen(bigint, bigint)', d); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('api.schule_cockpit_besprechung_lesen(text, jsonb)');
  z := z || case when d is null then 'alt' when d = n_12 then 'neu' else 'sonst' end;
  if d is not null and d <> n_12 then fehler := fehler || format('%s ist vorhanden, aber nicht im neuen Stand (md5 %s)', 'api.schule_cockpit_besprechung_lesen(text, jsonb)', d); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('api.schule_cockpit_besprechung_etappe(text, jsonb)');
  z := z || case when d is null then 'alt' when d = n_13 then 'neu' else 'sonst' end;
  if d is not null and d <> n_13 then fehler := fehler || format('%s ist vorhanden, aber nicht im neuen Stand (md5 %s)', 'api.schule_cockpit_besprechung_etappe(text, jsonb)', d); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('api.schule_cockpit_besprochen(text, jsonb)');
  z := z || case when d is null then 'alt' when d = n_14 then 'neu' else 'sonst' end;
  if d is not null and d <> n_14 then fehler := fehler || format('%s ist vorhanden, aber nicht im neuen Stand (md5 %s)', 'api.schule_cockpit_besprochen(text, jsonb)', d); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.cockpit_lesen(bigint)');
  z := z || case when d = g_alt_0 then 'alt' when d = g_neu_0 then 'neu' else 'sonst' end;
  if d is null or (d <> g_alt_0 and d <> g_neu_0) then fehler := fehler || format('%s hat nicht den geprüften Stand (md5 %s, erwartet %s oder %s)', 'schule.cockpit_lesen(bigint)', d, g_alt_0, g_neu_0); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.mischkarten(bigint, bigint, integer)');
  z := z || case when d = g_alt_1 then 'alt' when d = g_neu_1 then 'neu' else 'sonst' end;
  if d is null or (d <> g_alt_1 and d <> g_neu_1) then fehler := fehler || format('%s hat nicht den geprüften Stand (md5 %s, erwartet %s oder %s)', 'schule.mischkarten(bigint, bigint, integer)', d, g_alt_1, g_neu_1); end if;
  z := z || case when to_regclass('schule.cockpit_besprechung') is null then 'alt'
                 when (select string_agg(c.column_name || ':' || c.data_type || ':' || c.is_nullable, ',' order by c.ordinal_position) from information_schema.columns c
                        where c.table_schema = 'schule' and c.table_name = 'cockpit_besprechung') = 'id:bigint:NO,lernender_id:bigint:NO,angelegt_am:timestamp with time zone:NO,von:text:NO,abgelegt_am:timestamp with time zone:YES' then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text 'schule.cockpit_besprechung vorhanden, aber anders gebaut'; end if;
  z := z || case when to_regclass('schule.cockpit_besprechung_etappe') is null then 'alt'
                 when (select string_agg(c.column_name || ':' || c.data_type || ':' || c.is_nullable, ',' order by c.ordinal_position) from information_schema.columns c
                        where c.table_schema = 'schule' and c.table_name = 'cockpit_besprechung_etappe') = 'id:bigint:NO,besprechung_id:bigint:NO,lernender_id:bigint:NO,einheit_id:bigint:NO,lernziel:text:NO,hinzugefuegt_am:timestamp with time zone:NO,hinzugefuegt_von:text:NO,entfernt_am:timestamp with time zone:YES,stufe:smallint:NO,neue_aufgabe_id:bigint:YES,neue_gesehen_am:timestamp with time zone:YES,fehler_aufgaben:ARRAY:NO,besprochen_am:timestamp with time zone:YES,besprochen_von:text:YES,zurueck_am:timestamp with time zone:YES' then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text 'schule.cockpit_besprechung_etappe vorhanden, aber anders gebaut'; end if;
  z := z || case when to_regclass('schule.cockpit_np_ausgabe') is null then 'alt'
                 when (select string_agg(c.column_name || ':' || c.data_type || ':' || c.is_nullable, ',' order by c.ordinal_position) from information_schema.columns c
                        where c.table_schema = 'schule' and c.table_name = 'cockpit_np_ausgabe') = 'id:bigint:NO,lernender_id:bigint:NO,einheit_id:bigint:NO,lernziel:text:NO,aufgabe_id:bigint:NO,misch_ausgabe_id:bigint:YES,tag:date:NO,am:timestamp with time zone:NO' then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text 'schule.cockpit_np_ausgabe vorhanden, aber anders gebaut'; end if;
  z := z || case when to_regclass('schule.cockpit_np_erstwert') is null then 'alt'
                 when (select string_agg(c.column_name || ':' || c.data_type || ':' || c.is_nullable, ',' order by c.ordinal_position) from information_schema.columns c
                        where c.table_schema = 'schule' and c.table_name = 'cockpit_np_erstwert') = 'versuch_id:bigint:NO,lernender_id:bigint:NO,aufgabe_id:bigint:NO,richtig:boolean:NO,hilfe:smallint:YES,anlauf:smallint:YES,am:timestamp with time zone:NO,zeile_am:timestamp with time zone:YES,testsitzung_id:bigint:YES,leer:boolean:NO' then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text 'schule.cockpit_np_erstwert vorhanden, aber anders gebaut'; end if;
  z := z || case when to_regclass('schule.cockpit_anfrage') is null then 'alt'
                 when (select string_agg(c.column_name || ':' || c.data_type || ':' || c.is_nullable, ',' order by c.ordinal_position) from information_schema.columns c
                        where c.table_schema = 'schule' and c.table_name = 'cockpit_anfrage') = 'lernender_id:bigint:NO,anfrage_id:text:NO,aktion:text:NO,daten_md5:text:NO,antwort:jsonb:NO,am:timestamp with time zone:NO' then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text 'schule.cockpit_anfrage vorhanden, aber anders gebaut'; end if;
  -- Trigger nach dem Eintragen einer Antwort (Gegenprüfung 1374): fehlt -> alt; vorhanden mit genau dieser Funktion (AFTER INSERT, je Zeile) -> neu;
  -- sonst Abbruch. Der Vorgänger aus 1372 (cockpit_versuch_vorher) darf nicht vorhanden sein.
  z := z || case when not exists (select 1 from pg_trigger g where g.tgname = 'cockpit_versuch_erstwert' and g.tgrelid = 'schule.versuch'::regclass) then 'alt'
                 when exists (select 1 from pg_trigger g where g.tgname = 'cockpit_versuch_erstwert' and g.tgrelid = 'schule.versuch'::regclass and not g.tgisinternal
                                and g.tgfoid = to_regprocedure('schule.cockpit_versuch_erstwert()') and g.tgenabled = 'O' and g.tgtype = 5) then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text 'Trigger cockpit_versuch_erstwert vorhanden, aber anders gebaut'; end if;
  if exists (select 1 from pg_trigger g where g.tgname = 'cockpit_versuch_vorher' and g.tgrelid = 'schule.versuch'::regclass) then
    fehler := fehler || text 'Trigger cockpit_versuch_vorher (Stand vor Gegenprüfung 1374) ist vorhanden'; end if;
  for r in select g.k, g.lo, g.hi, x.wert from (values
    ('cockpit_nachpruefung_anzahl', '3'::jsonb, 1, 10, 'COCKPIT-S2: höchstens so viele Nachprüfungs-Antworten (je Lerntag eine, je Aufgabe einmal) nach „Besprochen“'),
    ('cockpit_nachpruefung_richtig', '2'::jsonb, 1, 10, 'COCKPIT-S2: so viele richtige Nachprüfungs-Antworten = bestanden (höchstens cockpit_nachpruefung_anzahl); ist das nicht mehr erreichbar = nicht bestanden (wieder da)'),
    ('cockpit_nachpruefung_lerntage', '10'::jsonb, 3, 60, 'COCKPIT-S2: Frist der Nachprüfung in Lerntagen ab dem Besprechungstag; danach „überfällig“ (bleibt offen)'),
    ('cockpit_nachpruefung_je_lerntag', '3'::jsonb, 1, 10, 'COCKPIT-S2: höchstens so viele Nachprüfungskarten je Lerntag (je Etappe und Lerntag höchstens eine)')) g(k, w, lo, hi, h) join schule.regel x on x.schluessel = g.k loop
    if jsonb_typeof(r.wert) is distinct from 'number' or (r.wert #>> '{}')::numeric not between r.lo and r.hi or (r.wert #>> '{}')::numeric <> trunc((r.wert #>> '{}')::numeric) then
      fehler := fehler || format('Regel %s hat einen ungültigen Wert %s (erlaubt ganze Zahl %s–%s)', r.k, r.wert, r.lo, r.hi); end if;
  end loop;
  if cardinality(fehler) = 0 then
    n_neu := (select count(*) from unnest(z) x where x = 'neu'); n_alt := (select count(*) from unnest(z) x where x = 'alt');
    if n_neu > 0 and n_alt > 0 then fehler := fehler || format('Zwischenzustand: %s', array_to_string(z, ',')); end if;
  end if;
  if cardinality(fehler) > 0 then raise exception 'COCKPIT-S2 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  insert into schule.regel (schluessel, wert, hinweis) select g.k, g.w, g.h from (values
    ('cockpit_nachpruefung_anzahl', '3'::jsonb, 1, 10, 'COCKPIT-S2: höchstens so viele Nachprüfungs-Antworten (je Lerntag eine, je Aufgabe einmal) nach „Besprochen“'),
    ('cockpit_nachpruefung_richtig', '2'::jsonb, 1, 10, 'COCKPIT-S2: so viele richtige Nachprüfungs-Antworten = bestanden (höchstens cockpit_nachpruefung_anzahl); ist das nicht mehr erreichbar = nicht bestanden (wieder da)'),
    ('cockpit_nachpruefung_lerntage', '10'::jsonb, 3, 60, 'COCKPIT-S2: Frist der Nachprüfung in Lerntagen ab dem Besprechungstag; danach „überfällig“ (bleibt offen)'),
    ('cockpit_nachpruefung_je_lerntag', '3'::jsonb, 1, 10, 'COCKPIT-S2: höchstens so viele Nachprüfungskarten je Lerntag (je Etappe und Lerntag höchstens eine)')) g(k, w, lo, hi, h) order by g.k on conflict (schluessel) do nothing;
  get diagnostics n_regel = row_count;

  for r in select l.id, (select a.einheit_id from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id where v.lernender_id = l.id and v.testsitzung_id is null
                          order by v.am desc, v.id desc limit 1) e
             from schule.lernender l where l.aktiv order by l.id loop
    continue when r.e is null;
    begin
      perform setseed(0.4242);
      v_x := schule.mischkarten(r.id, r.e, 8);
      raise exception 'CK2_MK';
    exception when others then
      if sqlerrm <> 'CK2_MK' then v_x := to_jsonb('Fehler: ' || left(sqlerrm, 80)); end if;
    end;
    v_mk_vorher := v_mk_vorher || jsonb_build_object(r.id::text, v_x);
  end loop;
  if n_alt = 0 then
    v_kurz := 'schon eingespielt, nichts geändert';
  else
    execute $ckx$create table schule.cockpit_besprechung (
  id bigint generated always as identity primary key,
  lernender_id bigint not null,   -- ohne Fremdschlüssel (wie S1): keine internen Trigger an bestehenden Tabellen
  angelegt_am timestamptz not null default now(),
  von text not null,
  abgelegt_am timestamptz)$ckx$;
    execute $ckx$create unique index cockpit_besprechung_offen on schule.cockpit_besprechung (lernender_id) where abgelegt_am is null$ckx$;
    execute 'alter table schule.cockpit_besprechung enable row level security';
    execute 'revoke all on table schule.cockpit_besprechung from public';
    if exists (select 1 from pg_roles where rolname = 'anon') then execute 'revoke all on table schule.cockpit_besprechung from anon'; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute 'revoke all on table schule.cockpit_besprechung from authenticated'; end if;
    execute $ckx$comment on table schule.cockpit_besprechung is 'COCKPIT-S2: Besprechung im Lehrer-Cockpit (höchstens eine offene je Kind; abgelegt, wenn alle Etappen besprochen sind); nichts wird gelöscht'$ckx$;
    execute $ckx$create table schule.cockpit_besprechung_etappe (
  id bigint generated always as identity primary key,
  besprechung_id bigint not null references schule.cockpit_besprechung(id),
  lernender_id bigint not null,
  einheit_id bigint not null,
  lernziel text not null,
  hinzugefuegt_am timestamptz not null default now(),
  hinzugefuegt_von text not null,
  entfernt_am timestamptz,
  stufe smallint not null,          -- Fehlerstufe (höchste Stufe der Fehler); Nachprüfung auf dieser Stufe oder höher
  neue_aufgabe_id bigint,           -- „Neue Aufgabe“ (nur gezeigt; gespeichert wird welche); von der Nachprüfung ausgeschlossen
  neue_gesehen_am timestamptz,      -- nur, wenn es keine ungesehene gab: wann das Kind sie zuletzt sah
  fehler_aufgaben bigint[] not null default '{}',   -- beim „Besprochen“ festgehalten: zählen nicht als Nachprüfung, keine Nachprüfungskarte
  besprochen_am timestamptz,
  besprochen_von text,
  zurueck_am timestamptz)$ckx$;
    execute $ckx$create unique index cockpit_besprechung_etappe_einmal on schule.cockpit_besprechung_etappe (besprechung_id, einheit_id, lernziel) where entfernt_am is null$ckx$;
    execute $ckx$create index cockpit_besprechung_etappe_kind on schule.cockpit_besprechung_etappe (lernender_id, einheit_id, lernziel)$ckx$;
    execute 'alter table schule.cockpit_besprechung_etappe enable row level security';
    execute 'revoke all on table schule.cockpit_besprechung_etappe from public';
    if exists (select 1 from pg_roles where rolname = 'anon') then execute 'revoke all on table schule.cockpit_besprechung_etappe from anon'; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute 'revoke all on table schule.cockpit_besprechung_etappe from authenticated'; end if;
    execute $ckx$comment on table schule.cockpit_besprechung_etappe is 'COCKPIT-S2: Etappen einer Besprechung; besprochen_am = alle Fehler bis hierher erledigt, Nachprüfung läuft; entfernt/zurück setzen nur Zeitpunkte'$ckx$;
    execute $ckx$create table schule.cockpit_np_ausgabe (
  id bigint generated always as identity primary key,
  lernender_id bigint not null,
  einheit_id bigint not null,
  lernziel text not null,
  aufgabe_id bigint not null,
  misch_ausgabe_id bigint,
  tag date not null,                -- Lerntag des Kindes bei der Ausgabe (Tagesbudget)
  am timestamptz not null default now())$ckx$;
    execute $ckx$create index cockpit_np_ausgabe_tag on schule.cockpit_np_ausgabe (lernender_id, tag)$ckx$;
    execute $ckx$create index cockpit_np_ausgabe_aufgabe on schule.cockpit_np_ausgabe (lernender_id, aufgabe_id)$ckx$;
    execute 'alter table schule.cockpit_np_ausgabe enable row level security';
    execute 'revoke all on table schule.cockpit_np_ausgabe from public';
    if exists (select 1 from pg_roles where rolname = 'anon') then execute 'revoke all on table schule.cockpit_np_ausgabe from anon'; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute 'revoke all on table schule.cockpit_np_ausgabe from authenticated'; end if;
    execute $ckx$comment on table schule.cockpit_np_ausgabe is 'COCKPIT-S2: ausgegebene Nachprüfungskarten (Kennzeichnung der Karte, Tagesbudget je Kind und Etappe über Flugwechsel und Abschluss hinweg); nichts wird gelöscht'$ckx$;
    execute $ckx$create table schule.cockpit_np_erstwert (
  versuch_id bigint primary key,
  lernender_id bigint not null,
  aufgabe_id bigint not null,
  richtig boolean not null,
  hilfe smallint,
  anlauf smallint,
  am timestamptz not null,          -- Ereigniszeit (clock_timestamp beim Eintragen), nicht versuch.am
  zeile_am timestamptz,             -- versuch.am beim Eintragen (nur zur Kontrolle)
  testsitzung_id bigint,
  leer boolean not null default false)$ckx$;
    execute $ckx$create index cockpit_np_erstwert_kind on schule.cockpit_np_erstwert (lernender_id, am)$ckx$;
    execute 'alter table schule.cockpit_np_erstwert enable row level security';
    execute 'revoke all on table schule.cockpit_np_erstwert from public';
    if exists (select 1 from pg_roles where rolname = 'anon') then execute 'revoke all on table schule.cockpit_np_erstwert from anon'; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute 'revoke all on table schule.cockpit_np_erstwert from authenticated'; end if;
    execute $ckx$comment on table schule.cockpit_np_erstwert is 'COCKPIT-S2: Erstwert jeder Antwort beim Eintragen (ab dem Einspielen) – Wertung der Nachprüfung ändert sich nachträglich nicht'$ckx$;
    execute $ckx$create table schule.cockpit_anfrage (
  lernender_id bigint not null,
  anfrage_id text not null,
  aktion text not null,
  daten_md5 text not null,
  antwort jsonb not null,
  am timestamptz not null default now(),
  primary key (lernender_id, anfrage_id))$ckx$;
    execute 'alter table schule.cockpit_anfrage enable row level security';
    execute 'revoke all on table schule.cockpit_anfrage from public';
    if exists (select 1 from pg_roles where rolname = 'anon') then execute 'revoke all on table schule.cockpit_anfrage from anon'; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute 'revoke all on table schule.cockpit_anfrage from authenticated'; end if;
    execute $ckx$comment on table schule.cockpit_anfrage is 'COCKPIT-S2: beantwortete Anfragen (anfrage_id) der Besprechungs-Aktionen – Wiederholung liefert dieselbe Antwort, ändert nichts'$ckx$;
    execute $ckx$create or replace function schule.cockpit_np_aufgabe(a schule.aufgabe, p_ohne bigint[])
 returns boolean language sql immutable set search_path to ''
as $function$
  -- Gegenprüfung 1372: EINE Aufgabenmenge für Wertung und Auswahl der Nachprüfung: freigegeben, zählend (zaehlt nicht 'nein'), Übung/Test/Korrektur/
  -- Sicherung, keine Knobelaufgabe, nicht in p_ohne (Fehler-Aufgaben der Besprechung und Neue Aufgabe). Die Auswahl verlangt zusätzlich Übung, Stufe 2/3.
  select a.freigegeben and schule.aufgabe_zaehlt(a) and a.pool in ('uebung', 'test', 'korrektur', 'sicherung') and coalesce(a.typ, '') <> 'knobel'
         and not (a.id = any(coalesce(p_ohne, '{}')));
$function$
$ckx$;
    execute $ckx$revoke all on function schule.cockpit_np_aufgabe(schule.aufgabe, bigint[]) from public$ckx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ckx$revoke all on function schule.cockpit_np_aufgabe(schule.aufgabe, bigint[]) from anon$ckx$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ckx$revoke all on function schule.cockpit_np_aufgabe(schule.aufgabe, bigint[]) from authenticated$ckx$; end if;
    execute $ckx$comment on function schule.cockpit_np_aufgabe(schule.aufgabe, bigint[]) is 'COCKPIT-S2: zulässige Aufgabe der Nachprüfung (gleiche Menge für Wertung und Auswahl) – nur lesen'$ckx$;
    execute $ckx$create or replace function schule.cockpit_versuch_erstwert()
 returns trigger language plpgsql security definer set search_path to ''
as $function$
-- COCKPIT-S2 (Gegenprüfungen 1372, 1374, 1378), Trigger AFTER INSERT auf schule.versuch, für JEDE neue Antwort (1378): hält den Erstwert der
-- tatsächlich eingetragenen Antwort fest (richtig, Tipp, Anlauf, leer) mit der EREIGNISZEIT clock_timestamp() – nicht new.am (= Beginn der Transaktion).
-- Feuert nur beim echten INSERT (ein UPSERT, der eine vorhandene Zeile ändert, feuert ihn nicht). Nimmt KEINE Sperre: Antwortwege bekommen durch S2 keine
-- neue Sperrfolge. Die Ereigniszeit entsteht, während die Antwort die Tabellensperre ROW EXCLUSIVE auf schule.versuch hält; „Besprochen“/„Zurücknehmen“
-- nehmen ihre Zeit unter SHARE auf schule.versuch – so sind beide eindeutig geordnet. Leer = Server-Zeile für eine unbeantwortete Testaufgabe
-- (client_id 'srv:leer…' oder Testantwort ohne antwort). Zeilen OHNE Erstwert sind vor dem Einspielen entstanden und zählen nie (1378).
begin
  insert into schule.cockpit_np_erstwert (versuch_id, lernender_id, aufgabe_id, richtig, hilfe, anlauf, am, zeile_am, testsitzung_id, leer)
  values (new.id, new.lernender_id, new.aufgabe_id, new.richtig, new.hilfe, new.anlauf, clock_timestamp(), new.am, new.testsitzung_id,
          coalesce(new.client_id, '') like 'srv:leer%' or (new.testsitzung_id is not null and new.antwort is null))
  on conflict (versuch_id) do nothing;
  return null;
end $function$
$ckx$;
    execute $ckx$revoke all on function schule.cockpit_versuch_erstwert() from public$ckx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ckx$revoke all on function schule.cockpit_versuch_erstwert() from anon$ckx$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ckx$revoke all on function schule.cockpit_versuch_erstwert() from authenticated$ckx$; end if;
    execute $ckx$comment on function schule.cockpit_versuch_erstwert() is 'COCKPIT-S2: Trigger nach dem Eintragen einer Antwort – Erstwert mit Ereigniszeit für die Nachprüfung (keine Sperre)'$ckx$;
    execute $ckx$create or replace function schule.cockpit_np_seither(p_l bigint, p_e bigint, p_lz text, p_seit timestamp with time zone)
 returns boolean language sql stable set search_path to ''
as $function$
  -- Gegenprüfung 1378: hat das Kind in der Etappe nach p_seit geantwortet? Dieselbe Grundlage wie die Nachprüfung: nur Antworten mit Erstwert (beim
  -- Eintragen nach dem Einspielen festgehalten; Zeilen ohne Erstwert stammen von vorher), Ereigniszeit des Erstwerts, leere Server-Testzeilen zählen nicht.
  -- Eine echte Antwort mit Tipp zählt hier (sperrt die Rücknahme), auch wenn sie in der Nachprüfung ausgelassen wird.
  select exists (select 1 from schule.cockpit_np_erstwert ew join schule.aufgabe a on a.id = ew.aufgabe_id
                  where ew.lernender_id = p_l and a.einheit_id = p_e and a.variante_gruppe = p_lz and not ew.leer and ew.am > p_seit);
$function$
$ckx$;
    execute $ckx$revoke all on function schule.cockpit_np_seither(bigint, bigint, text, timestamp with time zone) from public$ckx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ckx$revoke all on function schule.cockpit_np_seither(bigint, bigint, text, timestamp with time zone) from anon$ckx$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ckx$revoke all on function schule.cockpit_np_seither(bigint, bigint, text, timestamp with time zone) from authenticated$ckx$; end if;
    execute $ckx$comment on function schule.cockpit_np_seither(bigint, bigint, text, timestamp with time zone) is 'COCKPIT-S2: Antwort in der Etappe seit einem Zeitpunkt (Erstwert, ohne leere Testzeilen) – für das Zurücknehmen; nur lesen'$ckx$;
    execute $ckx$create or replace function schule.cockpit_nachpruefung(p_l bigint, p_e bigint, p_lz text, p_seit timestamp with time zone, p_stufe smallint, p_ohne bigint[])
 returns jsonb language plpgsql stable set search_path to '' set jit to 'off'
as $function$
-- Nachprüfung einer besprochenen Etappe (rechnet aus den Antworten, schreibt nichts). Gezählt werden nach „Besprochen“, in der Reihenfolge, in der
-- Antworten endgültig werden, Erstantworten (1. Anlauf bzw. Testantwort, nie der 2. Anlauf) auf ANDERE Aufgaben derselben Etappe aus der Menge
-- schule.cockpit_np_aufgabe (p_ohne = Fehler-Aufgaben der Besprechung und Neue Aufgabe) – jede Stufe, gleich über welchen Weg. p_stufe nur mitgegeben.
-- Gegenprüfung 1372:
--   - Wertung = Erstwert beim Eintragen (schule.cockpit_np_erstwert), nicht der heutige Stand der Zeile;
--   - Testantworten erst, wenn die Testsitzung abgeschlossen ist; Zeitpunkt und Lerntag = Abschluss der Sitzung (laufende Tests zählen nicht);
--   - Antwort mit Tipp wird ausgelassen (zählt weder richtig noch falsch);
--   - Gegenprüfung 1374: Zeit = Ereigniszeit des Erstwerts (nach dem Eintragen genommen, nicht Transaktionsbeginn); leere Server-Zeilen unbeantworteter
--     Testaufgaben (srv:leer, ohne antwort) werden ausgelassen – weder gezählt noch falsch noch „heute“.
-- Je Lerntag höchstens eine, jede Aufgabe einmal. Ergebnis, sobald es feststeht: cockpit_nachpruefung_richtig richtige -> bestanden; so viele falsche,
-- dass das nicht mehr erreichbar ist -> nicht_bestanden; sonst offen (überfällig nach cockpit_nachpruefung_lerntage). zu_wenige_aufgaben: „bestanden“ mit
-- den übrigen Aufgaben nicht mehr erreichbar – bleibt offen, nie stillschweigend bestanden.
declare v_soll int := schule.wd_regel('cockpit_nachpruefung_anzahl', 3); v_frist int := schule.wd_regel('cockpit_nachpruefung_lerntage', 10);
  v_noetig int; v_falsch_max int; r record; v_tage date[] := '{}'; v_aufg bigint[] := '{}'; v_ant jsonb := '[]'::jsonb; v_ok int := 0; v_n int := 0;
  v_verf int; v_lt int; v_status text := 'offen'; v_ende timestamptz; v_heute date := schule.heute_tag(p_l); v_heute_n int := 0; v_tipp int := 0;
begin
  v_noetig := least(greatest(schule.wd_regel('cockpit_nachpruefung_richtig', 2), 1), v_soll);
  v_falsch_max := v_soll - v_noetig + 1;   -- so viele falsche: „bestanden“ nicht mehr erreichbar
  select count(*)::int into v_verf from schule.aufgabe x
   where x.einheit_id = p_e and x.variante_gruppe = p_lz and schule.cockpit_np_aufgabe(x, p_ohne);
  for r in select v.id, v.aufgabe_id, w.zeit, schule.lern_datum(p_l, w.zeit) tag, w.richtig, w.hilfe, v.testsitzung_id is not null test
             from schule.versuch v join schule.aufgabe x on x.id = v.aufgabe_id
             join schule.cockpit_np_erstwert ew on ew.versuch_id = v.id      -- 1378: nur Antworten mit Erstwert (Zeilen von vor dem Einspielen zählen nie)
             left join schule.testsitzung t on t.id = v.testsitzung_id
             cross join lateral (select case when v.testsitzung_id is null then ew.am else t.abgeschlossen_am end zeit,
                                        ew.richtig, coalesce(ew.hilfe, 0) hilfe, coalesce(ew.anlauf, 1) anlauf, ew.am, ew.leer) w
            where v.lernender_id = p_l and x.einheit_id = p_e and x.variante_gruppe = p_lz and w.am > p_seit and w.anlauf <> 2 and not w.leer
              and schule.cockpit_np_aufgabe(x, p_ohne)
              and (v.testsitzung_id is null or (t.status = 'abgeschlossen' and t.abgeschlossen_am is not null))
            order by w.zeit, v.id loop
    exit when v_status <> 'offen';
    if r.hilfe > 0 then v_tipp := v_tipp + 1; continue; end if;   -- mit Tipp: ausgelassen
    continue when r.tag = any(v_tage) or r.aufgabe_id = any(v_aufg);
    v_tage := v_tage || r.tag; v_aufg := v_aufg || r.aufgabe_id; v_n := v_n + 1;
    if r.richtig then v_ok := v_ok + 1; end if;
    if r.tag = v_heute then v_heute_n := v_heute_n + 1; end if;
    v_ant := v_ant || jsonb_build_object('versuch_id', r.id, 'aufgabe_id', r.aufgabe_id, 'tag', r.tag, 'richtig', r.richtig, 'test', r.test);
    if v_ok >= v_noetig then v_status := 'bestanden'; v_ende := r.zeit;
    elsif v_n - v_ok >= v_falsch_max then v_status := 'nicht_bestanden'; v_ende := r.zeit; end if;
  end loop;
  select count(*)::int into v_lt from schule.lerntag d where d.lernender_id = p_l and d.fach = 'Mathematik'
     and d.datum >= schule.lern_datum(p_l, p_seit) and d.datum <= v_heute;
  return jsonb_build_object('soll', v_soll, 'richtig_noetig', v_noetig, 'falsch_grenze', v_falsch_max, 'gezaehlt', v_n, 'richtig', v_ok, 'falsch', v_n - v_ok,
           'status', v_status, 'entschieden_am', v_ende, 'fehlerstufe', p_stufe, 'frist_lerntage', v_frist, 'lerntage_seit', v_lt,
           'ueberfaellig', v_status = 'offen' and v_lt > v_frist, 'heute', v_heute_n, 'antworten', v_ant, 'mit_tipp_ausgelassen', v_tipp,
           'aufgaben_verfuegbar', v_verf, 'zu_wenige_aufgaben', v_status = 'offen' and greatest(v_verf - v_n, 0) < v_noetig - v_ok);
end $function$
$ckx$;
    execute $ckx$revoke all on function schule.cockpit_nachpruefung(bigint, bigint, text, timestamp with time zone, smallint, bigint[]) from public$ckx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ckx$revoke all on function schule.cockpit_nachpruefung(bigint, bigint, text, timestamp with time zone, smallint, bigint[]) from anon$ckx$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ckx$revoke all on function schule.cockpit_nachpruefung(bigint, bigint, text, timestamp with time zone, smallint, bigint[]) from authenticated$ckx$; end if;
    execute $ckx$comment on function schule.cockpit_nachpruefung(bigint, bigint, text, timestamp with time zone, smallint, bigint[]) is 'COCKPIT-S2: Stand der Nachprüfung einer besprochenen Etappe (andere Aufgaben als Fehler-Aufgaben und Neue Aufgabe, jede Stufe, je Lerntag eine, je Aufgabe einmal; 2 von 3 richtig = bestanden) – nur lesen'$ckx$;
    execute $ckx$create or replace function schule.cockpit_besprochen_stand(p_l bigint)
 returns table (einheit_id bigint, lernziel text, besprechung_id bigint, besprochen_am timestamp with time zone, stufe smallint, neue_aufgabe_id bigint,
                anzahl integer, np jsonb, neuer_fehler boolean, fehler_aufgaben bigint[])
 language sql stable set search_path to '' set jit to 'off'
as $function$
  -- je Etappe der LETZTE Vermerk „Besprochen“ (nicht entfernt) mit Nachprüfung und ob seither ein neuer endgültiger Fehler kam
  with x as (select distinct on (e.einheit_id, e.lernziel) e.einheit_id, e.lernziel, e.besprechung_id, e.besprochen_am, e.stufe, e.neue_aufgabe_id, e.fehler_aufgaben,
                    (select count(*)::int from schule.cockpit_besprechung_etappe y where y.lernender_id = p_l and y.einheit_id = e.einheit_id
                        and y.lernziel = e.lernziel and y.besprochen_am is not null and y.entfernt_am is null) anzahl
               from schule.cockpit_besprechung_etappe e
              where e.lernender_id = p_l and e.besprochen_am is not null and e.entfernt_am is null
              order by e.einheit_id, e.lernziel, e.besprochen_am desc, e.id desc)
  select x.einheit_id, x.lernziel, x.besprechung_id, x.besprochen_am, x.stufe, x.neue_aufgabe_id, x.anzahl,
         schule.cockpit_nachpruefung(p_l, x.einheit_id, x.lernziel, x.besprochen_am, x.stufe, array_remove(x.fehler_aufgaben || x.neue_aufgabe_id, null)),
         exists (select 1 from schule.cockpit_bearbeitungen(p_l, schule.lern_datum(p_l, x.besprochen_am)) b
                  where b.einheit_id = x.einheit_id and b.lernziel = x.lernziel and b.falsch and b.am > x.besprochen_am),
         x.fehler_aufgaben
    from x;
$function$
$ckx$;
    execute $ckx$revoke all on function schule.cockpit_besprochen_stand(bigint) from public$ckx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ckx$revoke all on function schule.cockpit_besprochen_stand(bigint) from anon$ckx$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ckx$revoke all on function schule.cockpit_besprochen_stand(bigint) from authenticated$ckx$; end if;
    execute $ckx$comment on function schule.cockpit_besprochen_stand(bigint) is 'COCKPIT-S2: je Etappe der letzte Vermerk „Besprochen“ mit Nachprüfung und neuem Fehler – nur lesen'$ckx$;
    execute $ckx$create or replace function schule.cockpit_np_karten(p_l bigint, p_einheit bigint)
 returns jsonb language sql stable set search_path to '' set jit to 'off'
as $function$
  -- Nachprüfungskarten für mischkarten (Vorrang vor allen übrigen Mischkarten): je offener Nachprüfung höchstens EINE Karte, nur gelandete Etappen.
  -- Tagesbudget (Gegenprüfung 1372) je Kind und Lerntag: höchstens cockpit_nachpruefung_je_lerntag Etappen, gezählt aus dem Ausgabe-Log
  -- schule.cockpit_np_ausgabe (jede heute ausgegebene Nachprüfungskarte, auch verfallen, eingelöst oder aus einem anderen Flug) und den heute gezählten
  -- Nachprüfungsantworten aller besprochenen Etappen (auch heute abgeschlossener). Je Etappe und Lerntag höchstens eine: nicht, wenn die Etappe heute im
  -- Budget steht, heute schon dran war oder eine gültige offene Mischkarte hat (dieser Flug, jünger als 24 Stunden – Nachtrag 03.12.).
  -- Aufgabe: Übung, Stufe 2/3 (als Mischkarte zulässig) aus der Menge schule.cockpit_np_aufgabe, nicht schon gezählt; Reihenfolge: Stufe >= Fehlerstufe,
  -- ungesehene, niedrigere Stufe. Format wie mischkarten_waehlen, dazu nachpruefung: true.
  with bs as (select s.* from schule.cockpit_besprochen_stand(p_l) s),
  o as (select bs.* from bs where bs.np->>'status' = 'offen'),
  hd as (select schule.heute_tag(p_l) d),
  heute_et as (select n.einheit_id, n.lernziel from schule.cockpit_np_ausgabe n, hd where n.lernender_id = p_l and n.tag = hd.d
               union
               select bs.einheit_id, bs.lernziel from bs, hd where exists (select 1 from jsonb_array_elements(bs.np->'antworten') g where (g->>'tag')::date = hd.d)),
  k as (
    select o.besprochen_am, o.einheit_id, o.lernziel, a.id aufgabe_id,
           schule.aufgabe_anzeige(a, true) || jsonb_build_object('einheit_id', o.einheit_id,
             'quelle', case when o.einheit_id = p_einheit then 'flug' when b.kontinent_id = (select b2.kontinent_id from schule.einheit e2 join schule.block b2 on b2.id = e2.block_id where e2.id = p_einheit) then 'kontinent' else 'aelter' end,
             'faellig', coalesce(schule.karte_faellig(ks), false), 'stadt', b.stadt,
             'etappe', (select et->>'titel' from jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) et where et->>'lernziel' = o.lernziel limit 1),
             'nachpruefung', true) j
      from o join schule.karte_stand ks on ks.lernender_id = p_l and ks.einheit_id = o.einheit_id and ks.lernziel = o.lernziel and ks.sitzt
      join schule.einheit e on e.id = o.einheit_id join schule.block b on b.id = e.block_id
      cross join lateral (select a.* from schule.aufgabe a
                           where a.einheit_id = o.einheit_id and a.variante_gruppe = o.lernziel and a.pool = 'uebung' and a.stufe in (2, 3)
                             and schule.cockpit_np_aufgabe(a, array_remove(o.fehler_aufgaben || o.neue_aufgabe_id, null))
                             and not exists (select 1 from jsonb_array_elements(o.np->'antworten') g where (g->>'aufgabe_id')::bigint = a.id)   -- schon gezählt
                           order by a.stufe < o.stufe, exists (select 1 from schule.versuch v where v.lernender_id = p_l and v.aufgabe_id = a.id), a.stufe, a.id limit 1) a
     where e.status in ('geprueft', 'freigegeben')
       and not exists (select 1 from heute_et h where h.einheit_id = o.einheit_id and h.lernziel = o.lernziel)
       and not schule.etappe_heute_beantwortet(p_l, o.einheit_id, o.lernziel)
       and not exists (select 1 from schule.misch_ausgabe m join schule.aufgabe a2 on a2.id = m.aufgabe_id
                        where m.lernender_id = p_l and m.eingeloest_am is null and m.verfallen_am is null and a2.einheit_id = o.einheit_id and a2.variante_gruppe = o.lernziel
                          and m.einheit_id is not distinct from p_einheit and m.ausgegeben_am >= now() - interval '24 hours'))
  select coalesce(jsonb_agg(q.j order by q.besprochen_am, q.einheit_id, q.lernziel), '[]'::jsonb)
    from (select k.* from k order by k.besprochen_am, k.einheit_id, k.lernziel
           limit greatest(schule.wd_regel('cockpit_nachpruefung_je_lerntag', 3) - (select count(*) from heute_et), 0)) q;
$function$
$ckx$;
    execute $ckx$revoke all on function schule.cockpit_np_karten(bigint, bigint) from public$ckx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ckx$revoke all on function schule.cockpit_np_karten(bigint, bigint) from anon$ckx$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ckx$revoke all on function schule.cockpit_np_karten(bigint, bigint) from authenticated$ckx$; end if;
    execute $ckx$comment on function schule.cockpit_np_karten(bigint, bigint) is 'COCKPIT-S2: Nachprüfungskarten eines Kindes für mischkarten (Vorrang, je Etappe eine, Tageshöchstzahl) – nur lesen'$ckx$;
    execute $ckx$create or replace function schule.cockpit_neue_aufgabe(p_l bigint, p_e bigint, p_lz text, p_stufe smallint, p_ohne bigint[])
 returns table (aufgabe_id bigint, gesehen_am timestamp with time zone) language sql stable set search_path to '' set jit to 'off'
as $function$
  -- „Neue Aufgabe“ für die Besprechung: gleiche Etappe, Übung, freigegeben, zählend, Stufe >= Fehlerstufe, nicht unter den Fehler-Aufgaben;
  -- vom Kind noch nie beantwortet (niedrigste Stufe, dann id); gibt es keine, die am längsten nicht gesehene (mit Datum)
  select a.id, (select max(v.am) from schule.versuch v where v.lernender_id = p_l and v.aufgabe_id = a.id)
    from schule.aufgabe a
   where a.einheit_id = p_e and a.variante_gruppe = p_lz and a.pool = 'uebung' and a.freigegeben and schule.aufgabe_zaehlt(a)
     and least(greatest(coalesce(a.stufe, 2), 1), 3) >= p_stufe and not (a.id = any(coalesce(p_ohne, '{}')))
   order by (select max(v.am) from schule.versuch v where v.lernender_id = p_l and v.aufgabe_id = a.id) nulls first, a.stufe, a.id
   limit 1;
$function$
$ckx$;
    execute $ckx$revoke all on function schule.cockpit_neue_aufgabe(bigint, bigint, text, smallint, bigint[]) from public$ckx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ckx$revoke all on function schule.cockpit_neue_aufgabe(bigint, bigint, text, smallint, bigint[]) from anon$ckx$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ckx$revoke all on function schule.cockpit_neue_aufgabe(bigint, bigint, text, smallint, bigint[]) from authenticated$ckx$; end if;
    execute $ckx$comment on function schule.cockpit_neue_aufgabe(bigint, bigint, text, smallint, bigint[]) is 'COCKPIT-S2: Neue Aufgabe für die Besprechung (ungesehen, sonst am längsten nicht gesehen) – nur lesen'$ckx$;
    execute $ckx$create or replace function schule.cockpit_fehler_aufgaben(p_l bigint, p_e bigint, p_lz text, p_nach timestamp with time zone, p_bis timestamp with time zone)
 returns table (aufgabe_id bigint, stufe smallint, falsch integer, selbst_berichtigt integer, zuletzt timestamp with time zone)
 language sql stable set search_path to '' set jit to 'off'
as $function$
  -- Fehler-Aufgaben einer Etappe zwischen dem letzten früheren „Besprochen“ (p_nach) und p_bis (null = jetzt): endgültig falsch oder selbst berichtigt
  select b.aufgabe_id, max(b.stufe)::smallint, (count(*) filter (where b.falsch))::int, (count(*) filter (where b.selbst_berichtigt))::int, max(b.am)
    from schule.cockpit_bearbeitungen(p_l, coalesce(schule.lern_datum(p_l, p_nach), date '2000-01-01')) b
   where b.einheit_id = p_e and b.lernziel = p_lz and (b.falsch or b.selbst_berichtigt)
     and (p_nach is null or b.am > p_nach) and (p_bis is null or b.am <= p_bis)
   group by b.aufgabe_id;
$function$
$ckx$;
    execute $ckx$revoke all on function schule.cockpit_fehler_aufgaben(bigint, bigint, text, timestamp with time zone, timestamp with time zone) from public$ckx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ckx$revoke all on function schule.cockpit_fehler_aufgaben(bigint, bigint, text, timestamp with time zone, timestamp with time zone) from anon$ckx$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ckx$revoke all on function schule.cockpit_fehler_aufgaben(bigint, bigint, text, timestamp with time zone, timestamp with time zone) from authenticated$ckx$; end if;
    execute $ckx$comment on function schule.cockpit_fehler_aufgaben(bigint, bigint, text, timestamp with time zone, timestamp with time zone) is 'COCKPIT-S2: Fehler-Aufgaben einer Etappe seit dem letzten früheren „Besprochen“ – nur lesen'$ckx$;
    execute $ckx$create or replace function schule.cockpit_besprechung_ablegen(p_b bigint)
 returns boolean language sql set search_path to ''
as $function$
  -- abgelegt, wenn die Besprechung Etappen hat und alle besprochen sind (kein automatisches Ablegen nach Zeit)
  update schule.cockpit_besprechung b set abgelegt_am = now()
   where b.id = p_b and b.abgelegt_am is null
     and exists (select 1 from schule.cockpit_besprechung_etappe x where x.besprechung_id = p_b and x.entfernt_am is null)
     and not exists (select 1 from schule.cockpit_besprechung_etappe x where x.besprechung_id = p_b and x.entfernt_am is null and x.besprochen_am is null)
  returning b.abgelegt_am is not null;
$function$
$ckx$;
    execute $ckx$revoke all on function schule.cockpit_besprechung_ablegen(bigint) from public$ckx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ckx$revoke all on function schule.cockpit_besprechung_ablegen(bigint) from anon$ckx$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ckx$revoke all on function schule.cockpit_besprechung_ablegen(bigint) from authenticated$ckx$; end if;
    execute $ckx$comment on function schule.cockpit_besprechung_ablegen(bigint) is 'COCKPIT-S2: Besprechung ablegen, wenn alle ihre Etappen besprochen sind'$ckx$;
    execute $ckx$create or replace function schule.cockpit_besprechung_etappe_setzen(p_l bigint, p_e bigint, p_lz text, p_entfernen boolean, p_von text)
 returns jsonb language plpgsql set search_path to '' set jit to 'off'
as $function$
declare v_b schule.cockpit_besprechung; v_x schule.cockpit_besprechung_etappe; v_nach timestamptz; v_stufe smallint; v_fa bigint[]; v_neu record;
begin
  if p_e is null or coalesce(p_lz, '') = '' then raise exception 'einheit_id und lernziel nötig' using errcode = 'P0001'; end if;
  if not exists (select 1 from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) q where e.id = p_e and q->>'lernziel' = p_lz) then
    raise exception 'Etappe nicht gefunden' using errcode = 'P0001'; end if;
  select * into v_b from schule.cockpit_besprechung b where b.lernender_id = p_l and b.abgelegt_am is null;
  if p_entfernen then
    if v_b.id is null then return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'keine offene Besprechung'); end if;
    select * into v_x from schule.cockpit_besprechung_etappe x where x.besprechung_id = v_b.id and x.einheit_id = p_e and x.lernziel = p_lz and x.entfernt_am is null;
    if v_x.id is null then return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'nicht in der Besprechung', 'besprechung_id', v_b.id); end if;
    if v_x.besprochen_am is not null then raise exception 'Etappe ist schon besprochen – erst zurücknehmen' using errcode = 'P0001'; end if;
    update schule.cockpit_besprechung_etappe set entfernt_am = clock_timestamp() where id = v_x.id;
    perform schule.cockpit_besprechung_ablegen(v_b.id);
    return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', true, 'besprechung_id', v_b.id);
  end if;
  if v_b.id is null then
    insert into schule.cockpit_besprechung (lernender_id, von) values (p_l, p_von) returning * into v_b;
  end if;
  if exists (select 1 from schule.cockpit_besprechung_etappe x where x.besprechung_id = v_b.id and x.einheit_id = p_e and x.lernziel = p_lz and x.entfernt_am is null) then
    return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'schon in der Besprechung', 'besprechung_id', v_b.id);
  end if;
  -- Fehlerstufe und Fehler-Aufgaben seit dem letzten früheren „Besprochen“ dieser Etappe; Neue Aufgabe (nur gezeigt, gespeichert wird welche)
  select max(y.besprochen_am) into v_nach from schule.cockpit_besprechung_etappe y
   where y.lernender_id = p_l and y.einheit_id = p_e and y.lernziel = p_lz and y.besprochen_am is not null and y.entfernt_am is null;
  select coalesce(max(f.stufe), 2)::smallint, coalesce(array_agg(f.aufgabe_id), '{}') into v_stufe, v_fa
    from schule.cockpit_fehler_aufgaben(p_l, p_e, p_lz, v_nach, null) f;
  select * into v_neu from schule.cockpit_neue_aufgabe(p_l, p_e, p_lz, v_stufe, v_fa);
  insert into schule.cockpit_besprechung_etappe (besprechung_id, lernender_id, einheit_id, lernziel, hinzugefuegt_von, stufe, neue_aufgabe_id, neue_gesehen_am)
  values (v_b.id, p_l, p_e, p_lz, p_von, v_stufe, v_neu.aufgabe_id, v_neu.gesehen_am) returning * into v_x;
  return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', true, 'besprechung_id', v_b.id, 'etappe_id', v_x.id);
end $function$
$ckx$;
    execute $ckx$revoke all on function schule.cockpit_besprechung_etappe_setzen(bigint, bigint, text, boolean, text) from public$ckx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ckx$revoke all on function schule.cockpit_besprechung_etappe_setzen(bigint, bigint, text, boolean, text) from anon$ckx$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ckx$revoke all on function schule.cockpit_besprechung_etappe_setzen(bigint, bigint, text, boolean, text) from authenticated$ckx$; end if;
    execute $ckx$comment on function schule.cockpit_besprechung_etappe_setzen(bigint, bigint, text, boolean, text) is 'COCKPIT-S2: Etappe in die offene Besprechung aufnehmen bzw. entfernen'$ckx$;
    execute $ckx$create or replace function schule.cockpit_besprochen_setzen(p_l bigint, p_b bigint, p_e bigint, p_lz text, p_zurueck boolean, p_von text)
 returns jsonb language plpgsql set search_path to '' set jit to 'off'
as $function$
declare v_b schule.cockpit_besprechung; v_x schule.cockpit_besprechung_etappe; v_nach timestamptz; v_stufe smallint; v_abgelegt boolean; v_fa bigint[];
  v_zeit timestamptz;
begin
  -- Gegenprüfungen 1372/1374: Tabellensperre SHARE auf schule.versuch (wartet auf alle laufenden Antwort-Transaktionen, hält neue bis zum Ende dieser
  -- Aktion an; höchstens 3 s, sonst Abbruch „bitte erneut versuchen“), danach die Zeit. Jede Antwort hat damit eine Ereigniszeit eindeutig vor oder nach
  -- „Besprochen“/„Zurücknehmen“. Die Antwortwege bekommen keine neue Sperre und keine neue Sperrfolge.
  perform set_config('lock_timeout', '3s', true);
  lock table schule.versuch in share mode;
  v_zeit := clock_timestamp();
  select * into v_b from schule.cockpit_besprechung b where b.id = p_b and b.lernender_id = p_l;
  if v_b.id is null then raise exception 'Besprechung nicht gefunden' using errcode = 'P0001'; end if;
  select * into v_x from schule.cockpit_besprechung_etappe x where x.besprechung_id = p_b and x.einheit_id = p_e and x.lernziel = p_lz and x.entfernt_am is null;
  if v_x.id is null then raise exception 'Etappe ist nicht in dieser Besprechung' using errcode = 'P0001'; end if;
  if p_zurueck then
    -- Zurücknehmen: nur in der zuletzt angelegten Besprechung des Kindes und nur, solange das Kind in der Etappe seither nichts beantwortet hat
    if v_x.besprochen_am is null then return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'nicht besprochen'); end if;
    if v_b.id <> (select max(b.id) from schule.cockpit_besprechung b where b.lernender_id = p_l) then
      raise exception 'Zurücknehmen nur in der zuletzt angelegten Besprechung' using errcode = 'P0001'; end if;
    if schule.cockpit_np_seither(p_l, p_e, p_lz, v_x.besprochen_am) then
      raise exception 'Nachprüfung läuft schon – das Kind hat in der Etappe seither geantwortet' using errcode = 'P0001'; end if;
    update schule.cockpit_besprechung_etappe set besprochen_am = null, besprochen_von = null, zurueck_am = v_zeit, fehler_aufgaben = '{}' where id = v_x.id;
    update schule.cockpit_besprechung set abgelegt_am = null where id = v_b.id and abgelegt_am is not null;
    return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', true, 'besprechung_id', v_b.id, 'offen', true);
  end if;
  if v_x.besprochen_am is not null then
    return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'schon besprochen', 'besprochen_am', v_x.besprochen_am); end if;
  -- Fehlerstufe neu (bis jetzt aufgelaufene Fehler); alle bisherigen Fehler der Etappe gelten ab jetzt als erledigt
  select max(y.besprochen_am) into v_nach from schule.cockpit_besprechung_etappe y
   where y.lernender_id = p_l and y.einheit_id = p_e and y.lernziel = p_lz and y.besprochen_am is not null and y.entfernt_am is null;
  select coalesce(max(f.stufe), v_x.stufe)::smallint, coalesce(array_agg(f.aufgabe_id order by f.aufgabe_id), '{}') into v_stufe, v_fa
    from schule.cockpit_fehler_aufgaben(p_l, p_e, p_lz, v_nach, null) f;
  -- die Fehler-Aufgaben dieser Besprechung werden festgehalten: sie zählen nicht als Nachprüfung und kommen nicht als Nachprüfungskarte
  update schule.cockpit_besprechung_etappe set besprochen_am = v_zeit, besprochen_von = p_von, stufe = greatest(v_stufe, v_x.stufe), fehler_aufgaben = v_fa
   where id = v_x.id;
  v_abgelegt := coalesce(schule.cockpit_besprechung_ablegen(v_b.id), false);
  return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', true, 'besprechung_id', v_b.id, 'besprochen_am', v_zeit, 'abgelegt', v_abgelegt);
end $function$
$ckx$;
    execute $ckx$revoke all on function schule.cockpit_besprochen_setzen(bigint, bigint, bigint, text, boolean, text) from public$ckx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ckx$revoke all on function schule.cockpit_besprochen_setzen(bigint, bigint, bigint, text, boolean, text) from anon$ckx$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ckx$revoke all on function schule.cockpit_besprochen_setzen(bigint, bigint, bigint, text, boolean, text) from authenticated$ckx$; end if;
    execute $ckx$comment on function schule.cockpit_besprochen_setzen(bigint, bigint, bigint, text, boolean, text) is 'COCKPIT-S2: „Besprochen“ vermerken / zurücknehmen (nur letzte Besprechung, nur ohne Antwort seither)'$ckx$;
    execute $ckx$create or replace function schule.cockpit_besprechung_lesen(p_l bigint, p_b bigint)
 returns jsonb language plpgsql stable set search_path to '' set jit to 'off'
as $function$
declare v_b schule.cockpit_besprechung;
begin
  if p_b is null then select * into v_b from schule.cockpit_besprechung b where b.lernender_id = p_l and b.abgelegt_am is null;
  else select * into v_b from schule.cockpit_besprechung b where b.id = p_b and b.lernender_id = p_l;
       if v_b.id is null then raise exception 'Besprechung nicht gefunden' using errcode = 'P0001'; end if; end if;
  return jsonb_build_object('ok', true, 'stand', 2, 'lernender_id', p_l,
    'besprechung', case when v_b.id is not null then jsonb_strip_nulls(jsonb_build_object('id', v_b.id, 'angelegt_am', v_b.angelegt_am, 'von', v_b.von,
      'abgelegt_am', v_b.abgelegt_am, 'offen', v_b.abgelegt_am is null,
      'zuletzt_angelegt', v_b.id = (select max(b.id) from schule.cockpit_besprechung b where b.lernender_id = p_l),
      'etappen', (select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object(
          'einheit_id', x.einheit_id, 'lernziel', x.lernziel, 'hinzugefuegt_am', x.hinzugefuegt_am, 'stufe', x.stufe,
          'flug', (select coalesce(t.unterthema, t.schluessel) from schule.einheit e join schule.thema t on t.id = e.thema_id where e.id = x.einheit_id),
          'titel', (select q->>'titel' from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) q where e.id = x.einheit_id and q->>'lernziel' = x.lernziel limit 1),
          'kann', (select y.kann from schule.einheit e join schule.etappe_text y on y.thema_id = e.thema_id and y.lernziel = x.lernziel where e.id = x.einheit_id),
          'erklaerung', jsonb_build_object('einheit_id', x.einheit_id, 'lernziel', x.lernziel),
          'besprochen_am', x.besprochen_am, 'besprochen_von', x.besprochen_von,
          'zuruecknehmbar', x.besprochen_am is not null and v_b.id = (select max(b.id) from schule.cockpit_besprechung b where b.lernender_id = p_l)
                            and not schule.cockpit_np_seither(p_l, x.einheit_id, x.lernziel, x.besprochen_am),
          'nachpruefung', case when x.besprochen_am is not null then schule.cockpit_nachpruefung(p_l, x.einheit_id, x.lernziel, x.besprochen_am, x.stufe, array_remove(x.fehler_aufgaben || x.neue_aufgabe_id, null)) end,
          -- Fehler-Aufgaben: dieselbe Aufgabe OHNE Antwort des Kindes, mit Lösung und Lösungsweg (zum Aufklappen) und Regel-Kennung
          'fehler_aufgaben', (select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object('id', a.id, 'antworttyp', a.antworttyp, 'frage', a.frage, 'antworten', a.antworten,
                                  'stufe', f.stufe, 'falsch', f.falsch, 'selbst_berichtigt', f.selbst_berichtigt, 'zuletzt', f.zuletzt,
                                  'loesung', schule.loesung_sicht(a), 'loesungsweg', a.loesungsweg,
                                  'regel', (select r.regel from schule.aufgabe_regel r where r.aufgabe_id = a.id)))
                                  order by f.zuletzt desc, a.id), '[]'::jsonb)
                                from schule.cockpit_fehler_aufgaben(p_l, x.einheit_id, x.lernziel,
                                       (select max(y.besprochen_am) from schule.cockpit_besprechung_etappe y where y.lernender_id = p_l and y.einheit_id = x.einheit_id
                                           and y.lernziel = x.lernziel and y.besprochen_am is not null and y.entfernt_am is null and y.id <> x.id
                                           and y.besprochen_am < coalesce(x.besprochen_am, 'infinity')),
                                       x.besprochen_am) f join schule.aufgabe a on a.id = f.aufgabe_id),
          'neue_aufgabe', (select jsonb_strip_nulls(jsonb_build_object('id', a.id, 'antworttyp', a.antworttyp, 'frage', a.frage, 'antworten', a.antworten,
                                  'stufe', a.stufe, 'loesung', schule.loesung_sicht(a), 'loesungsweg', a.loesungsweg, 'schon_gesehen_am', x.neue_gesehen_am))
                             from schule.aufgabe a where a.id = x.neue_aufgabe_id)))
          order by x.hinzugefuegt_am, x.id), '[]'::jsonb)
          from schule.cockpit_besprechung_etappe x where x.besprechung_id = v_b.id and x.entfernt_am is null))) end,
    'fruehere', (select coalesce(jsonb_agg(jsonb_build_object('id', b.id, 'angelegt_am', b.angelegt_am, 'abgelegt_am', b.abgelegt_am,
                   'etappen', (select count(*) from schule.cockpit_besprechung_etappe x where x.besprechung_id = b.id and x.entfernt_am is null),
                   'besprochen', (select count(*) from schule.cockpit_besprechung_etappe x where x.besprechung_id = b.id and x.entfernt_am is null and x.besprochen_am is not null))
                   order by b.id desc), '[]'::jsonb)
                   from schule.cockpit_besprechung b where b.lernender_id = p_l and b.abgelegt_am is not null));
end $function$
$ckx$;
    execute $ckx$revoke all on function schule.cockpit_besprechung_lesen(bigint, bigint) from public$ckx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ckx$revoke all on function schule.cockpit_besprechung_lesen(bigint, bigint) from anon$ckx$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ckx$revoke all on function schule.cockpit_besprechung_lesen(bigint, bigint) from authenticated$ckx$; end if;
    execute $ckx$comment on function schule.cockpit_besprechung_lesen(bigint, bigint) is 'COCKPIT-S2: Besprechung lesen (Fehler-Aufgaben ohne Antwort des Kindes, Neue Aufgabe, Nachprüfung) – nur lesen'$ckx$;
    execute $ckx$create or replace function api.schule_cockpit_besprechung_lesen(p_schluessel text, p_daten jsonb default null)
 returns jsonb language plpgsql security definer set search_path to '' set jit to 'off'
as $function$
declare v_l bigint := case when coalesce(p_daten->>'lernender_id', '') ~ '^[0-9]{1,18}$' then (p_daten->>'lernender_id')::bigint end;
begin
  perform schule.wer_tn(p_schluessel);
  if not schule.ist_leiter(p_schluessel) then raise exception 'Nur Eltern/Lehrer' using errcode = 'P0001'; end if;
  perform schule.zugriff(p_schluessel, v_l);
  if not exists (select 1 from schule.lernender where id = v_l and aktiv) then raise exception 'Kind nicht gefunden' using errcode = 'P0001'; end if;
  if p_daten ? 'besprechung_id' and coalesce(p_daten->>'besprechung_id', '') !~ '^[0-9]{1,18}$' then raise exception 'besprechung_id: Zahl' using errcode = 'P0001'; end if;
  return schule.cockpit_besprechung_lesen(v_l, (p_daten->>'besprechung_id')::bigint);
end $function$
$ckx$;
    execute $ckx$revoke all on function api.schule_cockpit_besprechung_lesen(text, jsonb) from public$ckx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ckx$revoke all on function api.schule_cockpit_besprechung_lesen(text, jsonb) from anon$ckx$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ckx$revoke all on function api.schule_cockpit_besprechung_lesen(text, jsonb) from authenticated$ckx$; end if;
    execute $ckx$comment on function api.schule_cockpit_besprechung_lesen(text, jsonb) is 'COCKPIT-S2: Besprechung lesen – offene (ohne besprechung_id) oder frühere; nur Eltern/Lehrer'$ckx$;
    if exists (select 1 from pg_roles where rolname = 'council_mcp') then execute $ckx$grant execute on function api.schule_cockpit_besprechung_lesen(text, jsonb) to council_mcp$ckx$; end if;
    execute $ckx$create or replace function api.schule_cockpit_besprechung_etappe(p_schluessel text, p_daten jsonb default null)
 returns jsonb language plpgsql security definer set search_path to '' set jit to 'off'
as $function$
declare v_l bigint := case when coalesce(p_daten->>'lernender_id', '') ~ '^[0-9]{1,18}$' then (p_daten->>'lernender_id')::bigint end;
  v_a schule.cockpit_anfrage; v_md5 text; v_ant jsonb;
begin
  perform schule.wer_tn(p_schluessel);
  if not schule.ist_leiter(p_schluessel) then raise exception 'Nur Eltern/Lehrer' using errcode = 'P0001'; end if;
  perform schule.zugriff(p_schluessel, v_l);
  if not exists (select 1 from schule.lernender where id = v_l and aktiv) then raise exception 'Kind nicht gefunden' using errcode = 'P0001'; end if;

  if coalesce(p_daten->>'einheit_id', '') !~ '^[0-9]{1,18}$' then raise exception 'einheit_id: Zahl' using errcode = 'P0001'; end if;
  if p_daten ? 'entfernen' and jsonb_typeof(p_daten->'entfernen') <> 'boolean' then raise exception 'entfernen: true oder false' using errcode = 'P0001'; end if;
  -- Gegenprüfung 1357: dieselbe Anfrage (anfrage_id) noch einmal -> dieselbe Antwort, nichts geändert; andere Anfrage mit gleicher ID -> Fehler
  if coalesce(p_daten->>'anfrage_id', '') !~ '^[A-Za-z0-9_.:-]{8,100}$' then raise exception 'anfrage_id: 8–100 Zeichen (Buchstaben, Ziffern, _ . : -)' using errcode = 'P0001'; end if;
  perform pg_advisory_xact_lock(hashtext('schule.cockpit_besprechung'), v_l::int);
  v_md5 := md5('etappe' || ':' || (p_daten - 'anfrage_id')::text);
  select * into v_a from schule.cockpit_anfrage x where x.lernender_id = v_l and x.anfrage_id = p_daten->>'anfrage_id';
  if v_a.anfrage_id is not null then
    if v_a.daten_md5 <> v_md5 then raise exception 'anfrage_id schon für eine andere Anfrage verwendet' using errcode = 'P0001'; end if;
    return v_a.antwort || jsonb_build_object('geaendert', false, 'wiederholt', true);
  end if;
  v_ant := schule.cockpit_besprechung_etappe_setzen(v_l, (p_daten->>'einheit_id')::bigint, p_daten->>'lernziel', coalesce((p_daten->>'entfernen')::boolean, false), schule.ww_von(p_schluessel));

  insert into schule.cockpit_anfrage (lernender_id, anfrage_id, aktion, daten_md5, antwort) values (v_l, p_daten->>'anfrage_id', 'etappe', v_md5, v_ant);
  return v_ant;
end $function$
$ckx$;
    execute $ckx$revoke all on function api.schule_cockpit_besprechung_etappe(text, jsonb) from public$ckx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ckx$revoke all on function api.schule_cockpit_besprechung_etappe(text, jsonb) from anon$ckx$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ckx$revoke all on function api.schule_cockpit_besprechung_etappe(text, jsonb) from authenticated$ckx$; end if;
    execute $ckx$comment on function api.schule_cockpit_besprechung_etappe(text, jsonb) is 'COCKPIT-S2: Etappe in die offene Besprechung aufnehmen (legt sie an) oder entfernen; anfrage_id; nur Eltern/Lehrer'$ckx$;
    if exists (select 1 from pg_roles where rolname = 'council_mcp') then execute $ckx$grant execute on function api.schule_cockpit_besprechung_etappe(text, jsonb) to council_mcp$ckx$; end if;
    execute $ckx$create or replace function api.schule_cockpit_besprochen(p_schluessel text, p_daten jsonb default null)
 returns jsonb language plpgsql security definer set search_path to '' set jit to 'off'
as $function$
declare v_l bigint := case when coalesce(p_daten->>'lernender_id', '') ~ '^[0-9]{1,18}$' then (p_daten->>'lernender_id')::bigint end;
  v_a schule.cockpit_anfrage; v_md5 text; v_ant jsonb;
begin
  perform schule.wer_tn(p_schluessel);
  if not schule.ist_leiter(p_schluessel) then raise exception 'Nur Eltern/Lehrer' using errcode = 'P0001'; end if;
  perform schule.zugriff(p_schluessel, v_l);
  if not exists (select 1 from schule.lernender where id = v_l and aktiv) then raise exception 'Kind nicht gefunden' using errcode = 'P0001'; end if;

  if coalesce(p_daten->>'einheit_id', '') !~ '^[0-9]{1,18}$' then raise exception 'einheit_id: Zahl' using errcode = 'P0001'; end if;
  if coalesce(p_daten->>'besprechung_id', '') !~ '^[0-9]{1,18}$' then raise exception 'besprechung_id: Zahl' using errcode = 'P0001'; end if;
  if p_daten ? 'zurueck' and jsonb_typeof(p_daten->'zurueck') <> 'boolean' then raise exception 'zurueck: true oder false' using errcode = 'P0001'; end if;
  -- Gegenprüfung 1357: dieselbe Anfrage (anfrage_id) noch einmal -> dieselbe Antwort, nichts geändert; andere Anfrage mit gleicher ID -> Fehler
  if coalesce(p_daten->>'anfrage_id', '') !~ '^[A-Za-z0-9_.:-]{8,100}$' then raise exception 'anfrage_id: 8–100 Zeichen (Buchstaben, Ziffern, _ . : -)' using errcode = 'P0001'; end if;
  perform pg_advisory_xact_lock(hashtext('schule.cockpit_besprechung'), v_l::int);
  v_md5 := md5('besprochen' || ':' || (p_daten - 'anfrage_id')::text);
  select * into v_a from schule.cockpit_anfrage x where x.lernender_id = v_l and x.anfrage_id = p_daten->>'anfrage_id';
  if v_a.anfrage_id is not null then
    if v_a.daten_md5 <> v_md5 then raise exception 'anfrage_id schon für eine andere Anfrage verwendet' using errcode = 'P0001'; end if;
    return v_a.antwort || jsonb_build_object('geaendert', false, 'wiederholt', true);
  end if;
  v_ant := schule.cockpit_besprochen_setzen(v_l, (p_daten->>'besprechung_id')::bigint, (p_daten->>'einheit_id')::bigint, p_daten->>'lernziel', coalesce((p_daten->>'zurueck')::boolean, false), schule.ww_von(p_schluessel));

  insert into schule.cockpit_anfrage (lernender_id, anfrage_id, aktion, daten_md5, antwort) values (v_l, p_daten->>'anfrage_id', 'besprochen', v_md5, v_ant);
  return v_ant;
end $function$
$ckx$;
    execute $ckx$revoke all on function api.schule_cockpit_besprochen(text, jsonb) from public$ckx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ckx$revoke all on function api.schule_cockpit_besprochen(text, jsonb) from anon$ckx$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ckx$revoke all on function api.schule_cockpit_besprochen(text, jsonb) from authenticated$ckx$; end if;
    execute $ckx$comment on function api.schule_cockpit_besprochen(text, jsonb) is 'COCKPIT-S2: Etappe „Besprochen“ vermerken bzw. zurücknehmen; anfrage_id; nur Eltern/Lehrer'$ckx$;
    if exists (select 1 from pg_roles where rolname = 'council_mcp') then execute $ckx$grant execute on function api.schule_cockpit_besprochen(text, jsonb) to council_mcp$ckx$; end if;
    execute $ckx$create or replace function schule.cockpit_lesen(p_l bigint)
 returns jsonb language plpgsql stable set search_path to '' set jit to 'off'
as $function$
declare v_von date := schule.cockpit_fenster(p_l); v_erg jsonb;
  v_schwelle int := schule.wd_regel('cockpit_fehler', 2); v_lt int := schule.wd_regel('cockpit_lerntage', 10);
begin
  with b as (select * from schule.cockpit_bearbeitungen(p_l, v_von)),
  -- COCKPIT-S2: letzter „Besprochen“-Vermerk je Etappe (mit Nachprüfung) und Etappen der offenen Besprechung; Fehler bis „Besprochen“ sind erledigt
  bs as (select * from schule.cockpit_besprochen_stand(p_l)),
  ib as (select x.besprechung_id, x.einheit_id, x.lernziel from schule.cockpit_besprechung_etappe x join schule.cockpit_besprechung y on y.id = x.besprechung_id
          where y.lernender_id = p_l and y.abgelegt_am is null and x.entfernt_am is null and x.besprochen_am is null),
  -- nach bestandener Nachprüfung gilt für spätere Fehler (nach der entscheidenden Antwort) wieder die normale Eingangsregel
  be as (select b.* from b left join bs on bs.einheit_id = b.einheit_id and bs.lernziel = b.lernziel
          where bs.besprochen_am is null or b.am > case when bs.np->>'status' = 'bestanden' then (bs.np->>'entschieden_am')::timestamptz else bs.besprochen_am end),
  bo as (select x.* from schule.cockpit_beobachten x where x.lernender_id = p_l and x.zurueck_am is null),
  -- je Etappe (im Fenster bearbeitet oder beobachtet)
  ep as (select b.einheit_id, b.lernziel lz from be b union select bo.einheit_id, bo.lernziel from bo
         union select bs.einheit_id, bs.lernziel from bs where bs.np->>'status' <> 'bestanden' union select ib.einheit_id, ib.lernziel from ib),
  ea as (select ep.einheit_id, ep.lz,
                (select count(*) from be b where b.einheit_id = ep.einheit_id and b.lernziel = ep.lz) bearbeitet,
                (select count(*) filter (where b.falsch) from be b where b.einheit_id = ep.einheit_id and b.lernziel = ep.lz) falsch,
                (select coalesce(sum(b.gewicht) filter (where b.falsch), 0) from be b where b.einheit_id = ep.einheit_id and b.lernziel = ep.lz) gewicht,
                (select count(*) filter (where b.selbst_berichtigt) from be b where b.einheit_id = ep.einheit_id and b.lernziel = ep.lz) selbst,
                (select max(b.am) filter (where b.falsch) from be b where b.einheit_id = ep.einheit_id and b.lernziel = ep.lz) letzter_fehler,
                exists (select 1 from be b where b.einheit_id = ep.einheit_id and b.lernziel = ep.lz and b.falsch group by b.aufgabe_id having count(distinct b.tag) >= 2) gleiche_aufgabe,
                (select jsonb_build_object('id', bo.id, 'am', bo.am, 'von', bo.von) from bo where bo.einheit_id = ep.einheit_id and bo.lernziel = ep.lz) beob,
                (select to_jsonb(bs) from bs where bs.einheit_id = ep.einheit_id and bs.lernziel = ep.lz) bsp,
                (select ib.besprechung_id from ib where ib.einheit_id = ep.einheit_id and ib.lernziel = ep.lz) ib_id
           from ep),
  eb as (select ea.*,
                array_remove(array[case when ea.gewicht >= v_schwelle then 'fehler' end,   -- Regel cockpit_fehler (Standard 2)
                                   case when ea.gleiche_aufgabe then 'gleiche_aufgabe' end], null) gruende,
                coalesce(ea.beob is not null and ea.letzter_fehler > (ea.beob->>'am')::timestamptz, false) neu_nach_beob
           from ea),
  -- COCKPIT-S2: Besprochen (neuer als ein Beobachten-Vermerk) geht vor, solange die Nachprüfung nicht bestanden ist: nicht bestanden (2 von 3 falsch)
  -- -> wieder da (oben); laufend -> unten mit Nachprüfung, auch bei einem einzelnen neuen Fehler; bestanden -> normale Eingangsregel für spätere Fehler,
  -- ohne solche nicht mehr gezeigt (Verlauf bleibt gespeichert). Etappe in der offenen Besprechung: Zustand in_besprechung.
  ed as (select eb.*, eb.bsp is not null and (eb.beob is null or (eb.beob->>'am')::timestamptz < (eb.bsp->>'besprochen_am')::timestamptz)
                      and eb.bsp->'np'->>'status' <> 'bestanden' mit_bsp
           from eb),
  ec0 as (select eb.*,
                case when eb.mit_bsp then case when eb.bsp->'np'->>'status' = 'nicht_bestanden' then 'oben' else 'unten' end
                     when eb.beob is not null then case when eb.neu_nach_beob then 'oben' else 'unten' end
                     when cardinality(eb.gruende) > 0 then 'oben'
                     when eb.falsch > 0 or eb.selbst > 0 then 'unten' end bereich,
                case when eb.mit_bsp then case when eb.bsp->'np'->>'status' = 'nicht_bestanden' then 'wieder_da'
                                               when (eb.bsp->'np'->>'ueberfaellig')::boolean then 'nachpruefung_ueberfaellig'
                                               when (eb.bsp->'np'->>'gezaehlt')::int > 0 then 'nachpruefung' else 'besprochen' end
                     when eb.beob is not null and not eb.neu_nach_beob then 'beobachtet'
                     when eb.beob is not null then 'neu_nach_beobachten'
                     when cardinality(eb.gruende) > 0 then 'zu_besprechen'
                     when eb.falsch > 0 then 'einzelne_fehler'
                     when eb.selbst > 0 then 'nur_selbst_berichtigt' end zustand
           from ed eb),
  ec as (select ec0.*, case when ec0.ib_id is not null then coalesce(ec0.bereich, 'unten') else ec0.bereich end bereich2,
                case when ec0.ib_id is not null then 'in_besprechung' else ec0.zustand end zustand2 from ec0),
  ej as (select ec.einheit_id, ec.lz, ec.bereich2 bereich, ec.gewicht, ec.falsch,
                jsonb_strip_nulls(jsonb_build_object('lernziel', ec.lz,
                  'titel', (select q->>'titel' from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) q where e.id = ec.einheit_id and q->>'lernziel' = ec.lz limit 1),
                  'kann', (select x.kann from schule.einheit e join schule.etappe_text x on x.thema_id = e.thema_id and x.lernziel = ec.lz where e.id = ec.einheit_id),
                  'bereich', ec.bereich2, 'zustand', ec.zustand2, 'gruende', to_jsonb(ec.gruende),
                  'besprechung', case when ec.ib_id is not null then jsonb_build_object('id', ec.ib_id, 'zustand_vorher', ec.zustand) end,
                  'verlauf', case when ec.bsp is not null then jsonb_build_object('besprochen_anzahl', ec.bsp->'anzahl', 'besprochen_am', ec.bsp->'besprochen_am',
                                    'besprechung_id', ec.bsp->'besprechung_id', 'nachpruefung', ec.bsp->'np') end,
                  'beobachtet', ec.beob, 'falsch', ec.falsch, 'gewicht', ec.gewicht, 'bearbeitet', ec.bearbeitet, 'selbst_berichtigt', ec.selbst,
                  'stufen', (select jsonb_object_agg(s::text, jsonb_build_object(
                                 'falsch', (select count(*) from be b where b.einheit_id = ec.einheit_id and b.lernziel = ec.lz and b.falsch and b.stufe = s),
                                 'bearbeitet', (select count(*) from be b where b.einheit_id = ec.einheit_id and b.lernziel = ec.lz and b.stufe = s))) from generate_series(1, 3) s),
                  'fehler', (select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object('versuch_id', b.versuch_id, 'am', b.am, 'tag', b.tag, 'stufe', b.stufe,
                                    'test', b.test_art, 'gewicht', b.gewicht, 'selbst_berichtigt', case when b.selbst_berichtigt then true end,
                                    'aufgabe', jsonb_build_object('id', a.id, 'antworttyp', a.antworttyp, 'frage', a.frage, 'antworten', a.antworten,
                                                                  'loesung', schule.loesung_sicht(a), 'loesungsweg', a.loesungsweg),
                                    'antwort', b.antwort, 'erst_antwort', case when not b.selbst_berichtigt then b.erst_antwort end,
                                    'dauer_ms', case when not coalesce(b.dauer_unterbrochen, false) then b.dauer_ms end,
                                    'dauer_unterbrochen', case when b.dauer_unterbrochen then true end,
                                    'ueblich_ms', u.ms, 'ueblich_basis', u.basis,
                                    'ampel', case when b.dauer_ms is null or coalesce(b.dauer_unterbrochen, false) or u.ms is null or u.ms = 0 then null
                                                  when b.dauer_ms <= u.ms * 1.3 then 'gruen' when b.dauer_ms <= u.ms * 2.0 then 'gelb' else 'rot' end))
                                    order by b.am desc, b.versuch_id desc), '[]'::jsonb)
                               from be b join schule.aufgabe a on a.id = b.aufgabe_id
                               cross join lateral (select (x->>'ms')::int ms, x->>'basis' basis from schule.cockpit_ueblich(p_l, b.einheit_id, b.lernziel, b.stufe) x) u
                              where b.einheit_id = ec.einheit_id and b.lernziel = ec.lz and (b.falsch or b.selbst_berichtigt)))) j
           from ec where ec.bereich2 is not null),
  -- je Flug (Einheit): Zahlen über den GANZEN Flug im Fenster, Etappen-Zahlen über den Katalog
  fl as (select b.einheit_id, count(*) bearbeitet, count(*) filter (where b.falsch) falsch from b group by b.einheit_id),
  ges as (select count(*) bearbeitet, count(*) filter (where b.falsch) falsch from b),
  fx as (select e.id einheit_id, e.thema_id, (select coalesce(t.unterthema, t.schluessel) from schule.thema t where t.id = e.thema_id) titel,
                jsonb_array_length(coalesce(e.inhalt->'etappen', '[]'::jsonb)) etappen_gesamt
           from schule.einheit e where e.id in (select ej.einheit_id from ej))
  select jsonb_build_object('ok', true, 'stand', 2, 'lernender_id', p_l,
    'besprechung', jsonb_build_object('offen', (select jsonb_build_object('id', y.id, 'angelegt_am', y.angelegt_am,
                       'etappen', (select count(*) from schule.cockpit_besprechung_etappe x where x.besprechung_id = y.id and x.entfernt_am is null),
                       'besprochen', (select count(*) from schule.cockpit_besprechung_etappe x where x.besprechung_id = y.id and x.entfernt_am is null and x.besprochen_am is not null))
                     from schule.cockpit_besprechung y where y.lernender_id = p_l and y.abgelegt_am is null),
                   'fruehere', (select count(*) from schule.cockpit_besprechung y where y.lernender_id = p_l and y.abgelegt_am is not null)), 'heute', schule.heute_tag(p_l), 'fenster', jsonb_build_object('lerntage', v_lt, 'von', v_von),
    'regeln', jsonb_build_object('fehler', v_schwelle, 'lerntage', v_lt, 'flugtest_gewicht', 2,
                                 'ampel', jsonb_build_object('gelb_ab', 1.3, 'rot_ab', 2.0), 'ueblich_ab_messungen', 5,
                                 'ueblich_basis', jsonb_build_array('etappe', 'flug')),
    'zahlen', jsonb_build_object('oben', (select count(*) from ej where ej.bereich = 'oben'), 'unten', (select count(*) from ej where ej.bereich = 'unten')),
    'gesamt', (select jsonb_build_object('falsch', ges.falsch, 'bearbeitet', ges.bearbeitet) from ges),
    'fluege', coalesce((select jsonb_agg(jsonb_strip_nulls(jsonb_build_object('einheit_id', fx.einheit_id, 'thema_id', fx.thema_id, 'titel', fx.titel,
                 'etappen_gesamt', fx.etappen_gesamt,
                 'etappen_oben', (select count(*) from ej where ej.einheit_id = fx.einheit_id and ej.bereich = 'oben'),
                 'etappen_unten', (select count(*) from ej where ej.einheit_id = fx.einheit_id and ej.bereich = 'unten'),
                 'etappen_ohne_fehler', greatest(fx.etappen_gesamt - (select count(*) from ej where ej.einheit_id = fx.einheit_id), 0),
                 'falsch', coalesce(fl.falsch, 0), 'bearbeitet', coalesce(fl.bearbeitet, 0),
                 'schnitt_ohne_flug', jsonb_build_object('falsch', ges.falsch - coalesce(fl.falsch, 0), 'bearbeitet', ges.bearbeitet - coalesce(fl.bearbeitet, 0)),
                 'stufen', (select jsonb_object_agg(s::text, jsonb_build_object(
                                'falsch', (select count(*) from b where b.einheit_id = fx.einheit_id and b.falsch and b.stufe = s),
                                'bearbeitet', (select count(*) from b where b.einheit_id = fx.einheit_id and b.stufe = s))) from generate_series(1, 3) s),
                 'etappen', (select jsonb_agg(ej.j order by ej.bereich, ej.gewicht desc, ej.falsch desc, ej.lz) from ej where ej.einheit_id = fx.einheit_id)))
               order by (select count(*) from ej where ej.einheit_id = fx.einheit_id and ej.bereich = 'oben') desc, coalesce(fl.falsch, 0) desc, fx.einheit_id)
             from fx left join fl on fl.einheit_id = fx.einheit_id cross join ges), '[]'::jsonb))
    into v_erg;
  return v_erg;
end $function$
$ckx$;
    execute $ckx$comment on function schule.cockpit_lesen(bigint) is 'COCKPIT-S2: Cockpit „Was wackelt“ eines Kindes mit Besprechung, Nachprüfung, wieder da – nur lesen'$ckx$;
    execute $ckx$create or replace function schule.mischkarten(p_lernender bigint, p_einheit bigint, p_anzahl integer default 8)
 returns jsonb language plpgsql set search_path to '' set jit to 'off'
as $function$
declare v_lz text; v_ids bigint[] := '{}'; v_neu jsonb; v_x jsonb; v_etappen text[] := '{}'; v_test boolean; v_takt jsonb;
  v_np jsonb := '[]'::jsonb; v_np_et text[] := '{}'; v_mid bigint;   -- COCKPIT-S2: Nachprüfungskarten (nur wenn es besprochene Etappen gibt)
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
    -- COCKPIT-S2: Nachprüfungskarten mit Vorrang vor allen übrigen Mischkarten; ohne besprochene Etappe bleibt alles wie bisher
    if exists (select 1 from schule.cockpit_besprechung_etappe x where x.lernender_id = p_lernender and x.besprochen_am is not null and x.entfernt_am is null) then
      -- Gegenprüfung 1374: Budget prüfen und Log schreiben nur mit der Reservierungs-Sperre je Kind; läuft gleichzeitig ein anderer Abruf desselben
      -- Kindes, gibt dieser Abruf keine Nachprüfungskarte aus (kein Warten, keine neue Sperrfolge)
      if pg_try_advisory_xact_lock(hashtext('schule.cockpit_np_ausgabe'), p_lernender::int) then
        v_np := schule.cockpit_np_karten(p_lernender, p_einheit);
      end if;
    end if;
    v_neu := v_np || schule.mischkarten_waehlen(p_lernender, p_einheit, 50);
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
      do update set ausgegeben_am = now(), verfallen_am = null, einheit_id = excluded.einheit_id, lernziel = excluded.lernziel
      returning id into v_mid;
      -- COCKPIT-S2 (Gegenprüfung 1372): ausgegebene Nachprüfungskarte ins Log – Grundlage für Kennzeichnung und Tagesbudget je Kind und Etappe
      if (v_x->>'nachpruefung')::boolean is true then
        insert into schule.cockpit_np_ausgabe (lernender_id, einheit_id, lernziel, aufgabe_id, misch_ausgabe_id, tag)
        values (p_lernender, (v_x->>'einheit_id')::bigint, (select a.variante_gruppe from schule.aufgabe a where a.id = (v_x->>'id')::bigint), (v_x->>'id')::bigint,
                v_mid, schule.heute_tag(p_lernender));
      end if;
    end loop;
  end if;
  -- 4. Antwort (Anzeige der Bordkarte + einheit_id, quelle, stadt, etappe) in VERBINDLICHER Reihenfolge (WD-6): fällige zuerst, die am längsten fälligen
  --    zuerst (faellig_am, Stufe, Etappe – wie mischkarten_waehlen), danach dieser Flug, dieser Kontinent, älter. Je Karte: rang (1..n), faellig und der Takt
  --    dieses Abrufs (misch_jede, misch_ab, stau aus schule.misch_takt). Die App nimmt die Karten in der Reihenfolge von rang.
  v_takt := schule.misch_takt(p_lernender);
  if exists (select 1 from schule.cockpit_besprechung_etappe x where x.lernender_id = p_lernender and x.besprochen_am is not null and x.entfernt_am is null) then
    v_np_et := array(select s.einheit_id || '/' || s.lernziel from schule.cockpit_besprochen_stand(p_lernender) s where s.np->>'status' = 'offen');
  end if;
  return (select coalesce(jsonb_agg(z.j || jsonb_build_object('rang', z.pos, 'faellig', z.f_ja, 'misch_jede', v_takt->'jede', 'misch_ab', v_takt->'ab',
                                                              'stau', v_takt->'stau')
                                     || case when z.np then jsonb_build_object('nachpruefung', true) else '{}'::jsonb end order by z.pos), '[]'::jsonb) from (
    select y.*, row_number() over (order by y.vorrang, y.f_am nulls first, y.f_stufe, y.f_e, y.f_lz, y.rang, y.nr) pos from (
    select schule.aufgabe_anzeige(a, true) || jsonb_build_object('einheit_id', a.einheit_id,
             'quelle', case when a.einheit_id = p_einheit then 'flug' when b.kontinent_id = (select b2.kontinent_id from schule.einheit e2 join schule.block b2 on b2.id = e2.block_id where e2.id = p_einheit) then 'kontinent' else 'aelter' end,
             'stadt', b.stadt,
             'etappe', (select et->>'titel' from jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) et where et->>'lernziel' = a.variante_gruppe limit 1)) j,
           case when a.einheit_id = p_einheit then 1 when b.kontinent_id = (select b2.kontinent_id from schule.einheit e2 join schule.block b2 on b2.id = e2.block_id where e2.id = p_einheit) then 2 else 3 end rang,
           u.nr, case when np.ja then -1 when f.ja then 0 else 1 end vorrang, f.ja f_ja, np.ja np, -- WD-3; COCKPIT-S2: Nachprüfung vor fällig
           case when f.ja then k.faellig_am end f_am, case when f.ja then k.wdh_stufe end f_stufe, case when f.ja then a.einheit_id end f_e, case when f.ja then a.variante_gruppe end f_lz
      from unnest(v_ids) with ordinality u(id, nr) join schule.aufgabe a on a.id = u.id join schule.einheit e on e.id = a.einheit_id join schule.block b on b.id = e.block_id
      left join schule.karte_stand k on k.lernender_id = p_lernender and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe
      cross join lateral (select k.lernender_id is not null and coalesce(schule.karte_faellig(k), false) ja) f
      -- Gegenprüfung 1372: Nachprüfung NUR für die tatsächlich als Nachprüfungskarte ausgegebene Aufgabe (Log, diese Ausgabe) einer noch offenen Nachprüfung
      cross join lateral (select (a.einheit_id || '/' || a.variante_gruppe) = any(v_np_et)
                                 and exists (select 1 from schule.cockpit_np_ausgabe n join schule.misch_ausgabe m on m.id = n.misch_ausgabe_id
                                              where n.lernender_id = p_lernender and n.aufgabe_id = a.id and m.eingeloest_am is null and m.verfallen_am is null
                                                and n.am >= m.ausgegeben_am) ja) np) y) z);
end $function$
$ckx$;
    execute 'create trigger cockpit_versuch_erstwert after insert on schule.versuch for each row execute function schule.cockpit_versuch_erstwert()';
    v_kurz := 'eingespielt';
  end if;
  if (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.cockpit_np_aufgabe(schule.aufgabe, bigint[])')) is distinct from n_0
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.cockpit_versuch_erstwert()')) is distinct from n_1
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.cockpit_np_seither(bigint, bigint, text, timestamp with time zone)')) is distinct from n_2
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.cockpit_nachpruefung(bigint, bigint, text, timestamp with time zone, smallint, bigint[])')) is distinct from n_3
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.cockpit_besprochen_stand(bigint)')) is distinct from n_4
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.cockpit_np_karten(bigint, bigint)')) is distinct from n_5
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.cockpit_neue_aufgabe(bigint, bigint, text, smallint, bigint[])')) is distinct from n_6
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.cockpit_fehler_aufgaben(bigint, bigint, text, timestamp with time zone, timestamp with time zone)')) is distinct from n_7
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.cockpit_besprechung_ablegen(bigint)')) is distinct from n_8
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.cockpit_besprechung_etappe_setzen(bigint, bigint, text, boolean, text)')) is distinct from n_9
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.cockpit_besprochen_setzen(bigint, bigint, bigint, text, boolean, text)')) is distinct from n_10
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.cockpit_besprechung_lesen(bigint, bigint)')) is distinct from n_11
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('api.schule_cockpit_besprechung_lesen(text, jsonb)')) is distinct from n_12
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('api.schule_cockpit_besprechung_etappe(text, jsonb)')) is distinct from n_13
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('api.schule_cockpit_besprochen(text, jsonb)')) is distinct from n_14
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.cockpit_lesen(bigint)')) is distinct from g_neu_0
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.mischkarten(bigint, bigint, integer)')) is distinct from g_neu_1
     or not exists (select 1 from pg_trigger g where g.tgname = 'cockpit_versuch_erstwert' and g.tgrelid = 'schule.versuch'::regclass
                      and g.tgfoid = to_regprocedure('schule.cockpit_versuch_erstwert()') and g.tgenabled = 'O' and g.tgtype = 5)
     or exists (select 1 from unnest(array['schule.cockpit_nachpruefung(bigint, bigint, text, timestamp with time zone, smallint, bigint[])', 'schule.cockpit_besprochen_stand(bigint)', 'schule.cockpit_np_karten(bigint, bigint)', 'schule.cockpit_neue_aufgabe(bigint, bigint, text, smallint, bigint[])', 'schule.cockpit_fehler_aufgaben(bigint, bigint, text, timestamp with time zone, timestamp with time zone)', 'schule.cockpit_besprechung_etappe_setzen(bigint, bigint, text, boolean, text)', 'schule.cockpit_besprochen_setzen(bigint, bigint, bigint, text, boolean, text)', 'schule.cockpit_besprechung_lesen(bigint, bigint)', 'api.schule_cockpit_besprechung_lesen(text, jsonb)', 'api.schule_cockpit_besprechung_etappe(text, jsonb)', 'api.schule_cockpit_besprochen(text, jsonb)', 'schule.cockpit_lesen(bigint)', 'schule.mischkarten(bigint, bigint, integer)']) q(f)
                 where not coalesce((select 'jit=off' = any(p.proconfig) from pg_proc p where p.oid = to_regprocedure(q.f)), false)) then
    raise exception 'COCKPIT-S2 ABBRUCH – nichts geändert: Änderung nicht vollständig angekommen'; end if;

  for r in select l.id, (select a.einheit_id from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id where v.lernender_id = l.id and v.testsitzung_id is null
                          order by v.am desc, v.id desc limit 1) e
             from schule.lernender l where l.aktiv order by l.id loop
    continue when r.e is null;
    begin
      perform setseed(0.4242);
      v_x := schule.mischkarten(r.id, r.e, 8);
      raise exception 'CK2_MK';
    exception when others then
      if sqlerrm <> 'CK2_MK' then v_x := to_jsonb('Fehler: ' || left(sqlerrm, 80)); end if;
    end;
    v_mk_nachher := v_mk_nachher || jsonb_build_object(r.id::text, v_x);
  end loop;
  -- ohne besprochene Etappe: mischkarten liefert vorher und nachher dasselbe (Kinder mit Besprechung zählen nicht – beim Ersteinspielen gibt es keine)
  select count(*), count(*) filter (where v.value = v_mk_nachher->v.key) into n_mk, n_mk_gleich
    from jsonb_each(v_mk_vorher) v
   where not exists (select 1 from schule.cockpit_besprechung_etappe x where x.lernender_id = v.key::bigint and x.besprochen_am is not null and x.entfernt_am is null);
  if n_mk_gleich <> n_mk then raise exception 'COCKPIT-S2 ABBRUCH – nichts geändert: mischkarten liefert ohne Besprechung etwas anderes (%/% gleich)', n_mk_gleich, n_mk; end if;

  -- ---------- Selbstprüfung: Lesen je aktivem Kind läuft und ist stimmig, Lernlogik unberührt ----------
  v_fp := (select md5(string_agg(t.relname || ':' || t.n, '|' order by t.relname)) from (
     select c.relname, (xpath('/row/n/text()', query_to_xml(format('select md5(coalesce(string_agg(x::text, ''|'' order by x::text), '''')) n from schule.%I x', c.relname), false, true, '')))[1]::text n
       from pg_class c where c.relnamespace = 'schule'::regnamespace and c.relkind = 'r' and c.relname not in ('cockpit_beobachten', 'cockpit_besprechung', 'cockpit_besprechung_etappe', 'cockpit_anfrage', 'misch_ausgabe', 'cockpit_np_ausgabe', 'cockpit_np_erstwert')) t);
  for r in select l.id from schule.lernender l where l.aktiv order by l.id loop
    v_c := schule.cockpit_lesen(r.id);
    if v_c is null or (v_c->>'stand')::int <> 2 or jsonb_typeof(v_c->'fluege') <> 'array' or v_c->'besprechung' is null
       or (v_c->'zahlen'->>'oben')::int <> (select count(*) from jsonb_array_elements(v_c->'fluege') f, jsonb_array_elements(coalesce(f->'etappen', '[]')) e where e->>'bereich' = 'oben')
       or (v_c->'zahlen'->>'unten')::int <> (select count(*) from jsonb_array_elements(v_c->'fluege') f, jsonb_array_elements(coalesce(f->'etappen', '[]')) e where e->>'bereich' = 'unten')
       or exists (select 1 from jsonb_array_elements(v_c->'fluege') f
                   where (f->>'falsch')::int <> (select sum((s.value->>'falsch')::int) from jsonb_each(f->'stufen') s)
                      or (f->>'falsch')::int < (select coalesce(sum((e->>'falsch')::int), 0) from jsonb_array_elements(f->'etappen') e)) then
      raise exception 'COCKPIT-S2 ABBRUCH – nichts geändert: Cockpit für Kind % unstimmig', r.id; end if;
    v_x := schule.cockpit_besprechung_lesen(r.id, null);
    if (v_x->>'ok')::boolean is not true then raise exception 'COCKPIT-S2 ABBRUCH – nichts geändert: Besprechung lesen für Kind %', r.id; end if;
    v_zahlen := v_zahlen || format(' %s:%s/%s', r.id, v_c->'zahlen'->>'oben', v_c->'zahlen'->>'unten');
    n_k := n_k + 1;
  end loop;
  if (select md5(string_agg(t.relname || ':' || t.n, '|' order by t.relname)) from (
     select c.relname, (xpath('/row/n/text()', query_to_xml(format('select md5(coalesce(string_agg(x::text, ''|'' order by x::text), '''')) n from schule.%I x', c.relname), false, true, '')))[1]::text n
       from pg_class c where c.relnamespace = 'schule'::regnamespace and c.relkind = 'r' and c.relname not in ('cockpit_beobachten', 'cockpit_besprechung', 'cockpit_besprechung_etappe', 'cockpit_anfrage', 'misch_ausgabe', 'cockpit_np_ausgabe', 'cockpit_np_erstwert')) t) is distinct from v_fp then raise exception 'COCKPIT-S2 ABBRUCH – nichts geändert: Lesen hat Daten verändert'; end if;

  -- ---------- nur Probelauf: Besprechung am Testkind (eigene Untertransaktion): aufnehmen, Wiederholung, besprochen, Nachprüfungskarte vorn, zurücknehmen ----------
  select l.id into v_l from schule.lernender l where l.ist_test and l.aktiv order by l.id limit 1;
  -- Lage selbst suchen und herstellen (live nicht garantiert): gelandete Etappe des Testkinds, heute noch nicht dran, mit mindestens einer möglichen
  -- Nachprüfungskarte (Übung, freigegeben, zählend, Stufe 2/3, keine Fehler-Aufgabe, nicht die Neue Aufgabe) – dieselben Größen wie cockpit_np_karten.
  -- Offene Mischkarten des Testkinds in dieser Etappe schließt die Probe in ihrer Untertransaktion ab (verfallen); nur beim Testkind, alles zurückgerollt.
  select q.einheit_id, q.lernziel into v_e, v_lz
    from (select k.einheit_id, k.lernziel from schule.karte_stand k join schule.einheit e on e.id = k.einheit_id
           where v_l is not null and k.lernender_id = v_l and k.sitzt and e.status in ('geprueft', 'freigegeben')
             and not schule.etappe_heute_beantwortet(v_l, k.einheit_id, k.lernziel)
             and exists (select 1 from schule.aufgabe a where a.einheit_id = k.einheit_id and a.variante_gruppe = k.lernziel and a.pool = 'uebung' and a.freigegeben
                           and schule.aufgabe_zaehlt(a) and a.stufe in (2, 3))
           order by k.einheit_id, k.lernziel offset 0) q
    cross join lateral (select coalesce(array_agg(f.aufgabe_id), '{}') fa, coalesce(max(f.stufe), 2)::smallint st
                          from schule.cockpit_fehler_aufgaben(v_l, q.einheit_id, q.lernziel, null, null) f) f
   where exists (select 1 from schule.aufgabe a where a.einheit_id = q.einheit_id and a.variante_gruppe = q.lernziel and a.pool = 'uebung' and a.freigegeben
                   and schule.aufgabe_zaehlt(a) and a.stufe in (2, 3) and not (a.id = any(f.fa))
                   and a.id is distinct from (select n.aufgabe_id from schule.cockpit_neue_aufgabe(v_l, q.einheit_id, q.lernziel, f.st, f.fa) n))
   limit 1;
  if v_l is null then v_nicht := v_nicht || 'Besprechung (kein aktives Testkind)'::text;
  elsif v_e is null then v_nicht := v_nicht || 'Besprechung (keine geeignete Etappe des Testkinds – Kartenprüfung übersprungen)'::text;
  else
    v_ma := (select md5(coalesce(string_agg(m::text, '|' order by m.id), '')) from schule.misch_ausgabe m where m.lernender_id = v_l);
    begin
      if not coalesce((select l.ist_test from schule.lernender l where l.id = v_l), false) then raise exception 'CK_FALSCH|kein Testkind'; end if;
      -- Lage herstellen: offene Mischkarten des Testkinds in der gewählten Etappe abschließen (nur in dieser Untertransaktion)
      update schule.misch_ausgabe m set verfallen_am = now()
       where m.lernender_id = v_l and m.eingeloest_am is null and m.verfallen_am is null
         and m.aufgabe_id in (select a.id from schule.aufgabe a where a.einheit_id = v_e and a.variante_gruppe = v_lz);
      get diagnostics n_ma = row_count;
      v_fp := (select md5(string_agg(t.relname || ':' || t.n, '|' order by t.relname)) from (
     select c.relname, (xpath('/row/n/text()', query_to_xml(format('select md5(coalesce(string_agg(x::text, ''|'' order by x::text), '''')) n from schule.%I x', c.relname), false, true, '')))[1]::text n
       from pg_class c where c.relnamespace = 'schule'::regnamespace and c.relkind = 'r' and c.relname not in ('cockpit_beobachten', 'cockpit_besprechung', 'cockpit_besprechung_etappe', 'cockpit_anfrage', 'misch_ausgabe', 'cockpit_np_ausgabe', 'cockpit_np_erstwert')) t);
      v_x := schule.cockpit_besprechung_etappe_setzen(v_l, v_e, v_lz, false, 'probe');
      v_b := (v_x->>'besprechung_id')::bigint;
      if not (v_x->>'geaendert')::boolean or ((schule.cockpit_besprechung_etappe_setzen(v_l, v_e, v_lz, false, 'probe'))->>'geaendert')::boolean then
        raise exception 'CK_FALSCH|Aufnehmen'; end if;
      v_c := schule.cockpit_lesen(v_l);
      if not exists (select 1 from jsonb_array_elements(v_c->'fluege') f, jsonb_array_elements(f->'etappen') e
                      where (f->>'einheit_id')::bigint = v_e and e->>'lernziel' = v_lz and e->>'zustand' = 'in_besprechung') then
        raise exception 'CK_FALSCH|in_besprechung: %', left(v_c::text, 200); end if;
      v_x := schule.cockpit_besprochen_setzen(v_l, v_b, v_e, v_lz, false, 'probe');
      if not (v_x->>'abgelegt')::boolean then raise exception 'CK_FALSCH|Ablegen'; end if;
      v_c := schule.cockpit_lesen(v_l);
      if not exists (select 1 from jsonb_array_elements(v_c->'fluege') f, jsonb_array_elements(f->'etappen') e
                      where (f->>'einheit_id')::bigint = v_e and e->>'lernziel' = v_lz and e->>'zustand' = 'besprochen' and e->>'bereich' = 'unten') then
        raise exception 'CK_FALSCH|besprochen: %', left(v_c::text, 200); end if;
      v_t0 := clock_timestamp(); v_x := schule.cockpit_np_karten(v_l, v_e); v_ms := round(extract(epoch from clock_timestamp() - v_t0) * 1000)::int || ' ms Karten';
      v_t0 := clock_timestamp(); perform schule.cockpit_lesen(v_l); v_ms := v_ms || ', ' || round(extract(epoch from clock_timestamp() - v_t0) * 1000)::int || ' ms Cockpit';
      -- die Lage ist so gesucht, dass es genau eine Karte geben MUSS: keine Karte ist hier ein echter Fehler in cockpit_np_karten
      if jsonb_array_length(v_x) <> 1 or (v_x->0->>'nachpruefung')::boolean is not true or (v_x->0->>'einheit_id')::bigint <> v_e then
        raise exception 'CK_FALSCH|Nachprüfungskarte für %/% (% offene Mischkarten abgeschlossen): %', v_e, v_lz, n_ma, left(v_x::text, 140); end if;
      v_x := schule.cockpit_besprochen_setzen(v_l, v_b, v_e, v_lz, true, 'probe');
      if not (v_x->>'geaendert')::boolean or (select abgelegt_am from schule.cockpit_besprechung where id = v_b) is not null then raise exception 'CK_FALSCH|Zurücknehmen'; end if;
      if (select md5(string_agg(t.relname || ':' || t.n, '|' order by t.relname)) from (
     select c.relname, (xpath('/row/n/text()', query_to_xml(format('select md5(coalesce(string_agg(x::text, ''|'' order by x::text), '''')) n from schule.%I x', c.relname), false, true, '')))[1]::text n
       from pg_class c where c.relnamespace = 'schule'::regnamespace and c.relkind = 'r' and c.relname not in ('cockpit_beobachten', 'cockpit_besprechung', 'cockpit_besprechung_etappe', 'cockpit_anfrage', 'misch_ausgabe', 'cockpit_np_ausgabe', 'cockpit_np_erstwert')) t) is distinct from v_fp then raise exception 'CK_FALSCH|Besprechung hat andere Daten verändert'; end if;
      raise exception 'CK_OK %', v_ms;
    exception when others then
      if sqlerrm like 'CK_OK%' then v_ok := v_ok + 1; v_ms := substr(sqlerrm, 7);
      elsif sqlerrm like 'CK_FALSCH|%' then raise exception 'COCKPIT-S2 PROBELAUF ABBRUCH: %', sqlerrm;
      else v_nicht := v_nicht || ('Besprechung: ' || left(sqlerrm, 80)); end if;
    end;
    -- Endkontrolle: die Mischkarten-Ausgaben des Testkinds sind nach dem Zurückrollen der Untertransaktion unverändert
    if (select md5(coalesce(string_agg(m::text, '|' order by m.id), '')) from schule.misch_ausgabe m where m.lernender_id = v_l) is distinct from v_ma then
      raise exception 'COCKPIT-S2 PROBELAUF ABBRUCH: Mischkarten des Testkinds nach dem Zurückrollen verändert'; end if;
  end if;
  if n_mk = 0 then v_nicht := v_nicht || 'mischkarten-Vergleich (kein Kind mit Übungsantwort)'::text; end if;
  raise exception '%', left(format('COCKPIT-S2 PROBELAUF %s – %s; mischkarten ohne Besprechung gleich %s/%s; %s Kinder gelesen (Kind:oben/unten)%s; Besprechung %s%s – ALLES zurückgerollt (nichts eingespielt)',
    case when cardinality(v_nicht) = 0 and v_ok = 1 then 'bestanden' else 'NICHT vollständig (nicht geprüft: ' || array_to_string(v_nicht, ', ') || ')' end,
    case when n_alt = 0 then 'war schon eingespielt' else 'angewandt' end, n_mk_gleich, n_mk, n_k, v_zahlen, case when v_ok = 1 then 'ok' else 'offen' end,
    case when v_ok = 1 then format(' (Testkind %s, Etappe %s/%s, %s offene Mischkarten in der Probe abgeschlossen; %s)', v_l, v_e, v_lz, n_ma, v_ms) else '' end), 590);
end $ck2$;
