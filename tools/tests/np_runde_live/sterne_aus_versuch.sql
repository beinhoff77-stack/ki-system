CREATE OR REPLACE FUNCTION schule.sterne_aus_versuch()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_pool text;
declare v_wdh text := coalesce(current_setting('schule.wdh_karte', true), ''); -- WD-5: von karte_wdh_ereignis für diesen Versuch gesetzt
begin
  if v_wdh <> '' then perform set_config('schule.wdh_karte', '', true); end if;
  if new.richtig and new.testsitzung_id is null then
    select pool into v_pool from schule.aufgabe where id = new.aufgabe_id;
    if v_pool = 'bonus' then
      if coalesce(new.versuch_nr, 1) = 1 then
        insert into schule.sterne(lernender_id, menge, grund, bezug)
        values (new.lernender_id, schule.sterne_regel('sterne_bonus_richtig'), 'bonus', 'aufgabe:' || new.aufgabe_id)
        on conflict do nothing;
      end if;
    elsif (v_wdh <> '' and v_wdh = (select a.einheit_id || '/' || a.variante_gruppe from schule.aufgabe a where a.id = new.aufgabe_id))
       or (coalesce(new.misch, false) and coalesce(current_setting('schule.misch_ausgang', true), '') <> new.aufgabe_id || ':f' -- FP-S 3: Rückfall
           and (coalesce(new.hilfe, 0) > 0 or coalesce(new.anlauf, 1) = 2)) then -- WD-S 4: Mischkarte mit Hilfe 0 Sterne
      null; -- WD-5: bestandene Wiederholung – Sterne bucht die Wiederholung (grund 'wdh'), nicht doppelt
    else
      insert into schule.sterne(lernender_id, menge, grund, bezug)
      values (new.lernender_id, case when coalesce(new.hilfe, 0) = 0 and coalesce(new.anlauf, 1) = 1 then schule.sterne_regel('sterne_uebung_richtig')
                                     else schule.wd_regel('sterne_uebung_mit_hilfe', 5) end, 'uebung', 'aufgabe:' || new.aufgabe_id) -- FP: 10 selbst, sonst 5
      on conflict do nothing;
    end if;
  end if;
  return new;
end $function$;
