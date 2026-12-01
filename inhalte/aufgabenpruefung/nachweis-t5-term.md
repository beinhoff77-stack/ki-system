# Nachweis zu T5_TERM – 111 Lücken-Aufgaben im echten App-Render

Stand 01.12.2026, Zweig `nachweis-t5` (Basis lernen-app 20d8c8f2). Werkzeug: `tools/nachweis_t5_term.py` + `tools/nachweis_t5_term.cjs` (liest nur; ändert keinen App-Code, keine Aufgaben). Roh-Ergebnisse (nicht im Repo, erzeugbar): `inhalte/aufgabenpruefung/erzeugt/nachweis-t5/ergebnis.json` (heutige App) und `ergebnis_a.json` (Simulation Weg a).

## Ergebnis in Zahlen

| | Aufgaben |
|---|---|
| von der Technikprüfung gemeldet (T5_TERM) | 111 |
| **bestätigt nicht lösbar** (App zeigt ein Termfeld; mit keiner getesteten richtigen Schreibweise kommen die Sollwerte heraus) | **111** |
| davon: nur mit einem mathematisch falschen Term „lösbar“ (Sonderfall, s. u.) | 1 |
| **doch lösbar** (mit einer richtigen Schreibweise) | **0** |
| Feld erscheint anders als von der Technikprüfung angenommen | **0** |
| Gegenprobe: zufällige, nicht gemeldete Lücken-Aufgaben mit Soll-Antwort lösbar | 30 von 30 |
| Simulation Weg (a): dieselben 111 im Kästchen-Modus lösbar | 111 von 111 |

## Methode

- Je Aufgabe wird die Bordkarte mit `lernAufgabe` aus `lernen.js` gebaut (geladen über `index.html`, lokaler Chromium, kein Netz), im Pool-Modus wie im Flug (Übung/Bonus/Expedition mit Tasten, Test-Vorräte ohne).
- Die Eingabe wird mit Playwright `fill` ins sichtbare Feld getippt (echte `input`-Ereignisse). Danach liest das Skript `auf.antwort()`: genau dieser Wert geht beim Klick auf „Prüfen“ als `antwort` an `schule_uebung_pruefen`; `auf.fehlerText()` ist die Meldung, wenn die App die Eingabe abweist.
- Der Server wird nachgebaut nach `schule.antwort_bewerten` (Migration 20261116_w150_r2): Lücken – Leerraum raus, „−“ → „-“, führendes „+“ weg, nur ganze Zahlen, Zahl für Zahl gleich Soll, Anzahl der Werte gleich Anzahl der Sollwerte (sonst „Bitte fülle alle Felder aus“). **Annahme:** die Datenbank hat dieselbe Bewertung und dieselben Sollwerte wie die Dateien (der Abgleich Register ↔ Datenbank steht aus).
- Schreibweisen je Aufgabe (nur soweit verschieden): Schablone gefüllt (so stellt es die Technikprüfung her), ohne Leerzeichen, ASCII (`x^2+3x+2`, `-`), ASCII mit Leerzeichen, gekürzt (1x → x, 0-Glieder weg), natürlich geschrieben (`(x − −1)` → `(x + 1)`), „−“ der Schablone durch „+“ ersetzt, nur Zahlen mit Leerzeichen / Semikolon / „und“. Bei Einheiten-Schablonen also z. B. „2 h 30 min“, „2h30min“, „2 30“, „2; 30“, „2 und 30“.

## Ergebnis je Schablone (Ziffern → #)

Alle Aufgaben zeigen in der heutigen App genau **ein** Feld „Dein Term“ (Platzhalter „Term eintippen“, Tasten: die Buchstaben der Schablone, ², +, −, ⌫), keinen Feldhinweis – wie die Technikprüfung annahm. „Werte“ = was die App an den Server schicken würde.

