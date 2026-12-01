# Bestands-Berichtigung 6 – π-Paket Klasse 9/10 und Grenzfälle (Stufe 1: NICHTS eingespielt, Kennnummern FEHLEN, keine Pakete)

Stand 02.12.2026. Nur mit dem ausdrücklichen Satz des Nutzers einspielen. Verfahren wie `bestand-berichtigung-5`: freigegebene Aufgaben sind unveränderlich;
je Paar die berichtigte Aufgabe NEU einfügen (gleiche Einheit, Lernkarte, Vorrat, Stufe, Typ, Antworttyp, Teilfähigkeit), Fehlbilder schreiben, die alte
sperren. Einheit je Lernkarte (`bauen.py::einheit_thema`, geteilte Themen: raum.schraegbilder rotation → Einheit 310).

**Umfang (66 Paare):**
- 55 T7_PI-Fälle (`tools/aufgaben_technik.py`), die BB5 nicht hatte: raum.pyramide_kegel_kugel 54 (Kegelvolumen 14, Kegelmantel/-oberfläche 17,
  Kugel 18, Sachkontext 5), funktionen.trig #17. Kreis (21) und Zylinder #181 sind in BB5 erledigt (16 im Paket, 6 live schon gesperrt) – nachrechnen.py
  prüft das (T7 = BB6 + BB4/BB5).
- 1 Zusatzfall: raum.pyramide_kegel_kugel #232 (T7 „nicht entscheidbar“: c ist nur die fertige Zahl). Mit 3,14 ergibt sich 599,1, mit h ≈ 8,94 aus dem
  Lösungsweg auch mit der π-Taste 599,2; Toleranz war 0,1 um 599,5.
