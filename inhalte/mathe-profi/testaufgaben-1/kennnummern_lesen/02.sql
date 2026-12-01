-- BBT1 (Testaufgaben), Lese-Abfrage 2 von 2: zum Vergleich die freigegebenen Übungs- und Sicherungsaufgaben der Stufe 3 (und alle mit Typ) der vier
-- Etappen, die NICHT im Repo stehen (Hash nicht in der Liste der Repo-Fassungen ist hier nicht prüfbar – darum: alle mit Stufe 3), dazu die drei von der
-- Gegenprüfung genannten ids 33794, 33809, 16574. NUR SELECT. Je Zeile: id, Einheit, Lernkarte, Vorrat, Stufe, Typ, Antworttyp, Fragetext (gekürzt auf 200).
select a.id, a.einheit_id, a.variante_gruppe, a.pool, a.stufe, a.typ, a.antworttyp, left(a.frage->>'text', 200) as text
  from schule.aufgabe a
 where a.freigegeben and ((a.einheit_id, a.variante_gruppe) in ((27, 'umdrehen'), (28, 'netz'), (29, 'umfang'), (29, 'flaeche'))
       and a.pool in ('uebung', 'sicherung') and a.stufe = 3 or a.id in (33794, 33809, 16574))
 order by a.einheit_id, a.variante_gruppe, a.pool, a.id;
