-- H3-Lücken Tranche 1 (ETAPPE): nimmt Etappe aufteilen zurück: zuerst Aufgaben unsichtbar, Etappe aus Inhalt, Stadt, Kann-Satz, Kennzeichnung; Vorzustand md5-gleich
-- Erzeugt von tools/h3_luecken_t1.py (nicht von Hand ändern). Ein do-Block, eine Transaktion. Nur mit ausdrücklichem Satz des Projektleiters einspielen.
-- Probe (v_probe = true, rollt alles zurück) und Einspielen sind byte-gleich bis auf die Zeile v_probe. Reihenfolge: AUF_A, AUF_B, AUF_C, RF, ETAPPE (erst ETAPPE macht sichtbar); Rücknahme umgekehrt.
do $h3e$
declare
  v_probe boolean := false;
  v_x constant jsonb := $h3j${"et":{"lernziel":"aufteilen","titel":"Im Verhältnis aufteilen","regel":"Teile zusammenzählen, ⟦einen Teil berechnen⟧, dann mit a und mit b malnehmen.","schritte":[{"text":"Ist die Summe gegeben (hier 120 €): 3 + 5 = 8 Teile."},{"text":"Ein Teil: 120 € : 8 = 15 €.","bild":{"gefaerbt":1,"teil_text":"1 Teil = 15 €"}},{"text":"3 Teile: 3 · 15 € = ⟦45 €⟧.","bild":{"teil_text":"45 €"}},{"text":"5 Teile: 5 · 15 € = ⟦75 €⟧.","bild":{"teil_text":"45 €","zeilen":[{"teile":8,"gefaerbt":5,"teil_text":"75 €"}]}},{"text":"Ist der Unterschied gegeben (der zweite bekommt 30 € mehr)? Er gehört zu 5 − 3 = 2 Teilen. Also ist 30 € : 2 = ⟦15 €⟧ ein Teil.","bild":{"gefaerbt":2,"teil_text":"30 €"}},{"text":"Ist ein Anteil gegeben (der erste bekommt 45 €)? Er gehört zu 3 Teilen. Also ist 45 € : 3 = ⟦15 €⟧ ein Teil, und alle 8 Teile sind 8 · 15 € = ⟦120 €⟧.","bild":{"gefaerbt":3,"teil_text":"45 €"}}],"bild":{"typ":"bruchstreifen","teile":8,"gefaerbt":3,"ganzes":"120 €"},"fehler":"120 € : 3 und 120 € : 5 ist falsch. Zusammen wären das nur 64 €. Teile durch die ⟦Summe der Teile⟧.","einstieg":"Zwei Geschwister gewinnen 120 €. Eines hat 3 € Einsatz gezahlt, das andere 5 €. Sie verteilen im Verhältnis 3 : 5. Dafür zählt man die ⟦Teile⟧.","woerter":[["Teile","gleich große Stücke; bei 3 : 5 sind es zusammen 8"]]},"tf":{"k":"aufteilen","text":"Im Verhältnis aufteilen","lernziele":["aufteilen"]},"kann":"eine Gesamtmenge im Verhältnis aufteilen, zum Beispiel 220 im Verhältnis 8 : 3","stadt":{"art":"etappe","land_id":6,"thema_id":21,"einheit_id":9,"lernziel":"aufteilen","name":"Oldenburg","breite":53.14118,"laenge":8.21467,"geonames_id":2857458,"geonames_name":"Oldenburg","reihenfolge":9,"kuer_vorschlag":null},"ns":[{"r":381,"k":"H3T1:bruch.brueche#381","g":"Zwei Teilrechnungen nachrechnen genügt; keine Gedankenkette."},{"r":382,"k":"H3T1:bruch.brueche#382","g":"Eine Aussage prüfen: Teile zählen, ein Schritt."},{"r":384,"k":"H3T1:bruch.brueche#384","g":"Bekannter Ablauf; Einsätze nur vorher als Verhältnis aufschreiben."}],"q":"h3-luecken-t1 (Gegenprüfung 13.12.2026): nicht schwer"}$h3j$::jsonb;
  v_m_alt constant text := '2a405ba7eec76c4086f27b3c3e8f5037'; v_m_neu constant text := '0275b1580067f33e0180d2f5bfaef4a0'; v_n_auf constant int := 34; v_fbh constant text := '289e66a9ca9a99c31745d41b3505623f';
  v_st_alt constant text := 'fe998faf911f045ac798c4a52ade450f'; v_st_neu constant text := '8a5e65f00a3b4cb113d7a6a69aa1afb8'; v_nsx constant text := 'f1b2a6630e27ed80447d13ad8bc5b861';
  v_hz constant jsonb := '[[0, ""], [13, "54ed2b3458cf9150fed520c806b508a2"], [22, "ea75d413ce15444385b979b9a3401d42"], [34, "5803a32efb6bd0c61a3df9525fd804c6"], [34, "6f0303032fc34545c75937d3691b3fa7"]]'::jsonb;
  v_tabs constant text[] := array['aufgabe', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_vtest', 'aufgabe_nicht_schwer', 'einheit', 'thema', 'etappe_text', 'reise_stadt', 'reise_land', 'zuordnung', 'voraussetzung', 'block', 'block_thema', 'karte_stand', 'lernziel_stand', 'versuch', 'misch_ausgabe', 'sterne', 'route', 'testsitzung', 'rueckmeldung', 'wiederholung', 'lernender', 'regel', 'abgelegt', 'besprochen', 'flug_erstabschluss', 'wdh_runde', 'wdh_runde_etappe', 'wdh_staffel_sicherung', 'cockpit_besprechung_etappe', 'cockpit_np_erstwert', 'cockpit_np_ausgabe'];
  v_f text[] := '{}'; v_xid xid; v_e bigint[]; v_row schule.einheit; v_vor jsonb; v_nach jsonb; v_sql text; v_fp_vor text[]; v_fp_nach text[]; v_n int; v_i int; v_j int; v_h text; v_ids bigint[]; v_pre bigint[] := '{}';
  v_audit jsonb := '{}'; r record; tab text; cnt bigint; v_z text; v_bericht jsonb; v_ist_h text; v_a schule.aufgabe; v_g schule.aufgabe_fehlbild; v_b jsonb; v_inh jsonb; v_pos int; v_nst bigint; v_nsh int; v_land bigint[]; v_st_id bigint; v_nrg int; v_nfb int;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  if exists (select 1 from unnest(array['aufgabe', 'einheit', 'etappe_text', 'reise_stadt', 'reise_land', 'aufgabe_regel', 'aufgabe_fehlbild', 'aufgabe_nicht_schwer', 'lernziel_stand']) t where to_regclass('schule.' || t) is null) then
    raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Tabelle fehlt'; end if;
  if (select md5(string_agg(c.relname || '.' || t.tgname || '.' || t.tgenabled::text || '.' || pg_get_triggerdef(t.oid) || '.' || md5(p.prosrc), ' ; ' order by c.relname, t.tgname)) from pg_trigger t join pg_class c on c.oid = t.tgrelid join pg_proc p on p.oid = t.tgfoid
       where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal and c.relname in ('aufgabe', 'einheit', 'etappe_text', 'reise_stadt', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_nicht_schwer', 'lernziel_stand')) is distinct from '1f900da7cccc361d207f1dce89c849a0' then
    raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Auslöser (Definition, Funktion, Aktivierung) nicht wie geprüft'; end if;
  v_e := array(select e.id from schule.einheit e where e.thema_id = 21 and e.status <> 'ersetzt' order by e.id);
  if v_e is distinct from array[9]::bigint[] then raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Thema 21 hat nicht nur Einheit 9 (%)', v_e; end if;
  select * into v_row from schule.einheit e where e.id = 9 for no key update;   -- sperren; ID-Menge danach noch einmal
  if array(select e.id from schule.einheit e where e.thema_id = 21 and e.status <> 'ersetzt' order by e.id) is distinct from v_e then
    raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Einheiten nach dem Sperren andere'; end if;
  if v_row.status is distinct from 'freigegeben' or v_row.version is distinct from 1 then
    raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Einheit 9 nicht freigegeben/Version 1 (Status %, Version %)', v_row.status, v_row.version; end if;
  v_vor := to_jsonb(v_row);
  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), ''), coalesce(array_agg(a.id order by a.id), '{}') into v_n, v_h, v_ids
    from schule.aufgabe a where a.einheit_id = 9 and (a.variante_gruppe = 'aufteilen' or a.teilfaehigkeit = 'aufteilen');
  v_i := (select q.i - 1 from jsonb_array_elements(v_hz) with ordinality q(x, i) where (q.x->>0)::int = v_n and q.x->>1 = v_h);
  if v_i is null then raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Aufgaben der Etappe aufteilen (alle, auch gesperrte) in keinem erwarteten Zustand (% Zeilen, md5 %)', v_n, v_h; end if;
  if (v_i = 4) is distinct from exists (select 1 from jsonb_array_elements(v_row.inhalt->'etappen') q where q->>'lernziel' = 'aufteilen') then
    raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Etappe im Inhalt und Sichtbarkeit der Aufgaben passen nicht zusammen (Zustand %)', v_i; end if;
  v_land := array(select l.id from schule.reise_land l where l.thema_id = 21 and l.art = 'flug' order by l.id);
  if v_land is distinct from array[6]::bigint[] then raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Reise-Land von Thema 21 nicht eindeutig (%)', v_land; end if;
  perform 1 from schule.reise_stadt s where s.land_id = 6 order by s.id for update;   
  v_nst := (select s.id from schule.reise_stadt s where s.thema_id = 21 and s.lernziel = 'aufteilen');
  v_pos := (select o from jsonb_array_elements(v_row.inhalt->'etappen') with ordinality q(x, o) where x->>'lernziel' = 'gleichwertig') + 1;
  v_z := case when v_i = 4 then 'neu' else 'alt' end;
  if v_i = 3 and md5(coalesce(v_row.inhalt::text, '')) is distinct from v_m_alt then raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Inhalt von Einheit 9 weder Vorzustand noch Zustand nach dem Paket (md5 %)', md5(coalesce(v_row.inhalt::text, '')); end if;
  if v_i = 0 and v_nst is null and not exists (select 1 from schule.etappe_text t where t.thema_id = 21 and t.lernziel = 'aufteilen') then if v_probe then raise exception 'PROBELAUF bestanden (H3-T1-ETAPPE Rücknahme): schon zurückgenommen, nichts zu tun'; end if; raise notice 'H3-T1-ETAPPE Rücknahme: schon zurückgenommen, nichts zu tun'; return; end if;
  if v_i < 3 then raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Zustand % (Aufgaben unvollständig); die Rücknahme der Aufgaben-Pakete steht an', v_i; end if;
  if v_z = 'alt' and (v_nst is not null or exists (select 1 from schule.etappe_text t where t.thema_id = 21 and t.lernziel = 'aufteilen') or exists (select 1 from schule.aufgabe_nicht_schwer n where n.aufgabe_id = any(v_ids))) then
    raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Etappe nicht aktiv, aber Stadt, Kann-Satz oder Kennzeichnung noch da (Teilstand)'; end if;
  -- Vorabprüfung der ganzen Kette (bevor irgendetwas zurückgenommen wird): Verweise von Kinder-/Testdaten auf die Aufgaben und die Etappe
  for r in select c.table_name, c.column_name from information_schema.columns c join pg_class cl on cl.relname = c.table_name and cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r'
            where c.table_schema = 'schule' and c.column_name in ('aufgabe_id', 'np_aufgabe_id', 'neue_aufgabe_id', 'ersetzt_test') and c.table_name not in ('aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild', 'aufgabe_nicht_schwer') loop
    execute format('select count(*) from schule.%I where %I = any($1)', r.table_name, r.column_name) into cnt using v_ids;
    if cnt > 0 then v_f := v_f || format('%s.%s: %s Verweise auf die Aufgaben (Rücknahme gesperrt, von Hand entscheiden)', r.table_name, r.column_name, cnt); end if;
  end loop;
  if cardinality(v_ids) > 0 and exists (select 1 from schule.testsitzung t where t.aufgaben::text ~ ('\m(' || array_to_string(v_ids, '|') || ')\M')) then v_f := array_append(v_f, 'testsitzung: Aufgaben-IDs in einer Sitzung'); end if;
  for r in select c.table_name from information_schema.columns c join pg_class cl on cl.relname = c.table_name and cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r'
            where c.table_schema = 'schule' and c.column_name = 'lernziel' and c.table_name not in ('etappe_text', 'reise_stadt', 'lernziel_stand') loop
    if exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = r.table_name and c.column_name = 'einheit_id') then
      execute format('select count(*) from schule.%I where einheit_id = 9 and lernziel = ''aufteilen''', r.table_name) into cnt;
      if cnt > 0 then v_f := v_f || format('%s: %s Zeilen zur Etappe aufteilen (Kinderdaten) – Rücknahme gesperrt', r.table_name, cnt); end if; end if;
  end loop;
  -- lernziel_stand: beim ersten Lesen der Einheit legt lernziele_anlegen je Kind eine Zeile an. Unberührte Zeilen (offen, 0 Fehler, 0 Sicherungen, keine Sitzung) entstehen von selbst neu und werden mit entfernt; berührte sperren.
  select count(*) filter (where status = 'offen' and fehler_anzahl = 0 and sicherungen = 0 and letzte_sitzung_id is null), count(*) filter (where not (status = 'offen' and fehler_anzahl = 0 and sicherungen = 0 and letzte_sitzung_id is null))
    into v_n, cnt from schule.lernziel_stand where einheit_id = 9 and lernziel = 'aufteilen';
  if cnt > 0 then v_f := v_f || format('lernziel_stand: %s Zeilen mit Fortschritt zur Etappe aufteilen – Rücknahme gesperrt (Kind hat schon geübt)', cnt); end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: %', array_to_string(v_f, ' | '); end if;
  if v_z = 'neu' then
    if md5(coalesce(v_row.inhalt::text, '')) is distinct from v_m_neu then raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Inhalt von Einheit 9 weder Vorzustand noch Zustand nach dem Paket (md5 %)', md5(coalesce(v_row.inhalt::text, '')); end if;
    if (select to_jsonb(s) - 'id' from schule.reise_stadt s where s.id = v_nst) is distinct from v_x->'stadt' or v_pos is distinct from (v_x#>>'{stadt,reihenfolge}')::int
       or (select t.kann from schule.etappe_text t where t.thema_id = 21 and t.lernziel = 'aufteilen') is distinct from v_x->>'kann'
       or (select md5(string_agg(to_jsonb(s)::text, '|' order by s.reihenfolge)) from schule.reise_stadt s where s.land_id = 6 and s.art = 'etappe' and s.id is distinct from v_nst) is distinct from v_st_neu or not ((select md5(string_agg(a.reihenfolge || '|' || n.schluessel || '|' || n.grund || '|' || n.quelle, ';' order by a.reihenfolge)) from schule.aufgabe_nicht_schwer n join schule.aufgabe a on a.id = n.aufgabe_id where n.aufgabe_id = any(v_ids)) is not distinct from v_nsx) then
      raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Stadt (alle Felder), Kann-Satz, Städte-Reihenfolge oder Kennzeichnung nicht wie im Paket (fremd verändert?)'; end if;
  elsif (select md5(string_agg(to_jsonb(s)::text, '|' order by s.reihenfolge)) from schule.reise_stadt s where s.land_id = 6 and s.art = 'etappe' and s.id is distinct from v_nst) is distinct from v_st_alt then raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: die 14 Städte des Deutschland-Flugs nicht wie bei der Prüfung'; end if;
  v_sql := 'select array[' || (select string_agg(format('(select md5(coalesce(string_agg(md5(%s), %L order by md5(%s)), %L)) from schule.%I x%s)', case t.n when 'reise_stadt' then '(to_jsonb(x) - ''reihenfolge'' || jsonb_build_object(''rf'', x.reihenfolge - (case when x.land_id = 6 and x.art = ''etappe'' and x.reihenfolge > $3 then 1 else 0 end)))::text' when 'einheit' then '(case when x.id = 9 then to_jsonb(x) - ''inhalt'' else to_jsonb(x) end)::text' else 'x::text' end, '|', case t.n when 'reise_stadt' then '(to_jsonb(x) - ''reihenfolge'' || jsonb_build_object(''rf'', x.reihenfolge - (case when x.land_id = 6 and x.art = ''etappe'' and x.reihenfolge > $3 then 1 else 0 end)))::text' when 'einheit' then '(case when x.id = 9 then to_jsonb(x) - ''inhalt'' else to_jsonb(x) end)::text' else 'x::text' end, '', t.n, case t.n when 'aufgabe' then ' where x.id <> all($1)' when 'etappe_text' then ' where (x.thema_id, x.lernziel) is distinct from (21, ''aufteilen'')' when 'reise_stadt' then ' where x.id <> all($2)' when 'aufgabe_nicht_schwer' then ' where x.aufgabe_id <> all($1)' when 'lernziel_stand' then ' where not (x.einheit_id = 9 and x.lernziel = ''aufteilen'')' else '' end), ', ' order by t.o)
            from unnest(v_tabs) with ordinality t(n, o) where to_regclass('schule.' || t.n) is not null) || ']';
  execute v_sql into v_fp_vor using v_ids, array[coalesce(v_nst, 0)], v_pos;
  if v_z = 'neu' then
    v_inh := v_row.inhalt;
    v_inh := jsonb_set(v_inh, '{etappen}', (select jsonb_agg(q.x order by q.o) from jsonb_array_elements(v_inh->'etappen') with ordinality q(x, o) where q.x->>'lernziel' <> 'aufteilen'));
    v_inh := jsonb_set(v_inh, '{abschnitte}', (select jsonb_agg(jsonb_set(ab, '{lernziele}', (select coalesce(jsonb_agg(l), '[]') from jsonb_array_elements(ab->'lernziele') l where l#>>'{}' <> 'aufteilen')) order by o) from jsonb_array_elements(v_inh->'abschnitte') with ordinality q(ab, o)));
    v_inh := jsonb_set(v_inh, '{teilfaehigkeiten}', (select jsonb_agg(q.x order by q.o) from jsonb_array_elements(v_inh->'teilfaehigkeiten') with ordinality q(x, o) where q.x->>'k' <> 'aufteilen'));
    v_inh := jsonb_set(v_inh, '{bewertung,lernziele_pflicht}', (select coalesce(jsonb_agg(l order by o), '[]') from jsonb_array_elements(v_inh#>'{bewertung,lernziele_pflicht}') with ordinality q(l, o) where l#>>'{}' <> 'aufteilen'));
    if md5(v_inh::text) is distinct from v_m_alt then raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: zurückgebauter Inhalt ergibt nicht den Vorzustand (md5 %)', md5(v_inh::text); end if;
    -- zuerst unsichtbar schalten, dann abbauen (alles in dieser einen Transaktion)
    update schule.einheit set status = 'geprueft' where id = 9;
    update schule.aufgabe set freigegeben = false where id = any(v_ids);
    update schule.einheit set inhalt = v_inh where id = 9;
    update schule.einheit set status = 'freigegeben' where id = 9;
    delete from schule.aufgabe_nicht_schwer where aufgabe_id = any(v_ids);
    delete from schule.reise_stadt where id = v_nst;
    update schule.reise_stadt set reihenfolge = reihenfolge + 1000 where land_id = 6 and art = 'etappe' and reihenfolge > v_pos;
    update schule.reise_stadt set reihenfolge = reihenfolge - 1001 where land_id = 6 and art = 'etappe' and reihenfolge >= 1000;
    delete from schule.etappe_text where thema_id = 21 and lernziel = 'aufteilen';
  end if;
  delete from schule.lernziel_stand where einheit_id = 9 and lernziel = 'aufteilen';
  get diagnostics cnt = row_count;
  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), '') into v_n, v_h from schule.aufgabe a where a.einheit_id = 9 and (a.variante_gruppe = 'aufteilen' or a.teilfaehigkeit = 'aufteilen');
  if (v_n::text, v_h) is distinct from (v_hz->3->>0, v_hz->3->>1) then v_f := v_f || format('Aufgaben nicht im Zustand 3 (% Zeilen)', v_n); end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 9;
  if v_z = 'neu' and (md5((v_nach->'inhalt')::text) is distinct from v_m_alt or (v_nach - 'inhalt') is distinct from (v_vor - 'inhalt')) then v_f := array_append(v_f, 'Einheit 9 nicht im Vorzustand'); end if;
  if v_z = 'alt' and v_nach is distinct from v_vor then v_f := array_append(v_f, 'Einheitszeile 9 verändert'); end if;
  if (select md5(string_agg(to_jsonb(s)::text, '|' order by s.reihenfolge)) from schule.reise_stadt s where s.land_id = 6 and s.art = 'etappe' and s.id is distinct from v_nst) is distinct from v_st_alt then v_f := array_append(v_f, 'Städte 1 bis 14 nicht wie vorher'); end if;
  execute v_sql into v_fp_nach using v_ids, '{}'::bigint[], 2147483647;
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert (Tabellen-Nr. %s)', (select string_agg(i::text, ',') from generate_subscripts(v_fp_vor, 1) i where v_fp_vor[i] is distinct from v_fp_nach[i])); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_audit is distinct from (case when v_z = 'neu' then jsonb_build_object('aufgabe', v_n_auf, 'einheit', 1, 'reise_stadt', (select count(*) from schule.reise_stadt s where s.land_id = 6 and s.reihenfolge >= v_pos)) else '{}'::jsonb end) then
    v_f := v_f || format('Schreibprüfung: %s', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T1-ETAPPE ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_z, 'lernziel_stand_entfernt', cnt, 'schreibzeilen_je_tabelle', v_audit);
  if v_probe then raise exception 'PROBELAUF bestanden (H3-T1-ETAPPE Rücknahme): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice 'H3-T1-ETAPPE Rücknahme fertig: %', v_bericht::text;
end $h3e$;
