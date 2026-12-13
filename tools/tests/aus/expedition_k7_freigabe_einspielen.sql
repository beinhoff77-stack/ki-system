-- Expedition Klasse 7, Paket K7: Freigabe (Status entwurf -> freigegeben). Erzeugt von tools/expedition_paket.py. Probelauf (v_probe = true, rollt ALLES zurück) oder Einspielen (v_probe = false).
-- NICHT ohne den ausdrücklichen Satz des Nutzers einspielen. Ein do-Block, eine Transaktion, kein BEGIN/COMMIT. Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe.
-- Bindung: Ausgangszustand an md5 (Datei, Bezugs-Ids, Bestand der übrigen Expeditionen); Fingerabdruck aller Tabellen vor/nach; Schreibprüfung über xmin. Zweiter Lauf: schreibt nichts.
do $kx$
declare
  v_probe boolean := false;
  v_drei constant text[] := array['7-spielplatz', '7-preisentwicklung', '7-pflasterplatz'];
  v_t constant jsonb := '[{"key":"7-spielplatz","sx_e":"3543361dc0021fd98fc103b6c240312e","sx_f":"36245527a1903b9d109471183ce16cca","sa":"e8fbbbf96f4caa08e4f14cd24b724d49","themen":["messen.flaechen_vielecke","terme.umformen","terme.umformen_teil2"]},{"key":"7-preisentwicklung","sx_e":"0624c882c7b72636e53e953a74b2d9e8","sx_f":"94459f5e1a2f78b31a05b3e203b21515","sa":"fc9b5723caa0df9951cbac0d564feeee","themen":["bruch.prozent","bruch.prozent_grundwert","finanzen.zinsen"]},{"key":"7-pflasterplatz","sx_e":"071ad64392e6fd374de3b20e05c5e076","sx_f":"a4171fe1d3f9a605ffd545b9f9d165f8","sa":"39c45bff7955192108fb6c5e63a13d4c","themen":["bruch.prozent","geometrie.winkelsaetze","messen.flaechen_vielecke"]}]'::jsonb;
  v_fremd_x constant text := '21|96d91d4fb3c904acaca10e159aeb714a'; v_fremd_a constant text := '90|a8c2fd10170d6fff70181e4afe8c6664';
  v_f text[] := '{}'; v_xid xid; v_id bigint; v_ids bigint[] := '{}'; z record; tab text; cnt bigint; v_h text; v_x text; v_a text; v_zu text; v_n bigint := 0;
  v_fp_vor jsonb; v_fp_nach jsonb; v_sql_fp text; v_sql_x text; v_sql_a text; v_w_exp text; v_w_auf text; v_w_ang text; v_audit jsonb := '{}'; v_bericht jsonb := '[]'; v_neu int := 0;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  lock table schule.expedition, schule.aufgabe in share row exclusive mode;
  v_w_exp := format('where t.schluessel <> all(%L)', v_drei);
  v_w_auf := format('where not exists (select 1 from schule.expedition x where x.id = t.expedition_id and x.schluessel = any(%L))', v_drei);
  v_w_ang := format('where not exists (select 1 from schule.expedition x where x.id = t.expedition_id and x.schluessel = any(%L))', v_drei);
  v_sql_fp := format($q$select jsonb_object_agg(c.relname, (xpath('/row/c/text()', query_to_xml(format('select count(*)||%%L||coalesce(sum(hashtextextended(t::text, 0)::numeric), 0) as c from schule.%%I t %%s',
      '|', c.relname, case c.relname when 'expedition' then %L when 'aufgabe' then %L when 'expedition_angebot' then %L else '' end), false, true, '')))[1]::text)
      from pg_class c where c.relnamespace = 'schule'::regnamespace and c.relkind = 'r'$q$, v_w_exp, v_w_auf, v_w_ang);
  v_sql_x := $q$select md5(concat_ws('|', titel, einleitung, klasse::text, autor, status, voraussetzungen::text)) || ':' || version from schule.expedition where id = $1$q$;
  v_sql_a := $q$select md5(string_agg(md5(concat_ws('|', teil, antworttyp, variante_gruppe, frage::text, coalesce(antworten::text, '-'), loesung::text, coalesce(tipp, '-'), coalesce(loesungsweg, '-'), reihenfolge::text, freigegeben::text, pool, punkte_max::text, thema_id::text, einheit_id::text)), ',' order by teil)) from schule.aufgabe where expedition_id = $1$q$;
  -- Bindung: die drei Entwürfe sind genau die eingespielten (Kopf- und Teile-Hash), die Bezugs-Einheiten freigegeben, die übrigen Expeditionen wie erwartet
  for z in select x->>'key' k, x->>'sx_e' sx_e, x->>'sx_f' sx_f, x->>'sa' sa, x->'themen' themen from jsonb_array_elements(v_t) x order by 1 loop
    select id into v_id from schule.expedition where schluessel = z.k;
    if v_id is null then v_f := v_f || format('%s: Expedition fehlt (zuerst das Einspiel-Paket)', z.k); continue; end if;
    execute v_sql_x into v_x using v_id; execute v_sql_a into v_a using v_id;
    if v_a is distinct from z.sa then v_f := v_f || format('%s: Teile weichen ab (Teile %s, erwartet %s)', z.k, v_a, z.sa); end if;
    if v_x = z.sx_e || ':1' then v_ids := v_ids || v_id; v_neu := v_neu + 1;
    elsif v_x is distinct from z.sx_f || ':1' then v_f := v_f || format('%s: Kopf weicht ab (%s, erwartet %s:1 oder %s:1)', z.k, v_x, z.sx_e, z.sx_f); end if;
    for tab in select jsonb_array_elements_text(z.themen) loop
      if not exists (select 1 from schule.einheit e join schule.thema th on th.id = e.thema_id where th.schluessel = tab and e.status = 'freigegeben') then
        v_f := v_f || format('%s: Bezug-Thema %s hat keine freigegebene Einheit', z.k, tab); end if;
    end loop;
  end loop;
  select count(*), md5(coalesce(string_agg(schluessel || ':' || version || ':' || status, ',' order by schluessel), '')) into cnt, v_h from schule.expedition where schluessel <> all(v_drei);
  if cnt::text || '|' || v_h is distinct from v_fremd_x then v_f := v_f || format('übrige Expeditionen: Paket erwartet %s, Datenbank liefert %s', v_fremd_x, cnt::text || '|' || v_h); end if;
  select count(*), md5(coalesce(string_agg(a.id || ':' || a.expedition_id || ':' || a.teil || ':' || a.freigegeben, ',' order by a.id), '')) into cnt, v_h
    from schule.aufgabe a where a.pool = 'expedition' and not exists (select 1 from schule.expedition x where x.id = a.expedition_id and x.schluessel = any(v_drei));
  if cnt::text || '|' || v_h is distinct from v_fremd_a then v_f := v_f || format('übrige Expedition-Teile: Paket erwartet %s, Datenbank liefert %s', v_fremd_a, cnt::text || '|' || v_h); end if;
  if array_length(v_f, 1) > 0 then raise exception 'K7 FREIGABE ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  execute v_sql_fp into v_fp_vor;
  if v_neu > 0 then
    update schule.expedition set status = 'freigegeben' where id = any(v_ids) and status = 'entwurf';
    get diagnostics v_n = row_count;
    if v_n <> v_neu then v_f := v_f || format('%s Zeilen freigegeben, erwartet %s', v_n, v_neu); end if;
  end if;
  for z in select x->>'key' k, x->>'sx_f' sx_f from jsonb_array_elements(v_t) x loop
    select id into v_id from schule.expedition where schluessel = z.k;
    execute v_sql_x into v_x using v_id;
    if v_x is distinct from z.sx_f || ':1' then v_f := v_f || format('%s: Endzustand Kopf %s, erwartet %s:1', z.k, v_x, z.sx_f); end if;
    v_bericht := v_bericht || jsonb_build_array(jsonb_build_object('expedition', z.k, 'status', (select status from schule.expedition where id = v_id),
      'kinder_ohne_test_sofort_angeboten', (select count(*) from schule.lernender l, schule.expedition x where x.id = v_id and not l.ist_test and l.aktiv and schule.expedition_zustand(l.id, x) = 'angeboten'),
      'testkinder_angeboten', (select count(*) from schule.lernender l, schule.expedition x where x.id = v_id and l.ist_test and schule.expedition_zustand(l.id, x) = 'angeboten')));
  end loop;
  execute v_sql_fp into v_fp_nach;
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert: %s', (select string_agg(k, ', ') from (select k from jsonb_object_keys(v_fp_vor) k where v_fp_vor->k is distinct from v_fp_nach->k) q)); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_audit is distinct from (case when v_neu > 0 then jsonb_build_object('expedition', v_neu) else '{}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s (erwartet nur expedition: %s Zeilen)', v_audit, v_neu); end if;
  if array_length(v_f, 1) > 0 then raise exception 'K7 FREIGABE ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  if v_probe then raise exception 'PROBELAUF bestanden (K7 Freigabe): alles zurückgerollt, nichts freigegeben. Neu freizugeben: %. Bericht: %', v_neu, v_bericht::text; end if;
  raise notice 'K7 freigegeben (%): %', v_neu, v_bericht::text;
end $kx$;
