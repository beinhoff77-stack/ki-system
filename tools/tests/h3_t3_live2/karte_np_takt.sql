CREATE OR REPLACE FUNCTION schule.karte_np_takt()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_zu boolean := new.sitzt is distinct from old.sitzt;
begin
  if coalesce(current_setting('schule.np_frage', true), '') = old.einheit_id || '/' || old.lernziel and old.sitzt and (new.richtig > old.richtig or new.falsch > old.falsch) and not coalesce(schule.karte_faellig(old), false) then
    new.sitzt := old.sitzt; new.sitzt_am := old.sitzt_am; new.wdh_stufe := old.wdh_stufe; new.faellig_am := old.faellig_am; new.wdh_ab := old.wdh_ab; new.wdh_lerntage := old.wdh_lerntage;
    new.wdh_fehler := old.wdh_fehler; new.geoeffnet_am := old.geoeffnet_am; new.wdh_erlass := old.wdh_erlass; new.wdh_sprung := old.wdh_sprung;   -- NP-Frage auf nicht fälliger Etappe: Takt unverändert
    if v_zu then   -- Wiederöffnen (2. Fehler) hat beide genullt: auf den Stand nach der Buchung ohne Wiederöffnen
      new.folge := case when old.gesetzt_am is null then old.folge else 0 end; new.fehler_folge := case when old.gesetzt_am is null then old.fehler_folge else old.fehler_folge + (new.falsch - old.falsch) end;
    end if;
  end if;
  return new;
end $function$
