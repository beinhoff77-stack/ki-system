CREATE OR REPLACE FUNCTION schule.landung_speichern(p_l bigint, p_e bigint, p_lz text)
 RETURNS void
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v jsonb := schule.landung_zaehlen(p_l, p_e, p_lz);
begin
  if v is null then return; end if;
  update schule.karte_stand set landung_art = v->>'landung_art', landung = v
   where lernender_id = p_l and einheit_id = p_e and lernziel = p_lz;
  perform set_config('schule.landung_ergebnis', coalesce(schule.landung_bonus(p_l, p_e, p_lz, v)::text, ''), true); -- FP: Landungs-Bonus
end $function$;
