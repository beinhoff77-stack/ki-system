-- WDH-LESE (Ruecknahme; mit v_probe = true Probelauf, der ALLES zurueckrollt): schule.wdh_aufgabe_waehlen gibt eine gespeicherte Nachpruef-Aufgabe nur noch zurueck, solange sie regulaer zulaessig ist (Ersatz einer Stelle im Funktionstext).
-- Erzeugt von tools/wdh_lese.py; Beschreibung: tools/tests/wdh_lese_test.py. NICHT ohne den ausdruecklichen Satz des Projektleiters einspielen.
-- Aufruf: eine frische Transaktion, ohne eigene Schreibvorgaenge davor; Pakettext in einem execute innerhalb eines do-Blocks.
-- Ruecknahme und Ruecknahme-Probe sind byte-gleich bis auf die Zeile v_probe. Stellt den alten Funktionstext md5-gleich wieder her; schon im alten Zustand = nichts zu tun.
-- Bindung: md5 des Funktionstexts (pg_get_functiondef) vor dem Lauf = 2c3d5198dfbd724c06d0349a22a01689; danach = 6f05ce96588bc75d510da94275a4df8b; alles andere = Abbruch ohne Aenderung.
-- Schutz gegen Parallellauf: pg_advisory_xact_lock(hashtext('wdh_lese_paket')) (normale Rolle genuegt, kein Superuser, keine Zeilensperre auf Systemkatalogen); Bindung an den Funktionstext (md5) vor und nach dem Ersetzen in derselben Transaktion.
do $wl$
declare
  v_probe boolean := false;
  v_oid oid; v_def text; v_neu text; v_xid xid; v_f text[] := '{}'; v_md5 text; v_arbeit boolean := false; v_n int;
  v_fun_vor text; v_fun_nach text; v_eig_vor text; v_eig_nach text; v_tab_vor jsonb := '{}'; v_tab_nach jsonb := '{}'; v_audit jsonb := '{}';
  tab text; t text; cnt bigint; v_bericht jsonb;
  c_von constant text := $wla$     and r.lernender_id = p_l and r.tag = schule.heute_tag(p_l) and r.einheit_id = p_e and r.lernziel = p_lz
     and exists (select 1 from schule.aufgabe a where a.id = r.np_aufgabe_id and schule.aufgabe_zaehlt(a) and a.einheit_id = p_e and a.variante_gruppe = p_lz and a.pool = 'uebung' and a.freigegeben);
     -- WL: die gespeicherte Karte nur, solange sie regulär zulässig ist (dieselben Bedingungen wie wdh_aufgabe_waehlen_np0); sonst Rückfall unten, ohne Treffer null = heute keine Aufgabe
$wla$;
  c_nach constant text := $wlb$     and r.lernender_id = p_l and r.tag = schule.heute_tag(p_l) and r.einheit_id = p_e and r.lernziel = p_lz;
$wlb$;
begin
  if pg_current_xact_id_if_assigned() is not null then
    raise exception 'WL ABBRUCH, nichts geaendert: Die Transaktion hat schon eine Transaktions-ID (frueher geschrieben oder verkettete Pakete). Paket allein in frischer Transaktion ausfuehren.'; end if;
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  perform pg_advisory_xact_lock(hashtext('wdh_lese_paket'));   -- zwei Laeufe dieses Pakets nie gleichzeitig (wartet hoechstens lock_timeout); braucht keine Rechte auf Systemkataloge, vergibt keine Transaktions-ID
  v_xid := pg_current_xact_id()::xid;
  v_oid := to_regprocedure('schule.wdh_aufgabe_waehlen(bigint, bigint, text, boolean)');
  if v_oid is null then raise exception 'WL ABBRUCH, nichts geaendert: Funktion nicht gefunden'; end if;
  v_def := pg_get_functiondef(v_oid); v_md5 := md5(v_def);
  if v_md5 = '6f05ce96588bc75d510da94275a4df8b' then null;   -- schon im Zielzustand: nichts schreiben
  elsif v_md5 = '2c3d5198dfbd724c06d0349a22a01689' then
    v_n := (length(v_def) - length(replace(v_def, c_von, ''))) / length(c_von);
    if v_n <> 1 then raise exception 'WL ABBRUCH, nichts geaendert: Ersatzstelle kommt % mal vor, erwartet 1', v_n; end if;
    v_neu := replace(v_def, c_von, c_nach);
    if md5(v_neu) <> '6f05ce96588bc75d510da94275a4df8b' then raise exception 'WL ABBRUCH, nichts geaendert: neuer Funktionstext hat nicht den erwarteten md5 (%)', md5(v_neu); end if;
    v_arbeit := true;
  else raise exception 'WL ABBRUCH, nichts geaendert: Funktionstext weicht ab (md5 %, erwartet % oder %)', v_md5, '2c3d5198dfbd724c06d0349a22a01689', '6f05ce96588bc75d510da94275a4df8b'; end if;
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
  if v_def is distinct from (case when v_arbeit then v_neu else v_def end) or md5(v_def) <> '6f05ce96588bc75d510da94275a4df8b' then v_f := v_f || format('Endzustand: md5 des Funktionstexts %s, erwartet 6f05ce96588bc75d510da94275a4df8b', md5(v_def)); end if;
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
  if array_length(v_f, 1) > 0 then raise exception 'WL ABBRUCH, alles zurueckgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('geaendert', v_arbeit, 'schon_im_zielzustand', not v_arbeit, 'md5_vorher', v_md5, 'md5_nachher', md5(v_def), 'tabellen', (select count(*) from jsonb_object_keys(v_tab_nach)), 'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden (WL Ruecknahme): alles zurueckgerollt, nichts geaendert. Bericht: %', v_bericht::text; end if;
  raise notice 'WL Ruecknahme fertig: %', v_bericht::text;
end $wl$;
