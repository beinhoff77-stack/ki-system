CREATE OR REPLACE FUNCTION schule.fehlerkarte_faellig(p_l bigint, p_a bigint, p_zuletzt timestamp with time zone)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce(case when p_zuletzt is null or not schule.fehlerkarte_an(p_l) then false               -- Schalter aus: sofort false (kein weiterer Zugriff)
                       when schule.lern_datum(p_l, p_zuletzt) >= schule.fehlerkarte_ab(p_l) then false    -- Wartezeit noch nicht vorbei
                       when exists (select 1 from schule.aufgabe a where a.id = p_a and a.form = 'lueckenweg') then false
                       else schule.fehlerkarte_serie(p_l, p_a) between 1 and schule.fehlerkarte_regel('fehlerkarten_max', 3) end, false);
$function$
