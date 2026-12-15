-- Expedition Klasse 6 (als ENTWURF), Paket KL67: Klassenumfrage (6-klassenumfrage), einspielen als Entwurf. Erzeugt von tools/expedition_kl67_paket.py. Probelauf (v_probe = true, rollt ALLES zurück) oder Einspielen (v_probe = false).
-- NICHT ohne den ausdrücklichen Satz des Nutzers einspielen. Ein do-Block, eine Transaktion, kein BEGIN/COMMIT im Paket. Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe.
-- Start nur in einer frischen Transaktion (Abbruch, wenn schon eine Transaktionsnummer vergeben ist). Bindung: Ausgangszustand an md5 (Datei, Bezugs-Ids, vollständige Zeilen der übrigen Expeditionen, Funktionsstand);
-- Fingerabdruck ALLER Tabellen vor/nach, nur die Änderung dieser Operation ist ausgenommen.
do $kx$
declare
  v_probe boolean := false;
  v_key constant text := '6-klassenumfrage';
  v_alle constant text[] := array['6-pizzaabend', '6-preisschilder', '6-rezept', '6-teppichboden', '6-regentonne', '6-groessenordnungen', '6-sparbuch', '6-klassenumfrage', '7-seerosenteich', '7-fliesenornament', '7-taxi_leihrad', '7-sportfest', '7-treffpunkt'];
  v_m_json constant text := '6e4b6df7cd1f79ddba92ae6bb7936f57';
  v_e_sx constant text := '1857546d84e210861389940a3a80fb22'; v_e_sa constant text := 'cc9c04a41c6a328c04483d86d721c46e';
  v_fremd_x constant text := '24|330449a66a898dd2864c6137c3687fd1'; v_fremd_a constant text := '105|e32daa0eccdf7d2e6655e806414ca41b';
  v_bez constant jsonb := '[{"sch":"bruch.prozent","thema_id":24,"einheit_id":11},{"sch":"daten.darstellen","thema_id":57,"einheit_id":13},{"sch":"daten.kennwerte","thema_id":58,"einheit_id":14}]'::jsonb;
  v_json constant jsonb := $kj${"schluessel":"6-klassenumfrage","klasse":{"gym_by":6},"titel":"Klassenumfrage","autor":"Claude (Auftrag Expeditionen Klasse 6 und 7)","einleitung":"Für den Sporttag befragt die Klassensprecherin alle 20 Kinder nach ihrer Lieblingssportart. Es gibt vier Antworten: Fußball (8 Kinder), Schwimmen (5), Tanzen (4) und Tischtennis (3). Du wertest die Umfrage aus.","voraussetzungen":[{"thema_schluessel":"daten.darstellen","lernziel":"relative_haeufigkeit"},{"thema_schluessel":"daten.darstellen","lernziel":"kreisdiagramm"},{"thema_schluessel":"daten.kennwerte","lernziel":"mittelwert"},{"thema_schluessel":"bruch.prozent","lernziel":"prozentsatz"}],"teile":[{"k":"a","y":"zahl","f":{"text":"Von 20 befragten Kindern wählen 8 Fußball. Wie groß ist die relative Häufigkeit von Fußball als Dezimalzahl?"},"o":{"wert":0.4},"c":"8 / 20","w":"Gegeben: 8 von 20 Kindern. Gesucht: relative Häufigkeit. Ansatz: absolute Häufigkeit durch Gesamtzahl. Rechnung: 8 : 20 = 0,4. Antwort: Die relative Häufigkeit ist 0,4.","h":"Relative Häufigkeit = Anzahl der Treffer geteilt durch die Gesamtzahl.","bezug":{"thema_schluessel":"daten.darstellen","lernziel":"relative_haeufigkeit"}},{"k":"b","y":"luecken","f":{"text":"Die Umfrage (Fußball 8, Schwimmen 5, Tanzen 4, Tischtennis 3 Kinder, zusammen 20) soll in einem Kreisdiagramm dargestellt werden. Wie groß sind die Winkel der vier Kreisausschnitte?","schablone":"Fußball □°, Schwimmen □°, Tanzen □°, Tischtennis □°","hinweis":"Trage die vier Winkel in dieser Reihenfolge ein"},"o":{"werte":[144,90,72,54]},"c":["360 / 20 * 8","360 / 20 * 5","360 / 20 * 4","360 / 20 * 3"],"w":"Der ganze Kreis hat 360° für 20 Kinder, ein Kind entspricht 360° : 20 = 18°. Fußball: 8 · 18° = 144°; Schwimmen: 5 · 18° = 90°; Tanzen: 4 · 18° = 72°; Tischtennis: 3 · 18° = 54°. Probe: 144 + 90 + 72 + 54 = 360.","h":"Berechne zuerst, welcher Winkel zu einem einzigen Kind gehört.","bezug":{"thema_schluessel":"daten.darstellen","lernziel":"kreisdiagramm"}},{"k":"c","y":"zahl","f":{"text":"Die 8 Fußballkinder sagen, wie viele Stunden sie pro Woche Sport machen: 3, 4, 4, 5, 2, 6, 4 und 4 Stunden. Wie groß ist der Mittelwert?"},"o":{"wert":4,"einheit":"Stunden"},"c":"(3 + 4 + 4 + 5 + 2 + 6 + 4 + 4) / 8","w":"Gegeben: 3, 4, 4, 5, 2, 6, 4, 4 Stunden (8 Werte). Gesucht: Mittelwert. Ansatz: Summe aller Werte geteilt durch die Anzahl. Rechnung: 3 + 4 + 4 + 5 + 2 + 6 + 4 + 4 = 32; 32 : 8 = 4. Antwort: Der Mittelwert beträgt 4 Stunden.","h":"Zähle alle Werte zusammen und teile durch die Anzahl der Werte.","bezug":{"thema_schluessel":"daten.kennwerte","lernziel":"mittelwert"}},{"k":"d","y":"zahl","f":{"text":"Schwimmen wählen 5 Kinder und Tischtennis 3 Kinder, zusammen also 8 von 20 Kindern. Wie viel Prozent der Klasse sind das?"},"o":{"wert":40,"einheit":"%"},"c":"8 / 20 * 100","w":"Gegeben: 8 von 20 Kindern. Gesucht: Prozentsatz. Ansatz: Anteil als Bruch, dann mal 100. Rechnung: 8 : 20 = 0,4; 0,4 · 100 = 40. Antwort: Das sind 40 %.","h":"Wie viel Prozent sind 8 von 20? Erweitere den Bruch auf den Nenner 100.","bezug":{"thema_schluessel":"bruch.prozent","lernziel":"prozentsatz"}},{"k":"e","y":"auswahl","f":{"text":"Fußball (8 Kinder, Winkel 144°) und Tanzen (4 Kinder, Winkel 72°) zusammen: Welche Aussage über die 20 Kinder stimmt?"},"a":["Zusammen 12 von 20 Kindern, das sind 60 %, und im Kreisdiagramm 216°","Zusammen 12 Kinder, das sind 12 %","Zusammen 60 %, und im Kreisdiagramm 60°"],"o":{"index":0},"w":"Gegeben: Fußball 8, Tanzen 4, insgesamt 20 Kinder. Gesucht: Anteil und Winkel. Ansatz: Kinder addieren, dann Prozentsatz und Winkel bestimmen. Rechnung: 8 + 4 = 12; 12 : 20 = 0,6 = 60 %; 144° + 72° = 216° (oder 0,6 · 360° = 216°). Antwort: 12 von 20, 60 %, 216°. Falsch: „12 %“ nimmt die Kinderzahl als Prozentzahl, obwohl 20 und nicht 100 Kinder befragt wurden; „60°“ übernimmt die Prozentzahl als Gradzahl (60 % sind 216°).","h":"Rechne aus, welcher Anteil von 20 Kindern 12 Kinder sind. Der volle Kreis hat 360°.","bezug":{"thema_schluessel":"bruch.prozent","lernziel":"prozentsatz"}}]}$kj$::jsonb;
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
