CREATE OR REPLACE FUNCTION schule.eintrag_lernbereich(p_eintrag bigint)
 RETURNS bigint
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  with recursive k(id, parent_id, art, tiefe) as (
    select e.id, e.parent_id, e.art, 0 from schule.eintrag e where e.id = p_eintrag
    union all select e.id, e.parent_id, e.art, k.tiefe + 1 from schule.eintrag e join k on e.id = k.parent_id where k.art <> 'lernbereich' and k.tiefe < 10)
  select id from k where art = 'lernbereich' order by tiefe limit 1;
$function$
