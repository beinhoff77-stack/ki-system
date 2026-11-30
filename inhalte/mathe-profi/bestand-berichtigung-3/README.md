# Bestands-Berichtigung 3, Teil 1 – 60 Aufgaben (NICHTS eingespielt)

Stand 29.11.2026. Nur mit dem ausdrücklichen Satz des Nutzers einspielen. Gleiches Verfahren wie `bestand-berichtigung-1` und `-2`:
freigegebene Aufgaben sind unveränderlich, also je Paar neue berichtigte Aufgabe einfügen (gleiche Einheit, Lernkarte, Vorrat, Stufe, Typ,
Antworttyp, Lösung), Fehlbilder (und bei Runden-Aufgaben die Regel) schreiben, alte Aufgabe sperren (`freigegeben = false`).
Versuche, Karten-Stände und Sterne bleiben unberührt. Alle 60 Paare sind Pflicht; keins wird übersprungen.

Quellen der Funde: `../lesepruefung-bestand-1.md` (Gruppe A, 48 Paare), `../lesepruefung-bestand-lang.md` (Gruppe B, 7 Paare = die sechs
echten Mängel, der Daumensprung hat zwei Aufgaben), `../lesepruefung-rollend-1-8.md` und `../lesepruefung-rollend-9-15.md` (Gruppe C, 5 Paare).
Jeder Fund ist an Aufgabe und Erklärung der Lernkarte nachgelesen.

## Ablauf (Kennnummern zuerst)
1. **Kennnummern lesen** an der echten Datenbank: `kennnummern_lesen.sql` (nur SELECT). Je Paar eine Zeile; eintragen nur, wenn
   `treffer = 1` und `freigegeben`, `tipp_gleich`, `weg_gleich`, `fehlbilder_gleich` alle `true` sind. Die Spalte `eintrag` ist die fertige
   Zeile für `kennnummern.json`. Weicht etwas ab: Zeile an den Helfer, nicht von Hand berichtigen.
2. `python3 -I inhalte/mathe-profi/bestand-berichtigung-3/bauen.py` (Kennnummern landen in `vorschlag.json`, `ersetzt.live.id`), dann
   `python3 -I tools/bestand_berichtigung3_sql.py --pakete` (**ohne** Schalter; bricht ab, solange eine Nummer fehlt) und
   `python3 -I tools/tests/bestand_berichtigung3_test.py`.
3. Probelauf `tools/tests/aus/bestand_berichtigung3_probe.sql` → nur `PROBELAUF bestanden, ALLES zurückgerollt …` zählt; dann
   `tools/tests/aus/bestand_berichtigung3_einspielen.sql`; dann Nachkontrolle (zweiter Lauf).

**Jetziger Stand der Pakete: MIT den 60 eingetragenen Kennnummern gebaut** (Kennnummer-Probe aktiv). Der Schalter `--ohne-kennnummern` bleibt nur
für Tests (Einspiel-Paket dann gesperrt außer mit `bb3.ohne_kennnummern = 'ja'`).

## Betrieb
- **Einspielen in einer Lernpause**, ein Transaktionsaufruf (die ganze Datei, kein BEGIN/COMMIT darin), keine parallelen Inhaltsimporte.
- Voraussetzungen: RB-S, FT-S, NF-S **und VTEST-S** eingespielt. Verlangt wird der Stand NACH VTEST-S: `test_starten_intern`, `nachtest_auswahl`,
  `nachtest_stand` mit md5(prosrc) `fd87f0545441a31dd83d309d8dc73867`, `fe77413f22a7575844100f0ff0b38d29`, `a0c9666e3ce1bb5bc8426a38c3192155`
  (abgeleitet aus `tools/tests/vtest_s_einspielen.py` = Migration `20261212_vtest_s.sql`, gleich den live gelesenen Werten) und die Tabelle
  `schule.aufgabe_vtest`. Der reine NF-S-Stand wird nicht mehr angenommen (Abbruch „erst VTEST-S einspielen“).
- Freigabefilter nach VTEST-S (am Text geprüft, `tools/bestand_berichtigung3_sql.py` vtest_s_soll): Jede der drei Fassungen ist genau der NF-S-Text
  plus Einfügungen; alle NF-S-Filter `a.freigegeben` bleiben. Jede Auswahl aus `schule.aufgabe` in Test (auch im Verstehens-Modus: Flugtest,
  Nachtragstest, Korrektur), Nachtest-Auswahl und Nachtest-Stand verlangt `a.freigegeben`; einzige Stelle ohne Filter ist die Anzeige einer schon
  laufenden Testsitzung (`a.id = any(t.aufgaben)`) – die deckt die Verweisprüfung (laufende Testsitzung → Paar zurückgestellt). Gesperrte Vorgänger
  werden also in keinem Modus gezogen.
- Keiner der 60 Vorgänger darf in `schule.aufgabe_vtest` stehen (`aufgabe_id` oder `ersetzt_test`), sonst Abbruch; `aufgabe_vtest` ist im Fingerabdruck
  (unverändert) und in der Schreibprüfung (0 Zeilen).
