CREATE OR REPLACE FUNCTION schule.flug_abschluss(p_l bigint, p_sitzung bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
AS $function$
declare t schule.testsitzung; v_thema bigint; v_e schule.einheit; v_naechst jsonb; v_kurz text;
begin
  select * into t from schule.testsitzung where id = p_sitzung and lernender_id = p_l;
  if t.id is null then return '{}'::jsonb; end if;
  select * into v_e from schule.einheit where id = t.einheit_id;
  v_thema := coalesce(t.thema_id, v_e.thema_id);
  select x.kurz into v_kurz from schule.thema x where x.id = v_thema;
  v_naechst := schule.naechster_flug(p_l, v_thema);
  return jsonb_build_object(
    'sterne_flug', jsonb_build_object(
      'test', coalesce((select sum(s.menge) from schule.sterne s where s.lernender_id = p_l and s.grund = 'test' and s.bezug = 'sitzung:' || t.id), 0),
      'summe', coalesce((select sum(s.menge) from schule.sterne s
                          where s.lernender_id = p_l and s.grund in ('uebung', 'bonus') and s.bezug ~ '^aufgabe:[0-9]+$'
                            and exists (select 1 from schule.aufgabe a join schule.einheit e on e.id = a.einheit_id
                                         where a.id = substr(s.bezug, 9)::bigint and e.thema_id = v_thema)), 0)
             + coalesce((select sum(s.menge) from schule.sterne s
                          where s.lernender_id = p_l and s.grund = 'test' and s.bezug ~ '^sitzung:[0-9]+$'
                            and exists (select 1 from schule.testsitzung x left join schule.einheit e on e.id = x.einheit_id
                                         where x.id = substr(s.bezug, 9)::bigint and x.lernender_id = p_l and coalesce(x.thema_id, e.thema_id) = v_thema)), 0)),
    'kurz', v_kurz,
    'flug', schule.flug_karte(p_l, t.block_id, v_thema),
    'etappen', (select coalesce(jsonb_agg(jsonb_build_object('lernziel', et->>'lernziel', 'titel', et->>'titel',
                   'kann', (select x.kann from schule.etappe_text x where x.thema_id = v_thema and x.lernziel = et->>'lernziel')) order by n.nr), '[]'::jsonb)
                  from jsonb_array_elements(coalesce(v_e.inhalt->'etappen', '[]'::jsonb)) with ordinality n(et, nr)),
    'ort_geschafft', coalesce(t.ort_geschafft, false),
    'ort_sterne', case when coalesce(t.ort_geschafft, false)
                       then coalesce((select sum(s.menge) from schule.sterne s where s.lernender_id = p_l and s.grund = 'ort' and s.bezug = 'block:' || t.block_id), 0) else 0 end,
    'ort_fluege', (select coalesce(jsonb_agg(jsonb_build_object('thema_id', th.id, 'titel', th.unterthema, 'zustand', z->>'zustand')
                     order by bt.reihenfolge, th.id), '[]'::jsonb)
                     from jsonb_array_elements(schule.ort_stand(p_l, t.block_id)->'themen') z
                     join schule.thema th on th.schluessel = z->>'thema'
                     join schule.block_thema bt on bt.block_id = t.block_id and bt.thema_id = th.id),
    'naechster_flug', v_naechst,
    'ort_wechsel', case when v_naechst is null then null else (v_naechst->>'block_id')::bigint <> t.block_id end);
end $function$
