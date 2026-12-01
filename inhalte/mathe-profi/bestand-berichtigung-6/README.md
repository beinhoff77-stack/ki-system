# Bestands-Berichtigung 6 – π-Paket Klasse 9/10 und Grenzfälle (Stufe 2: Kennnummern eingetragen, Pakete gebaut; NICHTS eingespielt)

Stand 02.12.2026. Nur mit dem ausdrücklichen Satz des Nutzers einspielen. Verfahren wie `bestand-berichtigung-5`: freigegebene Aufgaben sind unveränderlich;
je Paar die berichtigte Aufgabe NEU einfügen (gleiche Einheit, Lernkarte, Vorrat, Stufe, Typ, Antworttyp, Teilfähigkeit), Fehlbilder schreiben, die alte
sperren. Einheit je Lernkarte (`bauen.py::einheit_thema`; raum.schraegbilder rotation → Teil-Einheit 310). Keine nur-Sperren.

**Zahlen:** 47 Paare – Toleranz 45, berichtigt 2 – 99 Fehlbilder, 8 Einheiten (65, 62, 94, 310, 66, 37, 38, 91). **19 entfallen** (live schon gesperrt,
treffer_frei = 0): BB6-01, -03, -04, -05, -07, -15, -16, -17, -18, -19, -32, -33, -34, -37, -39, -51, -52, -53, -66 (Kennnummern unten; `vorschlag.json`
Feld `entfallen`, `kennnummern.json` Feld `schon_gesperrt`). Damit sind auch die großen Kugeln d = 37 cm und d = 40 cm weg.

## Stufe 2 – was geändert ist
- **Kennnummern** (47) aus den Lese-Abfragen der Stufe 1 (live gelaufen, md5 unverändert; das Werkzeug prüft die md5 und erzeugt sie nicht neu).
  Einheiten der drei Themen außerhalb des Plans nach der Abfrage-Reihenfolge: **funktionen.trig = 62 (BB6-56), stochastik.mehrstufig = 66 (BB6-61),
  zahlen.schranken = 91 (BB6-64, -65)**; Plätze dort ab 90 001 (max_r unbekannt; das Paket prüft, dass der Platz frei ist). Einheiten und Live-Vorrat je
  Etappe stehen in `kennnummern.json` (`einheiten_live`, `vorrat_live`); `bauen.py` prüft jede Etappe dagegen.
