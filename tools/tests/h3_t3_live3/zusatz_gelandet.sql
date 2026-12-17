CREATE OR REPLACE FUNCTION schule.zusatz_gelandet(p_l bigint, p_e bigint)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select cardinality(schule.etappen_alle(p_e)) > 0
     and not exists (select 1 from unnest(schule.etappen_alle(p_e)) x
                      where not exists (select 1 from schule.karte_stand k where k.lernender_id = p_l and k.einheit_id = p_e and k.lernziel = x
                                                                            and k.sitzt and k.gesetzt_am is null));
$function$
