# Runde 9 (VT9-001 bis VT9-100): Abgabe

Block 10 in auswahl.json; Aufgaben im selben Aufbau wie vtest-4. Je Etappe ein Lernziel mit 5 Aufgaben (1 Test, 2 Korrektur, 2 Sicherung).

## gleichungen.lgs2 (9 Lernziele, 45 Aufgaben)

md5 gleichungen.lgs2.json: `cf371900d53aee6d2d3b5227f4c8cdd4`

| Etappe (Lernziel) | Kennungen | Rolle (Test / Korrektur / Sicherung) |
|---|---|---|
| pruefen | VT9-001 bis VT9-005 | 001 Test, 002 Korrektur, 003 Korrektur, 004 Sicherung, 005 Sicherung |
| grafisch | VT9-006 bis VT9-010 | 006 Test, 007 Korrektur, 008 Korrektur, 009 Sicherung, 010 Sicherung |
| einsetzen | VT9-011 bis VT9-015 | 011 Test, 012 Korrektur, 013 Korrektur, 014 Sicherung, 015 Sicherung |
| gleichsetzen | VT9-016 bis VT9-020 | 016 Test, 017 Korrektur, 018 Korrektur, 019 Sicherung, 020 Sicherung |
| addition | VT9-021 bis VT9-025 | 021 Test, 022 Korrektur, 023 Korrektur, 024 Sicherung, 025 Sicherung |
| verfahren | VT9-026 bis VT9-030 | 026 Test, 027 Korrektur, 028 Korrektur, 029 Sicherung, 030 Sicherung |
| loesbarkeit | VT9-031 bis VT9-035 | 031 Test, 032 Korrektur, 033 Korrektur, 034 Sicherung, 035 Sicherung |
| loesung_parameter | VT9-036 bis VT9-040 | 036 Test, 037 Korrektur, 038 Korrektur, 039 Sicherung, 040 Sicherung |
| sachaufgabe | VT9-041 bis VT9-045 | 041 Test, 042 Korrektur, 043 Korrektur, 044 Sicherung, 045 Sicherung |

## messen.kreisberechnung (6 Lernziele, 30 Aufgaben)

md5 messen.kreisberechnung.json: `389f332cf236eafe7d5ced42101e868e`

| Etappe (Lernziel) | Kennungen | Rolle (Test / Korrektur / Sicherung) |
|---|---|---|
| umfang | VT9-046 bis VT9-050 | 046 Test, 047 Korrektur, 048 Korrektur, 049 Sicherung, 050 Sicherung |
| flaeche | VT9-051 bis VT9-055 | 051 Test, 052 Korrektur, 053 Korrektur, 054 Sicherung, 055 Sicherung |
| exakt | VT9-056 bis VT9-060 | 056 Test, 057 Korrektur, 058 Korrektur, 059 Sicherung, 060 Sicherung |
| verstehen | VT9-061 bis VT9-065 | 061 Test, 062 Korrektur, 063 Korrektur, 064 Sicherung, 065 Sicherung |
| sektor | VT9-066 bis VT9-070 | 066 Test, 067 Korrektur, 068 Korrektur, 069 Sicherung, 070 Sicherung |
| zusammengesetzt | VT9-071 bis VT9-075 | 071 Test, 072 Korrektur, 073 Korrektur, 074 Sicherung, 075 Sicherung |

## funktionen.gebrochen (5 Lernziele, 25 Aufgaben)

md5 funktionen.gebrochen.json: `91b5aee80daec21b7be3e2aaf339f2fe`

| Etappe (Lernziel) | Kennungen | Rolle (Test / Korrektur / Sicherung) |
|---|---|---|
| definitionsmenge | VT9-076 bis VT9-080 | 076 Test, 077 Korrektur, 078 Korrektur, 079 Sicherung, 080 Sicherung |
| asymptoten | VT9-081 bis VT9-085 | 081 Test, 082 Korrektur, 083 Korrektur, 084 Sicherung, 085 Sicherung |
| achsenpunkte | VT9-086 bis VT9-090 | 086 Test, 087 Korrektur, 088 Korrektur, 089 Sicherung, 090 Sicherung |
| parameter | VT9-091 bis VT9-095 | 091 Test, 092 Korrektur, 093 Korrektur, 094 Sicherung, 095 Sicherung |
| beurteilen | VT9-096 bis VT9-100 | 096 Test, 097 Korrektur, 098 Korrektur, 099 Sicherung, 100 Sicherung |

