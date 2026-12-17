CREATE OR REPLACE FUNCTION schule.lernziel_rueckfall()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
begin
  if new.status = 'fehler' and old.status is distinct from 'fehler'
     and exists (select 1 from schule.abgelegt g where g.lernender_id = new.lernender_id and g.bezug = 'etappe:' || new.einheit_id || ':' || new.lernziel) then
    update schule.karte_stand set wdh_ab = now(), wdh_lerntage = 1, faellig_am = now() + interval '1 day'
     where lernender_id = new.lernender_id and einheit_id = new.einheit_id and lernziel = new.lernziel
       and sitzt and wdh_ab is null and faellig_am is null and wdh_lerntage is null;
  end if;
  return new;
end $function$
