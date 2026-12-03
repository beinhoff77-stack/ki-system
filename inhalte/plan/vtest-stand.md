# Stand der Verstehens-Runden (nur lesend zusammengestellt)

Stand 03.12.2026, Zweig `schreiber-vtest-3`. Werkstatt-Angaben nur als Nummern. Aufgabenzahlen sind aus den JSON-Dateien gezählt. Spalte "Aussage": **U** = steht in den Unterlagen (Datei genannt), **V** = meine Vermutung.

## 1. Überblick je Runde und Welle

| Runde / Welle | Themen (Aufgaben) | Summe |
|---|---|---|
| vtest-1a, Welle 1 | zahlen.potenzen_basis 20, zahlen.rechengesetze 35 | 55 |
| vtest-1a, Welle 2 | zahlen.ganz 30, geometrie.grundbegriffe 20, geometrie.ortslinien 15, zahlen.teilbarkeit 20 | 85 |
| vtest-1a, Welle 3 | gleichungen.einfach 15, groessen.einheiten 20, messen.flaechen 20 | 55 |
| vtest-1b, erste Fassung | bruch.prozent 21, gleichungen.bruch 20, messen.flaechen_vielecke 28, terme.potenzgesetze 14, zahlen.potenzen_zehner 28 | 111 |
| vtest-1b, Welle 2 | terme.bruchterme 20, gleichungen.formeln 15, terme.potenzgesetze_ganzzahlig 15 | 50 |
| vtest-1b, Welle 3 | bruch.prozent_grundwert 20, gleichungen.ungleichungen 20, zahlen.intervalle 10 | 50 |
| vtest-2 (19 Lernziele) | finanzen.zinsen 28, terme.umformen 15, terme.umformen_teil2 14, geometrie.kreis 21, zahlen.natuerlich 35 | 113 |
| vtest-3, VT3-001..126 (18 Lernziele) | messen.volumen 28, daten.darstellen 21, daten.kennwerte 14, funktionen.grundbegriffe 35, geometrie.winkel 28 | 126 |
| vtest-3, VT3-127..176 (neu, diese Runde) | gleichungen.formeln 10, zahlen.ganz 25, zahlen.potenzen_basis 15 | 50 |

Die alte vtest-1b-Fassung enthält 111 Aufgaben (zwölf Lernziele ausgewählt); die README nennt Kennungen VT1B-001..119, die Zählung der Dateien ergibt 111 (V: Rest sind Kennungen im Vorrat oder gesperrt).

## 2. Einspielpakete (`tools/tests/aus/`)

| Paket | Inhalt laut Kopfzeile | Quellen | Aussage |
|---|---|---|---|
| `vtest_w1_*.sql` | 25 Lernziele, 125 Aufgaben | 1a: potenzen_basis, rechengesetze; 1b: gleichungen.bruch; vtest-2: natuerlich, umformen | U (Kopfzeile) |
| `vtest_w1_ueberschlag_*.sql` | Regel rr.ueberschlag für 5 Aufgaben | VT1A-046..050 | U |
| `vtest_w1_austausch*.sql` | 12 Aufgaben der Welle 1 berichtigt | VT1A-031, 051; VT1B-027, 028, 030, 032, 033, 037, 039, 040; VT2-038, 098 | U |
| `vtest_w2_*.sql` | 27 Lernziele, 135 Aufgaben | 1a: ganz, grundbegriffe, ortslinien, teilbarkeit; 1b: bruchterme, formeln, potenzgesetze_ganzzahlig | U |
| `vtest_w3_*.sql` | 21 Lernziele, 105 Aufgaben | 1a: gleichungen.einfach, groessen.einheiten, messen.flaechen; 1b: ungleichungen, intervalle, prozent_grundwert | U |
| `vtest_s_*`, `vtest_s2_*` | Server-Schritt VTEST-S (Tabelle aufgabe_vtest, Schalter) | nicht Aufgaben | U |

