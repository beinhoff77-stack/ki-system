CREATE OR REPLACE FUNCTION schule.test_abschliessen_intern(p_lernender bigint, p_daten jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare t schule.testsitzung; v_erg jsonb; v_lz jsonb; v_richtig int; v_einheit_fertig boolean; v_ort jsonb; r record;
  v_quote numeric; v_ergebnis text; v_route schule.route; v_pos int; v_jetzt boolean := false; v_vorher_fertig boolean := true;
begin
  select * into t from schule.testsitzung where id = (p_daten->>'sitzung_id')::bigint and lernender_id = p_lernender for update;
  if t.id is null then raise exception 'Testsitzung nicht gefunden' using errcode = 'P0001'; end if;

  if t.status = 'laeuft' then
    v_jetzt := true; -- AB-S Nachtrag: dieser Aufruf schließt die Sitzung ab
    v_vorher_fertig := exists (select 1 from schule.lernziel_stand s where s.lernender_id = p_lernender and s.einheit_id = t.einheit_id)
      and not exists (select 1 from schule.lernziel_stand s where s.lernender_id = p_lernender and s.einheit_id = t.einheit_id
                       and s.pflicht and s.status not in ('nachgewiesen','korrigiert','gesichert'));
    insert into schule.versuch(lernender_id, aufgabe_id, testsitzung_id, client_id, antwort, richtig, punkte, punkte_max, hilfe, versuch_nr)
    select p_lernender, x.id, t.id, 'srv:leer:' || t.id || ':' || x.id, null, false, 0, 1, 0, 1 from unnest(t.aufgaben) x(id)
    where not exists (select 1 from schule.versuch v where v.testsitzung_id = t.id and v.aufgabe_id = x.id);

    select count(*) filter (where v.richtig) into v_richtig from schule.versuch v where v.testsitzung_id = t.id;
    v_quote := v_richtig::numeric / greatest(cardinality(t.aufgaben), 1);
    if t.art = 'nachtest' then
      v_ergebnis := schule.nachtest_einstufung(v_richtig, cardinality(t.aufgaben));
    end if;

    for r in select a.variante_gruppe as lz, bool_and(v.richtig) as ok
             from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id
             where v.testsitzung_id = t.id group by a.variante_gruppe loop
      update schule.lernziel_stand s set
        status = case
          when not r.ok then 'fehler'
          when t.art = 'blocktest' then case when s.status = 'offen' then 'nachgewiesen' else s.status end
          when t.art = 'korrektur' then 'korrigiert'
          when t.art = 'nachtest' and v_ergebnis = 'bestanden' then case when s.sicherungen + 1 >= 3 then 'gesichert' else s.status end
          else s.status end,
        sicherungen = least(s.sicherungen + case when r.ok and t.art = 'nachtest' and v_ergebnis = 'bestanden' then 1 else 0 end, 3),
        fehler_anzahl = s.fehler_anzahl + case when r.ok then 0 else 1 end,
        letzte_sitzung_id = t.id, aktualisiert_am = now()
      where s.lernender_id = p_lernender and s.einheit_id = t.einheit_id and s.lernziel = r.lz;
    end loop;

    update schule.testsitzung set status = 'abgeschlossen', abgeschlossen_am = now(), punkte = v_richtig, ergebnis = v_ergebnis,
      quote = round(v_quote, 3) where id = t.id returning * into t;

    if v_ergebnis = 'rueckreise' then
      select * into v_route from schule.route where lernender_id = p_lernender and block_id = t.block_id and art = 'rueckreise' and status not in ('fertig','entfernt')
        order by id limit 1;
      if v_route.id is null then
        select coalesce(min(position), 1) - 1 into v_pos from schule.route where lernender_id = p_lernender;
        insert into schule.route(lernender_id, block_id, position, art, status, ausloeser_sitzung_id, ziel_themen, geaendert_von, geaendert_am)
        values (p_lernender, t.block_id, v_pos, 'rueckreise', 'offen', t.id, array[t.thema_id], 'system', now()) returning * into v_route;
        insert into schule.route_aenderung(lernender_id, route_id, akteur, anlass, alt_position, neu_position, ereignis)
        values (p_lernender, v_route.id, 'system', 'rueckreise', null, v_pos, jsonb_build_object('sitzung_id', t.id, 'quote', round(v_quote, 3), 'einheit_id', t.einheit_id));
      end if;
    elsif v_ergebnis = 'bestanden' then
      update schule.route set status = 'fertig', geaendert_von = 'system', geaendert_am = now(), revision = revision + 1
       where lernender_id = p_lernender and block_id = t.block_id and art = 'rueckreise' and status not in ('fertig','entfernt');
    end if;
  end if;

  select coalesce(jsonb_agg(jsonb_build_object('aufgabe_id', a.id, 'lernziel', a.variante_gruppe, 'antworttyp', a.antworttyp, 'frage', a.frage, 'antworten', a.antworten,
           'antwort', v.antwort, 'richtig', v.richtig, 'loesung', schule.loesung_sicht(a), 'loesungsweg', a.loesungsweg)
           order by array_position(t.aufgaben, a.id)), '[]')
    into v_erg from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id where v.testsitzung_id = t.id;
  select coalesce(jsonb_agg(jsonb_build_object('lernziel', s.lernziel, 'pflicht', s.pflicht, 'status', s.status, 'sicherungen', s.sicherungen) order by s.pflicht desc, s.lernziel), '[]')
    into v_lz from schule.lernziel_stand s where s.lernender_id = p_lernender and s.einheit_id = t.einheit_id;
  select not exists (select 1 from schule.lernziel_stand s where s.lernender_id = p_lernender and s.einheit_id = t.einheit_id
                     and s.pflicht and s.status not in ('nachgewiesen','korrigiert','gesichert'))
     and exists (select 1 from schule.lernziel_stand s where s.lernender_id = p_lernender and s.einheit_id = t.einheit_id and s.pflicht) /* TL-S: ohne Pflicht kein Abschluss */ into v_einheit_fertig;
  v_ort := schule.ort_stand(p_lernender, t.block_id);
  -- AB-S: Ort durch diesen Abschluss geschafft? (vor dem Umstellen der Route auf „fertig“ einmal festgehalten)
  -- AB-S Nachtrag: Flug durch diesen Flug-Test erstmals geschafft? (nur beim Abschließen, einmal festgehalten)
  if t.flug_geschafft is null and t.status = 'abgeschlossen' then
    t.flug_geschafft := false;
    -- flug_erstabschluss (Rückläufer 21.11., C): je Kind und Flug höchstens einmal; war der Flug schon fertig, nur festhalten (sitzung_id null)
    if v_jetzt and t.art in ('blocktest', 'korrektur') and coalesce(v_einheit_fertig, false) then
      insert into schule.flug_erstabschluss (lernender_id, einheit_id, sitzung_id, am)
      values (p_lernender, t.einheit_id, case when v_vorher_fertig then null else t.id end, now())
      on conflict (lernender_id, einheit_id) do nothing;
      t.flug_geschafft := found and not v_vorher_fertig;
    end if;
    update schule.testsitzung set flug_geschafft = t.flug_geschafft where id = t.id;
  end if;
  if t.ort_geschafft is null and t.status = 'abgeschlossen' then
    t.ort_geschafft := coalesce((v_ort->>'abgeschlossen')::boolean, false)
      and not exists (select 1 from schule.route ro where ro.lernender_id = p_lernender and ro.block_id = t.block_id and ro.art = 'normal' and ro.status = 'fertig');
    update schule.testsitzung set ort_geschafft = t.ort_geschafft where id = t.id;
  end if;
  if (v_ort->>'abgeschlossen')::boolean then
    update schule.route set status = 'fertig', geaendert_von = 'system', geaendert_am = now(), revision = revision + 1
     where lernender_id = p_lernender and block_id = t.block_id and art = 'normal' and status <> 'fertig';
  end if;

  return jsonb_build_object('ok', true, 'sitzung_id', t.id, 'art', t.art, 'richtig', t.punkte, 'gesamt', t.punkte_max, 'quote_info', t.quote,
    'nachtest_ergebnis', t.ergebnis, 'nachtest_runde', t.nachtest_runde,
    'ergebnisse', v_erg, 'lernziele', v_lz, 'einheit_abgeschlossen', v_einheit_fertig, 'ort', v_ort,
    'rueckreise', (select jsonb_build_object('route_id', x.id, 'position', x.position, 'status', x.status) from schule.route x
                   where x.lernender_id = p_lernender and x.block_id = t.block_id and x.art = 'rueckreise' and x.status not in ('fertig','entfernt') limit 1),
    'nachtest', schule.nachtest_stand(p_lernender, t.einheit_id)) || jsonb_build_object('flug_geschafft', coalesce(t.flug_geschafft, false))
    || case when coalesce(t.flug_geschafft, false) or coalesce(t.ort_geschafft, false) then schule.flug_abschluss(p_lernender, t.id) else '{}'::jsonb end; -- AB-S Nachtrag
end $function$
