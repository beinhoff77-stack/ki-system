CREATE OR REPLACE FUNCTION schule.karte_landet(k schule.karte_stand)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce(k.eigene_loesungen, 0) >= schule.karte_ziel(k.einheit_id, k.lernziel)
     and coalesce(array_length(k.typen, 1), 0) >= schule.karte_typen_noetig(k.einheit_id, k.lernziel)
     and (coalesce(k.schwer_ok, false) or not schule.karte_schwer_noetig(k.einheit_id, k.lernziel))
     and coalesce(k.folge, 0) >= least(3, schule.karte_ziel(k.einheit_id, k.lernziel))
     and (schule.karte_anwenden_ok(k) or not schule.karte_anwenden_pflicht(k, k.einheit_id, k.lernziel))
     and case when schule.karte_verstehen_pflicht(k, k.lernender_id, k.einheit_id, k.lernziel) then schule.karte_verstehen_ok(k) else true end /* VTEST-S: ok erst nach der Pflicht */; -- FT-S Regel 6
$function$;