- 10 T3_TOLERANZ-Fälle (ohne gleichungen.ungleichungen #311, BB4).

## Verfahren π
- Richtig müssen gelten: π-Taste, 3,14 und jeweils gerundete Zwischenergebnisse – auf max(2, Stellen des Ergebnisses) Nachkommastellen (wie in den
  Lösungswegen: Grundfläche π·r², π·r², π·r³, Teilflächen der Oberfläche, h = √80), dazu 4/3·π ≈ 4,19 und 180°/π ≈ 57,3°; gerundet und ungerundet eingegeben.
- Toleranz = kleinste Rundungsstufe, die alle diese Wege einschließt (nachrechnen.py meldet, wenn sie enger ginge).
- Falsch bleiben: alle Fehlbilder (je mit π und mit 3,14) und „mit 3 statt π“. Nächster Fehlwert je Aufgabe: Tabelle unten (meist „mit 3 statt π“,
  Abstand das 7- bis 100-Fache der Toleranz).
- Text: Satz „Rechne mit der π-Taste oder mit 3,14.“ (die Rundung nennt jeder Text schon). Lösungsweg nennt das Ergebnis mit 3,14.
- **Nicht abgedeckt (bewusst, zu grob):** 4/3 ≈ 1,33 und Zwischenergebnisse auf eine Stelle (z. B. r ≈ 8,9). 22/7 liegt überall in der Toleranz (nur ausgewiesen).
- **Große Toleranzen** bei großen Kugeln, weil 3,14 dort weit abweicht: BB6-46 (Kugel d = 60 cm, Soll 113 097,3 cm³) ±57,3; BB6-34 ±17,0; BB6-32 ±13,4.
  Fehlwerte liegen trotzdem > 1 000 entfernt. Wenn gewünscht: dort „auf ganze cm³“ verlangen – ändert die Toleranz nicht wesentlich; besser kleinere Zahlen.

## Verfahren Grenze (T3)
Toleranz gestrichen; alle richtigen Wege (π-Taste, 3,14, gerundete Zwischenergebnisse) ergeben genau den Sollwert. Wo die Rundungsrichtung zählt, sagt
der Text, wozu gerundet wird („so, dass … sicher …“) – die Denkaufgabe bleibt, die Richtung ist nicht vorgesagt.
- BB6-57 prisma_zylinder #123: Mindesthöhe 31,83 → **Lösung 31,9** (bisher 31,8 – damit fasst der Behälter keine 10 l); einziger Fall mit neuer Lösung.
- BB6-58 #210: 11,67 → 11,7 (auf- und normal gerundet gleich). BB6-63 trigo.rechtwinklig #117: 4,14 → 4,2 (wie bisher, Richtung jetzt im Text statt nur im Tipp).
- BB6-62 trigo.pythagoras #251: 35,36 → 35 (ab). BB6-60 schraegbilder #133: 942 (π und 3,14 gleich). BB6-61 stochastik #152: „mindestens“ gehört zum
  Ereignis, nicht zur Rundung; Toleranz trotzdem unnötig (0,558 auf allen Wegen). BB6-64–66 schranken: untere Schranke, normal = abgerundet, Toleranz 0.
- **BB6-59 pyramide #150 (Partyhut): „mindestens“ gestrichen** – Aufrunden geht nicht sicher: der genaue Wert 613,09 liegt so knapp über 613, dass
  gerundete Zwischenergebnisse (r ≈ 8,91, s ≈ 21,89) auf 612,7 führen. Normal gerundet ergeben alle Wege 613. Neue Frage: „Wie viel cm² Papier braucht
  man für den Mantel (ohne Klebefalz)?“

## Erklärungen (Lernkarten) – Befund, nicht geändert
- **raum.pyramide_kegel_kugel:** keine Etappe sagt, womit gerechnet wird (weder 3,14 noch π-Taste) und wie gerundet wird.
- **funktionen.trig / bogenmass:** nur im Wörterbuch „π – die Kreiszahl, etwa 3,14“; keine Vorgabe, womit gerechnet wird.
- **messen.prisma_zylinder** (zylinder_volumen, sach), **raum.schraegbilder** (rotation): nichts zu π und Rundung.
- **zahlen.schranken / produkt:** lehrt Schranken von Produkt und Quotient, sagt aber nicht, wie eine Schranke gerundet wird (untere: ab, obere: auf).
- **trigo.rechtwinklig / seite, trigo.pythagoras / anwendung:** „Am Ende sinnvoll runden“ (pythagoras), Richtung bei Mindest-/Höchstmaßen nicht erklärt.
- **stochastik.mehrstufig / gegenereignis:** passt („mindestens einmal“ über das Gegenereignis); nichts zur Rundung.

## Vollständigkeit (nachrechnen.py)
- T7_PI über alle Themen-Dateien = BB6 + BB4/BB5; T3_TOLERANZ = BB6 + BB4 (#311).
- Von Hand nachgerechnet: 47 „nicht entscheidbare“ T7-Aufgaben mit fertiger Zahl (`inhalt.py`, HAND: funktionen.trig 8, gleichungen.reinquadratisch 6,
  messen.koerper_darstellung 2, messen.kreisberechnung 6, messen.prisma_zylinder 5, raum.pyramide_kegel_kugel 13, stochastik.mehrstufig 7): π-Taste und
  3,14 liegen je in der alten Toleranz – außer #232 (im Paket). Damit ist auch die Lücke der BB5-Prüfung (nur Aufgaben mit π in der Rechnung) für
  messen.kreisberechnung geschlossen: dort kein weiterer Fall. Lücken-Aufgaben mit π (78, „als Vielfaches von π“, ganzzahlig) nicht betroffen.

## Ablauf
1. **Jetzt (Projektleiter):** `kennnummern_lesen/01.sql` … `08.sql` (je ≤ 4 kB, nur SELECT) an der echten Datenbank. Je Vorgänger: treffer, treffer_frei
   (erwartet 1; 0 = live schon gesperrt → entfällt wie in BB5), kennnummer, alle_ids, einheit (für funktionen.trig, stochastik.mehrstufig,
   zahlen.schranken: Einheit-id in `kennnummern.json`, Feld einheiten), freigegeben, tipp_gleich, weg_gleich, keine_fehlbilder, in_aufgabe_vtest,
   vorrat, **vorrat_frei / vorrat_gesamt** (Live-Vorrat der Etappe), eintrag.
2. Danach: Kennnummern eintragen, Pakete bauen (`tools/bestand_berichtigung6_sql.py`, Stufe 2), Test, Blindlösung auswerten.

## Blindlösung
`bauen.py --blind /home/claude/arbeit/blind-bb6` → `blind.json` (66 neue Fassungen ohne Lösung/Weg/Tipp/Fehlbilder, Erklärungen der 12 Etappen;
Auftrag: mit π-Taste UND mit 3,14 lösen, Rundungsrichtung beurteilen) und `soll.json` (nicht an den Leser).

## Toleranz-Nachweis
| Paar | Vorrat | Soll | mit 3,14 | weitester richtiger Weg | Toleranz neu | 22/7 | 22/7 richtig? | Abstand nächster Fehlwert | nächster Fehlwert |
|---|---|---|---|---|---|---|---|---|---|
| BB6-56 | uebung | 280.7 | 280.9 | 0.2 | 0.2 | 280.6 | ja | 13.3 | mit 3 statt π |
| BB6-57 | uebung | 31.9 | – | 0 | keine | – | – | 0.1 | Grenze, Rundung auf |
| BB6-58 | uebung | 11.7 | – | 0 | keine | – | – | 8.7 | Grenze, Rundung auf |
| BB6-01 | uebung | 1151.9 | 1151.3 | 0.6 | 0.6 | 1152.4 | ja | 51.9 | mit 3 statt π |
| BB6-02 | uebung | 508.9 | 508.7 | 0.22 | 0.3 | 509.1 | ja | 22.9 | mit 3 statt π |
| BB6-03 | uebung | 1393.8 | 1393.1 | 0.7 | 0.7 | 1394.4 | ja | 62.8 | mit 3 statt π |
| BB6-04 | uebung | 974.9 | 974.4 | 0.5 | 0.5 | 975.3 | ja | 43.9 | mit 3 statt π |
| BB6-05 | uebung | 763.4 | 763.0 | 0.4 | 0.4 | 763.7 | ja | 34.4 | mit 3 statt π |
| BB6-06 | uebung | 1206.4 | 1205.8 | 0.64 | 0.7 | 1206.9 | ja | 54.4 | mit 3 statt π |
| BB6-07 | uebung | 2407.5 | 2406.3 | 1.213333 | 1.3 | 2408.5 | ja | 108.5 | mit 3 statt π |
| BB6-08 | uebung | 1647.2 | 1646.4 | 0.8 | 0.8 | 1647.9 | ja | 74.2 | mit 3 statt π |
| BB6-09 | korrektur | 2407.5 | 2406.3 | 1.213333 | 1.3 | 2408.5 | ja | 108.5 | mit 3 statt π |
| BB6-10 | korrektur | 2111.2 | 2110.1 | 1.12 | 1.2 | 2112.0 | ja | 95.2 | mit 3 statt π |
| BB6-11 | sicherung | 2261.9 | 2260.8 | 1.1 | 1.1 | 2262.9 | ja | 101.9 | mit 3 statt π |
| BB6-12 | sicherung | 1272.3 | 1271.7 | 0.6 | 0.6 | 1272.9 | ja | 57.3 | mit 3 statt π |
| BB6-13 | sicherung | 301.6 | 301.4 | 0.2 | 0.2 | 301.7 | ja | 13.6 | mit 3 statt π |
| BB6-14 | sicherung | 256.6 | 256.4 | 0.2 | 0.2 | 256.7 | ja | 11.6 | mit 3 statt π |
| BB6-15 | uebung | 3769.9 | 3768.0 | 1.9 | 1.9 | 3771.4 | ja | 169.9 | mit 3 statt π |
| BB6-16 | uebung | 801.1 | 800.7 | 0.4 | 0.4 | 801.4 | ja | 36.1 | mit 3 statt π |
| BB6-17 | uebung | 628.3 | 628.0 | 0.3 | 0.3 | 628.6 | ja | 28.3 | mit 3 statt π |
| BB6-18 | uebung | 754 | 753.6 | 0.4 | 0.4 | 754.3 | ja | 34.0 | mit 3 statt π |
| BB6-19 | uebung | 549.8 | 549.5 | 0.3 | 0.3 | 550.0 | ja | 24.8 | mit 3 statt π |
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
| BB6-32 | uebung | 26521.8 | 26508.4 | 13.4 | 13.4 | 26532.5 | ja | 1195.3 | mit 3 statt π |
| BB6-33 | uebung | 254.5 | 254.3 | 0.2 | 0.2 | 254.6 | ja | 11.5 | mit 3 statt π |
| BB6-34 | uebung | 33510.3 | 33493.3 | 17.0 | 17.0 | 33523.8 | ja | 1510.3 | mit 3 statt π |
| BB6-35 | uebung | 523.6 | 523.3 | 0.3 | 0.3 | 523.8 | ja | 23.6 | mit 3 statt π |
| BB6-36 | uebung | 5575.3 | 5572.5 | 2.846667 | 2.9 | 5577.5 | ja | 251.3 | mit 3 statt π |
| BB6-37 | uebung | 4188.8 | 4186.7 | 2.133333 | 2.2 | 4190.5 | ja | 188.8 | mit 3 statt π |
| BB6-38 | uebung | 1017.9 | 1017.4 | 0.54 | 0.6 | 1018.3 | ja | 45.9 | mit 3 statt π |
| BB6-39 | uebung | 3053.6 | 3052.1 | 1.52 | 1.6 | 3054.9 | ja | 137.6 | mit 3 statt π |
| BB6-40 | uebung | 2123.7 | 2122.6 | 1.1 | 1.1 | 2124.6 | ja | 95.7 | mit 3 statt π |
| BB6-41 | uebung | 1520.5 | 1519.8 | 0.74 | 0.8 | 1521.1 | ja | 68.5 | mit 3 statt π |
| BB6-42 | uebung | 4188.8 | 4186.7 | 2.133333 | 2.2 | 4190.5 | ja | 188.8 | mit 3 statt π |
| BB6-43 | korrektur | 1809.6 | 1808.6 | 1.0 | 1.0 | 1810.3 | ja | 81.6 | mit 3 statt π |
| BB6-44 | korrektur | 4300.8 | 4298.7 | 2.2 | 2.2 | 4302.6 | ja | 193.8 | mit 3 statt π |
| BB6-45 | korrektur | 2144.7 | 2143.6 | 1.126667 | 1.2 | 2145.5 | ja | 96.7 | mit 3 statt π |
| BB6-46 | sicherung | 113097.3 | 113040.0 | 57.3 | 57.3 | 113142.9 | ja | 5097.3 | mit 3 statt π |
| BB6-47 | sicherung | 380.1 | 379.9 | 0.2 | 0.2 | 380.3 | ja | 17.1 | mit 3 statt π |
| BB6-48 | sicherung | 5575.3 | 5572.5 | 2.846667 | 2.9 | 5577.5 | ja | 251.3 | mit 3 statt π |
| BB6-49 | sicherung | 5026.5 | 5024.0 | 2.5 | 2.5 | 5028.6 | ja | 226.5 | mit 3 statt π |
| BB6-50 | uebung | 50.27 | 50.24 | 0.03 | 0.03 | 50.29 | ja | 2.27 | mit 3 statt π |
| BB6-51 | uebung | 78.54 | 78.5 | 0.04 | 0.04 | 78.57 | ja | 3.54 | mit 3 statt π |
| BB6-52 | uebung | 53.01 | 52.99 | 0.0225 | 0.03 | 53.04 | ja | 2.39 | mit 3 statt π |
| BB6-54 | uebung | 4779.4 | 4777.0 | 2.42 | 2.5 | 4781.3 | ja | 215.4 | mit 3 statt π |
| BB6-53 | uebung | 91.63 | 91.58 | 0.05 | 0.05 | 91.67 | ja | 4.13 | mit 3 statt π |
| BB6-55 | uebung | 599.5 | 599.1 | 0.6392 | 0.7 | 599.7 | ja | 27.1 | mit 3 statt π |
| BB6-60 | uebung | 942 | – | 0 | keine | – | – | 706.0 | Grenze, Rundung normal |
| BB6-61 | uebung | 0.558 | – | 0 | keine | – | – | 0.116 | Grenze, Rundung normal |
| BB6-62 | bonus | 35 | – | 0 | keine | – | – | 1.0 | Grenze, Rundung ab |
| BB6-63 | uebung | 4.2 | – | 0 | keine | – | – | 0.1 | Grenze, Rundung auf |
| BB6-64 | uebung | 8.05 | – | 0 | keine | – | – | 0.51 | Grenze, Rundung normal |
| BB6-65 | uebung | 12.38 | – | 0 | keine | – | – | 1.12 | Grenze, Rundung normal |
| BB6-66 | uebung | 5.42 | – | 0 | keine | – | – | 0.36 | Grenze, Rundung normal |

## Paare
| Paar | Art | Vorgänger | Lernkarte | Vorrat | Einheit | Änderung |
|---|---|---|---|---|---|---|
| BB6-01 | toleranz | raum.pyramide_kegel_kugel [84] | kegel_volumen | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,6 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-02 | toleranz | raum.pyramide_kegel_kugel [86] | kegel_volumen | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,3 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-03 | toleranz | raum.pyramide_kegel_kugel [88] | kegel_volumen | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,7 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-04 | toleranz | raum.pyramide_kegel_kugel [93] | kegel_volumen | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,5 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-05 | toleranz | raum.pyramide_kegel_kugel [97] | kegel_volumen | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,4 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-06 | toleranz | raum.pyramide_kegel_kugel [98] | kegel_volumen | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,7 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-07 | toleranz | raum.pyramide_kegel_kugel [99] | kegel_volumen | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,3 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-08 | toleranz | raum.pyramide_kegel_kugel [102] | kegel_volumen | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,8 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-09 | toleranz | raum.pyramide_kegel_kugel [114] | kegel_volumen | korrektur | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,3 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-10 | toleranz | raum.pyramide_kegel_kugel [116] | kegel_volumen | korrektur | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,2 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-11 | toleranz | raum.pyramide_kegel_kugel [117] | kegel_volumen | sicherung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,1 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-12 | toleranz | raum.pyramide_kegel_kugel [118] | kegel_volumen | sicherung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,6 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-13 | toleranz | raum.pyramide_kegel_kugel [120] | kegel_volumen | sicherung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,2 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-14 | toleranz | raum.pyramide_kegel_kugel [121] | kegel_volumen | sicherung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,2 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-15 | toleranz | raum.pyramide_kegel_kugel [125] | kegel_mantel | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,9 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-16 | toleranz | raum.pyramide_kegel_kugel [126] | kegel_mantel | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,4 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-17 | toleranz | raum.pyramide_kegel_kugel [127] | kegel_mantel | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,3 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-18 | toleranz | raum.pyramide_kegel_kugel [131] | kegel_mantel | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,4 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-19 | toleranz | raum.pyramide_kegel_kugel [133] | kegel_mantel | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,3 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-20 | toleranz | raum.pyramide_kegel_kugel [139] | kegel_mantel | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,1 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-21 | toleranz | raum.pyramide_kegel_kugel [141] | kegel_mantel | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,9 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-22 | toleranz | raum.pyramide_kegel_kugel [143] | kegel_mantel | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,4 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-23 | toleranz | raum.pyramide_kegel_kugel [145] | kegel_mantel | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,0 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-24 | toleranz | raum.pyramide_kegel_kugel [155] | kegel_mantel | test | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,4 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-25 | toleranz | raum.pyramide_kegel_kugel [156] | kegel_mantel | korrektur | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,7 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-26 | toleranz | raum.pyramide_kegel_kugel [157] | kegel_mantel | korrektur | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,1 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-27 | toleranz | raum.pyramide_kegel_kugel [158] | kegel_mantel | korrektur | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,3 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-28 | toleranz | raum.pyramide_kegel_kugel [159] | kegel_mantel | sicherung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,4 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-29 | toleranz | raum.pyramide_kegel_kugel [160] | kegel_mantel | sicherung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,8 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-30 | toleranz | raum.pyramide_kegel_kugel [163] | kegel_mantel | sicherung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,0 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-31 | toleranz | raum.pyramide_kegel_kugel [164] | kegel_mantel | sicherung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,9 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-32 | toleranz | raum.pyramide_kegel_kugel [170] | kugel | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 13,4 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-33 | toleranz | raum.pyramide_kegel_kugel [171] | kugel | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,2 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-34 | toleranz | raum.pyramide_kegel_kugel [172] | kugel | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 17,0 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-35 | toleranz | raum.pyramide_kegel_kugel [174] | kugel | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,3 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-36 | toleranz | raum.pyramide_kegel_kugel [176] | kugel | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 2,9 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-37 | toleranz | raum.pyramide_kegel_kugel [178] | kugel | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 2,2 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-38 | toleranz | raum.pyramide_kegel_kugel [179] | kugel | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,6 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-39 | toleranz | raum.pyramide_kegel_kugel [180] | kugel | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,6 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-40 | toleranz | raum.pyramide_kegel_kugel [182] | kugel | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,1 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-41 | toleranz | raum.pyramide_kegel_kugel [183] | kugel | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,8 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-42 | toleranz | raum.pyramide_kegel_kugel [185] | kugel | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 2,2 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-43 | toleranz | raum.pyramide_kegel_kugel [198] | kugel | korrektur | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,0 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-44 | toleranz | raum.pyramide_kegel_kugel [199] | kugel | korrektur | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 2,2 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-45 | toleranz | raum.pyramide_kegel_kugel [200] | kugel | korrektur | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,2 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-46 | toleranz | raum.pyramide_kegel_kugel [201] | kugel | sicherung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 57,3 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-47 | toleranz | raum.pyramide_kegel_kugel [202] | kugel | sicherung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,2 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-48 | toleranz | raum.pyramide_kegel_kugel [203] | kugel | sicherung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 2,9 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-49 | toleranz | raum.pyramide_kegel_kugel [204] | kugel | sicherung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 2,5 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-50 | toleranz | raum.pyramide_kegel_kugel [213] | sachkontext | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,03 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-51 | toleranz | raum.pyramide_kegel_kugel [217] | sachkontext | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,04 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-52 | toleranz | raum.pyramide_kegel_kugel [221] | sachkontext | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,03 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-53 | toleranz | raum.pyramide_kegel_kugel [223] | sachkontext | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,05 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-54 | toleranz | raum.pyramide_kegel_kugel [222] | sachkontext | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 2,5 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-55 | toleranz | raum.pyramide_kegel_kugel [232] | sachkontext | uebung | 65 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,7 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-56 | toleranz | funktionen.trig [17] | bogenmass | uebung | live lesen | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,2 (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB6-57 | berichtigt | messen.prisma_zylinder [123] | zylinder_volumen | uebung | 94 | Text: „so, dass die 10 l sicher hineinpassen“ und π-Satz; Lösung 31,9 (aufgerundet), Toleranz gestrichen; Lösungsweg mit dem Aufrunden. |
| BB6-58 | toleranz | messen.prisma_zylinder [210] | sach | uebung | 94 | Text: „so, dass die 330 ml sicher hineinpassen“ und π-Satz; Toleranz gestrichen (π-Taste, 3,14 und Zwischenergebnis ergeben 11,7). |
| BB6-59 | toleranz | raum.pyramide_kegel_kugel [150] | kegel_mantel | uebung | 65 | „mindestens“ gestrichen (Frage nach dem Papier für den Mantel), π-Satz; Toleranz gestrichen (alle Wege ergeben 613). |
| BB6-60 | toleranz | raum.schraegbilder [133] | rotation | uebung | 310 | π-Satz in den Text; Toleranz gestrichen (π-Taste, 3,14 und Zwischenergebnis ergeben 942). |
| BB6-61 | toleranz | stochastik.mehrstufig [152] | gegenereignis | uebung | live lesen | Rundungssatz umformuliert (neue Fassung braucht anderen Text); Toleranz gestrichen. |
| BB6-62 | toleranz | trigo.pythagoras [251] | anwendung | bonus | 37 | Text: „so, dass der Balken sicher aus dem Stamm passt“; Toleranz gestrichen. |
| BB6-63 | toleranz | trigo.rechtwinklig [117] | seite | uebung | 38 | Text: „so, dass die Leiter sicher reicht“ (bisher nur im Tipp); Toleranz gestrichen. |
| BB6-64 | toleranz | zahlen.schranken [114] | produkt | uebung | live lesen | Rundungsangabe als Satz (neue Fassung braucht anderen Text); Toleranz gestrichen. |
| BB6-65 | toleranz | zahlen.schranken [126] | produkt | uebung | live lesen | Rundungsangabe als Satz (neue Fassung braucht anderen Text); Toleranz gestrichen. |
| BB6-66 | toleranz | zahlen.schranken [140] | produkt | uebung | live lesen | Rundungsangabe als Satz (neue Fassung braucht anderen Text); Toleranz gestrichen. |

## Dateien
`inhalt.py`, `bauen.py` (`--pruefen`, `--woerter`, `--blind`), `nachrechnen.py` (`--tabelle`), `vorschlag.json`, `kennnummern.json`,
`kennnummern_lesen/01–08.sql`; `tools/bestand_berichtigung6_sql.py` (Stufe 1: `--kennnummern-sql [--schreiben|--pruefen]`).
