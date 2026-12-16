CREATE OR REPLACE FUNCTION schule.expedition_zustand(p_lernender bigint, x schule.expedition)
 RETURNS text
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  with t as (select a.id, schule.expedition_teil_erledigt(p_lernender, a.id) erl,
                    exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id) ber
               from schule.aufgabe a where a.expedition_id = x.id and a.freigegeben)
  select case when (select count(*) from t) > 0 and (select bool_and(erl) from t) then 'geschafft'
              when (select bool_or(ber) from t) then 'begonnen'
              when schule.expedition_voraussetzungen_ok(p_lernender, x)
                   and exists (select 1 from schule.expedition_angebot a where a.lernender_id = p_lernender and a.expedition_id = x.id) then 'angeboten'   -- STAFFEL: sichtbar erst mit Angebotszeile
              else null end;
$function$
