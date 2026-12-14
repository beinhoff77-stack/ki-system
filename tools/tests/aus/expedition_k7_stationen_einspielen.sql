-- Expedition Klasse 7, Paket K7: Stationen einspielen (reise_station, reise_station_expedition). Erzeugt von tools/expedition_paket.py. Probelauf (v_probe = true, rollt ALLES zurück) oder Einspielen (v_probe = false).
-- NICHT ohne den ausdrücklichen Satz des Nutzers einspielen. Ein do-Block, eine Transaktion, kein BEGIN/COMMIT. Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe.
-- Bindung: Ausgangszustand an md5 (Datei, Bezugs-Ids, vollständige Zeilen der übrigen Expeditionen, Funktionsstand); Fingerabdruck ALLER Tabellen vor/nach, nur die Änderung dieser Operation ist ausgenommen.
do $kx$
declare
  v_probe boolean := false;
  v_st constant jsonb := '[{"key":"7-spielplatz","name":"Concordia-Station","betreiber":"Frankreich und Italien","b":"-75.09978","l":"123.33220","sx_e":"9675f9a202d483ac6501e82f70c81add","sx_f":"7d7b3edc472743b7fdb8867f7060f51c","sa":"3625a9d7a802f0a64fb221c02e9a83d8"},{"key":"7-preisentwicklung","name":"Kunlun-Station","betreiber":"China","b":"-80.41714","l":"77.11611","sx_e":"0624c882c7b72636e53e953a74b2d9e8","sx_f":"94459f5e1a2f78b31a05b3e203b21515","sa":"c661f639004319d17251e89875fe32c7"},{"key":"7-pflasterplatz","name":"Dome-Fuji-Station","betreiber":"Japan","b":"-77.31694","l":"39.70333","sx_e":"071ad64392e6fd374de3b20e05c5e076","sx_f":"a4171fe1d3f9a605ffd545b9f9d165f8","sa":"d57b7a51ab2a512932d9a06f7d3ab17e"}]'::jsonb;
  v_fremd_s constant text := '21|717561dd4c35b6d6e7d693ad17c81dd9'; v_fremd_se constant text := '21|75c444046d9cae583b9dd88e7336187f';
  v_f text[] := '{}'; v_xid xid; v_ids bigint[]; v_namen text[]; z record; tab text; cnt bigint; v_h text; v_x text; v_a text; v_zu text; v_nst bigint; v_nse bigint; v_ok bigint; v_sid bigint; v_n bigint;
  v_cs bigint; v_cse bigint; v_fp_vor jsonb; v_fp_nach jsonb; v_sql_fp text; v_sql_x text; v_sql_a text; v_w_exp text; v_w_auf text; v_w_ang text; v_w_rs text; v_w_se text; v_audit jsonb := '{}'; v_bericht jsonb;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  lock table schule.expedition, schule.aufgabe, schule.expedition_angebot, schule.reise_station, schule.reise_station_expedition in share row exclusive mode;
  select array_agg(x->>'name' order by x->>'key') into v_namen from jsonb_array_elements(v_st) x;
  select array_agg(e.id order by e.id) into v_ids from schule.expedition e where e.schluessel in (select x->>'key' from jsonb_array_elements(v_st) x);
  -- erlaubt ist nur: die drei Stationszeilen (diese Namen) und ihre drei Zuordnungen (diese Expeditionen). Alles andere in ALLEN Tabellen muss gleich bleiben.
  v_w_exp := ''; v_w_auf := ''; v_w_ang := '';
  v_w_rs := format('where t.name <> all(%L)', v_namen);
  v_w_se := format('where t.expedition_id <> all(%L)', coalesce(v_ids, '{}'));
  v_sql_fp := format($q$select jsonb_object_agg(c.relname, (xpath('/row/c/text()', query_to_xml(format('select count(*)||%%L||coalesce(sum(hashtextextended(t::text, 0)::numeric), 0) as c from schule.%%I t %%s',
      '|', c.relname, case c.relname when 'expedition' then %L when 'aufgabe' then %L when 'expedition_angebot' then %L when 'reise_station' then %L when 'reise_station_expedition' then %L else '' end), false, true, '')))[1]::text)
      from pg_class c where c.relnamespace = 'schule'::regnamespace and c.relkind = 'r'$q$, v_w_exp, v_w_auf, v_w_ang, coalesce(v_w_rs, ''), coalesce(v_w_se, ''));
  v_sql_x := $q$select md5(concat_ws('|', titel, einleitung, klasse::text, autor, status, voraussetzungen::text)) || ':' || version from schule.expedition where id = $1$q$;
  v_sql_a := $q$select md5(string_agg(md5(concat_ws('|', teil, antworttyp, variante_gruppe, frage::text, coalesce(antworten::text, '-'), loesung::text, coalesce(tipp, '-'), coalesce(loesungsweg, '-'), reihenfolge::text, freigegeben::text, pool, punkte_max::text, thema_id::text, einheit_id::text)), ',' order by teil)) from schule.aufgabe where expedition_id = $1$q$;
  -- Bindung: die drei Expeditionen sind eingespielt (Kopf Entwurf oder freigegeben, Teile wie erwartet)
  if coalesce(array_length(v_ids, 1), 0) <> 3 then v_f := v_f || format('Expeditionen: %s von 3 vorhanden (zuerst die Einspiel-Pakete der Expeditionen)', coalesce(array_length(v_ids, 1), 0)); end if;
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
  -- Ist-Zustand der drei: leer oder genau der Soll-Zustand; alles andere (halb, andere Werte, fremde Zuordnung, Name belegt): Abbruch
  select count(*) into v_nst from schule.reise_station where name = any(v_namen);
  select count(*) into v_nse from schule.reise_station_expedition where expedition_id = any(coalesce(v_ids, '{}'));
  select count(*) into v_ok from jsonb_array_elements(v_st) x join schule.expedition e on e.schluessel = x->>'key'
    join schule.reise_station_expedition se on se.expedition_id = e.id join schule.reise_station st on st.id = se.station_id
   where st.name = x->>'name' and st.betreiber is not distinct from x->>'betreiber' and st.breite is not distinct from (x->>'b')::numeric and st.laenge is not distinct from (x->>'l')::numeric;
  v_zu := case when v_nst = 0 and v_nse = 0 then 'leer' when v_nst = 3 and v_nse = 3 and v_ok = 3 then 'fertig' end;
  if v_zu is null then v_f := v_f || format('Ausgangszustand der Stationen: %s Stationszeilen, %s Zuordnungen, %s davon wie erwartet (weder leer noch fertig)', v_nst, v_nse, v_ok); end if;
  select count(*) into v_cs from schule.reise_station; select count(*) into v_cse from schule.reise_station_expedition;
  if array_length(v_f, 1) > 0 then raise exception 'K7 STATIONEN ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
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
  if v_ok is distinct from 3 or (select count(*) from schule.reise_station) is distinct from v_cs + (case v_zu when 'leer' then 3 else 0 end)
     or (select count(*) from schule.reise_station_expedition) is distinct from v_cse + (case v_zu when 'leer' then 3 else 0 end) then
    v_f := v_f || format('Endzustand Stationen: %s von 3 wie erwartet, Zeilenzahl nicht wie erwartet', v_ok); end if;
  execute v_sql_fp into v_fp_nach;
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert: %s', (select string_agg(k, ', ') from (select k from jsonb_object_keys(v_fp_vor) k where v_fp_vor->k is distinct from v_fp_nach->k) q)); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_audit is distinct from (case v_zu when 'leer' then jsonb_build_object('reise_station', 3, 'reise_station_expedition', 3) else '{}'::jsonb end) then
    v_f := v_f || format('Schreibprüfung: %s (erwartet nur reise_station 3 und reise_station_expedition 3, bei schon eingespielt nichts)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'K7 STATIONEN ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_zu, 'stationen', (select jsonb_agg(jsonb_build_object('station', st.name, 'betreiber', st.betreiber, 'breite', st.breite, 'laenge', st.laenge, 'expedition', e.schluessel) order by e.schluessel)
      from schule.reise_station_expedition se join schule.reise_station st on st.id = se.station_id join schule.expedition e on e.id = se.expedition_id where se.expedition_id = any(v_ids)),
    'schreibzeilen_je_tabelle', v_audit, 'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden (K7 Stationen): alles zurückgerollt, nichts eingespielt. Bericht: %', v_bericht::text; end if;
  raise notice 'K7 Stationen eingespielt: %', v_bericht::text;
end $kx$;
