-- Expedition Klasse 7, Paket K7: Pflasterplatz (7-pflasterplatz), einspielen als Entwurf. Erzeugt von tools/expedition_paket.py. Probelauf (v_probe = true, rollt ALLES zurück) oder Einspielen (v_probe = false).
-- NICHT ohne den ausdrücklichen Satz des Nutzers einspielen. Ein do-Block, eine Transaktion, kein BEGIN/COMMIT. Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe.
-- Bindung: Ausgangszustand an md5 (Datei, Bezugs-Ids, vollständige Zeilen der übrigen Expeditionen, Funktionsstand); Fingerabdruck ALLER Tabellen vor/nach, nur die Änderung dieser Operation ist ausgenommen.
do $kx$
declare
  v_probe boolean := false;
  v_key constant text := '7-pflasterplatz';
  v_drei constant text[] := array['7-spielplatz', '7-preisentwicklung', '7-pflasterplatz'];
  v_m_json constant text := 'da2b8d43e59dd650ef9063a3108f5dc8';
  v_e_sx constant text := '071ad64392e6fd374de3b20e05c5e076'; v_e_sa constant text := 'd57b7a51ab2a512932d9a06f7d3ab17e';
  v_fremd_x constant text := '21|0d448da52001514e04ee2c8e8875e4c0'; v_fremd_a constant text := '90|e6f522b20895f4f4786e80a2c0a1c845';
  v_bez constant jsonb := '[{"sch":"bruch.prozent","thema_id":24,"einheit_id":11},{"sch":"geometrie.winkelsaetze","thema_id":98,"einheit_id":92},{"sch":"messen.flaechen_vielecke","thema_id":99,"einheit_id":93}]'::jsonb;
  v_json constant jsonb := $kj${"schluessel":"7-pflasterplatz","klasse":{"gym_by":7},"titel":"Pflasterplatz","autor":"Claude (Auftrag Expeditionen Klasse 7)","einleitung":"Im Park soll ein neuer Platz entstehen. Er hat die Form eines regelmäßigen Sechsecks und wird in sechs gleiche Dreiecke geteilt, die alle in der Mitte des Platzes zusammenstoßen. Du hilfst der Planerin bei den Winkeln, der Fläche und den Kosten.","voraussetzungen":[{"thema_schluessel":"geometrie.winkelsaetze","lernziel":"innenwinkelsumme"},{"thema_schluessel":"geometrie.winkelsaetze","lernziel":"vieleck"},{"thema_schluessel":"messen.flaechen_vielecke","lernziel":"zusammengesetzt"},{"thema_schluessel":"bruch.prozent","lernziel":"rabatt_aufschlag"}],"teile":[{"k":"a","y":"zahl","f":{"text":"Die sechs gleichen Dreiecke füllen den vollen Winkel in der Mitte aus. Jedes Dreieck hat dort einen Winkel von 60°. Die beiden anderen Winkel eines Dreiecks sind gleich groß. Wie groß ist einer dieser beiden Winkel?"},"o":{"wert":60,"einheit":"°"},"c":"(180 - 60) / 2","w":"Gegeben: Mittenwinkel 60°, die beiden anderen Winkel sind gleich. Gesucht: einer dieser Winkel. Ansatz: Winkelsumme im Dreieck 180°. Rechnung: 180° − 60° = 120°; 120° : 2 = 60°. Antwort: Jeder der beiden Winkel ist 60° groß, das Dreieck ist gleichseitig.","h":"Die drei Winkel eines Dreiecks ergeben zusammen 180°.","bezug":{"thema_schluessel":"geometrie.winkelsaetze","lernziel":"innenwinkelsumme"}},{"k":"b","y":"luecken","f":{"text":"Zum Vergleich ein Blick auf das Sechseck allein, ohne den Mittelpunkt: Zeichne von einer Ecke aus die drei Diagonalen zu den Ecken, die nicht neben dieser Ecke liegen. Das Sechseck wird dadurch in Dreiecke zerlegt.","schablone":"Von einer Ecke aus entstehen □ Dreiecke. Die Innenwinkelsumme beträgt □°.","hinweis":"Trage zuerst die Anzahl der Dreiecke ein, dann die Winkelsumme in Grad"},"o":{"werte":[4,720]},"c":["4","720"],"w":"Von einer Ecke aus gibt es zu den nicht benachbarten Ecken drei Diagonalen; sie zerlegen das Sechseck in 4 Dreiecke (allgemein n − 2 Dreiecke). Jedes Dreieck hat 180°: 4 · 180° = 720°. Gegenprobe mit den sechs Dreiecken aus Teil a: 6 · 180° = 1 080°; davon gehören 360° zum vollen Winkel in der Mitte, bleibt 1 080° − 360° = 720°.","h":"Ein Dreieck hat die Winkelsumme 180°. Zähle die Dreiecke in deiner Zerlegung.","bezug":{"thema_schluessel":"geometrie.winkelsaetze","lernziel":"vieleck"}},{"k":"c","y":"zahl","f":{"text":"Zurück zu den sechs Dreiecken um den Mittelpunkt: Jedes der sechs Dreiecke hat eine Grundseite von 4 m und eine Höhe von 3,5 m (auf eine Nachkommastelle gerundet, rechne mit diesem Wert). Wie groß ist die Fläche des ganzen Platzes?"},"o":{"wert":42,"einheit":"m²"},"c":"6 * (4 * 3.5 / 2)","w":"Gegeben: 6 gleiche Dreiecke, Grundseite 4 m, Höhe 3,5 m. Gesucht: Fläche des Platzes. Ansatz: Platz = 6 Dreiecke, Dreieck = Grundseite · Höhe : 2. Rechnung: 4 · 3,5 : 2 = 7; 6 · 7 = 42. Antwort: Der Platz hat 42 m².","h":"Berechne zuerst ein Dreieck, dann das Ganze.","bezug":{"thema_schluessel":"messen.flaechen_vielecke","lernziel":"zusammengesetzt"}},{"k":"d","y":"zahl","f":{"text":"Das Pflaster kostet 40 € pro Quadratmeter. Wegen Verschnitt wird 10 % mehr bestellt als die Fläche von 42 m². Auf den gesamten Preis gibt es 15 % Rabatt. Was kostet das Pflaster? Runde auf Cent."},"o":{"wert":1570.8,"einheit":"€"},"c":"42 * 1.1 * 40 * 0.85","w":"Gegeben: 42 m², 10 % Verschnitt, 40 € je m², 15 % Rabatt auf den Gesamtpreis. Gesucht: Preis. Ansatz: bestellte Fläche · Preis je m² · 0,85. Rechnung: 42 · 1,1 = 46,2 m²; 46,2 · 40 = 1 848 €; 1 848 · 0,85 = 1 570,80. Antwort: Das Pflaster kostet 1 570,80 €.","h":"Zuschlag: mal 1,1. Rabatt: mal 0,85. Beides hintereinander.","bezug":{"thema_schluessel":"bruch.prozent","lernziel":"rabatt_aufschlag"}},{"k":"e","y":"auswahl","f":{"text":"Ein zweiter Platz hat die Form eines regelmäßigen Achtecks. Wie groß ist ein Innenwinkel des Achtecks?"},"a":["45°","1 080°","135°","120°"],"o":{"index":2},"w":"Winkelsumme im Achteck: (8 − 2) · 180° = 1 080°. Alle 8 Innenwinkel sind gleich: 1 080° : 8 = 135°. Falsch: 45° ist 360° : 8, der Winkel in der Mitte, kein Innenwinkel; 1 080° ist die ganze Winkelsumme, nicht ein Winkel; 120° ist der Innenwinkel im Sechseck.","h":"Erst die Winkelsumme bestimmen, dann durch die Zahl der Ecken teilen.","bezug":{"thema_schluessel":"geometrie.winkelsaetze","lernziel":"vieleck"}}]}$kj$::jsonb;
  v_f text[] := '{}'; v_xid xid; v_id bigint; z record; tab text; cnt bigint; v_h text; v_x text; v_a text; v_sx text; v_sa text; v_zu text; v_res jsonb; v_vor jsonb;
  v_fp_vor jsonb; v_fp_nach jsonb; v_sql_fp text; v_sql_x text; v_sql_a text; v_w_exp text; v_w_auf text; v_w_ang text; v_w_rs text; v_w_se text; v_audit jsonb := '{}'; v_bericht jsonb;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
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
  if v_json->>'schluessel' is distinct from v_key or v_json->'klasse' is distinct from '{"gym_by": 7}'::jsonb then v_f := v_f || 'Datei: Schlüssel oder Klasse stimmen nicht'; end if;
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
  select count(*), md5(coalesce(string_agg(md5(x::text), ',' order by x.id), '')) into cnt, v_h from schule.expedition x where x.schluessel <> all(v_drei);
  if cnt::text || '|' || v_h is distinct from v_fremd_x then v_f := v_f || format('übrige Expeditionen: Paket erwartet %s, Datenbank liefert %s', v_fremd_x, cnt::text || '|' || v_h); end if;
  select count(*), md5(coalesce(string_agg(md5(a::text), ',' order by a.id), '')) into cnt, v_h
    from schule.aufgabe a where a.pool = 'expedition' and not exists (select 1 from schule.expedition x where x.id = a.expedition_id and x.schluessel = any(v_drei));
  if cnt::text || '|' || v_h is distinct from v_fremd_a then v_f := v_f || format('übrige Expedition-Teile: Paket erwartet %s, Datenbank liefert %s', v_fremd_a, cnt::text || '|' || v_h); end if;
  -- 3. Ist-Zustand dieser Expedition: nicht vorhanden (neu) oder genau der Soll-Zustand (schon eingespielt, auch nach Freigabe); alles andere: Abbruch
  select id into v_id from schule.expedition where schluessel = v_key;
  if v_id is null then v_zu := 'neu';
  else
    execute v_sql_x into v_x using v_id; execute v_sql_a into v_a using v_id;
    if v_a is not distinct from v_sa and v_x in (v_sx || ':1', md5(concat_ws('|', v_json->>'titel', coalesce(v_json->>'einleitung', ''), coalesce(v_json->'klasse', '{}')::text, v_json->>'autor', 'freigegeben', v_vor::text)) || ':1') then v_zu := 'fertig';
    else v_f := v_f || format('Ausgangszustand: %s (id %s) weicht von der Datei ab (Kopf %s, Teile %s; erwartet Kopf %s:1, Teile %s)', v_key, v_id, v_x, v_a, v_sx, v_sa); end if;
  end if;
  if array_length(v_f, 1) > 0 then raise exception 'K7 ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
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
  if array_length(v_f, 1) > 0 then raise exception 'K7 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('expedition', v_key, 'zustand_vorher', v_zu, 'id', v_id, 'status', (select status from schule.expedition where id = v_id),
    'teile', (select count(*) from schule.aufgabe where expedition_id = v_id), 'schreibzeilen_je_tabelle', v_audit,
    'sichtbar_fuer_kinder_ohne_test', (select count(*) from schule.lernender l, schule.expedition x where x.id = v_id and not l.ist_test and schule.expedition_sichtbar(l.id, x)),
    'kinder_ohne_test_mit_erfuellten_voraussetzungen', (select count(*) from schule.lernender l, schule.expedition x where x.id = v_id and not l.ist_test and schule.expedition_voraussetzungen_ok(l.id, x)),
    'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden (K7 %): alles zurückgerollt, nichts eingespielt. Bericht: %', v_key, v_bericht::text; end if;
  raise notice 'K7 eingespielt: %', v_bericht::text;
end $kx$;
