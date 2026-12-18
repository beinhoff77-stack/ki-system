-- KF Kuer-Flugtest (Einspielen; mit v_probe = true Probelauf, der ALLES zurueckrollt): Kuer-/Vertiefungs-Etappen sperren den ERSTEN Flugtest nicht mehr; ihre Testfrage nur, wenn die Etappe geschafft ist.
-- Funktionen: schule.test_bereit, schule.test_starten_intern (Ersatz von 7 Stellen). Erzeugt von tools/kuer_flugtest.py; Beschreibung: inhalte/plan/kuer-flugtest.md.
-- NICHT ohne Gegenpruefung und den ausdruecklichen Satz des Nutzers einspielen.
-- Aufruf: eine frische Transaktion, ohne eigene Schreibvorgaenge davor; Pakettext in einem execute innerhalb eines do-Blocks.
-- Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe. Zweiter Lauf: schon im Zielzustand (md5) = nichts schreiben.
-- Bindung: md5 (pg_get_functiondef) vorher test_bereit = 70d15ceea0b61ee7a4d2ef3476ff6698, test_starten_intern = 61b22bb14e01ae6a076cf78e54ef4db1; danach 2938bb42387f173e33e8b588843037fc bzw. afa4d7bfa5e2cec6a63fdfa9502b8ec4; alles andere = Abbruch ohne Aenderung.
-- Abhaengige Funktionen (md5 muss stimmen, sonst Abbruch): 16 Stueck, Liste in v_abh.
-- Schutz gegen Parallellauf: pg_advisory_xact_lock(hashtext('kuer_flugtest_paket')) (normale Rolle genuegt, kein Superuser).
do $kf$
declare
  v_probe boolean := false;
  v_sig text[] := array['schule.test_bereit(bigint,bigint)', 'schule.test_starten_intern(bigint,jsonb)'];
  v_mvon text[] := array['70d15ceea0b61ee7a4d2ef3476ff6698', '61b22bb14e01ae6a076cf78e54ef4db1'];
  v_mnach text[] := array['2938bb42387f173e33e8b588843037fc', 'afa4d7bfa5e2cec6a63fdfa9502b8ec4'];
  v_abh jsonb := '{"schule.stufe_etappen(bigint,bigint)": "6b17b7d5e777c623dbd72580cd8cec8d", "schule.pflicht_lernziele(bigint,bigint)": "af63cc4b044336823f66ef3902f100eb", "schule.pflicht_schluessel(bigint)": "6da7f5f0cee36df81b30784ab1b5a9eb", "schule.kind_gruppe(bigint)": "4662d6ffae5dc1f7a8d77731d2d839ff", "schule.kind_zweig(text,text)": "b5cea0cfe0b5469d69f9b7fb35b20698", "schule.etappe_fertig(schule.karte_stand,text)": "90320fb91eed7417470c83545e3e48a8", "schule.lernziele_anlegen(bigint,bigint)": "cb62768c875edddad4ca50be8176f0ac", "schule.aufgabe_zaehlt(schule.aufgabe)": "fbd4cf0ee2ffd7eb93ab0102d6d11eb6", "schule.aufgabe_verstehen(schule.aufgabe)": "a5fcd184dca665a9ce898257f107d2a3", "schule.verstehen_an(bigint,text)": "37dc4d99df3503a614db4f9a939631bf", "schule.flug_ohne_test(bigint,bigint)": "83b3983190930c3a9e1535193b32c97b", "schule.test_antwort_intern(bigint,jsonb)": "95a68f1b43d65a16ac1ae67b120c57b0", "schule.test_abschliessen_intern(bigint,jsonb)": "9eceffa5171517148bd373a3755e0919", "schule.nachtest_stand(bigint,bigint)": "6ce769412363276dc394d04ab25cce3c", "schule.thema_stufe(bigint,bigint)": "8383884033dd220f94c79f7493fd839d", "api.schule_test_starten(text,jsonb)": "30a6418a3ab603ad839de3691c7dc65a"}'::jsonb;
  v_e_fn int[] := array[1, 1, 1, 2, 2, 2, 2];
  v_e_von text[]; v_e_nach text[];
  v_oid oid; v_oids oid[] := '{}'; v_def text; v_neu text[] := '{}'; v_md5 text[] := '{}'; v_ziel int := 0; v_start int := 0; v_n int; v_x text;
  v_xid xid; v_f text[] := '{}'; v_arbeit boolean := false; i int; j int; k text;
  v_fun_vor text; v_fun_nach text; v_eig_vor text; v_eig_nach text; v_tab_vor jsonb := '{}'; v_tab_nach jsonb := '{}'; v_audit jsonb := '{}';
  tab text; t text; cnt bigint; v_bericht jsonb;
