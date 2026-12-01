# Welle 1: Nachbesserung der Test-Aufgaben (Endstand nach Runde 7)

Stand 01.12.2026, Zweig `schreiber-w1-fix3` (Runde 5 auf `lernen-app` 32fcfdf6, Runde 6 nach Übernahme von `lernen-app` 143fbbc9, Runde 7 nach Übernahme von 4758c92e; Runden 2 bis 4 auf `schreiber-w1-fix2`). Nicht eingespielt; SQL-Pakete (`tools/tests/aus/`) nicht gebaut oder geändert.

## Herkunft

- **Runde 1:** Sechs Befunde stammen aus der Blindlösung der Welle 1: VT1A-031, VT1A-051, VT1B-027, VT1B-032, VT1B-037 und VT2-098. Ein Befund stammt aus dem Pilot am Testkind: VT2-038. Alle sieben waren Test-Aufgaben (Pool `test`).
- **Runde 2:** Die Gegenprüfung (Werkstatt-Nachricht 1300) befand alle sieben Sollantworten für eindeutig und richtig. Ihr Urteil lautete trotzdem „vor dem Einspielen fachlich nachbessern“. Daraus folgen drei Aufträge: VT1A-031 und VT1B-037 noch einmal neu schreiben, und die Etappen ueber_kreuz und scheinloesung so ordnen, dass der Test die anspruchsvollste Aufgabe ist. Deshalb sind die Geschwister VT1B-028, VT1B-030 und VT1B-033 neu im Umfang. Sie wurden einfacher gemacht; die alten, zu schweren Tests kommen nicht zurück.
- **Runde 3:** In der Blindlösung der Runde 2 stimmten alle sieben Antworten mit dem Soll überein, und die Reihenfolge der Schwere passte in ueber_kreuz und scheinloesung. In der Etappe verhaeltnis blieb ein Rest: Die Korrektur VT1B-039 (Saftanteil halbieren, ohne Mengen, Wort „Anteil“) war abstrakter als der Test VT1B-037. Darum ist VT1B-039 neu im Umfang.
- **Runde 4:** Die Blindlösung der Etappe verhaeltnis (Stand 89ac7802) zeigte zweierlei. VT1B-039 hatte eine zweite Lesart und drei Lücken. VT1B-040 (allgemeine a, b) stufte der Leser als schwerste Aufgabe der Etappe ein, vor dem Test 037. Beide sind in Runde 4 überarbeitet.
- **Runde 5:** Die Gegenprüfung 1307 zum Austausch-Paket der zwölf Kennungen bestätigte Technik, Sollantworten und Probelauf. Ihr Urteil lautete trotzdem NEIN, weil drei Tests nicht zu den anspruchsvollsten ihrer Etappe gehörten (VT2-098, VT1B-037, VT1A-031) und der Bericht die Blindlösung von 039 und 040 noch als offen führte. In Runde 5 sind nur diese drei Tests geändert; die übrigen neun der zwölf Kennungen bleiben, wie sie sind.
- **Runde 6:** Die Blindlösung der Runde 5 fand keine Mängel: 037 auf Rang 1 von 7, 098 auf Rang 2, 031 auf Rang 2. Bei 031 gab es aber einen Grenzfall: Die richtige Möglichkeit nannte als einzige „plus und mal“, gab die Regel der Karte fast wörtlich wieder und war verschachtelt („ändert den Wert nur bei plus und mal nicht“). Außerdem ist die Live-id 48579 eine andere Übung als in Runde 5 angenommen (Mehl : Zucker 5 : 2 → 5 : 4). Deshalb wurden in Runde 6 die Möglichkeiten von 031 neu gefasst und der Zusammenhang von 037 gewechselt (Murmeln statt Mehl/Zucker).
- **Runde 7:** Die Gegenprüfung 1313 hält VT2-098 für tragfähig und VT1B-037 für vertretbar; beide werden nicht mehr geändert. Offen blieb VT1A-031: Der Stamm verriet die Einordnung (A und C gegen B und D), und die einzige Möglichkeit, die A und C als reine Malrechnungen benennt, ließ sich an den sichtbaren Rechenzeichen wählen. Verlangt waren zwei Möglichkeiten mit derselben Einordnung, die sich erst an der rechnerischen Wirkung bei B und D unterscheiden.

