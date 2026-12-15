-- Expedition Klasse 6 (als ENTWURF), Paket KL67: Preisschilder (6-preisschilder), einspielen als Entwurf. Erzeugt von tools/expedition_kl67_paket.py. Probelauf (v_probe = true, rollt ALLES zurück) oder Einspielen (v_probe = false).
-- NICHT ohne den ausdrücklichen Satz des Nutzers einspielen. Ein do-Block, eine Transaktion, kein BEGIN/COMMIT im Paket. Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe.
-- Start nur in einer frischen Transaktion (Abbruch, wenn schon eine Transaktionsnummer vergeben ist). Bindung: Ausgangszustand an md5 (Datei, Bezugs-Ids, vollständige Zeilen der übrigen Expeditionen, Funktionsstand);
-- Fingerabdruck ALLER Tabellen vor/nach, nur die Änderung dieser Operation ist ausgenommen.
do $kx$
declare
  v_probe boolean := false;
  v_key constant text := '6-preisschilder';
  v_alle constant text[] := array['6-pizzaabend', '6-preisschilder', '6-rezept', '6-teppichboden', '6-regentonne', '6-groessenordnungen', '6-sparbuch', '6-klassenumfrage', '7-seerosenteich', '7-fliesenornament', '7-taxi_leihrad', '7-sportfest', '7-treffpunkt'];
  v_m_json constant text := 'c51119ea41f39bed5e216c78b28cedac';
  v_e_sx constant text := 'bb03a2d2b7f8e0b88ee919b8ffb4ccaa'; v_e_sa constant text := '0b60db106cceff5ccb9a9d772948ad49';
  v_fremd_x constant text := '24|330449a66a898dd2864c6137c3687fd1'; v_fremd_a constant text := '105|e32daa0eccdf7d2e6655e806414ca41b';
  v_bez constant jsonb := '[{"sch":"bruch.brueche","thema_id":21,"einheit_id":9},{"sch":"bruch.dezimal","thema_id":22,"einheit_id":10},{"sch":"groessen.einheiten","thema_id":25,"einheit_id":50}]'::jsonb;
  v_json constant jsonb := $kj${"schluessel":"6-preisschilder","klasse":{"gym_by":6},"titel":"Preisschilder","autor":"Claude (Auftrag Expeditionen Klasse 6 und 7)","einleitung":"Auf dem Wochenmarkt stehen Preise pro Kilogramm auf den Schildern, die Waren werden in Gramm abgewogen. Du rechnest um, rundest die Preise auf Cent und vergleichst Gewichte, die mal als Bruch und mal als Dezimalzahl angegeben sind.","voraussetzungen":[{"thema_schluessel":"groessen.einheiten","lernziel":"masse"},{"thema_schluessel":"bruch.dezimal","lernziel":"runden"},{"thema_schluessel":"bruch.dezimal","lernziel":"dezimal_zu_bruch"},{"thema_schluessel":"bruch.brueche","lernziel":"vergleichen"}],"teile":[{"k":"a","y":"zahl","f":{"text":"Am Obststand kaufst du 3 Tüten Äpfel mit je 850 g. Wie viel wiegen die Äpfel zusammen in Kilogramm?"},"o":{"wert":2.55,"einheit":"kg"},"c":"3 * 850 / 1000","w":"Gegeben: 3 Tüten zu je 850 g. Gesucht: Gesamtgewicht in kg. Ansatz: erst in g, dann in kg umrechnen (1 kg = 1000 g). Rechnung: 3 · 850 = 2550; 2550 g = (2550 : 1000) kg = 2,55 kg. Antwort: Die Äpfel wiegen 2,55 kg.","h":"Rechne erst alles in Gramm zusammen. Wie viele Gramm sind 1 kg?","bezug":{"thema_schluessel":"groessen.einheiten","lernziel":"masse"}},{"k":"b","y":"zahl","f":{"text":"Das Schild nennt 2,48 € je Kilogramm. Die Äpfel wiegen 2,55 kg (Teil a). Wie viel kosten sie, auf Cent gerundet?"},"o":{"wert":6.32,"einheit":"€"},"c":"round(2.55 * 2.48, 2)","w":"Gegeben: 2,55 kg, Preis 2,48 € je kg. Gesucht: Preis, auf Cent (zwei Stellen) gerundet. Ansatz: Gewicht mal Kilopreis. Rechnung: 2,55 · 2,48 = 6,324; die dritte Stelle ist 4, also abrunden: 6,32. Antwort: Die Äpfel kosten 6,32 €.","h":"Multipliziere die beiden Dezimalzahlen und runde dann auf zwei Stellen nach dem Komma.","bezug":{"thema_schluessel":"bruch.dezimal","lernziel":"runden"}},{"k":"c","y":"luecken","f":{"text":"Eine Tüte Kirschen wiegt 0,375 kg. Schreibe 0,375 als vollständig gekürzten Bruch von 1 kg.","schablone":"□/□","hinweis":"Trage zuerst den Zähler, dann den Nenner ein"},"o":{"werte":[3,8]},"c":["3","8"],"w":"0,375 sind 375 Tausendstel: 375/1000. Kürzen mit 125: 375 : 125 = 3 und 1000 : 125 = 8. Antwort: 0,375 = 3/8. Probe: 3 : 8 = 0,375.","h":"Die letzte Stelle von 0,375 sind Tausendstel. Welche Zahl teilt 375 und 1000 gleichzeitig?","bezug":{"thema_schluessel":"bruch.dezimal","lernziel":"dezimal_zu_bruch"}},{"k":"d","y":"auswahl","f":{"text":"Drei Tüten Beeren: Die erste wiegt 3/8 kg (Teil c), die zweite 0,38 kg, die dritte 37/100 kg. Wie lautet die Reihenfolge von leicht nach schwer?"},"a":["0,38 < 3/8 < 37/100","37/100 < 3/8 < 0,38","3/8 < 37/100 < 0,38"],"o":{"index":1},"w":"Gegeben: 3/8, 0,38, 37/100. Gesucht: Reihenfolge von leicht nach schwer. Ansatz: alles als Dezimalzahl schreiben. Rechnung: 3/8 = 3 : 8 = 0,375; 37/100 = 0,37; 0,38 bleibt. Antwort: 0,37 < 0,375 < 0,38, also 37/100 < 3/8 < 0,38. Falsch: 0,38 < 3/8 < 37/100 ist die umgekehrte Reihenfolge (von schwer nach leicht); 3/8 < 37/100 < 0,38 entsteht, wenn man 3/8 mit 0,3 ansetzt und die Teilung 3 : 8 nicht ausführt.","h":"Teile bei 3/8 den Zähler durch den Nenner und vergleiche dann alle drei Dezimalzahlen stellenweise.","bezug":{"thema_schluessel":"bruch.brueche","lernziel":"vergleichen"}},{"k":"e","y":"zahl","f":{"text":"Du kaufst die Äpfel für 6,32 € (Teil b) und eine Tüte mit 0,375 kg Kirschen zu 7,90 € je kg. Der Preis der Kirschen wird auf Cent gerundet. Du zahlst mit einem 20-€-Schein. Wie viel Rückgeld bekommst du?"},"o":{"wert":10.72,"einheit":"€"},"c":"20 - 6.32 - round(0.375 * 7.9, 2)","w":"Gegeben: Äpfel 6,32 €, Kirschen 0,375 kg zu 7,90 € je kg, gezahlt 20 €. Gesucht: Rückgeld. Ansatz: Kirschenpreis gerundet, dann Summe von 20 € abziehen. Rechnung: 0,375 · 7,90 = 2,9625; gerundet 2,96 €. 6,32 + 2,96 = 9,28; 20 − 9,28 = 10,72. Antwort: Du bekommst 10,72 € zurück.","h":"Runde den Kirschenpreis zuerst auf Cent. Dann ziehst du beide Preise vom Schein ab.","bezug":{"thema_schluessel":"bruch.dezimal","lernziel":"runden"}}]}$kj$::jsonb;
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
