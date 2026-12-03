# Zweitdurchsicht der Stufe-3-Aufgaben (Typ „fehler“): unabhängiger zweiter Leser

Reine Durchsicht; an Aufgaben, App und Datenbank wurde nichts geändert. Grundlage: Zweig `helfer-stufe3-pruefung` (Stand der Erstprüfung, `inhalte/plan/stufe3-pruefung.md`), Bestand über `tools/aufgaben_register.py` (30 321 Aufgaben; davon 1 194 aktive Stufe-3-Aufgaben vom Typ `fehler`, Freigabe laut Datei „ja“).
Durchgehend getrennt: **Gezählt** (reproduzierbar aus Dateien/Register) und **Einschätzung** (mein Urteil).

## 1. Kurzfassung

- **Gezählt:** Beide Leser werten **384** Aufgaben als „zu leicht“ (Liste: `inhalte/plan/stufe3-nicht-schwer.json`). Der Erstleser hatte 426, ich habe 726 als zu leicht gewertet; strittig (nur ein Leser sagt „zu leicht“) sind 384 Aufgaben (42 nur Erstleser, 342 nur ich).
- **Gezählt:** Von den 426 „zu leicht“ des Erstlesers bestätige ich 384 (90 %); die übrigen 42 halte ich für grenzwertig, keine für „passt“.
- **Gezählt:** Übereinstimmung beim Urteil „zu leicht ja/nein“ über alle 1 194 Aufgaben: 810 von 1194 (67.8 %); Cohens Kappa 0.39.
- **Einschätzung:** Ich lese strenger als der Erstleser (mehr „zu leicht“, weit weniger „passt“). Die Liste aus beiden Lesern ist deshalb die vorsichtige Untergrenze; die 342 Fälle, die nur ich als zu leicht werte, sind überwiegend „In welcher Zeile“-Aufgaben (216), bei denen der Erstleser nicht gelesen hat.
- **Gezählt (Etappen):** Zieht man die 384 Aufgaben ab, haben von 680 Etappen 21 weniger als 4 verbleibende Stufe-3-Aufgaben (19 davon schon vorher; neu unter 4 kommen 2). Siehe Abschnitt 6.

## 2. Vorgehen

**Gezählt/Verfahren:**
- Datenquelle und Kennungen: aus `inhalte/plan/stufe3-pruefung.md` nur Abschnitt 2 und die Kennungsliste (Abschnitt 4) gelesen, sonst nicht. Register wie dort lokal erzeugt (`python3 -I tools/aufgaben_register.py --schreiben`, Ergebnis nicht eingecheckt), gleiche Auswahl: Stufe 3, Typ `fehler`, Freigabe „ja“ = **1 194** (Themen 832, rollend 348, Berichtigung 14). Klasse wie dort: `gym_by`, sonst `rs_by`, sonst IB-MYP-Jahr + 5; 5 Aufgaben (Zinseszins) ohne Angabe.
- Jede der 1 194 Aufgaben habe ich **selbst aus dem Aufgabentext gelesen** (Frage, Antwortmöglichkeiten, markierte Lösung), **ohne** das Ersturteil vorher anzusehen. Das Ersturteil wurde erst danach aus der Kennungsliste (Abschnitt 4 der Erstprüfung) eingelesen und verglichen.
- **Abweichung vom Auftrag:** Die Erstprüfung führt nur die „zu leicht“-Aufgaben einzeln auf; „grenzwertig“ und „passt“ stehen nur als Summen in der Datei (293 / 475). Ich konnte die 293 grenzwertigen und die 143 „passt“ ohne „In welcher Zeile“ daher nicht einzeln herausfiltern. Statt einer Stichprobe von 60 habe ich deshalb **alle** nicht als zu leicht gewerteten gelesen (also auch die 293 grenzwertigen und 475 „passt“). Zusätzlich unten eine Zufallsstichprobe (60, fester Startwert 20261203) aus den 436 Aufgaben, die weder „zu leicht“ noch „In welcher Zeile“ sind.
- Maßstab wie im Auftrag (zu leicht = Routineschritt oder reines Abzählen/Ablesen/Nachrechnen; grenzwertig = zwei Routineschritte, eher Stufe 2; passt = Fehler muss wirklich erkannt/begründet werden, mehrschrittig, typischer Denkfehler, Übertragung). Als „passt“ habe ich vor allem Begründungs-/Gegenbeispiel-Aufgaben, Scheinlösungen, Prozentpunkte vs. Prozent, Bedingtes vs. Umgekehrtes, Einheit gegen Begründung („Ergebnis stimmt, Begründung nicht“) und Konzeptfehler gewertet; einen einzelnen Vorzeichen-, Formel- oder Rechenfehler als zu leicht bzw. (bei zwei Schritten) grenzwertig.

## 3. Zahlen

**Gezählt:** Urteil „zu leicht“ je Klasse (Erstleser = E, ich = Z). „Gemeinsam“ = beide.

| Klasse | Aufgaben | E: zu leicht | Z: zu leicht | gemeinsam | nur E | nur Z | gleiches Urteil (ja/nein) | in % |
|---|---|---|---|---|---|---|---|---|
| 5 | 238 | 45 | 119 | 45 | 0 | 74 | 164 | 69 |
| 6 | 135 | 61 | 102 | 61 | 0 | 41 | 94 | 70 |
| 7 | 223 | 59 | 133 | 52 | 7 | 81 | 135 | 61 |
| 8 | 225 | 97 | 147 | 82 | 15 | 65 | 145 | 64 |
| 9 | 227 | 109 | 148 | 96 | 13 | 52 | 162 | 71 |
| 10 | 141 | 55 | 76 | 48 | 7 | 28 | 106 | 75 |
| ohne | 5 | 0 | 1 | 0 | 0 | 1 | 4 | 80 |
| **Summe** | 1194 | 426 | 726 | 384 | 42 | 342 | 810 | 67.8 |

**Gezählt:** Mein Urteil über die 426 „zu leicht“ des Erstlesers: zu leicht 384, grenzwertig 42, passt 0.
**Gezählt:** Mein Urteil über die 332 „In welcher Zeile“-Aufgaben (Erstleser pauschal „passt“): zu leicht 216, grenzwertig 80, passt 36.
**Gezählt:** Mein Urteil über die übrigen 436 (Erstleser: 293 grenzwertig + 143 passt, einzeln nicht ausgewiesen): zu leicht 126, grenzwertig 257, passt 53. Zum Vergleich die Summen des Erstlesers: grenzwertig 293, passt 143.
**Einschätzung:** Der Erstleser hat bei „passt“ weiter gefasst als ich (475 gegenüber meinen 89 über alle 1 194). Das verschiebt viele Aufgaben von seinem „passt“/„grenzwertig“ zu meinem „zu leicht“/„grenzwertig“; die gemeinsame Liste bleibt davon unberührt, weil sie nur Aufgaben enthält, die beide als zu leicht werten.

## 4. Strittige Aufgaben (nur ein Leser sagt „zu leicht“)

Insgesamt **384**. Spalte E = Ersturteil, Z = mein Urteil (zl = zu leicht, gw = grenzwertig, p = passt). „E: nicht zl“ heißt: Erstleser hat nicht „zu leicht“ gewertet (grenzwertig oder passt, in der Datei nicht einzeln ausgewiesen); „E: passt*“ = pauschal „passt“ (Zeilen-Aufgaben, nur bis zur Frage gelesen). Anriss = die ersten 9 Wörter des Fragetexts.

### 4a) Nur Erstleser „zu leicht“ (42)

