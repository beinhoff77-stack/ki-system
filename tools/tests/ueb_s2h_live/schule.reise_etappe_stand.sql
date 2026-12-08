CREATE OR REPLACE FUNCTION schule.reise_etappe_stand(k schule.karte_stand)
 RETURNS text
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select case when k.lernender_id is null then 'offen'
              when schule.karte_sicher(k) then 'sicher'
              when k.sitzt then 'gelandet'
              when k.sitzt_am is not null then 'wieder_offen'
              when coalesce(k.richtig, 0) + coalesce(k.falsch, 0) > 0 then 'begonnen'
              else 'offen' end;
$function$;
