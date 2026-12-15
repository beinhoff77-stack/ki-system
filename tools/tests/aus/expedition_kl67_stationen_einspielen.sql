-- Expeditionen Klasse 6 und 7 (13 neue), Paket KL67: Stationen einspielen (reise_station, reise_station_expedition). Erzeugt von tools/expedition_kl67_paket.py. Probelauf (v_probe = true, rollt ALLES zurück) oder Einspielen (v_probe = false).
-- NICHT ohne den ausdrücklichen Satz des Nutzers einspielen. Ein do-Block, eine Transaktion, kein BEGIN/COMMIT im Paket. Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe.
-- Start nur in einer frischen Transaktion (Abbruch, wenn schon eine Transaktionsnummer vergeben ist). Bindung: Ausgangszustand an md5 (die 13 Entwürfe, Bezugs-Ids, vollständige Zeilen der übrigen
-- Expeditionen, Stationen und Zuordnungen, Funktionsstand); Fingerabdruck ALLER Tabellen vor/nach, nur die Änderung dieser Operation ist ausgenommen.
do $kx$
declare
  v_probe boolean := false;
  v_st constant jsonb := '[{"key":"6-pizzaabend","name":"Orcadas-Station","betreiber":"Argentinien","b":"-60.73796","l":"-44.73789","sx_e":"eb6104c1ed529d5602a1cfce9f7d45a7","sx_f":"9eab1674cd9acb2830eddedf8a8b521e","sa":"93700cca9c788840f9531481ce86d8e8"},{"key":"6-preisschilder","name":"Mirny-Station","betreiber":"Russland","b":"-66.55312","l":"93.00972","sx_e":"bb03a2d2b7f8e0b88ee919b8ffb4ccaa","sx_f":"657b283dd461f506332595ba311d7ae2","sa":"0b60db106cceff5ccb9a9d772948ad49"},{"key":"6-rezept","name":"Matienzo-Station","betreiber":"Argentinien","b":"-64.96667","l":"-60.06667","sx_e":"69bd51537e2676e6567677cfdd11b603","sx_f":"0a47d6bd3e4cc05624c62e5a0f382de3","sa":"5ce2560cbbec8900acd8252458074931"},{"key":"6-teppichboden","name":"Taishan-Station","betreiber":"China","b":"-73.86389","l":"76.97417","sx_e":"8c7e6854fe7850fc64d75e358cdafd62","sx_f":"5fa258bdeb1e46fee657bbb3d769c855","sa":"049b5b58b8eda91c0c8b90aa3484ee15"},{"key":"6-regentonne","name":"Aboa-Station","betreiber":"Finnland","b":"-73.04228","l":"-13.40735","sx_e":"abad71931b5da89e2ebaf479cbf71a07","sx_f":"93185d8cd42a57272507767d31262001","sa":"e15c154045b7c5983d234bae8c3ec384"},{"key":"6-groessenordnungen","name":"SANAE IV","betreiber":"Südafrika","b":"-71.67361","l":"-2.82861","sx_e":"84827d20c008ce400d7f1ccfb2c28c8f","sx_f":"05d13d42cd6c29d6f22aad51927ef3eb","sa":"0c0514e0c55173fbcbc8d833abc283b5"},{"key":"6-sparbuch","name":"Molodjoschnaja-Station","betreiber":"Russland","b":"-67.66590","l":"45.84114","sx_e":"c111f94e2db237f685f3ab7607768726","sx_f":"a235ae66f629709c55723a672c48f241","sa":"9bec81958e0f77011db873b5677b03be"},{"key":"6-klassenumfrage","name":"Tor-Station","betreiber":"Norwegen","b":"-71.88948","l":"5.15955","sx_e":"1857546d84e210861389940a3a80fb22","sx_f":"8b76783575a9cec06cd4dee2609c93ff","sa":"cc9c04a41c6a328c04483d86d721c46e"},{"key":"7-seerosenteich","name":"Svea-Station","betreiber":"Schweden","b":"-74.58333","l":"-11.21667","sx_e":"b4f5d22b47875422eb26552200a7c218","sx_f":"f673ce4dad19f95620f0eaa6b11f3b78","sa":"78011a7647cce361b221b25c8d177157"},{"key":"7-fliesenornament","name":"Logistikstützpunkt Fossil Bluff","betreiber":"Vereinigtes Königreich","b":"-71.33333","l":"-68.28333","sx_e":"9efffa07c9ee50e765aa92895f07d54a","sx_f":"0e8a278fec11e02b404bb9f80302d845","sa":"9bfdb1c259eb69dacdf8c7a7e5f317ff"},{"key":"7-taxi_leihrad","name":"Gabriel-de-Castilla-Station","betreiber":"Spanien","b":"-62.97695","l":"-60.67531","sx_e":"b59cc5056421a5b0d7921ce6ccc2df13","sx_f":"9d77cb6d05fd777f1636710feadaa7f4","sa":"44af929854450abe0b8a99409bf1416d"},{"key":"7-sportfest","name":"Logistikstützpunkt Sky Blu","betreiber":"Vereinigtes Königreich","b":"-74.85634","l":"-71.58682","sx_e":"d7f04ba3127c3172d4002fea7c9dff7e","sx_f":"3841a2145d7cd05c6ef5d4986c688ccd","sa":"3062f660e4b6b0762960d0b1d3bd7297"},{"key":"7-treffpunkt","name":"Belgrano-II-Station","betreiber":"Argentinien","b":"-77.87370","l":"-34.62759","sx_e":"8f7b1d6da79c5f17ceb667b4b2ca08da","sx_f":"580edb3adf3c56d50c8b6e983784c883","sa":"e59229eb3fcdfca72bf6060181ef63f3"}]'::jsonb;
  v_fremd_s constant text := '24|cb6fdda5768833e46d3618812880e356'; v_fremd_se constant text := '24|8275a496e08b2833d97c9c3bb9ddd8a0';
  v_f text[] := '{}'; v_xid xid; v_ids bigint[]; v_namen text[]; z record; tab text; cnt bigint; v_h text; v_x text; v_a text; v_zu text; v_nst bigint; v_nse bigint; v_ok bigint; v_sid bigint; v_n bigint;
  v_cs bigint; v_cse bigint; v_fp_vor jsonb; v_fp_nach jsonb; v_sql_fp text; v_sql_x text; v_sql_a text; v_w_exp text; v_w_auf text; v_w_ang text; v_w_rs text; v_w_se text; v_audit jsonb := '{}'; v_bericht jsonb;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if pg_current_xact_id_if_assigned() is not null then raise exception 'KL67 ABBRUCH, nichts geändert: Die Transaktion hat schon eine Transaktionsnummer (nicht frisch gestartet oder vorher geschrieben)'; end if;
  v_xid := pg_current_xact_id()::xid;
  lock table schule.expedition, schule.aufgabe, schule.expedition_angebot, schule.reise_station, schule.reise_station_expedition in share row exclusive mode;
  select array_agg(x->>'name' order by x->>'key') into v_namen from jsonb_array_elements(v_st) x;
  select array_agg(e.id order by e.id) into v_ids from schule.expedition e where e.schluessel in (select x->>'key' from jsonb_array_elements(v_st) x);
  -- erlaubt ist nur: die 13 Stationszeilen (diese Namen) und ihre 13 Zuordnungen (diese Expeditionen). Alles andere in ALLEN Tabellen muss gleich bleiben.
  v_w_exp := ''; v_w_auf := ''; v_w_ang := '';
  v_w_rs := format('where t.name <> all(%L)', v_namen);
  v_w_se := format('where t.expedition_id <> all(%L)', coalesce(v_ids, '{}'));
  v_sql_fp := format($q$select jsonb_object_agg(c.relname, (xpath('/row/c/text()', query_to_xml(format('select count(*)||%%L||coalesce(sum(hashtextextended(t::text, 0)::numeric), 0) as c from schule.%%I t %%s',
      '|', c.relname, case c.relname when 'expedition' then %L when 'aufgabe' then %L when 'expedition_angebot' then %L when 'reise_station' then %L when 'reise_station_expedition' then %L else '' end), false, true, '')))[1]::text)
      from pg_class c where c.relnamespace = 'schule'::regnamespace and c.relkind = 'r'$q$, v_w_exp, v_w_auf, v_w_ang, coalesce(v_w_rs, ''), coalesce(v_w_se, ''));
  v_sql_x := $q$select md5(concat_ws('|', titel, einleitung, klasse::text, autor, status, voraussetzungen::text)) || ':' || version from schule.expedition where id = $1$q$;
  v_sql_a := $q$select md5(string_agg(md5(concat_ws('|', teil, antworttyp, variante_gruppe, frage::text, coalesce(antworten::text, '-'), loesung::text, coalesce(tipp, '-'), coalesce(loesungsweg, '-'), reihenfolge::text, freigegeben::text, pool, punkte_max::text, thema_id::text, einheit_id::text)), ',' order by teil)) from schule.aufgabe where expedition_id = $1$q$;
  -- Bindung: die 13 Expeditionen sind eingespielt (Kopf Entwurf oder freigegeben, Teile wie erwartet)
  if coalesce(array_length(v_ids, 1), 0) <> 13 then v_f := v_f || format('Expeditionen: %s von 13 vorhanden (zuerst die Einspiel-Pakete der Expeditionen)', coalesce(array_length(v_ids, 1), 0)); end if;
  for z in select x->>'key' k, x->>'sx_e' sx_e, x->>'sx_f' sx_f, x->>'sa' sa from jsonb_array_elements(v_st) x order by 1 loop
    select id into v_sid from schule.expedition where schluessel = z.k;
    if v_sid is null then continue; end if;
    execute v_sql_x into v_x using v_sid; execute v_sql_a into v_a using v_sid;
    if v_a is distinct from z.sa or (v_x is distinct from z.sx_e || ':1' and v_x is distinct from z.sx_f || ':1') then
      v_f := v_f || format('%s: Kopf oder Teile weichen vom eingespielten Stand ab (Kopf %s, Teile %s)', z.k, v_x, v_a); end if;
  end loop;
  -- übrige Stationszeilen und Zuordnungen (vollständige Zeilen) genau wie erwartet; keine Trigger, keine weiteren Fremdschlüssel auf die Stationstabellen
  select count(*), md5(coalesce(string_agg(md5(t::text), ',' order by t.id), '')) into cnt, v_h from schule.reise_station t where t.name <> all(v_namen);
  if cnt::text || '|' || v_h is distinct from v_fremd_s then v_f := v_f || format('übrige Stationen: Paket erwartet %s, Datenbank liefert %s', v_fremd_s, cnt::text || '|' || v_h); end if;
  select count(*), md5(coalesce(string_agg(md5(t::text), ',' order by t.expedition_id), '')) into cnt, v_h from schule.reise_station_expedition t where t.expedition_id <> all(coalesce(v_ids, '{}'));
  if cnt::text || '|' || v_h is distinct from v_fremd_se then v_f := v_f || format('übrige Zuordnungen: Paket erwartet %s, Datenbank liefert %s', v_fremd_se, cnt::text || '|' || v_h); end if;
  select count(*) into cnt from pg_trigger where tgrelid in ('schule.reise_station'::regclass, 'schule.reise_station_expedition'::regclass) and not tgisinternal;
  if cnt > 0 then v_f := v_f || format('%s Trigger auf den Stationstabellen (unbekannt)', cnt); end if;
  select count(*) into cnt from pg_constraint c where c.contype = 'f' and ((c.confrelid = 'schule.reise_station'::regclass and c.conrelid <> 'schule.reise_station_expedition'::regclass) or c.confrelid = 'schule.reise_station_expedition'::regclass);
  if cnt > 0 then v_f := v_f || format('%s weitere Fremdschlüssel auf die Stationstabellen (unbekannt)', cnt); end if;
  -- Ist-Zustand der 13: leer oder genau der Soll-Zustand; alles andere (halb, andere Werte, fremde Zuordnung, Name belegt): Abbruch
  select count(*) into v_nst from schule.reise_station where name = any(v_namen);
  select count(*) into v_nse from schule.reise_station_expedition where expedition_id = any(coalesce(v_ids, '{}'));
  select count(*) into v_ok from jsonb_array_elements(v_st) x join schule.expedition e on e.schluessel = x->>'key'
    join schule.reise_station_expedition se on se.expedition_id = e.id join schule.reise_station st on st.id = se.station_id
   where st.name = x->>'name' and st.betreiber is not distinct from x->>'betreiber' and st.breite is not distinct from (x->>'b')::numeric and st.laenge is not distinct from (x->>'l')::numeric;
  v_zu := case when v_nst = 0 and v_nse = 0 then 'leer' when v_nst = 13 and v_nse = 13 and v_ok = 13 then 'fertig' end;
  if v_zu is null then v_f := v_f || format('Ausgangszustand der Stationen: %s Stationszeilen, %s Zuordnungen, %s davon wie erwartet (weder leer noch fertig)', v_nst, v_nse, v_ok); end if;
  select count(*) into v_cs from schule.reise_station; select count(*) into v_cse from schule.reise_station_expedition;
  if array_length(v_f, 1) > 0 then raise exception 'KL67 STATIONEN ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  execute v_sql_fp into v_fp_vor;
  if v_zu = 'leer' then
    for z in select x->>'key' k, x->>'name' n, x->>'betreiber' bt, (x->>'b')::numeric b, (x->>'l')::numeric l from jsonb_array_elements(v_st) x order by 1 loop
      insert into schule.reise_station (name, betreiber, breite, laenge) values (z.n, z.bt, z.b, z.l) returning id into v_sid;
      insert into schule.reise_station_expedition (expedition_id, station_id) select e.id, v_sid from schule.expedition e where e.schluessel = z.k;
    end loop;
  end if;
  select count(*) into v_ok from jsonb_array_elements(v_st) x join schule.expedition e on e.schluessel = x->>'key'
    join schule.reise_station_expedition se on se.expedition_id = e.id join schule.reise_station st on st.id = se.station_id
   where st.name = x->>'name' and st.betreiber is not distinct from x->>'betreiber' and st.breite is not distinct from (x->>'b')::numeric and st.laenge is not distinct from (x->>'l')::numeric;
  if v_ok is distinct from 13 or (select count(*) from schule.reise_station) is distinct from v_cs + (case v_zu when 'leer' then 13 else 0 end)
     or (select count(*) from schule.reise_station_expedition) is distinct from v_cse + (case v_zu when 'leer' then 13 else 0 end) then
    v_f := v_f || format('Endzustand Stationen: %s von 13 wie erwartet, Zeilenzahl nicht wie erwartet', v_ok); end if;
  execute v_sql_fp into v_fp_nach;
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert: %s', (select string_agg(k, ', ') from (select k from jsonb_object_keys(v_fp_vor) k where v_fp_vor->k is distinct from v_fp_nach->k) q)); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_audit is distinct from (case v_zu when 'leer' then jsonb_build_object('reise_station', 13, 'reise_station_expedition', 13) else '{}'::jsonb end) then
    v_f := v_f || format('Schreibprüfung: %s (erwartet nur reise_station 13 und reise_station_expedition 13, bei schon eingespielt nichts)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'KL67 STATIONEN ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_zu, 'stationen', (select jsonb_agg(jsonb_build_object('station', st.name, 'betreiber', st.betreiber, 'breite', st.breite, 'laenge', st.laenge, 'expedition', e.schluessel) order by e.schluessel)
      from schule.reise_station_expedition se join schule.reise_station st on st.id = se.station_id join schule.expedition e on e.id = se.expedition_id where se.expedition_id = any(v_ids)),
    'schreibzeilen_je_tabelle', v_audit, 'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden (KL67 Stationen): alles zurückgerollt, nichts eingespielt. Bericht: %', v_bericht::text; end if;
  raise notice 'KL67 Stationen eingespielt: %', v_bericht::text;
end $kx$;
