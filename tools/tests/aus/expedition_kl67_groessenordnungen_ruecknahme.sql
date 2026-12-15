-- Expedition Klasse 6 (als ENTWURF), Paket KL67: Größenordnungen (6-groessenordnungen), Rücknahme des Entwurfs. Erzeugt von tools/expedition_kl67_paket.py. Probelauf (v_probe = true, rollt ALLES zurück) oder Einspielen (v_probe = false).
-- NICHT ohne den ausdrücklichen Satz des Nutzers einspielen. Ein do-Block, eine Transaktion, kein BEGIN/COMMIT im Paket. Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe.
-- Start nur in einer frischen Transaktion (Abbruch, wenn schon eine Transaktionsnummer vergeben ist). Bindung: Ausgangszustand an md5 (Datei, Bezugs-Ids, vollständige Zeilen der übrigen Expeditionen, Funktionsstand);
-- Fingerabdruck ALLER Tabellen vor/nach, nur die Änderung dieser Operation ist ausgenommen.
do $kx$
declare
  v_probe boolean := false;
  v_key constant text := '6-groessenordnungen';
  v_alle constant text[] := array['6-pizzaabend', '6-preisschilder', '6-rezept', '6-teppichboden', '6-regentonne', '6-groessenordnungen', '6-sparbuch', '6-klassenumfrage', '7-seerosenteich', '7-fliesenornament', '7-taxi_leihrad', '7-sportfest', '7-treffpunkt'];
  v_sx constant text := '84827d20c008ce400d7f1ccfb2c28c8f'; v_sa constant text := '0c0514e0c55173fbcbc8d833abc283b5'; v_teile constant int := 5;
  v_fremd_x constant text := '24|330449a66a898dd2864c6137c3687fd1'; v_fremd_a constant text := '105|e32daa0eccdf7d2e6655e806414ca41b';
  v_f text[] := '{}'; v_xid xid; v_id bigint; v_aids bigint[]; z record; r record; tab text; cnt bigint; v_h text; v_x text; v_a text; v_zu text; v_n bigint; v_at bigint := 0;
  v_ev bigint; v_av bigint; v_fp_vor jsonb; v_fp_nach jsonb; v_sql_fp text; v_sql_x text; v_sql_a text; v_w_exp text; v_w_auf text; v_w_ang text; v_w_rs text; v_w_se text; v_bericht jsonb;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if pg_current_xact_id_if_assigned() is not null then raise exception 'KL67 ABBRUCH, nichts geändert: Die Transaktion hat schon eine Transaktionsnummer (nicht frisch gestartet oder vorher geschrieben)'; end if;
  v_xid := pg_current_xact_id()::xid;
  lock table schule.expedition, schule.aufgabe, schule.expedition_angebot in share row exclusive mode;
  -- erlaubt ist nur: diese Expedition, ihre Teile und die Angebote von Testkindern dazu (gelöscht). Alles andere muss gleich bleiben.
  v_w_exp := format('where t.schluessel <> %L', v_key);
  v_w_auf := format('where not exists (select 1 from schule.expedition x where x.id = t.expedition_id and x.schluessel = %L)', v_key);
  v_w_ang := format('where not exists (select 1 from schule.expedition x join schule.lernender l on l.id = t.lernender_id where x.id = t.expedition_id and x.schluessel = any(%L) and l.ist_test)', array[v_key]);
  v_sql_fp := format($q$select jsonb_object_agg(c.relname, (xpath('/row/c/text()', query_to_xml(format('select count(*)||%%L||coalesce(sum(hashtextextended(t::text, 0)::numeric), 0) as c from schule.%%I t %%s',
      '|', c.relname, case c.relname when 'expedition' then %L when 'aufgabe' then %L when 'expedition_angebot' then %L when 'reise_station' then %L when 'reise_station_expedition' then %L else '' end), false, true, '')))[1]::text)
      from pg_class c where c.relnamespace = 'schule'::regnamespace and c.relkind = 'r'$q$, v_w_exp, v_w_auf, v_w_ang, coalesce(v_w_rs, ''), coalesce(v_w_se, ''));
  v_sql_x := $q$select md5(concat_ws('|', titel, einleitung, klasse::text, autor, status, voraussetzungen::text)) || ':' || version from schule.expedition where id = $1$q$;
  v_sql_a := $q$select md5(string_agg(md5(concat_ws('|', teil, antworttyp, variante_gruppe, frage::text, coalesce(antworten::text, '-'), loesung::text, coalesce(tipp, '-'), coalesce(loesungsweg, '-'), reihenfolge::text, freigegeben::text, pool, punkte_max::text, thema_id::text, einheit_id::text)), ',' order by teil)) from schule.aufgabe where expedition_id = $1$q$;
  for z in select b.sig, b.m, md5(pg_get_functiondef(to_regprocedure(b.sig))) ist from jsonb_to_recordset('[{"sig":"schule.expedition_sichtbar(bigint, schule.expedition)","m":"0b18870ac9f50d3fe2e512c5c2ed02db"}]'::jsonb) b(sig text, m text) loop
    if z.ist is distinct from z.m then v_f := v_f || format('Funktion %s: Paket erwartet md5 %s, Datenbank liefert %s', z.sig, z.m, z.ist); end if;
  end loop;
  select count(*), md5(coalesce(string_agg(md5(x::text), ',' order by x.id), '')) into cnt, v_h from schule.expedition x where x.schluessel <> all(v_alle);
  if cnt::text || '|' || v_h is distinct from v_fremd_x then v_f := v_f || format('übrige Expeditionen: Paket erwartet %s, Datenbank liefert %s', v_fremd_x, cnt::text || '|' || v_h); end if;
  select count(*), md5(coalesce(string_agg(md5(a::text), ',' order by a.id), '')) into cnt, v_h
    from schule.aufgabe a where a.pool = 'expedition' and not exists (select 1 from schule.expedition x where x.id = a.expedition_id and x.schluessel = any(v_alle));
  if cnt::text || '|' || v_h is distinct from v_fremd_a then v_f := v_f || format('übrige Expedition-Teile: Paket erwartet %s, Datenbank liefert %s', v_fremd_a, cnt::text || '|' || v_h); end if;
  select id into v_id from schule.expedition where schluessel = v_key;
  if v_id is null then v_zu := 'schon_zurueck';
  else
    v_zu := 'da';
    execute v_sql_x into v_x using v_id; execute v_sql_a into v_a using v_id;
    if v_a is distinct from v_sa or v_x is distinct from v_sx || ':1' then
      v_f := v_f || format('Zustand: %s (id %s) ist nicht der eingespielte Entwurf (Kopf %s, Teile %s; erwartet %s:1, %s). Freigabe zuerst zurücknehmen oder Inhalt wurde geändert', v_key, v_id, v_x, v_a, v_sx, v_sa); end if;
    select array_agg(a.id) into v_aids from schule.aufgabe a where a.expedition_id = v_id;
    for r in select quote_ident(n.nspname) || '.' || quote_ident(cl.relname) tab, quote_ident(at.attname) col, c.confrelid = 'schule.aufgabe'::regclass ist_aufgabe, cl.relname rel
               from pg_constraint c join pg_class cl on cl.oid = c.conrelid join pg_namespace n on n.oid = cl.relnamespace join pg_attribute at on at.attrelid = c.conrelid and at.attnum = c.conkey[1]
              where c.contype = 'f' and c.confrelid in ('schule.aufgabe'::regclass, 'schule.expedition'::regclass) and c.conrelid <> 'schule.aufgabe'::regclass and cl.relname <> all(array['expedition_angebot']) loop
      execute format('select count(*) from %s t where t.%s = any($1)', r.tab, r.col) into cnt using case when r.ist_aufgabe then v_aids else array[v_id] end;
      if cnt > 0 then v_f := v_f || format('%s.%s: %s Verweise (Kind hat die Expedition begonnen oder Zeilen hängen dran)', r.rel, r.col, cnt); end if;
    end loop;
    select count(*) into cnt from schule.sterne where grund = 'expedition' and bezug = 'expedition:' || v_id;
    if cnt > 0 then v_f := v_f || format('sterne: %s Buchungen für diese Expedition', cnt); end if;
    select count(*) filter (where not l.ist_test), count(*) filter (where l.ist_test) into cnt, v_n from schule.expedition_angebot a join schule.lernender l on l.id = a.lernender_id where a.expedition_id = v_id;
    if cnt > 0 then v_f := v_f || format('expedition_angebot: %s Angebotszeilen echter Kinder (Zeitanker einer Staffelung), die Rücknahme würde sie verschieben: nichts gelöscht', cnt); end if;
    v_at := v_at + coalesce(v_n, 0);
  end if;
  if array_length(v_f, 1) > 0 then raise exception 'KL67 RÜCKNAHME ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  execute v_sql_fp into v_fp_vor;
  select count(*) into v_ev from schule.expedition; select count(*) into v_av from schule.aufgabe;
  if v_zu = 'da' then
    delete from schule.expedition_angebot where expedition_id = v_id;
    get diagnostics v_n = row_count;
    if v_n is distinct from v_at then v_f := v_f || format('%s Angebotszeilen gelöscht, erwartet %s', v_n, v_at); end if;
    delete from schule.aufgabe where expedition_id = v_id;
    get diagnostics v_n = row_count;
    if v_n is distinct from v_teile then v_f := v_f || format('%s Teile gelöscht, erwartet %s', v_n, v_teile); end if;
    delete from schule.expedition where id = v_id;
  end if;
  if exists (select 1 from schule.expedition where schluessel = v_key) or exists (select 1 from schule.aufgabe where expedition_id = v_id) then v_f := v_f || 'Expedition oder Teile noch da'; end if;
  if (select count(*) from schule.expedition) is distinct from v_ev - (case v_zu when 'da' then 1 else 0 end) or (select count(*) from schule.aufgabe) is distinct from v_av - (case v_zu when 'da' then v_teile else 0 end) then
    v_f := v_f || 'Löschmenge: gelöscht wurde nicht genau eine Expedition und ihre Teile'; end if;
  execute v_sql_fp into v_fp_nach;
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert: %s', (select string_agg(k, ', ') from (select k from jsonb_object_keys(v_fp_vor) k where v_fp_vor->k is distinct from v_fp_nach->k) q)); end if;
  if array_length(v_f, 1) > 0 then raise exception 'KL67 RÜCKNAHME ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('expedition', v_key, 'zustand_vorher', v_zu, 'teile_geloescht', case v_zu when 'da' then v_teile else 0 end, 'angebote_testkinder_geloescht', v_at, 'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden (KL67 Rücknahme %): alles zurückgerollt, nichts zurückgenommen. Bericht: %', v_key, v_bericht::text; end if;
  raise notice 'KL67 zurückgenommen: %', v_bericht::text;
end $kx$;