- **Erwarteter Bericht am Live-Stand:** `neu_eingefuegt` 60, `alte_gesperrt` 60, `regeln_neu` 5 (die fünf Runden-Aufgaben behalten ihre Regel),
  `fehlbilder_neu` 148, `einheiten_geaendert` 12, `zurueckgestellt` [], `sollantworten_richtig` 60, `fehlantworten_gueltig_und_falsch` 148,
  `kennnummern_geprueft` true. Zweiter Lauf: `schon_berichtigt` 60, schreibt nichts.
- **Alle oder keins (Urteil 1264):** Ein offener Verweis auf eine alte Aufgabe (Mischkarte, laufende Testsitzung, falscher 1. Anlauf ohne Folgeversuch)
  bricht den ganzen Lauf ab; die Meldung nennt Paar und Verweis. Es gibt keinen Teillauf mehr, `zurueckgestellt` ist immer [].
- `statement_timeout` 170 s (vorher 120 s), `lock_timeout` 3 s; der Test misst die Dauer des Einspielens am Nachbau.

## Was das Paket prüft (zusätzlich zu BB1)
- **Inhaltsprobe je Paar (immer):** Erkennung über Einheit, Vorrat, Lernkarte, Antworttyp, Frage-JSON, Antworten, Lösung (Runden-Aufgaben: Platz);
  dazu müssen Tipp, Lösungsweg und genau die alten Fehlbilder (Runden-Aufgaben: aus dem RB-S-Nachtrag; Themen-Aufgaben: keine) stimmen, und
  der alte Platz darf von keiner anderen Aufgabe belegt sein. Gegenprobe Einheit, Stufe, Vorrat, Antworttyp, Teilfähigkeit – und Kennnummer,
  sobald eingetragen.
- **Kennnummer-Probe** (sobald eingetragen) wie BB2 vor der Erkennung: Zeile da, erwarteter Stand (alle Felder oben).
- **Zählprüfungen** am Ende: neu = gesperrt, Regeln/Fehlbilder = Soll, neu + fertig + zurückgestellt = alle.
- Kennungen setzen die Vergabe von BB1/BB2 fort (frei gegenüber Runden, BB1, BB2 und den vtest-Ordnern); Plätze ab `max_r + 90000` je Einheit
  im Anschluss an BB1/BB2, dabei jede Platznummer übersprungen, die in irgendeinem anderen Paket unter `tools/tests/aus` vorkommt (darum fehlen
  in Einheit 20 die Plätze 90667–90670).

## Dateien
- `inhalt.py` – die neuen Texte, Hinweise, Lösungswege, Optionen, Fehlbilder (mit Rechnung) und die Nachrechnung je Paar.
- `bauen.py` – baut `vorschlag.json` und prüft: Lösung/Stufe/Typ/Antworttyp/Vorrat/Lernkarte wie beim Vorgänger, Nachrechnung mit Brüchen,
  Fehlbilder (≠ Lösung, verschieden, Optionstext = Index, übernehmbar), `pruefen-aufgabentexte.py` (R1, R2, Hinweis H) ohne Treffer,
  verbotene Wörter je Paar (`weg`), alter Text genau einmal im Bestand, neue Frage nirgends. `--woerter` listet neue Wörter je Paar (Lesehilfe).
- `kennnummern.json` – die 60 live gelesenen Kennnummern (eingetragen).
- `vorschlag.json`, `abbildung.json` (BB3-… → endgültige Kennung, Platz, Vorgänger, Gruppe), `kennnummern_lesen.sql`.
- Paket: `tools/bestand_berichtigung3_sql.py` (importiert `tools/bestand_berichtigung1_sql.py`, ändert sie nicht),
  `tools/tests/aus/bestand_berichtigung3_probe.sql` und `…_einspielen.sql`, Test `tools/tests/bestand_berichtigung3_test.py`.

