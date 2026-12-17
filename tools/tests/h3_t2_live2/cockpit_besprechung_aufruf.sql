CREATE OR REPLACE FUNCTION schule.cockpit_besprechung_aufruf(p_l bigint, p_daten jsonb, p_von text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
-- COCKPIT-S4: Aufnehmen/Entfernen über die Aktion schule_cockpit_besprechung_etappe (Eingaben prüft die api-Funktion; Sperre je Kind hält sie).
-- besprechung_id gesetzt und nicht die offene Besprechung -> nichts geändert, grund andere_besprechung. etappen [..] -> alle in DIESER Transaktion, je Etappe
-- in einer Untertransaktion (ein Fehler einer Etappe, z. B. „schon besprochen“, wird ihr Ergebnis und hält die übrigen nicht auf).
declare v_offen bigint; v_entf boolean := coalesce((p_daten->>'entfernen')::boolean, false); v_e jsonb; v_r jsonb; v_erg jsonb := '[]'::jsonb;
  n_g int := 0; n_u int := 0; n_f int := 0; v_letzte bigint; v_abg boolean := false; v_aufg boolean := false;
begin
  select b.id into v_offen from schule.cockpit_besprechung b where b.lernender_id = p_l and b.abgelegt_am is null;
  if p_daten ? 'besprechung_id' and v_offen is distinct from (p_daten->>'besprechung_id')::bigint then
    return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'andere_besprechung', 'besprechung_id', v_offen, 'besprechung_offen', v_offen is not null);
  end if;
  if not (p_daten ? 'etappen') then
    return schule.cockpit_besprechung_etappe_setzen(p_l, (p_daten->>'einheit_id')::bigint, p_daten->>'lernziel', v_entf, p_von);
  end if;
  for v_e in select q.e from jsonb_array_elements(p_daten->'etappen') with ordinality q(e, i) order by q.i loop
    begin
      v_r := schule.cockpit_besprechung_etappe_setzen(p_l, (v_e->>'einheit_id')::bigint, v_e->>'lernziel', v_entf, p_von);
    exception when sqlstate 'P0001' then
      v_r := jsonb_build_object('ok', false, 'geaendert', false, 'fehler', sqlerrm);
    end;
    if not (v_r->>'ok')::boolean then n_f := n_f + 1; elsif (v_r->>'geaendert')::boolean then n_g := n_g + 1; else n_u := n_u + 1; end if;
    v_letzte := coalesce((v_r->>'besprechung_id')::bigint, v_letzte);
    v_abg := v_abg or coalesce((v_r->>'abgelegt')::boolean, false); v_aufg := v_aufg or coalesce((v_r->>'aufgeloest')::boolean, false);
    v_erg := v_erg || jsonb_build_array(jsonb_build_object('einheit_id', (v_e->>'einheit_id')::bigint, 'lernziel', v_e->>'lernziel')
                                        || (v_r - 'stand' - 'rest' - 'besprechung_offen' - 'abgelegt' - 'aufgeloest'));
  end loop;
  select b.id into v_offen from schule.cockpit_besprechung b where b.lernender_id = p_l and b.abgelegt_am is null;
  return jsonb_build_object('ok', true, 'stand', 2, 'sammel', true, 'geaendert', n_g > 0, 'ergebnisse', v_erg,
    'anzahl', jsonb_array_length(p_daten->'etappen'), 'geaendert_anzahl', n_g, 'unveraendert_anzahl', n_u, 'fehler_anzahl', n_f,
    'besprechung_id', coalesce(v_offen, v_letzte), 'besprechung_offen', v_offen is not null, 'abgelegt', v_abg and v_offen is null, 'aufgeloest', v_aufg and v_offen is null,
    'rest', coalesce((select count(*)::int from schule.cockpit_besprechung_etappe y where y.besprechung_id = coalesce(v_offen, v_letzte) and y.entfernt_am is null), 0));
end $function$
