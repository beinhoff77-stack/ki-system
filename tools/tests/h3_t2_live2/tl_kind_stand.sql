CREATE OR REPLACE FUNCTION schule.tl_kind_stand(p_einheiten bigint[], p_bloecke_neu bigint[], p_themen bigint[])
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
AS $function$
declare v jsonb; v_ids text := array_to_string(p_einheiten, '|'); v_re text := '^(landung|wdh):(' || array_to_string(p_einheiten, '|') || '):';
begin
  select coalesce(jsonb_object_agg(l.id, jsonb_build_object(
    'fest', jsonb_build_object(
      -- B4: ganze Zeilen (alle Wiederholungs- und Misch-Felder: wdh_stufe, wdh_fehler, wdh_ab, wdh_lerntage, wdh_gesetzt_am, faellig_am, misch_ok_am, gezaehlt …)
      'etappen', (select coalesce(jsonb_object_agg(k.lernziel, to_jsonb(k) - 'einheit_id' - 'lernender_id'), '{}'::jsonb)
                    from schule.karte_stand k where k.lernender_id = l.id and k.einheit_id = any(p_einheiten)),
      'lernziel_stand', (select coalesce(jsonb_object_agg(s.lernziel, to_jsonb(s) - 'einheit_id' - 'lernender_id'), '{}'::jsonb)
                           from schule.lernziel_stand s where s.lernender_id = l.id and s.einheit_id = any(p_einheiten)),
      'misch_offen', (select coalesce(jsonb_agg(m.aufgabe_id order by m.aufgabe_id), '[]'::jsonb) from schule.misch_ausgabe m
                        where m.lernender_id = l.id and m.eingeloest_am is null and m.verfallen_am is null),
      'sterne', (select coalesce(jsonb_agg(jsonb_build_array(s.grund, s.menge, regexp_replace(s.bezug, v_re, '\1:E:')) order by s.grund, regexp_replace(s.bezug, v_re, '\1:E:'), s.menge), '[]'::jsonb)
                   from schule.sterne s where s.lernender_id = l.id and not (s.grund = 'ort' and s.bezug = any(array(select 'block:' || b from unnest(p_bloecke_neu) b)))),
      'flug_abschluesse', (select coalesce(jsonb_agg(jsonb_build_array(f.einheit_id, f.sitzung_id, f.am) order by f.einheit_id), '[]'::jsonb)
                             from schule.flug_erstabschluss f where f.lernender_id = l.id and f.einheit_id = p_einheiten[1]),
      'abgelegt', (select coalesce(jsonb_agg(jsonb_build_array(a.art, regexp_replace(a.bezug, '^etappe:(' || v_ids || '):', 'etappe:E:'), a.sterne) order by a.art, a.bezug), '[]'::jsonb)
                     from schule.abgelegt a where a.lernender_id = l.id),
      'tests', (select coalesce(jsonb_agg(t.id order by t.id), '[]'::jsonb) from schule.testsitzung t where t.lernender_id = l.id and t.einheit_id = p_einheiten[1])),
    'neu', jsonb_build_object(
      'ort_sterne', (select coalesce(sum(s.menge), 0) from schule.sterne s where s.lernender_id = l.id and s.grund = 'ort' and s.bezug = any(array(select 'block:' || b from unnest(p_bloecke_neu) b))),
      'flug_abschluesse', (select count(*) from schule.flug_erstabschluss f where f.lernender_id = l.id and f.einheit_id = any(p_einheiten[2:])),
      'plan', (select coalesce(jsonb_agg(jsonb_build_array(r.block_id, r.status, r.art) order by r.position), '[]'::jsonb) from schule.route r where r.lernender_id = l.id and r.block_id = any(p_bloecke_neu)),
      'stufen', (select coalesce(jsonb_object_agg(t, schule.thema_stufe(l.id, t) - array['hinweis']), '{}'::jsonb) from unnest(p_themen) t),
      'reise', schule.tl_reise_abgebildet(schule.reiseoptionen(l.id))))), '{}'::jsonb)
    into v from schule.lernender l;
  return v;
end $function$