begin
  v_e_von[1] := $kfv1$v_ohne_uebung jsonb; v_n int;
begin
$kfv1$;
  v_e_nach[1] := $kfn1$v_ohne_uebung jsonb; v_n int; v_st text[]; /* KF */
begin
$kfn1$;
  v_e_von[2] := $kfv2$  v_pf := coalesce(schule.pflicht_lernziele(p_l, p_e), '{}');
$kfv2$;
  v_e_nach[2] := $kfn2$  v_pf := coalesce(schule.pflicht_lernziele(p_l, p_e), '{}');
  -- KF (18.12.): vor dem ERSTEN Flugtest sperren nur Pflicht-Etappen der Schulart (stufe_etappen, wie thema_stufe); Kür sperrt nicht.
  --     stufe_etappen leer (Pflichtliste ausdrücklich leer) -> wie bisher alle Etappen; ohne Pflichtliste liefert stufe_etappen alle Etappen (wie bisher).
  v_st := coalesce(schule.stufe_etappen(p_l, p_e), '{}');
$kfn2$;
  v_e_von[3] := $kfv3$                    filter (where w.uebbar and not w.fertig), '[]'::jsonb),
$kfv3$;
  v_e_nach[3] := $kfn3$                    filter (where w.uebbar and not w.fertig and (v_block or v_lauf or v_ohne or cardinality(v_st) = 0 or w.lz = any(v_st))), '[]'::jsonb),   -- KF (laufender Test, ohne Test: Liste wie bisher)
$kfn3$;
  v_e_von[4] := $kfv4$v_fta jsonb; /* FT-A */
begin
$kfv4$;
  v_e_nach[4] := $kfn4$v_fta jsonb; /* FT-A */ v_st text[]; v_ku text[] := '{}'; /* KF */
begin
$kfn4$;
  v_e_von[5] := $kfv5$        if v_vt then -- VTEST-S (a): Verstehens-Etappe -> nur ihre erste ersetzende Test-Aufgabe; sonst alle bisherigen Test-Aufgaben der Etappe
$kfv5$;
  v_e_nach[5] := $kfn5$        -- KF (18.12.): erster Flugtest ohne die Testaufgaben der Kür-Etappen (nicht in stufe_etappen), die das Kind noch nicht geschafft hat (etappe_fertig wie test_bereit);
        --     stufe_etappen leer -> wie bisher alle Testaufgaben. Gilt für beide Verstehens-Varianten.
        v_st := coalesce(schule.stufe_etappen(p_lernender, v_einheit), '{}');
        if cardinality(v_st) > 0 then
          v_ku := array(select distinct et.lz from (select o.x->>'lernziel' lz from jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) o(x)) et
                          left join schule.lernziel_stand s on s.lernender_id = p_lernender and s.einheit_id = v_einheit and s.lernziel = et.lz
                          left join schule.karte_stand k on k.lernender_id = p_lernender and k.einheit_id = v_einheit and k.lernziel = et.lz
                         where coalesce(et.lz, '') <> '' and not (et.lz = any(v_st)) and not coalesce(schule.etappe_fertig(k, s.status), false));
        end if;
        if v_vt then -- VTEST-S (a): Verstehens-Etappe -> nur ihre erste ersetzende Test-Aufgabe; sonst alle bisherigen Test-Aufgaben der Etappe
