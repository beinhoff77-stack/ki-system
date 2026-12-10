CREATE OR REPLACE FUNCTION schule.cockpit_np_aufgabe(a schule.aufgabe, p_ohne bigint[])
 RETURNS boolean
 LANGUAGE sql
 IMMUTABLE
 SET search_path TO ''
AS $function$
  -- Gegenprüfung 1372: EINE Aufgabenmenge für Wertung und Auswahl der Nachprüfung: freigegeben, zählend (zaehlt nicht 'nein'), Übung/Test/Korrektur/
  -- Sicherung, keine Knobelaufgabe, nicht in p_ohne (Fehler-Aufgaben der Besprechung und Neue Aufgabe). Die Auswahl verlangt zusätzlich Übung, Stufe 2/3.
  select a.freigegeben and schule.aufgabe_zaehlt(a) and a.pool in ('uebung', 'test', 'korrektur', 'sicherung') and coalesce(a.typ, '') <> 'knobel'
         and not (a.id = any(coalesce(p_ohne, '{}')));
$function$;
