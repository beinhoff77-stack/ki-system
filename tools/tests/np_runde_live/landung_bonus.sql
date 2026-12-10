CREATE OR REPLACE FUNCTION schule.landung_bonus(p_l bigint, p_e bigint, p_lz text, p_landung jsonb DEFAULT NULL::jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare k schule.karte_stand; v_fehler int; v_stufe text; v_bonus int; v_menge int;
begin
  select * into k from schule.karte_stand where lernender_id = p_l and einheit_id = p_e and lernziel = p_lz;
  if k.lernender_id is null or not k.sitzt or k.gesetzt_am is not null then return null; end if;    -- nur echte Landungen
  v_fehler := coalesce((coalesce(p_landung, k.landung, schule.landung_zaehlen(p_l, p_e, p_lz))->>'fehler_endgueltig')::int, 0);
  v_stufe := case when v_fehler = 0 then 'ohne' when v_fehler <= schule.wd_regel('landung_wenig_fehler_max', 2) then 'wenig' else 'sonst' end;
  v_bonus := case v_stufe when 'ohne' then schule.wd_regel('sterne_landung_ohne_fehler', 80) when 'wenig' then schule.wd_regel('sterne_landung_wenig_fehler', 40)
                          else schule.wd_regel('sterne_landung_sonst', 10) end;
  insert into schule.sterne (lernender_id, menge, grund, bezug) values (p_l, v_bonus, 'landung', 'landung:' || p_e || ':' || p_lz)
  on conflict do nothing returning menge into v_menge;
  if v_menge is null then return null; end if;
  return jsonb_build_object('bonus', v_menge, 'fehler', v_fehler, 'stufe', v_stufe);
end $function$;
