CREATE OR REPLACE FUNCTION schule.etappe_heute_beantwortet(p_l bigint, p_e bigint, p_lz text)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select exists (select 1 from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id
                  where v.lernender_id = p_l and a.einheit_id = p_e and a.variante_gruppe = p_lz and schule.lern_datum(p_l, v.am) = schule.heute_tag(p_l));
$function$;
