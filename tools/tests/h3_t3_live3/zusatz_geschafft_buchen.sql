CREATE OR REPLACE FUNCTION schule.zusatz_geschafft_buchen(p_l bigint, p_thema bigint)
 RETURNS boolean
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare v_e bigint := schule.thema_einheit(p_thema); v_b bigint; v_s int := schule.sterne_regel('sterne_ort_geschafft'); v_neu boolean := false;
begin
  if v_e is null or not schule.zusatz_eingeplant(p_l, p_thema) then return false; end if;
  select r.block_id into v_b from schule.route r join schule.block_thema bt on bt.block_id = r.block_id and bt.thema_id = p_thema
   where r.lernender_id = p_l and r.art = 'normal' and r.status <> 'entfernt' order by r.id limit 1;
  if not exists (select 1 from schule.zusatz_geschafft z where z.lernender_id = p_l and z.thema_id = p_thema) then
    if not schule.zusatz_gelandet(p_l, v_e) then return false; end if;
    insert into schule.zusatz_geschafft (lernender_id, thema_id, einheit_id, block_id, sterne) values (p_l, p_thema, v_e, v_b, v_s)
      on conflict (lernender_id, thema_id) do nothing;
    v_neu := found;
    if v_neu then
      insert into schule.flug_erstabschluss (lernender_id, einheit_id, sitzung_id, am) values (p_l, v_e, null, now())
        on conflict (lernender_id, einheit_id) do nothing;                                       -- Stempel, genau einmal
      insert into schule.sterne (lernender_id, menge, grund, bezug) values (p_l, v_s, 'ort', 'block:' || v_b)
        on conflict do nothing;                                                                   -- 100 Sterne, genau einmal
    end if;
  end if;
  -- Ort „fertig“, wenn alle seine Flüge erledigt sind (Sterne sind schon gebucht; route_sterne bucht nichts doppelt); geaendert_von bleibt
  update schule.route r set status = 'fertig', geaendert_am = now(), revision = r.revision + 1
   where r.lernender_id = p_l and r.block_id = v_b and r.art = 'normal' and r.status not in ('fertig', 'entfernt')
     and coalesce((schule.ort_stand(p_l, v_b)->>'abgeschlossen')::boolean, false);
  return v_neu;
end $function$
