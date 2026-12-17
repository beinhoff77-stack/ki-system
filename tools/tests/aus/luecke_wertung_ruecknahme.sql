-- Luecke Wertung (Ruecknahme; mit v_probe = true Probelauf, der ALLES zurueckrollt): schule.uebung_pruefen_intern wertet nur noch Aufgaben, die das Kind regulaer bekommen kann (Ersatz einer Stelle im Funktionstext).
-- Erzeugt von tools/luecke_wertung.py; Beschreibung: inhalte/plan/luecke-wertung.md. NICHT ohne den ausdruecklichen Satz des Projektleiters einspielen.
-- Aufruf: eine frische Transaktion, ohne eigene Schreibvorgaenge davor; Pakettext in einem execute innerhalb eines do-Blocks.
-- Ruecknahme und Ruecknahme-Probe sind byte-gleich bis auf die Zeile v_probe. Stellt den alten Funktionstext md5-gleich wieder her; schon im alten Zustand = nichts zu tun.
-- Bindung: md5 des Funktionstexts (pg_get_functiondef) vor dem Lauf = 2ae0d814a2afc3cb700610bc55b11745; danach = 50cd286313bee9902a2a8437bee97dce; alles andere = Abbruch ohne Aenderung.
-- Schutz gegen Parallellauf: pg_advisory_xact_lock(hashtext('luecke_wertung_paket')) (normale Rolle genuegt, kein Superuser, keine Zeilensperre auf Systemkatalogen); Bindung an den Funktionstext (md5) vor und nach dem Ersetzen in derselben Transaktion.
do $lw$
declare
  v_probe boolean := false;
  v_oid oid; v_def text; v_neu text; v_xid xid; v_f text[] := '{}'; v_md5 text; v_arbeit boolean := false; v_n int;
  v_fun_vor text; v_fun_nach text; v_eig_vor text; v_eig_nach text; v_tab_vor jsonb := '{}'; v_tab_nach jsonb := '{}'; v_audit jsonb := '{}';
  tab text; t text; cnt bigint; v_bericht jsonb;
  c_von constant text := $lwa$  if a.pool = 'expedition' and not exists (select 1 from schule.lernender l where l.id = p_lernender and l.ist_test)
     and not (exists (select 1 from schule.expedition x where x.id = a.expedition_id and schule.expedition_zustand(p_lernender, x) is not null)
              and (exists (select 1 from schule.expedition_angebot g where g.lernender_id = p_lernender and g.expedition_id = a.expedition_id)
                   or exists (select 1 from schule.versuch v join schule.aufgabe t on t.id = v.aufgabe_id where v.lernender_id = p_lernender and t.expedition_id = a.expedition_id and v.testsitzung_id is null))) then
    -- LW: nur Expeditionen, die das Kind regulär sieht: Angebotszeile (angeboten) oder echter früherer Versuch (begonnen/geschafft = Bestandsschutz; eine Testsitzung zählt nicht); Testkonto wie bisher
    raise exception 'Diese Expedition ist noch nicht freigegeben' using errcode = 'P0001';
  end if;
  if not a.freigegeben and not exists (select 1 from schule.lernender l where l.id = p_lernender and l.ist_test)
     and not (p_daten ? 'client_id' and exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id and v.client_id = v_cid and v.testsitzung_id is null)) then
    -- LW: versteckte Aufgabe = für echte Kinder keine neue Buchung, nie; nur genau derselbe gespeicherte Versuch (Kind + Aufgabe + gleiche client_id, nicht Testsitzung) gibt unten seine gespeicherte Antwort wieder
    raise exception 'Diese Aufgabe ist noch nicht freigegeben' using errcode = 'P0001';
  end if;
$lwa$;
  c_nach constant text := $lwb$  if not a.freigegeben and not exists (select 1 from schule.einheit e where e.id = a.einheit_id and e.status in ('geprueft', 'freigegeben'))
     and not exists (select 1 from schule.lernender l where l.id = p_lernender and l.ist_test) then -- gesperrt nach dem Laden: in geprüften/freigegebenen Flügen trotzdem werten (18.11.)
    raise exception 'Diese Aufgabe ist noch nicht freigegeben' using errcode = 'P0001';
  end if;
