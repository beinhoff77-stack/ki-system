-- H3-Lücken Tranche 2 (einheitsrate) (ETAPPE): schaltet sichtbar: Aufgaben, Etappe einheitsrate (Pflicht, nach verhaeltnis), Kann-Satz, Stadt, nicht-schwer-Kennzeichnung
-- Erzeugt von tools/h3_luecken_t2.py. Ein do-Block; nur auf ausdrücklichen Satz des Projektleiters. Probe = Einspielen bis auf v_probe. Reihenfolge A, B, C, RF, ETAPPE; Rücknahme umgekehrt.
do $h3e$
declare
  v_chain boolean;
  v_probe boolean := false;
  v_x constant jsonb := $h3j${"et":{"lernziel":"einheitsrate","titel":"Einheitsraten und Stückpreise","regel":"Angebote vergleichen: ⟦Preis pro Einheit⟧ berechnen, z. B. pro 100 g. Der kleinere Wert ist günstiger.","schritte":[{"text":"A kostet mehr, enthält aber auch mehr."},{"text":"Pro 100 g: A kostet 3,00 € : 7,5 = 0,40 €."},{"text":"B kostet 2,20 € : 5 = 0,44 € pro 100 g.","bild":{"einheit":"€ pro 100 g","werte":[{"name":"A","wert":0.4},{"name":"B","wert":0.44}]}},{"text":"Also ist ⟦Packung A günstiger⟧."},{"text":"Auch Geschwindigkeit ist eine Einheitsrate: 150 km in 3 Stunden sind 150 km : 3 h = ⟦50 km/h⟧."},{"text":"Kennst du die Rate, rechnest du mit mal weiter: 50 km/h · 4 h = ⟦200 km⟧."}],"fehler":"„B ist billiger, weil 2,20 € < 3,00 €“ ist falsch. B enthält weniger. Vergleiche den ⟦Preis pro gleicher Menge⟧.","einstieg":"Packung A hat 750 g für 3,00 €, Packung B 500 g für 2,20 €. Was ist günstiger? Vergleiche den Preis für dieselbe Menge, die ⟦Einheitsrate⟧.","woerter":[["Einheitsrate","der Wert für genau 1 Einheit, z. B. Preis pro 100 g"],["pro","je, für jede: 0,40 € pro 100 g"]],"bild":{"typ":"saeulen","einheit":"€","werte":[{"name":"A 750 g","wert":3.0},{"name":"B 500 g","wert":2.2}],"zahlen":true}},"tf":{"k":"einheitsrate","text":"Einheitsraten und Stückpreise","lernziele":["einheitsrate"]},"kann":"Preise und Geschwindigkeiten pro Einheit ausrechnen und Angebote über den Preis pro 100 g oder pro kg vergleichen","stadt":{"art":"etappe","land_id":15,"thema_id":26,"einheit_id":67,"lernziel":"einheitsrate","name":"Bayamo","breite":20.37368,"laenge":-76.64272,"geonames_id":3567597,"geonames_name":"Bayamo","reihenfolge":5,"kuer_vorschlag":null},"ns":[{"r":82,"k":"H3T2ER:groessen.proportional#82","g":"Zwei Angebote umrechnen und vergleichen genügt; wie in Stufe 2."},{"r":83,"k":"H3T2ER:groessen.proportional#83","g":"Zwei Angebote umrechnen und vergleichen genügt; wie in Stufe 2."}],"q":"h3-luecken-t2: nicht schwer"}$h3j$::jsonb;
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
  if exists (select 1 from unnest(array['antwort_bewerten(schule.aufgabe, jsonb)', 'fehlbild_finden(schule.aufgabe, jsonb)', 'fehlbild_probeantwort(schule.aufgabe, text, integer, text)', 'aufgabe_schwer_zaehlt(schule.aufgabe)', 'aufgabe_zaehlt(schule.aufgabe)', 'wd_regel(text, integer)', 'karte_ziel(bigint, text)', 'karte_typen_noetig(bigint, text)', 'karte_schwer_noetig(bigint, text)']) f where to_regprocedure('schule.' || f) is null) then raise exception 'H3-T2ER-ETAPPE ABBRUCH, unverändert: Pflichtfunktion der App fehlt (antwort_bewerten, fehlbild_*, aufgabe_schwer_zaehlt, karte_*)'; end if;
  if v_i < 3 then raise exception 'H3-T2ER-ETAPPE ABBRUCH, unverändert: die 37 Aufgaben (AUF_A/B/C) fehlen oder weichen ab (Zustand %)', v_i; end if;
  v_z := case when v_i = 3 then 'alt' else 'neu' end;
  if md5(coalesce(v_row.inhalt::text, '')) is distinct from (case v_z when 'alt' then v_m_alt else v_m_neu end) then
    raise exception 'H3-T2ER-ETAPPE ABBRUCH, unverändert: Inhalt von Einheit 67 weder Vorzustand noch Zustand nach dem Paket (md5 %)', md5(coalesce(v_row.inhalt::text, '')); end if;
  select count(*) into v_nrg from schule.aufgabe_regel q0 where q0.aufgabe_id = any(v_ids) and q0.regel = 'id.verhaeltnisse.wert_fuer_eins';
  select count(*), md5(string_agg(a.reihenfolge || (to_jsonb(f) - 'am' - 'aufgabe_id')::text, ';' order by a.reihenfolge, f.nr)) into v_nfb, v_ist_h from schule.aufgabe_fehlbild f join schule.aufgabe a on a.id = f.aufgabe_id where a.id = any(v_ids);
  if v_nrg <> v_n_auf or v_nfb <> 50 or v_ist_h is distinct from v_fbh then
    raise exception 'H3-T2ER-ETAPPE ABBRUCH, unverändert: Regel/Fehlbilder der Aufgaben (Paket RF) fehlen oder weichen ab (% Regeln, % Fehlbilder)', v_nrg, v_nfb; end if;
  v_land := array(select l.id from schule.reise_land l where l.thema_id = 26 and l.art = 'flug' order by l.id);
  if v_land is distinct from array[15]::bigint[] then raise exception 'H3-T2ER-ETAPPE ABBRUCH, unverändert: Reise-Land von Thema 26 nicht eindeutig (%)', v_land; end if;
  perform 1 from schule.reise_stadt s where s.land_id = 15 order by s.id for update;   
  v_nst := (select s.id from schule.reise_stadt s where s.thema_id = 26 and s.lernziel = 'einheitsrate');
  v_pos := (select o from jsonb_array_elements(v_row.inhalt->'etappen') with ordinality q(x, o) where x->>'lernziel' = 'verhaeltnis') + 1;
  execute v_sn into v_h using v_nst;
  if v_z = 'alt' then
    if v_nst is not null or exists (select 1 from schule.etappe_text t where t.thema_id = 26 and t.lernziel = 'einheitsrate') or exists (select 1 from schule.reise_stadt s where s.geonames_id = (v_x#>>'{stadt,geonames_id}')::bigint)
       or exists (select 1 from schule.aufgabe_nicht_schwer n where n.aufgabe_id = any(v_ids)) or v_pos is distinct from (v_x#>>'{stadt,reihenfolge}')::int or v_h is distinct from v_st_alt then
      raise exception 'H3-T2ER-ETAPPE ABBRUCH, unverändert: Stadt, Kann-Satz, GeoNames-Nr. oder Kennzeichnung schon da, Position ungleich 5 oder die 6 Städte nicht wie geprüft'; end if;
  elsif (select to_jsonb(s) - 'id' from schule.reise_stadt s where s.id = v_nst) is distinct from v_x->'stadt' or (select t.kann from schule.etappe_text t where t.thema_id = 26 and t.lernziel = 'einheitsrate') is distinct from v_x->>'kann' or v_h is distinct from v_st_neu or not ((select md5(string_agg(a.reihenfolge || '|' || n.schluessel || '|' || n.grund || '|' || n.quelle, ';' order by a.reihenfolge)) from schule.aufgabe_nicht_schwer n join schule.aufgabe a on a.id = n.aufgabe_id where n.aufgabe_id = any(v_ids)) is not distinct from v_nsx) then
    raise exception 'H3-T2ER-ETAPPE ABBRUCH, unverändert: Etappe schon aktiv, aber Stadt (alle Felder), Kann-Satz, Städte oder Kennzeichnung nicht wie im Paket (Teilstand)'; end if;
  v_sql := 'select array[' || (select string_agg(format('(select md5(coalesce(string_agg(md5(%s), %L order by md5(%s)), %L)) from schule.%I x%s)', case t.n when 'reise_stadt' then '(to_jsonb(x) - ''reihenfolge'' || jsonb_build_object(''rf'', x.reihenfolge - (case when x.land_id = 15 and x.art = ''etappe'' and x.reihenfolge > $3 then 1 else 0 end)))::text' when 'einheit' then '(case when x.id = 67 then to_jsonb(x) - ''inhalt'' else to_jsonb(x) end)::text' else 'x::text' end, '|', case t.n when 'reise_stadt' then '(to_jsonb(x) - ''reihenfolge'' || jsonb_build_object(''rf'', x.reihenfolge - (case when x.land_id = 15 and x.art = ''etappe'' and x.reihenfolge > $3 then 1 else 0 end)))::text' when 'einheit' then '(case when x.id = 67 then to_jsonb(x) - ''inhalt'' else to_jsonb(x) end)::text' else 'x::text' end, '', t.n, case t.n when 'aufgabe' then ' where x.id <> all($1)' when 'etappe_text' then ' where (x.thema_id, x.lernziel) is distinct from (26, ''einheitsrate'')' when 'reise_stadt' then ' where x.id <> all($2)' when 'aufgabe_nicht_schwer' then ' where x.aufgabe_id <> all($1)' else '' end), ', ' order by t.o)
            from unnest(v_tabs) with ordinality t(n, o) where to_regclass('schule.' || t.n) is not null) || ']';
  execute v_sql into v_fp_vor using v_ids, array[coalesce(v_nst, 0)], case when v_z = 'neu' then v_pos else 2147483647 end;
  v_nsh := (select count(*) from schule.reise_stadt s where s.land_id = 15 and s.art = 'etappe' and s.reihenfolge >= v_pos);
  if v_z = 'alt' then
    v_inh := v_row.inhalt;
    v_inh := jsonb_set(v_inh, '{etappen}', (select jsonb_agg(q.x order by q.k) from (select x, o * 2 k from jsonb_array_elements(v_inh->'etappen') with ordinality q(x, o) union all select v_x->'et', (v_pos - 1) * 2 + 1) q));
    v_inh := jsonb_set(v_inh, '{abschnitte}', (select jsonb_agg(case when ab->'lernziele' ? 'verhaeltnis' and not ab->'lernziele' ? 'einheitsrate'
        then jsonb_set(ab, '{lernziele}', (select jsonb_agg(l order by k) from (select l, o * 2 k from jsonb_array_elements(ab->'lernziele') with ordinality q2(l, o) union all select to_jsonb('einheitsrate'::text), (select o * 2 + 1 from jsonb_array_elements_text(ab->'lernziele') with ordinality q3(l, o) where l = 'verhaeltnis')) z)) else ab end order by o)
        from jsonb_array_elements(v_inh->'abschnitte') with ordinality q(ab, o)));
    v_inh := jsonb_set(v_inh, '{teilfaehigkeiten}', (v_inh->'teilfaehigkeiten') || jsonb_build_array(v_x->'tf'));
    foreach v_p in array array['{bewertung,lernziele_pflicht}', '{bewertung,pflicht_je_schulart,rs_I}', '{bewertung,pflicht_je_schulart,gym_by}', '{bewertung,pflicht_je_schulart,rs_II_III}', '{bewertung,pflicht_je_schulart,myp_extended}', '{bewertung,pflicht_je_schulart,myp_standard}'] loop v_inh := jsonb_set(v_inh, v_p::text[], (select coalesce(jsonb_agg(x->>'lernziel' order by o), '[]') from jsonb_array_elements(v_inh->'etappen') with ordinality q(x, o) where x->>'lernziel' = 'einheitsrate' or (v_inh#>v_p::text[]) ? (x->>'lernziel'))); end loop;
    update schule.einheit set status = 'geprueft' where id = 67;
    update schule.aufgabe set freigegeben = true where id = any(v_ids);
    update schule.einheit set inhalt = v_inh where id = 67;
    update schule.einheit set status = 'freigegeben' where id = 67;
    insert into schule.etappe_text (thema_id, lernziel, kann, geaendert_am) values (26, 'einheitsrate', v_x->>'kann', now());
    update schule.reise_stadt set reihenfolge = reihenfolge + 1000 where land_id = 15 and art = 'etappe' and reihenfolge >= v_pos;
    update schule.reise_stadt set reihenfolge = reihenfolge - 999 where land_id = 15 and art = 'etappe' and reihenfolge >= 1000;
    insert into schule.reise_stadt (art, land_id, thema_id, einheit_id, lernziel, name, breite, laenge, geonames_id, geonames_name, reihenfolge, kuer_vorschlag)
      select s.art, s.land_id, s.thema_id, s.einheit_id, s.lernziel, s.name, s.breite, s.laenge, s.geonames_id, s.geonames_name, s.reihenfolge, s.kuer_vorschlag from jsonb_populate_record(null::schule.reise_stadt, v_x->'stadt') s returning id into v_st_id;
    insert into schule.aufgabe_nicht_schwer (aufgabe_id, schluessel, grund, quelle, am)
      select a.id, x->>'k', x->>'g', v_x->>'q', now() from jsonb_array_elements(v_x->'ns') x join schule.aufgabe a on a.id = any(v_ids) and a.reihenfolge = (x->>'r')::int and a.pool = 'uebung';
  else v_st_id := v_nst; end if;
  v_nst := v_st_id;

  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), '') into v_n, v_h from schule.aufgabe a where a.einheit_id = 67 and (a.variante_gruppe = 'einheitsrate' or a.teilfaehigkeit = 'einheitsrate');
  if (v_n::text, v_h) is distinct from (v_hz->4->>0, v_hz->4->>1) then v_f := v_f || format('Aufgaben nicht im Zustand 4 (%s Zeilen)', v_n); end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 67;
  if (v_nach - 'inhalt') is distinct from (v_vor - 'inhalt') then v_f := array_append(v_f, 'Einheitszeile 67 außer inhalt verändert'); end if;
  if md5((v_nach->'inhalt')::text) is distinct from v_m_neu then v_f := v_f || format('Inhalt nicht wie erwartet (md5 %s)', md5((v_nach->'inhalt')::text)); end if;
  execute v_sn into v_h using v_nst;
  if (select to_jsonb(s) - 'id' from schule.reise_stadt s where s.id = v_nst) is distinct from v_x->'stadt' or v_h is distinct from v_st_neu
     or (select array_agg(s.reihenfolge order by s.reihenfolge) from schule.reise_stadt s where s.land_id = 15 and s.art = 'etappe') is distinct from (select array_agg(g) from generate_series(1, 7) g) then v_f := array_append(v_f, 'Stadt (alle Felder), Städte 1 bis 6 oder Reihenfolge 1..15 nicht wie erwartet'); end if;
  if (select t.kann from schule.etappe_text t where t.thema_id = 26 and t.lernziel = 'einheitsrate') is distinct from v_x->>'kann' then v_f := array_append(v_f, 'Kann-Satz fehlt'); end if;
  if not ((select md5(string_agg(a.reihenfolge || '|' || n.schluessel || '|' || n.grund || '|' || n.quelle, ';' order by a.reihenfolge)) from schule.aufgabe_nicht_schwer n join schule.aufgabe a on a.id = n.aufgabe_id where n.aufgabe_id = any(v_ids)) is not distinct from v_nsx) then v_f := array_append(v_f, 'Kennzeichnung nicht schwer nicht wie im Paket'); end if;

  if schule.karte_ziel(67, 'einheitsrate') is distinct from 6 or schule.karte_typen_noetig(67, 'einheitsrate') is distinct from 2 or not schule.karte_schwer_noetig(67, 'einheitsrate')
     or (select array_agg(a.reihenfolge order by a.reihenfolge) from schule.aufgabe a where a.id = any(v_ids) and a.pool = 'uebung' and a.stufe = 3 and a.freigegeben and a.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung') and schule.aufgabe_schwer_zaehlt(a))
        is distinct from (case when schule.wd_regel('stufe3_nicht_schwer_an', 0) = 1 then array[89, 350, 352, 354, 355, 394, 395, 396] else array[82, 83, 89, 350, 352, 354, 355, 394, 395, 396] end) then
    v_f := array_append(v_f, 'Etappe nicht landbar (Ziel/Typen/schwere Übungen)'); end if;
  execute v_sql into v_fp_nach using v_ids, array[v_st_id], v_pos;
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert (Tabellen-Nr. %s)', (select string_agg(i::text, ',') from generate_subscripts(v_fp_vor, 1) i where v_fp_vor[i] is distinct from v_fp_nach[i])); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if not v_chain and v_audit is distinct from (case when v_z = 'alt' then jsonb_build_object('aufgabe', v_n_auf, 'einheit', 1, 'etappe_text', 1, 'reise_stadt', 1 + v_nsh, 'aufgabe_nicht_schwer', jsonb_array_length(v_x->'ns')) else '{}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T2ER-ETAPPE ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_z, 'stadt_platz', v_pos, 'schreibzeilen_je_tabelle', v_audit, 'pflicht', jsonb_array_length(v_nach->'inhalt'->'bewertung'->'lernziele_pflicht'),
    'flugtest_fragen', (select count(*) from schule.aufgabe a where a.einheit_id = 67 and a.pool = 'test' and a.freigegeben and not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id)));
  if v_probe then raise exception 'PROBELAUF bestanden (H3-T2ER-ETAPPE): alles zurückgerollt, nichts eingespielt. Bericht: %', v_bericht::text; end if;
  raise notice 'H3-T2ER-ETAPPE eingespielt: %', v_bericht::text;
end $h3e$;
