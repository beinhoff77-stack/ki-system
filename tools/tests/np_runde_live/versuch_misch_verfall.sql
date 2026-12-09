CREATE OR REPLACE FUNCTION schule.versuch_misch_verfall()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
begin
  if not coalesce(new.misch, false)
     and exists (select 1 from schule.misch_ausgabe m where m.lernender_id = new.lernender_id and m.aufgabe_id = new.aufgabe_id
                   and m.eingeloest_am is null and m.verfallen_am is null) then
    -- FP-S 4: Sperrfolge wie im Mischpfad – erst die Etappe, dann die Ausgabe
    perform 1 from schule.karte_stand k join schule.aufgabe a on a.id = new.aufgabe_id
     where k.lernender_id = new.lernender_id and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe for update of k;
    update schule.misch_ausgabe set verfallen_am = now()
     where lernender_id = new.lernender_id and aufgabe_id = new.aufgabe_id and eingeloest_am is null and verfallen_am is null;
  end if;
  return new;
end $function$;
