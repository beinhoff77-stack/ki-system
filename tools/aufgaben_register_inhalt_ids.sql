-- Voller Inhalt einzelner Aufgaben (z. B. der „nur_db_frei“ aus tools/aufgaben_register_abgleich_server_ids.sql). NUR SELECT.
-- Je Aufgabe eine Zeile z (JSON): id, e = einheit_id, es = Status der Einheit, p = pool, l = lernkarte, r = reihenfolge, fr = freigegeben,
-- f = frage, a = antworten, o = loesung, h = tipp, w = loesungsweg. Die ids stehen in der LETZTEN Zeile.
-- Zeilen in eine Datei (eine JSON-Zeile je Ergebniszeile), dann: python3 -I tools/aufgaben_register.py --db-inhalt DATEI
select z from (
  select a.id, json_build_object('id', a.id, 'e', a.einheit_id, 'es', e.status, 'p', a.pool, 'l', a.variante_gruppe, 'r', a.reihenfolge,
         'fr', a.freigegeben, 'f', a.frage, 'a', a.antworten, 'o', a.loesung, 'h', a.tipp, 'w', a.loesungsweg) z
  from schule.aufgabe a left join schule.einheit e on e.id = a.einheit_id) q
where q.id = any ('{30971, 47661}'::bigint[]); -- <- ids (Liste anpassen)
