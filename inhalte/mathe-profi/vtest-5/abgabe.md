# Abgabe vtest-5 (Runde 5, VT5-001 bis VT5-135) für die Gegenprüfung

Branch `schreiber-vtest-5-k5` (Basis `origin/schreiber-vtest-3`). Nichts eingespielt, keine App-Änderung, vtest-3 unverändert, vtest-4 nicht angefasst. Quellen und Werkzeuge liegen in `bau/`.

## Themen

| Datei | Kennungen | Einheit | Klasse (Themendatei: Gymnasium Bayern / Realschule) | Aufgaben (test/korrektur/sicherung) |
|---|---|---|---|---|
| stochastik.kombinatorik.json | VT5-001..035 | 53 | 5 / 5 | 35 (7/14/14) |
| groessen.proportional_teil2.json | VT5-036..050 | 304 | 5 / 6 (Realschule-Einheit, Gymnasium über dieselbe Themendatei groessen.proportional) | 15 (3/6/6) |
| messen.koerper_darstellung.json | VT5-051..080 | 28 | **8** (Dateikopf `klasse` 8) / 5 (Tests deshalb anspruchsvoller, Sprache einfach) | 30 (6/12/12) |
| groessen.proportional.json | VT5-081..100 | 67 | 5 / 6 | 20 (4/8/8) |
| groessen.proportional_teil2_b.json | VT5-101..110 | 304 | 5 / 6 | 10 (2/4/4) |
| messen.koerper_berechnung.json | VT5-111..135 | 52 | 5 / 6 | 25 (5/10/10) |

`groessen.proportional_teil2_b.json` hat das Feld `thema` = groessen.proportional_teil2 (zweite Datei derselben Einheit 304). Deshalb meldet `tools/vtest_pruefen.py` zehn Dateinamen-Hinweise (VT5-101..110), sonst keine.

## Lernziel -> Teilfähigkeit (Feld `t` der Aufgaben)

- stochastik.kombinatorik, groessen.proportional_teil2 (erkennen, pruefen), koerper_darstellung, koerper_berechnung: je Lernziel gleich der Teilfähigkeit, außer:
- 304: erkennen -> begriff, pruefen -> begriff, vervielfachen -> tabelle, faktor -> faktor, graph -> graph.
- 67: dreisatz -> dreisatz, sach -> anwenden, aenderung -> aenderung, verhaeltnis -> verhaeltnis. Die Lernziele einheit und geschickt haben keine eigenen Aufgaben (laufen unter dreisatz).
- verhaeltnis, faktor und graph stehen nicht in `inhalte/plan/rollend-einheiten.json`; Ergänzung über `lz_zusatz`/`tf_zusatz` in `vtest-1/auswahl.json` (und 4 Zeilen in `tools/vtest_pruefen.py`).

## Änderungen an gemeinsamen Dateien

- `tools/vtest_pruefen.py`: +4 Zeilen in `kontext()` (lz_zusatz/tf_zusatz).
- `inhalte/mathe-profi/vtest-1/auswahl.json`: Runde "5" und Ergänzungseinträge für 53, 304, 67, 28 (Klasse 8 vermerkt), 52.

## Verlauf der Blindläufe

