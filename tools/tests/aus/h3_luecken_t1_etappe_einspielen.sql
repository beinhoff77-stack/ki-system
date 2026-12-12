-- H3-Lücken Tranche 1 (ETAPPE) – Probe oder Einspielen oder Rücknahme (Zeile v_probe / Dateiname): Etappe aufteilen (nach gleichwertig, Pflicht) in Einheit 9, Kann-Satz, Stadt; Bindung am Inhalt (md5)
-- Erzeugt von tools/h3_luecken_t1.py (nicht von Hand ändern). Ein do-Block, eine Transaktion, kein BEGIN/COMMIT. Nur mit ausdrücklichem Satz des Projektleiters/Nutzers einspielen.
-- Probe (v_probe = true, rollt ALLES zurück) und Einspielen sind byte-gleich bis auf die Zeile v_probe. Zweiter Lauf: nichts schreiben. Nicht schreiben, solange ein Kind lernt (Fingerabdrücke -> sonst Abbruch, einfach wiederholen).
-- Reihenfolge: AUFG (A, B) -> RF -> ETAPPE; Rücknahme: ETAPPE -> RF -> AUFG. Danach: python3 -I tools/h3_luecken_t1.py --themen (Themen-Dateien nachziehen).
do $h3e$
declare
  v_probe boolean := false;
  v_x constant jsonb := $h3j${"et":{"lernziel":"aufteilen","titel":"Im Verhältnis aufteilen","regel":"Teile zusammenzählen, ⟦einen Teil berechnen⟧, dann mit a und mit b malnehmen.","schritte":[{"text":"3 + 5 = 8 Teile."},{"text":"Ein Teil: 120 € : 8 = 15 €.","bild":{"teil_text":"1 Teil = 15 €"}},{"text":"3 Teile: 3 · 15 € = ⟦45 €⟧.","bild":{"teil_text":"45 €"}},{"text":"5 Teile: 5 · 15 € = ⟦75 €⟧.","bild":{"teil_text":"45 €","zeilen":[{"teile":8,"gefaerbt":5}]}}],"bild":{"typ":"bruchstreifen","teile":8,"gefaerbt":3,"ganzes":"120 €"},"fehler":"120 € : 3 und 120 € : 5 ist falsch. Zusammen wären das nur 64 €. Teile durch die ⟦Summe der Teile⟧.","einstieg":"Zwei Geschwister gewinnen 120 €. Eines hat 3 € Einsatz gezahlt, das andere 5 €. Sie verteilen im Verhältnis 3 : 5. Dafür zählt man die ⟦Teile⟧.","woerter":[["Teile","gleich große Stücke; bei 3 : 5 sind es zusammen 8"]]},"tf":{"k":"aufteilen","text":"Im Verhältnis aufteilen","lernziele":["aufteilen"]},"kann":"eine Gesamtmenge im Verhältnis aufteilen, zum Beispiel 110 im Verhältnis 7 : 4","stadt":{"name":"Oldenburg","b":53.14118,"l":8.21467,"g":2857458,"gn":"Oldenburg"}}$h3j$::jsonb;
  v_agg constant jsonb := '{"f": "50a0cc2c0db23e78227a8b88a606faaf", "a": "fcc82bba9ae36e8970ed819034842b3e", "o": "bcde4d104136256ae292762511d0924e", "h": "febdd0263c9b23eaad951bed4a156f39", "w": "261e672282803d59b9d8ffae8c06a64e"}'::jsonb; v_m_alt constant text := '2a405ba7eec76c4086f27b3c3e8f5037'; v_m_neu constant text := '5e53e1d6ad55a3794370d3978b21b022'; v_n_auf constant int := 34;
  v_tabs constant text[] := array['aufgabe', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_vtest', 'aufgabe_nicht_schwer', 'einheit', 'thema', 'etappe_text', 'reise_stadt', 'reise_land', 'zuordnung', 'voraussetzung', 'block', 'block_thema', 'karte_stand', 'lernziel_stand', 'versuch', 'misch_ausgabe', 'sterne', 'route', 'testsitzung', 'rueckmeldung', 'wiederholung', 'lernender', 'regel', 'abgelegt', 'besprochen', 'flug_erstabschluss', 'wdh_runde', 'wdh_runde_etappe', 'wdh_staffel_sicherung', 'cockpit_besprechung_etappe', 'cockpit_np_erstwert', 'cockpit_np_ausgabe'];
  v_f text[] := '{}'; v_xid xid; v_e bigint[]; v_row schule.einheit; v_vor jsonb; v_nach jsonb; v_sql text; v_fp_vor text[]; v_fp_nach text[]; v_n int; v_audit jsonb := '{}'; r record;
  tab text; cnt bigint; v_z text; v_bericht jsonb; v_ist jsonb; v_b jsonb; v_a schule.aufgabe; v_inh jsonb; v_ist_h text; v_pos int; v_land bigint[]; v_st_ids bigint[]; v_st_id bigint; v_nst bigint; v_nsh int;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  if to_regclass('schule.aufgabe') is null or to_regclass('schule.einheit') is null or to_regclass('schule.etappe_text') is null or to_regclass('schule.reise_stadt') is null
     or to_regclass('schule.reise_land') is null then raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Tabelle fehlt'; end if;
  if (select md5(string_agg(c.relname || '.' || pg_get_triggerdef(t.oid), ' ; ' order by c.relname, t.tgname)) from pg_trigger t join pg_class c on c.oid = t.tgrelid
       where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal
         and c.relname in ('aufgabe', 'einheit', 'etappe_text', 'reise_stadt', 'aufgabe_fehlbild', 'aufgabe_regel')) is distinct from '7f3b361b0c80914682b9d399d28a9531' then
    raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Trigger auf aufgabe/einheit/etappe_text/reise_stadt/Regelbezug nicht wie bei der Prüfung (Nebenwirkungen unbekannt)'; end if;
  v_e := array(select e.id from schule.einheit e where e.thema_id = 21 and e.status <> 'ersetzt' order by e.id);
  if v_e is distinct from array[9]::bigint[] then raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Thema 21 hat nicht genau die Einheit 9 (%)', v_e; end if;
  select * into v_row from schule.einheit e where e.id = 9 for no key update;   -- sperren; ID-Menge danach noch einmal
  if array(select e.id from schule.einheit e where e.thema_id = 21 and e.status <> 'ersetzt' order by e.id) is distinct from v_e then
    raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Ziel-Einheiten nach dem Sperren andere als vorher'; end if;
  v_vor := to_jsonb(v_row);
  -- Aufgaben da? (genau die 34 des Pakets AUFG)
  select count(*), jsonb_build_object('f', md5(string_agg(md5(a.frage::text), ',' order by md5(a.frage::text))), 'a', md5(string_agg(md5(coalesce(a.antworten::text, '~')), ',' order by md5(coalesce(a.antworten::text, '~')))),
         'o', md5(string_agg(md5(a.loesung::text), ',' order by md5(a.loesung::text))), 'h', md5(string_agg(md5(coalesce(a.tipp, '~')), ',' order by md5(coalesce(a.tipp, '~')))),
         'w', md5(string_agg(md5(coalesce(a.loesungsweg, '~')), ',' order by md5(coalesce(a.loesungsweg, '~'))))) into v_n, v_ist
    from schule.aufgabe a where a.einheit_id = 9 and a.variante_gruppe = 'aufteilen' and a.freigegeben;
  if v_n <> v_n_auf or v_ist is distinct from v_agg then raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: die 34 Aufgaben des Pakets AUFG fehlen oder weichen ab (% da)', v_n; end if;
  -- Regel und Fehlbilder da? (Paket RF: Regel bei allen 34 Aufgaben, 54 Fehlbilder)
  select count(*) into v_n from schule.aufgabe_regel rg join schule.aufgabe a on a.id = rg.aufgabe_id where a.einheit_id = 9 and a.variante_gruppe = 'aufteilen' and rg.regel = 'rr.verhaeltnis';
  if v_n <> v_n_auf or (select count(*) from schule.aufgabe_regel rg join schule.aufgabe a on a.id = rg.aufgabe_id where a.einheit_id = 9 and a.variante_gruppe = 'aufteilen') <> v_n_auf then
    raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Regel der Aufgaben (Paket RF) fehlt oder weicht ab (% von 34)', v_n; end if;
  select count(*), md5(string_agg(a.reihenfolge || '|' || f.nr || '|' || f.art || '|' || coalesce(f.luecke::text, '~') || '|' || f.wert || '|' || f.beschreibung || '|' || coalesce(f.fehlbild, '~') || '|' || coalesce(f.regel, '~'), ';' order by a.reihenfolge, f.nr))
    into v_n, v_ist_h from schule.aufgabe_fehlbild f join schule.aufgabe a on a.id = f.aufgabe_id where a.einheit_id = 9 and a.variante_gruppe = 'aufteilen';
  if v_n <> 54 or v_ist_h is distinct from 'ea5ecfc952ef6ac43bda10c7ae77ea2e' then raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Fehlbilder der Aufgaben (Paket RF) fehlen oder weichen ab (% da)', v_n; end if;
  v_land := array(select l.id from schule.reise_land l where l.thema_id = 21 and l.art = 'flug' order by l.id);
  if v_land is distinct from array[6]::bigint[] then raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Reise-Land von Thema 21 nicht eindeutig (%)', v_land; end if;
  perform 1 from schule.reise_stadt s where s.land_id = 6 order by s.id for update;   -- Städte des Landes sperren
  v_st_ids := array(select s.id from schule.reise_stadt s where s.land_id = 6 and s.art = 'etappe' order by s.id);

  v_z := case when md5(coalesce(v_row.inhalt::text, '')) = v_m_neu then 'neu' when md5(coalesce(v_row.inhalt::text, '')) = v_m_alt then 'alt' else 'fremd' end;
  if v_z = 'fremd' then raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Inhalt von Einheit 9 weder Vorzustand noch Zustand nach dem Paket (md5 %, NULL = leer)', md5(coalesce(v_row.inhalt::text, '')); end if;
  if v_z = 'alt' and (exists (select 1 from schule.reise_stadt s where s.thema_id = 21 and s.lernziel = 'aufteilen') or exists (select 1 from schule.etappe_text t where t.thema_id = 21 and t.lernziel = 'aufteilen')
                      or exists (select 1 from schule.reise_stadt s where s.geonames_id = (v_x#>>'{stadt,g}')::bigint)) then
    raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Inhalt im Vorzustand, aber Stadt, Kann-Satz oder GeoNames-Nr. schon vergeben'; end if;
  if v_z = 'neu' and ((select count(*) from schule.reise_stadt s where s.thema_id = 21 and s.lernziel = 'aufteilen' and s.geonames_id = (v_x#>>'{stadt,g}')::bigint) <> 1
                      or (select t.kann from schule.etappe_text t where t.thema_id = 21 and t.lernziel = 'aufteilen') is distinct from v_x->>'kann') then
    raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Inhalt schon neu, Stadt oder Kann-Satz aber nicht wie im Paket (Teilstand)'; end if;
  v_nst := (select s.id from schule.reise_stadt s where s.thema_id = 21 and s.lernziel = 'aufteilen');

  v_sql := 'select array[' || (select string_agg(format('(select md5(coalesce(string_agg(md5(%s), %L order by md5(%s)), %L)) from schule.%I x%s)',
              case t.n when 'reise_stadt' then '(to_jsonb(x) - ''reihenfolge'')::text' when 'einheit' then '(case when x.id = 9 then to_jsonb(x) - ''inhalt'' else to_jsonb(x) end)::text' else 'x::text' end, '|',
              case t.n when 'reise_stadt' then '(to_jsonb(x) - ''reihenfolge'')::text' when 'einheit' then '(case when x.id = 9 then to_jsonb(x) - ''inhalt'' else to_jsonb(x) end)::text' else 'x::text' end, '', t.n,
              case t.n when 'aufgabe' then ' where x.id <> all($1)' when 'reise_stadt' then ' where x.id <> all($2)' when 'etappe_text' then ' where (x.thema_id, x.lernziel) is distinct from (21, ''aufteilen'')' else '' end), ', ' order by t.o)
            from unnest(v_tabs) with ordinality t(n, o) where to_regclass('schule.' || t.n) is not null) || ']';
  execute v_sql into v_fp_vor using '{}'::bigint[], array[coalesce(v_nst, 0)];
  v_pos := (select o from jsonb_array_elements(v_row.inhalt->'etappen') with ordinality q(x, o) where x->>'lernziel' = 'gleichwertig') + 1;
  v_nsh := (select count(*) from schule.reise_stadt s where s.land_id = 6 and s.art = 'etappe' and s.reihenfolge >= v_pos);
  if v_z = 'alt' then
    v_inh := v_row.inhalt;
    v_inh := jsonb_set(v_inh, '{etappen}', (select jsonb_agg(q.x order by q.k) from (select x, o * 2 k from jsonb_array_elements(v_inh->'etappen') with ordinality q(x, o) union all select v_x->'et', (v_pos - 1) * 2 + 1) q));
    v_inh := jsonb_set(v_inh, '{abschnitte}', (select jsonb_agg(case when ab->'lernziele' ? 'gleichwertig' and not ab->'lernziele' ? 'aufteilen'
        then jsonb_set(ab, '{lernziele}', (select jsonb_agg(l order by k) from (select l, o * 2 k from jsonb_array_elements(ab->'lernziele') with ordinality q2(l, o) union all select to_jsonb('aufteilen'::text), (select o * 2 + 1 from jsonb_array_elements_text(ab->'lernziele') with ordinality q3(l, o) where l = 'gleichwertig')) z)) else ab end order by o)
        from jsonb_array_elements(v_inh->'abschnitte') with ordinality q(ab, o)));
    v_inh := jsonb_set(v_inh, '{teilfaehigkeiten}', (v_inh->'teilfaehigkeiten') || jsonb_build_array(v_x->'tf'));
    v_inh := jsonb_set(v_inh, '{bewertung,lernziele_pflicht}', (v_inh#>'{bewertung,lernziele_pflicht}') || to_jsonb('aufteilen'::text));
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = 9; end if;   -- einheit_schutz: nur für diesen Schritt
    update schule.einheit set inhalt = v_inh where id = 9;
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = 9; end if;
    insert into schule.etappe_text (thema_id, lernziel, kann, geaendert_am) values (21, 'aufteilen', v_x->>'kann', now());
    update schule.reise_stadt set reihenfolge = reihenfolge + 1000 where land_id = 6 and art = 'etappe' and reihenfolge >= v_pos;
    update schule.reise_stadt set reihenfolge = reihenfolge - 999 where land_id = 6 and art = 'etappe' and reihenfolge >= 1000;
    insert into schule.reise_stadt (art, land_id, thema_id, einheit_id, lernziel, name, breite, laenge, geonames_id, geonames_name, reihenfolge, kuer_vorschlag)
      values ('etappe', 6, 21, 9, 'aufteilen', v_x#>>'{stadt,name}', (v_x#>>'{stadt,b}')::numeric, (v_x#>>'{stadt,l}')::numeric, (v_x#>>'{stadt,g}')::bigint, v_x#>>'{stadt,gn}', v_pos, null)
      returning id into v_st_id;
  else v_st_id := v_nst; end if;
  -- 4. Selbstprüfung
  -- Hausregel (aufgaben-vorgaben.md): Stufe 1 >= 4 aus 2 Typen, Stufe 2 >= 6 aus 3, Stufe 3 >= 8 aus 4 (Pool uebung); Test 1, Korrektur 3, Sicherung 6
  for r in select s, count(*) n, count(distinct coalesce(a.typ, '-')) t from generate_series(1, 3) s left join schule.aufgabe a on a.einheit_id = 9 and a.variante_gruppe = 'aufteilen' and a.pool = 'uebung' and a.stufe = s group by s loop
    if r.n < (array[4, 6, 8])[r.s] or r.t < (array[2, 3, 4])[r.s] then v_f := v_f || format('Hausregel Stufe %s verfehlt (% Aufgaben, % Typen)', r.s, r.n, r.t); end if;
  end loop;
  if (select count(*) from schule.aufgabe a where a.einheit_id = 9 and a.variante_gruppe = 'aufteilen' and a.pool = 'test') <> 1
     or (select count(*) from schule.aufgabe a where a.einheit_id = 9 and a.variante_gruppe = 'aufteilen' and a.pool = 'korrektur') <> 3
     or (select count(*) from schule.aufgabe a where a.einheit_id = 9 and a.variante_gruppe = 'aufteilen' and a.pool = 'sicherung') <> 6 then v_f := v_f || 'Hausregel Test/Korrektur/Sicherung verfehlt'; end if;
  -- Lösung wird von der App-Bewertung als richtig gewertet (nur wenn die Funktion da ist)
  if to_regprocedure('schule.antwort_bewerten(schule.aufgabe, jsonb)') is not null then
    for v_a in select a.* from schule.aufgabe a where a.einheit_id = 9 and a.variante_gruppe = 'aufteilen' order by a.id loop
      v_b := case v_a.antworttyp when 'zahl' then jsonb_build_object('wert', replace(v_a.loesung->>'wert', '.', ','))
                               when 'auswahl' then jsonb_build_object('index', v_a.loesung->'index')
                               when 'luecken' then jsonb_build_object('werte', v_a.loesung->'werte') end;
      if not coalesce((schule.antwort_bewerten(v_a, v_b)->>'richtig')::boolean, false) then v_f := v_f || format('Aufgabe %s: Lösung wird nicht als richtig bewertet', v_a.id); end if;
    end loop;
  end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 9;
  if (v_nach - 'inhalt') is distinct from (v_vor - 'inhalt') then v_f := v_f || 'Einheitszeile 9 außer inhalt verändert'; end if;
  if md5((v_nach->'inhalt')::text) is distinct from v_m_neu then v_f := v_f || format('Inhalt nicht wie erwartet (md5 %s)', md5((v_nach->'inhalt')::text)); end if;
  if (select array_agg(s.lernziel order by s.reihenfolge) from schule.reise_stadt s where s.land_id = 6 and s.art = 'etappe')
     is distinct from (select array_agg(x->>'lernziel' order by o) from jsonb_array_elements(v_nach->'inhalt'->'etappen') with ordinality q(x, o)) then v_f := v_f || 'Städte-Reihenfolge ungleich Etappen-Reihenfolge'; end if;
  if (select array_agg(s.reihenfolge order by s.reihenfolge) from schule.reise_stadt s where s.land_id = 6 and s.art = 'etappe') is distinct from (select array_agg(g) from generate_series(1, 15) g) then v_f := v_f || 'Reihenfolge der Städte nicht 1..15'; end if;
  if exists (select 1 from jsonb_array_elements(v_nach->'inhalt'->'bewertung'->'lernziele_vertiefung') l where l#>>'{}' = 'aufteilen') or (select count(*) from jsonb_array_elements(v_nach->'inhalt'->'bewertung'->'lernziele_pflicht') l where l#>>'{}' = 'aufteilen') <> 1 then
    v_f := v_f || 'aufteilen muss genau einmal Pflicht und nicht Vertiefung sein'; end if;
  if (select t.kann from schule.etappe_text t where t.thema_id = 21 and t.lernziel = 'aufteilen') is distinct from v_x->>'kann' then v_f := v_f || 'Kann-Satz fehlt'; end if;
  execute v_sql into v_fp_nach using '{}'::bigint[], array[v_st_id];
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert (Tabellen-Nr. %s)', (select string_agg(i::text, ',') from generate_subscripts(v_fp_vor, 1) i where v_fp_vor[i] is distinct from v_fp_nach[i])); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_audit is distinct from (case when v_z = 'alt' then jsonb_build_object('einheit', 1, 'etappe_text', 1, 'reise_stadt', 1 + v_nsh) else '{}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T1-ETAPPE ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_z, 'etappen_nachher', jsonb_array_length(v_nach->'inhalt'->'etappen'), 'stadt_platz', v_pos, 'staedte_nachgerueckt', v_nsh, 'schreibzeilen_je_tabelle', v_audit, 'fehler', 0,
    'pflicht_etappen_jetzt', jsonb_array_length(v_nach->'inhalt'->'bewertung'->'lernziele_pflicht'),
    'kinder_mit_lernziel_stand_in_einheit_9', (select count(distinct s.lernender_id) from schule.lernziel_stand s where s.einheit_id = 9),
    'abgeschlossene_flugtests_einheit_9', (select count(*) from schule.testsitzung t where t.einheit_id = 9 and t.art = 'blocktest' and t.status = 'abgeschlossen'));
  if v_probe then raise exception 'PROBELAUF bestanden (H3-T1-ETAPPE): alles zurückgerollt, nichts eingespielt. Bericht: %', v_bericht::text; end if;
  raise notice 'H3-T1-ETAPPE eingespielt: %', v_bericht::text;
end $h3e$;
