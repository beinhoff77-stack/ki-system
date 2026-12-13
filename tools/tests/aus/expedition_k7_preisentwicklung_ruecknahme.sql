-- Expedition Klasse 7, Paket K7: Preisentwicklung (7-preisentwicklung), Rücknahme des Entwurfs. Erzeugt von tools/expedition_paket.py. Probelauf (v_probe = true, rollt ALLES zurück) oder Einspielen (v_probe = false).
-- NICHT ohne den ausdrücklichen Satz des Nutzers einspielen. Ein do-Block, eine Transaktion, kein BEGIN/COMMIT. Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe.
-- Bindung: Ausgangszustand an md5 (Datei, Bezugs-Ids, Bestand der übrigen Expeditionen); Fingerabdruck aller Tabellen vor/nach; Schreibprüfung über xmin. Zweiter Lauf: schreibt nichts.
do $kx$
declare
  v_probe boolean := false;
  v_key constant text := '7-preisentwicklung';
  v_drei constant text[] := array['7-spielplatz', '7-preisentwicklung', '7-pflasterplatz'];
  v_sx constant text := '0624c882c7b72636e53e953a74b2d9e8'; v_sa constant text := 'fc9b5723caa0df9951cbac0d564feeee'; v_teile constant int := 5;
  v_fremd_x constant text := '21|96d91d4fb3c904acaca10e159aeb714a'; v_fremd_a constant text := '90|a8c2fd10170d6fff70181e4afe8c6664';
  v_f text[] := '{}'; v_xid xid; v_id bigint; v_aids bigint[]; z record; tab text; cnt bigint; v_h text; v_x text; v_a text; v_zu text; v_n bigint; v_angebote bigint := 0;
  v_fp_vor jsonb; v_fp_nach jsonb; v_sql_fp text; v_sql_x text; v_sql_a text; v_w_exp text; v_w_auf text; v_w_ang text; v_bericht jsonb;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  lock table schule.expedition, schule.aufgabe, schule.expedition_angebot in share row exclusive mode;
  v_w_exp := format('where t.schluessel <> all(%L)', v_drei);
  v_w_auf := format('where not exists (select 1 from schule.expedition x where x.id = t.expedition_id and x.schluessel = any(%L))', v_drei);
  v_w_ang := format('where not exists (select 1 from schule.expedition x where x.id = t.expedition_id and x.schluessel = any(%L))', v_drei);
  v_sql_fp := format($q$select jsonb_object_agg(c.relname, (xpath('/row/c/text()', query_to_xml(format('select count(*)||%%L||coalesce(sum(hashtextextended(t::text, 0)::numeric), 0) as c from schule.%%I t %%s',
      '|', c.relname, case c.relname when 'expedition' then %L when 'aufgabe' then %L when 'expedition_angebot' then %L else '' end), false, true, '')))[1]::text)
      from pg_class c where c.relnamespace = 'schule'::regnamespace and c.relkind = 'r'$q$, v_w_exp, v_w_auf, v_w_ang);
  v_sql_x := $q$select md5(concat_ws('|', titel, einleitung, klasse::text, autor, status, voraussetzungen::text)) || ':' || version from schule.expedition where id = $1$q$;
  v_sql_a := $q$select md5(string_agg(md5(concat_ws('|', teil, antworttyp, variante_gruppe, frage::text, coalesce(antworten::text, '-'), loesung::text, coalesce(tipp, '-'), coalesce(loesungsweg, '-'), reihenfolge::text, freigegeben::text, pool, punkte_max::text, thema_id::text, einheit_id::text)), ',' order by teil)) from schule.aufgabe where expedition_id = $1$q$;
  select count(*), md5(coalesce(string_agg(schluessel || ':' || version || ':' || status, ',' order by schluessel), '')) into cnt, v_h from schule.expedition where schluessel <> all(v_drei);
  if cnt::text || '|' || v_h is distinct from v_fremd_x then v_f := v_f || format('übrige Expeditionen: Paket erwartet %s, Datenbank liefert %s', v_fremd_x, cnt::text || '|' || v_h); end if;
  select count(*), md5(coalesce(string_agg(a.id || ':' || a.expedition_id || ':' || a.teil || ':' || a.freigegeben, ',' order by a.id), '')) into cnt, v_h
    from schule.aufgabe a where a.pool = 'expedition' and not exists (select 1 from schule.expedition x where x.id = a.expedition_id and x.schluessel = any(v_drei));
  if cnt::text || '|' || v_h is distinct from v_fremd_a then v_f := v_f || format('übrige Expedition-Teile: Paket erwartet %s, Datenbank liefert %s', v_fremd_a, cnt::text || '|' || v_h); end if;
  select id into v_id from schule.expedition where schluessel = v_key;
  if v_id is null then v_zu := 'schon_zurueck';
  else
    v_zu := 'da';
    execute v_sql_x into v_x using v_id; execute v_sql_a into v_a using v_id;
    if v_a is distinct from v_sa or v_x is distinct from v_sx || ':1' then
      v_f := v_f || format('Zustand: %s (id %s) ist nicht der eingespielte Entwurf (Kopf %s, Teile %s; erwartet %s:1, %s). Freigabe zuerst zurücknehmen oder Inhalt wurde geändert', v_key, v_id, v_x, v_a, v_sx, v_sa); end if;
    select array_agg(a.id) into v_aids from schule.aufgabe a where a.expedition_id = v_id;
    for z in select quote_ident(n.nspname) || '.' || quote_ident(cl.relname) tab, quote_ident(at.attname) col, c.confrelid = 'schule.aufgabe'::regclass ist_aufgabe, cl.relname rel
               from pg_constraint c join pg_class cl on cl.oid = c.conrelid join pg_namespace n on n.oid = cl.relnamespace join pg_attribute at on at.attrelid = c.conrelid and at.attnum = c.conkey[1]
              where c.contype = 'f' and c.confrelid in ('schule.aufgabe'::regclass, 'schule.expedition'::regclass) and c.conrelid <> 'schule.aufgabe'::regclass and cl.relname <> 'expedition_angebot' loop
      execute format('select count(*) from %s t where t.%s = any($1)', z.tab, z.col) into cnt using case when z.ist_aufgabe then v_aids else array[v_id] end;
      if cnt > 0 then v_f := v_f || format('%s.%s: %s Verweise (Kind hat die Expedition begonnen oder Zeilen hängen dran)', z.rel, z.col, cnt); end if;
    end loop;
    select count(*) into cnt from schule.sterne where grund = 'expedition' and bezug = 'expedition:' || v_id;
    if cnt > 0 then v_f := v_f || format('sterne: %s Buchungen für diese Expedition', cnt); end if;
  end if;
  if array_length(v_f, 1) > 0 then raise exception 'K7 RÜCKNAHME ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  execute v_sql_fp into v_fp_vor;
  if v_zu = 'da' then
    delete from schule.expedition_angebot where expedition_id = v_id;
    get diagnostics v_angebote = row_count;
    delete from schule.aufgabe where expedition_id = v_id;
    get diagnostics v_n = row_count;
    if v_n <> v_teile then v_f := v_f || format('%s Teile gelöscht, erwartet %s', v_n, v_teile); end if;
    delete from schule.expedition where id = v_id;
  end if;
  if exists (select 1 from schule.expedition where schluessel = v_key) or exists (select 1 from schule.aufgabe where expedition_id = v_id) then v_f := v_f || 'Expedition oder Teile noch da'; end if;
  execute v_sql_fp into v_fp_nach;
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert: %s', (select string_agg(k, ', ') from (select k from jsonb_object_keys(v_fp_vor) k where v_fp_vor->k is distinct from v_fp_nach->k) q)); end if;
  if array_length(v_f, 1) > 0 then raise exception 'K7 RÜCKNAHME ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('expedition', v_key, 'zustand_vorher', v_zu, 'teile_geloescht', coalesce(v_n, 0), 'angebote_geloescht', v_angebote, 'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden (K7 Rücknahme %): alles zurückgerollt, nichts zurückgenommen. Bericht: %', v_key, v_bericht::text; end if;
  raise notice 'K7 zurückgenommen: %', v_bericht::text;
end $kx$;
