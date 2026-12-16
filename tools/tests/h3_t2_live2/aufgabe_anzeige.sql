CREATE OR REPLACE FUNCTION schule.aufgabe_anzeige(a schule.aufgabe, p_mit_tipp boolean)
 RETURNS jsonb
 LANGUAGE sql
 IMMUTABLE
 SET search_path TO ''
AS $function$
  select jsonb_strip_nulls(jsonb_build_object('id', a.id, 'lernziel', a.variante_gruppe, 'stufe', a.stufe, 'antworttyp', a.antworttyp,
    'frage', a.frage, 'antworten', a.antworten, 'einheit', a.loesung->>'einheit',
    'tipp', case when p_mit_tipp then a.tipp end, 'typ', a.typ, 'form', a.form, 'zaehlt', a.zaehlt, 'bonus', case when a.pool = 'bonus' then true end));
$function$
