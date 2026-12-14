-- H3-Lücken Tranche 2 (strecken) (AUF_A): löscht die 10 (unsichtbaren) Aufgaben dieses Teils (nur im erwarteten Zustand, nicht solange spätere Pakete oder Verweise da sind)
-- Erzeugt von tools/h3_luecken_t2.py. Ein do-Block; nur auf ausdrücklichen Satz des Projektleiters. Probe = Einspielen bis auf v_probe. Reihenfolge A, B, C, RF, ETAPPE; Rücknahme umgekehrt.
do $h3a$
declare
  v_chain boolean;
  v_probe boolean := false;
  v_d constant jsonb := $h3j$[{"r":37,"p":"uebung","s":1,"y":"zahl","f":{"text":"Berechne den y-Wert von y = 0,25x² an der Stelle x = −2."},"o":{"wert":1},"w":"y = 0,25 · (−2)² = 0,25 · 4 = 1.","g":"direkt","h":"Erst quadrieren, dann mit a multiplizieren."},{"r":38,"p":"uebung","s":1,"y":"zahl","f":{"text":"Berechne den y-Wert von y = 0,25x² an der Stelle x = 1."},"o":{"wert":0.25},"w":"y = 0,25 · 1² = 0,25 · 1 = 0,25.","g":"direkt","h":"Erst quadrieren, dann mit a multiplizieren."},{"r":43,"p":"uebung","s":1,"y":"auswahl","f":{"text":"Wie sieht die Parabel y = −0,25x² im Vergleich zur Normalparabel aus?"},"o":{"index":2},"w":"a = −0,25: a < 0 heißt nach unten geöffnet; |a| < 1: gestaucht.","g":"erkennen","h":"Schau auf das Vorzeichen und auf den Betrag von a.","a":["gestaucht","gestreckt","nach unten geöffnet, gestaucht","nach unten geöffnet, gestreckt"]},{"r":44,"p":"uebung","s":2,"y":"zahl","f":{"text":"Die Parabel y = a · x² geht durch P(−4 | −16). Berechne a."},"o":{"wert":-1},"w":"−16 = a · (−4)² = a · 16 ⇒ a = −16 : 16 = −1.","g":"umkehr","h":"Setze P ein und teile durch x²."},{"r":45,"p":"uebung","s":1,"y":"auswahl","f":{"text":"Wie sieht die Parabel y = 1,5x² im Vergleich zur Normalparabel aus?"},"o":{"index":1},"w":"a = 1,5: |a| > 1: gestreckt.","g":"erkennen","h":"Schau auf das Vorzeichen und auf den Betrag von a.","a":["nach unten geöffnet, gestreckt","gestreckt","nach unten geöffnet, weder gestreckt noch gestaucht","nach unten geöffnet, gestaucht"]},{"r":46,"p":"uebung","s":2,"y":"zahl","f":{"text":"Die Parabel y = a · x² geht durch P(2 | −12). Berechne a."},"o":{"wert":-3},"w":"−12 = a · 2² = a · 4 ⇒ a = −12 : 4 = −3.","g":"umkehr","h":"Setze P ein und teile durch x²."},{"r":49,"p":"uebung","s":2,"y":"luecken","f":{"text":"Die gezeichnete Parabel hat die Form y = a · x². Lies einen Punkt mit ganzen Koordinaten ab und bestimme a. Gib a als Bruch an.","schablone":"□/□","hinweis":"Zähler und Nenner (gekürzt); Minus in den Zähler; ganze Zahl mit Nenner 1.","grafik":{"typ":"koordinaten","x":[-4,4],"y":[-1,9],"graphen":[{"art":"poly","k":[0.0,0.0,0.25],"name":""}]}},"o":{"werte":[1,4]},"w":"Zum Beispiel P(−2 | 1): a = 1 : 4 = 1/4.","g":"darstellung","h":"Suche einen Punkt auf einem Kästchenkreuz und teile y durch x²."},{"r":51,"p":"uebung","s":2,"y":"luecken","f":{"text":"Die gezeichnete Parabel hat die Form y = a · x². Lies einen Punkt mit ganzen Koordinaten ab und bestimme a. Gib a als Bruch an.","schablone":"□/□","hinweis":"Zähler und Nenner (gekürzt); Minus in den Zähler; ganze Zahl mit Nenner 1.","grafik":{"typ":"koordinaten","x":[-4,4],"y":[-1,9],"graphen":[{"art":"poly","k":[0.0,0.0,0.5],"name":""}]}},"o":{"werte":[1,2]},"w":"Zum Beispiel P(2 | 2): a = 2 : 4 = 1/2.","g":"darstellung","h":"Suche einen Punkt auf einem Kästchenkreuz und teile y durch x²."},{"r":348,"p":"uebung","s":2,"y":"zahl","f":{"text":"Ein Brückenbogen hat die Form y = a · x² mit dem Scheitel oben im Ursprung. Er ist 20 m breit und 5 m hoch. Berechne a."},"o":{"wert":-0.05},"w":"Die Enden liegen bei (10 | −5) und (−10 | −5). −5 = a · 100 ⇒ a = −0,05.","g":"einkleidung","h":"Zeichne eine Skizze: Wo liegen die Enden des Bogens?"},{"r":349,"p":"uebung","s":2,"y":"zahl","f":{"text":"Die Parabel y = a · x² geht durch P(2 | 3). Welchen y-Wert hat sie an der Stelle x = −4?"},"o":{"wert":12},"w":"a = 3 : 4 = 0,75. Bei x = −4: 0,75 · 16 = 12.","g":"mehrschritt","h":"Bestimme zuerst a."}]$h3j$::jsonb;
  v_hz constant jsonb := '[[0, ""], [10, "b45d5d965e02940bd5463b0c5d7b9fc1"], [18, "a269bacc9bc763d9344597f5d1c09344"], [30, "24e255d636cfaa8a4cb93803357f25b8"], [30, "d0928f372d29234b3609c417a7f127af"]]'::jsonb;
  v_tabs constant text[] := array['aufgabe', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_vtest', 'aufgabe_nicht_schwer', 'einheit', 'thema', 'etappe_text', 'reise_stadt', 'reise_land', 'zuordnung', 'voraussetzung', 'block', 'block_thema', 'karte_stand', 'lernziel_stand', 'versuch', 'misch_ausgabe', 'sterne', 'route', 'testsitzung', 'rueckmeldung', 'wiederholung', 'lernender', 'regel', 'abgelegt', 'besprochen', 'flug_erstabschluss', 'wdh_runde', 'wdh_runde_etappe', 'wdh_staffel_sicherung', 'cockpit_besprechung_etappe', 'cockpit_np_erstwert', 'cockpit_np_ausgabe'];
  v_f text[] := '{}'; v_xid xid; v_e bigint[]; v_row schule.einheit; v_vor jsonb; v_nach jsonb; v_sql text; v_fp_vor text[]; v_fp_nach text[]; v_n int; v_i int; v_j int; v_h text; v_ids bigint[]; v_pre bigint[] := '{}';
  v_audit jsonb := '{}'; r record; tab text; cnt bigint; v_z text; v_bericht jsonb; v_ist_h text; v_a schule.aufgabe; v_g schule.aufgabe_fehlbild; v_b jsonb; v_inh jsonb; v_pos int; v_nst bigint; v_nsh int; v_land bigint[]; v_st_id bigint; v_nrg int; v_nfb int; v_new bigint[] := '{}';
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_chain := pg_current_xact_id_if_assigned() is not null; v_xid := pg_current_xact_id()::xid;
  if exists (select 1 from unnest(v_tabs) t where to_regclass('schule.' || t) is null) then
    raise exception 'H3-T2ST-AUF_A ABBRUCH, unverändert: eine der 34 geprüften Tabellen fehlt'; end if;
  if (select md5(string_agg(c.relname || '.' || t.tgname || '.' || t.tgenabled::text || '.' || pg_get_triggerdef(t.oid) || '.' || md5(p.prosrc), ' ; ' order by c.relname, t.tgname)) from pg_trigger t join pg_class c on c.oid = t.tgrelid join pg_proc p on p.oid = t.tgfoid
       where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal and c.relname in ('aufgabe', 'einheit', 'etappe_text', 'reise_stadt', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_nicht_schwer', 'lernziel_stand')) is distinct from '1f900da7cccc361d207f1dce89c849a0' then
    raise exception 'H3-T2ST-AUF_A ABBRUCH, unverändert: Auslöser (Definition, Funktion, Aktivierung) nicht wie geprüft'; end if;
  v_e := array(select e.id from schule.einheit e where e.thema_id = 35 and e.status <> 'ersetzt' order by e.id);
  if v_e is distinct from array[19]::bigint[] then raise exception 'H3-T2ST-AUF_A ABBRUCH, unverändert: Thema 35 hat nicht nur Einheit 19 (%)', v_e; end if;
  select * into v_row from schule.einheit e where e.id = 19 for no key update;
  if array(select e.id from schule.einheit e where e.thema_id = 35 and e.status <> 'ersetzt' order by e.id) is distinct from v_e then
    raise exception 'H3-T2ST-AUF_A ABBRUCH, unverändert: Einheiten nach dem Sperren andere'; end if;
  if v_row.status is distinct from 'freigegeben' or v_row.version is distinct from 1 then
    raise exception 'H3-T2ST-AUF_A ABBRUCH, unverändert: Einheit 19 nicht freigegeben/Version 1 (Status %, Version %)', v_row.status, v_row.version; end if;
  v_vor := to_jsonb(v_row);
  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), ''), coalesce(array_agg(a.id order by a.id), '{}') into v_n, v_h, v_ids
    from schule.aufgabe a where a.einheit_id = 19 and (a.variante_gruppe = 'strecken' or a.teilfaehigkeit = 'strecken');
  v_i := (select q.i - 1 from jsonb_array_elements(v_hz) with ordinality q(x, i) where (q.x->>0)::int = v_n and q.x->>1 = v_h);
  if v_i is null then raise exception 'H3-T2ST-AUF_A ABBRUCH, unverändert: Aufgaben der Etappe strecken (alle, auch gesperrte) in keinem erwarteten Zustand (% Zeilen, md5 %)', v_n, v_h; end if;
  if (v_i = 4) is distinct from exists (select 1 from jsonb_array_elements(v_row.inhalt->'etappen') q where q->>'lernziel' = 'strecken') then
    raise exception 'H3-T2ST-AUF_A ABBRUCH, unverändert: Etappe im Inhalt und Sichtbarkeit der Aufgaben passen nicht zusammen (Zustand %)', v_i; end if;
  if v_i > 1 then raise exception 'H3-T2ST-AUF_A ABBRUCH, unverändert: erst die späteren Pakete zurücknehmen (Zustand %)', v_i; end if;
  v_pre := array(select a.id from schule.aufgabe a where a.einheit_id = 19 and (a.variante_gruppe = 'strecken' or a.teilfaehigkeit = 'strecken') and a.pool = 'uebung' and a.stufe in (1, 2) order by a.id);
  for r in select c.table_name, c.column_name from information_schema.columns c join pg_class cl on cl.relname = c.table_name and cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r'
            where c.table_schema = 'schule' and c.column_name in ('aufgabe_id', 'np_aufgabe_id', 'neue_aufgabe_id', 'ersetzt_test') and c.table_name not in ('aufgabe') loop
    execute format('select count(*) from schule.%I where %I = any($1)', r.table_name, r.column_name) into cnt using v_ids;
    if cnt > 0 then v_f := v_f || format('%s.%s: %s Verweise auf die Aufgaben (Rücknahme gesperrt, von Hand entscheiden)', r.table_name, r.column_name, cnt); end if;
  end loop;
  if cardinality(v_ids) > 0 and exists (select 1 from schule.testsitzung t where t.aufgaben::text ~ ('\m(' || array_to_string(v_ids, '|') || ')\M')) then v_f := array_append(v_f, 'testsitzung: Aufgaben-IDs in einer Sitzung'); end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T2ST-AUF_A ABBRUCH, unverändert: %', array_to_string(v_f, ' | '); end if;
  v_sql := 'select array[' || (select string_agg(format('(select md5(coalesce(string_agg(md5(%s), %L order by md5(%s)), %L)) from schule.%I x%s)', 'x::text', '|', 'x::text', '', t.n, case t.n when 'aufgabe' then ' where x.id <> all($1)' else '' end), ', ' order by t.o)
            from unnest(v_tabs) with ordinality t(n, o) where to_regclass('schule.' || t.n) is not null) || ']';
  execute v_sql into v_fp_vor using v_pre;
  if v_i = 1 then
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = 19; end if;
    delete from schule.aufgabe where id = any(v_pre) and einheit_id = 19;
    get diagnostics v_nrg = row_count;
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = 19; end if;
    if v_nrg <> jsonb_array_length(v_d) then v_f := v_f || format('%s statt 10 Aufgaben gelöscht', v_nrg); end if;
  end if;
  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), ''), coalesce(array_agg(a.id order by a.id), '{}') into v_n, v_h, v_ids
    from schule.aufgabe a where a.einheit_id = 19 and (a.variante_gruppe = 'strecken' or a.teilfaehigkeit = 'strecken');
  v_j := (select q.i - 1 from jsonb_array_elements(v_hz) with ordinality q(x, i) where (q.x->>0)::int = v_n and q.x->>1 = v_h);
  if v_j is null then raise exception 'H3-T2ST-AUF_A ABBRUCH, unverändert: Aufgaben der Etappe strecken (alle, auch gesperrte) in keinem erwarteten Zustand (% Zeilen, md5 %)', v_n, v_h; end if;
  if (v_j = 4) is distinct from exists (select 1 from jsonb_array_elements(v_row.inhalt->'etappen') q where q->>'lernziel' = 'strecken') then
    raise exception 'H3-T2ST-AUF_A ABBRUCH, unverändert: Etappe im Inhalt und Sichtbarkeit der Aufgaben passen nicht zusammen (Zustand %)', v_j; end if;
  if v_j is distinct from least(v_i, 0) then v_f := v_f || format('Zustand nach der Rücknahme %s statt %s', v_j, least(v_i, 0)); end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 19;
  if v_nach is distinct from v_vor then v_f := array_append(v_f, 'Einheitszeile 19 verändert'); end if;
  execute v_sql into v_fp_nach using '{}'::bigint[];
  if v_fp_vor is distinct from v_fp_nach then v_f := array_append(v_f, 'Fingerabdruck einer Tabelle verändert (Rücknahme darf nur die Aufgaben des Pakets entfernen)'); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if not v_chain and v_audit is distinct from (case when v_i = 1 then jsonb_build_object('einheit', 1) else '{}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s (erwartet nur einheit)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T2ST-AUF_A ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', case when v_i = 1 then 'neu' else 'alt' end, 'geloescht', case when v_i = 1 then v_nrg else 0 end, 'schreibzeilen_je_tabelle', v_audit);
  if v_probe then raise exception 'PROBELAUF bestanden (H3-T2ST-AUF_A Rücknahme): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice 'H3-T2ST-AUF_A Rücknahme fertig: %', v_bericht::text;
end $h3a$;
