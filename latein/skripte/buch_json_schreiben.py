import sys, json
sys.path.insert(0, '/home/claude/skripte')
from buch_teil_252 import T, S
out = {
 "quelle": "Cornelsen E-Book 'Adeamus Allgemeine Ausgabe Band 1 | E-Book-Migration' (DEMO-Badge), Seiten 240-253 und 146; Abschrift per Sichtkontrolle (Screenshots/Zoom), 09.12.2026",
 "tabellen": T,
 "stammformen": S,
 "s146_wortangaben": [
   {"seite":146,"position":"Fußnote unten, rechte Spalte der Seite 146 (zu Aufgabe 10c, 'Nubes et tempestates¹ mihi parent.')","zeile":"1) tempestās, -ātis f: Sturm","hinweis":"einzige Wortangabe auf S.146; linke Spalte der Seite hat keine Fußnote"}],
 "unsicher": [
  "Ansicht ist 'Adeamus Allgemeine Ausgabe Band 1 | E-Book-Migration' mit DEMO-Badge (nicht ausdrücklich 'Ausgabe C'). Seitenzahlen 146/240-253 stimmen aber mit dem Auftrag (S.146 = Übungen L25; Anhang 240-253).",
  "S.240: Nom. Sg. pulcher als 'pulch-e-r' abgeschrieben (Trennstriche e/r wie gedruckt gelesen; Auflösung am Bildschirm klein).",
  "S.247: Perfektstamm-Inf. gelesen als 'vocā-visse' (Trennstrich-Position unsicher; evtl. 'vocāv-isse').",
  "S.247: Präs. a-/e-Konj. 3. Sg./3. Pl. gedruckt ohne Längenzeichen: 'voca-t', 'voca-nt', 'mone-t', 'mone-nt', 'audi-t' (so übernommen).",
  "S.251: 'intellegere/intellegō' und 'neglegere/neglegō' - Zeichen über dem e in den Singularformen schwer lesbar (Akut/Makron-Artefakt der Anzeige); als ohne Längenzeichen abgeschrieben.",
  "S.250: Zeile 10 '(spondēre | spondeō | spopondī | geloben)' - Klammern wie gedruckt.",
  "Alle Längenzeichen bei zeichenkleinen Formen per Zoom gelesen; die Anzeige liefert gelegentlich Gravis/Zirkumflex-ähnliche Artefakte bei ī/ē/ō - Stichproben stimmen mit Makron überein.",
  "Verbundene Zellen (Dat./Abl. Pl. usw.) sind im JSON als '(verbunden)' vermerkt, nicht dupliziert.",
  "Seite 249 (rechts im Spread 248/249) enthält nur 9.2.3 īre; weitere Tabellen (z. B. ferre, Partizipien, Passiv, Konjunktiv) kommen in 240-253 nicht vor."
 ]
}
json.dump(out, open('/home/claude/ergebnisse/band1_formentabellen_buch.json','w'), ensure_ascii=False, indent=1)
print(len(T), len(S))