## Gegenüber dem eingespielten Stand geänderte Kennungen (12)

Verglichen wurde mit dem eingefrorenen Inhaltsstand der Welle 1 (`tools/vtest_sql.py`, Commit 2b6ffef5). Geändert haben sich genau zwölf Kennungen:

VT1A-031, VT1A-051, VT1B-027, VT1B-028, VT1B-030, VT1B-032, VT1B-033, VT1B-037, VT1B-039, VT1B-040, VT2-038, VT2-098.

In Runde 5 wurden von diesen zwölf VT1A-031, VT1B-037 und VT2-098 gegenüber dem Paket der Gegenprüfung 1307 (lernen-app 32fcfdf6) noch einmal geändert, in Runde 6 gegenüber lernen-app 143fbbc9 nur VT1A-031 und VT1B-037. Pool und Stufe sind bei allen gleich geblieben (Tests Stufe 3; 028, 033 und 039 Korrektur, Stufe 2; 030 und 040 Sicherung, Stufe 3). Typ, Form und Antwortform haben sich bei einigen Aufgaben geändert; die Gegenprüfung hat das akzeptiert:

| Kennung | Rolle | Typ alt → neu | Form alt → neu | Antwortform alt → neu |
|---|---|---|---|---|
| VT1A-031 | test | parameter → begruenden | umkehren → – | zahl → auswahl (Runde 5) |
| VT1A-051 | test | verknuepfen → rueckwaerts | zwei_wege → umkehren | zahl (gleich) |
| VT1B-027 | test | begruenden → fehler | – → fehler_detektiv | auswahl → luecken |
| VT1B-028 | korrektur | umkehr (gleich) | – (gleich) | luecken (gleich) |
| VT1B-030 | sicherung | parameter → transfer | umkehren → – | zahl (gleich) |
| VT1B-032 | test | parameter → transfer | – (gleich) | luecken (gleich) |
| VT1B-033 | korrektur | umkehr (gleich) | umkehren (gleich) | zahl (gleich) |
| VT1B-037 | test | transfer (gleich) | – (gleich; in Runde 2 bis 4 zwei_wege) | zahl → luecken |
| VT1B-039 | korrektur | darstellung (gleich) | bruecke (gleich) | luecken (gleich; jetzt 2 Lücken) |
| VT1B-040 | sicherung | begruenden (gleich) | – (gleich) | auswahl (gleich) |
| VT2-038 | test | transfer (gleich) | – (gleich) | luecken (gleich) |
| VT2-098 | test | transfer → parameter (Runde 5) | – (gleich) | zahl → luecken (Runde 5) |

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

### VT1A-031 (zahlen.rechengesetze, vorteil, test) – Runden 5 bis 7

- **Verlauf:**
  - vor Runde 1: □ · 23 · △ = 4 600 (zu schwer);
  - Runde 1: 25 · 37 · 4 · 48 mit gegebenem 37 · 48 (zu nah an der Karte);
  - Runde 2: Zählfrage „bei wie vielen …“ (durch Einsetzen lösbar);
  - Runde 5: Die Regel war zu wählen; die richtige Möglichkeit gab die Karten-Regel fast wörtlich wieder;
  - Runde 6: Begründung an den Zeilen; der Stamm verriet aber die Einordnung, und die richtige Möglichkeit war an den Rechenzeichen erkennbar (Gegenprüfung 1313).
- **Wortlaut alt (Runde 6):** Stamm mit dem Satz „Bei A und C bleibt der Wert für jede Zahl □ gleich, bei B und D nicht. Welche Begründung passt zu allen vier Zeilen?“. Möglichkeiten:
  - „Bei B gibt 75 − 25 keine glatte Zahl und bei D gibt 25 · 4 keine; A und C geben glatte Zahlen.“
  - **„Bei B wird bei minus zusammengefasst und bei D bei geteilt; A und C haben nur Malzeichen.“**
  - „Bei B stehen 75 und 25 getrennt und bei D 25 und 4; in A und C stehen sie nebeneinander.“
  - „Bei B und D wird getauscht, bei minus und bei mal; A und C werden nur zusammengefasst.“
