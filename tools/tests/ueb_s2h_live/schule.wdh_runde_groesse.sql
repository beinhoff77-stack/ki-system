CREATE OR REPLACE FUNCTION schule.wdh_runde_groesse(p_l bigint, p_faellig integer)
 RETURNS integer
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select case when p_faellig <= schule.wd_regel('wdh_runde_min', 6) then p_faellig
    else least(case when coalesce((select l.klasse from schule.lernender l where l.id = p_l), 99) <= 6
                    then schule.wd_regel('wdh_runde_max_bis_kl6', 10) else schule.wd_regel('wdh_runde_max', 12) end,
               greatest(schule.wd_regel('wdh_runde_min', 6), ceil(p_faellig::numeric / greatest(schule.wd_regel('wdh_runde_teiler', 5), 1))::int)) end;
$function$;
