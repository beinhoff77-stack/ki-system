-- H3-Lücken Tranche 2 (einheitsrate) (ETAPPE): nimmt Etappe einheitsrate zurück: zuerst Aufgaben unsichtbar, Etappe aus Inhalt, Stadt, Kann-Satz, Kennzeichnung; Vorzustand md5-gleich
-- Erzeugt von tools/h3_luecken_t2.py. Ein do-Block; nur auf ausdrücklichen Satz des Projektleiters. Probe = Einspielen bis auf v_probe. Reihenfolge A, B, C, RF, ETAPPE; Rücknahme umgekehrt.
do $h3e$
declare
  v_chain boolean;
  v_probe boolean := false;
  v_x constant jsonb := $h3j${"kann":"Preise und Geschwindigkeiten pro Einheit ausrechnen und Angebote über den Preis pro 100 g oder pro kg vergleichen","stadt":{"art":"etappe","land_id":15,"thema_id":26,"einheit_id":67,"lernziel":"einheitsrate","name":"Bayamo","breite":20.37368,"laenge":-76.64272,"geonames_id":3567597,"geonames_name":"Bayamo","reihenfolge":5,"kuer_vorschlag":null}}$h3j$::jsonb;
  v_m_alt constant text := '2c4df8c502fed9c7f710300f47cb6a91'; v_m_neu constant text := 'a1222044c6c402497ff8ae37dbe1ca76'; v_sn constant text := $s$select md5(string_agg((to_jsonb(s) || jsonb_build_object('breite', trim_scale(s.breite), 'laenge', trim_scale(s.laenge)))::text, '|' order by s.reihenfolge)) from schule.reise_stadt s where s.land_id = 15 and s.art = 'etappe' and s.id is distinct from $1$s$; v_n_auf constant int := 37; v_fbh constant text := '2824d36fe3f7848cea83bc1798ecc18a';
  v_st_alt constant text := '5ee8cc7d011f0bc10d0f5aa31a2a610e'; v_st_neu constant text := 'c0b628f496c4eeef1cbc46fc2370a24f'; v_nsx constant text := 'fbf5c1d79dece86a29941ba3cf5ca991';
  v_hz constant jsonb := '[[0, ""], [15, "dbd35177d8144b5f87235610e734b5cf"], [25, "bc4d512275367143eecf21967c35b090"], [37, "7f265133b0b036fc4144c6b76ec27726"], [37, "dc1e587b82cec98f8d2d18eb8394fdcc"]]'::jsonb;
  v_tabs constant text[] := array['aufgabe', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_vtest', 'aufgabe_nicht_schwer', 'einheit', 'thema', 'etappe_text', 'reise_stadt', 'reise_land', 'zuordnung', 'voraussetzung', 'block', 'block_thema', 'karte_stand', 'lernziel_stand', 'versuch', 'misch_ausgabe', 'sterne', 'route', 'testsitzung', 'rueckmeldung', 'wiederholung', 'lernender', 'regel', 'abgelegt', 'besprochen', 'flug_erstabschluss', 'wdh_runde', 'wdh_runde_etappe', 'wdh_staffel_sicherung', 'cockpit_besprechung_etappe', 'cockpit_np_erstwert', 'cockpit_np_ausgabe'];
  v_f text[] := '{}'; v_xid xid; v_e bigint[]; v_row schule.einheit; v_vor jsonb; v_nach jsonb; v_sql text; v_fp_vor text[]; v_fp_nach text[]; v_n int; v_i int; v_j int; v_h text; v_ids bigint[]; v_pre bigint[] := '{}';
  v_audit jsonb := '{}'; r record; tab text; cnt bigint; v_z text; v_bericht jsonb; v_ist_h text; v_a schule.aufgabe; v_g schule.aufgabe_fehlbild; v_b jsonb; v_inh jsonb; v_pos int; v_nst bigint; v_nsh int; v_land bigint[]; v_st_id bigint; v_nrg int; v_nfb int; v_nls int; v_p text;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_chain := pg_current_xact_id_if_assigned() is not null; v_xid := pg_current_xact_id()::xid;
  if exists (select 1 from unnest(v_tabs) t where to_regclass('schule.' || t) is null) then
    raise exception 'H3-T2ER-ETAPPE ABBRUCH, unverändert: eine der 34 geprüften Tabellen fehlt'; end if;
  if (select md5(string_agg(c.relname || '.' || t.tgname || '.' || t.tgenabled::text || '.' || pg_get_triggerdef(t.oid) || '.' || md5(p.prosrc), ' ; ' order by c.relname, t.tgname)) from pg_trigger t join pg_class c on c.oid = t.tgrelid join pg_proc p on p.oid = t.tgfoid
       where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal and c.relname in ('aufgabe', 'einheit', 'etappe_text', 'reise_stadt', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_nicht_schwer', 'lernziel_stand')) is distinct from '1f900da7cccc361d207f1dce89c849a0' then
    raise exception 'H3-T2ER-ETAPPE ABBRUCH, unverändert: Auslöser (Definition, Funktion, Aktivierung) nicht wie geprüft'; end if;
  v_e := array(select e.id from schule.einheit e where e.thema_id = 26 and e.status <> 'ersetzt' order by e.id);
  if v_e is distinct from array[67]::bigint[] then raise exception 'H3-T2ER-ETAPPE ABBRUCH, unverändert: Thema 26 hat nicht nur Einheit 67 (%)', v_e; end if;
  select * into v_row from schule.einheit e where e.id = 67 for no key update;
  if array(select e.id from schule.einheit e where e.thema_id = 26 and e.status <> 'ersetzt' order by e.id) is distinct from v_e then
    raise exception 'H3-T2ER-ETAPPE ABBRUCH, unverändert: Einheiten nach dem Sperren andere'; end if;
  if v_row.status is distinct from 'freigegeben' or v_row.version is distinct from 1 then
    raise exception 'H3-T2ER-ETAPPE ABBRUCH, unverändert: Einheit 67 nicht freigegeben/Version 1 (Status %, Version %)', v_row.status, v_row.version; end if;
  v_vor := to_jsonb(v_row);
  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), ''), coalesce(array_agg(a.id order by a.id), '{}') into v_n, v_h, v_ids
    from schule.aufgabe a where a.einheit_id = 67 and (a.variante_gruppe = 'einheitsrate' or a.teilfaehigkeit = 'einheitsrate');
  v_i := (select q.i - 1 from jsonb_array_elements(v_hz) with ordinality q(x, i) where (q.x->>0)::int = v_n and q.x->>1 = v_h);
  if v_i is null then raise exception 'H3-T2ER-ETAPPE ABBRUCH, unverändert: Aufgaben der Etappe einheitsrate (alle, auch gesperrte) in keinem erwarteten Zustand (% Zeilen, md5 %)', v_n, v_h; end if;
  if (v_i = 4) is distinct from exists (select 1 from jsonb_array_elements(v_row.inhalt->'etappen') q where q->>'lernziel' = 'einheitsrate') then
    raise exception 'H3-T2ER-ETAPPE ABBRUCH, unverändert: Etappe im Inhalt und Sichtbarkeit der Aufgaben passen nicht zusammen (Zustand %)', v_i; end if;
  v_land := array(select l.id from schule.reise_land l where l.thema_id = 26 and l.art = 'flug' order by l.id);
  if v_land is distinct from array[15]::bigint[] then raise exception 'H3-T2ER-ETAPPE ABBRUCH, unverändert: Reise-Land von Thema 26 nicht eindeutig (%)', v_land; end if;
  perform 1 from schule.reise_stadt s where s.land_id = 15 order by s.id for update;   
  v_nst := (select s.id from schule.reise_stadt s where s.thema_id = 26 and s.lernziel = 'einheitsrate');
  v_pos := (select o from jsonb_array_elements(v_row.inhalt->'etappen') with ordinality q(x, o) where x->>'lernziel' = 'verhaeltnis') + 1;
  v_z := case when v_i = 4 then 'neu' else 'alt' end;
  if v_i = 3 and md5(coalesce(v_row.inhalt::text, '')) is distinct from v_m_alt then raise exception 'H3-T2ER-ETAPPE ABBRUCH, unverändert: Inhalt von Einheit 67 weder Vorzustand noch Zustand nach dem Paket (md5 %)', md5(coalesce(v_row.inhalt::text, '')); end if;
  if v_i = 0 and v_nst is null and not exists (select 1 from schule.etappe_text t where t.thema_id = 26 and t.lernziel = 'einheitsrate') then if v_probe then raise exception 'PROBELAUF bestanden (H3-T2ER-ETAPPE Rücknahme): schon zurückgenommen, nichts zu tun'; end if; raise notice 'H3-T2ER-ETAPPE Rücknahme: schon zurückgenommen, nichts zu tun'; return; end if;
  if v_i < 3 then raise exception 'H3-T2ER-ETAPPE ABBRUCH, unverändert: Zustand % (Aufgaben unvollständig); die Rücknahme der Aufgaben-Pakete steht an', v_i; end if;
  if v_z = 'alt' and (v_nst is not null or exists (select 1 from schule.etappe_text t where t.thema_id = 26 and t.lernziel = 'einheitsrate') or exists (select 1 from schule.aufgabe_nicht_schwer n where n.aufgabe_id = any(v_ids))) then
    raise exception 'H3-T2ER-ETAPPE ABBRUCH, unverändert: Etappe nicht aktiv, aber Stadt, Kann-Satz oder Kennzeichnung noch da (Teilstand)'; end if;

  perform 1 from schule.aufgabe a where a.id = any(v_ids) order by a.id for update;
  perform 1 from schule.lernziel_stand l where l.einheit_id = 67 and l.lernziel = 'einheitsrate' order by l.lernender_id for update;
  for r in select c.table_name, c.column_name from information_schema.columns c join pg_class cl on cl.relname = c.table_name and cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r'
            where c.table_schema = 'schule' and c.column_name in ('aufgabe_id', 'np_aufgabe_id', 'neue_aufgabe_id', 'ersetzt_test') and c.table_name not in ('aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild', 'aufgabe_nicht_schwer') loop
    execute format('select count(*) from schule.%I where %I = any($1)', r.table_name, r.column_name) into cnt using v_ids;
    if cnt > 0 then v_f := v_f || format('%s.%s: %s Verweise auf die Aufgaben (Rücknahme gesperrt, von Hand entscheiden)', r.table_name, r.column_name, cnt); end if;
  end loop;
  if cardinality(v_ids) > 0 and exists (select 1 from schule.testsitzung t where t.aufgaben::text ~ ('\m(' || array_to_string(v_ids, '|') || ')\M')) then v_f := array_append(v_f, 'testsitzung: Aufgaben-IDs in einer Sitzung'); end if;
  for r in select c.table_name from information_schema.columns c join pg_class cl on cl.relname = c.table_name and cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r'
            where c.table_schema = 'schule' and c.column_name = 'lernziel' and c.table_name not in ('etappe_text', 'reise_stadt', 'lernziel_stand') loop
    if exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = r.table_name and c.column_name = 'einheit_id') then
      execute format('select count(*) from schule.%I where einheit_id = 67 and lernziel = ''einheitsrate''', r.table_name) into cnt;
      if cnt > 0 then v_f := v_f || format('%s: %s Zeilen zur Etappe einheitsrate (Kinderdaten) – Rücknahme gesperrt', r.table_name, cnt); end if; end if;
  end loop;

  select count(*) filter (where status = 'offen' and fehler_anzahl = 0 and sicherungen = 0 and letzte_sitzung_id is null), count(*) filter (where not (status = 'offen' and fehler_anzahl = 0 and sicherungen = 0 and letzte_sitzung_id is null))
    into v_n, cnt from schule.lernziel_stand where einheit_id = 67 and lernziel = 'einheitsrate';
  if cnt > 0 then v_f := v_f || format('lernziel_stand: %s Zeilen mit Fortschritt zur Etappe einheitsrate – Rücknahme gesperrt (Kind hat schon geübt)', cnt); end if;
  if v_z = 'neu' then
  select count(*) into v_nrg from schule.aufgabe_regel q0 where q0.aufgabe_id = any(v_ids) and q0.regel = 'id.verhaeltnisse.wert_fuer_eins';
  select count(*), md5(string_agg(a.reihenfolge || (to_jsonb(f) - 'am' - 'aufgabe_id')::text, ';' order by a.reihenfolge, f.nr)) into v_nfb, v_ist_h from schule.aufgabe_fehlbild f join schule.aufgabe a on a.id = f.aufgabe_id where a.id = any(v_ids);
    if v_nrg <> v_n_auf or v_nfb <> 50 or v_ist_h is distinct from v_fbh then v_f := v_f || format('Regel/Fehlbilder (RF) weichen vom Sollbestand ab (%s Regeln, %s Fehlbilder)', v_nrg, v_nfb); end if;
  end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T2ER-ETAPPE ABBRUCH, unverändert: %', array_to_string(v_f, ' | '); end if;
  execute v_sn into v_h using v_nst;
  if v_z = 'neu' then
    if md5(coalesce(v_row.inhalt::text, '')) is distinct from v_m_neu then raise exception 'H3-T2ER-ETAPPE ABBRUCH, unverändert: Inhalt von Einheit 67 weder Vorzustand noch Zustand nach dem Paket (md5 %)', md5(coalesce(v_row.inhalt::text, '')); end if;
    if (select to_jsonb(s) - 'id' from schule.reise_stadt s where s.id = v_nst) is distinct from v_x->'stadt' or v_pos is distinct from (v_x#>>'{stadt,reihenfolge}')::int
       or (select t.kann from schule.etappe_text t where t.thema_id = 26 and t.lernziel = 'einheitsrate') is distinct from v_x->>'kann'
       or v_h is distinct from v_st_neu or not ((select md5(string_agg(a.reihenfolge || '|' || n.schluessel || '|' || n.grund || '|' || n.quelle, ';' order by a.reihenfolge)) from schule.aufgabe_nicht_schwer n join schule.aufgabe a on a.id = n.aufgabe_id where n.aufgabe_id = any(v_ids)) is not distinct from v_nsx) then
      raise exception 'H3-T2ER-ETAPPE ABBRUCH, unverändert: Stadt (alle Felder), Kann-Satz, Städte-Reihenfolge oder Kennzeichnung nicht wie im Paket (fremd verändert?)'; end if;
  elsif v_h is distinct from v_st_alt then raise exception 'H3-T2ER-ETAPPE ABBRUCH, unverändert: die 6 Städte des Fluges nicht wie bei der Prüfung'; end if;
  v_sql := 'select array[' || (select string_agg(format('(select md5(coalesce(string_agg(md5(%s), %L order by md5(%s)), %L)) from schule.%I x%s)', case t.n when 'reise_stadt' then '(to_jsonb(x) - ''reihenfolge'' || jsonb_build_object(''rf'', x.reihenfolge - (case when x.land_id = 15 and x.art = ''etappe'' and x.reihenfolge > $3 then 1 else 0 end)))::text' when 'einheit' then '(case when x.id = 67 then to_jsonb(x) - ''inhalt'' else to_jsonb(x) end)::text' else 'x::text' end, '|', case t.n when 'reise_stadt' then '(to_jsonb(x) - ''reihenfolge'' || jsonb_build_object(''rf'', x.reihenfolge - (case when x.land_id = 15 and x.art = ''etappe'' and x.reihenfolge > $3 then 1 else 0 end)))::text' when 'einheit' then '(case when x.id = 67 then to_jsonb(x) - ''inhalt'' else to_jsonb(x) end)::text' else 'x::text' end, '', t.n, case t.n when 'aufgabe' then ' where x.id <> all($1)' when 'etappe_text' then ' where (x.thema_id, x.lernziel) is distinct from (26, ''einheitsrate'')' when 'reise_stadt' then ' where x.id <> all($2)' when 'aufgabe_nicht_schwer' then ' where x.aufgabe_id <> all($1)' when 'lernziel_stand' then ' where not (x.einheit_id = 67 and x.lernziel = ''einheitsrate'')' else '' end), ', ' order by t.o)
            from unnest(v_tabs) with ordinality t(n, o) where to_regclass('schule.' || t.n) is not null) || ']';
  execute v_sql into v_fp_vor using v_ids, array[coalesce(v_nst, 0)], v_pos;
  if v_z = 'neu' then
    v_inh := v_row.inhalt;
    v_inh := jsonb_set(v_inh, '{etappen}', (select jsonb_agg(q.x order by q.o) from jsonb_array_elements(v_inh->'etappen') with ordinality q(x, o) where q.x->>'lernziel' <> 'einheitsrate'));
    v_inh := jsonb_set(v_inh, '{abschnitte}', (select jsonb_agg(jsonb_set(ab, '{lernziele}', (select coalesce(jsonb_agg(l), '[]') from jsonb_array_elements(ab->'lernziele') l where l#>>'{}' <> 'einheitsrate')) order by o) from jsonb_array_elements(v_inh->'abschnitte') with ordinality q(ab, o)));
    v_inh := jsonb_set(v_inh, '{teilfaehigkeiten}', (select jsonb_agg(q.x order by q.o) from jsonb_array_elements(v_inh->'teilfaehigkeiten') with ordinality q(x, o) where q.x->>'k' <> 'einheitsrate'));
    foreach v_p in array array['{bewertung,lernziele_pflicht}', '{bewertung,pflicht_je_schulart,rs_I}', '{bewertung,pflicht_je_schulart,gym_by}', '{bewertung,pflicht_je_schulart,rs_II_III}', '{bewertung,pflicht_je_schulart,myp_extended}', '{bewertung,pflicht_je_schulart,myp_standard}'] loop v_inh := jsonb_set(v_inh, v_p::text[], (select coalesce(jsonb_agg(l order by o), '[]') from jsonb_array_elements(v_inh#>v_p::text[]) with ordinality q(l, o) where l#>>'{}' <> 'einheitsrate')); end loop;
    if md5(v_inh::text) is distinct from v_m_alt then raise exception 'H3-T2ER-ETAPPE ABBRUCH, unverändert: zurückgebauter Inhalt ergibt nicht den Vorzustand (md5 %)', md5(v_inh::text); end if;

    update schule.einheit set status = 'geprueft' where id = 67;
    update schule.aufgabe set freigegeben = false where id = any(v_ids);
    update schule.einheit set inhalt = v_inh where id = 67;
    update schule.einheit set status = 'freigegeben' where id = 67;
    delete from schule.aufgabe_nicht_schwer where aufgabe_id = any(v_ids);
    delete from schule.reise_stadt where id = v_nst;
    update schule.reise_stadt set reihenfolge = reihenfolge + 1000 where land_id = 15 and art = 'etappe' and reihenfolge > v_pos;
    update schule.reise_stadt set reihenfolge = reihenfolge - 1001 where land_id = 15 and art = 'etappe' and reihenfolge >= 1000;
    delete from schule.etappe_text where thema_id = 26 and lernziel = 'einheitsrate';
  end if;
  delete from schule.lernziel_stand where einheit_id = 67 and lernziel = 'einheitsrate' and status = 'offen' and fehler_anzahl = 0 and sicherungen = 0 and letzte_sitzung_id is null;
  get diagnostics v_nls = row_count;
  if v_nls <> v_n or exists (select 1 from schule.lernziel_stand l where l.einheit_id = 67 and l.lernziel = 'einheitsrate') then v_f := v_f || format('lernziel_stand: %s Zeilen entfernt, erwartet %s, oder neue/berührte Zeilen (konkurrierende Änderung)', v_nls, v_n); end if;
  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), '') into v_n, v_h from schule.aufgabe a where a.einheit_id = 67 and (a.variante_gruppe = 'einheitsrate' or a.teilfaehigkeit = 'einheitsrate');
  if (v_n::text, v_h) is distinct from (v_hz->3->>0, v_hz->3->>1) then v_f := v_f || format('Aufgaben nicht im Zustand 3 (%s Zeilen)', v_n); end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 67;
  if v_z = 'neu' and (md5((v_nach->'inhalt')::text) is distinct from v_m_alt or (v_nach - 'inhalt') is distinct from (v_vor - 'inhalt')) then v_f := array_append(v_f, 'Einheit 67 nicht im Vorzustand'); end if;
  if v_z = 'alt' and v_nach is distinct from v_vor then v_f := array_append(v_f, 'Einheitszeile 67 verändert'); end if;
  execute v_sn into v_h using v_nst;
  if v_h is distinct from v_st_alt then v_f := array_append(v_f, 'Städte 1 bis 6 nicht wie vorher'); end if;
  execute v_sql into v_fp_nach using v_ids, '{}'::bigint[], 2147483647;
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert (Tabellen-Nr. %s)', (select string_agg(i::text, ',') from generate_subscripts(v_fp_vor, 1) i where v_fp_vor[i] is distinct from v_fp_nach[i])); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if not v_chain and v_audit is distinct from (case when v_z = 'neu' then jsonb_build_object('aufgabe', v_n_auf, 'einheit', 1, 'reise_stadt', (select count(*) from schule.reise_stadt s where s.land_id = 15 and s.art = 'etappe' and s.reihenfolge >= v_pos)) else '{}'::jsonb end) then
    v_f := v_f || format('Schreibprüfung: %s', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T2ER-ETAPPE ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_z, 'lernziel_stand_entfernt', v_nls, 'schreibzeilen_je_tabelle', v_audit);
  if v_probe then raise exception 'PROBELAUF bestanden (H3-T2ER-ETAPPE Rücknahme): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice 'H3-T2ER-ETAPPE Rücknahme fertig: %', v_bericht::text;
end $h3e$;
