CREATE OR REPLACE FUNCTION schule.expeditionen_kind(p_lernender bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce(jsonb_agg(jsonb_build_object('id', x.id, 'schluessel', x.schluessel, 'titel', x.titel, 'klasse', x.klasse, 'einleitung', x.einleitung, 'grafik', x.grafik,
      'zustand', z.zustand, 'status', x.status,
      'teile', (select coalesce(jsonb_agg(schule.aufgabe_anzeige(a, true) || jsonb_build_object('k', a.teil, 'erledigt', te.erl,
                   'richtig_erst', exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id and v.richtig and coalesce(v.hilfe, 0) = 0 and coalesce(v.anlauf, 1) = 1))
                   || case when te.erl then jsonb_build_object('loesung', schule.loesung_sicht(a), 'loesungsweg', a.loesungsweg) else '{}'::jsonb end order by a.reihenfolge, a.id), '[]'::jsonb)
                from schule.aufgabe a cross join lateral (select schule.expedition_teil_erledigt(p_lernender, a.id) erl) te
               where a.expedition_id = x.id and a.freigegeben),
      'teile_gesamt', (select count(*) from schule.aufgabe a where a.expedition_id = x.id and a.freigegeben),
      'teile_selbst', (select count(*) from schule.aufgabe a where a.expedition_id = x.id and a.freigegeben
                        and exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id and v.testsitzung_id is null and v.richtig and coalesce(v.hilfe, 0) = 0 and coalesce(v.anlauf, 1) = 1)),
      'teile_erledigt', (select count(*) from schule.aufgabe a where a.expedition_id = x.id and a.freigegeben and schule.expedition_teil_erledigt(p_lernender, a.id)))
      || an.j   -- EX-S: angeboten_am, spaeter_am, spaeter_bis, ausgeblendet
      || jsonb_build_object('sterne', (select s.menge from schule.sterne s where s.lernender_id = p_lernender and s.grund = 'expedition' and s.bezug = 'expedition:' || x.id),
                            'fehlerfrei', z.zustand = 'geschafft' and schule.expedition_fehlerfrei(p_lernender, x.id),
                            'sterne_geschafft', schule.wd_regel('sterne_expedition_geschafft', 150), 'sterne_fehlerfrei', schule.wd_regel('sterne_expedition_fehlerfrei', 200))
      order by case when z.zustand = 'begonnen' then 1 when z.zustand = 'angeboten' and not (an.j->>'ausgeblendet')::boolean then 2 when z.zustand = 'angeboten' then 3 else 4 end,
               an.j->>'angeboten_am' nulls last, x.id), '[]'::jsonb)
    from schule.expedition x cross join lateral (select schule.expedition_zustand(p_lernender, x) zustand) z
         cross join lateral (select schule.expedition_angebot_json(p_lernender, x.id) j) an
   where schule.expedition_sichtbar(p_lernender, x) and z.zustand is not null;
$function$