## Paare
| Paar | Gruppe | Kennung neu | Vorgänger | Lernkarte | was war falsch | was ist geändert |
|---|---|---|---|---|---|---|
| BB3-01 | A | `K8-V187` | gleichungen.bruch [18] | definitionsmenge | v steht in der Gleichung, der Text sagt nicht, was v ist (R1). | v als Geschwindigkeit ohne Wind eingeführt, (v − 5) km/h gegen den Wind erklärt. |
| BB3-02 | A | `K8-V188` | gleichungen.bruch [25] | definitionsmenge | v steht in der Gleichung, der Text sagt nicht, was v ist (R1). | v als Geschwindigkeit des Boots in ruhigem Wasser eingeführt, (v + 10) km/h mit der Strömung erklärt. |
| BB3-03 | A | `K8-V189` | gleichungen.bruch [26] | definitionsmenge | x steht in der Gleichung, der Text sagt nicht, was x zählt (R1). | x als Zahl der Personen eingeführt, x − 2 als die Zahlenden erklärt. |
| BB3-04 | A | `K8-V190` | gleichungen.bruch [40] | definitionsmenge | x steht im Bruch 480/x, der Text sagt nicht, was x zählt (R1). | „Bei x Mitfahrenden“ vor den Bruch gestellt. |
| BB3-05 | A | `K8-V191` | gleichungen.bruch [41] | definitionsmenge | v steht im Bruch, der Text sagt nicht, was v ist (R1). | v als Geschwindigkeit in ruhigem Wasser eingeführt, (v − 3) km/h gegen die Strömung erklärt. |
| BB3-06 | A | `K8-V192` | gleichungen.bruch [43] | definitionsmenge | x steht in der Gleichung ohne Bedeutung (R1); dazu überladener Text (Beckenlänge als zusätzliche Angabe). | x als Zeit der alten Leitung eingeführt, x − 2 als Zeit der neuen erklärt, Beckenlänge gestrichen; Lösungsweg angepasst. |
| BB3-07 | A | `K8-V193` | gleichungen.bruch [44] | definitionsmenge | x steht in der Gleichung, der Text sagt nicht, was x zählt (R1). | Sachlage (Busmiete + Eintritt) und „Bei x Kindern“ vor die Gleichung gestellt. |
| BB3-08 | A | `K8-V194` | gleichungen.bruch [92] | ein_bruch | x steht im Bruch ohne Bedeutung (R1); dazu zwei Zusatzangaben in einem kurzen Text (Uhrzeit und „2 Abzüge“). | Preis als 90 € für x Kinder plus 2 € je Abzug erklärt, eine Zusatzangabe (Abzüge) gestrichen, die Uhrzeit als Köder behalten. |
| BB3-09 | A | `K8-V195` | gleichungen.bruch [115] | ueber_kreuz | v steht in der Gleichung, nur eine Klammer „(zwei Fahrzeuge, gleiche Zeit)“ deutet die Lage an (R1). | Radfahrer mit v km/h und Mofa mit (v + 10) km/h eingeführt, gleiche Fahrzeit erklärt; Hinweis ergänzt. |
| BB3-10 | A | `K8-V196` | gleichungen.bruch [122] | ueber_kreuz | v steht in der Gleichung, nur eine Klammer „(zwei Läufer, gleiche Zeit)“ deutet die Lage an (R1). | Zwei Läuferinnen mit v km/h und (v + 5) km/h eingeführt, gleiche Laufzeit erklärt; Hinweis ergänzt. |
| BB3-11 | A | `K8-V197` | gleichungen.bruch [141] | ueber_kreuz | v steht in der Gleichung, der Text sagt nicht, was v ist (R1). | v als Geschwindigkeit in ruhigem Wasser, (v − 2) und (v + 2) km/h als Fahrt gegen und mit der Strömung, gleiche Fahrzeit erklärt. |
| BB3-12 | A | `K8-V198` | gleichungen.bruch [208] | scheinloesung | x steht in der Gleichung, der Text sagt nicht, was x zählt (R1). | x als Zahl der Personen eingeführt, x − 3 als die Zahlenden erklärt; Hinweis ergänzt. |
| BB3-13 | A | `K8-V199` | gleichungen.bruch [215] | scheinloesung | v steht in der Gleichung, der Text sagt nicht, was v ist (R1). | v als Geschwindigkeit ohne Wind eingeführt, (v − 5) km/h gegen den Wind erklärt; Hinweis ergänzt. |
| BB3-14 | A | `K8-V200` | gleichungen.bruch [216] | scheinloesung | x ist nicht eingeführt (R1), und ein Saftanteil von 2 ist unmöglich, ohne dass der Text das zum Thema macht. | x als Liter Wasser zu 2 Litern Saft eingeführt; der unmögliche Anteil 2 ist jetzt die zu prüfende Behauptung einer Figur, Option 2 nennt den Grund. |
| BB3-15 | A | `K8-V201` | gleichungen.bruch [230] | scheinloesung | v steht in der Gleichung, der Text sagt nicht, was v ist (R1). | v als Geschwindigkeit in ruhigem Wasser eingeführt, (v − 4) km/h gegen die Strömung erklärt. |
| BB3-16 | A | `K8-V202` | gleichungen.bruch [235] | scheinloesung | v und t stehen in der Gleichung, der Text sagt nicht, was sie sind (R1). | v als Geschwindigkeit in ruhigem Wasser und t als Fahrzeit in Stunden eingeführt. |
| BB3-17 | A | `K8-V203` | gleichungen.bruch [317] | graphisch | x ist nicht als Personenzahl eingeführt (R1), und die Schreibweise f(x) kommt in der Erklärung der Karte nicht vor. | „Bei x Personen“ eingeführt, f(x) durch den Graphen von y = 240/x und die Gerade y = 8 ersetzt (wie im Beispiel der Karte). |
| BB3-18 | A | `K8-V204` | gleichungen.bruch [318] | graphisch | v ist nicht als Geschwindigkeit eingeführt (R1), und die Schreibweise t(v) kommt in der Erklärung der Karte nicht vor. | „mit v km/h … 180/v Stunden“ eingeführt, t(v) durch den Graphen von y = 180/v und die Gerade y = 2 ersetzt. |
| BB3-19 | A | `K8-V205` | gleichungen.bruch [322] | graphisch | v ist nicht als Geschwindigkeit eingeführt (R1), und die Schreibweise t(v) kommt in der Erklärung der Karte nicht vor. | „mit v km/h … t = 120/v Stunden“ eingeführt, t(v) gestrichen. |
| BB3-20 | A | `K8-V206` | terme.bruchterme [18] | definitionsmenge | v steht im Bruch, der Text sagt nicht, was v ist (R1). | v als Geschwindigkeit in ruhigem Wasser eingeführt, (v − 6) km/h gegen die Strömung erklärt; Hinweis ergänzt. |
| BB3-21 | A | `K8-V207` | terme.bruchterme [26] | definitionsmenge | v steht im Bruch, der Text sagt nicht, was v ist (R1). | v als Geschwindigkeit ohne Wind eingeführt, (v + 10) km/h mit Rückenwind erklärt; Hinweis ergänzt. |
| BB3-22 | A | `K8-V208` | terme.bruchterme [25] | definitionsmenge | x steht im Bruch, der Text sagt nicht, was x zählt (R1). | x als Zahl der Kinder eingeführt, x + 1 (mit der Lehrerin) erklärt; Hinweis ergänzt. |
| BB3-23 | A | `K8-V209` | terme.bruchterme [40] | definitionsmenge | x steht im Bruch 1/x + 1/(x + 3), der Text sagt nicht, was x ist (R1); die Teichtiefe ist eine gewollte Zusatzangabe. | x als Zeit der ersten Pumpe in Stunden eingeführt, x + 3 erklärt; die Teichtiefe bleibt als Zusatzangabe. |
| BB3-24 | A | `K8-V210` | terme.bruchterme [41] | definitionsmenge | x steht im Bruch, der Text sagt nicht, was x zählt (R1). | Sachlage (Busmiete + Eintritt) und „Bei x Kindern“ vor den Bruch gestellt. |
| BB3-25 | A | `K8-V211` | terme.bruchterme [90] | termwert | Option 3 nennt mit „36 : 6 + 2 = 8“ eine richtige Rechnung und erklärt sie für falsch; dazu ist x nicht eingeführt (R1). | Sachlage mit „Bei x Kindern“ eingeführt, Option 3 durch einen echten Fehlweg (malnehmen statt teilen, 218 €) ersetzt. |
| BB3-26 | A | `K8-V212` | terme.bruchterme [144] | erweitern | „Hauptnenner“ (und „kgV“ im Hinweis) führt erst die spätere Karte addieren ein; der Hinweis im Feld nannte mit „z. B. 12x²“ die Lösung. | Frage als „kleinster Nenner, auf den man beide erweitern kann“ gestellt, Hinweis und Lösungsweg ohne kgV, Beispiel im Feld durch einen anderen Term ersetzt. |
| BB3-27 | A | `K8-V213` | terme.bruchterme [150] | erweitern | „Hauptnenner“ führt erst die spätere Karte addieren ein; der Hinweis im Feld nannte mit „z. B. x² + x“ die Lösung. | Frage als „kleinster Nenner, auf den man beide erweitern kann“ gestellt, Lösungsweg ohne „Hauptnenner“, Beispiel im Feld durch einen anderen Term ersetzt. |
| BB3-28 | A | `K8-V214` | terme.bruchterme [160] | erweitern | x steht nur im Bruch („pro Woche zu 3/(2x) umgegraben“), der Text sagt nicht, was x ist, und das Bild ist nicht vorstellbar (R1). | x als Zahl der Beet-Reihen eingeführt (2x Beete), der Anteil 3/(2x) als 3 umgegrabene Beete erklärt; Hinweis ergänzt. |
| BB3-29 | A | `K8-V215` | terme.bruchterme [167] | erweitern | x steht nur im Bruch („pro Tag 2/(3x) eines Buches“), der Text sagt nicht, was x ist (R1). | x als Zahl der Buchteile eingeführt (3x Kapitel), der Anteil als 2 Kapitel am Tag erklärt; Hinweis ergänzt. |
| BB3-30 | A | `K8-V216` | terme.bruchterme [168] | erweitern | x steht nur im Bruch („pro Stunde 1/(5x) eines Beckens“), der Text sagt nicht, was x ist (R1). | x als Zeit einer Pumpe in Stunden eingeführt, 5x Stunden und 1/(5x) pro Stunde für die alte Pumpe erklärt; Hinweis ergänzt. |
| BB3-31 | A | `K8-V217` | terme.bruchterme [179] | erweitern | x steht nur im Bruch („pro Stunde 1/x eines Puzzles“), der Text sagt nicht, was x ist (R1). | x als Zeit für das ganze Puzzle in Stunden eingeführt. |
| BB3-32 | A | `K8-V218` | terme.bruchterme [180] | erweitern | x steht nur im Bruch („pro Stunde 1/x und 1/(3x) eines Beckens“), der Text sagt nicht, was x ist (R1). | x als Zeit von Pumpe A in Stunden eingeführt, Pumpe B als dreimal so langsam erklärt. |
| BB3-33 | A | `K8-V219` | terme.bruchterme [181] | erweitern | x steht nur in den Brüchen 30/x und 45/(2x), der Text sagt nicht, was x ist (R1). | x als Geschwindigkeit des Busses auf der Hinfahrt eingeführt, die Rückfahrt mit doppeltem Tempo erklärt. |
| BB3-34 | A | `K8-V220` | terme.bruchterme [183] | erweitern | x ist nicht eingeführt (R1), und Text/Lösungsweg setzen „kleinster gemeinsamer Nenner“, „Hauptnenner“ und „kgV“ voraus, die erst die Karte addieren einführt. | x als Zeit einer kleinen Pumpe eingeführt, A und B als vier- und sechsmal so langsam erklärt, Frage ohne „Hauptnenner/kgV“ gestellt; Becken-Inhalt bleibt Zusatzangabe. |
| BB3-35 | A | `K8-V221` | terme.bruchterme [184] | erweitern | x steht nur im Bruch („pro Tag 3/(4x) eines Buches“), der Text sagt nicht, was x ist (R1). | x als Zahl der Buchteile eingeführt (4x Kapitel), der Anteil als 3 Kapitel am Tag erklärt. |
| BB3-36 | A | `K8-V222` | terme.bruchterme [225] | addieren | x steht nur in den Brüchen 1/x und 2/x, der Text sagt nicht, was x ist (R1). | x als Zeit von Pumpe A in Stunden eingeführt, Pumpe B als doppelt so stark erklärt. |
| BB3-37 | A | `K8-V223` | terme.bruchterme [227] | addieren | x steht nur in den Brüchen 1/x und 1/(2x), der Text sagt nicht, was x ist (R1). | x als Zeit von Pumpe A in Stunden eingeführt, Pumpe B als doppelt so langsam (2x Stunden) erklärt. |
| BB3-38 | A | `K8-V224` | terme.bruchterme [230] | addieren | x steht nur in den Brüchen 1/x und 1/(2x), der Text sagt nicht, was x ist (R1). | x als Zeit von Pumpe A in Stunden eingeführt, Pumpe B als doppelt so langsam erklärt. |
| BB3-39 | A | `K8-V225` | terme.bruchterme [320] | fehler_finden | x steht nur in den Brüchen 2/x und 3/x, der Text sagt nicht, was x ist (R1). | x als Zeit in Stunden eingeführt, in der Pumpe A zwei und Pumpe B drei Becken leert. |
| BB3-40 | A | `K8-V226` | terme.bruchterme [251] | multiplizieren | x steht in Preis und Menge, der Text sagt nicht, was x ist; „18/x Euro pro kg bei x/6 kg“ ist nicht vorstellbar (R1). | x als Gewicht des ganzen Käselaibs eingeführt (18 € für x kg), x/6 kg als ein Sechstel des Laibs erklärt; Hinweis ergänzt. |
| BB3-41 | A | `K8-V227` | terme.bruchterme [258] | multiplizieren | x steht in Preis und Länge, der Text sagt nicht, was x ist; „10/x Euro pro Meter bei x/2 Metern“ ist nicht vorstellbar (R1). | x als Länge des ganzen Stoffballens eingeführt (10 € für x m), x/2 m als die Hälfte erklärt; Hinweis ergänzt. |
| BB3-42 | A | `K8-V228` | terme.bruchterme [272] | multiplizieren | x steht in Preis und Länge, der Text sagt nicht, was x ist; „24/x Euro pro Meter bei x/3 Metern“ ist nicht vorstellbar (R1). | x als Länge des ganzen Stoffballens eingeführt (24 € für x m), x/3 m als ein Drittel erklärt. |
| BB3-43 | A | `K8-V229` | terme.bruchterme [276] | multiplizieren | x steht in Preis und Menge, der Text sagt nicht, was x ist; „4/x Euro pro Liter bei x/2 Litern“ ist nicht vorstellbar (R1). | x als Inhalt des ganzen Kanisters eingeführt (4 € für x Liter), x/2 Liter als die Hälfte erklärt. |
| BB3-44 | A | `K8-V230` | terme.bruchterme [277] | multiplizieren | x steht in der Rate 36/x km pro Minute, bevor der Text sagt, was x ist (R1). | Zuerst „genau x Minuten unterwegs“, dann die Rate „in jeder Minute 36/x km“; gleichbleibendes Tempo genannt. |
| BB3-45 | A | `K8-V231` | terme.bruchterme [306] | fehler_finden | x steht in Preis und Länge, der Text sagt nicht, was x ist; „12/x Euro pro Meter bei x/4 Metern“ ist nicht vorstellbar (R1). | x als Länge des ganzen Stoffballens eingeführt (12 € für x m), x/4 m als ein Viertel erklärt; Hinweis ergänzt. |
| BB3-46 | A | `K5A-V177` | zahlen.rechengesetze [262] | mal_ganz | Der Text sagt „denselben Betrag“; die Erklärung der Karte kennt nur „Zahlen ohne Vorzeichen“. | „Ohne Vorzeichen sind beide Zahlen gleich“; Lösungsweg und Hinweis ohne „Betrag“. |
| BB3-47 | A | `K5A-V178` | zahlen.rechengesetze [447] | umkehraufgabe_mal | Der Hinweis fragt nach „das Fache“ (die Zahl fehlt), „das (−4)-Fache“ führt die Karte nicht ein; Option 4 (4 · x = −28) hat dieselbe Lösung wie die richtige. | Satz als „Nimmt man eine Zahl x mit (−4) mal, erhält man 28“, Hinweis zum Malnehmen, Option 4 durch einen echten Fehlweg ((−4) · 28 = x) ersetzt. |
| BB3-48 | A | `K8-V232` | terme.umformen [29] | zusammenfassen | „gleichwertig“ führt die Erklärung der Karte nicht ein (schon in Welle 1 gemeldet). | Frage als „Fasse … zusammen. Welcher Term kommt heraus?“ gestellt. |
| BB3-49 | B | `K9B-V109` | abbildungen.aehnlichkeit [245] | anwendung | Der Hinweis „Das Auge ist S“ widerspricht der Figur: Die Blicklinien beider Augen kreuzen sich am Daumen, die Spitze ist der Daumen. | Situation in zwei Sätzen erklärt (abwechselnd mit beiden Augen, Blicklinien kreuzen sich am Daumen), Hinweis „Der Daumen ist der Scheitel S“. |
| BB3-50 | B | `K9B-V110` | abbildungen.aehnlichkeit [247] | anwendung | Der Hinweis „Das Auge ist S“ widerspricht der Figur: Die Blicklinien beider Augen kreuzen sich am Daumen, die Spitze ist der Daumen. | Situation in zwei Sätzen erklärt (abwechselnd mit beiden Augen, Blicklinien kreuzen sich am Daumen), Hinweis „Der Daumen ist der Scheitel S“. |
| BB3-51 | B | `K9B-V111` | abbildungen.aehnlichkeit [157] | strahlensatz1 | „Abschnitte (von S aus) 2 cm, 3 cm und 5 cm“ ist nach der Erklärung („Abschnitte ab S“) als Abstände von S lesbar; die Lösung rechnet aber Teilstücke. | Die drei Teilstücke einzeln beschrieben (von S bis zur ersten Parallele, von dort bis zur zweiten, …); Hinweis auf den Faktor 3 : 2. |
| BB3-52 | B | `K7-V157` | geometrie.kreis [93] | beweis | α steht in den Kärtchen, der Text sagt nicht, welcher Winkel α ist; M ist nicht als Mittelpunkt genannt. | „M Mittelpunkt“ und „Der Winkel bei A heißt α, also α = ∠BAC“ in den Text aufgenommen; Kärtchen unverändert (keine Figur beigelegt). |
| BB3-53 | B | `A4-V037` | gleichungen.ungleichungen [278] | grafisch | „Die Lösung hat die Form x < □“: x wird im Text nirgends eingeführt, die Einheit der Lücke ist offen. | „x ist die Zeit in Stunden seit dem Start des Läufers“ und gleichbleibendes Tempo in den Text aufgenommen. |
| BB3-54 | B | `K5A-V179` | messen.koerper_darstellung [142] | schraegbild | „(q = 1/2, ω = 45°)“: q und ω führt weder der Text noch die Karte ein (die Karte sagt „unter 45° und halb so lang“). | Klammer durch „Die Kanten nach hinten zeichnest du unter 45° und halb so lang“ ersetzt; Lösungsweg ohne q. Zusatzangabe 48 000 l bleibt (Typ pruefung). |
| BB3-55 | B | `K9A-V180` | stochastik.verknuepft [29] | verknuepfen | „nicht: hat einen Sitzplatz reserviert, aber: fährt in der 1. Klasse“ lässt sich als „nicht (A und B)“ oder als „nicht A und B“ lesen. | Ereignis eindeutig als „hat keinen Sitzplatz reserviert und fährt in der 1. Klasse“; Lösungsweg übersetzt Teil für Teil. |
| BB3-56 | C | `K8-V233` | K8-V062 | multiplizieren | Option 3 und ihr Fehlbild sagen „Kehrwert“, die Karte multiplizieren nennt das „Kehrbruch“. | „Kehrwert“ → „Kehrbruch“ in Option 3 und im Fehlbild; „Dividieren“ → „Teilen“ im Fehlbild. |
| BB3-57 | C | `K8-V234` | K8-V063 | multiplizieren | Text, Hinweis und Lösungsweg sagen „Kehrwert“, die Karte multiplizieren nennt das „Kehrbruch“. | „Kehrwert“ → „Kehrbruch“ in Text, Hinweis und Lösungsweg. |
| BB3-58 | C | `K7-V158` | K7-V118 | parallelogramm | „Das erste Kreuzprodukt ist ①“: „Kreuzprodukt“ steht in keiner Karte (die Karte sagt „über Kreuz malnehmen“) und heißt in der Mathematik etwas anderes. | „Für die Determinante nimmst du über Kreuz mal. Das erste Produkt ist ①, das zweite ②.“ |
| BB3-59 | C | `K7-V159` | K7-V084 | quartile | „Box“ und „Breite der Box“ erklärt erst die Folge-Karte boxplot; der Hinweis „Was misst die Breite der Box?“ setzt sie voraus. | „Der Abstand von Q₁ bis Q₃ beträgt 12“ statt der Box; Hinweis und Lösungsweg mit Q₁/Q₃, Fehlbilder sprachlich angepasst. |
| BB3-60 | C | `K9B-V112` | K9B-V079 | sektor | „Kreissektor“ und „Sektor“: Die Karte nennt dasselbe Ding „Kreisausschnitt“ und kennt „Sektor“ nicht. | „Kreissektor“/„Sektor“ → „Kreisausschnitt“ in Text, Hinweis und Lösungsweg. |

