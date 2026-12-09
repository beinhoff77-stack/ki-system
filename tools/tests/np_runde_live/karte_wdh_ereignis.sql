CREATE OR REPLACE FUNCTION schule.karte_wdh_ereignis()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_bestanden boolean; v_sterne int := 0; v_beginn text; v_abgelegt jsonb; v_erg jsonb; v_tag date;
  v_erst boolean := false; v_erl int; v_erl_sterne int; -- WD-6
  v_hilfe boolean := coalesce(nullif(current_setting('schule.antwort_hilfe', true), ''), '0')::int > 0;
  v_nur_selbst boolean := coalesce((select (r.wert #>> '{}')::boolean from schule.regel r where r.schluessel = 'wdh_nur_selbst'), true);
begin
  -- WD-6: neue Landung, Wiederöffnen oder Rücknahme -> Erlass-Vermerk und Sprung-Zähler beginnen neu
  if new.sitzt is distinct from old.sitzt or new.sitzt_am is distinct from old.sitzt_am then new.wdh_erlass := null; new.wdh_sprung := 0; end if;
  -- Rückfall nach dem Ablegen: kommt eine abgelegte Etappe wieder in den Takt (Fehler beim Üben, falsche Mischkarte, Nachtest), dann mit Stufe 2 am nächsten Lerntag
  if old.sitzt and new.sitzt and old.wdh_ab is null and old.faellig_am is null and old.wdh_lerntage is null and new.wdh_ab is not null
     and exists (select 1 from schule.abgelegt g where g.lernender_id = new.lernender_id and g.bezug = 'etappe:' || new.einheit_id || ':' || new.lernziel) then
    new.wdh_stufe := 2; new.wdh_lerntage := 1; new.faellig_am := new.wdh_ab + interval '1 day';
  end if;
  if new.richtig <= old.richtig and new.falsch <= old.falsch then return new; end if;   -- keine Antwort
  -- WD-2: Antwort auf eine Etappe der heutigen Runde → bearbeitet (richtig oder falsch)
  v_tag := schule.heute_tag(new.lernender_id);
  update schule.wdh_runde_etappe set bearbeitet_am = now()
   where lernender_id = new.lernender_id and tag = v_tag and einheit_id = new.einheit_id and lernziel = new.lernziel and bearbeitet_am is null;
  if found then perform schule.wdh_runde_pruefen(new.lernender_id, v_tag); end if;
  if not old.sitzt or not schule.karte_faellig(old) then return new; end if;               -- keine Wiederholung
  -- WD-S 3: Mischkarte ohne gültige Ausgabe – nicht als Wiederholung buchen (Takt bleibt wie vorher)
  if coalesce(current_setting('schule.kein_wdh', true), '') = '1' then
    new.wdh_stufe := old.wdh_stufe; new.faellig_am := old.faellig_am; new.wdh_ab := old.wdh_ab; new.wdh_lerntage := old.wdh_lerntage;
    new.wdh_fehler := old.wdh_fehler; new.sitzt := old.sitzt; new.geoeffnet_am := old.geoeffnet_am;
    return new;
  end if;
  -- WD-6: erste fällige Wiederholung seit der Landung (noch kein Vermerk) – egal ob Check-in, Mischkarte oder Flugtest; Ausgang wird vermerkt
  --       (falsch, mit Tipp oder 2. Versuch = nicht bestanden: kein Erlass). Ein Flugtest-Sprung einer NICHT fälligen Etappe zählt nicht als erste Wiederholung.
  v_erst := old.wdh_erlass is null and old.sitzt_am is not null;
  if v_erst then
    new.wdh_erlass := jsonb_build_object('erlassen', 0, 'bestanden', false, 'art', old.landung_art, 'am', now(),
      'weg', case when coalesce(current_setting('schule.wdh_weg', true), '') = 'test' then 'test'
                  when new.misch_ok_am is distinct from old.misch_ok_am or coalesce(current_setting('schule.misch_ausgang', true), '') like '%:t' then 'misch'
                  else 'checkin' end);
  end if;
  -- WD-S 3/4: richtig mit Tipp oder im zweiten Versuch – kein Fortschritt, kein Fehler, keine Sterne, am nächsten Lerntag wieder
  if new.richtig > old.richtig and v_hilfe and v_nur_selbst then
    new.wdh_stufe := old.wdh_stufe; new.wdh_fehler := old.wdh_fehler; new.sitzt := old.sitzt;
    new.wdh_ab := now(); new.wdh_lerntage := 1; new.faellig_am := now() + interval '1 day';
    perform set_config('schule.wdh_ergebnis', jsonb_build_object('bestanden', false, 'sterne', 0, 'stufe_neu', new.wdh_stufe, 'naechste_in', 1,
                                                                  'einheit_id', new.einheit_id, 'lernziel', new.lernziel, 'mit_hilfe', true)::text, true);
    perform set_config('schule.wdh_karte', new.einheit_id || '/' || new.lernziel, true);  -- WD-S 4: mit Hilfe 0 Sterne (auch keine Übungssterne)
    return new;
  end if;
  v_bestanden := new.richtig > old.richtig and new.sitzt and new.wdh_fehler = 0 and new.wdh_ab is distinct from old.wdh_ab
                 and new.wdh_stufe = least(old.wdh_stufe + 1, 4);
  if v_bestanden then
    v_beginn := coalesce(extract(epoch from coalesce(old.wdh_ab, old.faellig_am))::bigint::text, 'x');
    insert into schule.sterne (lernender_id, menge, grund, bezug)
    values (new.lernender_id, schule.wd_regel('sterne_wdh_richtig', 10), 'wdh', 'wdh:' || new.einheit_id || ':' || new.lernziel || ':' || v_beginn)
    on conflict do nothing returning menge into v_sterne;
    perform set_config('schule.wdh_karte', new.einheit_id || '/' || new.lernziel, true);  -- sterne_aus_versuch: für diesen Versuch keine 'uebung'-Sterne
    -- WD-6 Erlass: erste fällige Wiederholung bestanden nach direkter (wdh_erlass_direkt, 2) bzw. sauberer (wdh_erlass_sauber, 1) EIGENER Landung –
    --   nicht „wieder gelandet“, nicht gesetzt, ohne Landungsart nie. Obergrenze: übersprungene Wiederholungen je Landung (wdh_sprung) höchstens wdh_spruenge_max;
    --   die Stufe springt, Abstand nach dem Takt der neuen Stufe ab heute. Erlassene Wiederholungen: Sterne gutschreiben, wenn wdh_erlass_sterne = 1.
    if v_erst then
      new.wdh_erlass := new.wdh_erlass || jsonb_build_object('bestanden', true);
      v_erl := case when old.gesetzt_am is null and old.wdh_gesetzt_am is null and not coalesce((old.landung->>'wieder_gelandet')::boolean, false)
                         and (old.landung->>'am')::timestamptz is not distinct from old.sitzt_am
                    then case old.landung_art when 'direkt' then schule.wd_regel('wdh_erlass_direkt', 2) when 'sauber' then schule.wd_regel('wdh_erlass_sauber', 1) end end;
      v_erl := least(greatest(coalesce(v_erl, 0), 0), greatest(schule.wd_regel('wdh_spruenge_max', 2) - coalesce(old.wdh_sprung, 0), 0), 4 - new.wdh_stufe);
      if v_erl > 0 then
        new.wdh_stufe := new.wdh_stufe + v_erl; new.wdh_lerntage := (array[1, 3, 7, 14, 30])[new.wdh_stufe + 1];
        new.faellig_am := new.wdh_ab + new.wdh_lerntage * interval '1 day'; new.wdh_sprung := coalesce(old.wdh_sprung, 0) + v_erl;
        new.wdh_erlass := new.wdh_erlass || jsonb_build_object('erlassen', v_erl);
        if schule.wd_regel('wdh_erlass_sterne', 1) = 1 then
          insert into schule.sterne (lernender_id, menge, grund, bezug)
          values (new.lernender_id, schule.wd_regel('sterne_wdh_richtig', 10) * v_erl, 'wdh', 'wdh_erlass:' || new.einheit_id || ':' || new.lernziel || ':' || v_beginn)
          on conflict do nothing returning menge into v_erl_sterne;
          v_sterne := coalesce(v_sterne, 0) + coalesce(v_erl_sterne, 0);
          new.wdh_erlass := new.wdh_erlass || jsonb_build_object('sterne', coalesce(v_erl_sterne, 0));
        end if;
      else v_erl := null; end if;
    end if;
    if old.wdh_stufe >= 4 then                                                             -- fünfte Wiederholung (30 Lerntage) bestanden: abgelegt
      new.faellig_am := null; new.wdh_ab := null; new.wdh_lerntage := null;
      v_abgelegt := schule.wdh_ablegen(new.lernender_id, new.einheit_id, new.lernziel);
    end if;
  end if;
  v_erg := jsonb_strip_nulls(jsonb_build_object('bestanden', v_bestanden, 'sterne', coalesce(v_sterne, 0), 'stufe_neu', new.wdh_stufe,
             'naechste_in', case when new.sitzt then new.wdh_lerntage end, 'einheit_id', new.einheit_id, 'lernziel', new.lernziel, 'abgelegt', v_abgelegt, 'erlassen', v_erl));
  perform set_config('schule.wdh_ergebnis', v_erg::text, true);
  return new;
end $function$;
