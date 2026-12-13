-- Expedition Klasse 7, Paket K7: Preisentwicklung (7-preisentwicklung), einspielen als Entwurf. Erzeugt von tools/expedition_paket.py. Probelauf (v_probe = true, rollt ALLES zurück) oder Einspielen (v_probe = false).
-- NICHT ohne den ausdrücklichen Satz des Nutzers einspielen. Ein do-Block, eine Transaktion, kein BEGIN/COMMIT. Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe.
-- Bindung: Ausgangszustand an md5 (Datei, Bezugs-Ids, vollständige Zeilen der übrigen Expeditionen, Funktionsstand); Fingerabdruck ALLER Tabellen vor/nach, nur die Änderung dieser Operation ist ausgenommen.
do $kx$
declare
  v_probe boolean := false;
  v_key constant text := '7-preisentwicklung';
  v_drei constant text[] := array['7-spielplatz', '7-preisentwicklung', '7-pflasterplatz'];
  v_m_json constant text := '35d2569568111aad8316637d4914e9f6';
  v_e_sx constant text := '0624c882c7b72636e53e953a74b2d9e8'; v_e_sa constant text := 'c661f639004319d17251e89875fe32c7';
  v_fremd_x constant text := '21|0d448da52001514e04ee2c8e8875e4c0'; v_fremd_a constant text := '90|e6f522b20895f4f4786e80a2c0a1c845';
  v_bez constant jsonb := '[{"sch":"bruch.prozent","thema_id":24,"einheit_id":11},{"sch":"bruch.prozent_grundwert","thema_id":94,"einheit_id":55},{"sch":"finanzen.zinsen","thema_id":71,"einheit_id":2}]'::jsonb;
  v_json constant jsonb := $kj${"schluessel":"7-preisentwicklung","klasse":{"gym_by":7},"titel":"Preisentwicklung","autor":"Claude (Auftrag Expeditionen Klasse 7)","einleitung":"Du sparst auf ein Fahrrad. Im Laden kostet es 480 €. Doch Preise bleiben nicht das ganze Jahr gleich, und auch dein Erspartes auf dem Konto verändert sich. Du rechnest nach, was wirklich passiert.","voraussetzungen":[{"thema_schluessel":"bruch.prozent_grundwert","lernziel":"zurueck"},{"thema_schluessel":"bruch.prozent_grundwert","lernziel":"mehrfach"},{"thema_schluessel":"bruch.prozent","lernziel":"rabatt_aufschlag"},{"thema_schluessel":"finanzen.zinsen","lernziel":"zinssatz"}],"teile":[{"k":"a","y":"zahl","f":{"text":"Im Frühjahr wird dein Wunschfahrrad um 10 % teurer. Vorher kostete es 480 €. Was kostet es jetzt?"},"o":{"wert":528,"einheit":"€"},"c":"480 * 1.1","w":"Gegeben: alter Preis 480 €, Aufschlag 10 %. Gesucht: neuer Preis. Ansatz: neuer Preis = 110 % vom alten Preis = 480 · 1,1. Rechnung: 480 · 1,1 = 528. Antwort: Das Fahrrad kostet jetzt 528 €.","h":"10 % mehr bedeutet: 110 % des alten Preises, also mal 1,1.","bezug":{"thema_schluessel":"bruch.prozent","lernziel":"rabatt_aufschlag"}},{"k":"b","y":"luecken","f":{"text":"Im Sommer gibt es auf den Preis von 528 € einen Rabatt von 20 %. Wie viel Prozent des Preises von 480 € zahlst du dann insgesamt? Rechne in zwei Schritten: Der Preis im Frühjahr ist ein Anteil des alten Preises, der Preis im Sommer ein Anteil des Frühjahrspreises.","schablone":"Frühjahr: □ % des alten Preises. Sommer: □ % des Frühjahrspreises. Zusammen: □ % von 480 €.","hinweis":"Trage drei ganze Zahlen ein, in dieser Reihenfolge: Prozentsatz Frühjahr, Prozentsatz Sommer, Prozentsatz insgesamt"},"o":{"werte":[110,80,88]},"c":["100 + 10","100 - 20","(100 + 10) * (100 - 20) / 100"],"w":"Plus 10 % bedeutet 110 % des alten Preises, minus 20 % bedeutet 80 % des Preises davor. Der Rabatt bezieht sich auf den schon erhöhten Preis, deshalb werden die Anteile multipliziert: 1,1 · 0,8 = 0,88, also 88 % von 480 € (das sind 422,40 €). Die Prozentsätze dürfen nicht einfach addiert werden: +10 und −20 wären −10 %, das stimmt nicht.","h":"Zuschlag: 100 % plus Prozentsatz. Rabatt: 100 % minus Prozentsatz. Für den Gesamtanteil multiplizierst du die beiden Anteile.","bezug":{"thema_schluessel":"bruch.prozent_grundwert","lernziel":"mehrfach"}},{"k":"c","y":"zahl","f":{"text":"Dein Freund spart auf ein anderes Fahrrad. Das wurde um 10 % teurer und kostet jetzt 330 €. Was hat es vor der Preiserhöhung gekostet?"},"o":{"wert":300,"einheit":"€"},"c":"330 / 1.1","w":"Gegeben: neuer Preis 330 €, das sind 110 % des alten Preises. Gesucht: alter Preis (Grundwert). Ansatz: alter Preis = 330 : 1,1. Rechnung: 330 : 1,1 = 300. Antwort: Es kostete vorher 300 €. Probe: 300 · 1,1 = 330.","h":"Die 330 € sind 110 %, nicht 100 %. Du suchst die 100 %.","bezug":{"thema_schluessel":"bruch.prozent_grundwert","lernziel":"zurueck"}},{"k":"d","y":"zahl","f":{"text":"Dein Freund hätte die 300 € aus Teil c vor einem Jahr aufs Sparbuch legen können. Dort hätte er nach einem Jahr 9 € Zinsen bekommen. Wie hoch ist der Zinssatz pro Jahr? Gib ihn in Prozent an."},"o":{"wert":3,"einheit":"%"},"c":"9 / 300 * 100","w":"Gegeben: Kapital 300 € (der frühere Preis aus Teil c), Zinsen 9 € in einem Jahr. Gesucht: Zinssatz in Prozent. Ansatz: Zinssatz = Zinsen : Kapital. Rechnung: 9 : 300 = 0,03 = 3 %. Antwort: Der Zinssatz beträgt 3 %. Zum Vergleich: Mit den Zinsen hätte er 309 €, das reicht noch nicht für den neuen Preis von 330 €.","h":"Zinssatz = Zinsen geteilt durch Kapital, dann als Prozent schreiben. Das Kapital kennst du aus Teil c.","bezug":{"thema_schluessel":"finanzen.zinsen","lernziel":"zinssatz"}},{"k":"e","y":"auswahl","f":{"text":"Ein Laden wirbt: „Erst 10 % teurer, dann 10 % Rabatt – am Ende kostet es wieder so viel wie am Anfang!“ Stimmt das?"},"a":["Ja, +10 % und −10 % heben sich auf.","Nein, du zahlst 1 % weniger als am Anfang, denn 1,1 · 0,9 = 0,99.","Nein, du zahlst 1 % mehr als am Anfang, denn 1,1 · 0,9 = 1,01.","Nein, du zahlst 10 % weniger als am Anfang, denn nur der Rabatt zählt."],"o":{"index":1},"w":"Beide Änderungen verwenden verschiedene Grundwerte: Der Aufschlag bezieht sich auf den alten Preis, der Rabatt auf den schon erhöhten Preis. Gesamtfaktor 1,1 · 0,9 = 0,99, also 99 % vom Anfangspreis, das ist 1 % weniger. Beispiel: 100 € → 110 € → 99 €. Falsch: „heben sich auf“ addiert die Prozente (+10 − 10 = 0); 1,01 ist ein Rechenfehler; „10 % weniger“ vergisst den Aufschlag.","h":"Probiere es mit 100 € aus: erst plus 10 %, dann vom neuen Preis minus 10 %.","bezug":{"thema_schluessel":"bruch.prozent_grundwert","lernziel":"mehrfach"}}]}$kj$::jsonb;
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