Zahlen je Gruppe: A 48 (gleichungen.bruch 19, terme.bruchterme 26, zahlen.rechengesetze 2, terme.umformen 1), B 7, C 5.
Lösung, Stufe, Typ, Antworttyp, Vorrat, Lernkarte sind bei allen 60 wie beim Vorgänger; **keine Lösung wurde geändert**. Wo eine Sachlage
unmöglich war (BB3-14 Saftanteil 2), ist die Unmöglichkeit jetzt der Inhalt der Aufgabe (Behauptung einer Figur), die Lösung (Option 2) bleibt.

## Inhaltliche Entscheidungen, die ich getroffen habe (bitte bestätigen)
- BB3-26/27 (Hauptnenner in erweitern): Der Hinweis **im Eingabefeld** nannte als Beispiel genau die Lösung („z. B. 12x²“, „z. B. x² + x“).
  Ich habe nur das Beispiel ersetzt (20x², 2x² + 3x); die Schablone bleibt.
- BB3-47: Option 4 „4 · x = −28“ hat dieselbe Lösung (x = −7) wie die richtige Gleichung, war also nicht eindeutig falsch → „(−4) · 28 = x“.
- BB3-25: Option 3 nannte eine richtige Rechnung falsch → echter Fehlweg „36 · 6 + 2 = 218 €“.
- BB3-06: Beckenlänge gestrichen (Text war überladen); BB3-08: „2 Abzüge“ gestrichen, Uhrzeit bleibt als Köder (Typ pruefung).
- BB3-52 (Beweis): α und M benannt, **keine Figur** beigelegt (Grafik-Format für Kreisfiguren nicht geprüft).
- Präfixe der Themen-Aufgaben nach der Hauptrunde des Themas: K8 (gleichungen.bruch, terme.bruchterme, terme.umformen), K5A
  (zahlen.rechengesetze, messen.koerper_darstellung), K9B, K7, A4, K9A.

