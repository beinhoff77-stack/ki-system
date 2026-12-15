-- Expeditionen Klasse 6 und 7 (13 neue), Paket KL67: Rücknahme der Freigabe (Status freigegeben -> entwurf). Erzeugt von tools/expedition_kl67_paket.py. Probelauf (v_probe = true, rollt ALLES zurück) oder Einspielen (v_probe = false).
-- NICHT ohne den ausdrücklichen Satz des Nutzers einspielen. Ein do-Block, eine Transaktion, kein BEGIN/COMMIT im Paket. Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe.
-- Start nur in einer frischen Transaktion (Abbruch, wenn schon eine Transaktionsnummer vergeben ist). Bindung: Ausgangszustand an md5 (die 13 Entwürfe, Bezugs-Ids, vollständige Zeilen der übrigen
-- Expeditionen, Stationen und Zuordnungen, Funktionsstand); Fingerabdruck ALLER Tabellen vor/nach, nur die Änderung dieser Operation ist ausgenommen.
do $kx$
declare
  v_probe boolean := false;
  v_alle constant text[] := array['6-pizzaabend', '6-preisschilder', '6-rezept', '6-teppichboden', '6-regentonne', '6-groessenordnungen', '6-sparbuch', '6-klassenumfrage', '7-seerosenteich', '7-fliesenornament', '7-taxi_leihrad', '7-sportfest', '7-treffpunkt'];
  v_t constant jsonb := '[{"key":"6-pizzaabend","sx_e":"eb6104c1ed529d5602a1cfce9f7d45a7","sx_f":"9eab1674cd9acb2830eddedf8a8b521e","sa":"93700cca9c788840f9531481ce86d8e8"},{"key":"6-preisschilder","sx_e":"bb03a2d2b7f8e0b88ee919b8ffb4ccaa","sx_f":"657b283dd461f506332595ba311d7ae2","sa":"0b60db106cceff5ccb9a9d772948ad49"},{"key":"6-rezept","sx_e":"69bd51537e2676e6567677cfdd11b603","sx_f":"0a47d6bd3e4cc05624c62e5a0f382de3","sa":"5ce2560cbbec8900acd8252458074931"},{"key":"6-teppichboden","sx_e":"8c7e6854fe7850fc64d75e358cdafd62","sx_f":"5fa258bdeb1e46fee657bbb3d769c855","sa":"049b5b58b8eda91c0c8b90aa3484ee15"},{"key":"6-regentonne","sx_e":"abad71931b5da89e2ebaf479cbf71a07","sx_f":"93185d8cd42a57272507767d31262001","sa":"e15c154045b7c5983d234bae8c3ec384"},{"key":"6-groessenordnungen","sx_e":"84827d20c008ce400d7f1ccfb2c28c8f","sx_f":"05d13d42cd6c29d6f22aad51927ef3eb","sa":"0c0514e0c55173fbcbc8d833abc283b5"},{"key":"6-sparbuch","sx_e":"c111f94e2db237f685f3ab7607768726","sx_f":"a235ae66f629709c55723a672c48f241","sa":"9bec81958e0f77011db873b5677b03be"},{"key":"6-klassenumfrage","sx_e":"1857546d84e210861389940a3a80fb22","sx_f":"8b76783575a9cec06cd4dee2609c93ff","sa":"cc9c04a41c6a328c04483d86d721c46e"},{"key":"7-seerosenteich","sx_e":"b4f5d22b47875422eb26552200a7c218","sx_f":"f673ce4dad19f95620f0eaa6b11f3b78","sa":"78011a7647cce361b221b25c8d177157"},{"key":"7-fliesenornament","sx_e":"9efffa07c9ee50e765aa92895f07d54a","sx_f":"0e8a278fec11e02b404bb9f80302d845","sa":"9bfdb1c259eb69dacdf8c7a7e5f317ff"},{"key":"7-taxi_leihrad","sx_e":"b59cc5056421a5b0d7921ce6ccc2df13","sx_f":"9d77cb6d05fd777f1636710feadaa7f4","sa":"44af929854450abe0b8a99409bf1416d"},{"key":"7-sportfest","sx_e":"d7f04ba3127c3172d4002fea7c9dff7e","sx_f":"3841a2145d7cd05c6ef5d4986c688ccd","sa":"3062f660e4b6b0762960d0b1d3bd7297"},{"key":"7-treffpunkt","sx_e":"8f7b1d6da79c5f17ceb667b4b2ca08da","sx_f":"580edb3adf3c56d50c8b6e983784c883","sa":"e59229eb3fcdfca72bf6060181ef63f3"}]'::jsonb;
  v_fremd_x constant text := '24|330449a66a898dd2864c6137c3687fd1'; v_fremd_a constant text := '105|e32daa0eccdf7d2e6655e806414ca41b';
  v_f text[] := '{}'; v_xid xid; v_id bigint; v_aids bigint[]; v_ids bigint[] := '{}'; v_aend text[] := '{}'; z record; r record; tab text; cnt bigint; v_h text; v_x text; v_a text; v_n bigint := 0; v_neu int := 0;
  v_at bigint := 0; v_k0 text; v_k1 text; v_fp_vor jsonb; v_fp_nach jsonb; v_sql_fp text; v_sql_x text; v_sql_a text; v_w_exp text; v_w_auf text; v_w_ang text; v_w_rs text; v_w_se text; v_audit jsonb := '{}'; v_bericht jsonb;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if pg_current_xact_id_if_assigned() is not null then raise exception 'KL67 ABBRUCH, nichts geändert: Die Transaktion hat schon eine Transaktionsnummer (nicht frisch gestartet oder vorher geschrieben)'; end if;
  v_xid := pg_current_xact_id()::xid;
  lock table schule.expedition, schule.aufgabe, schule.expedition_angebot in share row exclusive mode;
  v_sql_x := $q$select md5(concat_ws('|', titel, einleitung, klasse::text, autor, status, voraussetzungen::text)) || ':' || version from schule.expedition where id = $1$q$;
  v_sql_a := $q$select md5(string_agg(md5(concat_ws('|', teil, antworttyp, variante_gruppe, frage::text, coalesce(antworten::text, '-'), loesung::text, coalesce(tipp, '-'), coalesce(loesungsweg, '-'), reihenfolge::text, freigegeben::text, pool, punkte_max::text, thema_id::text, einheit_id::text)), ',' order by teil)) from schule.aufgabe where expedition_id = $1$q$;
  for z in select b.sig, b.m, md5(pg_get_functiondef(to_regprocedure(b.sig))) ist from jsonb_to_recordset('[{"sig":"schule.expedition_sichtbar(bigint, schule.expedition)","m":"0b18870ac9f50d3fe2e512c5c2ed02db"},{"sig":"schule.expedition_voraussetzungen_ok(bigint, schule.expedition)","m":"fa925b82cd798e1121d98bde982a39a4"},{"sig":"schule.expedition_zustand(bigint, schule.expedition)","m":"896b52f1480397fb59a60eded66f6b43"}]'::jsonb) b(sig text, m text) loop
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
  select count(*), md5(coalesce(string_agg(md5(x::text), ',' order by x.id), '')) into cnt, v_h from schule.expedition x where x.schluessel <> all(v_alle);
  if cnt::text || '|' || v_h is distinct from v_fremd_x then v_f := v_f || format('übrige Expeditionen: Paket erwartet %s, Datenbank liefert %s', v_fremd_x, cnt::text || '|' || v_h); end if;
  select count(*), md5(coalesce(string_agg(md5(a::text), ',' order by a.id), '')) into cnt, v_h
    from schule.aufgabe a where a.pool = 'expedition' and not exists (select 1 from schule.expedition x where x.id = a.expedition_id and x.schluessel = any(v_alle));
  if cnt::text || '|' || v_h is distinct from v_fremd_a then v_f := v_f || format('übrige Expedition-Teile: Paket erwartet %s, Datenbank liefert %s', v_fremd_a, cnt::text || '|' || v_h); end if;
  if array_length(v_f, 1) > 0 then raise exception 'KL67 FREIGABE-RÜCKNAHME ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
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
  if array_length(v_f, 1) > 0 then raise exception 'KL67 FREIGABE-RÜCKNAHME ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zurueckgesetzt', v_neu, 'angebote_testkinder_geloescht', v_at, 'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden (KL67 Freigabe-Rücknahme): alles zurückgerollt, nichts zurückgesetzt. Bericht: %', v_bericht::text; end if;
  raise notice 'KL67 Freigabe zurückgenommen: %', v_bericht::text;
end $kx$;
