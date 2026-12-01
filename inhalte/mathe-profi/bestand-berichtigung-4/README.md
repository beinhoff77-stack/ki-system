# Bestands-Berichtigung 4 – 13 Aufgaben, Klasse 8 (NICHTS eingespielt, Kennnummern FEHLEN noch)

Stand 01.12.2026. Nur mit dem ausdrücklichen Satz des Nutzers einspielen. Gleiches Verfahren wie `bestand-berichtigung-3` (Teil 1):
freigegebene Aufgaben sind unveränderlich, also je Paar neue berichtigte Aufgabe einfügen (gleiche Einheit, Lernkarte, **Vorrat**, Stufe, Typ,
Antworttyp, Teilfähigkeit), Fehlbilder schreiben, alte Aufgabe sperren (`freigegeben = false`). Versuche, Karten-Stände und Sterne bleiben unberührt.
Alle 13 Paare sind Pflicht (alle oder keins).

Quelle der Funde: `../lesepruefung-bestand-2-kind2.md` (nur die echten Mängel aus dem Auftrag; alle Grenzfälle und die 38 Fälle
`funktionen.linear` „Tippe den Term ein“ bleiben liegen – Letzteres war ein Fehlalarm). Jeder Fund ist an Aufgabe und Erklärung der Lernkarte nachgelesen
und nachgerechnet (`nachrechnen.py`).

## Ablauf (Kennnummern zuerst)
1. **Kennnummern lesen** an der echten Datenbank: `kennnummern_lesen.sql` (nur SELECT). Je Paar eine Zeile; eintragen nur, wenn `treffer = 1`,
   `freigegeben`, `tipp_gleich`, `weg_gleich`, `fehlbilder_gleich` alle `true` und `in_aufgabe_vtest` = `false` sind; `vorrat` muss der Spalte
   „Vorrat“ unten gleichen. Die Spalte `eintrag` ist die fertige Zeile für `kennnummern.json`. Weicht etwas ab: Zeile an den Helfer, nicht von Hand berichtigen.
2. `python3 -I inhalte/mathe-profi/bestand-berichtigung-4/bauen.py` (Kennnummern landen in `vorschlag.json`, `ersetzt.live.id`), dann
   `python3 -I tools/bestand_berichtigung4_sql.py --pakete` (bricht ab, solange eine Nummer fehlt; schreibt die zwei Pakete, `abbildung.json` und
   `kennnummern_lesen.sql`) und `python3 -I tools/tests/bestand_berichtigung4_test.py`.
3. Probelauf `tools/tests/aus/bestand_berichtigung4_probe.sql` → nur `PROBELAUF bestanden, ALLES zurückgerollt …` zählt; dann
   `tools/tests/aus/bestand_berichtigung4_einspielen.sql`; dann Nachkontrolle (zweiter Lauf: `schon_berichtigt` 13, schreibt nichts).

**Jetziger Stand: Kennnummern NICHT eingetragen, darum gibt es noch keine Paket-Dateien und keine `abbildung.json`** (anders als BB3 gibt es kein
Paket „ohne Kennnummern“ auf der Platte; der Schalter `--ohne-kennnummern` baut nur im Speicher für Übersicht und Test).

## Betrieb
- Paket = das BB3-Paket (`tools/bestand_berichtigung3_sql.py`, nur importiert, unverändert) unter dem Namen BB4: gleiche Voraussetzungen (RB-S, FT-S, NF-S,
  **VTEST-S** mit den drei md5-Werten aus `bestand-berichtigung-3/README.md`, Tabelle `schule.aufgabe_vtest`), Inhaltsprobe, Kennnummer-Probe, Lernpause,
  alle oder keins (offener Verweis bricht ab), `statement_timeout` 170 s, `lock_timeout` 3 s, Zählprüfungen.
- **Erwarteter Bericht am Live-Stand:** `neu_eingefuegt` 13, `alte_gesperrt` 13, `regeln_neu` 0, `fehlbilder_neu` 39, `einheiten_geaendert` 3 (16, 27, 40),
  `zurueckgestellt` [], `sollantworten_richtig` 13, `fehlantworten_gueltig_und_falsch` 39, `kennnummern_geprueft` true.
- **Vorrat:** Jede neue Aufgabe kommt in den Vorrat der alten (Spalte unten, je Paar Vorrat alt = neu; geprüft in `bauen.py`, im Erzeuger und im Test).
  Das Paket prüft (aus BB1), dass die Zahl freigegebener Aufgaben je Einheit/Lernkarte/Vorrat und die Lernkarten-Regeln gleich bleiben. **BB4-03** ist im
  Bestand die einzige Test-Aufgabe der Etappe `umdrehen` (laut Gegenprüfung u. a. Datenbank-id 16393): Nach dem Einspielen ist genau die berichtigte
  Fassung die eine freigegebene Test-Aufgabe (am Nachbau geprüft: vorher 1, nachher 1, nachher die neue).