| Schablone | Aufgaben | Feld heute | Beispiel (Aufgabe, Soll) und was die App aus der Eingabe macht | Ergebnis |
|---|---|---|---|---|
| `x³ + □x² + □x + □` | 18 | 1 Termfeld | T:funktionen.ganzrational#43 (Soll [3, -1, -3]): „x³ + 3x² − 1x − 3“ → Werte [1, 3, −1, −3]; „3 −1 −3“ → abgelehnt (Fasse gleiche Glieder noch zusammen) | nicht lösbar – Anzahl der Werte passt nicht (App: 4, Soll: 3) |
| `□ und □` | 16 | 1 Termfeld | T:bruch.brueche#502 (Soll [12, 20]): „12 und 20“ → abgelehnt (Das kann ich nicht lesen); „12 20“ → abgelehnt (So kann ich das nicht prüfen) | nicht lösbar – App liest Einheit/Wort nicht als Term |
| `(x + □)²` | 8 | 1 Termfeld | T:terme.quadratische_extreme#13 (Soll [5]): „(x + 5)²“ → abgelehnt (Hier gehört eine Klammer in die Antwort,); „5“ → abgelehnt (Hier gehört eine Klammer in die Antwort,) | nicht lösbar – Term nicht lesbar bzw. Vorzeichen-Festlegung weicht ab |
| `x² + □x + □` | 8 | 1 Termfeld | T:funktionen.ganzrational#49 (Soll [10, 24]): „x² + 10x + 24“ → Werte [1, 10, 24]; „10 24“ → Werte [0, 0, 1024] | nicht lösbar – Anzahl der Werte passt nicht (App: 3, Soll: 2) |
| `□ cm und □ cm` | 8 | 1 Termfeld | T:daten.darstellen#238 (Soll [4, 5]): „4 cm und 5 cm“ → abgelehnt (Das kann ich nicht lesen); „4 5“ → abgelehnt (So kann ich das nicht prüfen) | nicht lösbar – App liest Einheit/Wort nicht als Term |
| `□ h □ min` | 6 | 1 Termfeld | T:groessen.einheiten#129 (Soll [8, 45]): „8 h 45 min“ → abgelehnt (Das kann ich nicht lesen); „8 45“ → abgelehnt (So kann ich das nicht prüfen) | nicht lösbar – App liest Einheit/Wort nicht als Term |
| `□(x − □)` | 5 | 1 Termfeld | T:terme.aufstellen#48 (Soll [2, 4]): „2(x − 4)“ → Werte [2, 1, −4]; „2 4“ → abgelehnt (Hier gehört eine Klammer in die Antwort,) | nicht lösbar – Anzahl der Werte passt nicht (App: 3, Soll: 2) |
| `□ kg □ g` | 4 | 1 Termfeld | T:groessen.einheiten#176 (Soll [4, 2]): „4 kg 2 g“ → abgelehnt (Das kann ich nicht lesen); „4 2“ → abgelehnt (So kann ich das nicht prüfen) | nicht lösbar – App liest Einheit/Wort nicht als Term |
| `□ g bis □ g` | 3 | 1 Termfeld | T:daten.normalverteilung#41 (Soll [2000, 5000]): „2000 g bis 5000 g“ → abgelehnt (Das kann ich nicht lesen); „2000 5000“ → abgelehnt (So kann ich das nicht prüfen) | nicht lösbar – App liest Einheit/Wort nicht als Term |
| `□ min bis □ min` | 3 | 1 Termfeld | T:daten.normalverteilung#34 (Soll [27, 33]): „27 min bis 33 min“ → abgelehnt (Das kann ich nicht lesen); „27 33“ → abgelehnt (So kann ich das nicht prüfen) | nicht lösbar – App liest Einheit/Wort nicht als Term |
| `□ min □ s` | 3 | 1 Termfeld | T:groessen.einheiten#128 (Soll [3, 10]): „3 min 10 s“ → abgelehnt (Das kann ich nicht lesen); „3 10“ → abgelehnt (So kann ich das nicht prüfen) | nicht lösbar – App liest Einheit/Wort nicht als Term |
| `□(x − □)² + □` | 3 | 1 Termfeld | T:funktionen.quadratisch#18 (Soll [1, 1, -5]): „1(x − 1)² − 5“ → abgelehnt (Hier gehört eine Klammer in die Antwort,); „1 1 −5“ → abgelehnt (Hier gehört eine Klammer in die Antwort,) | nicht lösbar – Term nicht lesbar bzw. Vorzeichen-Festlegung weicht ab |
| `(x − □)(x − □)(x − □)` | 2 | 1 Termfeld | T:funktionen.ganzrational#64 (Soll [-1, 1, 2]): „(x+1)(x−1)(x−2)“ → abgelehnt (Das kann ich nicht lesen); „−1 1 2“ → abgelehnt (Hier gehört eine Klammer in die Antwort,) | nicht lösbar – Term nicht lesbar bzw. Vorzeichen-Festlegung weicht ab |
| `□ cm □ mm` | 2 | 1 Termfeld | T:groessen.einheiten#45 (Soll [21, 5]): „21 cm 5 mm“ → abgelehnt (Das kann ich nicht lesen); „21 5“ → abgelehnt (So kann ich das nicht prüfen) | nicht lösbar – App liest Einheit/Wort nicht als Term |
| `□ h bis □ h` | 2 | 1 Termfeld | T:daten.normalverteilung#43 (Soll [1120, 1280]): „1120 h bis 1280 h“ → abgelehnt (Das kann ich nicht lesen); „1120 1280“ → abgelehnt (So kann ich das nicht prüfen) | nicht lösbar – App liest Einheit/Wort nicht als Term |
| `□ km □ m` | 2 | 1 Termfeld | T:groessen.einheiten#170 (Soll [3, 3]): „3 km 3 m“ → abgelehnt (Das kann ich nicht lesen); „3 3“ → abgelehnt (So kann ich das nicht prüfen) | nicht lösbar – App liest Einheit/Wort nicht als Term |
| `□ m □ cm` | 2 | 1 Termfeld | T:groessen.einheiten#168 (Soll [13, 8]): „13 m 8 cm“ → abgelehnt (Das kann ich nicht lesen); „13 8“ → abgelehnt (So kann ich das nicht prüfen) | nicht lösbar – App liest Einheit/Wort nicht als Term |
| `□(x + □)` | 2 | 1 Termfeld | T:terme.aufstellen#57 (Soll [10, 3]): „10(x + 3)“ → Werte [10, 1, 3]; „10 3“ → abgelehnt (Hier gehört eine Klammer in die Antwort,) | nicht lösbar – Anzahl der Werte passt nicht (App: 3, Soll: 2) |
| `(x + □)(x − □)` | 1 | 1 Termfeld | T:terme.aufstellen#167 (Soll [2, 2]): „(x + 2)(x − 2)“ → abgelehnt (Das kann ich nicht lesen); „2 2“ → abgelehnt (Hier gehört eine Klammer in die Antwort,) | nicht lösbar – Term nicht lesbar bzw. Vorzeichen-Festlegung weicht ab |
| `x(x + □)(x − □)` | 1 | 1 Termfeld | T:funktionen.ganzrational#71 (Soll [3, 3]): „x(x + 3)(x − 3)“ → abgelehnt (Das kann ich nicht lesen); „3 3“ → abgelehnt (Hier gehört eine Klammer in die Antwort,) | nicht lösbar – Term nicht lesbar bzw. Vorzeichen-Festlegung weicht ab |
| `x(□x + □)` | 1 | 1 Termfeld | T:terme.umformen#180 (Soll [1, 7]): „x(1x + 7)“ → Werte [1, 1, 7]; „1 7“ → abgelehnt (Hier gehört eine Klammer in die Antwort,) | nicht lösbar – Anzahl der Werte passt nicht (App: 3, Soll: 2) |
| `□ a □ m²` | 1 | 1 Termfeld | T:messen.flaechen#93 (Soll [16, 21]): „16 a 21 m²“ → abgelehnt (Das kann ich nicht lesen); „16 21“ → abgelehnt (So kann ich das nicht prüfen) | nicht lösbar – App liest Einheit/Wort nicht als Term |
| `□ bis □` | 1 | 1 Termfeld | T:daten.normalverteilung#50 (Soll [32, 38]): „32 bis 38“ → abgelehnt (Das kann ich nicht lesen); „32 38“ → abgelehnt (So kann ich das nicht prüfen) | nicht lösbar – App liest Einheit/Wort nicht als Term |
| `□ cm bis □ cm` | 1 | 1 Termfeld | T:daten.normalverteilung#38 (Soll [161, 189]): „161 cm bis 189 cm“ → abgelehnt (Das kann ich nicht lesen); „161 189“ → abgelehnt (So kann ich das nicht prüfen) | nicht lösbar – App liest Einheit/Wort nicht als Term |
| `□ cm² □ mm²` | 1 | 1 Termfeld | T:messen.flaechen#89 (Soll [35, 69]): „35 cm² 69 mm²“ → abgelehnt (Das kann ich nicht lesen); „35 69“ → abgelehnt (So kann ich das nicht prüfen) | nicht lösbar – App liest Einheit/Wort nicht als Term |
| `□ dm □ mm` | 1 | 1 Termfeld | T:groessen.einheiten#51 (Soll [6, 26]): „6 dm 26 mm“ → abgelehnt (Das kann ich nicht lesen); „6 26“ → abgelehnt (So kann ich das nicht prüfen) | nicht lösbar – App liest Einheit/Wort nicht als Term |
| `□ dm² □ cm²` | 1 | 1 Termfeld | T:messen.flaechen#98 (Soll [23, 1]): „23 dm² 1 cm²“ → abgelehnt (Das kann ich nicht lesen); „23 1“ → abgelehnt (So kann ich das nicht prüfen) | nicht lösbar – App liest Einheit/Wort nicht als Term |
| `□ m bis □ m` | 1 | 1 Termfeld | T:zahlen.wurzeln_basis#145 (Soll [5, 6]): „5 m bis 6 m“ → abgelehnt (Das kann ich nicht lesen); „5 6“ → abgelehnt (So kann ich das nicht prüfen) | nicht lösbar – App liest Einheit/Wort nicht als Term |
| `□ ml bis □ ml` | 1 | 1 Termfeld | T:daten.normalverteilung#55 (Soll [495, 505]): „495 ml bis 505 ml“ → abgelehnt (Das kann ich nicht lesen); „495 505“ → abgelehnt (So kann ich das nicht prüfen) | nicht lösbar – App liest Einheit/Wort nicht als Term |
| `□ oder □` | 1 | 1 Termfeld | T:gleichungen.potenz#201 (Soll [10, 11]): „10 oder 11“ → abgelehnt (Das kann ich nicht lesen); „10 11“ → abgelehnt (So kann ich das nicht prüfen) | nicht lösbar – App liest Einheit/Wort nicht als Term |
| `□-mal u und □-mal w` | 1 | 1 Termfeld | T:abbildungen.kongruenz#187 (Soll [5, 3]): „5-mal u und 3-mal w“ → abgelehnt (Das kann ich nicht lesen); „5 3“ → Werte [53, 0, 0] | nicht lösbar – App liest Einheit/Wort nicht als Term |
| `□x − □` | 1 | 1 Termfeld | T:terme.bruchterme#131 (Soll [3, 6]): „3x − 6“ → Werte [3, −6]; „3 6“ → Werte [0, 36] | nicht lösbar (1 nur mit falschem Term) – Term nicht lesbar bzw. Vorzeichen-Festlegung weicht ab |

