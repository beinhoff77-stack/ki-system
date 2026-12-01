# Bestands-Berichtigung 4 – 13 Aufgaben, Klasse 8 (NICHTS eingespielt; Kennnummern eingetragen, Pakete gebaut)

Stand 01.12.2026. Nur mit dem ausdrücklichen Satz des Nutzers einspielen. Gleiches Verfahren wie `bestand-berichtigung-3` (Teil 1):
freigegebene Aufgaben sind unveränderlich, also je Paar neue berichtigte Aufgabe einfügen (gleiche Einheit, Lernkarte, **Vorrat**, Stufe, Typ,
Antworttyp, Teilfähigkeit), Fehlbilder schreiben, alte Aufgabe sperren (`freigegeben = false`). Versuche, Karten-Stände und Sterne bleiben unberührt.
Alle 13 Paare sind Pflicht (alle oder keins).

Quelle der Funde: `../lesepruefung-bestand-2-kind2.md` (nur die echten Mängel aus dem Auftrag; alle Grenzfälle und die 38 Fälle
`funktionen.linear` „Tippe den Term ein“ bleiben liegen – Letzteres war ein Fehlalarm). Jeder Fund ist an Aufgabe und Erklärung der Lernkarte nachgelesen
und nachgerechnet (`nachrechnen.py`).

## Ablauf (Kennnummern zuerst)
1. **Kennnummern lesen** an der echten Datenbank: `kennnummern_lesen.sql` (nur SELECT). Je Paar eine Zeile; eintragen nur, wenn `treffer = 1`,
   `freigegeben`, `tipp_gleich`, `weg_gleich`, `fehlbilder_gleich` alle `true` sind, `vorrat` der Spalte „Vorrat“ unten gleicht und `in_aufgabe_vtest`
   nur bei BB4-03 `true` ist (VT1B-170, siehe unten). **Erledigt 01.12.:** vom Projektleiter gelesen und in `kennnummern.json` eingetragen
   (16424, 16442, 16393, 16388, 16407, 16403, 16491, 16437, 37182, 33829, 36561, 36185, 17366).
2. `python3 -I inhalte/mathe-profi/bestand-berichtigung-4/bauen.py`, dann `python3 -I tools/bestand_berichtigung4_sql.py --pakete` und
   `python3 -I tools/tests/bestand_berichtigung4_test.py` – **erledigt**, Pakete gebaut:

   | Datei | Bytes | md5 |
   |---|---|---|
   | `tools/tests/aus/bestand_berichtigung4_probe.sql` | 70148 | `d0b7741c63ebd53cb996bab172a87892` |
   | `tools/tests/aus/bestand_berichtigung4_einspielen.sql` | 70069 | `7470aace4c24acab5ba6bf906105fd1d` |
   | `inhalte/mathe-profi/bestand-berichtigung-4/abbildung.json` | 6922 | `84ca5b4019fc51415fc0c1f6457231ca` |
   | `inhalte/mathe-profi/bestand-berichtigung-4/kennnummern_lesen.sql` | 8976 | `04f5cd3a42cb9c30d0d8d5446c3ab9e3` |
3. Probelauf `tools/tests/aus/bestand_berichtigung4_probe.sql` → nur `PROBELAUF bestanden, ALLES zurückgerollt …` zählt; dann
   `tools/tests/aus/bestand_berichtigung4_einspielen.sql`; dann Nachkontrolle (zweiter Lauf: `schon_berichtigt` 13, `vtest_umgehaengt` 0, schreibt nichts).

**Jetziger Stand: mit den 13 eingetragenen Kennnummern gebaut** (Kennnummer-Probe aktiv). Ein Paket „ohne Kennnummern“ gibt es nicht auf der Platte;
der Schalter `--ohne-kennnummern` baut nur im Speicher für Übersicht und Test.

## Betrieb
- Paket = das BB3-Paket (`tools/bestand_berichtigung3_sql.py`, nur importiert, unverändert) unter dem Namen BB4: gleiche Voraussetzungen (RB-S, FT-S, NF-S,
  **VTEST-S** mit den drei md5-Werten aus `bestand-berichtigung-3/README.md`, Tabelle `schule.aufgabe_vtest`), Inhaltsprobe, Kennnummer-Probe, Lernpause,
  alle oder keins (offener Verweis bricht ab), `statement_timeout` 170 s, `lock_timeout` 3 s, Zählprüfungen.
