# Welle 1: Nachbesserung der Test-Aufgaben (Endstand nach Runde 4)

Stand 01.12.2026, Zweig `schreiber-w1-fix2` (auf `lernen-app` 20d8c8f2). Nicht eingespielt; SQL-Pakete (`tools/tests/aus/`) nicht gebaut oder geändert.

## Herkunft

- **Runde 1:** Sechs Befunde stammen aus der Blindlösung der Welle 1: VT1A-031, VT1A-051, VT1B-027, VT1B-032, VT1B-037 und VT2-098. Ein Befund stammt aus dem Pilot am Testkind: VT2-038. Alle sieben waren Test-Aufgaben (Pool `test`).
- **Runde 2:** Die Gegenprüfung (Werkstatt-Nachricht 1300) befand alle sieben Sollantworten für eindeutig und richtig. Ihr Urteil lautete trotzdem „vor dem Einspielen fachlich nachbessern“. Daraus folgen drei Aufträge: VT1A-031 und VT1B-037 noch einmal neu schreiben, und die Etappen ueber_kreuz und scheinloesung so ordnen, dass der Test die anspruchsvollste Aufgabe ist. Deshalb sind die Geschwister VT1B-028, VT1B-030 und VT1B-033 neu im Umfang. Sie wurden einfacher gemacht; die alten, zu schweren Tests kommen nicht zurück.
- **Runde 3:** In der Blindlösung der Runde 2 stimmten alle sieben Antworten mit dem Soll überein, und die Reihenfolge der Schwere passte in ueber_kreuz und scheinloesung. In der Etappe verhaeltnis blieb ein Rest: Die Korrektur VT1B-039 (Saftanteil halbieren, ohne Mengen, Wort „Anteil“) war abstrakter als der Test VT1B-037. Darum ist VT1B-039 neu im Umfang.
- **Runde 4:** Die Blindlösung der Etappe verhaeltnis (Stand 89ac7802) zeigte zweierlei. VT1B-039 hatte eine zweite Lesart und drei Lücken. VT1B-040 (allgemeine a, b) stufte der Leser als schwerste Aufgabe der Etappe ein, vor dem Test 037. Beide sind in Runde 4 überarbeitet.

## Gegenüber dem eingespielten Stand geänderte Kennungen (12)

Verglichen wurde mit dem eingefrorenen Inhaltsstand der Welle 1 (`tools/vtest_sql.py`, Commit 2b6ffef5). Geändert haben sich genau zwölf Kennungen:

VT1A-031, VT1A-051, VT1B-027, VT1B-028, VT1B-030, VT1B-032, VT1B-033, VT1B-037, VT1B-039, VT1B-040, VT2-038, VT2-098.

Pool und Stufe sind bei allen gleich geblieben (Tests Stufe 3; 028, 033 und 039 Korrektur, Stufe 2; 030 und 040 Sicherung, Stufe 3). Typ, Form und Antwortform haben sich bei einigen Aufgaben geändert; die Gegenprüfung hat das akzeptiert:

| Kennung | Rolle | Typ alt → neu | Form alt → neu | Antwortform alt → neu |
|---|---|---|---|---|
| VT1A-031 | test | parameter → begruenden | umkehren → – | zahl (gleich) |
| VT1A-051 | test | verknuepfen → rueckwaerts | zwei_wege → umkehren | zahl (gleich) |
| VT1B-027 | test | begruenden → fehler | – → fehler_detektiv | auswahl → luecken |
| VT1B-028 | korrektur | umkehr (gleich) | – (gleich) | luecken (gleich) |
| VT1B-030 | sicherung | parameter → transfer | umkehren → – | zahl (gleich) |
| VT1B-032 | test | parameter → transfer | – (gleich) | luecken (gleich) |
| VT1B-033 | korrektur | umkehr (gleich) | umkehren (gleich) | zahl (gleich) |
| VT1B-037 | test | transfer (gleich) | – → zwei_wege | zahl → luecken |
| VT1B-039 | korrektur | darstellung (gleich) | bruecke (gleich) | luecken (gleich; jetzt 2 Lücken) |
| VT1B-040 | sicherung | begruenden (gleich) | – (gleich) | auswahl (gleich) |
| VT2-038 | test | transfer (gleich) | – (gleich) | luecken (gleich) |
| VT2-098 | test | transfer (gleich) | – (gleich) | zahl (gleich) |

