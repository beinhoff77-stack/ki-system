-- Expedition Klasse 7, Paket K7: Rücknahme der Freigabe (Status freigegeben -> entwurf). Erzeugt von tools/expedition_paket.py. Probelauf (v_probe = true, rollt ALLES zurück) oder Einspielen (v_probe = false).
-- NICHT ohne den ausdrücklichen Satz des Nutzers einspielen. Ein do-Block, eine Transaktion, kein BEGIN/COMMIT. Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe.
-- Bindung: Ausgangszustand an md5 (Datei, Bezugs-Ids, vollständige Zeilen der übrigen Expeditionen, Funktionsstand); Fingerabdruck ALLER Tabellen vor/nach, nur die Änderung dieser Operation ist ausgenommen.
do $kx$
declare
  v_probe boolean := false;
  v_drei constant text[] := array['7-spielplatz', '7-preisentwicklung', '7-pflasterplatz'];
  v_t constant jsonb := '[{"key":"7-spielplatz","sx_e":"9675f9a202d483ac6501e82f70c81add","sx_f":"7d7b3edc472743b7fdb8867f7060f51c","sa":"3625a9d7a802f0a64fb221c02e9a83d8","themen":["messen.flaechen_vielecke","terme.umformen","terme.umformen_teil2"],"st":{"key":"7-spielplatz","name":"Concordia-Station","betreiber":"Frankreich und Italien","b":"-75.09978","l":"123.33220"}},{"key":"7-preisentwicklung","sx_e":"0624c882c7b72636e53e953a74b2d9e8","sx_f":"94459f5e1a2f78b31a05b3e203b21515","sa":"c661f639004319d17251e89875fe32c7","themen":["bruch.prozent","bruch.prozent_grundwert","finanzen.zinsen"],"st":{"key":"7-preisentwicklung","name":"Kunlun-Station","betreiber":"China","b":"-80.41714","l":"77.11611"}},{"key":"7-pflasterplatz","sx_e":"071ad64392e6fd374de3b20e05c5e076","sx_f":"a4171fe1d3f9a605ffd545b9f9d165f8","sa":"d57b7a51ab2a512932d9a06f7d3ab17e","themen":["bruch.prozent","geometrie.winkelsaetze","messen.flaechen_vielecke"],"st":{"key":"7-pflasterplatz","name":"Dome-Fuji-Station","betreiber":"Japan","b":"-77.31694","l":"39.70333"}}]'::jsonb;
  v_fremd_x constant text := '21|0d448da52001514e04ee2c8e8875e4c0'; v_fremd_a constant text := '90|e6f522b20895f4f4786e80a2c0a1c845';
  v_f text[] := '{}'; v_xid xid; v_id bigint; v_aids bigint[]; v_ids bigint[] := '{}'; v_aend text[] := '{}'; z record; r record; tab text; cnt bigint; v_h text; v_x text; v_a text; v_n bigint := 0; v_neu int := 0;
  v_at bigint := 0; v_k0 text; v_k1 text; v_fp_vor jsonb; v_fp_nach jsonb; v_sql_fp text; v_sql_x text; v_sql_a text; v_w_exp text; v_w_auf text; v_w_ang text; v_w_rs text; v_w_se text; v_audit jsonb := '{}'; v_bericht jsonb;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  lock table schule.expedition, schule.aufgabe, schule.expedition_angebot in share row exclusive mode;
  v_sql_x := $q$select md5(concat_ws('|', titel, einleitung, klasse::text, autor, status, voraussetzungen::text)) || ':' || version from schule.expedition where id = $1$q$;
  v_sql_a := $q$select md5(string_agg(md5(concat_ws('|', teil, antworttyp, variante_gruppe, frage::text, coalesce(antworten::text, '-'), loesung::text, coalesce(tipp, '-'), coalesce(loesungsweg, '-'), reihenfolge::text, freigegeben::text, pool, punkte_max::text, thema_id::text, einheit_id::text)), ',' order by teil)) from schule.aufgabe where expedition_id = $1$q$;
  for z in select b.sig, b.m, md5(pg_get_functiondef(to_regprocedure(b.sig))) ist from jsonb_to_recordset('[{"sig":"schule.expedition_sichtbar(bigint, schule.expedition)","m":"0b18870ac9f50d3fe2e512c5c2ed02db"},{"sig":"schule.expedition_voraussetzungen_ok(bigint, schule.expedition)","m":"fa925b82cd798e1121d98bde982a39a4"},{"sig":"schule.expedition_zustand(bigint, schule.expedition)","m":"9411b5b3b625d1e475fd192a78d9f5b9"}]'::jsonb) b(sig text, m text) loop
    if z.ist is distinct from z.m then v_f := v_f || format('Funktion %s: Paket erwartet md5 %s, Datenbank liefert %s', z.sig, z.m, z.ist); end if;
  end loop;
  for z in select x->>'key' k, x->>'sx_e' sx_e, x->>'sx_f' sx_f, x->>'sa' sa from jsonb_array_elements(v_t) x order by 1 loop
    select id into v_id from schule.expedition where schluessel = z.k;
    if v_id is null then v_f := v_f || format('%s: Expedition fehlt', z.k); continue; end if;
    execute v_sql_x into v_x using v_id; execute v_sql_a into v_a using v_id;
    if v_a is distinct from z.sa then v_f := v_f || format('%s: Teile weichen ab', z.k); end if;
    if v_x = z.sx_f || ':1' then v_ids := v_ids || v_id; v_aend := v_aend || z.k; v_neu := v_neu + 1;
    select array_agg(a.id) into v_aids from schule.aufgabe a where a.expedition_id = v_id;
    for r in select quote_ident(n.nspname) || '.' || quote_ident(cl.relname) tab, quote_ident(at.attname) col, c.confrelid = 'schule.aufgabe'::regclass ist_aufgabe, cl.relname rel
               from pg_constraint c join pg_class cl on cl.oid = c.conrelid join pg_namespace n on n.oid = cl.relnamespace join pg_attribute at on at.attrelid = c.conrelid and at.attnum = c.conkey[1]
              where c.contype = 'f' and c.confrelid in ('schule.aufgabe'::regclass, 'schule.expedition'::regclass) and c.conrelid <> 'schule.aufgabe'::regclass and cl.relname <> all(array['expedition_angebot', 'reise_station_expedition']) loop
      execute format('select count(*) from %s t where t.%s = any($1)', r.tab, r.col) into cnt using case when r.ist_aufgabe then v_aids else array[v_id] end;
      if cnt > 0 then v_f := v_f || format('%s.%s: %s Verweise (Kind hat die Expedition begonnen oder Zeilen hängen dran)', r.rel, r.col, cnt); end if;
    end loop;
    select count(*) into cnt from schule.sterne where grund = 'expedition' and bezug = 'expedition:' || v_id;
    if cnt > 0 then v_f := v_f || format('sterne: %s Buchungen für diese Expedition', cnt); end if;
    select count(*) filter (where not l.ist_test), count(*) filter (where l.ist_test) into cnt, v_n from schule.expedition_angebot a join schule.lernender l on l.id = a.lernender_id where a.expedition_id = v_id;
    if cnt > 0 then v_f := v_f || format('expedition_angebot: %s Angebotszeilen echter Kinder (Zeitanker einer Staffelung), die Rücknahme würde sie verschieben: nichts gelöscht', cnt); end if;
    v_at := v_at + coalesce(v_n, 0);
    elsif v_x is distinct from z.sx_e || ':1' then v_f := v_f || format('%s: Kopf weicht ab (%s)', z.k, v_x); end if;
  end loop;
  select count(*), md5(coalesce(string_agg(md5(x::text), ',' order by x.id), '')) into cnt, v_h from schule.expedition x where x.schluessel <> all(v_drei);
  if cnt::text || '|' || v_h is distinct from v_fremd_x then v_f := v_f || format('übrige Expeditionen: Paket erwartet %s, Datenbank liefert %s', v_fremd_x, cnt::text || '|' || v_h); end if;
  select count(*), md5(coalesce(string_agg(md5(a::text), ',' order by a.id), '')) into cnt, v_h
    from schule.aufgabe a where a.pool = 'expedition' and not exists (select 1 from schule.expedition x where x.id = a.expedition_id and x.schluessel = any(v_drei));
  if cnt::text || '|' || v_h is distinct from v_fremd_a then v_f := v_f || format('übrige Expedition-Teile: Paket erwartet %s, Datenbank liefert %s', v_fremd_a, cnt::text || '|' || v_h); end if;
  if array_length(v_f, 1) > 0 then raise exception 'K7 FREIGABE-RÜCKNAHME ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  -- erlaubt ist nur: die Spalte status (freigegeben -> entwurf) und die Angebote von Testkindern zu diesen Expeditionen (gelöscht)
  v_w_exp := format('where t.schluessel <> all(%L)', v_aend);
  v_w_auf := '';
  v_w_ang := format('where not exists (select 1 from schule.expedition x join schule.lernender l on l.id = t.lernender_id where x.id = t.expedition_id and x.schluessel = any(%L) and l.ist_test)', v_aend);
  v_sql_fp := format($q$select jsonb_object_agg(c.relname, (xpath('/row/c/text()', query_to_xml(format('select count(*)||%%L||coalesce(sum(hashtextextended(t::text, 0)::numeric), 0) as c from schule.%%I t %%s',
      '|', c.relname, case c.relname when 'expedition' then %L when 'aufgabe' then %L when 'expedition_angebot' then %L when 'reise_station' then %L when 'reise_station_expedition' then %L else '' end), false, true, '')))[1]::text)
      from pg_class c where c.relnamespace = 'schule'::regnamespace and c.relkind = 'r'$q$, v_w_exp, v_w_auf, v_w_ang, coalesce(v_w_rs, ''), coalesce(v_w_se, ''));
  select md5(coalesce(string_agg(md5((to_jsonb(x) - 'status')::text), ',' order by x.id), '')) into v_k0 from schule.expedition x where x.id = any(v_ids);
  execute v_sql_fp into v_fp_vor;
  if v_neu > 0 then
    delete from schule.expedition_angebot where expedition_id = any(v_ids);
    get diagnostics v_n = row_count;
    if v_n is distinct from v_at then v_f := v_f || format('%s Angebotszeilen gelöscht, erwartet %s', v_n, v_at); end if;
    update schule.expedition set status = 'entwurf' where id = any(v_ids) and status = 'freigegeben';
    get diagnostics v_n = row_count;
    if v_n is distinct from v_neu then v_f := v_f || format('%s Zeilen zurückgesetzt, erwartet %s', v_n, v_neu); end if;
  end if;
  select md5(coalesce(string_agg(md5((to_jsonb(x) - 'status')::text), ',' order by x.id), '')) into v_k1 from schule.expedition x where x.id = any(v_ids);
  if v_k0 is distinct from v_k1 then v_f := v_f || 'Köpfe: außer status hat sich eine Spalte geändert'; end if;
  for z in select x->>'key' k, x->>'sx_e' sx_e from jsonb_array_elements(v_t) x loop
    execute v_sql_x into v_x using (select id from schule.expedition where schluessel = z.k);
    if v_x is distinct from z.sx_e || ':1' then v_f := v_f || format('%s: Endzustand Kopf %s, erwartet %s:1', z.k, v_x, z.sx_e); end if;
  end loop;
  execute v_sql_fp into v_fp_nach;
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert: %s', (select string_agg(k, ', ') from (select k from jsonb_object_keys(v_fp_vor) k where v_fp_vor->k is distinct from v_fp_nach->k) q)); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_audit is distinct from (case when v_neu > 0 then jsonb_build_object('expedition', v_neu) else '{}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s (erwartet nur expedition: %s Zeilen)', v_audit, v_neu); end if;
  if array_length(v_f, 1) > 0 then raise exception 'K7 FREIGABE-RÜCKNAHME ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zurueckgesetzt', v_neu, 'angebote_testkinder_geloescht', v_at, 'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden (K7 Freigabe-Rücknahme): alles zurückgerollt, nichts zurückgesetzt. Bericht: %', v_bericht::text; end if;
  raise notice 'K7 Freigabe zurückgenommen: %', v_bericht::text;
end $kx$;