## Werkzeugänderung

- `tools/vtest_pruefen.py`: +2 Zeilen in `kontext()`. Einheiten ohne Eintrag in `inhalte/plan/rollend-einheiten.json` (hier funktionen.gebrochen) nehmen ihren Plan aus dem Feld `plan_zusatz` in `auswahl.json`. Bestehende Runden verhalten sich unverändert.

## Offene Zweifel

- funktionen.gebrochen hat keine id und keinen Plan-Eintrag; Runde 9 trägt sie über `plan_zusatz` (lgs2 id 22, Kreis id 29). Die Zuordnung zum Plan bitte prüfen.
- vtest_pruefen gibt 6 Hinweise (VT9-012, 017, 032, 077, 082): die Zeilen-Heuristik liest Ketten mit Variablen wie `x − 5 = 10` falsch; die Rechnungen stimmen im Zusammenhang (Gegenrechnung 0 Abweichungen).
- Die Blindpakete (blind/) sind noch nicht von fremden Lösern bearbeitet; Bilder sind dort als Text beschrieben.
- Rechnen mit π ≈ 3,14 steht in jeder Kreis-Aufgabe im Text; ob die Lernkarten das zuvor genauso einführen, sollte ein Mensch stichprobenartig prüfen.
- Die Aufgaben der Etappe beurteilen (VT9-096 bis 100) setzen voraus, dass die Lernkarten „Wert wird nie angenommen“ als Folge der Asymptote erklären; die Karte dazu ist nicht Wort für Wort gegengelesen.

## Nachbesserung nach Blindlauf 1 (99 von 100 richtig: lgs2 45/45, Kreis 29/30, gebrochen 25/25)

Neue Blindpakete nur mit den geänderten Aufgaben: blind/paket-gleichungen.lgs2-2.md, blind/paket-messen.kreisberechnung-2.md, blind/paket-funktionen.gebrochen-2.md.

| Aufgabe | Änderung |
|---|---|
| VT9-003 | Frage ist jetzt „Hat Mia recht?“, alle vier Optionen urteilen über Mias Rat; nur eine ist richtig. „Preispaar“ durch „Zahlenpaar“ ersetzt. |
| VT9-006 (Test) | Zusätzlich zur Lösung ist die Gleichung von II (Steigung und y-Achsenabschnitt) aus dem Bild abzulesen: 4 Felder statt 3, nicht mehr durch einen Wert zu erraten. Lösung [3, 3, 2, −3]. |
| VT9-040 | „gleich schnell“ ersetzt durch „um gleich viel je km“; Optionen so gefasst, dass nur „verschiedene Preise, B immer genau 5 € billiger“ stimmt. |
| VT9-044 | Umfang als Summe aller vier Seiten erklärt; gefragt ist ausdrücklich die längere Seite (kürzere + 5 cm). |
| VT9-057 | Neu aufgebaut: Alle Zeilen betreffen dieselbe Rechnung (exakt mit π). Zeile 1 und 2 stimmen, Zeile 3 quadriert den Durchmesser. Soll [3, 36]; gefragt ist nur der Fehler und A richtig. Der Hinweis auf „exakt“ steht als Vorgabe im Text, keine Zeile bricht ihn. |
| VT9-061 (Test) | Jetzt zwei Felder (neue Fläche aus 400 cm², Zuwachs in %); Prozentrechnung aus Klasse 7 als Vorwissen. Lösung [900, 125]. |
| VT9-063 | Frage „Womit bekommt man mehr Pizza?“, beide gleich dick; Optionen beginnen mit der gewählten Pizza, nur A trifft zu. |
| VT9-075 | „innerer Kreis“ und „Ring allein“ ausdrücklich getrennt benannt. |
| VT9-085 | „mindestens … damit jeder weniger als 4 € zahlt“ statt „ab wie vielen“. Soll 49 (bei 48 genau 4 €). |
| VT9-099 | „kleinste ganze Zahl x > 1 mit f(x) kleiner als 2,5; genau 2,5 zählt nicht.“ Soll 12. |
| VT9-090 | Die Lernkarte „Schnittpunkte mit den Achsen“ nennt nur „ist c = 0, gibt es keine Nullstelle“. Die richtige Option stützt sich jetzt darauf (c null, x-Achse ist Asymptote, die der Graph nicht erreicht; Asymptote steht in der Karte davor). Der Satz „Zähler 0“ kommt nicht mehr vor. |