## Warum kein Rollentausch (Weg A)

Geprüft wurde jedes Mal zuerst, ob eine Geschwister-Aufgabe die Test-Rolle übernehmen kann. Das ging in keinem Fall:

- 031: 034 ist die Schema-Aufgabe der Etappe. Würde 035 (Stufe 2) Test, bestünde die Sicherung nur noch aus Stufe 3; vorgeschrieben ist eine Mischung aus Stufe 2 und 3.
- 051: Kein Geschwister prüft Rückwärtsarbeiten.
- 027: 030 war ebenso abstrakt.
- 032: 035 hätte gepasst, aber die alte 032 ist als Sicherung nicht vertretbar.
- 037: 040 prüft nicht die Verhältnisgleichung.
- 098: 099 prüft den Maßstab, nicht das Eintragen.
- 038: Kein Geschwister hat Stufe 3.

Alle alten Tests waren auch als Sicherung zu schwer oder lagen neben der Etappe, daher überall Weg B: gleiche Kennung, gleiche Etappe, gleicher Pool. In 1a und 1b vergibt `bauen.py` die Kennungen nach dem Pool, ein Tausch hätte dort also auch die Kennungen getauscht.

## Je Aufgabe (Endstand)

### VT1A-031 (zahlen.rechengesetze, vorteil, test) – Runde 2 neu

- **Verlauf:** Die Fassung vor Runde 1 (□ · 23 · △ = 4 600, Faktorpaare von 200) war zu schwer und lag neben der Etappe. Die Fassung aus Runde 1 (25 · 37 · 4 · 48 mit gegebenem 37 · 48 = 1 776) war zu nah am Beispiel der Karte (25 · 7 · 4, „25 · 4 = 100“), und das zweite Teilprodukt stand fertig im Text.
- **Neu (Bauplan f, für jede Zahl beurteilen):** „□ steht für eine der Zahlen 200, 300, 400, … Ein Kind formt vier Rechnungen um und glaubt, der Wert bleibe jedes Mal gleich.
  - A: 4 · □ · 25 = □ · 100.
  - B: □ − 75 − 25 = □ − (75 − 25).
  - C: 8 · □ · 125 · 3 = □ · 3 000.
  - D: □ : 25 · 4 = □ : 100.

  Bei wie vielen der vier Umformungen bleibt der Wert für jede dieser Zahlen □ wirklich gleich?“

  Ausrechnen geht nicht, weil □ nicht festliegt. Man muss selbst entscheiden, wann Tauschen und Zusammenfassen erlaubt sind (nur bei plus und mal), und in C das glatte Paar 8 · 125 selbst finden, denn es steht getrennt. Kein schriftliches Teilen.
- **Lösung: 2.** A und C bleiben gleich, weil nur bei mal getauscht und zusammengefasst wird (4 · 25 = 100; 8 · 125 · 3 = 3 000). B ist falsch, weil bei minus zusammengefasst wird: mit □ = 200 ist links 100, rechts 150. D ist falsch, weil geteilt und mal zusammengefasst werden: mit □ = 200 ist links 32, rechts 2.
- **Fehlbilder:** 3 (D mitgezählt), 1 (C nicht erkannt, weil 8 und 125 getrennt stehen), 4 (alles für richtig gehalten).
- **Abgrenzung:** 032 vergleicht zwei feste Produkte. 034 (Schema) wählt eine richtige Zeile unter vier festen, ausrechenbaren Rechnungen. Hier wird jede Umformung für alle □ beurteilt, und eine Umformung ist ohne vorgegebenes glattes Paar zu prüfen.

### VT1A-051 (zahlen.rechengesetze, sach, test) – Runde 1

