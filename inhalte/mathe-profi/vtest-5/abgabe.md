# Abgabe vtest-5 (Runde 5, VT5-001 bis VT5-135) für die Gegenprüfung

Branch `schreiber-vtest-5-k5` (Basis `origin/schreiber-vtest-3`). Nichts eingespielt, keine App-Änderung, vtest-3 unverändert, vtest-4 nicht angefasst. Quellen und Werkzeuge liegen in `bau/`.

## Themen

| Datei | Kennungen | Einheit | Klasse (Themendatei: Gymnasium Bayern / Realschule) | Aufgaben (test/korrektur/sicherung) |
|---|---|---|---|---|
| stochastik.kombinatorik.json | VT5-001..035 | 53 | 5 / 5 | 35 (7/14/14) |
| groessen.proportional_teil2.json | VT5-036..050 | 304 | 5 / 6 (Realschule-Einheit, Gymnasium über dieselbe Themendatei groessen.proportional) | 15 (3/6/6) |
| messen.koerper_darstellung.json | VT5-051..080 | 28 | **8** / 5 (Tests deshalb anspruchsvoller, Sprache einfach) | 30 (6/12/12) |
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

Auswertungen: `bau/blind/antworten-*.json` und `auswertung-*.txt`. Die Optionsplätze der unveränderten Aufgaben sind in `bau/plaetze-blindlauf-1.json` eingefroren (Antworten der Leser gelten weiter).

## Werkzeuge (letzter Lauf)

bauen.py (feste Prüfungen) ok, gegenrechnung.py 135 Aufgaben 0 Abweichungen, `tools/vtest_pruefen.py --runde 1a/1b/2/3/4/5` ohne Fehler (Runde 5: nur die 10 Namenshinweise), `pruefen-aufgabentexte.py vtest-5` 0 auffällig. Eigene Tabellen Punkte 1-17: `pruefung-<thema>.md`.

## Offene Zweifel

- Die acht neuen Tests (086, 091, 101, 111, 116, 121, 126, 131) sind noch ungelesen; Schwierigkeit und Lösbarkeit zeigt erst Lauf 3. 126 (Rechteck aus 2 mal 3 Würfeln, 7 Klebestellen) ist nur im Text beschrieben, ohne Zeichnung.
- Fachwörter nur in den Lernkarten (Quotient 096, Graph/Achsen in 095 teilweise, cm³ 131/133, Rabatt 048): kommen aus den fremden Lernkarten, nicht aus den Aufgaben; in 095 wird jetzt im Text erklärt. Bei 096 steht "Quotient" nur in der Karte.
- 095 und 101 hängen an einem Bild (`f.grafik`); der Blindleser sieht nur die Textfassung des Bildes.
- 081: Option B (Leser) war inhaltlich nicht eindeutig falsch; jetzt ersetzt, aber ungelesen.
- koerper_darstellung 051..066 sind für Klasse 8 gedacht; ob die Tests dort noch zu leicht sind, entscheidet die Gegenprüfung.

## md5 (Stand dieser Abgabe)

- groessen.proportional.json `e01d423564bdaa0ba8a2a1764d186ed0`
- groessen.proportional_teil2.json `fe52751a3815ba3d0dc6cc24e472fdfd`
- groessen.proportional_teil2_b.json `f4f1e3a9697c3943df92c3d0a42e40ac`
- messen.koerper_berechnung.json `162e6ed9ce213852e4d3deb7dcece3bf`
- messen.koerper_darstellung.json `7eab51766b7755213f22f2bb66006481`
- stochastik.kombinatorik.json `57ad4899968f1e5aaf15056495677ce3`