1. Lauf 1, VT5-001..080: alle Antworten wie Soll. Befunde: viele "zweimal"-Aufgaben in kombinatorik, Voraussetzungen außerhalb der Karten, Tests zu leicht, 065/071 ohne Zeichnung unsicher. Überarbeitet: kombinatorik 12 Aufgaben (001, 005, 006, 009, 015, 016, 017, 020, 021, 023, 025, 029), proportional_teil2 036 und 047, koerper_darstellung 051, 056, 059, 061, 063, 065, 066, 071, 076 (Klasse-8-Niveau).
2. Lauf 2, die 23 geänderten Aufgaben: 23 von 23 wie Soll, kein "zweimal". Echte zweite Lesarten geschlossen: 005, 015, 017 (Reihenfolge im Text, "Ziehung" durch "Möglichkeiten" ersetzt), 025, 029, 056, 066, 071 und 076 (Pyramide durch Kugel ersetzt, Würfel als besonderer Quader genannt).
3. Lauf 1 für VT5-081..135 (55 Aufgaben): 54 wie Soll, eine Abweichung bei VT5-081 (Leser wählte B statt D). Behoben: Option B durch eine klar falsche ersetzt, richtige Option nennt die Proportionalität, "ct" überall zu "Cent" ausgeschrieben. Tests geprüft: zu leicht waren 086, 101, 111 (Leser "leicht") sowie 091, 116, 121, 126, 131 (nicht anspruchsvoller als ihre Etappe); alle acht neu geschrieben mit zwei bis drei Schritten. Texthilfen bei 093, 095, 108, 120, 125, 129, 134, 106 (Linienstücke statt Strecke).
4. Lauf 3 (27 geänderte Aufgaben: 005, 015, 017, 025, 029, 056, 066, 071, 076, 081, 084, 086, 091, 093, 095, 101, 106, 108, 111, 116, 120, 121, 125, 126, 129, 131, 134): alle 27 wie Soll, kein "zweimal". Offen blieb nur: "Flächeninhalt eines Dreiecks" steht in keiner Lernkarte (056, vom Leser selbst als halbes Rechteck gedacht), "Linienstück" (nur Paket-Bildtext, jetzt "Linie").
5. Nach Werkstatt-Urteil 1368 und den Lehren daraus (noch nicht gelesen, Pakete `bau/blind/paket-*-4.md`, 33 Aufgaben mit geänderter Sicht):
   - Alle 27 Fehlerzeilen-Aufgaben: Zeilen stehen jetzt in einer Tabelle (`f.grafik`, typ tabelle, Kopf "Zeile | Das Kind schreibt"), Fragetext nur Einleitung und Frage, Zeilen höchstens 55 Zeichen. Umsetzung in `bau/kern_erg.py` (`_zeilen_gliedern`, aus vtest-4/kern.py übernommen). 047 und 107 trugen schon ein Bild: die Wertetabelle (047) steht jetzt im Einleitungssatz, der Graph (107) als Beschreibung im Text (Gerade von (0|0) nach (6|24)).
   - Tests nicht mehr dieselbe Rechnung wie Korrektur/Sicherung: 091 (jetzt Uhrzeit für 210 Liter), 116 (Quader gegen Würfel Kante 6), 126 (Würfel 2·2·2 gegen Rechteck 2 mal 4), 026 (zweistufig, 28 Partien -> 8 Mitglieder, dann 2 mehr).
   - Denkhilfe im Lösungsweg bei allen Rückwärts-/Umkehr-Aufgaben (16 Stück).
   - Zahl-Antworten: alle ganze Zahlen, Feldhinweis "Je Feld eine ganze Zahl" bei Feldern; keine Aufgabe mit mehreren naheliegenden Schreibweisen.
   - V15 (Ähnlichkeit): 026 und 121 mussten im Wortlaut geändert werden (Zimmer jetzt 6·4·3 m, Eimer zu 20 m², 79 m² und 4 Eimer).
   - Zweig vtest-4 (e3d8efec) in diesen Zweig gemergt; Konflikte in `vtest-1/auswahl.json` (Runden 4 und 5 beide behalten) und `tools/vtest_pruefen.py` (`zeilen_text` von vtest-4, `lz_zusatz` von vtest-5 beide drin). Runden 1a, 1b, 2, 3, 4, 5 grün.

6. Lauf 4 (33 geänderte Aufgaben, Blindleser des Koordinators): alle 33 wie Soll. Danach Gegenprüfung (Nachricht 1372) mit Nachbesserung, Pakete `bau/blind/paket-*-5.md` (33 Aufgaben mit geänderter Sicht), Lauf 5 siehe Punkt 7:
   - Rollen getauscht (der Test ist jetzt die anspruchsvollere Aufgabe; Kennungen folgen der Pool-Reihenfolge): 006/009 (kombinatorik, Menü-Optimierung ist Test), 086/089 (Auto ist Test, "welche passt zum Dreisatz" ist Sicherung), 116/119 (Rückschluss von der Oberfläche 150 ist Test), 131/134/135 (Lena-Gegenbeispiel ist Test).
   - Geschärft: 031 (zweistellige Zahlen ohne doppelte Ziffer: Anzahl und gerade), 041 (Transfer: 16 kg aus 6 kg und 10 kg, 30 € verdoppeln), 046 (Tabelle 2, 6, 8, 12 mit Fehlbild "Mitte der Preise"), 066 (zwei Quader, zwei Tiefen, zwei Oberflächen), 071 und 076 (Ansichten verknüpft, Begründung in jeder Option), 096 (Gleichung mit Geschichte), 081 (Preis je Stück gleich, zwei Wege als Tabelle).
   - Gekürzt: 001, 005, 006/009, 017, 131. 020: Äste je Knoten. 037: "einsteigen und 0 Stunden fahren" geklärt. 056: "gerades Prisma", Dreieck als halbes Rechteck. 080: Dreiecksprisma ohne "Schokopackung". 115: Begründung über Rechtecke und rechte Winkel. 126: dieselben acht Würfel werden umgebaut. 101/105: Faktor in € je kg. 106: Radfahrer statt Gefäß (weg vom Kartenbeispiel). 109: "Gefäß hat keinen Abfluss".
   - 107: Graph wird wirklich gezeigt (`f.grafik`). Weil `f.grafik` nur ein Bild trägt, gibt es keine Fehlerzeilen-Tabelle mehr; Ben liest "5 cm" ab (Zeit als Höhe), Auswahl-Aufgabe mit Typ begruenden.
   - koerper_darstellung: Dateikopf `klasse` = 8 (bauen.py).

