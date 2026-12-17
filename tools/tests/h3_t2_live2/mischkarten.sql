CREATE OR REPLACE FUNCTION schule.mischkarten(p_lernender bigint, p_einheit bigint, p_anzahl integer DEFAULT 8)
 RETURNS jsonb
 LANGUAGE plpgsql
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
declare v_lz text; v_ids bigint[] := '{}'; v_neu jsonb; v_x jsonb; v_etappen text[] := '{}'; v_test boolean; v_takt jsonb;
  v_np jsonb := '[]'::jsonb; v_np_et text[] := '{}'; v_mid bigint;   -- COCKPIT-S2: Nachprüfungskarten (nur wenn es besprochene Etappen gibt)
begin
  select coalesce(l.ist_test, false) into v_test from schule.lernender l where l.id = p_lernender;
  -- 1. verfallen markieren: anderer Flug, älter als 24 Stunden, oder nicht mehr gültig
  update schule.misch_ausgabe m set verfallen_am = now()
   where m.lernender_id = p_lernender and m.eingeloest_am is null and m.verfallen_am is null
     and (m.einheit_id is distinct from p_einheit or m.ausgegeben_am < now() - interval '24 hours'
          or schule.lern_datum(p_lernender, m.ausgegeben_am) < schule.heute_tag(p_lernender) -- WD-6: Ausgabe von einem früheren Lerntag (heute ist anderes fällig)
          or exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = m.aufgabe_id and (not schule.fehlerkarte_an(p_lernender) or v.am >= m.ausgegeben_am)) -- WD-S 3: schon beantwortet; FB-S: bei eingeschalteten Fehler-Bordkarten nur seit der Ausgabe
          or exists (select 1 from schule.aufgabe a where a.id = m.aufgabe_id and schule.etappe_heute_beantwortet(p_lernender, a.einheit_id, a.variante_gruppe)) -- WD-S 3: Etappe heute schon dran
          or not exists (select 1 from schule.aufgabe a join schule.einheit e on e.id = a.einheit_id
                          join schule.karte_stand k on k.lernender_id = p_lernender and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe and k.sitzt
                          where a.id = m.aufgabe_id and a.pool = 'uebung' and a.stufe in (2, 3) and a.freigegeben
                            and (e.status in ('geprueft', 'freigegeben') or (e.status = 'entwurf' and v_test))));
  -- 2. dieselben Karten wieder ausgeben (je Etappe höchstens eine, älteste Ausgabe zuerst)
  select coalesce(array_agg(q.aufgabe_id order by q.ausgegeben_am, q.id), '{}'), coalesce(array_agg(q.etappe order by q.ausgegeben_am, q.id), '{}')
    into v_ids, v_etappen
    from (select distinct on (a.einheit_id, a.variante_gruppe) m.id, m.aufgabe_id, m.ausgegeben_am, a.einheit_id || '/' || a.variante_gruppe etappe
            from schule.misch_ausgabe m join schule.aufgabe a on a.id = m.aufgabe_id
           where m.lernender_id = p_lernender and m.einheit_id = p_einheit and m.eingeloest_am is null and m.verfallen_am is null
           order by a.einheit_id, a.variante_gruppe, m.ausgegeben_am, m.id) q;
  if cardinality(v_ids) > p_anzahl then v_ids := v_ids[1:p_anzahl]; end if;
  -- 3. auffüllen, wenn weniger als gewünscht offen sind – nur aus Etappen, die noch keine offene Karte haben
  if cardinality(v_ids) < p_anzahl then
    -- COCKPIT-S2: Nachprüfungskarten mit Vorrang vor allen übrigen Mischkarten; ohne besprochene Etappe bleibt alles wie bisher
    if exists (select 1 from schule.cockpit_besprechung_etappe x where x.lernender_id = p_lernender and x.besprochen_am is not null and x.entfernt_am is null) then
      -- Gegenprüfung 1374: Budget prüfen und Log schreiben nur mit der Reservierungs-Sperre je Kind; läuft gleichzeitig ein anderer Abruf desselben
      -- Kindes, gibt dieser Abruf keine Nachprüfungskarte aus (kein Warten, keine neue Sperrfolge)
      if pg_try_advisory_xact_lock(hashtext('schule.cockpit_np_ausgabe'), p_lernender::int) then
        v_np := schule.cockpit_np_karten(p_lernender, p_einheit);
      end if;
    end if;
    v_neu := v_np || schule.mischkarten_waehlen(p_lernender, p_einheit, 50);
    select et.x->>'lernziel' into v_lz from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality et(x, nr)
     where e.id = p_einheit and not exists (select 1 from schule.karte_stand k where k.lernender_id = p_lernender and k.einheit_id = e.id and k.lernziel = et.x->>'lernziel' and k.sitzt)
     order by et.nr limit 1;
    for v_x in select y.j from jsonb_array_elements(v_neu) with ordinality y(j, nr) order by y.nr loop
      exit when cardinality(v_ids) >= p_anzahl;
      continue when (v_x->>'id')::bigint = any(v_ids)
        or ((v_x->>'einheit_id') || '/' || (select a.variante_gruppe from schule.aufgabe a where a.id = (v_x->>'id')::bigint)) = any(v_etappen);
      v_ids := v_ids || (v_x->>'id')::bigint;
      v_etappen := v_etappen || ((v_x->>'einheit_id') || '/' || (select a.variante_gruppe from schule.aufgabe a where a.id = (v_x->>'id')::bigint));
      insert into schule.misch_ausgabe(lernender_id, aufgabe_id, einheit_id, lernziel) values (p_lernender, (v_x->>'id')::bigint, p_einheit, v_lz)
      on conflict (lernender_id, aufgabe_id) where eingeloest_am is null
      do update set ausgegeben_am = now(), verfallen_am = null, einheit_id = excluded.einheit_id, lernziel = excluded.lernziel
      returning id into v_mid;
      -- COCKPIT-S2 (Gegenprüfung 1372): ausgegebene Nachprüfungskarte ins Log – Grundlage für Kennzeichnung und Tagesbudget je Kind und Etappe
      if (v_x->>'nachpruefung')::boolean is true then
        insert into schule.cockpit_np_ausgabe (lernender_id, einheit_id, lernziel, aufgabe_id, misch_ausgabe_id, tag)
        values (p_lernender, (v_x->>'einheit_id')::bigint, (select a.variante_gruppe from schule.aufgabe a where a.id = (v_x->>'id')::bigint), (v_x->>'id')::bigint,
                v_mid, schule.heute_tag(p_lernender));
      end if;
    end loop;
  end if;
  -- 4. Antwort (Anzeige der Bordkarte + einheit_id, quelle, stadt, etappe) in VERBINDLICHER Reihenfolge (WD-6): fällige zuerst, die am längsten fälligen
  --    zuerst (faellig_am, Stufe, Etappe – wie mischkarten_waehlen), danach dieser Flug, dieser Kontinent, älter. Je Karte: rang (1..n), faellig und der Takt
  --    dieses Abrufs (misch_jede, misch_ab, stau aus schule.misch_takt). Die App nimmt die Karten in der Reihenfolge von rang.
  v_takt := schule.misch_takt(p_lernender);
  if exists (select 1 from schule.cockpit_besprechung_etappe x where x.lernender_id = p_lernender and x.besprochen_am is not null and x.entfernt_am is null) then
    v_np_et := array(select s.einheit_id || '/' || s.lernziel from schule.cockpit_besprochen_stand(p_lernender) s where s.np->>'status' = 'offen');
  end if;
  return (select coalesce(jsonb_agg(z.j || jsonb_build_object('rang', z.pos, 'faellig', z.f_ja, 'misch_jede', v_takt->'jede', 'misch_ab', v_takt->'ab',
                                                              'stau', v_takt->'stau')
                                     || case when z.np then jsonb_build_object('nachpruefung', true) else '{}'::jsonb end order by z.pos), '[]'::jsonb) from (
    select y.*, row_number() over (order by y.vorrang, y.f_am nulls first, y.f_stufe, y.f_e, y.f_lz, y.rang, y.nr) pos from (
    select schule.aufgabe_anzeige(a, true) || jsonb_build_object('einheit_id', a.einheit_id,
             'quelle', case when a.einheit_id = p_einheit then 'flug' when b.kontinent_id = (select b2.kontinent_id from schule.einheit e2 join schule.block b2 on b2.id = e2.block_id where e2.id = p_einheit) then 'kontinent' else 'aelter' end,
             'stadt', b.stadt,
             'etappe', (select et->>'titel' from jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) et where et->>'lernziel' = a.variante_gruppe limit 1)) j,
           case when a.einheit_id = p_einheit then 1 when b.kontinent_id = (select b2.kontinent_id from schule.einheit e2 join schule.block b2 on b2.id = e2.block_id where e2.id = p_einheit) then 2 else 3 end rang,
           u.nr, case when np.ja then -1 when f.ja then 0 else 1 end vorrang, f.ja f_ja, np.ja np, -- WD-3; COCKPIT-S2: Nachprüfung vor fällig
           case when f.ja then k.faellig_am end f_am, case when f.ja then k.wdh_stufe end f_stufe, case when f.ja then a.einheit_id end f_e, case when f.ja then a.variante_gruppe end f_lz
      from unnest(v_ids) with ordinality u(id, nr) join schule.aufgabe a on a.id = u.id join schule.einheit e on e.id = a.einheit_id join schule.block b on b.id = e.block_id
      left join schule.karte_stand k on k.lernender_id = p_lernender and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe
      cross join lateral (select k.lernender_id is not null and coalesce(schule.karte_faellig(k), false) ja) f
      -- Gegenprüfung 1372: Nachprüfung NUR für die tatsächlich als Nachprüfungskarte ausgegebene Aufgabe (Log, diese Ausgabe) einer noch offenen Nachprüfung
      cross join lateral (select (a.einheit_id || '/' || a.variante_gruppe) = any(v_np_et)
                                 and exists (select 1 from schule.cockpit_np_ausgabe n join schule.misch_ausgabe m on m.id = n.misch_ausgabe_id
                                              where n.lernender_id = p_lernender and n.aufgabe_id = a.id and m.eingeloest_am is null and m.verfallen_am is null
                                                and n.am >= m.ausgegeben_am) ja) np) y) z);
end $function$