- **Wortlaut neu (Runde 7, Auswahl, begruenden, richtige Möglichkeit fest an zweiter Stelle):** „□ steht für eine der Zahlen 200, 300, 400, … Ein Kind formt vier Rechnungen um und glaubt, der Wert bleibe jedes Mal gleich. A: 4 · □ · 25 = □ · 100. B: □ − 75 − 25 = □ − (75 − 25). C: 8 · □ · 125 · 3 = □ · 3 000. D: □ : 25 · 4 = □ : 100. Welche Aussage über die vier Umformungen stimmt für jede dieser Zahlen □?“
  1. „Gleich bleiben dabei nur A und C; bei B zieht man rechts 100 zu viel ab, und bei D ist links 4-mal so viel wie rechts.“ (118 Zeichen)
  2. **richtig:** „Gleich bleiben dabei nur A und C; bei B zieht man rechts 50 statt 100 ab, und bei D ist links 16-mal so viel wie rechts.“ (120)
  3. „Gleich bleiben dabei nur A, C und D; bei D wird 25 · 4 nur zu 100 zusammengefasst, und bei B zieht man rechts 100 zu viel ab.“ (125)
  4. „Gleich bleiben dabei nur A, B und C; bei B wird 75 − 25 nur früher gerechnet, und bei D ist links 4-mal so viel wie rechts.“ (123)

  In der App stehen die Möglichkeiten ohne Buchstaben; die Nummern hier dienen nur dem Bericht, damit sie nicht mit den Zeilen A–D verwechselt werden.
- **Bau:**
  - Der Stamm nennt die Einordnung nicht mehr.
  - Möglichkeit 1 und 2 haben dieselbe, richtige Einordnung (A und C) und unterscheiden sich erst an der Wirkung:
    - Bei B werden links 75 + 25 = 100 abgezogen, rechts nur 75 − 25 = 50; rechts kommt also für jedes □ 50 mehr heraus. „100 zu viel abgezogen“ ist falsch.
    - Bei D ist links □ : 25 · 4 = 4/25 von □, rechts □ : 100 = 1/100 von □; links ist also 16-mal so viel. „4-mal“ ist falsch, das wäre der Fehler, nur die 4 zu sehen.
  - Möglichkeit 3 ordnet D falsch ein (geteilt und mal wie zweimal mal), Möglichkeit 4 ordnet B falsch ein (bei minus zusammengefasst wie bei plus). Ihre Wirkungs-Aussagen sind ebenfalls falsch.
  - Alle vier Möglichkeiten sind gleich gebaut (Einordnung; Aussage zu B oder D; Aussage zu D oder B) und ähnlich lang; keine gibt den Merksatz der Karte wieder.
- **Lösung:** Möglichkeit 2. Mit □ = 200 ist bei B links 100, rechts 150; bei D links 32, rechts 2. Bei jedem □ werden links 100 abgezogen, rechts 50, und links steht 4/25 von □, rechts 1/100 von □ (16-mal so viel).
- **Vergleich mit den zwei härtesten Übungen der Etappe:**
  - „Rechne geschickt: 1 + 2 + … + 20“: ein Trick für eine Rechnung.
  - „Welche Gleichung ist falsch? …“: eine Gleichung mit festen Zahlen.

  Der Test verlangt mehr: Einordnung aller vier Umformungen für alle □ und dazu die rechnerische Wirkung der beiden falschen.
- **Abgrenzung:** 032 vergleicht zwei Produkte; 033 bestimmt die Wirkung eines falschen Ausgleichs bei minus (um 6 zu klein); 034 (Schema) wählt eine richtige Zeile unter festen Rechnungen. 031 und 033 teilen die Frage nach der Wirkung, aber 033 betrifft nur eine Umformung mit Ausgleich.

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