- **VTEST-W3 (offen, bitte entscheiden):** `tools/tests/aus/vtest_w3_einspielen.sql` setzt für Einheit 27/umdrehen eine Verstehens-Test-Aufgabe mit
  `ersetzt_test` = genau diesem Vorgänger von BB4-03 (erkannt über Frage und Antworten, ohne Freigabefilter).
  - Ist VTEST-W3 **schon eingespielt**, zeigt `kennnummern_lesen.sql` bei BB4-03 `in_aufgabe_vtest = true`, und das Paket bricht ab (BB3-Regel: kein
    Vorgänger in `aufgabe_vtest`). Dann braucht es eine Entscheidung (z. B. BB4-03 herausnehmen oder die Regel für `ersetzt_test` lockern und den Verweis
    umhängen) – nicht von Hand umgehen.
  - Ist VTEST-W3 **noch nicht eingespielt** und BB4 kommt zuerst, findet W3 den gesperrten Vorgänger weiter (ohne Freigabefilter) und trägt ihn als
    `ersetzt_test` ein (kein Abbruch; nur der Bericht `alte_testaufgaben_freigegeben` ist um 1 kleiner). Im bisherigen Modus ist dann die berichtigte BB4-Aufgabe der Test, im Verstehens-Modus die W3-Aufgabe. Sauberer wäre, W3 vorher auf
    den Inhalt der berichtigten Fassung umzustellen (nicht Teil dieses Auftrags).

## Paare
Vorgänger sind alle Themen-Aufgaben (`inhalte/themen/<thema>.json`, Index in `aufgaben[]`). Kennung und Platz vergibt der Erzeuger im Anschluss an
BB1–BB3 (Stand der Übersicht `python3 -I tools/bestand_berichtigung4_sql.py --ohne-kennnummern`; endgültig in `abbildung.json`).

| Paar | Kennung neu | Platz neu | Vorgänger | Lernkarte | Vorrat alt = neu | was war falsch | was ist geändert |
|---|---|---|---|---|---|---|---|
| BB4-01 | `A4-V038` | 27/90647 | gleichungen.ungleichungen [48] | umdrehen | uebung | „12 > 6“ und „−12 < −6“ beide wahr | „−12 < −6“ → „−12 > −6“ (Vorzeichen des Faktors vergessen), „12 = 6“ → „−6 > −3“ (Zahlen nicht malgenommen) |
| BB4-02 | `A4-V039` | 27/90648 | gleichungen.ungleichungen [53] | umdrehen | uebung | „−1 > −9“ und „1 < 9“ beide wahr | „1 < 9“ → „1 > 9“ (nicht malgenommen), „−1 = −9“ → „−1 > 9“ (nur links malgenommen; bei (−1) fiele „Vorzeichen vergessen“ mit „nicht malgenommen“ zusammen) |
| BB4-03 | `A4-V040` | 27/90649 | gleichungen.ungleichungen [61] | umdrehen | **test** | „−10 > −25“ und „10 < 25“ beide wahr | „−10 = −25“ → „2 > 5“, „10 < 25“ → „10 > 25“ |
| BB4-04 | `A4-V041` | 27/90650 | gleichungen.ungleichungen [62] | umdrehen | korrektur | „−4 > −6“ und „4 < 6“ beide wahr | „−4 = −6“ → „2 > 3“, „4 < 6“ → „4 > 6“ |
| BB4-05 | `A4-V042` | 27/90651 | gleichungen.ungleichungen [64] | umdrehen | korrektur | „2 > 0“ und „−2 < 0“ beide wahr | „−2 < 0“ → „−2 > 0“, „2 = 0“ → „−8 > 0“ |
| BB4-06 | `A4-V043` | 27/90652 | gleichungen.ungleichungen [66] | umdrehen | sicherung | „−15 > −45“ und „15 < 45“ beide wahr | „−15 = −45“ → „3 > 9“, „15 < 45“ → „15 > 45“ |
| BB4-07 | `A4-V044` | 27/90653 | gleichungen.ungleichungen [69] | umdrehen | sicherung | „4 > −1“ und „−4 < 1“ beide wahr | „−4 < 1“ → „−4 > 1“, „4 = −1“ → „−12 > 3“ |
| BB4-08 | `A4-V045` | 27/90654 | gleichungen.ungleichungen [77] | umdrehen | uebung | „3 > −4“ und „−3 < 4“ beide wahr | „3 = −4“ → „−9 > 12“, „−3 < 4“ → „−3 > 4“ |
| BB4-09 | `F1-V021` | 16/90744 | funktionen.grundbegriffe [83] | mengen | uebung | „mindestens 2 €“ ist auch wahr (Taxi) | Option 1 → „Falsch: Der Preis ist immer 6 €, weil 4 € + 2 € = 6 € sind.“ |
| BB4-10 | `A4-V046` | 27/90655 | gleichungen.ungleichungen [311] | sachaufgabe | uebung | 32,7 exakt, Text verlangt „abrunden“; Toleranz 0,1 nahm 32,8 an (73 + 328 = 401 kg) | Rundungssatz gestrichen, Toleranz gestrichen (Wert 32,7 gleich), Lösungsweg führt k ein |
| BB4-11 | `A4-V047` | 27/90656 | gleichungen.ungleichungen [184] | intervall | uebung | Zahl der Nächte fehlt; Tipp „mitfahren“ | „übernachtet für eine Nacht: 18 € pro Person“; Tipp „Kann eine halbe Person übernachten?“; Lösungsweg mit x und 370 : 18 ≈ 20,6 |
| BB4-12 | `F1-V022` | 16/90745 | funktionen.grundbegriffe [254] | graph_lesen | uebung | „Der Graph … zeigt“ ohne Grafik, Störangaben 9 Uhr/450 m, Rate nach 3 h offen | Ohne Graph-Verweis, ohne Störangaben; „Ab 2 h geht sie gleichmäßig weiter, in jeder Stunde gleich viele km“ (Rate aus 8 km/11 km bestimmt) |
| BB4-13 | `A4-V048` | 40/90502 | zahlen.intervalle [57] | schreiben | uebung | richtige Option sagt „die Klammer an einer Grenze“, falsch sind beide | „Falsch: beide Klammern zeigen nach außen, richtig ist [−9; 6].“; Lösungsweg erklärt beide Grenzen |

