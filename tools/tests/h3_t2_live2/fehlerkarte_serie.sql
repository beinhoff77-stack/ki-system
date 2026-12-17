CREATE OR REPLACE FUNCTION schule.fehlerkarte_serie(p_l bigint, p_a bigint)
 RETURNS integer
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  with x as (select v.id, v.am, coalesce(v.richtig, false) and coalesce(v.hilfe, 0) = 0 selbst from schule.versuch v
              where v.lernender_id = p_l and v.aufgabe_id = p_a and v.testsitzung_id is null and coalesce(v.anlauf, 1) <> 2),
  s as (select x.am, x.id from x where x.selbst order by x.am desc, x.id desc limit 1)
  select count(*)::int from x where not x.selbst and (not exists (select 1 from s) or (x.am, x.id) > (select s.am, s.id from s));
$function$
