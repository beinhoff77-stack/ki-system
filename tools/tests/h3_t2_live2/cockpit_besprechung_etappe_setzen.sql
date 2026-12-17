CREATE OR REPLACE FUNCTION schule.cockpit_besprechung_etappe_setzen(p_l bigint, p_e bigint, p_lz text, p_entfernen boolean, p_von text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
declare v_b schule.cockpit_besprechung; v_x schule.cockpit_besprechung_etappe; v_nach timestamptz; v_stufe smallint; v_fa bigint[]; v_neu record;
  v_rest int; v_abg boolean := false; v_aufg boolean := false;   -- COCKPIT-S4
begin
  if p_e is null or coalesce(p_lz, '') = '' then raise exception 'einheit_id und lernziel nötig' using errcode = 'P0001'; end if;
  if not exists (select 1 from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) q where e.id = p_e and q->>'lernziel' = p_lz) then
    raise exception 'Etappe nicht gefunden' using errcode = 'P0001'; end if;
  select * into v_b from schule.cockpit_besprechung b where b.lernender_id = p_l and b.abgelegt_am is null;
  if p_entfernen then
    if v_b.id is null then return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'keine offene Besprechung', 'besprechung_offen', false,
                                                     'rest', 0, 'abgelegt', false, 'aufgeloest', false); end if;
    select * into v_x from schule.cockpit_besprechung_etappe x where x.besprechung_id = v_b.id and x.einheit_id = p_e and x.lernziel = p_lz and x.entfernt_am is null;
    if v_x.id is null then return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'nicht in der Besprechung', 'besprechung_id', v_b.id,
      'besprechung_offen', true, 'abgelegt', false, 'aufgeloest', false,
      'rest', (select count(*)::int from schule.cockpit_besprechung_etappe y where y.besprechung_id = v_b.id and y.entfernt_am is null)); end if;
    if v_x.besprochen_am is not null then raise exception 'Etappe ist schon besprochen – erst zurücknehmen' using errcode = 'P0001'; end if;
    update schule.cockpit_besprechung_etappe set entfernt_am = clock_timestamp() where id = v_x.id;
    -- COCKPIT-S4: letzte Etappe heraus -> die leere Besprechung wird geschlossen und als „leer aufgelöst“ gekennzeichnet (keine frühere, keine Grundlage);
    -- sonst wie bisher ablegen, wenn alle übrigen besprochen sind
    v_rest := (select count(*)::int from schule.cockpit_besprechung_etappe y where y.besprechung_id = v_b.id and y.entfernt_am is null);
    if v_rest = 0 then
      update schule.cockpit_besprechung set abgelegt_am = clock_timestamp(), aufgeloest_am = clock_timestamp() where id = v_b.id and abgelegt_am is null;
      v_aufg := true;
    else
      v_abg := coalesce(schule.cockpit_besprechung_ablegen(v_b.id), false);
    end if;
    return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', true, 'besprechung_id', v_b.id, 'rest', v_rest, 'abgelegt', v_abg, 'aufgeloest', v_aufg,
                              'besprechung_offen', not (v_abg or v_aufg));
  end if;
  if v_b.id is null then
    insert into schule.cockpit_besprechung (lernender_id, von) values (p_l, p_von) returning * into v_b;
  end if;
  if exists (select 1 from schule.cockpit_besprechung_etappe x where x.besprechung_id = v_b.id and x.einheit_id = p_e and x.lernziel = p_lz and x.entfernt_am is null) then
    return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'schon in der Besprechung', 'besprechung_id', v_b.id, 'besprechung_offen', true,
      'abgelegt', false, 'aufgeloest', false,
      'rest', (select count(*)::int from schule.cockpit_besprechung_etappe y where y.besprechung_id = v_b.id and y.entfernt_am is null));
  end if;
  -- Fehlerstufe und Fehler-Aufgaben seit dem letzten früheren „Besprochen“ dieser Etappe; Neue Aufgabe (nur gezeigt, gespeichert wird welche)
  select max(y.besprochen_am) into v_nach from schule.cockpit_besprechung_etappe y
   where y.lernender_id = p_l and y.einheit_id = p_e and y.lernziel = p_lz and y.besprochen_am is not null and y.entfernt_am is null;
  select coalesce(max(f.stufe), 2)::smallint, coalesce(array_agg(f.aufgabe_id), '{}') into v_stufe, v_fa
    from schule.cockpit_fehler_aufgaben(p_l, p_e, p_lz, v_nach, null) f;
  select * into v_neu from schule.cockpit_neue_aufgabe(p_l, p_e, p_lz, v_stufe, v_fa);
  insert into schule.cockpit_besprechung_etappe (besprechung_id, lernender_id, einheit_id, lernziel, hinzugefuegt_von, stufe, neue_aufgabe_id, neue_gesehen_am)
  values (v_b.id, p_l, p_e, p_lz, p_von, v_stufe, v_neu.aufgabe_id, v_neu.gesehen_am) returning * into v_x;
  return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', true, 'besprechung_id', v_b.id, 'etappe_id', v_x.id, 'besprechung_offen', true,
    'abgelegt', false, 'aufgeloest', false,
    'rest', (select count(*)::int from schule.cockpit_besprechung_etappe y where y.besprechung_id = v_b.id and y.entfernt_am is null));
end $function$
