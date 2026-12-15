-- Expedition Klasse 7 (als ENTWURF), Paket KL67: Treffpunkt im Park (7-treffpunkt), einspielen als Entwurf. Erzeugt von tools/expedition_kl67_paket.py. Probelauf (v_probe = true, rollt ALLES zurück) oder Einspielen (v_probe = false).
-- NICHT ohne den ausdrücklichen Satz des Nutzers einspielen. Ein do-Block, eine Transaktion, kein BEGIN/COMMIT im Paket. Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe.
-- Start nur in einer frischen Transaktion (Abbruch, wenn schon eine Transaktionsnummer vergeben ist). Bindung: Ausgangszustand an md5 (Datei, Bezugs-Ids, vollständige Zeilen der übrigen Expeditionen, Funktionsstand);
-- Fingerabdruck ALLER Tabellen vor/nach, nur die Änderung dieser Operation ist ausgenommen.
do $kx$
declare
  v_probe boolean := false;
  v_key constant text := '7-treffpunkt';
  v_alle constant text[] := array['6-pizzaabend', '6-preisschilder', '6-rezept', '6-teppichboden', '6-regentonne', '6-groessenordnungen', '6-sparbuch', '6-klassenumfrage', '7-seerosenteich', '7-fliesenornament', '7-taxi_leihrad', '7-sportfest', '7-treffpunkt'];
  v_m_json constant text := '65691aad819b27378df94cf0dfa4efec';
  v_e_sx constant text := '8f7b1d6da79c5f17ceb667b4b2ca08da'; v_e_sa constant text := 'e59229eb3fcdfca72bf6060181ef63f3';
  v_fremd_x constant text := '24|330449a66a898dd2864c6137c3687fd1'; v_fremd_a constant text := '105|e32daa0eccdf7d2e6655e806414ca41b';
  v_bez constant jsonb := '[{"sch":"abbildungen.kongruenz","thema_id":46,"einheit_id":54},{"sch":"geometrie.konstruktion","thema_id":44,"einheit_id":57},{"sch":"geometrie.kreis","thema_id":45,"einheit_id":58}]'::jsonb;
  v_json constant jsonb := $kj${"schluessel":"7-treffpunkt","klasse":{"gym_by":7},"titel":"Treffpunkt im Park","autor":"Claude (Auftrag Expeditionen Klasse 6 und 7)","einleitung":"Im Park stehen drei Bänke A, B und C. Die Bänke A und B sind 8 m voneinander entfernt, die Bänke A und C 6 m, und bei A bilden die Wege einen rechten Winkel. Der Parkwart sucht einen Treffpunkt, der von allen drei Bänken gleich weit entfernt ist.","voraussetzungen":[{"thema_schluessel":"abbildungen.kongruenz","lernziel":"mittelsenkrechte"},{"thema_schluessel":"geometrie.konstruktion","lernziel":"planfigur"},{"thema_schluessel":"geometrie.kreis","lernziel":"thales"},{"thema_schluessel":"geometrie.kreis","lernziel":"umkreis_inkreis"}],"teile":[{"k":"a","y":"zahl","f":{"text":"Die Bänke A und B sind 8 m voneinander entfernt. Alle Punkte, die von A und B gleich weit entfernt sind, liegen auf der Mittelsenkrechten von AB. Wie weit ist von A aus der Punkt entfernt, an dem die Mittelsenkrechte die Strecke AB schneidet?"},"o":{"wert":4,"einheit":"m"},"c":"8 / 2","w":"Gegeben: AB = 8 m. Gesucht: Abstand von A bis zum Schnittpunkt der Mittelsenkrechten mit AB. Ansatz: Die Mittelsenkrechte geht durch den Mittelpunkt der Strecke. Rechnung: 8 m : 2 = 4 m. Antwort: 4 m.","h":"Die Mittelsenkrechte steht senkrecht auf der Strecke und halbiert sie.","bezug":{"thema_schluessel":"abbildungen.kongruenz","lernziel":"mittelsenkrechte"}},{"k":"b","y":"zahl","f":{"text":"Planfigur: Das Dreieck ABC hat bei A einen rechten Winkel (AB = 8 m, AC = 6 m). Bei A sind es 90°, bei C rund 53°. Wie groß ist β bei B ungefähr? Gib ganze Grad an."},"o":{"wert":37,"einheit":"°"},"c":"180 - 90 - 53","w":"Gegeben: α = 90°, γ ≈ 53°. Gesucht: β in ganzen Grad. Ansatz: Die Winkelsumme im Dreieck beträgt 180°. Rechnung: 90° + 53° = 143°; 180° − 143° = 37°. Antwort: β ≈ 37°. (Gegenprobe: Die kürzere Kathete AC liegt gegenüber von B, also ist der Winkel bei B der kleinere.)","h":"Zeichne eine Planfigur und beschrifte die Winkel. Die drei Winkel eines Dreiecks ergeben zusammen 180°.","bezug":{"thema_schluessel":"geometrie.konstruktion","lernziel":"planfigur"}},{"k":"c","y":"zahl","f":{"text":"Bei A ist ein rechter Winkel. Nach der Umkehrung des Satzes von Thales liegt A deshalb auf dem Kreis, dessen Durchmesser die Strecke BC ist. Die Strecke BC ist 10 m lang. Wie groß ist der Radius dieses Thaleskreises?"},"o":{"wert":5,"einheit":"m"},"c":"10 / 2","w":"Gegeben: rechter Winkel bei A, BC = 10 m. Gesucht: Radius des Thaleskreises. Ansatz: Nach der Umkehrung des Satzes von Thales ist BC der Durchmesser, der Radius die Hälfte. Rechnung: 10 m : 2 = 5 m. Antwort: Der Radius beträgt 5 m.","h":"Die Hypotenuse BC ist der Durchmesser des Thaleskreises, der Radius ist halb so lang.","bezug":{"thema_schluessel":"geometrie.kreis","lernziel":"thales"}},{"k":"d","y":"zahl","f":{"text":"Der Thaleskreis (Radius 5 m, Teil c) ist zugleich der Umkreis des Dreiecks ABC. Um ihn wird ein Absperrband gelegt. Wie lang ist das Band (Umfang)? Nutze U = 2 · π · r und rechne mit π ≈ 3,14."},"o":{"wert":31.4,"einheit":"m"},"c":"2 * 3.14 * 5","w":"Gegeben: Radius r = 5 m, π ≈ 3,14. Gesucht: Umfang des Umkreises. Ansatz: U = 2 · π · r. Rechnung: 2 · 3,14 = 6,28; 6,28 · 5 = 31,4. Antwort: Das Band ist etwa 31,4 m lang.","h":"Der Umfang eines Kreises ist 2 mal π mal Radius.","bezug":{"thema_schluessel":"geometrie.kreis","lernziel":"umkreis_inkreis"}},{"k":"e","y":"auswahl","f":{"text":"Der Treffpunkt M soll von den drei Bänken A, B und C gleich weit entfernt sein (rechter Winkel bei A, BC = 10 m). Wo liegt M?"},"a":["In der Mitte von BC, 5 m von jeder Bank: M ist der Mittelpunkt des Umkreises (Schnittpunkt der Mittelsenkrechten)","Im Schnittpunkt der Winkelhalbierenden, weil dort der Abstand zu den Seiten gleich ist","In der Mitte von AC, 3 m von A entfernt"],"o":{"index":0},"w":"Gegeben: rechtwinkliges Dreieck, Thaleskreis über BC mit Radius 5 m. Gesucht: Punkt mit gleichem Abstand zu A, B und C. Ansatz: Das ist der Umkreismittelpunkt, der Schnittpunkt der Mittelsenkrechten. Im rechtwinkligen Dreieck liegt er nach der Umkehrung des Satzes von Thales in der Mitte der Hypotenuse BC. Rechnung: MB = MC = 10 : 2 = 5 m, und MA ist ebenfalls der Radius 5 m. Antwort: M liegt in der Mitte von BC. Falsch: Der Schnittpunkt der Winkelhalbierenden ist der Inkreismittelpunkt (gleicher Abstand zu den Seiten, nicht zu den Ecken); die Mitte von AC hat nur zu A und C gleichen Abstand (3 m), aber zu B nicht.","h":"Gleicher Abstand zu den Ecken: Wo schneiden sich die Mittelsenkrechten? Im rechtwinkligen Dreieck hilft die Umkehrung des Satzes von Thales.","bezug":{"thema_schluessel":"geometrie.kreis","lernziel":"umkreis_inkreis"}}]}$kj$::jsonb;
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
