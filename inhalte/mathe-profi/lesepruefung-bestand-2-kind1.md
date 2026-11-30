# Lesepruefung Bestand 2 (Kind 1): fünf Themen vollständig gelesen

Prüf-Helfer, Branch `helfer-bestand-lesen-2`. Gelesen wurde der Live-Bestand in `inhalte/themen/` (Stand: Branch `lernen-app`, Commit e2d12377). Es wurde keine Aufgabe, keine Erklärung und keine andere Datei geändert; diese Datei und das Hilfsskript `lesepruefung-bestand-2-dump.py` daneben sind neu. Maßstab: Kind 1 (Klasse 5) kennt nur die Erklärung der Karte, frühere Karten des Themas und den Grundschulwortschatz. Regeln: `inhalte/plan/aufgabentexte-regeln.md` (R1, R2), `inhalte/plan/aufgaben-vorgaben.md`.

## 1. Umfang und Methode

Je Thema zuerst die Erklärung aller Karten (Ziel, Merke, Regel, Einstieg, Schritte, Fehler, Wörter, Bildtyp), danach jedes Gerüst: Text, Optionen, Schablone, Hinweis im Feld, Hinweis (H), Lösungsweg (W), Grafikangabe. Ein Gerüst ist Text + Optionen + Schablone mit allen Ziffernfolgen als `#`; Aufgaben mit gleichem Gerüst unterscheiden sich nur in Zahlen, von ihnen wurde eine gelesen. Die genannte Zahl „ca. Vorlagen“ im Auftrag weicht daher von meiner Zählung ab. Die Position ist der 0-basierte Index in `aufgaben[]`; bei Gruppen steht die Zahl betroffener Aufgaben. Lösungen wurden bei den meisten Zahlen- und Logikaufgaben nachgerechnet; ein falsches Ergebnis wurde nicht gefunden, nur Mehrdeutigkeiten (siehe Tabellen).

| Thema | Aufgaben | Gerüste gelesen | Aufgaben mit Grafik | Karten |
|---|---|---|---|---|
| zahlen.ganz | 465 | 317 | 27 | 11 |
| geometrie.grundbegriffe | 279 | 222 | 74 | 7 |
| geometrie.ortslinien | 236 | 160 | 63 | 6 |
| geometrie.winkel | 279 | 170 | 80 | 7 |
| zahlen.teilbarkeit | 239 | 165 | 2 | 7 |
| Summe | 1 498 | 1 034 | 246 | 38 |

Einstufung: **echter Mangel** = ein Kind, das nur die Erklärung kennt, versteht die Aufgabe nicht sicher oder wird getäuscht; bei Kategorie h (Antwortverrat) nur, wenn der Hinweis die Antwort oder den einzigen entscheidenden Schritt wörtlich enthält (der Hinweis ist vor der ersten Antwort sichtbar). **Grenzfall** = vom Vorwissen oder der Auslegung abhängig. Kategorien a bis i wie im Auftrag.

## 2. Bekannte Fälle

Keine neu als „bekannt“ eingeordnet; alle Funde unten sind für diese Themen neu bewertet.

## 3. Funde je Thema

Eine Zeile kann mehrere Aufgaben gleicher Bauart bündeln (Spalte Position).

### zahlen.ganz