## Nicht bestätigt
Alle in den Auftrag aufgenommenen echten Mängel der Gruppe A und B ließen sich an Aufgabe und Erklärung bestätigen (Wörter „gleichwertig“,
„Hauptnenner“ vor addieren, „Betrag“, „Fache“, f(x)/t(v) stehen in keiner Erklärung der jeweiligen Karte). Kein Fund wurde verworfen.
Nicht aufgenommen, weil der Einspielstand unklar ist: **R15-V189** („Tiefenwinkel“, Befund bestätigt) – Runde 15 ist laut
`rollend-15/einspielen.md` vielleicht noch nicht eingespielt; erst klären.

## Nachbesserung nach Urteil 1264
Lösung, Stufe, Typ, Vorrat, Antworttyp, Kennung und Platz sind bei allen Paaren unverändert.
- BB3-01…07, 20…24: Die Frage fragt jetzt, für welche Zahl der Nenner (bzw. einer der Nenner) 0 wird, statt was „ausgeschlossen“ ist. Bei 07 geht es
  um die Definitionsmenge der Gleichung, bei 24 darum, was man in den Term nicht einsetzen darf (Optionen angepasst). Bei 23 ist das Fehlbild −2
  „die Tiefe 2 mit Minus als vermeintliche Nullstelle“. Bei 12, 13 und 15 nennt der Lösungsweg die Definitionsmenge der Gleichung.
