-- H3-Lücken Tranche 2 (strecken) (AUF_C): löscht die 12 (unsichtbaren) Aufgaben dieses Teils (nur im erwarteten Zustand, nicht solange spätere Pakete oder Verweise da sind)
-- Erzeugt von tools/h3_luecken_t2.py. Ein do-Block; nur auf ausdrücklichen Satz des Projektleiters. Probe = Einspielen bis auf v_probe. Reihenfolge A, B, C, RF, ETAPPE; Rücknahme umgekehrt.
do $h3a$
declare
  v_chain boolean;
  v_probe boolean := false;
  v_d constant jsonb := $h3j$[{"r":103,"p":"test","s":2,"y":"zahl","f":{"text":"Die Parabel y = a · x² geht durch P(4 | −8). Berechne a."},"o":{"wert":-0.5},"w":"−8 = a · 4² = a · 16 ⇒ a = −8 : 16 = −0,5."},{"r":207,"p":"korrektur","s":2,"y":"auswahl","f":{"text":"Wie sieht die Parabel y = −2x² im Vergleich zur Normalparabel aus?"},"o":{"index":2},"w":"a = −2: a < 0 heißt nach unten geöffnet; |a| > 1: gestreckt.","a":["gestaucht","nach unten geöffnet, weder gestreckt noch gestaucht","nach unten geöffnet, gestreckt","nach unten geöffnet, gestaucht"]},{"r":208,"p":"korrektur","s":2,"y":"zahl","f":{"text":"Die Parabel y = a · x² geht durch P(−1 | −0,5). Berechne a."},"o":{"wert":-0.5},"w":"−0,5 = a · (−1)² = a · 1 ⇒ a = −0,5 : 1 = −0,5."},{"r":209,"p":"korrektur","s":2,"y":"auswahl","f":{"text":"Wie sieht die Parabel y = 2x² im Vergleich zur Normalparabel aus?"},"o":{"index":0},"w":"a = 2: |a| > 1: gestreckt.","a":["gestreckt","nach unten geöffnet, gestaucht","gestaucht","nach unten geöffnet, gestreckt"]},{"r":313,"p":"sicherung","s":2,"y":"zahl","f":{"text":"Die Parabel y = a · x² geht durch P(−4 | −4). Berechne a."},"o":{"wert":-0.25},"w":"−4 = a · (−4)² = a · 16 ⇒ a = −4 : 16 = −0,25."},{"r":314,"p":"sicherung","s":2,"y":"auswahl","f":{"text":"Wie sieht die Parabel y = −x² im Vergleich zur Normalparabel aus?"},"o":{"index":3},"w":"a = −1: a < 0 heißt nach unten geöffnet; |a| = 1: gleiche Form.","a":["gestaucht","nach unten geöffnet, gestaucht","gestreckt","nach unten geöffnet, weder gestreckt noch gestaucht"]},{"r":315,"p":"sicherung","s":2,"y":"zahl","f":{"text":"Die Parabel y = a · x² geht durch P(3 | 13,5). Berechne a."},"o":{"wert":1.5},"w":"13,5 = a · 3² = a · 9 ⇒ a = 13,5 : 9 = 1,5."},{"r":316,"p":"sicherung","s":2,"y":"zahl","f":{"text":"Die Parabel y = a · x² geht durch P(−1 | 1,5). Berechne a."},"o":{"wert":1.5},"w":"1,5 = a · (−1)² = a · 1 ⇒ a = 1,5 : 1 = 1,5."},{"r":317,"p":"sicherung","s":2,"y":"zahl","f":{"text":"Die Parabel y = a · x² geht durch P(2 | −2). Berechne a."},"o":{"wert":-0.5},"w":"−2 = a · 2² = a · 4 ⇒ a = −2 : 4 = −0,5."},{"r":318,"p":"sicherung","s":2,"y":"auswahl","f":{"text":"Wie sieht die Parabel y = −3x² im Vergleich zur Normalparabel aus?"},"o":{"index":1},"w":"a = −3: a < 0 heißt nach unten geöffnet; |a| > 1: gestreckt.","a":["nach unten geöffnet, gestaucht","nach unten geöffnet, gestreckt","gestaucht","nach unten geöffnet, weder gestreckt noch gestaucht"]},{"r":379,"p":"bonus","s":3,"y":"zahl","f":{"text":"Die Gerade y = 16 schneidet die Parabeln y = x² und y = 4x². Um wie viel ist die Sehne (Strecke zwischen den Schnittpunkten) auf y = x² länger als auf y = 4x²?"},"o":{"wert":4},"w":"x² = 16 ⇒ x = ±4, Sehne 8. 4x² = 16 ⇒ x = ±2, Sehne 4. Unterschied 4. Der Faktor 4 macht die Parabel in x-Richtung halb so breit.","g":"knobel","h":"Berechne beide Sehnen."},{"r":380,"p":"bonus","s":3,"y":"zahl","f":{"text":"Für welches a schneidet die Parabel y = a · x² die Gerade y = 2x außer im Ursprung genau bei x = 4?"},"o":{"wert":0.5},"w":"Bei x = 4 hat die Gerade y = 8. Also a · 16 = 8 ⇒ a = 0,5. Probe: 0,5x² = 2x ⇒ x(0,5x − 2) = 0 ⇒ x = 0 oder x = 4.","g":"knobel","h":"Welchen y-Wert hat die Gerade bei x = 4?"}]$h3j$::jsonb;
  v_hz constant jsonb := '[[0, ""], [10, "b45d5d965e02940bd5463b0c5d7b9fc1"], [18, "a269bacc9bc763d9344597f5d1c09344"], [30, "24e255d636cfaa8a4cb93803357f25b8"], [30, "d0928f372d29234b3609c417a7f127af"]]'::jsonb;
  v_tabs constant text[] := array['aufgabe', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_vtest', 'aufgabe_nicht_schwer', 'einheit', 'thema', 'etappe_text', 'reise_stadt', 'reise_land', 'zuordnung', 'voraussetzung', 'block', 'block_thema', 'karte_stand', 'lernziel_stand', 'versuch', 'misch_ausgabe', 'sterne', 'route', 'testsitzung', 'rueckmeldung', 'wiederholung', 'lernender', 'regel', 'abgelegt', 'besprochen', 'flug_erstabschluss', 'wdh_runde', 'wdh_runde_etappe', 'wdh_staffel_sicherung', 'cockpit_besprechung_etappe', 'cockpit_np_erstwert', 'cockpit_np_ausgabe'];
  v_f text[] := '{}'; v_xid xid; v_e bigint[]; v_row schule.einheit; v_vor jsonb; v_nach jsonb; v_sql text; v_fp_vor text[]; v_fp_nach text[]; v_n int; v_i int; v_j int; v_h text; v_ids bigint[]; v_pre bigint[] := '{}';
  v_audit jsonb := '{}'; r record; tab text; cnt bigint; v_z text; v_bericht jsonb; v_ist_h text; v_a schule.aufgabe; v_g schule.aufgabe_fehlbild; v_b jsonb; v_inh jsonb; v_pos int; v_nst bigint; v_nsh int; v_land bigint[]; v_st_id bigint; v_nrg int; v_nfb int; v_new bigint[] := '{}';
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_chain := pg_current_xact_id_if_assigned() is not null; v_xid := pg_current_xact_id()::xid;
  if exists (select 1 from unnest(v_tabs) t where to_regclass('schule.' || t) is null) then
    raise exception 'H3-T2ST-AUF_C ABBRUCH, unverändert: eine der 34 geprüften Tabellen fehlt'; end if;
  if (select md5(string_agg(c.relname || '.' || t.tgname || '.' || t.tgenabled::text || '.' || pg_get_triggerdef(t.oid) || '.' || md5(p.prosrc), ' ; ' order by c.relname, t.tgname)) from pg_trigger t join pg_class c on c.oid = t.tgrelid join pg_proc p on p.oid = t.tgfoid
       where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal and c.relname in ('aufgabe', 'einheit', 'etappe_text', 'reise_stadt', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_nicht_schwer', 'lernziel_stand')) is distinct from '1f900da7cccc361d207f1dce89c849a0' then
    raise exception 'H3-T2ST-AUF_C ABBRUCH, unverändert: Auslöser (Definition, Funktion, Aktivierung) nicht wie geprüft'; end if;
  v_e := array(select e.id from schule.einheit e where e.thema_id = 35 and e.status <> 'ersetzt' order by e.id);
  if v_e is distinct from array[19]::bigint[] then raise exception 'H3-T2ST-AUF_C ABBRUCH, unverändert: Thema 35 hat nicht nur Einheit 19 (%)', v_e; end if;
  select * into v_row from schule.einheit e where e.id = 19 for no key update;
  if array(select e.id from schule.einheit e where e.thema_id = 35 and e.status <> 'ersetzt' order by e.id) is distinct from v_e then
    raise exception 'H3-T2ST-AUF_C ABBRUCH, unverändert: Einheiten nach dem Sperren andere'; end if;
  if v_row.status is distinct from 'freigegeben' or v_row.version is distinct from 1 then
    raise exception 'H3-T2ST-AUF_C ABBRUCH, unverändert: Einheit 19 nicht freigegeben/Version 1 (Status %, Version %)', v_row.status, v_row.version; end if;
  v_vor := to_jsonb(v_row);
  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), ''), coalesce(array_agg(a.id order by a.id), '{}') into v_n, v_h, v_ids
    from schule.aufgabe a where a.einheit_id = 19 and (a.variante_gruppe = 'strecken' or a.teilfaehigkeit = 'strecken');
  v_i := (select q.i - 1 from jsonb_array_elements(v_hz) with ordinality q(x, i) where (q.x->>0)::int = v_n and q.x->>1 = v_h);
  if v_i is null then raise exception 'H3-T2ST-AUF_C ABBRUCH, unverändert: Aufgaben der Etappe strecken (alle, auch gesperrte) in keinem erwarteten Zustand (% Zeilen, md5 %)', v_n, v_h; end if;
  if (v_i = 4) is distinct from exists (select 1 from jsonb_array_elements(v_row.inhalt->'etappen') q where q->>'lernziel' = 'strecken') then
    raise exception 'H3-T2ST-AUF_C ABBRUCH, unverändert: Etappe im Inhalt und Sichtbarkeit der Aufgaben passen nicht zusammen (Zustand %)', v_i; end if;
  if v_i > 3 then raise exception 'H3-T2ST-AUF_C ABBRUCH, unverändert: erst die späteren Pakete zurücknehmen (Zustand %)', v_i; end if;
  v_pre := array(select a.id from schule.aufgabe a where a.einheit_id = 19 and (a.variante_gruppe = 'strecken' or a.teilfaehigkeit = 'strecken') and a.pool <> 'uebung' order by a.id);
  for r in select c.table_name, c.column_name from information_schema.columns c join pg_class cl on cl.relname = c.table_name and cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r'
            where c.table_schema = 'schule' and c.column_name in ('aufgabe_id', 'np_aufgabe_id', 'neue_aufgabe_id', 'ersetzt_test') and c.table_name not in ('aufgabe') loop
    execute format('select count(*) from schule.%I where %I = any($1)', r.table_name, r.column_name) into cnt using v_ids;
    if cnt > 0 then v_f := v_f || format('%s.%s: %s Verweise auf die Aufgaben (Rücknahme gesperrt, von Hand entscheiden)', r.table_name, r.column_name, cnt); end if;
  end loop;
  if cardinality(v_ids) > 0 and exists (select 1 from schule.testsitzung t where t.aufgaben::text ~ ('\m(' || array_to_string(v_ids, '|') || ')\M')) then v_f := array_append(v_f, 'testsitzung: Aufgaben-IDs in einer Sitzung'); end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T2ST-AUF_C ABBRUCH, unverändert: %', array_to_string(v_f, ' | '); end if;
  v_sql := 'select array[' || (select string_agg(format('(select md5(coalesce(string_agg(md5(%s), %L order by md5(%s)), %L)) from schule.%I x%s)', 'x::text', '|', 'x::text', '', t.n, case t.n when 'aufgabe' then ' where x.id <> all($1)' else '' end), ', ' order by t.o)
            from unnest(v_tabs) with ordinality t(n, o) where to_regclass('schule.' || t.n) is not null) || ']';
  execute v_sql into v_fp_vor using v_pre;
  if v_i = 3 then
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = 19; end if;
    delete from schule.aufgabe where id = any(v_pre) and einheit_id = 19;
    get diagnostics v_nrg = row_count;
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = 19; end if;
    if v_nrg <> jsonb_array_length(v_d) then v_f := v_f || format('%s statt 12 Aufgaben gelöscht', v_nrg); end if;
  end if;
  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), ''), coalesce(array_agg(a.id order by a.id), '{}') into v_n, v_h, v_ids
    from schule.aufgabe a where a.einheit_id = 19 and (a.variante_gruppe = 'strecken' or a.teilfaehigkeit = 'strecken');
  v_j := (select q.i - 1 from jsonb_array_elements(v_hz) with ordinality q(x, i) where (q.x->>0)::int = v_n and q.x->>1 = v_h);
  if v_j is null then raise exception 'H3-T2ST-AUF_C ABBRUCH, unverändert: Aufgaben der Etappe strecken (alle, auch gesperrte) in keinem erwarteten Zustand (% Zeilen, md5 %)', v_n, v_h; end if;
  if (v_j = 4) is distinct from exists (select 1 from jsonb_array_elements(v_row.inhalt->'etappen') q where q->>'lernziel' = 'strecken') then
    raise exception 'H3-T2ST-AUF_C ABBRUCH, unverändert: Etappe im Inhalt und Sichtbarkeit der Aufgaben passen nicht zusammen (Zustand %)', v_j; end if;
  if v_j is distinct from least(v_i, 2) then v_f := v_f || format('Zustand nach der Rücknahme %s statt %s', v_j, least(v_i, 2)); end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 19;
  if v_nach is distinct from v_vor then v_f := array_append(v_f, 'Einheitszeile 19 verändert'); end if;
  execute v_sql into v_fp_nach using '{}'::bigint[];
  if v_fp_vor is distinct from v_fp_nach then v_f := array_append(v_f, 'Fingerabdruck einer Tabelle verändert (Rücknahme darf nur die Aufgaben des Pakets entfernen)'); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if not v_chain and v_audit is distinct from (case when v_i = 3 then jsonb_build_object('einheit', 1) else '{}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s (erwartet nur einheit)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T2ST-AUF_C ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', case when v_i = 3 then 'neu' else 'alt' end, 'geloescht', case when v_i = 3 then v_nrg else 0 end, 'schreibzeilen_je_tabelle', v_audit);
  if v_probe then raise exception 'PROBELAUF bestanden (H3-T2ST-AUF_C Rücknahme): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice 'H3-T2ST-AUF_C Rücknahme fertig: %', v_bericht::text;
end $h3a$;