7. Lauf 5 (33 geänderte Aufgaben nach der Gegenprüfung, Pakete `-5`): alle 33 wie Soll (33 von 33), neunmal "zweimal gelesen". Danach Nachbesserung aus der Prüfung 1374 (nur groessen.proportional_teil2, Paket `bau/blind/paket-groessen.proportional_teil2-6.md`, noch nicht gelesen):
   - VT5-041 (Test der Etappe tabelle) bot beide Rechenwege samt Ergebnis zur Wahl; jetzt zwei Felder ("16 kg kosten □ €, für 30 € bekommt man □ kg"), beide Werte (24 und 20) bestimmt das Kind selbst, keine fertigen Wege. Fehlbilder je Feld mit Rechnung.
   - Etappe begriff (Lernziele erkennen und pruefen, beide Teilfähigkeit begriff): Test ist VT5-046. VT5-036 bis 040 (Lernkarte erkennen) tragen jetzt `vorrat: true` und `vorrat_grund` (wie in vtest-3) und bleiben Vorrat. Der Pool-Eintrag "test" von VT5-036 bleibt in der Datei stehen, weil die festen Prüfungen je Lernkarte 1 + 2 + 2 verlangen; als Test gespielt wird nur 046.
   - Alle übrigen Themendateien unverändert (md5 wie vorher).

Auswertungen: `bau/blind/antworten-*.json` und `auswertung-*.txt`. Die Optionsplätze der unveränderten Aufgaben sind in `bau/plaetze-blindlauf-1.json` eingefroren (Antworten der Leser gelten weiter).

## Werkzeuge (letzter Lauf)

bauen.py (feste Prüfungen) ok, gegenrechnung.py 135 Aufgaben 0 Abweichungen, `tools/vtest_pruefen.py --runde 1a/1b/2/3/4/5` ohne Fehler (Runde 5: nur die 10 Namenshinweise), `pruefen-aufgabentexte.py vtest-5` 0 auffällig. Eigene Tabellen Punkte 1-17: `pruefung-<thema>.md`.

## Offene Zweifel

- VT5-041 (zwei Felder) ist ungelesen; ob der Weg über 16 = 6 + 10 und 30 = 2 · 15 den Lesern ohne Hinweis einfällt, zeigt erst ein Lauf.

- Die acht neuen Tests (086, 091, 101, 111, 116, 121, 126, 131) sind noch ungelesen; Schwierigkeit und Lösbarkeit zeigt erst Lauf 3. 126 (Rechteck aus 2 mal 3 Würfeln, 7 Klebestellen) ist nur im Text beschrieben, ohne Zeichnung.
- Fachwörter nur in den Lernkarten (Quotient 096, Graph/Achsen in 095 teilweise, cm³ 131/133, Rabatt 048): kommen aus den fremden Lernkarten, nicht aus den Aufgaben; in 095 wird jetzt im Text erklärt. Bei 096 steht "Quotient" nur in der Karte.
- 095 und 101 hängen an einem Bild (`f.grafik`); der Blindleser sieht nur die Textfassung des Bildes.
- 081: Option B (Leser) war inhaltlich nicht eindeutig falsch; jetzt ersetzt, aber ungelesen.
- koerper_darstellung 051..066 sind für Klasse 8 gedacht; ob die Tests dort noch zu leicht sind, entscheidet die Gegenprüfung.

## md5 (Stand dieser Abgabe)

- groessen.proportional.json `9662307c0febfb691702619e648937e7`
- groessen.proportional_teil2.json `451cc23452c716ab7f32de58a4da719b`
- groessen.proportional_teil2_b.json `b20af8baecc5b300288751158cfff723`
- messen.koerper_berechnung.json `4a5fb7a7f97b541ae8dc41deff65e27f`
- messen.koerper_darstellung.json `1ba455ef21a0bd451d52cfaf2478ec44`
- stochastik.kombinatorik.json `264917a185e3bb3d8e6272dc4ba39271`
