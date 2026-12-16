CREATE OR REPLACE FUNCTION schule.fehlerkarte_ab(p_l bigint)
 RETURNS date
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce((select min(q.datum) from (select t.datum from schule.lerntag t where t.lernender_id = p_l and t.fach = 'Mathematik' and t.datum < schule.heute_tag(p_l)
                                              order by t.datum desc limit greatest(schule.fehlerkarte_regel('fehlerkarten_pause_lerntage', 2), 0)) q), schule.heute_tag(p_l));
$function$
