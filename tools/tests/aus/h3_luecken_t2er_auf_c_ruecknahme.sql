-- H3-Lücken Tranche 2 (einheitsrate) (AUF_C): löscht die 12 (unsichtbaren) Aufgaben dieses Teils (nur im erwarteten Zustand, nicht solange spätere Pakete oder Verweise da sind)
-- Erzeugt von tools/h3_luecken_t2.py. Ein do-Block; nur auf ausdrücklichen Satz des Projektleiters. Probe = Einspielen bis auf v_probe. Reihenfolge A, B, C, RF, ETAPPE; Rücknahme umgekehrt.
do $h3a$
declare
  v_chain boolean;
  v_probe boolean := false;
  v_d constant jsonb := $h3j$[{"r":105,"p":"test","s":2,"y":"auswahl","f":{"text":"Kaffee wird angeboten – A: 750 g für 11,70 €, B: 400 g für 7,50 €. Welches Angebot ist am günstigsten?"},"o":{"index":1},"w":"A: 11,70 € : 7,5 ≈ 1,56 € pro 100 g; B: 7,50 € : 4 ≈ 1,875 € pro 100 g. Am wenigsten pro 100 g kostet A.","a":["Beide gleich günstig","Angebot A","Angebot B"]},{"r":213,"p":"korrektur","s":2,"y":"zahl","f":{"text":"Eine Packung Nüsse mit 200 g kostet 7,90 €. Wie viel kostet das pro 100 g?"},"o":{"wert":3.95,"einheit":"€"},"w":"200 g sind 2-mal 100 g. 7,90 € : 2 = 3,95 €."},{"r":214,"p":"korrektur","s":2,"y":"zahl","f":{"text":"Eine Packung Müsli mit 400 g kostet 10,40 €. Wie viel kostet das pro 100 g?"},"o":{"wert":2.6,"einheit":"€"},"w":"400 g sind 4-mal 100 g. 10,40 € : 4 = 2,60 €."},{"r":215,"p":"korrektur","s":2,"y":"auswahl","f":{"text":"Kaffee wird angeboten – A: 250 g für 3,50 €, B: 500 g für 5,60 €. Welches Angebot ist am günstigsten?"},"o":{"index":2},"w":"A: 3,50 € : 2,5 ≈ 1,4 € pro 100 g; B: 5,60 € : 5 ≈ 1,12 € pro 100 g. Am wenigsten pro 100 g kostet B.","a":["Angebot A","Beide gleich günstig","Angebot B"]},{"r":325,"p":"sicherung","s":2,"y":"zahl","f":{"text":"Eine Packung Nüsse mit 400 g kostet 9 €. Wie viel kostet das pro 100 g?"},"o":{"wert":2.25,"einheit":"€"},"w":"400 g sind 4-mal 100 g. 9 € : 4 = 2,25 €."},{"r":326,"p":"sicherung","s":2,"y":"zahl","f":{"text":"Ein Radfahrer legt in 2 Stunden 24 km zurück. Wie viele km sind das pro Stunde?"},"o":{"wert":12,"einheit":"km/h"},"w":"24 km : 2 h = 12 km pro Stunde."},{"r":327,"p":"sicherung","s":2,"y":"auswahl","f":{"text":"Kaffee wird angeboten – A: 250 g für 3,90 €, B: 1 000 g für 9,80 €. Welches Angebot ist am günstigsten?"},"o":{"index":2},"w":"A: 3,90 € : 2,5 ≈ 1,56 € pro 100 g; B: 9,80 € : 10 ≈ 0,98 € pro 100 g. Am wenigsten pro 100 g kostet B.","a":["Angebot A","Beide gleich günstig","Angebot B"]},{"r":328,"p":"sicherung","s":2,"y":"auswahl","f":{"text":"Kaffee wird angeboten – A: 200 g für 2,60 €, B: 500 g für 4,45 €. Welches Angebot ist am günstigsten?"},"o":{"index":1},"w":"A: 2,60 € : 2 ≈ 1,3 € pro 100 g; B: 4,45 € : 5 ≈ 0,89 € pro 100 g. Am wenigsten pro 100 g kostet B.","a":["Angebot A","Angebot B","Beide gleich günstig"]},{"r":329,"p":"sicherung","s":2,"y":"zahl","f":{"text":"Ein Radfahrer legt in 0,5 Stunden 12 km zurück. Wie viele km sind das pro Stunde?"},"o":{"wert":24,"einheit":"km/h"},"w":"12 km : 0,5 h = 24 km pro Stunde."},{"r":330,"p":"sicherung","s":2,"y":"zahl","f":{"text":"Ein Radfahrer legt in 4 Stunden 48 km zurück. Wie viele km sind das pro Stunde?"},"o":{"wert":12,"einheit":"km/h"},"w":"48 km : 4 h = 12 km pro Stunde."},{"r":397,"p":"bonus","s":3,"y":"zahl","f":{"text":"Ein Wasserhahn füllt eine Wanne in 12 Minuten, ein zweiter in 6 Minuten. Wie lange dauert es mit beiden zusammen?"},"o":{"wert":4,"einheit":"min"},"w":"Pro Minute füllt der erste 1/12, der zweite 1/6 = 2/12 der Wanne. Zusammen 3/12 = 1/4 pro Minute, also 4 Minuten.","g":"knobel","h":"Welchen Teil der Wanne füllt jeder Hahn pro Minute?"},{"r":398,"p":"bonus","s":3,"y":"zahl","f":{"text":"Ein Auto fährt 60 km mit 60 km/h und danach 60 km mit 120 km/h. Wie groß ist die Durchschnittsgeschwindigkeit?"},"o":{"wert":80,"einheit":"km/h"},"w":"Zeit: 1 h + 0,5 h = 1,5 h für 120 km. 120 : 1,5 = 80 km/h – nicht 90 km/h, denn das Auto ist länger langsam unterwegs.","g":"knobel","h":"Rechne die Gesamtzeit aus."}]$h3j$::jsonb;
  v_hz constant jsonb := '[[0, ""], [15, "dbd35177d8144b5f87235610e734b5cf"], [25, "bc4d512275367143eecf21967c35b090"], [37, "7f265133b0b036fc4144c6b76ec27726"], [37, "dc1e587b82cec98f8d2d18eb8394fdcc"]]'::jsonb;
  v_tabs constant text[] := array['aufgabe', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_vtest', 'aufgabe_nicht_schwer', 'einheit', 'thema', 'etappe_text', 'reise_stadt', 'reise_land', 'zuordnung', 'voraussetzung', 'block', 'block_thema', 'karte_stand', 'lernziel_stand', 'versuch', 'misch_ausgabe', 'sterne', 'route', 'testsitzung', 'rueckmeldung', 'wiederholung', 'lernender', 'regel', 'abgelegt', 'besprochen', 'flug_erstabschluss', 'wdh_runde', 'wdh_runde_etappe', 'wdh_staffel_sicherung', 'cockpit_besprechung_etappe', 'cockpit_np_erstwert', 'cockpit_np_ausgabe'];
  v_f text[] := '{}'; v_xid xid; v_e bigint[]; v_row schule.einheit; v_vor jsonb; v_nach jsonb; v_sql text; v_fp_vor text[]; v_fp_nach text[]; v_n int; v_i int; v_j int; v_h text; v_ids bigint[]; v_pre bigint[] := '{}';
  v_audit jsonb := '{}'; r record; tab text; cnt bigint; v_z text; v_bericht jsonb; v_ist_h text; v_a schule.aufgabe; v_g schule.aufgabe_fehlbild; v_b jsonb; v_inh jsonb; v_pos int; v_nst bigint; v_nsh int; v_land bigint[]; v_st_id bigint; v_nrg int; v_nfb int; v_new bigint[] := '{}';
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_chain := pg_current_xact_id_if_assigned() is not null; v_xid := pg_current_xact_id()::xid;
  if exists (select 1 from unnest(v_tabs) t where to_regclass('schule.' || t) is null) then
    raise exception 'H3-T2ER-AUF_C ABBRUCH, unverändert: eine der 34 geprüften Tabellen fehlt'; end if;
  if (select md5(string_agg(c.relname || '.' || t.tgname || '.' || t.tgenabled::text || '.' || pg_get_triggerdef(t.oid) || '.' || md5(p.prosrc), ' ; ' order by c.relname, t.tgname)) from pg_trigger t join pg_class c on c.oid = t.tgrelid join pg_proc p on p.oid = t.tgfoid
       where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal and c.relname in ('aufgabe', 'einheit', 'etappe_text', 'reise_stadt', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_nicht_schwer', 'lernziel_stand')) is distinct from '1f900da7cccc361d207f1dce89c849a0' then
    raise exception 'H3-T2ER-AUF_C ABBRUCH, unverändert: Auslöser (Definition, Funktion, Aktivierung) nicht wie geprüft'; end if;
  v_e := array(select e.id from schule.einheit e where e.thema_id = 26 and e.status <> 'ersetzt' order by e.id);
  if v_e is distinct from array[67]::bigint[] then raise exception 'H3-T2ER-AUF_C ABBRUCH, unverändert: Thema 26 hat nicht nur Einheit 67 (%)', v_e; end if;
  select * into v_row from schule.einheit e where e.id = 67 for no key update;
  if array(select e.id from schule.einheit e where e.thema_id = 26 and e.status <> 'ersetzt' order by e.id) is distinct from v_e then
    raise exception 'H3-T2ER-AUF_C ABBRUCH, unverändert: Einheiten nach dem Sperren andere'; end if;
  if v_row.status is distinct from 'freigegeben' or v_row.version is distinct from 1 then
    raise exception 'H3-T2ER-AUF_C ABBRUCH, unverändert: Einheit 67 nicht freigegeben/Version 1 (Status %, Version %)', v_row.status, v_row.version; end if;
  v_vor := to_jsonb(v_row);
  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), ''), coalesce(array_agg(a.id order by a.id), '{}') into v_n, v_h, v_ids
    from schule.aufgabe a where a.einheit_id = 67 and (a.variante_gruppe = 'einheitsrate' or a.teilfaehigkeit = 'einheitsrate');
  v_i := (select q.i - 1 from jsonb_array_elements(v_hz) with ordinality q(x, i) where (q.x->>0)::int = v_n and q.x->>1 = v_h);
  if v_i is null then raise exception 'H3-T2ER-AUF_C ABBRUCH, unverändert: Aufgaben der Etappe einheitsrate (alle, auch gesperrte) in keinem erwarteten Zustand (% Zeilen, md5 %)', v_n, v_h; end if;
  if (v_i = 4) is distinct from exists (select 1 from jsonb_array_elements(v_row.inhalt->'etappen') q where q->>'lernziel' = 'einheitsrate') then
    raise exception 'H3-T2ER-AUF_C ABBRUCH, unverändert: Etappe im Inhalt und Sichtbarkeit der Aufgaben passen nicht zusammen (Zustand %)', v_i; end if;
  if v_i > 3 then raise exception 'H3-T2ER-AUF_C ABBRUCH, unverändert: erst die späteren Pakete zurücknehmen (Zustand %)', v_i; end if;
  v_pre := array(select a.id from schule.aufgabe a where a.einheit_id = 67 and (a.variante_gruppe = 'einheitsrate' or a.teilfaehigkeit = 'einheitsrate') and a.pool <> 'uebung' order by a.id);
  for r in select c.table_name, c.column_name from information_schema.columns c join pg_class cl on cl.relname = c.table_name and cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r'
            where c.table_schema = 'schule' and c.column_name in ('aufgabe_id', 'np_aufgabe_id', 'neue_aufgabe_id', 'ersetzt_test') and c.table_name not in ('aufgabe') loop
    execute format('select count(*) from schule.%I where %I = any($1)', r.table_name, r.column_name) into cnt using v_ids;
    if cnt > 0 then v_f := v_f || format('%s.%s: %s Verweise auf die Aufgaben (Rücknahme gesperrt, von Hand entscheiden)', r.table_name, r.column_name, cnt); end if;
  end loop;
  if cardinality(v_ids) > 0 and exists (select 1 from schule.testsitzung t where t.aufgaben::text ~ ('\m(' || array_to_string(v_ids, '|') || ')\M')) then v_f := array_append(v_f, 'testsitzung: Aufgaben-IDs in einer Sitzung'); end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T2ER-AUF_C ABBRUCH, unverändert: %', array_to_string(v_f, ' | '); end if;
  v_sql := 'select array[' || (select string_agg(format('(select md5(coalesce(string_agg(md5(%s), %L order by md5(%s)), %L)) from schule.%I x%s)', 'x::text', '|', 'x::text', '', t.n, case t.n when 'aufgabe' then ' where x.id <> all($1)' else '' end), ', ' order by t.o)
            from unnest(v_tabs) with ordinality t(n, o) where to_regclass('schule.' || t.n) is not null) || ']';
  execute v_sql into v_fp_vor using v_pre;
  if v_i = 3 then
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = 67; end if;
    delete from schule.aufgabe where id = any(v_pre) and einheit_id = 67;
    get diagnostics v_nrg = row_count;
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = 67; end if;
    if v_nrg <> jsonb_array_length(v_d) then v_f := v_f || format('%s statt 12 Aufgaben gelöscht', v_nrg); end if;
  end if;
  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), ''), coalesce(array_agg(a.id order by a.id), '{}') into v_n, v_h, v_ids
    from schule.aufgabe a where a.einheit_id = 67 and (a.variante_gruppe = 'einheitsrate' or a.teilfaehigkeit = 'einheitsrate');
  v_j := (select q.i - 1 from jsonb_array_elements(v_hz) with ordinality q(x, i) where (q.x->>0)::int = v_n and q.x->>1 = v_h);
  if v_j is null then raise exception 'H3-T2ER-AUF_C ABBRUCH, unverändert: Aufgaben der Etappe einheitsrate (alle, auch gesperrte) in keinem erwarteten Zustand (% Zeilen, md5 %)', v_n, v_h; end if;
  if (v_j = 4) is distinct from exists (select 1 from jsonb_array_elements(v_row.inhalt->'etappen') q where q->>'lernziel' = 'einheitsrate') then
    raise exception 'H3-T2ER-AUF_C ABBRUCH, unverändert: Etappe im Inhalt und Sichtbarkeit der Aufgaben passen nicht zusammen (Zustand %)', v_j; end if;
  if v_j is distinct from least(v_i, 2) then v_f := v_f || format('Zustand nach der Rücknahme %s statt %s', v_j, least(v_i, 2)); end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 67;
  if v_nach is distinct from v_vor then v_f := array_append(v_f, 'Einheitszeile 67 verändert'); end if;
  execute v_sql into v_fp_nach using '{}'::bigint[];
  if v_fp_vor is distinct from v_fp_nach then v_f := array_append(v_f, 'Fingerabdruck einer Tabelle verändert (Rücknahme darf nur die Aufgaben des Pakets entfernen)'); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if not v_chain and v_audit is distinct from (case when v_i = 3 then jsonb_build_object('einheit', 1) else '{}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s (erwartet nur einheit)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T2ER-AUF_C ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', case when v_i = 3 then 'neu' else 'alt' end, 'geloescht', case when v_i = 3 then v_nrg else 0 end, 'schreibzeilen_je_tabelle', v_audit);
  if v_probe then raise exception 'PROBELAUF bestanden (H3-T2ER-AUF_C Rücknahme): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice 'H3-T2ER-AUF_C Rücknahme fertig: %', v_bericht::text;
end $h3a$;
