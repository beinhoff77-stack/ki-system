-- H3-Lücken Tranche 1 (AUF_C): löscht die 12 (unsichtbaren) Aufgaben dieses Teils (nur im erwarteten Zustand, nicht solange spätere Pakete oder Verweise da sind)
-- Erzeugt von tools/h3_luecken_t1.py (nicht von Hand ändern). Ein do-Block, eine Transaktion. Nur mit ausdrücklichem Satz des Projektleiters einspielen.
-- Probe (v_probe = true, rollt alles zurück) und Einspielen sind byte-gleich bis auf die Zeile v_probe. Reihenfolge: AUF_A, AUF_B, AUF_C, RF, ETAPPE (erst ETAPPE macht sichtbar); Rücknahme umgekehrt.
do $h3a$
declare
  v_probe boolean := false;
  v_d constant jsonb := $h3j$[{"r":103,"p":"test","s":2,"y":"zahl","f":{"text":"Ein 108 m langes Seil wird im Verhältnis 7 : 5 zerschnitten. Wie lang ist das kürzere Stück?"},"o":{"wert":45,"einheit":"m"},"w":"12 Teile; ein Teil = 108 m : 12 = 9 m. Kürzeres Stück: 5 · 9 m = 45 m."},{"r":207,"p":"korrektur","s":2,"y":"luecken","f":{"text":"Zwei Geschwister teilen sich 180 € Gewinn im Verhältnis 3 : 1. Wie viel bekommt jedes? Trage die Beträge in der Reihenfolge des Verhältnisses ein.","schablone":"□ € und □ €","hinweis":"Beträge in €"},"o":{"werte":[135,45]},"w":"4 Teile, ein Teil = 180 € : 4 = 45 €. 3 · 45 € = 135 €, 1 · 45 € = 45 €."},{"r":208,"p":"korrektur","s":2,"y":"zahl","f":{"text":"Für einen Teig werden Mehl und Zucker im Verhältnis 6 : 5 gemischt, zusammen 495 g. Wie viel Gramm Zucker sind es?"},"o":{"wert":225,"einheit":"g"},"w":"11 Teile; ein Teil = 495 g : 11 = 45 g. Zucker: 5 · 45 g = 225 g."},{"r":209,"p":"korrektur","s":2,"y":"luecken","f":{"text":"Zwei Geschwister teilen sich 390 € Gewinn im Verhältnis 7 : 6. Wie viel bekommt jedes? Trage die Beträge in der Reihenfolge des Verhältnisses ein.","schablone":"□ € und □ €","hinweis":"Beträge in €"},"o":{"werte":[210,180]},"w":"13 Teile, ein Teil = 390 € : 13 = 30 €. 7 · 30 € = 210 €, 6 · 30 € = 180 €."},{"r":313,"p":"sicherung","s":2,"y":"luecken","f":{"text":"Zwei Geschwister teilen sich 690 € Gewinn im Verhältnis 1 : 5. Wie viel bekommt jedes? Trage die Beträge in der Reihenfolge des Verhältnisses ein.","schablone":"□ € und □ €","hinweis":"Beträge in €"},"o":{"werte":[115,575]},"w":"6 Teile, ein Teil = 690 € : 6 = 115 €. 1 · 115 € = 115 €, 5 · 115 € = 575 €."},{"r":314,"p":"sicherung","s":2,"y":"zahl","f":{"text":"Für einen Teig werden Mehl und Zucker im Verhältnis 7 : 2 gemischt, zusammen 1 710 g. Wie viel Gramm Zucker sind es?"},"o":{"wert":380,"einheit":"g"},"w":"9 Teile; ein Teil = 1 710 g : 9 = 190 g. Zucker: 2 · 190 g = 380 g."},{"r":315,"p":"sicherung","s":2,"y":"zahl","f":{"text":"Für einen Teig werden Mehl und Zucker im Verhältnis 7 : 6 gemischt, zusammen 2 470 g. Wie viel Gramm Zucker sind es?"},"o":{"wert":1140,"einheit":"g"},"w":"13 Teile; ein Teil = 2 470 g : 13 = 190 g. Zucker: 6 · 190 g = 1 140 g."},{"r":316,"p":"sicherung","s":2,"y":"luecken","f":{"text":"Zwei Geschwister teilen sich 2 035 € Gewinn im Verhältnis 4 : 7. Wie viel bekommt jedes? Trage die Beträge in der Reihenfolge des Verhältnisses ein.","schablone":"□ € und □ €","hinweis":"Beträge in €"},"o":{"werte":[740,1295]},"w":"11 Teile, ein Teil = 2 035 € : 11 = 185 €. 4 · 185 € = 740 €, 7 · 185 € = 1295 €."},{"r":317,"p":"sicherung","s":2,"y":"luecken","f":{"text":"Zwei Geschwister teilen sich 805 € Gewinn im Verhältnis 2 : 5. Wie viel bekommt jedes? Trage die Beträge in der Reihenfolge des Verhältnisses ein.","schablone":"□ € und □ €","hinweis":"Beträge in €"},"o":{"werte":[230,575]},"w":"7 Teile, ein Teil = 805 € : 7 = 115 €. 2 · 115 € = 230 €, 5 · 115 € = 575 €."},{"r":318,"p":"sicherung","s":2,"y":"zahl","f":{"text":"Ein 112,5 m langes Seil wird im Verhältnis 4 : 5 zerschnitten. Wie lang ist das kürzere Stück?"},"o":{"wert":50,"einheit":"m"},"w":"9 Teile; ein Teil = 112,5 m : 9 = 12,5 m. Kürzeres Stück: 4 · 12,5 m = 50 m."},{"r":386,"p":"bonus","s":3,"y":"zahl","f":{"text":"Drei Geschwister teilen Bonbons. Vom jüngsten zum ältesten Kind sind die Anteile 2 : 3 : 4. Das jüngste bekommt 12 Bonbons weniger als das älteste. Wie viele Bonbons sind es insgesamt?"},"o":{"wert":54},"w":"Der Unterschied sind 4 − 2 = 2 Teile = 12 Bonbons, also ein Teil 6. Insgesamt 9 Teile: 54 Bonbons (12, 18, 24).","g":"knobel","h":"Wie viele Teile sind der Unterschied?"},{"r":387,"p":"bonus","s":3,"y":"zahl","f":{"text":"Ein Betrag wird im Verhältnis 3 : 5 geteilt. Bei einer Teilung im Verhältnis 1 : 1 bekäme der Erste 30 € mehr. Wie groß ist der Betrag?"},"o":{"wert":240,"einheit":"€"},"w":"3 : 5 sind 8 Teile. Bei 1 : 1 bekommt jeder 4 Teile. Der Erste bekäme also 1 Teil mehr: 1 Teil = 30 €. Betrag 8 · 30 = 240 €.","g":"knobel","h":"Wie viele Teile bekommt der Erste jeweils?"}]$h3j$::jsonb;
  v_hz constant jsonb := '[[0, ""], [13, "54ed2b3458cf9150fed520c806b508a2"], [22, "ea75d413ce15444385b979b9a3401d42"], [34, "5803a32efb6bd0c61a3df9525fd804c6"], [34, "6f0303032fc34545c75937d3691b3fa7"]]'::jsonb;
  v_tabs constant text[] := array['aufgabe', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_vtest', 'aufgabe_nicht_schwer', 'einheit', 'thema', 'etappe_text', 'reise_stadt', 'reise_land', 'zuordnung', 'voraussetzung', 'block', 'block_thema', 'karte_stand', 'lernziel_stand', 'versuch', 'misch_ausgabe', 'sterne', 'route', 'testsitzung', 'rueckmeldung', 'wiederholung', 'lernender', 'regel', 'abgelegt', 'besprochen', 'flug_erstabschluss', 'wdh_runde', 'wdh_runde_etappe', 'wdh_staffel_sicherung', 'cockpit_besprechung_etappe', 'cockpit_np_erstwert', 'cockpit_np_ausgabe'];
  v_f text[] := '{}'; v_xid xid; v_e bigint[]; v_row schule.einheit; v_vor jsonb; v_nach jsonb; v_sql text; v_fp_vor text[]; v_fp_nach text[]; v_n int; v_i int; v_j int; v_h text; v_ids bigint[]; v_pre bigint[] := '{}';
  v_audit jsonb := '{}'; r record; tab text; cnt bigint; v_z text; v_bericht jsonb; v_ist_h text; v_a schule.aufgabe; v_g schule.aufgabe_fehlbild; v_b jsonb; v_inh jsonb; v_pos int; v_nst bigint; v_nsh int; v_land bigint[]; v_st_id bigint; v_nrg int; v_nfb int; v_new bigint[] := '{}';
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  if exists (select 1 from unnest(array['aufgabe', 'einheit', 'etappe_text', 'reise_stadt', 'reise_land', 'aufgabe_regel', 'aufgabe_fehlbild', 'aufgabe_nicht_schwer', 'lernziel_stand']) t where to_regclass('schule.' || t) is null) then
    raise exception 'H3-T1-AUF_C ABBRUCH – nichts geändert: Tabelle fehlt'; end if;
  if (select md5(string_agg(c.relname || '.' || t.tgname || '.' || t.tgenabled::text || '.' || pg_get_triggerdef(t.oid) || '.' || md5(p.prosrc), ' ; ' order by c.relname, t.tgname)) from pg_trigger t join pg_class c on c.oid = t.tgrelid join pg_proc p on p.oid = t.tgfoid
       where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal and c.relname in ('aufgabe', 'einheit', 'etappe_text', 'reise_stadt', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_nicht_schwer', 'lernziel_stand')) is distinct from '1f900da7cccc361d207f1dce89c849a0' then
    raise exception 'H3-T1-AUF_C ABBRUCH – nichts geändert: Auslöser (Definition, Funktion, Aktivierung) nicht wie geprüft'; end if;
  v_e := array(select e.id from schule.einheit e where e.thema_id = 21 and e.status <> 'ersetzt' order by e.id);
  if v_e is distinct from array[9]::bigint[] then raise exception 'H3-T1-AUF_C ABBRUCH – nichts geändert: Thema 21 hat nicht nur Einheit 9 (%)', v_e; end if;
  select * into v_row from schule.einheit e where e.id = 9 for no key update;   -- sperren; ID-Menge danach noch einmal
  if array(select e.id from schule.einheit e where e.thema_id = 21 and e.status <> 'ersetzt' order by e.id) is distinct from v_e then
    raise exception 'H3-T1-AUF_C ABBRUCH – nichts geändert: Einheiten nach dem Sperren andere'; end if;
  if v_row.status is distinct from 'freigegeben' or v_row.version is distinct from 1 then
    raise exception 'H3-T1-AUF_C ABBRUCH – nichts geändert: Einheit 9 nicht freigegeben/Version 1 (Status %, Version %)', v_row.status, v_row.version; end if;
  v_vor := to_jsonb(v_row);
  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), ''), coalesce(array_agg(a.id order by a.id), '{}') into v_n, v_h, v_ids
    from schule.aufgabe a where a.einheit_id = 9 and (a.variante_gruppe = 'aufteilen' or a.teilfaehigkeit = 'aufteilen');
  v_i := (select q.i - 1 from jsonb_array_elements(v_hz) with ordinality q(x, i) where (q.x->>0)::int = v_n and q.x->>1 = v_h);
  if v_i is null then raise exception 'H3-T1-AUF_C ABBRUCH – nichts geändert: Aufgaben der Etappe aufteilen (alle, auch gesperrte) in keinem erwarteten Zustand (% Zeilen, md5 %)', v_n, v_h; end if;
  if (v_i = 4) is distinct from exists (select 1 from jsonb_array_elements(v_row.inhalt->'etappen') q where q->>'lernziel' = 'aufteilen') then
    raise exception 'H3-T1-AUF_C ABBRUCH – nichts geändert: Etappe im Inhalt und Sichtbarkeit der Aufgaben passen nicht zusammen (Zustand %)', v_i; end if;
  if v_i > 3 then raise exception 'H3-T1-AUF_C ABBRUCH – nichts geändert: erst die späteren Pakete zurücknehmen (Zustand %)', v_i; end if;
  v_pre := array(select a.id from schule.aufgabe a where a.einheit_id = 9 and (a.variante_gruppe = 'aufteilen' or a.teilfaehigkeit = 'aufteilen') and a.pool <> 'uebung' order by a.id);   -- die ganze Kette: IDs aller vorhandenen Aufgaben
  for r in select c.table_name, c.column_name from information_schema.columns c join pg_class cl on cl.relname = c.table_name and cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r'
            where c.table_schema = 'schule' and c.column_name in ('aufgabe_id', 'np_aufgabe_id', 'neue_aufgabe_id', 'ersetzt_test') and c.table_name not in ('aufgabe') loop
    execute format('select count(*) from schule.%I where %I = any($1)', r.table_name, r.column_name) into cnt using v_ids;
    if cnt > 0 then v_f := v_f || format('%s.%s: %s Verweise auf die Aufgaben (Rücknahme gesperrt, von Hand entscheiden)', r.table_name, r.column_name, cnt); end if;
  end loop;
  if cardinality(v_ids) > 0 and exists (select 1 from schule.testsitzung t where t.aufgaben::text ~ ('\m(' || array_to_string(v_ids, '|') || ')\M')) then v_f := array_append(v_f, 'testsitzung: Aufgaben-IDs in einer Sitzung'); end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T1-AUF_C ABBRUCH – nichts geändert: %', array_to_string(v_f, ' | '); end if;
  v_sql := 'select array[' || (select string_agg(format('(select md5(coalesce(string_agg(md5(%s), %L order by md5(%s)), %L)) from schule.%I x%s)', 'x::text', '|', 'x::text', '', t.n, case t.n when 'aufgabe' then ' where x.id <> all($1)' else '' end), ', ' order by t.o)
            from unnest(v_tabs) with ordinality t(n, o) where to_regclass('schule.' || t.n) is not null) || ']';
  execute v_sql into v_fp_vor using v_pre;
  if v_i = 3 then
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = 9; end if;   -- aufgabe_schutz: freigegebene Einheit nur kurz (Vorbild: ee1-29, bestand_berichtigung)
    delete from schule.aufgabe where id = any(v_pre) and einheit_id = 9;
    get diagnostics v_nrg = row_count;
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = 9; end if;
    if v_nrg <> jsonb_array_length(v_d) then v_f := v_f || format('%s statt 12 Aufgaben gelöscht', v_nrg); end if;
  end if;
  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), ''), coalesce(array_agg(a.id order by a.id), '{}') into v_n, v_h, v_ids
    from schule.aufgabe a where a.einheit_id = 9 and (a.variante_gruppe = 'aufteilen' or a.teilfaehigkeit = 'aufteilen');
  v_j := (select q.i - 1 from jsonb_array_elements(v_hz) with ordinality q(x, i) where (q.x->>0)::int = v_n and q.x->>1 = v_h);
  if v_j is null then raise exception 'H3-T1-AUF_C ABBRUCH – nichts geändert: Aufgaben der Etappe aufteilen (alle, auch gesperrte) in keinem erwarteten Zustand (% Zeilen, md5 %)', v_n, v_h; end if;
  if (v_j = 4) is distinct from exists (select 1 from jsonb_array_elements(v_row.inhalt->'etappen') q where q->>'lernziel' = 'aufteilen') then
    raise exception 'H3-T1-AUF_C ABBRUCH – nichts geändert: Etappe im Inhalt und Sichtbarkeit der Aufgaben passen nicht zusammen (Zustand %)', v_j; end if;
  if v_j is distinct from least(v_i, 2) then v_f := v_f || format('Zustand nach der Rücknahme % statt %', v_j, least(v_i, 2)); end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 9;
  if v_nach is distinct from v_vor then v_f := array_append(v_f, 'Einheitszeile 9 verändert'); end if;
  execute v_sql into v_fp_nach using '{}'::bigint[];
  if v_fp_vor is distinct from v_fp_nach then v_f := array_append(v_f, 'Fingerabdruck einer Tabelle verändert (Rücknahme darf nur die Aufgaben des Pakets entfernen)'); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_audit is distinct from (case when v_i = 3 then jsonb_build_object('einheit', 1) else '{}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s (erwartet nur einheit)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T1-AUF_C ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', case when v_i = 3 then 'neu' else 'alt' end, 'geloescht', case when v_i = 3 then v_nrg else 0 end, 'schreibzeilen_je_tabelle', v_audit);
  if v_probe then raise exception 'PROBELAUF bestanden (H3-T1-AUF_C Rücknahme): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice 'H3-T1-AUF_C Rücknahme fertig: %', v_bericht::text;
end $h3a$;
