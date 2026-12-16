CREATE OR REPLACE FUNCTION schule.cockpit_besprochen_setzen(p_l bigint, p_b bigint, p_e bigint, p_lz text, p_zurueck boolean, p_von text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
declare v_b schule.cockpit_besprechung; v_x schule.cockpit_besprechung_etappe; v_nach timestamptz; v_stufe smallint; v_abgelegt boolean; v_fa bigint[];
  v_zeit timestamptz;
begin
  -- Gegenprüfungen 1372/1374: Tabellensperre SHARE auf schule.versuch (wartet auf alle laufenden Antwort-Transaktionen, hält neue bis zum Ende dieser
  -- Aktion an; höchstens 3 s, sonst Abbruch „bitte erneut versuchen“), danach die Zeit. Jede Antwort hat damit eine Ereigniszeit eindeutig vor oder nach
  -- „Besprochen“/„Zurücknehmen“. Die Antwortwege bekommen keine neue Sperre und keine neue Sperrfolge.
  perform set_config('lock_timeout', '3s', true);
  lock table schule.versuch in share mode;
  v_zeit := clock_timestamp();
  select * into v_b from schule.cockpit_besprechung b where b.id = p_b and b.lernender_id = p_l;
  if v_b.id is null then raise exception 'Besprechung nicht gefunden' using errcode = 'P0001'; end if;
  select * into v_x from schule.cockpit_besprechung_etappe x where x.besprechung_id = p_b and x.einheit_id = p_e and x.lernziel = p_lz and x.entfernt_am is null;
  if v_x.id is null then raise exception 'Etappe ist nicht in dieser Besprechung' using errcode = 'P0001'; end if;
  if p_zurueck then
    -- Zurücknehmen: nur in der zuletzt angelegten Besprechung des Kindes und nur, solange das Kind in der Etappe seither nichts beantwortet hat
    if v_x.besprochen_am is null then return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'nicht besprochen'); end if;
    if v_b.id <> (select max(b.id) from schule.cockpit_besprechung b where b.lernender_id = p_l and b.aufgeloest_am is null) then   -- COCKPIT-S4
      raise exception 'Zurücknehmen nur in der zuletzt angelegten Besprechung' using errcode = 'P0001'; end if;
    if schule.cockpit_np_seither(p_l, p_e, p_lz, v_x.besprochen_am) then
      raise exception 'Nachprüfung läuft schon – das Kind hat in der Etappe seither geantwortet' using errcode = 'P0001'; end if;
    update schule.cockpit_besprechung_etappe set besprochen_am = null, besprochen_von = null, zurueck_am = v_zeit, fehler_aufgaben = '{}' where id = v_x.id;
    update schule.cockpit_besprechung set abgelegt_am = null where id = v_b.id and abgelegt_am is not null;
    return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', true, 'besprechung_id', v_b.id, 'offen', true);
  end if;
  if v_x.besprochen_am is not null then
    return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'schon besprochen', 'besprochen_am', v_x.besprochen_am); end if;
  -- Fehlerstufe neu (bis jetzt aufgelaufene Fehler); alle bisherigen Fehler der Etappe gelten ab jetzt als erledigt
  select max(y.besprochen_am) into v_nach from schule.cockpit_besprechung_etappe y
   where y.lernender_id = p_l and y.einheit_id = p_e and y.lernziel = p_lz and y.besprochen_am is not null and y.entfernt_am is null;
  select coalesce(max(f.stufe), v_x.stufe)::smallint, coalesce(array_agg(f.aufgabe_id order by f.aufgabe_id), '{}') into v_stufe, v_fa
    from schule.cockpit_fehler_aufgaben(p_l, p_e, p_lz, v_nach, null) f;
  -- die Fehler-Aufgaben dieser Besprechung werden festgehalten: sie zählen nicht als Nachprüfung und kommen nicht als Nachprüfungskarte
  update schule.cockpit_besprechung_etappe set besprochen_am = v_zeit, besprochen_von = p_von, stufe = greatest(v_stufe, v_x.stufe), fehler_aufgaben = v_fa
   where id = v_x.id;
  v_abgelegt := coalesce(schule.cockpit_besprechung_ablegen(v_b.id), false);
  return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', true, 'besprechung_id', v_b.id, 'besprochen_am', v_zeit, 'abgelegt', v_abgelegt);
end $function$