- **Alter Mangel:** Der Tarifvergleich mit Grundgebühr trifft die Etappe nicht. Die Karte lehrt Rückwärtsarbeiten und den letzten Schritt zuerst umzukehren.
- **Neu:** Bei einem Losverkauf gehen 60 € für Preise ab, den Rest teilen 5 Gruppen gleich auf. Ein Kind beginnt beim Betrag einer Gruppe, rechnet zuerst plus 60 €, dann mal 5 und erhält 370 €. Gefragt: Wie viel wurde wirklich eingenommen?
- **Lösung: 130 €.** 370 : 5 = 74, 74 − 60 = 14 € je Gruppe. Richtig rückwärts: 14 · 5 = 70, 70 + 60 = 130.
- **Fehlbilder:** 370, 14, 70, 310.

### VT1B-027 (gleichungen.bruch, ueber_kreuz, test) – Runde 1

- **Alter Mangel:** Die alte Aufgabe arbeitete mit den Parametern a, b, c, d und war für Klasse 8 zu abstrakt.
- **Neu:** Fehler-Detektiv zu 6/(x − 2) = 4/(x + 1). In Zeile 2 nimmt Jan jeden Zähler mit dem eigenen Nenner mal; das ist der Fehler, den die Karte nennt. Die Antwortform wechselt von Auswahl zu Lücken, weil ein Fehler-Detektiv in 1b nur so oder als Auswahl mit Zeile und Begründung je Möglichkeit erlaubt ist.
- **Lösung: Zeile 2; x = −7.** 6(x + 1) = 4(x − 2), also 2x = −14. Probe: 6/(−9) = −2/3 = 4/(−6).
- **Fehlbilder:** Zeile 3 oder 4; x = 8, 7, −1.

### VT1B-028 (gleichungen.bruch, ueber_kreuz, korrektur) – Runde 2 einfacher

- **Alter Mangel:** Gefragt waren ein Parameter a, für den die Gleichung keine Lösung hat, und die Einzellösung für a = 14. Das war abstrakter als der Test.
- **Neu (konkret, rückwärts über Kreuz):** „In der Gleichung □/(x − 2) = 6/(x + 2) fehlt links der Zähler. Welche Zahl muss dort stehen, damit x = 4 die Lösung ist? Und welche Lösung hat die Gleichung, wenn dort 3 steht?“
- **Lösung: 2; x = 6.** Für x = 4 ist rechts 6/6 = 1, also □/2 = 1 und □ = 2. Mit Zähler 3: 3(x + 2) = 6(x − 2), also 18 = 3x und x = 6. Probe: 3/4 = 6/8.
- **Fehlbilder:** 18 und −6 (eigener Nenner), 6 (rechten Zähler übernommen), 2 (12 − 6 statt 12 + 6).

### VT1B-030 (gleichungen.bruch, ueber_kreuz, sicherung, Stufe 3) – Runde 2 einfacher

- **Alter Mangel:** Gesucht war ein Verhältnis, das für beliebige p und q gilt. Das war abstrakter als der Test.
- **Neu (Typ transfer):** „Teilt man 12 durch eine gedachte Zahl, erhält man dasselbe, wie wenn man 20 durch die um 4 größere Zahl teilt. Welche Zahl ist gedacht?“ Man stellt die Gleichung mit je einem Bruch auf jeder Seite selbst auf und löst sie über Kreuz.
- **Lösung: 6.** 12/x = 20/(x + 4), also 12x + 48 = 20x und x = 6. Probe: 12 : 6 = 2 = 20 : 10.
- **Fehlbilder:** −10 (eigener Nenner), −6 („um 4 größer“ als x − 4 gelesen), 0,5 (4 nicht mit 12 malgenommen).
- **Reihenfolge in der Etappe:** Die Korrekturen 028 und 029 haben Stufe 2. Die Sicherung 030 ist ein konkretes Aufstellen und Lösen, also ungefähr so schwer wie der Test, aber nicht abstrakter. Der Test 027 verlangt zusätzlich, den Fehler zu erkennen.

### VT1B-032 (gleichungen.bruch, scheinloesung, test) – Runde 1

