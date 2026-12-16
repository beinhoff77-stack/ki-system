CREATE OR REPLACE FUNCTION schule.cockpit_beobachten_setzen(p_l bigint, p_e bigint, p_lz text, p_zurueck boolean, p_von text, p_anfrage text, p_beob_id bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_alt schule.cockpit_beobachten; v_neu schule.cockpit_beobachten; v_w schule.cockpit_beobachten;
begin
  if p_e is null or coalesce(p_lz, '') = '' then raise exception 'einheit_id und lernziel nötig' using errcode = 'P0001'; end if;
  if coalesce(p_anfrage, '') !~ '^[A-Za-z0-9_.:-]{8,100}$' then raise exception 'anfrage_id: 8–100 Zeichen (Buchstaben, Ziffern, _ . : -)' using errcode = 'P0001'; end if;
  if p_zurueck and p_beob_id is null then raise exception 'beobachten_id nötig (welcher Vermerk zurückgeholt wird)' using errcode = 'P0001'; end if;
  if not exists (select 1 from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) q where e.id = p_e and q->>'lernziel' = p_lz) then
    raise exception 'Etappe nicht gefunden' using errcode = 'P0001'; end if;
  -- Aufrufe für dasselbe Kind nacheinander (Anfrage-ID und „höchstens ein gültiger Vermerk je Etappe“)
  perform pg_advisory_xact_lock(hashtext('schule.cockpit_beobachten'), p_l::int);
  -- Gegenprüfung 1357: dieselbe Anfrage (anfrage_id) noch einmal -> dieselbe Antwort, nichts geändert
  select * into v_w from schule.cockpit_beobachten x where x.lernender_id = p_l and x.anfrage_id = p_anfrage;
  if v_w.id is not null then
    if p_zurueck or v_w.einheit_id <> p_e or v_w.lernziel <> p_lz then
      raise exception 'anfrage_id schon für eine andere Anfrage verwendet' using errcode = 'P0001'; end if;
    return jsonb_build_object('ok', true, 'stand', 1, 'geaendert', false, 'wiederholt', true, 'beobachten_id', v_w.id, 'am', v_w.am, 'aktiv', v_w.zurueck_am is null);
  end if;
  select * into v_w from schule.cockpit_beobachten x where x.lernender_id = p_l and x.zurueck_anfrage_id = p_anfrage;
  if v_w.id is not null then
    if not p_zurueck or v_w.id <> p_beob_id then raise exception 'anfrage_id schon für eine andere Anfrage verwendet' using errcode = 'P0001'; end if;
    return jsonb_build_object('ok', true, 'stand', 1, 'geaendert', false, 'wiederholt', true, 'beobachten_id', v_w.id);
  end if;
  select * into v_alt from schule.cockpit_beobachten x where x.lernender_id = p_l and x.einheit_id = p_e and x.lernziel = p_lz and x.zurueck_am is null;
  if p_zurueck then   -- Zurückholen: nur den Vermerk, den die Seite kennt (beobachten_id); ein inzwischen neuerer bleibt
    if v_alt.id is null then return jsonb_build_object('ok', true, 'stand', 1, 'geaendert', false, 'grund', 'nicht beobachtet'); end if;
    if v_alt.id <> p_beob_id then
      return jsonb_build_object('ok', true, 'stand', 1, 'geaendert', false, 'grund', 'neuerer Vermerk', 'beobachten_id', v_alt.id, 'am', v_alt.am); end if;
    update schule.cockpit_beobachten set zurueck_am = now(), zurueck_von = p_von, zurueck_anfrage_id = p_anfrage where id = v_alt.id;
    return jsonb_build_object('ok', true, 'stand', 1, 'geaendert', true, 'beobachten_id', v_alt.id);
  end if;
  -- Beobachten (neue Anfrage): ein vorhandener Vermerk wird ersetzt (neuer Zeitpunkt: erst Fehler danach holen die Etappe wieder nach oben)
  if v_alt.id is not null then update schule.cockpit_beobachten set zurueck_am = now(), zurueck_von = 'ersetzt' where id = v_alt.id; end if;
  insert into schule.cockpit_beobachten (lernender_id, einheit_id, lernziel, von, anfrage_id) values (p_l, p_e, p_lz, p_von, p_anfrage) returning * into v_neu;
  return jsonb_build_object('ok', true, 'stand', 1, 'geaendert', true, 'beobachten_id', v_neu.id, 'am', v_neu.am, 'ersetzt_id', v_alt.id);
end $function$