- 29, 35: „Anteil aller Kapitel“. 30–32, 34, 36–39, 06, 23: gleichmäßiges Pumpen bzw. Zufließen genannt. 36–38 fragen nach dem gemeinsamen
  Anteil pro Stunde (als Rate), 39 nennt gleich große Becken.
- 26, 34: „kleinste positive ganze Zahl, die durch 4 und durch 6 teilbar ist“ (in Hinweis, Lösungsweg und Fehlbild). 27: „Gib den Nenner ausmultipliziert an.“
- 44: Fehlbild 36x = „Nenner x weggelassen“; die richtige Option sagt „für jedes positive x“.
- 49, 50: Statt „Armlänge“ heißt es „Abstand des Daumens von der Linie zwischen den Augen“; gefragt ist die Entfernung vom Daumen.
- 53: „Bis zu welcher Zeit liegt der Läufer vorne? Die Lösung hat die Form 0 < x < □.“ Der Lösungsweg behandelt beide Abschnitte (vor und nach
  dem Start des Radfahrers). Der Antworttyp ist Zahl, eine Schablone gibt es nicht; die Ungleichung bleibt der Gegenstand der Karte grafisch.
- 58: Die Reihenfolge der Produkte ist erklärt; Fehlbild 8 = „2 · 4 statt 2 · 3“.
- Feinschliff:
  - 47: Option 4 ist jetzt „4 · x = 28“, so haben die drei falschen Optionen drei verschiedene Lösungen (32, −112, 7).
  - 57: Der Merksatz gilt nur für diesen Schritt.
  - 54: Das Fehlbild 8 sagt, dass die Kante nach hinten verkürzt wird.
  - 19: neutraler Hinweis.
  - 40–42, 45: „ein Sechstel/die Hälfte/ein Drittel/ein Viertel“ gestrichen, damit die Rechnung mit Bruchtermen nötig ist.