- **Alter Mangel:** Die Gleichung (x² + 4x)/(x² − 4x) = k mit Parameter k war zu schwer.
- **Neu:** Zwei fast gleiche Gleichungen, A: x/(x − 5) = 5/(x − 5) + 2 und B: x/(x − 5) = 3/(x − 5) + 2. Erst der Vergleich der errechneten Zahl mit D entscheidet.
- **Lösung: 0; x = 7.** Bei A kommt x = 5 heraus, eine Scheinlösung. Bei B ist x = 7 erlaubt.
- **Fehlbilder:** 1; 5, −13, −7.

### VT1B-033 (gleichungen.bruch, scheinloesung, korrektur) – Runde 2 einfacher

- **Alter Mangel:** Gesucht war rückwärts der Parameter c = 28 in 7/(x − 4) + 2/x = c/(x² − 4x), mit Hauptnenner. Das war abstrakter als der Test.
- **Neu (ein Nenner):** „In der Gleichung (x + 6)/(x − 3) = c/(x − 3) steht c für eine der Zahlen 1, 2, 3, …, 20. Für welche Zahl c ergibt das Malnehmen mit (x − 3) genau die verbotene Zahl 3, sodass die Gleichung keine Lösung hat?“
- **Lösung: 9.** x + 6 = c, also x = c − 6. Damit x = 3 herauskommt, muss c = 9 sein; dann ist 3 eine Scheinlösung.
- **Fehlbilder:** 3 (verbotene Zahl selbst), −3 (3 − 6 statt 3 + 6), 6 (nur die Zahl aus dem Zähler).
- **Reihenfolge in der Etappe:** Die Korrektur arbeitet jetzt mit einem einzigen Nenner und einem Schritt. Der Test 032 vergleicht zwei Gleichungen mit Ausmultiplizieren und Prüfung an D.

### VT1B-037 (gleichungen.bruch, verhaeltnis, test) – Runde 2 geschärft

- **Verlauf:** Die Fassung vor Runde 1 (Mischung aus zwei Mischungen) war zu schwer. Die Fassung aus Runde 1 (Teig, „vorhandenen Zucker abziehen“) war zu nah am Rezeptbeispiel der Karte; der Blindlöser stufte sie als Grenzfall ein, weil nicht ausdrücklich gesagt war, dass nur noch Zucker dazukommt.
- **Neu (Form zwei_wege, Lücken):** Mehl : Zucker = 5 : 2. In der Schüssel sind 400 g Mehl und 100 g Zucker; es kommt nur noch Zucker dazu. Ali setzt an: 5 : 2 = 400 : x. Bea setzt an: 5 : 2 = 400 : (100 + x). Beide rechnen richtig. Gefragt: Welche Zahl erhält jeder für x, und wie viel wiegt der fertige Teig? Beide Ansätze sind richtig, aber ihr x bedeutet Verschiedenes (ganzer Zucker oder Zucker, der noch fehlt). Den fertigen Teig bekommt nur richtig, wer die Bedeutung unterscheidet.
- **Lösung: 160; 60; 560 g.** Ali: 5x = 800, also x = 160. Bea: 5(100 + x) = 800, also x = 60. Teig: 400 + 160 = 560.
- **Fehlbilder:** 1 000 (Glieder vertauscht); 160 (die 100 in Beas Klammer übersehen); 660 (Alis x als Zugabe gelesen), 460 (Beas x als ganzen Zucker gelesen), 500 (die Zugabe vergessen).
- **Abgrenzung:** 039 fragt nach dem Anteil am Ganzen (Saftanteil halbieren). Hier geht es um das Verhältnis der Zutaten und die Bedeutung der Unbekannten in zwei Ansätzen.

### VT1B-039 (gleichungen.bruch, verhaeltnis, korrektur) – Runden 3 und 4

