CREATE OR REPLACE FUNCTION schule.thema_jahrgang(p_thema bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select jsonb_strip_nulls(coalesce((select jsonb_object_agg(x.schulart, x.jahr) from (
    select q.schulart, min(q.jahr_von) jahr
      from (select z0.eintrag_id from schule.zuordnung z0 where z0.thema_id = p_thema offset 0) z   -- LZ-S: Zuordnungen des Themas zuerst
      join schule.eintrag e on e.id = z.eintrag_id join schule.quelle q on q.id = e.quelle_id
     where q.aktiv and q.rolle = 'basis' and not e.archiviert group by q.schulart) x), '{}'::jsonb)
    || coalesce((select t.klasse_fest from schule.thema t where t.id = p_thema), '{}'::jsonb));
$function$