## Teil 2 (nicht in diesem Paket)
- **Grafik ergänzen:** BB3-17, 18, 19 und 53 gehören zu grafischen Etappen und sind ohne Grafik rein algebraisch lösbar.
- **A, „Betrag“ nur in Hinweis/Lösungsweg:** zahlen.rechengesetze [236] und 36 weitere (Liste in `lesepruefung-bestand-1.md`, Abschnitt 3).
- **A, alle Grenzfälle** aus `lesepruefung-bestand-1.md` (u. a. gleichungen.bruch [45] + 20, [58], [48] + 11, terme.bruchterme [38] + 12,
  [101] + 10, [267] „Kehrwert“ + 5, zahlen.potenzen_basis „Betrag“ im Lösungsweg [195] + 9, zahlen.natuerlich „Quersumme“ [23] + 7).
- **B:** die 39 Grenzfälle aus `lesepruefung-bestand-lang.md`.
- **C, echte Mängel ohne „Hochzahl“, noch offen:** GE3-02, GE3-V09, GE3-V11, GE3-V13 (Nachbarwinkel/Nebenwinkel, Windrose), A4-V34, A4-V35
  (Intervallklammern), Z2-V16, K5A-V147 („Wurzel“ → „Start“), K6-V079 (Kehrwert), K6-V121, K6-V125, K6-V127, K8-V085, K8-V133, K8-V098,
  K9B-V080, K9B-V081 („Kreissektor“), R5-V153, R5-V154 („q = 1/2“), R5-V025, R5-V026 („Dualzahl“), R8-V103 (Scheitel/Symmetrieachse), R15-V189.
  **Brauchen eine Entscheidung**, weil der Bericht „streichen“ oder „in eine andere Etappe verschieben“ vorschlägt (das kann ein Paar mit
  gleicher Lernkarte nicht): G2-11 (umgekehrt proportional), K5A-V109 (Subtraktion vor `subtrahieren`), K8-V090, K8-V095 (Scheitelform vor ihrer Etappe).
