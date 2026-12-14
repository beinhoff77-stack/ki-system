-- H3-Lücken Tranche 2 (strecken) (ETAPPE): schaltet sichtbar: Aufgaben, Etappe strecken (Pflicht, nach parameter), Kann-Satz, Stadt, nicht-schwer-Kennzeichnung
-- Erzeugt von tools/h3_luecken_t2.py. Ein do-Block; nur auf ausdrücklichen Satz des Projektleiters. Probe = Einspielen bis auf v_probe. Reihenfolge A, B, C, RF, ETAPPE; Rücknahme umgekehrt.
do $h3e$
declare
  v_chain boolean;
  v_probe boolean := false;
  v_x constant jsonb := $h3j${"et":{"lernziel":"strecken","titel":"Der Streckfaktor a","regel":"Bei y = a · x² gilt a = y : x². Je größer |a|, desto ⟦enger⟧ ist die Parabel; ein negatives a öffnet sie nach unten.","bild":{"typ":"koordinaten","x":[-4,4],"y":[-9,9],"graphen":[{"art":"poly","k":[0,0,1],"name":"y = x²"},{"art":"poly","k":[0,0,2],"name":"y = 2x²"},{"art":"poly","k":[0,0,-0.5],"name":"y = −0,5x²"}]},"schritte":[{"text":"Gegeben: Die Parabel y = a · x² geht durch P(2 | 6). Setze P ein: 6 = a · 2² = a · 4.","bild":{"punkte":[{"x":2,"y":6,"name":"P(2 | 6)"}]}},{"text":"Teile durch x²: a = 6 : 4 = ⟦1,5⟧. Wegen 1,5 > 1 ist die Parabel enger als y = x².","bild":{"graphen":[{"art":"poly","k":[0,0,1],"name":"y = x²"},{"art":"poly","k":[0,0,1.5],"name":"y = 1,5x²"}],"punkte":[{"x":2,"y":6,"name":"P(2 | 6)"}]}},{"text":"Umgekehrt: Für y = 1,5x² an der Stelle x = −2 quadrierst du zuerst: (−2)² = 4. Dann mal 1,5: y = ⟦6⟧."},{"text":"Zwei Parabeln vergleichst du über den Betrag von a: Bei y = −4x² und y = 3x² ist |−4| = 4 größer als 3. Also ist y = −4x² die engere (und nach unten geöffnet)."}],"fehler":"y = 2x² für x = −2 nicht als (2 · (−2))² = 16 rechnen. Erst ⟦quadrieren⟧: (−2)² = 4, dann mal 2: y = 8.","einstieg":"Zwei Scheinwerfer-Spiegel haben beide die Form y = a · x², aber der eine ist viel enger gebogen. Die Zahl a, der ⟦Streckfaktor⟧, legt fest, wie eng oder weit die Parabel ist. Du lernst, a aus einem Punkt zu berechnen.","woerter":[["Streckfaktor","die Zahl a in y = a · x²; sie bestimmt, wie eng oder weit die Parabel ist"],["enger und weiter","enger: |a| > 1, die y-Werte wachsen schneller; weiter: |a| < 1"],["Betrag","der Abstand zur 0 ohne Vorzeichen: |−4| = 4"]]},"tf":{"k":"strecken","text":"Streckfaktor a bestimmen und vergleichen","lernziele":["strecken"]},"kann":"bei y = a · x² den Streckfaktor a aus einem Punkt berechnen und Parabeln nach ihrer Enge vergleichen","stadt":{"art":"etappe","land_id":44,"thema_id":35,"einheit_id":19,"lernziel":"strecken","name":"Kirkuk","breite":35.46806,"laenge":44.39222,"geonames_id":94787,"geonames_name":"Kirkuk","reihenfolge":3,"kuer_vorschlag":null},"ns":[{"r":52,"k":"H3T2ST:funktionen.quadratisch#52","g":"Zwei Beträge von a vergleichen genügt; ein Schritt."}],"q":"h3-luecken-t2: nicht schwer"}$h3j$::jsonb;
  v_m_alt constant text := '0416ac223e73a143c8b0c0a1c077a5f8'; v_m_neu constant text := '8ae710bfd44559180a1a714a3dfd708d'; v_sn constant text := $s$select md5(string_agg((to_jsonb(s) || jsonb_build_object('breite', trim_scale(s.breite), 'laenge', trim_scale(s.laenge)))::text, '|' order by s.reihenfolge)) from schule.reise_stadt s where s.land_id = 44 and s.art = 'etappe' and s.id is distinct from $1$s$; v_n_auf constant int := 30; v_fbh constant text := '1e9b6bb0d2a06409afc4e1e651055481';
  v_st_alt constant text := '5b36a838b969e5ab816466242c8bb8e8'; v_st_neu constant text := 'f8065f9875d4a05152693471f15e666b'; v_nsx constant text := 'd544fccf35d86a6f1c52a5aed0f803b4';
  v_hz constant jsonb := '[[0, ""], [10, "b45d5d965e02940bd5463b0c5d7b9fc1"], [18, "a269bacc9bc763d9344597f5d1c09344"], [30, "24e255d636cfaa8a4cb93803357f25b8"], [30, "d0928f372d29234b3609c417a7f127af"]]'::jsonb;
  v_tabs constant text[] := array['aufgabe', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_vtest', 'aufgabe_nicht_schwer', 'einheit', 'thema', 'etappe_text', 'reise_stadt', 'reise_land', 'zuordnung', 'voraussetzung', 'block', 'block_thema', 'karte_stand', 'lernziel_stand', 'versuch', 'misch_ausgabe', 'sterne', 'route', 'testsitzung', 'rueckmeldung', 'wiederholung', 'lernender', 'regel', 'abgelegt', 'besprochen', 'flug_erstabschluss', 'wdh_runde', 'wdh_runde_etappe', 'wdh_staffel_sicherung', 'cockpit_besprechung_etappe', 'cockpit_np_erstwert', 'cockpit_np_ausgabe'];
  v_f text[] := '{}'; v_xid xid; v_e bigint[]; v_row schule.einheit; v_vor jsonb; v_nach jsonb; v_sql text; v_fp_vor text[]; v_fp_nach text[]; v_n int; v_i int; v_j int; v_h text; v_ids bigint[]; v_pre bigint[] := '{}';
  v_audit jsonb := '{}'; r record; tab text; cnt bigint; v_z text; v_bericht jsonb; v_ist_h text; v_a schule.aufgabe; v_g schule.aufgabe_fehlbild; v_b jsonb; v_inh jsonb; v_pos int; v_nst bigint; v_nsh int; v_land bigint[]; v_st_id bigint; v_nrg int; v_nfb int; v_nls int; v_p text;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_chain := pg_current_xact_id_if_assigned() is not null; v_xid := pg_current_xact_id()::xid;
  if exists (select 1 from unnest(v_tabs) t where to_regclass('schule.' || t) is null) then
    raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: eine der 34 geprüften Tabellen fehlt'; end if;
  if (select md5(string_agg(c.relname || '.' || t.tgname || '.' || t.tgenabled::text || '.' || pg_get_triggerdef(t.oid) || '.' || md5(p.prosrc), ' ; ' order by c.relname, t.tgname)) from pg_trigger t join pg_class c on c.oid = t.tgrelid join pg_proc p on p.oid = t.tgfoid
       where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal and c.relname in ('aufgabe', 'einheit', 'etappe_text', 'reise_stadt', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_nicht_schwer', 'lernziel_stand')) is distinct from '1f900da7cccc361d207f1dce89c849a0' then
    raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: Auslöser (Definition, Funktion, Aktivierung) nicht wie geprüft'; end if;
  v_e := array(select e.id from schule.einheit e where e.thema_id = 35 and e.status <> 'ersetzt' order by e.id);
  if v_e is distinct from array[19]::bigint[] then raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: Thema 35 hat nicht nur Einheit 19 (%)', v_e; end if;
  select * into v_row from schule.einheit e where e.id = 19 for no key update;
  if array(select e.id from schule.einheit e where e.thema_id = 35 and e.status <> 'ersetzt' order by e.id) is distinct from v_e then
    raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: Einheiten nach dem Sperren andere'; end if;
  if v_row.status is distinct from 'freigegeben' or v_row.version is distinct from 1 then
    raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: Einheit 19 nicht freigegeben/Version 1 (Status %, Version %)', v_row.status, v_row.version; end if;
  v_vor := to_jsonb(v_row);
  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), ''), coalesce(array_agg(a.id order by a.id), '{}') into v_n, v_h, v_ids
    from schule.aufgabe a where a.einheit_id = 19 and (a.variante_gruppe = 'strecken' or a.teilfaehigkeit = 'strecken');
  v_i := (select q.i - 1 from jsonb_array_elements(v_hz) with ordinality q(x, i) where (q.x->>0)::int = v_n and q.x->>1 = v_h);
  if v_i is null then raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: Aufgaben der Etappe strecken (alle, auch gesperrte) in keinem erwarteten Zustand (% Zeilen, md5 %)', v_n, v_h; end if;
  if (v_i = 4) is distinct from exists (select 1 from jsonb_array_elements(v_row.inhalt->'etappen') q where q->>'lernziel' = 'strecken') then
    raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: Etappe im Inhalt und Sichtbarkeit der Aufgaben passen nicht zusammen (Zustand %)', v_i; end if;
  if exists (select 1 from unnest(array['antwort_bewerten(schule.aufgabe, jsonb)', 'fehlbild_finden(schule.aufgabe, jsonb)', 'fehlbild_probeantwort(schule.aufgabe, text, integer, text)', 'aufgabe_schwer_zaehlt(schule.aufgabe)', 'aufgabe_zaehlt(schule.aufgabe)', 'wd_regel(text, integer)', 'karte_ziel(bigint, text)', 'karte_typen_noetig(bigint, text)', 'karte_schwer_noetig(bigint, text)']) f where to_regprocedure('schule.' || f) is null) then raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: Pflichtfunktion der App fehlt (antwort_bewerten, fehlbild_*, aufgabe_schwer_zaehlt, karte_*)'; end if;
  if v_i < 3 then raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: die 30 Aufgaben (AUF_A/B/C) fehlen oder weichen ab (Zustand %)', v_i; end if;
  v_z := case when v_i = 3 then 'alt' else 'neu' end;
  if md5(coalesce(v_row.inhalt::text, '')) is distinct from (case v_z when 'alt' then v_m_alt else v_m_neu end) then
    raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: Inhalt von Einheit 19 weder Vorzustand noch Zustand nach dem Paket (md5 %)', md5(coalesce(v_row.inhalt::text, '')); end if;
  select count(*) into v_nrg from schule.aufgabe_regel q0 where q0.aufgabe_id = any(v_ids) and q0.regel = 'id.funktionen.gleichung_form';
  select count(*), md5(string_agg(a.reihenfolge || (to_jsonb(f) - 'am' - 'aufgabe_id')::text, ';' order by a.reihenfolge, f.nr)) into v_nfb, v_ist_h from schule.aufgabe_fehlbild f join schule.aufgabe a on a.id = f.aufgabe_id where a.id = any(v_ids);
  if v_nrg <> v_n_auf or v_nfb <> 43 or v_ist_h is distinct from v_fbh then
    raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: Regel/Fehlbilder der Aufgaben (Paket RF) fehlen oder weichen ab (% Regeln, % Fehlbilder)', v_nrg, v_nfb; end if;
  v_land := array(select l.id from schule.reise_land l where l.thema_id = 35 and l.art = 'flug' order by l.id);
  if v_land is distinct from array[44]::bigint[] then raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: Reise-Land von Thema 35 nicht eindeutig (%)', v_land; end if;
  perform 1 from schule.reise_stadt s where s.land_id = 44 order by s.id for update;   
  v_nst := (select s.id from schule.reise_stadt s where s.thema_id = 35 and s.lernziel = 'strecken');
  v_pos := (select o from jsonb_array_elements(v_row.inhalt->'etappen') with ordinality q(x, o) where x->>'lernziel' = 'parameter') + 1;
  execute v_sn into v_h using v_nst;
  if v_z = 'alt' then
    if v_nst is not null or exists (select 1 from schule.etappe_text t where t.thema_id = 35 and t.lernziel = 'strecken') or exists (select 1 from schule.reise_stadt s where s.geonames_id = (v_x#>>'{stadt,geonames_id}')::bigint)
       or exists (select 1 from schule.aufgabe_nicht_schwer n where n.aufgabe_id = any(v_ids)) or v_pos is distinct from (v_x#>>'{stadt,reihenfolge}')::int or v_h is distinct from v_st_alt then
      raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: Stadt, Kann-Satz, GeoNames-Nr. oder Kennzeichnung schon da, Position ungleich 3 oder die 9 Städte nicht wie geprüft'; end if;
  elsif (select to_jsonb(s) - 'id' from schule.reise_stadt s where s.id = v_nst) is distinct from v_x->'stadt' or (select t.kann from schule.etappe_text t where t.thema_id = 35 and t.lernziel = 'strecken') is distinct from v_x->>'kann' or v_h is distinct from v_st_neu or not ((select md5(string_agg(a.reihenfolge || '|' || n.schluessel || '|' || n.grund || '|' || n.quelle, ';' order by a.reihenfolge)) from schule.aufgabe_nicht_schwer n join schule.aufgabe a on a.id = n.aufgabe_id where n.aufgabe_id = any(v_ids)) is not distinct from v_nsx) then
    raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: Etappe schon aktiv, aber Stadt (alle Felder), Kann-Satz, Städte oder Kennzeichnung nicht wie im Paket (Teilstand)'; end if;
  v_sql := 'select array[' || (select string_agg(format('(select md5(coalesce(string_agg(md5(%s), %L order by md5(%s)), %L)) from schule.%I x%s)', case t.n when 'reise_stadt' then '(to_jsonb(x) - ''reihenfolge'' || jsonb_build_object(''rf'', x.reihenfolge - (case when x.land_id = 44 and x.art = ''etappe'' and x.reihenfolge > $3 then 1 else 0 end)))::text' when 'einheit' then '(case when x.id = 19 then to_jsonb(x) - ''inhalt'' else to_jsonb(x) end)::text' else 'x::text' end, '|', case t.n when 'reise_stadt' then '(to_jsonb(x) - ''reihenfolge'' || jsonb_build_object(''rf'', x.reihenfolge - (case when x.land_id = 44 and x.art = ''etappe'' and x.reihenfolge > $3 then 1 else 0 end)))::text' when 'einheit' then '(case when x.id = 19 then to_jsonb(x) - ''inhalt'' else to_jsonb(x) end)::text' else 'x::text' end, '', t.n, case t.n when 'aufgabe' then ' where x.id <> all($1)' when 'etappe_text' then ' where (x.thema_id, x.lernziel) is distinct from (35, ''strecken'')' when 'reise_stadt' then ' where x.id <> all($2)' when 'aufgabe_nicht_schwer' then ' where x.aufgabe_id <> all($1)' else '' end), ', ' order by t.o)
            from unnest(v_tabs) with ordinality t(n, o) where to_regclass('schule.' || t.n) is not null) || ']';
  execute v_sql into v_fp_vor using v_ids, array[coalesce(v_nst, 0)], case when v_z = 'neu' then v_pos else 2147483647 end;
  v_nsh := (select count(*) from schule.reise_stadt s where s.land_id = 44 and s.art = 'etappe' and s.reihenfolge >= v_pos);
  if v_z = 'alt' then
    v_inh := v_row.inhalt;
    v_inh := jsonb_set(v_inh, '{etappen}', (select jsonb_agg(q.x order by q.k) from (select x, o * 2 k from jsonb_array_elements(v_inh->'etappen') with ordinality q(x, o) union all select v_x->'et', (v_pos - 1) * 2 + 1) q));
    v_inh := jsonb_set(v_inh, '{abschnitte}', (select jsonb_agg(case when ab->'lernziele' ? 'parameter' and not ab->'lernziele' ? 'strecken'
        then jsonb_set(ab, '{lernziele}', (select jsonb_agg(l order by k) from (select l, o * 2 k from jsonb_array_elements(ab->'lernziele') with ordinality q2(l, o) union all select to_jsonb('strecken'::text), (select o * 2 + 1 from jsonb_array_elements_text(ab->'lernziele') with ordinality q3(l, o) where l = 'parameter')) z)) else ab end order by o)
        from jsonb_array_elements(v_inh->'abschnitte') with ordinality q(ab, o)));
    v_inh := jsonb_set(v_inh, '{teilfaehigkeiten}', (v_inh->'teilfaehigkeiten') || jsonb_build_array(v_x->'tf'));
    foreach v_p in array array['{bewertung,lernziele_pflicht}'] loop v_inh := jsonb_set(v_inh, v_p::text[], (select coalesce(jsonb_agg(x->>'lernziel' order by o), '[]') from jsonb_array_elements(v_inh->'etappen') with ordinality q(x, o) where x->>'lernziel' = 'strecken' or (v_inh#>v_p::text[]) ? (x->>'lernziel'))); end loop;
    update schule.einheit set status = 'geprueft' where id = 19;
    update schule.aufgabe set freigegeben = true where id = any(v_ids);
    update schule.einheit set inhalt = v_inh where id = 19;
    update schule.einheit set status = 'freigegeben' where id = 19;
    insert into schule.etappe_text (thema_id, lernziel, kann, geaendert_am) values (35, 'strecken', v_x->>'kann', now());
    update schule.reise_stadt set reihenfolge = reihenfolge + 1000 where land_id = 44 and art = 'etappe' and reihenfolge >= v_pos;
    update schule.reise_stadt set reihenfolge = reihenfolge - 999 where land_id = 44 and art = 'etappe' and reihenfolge >= 1000;
    insert into schule.reise_stadt (art, land_id, thema_id, einheit_id, lernziel, name, breite, laenge, geonames_id, geonames_name, reihenfolge, kuer_vorschlag)
      select s.art, s.land_id, s.thema_id, s.einheit_id, s.lernziel, s.name, s.breite, s.laenge, s.geonames_id, s.geonames_name, s.reihenfolge, s.kuer_vorschlag from jsonb_populate_record(null::schule.reise_stadt, v_x->'stadt') s returning id into v_st_id;
    insert into schule.aufgabe_nicht_schwer (aufgabe_id, schluessel, grund, quelle, am)
      select a.id, x->>'k', x->>'g', v_x->>'q', now() from jsonb_array_elements(v_x->'ns') x join schule.aufgabe a on a.id = any(v_ids) and a.reihenfolge = (x->>'r')::int and a.pool = 'uebung';
  else v_st_id := v_nst; end if;
  v_nst := v_st_id;

  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), '') into v_n, v_h from schule.aufgabe a where a.einheit_id = 19 and (a.variante_gruppe = 'strecken' or a.teilfaehigkeit = 'strecken');
  if (v_n::text, v_h) is distinct from (v_hz->4->>0, v_hz->4->>1) then v_f := v_f || format('Aufgaben nicht im Zustand 4 (%s Zeilen)', v_n); end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 19;
  if (v_nach - 'inhalt') is distinct from (v_vor - 'inhalt') then v_f := array_append(v_f, 'Einheitszeile 19 außer inhalt verändert'); end if;
  if md5((v_nach->'inhalt')::text) is distinct from v_m_neu then v_f := v_f || format('Inhalt nicht wie erwartet (md5 %s)', md5((v_nach->'inhalt')::text)); end if;
  execute v_sn into v_h using v_nst;
  if (select to_jsonb(s) - 'id' from schule.reise_stadt s where s.id = v_nst) is distinct from v_x->'stadt' or v_h is distinct from v_st_neu
     or (select array_agg(s.reihenfolge order by s.reihenfolge) from schule.reise_stadt s where s.land_id = 44 and s.art = 'etappe') is distinct from (select array_agg(g) from generate_series(1, 10) g) then v_f := array_append(v_f, 'Stadt (alle Felder), Städte 1 bis 9 oder Reihenfolge 1..15 nicht wie erwartet'); end if;
  if (select t.kann from schule.etappe_text t where t.thema_id = 35 and t.lernziel = 'strecken') is distinct from v_x->>'kann' then v_f := array_append(v_f, 'Kann-Satz fehlt'); end if;
  if not ((select md5(string_agg(a.reihenfolge || '|' || n.schluessel || '|' || n.grund || '|' || n.quelle, ';' order by a.reihenfolge)) from schule.aufgabe_nicht_schwer n join schule.aufgabe a on a.id = n.aufgabe_id where n.aufgabe_id = any(v_ids)) is not distinct from v_nsx) then v_f := array_append(v_f, 'Kennzeichnung nicht schwer nicht wie im Paket'); end if;

  if schule.karte_ziel(19, 'strecken') is distinct from 6 or schule.karte_typen_noetig(19, 'strecken') is distinct from 2 or not schule.karte_schwer_noetig(19, 'strecken')
     or (select array_agg(a.reihenfolge order by a.reihenfolge) from schule.aufgabe a where a.id = any(v_ids) and a.pool = 'uebung' and a.stufe = 3 and a.freigegeben and a.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung') and schule.aufgabe_schwer_zaehlt(a))
        is distinct from (case when schule.wd_regel('stufe3_nicht_schwer_an', 0) = 1 then array[50, 373, 374, 375, 376, 377, 378] else array[50, 52, 373, 374, 375, 376, 377, 378] end) then
    v_f := array_append(v_f, 'Etappe nicht landbar (Ziel/Typen/schwere Übungen)'); end if;
  execute v_sql into v_fp_nach using v_ids, array[v_st_id], v_pos;
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert (Tabellen-Nr. %s)', (select string_agg(i::text, ',') from generate_subscripts(v_fp_vor, 1) i where v_fp_vor[i] is distinct from v_fp_nach[i])); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if not v_chain and v_audit is distinct from (case when v_z = 'alt' then jsonb_build_object('aufgabe', v_n_auf, 'einheit', 1, 'etappe_text', 1, 'reise_stadt', 1 + v_nsh, 'aufgabe_nicht_schwer', jsonb_array_length(v_x->'ns')) else '{}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T2ST-ETAPPE ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_z, 'stadt_platz', v_pos, 'schreibzeilen_je_tabelle', v_audit, 'pflicht', jsonb_array_length(v_nach->'inhalt'->'bewertung'->'lernziele_pflicht'),
    'flugtest_fragen', (select count(*) from schule.aufgabe a where a.einheit_id = 19 and a.pool = 'test' and a.freigegeben and not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id)));
  if v_probe then raise exception 'PROBELAUF bestanden (H3-T2ST-ETAPPE): alles zurückgerollt, nichts eingespielt. Bericht: %', v_bericht::text; end if;
  raise notice 'H3-T2ST-ETAPPE eingespielt: %', v_bericht::text;
end $h3e$;