### VT1B-037 (gleichungen.bruch, verhaeltnis, test) – Runden 5 und 6

- **Verlauf:**
  - vor Runde 1: Mischung aus zwei Mischungen;
  - Runde 1: Teig, vorhandenen Zucker abziehen;
  - Runden 2 bis 4: zwei vorgegebene Ansätze (Ali, Bea). Laut Gegenprüfung 1307 waren damit beide Gleichungen vorgegeben;
  - Runde 5: „In einer Schüssel liegen Mehl und Zucker im Verhältnis 3 : 1. Man gibt 50 g Mehl und 100 g Zucker dazu. Danach stehen Mehl und Zucker im Verhältnis 2 : 1. …“ (450; 150);
  - Runde 6: Der Zusammenhang wechselt zu Murmeln, damit die Aufgabe nicht mit der Übung 48579 (ebenfalls Mehl : Zucker) verwechselt wird. Aufbau und Schwierigkeit bleiben gleich.
- **Berichtigung zur Live-id 48579:** In Runde 5 hatte ich 48579 nach dem Inhalt fälschlich der Übung „Jungen : Mädchen 4 : 5, 2 Jungen dazu, dann 1 : 1“ zugeordnet. Nach Auskunft des Koordinators (aus der Datenbank gelesen) lautet 48579: „In einer Mischung ist das Verhältnis Mehl : Zucker = 5 : 2. Nach dem Zugeben von 120 g Zucker ist das Verhältnis Mehl : Zucker = 5 : 4. Stelle mit m für die Meh…“ (Einheit 20, uebung, verhaeltnis, Lösung 300 g). In `inhalte/themen/gleichungen.bruch.json` habe ich diesen Text nicht gefunden; der Vergleich unten folgt dem gelesenen Wortlaut.
- **Wortlaut neu (Runde 6, Lücken, transfer):** „In einem Glas liegen rote und blaue Murmeln im Verhältnis 3 : 1. Es kommen 20 rote und 40 blaue Murmeln dazu. Danach stehen rote und blaue Murmeln im Verhältnis 2 : 1. Wie viele rote und wie viele blaue Murmeln lagen vorher im Glas?“ Schablone: „rote vorher: □; blaue vorher: □“.
- **Lösung: 180; 60.** Vorher z blaue und 3z rote. Danach (3z + 20) : (z + 40) = 2 : 1, also 3z + 20 = 2z + 80 und z = 60. Probe: danach 200 : 100 = 2 : 1.
- **Fehlbilder:** 240 und 80 (die 20 roten vergessen); 200 und 100 (Anzahlen nach dem Dazugeben genannt).
- **Vergleich mit den zwei härtesten Übungen der Etappe:**
  - **48579** (Mehl : Zucker 5 : 2, 120 g Zucker dazu, dann 5 : 4; Lösung 300 g Mehl): Nur eine Zutat ändert sich. Der Text gibt die Unbekannte vor („Stelle mit m … auf“). Das Mehl bleibt gleich, also ist ein Teil 300 : 5 = 60 g, und 120 g Zucker sind 2 Teile; die Übung lässt sich damit auch ohne Gleichung über Teile lösen.
  - „Zwei Zahlen stehen im Verhältnis 3 : 5. Ihre Differenz ist 14. Wie groß ist die kleinere Zahl?“: ein Schritt über Teile.

  Der Test ist mindestens so schwer wie 48579, eher schwerer:
  - Beide Sorten ändern sich, also bleibt keine Größe fest, und die Teile-Abkürzung der Übung greift nicht.
  - Die Unbekannte muss man selbst wählen; danach steht sie auf beiden Seiten der Verhältnisgleichung.
  - Gefragt sind zwei Anfangsmengen, und die Fehlbilder trennen „vorher“ von „nachher“.
