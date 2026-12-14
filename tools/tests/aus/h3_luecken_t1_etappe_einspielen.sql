-- H3-Lücken Tranche 1 (ETAPPE): schaltet alles in einer Transaktion sichtbar: Aufgaben, Etappe aufteilen (PFLICHT, nach gleichwertig), Kann-Satz, Stadt, Kennzeichnung nicht schwer
-- Erzeugt von tools/h3_luecken_t1.py. Ein do-Block, eine Transaktion; nur auf ausdrücklichen Satz des Projektleiters. Probe und Einspielen gleich bis auf die Zeile v_probe. Reihenfolge AUF_A, AUF_B, AUF_C, RF, ETAPPE; Rücknahme umgekehrt.
do $h3e$
declare
  v_chain boolean;
  v_probe boolean := false;
  v_x constant jsonb := $h3j${"et":{"lernziel":"aufteilen","titel":"Im Verhältnis aufteilen","regel":"Teile zusammenzählen, ⟦einen Teil berechnen⟧, dann mit a und mit b malnehmen.","schritte":[{"text":"Ist die Summe gegeben (hier 120 €): 3 + 5 = 8 Teile."},{"text":"Ein Teil: 120 € : 8 = 15 €.","bild":{"gefaerbt":1,"teil_text":"1 Teil = 15 €"}},{"text":"3 Teile: 3 · 15 € = ⟦45 €⟧.","bild":{"teil_text":"45 €"}},{"text":"5 Teile: 5 · 15 € = ⟦75 €⟧.","bild":{"teil_text":"45 €","zeilen":[{"teile":8,"gefaerbt":5,"teil_text":"75 €"}]}},{"text":"Unterschied gegeben (30 € mehr)? Er gehört zu 5 − 3 = 2 Teilen: 30 € : 2 = ⟦15 €⟧ ein Teil.","bild":{"gefaerbt":2,"teil_text":"30 €"}},{"text":"Ein Anteil gegeben (45 € für 3 Teile)? 45 € : 3 = ⟦15 €⟧ ein Teil, alle 8 Teile: 8 · 15 € = ⟦120 €⟧.","bild":{"gefaerbt":3,"teil_text":"45 €"}}],"bild":{"typ":"bruchstreifen","teile":8,"gefaerbt":3,"ganzes":"120 €"},"fehler":"120 € : 3 und 120 € : 5 ist falsch. Zusammen wären das nur 64 €. Teile durch die ⟦Summe der Teile⟧.","einstieg":"Zwei Geschwister gewinnen 120 €. Eines hat 3 € Einsatz gezahlt, das andere 5 €. Sie verteilen im Verhältnis 3 : 5. Dafür zählt man die ⟦Teile⟧.","woerter":[["Teile","gleich große Stücke; bei 3 : 5 sind es zusammen 8"]]},"tf":{"k":"aufteilen","text":"Im Verhältnis aufteilen","lernziele":["aufteilen"]},"kann":"eine Gesamtmenge im Verhältnis aufteilen, zum Beispiel 220 im Verhältnis 8 : 3","stadt":{"art":"etappe","land_id":6,"thema_id":21,"einheit_id":9,"lernziel":"aufteilen","name":"Oldenburg","breite":53.14118,"laenge":8.21467,"geonames_id":2857458,"geonames_name":"Oldenburg","reihenfolge":9,"kuer_vorschlag":null},"ns":[{"r":381,"k":"H3T1:bruch.brueche#381","g":"Zwei Teilrechnungen nachrechnen genügt; keine Gedankenkette."},{"r":382,"k":"H3T1:bruch.brueche#382","g":"Eine Aussage prüfen: Teile zählen, ein Schritt."},{"r":384,"k":"H3T1:bruch.brueche#384","g":"Bekannter Ablauf; Einsätze nur vorher als Verhältnis aufschreiben."}],"q":"h3-luecken-t1 (Gegenprüfung 13.12.2026): nicht schwer"}$h3j$::jsonb;
  v_m_alt constant text := '2a405ba7eec76c4086f27b3c3e8f5037'; v_m_neu constant text := 'f358ff43bfa776e862981415d4f6d300'; v_sn constant text := $s$select md5(string_agg((to_jsonb(s) || jsonb_build_object('breite', trim_scale(s.breite), 'laenge', trim_scale(s.laenge)))::text, '|' order by s.reihenfolge)) from schule.reise_stadt s where s.land_id = 6 and s.art = 'etappe' and s.id is distinct from $1$s$; v_n_auf constant int := 34; v_fbh constant text := '2d34724b354f1330eb307e81668b7eeb';
  v_st_alt constant text := 'fe998faf911f045ac798c4a52ade450f'; v_st_neu constant text := '8a5e65f00a3b4cb113d7a6a69aa1afb8'; v_nsx constant text := 'f1b2a6630e27ed80447d13ad8bc5b861';
  v_hz constant jsonb := '[[0, ""], [13, "54ed2b3458cf9150fed520c806b508a2"], [22, "b1904b25acb4bebad4af3f841ca585b0"], [34, "3ef9db810a19da85de7592b67cde3b6b"], [34, "71689aa719b4370fcf85a950a639be53"]]'::jsonb;
  v_tabs constant text[] := array['aufgabe', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_vtest', 'aufgabe_nicht_schwer', 'einheit', 'thema', 'etappe_text', 'reise_stadt', 'reise_land', 'zuordnung', 'voraussetzung', 'block', 'block_thema', 'karte_stand', 'lernziel_stand', 'versuch', 'misch_ausgabe', 'sterne', 'route', 'testsitzung', 'rueckmeldung', 'wiederholung', 'lernender', 'regel', 'abgelegt', 'besprochen', 'flug_erstabschluss', 'wdh_runde', 'wdh_runde_etappe', 'wdh_staffel_sicherung', 'cockpit_besprechung_etappe', 'cockpit_np_erstwert', 'cockpit_np_ausgabe'];
  v_f text[] := '{}'; v_xid xid; v_e bigint[]; v_row schule.einheit; v_vor jsonb; v_nach jsonb; v_sql text; v_fp_vor text[]; v_fp_nach text[]; v_n int; v_i int; v_j int; v_h text; v_ids bigint[]; v_pre bigint[] := '{}';
  v_audit jsonb := '{}'; r record; tab text; cnt bigint; v_z text; v_bericht jsonb; v_ist_h text; v_a schule.aufgabe; v_g schule.aufgabe_fehlbild; v_b jsonb; v_inh jsonb; v_pos int; v_nst bigint; v_nsh int; v_land bigint[]; v_st_id bigint; v_nrg int; v_nfb int; v_nls int;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_chain := pg_current_xact_id_if_assigned() is not null; v_xid := pg_current_xact_id()::xid;
  if exists (select 1 from unnest(v_tabs) t where to_regclass('schule.' || t) is null) then
    raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: eine der 34 geprüften Tabellen fehlt'; end if;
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
  if exists (select 1 from unnest(array['antwort_bewerten(schule.aufgabe, jsonb)', 'fehlbild_finden(schule.aufgabe, jsonb)', 'fehlbild_probeantwort(schule.aufgabe, text, integer, text)', 'aufgabe_schwer_zaehlt(schule.aufgabe)', 'aufgabe_zaehlt(schule.aufgabe)', 'wd_regel(text, integer)', 'karte_ziel(bigint, text)', 'karte_typen_noetig(bigint, text)', 'karte_schwer_noetig(bigint, text)']) f where to_regprocedure('schule.' || f) is null) then raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Pflichtfunktion der App fehlt (antwort_bewerten, fehlbild_*, aufgabe_schwer_zaehlt, karte_*)'; end if;
  if v_i < 3 then raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: die 34 Aufgaben (AUF_A/B/C) fehlen oder weichen ab (Zustand %)', v_i; end if;
  v_z := case when v_i = 3 then 'alt' else 'neu' end;
  if md5(coalesce(v_row.inhalt::text, '')) is distinct from (case v_z when 'alt' then v_m_alt else v_m_neu end) then
    raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Inhalt von Einheit 9 weder Vorzustand noch Zustand nach dem Paket (md5 %)', md5(coalesce(v_row.inhalt::text, '')); end if;
  select count(*) into v_nrg from schule.aufgabe_regel q0 where q0.aufgabe_id = any(v_ids) and q0.regel = 'rr.verhaeltnis';
  select count(*), md5(string_agg(a.reihenfolge || (to_jsonb(f) - 'am' - 'aufgabe_id')::text, ';' order by a.reihenfolge, f.nr)) into v_nfb, v_ist_h from schule.aufgabe_fehlbild f join schule.aufgabe a on a.id = f.aufgabe_id where a.id = any(v_ids);
  if v_nrg <> v_n_auf or v_nfb <> 54 or v_ist_h is distinct from v_fbh then
    raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Regel/Fehlbilder der Aufgaben (Paket RF) fehlen oder weichen ab (% Regeln, % Fehlbilder)', v_nrg, v_nfb; end if;
  v_land := array(select l.id from schule.reise_land l where l.thema_id = 21 and l.art = 'flug' order by l.id);
  if v_land is distinct from array[6]::bigint[] then raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Reise-Land von Thema 21 nicht eindeutig (%)', v_land; end if;
  perform 1 from schule.reise_stadt s where s.land_id = 6 order by s.id for update;   
  v_nst := (select s.id from schule.reise_stadt s where s.thema_id = 21 and s.lernziel = 'aufteilen');
  v_pos := (select o from jsonb_array_elements(v_row.inhalt->'etappen') with ordinality q(x, o) where x->>'lernziel' = 'gleichwertig') + 1;
  execute v_sn into v_h using v_nst;
  if v_z = 'alt' then
    if v_nst is not null or exists (select 1 from schule.etappe_text t where t.thema_id = 21 and t.lernziel = 'aufteilen') or exists (select 1 from schule.reise_stadt s where s.geonames_id = (v_x#>>'{stadt,geonames_id}')::bigint)
       or exists (select 1 from schule.aufgabe_nicht_schwer n where n.aufgabe_id = any(v_ids)) or v_pos is distinct from (v_x#>>'{stadt,reihenfolge}')::int or v_h is distinct from v_st_alt then
      raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Stadt, Kann-Satz, GeoNames-Nr. oder Kennzeichnung schon da, Position ungleich 9 oder die 14 Städte nicht wie geprüft'; end if;
  elsif (select to_jsonb(s) - 'id' from schule.reise_stadt s where s.id = v_nst) is distinct from v_x->'stadt' or (select t.kann from schule.etappe_text t where t.thema_id = 21 and t.lernziel = 'aufteilen') is distinct from v_x->>'kann' or v_h is distinct from v_st_neu or not ((select md5(string_agg(a.reihenfolge || '|' || n.schluessel || '|' || n.grund || '|' || n.quelle, ';' order by a.reihenfolge)) from schule.aufgabe_nicht_schwer n join schule.aufgabe a on a.id = n.aufgabe_id where n.aufgabe_id = any(v_ids)) is not distinct from v_nsx) then
    raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Etappe schon aktiv, aber Stadt (alle Felder), Kann-Satz, Städte oder Kennzeichnung nicht wie im Paket (Teilstand)'; end if;
  v_sql := 'select array[' || (select string_agg(format('(select md5(coalesce(string_agg(md5(%s), %L order by md5(%s)), %L)) from schule.%I x%s)', case t.n when 'reise_stadt' then '(to_jsonb(x) - ''reihenfolge'' || jsonb_build_object(''rf'', x.reihenfolge - (case when x.land_id = 6 and x.art = ''etappe'' and x.reihenfolge > $3 then 1 else 0 end)))::text' when 'einheit' then '(case when x.id = 9 then to_jsonb(x) - ''inhalt'' else to_jsonb(x) end)::text' else 'x::text' end, '|', case t.n when 'reise_stadt' then '(to_jsonb(x) - ''reihenfolge'' || jsonb_build_object(''rf'', x.reihenfolge - (case when x.land_id = 6 and x.art = ''etappe'' and x.reihenfolge > $3 then 1 else 0 end)))::text' when 'einheit' then '(case when x.id = 9 then to_jsonb(x) - ''inhalt'' else to_jsonb(x) end)::text' else 'x::text' end, '', t.n, case t.n when 'aufgabe' then ' where x.id <> all($1)' when 'etappe_text' then ' where (x.thema_id, x.lernziel) is distinct from (21, ''aufteilen'')' when 'reise_stadt' then ' where x.id <> all($2)' when 'aufgabe_nicht_schwer' then ' where x.aufgabe_id <> all($1)' else '' end), ', ' order by t.o)
            from unnest(v_tabs) with ordinality t(n, o) where to_regclass('schule.' || t.n) is not null) || ']';
  execute v_sql into v_fp_vor using v_ids, array[coalesce(v_nst, 0)], case when v_z = 'neu' then v_pos else 2147483647 end;
  v_nsh := (select count(*) from schule.reise_stadt s where s.land_id = 6 and s.art = 'etappe' and s.reihenfolge >= v_pos);
  if v_z = 'alt' then   -- alles in einer Transaktion; Status nur kurz geprueft (einheit_schutz/aufgabe_schutz)
    v_inh := v_row.inhalt;
    v_inh := jsonb_set(v_inh, '{etappen}', (select jsonb_agg(q.x order by q.k) from (select x, o * 2 k from jsonb_array_elements(v_inh->'etappen') with ordinality q(x, o) union all select v_x->'et', (v_pos - 1) * 2 + 1) q));
    v_inh := jsonb_set(v_inh, '{abschnitte}', (select jsonb_agg(case when ab->'lernziele' ? 'gleichwertig' and not ab->'lernziele' ? 'aufteilen'
        then jsonb_set(ab, '{lernziele}', (select jsonb_agg(l order by k) from (select l, o * 2 k from jsonb_array_elements(ab->'lernziele') with ordinality q2(l, o) union all select to_jsonb('aufteilen'::text), (select o * 2 + 1 from jsonb_array_elements_text(ab->'lernziele') with ordinality q3(l, o) where l = 'gleichwertig')) z)) else ab end order by o)
        from jsonb_array_elements(v_inh->'abschnitte') with ordinality q(ab, o)));
    v_inh := jsonb_set(v_inh, '{teilfaehigkeiten}', (v_inh->'teilfaehigkeiten') || jsonb_build_array(v_x->'tf'));
    v_inh := jsonb_set(v_inh, '{bewertung,lernziele_pflicht}', (v_inh#>'{bewertung,lernziele_pflicht}') || to_jsonb('aufteilen'::text));
    update schule.einheit set status = 'geprueft' where id = 9;
    update schule.aufgabe set freigegeben = true where id = any(v_ids);
    update schule.einheit set inhalt = v_inh where id = 9;
    update schule.einheit set status = 'freigegeben' where id = 9;
    insert into schule.etappe_text (thema_id, lernziel, kann, geaendert_am) values (21, 'aufteilen', v_x->>'kann', now());
    update schule.reise_stadt set reihenfolge = reihenfolge + 1000 where land_id = 6 and art = 'etappe' and reihenfolge >= v_pos;
    update schule.reise_stadt set reihenfolge = reihenfolge - 999 where land_id = 6 and art = 'etappe' and reihenfolge >= 1000;
    insert into schule.reise_stadt (art, land_id, thema_id, einheit_id, lernziel, name, breite, laenge, geonames_id, geonames_name, reihenfolge, kuer_vorschlag)
      select s.art, s.land_id, s.thema_id, s.einheit_id, s.lernziel, s.name, s.breite, s.laenge, s.geonames_id, s.geonames_name, s.reihenfolge, s.kuer_vorschlag from jsonb_populate_record(null::schule.reise_stadt, v_x->'stadt') s returning id into v_st_id;
    insert into schule.aufgabe_nicht_schwer (aufgabe_id, schluessel, grund, quelle, am)
      select a.id, x->>'k', x->>'g', v_x->>'q', now() from jsonb_array_elements(v_x->'ns') x join schule.aufgabe a on a.id = any(v_ids) and a.reihenfolge = (x->>'r')::int and a.pool = 'uebung';
  else v_st_id := v_nst; end if;
  v_nst := v_st_id;
  -- Selbstprüfung
  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), '') into v_n, v_h from schule.aufgabe a where a.einheit_id = 9 and (a.variante_gruppe = 'aufteilen' or a.teilfaehigkeit = 'aufteilen');
  if (v_n::text, v_h) is distinct from (v_hz->4->>0, v_hz->4->>1) then v_f := v_f || format('Aufgaben nicht im Zustand 4 (%s Zeilen)', v_n); end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 9;
  if (v_nach - 'inhalt') is distinct from (v_vor - 'inhalt') then v_f := array_append(v_f, 'Einheitszeile 9 außer inhalt verändert'); end if;
  if md5((v_nach->'inhalt')::text) is distinct from v_m_neu then v_f := v_f || format('Inhalt nicht wie erwartet (md5 %s)', md5((v_nach->'inhalt')::text)); end if;
  execute v_sn into v_h using v_nst;
  if (select to_jsonb(s) - 'id' from schule.reise_stadt s where s.id = v_nst) is distinct from v_x->'stadt' or v_h is distinct from v_st_neu
     or (select array_agg(s.reihenfolge order by s.reihenfolge) from schule.reise_stadt s where s.land_id = 6 and s.art = 'etappe') is distinct from (select array_agg(g) from generate_series(1, 15) g) then v_f := array_append(v_f, 'Stadt (alle Felder), Städte 1 bis 14 oder Reihenfolge 1..15 nicht wie erwartet'); end if;
  if (select t.kann from schule.etappe_text t where t.thema_id = 21 and t.lernziel = 'aufteilen') is distinct from v_x->>'kann' then v_f := array_append(v_f, 'Kann-Satz fehlt'); end if;
  if not ((select md5(string_agg(a.reihenfolge || '|' || n.schluessel || '|' || n.grund || '|' || n.quelle, ';' order by a.reihenfolge)) from schule.aufgabe_nicht_schwer n join schule.aufgabe a on a.id = n.aufgabe_id where n.aufgabe_id = any(v_ids)) is not distinct from v_nsx) then v_f := array_append(v_f, 'Kennzeichnung nicht schwer nicht wie im Paket'); end if;
  -- landbar: Ziel, Typen, schwere Übung, und EXAKT die schweren Übungen: Schalter 1 = 49, 52, 344, 345, 383, 385; Schalter 0 = alle neun
  if schule.karte_ziel(9, 'aufteilen') is distinct from 6 or schule.karte_typen_noetig(9, 'aufteilen') is distinct from 2 or not schule.karte_schwer_noetig(9, 'aufteilen')
     or (select array_agg(a.reihenfolge order by a.reihenfolge) from schule.aufgabe a where a.id = any(v_ids) and a.pool = 'uebung' and a.stufe = 3 and a.freigegeben and a.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung') and schule.aufgabe_schwer_zaehlt(a))
        is distinct from (case when schule.wd_regel('stufe3_nicht_schwer_an', 0) = 1 then array[49, 52, 344, 345, 383, 385] else array[49, 52, 344, 345, 381, 382, 383, 384, 385] end) then
    v_f := array_append(v_f, 'Etappe nicht landbar (Ziel/Typen/schwere Übungen)'); end if;
  execute v_sql into v_fp_nach using v_ids, array[v_st_id], v_pos;
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert (Tabellen-Nr. %s)', (select string_agg(i::text, ',') from generate_subscripts(v_fp_vor, 1) i where v_fp_vor[i] is distinct from v_fp_nach[i])); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if not v_chain and v_audit is distinct from (case when v_z = 'alt' then jsonb_build_object('aufgabe', v_n_auf, 'einheit', 1, 'etappe_text', 1, 'reise_stadt', 1 + v_nsh, 'aufgabe_nicht_schwer', jsonb_array_length(v_x->'ns')) else '{}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T1-ETAPPE ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_z, 'stadt_platz', v_pos, 'schreibzeilen_je_tabelle', v_audit, 'pflicht', jsonb_array_length(v_nach->'inhalt'->'bewertung'->'lernziele_pflicht'),
    'flugtest_fragen', (select count(*) from schule.aufgabe a where a.einheit_id = 9 and a.pool = 'test' and a.freigegeben and not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id)));
  if v_probe then raise exception 'PROBELAUF bestanden (H3-T1-ETAPPE): alles zurückgerollt, nichts eingespielt. Bericht: %', v_bericht::text; end if;
  raise notice 'H3-T1-ETAPPE eingespielt: %', v_bericht::text;
end $h3e$;