$lwb$;
begin
  if pg_current_xact_id_if_assigned() is not null then
    raise exception 'LW ABBRUCH, nichts geaendert: Die Transaktion hat schon eine Transaktions-ID (frueher geschrieben oder verkettete Pakete). Paket allein in frischer Transaktion ausfuehren.'; end if;
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  perform pg_advisory_xact_lock(hashtext('luecke_wertung_paket'));   -- zwei Laeufe dieses Pakets nie gleichzeitig (wartet hoechstens lock_timeout); braucht keine Rechte auf Systemkataloge, vergibt keine Transaktions-ID
  v_xid := pg_current_xact_id()::xid;
  v_oid := to_regprocedure('schule.uebung_pruefen_intern(bigint, jsonb)');
  if v_oid is null then raise exception 'LW ABBRUCH, nichts geaendert: Funktion nicht gefunden'; end if;
  v_def := pg_get_functiondef(v_oid); v_md5 := md5(v_def);
  if v_md5 = '50cd286313bee9902a2a8437bee97dce' then null;   -- schon im Zielzustand: nichts schreiben
  elsif v_md5 = '2ae0d814a2afc3cb700610bc55b11745' then
    v_n := (length(v_def) - length(replace(v_def, c_von, ''))) / length(c_von);
    if v_n <> 1 then raise exception 'LW ABBRUCH, nichts geaendert: Ersatzstelle kommt % mal vor, erwartet 1', v_n; end if;
    v_neu := replace(v_def, c_von, c_nach);
    if md5(v_neu) <> '50cd286313bee9902a2a8437bee97dce' then raise exception 'LW ABBRUCH, nichts geaendert: neuer Funktionstext hat nicht den erwarteten md5 (%)', md5(v_neu); end if;
    v_arbeit := true;
  else raise exception 'LW ABBRUCH, nichts geaendert: Funktionstext weicht ab (md5 %, erwartet % oder %)', v_md5, '2ae0d814a2afc3cb700610bc55b11745', '50cd286313bee9902a2a8437bee97dce'; end if;
  -- Fingerabdruck vorher: alle uebrigen Funktionen (schule, api, council), Eigenschaften dieser Funktion, alle Tabellen des Schemas schule (Zeilenzahl + Summe der Zeilen-Hashes)
  select md5(coalesce(string_agg(p.oid::regprocedure::text || ':' || md5(pg_get_functiondef(p.oid)), '|' order by p.oid::regprocedure::text), '')) into v_fun_vor
    from pg_proc p where p.pronamespace in (select oid from pg_namespace where nspname in ('schule', 'api', 'council')) and p.prokind = 'f' and p.oid <> v_oid;
  select md5(row(proowner, proacl::text, proconfig::text, prosecdef, provolatile, proparallel, prolang, prorettype::text, proargtypes::text, proisstrict, proleakproof, proretset, procost, prorows)::text)
    into v_eig_vor from pg_proc where oid = v_oid;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind in ('r', 'p') order by 1 loop
    execute format('select count(*) || ''/'' || coalesce(sum(hashtextextended(x::text, 0)::numeric), 0) from schule.%I x', tab) into t;
    v_tab_vor := v_tab_vor || jsonb_build_object(tab, t);
  end loop;
  if v_arbeit then execute v_neu; end if;
  v_def := pg_get_functiondef(v_oid);
  if v_def is distinct from (case when v_arbeit then v_neu else v_def end) or md5(v_def) <> '50cd286313bee9902a2a8437bee97dce' then v_f := v_f || format('Endzustand: md5 des Funktionstexts %s, erwartet 50cd286313bee9902a2a8437bee97dce', md5(v_def)); end if;
  select md5(coalesce(string_agg(p.oid::regprocedure::text || ':' || md5(pg_get_functiondef(p.oid)), '|' order by p.oid::regprocedure::text), '')) into v_fun_nach
    from pg_proc p where p.pronamespace in (select oid from pg_namespace where nspname in ('schule', 'api', 'council')) and p.prokind = 'f' and p.oid <> v_oid;
  select md5(row(proowner, proacl::text, proconfig::text, prosecdef, provolatile, proparallel, prolang, prorettype::text, proargtypes::text, proisstrict, proleakproof, proretset, procost, prorows)::text)
    into v_eig_nach from pg_proc where oid = v_oid;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind in ('r', 'p') order by 1 loop
    execute format('select count(*) || ''/'' || coalesce(sum(hashtextextended(x::text, 0)::numeric), 0) from schule.%I x', tab) into t;
    v_tab_nach := v_tab_nach || jsonb_build_object(tab, t);
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_fun_vor is distinct from v_fun_nach then v_f := v_f || 'Fingerabdruck der uebrigen Funktionen veraendert'; end if;
  if v_eig_vor is distinct from v_eig_nach then v_f := v_f || 'Eigenschaften der Funktion (Besitzer, Rechte, Einstellungen) veraendert'; end if;
  if v_tab_vor is distinct from v_tab_nach then v_f := v_f || format('Tabellen veraendert: %s', (select string_agg(k, ', ') from jsonb_object_keys(v_tab_vor) k where v_tab_vor->k is distinct from v_tab_nach->k)); end if;
  if v_audit <> '{}'::jsonb then v_f := v_f || format('Schreibpruefung: Zeilen in schule-Tabellen mit dieser Transaktions-ID: %s', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'LW ABBRUCH, alles zurueckgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('geaendert', v_arbeit, 'schon_im_zielzustand', not v_arbeit, 'md5_vorher', v_md5, 'md5_nachher', md5(v_def), 'tabellen', (select count(*) from jsonb_object_keys(v_tab_nach)), 'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden (LW Ruecknahme): alles zurueckgerollt, nichts geaendert. Bericht: %', v_bericht::text; end if;
  raise notice 'LW Ruecknahme fertig: %', v_bericht::text;
end $lw$;