Lösung, Stufe, Typ, Antworttyp, Vorrat, Lernkarte, Teilfähigkeit sind bei allen 13 wie beim Vorgänger; bei den Auswahl-Aufgaben steht die richtige
Option auf demselben Platz. Einzige Ausnahme in der Lösung: BB4-10 verliert die Toleranz (Wert bleibt 32,7).

## Inhaltliche Entscheidungen (bitte bestätigen)
- **Auftragspunkt 1 (umdrehen):** Gesucht war auch nach weiteren gleich gebauten Aufgaben. Im ganzen Thema gibt es genau acht „Was stimmt dann?“-Aufgaben,
  alle in der Karte umdrehen; `nachrechnen.py` liest jede Auswahl-Aufgabe des Themas, deren Optionen reine Zahlvergleiche sind: genau die acht gemeldeten
  haben ≠ 1 wahre Option (je zwei), keine weitere. Neue falsche Optionen aus drei Fehlwegen, die für a < b und negativen Faktor nie wahr werden: Ergebnis
  richtig, Zeichen nicht umgedreht (blieb aus dem Vorgänger); Vorzeichen des Faktors vergessen, aber umgedreht; Zahlen nicht mitgerechnet, nur das Zeichen
  umgedreht. Die Option „… = …“ fiel weg (kein echter Denkfehler). Der Lösungsweg nennt jetzt die drei falschen Aussagen.
- **Keine neuen Tipps** in test/korrektur/sicherung: Im ganzen Bestand haben diese Vorräte nie einen Tipp; BB4-03 bis -07 bleiben ohne.
- **BB4-09:** „immer 6 €“ statt einer zweiten Untergrenze – jede Untergrenze unter 4 € wäre wieder wahr.
- **BB4-10:** Fehlbild 32 = auf ganze kg abgerundet (die Karte sachaufgabe sagt „bei höchstens wird abgerundet“, das gilt aber für Stückzahlen).
- **BB4-12:** Keine Grafik beigelegt (wie BB3-17 bis -19); die Aufgabe ist jetzt ohne Graph lösbar. Grafik ergänzen ist eine eigene Entscheidung.
- Präfixe nach der Hauptrunde des Themas: A4 (gleichungen.ungleichungen, zahlen.intervalle), F1 (funktionen.grundbegriffe).

## Prüftabelle (Vorgaben 1–17, je Aufgabe)
✓ = erfüllt; – = trifft nicht zu; Zweifel ausgeschrieben. 15–17 (Bauart, Schema) ändern sich durch eine Berichtigung nicht.