- **Abgrenzung:** 038 (additiv oder multiplikativ), 039 (Saft zur ganzen Schorle, nur Wasser dazu), 040 (je 1 Becher dazu, Vergleich über Kreuz), 041 (Verhältnis als Prozent). Die Murmeln überschneiden sich mit keinem Geschwister-Zusammenhang.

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

### VT2-098 (zahlen.natuerlich, strahl_eintragen, test) – Runde 5

- **Verlauf:** Die Fassung vor Runde 1 (gemeinsame Striche zweier Teilungen, kgV) war kein Stoff der Klasse 5. Die Fassung aus Runde 1 lautete: Striche bei 340 und 400, dazwischen genau 2 Striche; wie viele Abschnitte rechts von 400 liegt die 520? Laut Gegenprüfung 1307 genügen dafür (400 − 340) : 3 = 20 und (520 − 400) : 20 = 6. Die Übung 34650 (nach Inhalt zugeordnet: „Ein Zahlenstrahl beginnt bei 0 und hat 10 gleiche Abschnitte. 360 soll genau auf einem Strich liegen. Der Strahl soll mindestens bis 500 reichen, aber so kurz wie möglich sein. Bei welcher Zahl endet er?“) verlangt dagegen, eine zulässige Schrittweite zu finden und das kleinste Ende zu begründen.
- **Wortlaut alt (Runde 1):** „Auf einem Zahlenstrahl haben alle Striche den gleichen Abstand. An einem Strich steht 340, an einem Strich weiter rechts steht 400. Zwischen diesen beiden Strichen liegen genau 2 weitere Striche. Wie viele Abschnitte rechts vom Strich mit 400 liegt die Zahl 520?“ (Zahl, 6)
- **Wortlaut neu (Runde 5, Lücken, Typ parameter):** „Ein Zahlenstrahl beginnt bei 340 und hat gleich große Abschnitte. Die Zahlen 400 und 520 sollen genau auf einem Strich liegen. Zwischen den Strichen bei 340 und 400 sollen mindestens 3 weitere Striche liegen. Ein Abschnitt soll dabei so groß wie möglich sein. Wie groß ist dann ein Abschnitt, und wie viele Abschnitte sind es vom Anfang bis zur 520?“ Schablone: „ein Abschnitt: □; Abschnitte vom Anfang bis zur 520: □“.
- **Lösung: 15; 12.** Mindestens 3 Striche zwischen 340 und 400 heißt mindestens 4 Abschnitte, also ist ein Abschnitt höchstens 60 : 4 = 15. Mit 15 liegen 400 (4 Abschnitte) und 520 (180 : 15 = 12 Abschnitte) auf Strichen. Das Ergebnis gilt auch, wenn Bruchzahlen als Abschnitt erlaubt wären: Ein Abschnitt ist dann 60 : n mit n mindestens 4, und davon ist 15 der größte.
- **Antwortform und Wege:** Die erste Lücke zeigt, ob Abschnitte statt Striche gezählt wurden (20) und ob die Strich-Bedingung beachtet wurde (60). Die zweite Lücke zeigt, ob vom Anfang 340 gezählt wurde (8 heißt: von 400 aus gezählt; 13 heißt: Striche mitgezählt; 9 heißt: mit 20 gezählt).
- **Vergleich mit den zwei härtesten Übungen der Etappe** (`inhalte/themen/zahlen.natuerlich.json`):
  - Übung 34650 (siehe oben, Lösung 600): eine Bedingung (360 auf einem Strich, Strahl ab 0) und kürzestes Ende.
  - „Eine Zahl wird verdoppelt und dann um 100 vermindert. Es kommt 500 heraus. Markiere die Zahl.“ (rückwärts).

  Der Test verlangt mehr: Es gibt zwei Bedingungen (Zahlen auf Strichen und Mindestzahl an Strichen), eine Größtwahl, der Anfang ist nicht 0, und Abschnitte müssen gegen Striche gezählt werden.
- **Abgrenzung:** 095 (zwei Strahlen, Maßstab), 096 (Verdoppeln bei Anfang 300), 097 (Lena zählt Striche: Urteil über eine fremde Regel), 099 (falsch beschrifteter Strahl).

