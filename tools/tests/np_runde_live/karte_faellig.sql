CREATE OR REPLACE FUNCTION schule.karte_faellig(k schule.karte_stand)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce(k.sitzt, false) and case
    when k.wdh_lerntage is null or k.wdh_ab is null then coalesce(k.faellig_am <= now(), false)
    else (select (select count(*) from schule.lerntag t where t.lernender_id = k.lernender_id and t.fach = 'Mathematik'
                    and (t.datum::timestamp at time zone t.zeitzone) > k.wdh_ab and t.datum < (now() at time zone z.tz)::date)
                 + case when (now() at time zone z.tz)::date > (k.wdh_ab at time zone z.tz)::date then 1 else 0 end >= k.wdh_lerntage
            from (select coalesce((select l.zeitzone from schule.lernender l where l.id = k.lernender_id), 'UTC') as tz) z)
  end
$function$;
