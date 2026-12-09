CREATE OR REPLACE FUNCTION schule.karte_faellig_machen(p_l bigint, p_einheit bigint, p_lz text, p_zeit timestamp with time zone)
 RETURNS void
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare k schule.karte_stand;
begin
  select * into k from schule.karte_stand where lernender_id = p_l and einheit_id = p_einheit and lernziel = p_lz for update;
  if k.lernender_id is null or not k.sitzt then return; end if;
  if schule.karte_faellig(k) then return; end if; -- schon fällig: früheren Termin behalten
  update schule.karte_stand set wdh_ab = p_zeit, wdh_lerntage = 1, faellig_am = p_zeit + interval '1 day', zuletzt = p_zeit
   where lernender_id = p_l and einheit_id = p_einheit and lernziel = p_lz;
end $function$;