| Lernkarte | Position | Textanfang | Kat. | Einstufung | Änderungsvorschlag |
|---|---|---|---|---|---|
| ordnen | [109,462] | Stimmt die Aussage? „Von zwei negativen Zahlen ist die mit dem größere | b | echter Mangel | „Betrag“ im Text/in den Optionen durch „Zahl ohne Vorzeichen“ ersetzen oder die Aufgabe hinter die Karte betrag legen. |
| ordnen | [457] | Kontostand am Monatsende: Januar −35 €, Februar 12 €, März −80 €, Apri | b | Grenzfall | „Betrag“ in Lösungsweg/Option ersetzen oder Aufgabe hinter die Karte betrag legen. |
| ordnen | [83,86,91,98,103,106] | Alle drei Zahlen sind negativ. Welche ist am größten? | g,h | Grenzfall | „Betrag“ in Hinweis/Lösungsweg durch „Zahl ohne Vorzeichen“ ersetzen; Hinweis [83] nennt die Regel selbst und gehört gekürzt. |
| deuten | [11,19,20,26] | Welche ganze Zahl kommt auf der Zahlengeraden direkt nach −1 000 (der  | g | Grenzfall | „Zahlengerade“ in Hinweis/Lösungsweg vermeiden oder die Aufgabe erst nach der Karte zahlengerade stellen. |
| ordnen, zahlengerade | [66,88,93] | Eine Zahlengerade hat 11 Striche bei −10, −8, −6, …, 8, 10. Jemand sol | g | Grenzfall | „Gegenzahl“ im Lösungsweg durch „Zahl mit anderem Vorzeichen“ ersetzen. |
| subtrahieren, zahlengerade | [67,237] | Stimmt die Aussage? „Zwischen zwei negativen ganzen Zahlen liegt immer | g,h | Grenzfall | „Gegenbeispiel“ im Lösungsweg erklären oder weglassen; Hinweis „Probiere zwei Nachbarzahlen/stark negative Zahl“ verrät die Idee, kürzen. |
| zahlengerade | [70] | Eine Zahl wird auf der Zahlengeraden um 7 nach links verschoben und da | b | Grenzfall | „an der 0 gespiegelt“ in einem Satz erklären (Zahl wechselt das Vorzeichen). |
| zahlengerade | [54,65,72] | Zwei Zahlen liegen gleich weit von −2 entfernt. Ihr Abstand voneinande | h | Grenzfall | Hinweis nennt den entscheidenden Schritt („genau in der Mitte“, „3+1 Teile“); allgemeiner formulieren. |
| addieren | [187] | Ergänze die Lücke: □ + (−47) = −12 | g | Grenzfall | Hinweis „vor dem Plus-Minus-47 gehabt“ ist unverständlich; in einem klaren Satz neu schreiben. |
| subtrahieren | [229,233] | Ergänze die Lücke: 7 − □ = 15 | h | Grenzfall | Hinweis gibt die Lösungsrichtung vor („Ergebnis größer als 7“, „□ negativ“); neutraler fassen. |
| ketten | [263,276] | Wo muss die Klammer stehen, damit das Ergebnis 14 ist? | c,g | Grenzfall | „Klammer zuerst ausrechnen“ passt nicht zur Erklärung „Klammer auflösen“; Wortlaut angleichen, in [263] Reihenfolge Lösungsweg = Optionen. |
| betrag | [161] | Was ist die Gegenzahl von 0? | b | Grenzfall | Gegenzahl von 0 in der Erklärung ergänzen oder im Text sagen. |
| schriftlich_plus_minus | [351] | Ein Rechenbaum: 152 340 + 87 905 ergibt A. A − 99 999 ergibt B. Wie gr | e,b | Grenzfall | „Ein Rechenbaum“ ohne Grafik/Einführung: Grafik anhängen oder Text ohne Rechenbaum schreiben; Hinweis „-100000+1“ ist der Trick selbst. |
| schriftlich_plus_minus, umkehraufgabe | [358,382,399] | Jeder Buchstabe steht für eine Ziffer, gleiche Buchstaben für gleiche  | h | Grenzfall | Hinweis verrät Ansatz oder rechnet vor („10·A+B“, „x zweimal links“, 2505); auf Denkanstoß kürzen. |
| umkehraufgabe | [383] | Stimmt die Aussage? „Die Lösung von x − 6 = a ist immer größer als a.“ | a | Grenzfall | Variable „a“ im Text mit einem Satz einführen. |
| umkehraufgabe | [388] | Löse die Gleichung x − (−93) = −194. Wie groß ist x? | g | Grenzfall | Lösungsweg „Umkehraufgabe von minus (−93) ist plus (−93)“ klar umformulieren. |
| verstehen | [442,446] | Stimmt diese Aussage immer? „Addiert man zu a die Gegenzahl von a, erh | i | Grenzfall | Falsche Option nennt ein wahres Einzelbeispiel als „Gegenbeispiel“ (Vorgabe 10); Beispiel so wählen, dass es die Aussage wirklich widerlegt. |
| verstehen | [437] | Wie viele dieser Aussagen stimmen für jede ganze Zahl a? (1) /a/ ≥ a   | b | Grenzfall | Zeichen ≥ und ≤ ausschreiben oder vorher einführen. |
| verstehen | [429] | „Ein Taucher, der steigt, ist danach näher an der Wasseroberfläche.“ I | f | Grenzfall | Taucher „−2 m, steigt 5 m → 3 m“ ist unvorstellbar; Sachlage auf eine Höhe/Temperatur ändern. |
| zahlengerade | [454,455] | Stimmt die Aussage? „Liegt a auf der Zahlengeraden links von b, dann l | h | Grenzfall | Hinweis gibt Gegenbeispiel bzw. Formel „Summe : 2“ vor; kürzen. |
| zahlengerade | [456] | Jemand sucht die Mitte zwischen −18 und 6 und rechnet: (18 + 6) : 2 =  | f,g | Grenzfall | Hinweis „einer kleineren positiven Zahl“ unklar; neu formulieren. |
| ordnen | [458,463] | Ordne −6, 4, −15, 0, −1 von der größten zur kleinsten Zahl. Welche Rei | h | Grenzfall | Hinweis beschreibt das Verfahren bzw. nennt die Antwort („Zahl direkt links von −3“); kürzen. |

### zahlen.teilbarkeit

| Lernkarte | Position | Textanfang | Kat. | Einstufung | Änderungsvorschlag |
|---|---|---|---|---|---|
| teiler | [7,19] | Wie viele Teiler hat 16? | b,g | Grenzfall | „Quadratzahl“/„Quadrate von Primzahlen“ im Hinweis vor der Karte primzahl erklären oder weglassen. |
| teiler | [23] | Wie viele Teiler hat 2⁴? | b | Grenzfall | Potenz „2⁴“ ausschreiben (2·2·2·2). |
| primfaktoren | [208,215] | Welche Potenzschreibweise passt zu 2 · 2 · 2 · 3 · 3? | b | echter Mangel | Potenzschreibweise (2³) im Text/Option ohne Einführung; als Produkt ausschreiben oder Potenz in der Karte erklären. |
| primfaktoren | [218] | Wie viele Teiler hat 2⁵ · 3? | b | Grenzfall | Potenzschreibweise wie [208]; ausschreiben. |
| vielfache | [42,50,52] | Jemand sagt: „30 ist ein Vielfaches von 6, also ist 6 ein Vielfaches v | h | Grenzfall | Hinweis „Ein Vielfaches ist nie kleiner als die Zahl“ ist die Lösung; allgemeiner fassen. |
| vielfache | [56,57] | Wie heißt die kleinste natürliche Zahl a, für die 7 · a ein Vielfaches | i | Grenzfall | „kleinste natürliche Zahl“ lässt 0 offen, [57] zählt 0 als Vielfaches; „größer als 0“ ergänzen bzw. 0 in der Erklärung nennen. |
| vielfache | [58] | Welche ist die kleinste Zahl größer als 1, die beim Teilen durch 2, 3, | g | Grenzfall | „kleinstes gemeinsames Vielfaches“ im Lösungsweg erklären oder umschreiben. |
| endziffer | [74] | Welcher Rest bleibt bei 12 339 : 2? | g | Grenzfall | Lösungsweg „Endziffer entscheidet den Rest“ steht nicht in der Erklärung; in der Karte ergänzen. |
| neunerregel | [105…151 (9 Aufg.)] | Ist 91 657 durch 3 oder durch 9 teilbar? | c,g | Grenzfall | Umkehrung der Quersummenregel (nicht teilbar, wenn Quersumme nicht teilbar) steht nicht in der Erklärung; in der Karte ergänzen (Hinweis [124] nennt sie schon). |
| neunerregel | [120] | Stimmt die Aussage? „Jede Zahl, die durch 9 teilbar ist, ist auch durc | f,h | Grenzfall | Option „Ja, aber nicht umgekehrt durch 6.“ unverständlich; Hinweis „Schreib 9 als Produkt“ verrät den Ansatz. |
| quersumme | [143] | Welche ist die kleinste Quadratzahl größer als 100, die durch 3 teilba | b | Grenzfall | „Quadratzahl“/11² ausschreiben (11·11). |
| quersumme | [149] | Man schreibt die Zahlen von 1 bis 20 hintereinander: 1234567891011…192 | f | Grenzfall | Klammerfrage „(Ist sie durch 3 teilbar?)“ ohne Antwortfeld streichen. |
| primzahl | [179,180] | Die Summe zweier Primzahlen ist 21. Wie heißt die größere der beiden? | h | Grenzfall | Hinweis („eine der Zahlen muss gerade sein“, „kleinste Primzahl“) verrät die Lösung; neutraler fassen. |
| primfaktoren | [195,200] | Zerlege 102 in Primfaktoren: 102 = □ · □ · □ | h | Grenzfall | Schablone nennt die Anzahl der Primfaktoren; Anzahl der Felder offen lassen. |
| primfaktoren | [207] | 84 Plättchen sollen zu Rechtecken gelegt werden. Dafür zerlegt man 84  | f,g | Grenzfall | „84 Plättchen zu Rechtecken … dafür zerlegt man 84 in Primfaktoren“ ist falsch gebunden; auf Teiler von 84 umstellen. |

### geometrie.grundbegriffe

| Lernkarte | Position | Textanfang | Kat. | Einstufung | Änderungsvorschlag |
|---|---|---|---|---|---|
| verstehen, vierecke | [201…265 (14 Aufg.)] | Ein Viereck hat zwei Paare paralleler Seiten, keine rechten Winkel, ni | b | echter Mangel | Parallelogramm, Trapez, Drachenviereck, Rechteck stehen nicht in der Erklärung (nur Raute, Quadrat); in der Karte vierecke einführen. |
| verstehen | [257] | Der Punkt D liegt auf der Strecke [EG]. Welche Schreibweise passt? | b | echter Mangel | Zeichen „∈“ und „[EG]“ nicht eingeführt; Mengenschreibweise in Worte fassen. |
| koordinaten | [7,12,19] | Ein Rechteck ABCD hat die Ecken A(−5 / −4), B(−3 / −4) und C(−3 / 4).  | h | echter Mangel | Hinweis „D hat die x-Koordinate von A und die y-Koordinate von C“ ist die Lösung (4 Aufgaben); auf Denkanstoß kürzen. |
| koordinaten | [25] | Ein Roboter startet im Ursprung. Er geht abwechselnd 1 Schritt nach re | f | echter Mangel | „nach 10 solchen Zügen“: Zug ist Einzelschritt oder Paar? (5|10) oder (10|20); „Zug“ im Text definieren. |
| koordinaten, strecken | [22,60,30] | Wie viele Einheiten ist der Punkt (−4 / 3) von der y-Achse entfernt? | b | Grenzfall | „Betrag der x-Koordinate“ bzw. |x|+|y| nicht in der Karte; „Zahl ohne Vorzeichen“ schreiben. |
| koordinaten | [20] | Wo liegt der Mittelpunkt M der Strecke [AB] mit A(−4 / 2) und B(6 / 2) | b | Grenzfall | „Mittelpunkt der Strecke“ in der Karte einführen. |
| lagebeziehungen | [80,84,86,88,90,92] | Zwei verschiedene Geraden, die sich nie schneiden, sind … | g,b | Grenzfall | Hinweis „Denke an die Fachbegriffe aus der Erklärung“, Gerade/Halbgerade/Diagonale stehen dort nicht; Begriffe in der Karte ergänzen. |
| lagebeziehungen | [103,109,110] | Vier Geraden liegen in einer Ebene. Keine zwei sind parallel, und kein | b | Grenzfall | „Ebene“ in einem Satz einführen. |
| kreis_lage, lagebeziehungen | [97,128,135] | Welche Schreibweise bedeutet: „Die Gerade g steht senkrecht auf der Ge | h | Grenzfall | Hinweis beschreibt das Zeichen/„Sekante schneidet“/„vorbeigehen“ und verrät die Antwort; kürzen. |
| kreis_lage | [149] | Zwei Kreise mit den Radien 3 cm und 5 cm berühren sich in genau einem  | b | Grenzfall | „von innen berühren“ in der Karte erklären. |
| winkelarten | [170,178,185] | Schätze: Wie groß ist der Winkel α ungefähr? | g | Grenzfall | Lösungsweg „Winkel auf der anderen Seite des gestreckten Winkels“/„Verhältnis 3 : 1“ unklar; umformulieren. |
| verstehen | [240…277 (26 Aufg.)] | Stimmt die Aussage? „Ein Winkel von 96° ist spitz.“ | g | Grenzfall | Hinweis „Mach eine Skizze oder suche ein Gegenbeispiel“ steht auch bei wahren Aussagen (ca. 25 Aufgaben); je nach Wahrheitswert anpassen. |
| verstehen | [258] | Stimmt die Aussage? „Eine Strecke hat zwei Endpunkte.“ | g | Grenzfall | Hinweis nutzt „Halbgerade“, nicht eingeführt. |
| verstehen | [259] | Ein Kind sagt: „Unser Schulhof ist ein Rechteck, also sind alle vier S | i | Grenzfall | Option „Nur gegenüberliegende Seiten sind gleich lang“ ist laut Karte auch für das Quadrat (ein Rechteck) nicht falsch zu nennen; Option eindeutig machen. |
| verstehen | [247] | Stimmt die Aussage? „Zwei Geraden, die beide senkrecht zu einer dritte | f | Grenzfall | „senkrecht zu einer dritten → parallel“ ohne „in der Ebene“; ergänzen. |
| verstehen | [264] | Welche Aussage über ein Rechteck ist falsch? | b | Grenzfall | „Diagonalen“ nicht eingeführt. |

### geometrie.ortslinien

| Lernkarte | Position | Textanfang | Kat. | Einstufung | Änderungsvorschlag |
|---|---|---|---|---|---|
| parallelen | [48,60] | Die waagrechten Geraden g durch (0 / −6) und h durch (0 / −2) sind par | g,h | Grenzfall | „Mittelparallele“ im Lösungsweg nicht eingeführt; Hinweis „liegt genau in der Mitte“ verrät die Lösung. |
| parallelen | [49] | g ist die waagrechte Gerade durch den Punkt (0 / −3). Wie viele Punkte | a,g | Grenzfall | Hinweis nutzt c und d („von c − d bis c + d“) ohne Einführung; durch Worte ersetzen. |
| parallelen | [65] | g ist die waagrechte Gerade durch (0 / 2), h die waagrechte Gerade dur | h | Grenzfall | Hinweis „Denk auch an Punkte oberhalb von h“ verrät die zweite Lösung. |
| zwei_kreise | [101] | Ein Kreis um A mit r = 4 cm und ein Kreis um B mit r = 7 cm sollen sic | h,c | Grenzfall | Hinweis nennt die Regel (11 cm außen, 3 cm innen); „innen berühren“ steht nicht in der Erklärung. |
| verknuepfen | [143] | M hat von g den Abstand 3 cm. Die beiden Parallelen zu g im Abstand 1  | h | Grenzfall | Hinweis „eine Parallele Tangente, die andere Sekante“ verrät die Lösung. |
| sachsituationen | [186] | Zwei Hunde sind an Pflöcken angeleint, die 10 m auseinander stehen. Di | f | Grenzfall | „Wie nah können sich die Hunde höchstens kommen?“ doppeldeutig; „mindestens/geringster Abstand“ klarer fassen. |
| verstehen | [211] | g und h sind parallel. Welche Ortslinie besteht aus allen Punkten, die | b | Grenzfall | Option „die Mittelparallele“ nicht eingeführt. |
| verstehen | [213] | Stimmt die Aussage? „Alle Punkte mit höchstens 3 cm Abstand von M bild | h | Grenzfall | Hinweis „Achte auf das Wort höchstens“ verrät den Ansatz. |
| verstehen | [221] | Stimmt die Aussage? „Die Punkte mit mindestens 2 cm und höchstens 4 cm | b,h | Grenzfall | „Ring“ nicht eingeführt; Hinweis „Male erst höchstens 4 cm aus und radiere …“ ist das Verfahren. |

### geometrie.winkel

| Lernkarte | Position | Textanfang | Kat. | Einstufung | Änderungsvorschlag |
|---|---|---|---|---|---|
| verstehen | [254] | Stimmt die Aussage? „Ein spitzer und ein stumpfer Winkel nebeneinander | h | echter Mangel | Hinweis „Suche ein Gegenbeispiel.“ verrät, dass die Aussage falsch ist; neutral fassen. |
| kreuzung | [57,60] | Zwei Geraden schneiden sich. Welche Winkel sind sicher gleich groß? | c,b | Grenzfall | Lösungsweg „Scheitelwinkel“/„Nebenwinkel“ statt „Nachbarwinkel“ der Erklärung; Wortlaut angleichen; Hinweis [57] „großes X“ verrät. |
| ergaenzen | [24] | Ein Winkel ist halb so groß wie der Winkel, der ihn zu 180° ergänzt. W | h | Grenzfall | Hinweis „Streifen aus 3 gleichen Teilen“ verrät die Lösung. |
| uhr | [134,150] | Wie oft stehen die beiden Zeiger zwischen 12:00 Uhr und 18:00 Uhr gena | h | Grenzfall | Hinweis verrät das Zählvorgehen (übereinander/gestreckter Winkel). |
| uhr | [148] | Der Minutenzeiger einer Uhr hat sich seit 10:15 Uhr um 270° gedreht. W | f | Grenzfall | Antwort „60 Minuten nach 10:00 Uhr“ verwirrend; Frage auf „Wie viele Minuten nach 10:15 Uhr“ klären. |
| verstehen | [245] | Stimmt die Aussage? „Drei spitze Winkel nebeneinander ergeben immer we | i | Grenzfall | Falsche Option mit wahrem Einzelbeispiel „80+80+80=240“ (Vorgabe 10); Beispiel passend wählen. |
| figuren | [209,228,229] | Ein rechter Winkel wird durch 4 Strahlen in 5 gleich große Winkel gete | b | Grenzfall | „Strahlen“/„Schenkel“ nicht eingeführt; in der Karte ergänzen. |

## 4. Zusammenfassung

| Thema | Zeilen echter Mangel | Zeilen Grenzfall |
|---|---|---|
| zahlen.ganz | 1 | 21 |
| geometrie.grundbegriffe | 4 | 12 |
| geometrie.ortslinien | 0 | 9 |
| geometrie.winkel | 1 | 6 |
| zahlen.teilbarkeit | 1 | 14 |
| Summe | 7 | 62 |

(Zählung in Tabellenzeilen, nicht in Aufgaben; die Gruppenzeilen umfassen mehr Aufgaben, zum Beispiel die Vierecke-Gruppe 14, den Hinweis „Skizze oder Gegenbeispiel“ ca. 26.)

Die drei häufigsten Muster:

1. **Hinweis verrät die Lösung (h)**: in allen fünf Themen, am deutlichsten Hinweis = Lösung in grundbegriffe/koordinaten ([7], [12], [19] und eine weitere Aufgabe), winkel/verstehen [254], teilbarkeit/vielfache [42], [50], [52].
2. **Fachwort in Hinweis oder Lösungsweg vor der Einführung (b, g)**: „Betrag“, „Gegenzahl“, „Gegenbeispiel“, „Zahlengerade“ (zahlen.ganz), „Halbgerade“, „Ebene“, „Diagonale“ (grundbegriffe), „Mittelparallele“, „Ring“ (ortslinien), „Scheitelwinkel/Nebenwinkel“ statt „Nachbarwinkel“, „Strahl/Schenkel“ (winkel).
3. **Begriff oder Schreibweise fehlt in der Erklärung (b, c)**: Parallelogramm, Trapez, Drachenviereck (grundbegriffe/vierecke), „∈“, Potenzschreibweise 2³ (teilbarkeit), Umkehrung der Quersummenregel (teilbarkeit/neunerregel).

## 5. Was nicht geprüft wurde

- Ob Werte in Grafiken (Zahlenstrahl, Koordinatensystem, Winkelfiguren, Skizzen) zu den Zahlen im Text passen; nur der Grafiktyp gegen den Text wurde gesehen.
- Die Darstellung in der App (Umbrüche, Formelanzeige, Größe von Optionen).
- Geschwister-Aufgaben mit gleichem Gerüst: Hinweise und Lösungswege wurden nur an der gelesenen Aufgabe geprüft; Wortsuchen (zum Beispiel „Betrag“, „Strahl“) liefen über alle Aufgaben des Themas.
- Fehlbilder (Feld g), Gewichtung und Stufen.
- Einzelne Lösungen wurden nicht nachgerechnet, wo kein Rechenschritt nötig war (reine Begriffsfragen).
- Geschmacksfragen, Rechtschreibung, Schulbuchnähe.