| Schlüssel | Kl. | E | Z | Anriss |
|---|---|---|---|---|
| R:G8-12 | 7 | zl | gw | Ein Preis fällt von 50 € auf 40 €. … |
| R:GE4-15 | 7 | zl | gw | In einem Dreieck ist der Außenwinkel bei C 130° … |
| T:terme.aufstellen#121 | 7 | zl | gw | Jemand übersetzt „das Doppelte der Summe aus x und … |
| T:terme.aufstellen#172 | 7 | zl | gw | Jemand übersetzt „die Hälfte der Summe aus x und … |
| T:terme.aufstellen#187 | 7 | zl | gw | Ein Verleih verlangt 4 € Grundgebühr und 2,50 € … |
| T:terme.aufstellen#201 | 7 | zl | gw | Eine Folge hat 5, 9, 13, 17 Plättchen. Jemand … |
| T:terme.umformen#166 | 7 | zl | gw | Jemand rechnet: (x + 7)(x + 2) = x² … |
| B:BB3-07 | 8 | zl | gw | Eine Klasse mietet einen Bus für 240 €. Dazu … |
| B:BB3-24 | 8 | zl | gw | Eine Klasse mietet einen Bus für 240 €, dazu … |
| B:BB3-25 | 8 | zl | gw | Eine Klasse mietet einen Bus für 36 €, dazu … |
| B:BB3-38 | 8 | zl | gw | Beide Pumpen pumpen gleichmäßig. Pumpe A leert ein Becken … |
| B:BB3-43 | 8 | zl | gw | Ein Kanister mit x Litern Saft kostet 4 €. … |
| B:BB5-03 | 8 | zl | gw | Ein Rechteck hat A = 20 cm² und a … |
| B:BB7-05 | 8 | zl | gw | An einem Widerstand R = 3 Ω (Ohm) liegt … |
| B:BB7-07 | 8 | zl | gw | An einem Widerstand R = 10 Ω (Ohm) liegt … |
| T:gleichungen.bruch#277 | 8 | zl | gw | Beton wird aus Zement und Kies im Verhältnis 1 … |
| T:gleichungen.lgs2#49 | 8 | zl | gw | Gegeben: I: y = −2x − 3 II: y … |
| T:gleichungen.lgs2#76 | 8 | zl | gw | Gegeben: I: y = 3x − 1 II: y … |
| T:messen.koerper_darstellung#122 | 8 | zl | gw | Für das Etikett einer Dose mit 8 cm Durchmesser … |
| T:stochastik.grundbegriffe#202 | 8 | zl | gw | Jemand sagt: Das Gegenereignis von „mindestens eine Sechs“ ist … |
| T:terme.potenzgesetze_ganzzahlig#126 | 8 | zl | gw | Ein Kind vereinfacht 8a² : (2a⁻³) zu 4a⁻¹. Wie … |
| T:terme.quadratische_extreme#48 | 8 | zl | gw | Jemand formt um: x² − 10x + 7 = … |
| T:abbildungen.aehnlichkeit#168 | 9 | zl | gw | Es gilt AB ∥ A'B'. Jemand rechnet AB : … |
| T:abbildungen.aehnlichkeit#238 | 9 | zl | gw | Jemand sagt: „Verdoppelt man alle Seiten eines Rechtecks, verdoppelt … |
| T:abbildungen.aehnlichkeit#280 | 9 | zl | gw | Stab 2 m, Stabschatten 3 m, Baumschatten 18 m. … |
| T:funktionen.folgen#104 | 9 | zl | gw | a₁ = 5, d = 3. Jemand rechnet a₁₀ … |
| T:funktionen.folgen#140 | 9 | zl | gw | a₁ = 2, q = 3. Jemand rechnet a₄ … |
| T:funktionen.folgen#148 | 9 | zl | gw | Geometrische Folge mit a₁ = 4, q = 3. … |
| T:funktionen.folgen#178 | 9 | zl | gw | Geometrische Folge mit a₁ = 5, q = 2. … |
| T:funktionen.folgen#69 | 9 | zl | gw | a₁ = 2, aₙ₊₁ = 3 · aₙ − … |
| T:gleichungen.lgs3#36 | 9 | zl | gw | Jemand prüft (1 / 1 / 1) für (I) … |
| T:gleichungen.trig#137 | 9 | zl | gw | Jemand gibt für sin x = −1 im Bereich … |
| T:gleichungen.trig#141 | 9 | zl | gw | Jemand gibt für cos x = 1 im Bereich … |
| T:sonder.graphentheorie#70 | 9 | zl | gw | Jemand sagt: „Mein Graph hat 4 Knoten mit ungeradem … |
| T:zahlen.reell#287 | 9 | zl | gw | Jemand rechnet für √8 mit dem Startwert 2: x₁ … |
| T:abbildungen.matrizen#154 | 10 | zl | gw | Jemand rechnet (1 2; 3 4) · (1 0; … |
| T:funktionen.reihen#205 | 10 | zl | gw | a₁ = 2, aₙ₊₁ = 3 · aₙ − … |
| T:funktionen.reihen#238 | 10 | zl | gw | a₁ = 5, d = 3. Jemand rechnet a₁₀ … |
| T:funktionen.reihen#273 | 10 | zl | gw | a₁ = 2, q = 3. Jemand rechnet a₄ … |
| T:gleichungen.exponential#200 | 10 | zl | gw | Jemand löst 80 · 1,04^t = 240 so: „t … |
| T:stochastik.mehrstufig#111 | 10 | zl | gw | 5 Lose, davon 2 Gewinne; man zieht 2 Lose. … |
| T:stochastik.simulation#61 | 10 | zl | gw | Jemand will p = 0,25 mit den Zahlen 00 … |

### 4b) Nur ich „zu leicht“, keine Zeilen-Aufgaben (126)

