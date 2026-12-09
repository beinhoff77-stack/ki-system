CREATE OR REPLACE FUNCTION schule.uebung_pruefen_wd(p_l bigint, p_daten jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_r jsonb; v_w jsonb; v_lb jsonb; v_a schule.aufgabe; v_will boolean := coalesce((p_daten->>'misch')::boolean, false); v_gueltig boolean := false;
  v_gebucht bigint;
begin
  perform set_config('schule.misch_ausgang', '', true);
  if v_will then
    select * into v_a from schule.aufgabe where id = nullif(p_daten->>'aufgabe_id', '')::bigint;
    if v_a.id is not null then
      -- FP-S 3: Gültigkeit und Einlösen unter einer Sperre. Erst die Etappe (dieselbe Sperre wie jede Antwort auf diese Etappe in karte_buchen),
      -- dann die offene Ausgabe (höchstens eine je Kind und Aufgabe). Erst danach prüfen – mit dem Stand nach der Sperre.
      perform 1 from schule.karte_stand k where k.lernender_id = p_l and k.einheit_id = v_a.einheit_id and k.lernziel = v_a.variante_gruppe for update;
      perform 1 from schule.misch_ausgabe m where m.lernender_id = p_l and m.aufgabe_id = v_a.id and m.eingeloest_am is null for update;
      perform set_config('schule.misch_entscheid', '', true);
      v_gueltig := schule.misch_gueltig(p_l, v_a, p_daten);
    end if;
  end if;
  -- FP-S 2: einmal entschieden – misch_gueltig in uebung_pruefen_intern übernimmt dieses Ergebnis
  perform set_config('schule.misch_entscheid', case when v_will and v_a.id is not null then v_a.id || ':' || case when v_gueltig then 't' else 'f' end else '' end, true);
  perform set_config('schule.aufruf_sterne', '0', true);   -- FP-S 2: Sterne dieses Aufrufs (Trigger sterne_aufruf_zaehlen)
  perform set_config('schule.wdh_ergebnis', '', true);
  perform set_config('schule.landung_ergebnis', '', true);
  perform set_config('schule.kein_wdh', case when v_will and not v_gueltig then '1' else '' end, true);
  v_r := schule.uebung_pruefen_intern(p_l, p_daten);
  perform set_config('schule.kein_wdh', '', true);
  perform set_config('schule.misch_entscheid', '', true);
  -- FP-S 3: tatsächlicher Ausgang – gültig nur, wenn misch_buchen die Ausgabe wirklich eingelöst und als Mischkarte gebucht hat
  if v_gueltig and coalesce(current_setting('schule.misch_ausgang', true), '') <> v_a.id || ':t' then v_gueltig := false; end if;
  perform set_config('schule.misch_ausgang', '', true);
  v_gebucht := coalesce(nullif(current_setting('schule.aufruf_sterne', true), ''), '0')::bigint;   -- nur die in diesem Aufruf eingefügten Buchungen
  perform set_config('schule.aufruf_sterne', '', true);
  v_w := nullif(current_setting('schule.wdh_ergebnis', true), '')::jsonb;
  v_lb := nullif(current_setting('schule.landung_ergebnis', true), '')::jsonb;
  perform set_config('schule.wdh_ergebnis', '', true);
  perform set_config('schule.landung_ergebnis', '', true);
  if v_w is not null then
    v_r := v_r || jsonb_build_object('wiederholung', jsonb_strip_nulls(jsonb_build_object('bestanden', v_w->'bestanden', 'sterne', v_w->'sterne',
                                       'stufe_neu', v_w->'stufe_neu', 'naechste_in', v_w->'naechste_in', 'mit_hilfe', v_w->'mit_hilfe')))
               || case when v_w ? 'abgelegt' then jsonb_build_object('abgelegt', v_w->'abgelegt') else '{}'::jsonb end;
  end if;
  if v_lb is not null then
    v_r := v_r || jsonb_build_object('landung', coalesce(v_r->'landung', '{}'::jsonb) || v_lb);   -- FP: Bonus zur Landungs-Einblendung
  end if;
  if v_will and coalesce((v_r->>'format_ok')::boolean, false) and not coalesce((v_r->>'nochmal')::boolean, false) and not coalesce((v_r->>'wiederholt')::boolean, false) then
    v_r := v_r || jsonb_build_object('misch', coalesce(v_r->'misch', '{}'::jsonb) || jsonb_build_object('gueltig', v_gueltig, 'sterne', v_gebucht));
  end if;
  if coalesce((v_r->>'format_ok')::boolean, false) and not coalesce((v_r->>'wiederholt')::boolean, false) then
    v_r := v_r || jsonb_build_object('sterne', v_gebucht);                                          -- FP/FP-S 2: in diesem Aufruf tatsächlich gebucht
  end if;
  return v_r;
end $function$;