| Paar | 1 Wörter | 2 Karte | 3 Variable | 4 Darstellung | 5 Angaben | 6 Sachlage | 7 Bereich | 8 Modell | 9 Frage | 10 genau eine | 11 allgemein | 12 Fehlbilder | 13 Verrat | 14 Stufe |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BB4-01…08 | ✓ | ✓ | – | ✓ | ✓ | – | – | – | ✓ | ✓ (nachgerechnet) | ✓ | ✓ | ✓ | ✓ (BB4-03: Test ist Stufe 2 „erkennen“ – nicht die anspruchsvollste der Etappe; vorbestehend, nicht im Auftrag) |
| BB4-09 | ✓ | ✓ | ✓ (x nur im Lösungsweg mit Formel) | – | ✓ | ✓ | ✓ (x ≥ 0 im Lösungsweg) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| BB4-10 | ✓ | ✓ | ✓ (k im Lösungsweg eingeführt) | – | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | ✓ | ✓ | ✓ |
| BB4-11 | ✓ | ✓ | ✓ | – | ✓ | ✓ | ✓ | ✓ (eine Nacht) | ✓ | – | ✓ | ✓ | Tipp „halbe Person“ deutet das Abrunden an (wie beim Vorgänger) | ✓ |
| BB4-12 | ✓ | Zweifel: Karte graph_lesen, aber kein Graph mehr | – | ✓ (Verweis gestrichen) | ✓ | ✓ | – | ✓ (ab 2 h gleichmäßig) | ✓ | – | ✓ | ✓ | ✓ | ✓ |
| BB4-13 | ✓ („nach außen/innen“ aus der Karte) | ✓ | – | – | ✓ | – | – | – | ✓ | ✓ (nachgerechnet) | ✓ | ✓ | ✓ | ✓ |

Offene Zweifel: BB4-12 (Lernziel „am Graphen ablesen“ ohne Graph), BB4-03 (Test der Etappe bleibt eine Stufe-2-Erkennungsaufgabe).
**Vorgabe 20 (Blindlösung durch einen zweiten Leser) ist NICHT gemacht** – in diesem Auftrag waren keine Helfer erlaubt. Sie steht für alle 13 aus.

## Dateien
- `inhalt.py` – die neuen Texte, Optionen, Lösungswege, Fehlbilder (mit Rechnung) und die Nachrechnung je Paar (Auftragspunkt 1 aus einer Vorlage).
- `bauen.py` – baut `vorschlag.json` und prüft (wie BB3): Vorrat/Lernkarte/Stufe/Typ/Antworttyp/Teilfähigkeit wie beim Vorgänger, Lösung gleich (Ausnahme
  BB4-10 nur Toleranz), Nachrechnung, Fehlbilder übernehmbar, `pruefen-aufgabentexte.py` ohne Treffer, verbotene Wörter (`weg`), alter Text genau einmal im
  Bestand, neue Frage nirgends, kein neuer Tipp, `nachrechnen.py`. `--woerter` listet neue Wörter je Paar.
- `nachrechnen.py` – rechnet jede Option und jede Lösung unabhängig nach (eigener Vergleichs-Leser, Taxi über viele Strecken, Intervalle an Probezahlen),
  sucht im ganzen Thema weitere Aufgaben mit ≠ 1 wahrer Option. Ende „0 Abweichungen“.
- `kennnummern.json` – 13 × null (einzutragen), `kennnummern_lesen.sql` (nur SELECT), `vorschlag.json`.
- Paket: `tools/bestand_berichtigung4_sql.py` (importiert BB1 und BB3, ändert sie nicht), Test `tools/tests/bestand_berichtigung4_test.py`;
  `tools/tests/aus/bestand_berichtigung4_{probe,einspielen}.sql` und `abbildung.json` entstehen erst mit `--pakete` nach dem Eintragen.

## Nicht geprüft (nur an der echten Datenbank sichtbar)
- Kennnummern, ob die 13 Vorgänger live genau den erwarteten Stand haben (Tipp, Lösungsweg, keine Fehlbilder, Vorrat) und ob VTEST-W3 eingespielt ist
  (Spalte `in_aufgabe_vtest`).
- Ob BB3 live eingespielt ist: Kennungen und Plätze sind gegen `bestand-berichtigung-3/abbildung.json` frei gewählt (der Nachbau spielt BB3 vorher ein).
- Anzeige in der App (Option „Falsch: Der Preis ist immer 6 €, …“ ist die längste; keine neue Grafik).