- **C, reine „Hochzahl“-Fälle:** S3-V015, S3-V050, S3-V053, S3-V054, R5-V083, R5-V084, R14-V012, R14-V013, R14-V015, R14-V018, R14-V020,
  R14-V021, R15-V017, R15-V019, R15-V020, R15-V021, R15-V022, R15-V025, R15-V026, R15-V028, R15-V030.

## Nicht geprüft (nur an der echten Datenbank sichtbar)
- Die Kennnummern und ob die 60 Vorgänger live noch genau den erwarteten Stand haben (Tipp, Lösungsweg, alte Fehlbilder, Teilfähigkeit, Platz).
  Die fünf Runden-Vorgänger haben im Nachbau keine Teilfähigkeit; der Test setzt sie wie live (Feld `t`, über `aufgaben_einfuegen`). Weicht
  das live ab, bricht der Probelauf mit der Feldliste ab (kein Schaden).
- Ob BB1 und BB2 live genau mit den Kennungen/Plätzen ihrer `abbildung.json` stehen und ob ein vtest-Paket eingespielt ist (Plätze sind
  statisch gegen alle Pakete geprüft).
- Anzeige in der App (neuer Hinweis im Eingabefeld bei BB3-26/27, lange Texte), offene Mischkarten/Testsitzungen zum Zeitpunkt des Laufs.