| Schlüssel | Kl. | E | Z | Anriss |
|---|---|---|---|---|
| R:G1-13 | 5 | nicht zl | zl | Ein Käfer ist in einem Buch im Maßstab 5 … |
| R:G2-14 | 5 | nicht zl | zl | Die Temperatur fällt in 5 Stunden gleichmäßig von 12 … |
| T:geometrie.grundbegriffe#105 | 5 | nicht zl | zl | Jemand misst den Abstand von P zur Geraden g … |
| T:geometrie.grundbegriffe#147 | 5 | nicht zl | zl | Jemand sagt: „Kreis mit r = 5 cm, Gerade … |
| T:geometrie.grundbegriffe#186 | 5 | nicht zl | zl | Jemand sagt: „200° ist ein stumpfer Winkel, weil er … |
| T:geometrie.grundbegriffe#67 | 5 | nicht zl | zl | Jemand berechnet die Länge von [AB] mit A(−3 / … |
| T:geometrie.ortslinien#145 | 5 | nicht zl | zl | Jemand sagt: „M ist 5 cm von g entfernt. … |
| T:geometrie.ortslinien#222 | 5 | nicht zl | zl | Stimmt die Aussage? „Ein Kreis kann eine Gerade in … |
| T:geometrie.winkel#104 | 5 | nicht zl | zl | Jemand rechnet: Um einen Punkt liegen 120°, 95° und … |
| T:geometrie.winkel#225 | 5 | nicht zl | zl | Jemand sagt: „Eine Strecke teilt den Eckwinkel eines Rechtecks … |
| T:geometrie.winkel#264 | 5 | nicht zl | zl | Stimmt die Aussage? „Gegenüberliegende Winkel an einer Geradenkreuzung ergeben … |
| T:geometrie.winkel#28 | 5 | nicht zl | zl | Jemand sagt: „Der Winkel, der 130° zum Vollwinkel ergänzt, … |
| T:groessen.einheiten#226 | 5 | nicht zl | zl | Jemand rechnet 8 m − 40 cm = 80 … |
| T:groessen.einheiten#306 | 5 | nicht zl | zl | Jemand sagt: „450 g ist mehr als 0,5 kg, … |
| T:groessen.proportional#95 | 5 | nicht zl | zl | Die Tabelle soll proportional sein. Welcher Preis passt nicht? |
| T:messen.flaechen#186 | 5 | nicht zl | zl | Jemand zerlegt eine L-Form in zwei Rechtecke, zählt aber … |
| T:messen.flaechen#25 | 5 | nicht zl | zl | Jemand zählt bei einem Rechteck aus 5 · 3 … |
| T:stochastik.kombinatorik#103 | 5 | nicht zl | zl | Jemand sagt: „Für die Plätze 1 und 2 bei … |
| T:stochastik.kombinatorik#141 | 5 | nicht zl | zl | Jemand zeichnet für zwei Münzwürfe einen Baum mit den … |
| T:stochastik.kombinatorik#25 | 5 | nicht zl | zl | Jemand soll alle zweistelligen Zahlen aus den Ziffern 3, … |
| T:zahlen.ganz#106 | 5 | nicht zl | zl | Jemand schreibt: −22 > −6, weil 22 > 6. … |
| T:zahlen.ganz#26 | 5 | nicht zl | zl | Jemand sagt: „−30 € sind mehr Geld als −10 … |
| T:zahlen.ganz#279 | 5 | nicht zl | zl | Jemand rechnet 10 − 4 + 3 = 10 … |
| T:zahlen.ganz#320 | 5 | nicht zl | zl | Ein Konto steht bei −30 €. Es werden 50 … |
| T:zahlen.ganz#464 | 5 | nicht zl | zl | Eine Liste soll Temperaturen von warm nach kalt ordnen: … |
| T:zahlen.ganz#91 | 5 | nicht zl | zl | Jemand ordnet: −28 < −36 < 12. Was ist … |
| T:zahlen.ganz#98 | 5 | nicht zl | zl | Jemand ordnet: −4 < −21 < 11. Was ist … |
| T:zahlen.natuerlich#212 | 5 | nicht zl | zl | Jemand sagt: „98 765 ist größer als 123 456, … |
| T:zahlen.natuerlich#429 | 5 | nicht zl | zl | Jemand sagt: „In MMXX ist das erste M 1 … |
| T:zahlen.natuerlich#447 | 5 | nicht zl | zl | Ein Kind rechnet die Zweierzahl 1001 so um: 1 … |
| T:zahlen.natuerlich#60 | 5 | nicht zl | zl | Jemand schreibt „zwei Millionen dreißigtausend“ als 230 000. Wie … |
| T:zahlen.potenzen_basis#21 | 5 | nicht zl | zl | Jemand schreibt 5 + 5 + 5 = 5³. … |
| T:zahlen.potenzen_basis#61 | 5 | nicht zl | zl | Jemand rechnet 2 · 5² = 10² = 100. … |
| T:zahlen.rechengesetze#101 | 5 | nicht zl | zl | Jemand sagt: „7 + 3 · 5 ist ein … |
| T:zahlen.rechengesetze#209 | 5 | nicht zl | zl | Jemand rechnet 6 · (20 + 4) = 6 … |
| T:zahlen.rechengesetze#406 | 5 | nicht zl | zl | Jemand rechnet im Kopf 4 · 36 = 4 … |
| T:zahlen.rechengesetze#558 | 5 | nicht zl | zl | Ein Kind setzt die Folge 6, 9, 12, 15, … |
| T:zahlen.rechengesetze#61 | 5 | nicht zl | zl | Jemand rechnet 30 − (10 − 4) = 30 … |
| T:zahlen.teilbarkeit#77 | 5 | nicht zl | zl | Jemand sagt: „8 323 beginnt mit 8, also ist … |
| T:zahlen.teilbarkeit#86 | 5 | nicht zl | zl | Jemand sagt: „4 761 beginnt mit 4, also ist … |
| T:bruch.brueche#230 | 6 | nicht zl | zl | Ein Kind rechnet 3/5 von 40 m so: 40 … |
| T:bruch.brueche#244 | 6 | nicht zl | zl | Ein Kind sagt: „Von 20 Kindern sind 5 krank. … |
| T:bruch.brueche#256 | 6 | nicht zl | zl | Ein Kind rechnet: „2/3 sind 16 Liter, also ist … |
| T:bruch.brueche#319 | 6 | nicht zl | zl | Ein Kind „erweitert“ 2/3 so: (2 + 4)/(3 + … |
| T:bruch.brueche#372 | 6 | nicht zl | zl | Ein Kind sagt: „2/7 ist größer als 2/5, weil … |
| T:bruch.brueche#393 | 6 | nicht zl | zl | Ein Kind sagt: „−2/5 ist kleiner als −3/5, weil … |
| T:bruch.brueche#452 | 6 | nicht zl | zl | Jemand sagt: „kgV(6, 10) = 60, denn 6 · … |
| T:bruch.brueche#462 | 6 | nicht zl | zl | Jemand sagt: „kgV(15, 9) = 135, denn 15 · … |
| T:bruch.brueche#521 | 6 | nicht zl | zl | Ina sagt: „8 : 3 = 16 : 11, … |
| T:bruch.brueche#527 | 6 | nicht zl | zl | Ina sagt: „7 : 6 = 12 : 11, … |
| T:bruch.dezimal#216 | 6 | nicht zl | zl | Ein Kind ordnet so: 0,8 < 0,75 < 0,125, … |
| T:bruch.dezimal#280 | 6 | nicht zl | zl | Ein Kind sagt: 1/6 = 0,1̅6̅. Was stimmt? |
| T:bruch.prozent#239 | 6 | nicht zl | zl | Stimmt die Aussage? „Sinkt ein Preis von 400 € … |
| T:bruch.rechnen#481 | 6 | nicht zl | zl | Ein Kind rechnet: „1/2 von 1/4 = 1/2 + … |
| T:mengen.grundbegriffe#178 | 6 | nicht zl | zl | 16 Kinder spielen Handball, 10 Volleyball, 8 spielen beides. … |
| T:abbildungen.kongruenz#211 | 7 | nicht zl | zl | Jemand behauptet: „Bei einer Drehung bleibt kein Punkt an … |
| T:abbildungen.kongruenz#238 | 7 | nicht zl | zl | A(1 / 2) und B(5 / 2). Jemand sagt: … |
| T:abbildungen.kongruenz#336 | 7 | nicht zl | zl | Bildpunkt P′(4 / −1), Vektor v = (−2 / … |
| T:abbildungen.vektoren#113 | 7 | nicht zl | zl | Bildpunkt P′(4 / −1), Vektor v = (−2 / … |
| T:abbildungen.vektoren#229 | 7 | nicht zl | zl | Jemand sagt: „Bei der Verschiebung mit v = (3 … |
| T:bruch.prozent_grundwert#104 | 7 | nicht zl | zl | Ein Preis steigt von 80 € auf 100 €. … |
| T:bruch.prozent_grundwert#231 | 7 | nicht zl | zl | Ein Preis fällt von 100 € auf 75 €. … |
| T:daten.stichproben#34 | 7 | nicht zl | zl | Jemand sagt: „Wir haben alle 30 Kinder der Klasse … |
| T:geometrie.konstruktion#22 | 7 | nicht zl | zl | In einem gleichschenkligen Dreieck ist der Winkel an der … |
| T:geometrie.kreis#18 | 7 | nicht zl | zl | Jemand sagt: „C liegt auf dem Kreis mit dem … |
| T:geometrie.winkelsaetze#48 | 7 | nicht zl | zl | Jemand sagt: „Scheitelwinkel sind gleich groß, auch wenn keine … |
| T:gleichungen.linear#211 | 7 | nicht zl | zl | Jemand rechnet bei 7x + 4 = −3: „/ … |
| T:gleichungen.linear#88 | 7 | nicht zl | zl | Rechnung zu 5 − 2(x − 3) = 1: … |
| T:gleichungen.linear#90 | 7 | nicht zl | zl | Jemand rechnet bei 5x + 6 = −19: „/ … |
| T:groessen.verhaeltnisse#108 | 7 | nicht zl | zl | Jemand teilt 90 € im Verhältnis 2 : 1 … |
| T:groessen.verhaeltnisse#45 | 7 | nicht zl | zl | Ina sagt: „8 : 3 = 16 : 11, … |
| T:groessen.verhaeltnisse#58 | 7 | nicht zl | zl | Ina sagt: „7 : 6 = 12 : 11, … |
| R:A4-12 | 8 | nicht zl | zl | Jemand rechnet in drei Zeilen: (1) 5 − 3x … |
| R:A6-13 | 8 | nicht zl | zl | I: y = x + 4 und II: 2x … |
| T:funktionen.gebrochen#12 | 8 | nicht zl | zl | Jemand gibt für f(x) = 3/(x + 2) − … |
| T:funktionen.gebrochen#164 | 8 | nicht zl | zl | Jemand sagt: „Der Graph von f(x) = 2/(x + … |
| T:funktionen.gebrochen#221 | 8 | nicht zl | zl | Für eine Fahrt gilt t(v) = 120/v Stunden. Jemand … |
| T:funktionen.gebrochen#44 | 8 | nicht zl | zl | Für eine 240 km lange Fahrt gilt t(v) = … |
| T:funktionen.grundbegriffe#309 | 8 | nicht zl | zl | Tom prüft, ob P(−2 / 7) auf dem Graphen … |
| T:gleichungen.lgs2#123 | 8 | nicht zl | zl | Ein Ticket für Erwachsene kostet doppelt so viel wie … |
| T:gleichungen.ungleichungen#132 | 8 | nicht zl | zl | Tim rechnet: 3 − 2(x + 1) > 5 … |
| T:messen.koerper_darstellung#159 | 8 | nicht zl | zl | Jemand zeichnet einen Würfel (Kante 4 cm) im Schrägbild … |
| T:messen.koerper_darstellung#228 | 8 | nicht zl | zl | Welche Aussage über Prismen und Pyramiden ist FALSCH? |
| T:abbildungen.aehnlichkeit#57 | 9 | nicht zl | zl | Jemand streckt y = 2x + 1 mit dem … |
| T:funktionen.potenz#240 | 9 | nicht zl | zl | Jemand sagt: „Die Umkehrfunktion von f(x) = x² (x … |
| T:funktionen.transformation#194 | 9 | nicht zl | zl | P(3 / −5) liegt auf f. Jemand rechnet für … |
| T:funktionen.transformation#206 | 9 | nicht zl | zl | P(4 / −5) liegt auf f. Jemand rechnet für … |
| T:gleichungen.potenz#116 | 9 | nicht zl | zl | Jemand sagt: „x³ = −64 hat keine Lösung, weil … |
| T:gleichungen.potenz#94 | 9 | nicht zl | zl | Jemand sagt: „x⁵ = −32 hat keine Lösung, weil … |
| T:gleichungen.potenz#98 | 9 | nicht zl | zl | Jemand sagt: „x⁷ = −128 hat keine Lösung, weil … |
| T:gleichungen.quadratisch#115 | 9 | nicht zl | zl | Jemand faktorisiert x² − 6x + 9 = 0 … |
| T:gleichungen.trig#150 | 9 | nicht zl | zl | Jemand löst cos x = 1,7, bekommt am Taschenrechner … |
| T:sonder.graphentheorie#32 | 9 | nicht zl | zl | Ein Graph hat die Kanten AB, BC, CA und … |
| T:sonder.logik#102 | 9 | nicht zl | zl | Für n von 1 bis 20: p: „n ist … |
| T:sonder.logik#31 | 9 | nicht zl | zl | Jemand sagt: „„Jede Primzahl ist ungerade“ ist wahr, denn … |
| T:stochastik.verknuepft#158 | 9 | nicht zl | zl | Jemand liest P(A ∩ B) = 0,15 aus der … |
| T:stochastik.verknuepft#198 | 9 | nicht zl | zl | Spalte B hat 50 Personen, Zeile A hat 80, … |
| T:stochastik.verknuepft#344 | 9 | nicht zl | zl | 20 Kinder mögen Pizza, 15 Pasta, 8 beides. Jemand … |
| T:stochastik.verknuepft#375 | 9 | nicht zl | zl | 16 Kinder spielen Handball, 10 Volleyball, 8 spielen beides. … |
| T:zahlen.rationale_exponenten#254 | 9 | nicht zl | zl | Jemand rechnet 16^(−1/4) = −2. Was stimmt? |
| T:zahlen.reell#78 | 9 | nicht zl | zl | Jemand sagt: „1,4² = 1,96, also ist √2 = … |
| T:abbildungen.matrizen#115 | 10 | nicht zl | zl | Jemand dreht P(4 / 0) um O um 90° … |
| T:daten.normalverteilung#17 | 10 | nicht zl | zl | Jemand behauptet: „Die Lebensdauer von Glühbirnen ist normalverteilt, aber … |
| T:daten.normalverteilung#2 | 10 | nicht zl | zl | Jemand behauptet: „Die Körpergröße 15-jähriger Jungen ist normalverteilt, aber … |
| T:daten.normalverteilung#8 | 10 | nicht zl | zl | Jemand behauptet: „Die Füllmenge von Saftflaschen ist normalverteilt, aber … |
| T:daten.standardabweichung#106 | 10 | nicht zl | zl | Jemand berechnet σ von 2; 4; 6; 8 so: … |
| T:funktionen.betrag#90 | 10 | nicht zl | zl | Tim schreibt f(x) = /x + 5/ für x … |
| T:funktionen.exponential_log#110 | 10 | nicht zl | zl | Jemand sagt: „Die Werte 2, 4, 6, 8 wachsen … |
| T:funktionen.exponential_log#230 | 10 | nicht zl | zl | Jemand rechnet: „log₂(8 + 8) = log₂(8) + log₂(8) … |
| T:funktionen.exponential_log#255 | 10 | nicht zl | zl | P(3 / −5) liegt auf f. Jemand rechnet für … |
| T:funktionen.exponential_log#264 | 10 | nicht zl | zl | P(4 / −5) liegt auf f. Jemand rechnet für … |
| T:funktionen.reihen#105 | 10 | nicht zl | zl | a₁ = 3, q = 2. Jemand berechnet S₄ … |
| T:funktionen.trig#131 | 10 | nicht zl | zl | Jemand sagt: „Verdoppelt man in sin(b · x) den … |
| T:funktionen.trig#354 | 10 | nicht zl | zl | h(t) = 30 − 25 · cos(36° · t) … |
| T:funktionen.trig#82 | 10 | nicht zl | zl | Jemand rechnet sin(π/2) im DEG-Modus und erhält etwa 0,027. … |
| T:raum.pyramide_kegel_kugel#151 | 10 | nicht zl | zl | Jemand berechnet für r = 4 cm und s … |
| T:raum.pyramide_kegel_kugel#66 | 10 | nicht zl | zl | Eine quadratische Pyramide hat a = 6 cm und … |
| T:raum.schraegbilder#143 | 10 | nicht zl | zl | Jemand sagt: „Dreht sich ein rechtwinkliges Dreieck um seine … |
| T:raum.schraegbilder#226 | 10 | nicht zl | zl | Mia sagt: „Ein Quader mit 6 cm, 4 cm … |
| T:raum.schraegbilder#26 | 10 | nicht zl | zl | Jemand sagt: „Eine sechsseitige Pyramide hat 6 Ecken, 6 … |
| T:stochastik.mehrstufig#234 | 10 | nicht zl | zl | Jemand sagt: „Bei 600 Würfen fällt die Sechs genau … |
| T:stochastik.mehrstufig#271 | 10 | nicht zl | zl | Jemand zählt 156 von 200 Zufallspunkten im Viertelkreis und … |
| T:stochastik.mehrstufig#68 | 10 | nicht zl | zl | Jemand rechnet bei zwei Münzwürfen: „P(genau einmal Kopf) = … |
| T:stochastik.simulation#169 | 10 | nicht zl | zl | Ein Quadrat hat 4 cm Seitenlänge; 30 von 120 … |
| T:zahlen.schranken#149 | 10 | nicht zl | zl | a = 38 cm, b = 16 cm (auf … |
| T:finanzen.zinseszins#106 | ohne | nicht zl | zl | 2 000 € liegen 3 Jahre bei 5 % … |