Nicht geändert, weil der Text bereits eindeutig ist: VT9-096 bis 100. Die Lernkarte „Aussagen über Hyperbeln prüfen“ trägt den Gedanken („nie genau 0“, der Graph erreicht keine Asymptote).

Bilder (VT9-006, 008, 034, 083, 088, 093): Der Leser sah nur Textfassungen. In der App steht in jeder dieser Aufgaben ein echtes Bild im Format `grafik` (typ koordinaten) wie in den Lernkarten; Geraden und Hyperbeln gehen durch ganzzahlige Gitterpunkte, markierte Punkte liegen auf dem Graphen. Das ist nicht mit einem zweiten Leser an echten Bildern geprüft.

Durchsicht der 20 Test-Aufgaben: geändert wurden VT9-006 und VT9-061 (siehe oben). Unverändert, weil mindestens zwei Größen oder zwei Rechenschritte und nicht durch Einsetzen lösbar: 001, 011, 016, 021, 031, 036, 041, 046, 051, 056, 066, 071, 076, 081, 086, 091. VT9-026 (Verfahren wählen, Zuordnung A/B/C, 6 mögliche Reihenfolgen) und VT9-096 (drei Aussagen, 8 Kombinationen) bleiben die schwächsten Tests, weil man sie in Teilen raten könnte; ich habe sie nicht umgebaut. Ein Rollentausch war nicht nötig.

## Nachbesserung nach Urteil 1392 (Stand d3531647)

Blindpakete nur mit den geänderten Aufgaben: blind/paket-gleichungen.lgs2-3.md (VT9-006, 021, 026, 034) und blind/paket-funktionen.gebrochen-3.md (VT9-079, 090, 096).

| Aufgabe | Änderung |
|---|---|
| VT9-021 | Zweites Feld heißt jetzt „rechte Seite der neuen Gleichung II (vor dem Addieren)“; Soll 8 unverändert, 26 ist damit ausgeschlossen. |
| VT9-026 (Test) | Zusätzlich zur Zuordnung ist System C mit dem gewählten Verfahren zu lösen (Feld „x in C“). C ist jetzt y = 5 − 2x, 4x + 3y = 17, also x = −1. Soll [1, 3, 2, −1]. C ergibt sich nicht mehr durch Ausschluss. |
| VT9-006 | Name der Geraden II im Bild mit `name_x` an eine Stelle im sichtbaren Bereich gesetzt (der Name lag vorher außerhalb und wurde nicht gezeichnet). |
| VT9-034 | Namen A bis D mit `name_x` verteilt, C steht jetzt links oben statt an der x-Achse. |
| VT9-079 | Fahrt präzisiert: vom Tempo v werden 10 km/h abgezogen, mit v − 10 dauert die Fahrt 60/(v − 10) Stunden; gefragt ist v. Soll 10. |
| VT9-096 (Test) | Aus drei Ja/Nein-Urteilen umgebaut zu einem Rückschluss: Hyperbel a/(x − 2) + 3 mit Nullstelle x = 0; gesucht a, der nie angenommene y-Wert und das nicht erlaubte x. Soll [6, 3, 2]. |
| VT9-090, 097, 098, 100 | Aussagen über „nie 0“ und „Asymptote nicht erreicht“ auf die Hyperbel dieser Form beschränkt (Text bzw. Begründung). |

kreisberechnung unverändert: messen.kreisberechnung.json hat weiter md5 389f332cf236eafe7d5ced42101e868e (nach dem Bau von lgs2 und gebrochen nachgemessen; e_kreis.py nicht angefasst).

Offene Nacharbeit Kreis (bewusst nicht jetzt, damit das Ja zur Datei gilt): VT9-063 „größere Pizzafläche“ formulieren, getrennt zu committen.

Hinweis für den späteren Paketbau (vom Prüfer gemeldet): Drei aktuelle Alt-Tests der Einheit 29 weichen von der historischen Themendatei ab (Lernziele umfang, flaeche, zusammengesetzt). Beim Paketbau die live aktiven Test-Aufgaben und ihre tatsächlichen Fingerabdrücke verwenden.