- **Alter Mangel (Stand vor Runde 3):** Gefragt war „Saftanteil halbieren“ bei 1 : 3, ohne Mengen. Das Wort „Anteil“ ist auf den Karten nicht eingeführt, und die Verhältnisgleichung wurde nicht gebraucht. Die Aufgabe war abstrakter als der Test.
- **Mangel der Runde-3-Fassung (Blindlösung):** Der Satz „bis in je 8 ml der Schorle genau 1 ml Saft ist“ ließ eine zweite Lesart zu: 1 ml Saft auf 8 ml Wasser, das ergibt 1 800, 1 000 und 1 : 8. Die Schablone „1 : □“ legte die 8 nahe, und drei nacheinander abgeleitete Größen verlangten mehr als der Test.
- **Neu (Runde 4, zwei Lücken):** „Eine Schorle besteht aus 200 ml Saft und 600 ml Wasser. Es wird nur Wasser dazugegossen. Am Ende soll gelten: Saft : ganze Schorle = 1 : 8. Wie viel ml sind es dann in der ganzen Schorle, und wie viel ml Wasser wurden dazugegossen?“ Schablone: „ganze Schorle: □ ml; dazugegossenes Wasser: □ ml“. Der Kern bleibt: Die 1 : 8 bezieht sich auf die ganze Schorle, das Wasser muss man erst ausrechnen (Teil : Ganzes gegen Teil : Teil). Das Verhältnis Saft : Wasser = 1 : 7 steht nur noch im Lösungsweg.
- **Prüfung beider Lesarten:** Wer „Saft : ganze Schorle“ wörtlich nimmt, kommt auf 1 600 und 800. Die Lesart Saft : Wasser = 1 : 8 (Ergebnis 1 800 und 1 000) widerspricht jetzt dem ausdrücklichen Wort „ganze Schorle“; sie bleibt nur als Fehlbild. Die Schablone nennt keine Verhältniszahl.
- **Lösung: 1 600 ml; 800 ml.** 1 : 8 = 200 : x, also 1 · x = 8 · 200 und x = 1 600. Darin sind 1 400 ml Wasser; dazugegossen wurden 1 400 − 600 = 800 ml.
- **Fehlbilder:** 1 800 und 1 000 (1 : 8 als Saft : Wasser gelesen); 1 400 und 600 (Wasser verdoppelt); 1 400 in der zweiten Lücke (das ganze Wasser statt des dazugegossenen genannt).
- **Abgrenzung:** 037 (Test) vergleicht Zutat mit Zutat in zwei Ansätzen und verlangt drei Größen. 039 vergleicht eine Zutat mit dem Ganzen, mit einem Ansatz und zwei Lücken.

### VT1B-040 (gleichungen.bruch, verhaeltnis, sicherung, Stufe 3) – Runde 4 konkret

- **Entscheidung:** Ich habe 040 geändert und nicht nur begründet. Die alte Fassung (a : b = 3 : 5 mit beliebigen positiven a und b, Vergleich von (a + 10)/(b + 10) mit 3/5) verlangte eine allgemeine Begründung für alle Zahlen. Das ist abstrakter als der Test 037, der mit festen Mengen arbeitet. Die Gegenprüfung verlangt, dass der Test die anspruchsvollste Aufgabe der Etappe ist; mit allgemeinen a und b ließe sich das nicht überzeugend begründen.
- **Neu (feste Zahlen, Auswahl, Platz der richtigen Möglichkeit wie bisher fest):** Brei aus Haferflocken und Milch im Verhältnis 3 : 5. Tom nimmt von beidem je 1 Becher mehr (4 und 6 Becher). Gefragt: Welche Aussage über Toms Brei stimmt? Entschieden wird mit dem Kreuzprodukt der Karte.
- **Lösung:** „Er hat im Verhältnis mehr Haferflocken, denn 4 · 5 = 20 ist größer als 6 · 3 = 18.“ Als Brüche: 4/6 = 20/30 und 3/5 = 18/30.
- **Ablenker:** „dasselbe Verhältnis, weil gleich viel dazukam“ (Addieren mit Malnehmen verwechselt); „weniger, denn 4 · 6 = 24 > 3 · 5 = 15“ (falsch über Kreuz verbunden); „hängt von der Bechergröße ab“.
- **Kern und Stufe:** Der Kern (dasselbe addieren erhält ein Verhältnis nicht) und die Stufe 3 (begruenden) bleiben. Die Sicherung der Etappe hat damit weiter Stufe 2 und 3 (041 und 040).