- **Inhaltliche Änderungen (zur Gegenprüfung einzeln):**
  - **BB6-57** (prisma_zylinder #123): **neue Lösung 31,9 cm** (bisher 31,8; Mindesthöhe 31,83 – „so, dass die 10 l sicher hineinpassen“).
  - **BB6-59** (pyramide #150, Partyhut): **„mindestens“ gestrichen**, Soll 613 ohne Toleranz (Aufrunden nicht sicher, siehe unten).
  - **BB6-46** (pyramide #201, Kugel, Sicherung): **neue Zahlen** – Durchmesser 24 cm statt 60 cm (Toleranz sonst ±57,3; Vorgabe < ±5). Neu: Soll
    7 238,2 cm³, Toleranz ±3,7 (3,14: 7 234,6; 4,19 · 12³: 7 240,3); Fehlbilder 57 905,8 (Durchmesser statt Radius), 1 809,6 (Oberflächenformel).
    Keine andere Aufgabe hat eine Toleranz über 5 (größte danach: ±2,9).
  - **BB6-64, -65** (schranken #114, #126): Satz „Gib eine Breite mit zwei Nachkommastellen an, die das Rechteck sicher mindestens hat.“ (nach der
    Blindlösung: die Richtung war nicht erkennbar) – Soll 8,05 / 12,38 (abgerundet = normal gerundet), Fehlbild „aufgerundet“ (8,06 / 12,39) neu.
- **BB6-24 ist die einzige Test-Aufgabe ihrer Etappe** (Einheit 65, kegel_mantel, Test 1/1): Paar 1:1 im Vorrat test – das Paket prüft, dass die Zahl
  freigegebener Test-Aufgaben je Etappe gleich bleibt; der Test am Nachbau auch.

## Nach dem Live-Probelauf (02.12.): Platz-Regel
Der erste Live-Probelauf brach ab: „BB6-58: alte Aufgabe 30544 … alter Platz doppelt belegt“. In Einheit 94 liegen auf reihenfolge 105 zwei freigegebene
Aufgaben – 30544 (uebung, sach, Getränkedose; der Vorgänger) und 30575 (test, zylinder_oberflaeche, Becher ohne Deckel): ein Altzustand.
**Neue Regel (nur BB6, `tools/bestand_berichtigung6_sql.py::platz_regel`):** Abbruch nur, wenn auf dem Platz der alten Aufgabe eine zweite Aufgabe mit
gleichem Vorrat, gleicher Lernkarte, gleichem Antworttyp und gleichem Inhalt (Frage, Antworten, Lösung) liegt. Begründung: Bei Themen-Vorgängern ist der Platz
kein Erkennungsmerkmal – erkannt wird über Einheit, Vorrat, Lernkarte, Antworttyp und Inhalt (genau ein Treffer, sonst Abbruch) und gegengeprüft über die
Kennnummer; die App ordnet nach reihenfolge, verweist aber über die id (Versuche, Karten, Tests). Nur ein gleicher Inhalt macht die Erkennung mehrdeutig.
Der neue Platz muss weiterhin frei sein (unverändert). BB3–BB5 bleiben unverändert. Test am Nachbau: zweite Aufgabe mit anderem Vorrat/anderer Lernkarte auf
dem Platz des Vorgängers von BB6-58 → Probelauf, Einspielen, zweiter Lauf laufen; gleiche Aufgabe doppelt auf demselben Platz → Abbruch.
`nachrechnen.py` ruft T3 jetzt direkt über `aufgaben_technik.t3` auf (der Gesamtlauf von aufgaben_technik bricht am Stand a4b2275a im Term-Lesen über node ab).

## Blindlösung (59 ok, 7 Grenzfälle, 0 Mängel) – was getan wurde
1. **BB6-64/-65** Rundungsrichtung: Text geändert (siehe oben). Neue Blindlösung der drei geänderten Fassungen: `/home/claude/arbeit/blind-bb6-v2/`.
2. **BB6-63** (Leiter): Der Text trägt die Richtung („Runde auf eine Nachkommastelle so, dass die Leiter sicher reicht.“), Soll 4,2, Fehlbild 4,1
   „normal gerundet – zu kurz“. Erklärungs-Befund: die Karte übt nur „Kathete gesucht“.
3. **BB6-55** (599,5 / 599,1 / 599,2) und **BB6-56** (280,7 / 280,9 / 280,8): alle drei Werte liegen in der Toleranz (±0,7 bzw. ±0,2; Test am Nachbau).
   Ganze Grad bei -56 geprüft und verworfen: alle Wege ergeben zwar 281, aber wer Nachkommastellen eingibt (280,8), bräuchte Toleranz 1 (280–282) –
   weiter als ±0,2 bei einer Nachkommastelle. Nächster Fehlwert bleibt weit weg („mit 3 statt π“ 294).
4. **Abgleich der drei Lesewerte je Aufgabe (Skript):** alle 47 im Paket liegen in der Toleranz – außer BB6-46, das der Leser noch mit d = 60 cm gelöst
   hat (neue Zahlen, siehe oben; in der Nachtrags-Blindlösung). 4π ≈ 12,57 ist jetzt eigener Weg bei der Kugeloberfläche (Toleranz unverändert).
5. **Erklärungs-Befunde (nur gesammelt, nicht geändert):** O = πr² + πrs steht nur im Merke; u = 2πr und Pythagoras mit r aus dem Umfang (Partyhut)
   nicht erklärt; Bogenmaß → Grad nur in einer Richtung (Grad → Bogenmaß); kleinster Quotient bei Schranken nicht erklärt (nur der größte);
   trigo.rechtwinklig übt nur „Kathete gesucht“; dazu aus Stufe 1: pyramide/kegel/kugel sagt nicht, womit gerechnet wird; funktionen.trig nur
   „π – etwa 3,14“ im Wörterbuch; zahlen.schranken sagt nicht, wie eine Schranke gerundet wird.

## Betrieb
- Paket wie BB5 ohne Block „nur sperren“: eine Transaktion, Lernpause, alle oder keins, Voraussetzung VTEST-S; kein Vorgänger in `schule.aufgabe_vtest`.
- **Erwarteter Bericht am Live-Stand:** `paare` 47, `neu_eingefuegt` 47, `alte_gesperrt` 47, `schon_berichtigt` 0, `regeln_neu` 0, `fehlbilder_neu` 99,
  `einheiten_geaendert` 8, `zurueckgestellt` [], `sollantworten_richtig` 47, `fehlantworten_gueltig_und_falsch` 99, `schreibzeilen_je_tabelle`
  {aufgabe 94, aufgabe_fehlbild 99, aufgabe_regel 0, einheit 8}, `lernkarten_regeln_gleich` true, `fingerabdruck_unberuehrter_zeilen_gleich` true,
  `kennnummern_geprueft` true, `alte_ids` = die 47 Kennnummern, `fehler` 0. Zweiter Lauf: `schon_berichtigt` 47, `neu_eingefuegt` 0.

## Verfahren π
- Richtig: π-Taste, 3,14 und gerundete Zwischenergebnisse (auf max(2, Stellen) Nachkommastellen, wie die Lösungswege; 4/3·π ≈ 4,19, 4π ≈ 12,57,
  180°/π ≈ 57,3°), gerundet und ungerundet. Toleranz = kleinste Rundungsstufe, die alle einschließt (nachrechnen.py meldet, wenn sie enger ginge).
- Falsch: alle Fehlbilder (mit π und mit 3,14) und „mit 3 statt π“; Abstand des nächsten Fehlwerts in der Tabelle. Nicht abgedeckt: 4/3 ≈ 1,33,
  Zwischenergebnisse auf eine Stelle. Text: „Rechne mit der π-Taste oder mit 3,14.“

## Verfahren Grenze (T3)
Toleranz gestrichen; alle richtigen Wege ergeben genau den Sollwert; wo die Rundungsrichtung zählt, sagt der Text, wozu gerundet wird.
BB6-59 Partyhut: Aufrunden geht nicht sicher (613,09 knapp über 613; mit r ≈ 8,91 und s ≈ 21,89 kommt 612,7) – darum „mindestens“ gestrichen,
normal gerundet ergeben alle Wege 613. BB6-61 stochastik: „mindestens“ gehört zum Ereignis; Toleranz trotzdem unnötig (0,558 auf allen Wegen).

## Vollständigkeit (nachrechnen.py)
T7_PI über alle Themen-Dateien = BB6 (Paare + entfallen) + BB4/BB5; T3_TOLERANZ = BB6 + BB4. Von Hand nachgerechnet: 47 „nicht entscheidbare“
T7-Aufgaben mit fertiger Zahl (`inhalt.py`, HAND) – π-Taste und 3,14 je in der alten Toleranz, außer #232 (BB6-55, im Paket).

## Prüfungen
`bauen.py` OK; `nachrechnen.py` 0 Abweichungen; `pruefen-aufgabentexte` 0 auffällig; `tools/tests/bestand_berichtigung6_test.py` OK (Nachbau: Lese-
Abfragen der Stufe 1 mit 47 × treffer_frei 1 und 19 × 0; Vorgänger auf Live-Kennnummern; die GESCHRIEBENEN Dateien: Probelauf, Negativfälle, Einspielen,
Antwortprobe 163 richtige Wege richtig / 132 Fehlwege falsch, Grenzfälle Soll ± eine Stufe falsch, zweiter Lauf); BB5-Test weiter OK.

## Kennungen, Einheiten, Plätze
| Paar | Kennung | Art | Einheit | Platz | Vorrat | Kennnummer alt |
|---|---|---|---|---|---|---|
| BB6-02 | K9B-V129 | toleranz | 65 | 90564 | uebung | 15325 |
| BB6-06 | K9B-V130 | toleranz | 65 | 90565 | uebung | 15268 |
| BB6-08 | K9B-V131 | toleranz | 65 | 90566 | uebung | 15247 |
| BB6-09 | K9B-V132 | toleranz | 65 | 90567 | korrektur | 15263 |
| BB6-10 | K9B-V133 | toleranz | 65 | 90568 | korrektur | 15284 |
| BB6-11 | K9B-V134 | toleranz | 65 | 90569 | sicherung | 10908 |
| BB6-12 | K9B-V135 | toleranz | 65 | 90571 | sicherung | 10868 |
| BB6-13 | K9B-V136 | toleranz | 65 | 90572 | sicherung | 10948 |
| BB6-14 | K9B-V137 | toleranz | 65 | 90573 | sicherung | 10877 |
| BB6-20 | K9B-V138 | toleranz | 65 | 90575 | uebung | 10809 |
| BB6-21 | K9B-V139 | toleranz | 65 | 90576 | uebung | 10912 |
| BB6-22 | K9B-V140 | toleranz | 65 | 90577 | uebung | 15280 |
| BB6-23 | K9B-V141 | toleranz | 65 | 90578 | uebung | 15245 |
| BB6-24 | K9B-V142 | toleranz | 65 | 90584 | test | 10785 |
| BB6-25 | K9B-V143 | toleranz | 65 | 90585 | korrektur | 15287 |
| BB6-26 | K9B-V144 | toleranz | 65 | 90586 | korrektur | 10830 |
| BB6-27 | K9B-V145 | toleranz | 65 | 90587 | korrektur | 10871 |
| BB6-28 | K9B-V146 | toleranz | 65 | 90588 | sicherung | 15240 |
| BB6-29 | K9B-V147 | toleranz | 65 | 90589 | sicherung | 10861 |
| BB6-30 | K9B-V148 | toleranz | 65 | 90594 | sicherung | 10930 |
| BB6-31 | K9B-V149 | toleranz | 65 | 90595 | sicherung | 10913 |
| BB6-35 | K9B-V150 | toleranz | 65 | 90596 | uebung | 15246 |
| BB6-36 | K9B-V151 | toleranz | 65 | 90597 | uebung | 15270 |
| BB6-38 | K9B-V152 | toleranz | 65 | 90598 | uebung | 15301 |
| BB6-40 | K9B-V153 | toleranz | 65 | 90599 | uebung | 15276 |
| BB6-41 | K9B-V154 | toleranz | 65 | 90601 | uebung | 10915 |
| BB6-42 | K9B-V155 | toleranz | 65 | 90602 | uebung | 15306 |
| BB6-43 | K9B-V156 | toleranz | 65 | 90603 | korrektur | 10901 |
| BB6-44 | K9B-V157 | toleranz | 65 | 90604 | korrektur | 15265 |
| BB6-45 | K9B-V158 | toleranz | 65 | 90606 | korrektur | 15302 |
| BB6-46 | K9B-V159 | berichtigt | 65 | 90607 | sicherung | 15295 |
| BB6-47 | K9B-V160 | toleranz | 65 | 90608 | sicherung | 15327 |
| BB6-48 | K9B-V161 | toleranz | 65 | 90609 | sicherung | 15236 |
| BB6-49 | K9B-V162 | toleranz | 65 | 90610 | sicherung | 10895 |
| BB6-50 | K9B-V163 | toleranz | 65 | 90611 | uebung | 15314 |
| BB6-54 | K9B-V164 | toleranz | 65 | 90612 | uebung | 15249 |
| BB6-55 | K9B-V165 | toleranz | 65 | 90613 | uebung | 25927 |
| BB6-56 | FTR-V001 | toleranz | 62 | 90003 | uebung | 15056 |
| BB6-57 | K8-V238 | berichtigt | 94 | 90415 | uebung | 30508 |
| BB6-58 | K8-V239 | toleranz | 94 | 90416 | uebung | 30544 |
| BB6-59 | K9B-V166 | toleranz | 65 | 90614 | uebung | 25944 |
| BB6-60 | K7-V160 | toleranz | 310 | 90584 | uebung | 32693 |
| BB6-61 | SMS-V001 | toleranz | 66 | 90003 | uebung | 26119 |
| BB6-62 | K9B-V167 | toleranz | 37 | 90556 | bonus | 34378 |
| BB6-63 | K9B-V168 | toleranz | 38 | 90598 | uebung | 29069 |
| BB6-64 | ZSC-V001 | toleranz | 91 | 90003 | uebung | 31501 |
| BB6-65 | ZSC-V002 | toleranz | 91 | 90004 | uebung | 31499 |

## Toleranz-Nachweis
| Paar | Vorrat | Soll | mit 3,14 | weitester richtiger Weg | Toleranz neu | 22/7 | 22/7 richtig? | Abstand nächster Fehlwert | nächster Fehlwert |
|---|---|---|---|---|---|---|---|---|---|
| BB6-56 | uebung | 280.7 | 280.9 | 0.2 | 0.2 | 280.6 | ja | 13.3 | mit 3 statt π |
| BB6-57 | uebung | 31.9 | – | 0 | keine | – | – | 0.1 | Grenze, Rundung auf |
| BB6-58 | uebung | 11.7 | – | 0 | keine | – | – | 8.7 | Grenze, Rundung auf |
| BB6-02 | uebung | 508.9 | 508.7 | 0.22 | 0.3 | 509.1 | ja | 22.9 | mit 3 statt π |
| BB6-06 | uebung | 1206.4 | 1205.8 | 0.64 | 0.7 | 1206.9 | ja | 54.4 | mit 3 statt π |
| BB6-08 | uebung | 1647.2 | 1646.4 | 0.8 | 0.8 | 1647.9 | ja | 74.2 | mit 3 statt π |
| BB6-09 | korrektur | 2407.5 | 2406.3 | 1.213333 | 1.3 | 2408.5 | ja | 108.5 | mit 3 statt π |
| BB6-10 | korrektur | 2111.2 | 2110.1 | 1.12 | 1.2 | 2112.0 | ja | 95.2 | mit 3 statt π |
| BB6-11 | sicherung | 2261.9 | 2260.8 | 1.1 | 1.1 | 2262.9 | ja | 101.9 | mit 3 statt π |
| BB6-12 | sicherung | 1272.3 | 1271.7 | 0.6 | 0.6 | 1272.9 | ja | 57.3 | mit 3 statt π |
| BB6-13 | sicherung | 301.6 | 301.4 | 0.2 | 0.2 | 301.7 | ja | 13.6 | mit 3 statt π |
| BB6-14 | sicherung | 256.6 | 256.4 | 0.2 | 0.2 | 256.7 | ja | 11.6 | mit 3 statt π |
| BB6-20 | uebung | 2261.9 | 2260.8 | 1.1 | 1.1 | 2262.9 | ja | 101.9 | mit 3 statt π |
| BB6-21 | uebung | 1822.1 | 1821.2 | 0.9 | 0.9 | 1822.9 | ja | 82.1 | mit 3 statt π |
| BB6-22 | uebung | 703.7 | 703.4 | 0.34 | 0.4 | 704.0 | ja | 22.0 | Fehlweg PI*7**2+PI*7*24 mit 3.141592653589793 |
| BB6-23 | uebung | 1885 | 1884.0 | 1.0 | 1.0 | 1885.7 | ja | 85.0 | mit 3 statt π |
| BB6-59 | uebung | 613 | – | 0 | keine | – | – | 53.0 | Grenze, Rundung normal |
| BB6-24 | test | 816.8 | 816.4 | 0.4 | 0.4 | 817.1 | ja | 36.8 | mit 3 statt π |
| BB6-25 | korrektur | 3298.7 | 3297.0 | 1.7 | 1.7 | 3300.0 | ja | 148.7 | mit 3 statt π |
| BB6-26 | korrektur | 1960.4 | 1959.4 | 1.04 | 1.1 | 1961.1 | ja | 88.4 | mit 3 statt π |
| BB6-27 | korrektur | 490.1 | 489.8 | 0.3 | 0.3 | 490.3 | ja | 22.1 | mit 3 statt π |
| BB6-28 | sicherung | 2714.3 | 2713.0 | 1.34 | 1.4 | 2715.4 | ja | 122.3 | mit 3 statt π |
| BB6-29 | sicherung | 1570.8 | 1570.0 | 0.8 | 0.8 | 1571.4 | ja | 70.8 | mit 3 statt π |
| BB6-30 | sicherung | 1913.2 | 1912.3 | 0.94 | 1.0 | 1914.0 | ja | 86.2 | mit 3 statt π |
| BB6-31 | sicherung | 1696.5 | 1695.6 | 0.9 | 0.9 | 1697.1 | ja | 76.5 | mit 3 statt π |
| BB6-35 | uebung | 523.6 | 523.3 | 0.3 | 0.3 | 523.8 | ja | 23.6 | mit 3 statt π |
| BB6-36 | uebung | 5575.3 | 5572.5 | 2.846667 | 2.9 | 5577.5 | ja | 251.3 | mit 3 statt π |
| BB6-38 | uebung | 1017.9 | 1017.4 | 0.54 | 0.6 | 1018.3 | ja | 45.9 | mit 3 statt π |
| BB6-40 | uebung | 2123.7 | 2122.6 | 1.1 | 1.1 | 2124.6 | ja | 95.7 | mit 3 statt π |
| BB6-41 | uebung | 1520.5 | 1519.8 | 0.74 | 0.8 | 1521.1 | ja | 68.5 | mit 3 statt π |
| BB6-42 | uebung | 4188.8 | 4186.7 | 2.133333 | 2.2 | 4190.5 | ja | 188.8 | mit 3 statt π |
| BB6-43 | korrektur | 1809.6 | 1808.6 | 1.0 | 1.0 | 1810.3 | ja | 81.6 | mit 3 statt π |
| BB6-44 | korrektur | 4300.8 | 4298.7 | 2.2 | 2.2 | 4302.6 | ja | 193.8 | mit 3 statt π |
| BB6-45 | korrektur | 2144.7 | 2143.6 | 1.126667 | 1.2 | 2145.5 | ja | 96.7 | mit 3 statt π |
| BB6-46 | sicherung | 7238.2 | 7234.6 | 3.64 | 3.7 | 7241.1 | ja | 326.2 | mit 3 statt π |
| BB6-47 | sicherung | 380.1 | 379.9 | 0.2 | 0.2 | 380.3 | ja | 17.1 | mit 3 statt π |
| BB6-48 | sicherung | 5575.3 | 5572.5 | 2.846667 | 2.9 | 5577.5 | ja | 251.3 | mit 3 statt π |
| BB6-49 | sicherung | 5026.5 | 5024.0 | 2.5 | 2.5 | 5028.6 | ja | 226.5 | mit 3 statt π |
| BB6-50 | uebung | 50.27 | 50.24 | 0.03 | 0.03 | 50.29 | ja | 2.27 | mit 3 statt π |
| BB6-54 | uebung | 4779.4 | 4777.0 | 2.42 | 2.5 | 4781.3 | ja | 215.4 | mit 3 statt π |
| BB6-55 | uebung | 599.5 | 599.1 | 0.6392 | 0.7 | 599.7 | ja | 27.1 | mit 3 statt π |
| BB6-60 | uebung | 942 | – | 0 | keine | – | – | 706.0 | Grenze, Rundung normal |
| BB6-61 | uebung | 0.558 | – | 0 | keine | – | – | 0.116 | Grenze, Rundung normal |
| BB6-62 | bonus | 35 | – | 0 | keine | – | – | 1.0 | Grenze, Rundung ab |
| BB6-63 | uebung | 4.2 | – | 0 | keine | – | – | 0.1 | Grenze, Rundung auf |
| BB6-64 | uebung | 8.05 | – | 0 | keine | – | – | 0.01 | Grenze, Rundung ab |
| BB6-65 | uebung | 12.38 | – | 0 | keine | – | – | 0.01 | Grenze, Rundung ab |

## Paare und entfallene
| Paar | Art | Vorgänger | Lernkarte | Vorrat | Änderung |
|---|---|---|---|---|---|
| BB6-02 | toleranz | raum.pyramide_kegel_kugel [86] | kegel_volumen | uebung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,3 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-06 | toleranz | raum.pyramide_kegel_kugel [98] | kegel_volumen | uebung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,7 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-08 | toleranz | raum.pyramide_kegel_kugel [102] | kegel_volumen | uebung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,8 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-09 | toleranz | raum.pyramide_kegel_kugel [114] | kegel_volumen | korrektur | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,3 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-10 | toleranz | raum.pyramide_kegel_kugel [116] | kegel_volumen | korrektur | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,2 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-11 | toleranz | raum.pyramide_kegel_kugel [117] | kegel_volumen | sicherung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,1 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-12 | toleranz | raum.pyramide_kegel_kugel [118] | kegel_volumen | sicherung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,6 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-13 | toleranz | raum.pyramide_kegel_kugel [120] | kegel_volumen | sicherung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,2 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-14 | toleranz | raum.pyramide_kegel_kugel [121] | kegel_volumen | sicherung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,2 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-20 | toleranz | raum.pyramide_kegel_kugel [139] | kegel_mantel | uebung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,1 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-21 | toleranz | raum.pyramide_kegel_kugel [141] | kegel_mantel | uebung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,9 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-22 | toleranz | raum.pyramide_kegel_kugel [143] | kegel_mantel | uebung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,4 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-23 | toleranz | raum.pyramide_kegel_kugel [145] | kegel_mantel | uebung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,0 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-24 | toleranz | raum.pyramide_kegel_kugel [155] | kegel_mantel | test | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,4 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-25 | toleranz | raum.pyramide_kegel_kugel [156] | kegel_mantel | korrektur | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,7 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-26 | toleranz | raum.pyramide_kegel_kugel [157] | kegel_mantel | korrektur | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,1 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-27 | toleranz | raum.pyramide_kegel_kugel [158] | kegel_mantel | korrektur | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,3 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-28 | toleranz | raum.pyramide_kegel_kugel [159] | kegel_mantel | sicherung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,4 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-29 | toleranz | raum.pyramide_kegel_kugel [160] | kegel_mantel | sicherung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,8 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-30 | toleranz | raum.pyramide_kegel_kugel [163] | kegel_mantel | sicherung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,0 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-31 | toleranz | raum.pyramide_kegel_kugel [164] | kegel_mantel | sicherung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,9 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-35 | toleranz | raum.pyramide_kegel_kugel [174] | kugel | uebung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,3 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-36 | toleranz | raum.pyramide_kegel_kugel [176] | kugel | uebung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 2,9 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-38 | toleranz | raum.pyramide_kegel_kugel [179] | kugel | uebung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,6 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-40 | toleranz | raum.pyramide_kegel_kugel [182] | kugel | uebung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,1 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-41 | toleranz | raum.pyramide_kegel_kugel [183] | kugel | uebung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,8 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-42 | toleranz | raum.pyramide_kegel_kugel [185] | kugel | uebung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 2,2 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-43 | toleranz | raum.pyramide_kegel_kugel [198] | kugel | korrektur | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,0 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-44 | toleranz | raum.pyramide_kegel_kugel [199] | kugel | korrektur | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 2,2 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-45 | toleranz | raum.pyramide_kegel_kugel [200] | kugel | korrektur | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,2 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-46 | berichtigt | raum.pyramide_kegel_kugel [201] | kugel | sicherung | Neue Zahlen (Toleranz sonst über ±5), Lösung 7238,2, Toleranz 3,7; π-Satz in den Text; Fehlbilder neu. |
| BB6-47 | toleranz | raum.pyramide_kegel_kugel [202] | kugel | sicherung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,2 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-48 | toleranz | raum.pyramide_kegel_kugel [203] | kugel | sicherung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 2,9 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-49 | toleranz | raum.pyramide_kegel_kugel [204] | kugel | sicherung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 2,5 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-50 | toleranz | raum.pyramide_kegel_kugel [213] | sachkontext | uebung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,03 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-54 | toleranz | raum.pyramide_kegel_kugel [222] | sachkontext | uebung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 2,5 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-55 | toleranz | raum.pyramide_kegel_kugel [232] | sachkontext | uebung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,7 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-56 | toleranz | funktionen.trig [17] | bogenmass | uebung | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,2 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-57 | berichtigt | messen.prisma_zylinder [123] | zylinder_volumen | uebung | Text: „so, dass die 10 l sicher hineinpassen“ und π-Satz; Lösung 31,9 (aufgerundet), Toleranz gestrichen; Lösungsweg mit dem Aufrunden. |
| BB6-58 | toleranz | messen.prisma_zylinder [210] | sach | uebung | Text: „so, dass die 330 ml sicher hineinpassen“ und π-Satz; Toleranz gestrichen (π-Taste, 3,14 und Zwischenergebnis ergeben 11,7). |
| BB6-59 | toleranz | raum.pyramide_kegel_kugel [150] | kegel_mantel | uebung | „mindestens“ gestrichen (Frage nach dem Papier für den Mantel), π-Satz; Toleranz gestrichen (alle Wege ergeben 613). |
| BB6-60 | toleranz | raum.schraegbilder [133] | rotation | uebung | π-Satz in den Text; Toleranz gestrichen (π-Taste, 3,14 und Zwischenergebnis ergeben 942). |
| BB6-61 | toleranz | stochastik.mehrstufig [152] | gegenereignis | uebung | Rundungssatz umformuliert (neue Fassung braucht anderen Text); Toleranz gestrichen. |
| BB6-62 | toleranz | trigo.pythagoras [251] | anwendung | bonus | Text: „so, dass der Balken sicher aus dem Stamm passt“; Toleranz gestrichen. |
| BB6-63 | toleranz | trigo.rechtwinklig [117] | seite | uebung | Text: „so, dass die Leiter sicher reicht“ (bisher nur im Tipp); Toleranz gestrichen. |
| BB6-64 | toleranz | zahlen.schranken [114] | produkt | uebung | Text: „Gib eine Breite mit zwei Nachkommastellen an, die das Rechteck sicher mindestens hat.“ (Richtung begründbar: abrunden); Toleranz gestrichen; Fehlbild „aufgerundet“. |
| BB6-65 | toleranz | zahlen.schranken [126] | produkt | uebung | Text: „Gib eine Breite mit zwei Nachkommastellen an, die das Rechteck sicher mindestens hat.“ (Richtung begründbar: abrunden); Toleranz gestrichen; Fehlbild „aufgerundet“. |

| Entfällt (schon gesperrt) | Vorgänger | Kennnummer live |
|---|---|---|
| BB6-01 | raum.pyramide_kegel_kugel [84] | 15235 |
| BB6-03 | raum.pyramide_kegel_kugel [88] | 15332 |
| BB6-04 | raum.pyramide_kegel_kugel [93] | 10866 |
| BB6-05 | raum.pyramide_kegel_kugel [97] | 15242 |
| BB6-07 | raum.pyramide_kegel_kugel [99] | 10914 |
| BB6-15 | raum.pyramide_kegel_kugel [125] | 15321 |
| BB6-16 | raum.pyramide_kegel_kugel [126] | 10788 |
| BB6-17 | raum.pyramide_kegel_kugel [127] | 15252 |
| BB6-18 | raum.pyramide_kegel_kugel [131] | 15323 |
| BB6-19 | raum.pyramide_kegel_kugel [133] | 15342 |
| BB6-32 | raum.pyramide_kegel_kugel [170] | 15336 |
| BB6-33 | raum.pyramide_kegel_kugel [171] | 15339 |
| BB6-34 | raum.pyramide_kegel_kugel [172] | 15255 |
| BB6-37 | raum.pyramide_kegel_kugel [178] | 15278 |
| BB6-39 | raum.pyramide_kegel_kugel [180] | 10780 |
| BB6-51 | raum.pyramide_kegel_kugel [217] | 15307 |
| BB6-52 | raum.pyramide_kegel_kugel [221] | 15334 |
| BB6-53 | raum.pyramide_kegel_kugel [223] | 10840 |
| BB6-66 | zahlen.schranken [140] | 31544 |

## Dateien
`inhalt.py`, `bauen.py` (`--pruefen`, `--woerter`, `--blind`), `nachrechnen.py` (`--tabelle`), `vorschlag.json`, `kennnummern.json`, `abbildung.json`,
`kennnummern_lesen/01–08.sql` (Stufe 1, live gelaufen); `tools/bestand_berichtigung6_sql.py`, `tools/tests/bestand_berichtigung6_test.py`,
`tools/tests/aus/bestand_berichtigung6_{probe,einspielen}.sql`.
