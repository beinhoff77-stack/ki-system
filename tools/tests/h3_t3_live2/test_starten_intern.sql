CREATE OR REPLACE FUNCTION schule.test_starten_intern(p_lernender bigint, p_daten jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_einheit bigint := (p_daten->>'einheit_id')::bigint; v_art text := coalesce(p_daten->>'art','blocktest');
  e schule.einheit; t schule.testsitzung; v_ids bigint[] := '{}'; v_leer text[] := '{}'; v_nf jsonb := '[]'; r record; v_aid bigint; v_runde smallint; v_ns jsonb; v_sel bigint[]; v_je int; /* NT-S */ v_vt boolean; v_ev boolean; v_g boolean; /* VTEST-S */ v_fta jsonb; /* FT-A */
begin
  if v_art = 'bereit' then -- FT-A: nur lesen (keine Sitzung, keine Lernziele, keine Sperre) – dieselbe Regel wie beim Start
    v_fta := schule.test_bereit(p_lernender, v_einheit);
    if v_fta is null then raise exception 'Einheit nicht gefunden' using errcode = 'P0001'; end if;
    return jsonb_build_object('ok', true) || v_fta;
  end if;
  if v_art not in ('blocktest','korrektur','nachtest') then raise exception 'Unbekannte Testart' using errcode = 'P0001'; end if;
  select * into e from schule.einheit where id = v_einheit;
  if e.id is null then raise exception 'Einheit nicht gefunden' using errcode = 'P0001'; end if;
  perform schule.lernziele_anlegen(p_lernender, v_einheit);
  perform schule.offene_entscheiden(p_lernender); -- I-3/H2: offene erste Anläufe über 30 Minuten entscheiden
  perform pg_advisory_xact_lock(hashtext('schule_test'), p_lernender::int);
  v_vt := schule.verstehen_an(p_lernender, 'verstehen_test_an'); -- VTEST-S: Schalter verstehen_test_an (0 aus, 1 alle, 2 nur Testkind); aus = alles wie bisher

  select * into t from schule.testsitzung where lernender_id = p_lernender and einheit_id = v_einheit and status = 'laeuft' order by id desc limit 1;
  if t.id is null and v_art in ('blocktest', 'nachtest') and schule.flug_ohne_test(p_lernender, v_einheit) then -- LB-3
    return jsonb_build_object('ok', false, 'grund', 'nichts_zu_testen', 'gesetzt', true, 'vorrat_erschoepft', '[]'::jsonb, 'noch_nicht_faellig', '[]'::jsonb);
  end if;
  if t.id is null and v_art = 'blocktest' then -- FT-A: Flugtest/Nachtragstest erst, wenn die Etappen geschafft sind (laufende Sitzung: wie bisher weiter)
    v_fta := schule.test_bereit(p_lernender, v_einheit);
    if jsonb_array_length(coalesce(v_fta->'offene_etappen', '[]'::jsonb)) > 0 then
      return jsonb_build_object('ok', false, 'grund', 'etappen_offen', 'offene_etappen', v_fta->'offene_etappen', 'test_art', v_fta->'test_art',
                                'vorrat_erschoepft', '[]'::jsonb, 'noch_nicht_faellig', '[]'::jsonb);
    end if;
  end if;
  if t.id is null then
    if v_art = 'blocktest' then
      if exists (select 1 from schule.testsitzung where lernender_id = p_lernender and einheit_id = v_einheit and art = 'blocktest' and status = 'abgeschlossen') then
        -- W177 Nachtragstest: nach dem Flugtest neu hinzugekommene Pflicht-Etappen (Status 'offen') nachträglich testen
        if not exists (select 1 from schule.lernziel_stand s where s.lernender_id = p_lernender and s.einheit_id = v_einheit and s.pflicht and s.status = 'offen') then
          raise exception 'Der Blocktest ist schon abgeschlossen. Weiter mit Korrektur oder Nachtest.' using errcode = 'P0001';
        end if;
        for r in select s.lernziel from schule.lernziel_stand s where s.lernender_id = p_lernender and s.einheit_id = v_einheit and s.pflicht and s.status = 'offen' order by s.lernziel loop
          if v_vt then -- VTEST-S (a): Verstehens-Etappe = hat eine freigegebene Test-Aufgabe, die eine alte ersetzt (aufgabe_vtest.ersetzt_test)
            v_ev := exists (select 1 from schule.aufgabe a join schule.aufgabe_vtest k on k.aufgabe_id = a.id where a.einheit_id = v_einheit and a.variante_gruppe = r.lernziel
                              and a.pool = 'test' and a.freigegeben and k.ersetzt_test is not null);
            select a.id into v_aid from schule.aufgabe a
              where a.einheit_id = v_einheit and a.variante_gruppe = r.lernziel and a.pool in ('test', 'korrektur') and a.freigegeben
                and not exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id)
                and not exists (select 1 from schule.testsitzung x where x.lernender_id = p_lernender and a.id = any(x.aufgaben))
                and not (v_ev and a.pool = 'test' and not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id and k.ersetzt_test is not null))
              order by (v_ev and schule.aufgabe_verstehen(a)) desc, (a.pool = 'test') desc, a.reihenfolge, a.id limit 1;
          else
          select a.id into v_aid from schule.aufgabe a
            where a.einheit_id = v_einheit and a.variante_gruppe = r.lernziel and a.pool in ('test', 'korrektur') and a.freigegeben and not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id) /* VTEST-S: bisheriger Modus ohne die neuen Aufgaben (Nachtragstest) */
              and not exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id)
              and not exists (select 1 from schule.testsitzung x where x.lernender_id = p_lernender and a.id = any(x.aufgaben))
            order by (a.pool = 'test') desc, a.reihenfolge limit 1;
          end if; -- VTEST-S (a) Nachtragstest
          if v_aid is null then v_leer := v_leer || r.lernziel; else v_ids := v_ids || v_aid; end if;
          v_aid := null;
        end loop;
        if cardinality(v_leer) > 0 then
          return jsonb_build_object('ok', false, 'grund', 'vorrat_erschoepft', 'vorrat_erschoepft', to_jsonb(v_leer), 'noch_nicht_faellig', '[]'::jsonb);
        end if;
      else
        if v_vt then -- VTEST-S (a): Verstehens-Etappe -> nur ihre erste ersetzende Test-Aufgabe; sonst alle bisherigen Test-Aufgaben der Etappe
          select coalesce(array_agg(q.id order by q.nr, q.reihenfolge, q.id), '{}') into v_ids from (
            select a.id, a.reihenfolge, coalesce(et.nr, 2147483647) nr, k.ersetzt_test is not null ist_v, k.aufgabe_id is not null ist_neu,
                   bool_or(k.ersetzt_test is not null) over (partition by a.variante_gruppe) ev,
                   row_number() over (partition by a.variante_gruppe, k.ersetzt_test is not null order by a.reihenfolge, a.id) rn
              from schule.aufgabe a
              left join schule.aufgabe_vtest k on k.aufgabe_id = a.id
              left join (select o.x->>'lernziel' lz, min(o.nr) nr from jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality o(x, nr) group by 1) et
                on et.lz = a.variante_gruppe
             where a.einheit_id = v_einheit and a.pool = 'test' and a.freigegeben) q
           where case when q.ev then q.ist_v and q.rn = 1 else not q.ist_neu end;
        else
        select coalesce(array_agg(a.id order by a.reihenfolge), '{}') into v_ids from schule.aufgabe a where a.einheit_id = v_einheit and a.pool = 'test' and a.freigegeben and not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id) /* VTEST-S: bisheriger Modus ohne die neuen Aufgaben */;
        end if; -- VTEST-S (a) Flugtest
      end if;
    elsif v_art = 'nachtest' then
      v_ns := schule.nachtest_stand(p_lernender, v_einheit);
      if not (v_ns->>'faellig')::boolean then
        return jsonb_build_object('ok', false, 'grund', case v_ns->>'grund' when 'noch_nicht_faellig' then 'noch_nicht_faellig' when 'erst_korrektur' then 'erst_korrektur' else 'nichts_zu_testen' end,
          'nachtest', v_ns, 'vorrat_erschoepft', '[]'::jsonb,
          'noch_nicht_faellig', case when v_ns->>'grund' = 'noch_nicht_faellig' then jsonb_build_array(jsonb_build_object('lernziel', 'einheit',
             'lerntage_seit', v_ns->'lerntage_seit', 'lerntage_noetig', v_ns->'lerntage_noetig')) else '[]'::jsonb end);
      end if;
      v_runde := (v_ns->>'runde')::smallint;
      v_je := schule.nachtest_je_etappe((select count(*)::int from schule.lernziel_stand s where s.lernender_id = p_lernender and s.einheit_id = v_einheit and s.pflicht)); -- NT-S
      for r in select s.lernziel from schule.lernziel_stand s where s.lernender_id = p_lernender and s.einheit_id = v_einheit and s.pflicht order by s.lernziel loop
        v_sel := schule.nachtest_auswahl(p_lernender, v_einheit, r.lernziel, v_je); -- NT-S: Menge je Etappe nach der Regel
        if cardinality(v_sel) <> v_je then v_leer := v_leer || r.lernziel; else v_ids := v_ids || v_sel; end if; -- NT-S 2: genau v_je, sonst kein Start
        v_aid := null;
      end loop;
      if cardinality(v_leer) > 0 then
        return jsonb_build_object('ok', false, 'grund', 'vorrat_erschoepft', 'vorrat_erschoepft', to_jsonb(v_leer), 'noch_nicht_faellig', '[]'::jsonb, 'nachtest', v_ns);
      end if;
    else
      for r in select s.lernziel from schule.lernziel_stand s where s.lernender_id = p_lernender and s.einheit_id = v_einheit and s.status = 'fehler' order by s.lernziel loop
        if v_vt then -- VTEST-S (b): 1. ungesehen und gleiche Art, 2. nur bei Verstehen: schon gestellte Verstehens-Korrektur (am längsten her), 3. ungesehen andere Art
          v_g := schule.verstehen_korrektur_art(p_lernender, v_einheit, r.lernziel);
          select q.id into v_aid from (
            select a.id, a.reihenfolge, schule.aufgabe_verstehen(a) ist_v,
                   not exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id)
                       and not exists (select 1 from schule.testsitzung x where x.lernender_id = p_lernender and a.id = any(x.aufgaben)) neu,
                   greatest((select max(v.am) from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id),
                            (select max(x.gestartet_am) from schule.testsitzung x where x.lernender_id = p_lernender and a.id = any(x.aufgaben))) zuletzt
              from schule.aufgabe a
             where a.einheit_id = v_einheit and a.variante_gruppe = r.lernziel and a.pool = 'korrektur' and a.freigegeben) q
           where q.neu or (v_g and q.ist_v)
           order by case when q.neu and (v_g is null or q.ist_v = v_g) then 0 when not q.neu then 1 else 2 end, q.zuletzt nulls first, q.reihenfolge, q.id limit 1;
        else
        select a.id into v_aid from schule.aufgabe a
          where a.einheit_id = v_einheit and a.variante_gruppe = r.lernziel and a.pool = 'korrektur' and a.freigegeben and not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id) /* VTEST-S: bisheriger Modus ohne die neuen Aufgaben (Korrektur) */
            and not exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id)
            and not exists (select 1 from schule.testsitzung x where x.lernender_id = p_lernender and a.id = any(x.aufgaben))
          order by a.reihenfolge limit 1;
        end if; -- VTEST-S (b) Korrektur
        if v_aid is null then v_leer := v_leer || r.lernziel; else v_ids := v_ids || v_aid; end if;
        v_aid := null;
      end loop;
    end if;
    if cardinality(v_ids) = 0 then
      return jsonb_build_object('ok', false, 'grund', case when cardinality(v_leer) > 0 then 'vorrat_erschoepft' else 'nichts_zu_testen' end,
        'vorrat_erschoepft', to_jsonb(v_leer), 'noch_nicht_faellig', v_nf);
    end if;
    insert into schule.testsitzung(lernender_id, art, block_id, thema_id, einheit_id, nachtest_runde, aufgaben, status, punkte_max, regel_version, gestartet_am)
    values (p_lernender, v_art, e.block_id, e.thema_id, v_einheit, v_runde, v_ids, 'laeuft', cardinality(v_ids),
            coalesce((select (wert #>> '{}')::int from schule.regel where schluessel = 'regel_version'), 1), now())
    returning * into t;
  end if;

  return jsonb_build_object('ok', true, 'sitzung_id', t.id, 'art', t.art, 'nachtest_runde', t.nachtest_runde, 'vorrat_erschoepft', to_jsonb(v_leer), 'noch_nicht_faellig', v_nf,
    'aufgaben', (select coalesce(jsonb_agg(schule.aufgabe_anzeige(a, false) order by array_position(t.aufgaben, a.id)), '[]') from schule.aufgabe a where a.id = any(t.aufgaben)),
    'beantwortet', (select coalesce(jsonb_agg(v.aufgabe_id), '[]') from schule.versuch v where v.testsitzung_id = t.id));
end $function$