### VT2-038 (terme.umformen, minusklammer, test) – Runde 1 (Befund aus dem Pilot am Testkind)

- **Alter Mangel:** Die Zählaufgabe mit 38 Werten prüfte Zählen statt der Minusklammer.
- **Neu:** Größter und kleinster Wert von 20 − (a − b), wenn a und b ganze Zahlen von 1 bis 20 sind.
- **Lösung: 39; 1.** 20 − a + b: Der Wert ist am größten bei a = 1 und b = 20, am kleinsten bei a = 20 und b = 1.
- **Fehlbilder:** 20, 18; −20, 0.

## Gegenrechnung und Prüfungen (Endstand)

- `vtest-1a/gegenrechnung.py`: 031 liest die Zeilen A–D aus dem Fragetext und wertet sie für □ = 200 … 9 900 aus (A und C gleich, B und D nicht). Seit Runde 7 wird jede Möglichkeit zerlegt in die Einordnung („Gleich bleiben dabei nur …“) und zwei Wirkungs-Aussagen. Jede Aussage wird für □ = 200 … 9 900 nachgerechnet: was bei B rechts und links abgezogen wird, ob rechts um 100 weniger herauskommt, welches Vielfache D links von rechts ist, ob B oder D den Wert erhält. Nur bei der gespeicherten Möglichkeit stimmen alle (`wahl_genau`); Möglichkeit 1 hat die richtige Einordnung, aber beide Wirkungen falsch. 051 probiert die Einnahmen durch. Ergebnis: 195 Sollantworten, **0 Abweichungen**.
- `vtest-1b/gegenrechnung.py`: 037 probiert die blauen Murmeln vorher durch (rot = 3 · blau, danach 2 : 1). Die Schlüssel für 027, 028, 030, 032, 033 und 039 bleiben aus den Runden 1 bis 4. Ergebnis: 211 Aufgaben, davon 137 ganz neu berechnet, **0 Abweichungen**.
- `vtest-2/gegenrechnung.py`: 098 geht alle Abschnitte d = z/n (auch Bruchteile) durch, baut den Strahl ab 340 Strich für Strich auf, nimmt den größten d, bei dem 400 und 520 auf Strichen und mindestens 3 Striche zwischen 340 und 400 liegen, und zählt die Abschnitte bis 520. 038 setzt alle Paare ein. Ergebnis: **0 Abweichungen**.
- `bauen.py` in vtest-1a, vtest-1b und vtest-2: jeweils „OK“, `tools/vorrat_pruefen.py` (1b) 0 Meldungen. Bei 031 haben die festen Prüfungen in 1a in Runde 5 zweimal angeschlagen: Das Regelwort „darf“ stand nur in falschen Möglichkeiten, und die Lage der richtigen Antwort war ungleich verteilt; die Lage ist seitdem fest auf B. In Runde 6 schlugen sie erneut an: erst wegen gleichen Urteils (gemeinsamer Anfang vor „, weil“), dann wegen eines Zwillingspaars, das die richtige Möglichkeit enthielt. Beides ist durch Umformulieren behoben.
- `python3 -I tools/vtest_pruefen.py --runde 1a`, `--runde 1b`, `--runde 2`: jeweils „OK – keine Fehler“.
- `pruefen-aufgabentexte.py`: vtest-1a, `vtest-1b/gleichungen.bruch.json` und vtest-2 jeweils „OK“.
- Maschineller Vergleich: Runde 5 änderte gegenüber `lernen-app` 32fcfdf6 nur VT1A-031, VT1B-037 und VT2-098, Runde 6 gegenüber 143fbbc9 nur VT1A-031 und VT1B-037. Gegenüber dem eingespielten Stand (2b6ffef5) sind es weiter die zwölf Kennungen oben.

## Blindlösungen