- **Erwarteter Bericht am Live-Stand:** `neu_eingefuegt` 13, `alte_gesperrt` 13, `schon_berichtigt` 0, `regeln_neu` 0, `fehlbilder_neu` 39,
  `einheiten_geaendert` 3 (16, 27, 40), `zurueckgestellt` [], `sollantworten_richtig` 13, `fehlantworten_gueltig_und_falsch` 39,
  `schreibzeilen_je_tabelle` {aufgabe 26, aufgabe_fehlbild 39, einheit 3, aufgabe_vtest 1, aufgabe_regel 0}, `vtest_umgehaengt` 1,
  `vt1b_170_ersetzt_test` {vorher 16393, nachher = neue id von A4-V040}, `lernkarten_regeln_gleich` true, `fingerabdruck_unberuehrter_zeilen_gleich` true,
  `kennnummern_geprueft` true, `alte_ids` = die 13 Kennnummern, `fehler` 0.
- **Vorrat:** Jede neue Aufgabe kommt in den Vorrat der alten (Spalte unten, je Paar Vorrat alt = neu; geprüft in `bauen.py`, im Erzeuger und im Test).
  Das Paket prüft (aus BB1), dass die Zahl freigegebener Aufgaben je Einheit/Lernkarte/Vorrat und die Lernkarten-Regeln gleich bleiben. **BB4-03** ist im
  Bestand die einzige Test-Aufgabe der Etappe `umdrehen` (laut Gegenprüfung u. a. Datenbank-id 16393): Nach dem Einspielen ist genau die berichtigte
  Fassung die eine freigegebene Test-Aufgabe (am Nachbau geprüft: vorher 1, nachher 1, nachher die neue).
- **VTEST-W3 und BB4-03 (Entscheidung des Nutzers 01.12.):** W3 ist live; in `schule.aufgabe_vtest` steht VT1B-170 (aufgabe_id 52098) mit
  `ersetzt_test` = 16393 (Vorgänger von BB4-03). BB4-03 bleibt im Paket. **Nur für dieses eine Paar** erlaubt das Paket den Verweis und hängt ihn um:
  - vorher geprüft (Schritt 1c): die Zeile VT1B-170 gibt es genau einmal, `aufgabe_id` 52098, `ersetzt_test` = alte Aufgabe; kein weiterer Verweis auf die
    alte Aufgabe (ein zweiter Verweis oder ein Verweis bei einem der anderen zwölf Paare = Abbruch wie in BB3);
  - Schritt 5b (nach dem Sperren): `update … set ersetzt_test = neue id where kennung = 'VT1B-170' and aufgabe_id = 52098 and ersetzt_test = alte id`,
    genau 1 Zeile; danach ist die Zeile Spalte für Spalte gleich außer `ersetzt_test`, weder alte noch neue Aufgabe stehen sonst in `aufgabe_vtest`;
    die neue Aufgabe bekommt KEINE eigene `aufgabe_vtest`-Zeile;
  - Fingerabdruck über `aufgabe_vtest` ohne die Zeile VT1B-170 (vorher = nachher); Schreibprüfung erwartet in `aufgabe_vtest` genau 1 Zeile (zweiter Lauf 0,
    dann muss `ersetzt_test` schon auf der neuen Aufgabe stehen).
  - **Begründung am Funktionstext** (`supabase/migrations/20261212_vtest_s.sql`, `schule.test_starten_intern`, Flugtest): Im bisherigen Modus
    (`verstehen_test_an` aus) zieht er alle freigegebenen Test-Aufgaben der Einheit **ohne** `aufgabe_vtest`-Zeile (`not exists … k.aufgabe_id = a.id`) → nach
    dem Paket genau die berichtigte (16393 ist gesperrt). Im Verstehens-Modus ist eine Etappe mit ersetzender Aufgabe (`k.ersetzt_test is not null`) eine
    Verstehens-Etappe; dort zieht er nur die erste ersetzende Test-Aufgabe (`q.ist_v and q.rn = 1`) → VT1B-170. Der Wert von `ersetzt_test` wird nur auf
    „nicht null“ geprüft; der Nachtragstest folgt derselben Regel (`not (v_ev and a.pool = 'test' and not exists … ersetzt_test is not null)`).
    Darum ändert das Umhängen die Auswahl nicht, es hält nur den Verweis richtig (auf die gültige Rechen-Test-Aufgabe).
  - **Test** (`bestand_berichtigung4_test.py`, Nachbau mit W3 nachgestellt, ids wie live): Flugtest über `test_starten_intern` für die Etappe umdrehen –
    vorher bisheriger Modus [16393], Verstehens-Modus [52098]; nachher bisheriger Modus [neue id], Verstehens-Modus [52098]; je genau eine.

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