Alle Aufgaben-Pakete tragen "nicht ohne den Satz des Nutzers ausführen". Eingespielt ist laut `tools/vtest_sql.py` (Kommentar zu `EINGEFROREN`, nur Welle 1 und 2) und `inhalte/mathe-profi/vtest-1/bericht-welle1-nachbesserung.md` ("eingespielter Stand", Austausch-Paket) mindestens Welle 1 (U). Für Welle 2 sagt der Code "eingefroren", also wohl eingespielt (V). Für Welle 3 steht kein Eintrag in `EINGEFROREN` (V: nicht eingespielt). Der Text in `vtest-1a/README.md` ("nichts eingespielt") stammt vom Stand vor der Einspielung (V).

## 3. Dokumentierter Prüfstand je Runde

**vtest-1a / 1b Welle 1 und vtest-2 Welle 1 (natuerlich, umformen, gleichungen.bruch):** geschrieben, mehrere Vorprüfungen (`vorpruefung*.md`, `korrektur-nach-vorpruefung*.md`), Gegenprüfung Urteile 1222, 1232, 1233, 1234, 1237, 1240, 1243, 1248, Lesbarkeitsprüfung (`korrektur-nach-textpruefung*.md`, `korrektur-nach-lesepruefung-w1.md`), Blindlösung mit Nachbesserung (`bericht-welle1-nachbesserung.md`: Werkstatt-Nachricht 1300, Urteile 1307, 1313), Paket gebaut und eingespielt (U).

**vtest-1a Welle 2 (ganz, grundbegriffe, ortslinien, teilbarkeit), vtest-1b Welle 2:** je Thema Bericht mit Tabelle 1-17 und Blindlösung (`bericht-welle2-*.md`, `blind-welle2-*.md`), Gegenprüfung Urteile 1273 und 1275, Blindlauf der Endfassung bestanden (Werkstatt-Nachricht 1276), Paket gebaut (U). Der 1a-README-Satz "noch ohne Gegenprüfung" ist durch die Berichte überholt (U).

**Welle 3 (1a: einfach, einheiten, flaechen; 1b: ungleichungen, intervalle, prozent_grundwert):** Berichte `bericht-welle3-*.md`, Blindlösung, Gegenprüfung Urteile 1284 und 1288, Blindlauf der Endfassung bestanden (Werkstatt-Nachricht 1285), Paket gebaut (U). Ob Welle 3 eingespielt ist, steht nicht in den Unterlagen.

**vtest-1b erste Fassung, nicht in einem Paket:** bruch.prozent (21), messen.flaechen_vielecke (28), terme.potenzgesetze (14), zahlen.potenzen_zehner (28), zusammen 91. Dokumentiert: Vorprüfungen (`vorpruefung*.md`, `korrektur-nach-vorpruefung*.md`). Offene Lehrplanfragen für zahlen.potenzen_zehner stehen in der README von vtest-1b (U). Eine Gegenprüfung oder Blindlösung ist nicht dokumentiert (U: nur gleichungen.bruch hat `korrektur-nach-gegenpruefung-*`). Ob die Themen absichtlich zurückgestellt sind oder durch potenzgesetze_ganzzahlig ersetzt werden, steht nicht da (V: terme.potenzgesetze wird von potenzgesetze_ganzzahlig abgelöst).

**vtest-2, nicht in einem Paket:** finanzen.zinsen (28), terme.umformen_teil2 (14), geometrie.kreis (21), zusammen 63. Dokumentiert: Vorprüfungen (`vorpruefung*.md`, `korrektur-nach-vorpruefung*.md`), `bestandsvergleich.md`; die Gegenprüfungsurteile 1222 bis 1248 betreffen nur natuerlich und umformen (U). Die README nennt für geometrie.kreis offene Lehrplanzweifel (Lage Gerade/Kreis etwa 50 %, Umkreis/Inkreis etwa 65 %) und verlangt dafür die Gegenprüfung (U). Die drei Einheiten sind in der Runde eingefroren, d. h. werden nicht neu gebaut (`kern.EINGEFROREN`, U).