### 4c) Nur ich „zu leicht“, „In welcher Zeile“-Aufgaben (216)

| Schlüssel | Kl. | E | Z | Anriss |
|---|---|---|---|---|
| R:G1-V11 | 5 | passt* | zl | Kim soll schätzen, wie hoch sein Klassenzimmer ist. Zeile … |
| R:G1-V12 | 5 | passt* | zl | Kim rechnet 3 km 40 m in Meter um. … |
| R:G1-V13 | 5 | passt* | zl | Kim rechnet 7,5 kg in Gramm um. Zeile 1: … |
| R:G2-V05 | 5 | passt* | zl | 6 Brötchen kosten 3,60 €. Kim berechnet den Preis … |
| R:GE1-V23 | 5 | passt* | zl | g ist die senkrechte Linie durch (5 / 0). … |
| R:GE3-V08 | 5 | passt* | zl | Neben einem Winkel von 65° liegt an einer Geraden … |
| R:GE3-V10 | 5 | passt* | zl | Um einen Punkt liegen vier gleich große Winkel. Kim … |
| R:GE3-V11 | 5 | passt* | zl | Du schaust nach Osten und drehst dich um 90° … |
| R:K5A-V004 | 5 | passt* | zl | Kim schreibt „drei Millionen vierzigtausendzwölf“ in Ziffern. Zeile 1: … |
| R:K5A-V040 | 5 | passt* | zl | Kim rechnet 4 + 6 · 3 − 2. … |
| R:K5A-V058 | 5 | passt* | zl | Kim rechnet 7 · 38 im Kopf. Zeile 1: … |
| R:K5A-V064 | 5 | passt* | zl | Kim rechnet (−72) : (−9). Zeile 1: Beide Zahlen … |
| R:K5A-V082 | 5 | passt* | zl | Kim schreibt 5 · 5 · 5 · 5 … |
| R:K5A-V088 | 5 | passt* | zl | Kim berechnet 13² und die Fläche eines Quadrats. Zeile … |
| R:K5A-V094 | 5 | passt* | zl | Kim schreibt 7 · 10⁴ als Zahl. Zeile 1: … |
| R:K5A-V106 | 5 | passt* | zl | Eine Zahlengerade geht von −10 bis 10 und hat … |
| R:K5A-V118 | 5 | passt* | zl | Kim rechnet (−7) + 4. Zeile 1: Die 4 … |
| R:R1-V08 | 5 | passt* | zl | Ein Rechteck hat die Fläche 60 cm² und ist … |
| R:R1-V09 | 5 | passt* | zl | Kim rechnet 4 m² in dm² um. Zeile 1: … |
| R:R5-V006 | 5 | passt* | zl | Tim schreibt die Zahl 70 305 in Worten. Zeile … |
| R:R5-V010 | 5 | passt* | zl | Ein Zahlenstrahl geht von 0 bis 400 und ist … |
| R:R5-V034 | 5 | passt* | zl | Eva berechnet 4 · 37 · 25 geschickt. Zeile … |
| R:R5-V050 | 5 | passt* | zl | Tom rechnet schriftlich 346 · 27 und zerlegt: 27 … |
| R:R5-V054 | 5 | passt* | zl | Im Zug sitzen 245 Fahrgäste. In A steigen 87 … |
| R:R5-V068 | 5 | passt* | zl | Lea berechnet 7 − (−4) − 9. Zeile 1: … |
| R:R5-V072 | 5 | passt* | zl | Ben berechnet −14 + 20 − 9 − (−6). … |
| R:R5-V076 | 5 | passt* | zl | Ein Taucher ist auf −18 m. Er steigt 7 … |
| R:R5-V080 | 5 | passt* | zl | Ben berechnet 5 · 2³ − 3². Zeile 1: … |
| R:R5-V084 | 5 | passt* | zl | Mia vergleicht 3⁴ und 4³. Zeile 1: 3⁴ = … |
| R:R5-V140 | 5 | passt* | zl | Mia berechnet 3,2 m² + 45 dm² und gibt … |
| R:Z2-V10 | 5 | passt* | zl | Kim prüft, ob 7 ein Teiler von 52 ist. … |
| R:Z2-V11 | 5 | passt* | zl | Kim sucht die kleinste positive Zahl, die in der … |
| R:Z2-V12 | 5 | passt* | zl | Kim prüft die Zahl 2 450. Zeile 1: Die … |
| R:Z2-V13 | 5 | passt* | zl | Kim prüft, ob 4 281 durch 3 teilbar ist. … |
| R:D1-V06 | 6 | passt* | zl | Kim hat 20-mal gewürfelt. Seine Strichliste: Augenzahl 1 dreimal, … |
| R:D1-V07 | 6 | passt* | zl | Bei 40 Würfen fällt 12-mal die Sechs. Kim berechnet … |
| R:D1-V08 | 6 | passt* | zl | Eine Tabelle zeigt, wie 30 Kinder zur Schule kommen: … |
| R:D1-V09 | 6 | passt* | zl | Im Säulendiagramm steht 1 cm Höhe für 4 Kinder. … |
| R:K6-V006 | 6 | passt* | zl | Mia bestimmt, welcher Anteil der 45 Schüler in der … |
| R:K6-V015 | 6 | passt* | zl | Jan bestimmt den größten gemeinsamen Teiler von 36 und … |
| R:K6-V042 | 6 | passt* | zl | Lena vergleicht 3/8 und 3/5. Zeile 1: Beide Brüche … |
| R:K6-V045 | 6 | passt* | zl | Jonas schreibt „3 Zehntel und 5 Hundertstel“ als Dezimalzahl. … |
| R:K6-V051 | 6 | passt* | zl | Mira rundet 3,7449 auf Hundertstel. Zeile 1: Die Ziffer … |
| R:K6-V057 | 6 | passt* | zl | Peter schreibt 0,045 als Bruch. Zeile 1: 0,045 hat … |
| R:K6-V063 | 6 | passt* | zl | Mia will wissen, ob 7/20 endlich oder periodisch ist. … |
| R:K6-V075 | 6 | passt* | zl | Tom rechnet (−3,2) − (−0,5). Zeile 1: (−3,2) − … |
| R:K6-V099 | 6 | passt* | zl | Karl rechnet 2/3 : 4/9. Zeile 1: 2/3 : … |
| R:K6-V105 | 6 | passt* | zl | Aysel schreibt 0,6 % als Dezimalzahl. Zeile 1: 0,6 … |
| R:K6-V150 | 6 | passt* | zl | Mira bestimmt die Höhe eines Dreiecks mit dem Flächeninhalt … |
| R:K6-V177 | 6 | passt* | zl | Lara bestimmt die Breite eines Quaders mit dem Volumen … |
| R:K6-V183 | 6 | passt* | zl | Tim behauptet: „Verdoppelt man die Kantenlänge eines Würfels, verdoppelt … |
| R:K7-V003 | 6 | passt* | zl | Ein Kind erklärt ein Konto mit K = 2 … |
| R:K7-V006 | 6 | passt* | zl | Ein Kind sagt: Zeile 1: Wer einen Kredit hat, … |
| R:K7-V009 | 6 | passt* | zl | Ein Kind rechnet die Jahreszinsen für 900 € bei … |
| R:K7-V015 | 6 | passt* | zl | Ein Kind sucht den Zinssatz für 800 € Kapital … |
| R:K7-V024 | 6 | passt* | zl | Ein Kind rechnet die Zinsen für ein halbes Jahr … |
| R:K7-V027 | 6 | passt* | zl | Ein Kind erklärt 10⁶. Zeile 1: Der Exponent 6 … |
| R:K7-V030 | 6 | passt* | zl | Ein Kind schreibt 48 500 wissenschaftlich. Zeile 1: Komma … |
| R:K7-V033 | 6 | passt* | zl | Ein Kind rechnet 7 TB in Byte um. Zeile … |
| R:K7-V036 | 6 | passt* | zl | Ein Kind sagt zu 10⁻² : Zeile 1: Der … |
| R:G8-V10 | 7 | passt* | zl | Kim bestimmt den Wachstumsfaktor für 15 % Rabatt. Zeile … |
| R:G8-V11 | 7 | passt* | zl | Ein Fahrrad kostet 200 €. Der Preis steigt um … |
| R:G8-V12 | 7 | passt* | zl | Ein Spiel kostet 50 €. Es gibt 30 % … |
| R:GE2-V19 | 7 | passt* | zl | Kim spiegelt den Punkt P(4 / −3) an der … |
| R:GE2-V20 | 7 | passt* | zl | Kim spiegelt P(6 / 3) am Punkt Z(2 / … |
| R:GE2-V21 | 7 | passt* | zl | Ein Winkel hat 84°. Kim berechnet, wie groß die … |
| R:GE2-V22 | 7 | passt* | zl | Kim verschiebt P(3 / −2) mit dem Vektor v … |
| R:GE2-V23 | 7 | passt* | zl | Der Punkt P'(1 / −4) entstand durch die Verschiebung … |
| R:GE2-V24 | 7 | passt* | zl | Kim dreht P(4 / 1) um O(0 / 0) … |
| R:GE2-V27 | 7 | passt* | zl | Kim berechnet den Vektor von A(5 / −2) nach … |
| R:GE4-V21 | 7 | passt* | zl | Zwei Geraden schneiden sich. Ein Winkel α hat 52°. … |
| R:GE4-V22 | 7 | passt* | zl | Die Geraden g und h sind parallel. Eine dritte … |
| R:GE4-V23 | 7 | passt* | zl | Eine Gerade schneidet g und h. Die zugehörigen Stufenwinkel … |
| R:GE4-V24 | 7 | passt* | zl | Im Dreieck ist α = 40° und β = … |
| R:GE4-V25 | 7 | passt* | zl | Kim berechnet die Winkelsumme eines konvexen Achtecks. Zeile 1: … |
| R:GE4-V26 | 7 | passt* | zl | Kim prüft, ob regelmäßige Fünfecke einen Boden lückenlos bedecken … |
| R:GE4-V27 | 7 | passt* | zl | Im Parallelogramm ABCD ist α = 70°. Kim berechnet … |
| R:GE4-V28 | 7 | passt* | zl | Kim beweist: „Ein Außenwinkel eines Dreiecks ist so groß … |
| R:GE4-V30 | 7 | passt* | zl | Ein gleichschenkliges Dreieck hat die Basiswinkel 55°. Kim berechnet … |
| R:GE4-V32 | 7 | passt* | zl | Kim prüft, ob es ein Dreieck mit den Seiten … |
| R:GE4-V33 | 7 | passt* | zl | Kim konstruiert ein Dreieck aus c = 6 cm, … |
| R:GE4-V34 | 7 | passt* | zl | Eine Raute hat einen Winkel von 40°. Kim berechnet … |
| R:HK7-V007 | 7 | passt* | zl | Ein Kind bestimmt den Abstand des Punkts P von … |
| R:HK7-V021 | 7 | passt* | zl | Ein Kind konstruiert ein gleichschenkliges Dreieck ABC mit der … |
| R:HK7-V035 | 7 | passt* | zl | Ein Kind will ein Dreieck mit c = 5 … |
| R:HK7-V049 | 7 | passt* | zl | Ein Kind zeichnet ein Dreieck mit dem Satz des … |
| R:HK7-V056 | 7 | passt* | zl | Ein Kind konstruiert die Tangente an einen Kreis um … |
| R:HK7-V063 | 7 | passt* | zl | Ein Kind will den Inkreis eines Dreiecks ABC konstruieren. … |
| R:K6-V123 | 7 | passt* | zl | Tim berechnet 3 + 4 · a für a … |
| R:K6-V138 | 7 | passt* | zl | Nina vereinfacht den Term 4x + 15, der den … |
| R:K7-V048 | 7 | passt* | zl | Ein Kind untersucht ein Dreieck ABC, dessen Ecken A, … |
| R:K7-V063 | 7 | passt* | zl | Ein Kind sucht den Mittelpunkt des Inkreises. Zeile 1: … |
| R:K7-V075 | 7 | passt* | zl | Ein Kind bestimmt den Median von 8; 2; 11; … |
| R:K7-V081 | 7 | passt* | zl | Ein Kind vergleicht Mittelwert und Median von 8; 11; … |
| R:K7-V090 | 7 | passt* | zl | Ein Kind vergleicht zwei Boxplots. Zeile 1: Klasse A … |
| R:K7-V117 | 7 | passt* | zl | Ein Kind berechnet die Determinante von a = (6 … |
| R:K7-V123 | 7 | passt* | zl | Ein Kind berechnet die Fläche des Dreiecks ABC mit … |
| R:K7-V126 | 7 | passt* | zl | Ein Kind rechnet mit AB = (2 / 5) … |
| R:K8-V003 | 7 | passt* | zl | Kim fasst 3x² + 5x − x² + 2x … |
| R:K8-V009 | 7 | passt* | zl | Kim löst die Klammern auf und fasst zusammen: 6x … |
| R:K8-V025 | 7 | passt* | zl | Kim löst die Gleichung (x + 4)² = x² … |
| R:K8-V036 | 7 | passt* | zl | Kim löst die Gleichung 2(x + 5) − 3(x … |
| R:K8-V041 | 7 | passt* | zl | Kim löst die Gleichung 3(x − 2) + 6 … |
| R:K8-V105 | 7 | passt* | zl | Kim vereinfacht a³ · a⁴ · a². Die Zeilen … |
| R:K8-V114 | 7 | passt* | zl | Kim vereinfacht a⁸ : a³ : a für a … |
| R:R15-V002 | 7 | passt* | zl | Ein Reiseveranstalter senkt den Preis einer Tour um 12 … |
| R:R15-V019 | 7 | passt* | zl | Kim soll 3⁴ · 3² vereinfachen und schreibt auf: … |
| R:R15-V028 | 7 | passt* | zl | Alex soll 7⁹ : 7⁴ berechnen und schreibt auf: … |
| R:R15-V034 | 7 | passt* | zl | Kim soll 6x + 5y − 2x + y … |
| R:R15-V040 | 7 | passt* | zl | Alex löst die Klammer in 9a − (2a + … |
| R:R15-V049 | 7 | passt* | zl | Das Dreieck mit A(2 / 1), B(5 / 1) … |
| R:R15-V060 | 7 | passt* | zl | Ein Dreieck ABC ist gegen den Uhrzeigersinn beschriftet. Es … |
| R:R15-V064 | 7 | passt* | zl | Die Geraden g und h sind parallel, q schneidet … |
| R:R15-V081 | 7 | passt* | zl | Ein gleichschenkliges Dreieck hat die Basiswinkel 52°. Kim berechnet … |
| R:R15-V096 | 7 | passt* | zl | Sam löst 4x + 9 = 6x − 5 … |
| R:R15-V102 | 7 | passt* | zl | Noa löst 5(x − 2) = 3x + 6: … |
| R:R8-V004 | 7 | passt* | zl | Kim vereinfacht (−2a²) · (−3a) · (5b). Zeile 1: … |
| R:R8-V008 | 7 | passt* | zl | Kim löst die Klammer auf und fasst zusammen: −2x(3x … |
| R:R8-V016 | 7 | passt* | zl | Kim multipliziert (3x − 5)² mit der zweiten binomischen … |
| R:R8-V020 | 7 | passt* | zl | Kim löst die Gleichung 5x − 12 = 2x … |
| R:R8-V026 | 7 | passt* | zl | Kim löst 4(x − 2) = 3x + 1 … |
| R:S3-V031 | 7 | passt* | zl | Kim vereinfacht 4(2x − 3) − 3(x − 5) … |
| R:S3-V036 | 7 | passt* | zl | Kim löst 7x − 4 = 3x + 20 … |
| R:S3-V051 | 7 | passt* | zl | Kim vereinfacht (a²)³ · a⁴ für eine Zahl a … |
| B:BB3-57 | 8 | passt* | zl | Kim berechnet (6/x) · (x²/3) für x ≠ 0. … |
| R:A4-V18 | 8 | passt* | zl | Kim löst 4x + 6 > 30. Zeile 1: … |
| R:A4-V19 | 8 | passt* | zl | Kim löst 2(x − 3) < x + 5. … |
| R:A4-V20 | 8 | passt* | zl | Kim löst −2x ≤ 10 und schreibt die Lösung … |
| R:A4-V21 | 8 | passt* | zl | Kim löst −2x + 1 > 7 und prüft … |
| R:A4-V23 | 8 | passt* | zl | Ein Verein verlangt 8 € Grundgebühr und 3 € … |
| R:A4-V25 | 8 | passt* | zl | Kim schreibt „alle Zahlen größer als −1 und höchstens … |
| R:A4-V26 | 8 | passt* | zl | Kim prüft, welche der Zahlen −2, 0, 3 und … |
| R:A6-V11 | 8 | passt* | zl | Prüfe das Paar (5 / 1) im System I: … |
| R:A6-V12 | 8 | passt* | zl | Das System I: y = 3x − 2 und … |
| R:A6-V13 | 8 | passt* | zl | System: I: 3x + 2y = 17 und II: … |
| R:A6-V14 | 8 | passt* | zl | System: I: x + y = 10 und II: … |
| R:A6-V17 | 8 | passt* | zl | Ein Kino verkauft 100 Karten. Erwachsene zahlen 8 €, … |
| R:F1-V11 | 8 | passt* | zl | Kim bestimmt die Definitionsmenge von f(x) = 6 : … |
| R:F1-V12 | 8 | passt* | zl | Kim berechnet f(−2) für f(x) = x² − 3x. … |
| R:F1-V14 | 8 | passt* | zl | Die Wertetabelle einer linearen Funktion zeigt x = 1, … |
| R:F1-V16 | 8 | passt* | zl | Kim berechnet die Nullstelle von f(x) = x − … |
| R:F1-V17 | 8 | passt* | zl | Eine Kerze ist 30 cm lang und brennt in … |
| R:F2-V13 | 8 | passt* | zl | Kim liest bei y = 4 − 3x Steigung … |
| R:F2-V14 | 8 | passt* | zl | Eine Tabelle zeigt x = 2, 4, 6 und … |
| R:F2-V15 | 8 | passt* | zl | Eine Gerade geht durch A(1 / 4) und B(3 … |
| R:F2-V16 | 8 | passt* | zl | Die Geraden y = 2x + 1 und y … |
| R:F2-V18 | 8 | passt* | zl | Die Schar y = (k − 2) · x … |
| R:F2-V19 | 8 | passt* | zl | Kim untersucht die Geraden y = a · x … |
| R:F2-V20 | 8 | passt* | zl | Alle Geraden y = k · (x + 2) … |
| R:F2-V21 | 8 | passt* | zl | Ein Taxi kostet 3 € Grundpreis und 2 € … |
| R:K5A-V169 | 8 | passt* | zl | Kim beschreibt die drei Ansichten einer stehenden zylinderförmigen Dose. … |
| R:K8-V053 | 8 | passt* | zl | Kim kürzt den Bruch (x² + 4x)/(x² + 2x) … |
| R:K8-V066 | 8 | passt* | zl | Kim behauptet, dass vier Umformungen für alle erlaubten Zahlen … |
| R:K8-V075 | 8 | passt* | zl | Kim löst 5/(x + 2) = 3/(x − 4) … |
| R:K8-V099 | 8 | passt* | zl | Kim bestimmt das Minimum von T(x) = 3x² + … |
| R:K8-V128 | 8 | passt* | zl | Kim vereinfacht (4x⁻²) · (3x⁵) für x ≠ 0. … |
| R:K8-V132 | 8 | passt* | zl | Kim vereinfacht 3⁻² · 3⁻³ : 3⁻¹. Die Zeilen … |
| R:K8-V147 | 8 | passt* | zl | Kim berechnet die Oberfläche eines geraden Prismas mit einem … |
| R:K8-V162 | 8 | passt* | zl | Kim behauptet: Verdoppelt man bei einem Zylinder den Radius … |
| R:K8-V165 | 8 | passt* | zl | Kim prüft, ob die Zuordnung Arbeiter → Tage indirekt … |
| R:K9B-V072 | 8 | passt* | zl | Ein Kreis hat den Durchmesser 12 cm. Kim berechnet … |
| R:K9B-V078 | 8 | passt* | zl | Kim untersucht, was mit der Fläche eines Kreises passiert, … |
| R:R5-V152 | 8 | passt* | zl | Ein Zylinder hat den Radius 3 cm und die … |
| R:R5-V154 | 8 | passt* | zl | Ein Quader ist 8 cm lang, 4 cm hoch … |
| R:R8-V032 | 8 | passt* | zl | Kim bestimmt die Definitionsmenge des Terms (x + 1)/(x² … |
| R:R8-V038 | 8 | passt* | zl | Kim erweitert 2/(x − 1) so, dass der Nenner … |
| R:R8-V046 | 8 | passt* | zl | Kim bestimmt die Definitionsmenge der Gleichung 5/(x + 4) … |
| R:R8-V052 | 8 | passt* | zl | Kim löst 2/x + 3/(2x) = 7/4 (x ≠ … |
| R:R8-V056 | 8 | passt* | zl | Zucker und Mehl werden für einen Teig im Verhältnis … |
| R:RFO-V008 | 8 | passt* | zl | An der Obsttheke gilt P = k · m: … |
| R:RFO-V016 | 8 | passt* | zl | Für ein Taxi gilt K = 6 + 3 … |
| R:RFO-V024 | 8 | passt* | zl | Für ein Quadrat gilt u = 4 · a … |
| R:RFO-V032 | 8 | passt* | zl | Finn will wissen, wie lange er für 36 km … |
| R:RFO-V040 | 8 | passt* | zl | Greta berechnet die Grundseite eines Dreiecks mit A = … |
| R:S3-V041 | 8 | passt* | zl | Kim berechnet T(−2) für T(x) = (3 − x²)/(x … |
| R:S3-V045 | 8 | passt* | zl | Kim löst (6x + 12)/(3x) = 4 mit x … |
| R:S3-V052 | 8 | passt* | zl | Kim setzt das Muster der Zweierpotenzen nach rechts fort. … |
| R:S3-V053 | 8 | passt* | zl | Kim vereinfacht (a ≠ 0) den Term a⁻⁴ · … |
| R:K9A-V006 | 9 | passt* | zl | Kim berechnet √0,0081 ohne Taschenrechner. Zeile 1: 0,0081 = … |
| R:K9A-V015 | 9 | passt* | zl | Kim berechnet √((−7)²) + (√9)². Zeile 1: (−7)² = … |
| R:K9A-V021 | 9 | passt* | zl | Kim ordnet die Zahl −√36 in die Zahlenmengen ein. … |
| R:K9A-V030 | 9 | passt* | zl | Kim vereinfacht √(5x) · √(20x) für x ≥ 0. … |
| R:K9A-V036 | 9 | passt* | zl | Kim fasst √12 + √27 zusammen. Zeile 1: Die … |
| R:K9A-V045 | 9 | passt* | zl | Kim bestimmt die Definitionsmenge von √(10 − 2x) über … |
| R:K9A-V048 | 9 | passt* | zl | Kim löst √(x − 1) + 3 = 7. … |
| R:K9A-V060 | 9 | passt* | zl | Kim berechnet die Länge l eines Pendels mit der … |
| R:K9A-V069 | 9 | passt* | zl | Kim löst x² + 2x − 15 = 0 … |
| R:K9A-V075 | 9 | passt* | zl | Kim löst x² + 4x − 5 = 0 … |
| R:K9A-V087 | 9 | passt* | zl | Kim liest den Scheitel von f(x) = −2(x + … |
| R:K9A-V090 | 9 | passt* | zl | Kim vergleicht die Parabel g(x) = −0,5x² mit der … |
| R:K9A-V093 | 9 | passt* | zl | Kim spiegelt f(x) = (x − 2)² + 3 … |
| R:K9A-V102 | 9 | passt* | zl | Kim prüft, ob P(−3 / 14) auf der Parabel … |
| R:K9A-V111 | 9 | passt* | zl | Kim sucht die größte Fläche eines Rechtecks mit 36 … |
| R:K9A-V126 | 9 | passt* | zl | Anna bestimmt A = die Primzahlen zwischen 10 und … |
| R:K9A-V132 | 9 | passt* | zl | Aus den Zahlen von 1 bis 20 wird zufällig … |
| R:K9A-V156 | 9 | passt* | zl | In einer Urne liegen 3 rote und 2 blaue … |
| R:K9B-V006 | 9 | passt* | zl | Kim berechnet die Kathete b eines Dreiecks mit einem … |
| R:K9B-V009 | 9 | passt* | zl | Kim prüft, ob ein Dreieck mit den Seitenlängen 7 … |
| R:K9B-V021 | 9 | passt* | zl | Der Punkt P(4 / 3) wird zentrisch gestreckt, mit … |
| R:K9B-V030 | 9 | passt* | zl | Das Dreieck B ist ähnlich zum Dreieck A. A … |
| R:K9B-V033 | 9 | passt* | zl | Zwei Strahlen mit dem Anfangspunkt S werden von zwei … |
| R:K9B-V036 | 9 | passt* | zl | Zwei Strahlen mit dem Anfangspunkt S werden von zwei … |
| R:K9B-V042 | 9 | passt* | zl | Ein senkrechter Stab ist 1,2 m hoch und wirft … |
| R:K9B-V048 | 9 | passt* | zl | Im Dreieck ABC ist der Winkel bei C ein … |
| R:K9B-V051 | 9 | passt* | zl | Im Dreieck ABC ist der Winkel bei C ein … |
| R:K9B-V057 | 9 | passt* | zl | Ein Dreieck ABC hat bei C einen rechten Winkel. … |
| R:R15-V118 | 9 | passt* | zl | Alex bestimmt die Kante eines Würfels mit dem Volumen … |
| R:R15-V123 | 9 | passt* | zl | Sam berechnet die Wurzel aus der Summe 4 + … |
| R:R15-V136 | 9 | passt* | zl | Noa vereinfacht √8 + √2: Zeile 1: Es gilt … |
| R:R15-V160 | 9 | passt* | zl | Sam bringt y = x² − 10x + 19 … |
| R:R15-V179 | 9 | passt* | zl | Alex berechnet die Höhe eines gleichschenkligen Dreiecks mit der … |
| R:R15-V190 | 9 | passt* | zl | Alex berechnet im rechtwinkligen Dreieck (Hypotenuse 20 cm, α … |
| R:K7-V135 | 10 | passt* | zl | Ein Kind beschreibt eine fünfseitige Pyramide. Zeile 1: Die … |
| R:K9A-V168 | 10 | passt* | zl | Eine Simulation mit 500 Durchgängen ergab 140 Treffer. Sven … |
| R:K9A-V174 | 10 | passt* | zl | Ein Ereignis hat die Wahrscheinlichkeit 0,4. Max simuliert es … |
| R:R8-V128 | 10 | passt* | zl | Ein Rechteck mit den Seiten 3 cm und 5 … |

## 5. Befund „In welcher Zeile steckt der Fehler?“ und Stichprobe

**Gezählt:** Es sind 332 Aufgaben (erkannt am Muster „Zeile 1: …“ plus Antwortoptionen „In Zeile n“); sie stammen aus rollend: 331, Themen-Bestand: 0, Berichtigung: 1. Keine von ihnen steht in der „zu leicht“-Liste des Erstlesers. Zwei weitere Aufgaben (A4-12 und `T:gleichungen.linear#88`) fragen ebenfalls nach der Zeile, nur mit Nummerierung „(1) (2)“ bzw. „Zeile 1“ in den Optionen; sie sind in den 332 nicht enthalten und wurden einzeln gewertet.
**Gezählt (mein Urteil):** zu leicht 216 (65 %), grenzwertig 80 (24 %), passt 36 (11 %).

Nach Stelle des Fehlers (Zeile, in der der erste Fehler steckt):

| Fehler in | zu leicht | grenzwertig | passt |
|---|---|---|---|
| Zeile 1 | 71 | 16 | 7 |
| Zeile 2 | 66 | 22 | 12 |
| Zeile 3 | 58 | 30 | 15 |
| Zeile 4 | 21 | 12 | 2 |

Nach Klasse:

| Klasse | zu leicht | grenzwertig | passt |
|---|---|---|---|
| 5 | 34 | 32 | 22 |
| 6 | 26 | 7 | 0 |
| 7 | 64 | 16 | 10 |
| 8 | 54 | 11 | 2 |
| 9 | 34 | 8 | 2 |
| 10 | 4 | 6 | 0 |

**Einschätzung:** Die pauschale Wertung „passt“ trägt nicht. In den meisten dieser Aufgaben besteht jede Zeile aus einem Routineschritt (eine Umrechnung, eine Teilung, eine Vorzeichenregel); der Fehler ist ein einzelner Rechen- oder Faktenfehler, den man durch Nachrechnen der Zeilen findet. Das ist „Nachrechnen“ im Sinn des Maßstabs und nicht „Fehler erkennen und begründen“. Dass mehrere Zeilen zu lesen sind, erhöht den Aufwand, nicht die gedankliche Hürde. Echte Stufe-3-Anforderung (Begründen, Gegenbeispiel, Scheinlösung, Verwechslung zweier Begriffe) zeigt nur ein kleiner Teil.
**Einschätzung / Empfindlichkeit:** Wer „mehrere Zeilen prüfen“ schon als eine Stufe höher zählt, kommt zu weniger „zu leicht“: Nimmt man nur die Aufgaben, in denen der Fehler bereits in Zeile 1 steht (dort genügt ein Blick auf eine Zeile), sind es 71 statt 216. Dies ist eine Auslegungsfrage; die Liste `stufe3-nicht-schwer.json` ist davon nicht betroffen, weil dort nur Aufgaben stehen, die auch der Erstleser als zu leicht wertet.

Zeilen-Aufgaben, die ich als „passt“ werte (36): R:A1-V05, R:GE1-V17, R:GE1-V18, R:GE1-V21, R:GE1-V24, R:GE1-V26, R:GE1-V32, R:GE4-V31, R:HK7-V028, R:HK7-V055, R:K5A-V016, R:K5A-V022, R:K5A-V028, R:K5A-V052, R:K5A-V076, R:K5A-V100, R:K5A-V130, R:K5A-V151, R:K7-V054, R:K7-V099, R:K7-V102, R:K8-V080, R:K8-V180, R:K9A-V054, R:K9A-V066, R:R15-V056, R:R15-V084, R:R15-V107, R:R5-V018, R:R5-V022, R:R5-V056, R:R5-V060, R:R8-V010, R:S3-V004, R:S3-V010, R:Z2-V14.

### Stichprobe

**Gezählt:** Zufallsstichprobe (Startwert 20261203) von 60 aus den 436 Aufgaben, die der Erstleser nicht als „zu leicht“ gewertet hat und die keine Zeilen-Aufgaben sind (diese Menge enthält seine 293 grenzwertigen und 143 „passt“, getrennt nicht erkennbar). Mein Urteil in der Stichprobe: zu leicht 21, grenzwertig 34, passt 5. Gesamte Menge (436): zu leicht 126, grenzwertig 257, passt 53.
Schlüssel der Stichprobe: B:BB3-11, T:abbildungen.aehnlichkeit#162, T:abbildungen.aehnlichkeit#196, T:abbildungen.aehnlichkeit#57, T:abbildungen.kongruenz#336, T:abbildungen.vektoren#192, T:bruch.brueche#256, T:bruch.dezimal#216, T:bruch.prozent_grundwert#104, T:bruch.prozent_grundwert#215, T:bruch.prozent_grundwert#244, T:bruch.prozent_grundwert#252, T:daten.boxplot#132, T:daten.darstellen#231, T:daten.kennwerte#104, T:daten.normalverteilung#2, T:daten.stichproben#108, T:funktionen.gebrochen#164, T:funktionen.grundbegriffe#364, T:funktionen.linear#298, T:funktionen.linear#396, T:funktionen.potenz#240, T:funktionen.potenz#284, T:funktionen.quadratisch#325, T:funktionen.reihen#105, T:funktionen.reihen#141, T:funktionen.scharen#57, T:funktionen.transformation#144, T:funktionen.trig#82, T:funktionen.umkehr#18, T:geometrie.kreis#91, T:geometrie.winkelsaetze#232, T:gleichungen.exponential#185, T:gleichungen.formeln#77, T:gleichungen.lgs2#123, T:gleichungen.lgs2#270, T:gleichungen.linear#211, T:gleichungen.polynom#158, T:gleichungen.potenz#116, T:groessen.einheiten#269, T:groessen.indirekt#146, T:groessen.indirekt#277, T:groessen.proportional#287, T:groessen.proportional#95, T:groessen.verhaeltnisse#148, T:messen.flaechen#186, T:messen.flaechen#25, T:messen.koerper_darstellung#159, T:sonder.logik#31, T:stochastik.bedingt#175, T:stochastik.simulation#137, T:stochastik.verknuepft#158, T:zahlen.ganz#320, T:zahlen.ganz#354, T:zahlen.ganz#456, T:zahlen.natuerlich#120, T:zahlen.natuerlich#249, T:zahlen.natuerlich#326, T:zahlen.potenzen_zehner#254, T:zahlen.teilbarkeit#77.

**Einschätzung:** Auch in der Menge, in der der Erstleser „grenzwertig“ oder „passt“ vergeben hat, ist rund ein Viertel nach meinem Maßstab ein einzelner Routinefehler (zu leicht); weniger als ein Achtel verlangt echtes Erkennen oder Begründen. Aufgaben, die ich als „passt“ werte, sind vor allem: Begründungen widerlegen („Ergebnis stimmt, Begründung nicht“), Gegenbeispiele, Scheinlösungen bei Wurzel-/Bruchgleichungen, Division durch eine Variable, Mittelwert gewichten, bedingte Wahrscheinlichkeit.

## 6. Etappen: verbleibende Stufe-3-Aufgaben

**Gezählt:** Etappe = Einheit (Thema laut Register, einschließlich „_teilN“) + Teilfähigkeit. Grundmenge wie in der Erstprüfung: Stufe 3, Freigabe „ja“, nicht Typ `knobel`, nicht Bonus = **6 977** Aufgaben in **680** Etappen (alle Typen). Davon werden die 384 Aufgaben der Liste abgezogen; sie verteilen sich auf 308 Etappen. In 0 Etappen entfällt die Hälfte oder mehr.
Die 9 Aufgaben mit `zaehlt = nein` (in der App ohnehin nicht „schwer“) ändern keine Etappe unter die Grenze von 4.

### Etappen mit weniger als 4 verbleibenden (21)

| Etappe (Einheit / Teilfähigkeit) | Stufe 3 vorher | entfallen | verbleiben |
|---|---|---|---|
| groessen.proportional_teil2 / tabelle | 1 | 0 | 1 |
| messen.prisma_zylinder_teil2 / cavalieri | 1 | 0 | 1 |
| stochastik.grundbegriffe_teil2 / gegenereignis | 1 | 0 | 1 |
| stochastik.grundbegriffe_teil2 / grosse_zahlen | 1 | 0 | 1 |
| stochastik.grundbegriffe_teil2 / laplace | 1 | 0 | 1 |
| stochastik.grundbegriffe_teil2 / laplace_pruefen | 1 | 0 | 1 |
| abbildungen.kongruenz_teil3 / drehung | 2 | 0 | 2 |
| abbildungen.kongruenz_teil3 / punktspiegelung | 2 | 0 | 2 |
| abbildungen.kongruenz_teil3 / vektor_drehen | 2 | 0 | 2 |
| geometrie.konstruktion_teil2 / vierecke | 2 | 0 | 2 |
| geometrie.konstruktion_teil2 / vierecke_konstruieren | 2 | 0 | 2 |
| groessen.proportional_teil2 / begriff | 2 | 0 | 2 |
| raum.schraegbilder_teil2 / axialschnitt | 2 | 0 | 2 |
| raum.schraegbilder_teil2 / koerper_symmetrie | 2 | 0 | 2 |
| raum.schraegbilder_teil2 / rotation | 2 | 0 | 2 |
| raum.schraegbilder / raumwinkel | 4 | 1 | 3 |
| raum.schraegbilder / wahre_groesse | 4 | 1 | 3 |
| raum.schraegbilder_teil2 / koordinaten | 3 | 0 | 3 |
| terme.umformen_teil2 / ausklammern | 3 | 0 | 3 |
| terme.umformen_teil2 / binomisch | 3 | 0 | 3 |
| terme.umformen_teil2 / summe_mal_summe | 3 | 0 | 3 |

**Gezählt:** Davon hatten 19 schon vorher weniger als 4; durch die Liste kommen 2 neu darunter (jeweils 4 → 3).

Zur Orientierung: genau 4 verbleiben in 5 Etappen: abbildungen.kongruenz / vektor_koordinaten; geometrie.konstruktion / vierecke_konstruieren; messen.prisma_zylinder / cavalieri; raum.schraegbilder / koerper_symmetrie; terme.umformen / gleichungen_binomisch.

**Einschätzung:** Die Liste entwertet die „schwere Aufgabe“ nur in wenigen Etappen unter die Schwelle; die 19 Etappen mit weniger als 4 Stufe-3-Aufgaben sind ein Vorratsproblem des Bestands (meist `_teil2`/`_teil3`-Einheiten mit nur 1–3 Stufe-3-Aufgaben), das unabhängig von der Liste besteht. Berücksichtigt man auch die Aufgaben, die nur ich als zu leicht werte (Abschnitt 4), würde die Zahl der Etappen unter 4 deutlich steigen; das habe ich nicht ausgerechnet, weil es nicht Auftrag war.

## 7. Was ich nicht prüfen konnte

- Die Einzelurteile „grenzwertig“ und „passt“ des Erstlesers (nur als Summen in der Datei); Vergleich daher nur für „zu leicht“ ja/nein und die Zeilen-Aufgaben.
- Grafiken (Feld `f.grafik`) habe ich nicht angesehen; bei 18 Aufgaben mit Grafik (u. a. Tabellen, Zahlenstrahl, Schnittpunkte im Bild) beruht mein Urteil nur auf Text und Antwortoptionen.
- Datenbank-Stand (Freigabe, Sperren) und Datenbank-Nummern; keine Kinder-Lerndaten. Ob Kinder die Aufgaben als leicht erleben, ist nicht gemessen.
- Aufgaben aus `rollend` mit Lückentext/„zahl“ wurden wie die anderen nach Wortlaut beurteilt; ein Teil der Themen-Aufgaben ist in zwei Einheiten wortgleich vorhanden (8 Paare in der Liste, siehe `frage_md5`-Hinweis im Bericht).

