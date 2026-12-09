CREATE OR REPLACE FUNCTION schule.wdh_ablegen(p_l bigint, p_e bigint, p_lz text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_ein schule.einheit; v_st int := schule.wd_regel('sterne_etappe_abgelegt', 30); v_sf int := schule.wd_regel('sterne_flug_abgelegt', 100);
  v_erg jsonb; v_pflicht text[]; v_b bigint; v_gold boolean := false;
begin
  select * into v_ein from schule.einheit where id = p_e;
  insert into schule.abgelegt (lernender_id, bezug, art, einheit_id, lernziel, thema_id, block_id, sterne)
  values (p_l, 'etappe:' || p_e || ':' || p_lz, 'etappe', p_e, p_lz, v_ein.thema_id, v_ein.block_id, v_st) on conflict do nothing;
  if not found then return null; end if;
  insert into schule.sterne (lernender_id, menge, grund, bezug) values (p_l, v_st, 'etappe_abgelegt', 'etappe:' || p_e || ':' || p_lz) on conflict do nothing;
  v_erg := jsonb_build_object('etappe', jsonb_build_object('titel',
             (select et->>'titel' from jsonb_array_elements(coalesce(v_ein.inhalt->'etappen', '[]'::jsonb)) et where et->>'lernziel' = p_lz limit 1), 'sterne', v_st));
  -- Flug: alle Pflicht-Etappen abgelegt (ohne Pflichtliste: alle Etappen)
  select coalesce(schule.pflicht_lernziele(p_l, p_e) /* TL-S: Pflicht je Gruppe; leer = keine Pflicht */,
                  array(select et->>'lernziel' from jsonb_array_elements(coalesce(v_ein.inhalt->'etappen', '[]'::jsonb)) et)) into v_pflicht;
  if cardinality(v_pflicht) > 0 and not exists (select 1 from unnest(v_pflicht) p
       where not exists (select 1 from schule.abgelegt g where g.lernender_id = p_l and g.bezug = 'etappe:' || p_e || ':' || p)) then
    insert into schule.abgelegt (lernender_id, bezug, art, einheit_id, thema_id, block_id, sterne)
    values (p_l, 'flug:' || v_ein.thema_id, 'flug', p_e, v_ein.thema_id, v_ein.block_id, v_sf) on conflict do nothing;
    if found then
      insert into schule.sterne (lernender_id, menge, grund, bezug) values (p_l, v_sf, 'flug_abgelegt', 'flug:' || v_ein.thema_id) on conflict do nothing;
      v_erg := v_erg || jsonb_build_object('flug', jsonb_build_object('titel', (select t.unterthema from schule.thema t where t.id = v_ein.thema_id), 'sterne', v_sf));
      -- Orte, in denen dieser Flug liegt: alle Flüge mit Inhalt abgelegt → Stempel golden
      for v_b in select bt.block_id from schule.block_thema bt where bt.thema_id = v_ein.thema_id loop
        if not exists (select 1 from schule.block_thema bt2 where bt2.block_id = v_b and schule.thema_einheit(bt2.thema_id) is not null
                         and not exists (select 1 from schule.abgelegt g where g.lernender_id = p_l and g.bezug = 'flug:' || bt2.thema_id)) then
          insert into schule.abgelegt (lernender_id, bezug, art, block_id) values (p_l, 'ort:' || v_b, 'ort', v_b) on conflict do nothing;
          if found then v_gold := true; end if;
        end if;
      end loop;
      if v_gold then v_erg := v_erg || jsonb_build_object('ort_gold', true); end if;
    end if;
  end if;
  return v_erg;
end $function$;