- **Runde 2** (blind-w1fix2): sieben ok (031, 027, 028, 030, 032, 033, 037); die Reihenfolge der Schwere in ueber_kreuz und scheinloesung stimmte.
- **Runde 3** (blind-w1fix3, Etappe verhaeltnis): Befund zu 039, daraus Runde 4.
- **Runde 4** (blind-w1fix4, Etappe verhaeltnis, Stand edf1bffa), hiermit nachgetragen:
  - 037 ok (160; 60; 560);
  - 039 ok (1 600; 800; die zweite Lesart ist durch „ganze Schorle“ ausgeschlossen);
  - 040 Grenzfall: Richtig ist die Möglichkeit mit 4 · 5 = 20 > 6 · 3 = 18. Der Leser merkt an, dass man die richtige Möglichkeit an den Kreuzprodukten erkennen kann und dass die Karte nur die Gleichheit zweier Verhältnisse lehrt, keinen Vergleich;
  - 038 und 041 Grenzfälle (nicht im Umfang der Nachbesserung).

  Die Reihenfolge laut Leser war 037 > 041 > 039 > 040 > 038; der Test war nach Schritten die anspruchsvollste Aufgabe.
- **Runde 5:** Für den getrennten Leser liegen die Dateien `/home/claude/arbeit/blind-w1fix5/` a.json (Etappe vorteil, VT1A-031 bis 035), b.json (verhaeltnis, VT1B-037 bis 041) und c.json (strahl_eintragen, VT2-095 bis 099) bereit. Dazu kommt auftrag.json: Die Aufgaben sollen gelöst und in die Etappe eingeordnet werden, im Vergleich mit den zwei härtesten Übungen je Etappe. Ergebnis: keine Mängel. 037 Rang 1 von 7, 098 Rang 2 von 7 (knapp hinter der Übung 34650), 031 Rang 2 von 7 mit Grenzfall (richtige Möglichkeit am Wortlaut der Karte erkennbar). Daraus folgt Runde 6.
- **Runde 6:** Eingaben in `/home/claude/arbeit/blind-w1fix6/` (a.json: VT1A-031; b.json: VT1B-037). Danach folgte die Gegenprüfung 1313 (siehe Herkunft).
- **Runde 7:** Die Eingabe für den getrennten Leser liegt in `/home/claude/arbeit/blind-w1fix7/a.json` (ganze Etappe vorteil, VT1A-031 bis 035, damit der Leser einordnen kann). Die Blindlösung steht noch aus.

### Bekannte Grenzfälle außerhalb der zwölf Kennungen (nur vermerkt)

- VT2-096: Einsetzen eines Beispiels schließt die falschen Möglichkeiten aus.
- VT2-097: Die richtige Möglichkeit gibt fast wörtlich den Karten-Fehler wieder.
- VT2-099: Die richtige Möglichkeit nennt die Differenzen schon; laut Leser die leichteste Aufgabe der Etappe.
- VT1B-038: „Im Moment“ verrät, dass das Altersverhältnis nicht bleibt.
- Aus Runde 4: VT1B-040 vergleicht Verhältnisse, die Karte lehrt nur ihre Gleichheit; VT1B-041 lässt sich mit a = 4, b = 5 einsetzen. Laut Leser in Runde 5 inzwischen „ok“.

## Offen

1. Die Blindlösung der Runde-7-Fassung von VT1A-031 steht noch aus (Eingabe in blind-w1fix7).
2. Bei 031 lässt sich die Wirkung bei B und D auch durch Einsetzen einer Zahl ablesen (□ = 200: 100 gegen 150, 32 gegen 2). Weil beide Seiten mit □ gleichmäßig wachsen, gilt der Befund dann für jedes □. Die Möglichkeiten zwingen aber dazu, die Wirkung genau zu bestimmen (50 statt 100; 16-mal statt 4-mal), statt nur Gleich oder Ungleich festzustellen.
3. Die Grenzfälle außerhalb der zwölf Kennungen (VT2-096, -097, -099, VT1B-038) sind oben vermerkt und nicht bearbeitet.
4. Nähe unter Geschwistern bei verschiedenem Zugang: 031 und 033 (Wirkung einer falschen Umformung), 031 und 034, 051 und 054, 098 und 097, 037 und 040.
