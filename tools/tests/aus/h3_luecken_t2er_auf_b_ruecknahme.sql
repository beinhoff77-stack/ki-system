-- H3-Lücken Tranche 2 (einheitsrate) (AUF_B): löscht die 10 (unsichtbaren) Aufgaben dieses Teils (nur im erwarteten Zustand, nicht solange spätere Pakete oder Verweise da sind)
-- Erzeugt von tools/h3_luecken_t2.py. Ein do-Block; nur auf ausdrücklichen Satz des Projektleiters. Probe = Einspielen bis auf v_probe. Reihenfolge A, B, C, RF, ETAPPE; Rücknahme umgekehrt.
do $h3a$
declare
  v_chain boolean;
  v_probe boolean := false;
  v_d constant jsonb := $h3j$[{"r":82,"p":"uebung","s":3,"y":"auswahl","f":{"text":"Kaffee wird angeboten – A: 1 000 g für 8,70 €, B: 250 g für 4 €. Welches Angebot ist am günstigsten?"},"o":{"index":2},"w":"A: 8,70 € : 10 ≈ 0,87 € pro 100 g; B: 4 € : 2,5 ≈ 1,6 € pro 100 g. Am wenigsten pro 100 g kostet A.","g":"transfer","h":"Berechne für jedes Angebot den Preis pro 100 g.","a":["Angebot B","Beide gleich günstig","Angebot A"]},{"r":83,"p":"uebung","s":3,"y":"auswahl","f":{"text":"Kaffee wird angeboten – A: 1 000 g für 17,20 €, B: 500 g für 9,15 €. Welches Angebot ist am günstigsten?"},"o":{"index":1},"w":"A: 17,20 € : 10 ≈ 1,72 € pro 100 g; B: 9,15 € : 5 ≈ 1,83 € pro 100 g. Am wenigsten pro 100 g kostet A.","g":"transfer","h":"Berechne für jedes Angebot den Preis pro 100 g.","a":["Angebot B","Angebot A","Beide gleich günstig"]},{"r":89,"p":"uebung","s":3,"y":"auswahl","f":{"text":"Kaffee wird angeboten – A: 1 000 g für 12,30 €, B: 400 g für 6,90 €, C: 500 g für 7,65 €. Welches Angebot ist am günstigsten?"},"o":{"index":2},"w":"A: 12,30 € : 10 ≈ 1,23 € pro 100 g; B: 6,90 € : 4 ≈ 1,725 € pro 100 g; C: 7,65 € : 5 ≈ 1,53 € pro 100 g. Am wenigsten pro 100 g kostet A.","g":"transfer","h":"Berechne für jedes Angebot den Preis pro 100 g.","a":["Angebot C","Angebot B","Angebot A"]},{"r":350,"p":"uebung","s":3,"y":"zahl","f":{"text":"Angebot A: 3 Stück für 2,40 €. Angebot B: 5 Stück für 3,75 €. Um wie viel Cent ist ein Stück bei B günstiger?"},"o":{"wert":5,"einheit":"ct"},"w":"A: 2,40 € : 3 = 0,80 €. B: 3,75 € : 5 = 0,75 €. Unterschied 5 ct.","g":"verknuepfen","h":"Berechne den Stückpreis bei beiden."},{"r":352,"p":"uebung","s":3,"y":"zahl","f":{"text":"Saft: 1,5 l kosten 1,95 €, 0,75 l kosten 1,05 €. Wie viele Euro spart man pro Liter mit der großen Flasche?"},"o":{"wert":0.1,"einheit":"€"},"w":"Groß: 1,95 € : 1,5 = 1,30 € pro l. Klein: 1,05 € : 0,75 = 1,40 € pro l. Ersparnis 0,10 €.","g":"verknuepfen","h":"Berechne den Literpreis beider Flaschen."},{"r":354,"p":"uebung","s":3,"y":"zahl","f":{"text":"Ein Drucker druckt 18 Seiten in 45 Sekunden. Wie viele Seiten schafft er pro Minute?"},"o":{"wert":24},"w":"Pro Sekunde 18 : 45 = 0,4 Seiten. Pro Minute 0,4 · 60 = 24 Seiten.","g":"verknuepfen","h":"Achte auf die Einheit: Minute statt Sekunde."},{"r":355,"p":"uebung","s":3,"y":"auswahl","f":{"text":"Läuferin A schafft 400 m in 80 s, Läuferin B 1 km in 210 s. Wer ist schneller?"},"o":{"index":1},"w":"A: 400 : 80 = 5 m/s. B: 1 000 : 210 ≈ 4,76 m/s. A ist schneller.","g":"begruenden","h":"Berechne für beide die Meter pro Sekunde.","a":["B","A","beide gleich schnell"]},{"r":394,"p":"uebung","s":3,"y":"auswahl","f":{"text":"Jemand vergleicht 500 g für 4 € mit 1 kg für 7 € und sagt: „Das erste ist billiger, weil 4 € weniger ist als 7 €.“ Was stimmt?"},"o":{"index":3},"w":"Man muss gleiche Mengen vergleichen: 500 g für 4 € sind 8 € pro kg.","g":"fehler","h":"Rechne beide auf 1 kg um.","a":["Falsch: Das zweite kostet 14 € pro kg.","Richtig.","Falsch: Beide sind gleich teuer.","Falsch: Pro kg kostet das erste 8 €, das zweite nur 7 €."]},{"r":395,"p":"uebung","s":3,"y":"zahl","f":{"text":"Packung A: 400 g für 5,20 €. Packung B: 600 g für p €. Bei welchem Preis p sind beide gleich günstig?"},"o":{"wert":7.8,"einheit":"€"},"w":"A kostet 5,20 € : 4 = 1,30 € pro 100 g. Gleich günstig: 6 · 1,30 € = 7,80 €.","g":"parameter","h":"Berechne den Preis pro 100 g."},{"r":396,"p":"uebung","s":3,"y":"luecken","f":{"text":"Saft: einzeln 1 l für 1,20 € oder im 6er-Pack (je 1 l) für 6,30 €. a) Wie viel Cent kostet 1 l im 6er-Pack? b) Wie viel Cent spart man pro Liter?","schablone":"a) □ ct; b) □ ct","hinweis":"Je Lücke eine ganze Zahl."},"o":{"werte":[105,15]},"w":"a) 6,30 € : 6 = 1,05 € = 105 ct. b) 120 ct − 105 ct = 15 ct.","g":"pruefung","h":"Rechne in Cent."}]$h3j$::jsonb;
  v_hz constant jsonb := '[[0, ""], [15, "dbd35177d8144b5f87235610e734b5cf"], [25, "bc4d512275367143eecf21967c35b090"], [37, "7f265133b0b036fc4144c6b76ec27726"], [37, "dc1e587b82cec98f8d2d18eb8394fdcc"]]'::jsonb;
  v_tabs constant text[] := array['aufgabe', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_vtest', 'aufgabe_nicht_schwer', 'einheit', 'thema', 'etappe_text', 'reise_stadt', 'reise_land', 'zuordnung', 'voraussetzung', 'block', 'block_thema', 'karte_stand', 'lernziel_stand', 'versuch', 'misch_ausgabe', 'sterne', 'route', 'testsitzung', 'rueckmeldung', 'wiederholung', 'lernender', 'regel', 'abgelegt', 'besprochen', 'flug_erstabschluss', 'wdh_runde', 'wdh_runde_etappe', 'wdh_staffel_sicherung', 'cockpit_besprechung_etappe', 'cockpit_np_erstwert', 'cockpit_np_ausgabe'];
  v_f text[] := '{}'; v_xid xid; v_e bigint[]; v_row schule.einheit; v_vor jsonb; v_nach jsonb; v_sql text; v_fp_vor text[]; v_fp_nach text[]; v_n int; v_i int; v_j int; v_h text; v_ids bigint[]; v_pre bigint[] := '{}';
  v_audit jsonb := '{}'; r record; tab text; cnt bigint; v_z text; v_bericht jsonb; v_ist_h text; v_a schule.aufgabe; v_g schule.aufgabe_fehlbild; v_b jsonb; v_inh jsonb; v_pos int; v_nst bigint; v_nsh int; v_land bigint[]; v_st_id bigint; v_nrg int; v_nfb int; v_new bigint[] := '{}';
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_chain := pg_current_xact_id_if_assigned() is not null; v_xid := pg_current_xact_id()::xid;
  if exists (select 1 from unnest(v_tabs) t where to_regclass('schule.' || t) is null) then
    raise exception 'H3-T2ER-AUF_B ABBRUCH, unverändert: eine der 34 geprüften Tabellen fehlt'; end if;
  if (select md5(string_agg(c.relname || '.' || t.tgname || '.' || t.tgenabled::text || '.' || pg_get_triggerdef(t.oid) || '.' || md5(p.prosrc), ' ; ' order by c.relname, t.tgname)) from pg_trigger t join pg_class c on c.oid = t.tgrelid join pg_proc p on p.oid = t.tgfoid
       where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal and c.relname in ('aufgabe', 'einheit', 'etappe_text', 'reise_stadt', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_nicht_schwer', 'lernziel_stand')) is distinct from '1f900da7cccc361d207f1dce89c849a0' then
    raise exception 'H3-T2ER-AUF_B ABBRUCH, unverändert: Auslöser (Definition, Funktion, Aktivierung) nicht wie geprüft'; end if;
  v_e := array(select e.id from schule.einheit e where e.thema_id = 26 and e.status <> 'ersetzt' order by e.id);
  if v_e is distinct from array[67]::bigint[] then raise exception 'H3-T2ER-AUF_B ABBRUCH, unverändert: Thema 26 hat nicht nur Einheit 67 (%)', v_e; end if;
  select * into v_row from schule.einheit e where e.id = 67 for no key update;
  if array(select e.id from schule.einheit e where e.thema_id = 26 and e.status <> 'ersetzt' order by e.id) is distinct from v_e then
    raise exception 'H3-T2ER-AUF_B ABBRUCH, unverändert: Einheiten nach dem Sperren andere'; end if;
  if v_row.status is distinct from 'freigegeben' or v_row.version is distinct from 1 then
    raise exception 'H3-T2ER-AUF_B ABBRUCH, unverändert: Einheit 67 nicht freigegeben/Version 1 (Status %, Version %)', v_row.status, v_row.version; end if;
  v_vor := to_jsonb(v_row);
  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), ''), coalesce(array_agg(a.id order by a.id), '{}') into v_n, v_h, v_ids
    from schule.aufgabe a where a.einheit_id = 67 and (a.variante_gruppe = 'einheitsrate' or a.teilfaehigkeit = 'einheitsrate');
  v_i := (select q.i - 1 from jsonb_array_elements(v_hz) with ordinality q(x, i) where (q.x->>0)::int = v_n and q.x->>1 = v_h);
  if v_i is null then raise exception 'H3-T2ER-AUF_B ABBRUCH, unverändert: Aufgaben der Etappe einheitsrate (alle, auch gesperrte) in keinem erwarteten Zustand (% Zeilen, md5 %)', v_n, v_h; end if;
  if (v_i = 4) is distinct from exists (select 1 from jsonb_array_elements(v_row.inhalt->'etappen') q where q->>'lernziel' = 'einheitsrate') then
    raise exception 'H3-T2ER-AUF_B ABBRUCH, unverändert: Etappe im Inhalt und Sichtbarkeit der Aufgaben passen nicht zusammen (Zustand %)', v_i; end if;
  if v_i > 2 then raise exception 'H3-T2ER-AUF_B ABBRUCH, unverändert: erst die späteren Pakete zurücknehmen (Zustand %)', v_i; end if;
  v_pre := array(select a.id from schule.aufgabe a where a.einheit_id = 67 and (a.variante_gruppe = 'einheitsrate' or a.teilfaehigkeit = 'einheitsrate') and a.pool = 'uebung' and a.stufe = 3 order by a.id);
  for r in select c.table_name, c.column_name from information_schema.columns c join pg_class cl on cl.relname = c.table_name and cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r'
            where c.table_schema = 'schule' and c.column_name in ('aufgabe_id', 'np_aufgabe_id', 'neue_aufgabe_id', 'ersetzt_test') and c.table_name not in ('aufgabe') loop
    execute format('select count(*) from schule.%I where %I = any($1)', r.table_name, r.column_name) into cnt using v_ids;
    if cnt > 0 then v_f := v_f || format('%s.%s: %s Verweise auf die Aufgaben (Rücknahme gesperrt, von Hand entscheiden)', r.table_name, r.column_name, cnt); end if;
  end loop;
  if cardinality(v_ids) > 0 and exists (select 1 from schule.testsitzung t where t.aufgaben::text ~ ('\m(' || array_to_string(v_ids, '|') || ')\M')) then v_f := array_append(v_f, 'testsitzung: Aufgaben-IDs in einer Sitzung'); end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T2ER-AUF_B ABBRUCH, unverändert: %', array_to_string(v_f, ' | '); end if;
  v_sql := 'select array[' || (select string_agg(format('(select md5(coalesce(string_agg(md5(%s), %L order by md5(%s)), %L)) from schule.%I x%s)', 'x::text', '|', 'x::text', '', t.n, case t.n when 'aufgabe' then ' where x.id <> all($1)' else '' end), ', ' order by t.o)
            from unnest(v_tabs) with ordinality t(n, o) where to_regclass('schule.' || t.n) is not null) || ']';
  execute v_sql into v_fp_vor using v_pre;
  if v_i = 2 then
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = 67; end if;
    delete from schule.aufgabe where id = any(v_pre) and einheit_id = 67;
    get diagnostics v_nrg = row_count;
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = 67; end if;
    if v_nrg <> jsonb_array_length(v_d) then v_f := v_f || format('%s statt 10 Aufgaben gelöscht', v_nrg); end if;
  end if;
  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), ''), coalesce(array_agg(a.id order by a.id), '{}') into v_n, v_h, v_ids
    from schule.aufgabe a where a.einheit_id = 67 and (a.variante_gruppe = 'einheitsrate' or a.teilfaehigkeit = 'einheitsrate');
  v_j := (select q.i - 1 from jsonb_array_elements(v_hz) with ordinality q(x, i) where (q.x->>0)::int = v_n and q.x->>1 = v_h);
  if v_j is null then raise exception 'H3-T2ER-AUF_B ABBRUCH, unverändert: Aufgaben der Etappe einheitsrate (alle, auch gesperrte) in keinem erwarteten Zustand (% Zeilen, md5 %)', v_n, v_h; end if;
  if (v_j = 4) is distinct from exists (select 1 from jsonb_array_elements(v_row.inhalt->'etappen') q where q->>'lernziel' = 'einheitsrate') then
    raise exception 'H3-T2ER-AUF_B ABBRUCH, unverändert: Etappe im Inhalt und Sichtbarkeit der Aufgaben passen nicht zusammen (Zustand %)', v_j; end if;
  if v_j is distinct from least(v_i, 1) then v_f := v_f || format('Zustand nach der Rücknahme %s statt %s', v_j, least(v_i, 1)); end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 67;
  if v_nach is distinct from v_vor then v_f := array_append(v_f, 'Einheitszeile 67 verändert'); end if;
  execute v_sql into v_fp_nach using '{}'::bigint[];
  if v_fp_vor is distinct from v_fp_nach then v_f := array_append(v_f, 'Fingerabdruck einer Tabelle verändert (Rücknahme darf nur die Aufgaben des Pakets entfernen)'); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if not v_chain and v_audit is distinct from (case when v_i = 2 then jsonb_build_object('einheit', 1) else '{}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s (erwartet nur einheit)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T2ER-AUF_B ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', case when v_i = 2 then 'neu' else 'alt' end, 'geloescht', case when v_i = 2 then v_nrg else 0 end, 'schreibzeilen_je_tabelle', v_audit);
  if v_probe then raise exception 'PROBELAUF bestanden (H3-T2ER-AUF_B Rücknahme): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice 'H3-T2ER-AUF_B Rücknahme fertig: %', v_bericht::text;
end $h3a$;
