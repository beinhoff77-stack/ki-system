-- Expedition Klasse 6 (als ENTWURF), Paket KL67: Regentonne (6-regentonne), einspielen als Entwurf. Erzeugt von tools/expedition_kl67_paket.py. Probelauf (v_probe = true, rollt ALLES zurück) oder Einspielen (v_probe = false).
-- NICHT ohne den ausdrücklichen Satz des Nutzers einspielen. Ein do-Block, eine Transaktion, kein BEGIN/COMMIT im Paket. Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe.
-- Start nur in einer frischen Transaktion (Abbruch, wenn schon eine Transaktionsnummer vergeben ist). Bindung: Ausgangszustand an md5 (Datei, Bezugs-Ids, vollständige Zeilen der übrigen Expeditionen, Funktionsstand);
-- Fingerabdruck ALLER Tabellen vor/nach, nur die Änderung dieser Operation ist ausgenommen.
do $kx$
declare
  v_probe boolean := false;
  v_key constant text := '6-regentonne';
  v_alle constant text[] := array['6-pizzaabend', '6-preisschilder', '6-rezept', '6-teppichboden', '6-regentonne', '6-groessenordnungen', '6-sparbuch', '6-klassenumfrage', '7-seerosenteich', '7-fliesenornament', '7-taxi_leihrad', '7-sportfest', '7-treffpunkt'];
  v_m_json constant text := 'e30d644aa25a82289a22787cc4f7a7fe';
  v_e_sx constant text := 'abad71931b5da89e2ebaf479cbf71a07'; v_e_sa constant text := 'e15c154045b7c5983d234bae8c3ec384';
  v_fremd_x constant text := '24|330449a66a898dd2864c6137c3687fd1'; v_fremd_a constant text := '105|e32daa0eccdf7d2e6655e806414ca41b';
  v_bez constant jsonb := '[{"sch":"groessen.einheiten","thema_id":25,"einheit_id":50},{"sch":"messen.flaechen_vielecke","thema_id":99,"einheit_id":93},{"sch":"messen.volumen","thema_id":100,"einheit_id":95}]'::jsonb;
  v_json constant jsonb := $kj${"schluessel":"6-regentonne","klasse":{"gym_by":6},"titel":"Regentonne","autor":"Claude (Auftrag Expeditionen Klasse 6 und 7)","einleitung":"Im Schulgarten steht eine quaderförmige Regentonne. Sie sammelt das Regenwasser vom Dach, mit dem die Beete gegossen werden. Du berechnest, wie viel hineinpasst, wie lange sie sich füllt und ob das Wasser für die Beete reicht.","voraussetzungen":[{"thema_schluessel":"messen.volumen","lernziel":"liter"},{"thema_schluessel":"messen.volumen","lernziel":"zusammengesetzt"},{"thema_schluessel":"messen.flaechen_vielecke","lernziel":"oberflaeche"},{"thema_schluessel":"groessen.einheiten","lernziel":"zeit"}],"teile":[{"k":"a","y":"zahl","f":{"text":"Die Regentonne ist innen 12 dm lang, 5 dm breit und 8 dm hoch. Wie viele Liter passen hinein, wenn sie ganz gefüllt wird? (1 dm³ = 1 Liter)"},"o":{"wert":480,"einheit":"l"},"c":"12 * 5 * 8","w":"Gegeben: 12 dm · 5 dm · 8 dm. Gesucht: Volumen in Liter. Ansatz: V = Länge · Breite · Höhe; 1 dm³ sind 1 l. Rechnung: 12 · 5 = 60; 60 · 8 = 480 dm³ = 480 l. Antwort: Es passen 480 Liter hinein.","h":"Volumen eines Quaders: Länge mal Breite mal Höhe. Ein Würfel mit 1 dm Kantenlänge fasst genau 1 Liter.","bezug":{"thema_schluessel":"messen.volumen","lernziel":"liter"}},{"k":"b","y":"zahl","f":{"text":"Neben die Tonne (480 l, Teil a) wird ein zweiter Behälter gestellt: ein Quader mit 5 dm Länge, 5 dm Breite und 8 dm Höhe. Wie viele Liter fassen beide Behälter zusammen?"},"o":{"wert":680,"einheit":"l"},"c":"12 * 5 * 8 + 5 * 5 * 8","w":"Gegeben: Tonne 12 · 5 · 8 dm, Behälter 5 · 5 · 8 dm. Gesucht: Gesamtvolumen in Liter. Ansatz: beide Quader einzeln berechnen und addieren. Rechnung: 12 · 5 · 8 = 480; 5 · 5 · 8 = 200; 480 + 200 = 680. Antwort: Zusammen fassen sie 680 Liter.","h":"Berechne beide Quader einzeln und zähle die Volumen zusammen.","bezug":{"thema_schluessel":"messen.volumen","lernziel":"zusammengesetzt"}},{"k":"c","y":"luecken","f":{"text":"Die Tonne (12 dm lang, 5 dm breit, 8 dm hoch) soll innen mit Folie ausgekleidet werden, oben bleibt sie offen. Berechne die Fläche des Bodens, der beiden langen Wände, der beiden kurzen Wände und die Gesamtfläche.","schablone":"Boden □ dm², lange Wände □ dm², kurze Wände □ dm², zusammen □ dm²","hinweis":"Trage die vier Zahlen in dieser Reihenfolge ein"},"o":{"werte":[60,192,80,332]},"c":["12 * 5","2 * 12 * 8","2 * 5 * 8","12 * 5 + 2 * 12 * 8 + 2 * 5 * 8"],"w":"Boden: 12 · 5 = 60. Lange Wände (2 Stück, 12 dm breit, 8 dm hoch): 2 · 12 · 8 = 192. Kurze Wände (2 Stück, 5 dm breit, 8 dm hoch): 2 · 5 · 8 = 80. Zusammen: 60 + 192 + 80 = 332. Ohne Deckel gehört keine Deckelfläche dazu.","h":"Eine offene Quader-Kiste hat einen Boden und vier Wände, aber keinen Deckel.","bezug":{"thema_schluessel":"messen.flaechen_vielecke","lernziel":"oberflaeche"}},{"k":"d","y":"zahl","f":{"text":"Die Tonne fasst 480 l (Teil a). Es regnet, und die Dachrinne bringt 64 Liter pro Stunde hinein. Nach wie vielen Minuten ist die leere Tonne voll?"},"o":{"wert":450,"einheit":"min"},"c":"480 / 64 * 60","w":"Gegeben: 480 l, 64 l je Stunde. Gesucht: Zeit in Minuten. Ansatz: Stunden berechnen, dann in Minuten umrechnen (1 h = 60 min). Rechnung: 480 : 64 = 7,5 h; 7,5 · 60 = 450 min. Antwort: Nach 450 Minuten (7 Stunden 30 Minuten) ist die Tonne voll.","h":"Rechne zuerst in Stunden. 0,5 Stunden sind wie viele Minuten?","bezug":{"thema_schluessel":"groessen.einheiten","lernziel":"zeit"}},{"k":"e","y":"auswahl","f":{"text":"Du gießt täglich drei volle Kannen zu je 12 Litern aus der ersten Tonne. Es kommt kein Wasser nach. Die Tonne ist voll mit 480 Litern (Teil a). Reicht das Wasser für 14 Tage?"},"a":["Ja, rund 13,3 Tage runde ich auf 14 volle Tage auf","Ja: 36 l · 14 = 480 l, das passt genau in die Tonne","Nein: 14 Tage brauchen 14 · 36 l = 504 l, das ist mehr als 480 l; es reicht nur für 13 volle Tage"],"o":{"index":2},"w":"Gegeben: 3 Kannen · 12 l am Tag, 480 l Vorrat, 14 Tage. Gesucht: Reicht das Wasser? Ansatz: Tagesverbrauch, dann Bedarf für 14 Tage. Rechnung: 3 · 12 = 36 l je Tag; 36 · 14 = 504 l; 480 : 36 ≈ 13,3. Antwort: 504 l sind mehr als 480 l, es reicht nur für 13 volle Tage (13 · 36 = 468 l). Falsch: „13,3 Tage auf 14 aufrunden“ geht nicht, denn nach 13 Tagen sind erst 468 l verbraucht und nur noch 12 l übrig, für den 14. Tag fehlen 24 l (man darf hier nur abrunden); „36 · 14 = 480“ ist ein Rechenfehler (richtig 504).","h":"Rechne aus, wie viel Wasser 14 Tage brauchen, und vergleiche mit 480 l.","bezug":{"thema_schluessel":"messen.volumen","lernziel":"liter"}}]}$kj$::jsonb;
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
