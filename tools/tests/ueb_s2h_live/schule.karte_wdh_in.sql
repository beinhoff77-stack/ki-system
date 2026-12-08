CREATE OR REPLACE FUNCTION schule.karte_wdh_in(k schule.karte_stand)
 RETURNS integer
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select case when not coalesce(k.sitzt, false) then null
    when schule.karte_faellig(k) then 0
    when k.wdh_lerntage is null or k.wdh_ab is null then null
    else greatest(1, k.wdh_lerntage - (select (select count(*) from schule.lerntag t where t.lernender_id = k.lernender_id and t.fach = 'Mathematik'
                    and (t.datum::timestamp at time zone t.zeitzone) > k.wdh_ab and t.datum < (now() at time zone z.tz)::date)
                 + case when (now() at time zone z.tz)::date > (k.wdh_ab at time zone z.tz)::date then 1 else 0 end
            from (select coalesce((select l.zeitzone from schule.lernender l where l.id = k.lernender_id), 'UTC') as tz) z)::int) end;
$function$;
