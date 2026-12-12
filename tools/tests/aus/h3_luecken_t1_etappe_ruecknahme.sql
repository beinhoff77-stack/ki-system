-- H3-Lücken Tranche 1 (ETAPPE) – Probe oder Einspielen oder Rücknahme (Zeile v_probe / Dateiname): nimmt Etappe aufteilen aus Einheit 9 heraus, löscht Stadt und Kann-Satz, rückt die Städte nach (Vorzustand md5-gleich)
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
  v_land := array(select l.id from schule.reise_land l where l.thema_id = 21 and l.art = 'flug' order by l.id);
  if v_land is distinct from array[6]::bigint[] then raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Reise-Land von Thema 21 nicht eindeutig (%)', v_land; end if;
  perform 1 from schule.reise_stadt s where s.land_id = 6 order by s.id for update;   -- Städte des Landes sperren
  v_st_ids := array(select s.id from schule.reise_stadt s where s.land_id = 6 and s.art = 'etappe' order by s.id);

  v_z := case when md5(coalesce(v_row.inhalt::text, '')) = v_m_neu then 'neu' when md5(coalesce(v_row.inhalt::text, '')) = v_m_alt then 'alt' else 'fremd' end;
  if v_z = 'fremd' then raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Inhalt von Einheit 9 weder Vorzustand noch Zustand nach dem Paket (md5 %)', md5(coalesce(v_row.inhalt::text, '')); end if;
  if v_z = 'alt' and (exists (select 1 from schule.reise_stadt s where s.thema_id = 21 and s.lernziel = 'aufteilen') or exists (select 1 from schule.etappe_text t where t.thema_id = 21 and t.lernziel = 'aufteilen')) then
    raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Inhalt im Vorzustand, aber Stadt oder Kann-Satz noch da (Teilstand)'; end if;
  if v_z = 'neu' then
    for r in select c.table_name from information_schema.columns c join pg_class cl on cl.relname = c.table_name and cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r'
              where c.table_schema = 'schule' and c.column_name = 'lernziel' and c.table_name not in ('etappe_text', 'reise_stadt') loop
      if exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = r.table_name and c.column_name = 'einheit_id') then
        execute format('select count(*) from schule.%I where einheit_id = 9 and lernziel = ''aufteilen''', r.table_name) into cnt;
        if cnt > 0 then v_f := v_f || format('%s: %s Zeilen zur Etappe aufteilen (Kinderdaten) – Rücknahme gesperrt', r.table_name, cnt); end if; end if;
    end loop;
    if array_length(v_f, 1) > 0 then raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: %', array_to_string(v_f, ' | '); end if;
  end if;
  v_nst := (select s.id from schule.reise_stadt s where s.thema_id = 21 and s.lernziel = 'aufteilen');

  v_sql := 'select array[' || (select string_agg(format('(select md5(coalesce(string_agg(md5(%s), %L order by md5(%s)), %L)) from schule.%I x%s)',
              case t.n when 'reise_stadt' then '(to_jsonb(x) - ''reihenfolge'')::text' when 'einheit' then '(case when x.id = 9 then to_jsonb(x) - ''inhalt'' else to_jsonb(x) end)::text' else 'x::text' end, '|',
              case t.n when 'reise_stadt' then '(to_jsonb(x) - ''reihenfolge'')::text' when 'einheit' then '(case when x.id = 9 then to_jsonb(x) - ''inhalt'' else to_jsonb(x) end)::text' else 'x::text' end, '', t.n,
              case t.n when 'aufgabe' then ' where x.id <> all($1)' when 'reise_stadt' then ' where x.id <> all($2)' when 'etappe_text' then ' where (x.thema_id, x.lernziel) is distinct from (21, ''aufteilen'')' else '' end), ', ' order by t.o)
            from unnest(v_tabs) with ordinality t(n, o) where to_regclass('schule.' || t.n) is not null) || ']';
  execute v_sql into v_fp_vor using '{}'::bigint[], array[coalesce(v_nst, 0)];
  if v_z = 'neu' then
    v_inh := v_row.inhalt;
    v_inh := jsonb_set(v_inh, '{etappen}', (select jsonb_agg(q.x order by q.o) from jsonb_array_elements(v_inh->'etappen') with ordinality q(x, o) where q.x->>'lernziel' <> 'aufteilen'));
    v_inh := jsonb_set(v_inh, '{abschnitte}', (select jsonb_agg(jsonb_set(ab, '{lernziele}', (select coalesce(jsonb_agg(l), '[]') from jsonb_array_elements(ab->'lernziele') l where l#>>'{}' <> 'aufteilen')) order by o) from jsonb_array_elements(v_inh->'abschnitte') with ordinality q(ab, o)));
    v_inh := jsonb_set(v_inh, '{teilfaehigkeiten}', (select jsonb_agg(q.x order by q.o) from jsonb_array_elements(v_inh->'teilfaehigkeiten') with ordinality q(x, o) where q.x->>'k' <> 'aufteilen'));
    v_inh := jsonb_set(v_inh, '{bewertung,lernziele_pflicht}', (select coalesce(jsonb_agg(l order by o), '[]') from jsonb_array_elements(v_inh#>'{bewertung,lernziele_pflicht}') with ordinality q(l, o) where l#>>'{}' <> 'aufteilen'));
    if md5(v_inh::text) is distinct from v_m_alt then raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: zurückgebauter Inhalt ergibt nicht den Vorzustand (md5 %)', md5(v_inh::text); end if;
    if (select count(*) from schule.reise_stadt s where s.thema_id = 21 and s.lernziel = 'aufteilen' and s.einheit_id = 9 and s.land_id = 6 and s.art = 'etappe' and s.name = v_x#>>'{stadt,name}' and s.geonames_id = (v_x#>>'{stadt,g}')::bigint) <> 1
       or (select t.kann from schule.etappe_text t where t.thema_id = 21 and t.lernziel = 'aufteilen') is distinct from v_x->>'kann' then
      raise exception 'H3-T1-ETAPPE ABBRUCH – nichts geändert: Stadt oder Kann-Satz der Etappe nicht wie im Paket'; end if;
    v_pos := (select s.reihenfolge from schule.reise_stadt s where s.id = v_nst);
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = 9; end if;
    update schule.einheit set inhalt = v_inh where id = 9;
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = 9; end if;
    delete from schule.reise_stadt where id = v_nst;
    update schule.reise_stadt set reihenfolge = reihenfolge + 1000 where land_id = 6 and art = 'etappe' and reihenfolge > v_pos;
    update schule.reise_stadt set reihenfolge = reihenfolge - 1001 where land_id = 6 and art = 'etappe' and reihenfolge >= 1000;
    delete from schule.etappe_text where thema_id = 21 and lernziel = 'aufteilen';
  end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 9;
  if (v_nach - 'inhalt') is distinct from (v_vor - 'inhalt') then v_f := v_f || 'Einheitszeile 9 außer inhalt verändert'; end if;
  if md5((v_nach->'inhalt')::text) is distinct from v_m_alt then v_f := v_f || 'Inhalt nicht im Vorzustand'; end if;
  if (select array_agg(s.reihenfolge order by s.reihenfolge) from schule.reise_stadt s where s.land_id = 6 and s.art = 'etappe') is distinct from (select array_agg(g) from generate_series(1, 14) g) then v_f := v_f || 'Reihenfolge der Städte nicht 1..14'; end if;
  execute v_sql into v_fp_nach using '{}'::bigint[], array[0::bigint];
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert (Tabellen-Nr. %s)', (select string_agg(i::text, ',') from generate_subscripts(v_fp_vor, 1) i where v_fp_vor[i] is distinct from v_fp_nach[i])); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_audit is distinct from (case when v_z = 'neu' then jsonb_build_object('einheit', 1, 'reise_stadt', (select count(*) from schule.reise_stadt s where s.land_id = 6 and s.reihenfolge >= v_pos)) else '{}'::jsonb end) then
    v_f := v_f || format('Schreibprüfung: %s', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T1-ETAPPE ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_z, 'schreibzeilen_je_tabelle', v_audit);
  if v_probe then raise exception 'PROBELAUF bestanden (H3-T1-ETAPPE Rücknahme): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice 'H3-T1-ETAPPE Rücknahme fertig: %', v_bericht::text;
end $h3e$;