$kfn5$;
  v_e_von[6] := $kfv6$             where a.einheit_id = v_einheit and a.pool = 'test' and a.freigegeben) q
$kfv6$;
  v_e_nach[6] := $kfn6$             where a.einheit_id = v_einheit and a.pool = 'test' and a.freigegeben and not coalesce(a.variante_gruppe = any(v_ku), false) /* KF */) q
$kfn6$;
  v_e_von[7] := $kfv7$into v_ids from schule.aufgabe a where a.einheit_id = v_einheit and a.pool = 'test' and a.freigegeben and not exists$kfv7$;
  v_e_nach[7] := $kfn7$into v_ids from schule.aufgabe a where a.einheit_id = v_einheit and a.pool = 'test' and a.freigegeben and not coalesce(a.variante_gruppe = any(v_ku), false) /* KF */ and not exists$kfn7$;
  if pg_current_xact_id_if_assigned() is not null then
    raise exception 'KF ABBRUCH, nichts geaendert: Die Transaktion hat schon eine Transaktions-ID (frueher geschrieben oder verkettete Pakete). Paket allein in frischer Transaktion ausfuehren.'; end if;
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  perform pg_advisory_xact_lock(hashtext('kuer_flugtest_paket'));
  v_xid := pg_current_xact_id()::xid;
  -- Funktionen, auf die sich das Verhalten stuetzt: md5 wie gebunden
  for k in select jsonb_object_keys(v_abh) loop
    v_oid := to_regprocedure(k);
    if v_oid is null then raise exception 'KF ABBRUCH, nichts geaendert: abhaengige Funktion % fehlt', k; end if;
    if md5(pg_get_functiondef(v_oid)) is distinct from v_abh->>k then
      raise exception 'KF ABBRUCH, nichts geaendert: abhaengige Funktion % weicht ab (md5 %, erwartet %)', k, md5(pg_get_functiondef(v_oid)), v_abh->>k; end if;
  end loop;
  -- Zustand der beiden Funktionen: beide im Ausgangszustand (arbeiten) oder beide im Zielzustand (nichts schreiben); sonst Abbruch
  for i in 1 .. 2 loop
    v_oid := to_regprocedure(v_sig[i]);
    if v_oid is null then raise exception 'KF ABBRUCH, nichts geaendert: Funktion % nicht gefunden', v_sig[i]; end if;
    v_oids := v_oids || v_oid; v_def := pg_get_functiondef(v_oid); v_md5 := v_md5 || md5(v_def);
    if md5(v_def) = v_mnach[i] then v_ziel := v_ziel + 1;
    elsif md5(v_def) = v_mvon[i] then v_start := v_start + 1;
    else raise exception 'KF ABBRUCH, nichts geaendert: % weicht ab (md5 %, erwartet % oder %)', v_sig[i], md5(v_def), v_mvon[i], v_mnach[i]; end if;
    v_x := v_def;
    if md5(v_def) = v_mvon[i] then
      for j in 1 .. cardinality(v_e_fn) loop
        continue when v_e_fn[j] <> i;
        v_n := (length(v_x) - length(replace(v_x, v_e_von[j], ''))) / length(v_e_von[j]);
        if v_n <> 1 then raise exception 'KF ABBRUCH, nichts geaendert: Ersatzstelle % in % kommt % mal vor, erwartet 1', j, v_sig[i], v_n; end if;
        v_x := replace(v_x, v_e_von[j], v_e_nach[j]);
      end loop;
      if md5(v_x) <> v_mnach[i] then raise exception 'KF ABBRUCH, nichts geaendert: neuer Text von % hat nicht den erwarteten md5 (%)', v_sig[i], md5(v_x); end if;
    end if;
    v_neu := v_neu || v_x;
  end loop;
  if v_ziel = 2 then null;
  elsif v_start = 2 then v_arbeit := true;
  else raise exception 'KF ABBRUCH, nichts geaendert: gemischter Zustand (eine Funktion alt, eine neu): md5 %', v_md5; end if;
  -- Fingerabdruck vorher: alle uebrigen Funktionen (schule, api, council), Eigenschaften der beiden Funktionen, alle Tabellen des Schemas schule
  select md5(coalesce(string_agg(p.oid::regprocedure::text || ':' || md5(pg_get_functiondef(p.oid)), '|' order by p.oid::regprocedure::text), '')) into v_fun_vor
    from pg_proc p where p.pronamespace in (select oid from pg_namespace where nspname in ('schule', 'api', 'council')) and p.prokind = 'f' and p.oid <> all(v_oids);
  select md5(string_agg(row(proowner, proacl::text, proconfig::text, prosecdef, provolatile, proparallel, prolang, prorettype::text, proargtypes::text, proisstrict, proleakproof, proretset, procost, prorows)::text, '|' order by oid))
    into v_eig_vor from pg_proc where oid = any(v_oids);
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind in ('r', 'p') order by 1 loop
    execute format('select count(*) || ''/'' || coalesce(sum(hashtextextended(x::text, 0)::numeric), 0) from schule.%I x', tab) into t;
    v_tab_vor := v_tab_vor || jsonb_build_object(tab, t);
  end loop;
  if v_arbeit then
    for i in 1 .. 2 loop execute v_neu[i]; end loop;
  end if;
  for i in 1 .. 2 loop
    v_def := pg_get_functiondef(v_oids[i]);
    if v_def is distinct from v_neu[i] or md5(v_def) <> v_mnach[i] then v_f := v_f || format('Endzustand %s: md5 %s, erwartet %s', v_sig[i], md5(v_def), v_mnach[i]); end if;
  end loop;
  select md5(coalesce(string_agg(p.oid::regprocedure::text || ':' || md5(pg_get_functiondef(p.oid)), '|' order by p.oid::regprocedure::text), '')) into v_fun_nach
    from pg_proc p where p.pronamespace in (select oid from pg_namespace where nspname in ('schule', 'api', 'council')) and p.prokind = 'f' and p.oid <> all(v_oids);
  select md5(string_agg(row(proowner, proacl::text, proconfig::text, prosecdef, provolatile, proparallel, prolang, prorettype::text, proargtypes::text, proisstrict, proleakproof, proretset, procost, prorows)::text, '|' order by oid))
    into v_eig_nach from pg_proc where oid = any(v_oids);
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind in ('r', 'p') order by 1 loop
    execute format('select count(*) || ''/'' || coalesce(sum(hashtextextended(x::text, 0)::numeric), 0) from schule.%I x', tab) into t;
    v_tab_nach := v_tab_nach || jsonb_build_object(tab, t);
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_fun_vor is distinct from v_fun_nach then v_f := v_f || 'Fingerabdruck der uebrigen Funktionen veraendert'; end if;
  if v_eig_vor is distinct from v_eig_nach then v_f := v_f || 'Eigenschaften der Funktionen (Besitzer, Rechte, Einstellungen) veraendert'; end if;
  if v_tab_vor is distinct from v_tab_nach then v_f := v_f || format('Tabellen veraendert: %s', (select string_agg(x, ', ') from jsonb_object_keys(v_tab_vor) x where v_tab_vor->x is distinct from v_tab_nach->x)); end if;
  if v_audit <> '{}'::jsonb then v_f := v_f || format('Schreibpruefung: Zeilen in schule-Tabellen mit dieser Transaktions-ID: %s', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'KF ABBRUCH, alles zurueckgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('geaendert', v_arbeit, 'schon_im_zielzustand', not v_arbeit, 'md5_vorher', to_jsonb(v_md5),
    'md5_nachher', to_jsonb(array[md5(pg_get_functiondef(v_oids[1])), md5(pg_get_functiondef(v_oids[2]))]), 'abhaengige_geprueft', (select count(*) from jsonb_object_keys(v_abh)),
    'tabellen', (select count(*) from jsonb_object_keys(v_tab_nach)), 'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden (KF Einspielen): alles zurueckgerollt, nichts geaendert. Bericht: %', v_bericht::text; end if;
  raise notice 'KF Einspielen fertig: %', v_bericht::text;
end $kf$;
