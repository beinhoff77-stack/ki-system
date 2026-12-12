-- H3-Lücken Tranche 1 (AUF_B): löscht die 9 (unsichtbaren) Aufgaben dieses Teils (nur im erwarteten Zustand, nicht solange spätere Pakete oder Verweise da sind)
-- Erzeugt von tools/h3_luecken_t1.py (nicht von Hand ändern). Ein do-Block, eine Transaktion. Nur mit ausdrücklichem Satz des Projektleiters einspielen.
-- Probe (v_probe = true, rollt alles zurück) und Einspielen sind byte-gleich bis auf die Zeile v_probe. Reihenfolge: AUF_A, AUF_B, AUF_C, RF, ETAPPE (erst ETAPPE macht sichtbar); Rücknahme umgekehrt.
do $h3a$
declare
  v_probe boolean := false;
  v_d constant jsonb := $h3j$[{"r":49,"p":"uebung","s":3,"y":"zahl","f":{"text":"Zwei Freunde teilen Sammelkarten im Verhältnis 7 : 1. Der eine hat 810 Karten mehr als der andere. Wie viele Karten sind es insgesamt?"},"o":{"wert":1080},"w":"Der Unterschied sind 7 − 1 = 6 Teile = 810 Karten. Ein Teil = 135 Karten. Insgesamt 8 · 135 = 1080.","g":"rueckwaerts","h":"Der Unterschied entspricht der Differenz der Teile."},{"r":52,"p":"uebung","s":3,"y":"zahl","f":{"text":"Zwei Freunde teilen Sammelkarten im Verhältnis 5 : 3. Der eine hat 300 Karten mehr als der andere. Wie viele Karten sind es insgesamt?"},"o":{"wert":1200},"w":"Der Unterschied sind 5 − 3 = 2 Teile = 300 Karten. Ein Teil = 150 Karten. Insgesamt 8 · 150 = 1200.","g":"rueckwaerts","h":"Der Unterschied entspricht der Differenz der Teile."},{"r":344,"p":"uebung","s":3,"y":"zahl","f":{"text":"Ein Erbe wird im Verhältnis 2 : 3 : 5 verteilt. Der kleinste Anteil beträgt 4 000 €. Wie groß ist das Erbe insgesamt?"},"o":{"wert":20000,"einheit":"€"},"w":"2 Teile = 4 000 € ⇒ 1 Teil = 2 000 €. 2 + 3 + 5 = 10 Teile = 20 000 €.","g":"rueckwaerts","h":"Welcher Anteil ist der kleinste?"},{"r":345,"p":"uebung","s":3,"y":"zahl","f":{"text":"Ein Rechteck hat 64 cm Umfang. Länge und Breite stehen im Verhältnis 5 : 3. Wie lang ist das Rechteck?"},"o":{"wert":20,"einheit":"cm"},"w":"Länge + Breite = 32 cm. 5 + 3 = 8 Teile ⇒ 1 Teil = 4 cm. Länge 5 · 4 = 20 cm.","g":"verknuepfen","h":"Der Umfang enthält Länge und Breite je zweimal."},{"r":381,"p":"uebung","s":3,"y":"auswahl","f":{"text":"Jemand teilt 90 € im Verhältnis 2 : 1 so auf: 90 : 2 = 45 € und 90 : 1 = 90 €. Was stimmt?"},"o":{"index":3},"w":"Zusammen müssen es 90 € sein, nicht 135 €. Erst die Teile zählen: 2 + 1 = 3, ein Teil 30 €.","g":"fehler","h":"Ergeben beide Beträge zusammen 90 €?","a":["Falsch: 45 € und 45 €.","Richtig.","Falsch: 80 € und 10 €.","Falsch: Es gibt 3 Teile zu je 30 €, also 60 € und 30 €."]},{"r":382,"p":"uebung","s":3,"y":"auswahl","f":{"text":"Stimmt: Teilt man einen Betrag im Verhältnis 1 : 1 : 2, ist der größte Anteil genau die Hälfte des Betrags?"},"o":{"index":1},"w":"Es gibt 4 Teile. Der Größte bekommt 2 davon, also 2/4 = 1/2 – egal wie groß der Betrag ist.","g":"begruenden","h":"Wie viele Teile gibt es insgesamt?","a":["Das hängt vom Betrag ab.","Ja: 2 von 1 + 1 + 2 = 4 Teilen sind die Hälfte.","Nein, zwei Drittel.","Nein, ein Drittel."]},{"r":383,"p":"uebung","s":3,"y":"zahl","f":{"text":"400 € werden im Verhältnis 3 : k aufgeteilt. Der erste Anteil ist 120 €. Wie groß ist k?"},"o":{"wert":7},"w":"3 Teile sind 120 €, ein Teil 40 €. 400 € sind 10 Teile, also 3 + k = 10 ⇒ k = 7.","g":"parameter","h":"Wie groß ist ein Teil?"},{"r":384,"p":"uebung","s":3,"y":"zahl","f":{"text":"Drei Freunde zahlen für ein Los 5 €, 10 € und 15 €. Sie gewinnen 240 € und teilen gerecht nach ihren Einsätzen. Wie viel bekommt der, der 10 € gezahlt hat?"},"o":{"wert":80,"einheit":"€"},"w":"Verhältnis 5 : 10 : 15 = 1 : 2 : 3, also 6 Teile zu je 40 €. Der Zweite bekommt 2 Teile: 80 €.","g":"transfer","h":"Stelle zuerst das Verhältnis der Einsätze auf."},{"r":385,"p":"uebung","s":3,"y":"luecken","f":{"text":"Ein Gewinn von 1 800 € wird im Verhältnis 2 : 3 : 4 verteilt. a) Wie viel Euro ist ein Teil? b) Wie groß ist der größte Anteil? c) Um wie viel Euro ist der größte Anteil größer als der kleinste?","schablone":"a) □ €; b) □ €; c) □ €","hinweis":"Je Lücke eine ganze Zahl."},"o":{"werte":[200,800,400]},"w":"a) 2 + 3 + 4 = 9 Teile, 1 800 : 9 = 200 €. b) 4 · 200 = 800 €. c) 800 − 400 = 400 €.","g":"pruefung","h":"Erst die Teile zählen."}]$h3j$::jsonb;
  v_hz constant jsonb := '[[0, ""], [13, "54ed2b3458cf9150fed520c806b508a2"], [22, "ea75d413ce15444385b979b9a3401d42"], [34, "5803a32efb6bd0c61a3df9525fd804c6"], [34, "6f0303032fc34545c75937d3691b3fa7"]]'::jsonb;
  v_tabs constant text[] := array['aufgabe', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_vtest', 'aufgabe_nicht_schwer', 'einheit', 'thema', 'etappe_text', 'reise_stadt', 'reise_land', 'zuordnung', 'voraussetzung', 'block', 'block_thema', 'karte_stand', 'lernziel_stand', 'versuch', 'misch_ausgabe', 'sterne', 'route', 'testsitzung', 'rueckmeldung', 'wiederholung', 'lernender', 'regel', 'abgelegt', 'besprochen', 'flug_erstabschluss', 'wdh_runde', 'wdh_runde_etappe', 'wdh_staffel_sicherung', 'cockpit_besprechung_etappe', 'cockpit_np_erstwert', 'cockpit_np_ausgabe'];
  v_f text[] := '{}'; v_xid xid; v_e bigint[]; v_row schule.einheit; v_vor jsonb; v_nach jsonb; v_sql text; v_fp_vor text[]; v_fp_nach text[]; v_n int; v_i int; v_j int; v_h text; v_ids bigint[]; v_pre bigint[] := '{}';
  v_audit jsonb := '{}'; r record; tab text; cnt bigint; v_z text; v_bericht jsonb; v_ist_h text; v_a schule.aufgabe; v_g schule.aufgabe_fehlbild; v_b jsonb; v_inh jsonb; v_pos int; v_nst bigint; v_nsh int; v_land bigint[]; v_st_id bigint; v_nrg int; v_nfb int; v_new bigint[] := '{}';
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  if exists (select 1 from unnest(array['aufgabe', 'einheit', 'etappe_text', 'reise_stadt', 'reise_land', 'aufgabe_regel', 'aufgabe_fehlbild', 'aufgabe_nicht_schwer', 'lernziel_stand']) t where to_regclass('schule.' || t) is null) then
    raise exception 'H3-T1-AUF_B ABBRUCH – nichts geändert: Tabelle fehlt'; end if;
  if (select md5(string_agg(c.relname || '.' || t.tgname || '.' || t.tgenabled::text || '.' || pg_get_triggerdef(t.oid) || '.' || md5(p.prosrc), ' ; ' order by c.relname, t.tgname)) from pg_trigger t join pg_class c on c.oid = t.tgrelid join pg_proc p on p.oid = t.tgfoid
       where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal and c.relname in ('aufgabe', 'einheit', 'etappe_text', 'reise_stadt', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_nicht_schwer', 'lernziel_stand')) is distinct from '1f900da7cccc361d207f1dce89c849a0' then
    raise exception 'H3-T1-AUF_B ABBRUCH – nichts geändert: Auslöser (Definition, Funktion, Aktivierung) nicht wie geprüft'; end if;
  v_e := array(select e.id from schule.einheit e where e.thema_id = 21 and e.status <> 'ersetzt' order by e.id);
  if v_e is distinct from array[9]::bigint[] then raise exception 'H3-T1-AUF_B ABBRUCH – nichts geändert: Thema 21 hat nicht nur Einheit 9 (%)', v_e; end if;
  select * into v_row from schule.einheit e where e.id = 9 for no key update;   -- sperren; ID-Menge danach noch einmal
  if array(select e.id from schule.einheit e where e.thema_id = 21 and e.status <> 'ersetzt' order by e.id) is distinct from v_e then
    raise exception 'H3-T1-AUF_B ABBRUCH – nichts geändert: Einheiten nach dem Sperren andere'; end if;
  if v_row.status is distinct from 'freigegeben' or v_row.version is distinct from 1 then
    raise exception 'H3-T1-AUF_B ABBRUCH – nichts geändert: Einheit 9 nicht freigegeben/Version 1 (Status %, Version %)', v_row.status, v_row.version; end if;
  v_vor := to_jsonb(v_row);
  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), ''), coalesce(array_agg(a.id order by a.id), '{}') into v_n, v_h, v_ids
    from schule.aufgabe a where a.einheit_id = 9 and (a.variante_gruppe = 'aufteilen' or a.teilfaehigkeit = 'aufteilen');
  v_i := (select q.i - 1 from jsonb_array_elements(v_hz) with ordinality q(x, i) where (q.x->>0)::int = v_n and q.x->>1 = v_h);
  if v_i is null then raise exception 'H3-T1-AUF_B ABBRUCH – nichts geändert: Aufgaben der Etappe aufteilen (alle, auch gesperrte) in keinem erwarteten Zustand (% Zeilen, md5 %)', v_n, v_h; end if;
  if (v_i = 4) is distinct from exists (select 1 from jsonb_array_elements(v_row.inhalt->'etappen') q where q->>'lernziel' = 'aufteilen') then
    raise exception 'H3-T1-AUF_B ABBRUCH – nichts geändert: Etappe im Inhalt und Sichtbarkeit der Aufgaben passen nicht zusammen (Zustand %)', v_i; end if;
  if v_i > 2 then raise exception 'H3-T1-AUF_B ABBRUCH – nichts geändert: erst die späteren Pakete zurücknehmen (Zustand %)', v_i; end if;
  v_pre := array(select a.id from schule.aufgabe a where a.einheit_id = 9 and (a.variante_gruppe = 'aufteilen' or a.teilfaehigkeit = 'aufteilen') and a.pool = 'uebung' and a.stufe = 3 order by a.id);   -- die ganze Kette: IDs aller vorhandenen Aufgaben
  for r in select c.table_name, c.column_name from information_schema.columns c join pg_class cl on cl.relname = c.table_name and cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r'
            where c.table_schema = 'schule' and c.column_name in ('aufgabe_id', 'np_aufgabe_id', 'neue_aufgabe_id', 'ersetzt_test') and c.table_name not in ('aufgabe') loop
    execute format('select count(*) from schule.%I where %I = any($1)', r.table_name, r.column_name) into cnt using v_ids;
    if cnt > 0 then v_f := v_f || format('%s.%s: %s Verweise auf die Aufgaben (Rücknahme gesperrt, von Hand entscheiden)', r.table_name, r.column_name, cnt); end if;
  end loop;
  if cardinality(v_ids) > 0 and exists (select 1 from schule.testsitzung t where t.aufgaben::text ~ ('\m(' || array_to_string(v_ids, '|') || ')\M')) then v_f := array_append(v_f, 'testsitzung: Aufgaben-IDs in einer Sitzung'); end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T1-AUF_B ABBRUCH – nichts geändert: %', array_to_string(v_f, ' | '); end if;
  v_sql := 'select array[' || (select string_agg(format('(select md5(coalesce(string_agg(md5(%s), %L order by md5(%s)), %L)) from schule.%I x%s)', 'x::text', '|', 'x::text', '', t.n, case t.n when 'aufgabe' then ' where x.id <> all($1)' else '' end), ', ' order by t.o)
            from unnest(v_tabs) with ordinality t(n, o) where to_regclass('schule.' || t.n) is not null) || ']';
  execute v_sql into v_fp_vor using v_pre;
  if v_i = 2 then
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = 9; end if;   -- aufgabe_schutz: freigegebene Einheit nur kurz (Vorbild: ee1-29, bestand_berichtigung)
    delete from schule.aufgabe where id = any(v_pre) and einheit_id = 9;
    get diagnostics v_nrg = row_count;
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = 9; end if;
    if v_nrg <> jsonb_array_length(v_d) then v_f := v_f || format('%s statt 9 Aufgaben gelöscht', v_nrg); end if;
  end if;
  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), ''), coalesce(array_agg(a.id order by a.id), '{}') into v_n, v_h, v_ids
    from schule.aufgabe a where a.einheit_id = 9 and (a.variante_gruppe = 'aufteilen' or a.teilfaehigkeit = 'aufteilen');
  v_j := (select q.i - 1 from jsonb_array_elements(v_hz) with ordinality q(x, i) where (q.x->>0)::int = v_n and q.x->>1 = v_h);
  if v_j is null then raise exception 'H3-T1-AUF_B ABBRUCH – nichts geändert: Aufgaben der Etappe aufteilen (alle, auch gesperrte) in keinem erwarteten Zustand (% Zeilen, md5 %)', v_n, v_h; end if;
  if (v_j = 4) is distinct from exists (select 1 from jsonb_array_elements(v_row.inhalt->'etappen') q where q->>'lernziel' = 'aufteilen') then
    raise exception 'H3-T1-AUF_B ABBRUCH – nichts geändert: Etappe im Inhalt und Sichtbarkeit der Aufgaben passen nicht zusammen (Zustand %)', v_j; end if;
  if v_j is distinct from least(v_i, 1) then v_f := v_f || format('Zustand nach der Rücknahme % statt %', v_j, least(v_i, 1)); end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 9;
  if v_nach is distinct from v_vor then v_f := array_append(v_f, 'Einheitszeile 9 verändert'); end if;
  execute v_sql into v_fp_nach using '{}'::bigint[];
  if v_fp_vor is distinct from v_fp_nach then v_f := array_append(v_f, 'Fingerabdruck einer Tabelle verändert (Rücknahme darf nur die Aufgaben des Pakets entfernen)'); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_audit is distinct from (case when v_i = 2 then jsonb_build_object('einheit', 1) else '{}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s (erwartet nur einheit)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T1-AUF_B ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', case when v_i = 2 then 'neu' else 'alt' end, 'geloescht', case when v_i = 2 then v_nrg else 0 end, 'schreibzeilen_je_tabelle', v_audit);
  if v_probe then raise exception 'PROBELAUF bestanden (H3-T1-AUF_B Rücknahme): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice 'H3-T1-AUF_B Rücknahme fertig: %', v_bericht::text;
end $h3a$;
