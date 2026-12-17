CREATE OR REPLACE FUNCTION schule.uebung_pruefen_intern(p_lernender bigint, p_daten jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare a schule.aufgabe; b jsonb; v_cid text := coalesce(nullif(p_daten->>'client_id',''), 'srv:' || gen_random_uuid()); v_alt schule.versuch;
  v_anlauf smallint := case p_daten->>'anlauf' when '1' then 1 when '2' then 2 end; v_ri boolean;
  v_hilfe smallint := least(greatest(coalesce((p_daten->>'hilfe')::smallint, 0), 0), 2); v_misch boolean;
begin
  select * into a from schule.aufgabe where id = (p_daten->>'aufgabe_id')::bigint;
  if a.id is null or a.pool not in ('uebung', 'bonus', 'expedition') then raise exception 'Keine Übungsaufgabe' using errcode = 'P0001'; end if;
  if a.pool = 'expedition' and exists (select 1 from schule.expedition x where x.id = a.expedition_id and schule.expedition_sichtbar(p_lernender, x))
     and not exists (select 1 from schule.expedition x where x.id = a.expedition_id
                      and (schule.expedition_voraussetzungen_ok(p_lernender, x)
                           or exists (select 1 from schule.versuch v join schule.aufgabe t on t.id = v.aufgabe_id where v.lernender_id = p_lernender and t.expedition_id = x.id))) then
    raise exception 'Diese Expedition ist noch nicht offen – es fehlen gelandete Etappen' using errcode = 'P0001'; -- H9
  end if;
  if a.pool = 'expedition' and not exists (select 1 from schule.expedition x where x.id = a.expedition_id and schule.expedition_sichtbar(p_lernender, x)) then
    raise exception 'Diese Expedition ist noch nicht freigegeben' using errcode = 'P0001';
  end if;
  if a.pool = 'expedition' and not exists (select 1 from schule.lernender l where l.id = p_lernender and l.ist_test)
     and not (exists (select 1 from schule.expedition x where x.id = a.expedition_id and schule.expedition_zustand(p_lernender, x) is not null)
              and (exists (select 1 from schule.expedition_angebot g where g.lernender_id = p_lernender and g.expedition_id = a.expedition_id)
                   or exists (select 1 from schule.versuch v join schule.aufgabe t on t.id = v.aufgabe_id where v.lernender_id = p_lernender and t.expedition_id = a.expedition_id and v.testsitzung_id is null))) then
    -- LW: nur Expeditionen, die das Kind regulär sieht: Angebotszeile (angeboten) oder echter früherer Versuch (begonnen/geschafft = Bestandsschutz; eine Testsitzung zählt nicht); Testkonto wie bisher
    raise exception 'Diese Expedition ist noch nicht freigegeben' using errcode = 'P0001';
  end if;
  if not a.freigegeben and not exists (select 1 from schule.lernender l where l.id = p_lernender and l.ist_test)
     and not (p_daten ? 'client_id' and exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id and v.client_id = v_cid and v.testsitzung_id is null)) then
    -- LW: versteckte Aufgabe = für echte Kinder keine neue Buchung, nie; nur genau derselbe gespeicherte Versuch (Kind + Aufgabe + gleiche client_id, nicht Testsitzung) gibt unten seine gespeicherte Antwort wieder
    raise exception 'Diese Aufgabe ist noch nicht freigegeben' using errcode = 'P0001';
  end if;
  if p_daten ? 'client_id' then
    select * into v_alt from schule.versuch where lernender_id = p_lernender and client_id = v_cid;
    if v_alt.id is not null then
      if v_alt.aufgabe_id is distinct from a.id then raise exception 'Diese Antwort gehört zu einer anderen Aufgabe' using errcode = 'P0001'; end if;
      b := case when a.antworttyp = 'bedingung' and not v_alt.richtig then schule.antwort_bewerten(a, v_alt.antwort) end; -- BD-S2: Rückmeldung aus dem gespeicherten Versuch
      if coalesce(v_alt.anlauf, 0) = 1 and not v_alt.richtig then
        return jsonb_strip_nulls(jsonb_build_object('ok', true, 'format_ok', true, 'richtig', false, 'nochmal', true, 'wiederholt', true, 'verletzt', b->>'verletzt', 'hinweis', b->>'hinweis', 'regelbezug', schule.regelbezug_antwort(a, v_alt.antwort, false, false)));
      end if;
      return jsonb_build_object('ok', true, 'format_ok', true, 'richtig', v_alt.richtig, 'loesung', schule.loesung_sicht(a), 'loesungsweg', a.loesungsweg, 'wiederholt', true) || jsonb_strip_nulls(jsonb_build_object('verletzt', b->>'verletzt', 'hinweis', b->>'hinweis', 'regelbezug', schule.regelbezug_antwort(a, v_alt.antwort, v_alt.richtig, true)));
    end if;
  end if;
  if a.pool = 'bonus' then v_anlauf := null; end if; -- Bonus: kein zweiter Anlauf
  b := schule.antwort_bewerten(a, p_daten->'antwort');
  if not (b->>'format_ok')::boolean then
    return jsonb_build_object('ok', true, 'format_ok', false, 'hinweis', b->>'hinweis');
  end if;
  v_ri := (b->>'richtig')::boolean;
  if v_anlauf = 2 then v_hilfe := greatest(v_hilfe, 1::smallint); end if;
  v_misch := schule.misch_gueltig(p_lernender, a, p_daten); -- I-2/H10: einmal vor dem Speichern (danach ist die Ausgabe eingelöst)
  insert into schule.versuch(lernender_id, aufgabe_id, client_id, antwort, richtig, punkte, punkte_max, hilfe, versuch_nr, anlauf, misch)
  values (p_lernender, a.id, v_cid, p_daten->'antwort', v_ri, case when v_ri then 1 else 0 end, 1, v_hilfe,
          (select count(*) + 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id), v_anlauf, v_misch);
  if v_anlauf = 1 and not v_ri then
    return jsonb_strip_nulls(jsonb_build_object('ok', true, 'format_ok', true, 'richtig', false, 'nochmal', true, 'grund', b->>'grund', 'verletzt', b->>'verletzt', 'hinweis', b->>'hinweis', 'regelbezug', schule.regelbezug_antwort(a, p_daten->'antwort', false, false)));
  end if;
  if a.pool = 'bonus' then
    return jsonb_strip_nulls(jsonb_build_object('ok', true, 'format_ok', true, 'richtig', v_ri, 'bonus', true, 'grund', b->>'grund', 'verletzt', b->>'verletzt', 'hinweis', b->>'hinweis', 'regelbezug', schule.regelbezug_antwort(a, p_daten->'antwort', (b->>'richtig')::boolean, true), 'loesung', schule.loesung_sicht(a), 'loesungsweg', a.loesungsweg,
      'erster_versuch', not exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id and v.client_id <> v_cid),
      'sterne', coalesce((select s.menge from schule.sterne s where s.lernender_id = p_lernender and s.grund = 'bonus' and s.bezug = 'aufgabe:' || a.id
                          and exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.client_id = v_cid and v.richtig and coalesce(v.versuch_nr, 1) = 1)), 0),
      'knobel_sterne', (select count(*) from schule.sterne s where s.lernender_id = p_lernender and s.grund = 'bonus')));
  end if;
  if a.pool = 'expedition' then
    return jsonb_strip_nulls(jsonb_build_object('ok', true, 'format_ok', true, 'richtig', v_ri, 'grund', b->>'grund', 'verletzt', b->>'verletzt', 'hinweis', b->>'hinweis', 'regelbezug', schule.regelbezug_antwort(a, p_daten->'antwort', (b->>'richtig')::boolean, true), 'loesung', schule.loesung_sicht(a), 'loesungsweg', a.loesungsweg,
      'expedition', jsonb_build_object('id', a.expedition_id, 'teil', a.teil, 'erledigt', true,
        'geschafft', not exists (select 1 from schule.aufgabe t where t.expedition_id = a.expedition_id and t.freigegeben and not schule.expedition_teil_erledigt(p_lernender, t.id)),
        'sterne', coalesce((select s.menge from schule.sterne s where s.lernender_id = p_lernender and s.grund = 'expedition' and s.bezug = 'expedition:' || a.expedition_id), 0))));
  end if;
  if v_misch then
    return jsonb_strip_nulls(jsonb_build_object('ok', true, 'format_ok', true, 'richtig', v_ri, 'grund', b->>'grund', 'verletzt', b->>'verletzt', 'hinweis', b->>'hinweis', 'regelbezug', schule.regelbezug_antwort(a, p_daten->'antwort', (b->>'richtig')::boolean, true), 'loesung', schule.loesung_sicht(a), 'loesungsweg', a.loesungsweg,
      'misch', jsonb_build_object('lernziel', a.variante_gruppe, 'einheit_id', a.einheit_id,
        'etappe', (select et->>'titel' from schule.einheit e, jsonb_array_elements(e.inhalt->'etappen') et where e.id = a.einheit_id and et->>'lernziel' = a.variante_gruppe limit 1),
        'stadt', (select b2.stadt from schule.einheit e join schule.block b2 on b2.id = e.block_id where e.id = a.einheit_id),
        'ok', v_ri and v_hilfe = 0 and coalesce(v_anlauf, 1) = 1)));
  end if;
  return jsonb_strip_nulls(jsonb_build_object('ok', true, 'format_ok', true, 'richtig', v_ri, 'grund', b->>'grund', 'verletzt', b->>'verletzt', 'hinweis', b->>'hinweis', 'regelbezug', schule.regelbezug_antwort(a, p_daten->'antwort', (b->>'richtig')::boolean, true), 'loesung', schule.loesung_sicht(a), 'loesungsweg', a.loesungsweg,
    'landung', (select k.landung || jsonb_build_object('kann', (select x.kann from schule.einheit e join schule.etappe_text x on x.thema_id = e.thema_id and x.lernziel = k.lernziel where e.id = k.einheit_id))
                  from schule.karte_stand k where k.lernender_id = p_lernender and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe
                   and k.sitzt and k.sitzt_am = now() and k.wdh_stufe = 0 and k.landung is not null), -- AB-S
    'karte', (select jsonb_build_object('serie', k.serie, 'ziel', schule.karte_ziel(k.einheit_id, k.lernziel), 'sitzt', k.sitzt, 'schwer_ok', k.schwer_ok, 'anwenden_noetig', schule.karte_anwenden_pflicht(k, k.einheit_id, k.lernziel), 'anwenden_ok', schule.karte_anwenden_ok(k),
                'bearbeitungen', schule.karte_bearbeitungen(k.lernender_id, k.einheit_id, k.lernziel), 'schwer_noetig', schule.karte_schwer_noetig(k.einheit_id, k.lernziel),
                'neu_sitzt', k.sitzt and k.sitzt_am >= now() - interval '5 seconds' and k.wdh_stufe = 0, 'wdh_stufe', k.wdh_stufe,
                'eigene_loesungen', k.eigene_loesungen, 'folge', k.folge, 'folge_ziel', least(3, schule.karte_ziel(k.einheit_id, k.lernziel)),
                'typen_anzahl', coalesce(array_length(k.typen, 1), 0), 'typen_noetig', schule.karte_typen_noetig(k.einheit_id, k.lernziel),
                'fehler_folge', k.fehler_folge, 'stufe_senkung', k.stufe_senkung, 'sicher', schule.karte_sicher(k),
                'fertig', schule.etappe_fertig(k, (select s.status from schule.lernziel_stand s where s.lernender_id = k.lernender_id and s.einheit_id = k.einheit_id and s.lernziel = k.lernziel)),
                'neu_gezaehlt', v_ri and v_hilfe = 0 and coalesce(v_anlauf, 1) = 1 and k.gezaehlt ? a.id::text
                  and not exists (select 1 from schule.versuch v2 where v2.lernender_id = p_lernender and v2.aufgabe_id = a.id and v2.client_id <> v_cid and v2.testsitzung_id is null
                                   and v2.richtig and coalesce(v2.hilfe, 0) = 0 and coalesce(v2.anlauf, 1) = 1 and not coalesce(v2.misch, false)), 'flug_nachtest', schule.flug_nachtest(k.lernender_id, k.einheit_id), 'heute_selbst', schule.heute_selbst(p_lernender), 'heute_tag', schule.heute_tag(p_lernender), 'heute_bis', schule.heute_bis(p_lernender),
                'gezaehlt', coalesce((select jsonb_agg(x::bigint) from jsonb_object_keys(k.gezaehlt) x), '[]'::jsonb))
              from schule.karte_stand k where k.lernender_id = p_lernender and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe), 'bearbeitungen', schule.karte_bearbeitungen(p_lernender, a.einheit_id, a.variante_gruppe)));
end $function$
