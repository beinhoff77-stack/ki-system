CREATE OR REPLACE FUNCTION schule.einheit_lesen_intern(p_lernender bigint, p_einheit bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare e schule.einheit; v_ueb jsonb; v_stand jsonb; v_offen jsonb;
begin
  select * into e from schule.einheit where id = p_einheit;
  if e.id is null then raise exception 'Einheit nicht gefunden' using errcode = 'P0001'; end if;
  perform schule.lernziele_anlegen(p_lernender, p_einheit);
  perform schule.offene_entscheiden(p_lernender); -- I-3/H2: offene erste Anläufe über 30 Minuten entscheiden
  select coalesce(jsonb_agg(schule.aufgabe_anzeige(a, true) || jsonb_build_object(
      'versuche', (select count(*) from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id and v.testsitzung_id is null),
      'geloest', exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id and v.testsitzung_id is null and v.richtig))
      order by a.stufe nulls last, a.reihenfolge), '[]') into v_ueb
    from schule.aufgabe a where a.einheit_id = p_einheit and a.pool = 'uebung'
     and (a.freigegeben);
  select coalesce(jsonb_agg(jsonb_build_object('lernziel', s.lernziel, 'pflicht', s.pflicht, 'status', s.status, 'sicherungen', s.sicherungen) order by s.pflicht desc, s.lernziel), '[]')
    into v_stand from schule.lernziel_stand s where s.lernender_id = p_lernender and s.einheit_id = p_einheit;
  select jsonb_build_object('sitzung_id', t.id, 'art', t.art) into v_offen
    from schule.testsitzung t where t.lernender_id = p_lernender and t.einheit_id = p_einheit and t.status = 'laeuft' order by t.id desc limit 1;
  return jsonb_build_object('ok', true, 'einheit_id', e.id, 'version', e.version, 'status', e.status,
    'inhalt', e.inhalt - 'pruefhinweise', 'uebungen', schule.stufe3_uebungen_markieren(v_ueb),
    'kurz', (select t.kurz from schule.thema t where t.id = e.thema_id), -- AB-S
    'kann', (select coalesce(jsonb_object_agg(et->>'lernziel', (select x.kann from schule.etappe_text x where x.thema_id = e.thema_id and x.lernziel = et->>'lernziel')), '{}'::jsonb)
               from jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) et where et->>'lernziel' is not null),
    'landungen', (select coalesce(jsonb_object_agg(k.lernziel, k.landung_art), '{}'::jsonb) from schule.karte_stand k
                   where k.lernender_id = p_lernender and k.einheit_id = e.id and k.landung_art is not null),
    'bonus', (select coalesce(jsonb_agg(schule.aufgabe_anzeige(a, true) || jsonb_build_object(
        'versuche', (select count(*) from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id and v.testsitzung_id is null),
        'geloest', exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id and v.testsitzung_id is null and v.richtig),
        'geloest_erst', exists (select 1 from schule.sterne s where s.lernender_id = p_lernender and s.grund = 'bonus' and s.bezug = 'aufgabe:' || a.id))
        order by a.variante_gruppe, a.reihenfolge), '[]'::jsonb)
      from schule.aufgabe a where a.einheit_id = p_einheit and a.pool = 'bonus'
       and (a.freigegeben)), 'stand', v_stand, 'laufender_test', v_offen,
    'etappen_stand', schule.etappen_stand(p_lernender, p_einheit), 'heute_selbst', schule.heute_selbst(p_lernender), 'heute_tag', schule.heute_tag(p_lernender), 'form_jede', schule.wd_regel('form_jede', 3), 'heute_bis', schule.heute_bis(p_lernender),
    'mischkarten', schule.mischkarten(p_lernender, p_einheit),
    'misch_jede', (select case when coalesce(l.klasse, 99) <= 6 then coalesce((select (wert #>> '{}')::int from schule.regel where schluessel = 'misch_jede_bis_kl6'), 6)
                               else coalesce((select (wert #>> '{}')::int from schule.regel where schluessel = 'misch_jede'), 4) end from schule.lernender l where l.id = p_lernender),
    'misch_ab', coalesce((select (wert #>> '{}')::int from schule.regel where schluessel = 'misch_ab_gelandet'), 3),
    'blocktest_fertig', exists (select 1 from schule.testsitzung t where t.lernender_id = p_lernender and t.einheit_id = p_einheit and t.art = 'blocktest' and t.status = 'abgeschlossen'),
    'ohne_test', schule.flug_ohne_test(p_lernender, p_einheit), 'nachtest', schule.nachtest_stand(p_lernender, p_einheit),
    'verblasst', exists (select 1 from schule.route r where r.lernender_id = p_lernender and r.block_id = e.block_id and r.art = 'rueckreise' and r.status not in ('fertig','entfernt')));
end $function$
