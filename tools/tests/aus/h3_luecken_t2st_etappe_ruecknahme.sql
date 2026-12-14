-- H3-Lücken Tranche 2 (strecken) (ETAPPE): nimmt Etappe strecken zurück: zuerst Aufgaben unsichtbar, Etappe aus Inhalt, Stadt, Kann-Satz, Kennzeichnung; Vorzustand md5-gleich
-- Erzeugt von tools/h3_luecken_t2.py. Ein do-Block; nur auf ausdrücklichen Satz des Projektleiters. Probe = Einspielen bis auf v_probe. Reihenfolge A, B, C, RF, ETAPPE; Rücknahme umgekehrt.
do $h3e$
declare
  v_chain boolean;
  v_probe boolean := false;
  v_x constant jsonb := $h3j${"kann":"bei y = a · x² den Streckfaktor a aus einem Punkt berechnen und Parabeln nach ihrer Enge vergleichen","stadt":{"art":"etappe","land_id":44,"thema_id":35,"einheit_id":19,"lernziel":"strecken","name":"Kirkuk","breite":35.46806,"laenge":44.39222,"geonames_id":94787,"geonames_name":"Kirkuk","reihenfolge":3,"kuer_vorschlag":null}}$h3j$::jsonb;
  v_m_alt constant text := '0416ac223e73a143c8b0c0a1c077a5f8'; v_m_neu constant text := '8ae710bfd44559180a1a714a3dfd708d'; v_sn constant text := $s$select md5(string_agg((to_jsonb(s) || jsonb_build_object('breite', trim_scale(s.breite), 'laenge', trim_scale(s.laenge)))::text, '|' order by s.reihenfolge)) from schule.reise_stadt s where s.land_id = 44 and s.art = 'etappe' and s.id is distinct from $1$s$; v_n_auf constant int := 30; v_fbh constant text := '1e9b6bb0d2a06409afc4e1e651055481';
  v_st_alt constant text := '5b36a838b969e5ab816466242c8bb8e8'; v_st_neu constant text := 'f8065f9875d4a05152693471f15e666b'; v_nsx constant text := 'd544fccf35d86a6f1c52a5aed0f803b4';
  v_hz constant jsonb := '[[0, ""], [10, "b45d5d965e02940bd5463b0c5d7b9fc1"], [18, "a269bacc9bc763d9344597f5d1c09344"], [30, "24e255d636cfaa8a4cb93803357f25b8"], [30, "d0928f372d29234b3609c417a7f127af"]]'::jsonb;
  v_tabs constant text[] := array['aufgabe', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_vtest', 'aufgabe_nicht_schwer', 'einheit', 'thema', 'etappe_text', 'reise_stadt', 'reise_land', 'zuordnung', 'voraussetzung', 'block', 'block_thema', 'karte_stand', 'lernziel_stand', 'versuch', 'misch_ausgabe', 'sterne', 'route', 'testsitzung', 'rueckmeldung', 'wiederholung', 'lernender', 'regel', 'abgelegt', 'besprochen', 'flug_erstabschluss', 'wdh_runde', 'wdh_runde_etappe', 'wdh_staffel_sicherung', 'cockpit_besprechung_etappe', 'cockpit_np_erstwert', 'cockpit_np_ausgabe'];
  v_f text[] := '{}'; v_xid xid; v_e bigint[]; v_row schule.einheit; v_vor jsonb; v_nach jsonb; v_sql text; v_fp_vor text[]; v_fp_nach text[]; v_n int; v_i int; v_j int; v_h text; v_ids bigint[]; v_pre bigint[] := '{}';
  v_audit jsonb := '{}'; r record; tab text; cnt bigint; v_z text; v_bericht jsonb; v_ist_h text; v_a schule.aufgabe; v_g schule.aufgabe_fehlbild; v_b jsonb; v_inh jsonb; v_pos int; v_nst bigint; v_nsh int; v_land bigint[]; v_st_id bigint; v_nrg int; v_nfb int; v_nls int; v_p text;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_chain := pg_current_xact_id_if_assigned() is not null; v_xid := pg_current_xact_id()::xid;
  if exists (select 1 from unnest(v_tabs) t where to_regclass('schule.' || t) is null) then
    raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: eine der 34 geprüften Tabellen fehlt'; end if;
  if (select md5(string_agg(c.relname || '.' || t.tgname || '.' || t.tgenabled::text || '.' || pg_get_triggerdef(t.oid) || '.' || md5(p.prosrc), ' ; ' order by c.relname, t.tgname)) from pg_trigger t join pg_class c on c.oid = t.tgrelid join pg_proc p on p.oid = t.tgfoid
       where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal and c.relname in ('aufgabe', 'einheit', 'etappe_text', 'reise_stadt', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_nicht_schwer', 'lernziel_stand')) is distinct from '1f900da7cccc361d207f1dce89c849a0' then
    raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: Auslöser (Definition, Funktion, Aktivierung) nicht wie geprüft'; end if;
  v_e := array(select e.id from schule.einheit e where e.thema_id = 35 and e.status <> 'ersetzt' order by e.id);
  if v_e is distinct from array[19]::bigint[] then raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: Thema 35 hat nicht nur Einheit 19 (%)', v_e; end if;
  select * into v_row from schule.einheit e where e.id = 19 for no key update;
  if array(select e.id from schule.einheit e where e.thema_id = 35 and e.status <> 'ersetzt' order by e.id) is distinct from v_e then
    raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: Einheiten nach dem Sperren andere'; end if;
  if v_row.status is distinct from 'freigegeben' or v_row.version is distinct from 1 then
    raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: Einheit 19 nicht freigegeben/Version 1 (Status %, Version %)', v_row.status, v_row.version; end if;
  v_vor := to_jsonb(v_row);
  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), ''), coalesce(array_agg(a.id order by a.id), '{}') into v_n, v_h, v_ids
    from schule.aufgabe a where a.einheit_id = 19 and (a.variante_gruppe = 'strecken' or a.teilfaehigkeit = 'strecken');
  v_i := (select q.i - 1 from jsonb_array_elements(v_hz) with ordinality q(x, i) where (q.x->>0)::int = v_n and q.x->>1 = v_h);
  if v_i is null then raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: Aufgaben der Etappe strecken (alle, auch gesperrte) in keinem erwarteten Zustand (% Zeilen, md5 %)', v_n, v_h; end if;
  if (v_i = 4) is distinct from exists (select 1 from jsonb_array_elements(v_row.inhalt->'etappen') q where q->>'lernziel' = 'strecken') then
    raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: Etappe im Inhalt und Sichtbarkeit der Aufgaben passen nicht zusammen (Zustand %)', v_i; end if;
  v_land := array(select l.id from schule.reise_land l where l.thema_id = 35 and l.art = 'flug' order by l.id);
  if v_land is distinct from array[44]::bigint[] then raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: Reise-Land von Thema 35 nicht eindeutig (%)', v_land; end if;
  perform 1 from schule.reise_stadt s where s.land_id = 44 order by s.id for update;   
  v_nst := (select s.id from schule.reise_stadt s where s.thema_id = 35 and s.lernziel = 'strecken');
  v_pos := (select o from jsonb_array_elements(v_row.inhalt->'etappen') with ordinality q(x, o) where x->>'lernziel' = 'parameter') + 1;
  v_z := case when v_i = 4 then 'neu' else 'alt' end;
  if v_i = 3 and md5(coalesce(v_row.inhalt::text, '')) is distinct from v_m_alt then raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: Inhalt von Einheit 19 weder Vorzustand noch Zustand nach dem Paket (md5 %)', md5(coalesce(v_row.inhalt::text, '')); end if;
  if v_i = 0 and v_nst is null and not exists (select 1 from schule.etappe_text t where t.thema_id = 35 and t.lernziel = 'strecken') then if v_probe then raise exception 'PROBELAUF bestanden (H3-T2ST-ETAPPE Rücknahme): schon zurückgenommen, nichts zu tun'; end if; raise notice 'H3-T2ST-ETAPPE Rücknahme: schon zurückgenommen, nichts zu tun'; return; end if;
  if v_i < 3 then raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: Zustand % (Aufgaben unvollständig); die Rücknahme der Aufgaben-Pakete steht an', v_i; end if;
  if v_z = 'alt' and (v_nst is not null or exists (select 1 from schule.etappe_text t where t.thema_id = 35 and t.lernziel = 'strecken') or exists (select 1 from schule.aufgabe_nicht_schwer n where n.aufgabe_id = any(v_ids))) then
    raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: Etappe nicht aktiv, aber Stadt, Kann-Satz oder Kennzeichnung noch da (Teilstand)'; end if;

  perform 1 from schule.aufgabe a where a.id = any(v_ids) order by a.id for update;
  perform 1 from schule.lernziel_stand l where l.einheit_id = 19 and l.lernziel = 'strecken' order by l.lernender_id for update;
  for r in select c.table_name, c.column_name from information_schema.columns c join pg_class cl on cl.relname = c.table_name and cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r'
            where c.table_schema = 'schule' and c.column_name in ('aufgabe_id', 'np_aufgabe_id', 'neue_aufgabe_id', 'ersetzt_test') and c.table_name not in ('aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild', 'aufgabe_nicht_schwer') loop
    execute format('select count(*) from schule.%I where %I = any($1)', r.table_name, r.column_name) into cnt using v_ids;
    if cnt > 0 then v_f := v_f || format('%s.%s: %s Verweise auf die Aufgaben (Rücknahme gesperrt, von Hand entscheiden)', r.table_name, r.column_name, cnt); end if;
  end loop;
  if cardinality(v_ids) > 0 and exists (select 1 from schule.testsitzung t where t.aufgaben::text ~ ('\m(' || array_to_string(v_ids, '|') || ')\M')) then v_f := array_append(v_f, 'testsitzung: Aufgaben-IDs in einer Sitzung'); end if;
  for r in select c.table_name from information_schema.columns c join pg_class cl on cl.relname = c.table_name and cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r'
            where c.table_schema = 'schule' and c.column_name = 'lernziel' and c.table_name not in ('etappe_text', 'reise_stadt', 'lernziel_stand') loop
    if exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = r.table_name and c.column_name = 'einheit_id') then
      execute format('select count(*) from schule.%I where einheit_id = 19 and lernziel = ''strecken''', r.table_name) into cnt;
      if cnt > 0 then v_f := v_f || format('%s: %s Zeilen zur Etappe strecken (Kinderdaten) – Rücknahme gesperrt', r.table_name, cnt); end if; end if;
  end loop;

  select count(*) filter (where status = 'offen' and fehler_anzahl = 0 and sicherungen = 0 and letzte_sitzung_id is null), count(*) filter (where not (status = 'offen' and fehler_anzahl = 0 and sicherungen = 0 and letzte_sitzung_id is null))
    into v_n, cnt from schule.lernziel_stand where einheit_id = 19 and lernziel = 'strecken';
  if cnt > 0 then v_f := v_f || format('lernziel_stand: %s Zeilen mit Fortschritt zur Etappe strecken – Rücknahme gesperrt (Kind hat schon geübt)', cnt); end if;
  if v_z = 'neu' then
  select count(*) into v_nrg from schule.aufgabe_regel q0 where q0.aufgabe_id = any(v_ids) and q0.regel = 'id.funktionen.gleichung_form';
  select count(*), md5(string_agg(a.reihenfolge || (to_jsonb(f) - 'am' - 'aufgabe_id')::text, ';' order by a.reihenfolge, f.nr)) into v_nfb, v_ist_h from schule.aufgabe_fehlbild f join schule.aufgabe a on a.id = f.aufgabe_id where a.id = any(v_ids);
    if v_nrg <> v_n_auf or v_nfb <> 43 or v_ist_h is distinct from v_fbh then v_f := v_f || format('Regel/Fehlbilder (RF) weichen vom Sollbestand ab (%s Regeln, %s Fehlbilder)', v_nrg, v_nfb); end if;
  end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: %', array_to_string(v_f, ' | '); end if;
  execute v_sn into v_h using v_nst;
  if v_z = 'neu' then
    if md5(coalesce(v_row.inhalt::text, '')) is distinct from v_m_neu then raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: Inhalt von Einheit 19 weder Vorzustand noch Zustand nach dem Paket (md5 %)', md5(coalesce(v_row.inhalt::text, '')); end if;
    if (select to_jsonb(s) - 'id' from schule.reise_stadt s where s.id = v_nst) is distinct from v_x->'stadt' or v_pos is distinct from (v_x#>>'{stadt,reihenfolge}')::int
       or (select t.kann from schule.etappe_text t where t.thema_id = 35 and t.lernziel = 'strecken') is distinct from v_x->>'kann'
       or v_h is distinct from v_st_neu or not ((select md5(string_agg(a.reihenfolge || '|' || n.schluessel || '|' || n.grund || '|' || n.quelle, ';' order by a.reihenfolge)) from schule.aufgabe_nicht_schwer n join schule.aufgabe a on a.id = n.aufgabe_id where n.aufgabe_id = any(v_ids)) is not distinct from v_nsx) then
      raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: Stadt (alle Felder), Kann-Satz, Städte-Reihenfolge oder Kennzeichnung nicht wie im Paket (fremd verändert?)'; end if;
  elsif v_h is distinct from v_st_alt then raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: die 9 Städte des Fluges nicht wie bei der Prüfung'; end if;
  v_sql := 'select array[' || (select string_agg(format('(select md5(coalesce(string_agg(md5(%s), %L order by md5(%s)), %L)) from schule.%I x%s)', case t.n when 'reise_stadt' then '(to_jsonb(x) - ''reihenfolge'' || jsonb_build_object(''rf'', x.reihenfolge - (case when x.land_id = 44 and x.art = ''etappe'' and x.reihenfolge > $3 then 1 else 0 end)))::text' when 'einheit' then '(case when x.id = 19 then to_jsonb(x) - ''inhalt'' else to_jsonb(x) end)::text' else 'x::text' end, '|', case t.n when 'reise_stadt' then '(to_jsonb(x) - ''reihenfolge'' || jsonb_build_object(''rf'', x.reihenfolge - (case when x.land_id = 44 and x.art = ''etappe'' and x.reihenfolge > $3 then 1 else 0 end)))::text' when 'einheit' then '(case when x.id = 19 then to_jsonb(x) - ''inhalt'' else to_jsonb(x) end)::text' else 'x::text' end, '', t.n, case t.n when 'aufgabe' then ' where x.id <> all($1)' when 'etappe_text' then ' where (x.thema_id, x.lernziel) is distinct from (35, ''strecken'')' when 'reise_stadt' then ' where x.id <> all($2)' when 'aufgabe_nicht_schwer' then ' where x.aufgabe_id <> all($1)' when 'lernziel_stand' then ' where not (x.einheit_id = 19 and x.lernziel = ''strecken'')' else '' end), ', ' order by t.o)
            from unnest(v_tabs) with ordinality t(n, o) where to_regclass('schule.' || t.n) is not null) || ']';
  execute v_sql into v_fp_vor using v_ids, array[coalesce(v_nst, 0)], v_pos;
  if v_z = 'neu' then
    v_inh := v_row.inhalt;
    v_inh := jsonb_set(v_inh, '{etappen}', (select jsonb_agg(q.x order by q.o) from jsonb_array_elements(v_inh->'etappen') with ordinality q(x, o) where q.x->>'lernziel' <> 'strecken'));
    v_inh := jsonb_set(v_inh, '{abschnitte}', (select jsonb_agg(jsonb_set(ab, '{lernziele}', (select coalesce(jsonb_agg(l), '[]') from jsonb_array_elements(ab->'lernziele') l where l#>>'{}' <> 'strecken')) order by o) from jsonb_array_elements(v_inh->'abschnitte') with ordinality q(ab, o)));
    v_inh := jsonb_set(v_inh, '{teilfaehigkeiten}', (select jsonb_agg(q.x order by q.o) from jsonb_array_elements(v_inh->'teilfaehigkeiten') with ordinality q(x, o) where q.x->>'k' <> 'strecken'));
    foreach v_p in array array['{bewertung,lernziele_pflicht}'] loop v_inh := jsonb_set(v_inh, v_p::text[], (select coalesce(jsonb_agg(l order by o), '[]') from jsonb_array_elements(v_inh#>v_p::text[]) with ordinality q(l, o) where l#>>'{}' <> 'strecken')); end loop;
    if md5(v_inh::text) is distinct from v_m_alt then raise exception 'H3-T2ST-ETAPPE ABBRUCH, unverändert: zurückgebauter Inhalt ergibt nicht den Vorzustand (md5 %)', md5(v_inh::text); end if;

    update schule.einheit set status = 'geprueft' where id = 19;
    update schule.aufgabe set freigegeben = false where id = any(v_ids);
    update schule.einheit set inhalt = v_inh where id = 19;
    update schule.einheit set status = 'freigegeben' where id = 19;
    delete from schule.aufgabe_nicht_schwer where aufgabe_id = any(v_ids);
    delete from schule.reise_stadt where id = v_nst;
    update schule.reise_stadt set reihenfolge = reihenfolge + 1000 where land_id = 44 and art = 'etappe' and reihenfolge > v_pos;
    update schule.reise_stadt set reihenfolge = reihenfolge - 1001 where land_id = 44 and art = 'etappe' and reihenfolge >= 1000;
    delete from schule.etappe_text where thema_id = 35 and lernziel = 'strecken';
  end if;
  delete from schule.lernziel_stand where einheit_id = 19 and lernziel = 'strecken' and status = 'offen' and fehler_anzahl = 0 and sicherungen = 0 and letzte_sitzung_id is null;
  get diagnostics v_nls = row_count;
  if v_nls <> v_n or exists (select 1 from schule.lernziel_stand l where l.einheit_id = 19 and l.lernziel = 'strecken') then v_f := v_f || format('lernziel_stand: %s Zeilen entfernt, erwartet %s, oder neue/berührte Zeilen (konkurrierende Änderung)', v_nls, v_n); end if;
  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), '') into v_n, v_h from schule.aufgabe a where a.einheit_id = 19 and (a.variante_gruppe = 'strecken' or a.teilfaehigkeit = 'strecken');
  if (v_n::text, v_h) is distinct from (v_hz->3->>0, v_hz->3->>1) then v_f := v_f || format('Aufgaben nicht im Zustand 3 (%s Zeilen)', v_n); end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 19;
  if v_z = 'neu' and (md5((v_nach->'inhalt')::text) is distinct from v_m_alt or (v_nach - 'inhalt') is distinct from (v_vor - 'inhalt')) then v_f := array_append(v_f, 'Einheit 19 nicht im Vorzustand'); end if;
  if v_z = 'alt' and v_nach is distinct from v_vor then v_f := array_append(v_f, 'Einheitszeile 19 verändert'); end if;
  execute v_sn into v_h using v_nst;
  if v_h is distinct from v_st_alt then v_f := array_append(v_f, 'Städte 1 bis 9 nicht wie vorher'); end if;
  execute v_sql into v_fp_nach using v_ids, '{}'::bigint[], 2147483647;
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert (Tabellen-Nr. %s)', (select string_agg(i::text, ',') from generate_subscripts(v_fp_vor, 1) i where v_fp_vor[i] is distinct from v_fp_nach[i])); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if not v_chain and v_audit is distinct from (case when v_z = 'neu' then jsonb_build_object('aufgabe', v_n_auf, 'einheit', 1, 'reise_stadt', (select count(*) from schule.reise_stadt s where s.land_id = 44 and s.art = 'etappe' and s.reihenfolge >= v_pos)) else '{}'::jsonb end) then
    v_f := v_f || format('Schreibprüfung: %s', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T2ST-ETAPPE ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_z, 'lernziel_stand_entfernt', v_nls, 'schreibzeilen_je_tabelle', v_audit);
  if v_probe then raise exception 'PROBELAUF bestanden (H3-T2ST-ETAPPE Rücknahme): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice 'H3-T2ST-ETAPPE Rücknahme fertig: %', v_bericht::text;
end $h3e$;
