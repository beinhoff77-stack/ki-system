-- Expedition Klasse 6 (als ENTWURF), Paket KL67: Teppichboden (6-teppichboden), einspielen als Entwurf. Erzeugt von tools/expedition_kl67_paket.py. Probelauf (v_probe = true, rollt ALLES zurück) oder Einspielen (v_probe = false).
-- NICHT ohne den ausdrücklichen Satz des Nutzers einspielen. Ein do-Block, eine Transaktion, kein BEGIN/COMMIT im Paket. Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe.
-- Start nur in einer frischen Transaktion (Abbruch, wenn schon eine Transaktionsnummer vergeben ist). Bindung: Ausgangszustand an md5 (Datei, Bezugs-Ids, vollständige Zeilen der übrigen Expeditionen, Funktionsstand);
-- Fingerabdruck ALLER Tabellen vor/nach, nur die Änderung dieser Operation ist ausgenommen.
do $kx$
declare
  v_probe boolean := false;
  v_key constant text := '6-teppichboden';
  v_alle constant text[] := array['6-pizzaabend', '6-preisschilder', '6-rezept', '6-teppichboden', '6-regentonne', '6-groessenordnungen', '6-sparbuch', '6-klassenumfrage', '7-seerosenteich', '7-fliesenornament', '7-taxi_leihrad', '7-sportfest', '7-treffpunkt'];
  v_m_json constant text := 'fa2a740088e2b3e18a9fe4e9d3b9b1f9';
  v_e_sx constant text := '8c7e6854fe7850fc64d75e358cdafd62'; v_e_sa constant text := '049b5b58b8eda91c0c8b90aa3484ee15';
  v_fremd_x constant text := '24|330449a66a898dd2864c6137c3687fd1'; v_fremd_a constant text := '105|e32daa0eccdf7d2e6655e806414ca41b';
  v_bez constant jsonb := '[{"sch":"bruch.rechnen","thema_id":23,"einheit_id":12},{"sch":"messen.flaechen","thema_id":50,"einheit_id":51},{"sch":"messen.flaechen_vielecke","thema_id":99,"einheit_id":93}]'::jsonb;
  v_json constant jsonb := $kj${"schluessel":"6-teppichboden","klasse":{"gym_by":6},"titel":"Teppichboden","autor":"Claude (Auftrag Expeditionen Klasse 6 und 7)","einleitung":"Dein Zimmer bekommt einen neuen Teppichboden. Es ist ein Rechteck mit einem trapezförmigen Erker, und ein Einbauschrank steht fest im Raum. Du berechnest die Fläche, die wirklich belegt wird, und den Preis.","voraussetzungen":[{"thema_schluessel":"messen.flaechen_vielecke","lernziel":"trapez"},{"thema_schluessel":"messen.flaechen_vielecke","lernziel":"zusammengesetzt"},{"thema_schluessel":"messen.flaechen","lernziel":"rechteck"},{"thema_schluessel":"bruch.rechnen","lernziel":"dezimal_mal"}],"teile":[{"k":"a","y":"zahl","f":{"text":"Das Zimmer ist 6 m lang und 4,5 m breit. Wie groß ist die Grundfläche des Rechtecks?"},"o":{"wert":27,"einheit":"m²"},"c":"6 * 4.5","w":"Gegeben: Länge 6 m, Breite 4,5 m. Gesucht: Flächeninhalt. Ansatz: Länge mal Breite. Rechnung: 6 · 4,5 = 27. Antwort: Das Zimmer hat 27 m².","h":"Rechteck: Länge mal Breite.","bezug":{"thema_schluessel":"messen.flaechen","lernziel":"rechteck"}},{"k":"b","y":"zahl","f":{"text":"Der Erker ist ein Trapez. Die beiden parallelen Seiten sind 4 m und 2 m lang, der Abstand zwischen ihnen (die Höhe) beträgt 1,5 m. Wie groß ist die Fläche des Erkers?"},"o":{"wert":4.5,"einheit":"m²"},"c":"(4 + 2) / 2 * 1.5","w":"Gegeben: parallele Seiten a = 4 m, c = 2 m, Höhe h = 1,5 m. Gesucht: Trapezfläche. Ansatz: A = (a + c) : 2 · h. Rechnung: (4 + 2) : 2 = 3; 3 · 1,5 = 4,5. Antwort: Der Erker hat 4,5 m².","h":"Beim Trapez nimmst du den Mittelwert der beiden parallelen Seiten mal die Höhe.","bezug":{"thema_schluessel":"messen.flaechen_vielecke","lernziel":"trapez"}},{"k":"c","y":"zahl","f":{"text":"Das Zimmer hat 27 m² (Teil a), der Erker 4,5 m² (Teil b). Der Einbauschrank ist 2 m lang und 0,6 m breit und bekommt keinen Teppich. Wie viel Quadratmeter Teppich werden gebraucht?"},"o":{"wert":30.3,"einheit":"m²"},"c":"27 + 4.5 - 2 * 0.6","w":"Gegeben: Zimmer 27 m², Erker 4,5 m², Schrank 2 m · 0,6 m. Gesucht: Teppichfläche. Ansatz: Zimmer + Erker − Schrankfläche. Rechnung: 2 · 0,6 = 1,2; 27 + 4,5 − 1,2 = 30,3. Antwort: Es werden 30,3 m² gebraucht.","h":"Rechne die Fläche des Schranks aus und ziehe sie von der Summe aus Zimmer und Erker ab.","bezug":{"thema_schluessel":"messen.flaechen_vielecke","lernziel":"zusammengesetzt"}},{"k":"d","y":"zahl","f":{"text":"Der Teppich kostet 14,50 € je Quadratmeter. Gebraucht werden 30,3 m² (Teil c). Wie viel kostet der Teppich?"},"o":{"wert":439.35,"einheit":"€"},"c":"30.3 * 14.5","w":"Gegeben: 30,3 m², 14,50 € je m². Gesucht: Gesamtpreis. Ansatz: Fläche mal Preis je m². Rechnung: 30,3 · 14,5 = 439,35. Antwort: Der Teppich kostet 439,35 €.","h":"Multipliziere die beiden Dezimalzahlen und achte auf die Nachkommastellen (1 + 1 = 2).","bezug":{"thema_schluessel":"bruch.rechnen","lernziel":"dezimal_mal"}},{"k":"e","y":"auswahl","f":{"text":"Ein Freund rechnet dein Zimmer nach, macht aber einen Fehler. Welche Rechnung ergibt die richtige Teppichfläche (Zimmer 27 m², Erker (4 m + 2 m) : 2 · 1,5 m, Schrank 2 m · 0,6 m)?"},"a":["27 + 6 − 1,2 = 31,8","27 + 4,5 + 1,2 = 32,7","27 + 4,5 − 1,2 = 30,3","27 + 4,5 − 2 − 0,6 = 28,9"],"o":{"index":2},"w":"Gegeben: Zimmer 27 m², Erker 4,5 m², Schrank 1,2 m². Gesucht: richtige Gesamtfläche. Ansatz: Zimmer plus Erker minus Schrank. Rechnung: 27 + 4,5 = 31,5; 31,5 − 1,2 = 30,3. Antwort: 27 + 4,5 − 1,2 = 30,3. Falsch: 27 + 6 − 1,2 rechnet den Erker als Rechteck 4 m · 1,5 m = 6 m² (Trapez nicht gemittelt); 27 + 4,5 + 1,2 addiert den Schrank statt ihn abzuziehen; 27 + 4,5 − 2 − 0,6 zieht Länge und Breite des Schranks einzeln ab statt seiner Fläche 1,2 m².","h":"Prüfe bei jeder Rechnung: Ist der Erker ein Trapez? Wird der Schrank als Fläche abgezogen?","bezug":{"thema_schluessel":"messen.flaechen_vielecke","lernziel":"zusammengesetzt"}}]}$kj$::jsonb;
  v_f text[] := '{}'; v_xid xid; v_id bigint; z record; tab text; cnt bigint; v_h text; v_x text; v_a text; v_sx text; v_sa text; v_zu text; v_res jsonb; v_vor jsonb;
  v_fp_vor jsonb; v_fp_nach jsonb; v_sql_fp text; v_sql_x text; v_sql_a text; v_w_exp text; v_w_auf text; v_w_ang text; v_w_rs text; v_w_se text; v_audit jsonb := '{}'; v_bericht jsonb;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if pg_current_xact_id_if_assigned() is not null then raise exception 'KL67 ABBRUCH, nichts geändert: Die Transaktion hat schon eine Transaktionsnummer (nicht frisch gestartet oder vorher geschrieben)'; end if;
  v_xid := pg_current_xact_id()::xid;
  lock table schule.expedition, schule.aufgabe, schule.expedition_angebot in share row exclusive mode;
  -- erlaubt ist nur: diese Expedition und ihre Teile (neu anlegen). Alles andere, auch die zwei Geschwister und alle Angebote, muss gleich bleiben.
  v_w_exp := format('where t.schluessel <> %L', v_key);
  v_w_auf := format('where not exists (select 1 from schule.expedition x where x.id = t.expedition_id and x.schluessel = %L)', v_key);
  v_w_ang := '';
  v_sql_fp := format($q$select jsonb_object_agg(c.relname, (xpath('/row/c/text()', query_to_xml(format('select count(*)||%%L||coalesce(sum(hashtextextended(t::text, 0)::numeric), 0) as c from schule.%%I t %%s',
      '|', c.relname, case c.relname when 'expedition' then %L when 'aufgabe' then %L when 'expedition_angebot' then %L when 'reise_station' then %L when 'reise_station_expedition' then %L else '' end), false, true, '')))[1]::text)
      from pg_class c where c.relnamespace = 'schule'::regnamespace and c.relkind = 'r'$q$, v_w_exp, v_w_auf, v_w_ang, coalesce(v_w_rs, ''), coalesce(v_w_se, ''));
  v_sql_x := $q$select md5(concat_ws('|', titel, einleitung, klasse::text, autor, status, voraussetzungen::text)) || ':' || version from schule.expedition where id = $1$q$;
  v_sql_a := $q$select md5(string_agg(md5(concat_ws('|', teil, antworttyp, variante_gruppe, frage::text, coalesce(antworten::text, '-'), loesung::text, coalesce(tipp, '-'), coalesce(loesungsweg, '-'), reihenfolge::text, freigegeben::text, pool, punkte_max::text, thema_id::text, einheit_id::text)), ',' order by teil)) from schule.aufgabe where expedition_id = $1$q$;
  for z in select b.sig, b.m, md5(pg_get_functiondef(to_regprocedure(b.sig))) ist from jsonb_to_recordset('[{"sig":"schule.expedition_importieren(jsonb, text)","m":"b0f7bee5497d43a77b6755a2ba2f5a78"},{"sig":"schule.expedition_sichtbar(bigint, schule.expedition)","m":"0b18870ac9f50d3fe2e512c5c2ed02db"},{"sig":"schule.expedition_voraussetzungen_ok(bigint, schule.expedition)","m":"fa925b82cd798e1121d98bde982a39a4"}]'::jsonb) b(sig text, m text) loop
    if z.ist is distinct from z.m then v_f := v_f || format('Funktion %s: Paket erwartet md5 %s, Datenbank liefert %s', z.sig, z.m, z.ist); end if;
  end loop;
  -- 1. Datei: Bindung, Bezüge, Soll-Hashes
  if md5(v_json::text) is distinct from v_m_json then v_f := v_f || format('Datei: Paket erwartet md5 %s, eingebettete Datei liefert %s', v_m_json, md5(v_json::text)); end if;
  if v_json->>'schluessel' is distinct from v_key or v_json->'klasse' is distinct from '{"gym_by": 6}'::jsonb then v_f := v_f || 'Datei: Schlüssel oder Klasse stimmen nicht'; end if;
  for z in select b.sch, b.thema_id e_th, b.einheit_id e_ei, th.id i_th, ei.id i_ei, ei.status i_st,
                  (select count(*) from schule.aufgabe a where a.einheit_id = ei.id and a.pool = 'uebung' and a.freigegeben) n_karten
             from jsonb_to_recordset(v_bez) b(sch text, thema_id bigint, einheit_id bigint) left join schule.thema th on th.schluessel = b.sch
             left join lateral (select e.id, e.status from schule.einheit e where e.thema_id = th.id and e.status <> 'ersetzt' order by (e.status in ('freigegeben', 'geprueft')) desc, e.version desc limit 1) ei on true loop
    if z.i_th is distinct from z.e_th or z.i_ei is distinct from z.e_ei or z.i_st is distinct from 'freigegeben' or coalesce(z.n_karten, 0) = 0 then
      v_f := v_f || format('Bezug %s: Paket erwartet Thema %s, Einheit %s (freigegeben), Datenbank liefert Thema %s, Einheit %s (%s), %s Übungskarten', z.sch, z.e_th, z.e_ei, z.i_th, z.i_ei, z.i_st, z.n_karten); end if;
  end loop;
  select jsonb_agg(jsonb_build_object('thema_schluessel', b.sch, 'thema_id', b.thema_id, 'lernziel', x->>'lernziel') order by o) into v_vor
    from jsonb_array_elements(v_json->'voraussetzungen') with ordinality q(x, o) join jsonb_to_recordset(v_bez) b(sch text, thema_id bigint, einheit_id bigint) on b.sch = x->>'thema_schluessel';
  if jsonb_array_length(coalesce(v_vor, '[]')) is distinct from jsonb_array_length(v_json->'voraussetzungen') then v_f := v_f || 'Datei: Voraussetzung ohne Bezugs-Id'; end if;
  v_sx := md5(concat_ws('|', v_json->>'titel', coalesce(v_json->>'einleitung', ''), coalesce(v_json->'klasse', '{}')::text, v_json->>'autor', 'entwurf', v_vor::text));
  select md5(string_agg(md5(concat_ws('|', tt->>'k', tt->>'y', tt->'bezug'->>'lernziel', (tt->'f')::text, coalesce((tt->'a')::text, '-'), (tt->'o')::text, coalesce(tt->>'h', '-'), coalesce(tt->>'w', '-'),
           o::text, 'true', 'expedition', '1', b.thema_id::text, b.einheit_id::text)), ',' order by tt->>'k')) into v_sa
    from jsonb_array_elements(v_json->'teile') with ordinality q(tt, o) join jsonb_to_recordset(v_bez) b(sch text, thema_id bigint, einheit_id bigint) on b.sch = tt->'bezug'->>'thema_schluessel';
  if v_sx is distinct from v_e_sx or v_sa is distinct from v_e_sa then v_f := v_f || format('Soll-Hash: Paket erwartet %s/%s, Rechnung aus der Datei liefert %s/%s', v_e_sx, v_e_sa, v_sx, v_sa); end if;
  -- 2. übrige Expeditionen und Teile (vollständige Zeilen) genau wie erwartet
  select count(*), md5(coalesce(string_agg(md5(x::text), ',' order by x.id), '')) into cnt, v_h from schule.expedition x where x.schluessel <> all(v_alle);
  if cnt::text || '|' || v_h is distinct from v_fremd_x then v_f := v_f || format('übrige Expeditionen: Paket erwartet %s, Datenbank liefert %s', v_fremd_x, cnt::text || '|' || v_h); end if;
  select count(*), md5(coalesce(string_agg(md5(a::text), ',' order by a.id), '')) into cnt, v_h
    from schule.aufgabe a where a.pool = 'expedition' and not exists (select 1 from schule.expedition x where x.id = a.expedition_id and x.schluessel = any(v_alle));
  if cnt::text || '|' || v_h is distinct from v_fremd_a then v_f := v_f || format('übrige Expedition-Teile: Paket erwartet %s, Datenbank liefert %s', v_fremd_a, cnt::text || '|' || v_h); end if;
  -- 3. Ist-Zustand dieser Expedition: nicht vorhanden (neu) oder genau der Soll-Zustand (schon eingespielt, auch nach Freigabe); alles andere: Abbruch
  select id into v_id from schule.expedition where schluessel = v_key;
  if v_id is null then v_zu := 'neu';
  else
    execute v_sql_x into v_x using v_id; execute v_sql_a into v_a using v_id;
    if v_a is not distinct from v_sa and v_x in (v_sx || ':1', md5(concat_ws('|', v_json->>'titel', coalesce(v_json->>'einleitung', ''), coalesce(v_json->'klasse', '{}')::text, v_json->>'autor', 'freigegeben', v_vor::text)) || ':1') then v_zu := 'fertig';
    else v_f := v_f || format('Ausgangszustand: %s (id %s) weicht von der Datei ab (Kopf %s, Teile %s; erwartet Kopf %s:1, Teile %s)', v_key, v_id, v_x, v_a, v_sx, v_sa); end if;
  end if;
  if array_length(v_f, 1) > 0 then raise exception 'KL67 ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  execute v_sql_fp into v_fp_vor;
  -- 4. Einspielen über die vorhandene Prüf- und Einspielfunktion (Status 'entwurf')
  if v_zu = 'neu' then
    v_res := schule.expedition_importieren(v_json, 'entwurf');
    v_id := (v_res->>'expedition_id')::bigint;
    execute v_sql_x into v_x using v_id; execute v_sql_a into v_a using v_id;
    if v_res->>'teile_neu' is distinct from jsonb_array_length(v_json->'teile')::text or v_res->>'teile_geaendert' is distinct from '0' or v_res->>'teile_gesperrt' is distinct from '0' or v_res->>'status' is distinct from 'entwurf' then
      v_f := v_f || format('Funktionsergebnis unerwartet: %s', v_res); end if;
    if v_x is distinct from v_sx || ':1' then v_f := v_f || format('Endzustand Kopf: %s, erwartet %s:1', v_x, v_sx); end if;
    if v_a is distinct from v_sa then v_f := v_f || format('Endzustand Teile: %s, erwartet %s', v_a, v_sa); end if;
  end if;
  execute v_sql_fp into v_fp_nach;
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert: %s', (select string_agg(k, ', ') from (select k from jsonb_object_keys(v_fp_vor) k where v_fp_vor->k is distinct from v_fp_nach->k) q)); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_audit is distinct from (case v_zu when 'neu' then jsonb_build_object('expedition', 1, 'aufgabe', jsonb_array_length(v_json->'teile')) else '{}'::jsonb end) then
    v_f := v_f || format('Schreibprüfung: %s (erwartet nur expedition und aufgabe, bei schon eingespielt nichts)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'KL67 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  select count(*) into cnt from schule.lernender l, schule.expedition x where x.id = v_id and x.status = 'entwurf' and not l.ist_test and schule.expedition_sichtbar(l.id, x);
  if cnt > 0 then raise exception 'KL67 ABBRUCH, alles zurückgerollt: % Kinder ohne Teststatus sehen die Entwurfs-Expedition', cnt; end if;
  v_bericht := jsonb_build_object('expedition', v_key, 'zustand_vorher', v_zu, 'id', v_id, 'status', (select status from schule.expedition where id = v_id),
    'teile', (select count(*) from schule.aufgabe where expedition_id = v_id), 'schreibzeilen_je_tabelle', v_audit,
    'sichtbar_fuer_kinder_ohne_test', (select count(*) from schule.lernender l, schule.expedition x where x.id = v_id and not l.ist_test and schule.expedition_sichtbar(l.id, x)),
    'kinder_ohne_test_mit_erfuellten_voraussetzungen', (select count(*) from schule.lernender l, schule.expedition x where x.id = v_id and not l.ist_test and schule.expedition_voraussetzungen_ok(l.id, x)),
    'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden (KL67 %): alles zurückgerollt, nichts eingespielt. Bericht: %', v_key, v_bericht::text; end if;
  raise notice 'KL67 eingespielt: %', v_bericht::text;
end $kx$;
