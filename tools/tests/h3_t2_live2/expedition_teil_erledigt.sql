CREATE OR REPLACE FUNCTION schule.expedition_teil_erledigt(p_lernender bigint, p_aufgabe bigint)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = p_aufgabe and v.testsitzung_id is null
                  and (v.richtig or coalesce(v.anlauf, 0) <> 1));
$function$
