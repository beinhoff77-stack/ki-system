-- Expedition Klasse 7, Paket K7: Spielplatz-Umbau (7-spielplatz), einspielen als Entwurf. Erzeugt von tools/expedition_paket.py. Probelauf (v_probe = true, rollt ALLES zurück) oder Einspielen (v_probe = false).
-- NICHT ohne den ausdrücklichen Satz des Nutzers einspielen. Ein do-Block, eine Transaktion, kein BEGIN/COMMIT. Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe.
-- Bindung: Ausgangszustand an md5 (Datei, Bezugs-Ids, vollständige Zeilen der übrigen Expeditionen, Funktionsstand); Fingerabdruck ALLER Tabellen vor/nach, nur die Änderung dieser Operation ist ausgenommen.
do $kx$
declare
  v_probe boolean := false;
  v_key constant text := '7-spielplatz';
  v_drei constant text[] := array['7-spielplatz', '7-preisentwicklung', '7-pflasterplatz'];
  v_m_json constant text := '9523eeea9b2c47922fad94e4a08cb846';
  v_e_sx constant text := '9675f9a202d483ac6501e82f70c81add'; v_e_sa constant text := '3625a9d7a802f0a64fb221c02e9a83d8';
  v_fremd_x constant text := '21|0d448da52001514e04ee2c8e8875e4c0'; v_fremd_a constant text := '90|e6f522b20895f4f4786e80a2c0a1c845';
  v_bez constant jsonb := '[{"sch":"messen.flaechen_vielecke","thema_id":99,"einheit_id":93},{"sch":"terme.umformen","thema_id":29,"einheit_id":3},{"sch":"terme.umformen_teil2","thema_id":277,"einheit_id":305}]'::jsonb;
  v_json constant jsonb := $kj${"schluessel":"7-spielplatz","klasse":{"gym_by":7},"titel":"Spielplatz-Umbau","autor":"Claude (Auftrag Expeditionen Klasse 7)","einleitung":"Der Spielplatz hinter deiner Schule ist ein Rechteck: 10 m lang und 6 m breit. Die Gemeinde will ihn vergrößern und lässt dafür zwei Pläne vergleichen. Du hilfst beim Rechnen und merkst dir die Ergebnisse, denn am Ende werden die Pläne verglichen.","voraussetzungen":[{"thema_schluessel":"terme.umformen","lernziel":"ausmultiplizieren"},{"thema_schluessel":"terme.umformen_teil2","lernziel":"summe_mal_summe"},{"thema_schluessel":"terme.umformen_teil2","lernziel":"ausklammern"},{"thema_schluessel":"messen.flaechen_vielecke","lernziel":"zusammengesetzt"}],"teile":[{"k":"a","y":"zahl","f":{"text":"Plan 1: Der alte Spielplatz ist 10 m lang und 6 m breit. An einer Ecke wird ein Rechteck von 4 m Länge und 3 m Breite angebaut, es entsteht eine L-förmige Fläche (siehe Skizze). Wie groß ist der Spielplatz nach dem Anbau? Merke dir das Ergebnis für den Vergleich in Teil e.","grafik":{"typ":"figur","punkte":{"_A":[0,3],"_B":[6,3],"_C":[6,0],"_D":[10,0],"_E":[10,9],"_F":[0,9]},"flaeche":["_A","_B","_C","_D","_E","_F"],"linien":[["_A","_B",""],["_B","_C","3 m"],["_C","_D","4 m"],["_D","_E",""],["_E","_F","10 m"],["_F","_A","6 m"]],"rechter_winkel":[["_B","_C","_D"],["_C","_D","_E"],["_D","_E","_F"],["_E","_F","_A"],["_F","_A","_B"]]}},"o":{"wert":72,"einheit":"m²"},"c":"10 * 6 + 4 * 3","w":"Gegeben: altes Rechteck 10 m · 6 m, Anbau 4 m · 3 m. Gesucht: Fläche der L-Form. Ansatz: Fläche = altes Rechteck + Anbau. Rechnung: 10 · 6 = 60; 4 · 3 = 12; 60 + 12 = 72. Antwort: Der Spielplatz hat danach 72 m².","h":"Zerlege die L-Form in zwei Rechtecke und rechne beide Flächen aus.","bezug":{"thema_schluessel":"messen.flaechen_vielecke","lernziel":"zusammengesetzt"}},{"k":"b","y":"luecken","f":{"text":"Für Plan 2 beschreibst du den alten Spielplatz mit einer Variablen: Er ist x Meter breit (heute x = 6) und immer 4 m länger als breit, also (x + 4) Meter lang. Der Flächeninhalt ist A = x · (x + 4). Schreibe A ohne Klammer.","schablone":"A = □x² + □x","hinweis":"Trage die Zahl vor x² und die Zahl vor x ein, in dieser Reihenfolge"},"o":{"werte":[1,4]},"c":["1","4"],"w":"Verteilungsgesetz: a · (b + c) = a · b + a · c. Hier ist a = x, b = x und c = 4. Also x · (x + 4) = x · x + x · 4 = x² + 4x. Die Zahl vor x² ist 1, die Zahl vor x ist 4. Probe mit x = 6: 6 · 10 = 60 und 6² + 4 · 6 = 36 + 24 = 60.","h":"Das Verteilungsgesetz sagt, wie man eine Klammer auflöst, vor der ein Faktor steht. Was ist hier der Faktor vor der Klammer?","bezug":{"thema_schluessel":"terme.umformen","lernziel":"ausmultiplizieren"}},{"k":"c","y":"luecken","f":{"text":"Plan 2: Der Spielplatz wird breiter und länger. Die Breite wächst um 2 m, die Länge um 6 m. Die neuen Maße sind (x + 2) m und (x + 10) m. Schreibe den neuen Flächeninhalt A = (x + 2) · (x + 10) ohne Klammern.","schablone":"A = □x² + □x + □","hinweis":"Trage die drei Zahlen in dieser Reihenfolge ein: vor x², vor x, ohne x"},"o":{"werte":[1,12,20]},"c":["1","12","20"],"w":"(x + 2) · (x + 10) = x · x + x · 10 + 2 · x + 2 · 10 = x² + 10x + 2x + 20 = x² + 12x + 20. Probe mit x = 6: 8 · 16 = 128 und 36 + 72 + 20 = 128.","h":"Jedes Glied der ersten Klammer wird mit jedem Glied der zweiten multipliziert: vier Produkte. Danach fasst du die x-Glieder zusammen.","bezug":{"thema_schluessel":"terme.umformen_teil2","lernziel":"summe_mal_summe"}},{"k":"d","y":"auswahl","f":{"text":"Der alte Spielplatz hat die Fläche x² + 4x (Teil b), Plan 2 hat x² + 12x + 20 (Teil c). Der Unterschied ist (x² + 12x + 20) − (x² + 4x) = 8x + 20 Quadratmeter zusätzliche Fläche. Dafür wird Pflaster in Paketen zu je 4 m² geliefert; x ist eine ganze Zahl (in Metern). Welche Schreibweise zeigt dir sofort, wie viele Pakete du brauchst?"},"a":["4 · (2x + 20)","4 · (2x + 5)","4 · (8x + 20)","x · (8 + 20)"],"o":{"index":1},"w":"Herleitung: (x² + 12x + 20) − (x² + 4x) = x² − x² + 12x − 4x + 20 = 8x + 20. Der gemeinsame Faktor von 8x und 20 ist 4: 8x = 4 · 2x und 20 = 4 · 5, also 8x + 20 = 4 · (2x + 5). Die Zahl in der Klammer sagt, wie viele Pakete es sind; für jede ganze Zahl x ist sie ganz. Falsch: 4 · (2x + 20) ergibt 8x + 80 (die 20 wurde nicht durch 4 geteilt); 4 · (8x + 20) ergibt 32x + 80 (gar nichts geteilt); x · (8 + 20) ergibt 28x (x steckt nicht in der 20).","h":"Welche Zahl passt in 8x und in 20, sodass beide sich damit teilen lassen?","bezug":{"thema_schluessel":"terme.umformen_teil2","lernziel":"ausklammern"}},{"k":"e","y":"zahl","f":{"text":"Jetzt vergleichst du die beiden Pläne für x = 6. Plan 1 hat 72 m² (Teil a). Plan 2 hat die Fläche des alten Spielplatzes (6 m · 10 m) plus die zusätzlichen 8x + 20 Quadratmeter. Um wie viele Quadratmeter ist Plan 2 größer als Plan 1?"},"o":{"wert":56,"einheit":"m²"},"c":"6 * 10 + (8 * 6 + 20) - 72","w":"Gegeben: x = 6, Plan 1 = 72 m², alter Spielplatz 6 · 10 = 60 m², Zuwachs 8x + 20 = 8 · 6 + 20 = 68 m² (das sind 17 Pakete zu 4 m²). Gesucht: Plan 2 minus Plan 1. Rechnung: Plan 2 = 60 + 68 = 128 m²; 128 − 72 = 56. Probe: (6 + 2) · (6 + 10) = 8 · 16 = 128. Antwort: Plan 2 ist um 56 m² größer als Plan 1.","h":"Rechne zuerst die Fläche von Plan 2 aus und ziehe dann die 72 m² von Plan 1 ab.","bezug":{"thema_schluessel":"terme.umformen_teil2","lernziel":"ausklammern"}}]}$kj$::jsonb;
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