## Inhaltliche Entscheidungen
- **Auftragspunkt 1 (umdrehen):** Gesucht war auch nach weiteren gleich gebauten Aufgaben. Im ganzen Thema gibt es genau acht „Was stimmt dann?“-Aufgaben,
  alle in der Karte umdrehen; `nachrechnen.py` liest jede Auswahl-Aufgabe des Themas, deren Optionen reine Zahlvergleiche sind: genau die acht gemeldeten
  haben ≠ 1 wahre Option (je zwei), keine weitere. Neue falsche Optionen aus drei Fehlwegen, die für a < b und negativen Faktor nie wahr werden: Ergebnis
  richtig, Zeichen nicht umgedreht (blieb aus dem Vorgänger); Vorzeichen des Faktors vergessen, aber umgedreht; Zahlen nicht mitgerechnet, nur das Zeichen
  umgedreht. Die Option „… = …“ fiel weg (kein echter Denkfehler). Der Lösungsweg nennt jetzt die drei falschen Aussagen.
- **Keine neuen Tipps** in test/korrektur/sicherung (bestätigt): Im ganzen Bestand haben diese Vorräte nie einen Tipp; BB4-03 bis -07 bleiben ohne.
  **Bewusste Abweichung von BB3** (dort war ein Tipp Pflicht): `bauen.py` verlangt einen Tipp nur, wo der Vorgänger einen hatte, und verbietet neue.
- **BB4-09:** „immer 6 €“ statt einer zweiten Untergrenze – jede Untergrenze unter 4 € wäre wieder wahr.
- **BB4-10:** Fehlbild 32 = auf ganze kg abgerundet (die Karte sachaufgabe sagt „bei höchstens wird abgerundet“, das gilt aber für Stückzahlen).
- **BB4-12** (bestätigt): Keine Grafik beigelegt (wie BB3-17 bis -19). **Lesefall für später:** Die Karte graph_lesen hat damit eine Aufgabe ohne Graph.
- **BB4-10** (bestätigt): Die Toleranz entfällt; der Wert 32,7 bleibt.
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
**Vorgabe 20 (Blindlösung durch einen zweiten Leser) steht für alle 13 aus** – der Projektleiter macht sie mit einem getrennten Leser (Eingabe außerhalb des Repos: `blind-bb4/blind.json`, Optionen gemischt mit Seed 20261201; Soll in `blind-bb4/soll.json`).

## Dateien
- `inhalt.py` – die neuen Texte, Optionen, Lösungswege, Fehlbilder (mit Rechnung) und die Nachrechnung je Paar (Auftragspunkt 1 aus einer Vorlage).
- `bauen.py` – baut `vorschlag.json` und prüft (wie BB3): Vorrat/Lernkarte/Stufe/Typ/Antworttyp/Teilfähigkeit wie beim Vorgänger, Lösung gleich (Ausnahme
  BB4-10 nur Toleranz), Nachrechnung, Fehlbilder übernehmbar, `pruefen-aufgabentexte.py` ohne Treffer, verbotene Wörter (`weg`), alter Text genau einmal im
  Bestand, neue Frage nirgends, kein neuer Tipp, `nachrechnen.py`. `--woerter` listet neue Wörter je Paar.
- `nachrechnen.py` – rechnet jede Option und jede Lösung unabhängig nach (eigener Vergleichs-Leser, Taxi über viele Strecken, Intervalle an Probezahlen),
  sucht im ganzen Thema weitere Aufgaben mit ≠ 1 wahrer Option. Ende „0 Abweichungen“.
- `kennnummern.json` – die 13 live gelesenen Kennnummern, `kennnummern_lesen.sql` (nur SELECT), `vorschlag.json`, `abbildung.json`.
- Paket: `tools/bestand_berichtigung4_sql.py` (importiert BB1 und BB3, ändert sie nicht; Ausnahme VT1B-170 in `vtest_umhaengen`),
  `tools/tests/aus/bestand_berichtigung4_{probe,einspielen}.sql`, Test `tools/tests/bestand_berichtigung4_test.py`.

## Nicht geprüft (nur an der echten Datenbank sichtbar)
- Ob Tipp und Lösungsweg der 13 Vorgänger live exakt dem erwarteten Stand gleichen (prüft der Probelauf über die Kennnummer-Probe).
- Ob BB3 live eingespielt ist: Kennungen und Plätze sind gegen `bestand-berichtigung-3/abbildung.json` frei gewählt (der Nachbau spielt BB3 vorher ein).
- Anzeige in der App (Option „Falsch: Der Preis ist immer 6 €, …“ ist die längste; keine neue Grafik).