## Schlüssel je Ergebnis

**Lösbar mit richtiger Schreibweise: 0.**

**Feld anders als angenommen: 0.**

**Mit keiner richtigen getesteten Schreibweise lösbar: 111** (Sonderfall dabei: T:terme.bruchterme#131 – dort ergibt der falsche Term „3x + 6“ die Sollwerte [3, 6], der richtige Term „3x − 6“ gibt [3, −6] und wird vom Server als falsch gewertet; die Schablone „□x − □“ legt „Soll = abgezogene Zahl“ fest, das Termfeld liest aber vorzeichenrichtig). Schlüssel nach Schablone:

- `x³ + □x² + □x + □` (18): T:funktionen.ganzrational#43, T:funktionen.ganzrational#45, T:funktionen.ganzrational#46, T:funktionen.ganzrational#47, T:funktionen.ganzrational#48, T:funktionen.ganzrational#57, T:funktionen.ganzrational#63, T:funktionen.ganzrational#72, T:funktionen.ganzrational#73, T:funktionen.ganzrational#74, T:funktionen.ganzrational#75, T:funktionen.ganzrational#76, T:funktionen.ganzrational#77, T:funktionen.ganzrational#78, T:funktionen.ganzrational#79, T:funktionen.ganzrational#80, T:funktionen.ganzrational#81, T:gleichungen.polynom#196
- `□ und □` (16): T:bruch.brueche#502, T:daten.standardabweichung#105, T:daten.standardabweichung#47, T:daten.standardabweichung#56, T:funktionen.folgen#151, T:funktionen.folgen#179, T:gleichungen.lgs2#201, T:groessen.verhaeltnisse#36, T:groessen.verhaeltnisse#78, T:groessen.verhaeltnisse#82, T:groessen.verhaeltnisse#88, T:groessen.verhaeltnisse#89, T:groessen.verhaeltnisse#90, T:groessen.verhaeltnisse#91, T:groessen.verhaeltnisse#92, T:trigo.pythagoras#98
- `(x + □)²` (8): T:terme.quadratische_extreme#13, T:terme.quadratische_extreme#21, T:terme.quadratische_extreme#23, T:terme.quadratische_extreme#25, T:terme.quadratische_extreme#26, T:terme.quadratische_extreme#27, T:terme.quadratische_extreme#28, T:terme.quadratische_extreme#30
- `x² + □x + □` (8): T:funktionen.ganzrational#49, T:funktionen.ganzrational#50, T:funktionen.ganzrational#51, T:funktionen.ganzrational#52, T:funktionen.ganzrational#54, T:funktionen.ganzrational#56, T:funktionen.ganzrational#62, T:terme.umformen#268
- `□ cm und □ cm` (8): T:daten.darstellen#238, T:geometrie.ortslinien#118, T:geometrie.ortslinien#120, T:geometrie.ortslinien#122, T:geometrie.ortslinien#124, T:geometrie.ortslinien#129, T:geometrie.ortslinien#136, T:trigo.pythagoras#35
- `□ h □ min` (6): T:groessen.einheiten#129, T:groessen.einheiten#135, T:groessen.einheiten#141, T:groessen.einheiten#160, T:groessen.einheiten#161, X:5-kettennachricht:d
- `□(x − □)` (5): T:terme.aufstellen#48, T:terme.aufstellen#50, T:terme.aufstellen#66, T:terme.aufstellen#68, T:terme.aufstellen#71
- `□ kg □ g` (4): T:groessen.einheiten#176, T:groessen.einheiten#182, T:groessen.einheiten#87, T:groessen.einheiten#93
- `□ g bis □ g` (3): T:daten.normalverteilung#41, T:daten.normalverteilung#60, T:daten.normalverteilung#63
- `□ min bis □ min` (3): T:daten.normalverteilung#34, T:daten.normalverteilung#42, T:daten.normalverteilung#59
- `□ min □ s` (3): T:groessen.einheiten#128, T:groessen.einheiten#132, T:groessen.einheiten#158
- `□(x − □)² + □` (3): T:funktionen.quadratisch#18, T:funktionen.quadratisch#19, T:funktionen.quadratisch#29
- `(x − □)(x − □)(x − □)` (2): T:funktionen.ganzrational#64, T:funktionen.ganzrational#66
- `□ cm □ mm` (2): T:groessen.einheiten#45, T:groessen.einheiten#48
- `□ h bis □ h` (2): T:daten.normalverteilung#43, T:daten.normalverteilung#62
- `□ km □ m` (2): T:groessen.einheiten#170, X:5-roemerstrasse:b
- `□ m □ cm` (2): T:groessen.einheiten#168, T:groessen.einheiten#43
- `□(x + □)` (2): T:terme.aufstellen#57, T:terme.aufstellen#65
- `(x + □)(x − □)` (1): T:terme.aufstellen#167
- `x(x + □)(x − □)` (1): T:funktionen.ganzrational#71
- `x(□x + □)` (1): T:terme.umformen#180
- `□ a □ m²` (1): T:messen.flaechen#93
- `□ bis □` (1): T:daten.normalverteilung#50
- `□ cm bis □ cm` (1): T:daten.normalverteilung#38
- `□ cm² □ mm²` (1): T:messen.flaechen#89
- `□ dm □ mm` (1): T:groessen.einheiten#51
- `□ dm² □ cm²` (1): T:messen.flaechen#98
- `□ m bis □ m` (1): T:zahlen.wurzeln_basis#145
- `□ ml bis □ ml` (1): T:daten.normalverteilung#55
- `□ oder □` (1): T:gleichungen.potenz#201
- `□-mal u und □-mal w` (1): T:abbildungen.kongruenz#187
- `□x − □` (1): T:terme.bruchterme#131

Aufteilung: 61 Aufgaben mit Einheiten- oder Wort-Schablone („□ h □ min“, „□ und □“, „□ min bis □ min“ …), 50 mit Term-Schablone, die einen festen Anteil oder eine Klammer mit „− □“ enthält.

## Ursache

`lernIstTermVorlage` (lernen.js, Zeile 3507) prüft nur den **Zeichenvorrat**: mindestens ein Kleinbuchstabe und sonst nur □, Leerzeichen, + − · ( ) ² ³ und Kleinbuchstaben. Damit gelten „□ h □ min“, „□ und □“, „□ cm und □ cm“ (Buchstaben „h“, „min“, „und“) genauso als Term wie „□x² + □x + □“; `lernAufgabe` (Zeilen 3591 und 3612 ff.) baut dann das freie Feld „Dein Term“, und `lernTermWerte` (Zeile 3481) liest daraus Koeffizienten: Wörter und Einheiten sind für `lernPoly` kein Term („lesen“); bei Schablonen mit festem Anteil („x² + □x + □“, „(x + □)²“, „□(x − □)“) liefert `lernVorlage` für jedes feste Glied einen zusätzlichen Wert (die 1 vor x²) – Anzahl und Vorzeichen passen dann nicht zu den Sollwerten (bei „□x − □“: Soll 6 = abgezogene Zahl, App liefert −6).

Weitere Stellen mit derselben Prüfung: Zeile 3633 (Zahlen-Tastenfeld für Lücken entfällt bei „Term“ – die betroffenen Aufgaben bekommen in der Übung auch kein Zahlentastenfeld), Zeilen 5033/5039 (Rückmeldung „gleichwertig, aber nicht ausgeklammert“). Spiegel im Werkzeug: `ist_term_vorlage` in `tools/aufgaben_technik.py`.

## Weg (a): App-Korrektur

**Regel:** Eine Schablone ist nur dann eine Term-Vorlage, wenn jeder Buchstabe unmittelbar nach einem □ steht (Koeffizient-Kästchen, also „□x“, „□ab“, „□b(□a + □)“) und kein „−“ unmittelbar vor einem □ steht. Alles andere wird wie jede Lücken-Schablone mit je einem Zahlenkästchen gezeigt (und bekommt das Zahlen-Tastenfeld).

- Von 487 Lücken-Aufgaben mit heutiger Term-Vorlage in 51 Schablonen blieben **376 Aufgaben in 19 Schablonen** Term (`□(□x + □)`, `□a + □`, `□ab`, `□ab + □a + □b + □`, `□a²`, `□a² + □a`, `□a³`, `□b(□a + □)`, `□n + □`, `□x`, `□x + □`, `□x + □y`, `□x(□x + □)`, `□xy`, `□x²`, `□x² + □`, `□x² + □x`, `□x² + □x + □`, `□x³ + □x² + □x + □`) – das sind genau die, die die Technikprüfung als lesbar bestätigt hat; **111 Aufgaben in 32 Schablonen** würden Kästchen-Lücken. Die Regel trennt exakt die gemeldeten von den nicht gemeldeten Schablonen: **ja**.
- Simulation im selben Verfahren (lernen.js nur in der Leitung mit der neuen Regel ausgeliefert, Datei unverändert): alle 111 gemeldeten Aufgaben zeigen Kästchen (z. B. „[ ] h [ ] min“, „[ ]-mal u und [ ]-mal w“) und sind mit den Sollzahlen lösbar: **111 von 111**; die 15 Gegenprobe-Aufgaben mit echter Term-Vorlage zeigen weiter das Termfeld und bleiben lösbar (15 von 15).
- Risiko für die zu Recht als Term gelesenen Schablonen: gering – alle bestehenden Schablonen mit Koeffizient-Kästchen bleiben unverändert (Zählung oben). Künftig geschriebene Aufgaben mit festem Anteil („x² + □x + □“) würden Kästchen zeigen; das ist dort die lösbare Form. Offen: ob eine Term-Eingabe mit festem Anteil erwünscht wäre – dann müsste `lernVorlage` die festen Glieder auslassen (größerer Eingriff, eigene Tests).
- Folge für den Text: 11 der gemeldeten Aufgaben haben einen Feldhinweis „Tippe den Term ein, z. B. …“ (ohne „ganzen“), der beim Termfeld ausgeblendet war; im Kästchen-Modus würde er sichtbar und wäre irreführend (`LERN_HINWEIS_GANZER_TERM` erfasst nur „den ganzen Term“). Regex erweitern oder Hinweis ändern: T:funktionen.quadratisch#18, T:funktionen.quadratisch#19, T:funktionen.quadratisch#29, T:terme.aufstellen#48, T:terme.aufstellen#50, T:terme.aufstellen#57, T:terme.aufstellen#65, T:terme.aufstellen#66, T:terme.aufstellen#68, T:terme.aufstellen#71, T:terme.umformen#268.
- Mitzuändern: `lernIstTermVorlage` (lernen.js), `ist_term_vorlage` in `tools/aufgaben_technik.py` (Spiegel), `tools/tests/kinderansicht_test.cjs` (prüft den Spiegel); danach Technikprüfung neu (T5_TERM sollte 0 melden). Kein Eingriff in Aufgaben oder Datenbank. Service-Worker-Cache (`sw.js`) beachten.

## Weg (b): Aufgaben sperren

`python3 -I tools/aufgaben_kennzahlen.py --sperren <liste>` (ändert nichts):

**Alle 111 sperren** (je Pool: bonus 3, expedition 2, korrektur 7, sicherung 22, test 3, uebung 74)

```
# Was wäre, wenn 111 Aufgaben gesperrt würden

Etappen vollständig vorher: 675 von 675; nachher: 672 von 675; es kippen 3.

Gesperrt je Pool: bonus 3, expedition 2, korrektur 7, sicherung 22, test 3, uebung 74

| Thema | Etappe | Grund danach |
|---|---|---|
| funktionen.ganzrational | ausmultiplizieren | kein test, kein korrektur, kein sicherung |
| funktionen.quadratisch | scheitel | kein test |
| terme.quadratische_extreme | ergaenzen | kein test |
```

**Nur die 38 Aufgaben dieser drei Etappen sperren** (die übrigen 73 kippen für sich keine Etappe):

```
# Was wäre, wenn 38 Aufgaben gesperrt würden

Etappen vollständig vorher: 675 von 675; nachher: 672 von 675; es kippen 3.

Gesperrt je Pool: korrektur 5, sicherung 11, test 3, uebung 19

| Thema | Etappe | Grund danach |
|---|---|---|
| funktionen.ganzrational | ausmultiplizieren | kein test, kein korrektur, kein sicherung |
| funktionen.quadratisch | scheitel | kein test |
| terme.quadratische_extreme | ergaenzen | kein test |
```

**Nur die übrigen 73 sperren:**

```
# Was wäre, wenn 73 Aufgaben gesperrt würden

Etappen vollständig vorher: 675 von 675; nachher: 675 von 675; es kippen 0.

Gesperrt je Pool: bonus 3, expedition 2, korrektur 2, sicherung 11, uebung 55
```

- Verlust bei Sperrung aller 111: 3 von 675 Etappen verlören ihren vollständigen Vorrat – `funktionen.ganzrational` / ausmultiplizieren (Test, Korrektur und Sicherung weg), `funktionen.quadratisch` / scheitel (Test weg), `terme.quadratische_extreme` / ergaenzen (Test weg). Dazu verschwinden Übungen (74) und Sicherungen (22) in anderen Etappen, ohne dass dort eine Etappe kippt.
- Sperren behebt die Ursache nicht: jede neue Aufgabe mit Einheiten-Schablone („□ h □ min“) zeigt wieder ein unlösbares Termfeld.

## Gegenprobe: 30 nicht gemeldete Lücken-Aufgaben

Zufallsauswahl (Zahl 20261201), je Schablone (Ziffern → #) höchstens eine, davon 15 mit Term-Vorlage (Technikprüfung: lesbar) und 15 mit gewöhnlichen Kästchen. Eingabe: bei Term-Vorlage dieselben Schreibweisen wie oben, bei Kästchen die Sollzahlen je Kästchen.

| Schlüssel | Pool | Schablone | Feld | Soll | Schreibweisen, die zum Soll führen | führen nicht zum Soll |
|---|---|---|---|---|---|---|
| T:terme.bruchterme#173 | uebung | `□x` | term | [2] | 1 von 2: Schablone gefüllt | nur Zahlen, Leerzeichen |
| T:terme.aufstellen#115 | sicherung | `□n + □` | term | [2, 6] | 2 von 5: Schablone gefüllt, ohne Leerzeichen | nur Zahlen, Leerzeichen, nur Zahlen, Semikolon, nur Zahlen, „und“ |
| T:terme.umformen#113 | korrektur | `□x² + □x` | term | [-12, 42] | 4 von 7: Schablone gefüllt, ohne Leerzeichen, ASCII (^2, -, ohne Leerzeichen), ASCII mit Leerzeichen | nur Zahlen, Leerzeichen, nur Zahlen, Semikolon, nur Zahlen, „und“ |
| T:terme.umformen#260 | sicherung | `□x² + □` | term | [1, -81] | 5 von 8: Schablone gefüllt, ohne Leerzeichen, ASCII (^2, -, ohne Leerzeichen), ASCII mit Leerzeichen, gekürzt (1x→x, 0-Glieder weg) | nur Zahlen, Leerzeichen, nur Zahlen, Semikolon, nur Zahlen, „und“ |
| T:terme.umformen#12 | uebung | `□x + □y` | term | [3, 5] | 2 von 5: Schablone gefüllt, ohne Leerzeichen | nur Zahlen, Leerzeichen, nur Zahlen, Semikolon, nur Zahlen, „und“ |
| T:terme.aufstellen#79 | uebung | `□x + □` | term | [4, 2] | 2 von 5: Schablone gefüllt, ohne Leerzeichen | nur Zahlen, Leerzeichen, nur Zahlen, Semikolon, nur Zahlen, „und“ |
| T:terme.umformen#41 | uebung | `□a³` | term | [6] | 2 von 3: Schablone gefüllt, ASCII (^2, -, ohne Leerzeichen) | nur Zahlen, Leerzeichen |
| T:terme.umformen#196 | uebung | `□(□x + □)` | term | [6, 5, 6] | 2 von 5: Schablone gefüllt, ohne Leerzeichen | nur Zahlen, Leerzeichen, nur Zahlen, Semikolon, nur Zahlen, „und“ |
| T:terme.umformen#10 | uebung | `□a² + □a` | term | [1, 7] | 5 von 8: Schablone gefüllt, ohne Leerzeichen, ASCII (^2, -, ohne Leerzeichen), ASCII mit Leerzeichen, gekürzt (1x→x, 0-Glieder weg) | nur Zahlen, Leerzeichen, nur Zahlen, Semikolon, nur Zahlen, „und“ |
| T:terme.umformen#43 | uebung | `□xy` | term | [81] | 1 von 2: Schablone gefüllt | nur Zahlen, Leerzeichen |
| T:terme.bruchterme#175 | uebung | `□x²` | term | [2] | 2 von 3: Schablone gefüllt, ASCII (^2, -, ohne Leerzeichen) | nur Zahlen, Leerzeichen |
| T:terme.umformen#188 | sicherung | `□x(□x + □)` | term | [1, 5, 9] | 3 von 6: Schablone gefüllt, ohne Leerzeichen, gekürzt (1x→x, 0-Glieder weg) | nur Zahlen, Leerzeichen, nur Zahlen, Semikolon, nur Zahlen, „und“ |
| T:terme.umformen#4 | uebung | `□a + □` | term | [12, 4] | 2 von 5: Schablone gefüllt, ohne Leerzeichen | nur Zahlen, Leerzeichen, nur Zahlen, Semikolon, nur Zahlen, „und“ |
| T:terme.umformen#38 | uebung | `□ab` | term | [72] | 1 von 2: Schablone gefüllt | nur Zahlen, Leerzeichen |
| T:terme.umformen#136 | uebung | `□ab + □a + □b + □` | term | [1, 3, 2, 6] | 3 von 6: Schablone gefüllt, ohne Leerzeichen, gekürzt (1x→x, 0-Glieder weg) | nur Zahlen, Leerzeichen, nur Zahlen, Semikolon, nur Zahlen, „und“ |
| T:bruch.brueche#109 | sicherung | `□` | 1 Kästchen | [25] | 1 von 1: Soll-Zahlen je Feld | – |
| T:gleichungen.wurzel#36 | uebung | `a) □ ≤ x ≤ □; b) x = □` | 3 Kästchen | [2, 10, 6] | 1 von 1: Soll-Zahlen je Feld | – |
| T:zahlen.reell#77 | uebung | `□ s < t < □ s` | 2 Kästchen | [3, 4] | 1 von 1: Soll-Zahlen je Feld | – |
| T:messen.koerper_darstellung#160 | uebung | `q = □/□` | 2 Kästchen | [2, 3] | 1 von 1: Soll-Zahlen je Feld | – |
| T:abbildungen.vektoren#55 | uebung | `A′(□ | □); C′(□ | □)` | 4 Kästchen | [-1, 4, 0, 6] | 2 von 2: Soll-Zahlen je Feld, Soll-Zahlen je Feld, ASCII-Minus | – |
| T:trigo.pythagoras#41 | uebung | `a) □ cm; b) □ cm; c) □ cm²` | 3 Kästchen | [15, 36, 54] | 1 von 1: Soll-Zahlen je Feld | – |
| T:funktionen.ganzrational#215 | uebung | `f(x) = (x + □)(x − □)` | 2 Kästchen | [2, 4] | 1 von 1: Soll-Zahlen je Feld | – |
| T:abbildungen.vektoren#74 | uebung | `v = (□ | □); B′(□ | □); C′(□ | □)` | 6 Kästchen | [3, -2, 5, -2, 3, 1] | 2 von 2: Soll-Zahlen je Feld, Soll-Zahlen je Feld, ASCII-Minus | – |
| V:VT2-031 | test | `mindestens □ Glieder, höchstens □ Glieder` | 2 Kästchen | [2, 3] | 1 von 1: Soll-Zahlen je Feld | – |
| V:VT1B-081 | sicherung | `Fehler in Zeile □, richtig: 4 · 10⁻⁶ = □ · 10⁻⁷` | 2 Kästchen | [2, 40] | 1 von 1: Soll-Zahlen je Feld | – |
| T:trigo.rechtwinklig#125 | uebung | `a) □ cm; b) □ cm` | 2 Kästchen | [52, 497] | 1 von 1: Soll-Zahlen je Feld | – |
| X:8-saftbar:c | expedition | `□ l vom 40-%-Getränk und □ l vom 100-%-Saft` | 2 Kästchen | [5, 5] | 1 von 1: Soll-Zahlen je Feld | – |
| T:zahlen.ganz#177 | uebung | `(−18) + □ = −5` | 1 Kästchen | [13] | 1 von 1: Soll-Zahlen je Feld | – |
| T:abbildungen.vektoren#49 | uebung | `P′(□ | □)` | 2 Kästchen | [-2, 3] | 2 von 2: Soll-Zahlen je Feld, Soll-Zahlen je Feld, ASCII-Minus | – |
| T:funktionen.trig#259 | uebung | `a = □; b = □; d = □` | 3 Kästchen | [3, 2, 3] | 1 von 1: Soll-Zahlen je Feld | – |

Ergebnis: **30 von 30** mit der Soll-Antwort lösbar; kein Fall, den die Technikprüfung übersieht. Bei den Term-Aufgaben scheitert erwartungsgemäß nur „nur Zahlen“ (Zahlen ohne Term werden nicht als Term gelesen; bei diesen Aufgaben steht der Hinweis „Tippe den Term ein“ meist dabei). **Grenze:** 30 von 4408 nicht gemeldeten Lücken-Aufgaben; die Aussage „das Werkzeug übersieht nichts“ gilt für diese Stichprobe (bei 0 Treffern in 30 liegt die Fehlerquote mit 95 % Sicherheit unter etwa 10 %). Die 376 nicht gemeldeten Term-Aufgaben prüft die Technikprüfung ohnehin vollständig (mit demselben Lese-Code, gefüllte Schablone); die Gegenprobe bestätigt dort auch weitere Schreibweisen.

## Empfehlung

**Weg (a).** Die Ursache ist eine zu grobe Regel in der App, nicht ein Fehler in den 111 Aufgaben; (a) macht alle 111 lösbar, lässt die echten Term-Aufgaben unverändert und kippt keine Etappe, während (b) drei Etappen (Test/Korrektur/Sicherung) verliert und die Ursache stehen lässt. Vor dem Einspielen: die elf „Tippe den Term ein“-Hinweise, Technikprüfung und Kinderansicht-Test neu, Service-Worker-Version.

## Nicht geprüft

- Die Datenbank: weder Sollwerte noch `antwort_bewerten` live gelesen (Annahme: wie Dateien und Migration 20261116; spätere Migrationen nicht auf Änderungen an der Lücken-Bewertung durchgesehen); Register ↔ Datenbank-Abgleich steht aus.
- Echtes Tippen auf einem Gerät: Tastenfeld/Systemtastatur, Auto-Korrektur, „²“ auf der Handytastatur; getippt wurde per `fill` im Desktop-Chromium.
- Weitere Schreibweisen (z. B. „2:30 h“, „150 min“, „2,5 h“, ausgeschriebene Einheiten); bei Einheiten-Schablonen lehnt die App alles ab, was `lernPoly` nicht als Polynom liest – die Aussage gilt also für jede Schreibweise, die kein Polynom ist; bei den Polynom-Schablonen wurde zusätzlich die natürliche Schreibweise geprüft.
- Der Kästchen-Modus (Weg a) nur über die Simulation mit Sollzahlen, nicht mit fehlerhaften Eingaben und nicht auf dem Server.
- Test- und Mischkarten-Pfad der App (Optionen mischen, Kurskorrektur) für Lücken nicht gesondert; Lernkarte, Kopf und Tastenfeld unten fehlen wie in der Kinderansicht.
