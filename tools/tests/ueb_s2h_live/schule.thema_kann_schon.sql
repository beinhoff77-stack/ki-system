CREATE OR REPLACE FUNCTION schule.thema_kann_schon(p_l bigint, p_thema bigint)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select exists (select 1 from schule.route r join schule.block_thema bt on bt.block_id = r.block_id and bt.thema_id = p_thema
                  where r.lernender_id = p_l and r.art = 'normal' and r.status <> 'entfernt' and not (p_thema = any(r.ausgelassen))
                    and (p_thema = any(r.kann_schon_themen) or r.kann_schon));
$function$;
