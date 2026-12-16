CREATE OR REPLACE FUNCTION schule.lehrplan_thema(p_thema bigint, p_kindsicht boolean)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
AS $function$
declare v_t schule.thema; v_ein schule.einheit; v_ort text;
begin
  select * into v_t from schule.thema t where t.id = p_thema and t.fach = 'Mathematik';
  if v_t.id is null then raise exception 'Thema nicht gefunden' using errcode = 'P0001'; end if;
  select * into v_ein from schule.einheit e where e.id = schule.thema_einheit(p_thema);
  select b.stadt into v_ort from schule.block_thema bt join schule.block b on b.id = bt.block_id where bt.thema_id = p_thema order by b.reihenfolge, bt.reihenfolge limit 1;
  return jsonb_strip_nulls(jsonb_build_object('ok', true, 'kindsicht', p_kindsicht,
    'thema_id', v_t.id, 'titel', v_t.unterthema, 'kurz', v_t.kurz, 'ort', v_ort,
    'was_gefordert', v_t.beschreibung,                                             -- „Was gefordert ist“
    'lehrplan', case when p_kindsicht then null else v_t.lehrplan end,             -- Lehrplan-Wortlaut je Schulart
    'eigenstaendig', case when p_kindsicht then null else to_jsonb(v_t)->>'eigenstaendig' end, -- Begründung (gesetzt ⇒ eigenständig)
    'ohne_flug', case when v_ein.id is null then true end,
    'einheit_id', v_ein.id,
    'merke', v_ein.inhalt->'merke',                                                -- „Das muss sitzen“
    'etappen', case when v_ein.id is not null then (select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object('lernziel', et.x->>'lernziel', 'titel', et.x->>'titel',
                  'pflicht', case when p_kindsicht then null else coalesce(v_ein.inhalt->'bewertung'->'lernziele_pflicht', '[]'::jsonb) ? (et.x->>'lernziel') end)) order by et.nr), '[]'::jsonb)
                  from jsonb_array_elements(coalesce(v_ein.inhalt->'etappen', '[]'::jsonb)) with ordinality et(x, nr)) end,
    'beispiel', (select q.f from (select a.frage->>'text' f, a.reihenfolge, a.id from schule.aufgabe a
                  where a.einheit_id = v_ein.id and a.pool = 'uebung' and a.freigegeben) q where length(q.f) < 160 order by q.reihenfolge, q.id limit 1),
    -- Verbindungen beider Richtungen („Braucht vorher“, „Darauf baut auf“); „weiter zurück“ rechnet die App aus dem Raster
    'braucht', (select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object('thema_id', v.braucht_id, 'titel', tb.unterthema, 'art', v.art,
                  'begruendung', case when p_kindsicht then null else v.begruendung end)) order by v.braucht_id), '[]'::jsonb)
                  from schule.voraussetzung v join schule.thema tb on tb.id = v.braucht_id and tb.fach = 'Mathematik' where v.thema_id = p_thema),
    'baut_darauf', (select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object('thema_id', v.thema_id, 'titel', ta.unterthema, 'art', v.art,
                  'begruendung', case when p_kindsicht then null else v.begruendung end)) order by v.thema_id), '[]'::jsonb)
                  from schule.voraussetzung v join schule.thema ta on ta.id = v.thema_id and ta.fach = 'Mathematik' where v.braucht_id = p_thema)));
end $function$
