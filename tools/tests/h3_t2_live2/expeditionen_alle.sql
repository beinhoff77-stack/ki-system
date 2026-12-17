CREATE OR REPLACE FUNCTION schule.expeditionen_alle()
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce(jsonb_agg(jsonb_build_object('id', x.id, 'schluessel', x.schluessel, 'titel', x.titel, 'klasse', x.klasse, 'einleitung', x.einleitung, 'grafik', x.grafik,
      'status', x.status, 'version', x.version, 'autor', x.autor, 'voraussetzungen', x.voraussetzungen,
      'teile', (select coalesce(jsonb_agg(jsonb_build_object('id', a.id, 'k', a.teil, 'antworttyp', a.antworttyp, 'frage', a.frage, 'antworten', a.antworten, 'loesung', schule.loesung_sicht(a),
                   'tipp', a.tipp, 'loesungsweg', a.loesungsweg, 'lernziel', a.variante_gruppe, 'thema_id', a.thema_id) order by a.reihenfolge, a.id), '[]'::jsonb)
                from schule.aufgabe a where a.expedition_id = x.id and a.freigegeben)) order by x.schluessel), '[]'::jsonb)
    from schule.expedition x;
$function$