**vtest-3, VT3-001..126 (alle fünf Einheiten, 126 Aufgaben):** geschrieben, drei Vorprüfungen mit Korrekturen (`vorpruefung*.md`, `korrektur-nach-vorpruefung*.md`), `bestandsvergleich.md`, `gegenrechnung.py` 0 Abweichungen, `tools/vtest_pruefen.py --runde 3` ohne Fehler (7 Hinweise "Regel fehlt" bei funktionen.zuordnung, siehe unten), README nennt Vorprüfung 3 als "letzte Schleife vor der Sammelprüfung" (U). Nicht dokumentiert: Gegenprüfung, Blindlösung, Lesbarkeitsprüfung `pruefen-aufgabentexte.py` (der Lauf auf vtest-3 meldet "OK", U, eigener Lauf), Paket, Eintrag in `WELLEN`.

**vtest-3, VT3-127..176 (neu):** geschrieben, eigene Tabelle 1-17, Gegenrechnung 0 Abweichungen, Prüfwerkzeuge grün, Blindlösung durch den Koordinator (50 von 50 Antworten wie Soll, 39 Aufgaben mit Befund), Überarbeitung von 26 Aufgaben, Blindpaket 2 liegt in `vtest-3/ergaenzung/blind/paket2-*.md`, zweiter Blindlauf steht aus. Kein Paket, keine Gegenprüfung.

## 4. Was laut Unterlagen fehlt, bis eingespielt werden kann

1. **Welle 3:** nach Unterlagen nur die Entscheidung und das Einspielen selbst (Paket gebaut, geprüft, Blindlauf bestanden). Ob eingespielt: offen.
2. **vtest-1b erste Fassung (91), vtest-2 Rest (63):** Gegenprüfung (Urteil), Blindlösung der Endfassung, Lesbarkeitsprüfung, Lehrplanklärung (geometrie.kreis, zahlen.potenzen_zehner), Eintrag in `WELLEN` und Bau des Pakets mit `tools/vtest_sql.py --welle`, Test `tools/tests/vtest_w*_test.py`.
3. **vtest-3 alt (126):** Sammelprüfung, Gegenprüfung, Blindlösung, Lesbarkeitsprüfung, Schwierigkeits-Gegenlesen der Stufe-3-Tests in Klasse 5 und 6 (README Punkt 11: VT3-001, 022, 036, 043, 057, 106), Lehrplan-Zweifel (README: u. a. VT3-001, 036, 043, 113, 118), Paket.
4. **vtest-3 neu (50):** zweiter Blindlauf, Gegenprüfung, Paket. Zusätzlich die App-Anpassung für Zeilenumbrüche (`white-space: pre-line` an `.lern-frage`) und der Punkt, dass `auswahl.json` die Ergänzungseinträge kennt (Prüfwerkzeug geändert, Beschreibung im Bericht).
5. **Für alle neuen Pakete:** `tools/vtest_sql.py` muss die Einheit in `WELLEN` und `AUSWAHL_NACHTRAG` bzw. `auswahl.json` kennen. Die Wellen-Zählung des Pakets (Aufgaben, Regeln, Fehlbilder, Schema-Kennzeichen) wird dort fest geprüft (U, Kopfzeile der Pakete).

## 5. Weitere Beobachtungen (V)

- 7 Hinweise im Lauf `--runde 3`: "Regel fehlt (Lernkarte hat id.funktionen.zuordnung)" bei VT3-090 und 091 und fünf weiteren (Katalog fehlt für diese Lernkarte); sie sind nicht von mir und blockieren nicht (V).
- Gleiche Lernziele mehrfach: gleichungen.formeln (vtest-1b W2 und vtest-3 neu), zahlen.ganz (vtest-1a W2 und vtest-3 neu), zahlen.potenzen_basis (vtest-1a W1 und vtest-3 neu). Es sind verschiedene Lernziele der Einheit, das Prüfwerkzeug erzwingt das (`schon_versorgt`).
- Etappenzahlen: der Auftrag nannte 5/8/5/4, die Lernkarten haben 5/11/7/4 (V: Zählfehler im Auftrag).
