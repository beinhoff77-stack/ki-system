CREATE OR REPLACE FUNCTION schule.ort_stand(p_lernender bigint, p_block bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  with aus as (
    select coalesce((select r.ausgelassen from schule.route r where r.lernender_id = p_lernender and r.block_id = p_block and r.art = 'normal' and r.status <> 'entfernt'
                     order by r.id limit 1), '{}'::bigint[]) as liste,
           coalesce((select r.kann_schon_themen from schule.route r where r.lernender_id = p_lernender and r.block_id = p_block and r.art = 'normal' and r.status <> 'entfernt'
                     order by r.id limit 1), '{}'::bigint[]) as kann,
           coalesce((select r.kann_wdh_themen from schule.route r where r.lernender_id = p_lernender and r.block_id = p_block and r.art = 'normal' and r.status <> 'entfernt'
                     order by r.id limit 1), '{}'::bigint[]) as kw
  ), th as (
    select bt.thema_id, t.schluessel, aus.kann, aus.kw,
      (select e.id from schule.einheit e where e.thema_id = bt.thema_id and e.status in ('geprueft','freigegeben') order by e.version desc limit 1) as einheit_id
    from schule.block_thema bt join schule.thema t on t.id = bt.thema_id, aus
    where bt.block_id = p_block and not (bt.thema_id = any(aus.liste))
  ), st as (
    select th.*, case when th.thema_id = any(th.kann) then 'erledigt' -- LA-4
      when th.thema_id = any(th.kw) then -- LB-3: zählt als gelandet, außer eine Etappe ist wieder offen
        case when exists (select 1 from schule.karte_stand k where k.lernender_id = p_lernender and k.einheit_id = th.einheit_id and not k.sitzt and k.sitzt_am is not null) then 'offen' else 'erledigt' end
      when th.einheit_id is null then 'keine_einheit'
      when schule.zusatz_eingeplant(p_lernender, th.thema_id) then case when exists (select 1 from schule.zusatz_geschafft z
             where z.lernender_id = p_lernender and z.thema_id = th.thema_id) then 'erledigt' else 'offen' end /* ZP-S */
      when not exists (select 1 from schule.lernziel_stand s where s.lernender_id = p_lernender and s.einheit_id = th.einheit_id) then 'offen'
      when not exists (select 1 from schule.lernziel_stand s where s.lernender_id = p_lernender and s.einheit_id = th.einheit_id and s.pflicht) then 'offen' /* TL-S: ohne Pflicht kein Abschluss */
      when exists (select 1 from schule.lernziel_stand s where s.lernender_id = p_lernender and s.einheit_id = th.einheit_id and s.pflicht and s.status not in ('nachgewiesen','korrigiert','gesichert')) then 'offen'
      else 'erledigt' end as zustand
    from th
  )
  select jsonb_build_object('block_id', p_block, 'abgeschlossen', coalesce(bool_and(zustand = 'erledigt'), false) and count(*) > 0,
    'themen', coalesce(jsonb_agg(jsonb_build_object('thema', schluessel, 'einheit_id', einheit_id, 'zustand', zustand)), '[]'))
  from st;
$function$
