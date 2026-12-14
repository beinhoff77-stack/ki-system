-- H3-Lücken Tranche 2 (einheitsrate) (AUF_A): löscht die 15 (unsichtbaren) Aufgaben dieses Teils (nur im erwarteten Zustand, nicht solange spätere Pakete oder Verweise da sind)
-- Erzeugt von tools/h3_luecken_t2.py. Ein do-Block; nur auf ausdrücklichen Satz des Projektleiters. Probe = Einspielen bis auf v_probe. Reihenfolge A, B, C, RF, ETAPPE; Rücknahme umgekehrt.
do $h3a$
declare
  v_chain boolean;
  v_probe boolean := false;
  v_d constant jsonb := $h3j$[{"r":73,"p":"uebung","s":1,"y":"zahl","f":{"text":"Ein Radfahrer legt in 5 Stunden 100 km zurück. Wie viele km sind das pro Stunde?"},"o":{"wert":20,"einheit":"km/h"},"w":"100 km : 5 h = 20 km pro Stunde.","g":"direkt","h":"Rate = Weg : Zeit."},{"r":74,"p":"uebung","s":1,"y":"zahl","f":{"text":"4 Hefte kosten zusammen 8,80 €. Wie viel kostet ein Heft?"},"o":{"wert":2.2,"einheit":"€"},"w":"8,80 € : 4 = 2,20 €.","g":"direkt","h":"Teile den Gesamtpreis durch die Anzahl."},{"r":75,"p":"uebung","s":1,"y":"zahl","f":{"text":"Ein Zug legt in 4 Stunden 240 km zurück. Wie viele km sind das pro Stunde?"},"o":{"wert":60,"einheit":"km/h"},"w":"240 km : 4 h = 60 km pro Stunde.","g":"direkt","h":"Rate = Weg : Zeit."},{"r":76,"p":"uebung","s":1,"y":"zahl","f":{"text":"Ein Radfahrer legt in 5 Stunden 60 km zurück. Wie viele km sind das pro Stunde?"},"o":{"wert":12,"einheit":"km/h"},"w":"60 km : 5 h = 12 km pro Stunde.","g":"direkt","h":"Rate = Weg : Zeit."},{"r":77,"p":"uebung","s":1,"y":"zahl","f":{"text":"3 Hefte kosten zusammen 3,30 €. Wie viel kostet ein Heft?"},"o":{"wert":1.1,"einheit":"€"},"w":"3,30 € : 3 = 1,10 €.","g":"direkt","h":"Teile den Gesamtpreis durch die Anzahl."},{"r":78,"p":"uebung","s":1,"y":"zahl","f":{"text":"Ein Zug legt in 1,5 Stunden 150 km zurück. Wie viele km sind das pro Stunde?"},"o":{"wert":100,"einheit":"km/h"},"w":"150 km : 1,5 h = 100 km pro Stunde.","g":"direkt","h":"Rate = Weg : Zeit."},{"r":80,"p":"uebung","s":2,"y":"auswahl","f":{"text":"Kaffee wird angeboten – A: 750 g für 9,15 €, B: 200 g für 3,30 €. Welches Angebot ist am günstigsten?"},"o":{"index":1},"w":"A: 9,15 € : 7,5 ≈ 1,22 € pro 100 g; B: 3,30 € : 2 ≈ 1,65 € pro 100 g. Am wenigsten pro 100 g kostet A.","g":"mehrschritt","h":"Berechne für jedes Angebot den Preis pro 100 g.","a":["Beide gleich günstig","Angebot A","Angebot B"]},{"r":81,"p":"uebung","s":2,"y":"zahl","f":{"text":"Eine Packung Käse mit 200 g kostet 7,90 €. Wie viel kostet das pro 100 g?"},"o":{"wert":3.95,"einheit":"€"},"w":"200 g sind 2-mal 100 g. 7,90 € : 2 = 3,95 €.","g":"mehrschritt","h":"Wie oft passen 100 g in die Packung?"},{"r":84,"p":"uebung","s":2,"y":"zahl","f":{"text":"Eine Packung Kaffee mit 250 g kostet 8,25 €. Wie viel kostet das pro 100 g?"},"o":{"wert":3.3,"einheit":"€"},"w":"250 g sind 2,5-mal 100 g. 8,25 € : 2,5 = 3,30 €.","g":"mehrschritt","h":"Wie oft passen 100 g in die Packung?"},{"r":85,"p":"uebung","s":1,"y":"zahl","f":{"text":"Äpfel kosten 1,50 € pro kg. Wie viel kosten 6 kg?"},"o":{"wert":9,"einheit":"€"},"w":"6 · 1,50 € = 9 €.","g":"direkt","h":"Einheitsrate mal Menge."},{"r":86,"p":"uebung","s":1,"y":"zahl","f":{"text":"Äpfel kosten 2,40 € pro kg. Wie viel kosten 12 kg?"},"o":{"wert":28.8,"einheit":"€"},"w":"12 · 2,40 € = 28,80 €.","g":"direkt","h":"Einheitsrate mal Menge."},{"r":87,"p":"uebung","s":2,"y":"auswahl","f":{"text":"Kaffee wird angeboten – A: 250 g für 3,30 €, B: 750 g für 7,20 €. Welches Angebot ist am günstigsten?"},"o":{"index":2},"w":"A: 3,30 € : 2,5 ≈ 1,32 € pro 100 g; B: 7,20 € : 7,5 ≈ 0,96 € pro 100 g. Am wenigsten pro 100 g kostet B.","g":"mehrschritt","h":"Berechne für jedes Angebot den Preis pro 100 g.","a":["Angebot A","Beide gleich günstig","Angebot B"]},{"r":351,"p":"uebung","s":2,"y":"zahl","f":{"text":"Aktion „4 nehmen, 3 bezahlen“: Ein Stück kostet sonst 1,20 €. Wie viel kostet ein Stück bei der Aktion?"},"o":{"wert":0.9,"einheit":"€"},"w":"Man zahlt 3 · 1,20 € = 3,60 € für 4 Stück. 3,60 € : 4 = 0,90 €.","g":"einkleidung","h":"Wie viel zahlt man für 4 Stück?"},{"r":353,"p":"uebung","s":2,"y":"zahl","f":{"text":"Ein Auto verbraucht 6 Liter auf 100 km. Wie weit kommt es mit 45 Litern?"},"o":{"wert":750,"einheit":"km"},"w":"1 Liter reicht für 100 : 6 km. 45 Liter: 45 : 6 · 100 = 750 km.","g":"umkehr","h":"Wie viele „6-Liter-Portionen“ stecken in 45 Litern?"},{"r":393,"p":"uebung","s":1,"y":"auswahl","f":{"text":"Welche Angabe ist eine Einheitsrate?"},"o":{"index":1},"w":"Eine Einheitsrate gibt an, wie viel auf genau eine Einheit kommt: 3 € für 1 kg.","g":"erkennen","h":"Auf wie viel bezieht sich die Angabe?","a":["12 Äpfel in der Tüte","3 € pro kg","3 € für 2 kg","2 kg Äpfel"]}]$h3j$::jsonb;
  v_hz constant jsonb := '[[0, ""], [15, "dbd35177d8144b5f87235610e734b5cf"], [25, "bc4d512275367143eecf21967c35b090"], [37, "7f265133b0b036fc4144c6b76ec27726"], [37, "dc1e587b82cec98f8d2d18eb8394fdcc"]]'::jsonb;
  v_tabs constant text[] := array['aufgabe', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_vtest', 'aufgabe_nicht_schwer', 'einheit', 'thema', 'etappe_text', 'reise_stadt', 'reise_land', 'zuordnung', 'voraussetzung', 'block', 'block_thema', 'karte_stand', 'lernziel_stand', 'versuch', 'misch_ausgabe', 'sterne', 'route', 'testsitzung', 'rueckmeldung', 'wiederholung', 'lernender', 'regel', 'abgelegt', 'besprochen', 'flug_erstabschluss', 'wdh_runde', 'wdh_runde_etappe', 'wdh_staffel_sicherung', 'cockpit_besprechung_etappe', 'cockpit_np_erstwert', 'cockpit_np_ausgabe'];
  v_f text[] := '{}'; v_xid xid; v_e bigint[]; v_row schule.einheit; v_vor jsonb; v_nach jsonb; v_sql text; v_fp_vor text[]; v_fp_nach text[]; v_n int; v_i int; v_j int; v_h text; v_ids bigint[]; v_pre bigint[] := '{}';
  v_audit jsonb := '{}'; r record; tab text; cnt bigint; v_z text; v_bericht jsonb; v_ist_h text; v_a schule.aufgabe; v_g schule.aufgabe_fehlbild; v_b jsonb; v_inh jsonb; v_pos int; v_nst bigint; v_nsh int; v_land bigint[]; v_st_id bigint; v_nrg int; v_nfb int; v_new bigint[] := '{}';
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_chain := pg_current_xact_id_if_assigned() is not null; v_xid := pg_current_xact_id()::xid;
  if exists (select 1 from unnest(v_tabs) t where to_regclass('schule.' || t) is null) then
    raise exception 'H3-T2ER-AUF_A ABBRUCH, unverändert: eine der 34 geprüften Tabellen fehlt'; end if;
  if (select md5(string_agg(c.relname || '.' || t.tgname || '.' || t.tgenabled::text || '.' || pg_get_triggerdef(t.oid) || '.' || md5(p.prosrc), ' ; ' order by c.relname, t.tgname)) from pg_trigger t join pg_class c on c.oid = t.tgrelid join pg_proc p on p.oid = t.tgfoid
       where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal and c.relname in ('aufgabe', 'einheit', 'etappe_text', 'reise_stadt', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_nicht_schwer', 'lernziel_stand')) is distinct from '1f900da7cccc361d207f1dce89c849a0' then
    raise exception 'H3-T2ER-AUF_A ABBRUCH, unverändert: Auslöser (Definition, Funktion, Aktivierung) nicht wie geprüft'; end if;
  v_e := array(select e.id from schule.einheit e where e.thema_id = 26 and e.status <> 'ersetzt' order by e.id);
  if v_e is distinct from array[67]::bigint[] then raise exception 'H3-T2ER-AUF_A ABBRUCH, unverändert: Thema 26 hat nicht nur Einheit 67 (%)', v_e; end if;
  select * into v_row from schule.einheit e where e.id = 67 for no key update;
  if array(select e.id from schule.einheit e where e.thema_id = 26 and e.status <> 'ersetzt' order by e.id) is distinct from v_e then
    raise exception 'H3-T2ER-AUF_A ABBRUCH, unverändert: Einheiten nach dem Sperren andere'; end if;
  if v_row.status is distinct from 'freigegeben' or v_row.version is distinct from 1 then
    raise exception 'H3-T2ER-AUF_A ABBRUCH, unverändert: Einheit 67 nicht freigegeben/Version 1 (Status %, Version %)', v_row.status, v_row.version; end if;
  v_vor := to_jsonb(v_row);
  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), ''), coalesce(array_agg(a.id order by a.id), '{}') into v_n, v_h, v_ids
    from schule.aufgabe a where a.einheit_id = 67 and (a.variante_gruppe = 'einheitsrate' or a.teilfaehigkeit = 'einheitsrate');
  v_i := (select q.i - 1 from jsonb_array_elements(v_hz) with ordinality q(x, i) where (q.x->>0)::int = v_n and q.x->>1 = v_h);
  if v_i is null then raise exception 'H3-T2ER-AUF_A ABBRUCH, unverändert: Aufgaben der Etappe einheitsrate (alle, auch gesperrte) in keinem erwarteten Zustand (% Zeilen, md5 %)', v_n, v_h; end if;
  if (v_i = 4) is distinct from exists (select 1 from jsonb_array_elements(v_row.inhalt->'etappen') q where q->>'lernziel' = 'einheitsrate') then
    raise exception 'H3-T2ER-AUF_A ABBRUCH, unverändert: Etappe im Inhalt und Sichtbarkeit der Aufgaben passen nicht zusammen (Zustand %)', v_i; end if;
  if v_i > 1 then raise exception 'H3-T2ER-AUF_A ABBRUCH, unverändert: erst die späteren Pakete zurücknehmen (Zustand %)', v_i; end if;
  v_pre := array(select a.id from schule.aufgabe a where a.einheit_id = 67 and (a.variante_gruppe = 'einheitsrate' or a.teilfaehigkeit = 'einheitsrate') and a.pool = 'uebung' and a.stufe in (1, 2) order by a.id);
  for r in select c.table_name, c.column_name from information_schema.columns c join pg_class cl on cl.relname = c.table_name and cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r'
            where c.table_schema = 'schule' and c.column_name in ('aufgabe_id', 'np_aufgabe_id', 'neue_aufgabe_id', 'ersetzt_test') and c.table_name not in ('aufgabe') loop
    execute format('select count(*) from schule.%I where %I = any($1)', r.table_name, r.column_name) into cnt using v_ids;
    if cnt > 0 then v_f := v_f || format('%s.%s: %s Verweise auf die Aufgaben (Rücknahme gesperrt, von Hand entscheiden)', r.table_name, r.column_name, cnt); end if;
  end loop;
  if cardinality(v_ids) > 0 and exists (select 1 from schule.testsitzung t where t.aufgaben::text ~ ('\m(' || array_to_string(v_ids, '|') || ')\M')) then v_f := array_append(v_f, 'testsitzung: Aufgaben-IDs in einer Sitzung'); end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T2ER-AUF_A ABBRUCH, unverändert: %', array_to_string(v_f, ' | '); end if;
  v_sql := 'select array[' || (select string_agg(format('(select md5(coalesce(string_agg(md5(%s), %L order by md5(%s)), %L)) from schule.%I x%s)', 'x::text', '|', 'x::text', '', t.n, case t.n when 'aufgabe' then ' where x.id <> all($1)' else '' end), ', ' order by t.o)
            from unnest(v_tabs) with ordinality t(n, o) where to_regclass('schule.' || t.n) is not null) || ']';
  execute v_sql into v_fp_vor using v_pre;
  if v_i = 1 then
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = 67; end if;
    delete from schule.aufgabe where id = any(v_pre) and einheit_id = 67;
    get diagnostics v_nrg = row_count;
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = 67; end if;
    if v_nrg <> jsonb_array_length(v_d) then v_f := v_f || format('%s statt 15 Aufgaben gelöscht', v_nrg); end if;
  end if;
  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), ''), coalesce(array_agg(a.id order by a.id), '{}') into v_n, v_h, v_ids
    from schule.aufgabe a where a.einheit_id = 67 and (a.variante_gruppe = 'einheitsrate' or a.teilfaehigkeit = 'einheitsrate');
  v_j := (select q.i - 1 from jsonb_array_elements(v_hz) with ordinality q(x, i) where (q.x->>0)::int = v_n and q.x->>1 = v_h);
  if v_j is null then raise exception 'H3-T2ER-AUF_A ABBRUCH, unverändert: Aufgaben der Etappe einheitsrate (alle, auch gesperrte) in keinem erwarteten Zustand (% Zeilen, md5 %)', v_n, v_h; end if;
  if (v_j = 4) is distinct from exists (select 1 from jsonb_array_elements(v_row.inhalt->'etappen') q where q->>'lernziel' = 'einheitsrate') then
    raise exception 'H3-T2ER-AUF_A ABBRUCH, unverändert: Etappe im Inhalt und Sichtbarkeit der Aufgaben passen nicht zusammen (Zustand %)', v_j; end if;
  if v_j is distinct from least(v_i, 0) then v_f := v_f || format('Zustand nach der Rücknahme %s statt %s', v_j, least(v_i, 0)); end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 67;
  if v_nach is distinct from v_vor then v_f := array_append(v_f, 'Einheitszeile 67 verändert'); end if;
  execute v_sql into v_fp_nach using '{}'::bigint[];
  if v_fp_vor is distinct from v_fp_nach then v_f := array_append(v_f, 'Fingerabdruck einer Tabelle verändert (Rücknahme darf nur die Aufgaben des Pakets entfernen)'); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if not v_chain and v_audit is distinct from (case when v_i = 1 then jsonb_build_object('einheit', 1) else '{}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s (erwartet nur einheit)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T2ER-AUF_A ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', case when v_i = 1 then 'neu' else 'alt' end, 'geloescht', case when v_i = 1 then v_nrg else 0 end, 'schreibzeilen_je_tabelle', v_audit);
  if v_probe then raise exception 'PROBELAUF bestanden (H3-T2ER-AUF_A Rücknahme): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice 'H3-T2ER-AUF_A Rücknahme fertig: %', v_bericht::text;
end $h3a$;
