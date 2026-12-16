CREATE OR REPLACE FUNCTION schule.cockpit_fenster(p_l bigint)
 RETURNS date
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  -- erster Tag des Fensters: der älteste der letzten n Lerntage (Mathematik) bis heute, n = Regel cockpit_lerntage (Standard 10); ohne Lerntage: heute
  select coalesce((select min(x.datum) from (select t.datum from schule.lerntag t where t.lernender_id = p_l and t.fach = 'Mathematik' and t.datum <= schule.heute_tag(p_l)
                                              order by t.datum desc limit schule.wd_regel('cockpit_lerntage', 10)) x), schule.heute_tag(p_l));
$function$
