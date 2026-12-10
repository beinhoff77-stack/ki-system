CREATE OR REPLACE FUNCTION schule.karte_wdh_zaehler()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_b text; v_art text; v_alt jsonb;
begin
  -- WDH-R2: nur zählen, nie etwas verhindern. Gezählt wird eine Antwort auf eine FÄLLIGE gelandete Etappe (wie karte_wdh_ereignis: „Wiederholung“),
  -- ausgenommen Mischkarten ohne gültige Ausgabe (schule.kein_wdh). Wiederholung A–E = wdh_stufe 0–4 zum Zeitpunkt der Antwort.
  if (new.richtig <= old.richtig and new.falsch <= old.falsch) or not old.sitzt then return new; end if;
  if schule.wd_regel('wdh_fragen_zaehlen', 1) <> 1 then return new; end if;
  if coalesce(current_setting('schule.kein_wdh', true), '') = '1' then return new; end if;
  if old.wdh_stufe is null or old.wdh_stufe not between 0 and 4 then return new; end if;
  begin
    if not coalesce(schule.karte_faellig(old), false) then return new; end if;
    v_b := chr(65 + old.wdh_stufe);
    v_art := case when new.falsch > old.falsch then 'falsch'
                  when coalesce(nullif(current_setting('schule.antwort_hilfe', true), ''), '0')::int > 0 then 'tipp' else 'richtig' end;
    v_alt := coalesce(new.wdh_fragen, '{}'::jsonb);
    new.wdh_fragen := jsonb_set(v_alt, array[v_b], coalesce(v_alt->v_b, '{}'::jsonb)
                                 || jsonb_build_object(v_art, coalesce((v_alt->v_b->>v_art)::int, 0) + 1), true);
  exception when others then
    null;   -- ein Fehler im Zähler darf keine Antwort verhindern
  end;
  return new;
end
$function$;