### VT2-098 (zahlen.natuerlich, strahl_eintragen, test) – Runde 1

- **Alter Mangel:** Die Aufgabe lief auf das kleinste gemeinsame Vielfache hinaus; das ist kein Stoff der Klasse 5.
- **Neu:** Striche bei 340 und 400, dazwischen 2 weitere Striche. Gefragt: Wie viele Abschnitte rechts vom Strich mit 400 liegt die 520?
- **Lösung: 6.** 3 Abschnitte zu je 20; (520 − 400) : 20 = 6.
- **Fehlbilder:** 4, 8, 9, 26.

### VT2-038 (terme.umformen, minusklammer, test) – Runde 1 (Befund aus dem Pilot am Testkind)

- **Alter Mangel:** Die Zählaufgabe mit 38 Werten prüfte Zählen statt der Minusklammer.
- **Neu:** Größter und kleinster Wert von 20 − (a − b), wenn a und b ganze Zahlen von 1 bis 20 sind.
- **Lösung: 39; 1.** 20 − a + b: Der Wert ist am größten bei a = 1 und b = 20, am kleinsten bei a = 20 und b = 1.
- **Fehlbilder:** 20, 18; −20, 0.

## Gegenrechnung und Prüfungen (Endstand)

- `vtest-1a/gegenrechnung.py`: 031 liest die vier Umformungen aus dem Fragetext und wertet sie für □ = 200 … 9 900 aus. 051 probiert die Einnahmen durch. Ergebnis: 195 Sollantworten, **0 Abweichungen**.
- `vtest-1b/gegenrechnung.py`: neue Schlüssel für 028, 030 und 033 (Durchprobieren auf dem Bruch-Raster mit Nennerprüfung), für 037 (Alis und Beas Gleichung je durchprobiert) und für 039 (Wasser in ml dazugießen, bis Saft : ganze Schorle = 1 : 8); dazu 027 und 032 aus Runde 1. Ergebnis: 211 Aufgaben, davon 137 ganz neu berechnet, **0 Abweichungen**.
- `vtest-2/gegenrechnung.py`: **0 Abweichungen**; vtest-2 ist in Runde 2 unverändert.
- `bauen.py` in vtest-1a und vtest-1b: jeweils „OK“, `tools/vorrat_pruefen.py` 0 Meldungen. Bei 033 hat der Doppelungsvergleich in 1b eine erste Zahlenwahl abgelehnt (gleiche Zahlenmenge und gleicher Sollwert wie Bestandsaufgaben). Die Aufgabe hat jetzt andere Zahlen und den Zahlenbereich 1 bis 20 für c.
- `python3 -I tools/vtest_pruefen.py --runde 1a`, `--runde 1b`, `--runde 2`: jeweils „OK – keine Fehler“.
- `pruefen-aufgabentexte.py`: vtest-1a „OK“, `vtest-1b/gleichungen.bruch.json` 0 auffällig.

## Offen

1. Die Blindlösung der Runde 2 ergab sieben ok, die der Etappe verhaeltnis aus Runde 3 führte zu Runde 4. Die Blindlösung der Runde-4-Fassungen von 039 und 040 steht noch aus; die Eingabe liegt in `/home/claude/arbeit/blind-w1fix4/b.json` (die ganze Etappe verhaeltnis: 037 bis 041). Erwartete Reihenfolge der Schwere: 037 > 040 ≈ 039 > 041 ≈ 038.
2. VT1A-031 ist eine Zählaufgabe mit den Antworten 0 bis 4. Raten trifft mit etwa 20 %. Jede der vier Zeilen muss aber richtig beurteilt sein.
3. Nähe unter Geschwistern bei verschiedenem Zugang: 031 und 034 (Umformungen beurteilen; dort feste Zahlen, eine Zeile wählen), 051 und 054, 098 und 097.
