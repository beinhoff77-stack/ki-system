# Erklärungs-Ergänzungen – Vorschlag (EE1, zweite Fassung, Stand 2026-12-02)

> **Vermerk 12.12.2026:** Nr. 26, 29, 32 und 33 sind zurückgestellt (Entscheidung des Nutzers) und werden nicht eingespielt. Eingespielt wird EE1-29 (29 Ergänzungen, `tools/erklaerung_ee1_29.py`, Beschreibung `ee1-29-paket.md`). Die Tabelle unten ist unverändert.

VORSCHLAG: keine Themen-Datei geändert. Je Etappe eine Ergänzung; der Nutzer entscheidet je Wortlaut. Maschinenlesbar: `erklaerung-ergaenzungen-vorschlag.json` (erzeugt von `tools/erklaerung_vorschlag.py`). Einspiel-Paket (Datenbank, schule.einheit.inhalt): `tools/tests/aus/erklaerung_ee1_{probe,einspielen}.sql` aus `tools/erklaerung_sql.py`; danach dieselben Ergänzungen in die Themen-Dateien (`python3 -I tools/erklaerung_sql.py --themen`).

**Zahlen:** 33 Etappen. Auswahl der Lesung: 100 Vorlagen (132 Aufgaben). Damit erledigt: 40 Vorlagen (58 Aufgaben); teilweise (Rest einzeln): 9 (20 Aufgaben); einzeln bzw. über die Erklärung nicht lösbar: 51 Vorlagen. Im Bestand stützen die Ergänzungen zusätzlich 224 freigegebene Aufgaben, die das Wort/Zeichen enthalten.

| Rang | Gruppe | Etappe | fehlt | neuer Wortlaut | erledigt (Aufgaben) | teilweise | im Bestand |
|---|---|---|---|---|---|---|---|
| 1 | 1 Kind 1 (Klasse 5) | messen.koerper_berechnung / oberflaeche | Buchstaben a, b, c in der Formel des Tipps (die Karte nennt nur a für die Würfelkante) | Wörterbuch: „a, b, c“ – Länge, Breite und Höhe des Quaders. Damit ist O = 2 · a · b + 2 · a · c + 2 · b · c. | T:messen.koerper_berechnung#38, T:messen.koerper_berechnung#42 (10) | – | 6 |
| 2 | 1 Kind 1 (Klasse 5) | groessen.einheiten / masse | Einheit mg (Milligramm) – die Einheitentafel der Karte endet bei g | Wörterbuch: „mg“ – Milligramm: 1 g = 1 000 mg. So wiegt man sehr Leichtes, etwa eine Tablette. | T:groessen.einheiten#90 (5) | T:groessen.einheiten#103 | 9 |
| 3 | 1 Kind 1 (Klasse 5) | stochastik.kombinatorik / baumdiagramm | „mit/ohne Zurücklegen“ (nur im Tipp erklärt) | Wörterbuch: „mit Zurücklegen“ – die gezogene Kugel kommt zurück. Ohne Zurücklegen bleibt sie draußen: Beim nächsten Zug ist eine Kugel weniger da. | T:stochastik.kombinatorik#117, T:stochastik.kombinatorik#139 (2) | – | 12 |
| 4 | 1 Kind 1 (Klasse 5) | stochastik.kombinatorik / grenzen | Wort Diagonale (nur im Tipp umschrieben) | Wörterbuch: „Diagonale“ – eine Strecke von einer Ecke zu einer anderen, die nicht direkt daneben liegt | T:stochastik.kombinatorik#207, T:stochastik.kombinatorik#222 (2) | – | 3 |
| 5 | 1 Kind 1 (Klasse 5) | messen.koerper_berechnung / zusammengesetzt | Herausschneiden/Durchbohren (die Karte zeigt nur Zusammenkleben) | Regel, Satz dazu: „Wird etwas herausgesägt oder durchgebohrt, fallen außen Flächen weg und innen kommen neue dazu: Zähle beide.“ | R:R14-V096 (1) | R:R14-V094 | 2 |
| 6 | 1 Kind 1 (Klasse 5) | stochastik.kombinatorik / systematisch | Wort Quersumme | Wörterbuch: „Quersumme“ – alle Ziffern einer Zahl zusammengezählt: 352 hat die Quersumme 3 + 5 + 2 = 10 | T:stochastik.kombinatorik#24 (1) | R:S3-V023 | 2 |
| 7 | 1 Kind 1 (Klasse 5) | gleichungen.einfach / probe | zweiter Buchstabe a neben x (Platzhalter für eine Zahl) | Wörterbuch: „a“ – ein Buchstabe wie x: Er steht für eine Zahl, die du erst herausfindest | T:gleichungen.einfach#94 (1) | – | 1 |
| 8 | 1 Kind 1 (Klasse 5) | groessen.einheiten / massstab | Wort Grundriss | Wörterbuch: „Grundriss“ – die Zeichnung eines Zimmers oder Hauses von oben, wie ein Bauplan | T:groessen.einheiten#262 (1) | – | 1 |
| 9 | 1 Kind 1 (Klasse 5) | messen.flaechen / einheiten | Wort Ar (die Karte nennt nur das Zeichen a) | Wörterbuch: „Ar, Hektar“ – die Namen zu a und ha: 1 a = 100 m², 1 ha = 100 a | R:R5-V137 (1) | – | 1 |
| 10 | 1 Kind 1 (Klasse 5) | stochastik.kombinatorik / bedingungen | Wort Quersumme | Wörterbuch: „Quersumme“ – alle Ziffern einer Zahl zusammengezählt: 352 hat die Quersumme 3 + 5 + 2 = 10 | T:stochastik.kombinatorik#177 (1) | – | 1 |
| 11 | 2 Kind 2 (Klasse 8) | messen.kreisberechnung / zusammengesetzt | Wort Sehne | Wörterbuch: „Sehne“ – eine Strecke zwischen zwei Punkten auf dem Kreisrand | – (0) | T:messen.kreisberechnung#201 | 12 |
| 12 | 2 Kind 2 (Klasse 8) | messen.prisma_zylinder / prisma_volumen | Wörter Querschnitt (erst in prisma_umstellen erklärt) und Kathete | Wörterbuch: „Querschnitt“ – die Fläche, die man sieht, wenn man das Prisma quer durchschneidet; beim geraden Prisma so groß wie die Grundfläche G und Wörterbuch: „Katheten“ – die beiden Seiten am rechten Winkel eines Dreiecks | T:messen.prisma_zylinder#10, T:messen.prisma_zylinder#13, T:messen.prisma_zylinder#31, R:S3-V058, R:K8-V143 (7) | T:messen.prisma_zylinder#23 | 8 |
| 13 | 2 Kind 2 (Klasse 8) | messen.koerper_darstellung / netz | Wörter Kathete/Hypotenuse (Pythagoras erst Klasse 9) | Wörterbuch: „Katheten“ – die beiden Seiten am rechten Winkel; die Seite gegenüber heißt Hypotenuse | T:messen.koerper_darstellung#48 (5) | – | 7 |
| 14 | 2 Kind 2 (Klasse 8) | funktionen.gebrochen / parameter | Nummerierung der Felder/Quadranten; Wort punktsymmetrisch/Symmetriezentrum | Wörterbuch: „1. bis 4. Feld“ – die vier Felder (Quadranten) des Koordinatensystems, gegen den Uhrzeigersinn gezählt: 1. rechts oben, 2. links oben, 3. links unten, 4. rechts unten und Wörterbuch: „punktsymmetrisch“ – nach einer halben Drehung um einen Punkt sieht der Graph gleich aus. Dieser Punkt heißt Symmetriezentrum; hier ist es der Schnittpunkt der Asymptoten. | T:funktionen.gebrochen#151, T:funktionen.gebrochen#157, T:funktionen.gebrochen#159, T:funktionen.gebrochen#162 (4) | – | 6 |
| 15 | 2 Kind 2 (Klasse 8) | gleichungen.formeln / ein_schritt | Wort Probe (erst in Etappe 3 erklärt) | Wörterbuch: „Probe“ – die gefundene Zahl einsetzen und nachrechnen, ob die Formel dann stimmt | – (0) | T:gleichungen.formeln#5, T:gleichungen.formeln#15, T:gleichungen.formeln#27, T:gleichungen.formeln#23 | 6 |
| 16 | 2 Kind 2 (Klasse 8) | messen.kreisberechnung / sektor | Wörter Kreissektor (die Karte sagt Kreisausschnitt) und Kreisdiagramm | Wörterbuch: „Kreissektor“ – ein anderes Wort für Kreisausschnitt und Wörterbuch: „Kreisdiagramm“ – ein Kreis, der in Ausschnitte geteilt ist; jeder Ausschnitt zeigt einen Anteil | R:K9B-V080, R:K9B-V081, T:messen.kreisberechnung#189 (3) | – | 3 |
| 17 | 2 Kind 2 (Klasse 8) | gleichungen.formeln / geometrie | Trapezformel (die Karte nennt nur das Dreieck) | Wörterbuch: „Trapez“ – ein Viereck mit zwei parallelen Seiten a und c. Fläche: A = (a + c) · h : 2 | T:gleichungen.formeln#170, T:gleichungen.formeln#171 (2) | – | 3 |
| 18 | 2 Kind 2 (Klasse 8) | funktionen.gebrochen / achsenpunkte | Einheiten FE (Flächeneinheiten) und hl (Hektoliter) | Wörterbuch: „FE“ – Flächeneinheiten: So viele Kästchen-Quadrate (1 mal 1) groß ist die Fläche. und Wörterbuch: „hl“ – Hektoliter: 1 hl = 100 l | T:funktionen.gebrochen#108, T:funktionen.gebrochen#93 (2) | – | 2 |
| 19 | 2 Kind 2 (Klasse 8) | stochastik.grundbegriffe / begriffe | Ziehen ohne Zurücklegen (nur im Tipp) | Wörterbuch: „ohne Zurücklegen“ – was gezogen ist, bleibt draußen. Beim zweiten Zug ist eins weniger da: aus 7 Kugeln erst 7, dann 6 Möglichkeiten. | T:stochastik.grundbegriffe#37, R:R14-V076 (2) | – | 2 |
| 20 | 2 Kind 2 (Klasse 8) | funktionen.gebrochen / asymptoten | Form a/(x − b) + c (die Karte zeigt nur x + b) | Regel, Satz dazu: „Steht im Nenner x − 3, liegt die senkrechte Asymptote bei x = 3.“ | T:funktionen.gebrochen#225 (1) | – | 15 |
| 21 | 2 Kind 2 (Klasse 8) | messen.kreisberechnung / flaeche | Schreibweise „36π“ (erst in der Etappe exakt) | Wörterbuch: „36π“ – heißt 36 · π. So schreibt man das genaue Ergebnis, ohne π auszurechnen. | T:messen.kreisberechnung#60 (1) | – | 2 |
| 22 | 2 Kind 2 (Klasse 8) | funktionen.gebrochen / beurteilen | Nummerierung der Felder/Quadranten | Wörterbuch: „1. bis 4. Feld“ – die vier Felder (Quadranten) des Koordinatensystems, gegen den Uhrzeigersinn gezählt: 1. rechts oben, 2. links oben, 3. links unten, 4. rechts unten | T:funktionen.gebrochen#214 (1) | – | 1 |
| 23 | 2 Kind 2 (Klasse 8) | gleichungen.lgs2 / grafisch | Einheit FE (Flächeneinheiten) | Wörterbuch: „FE“ – Flächeneinheiten: So viele Kästchen-Quadrate (1 mal 1) groß ist die Fläche. | T:gleichungen.lgs2#370 (1) | – | 1 |
| 24 | 2 Kind 2 (Klasse 8) | groessen.indirekt / graph | Einheit FE (Flächeneinheiten) | Wörterbuch: „FE“ – Flächeneinheiten: So viele Kästchen-Quadrate (1 mal 1) groß ist die Fläche. | T:groessen.indirekt#200 (1) | – | 1 |
| 25 | 2 Kind 2 (Klasse 8) | groessen.indirekt / produkt | Tabellenkalkulation: Zelle und Formel | Wörterbuch: „=120/A2“ – eine Formel in der Tabellenkalkulation: Die Zelle rechnet 120 geteilt durch die Zahl, die in Zelle A2 steht | T:groessen.indirekt#93 (1) | – | 1 |
| 26 | 2 Kind 2 (Klasse 8) | groessen.indirekt / unterscheiden | Tabellenkalkulation: Zelle und Formel | Wörterbuch: „=120/A2“ – eine Formel in der Tabellenkalkulation: Die Zelle rechnet 120 geteilt durch die Zahl, die in Zelle A2 steht | T:groessen.indirekt#296 (1) | – | 1 |
| 27 | 2 Kind 2 (Klasse 8) | messen.prisma_zylinder / cavalieri | Zeichen h_D | Wörterbuch: „h_D“ – die Höhe im Dreieck (D wie Dreieck), nicht die Körperhöhe h | T:messen.prisma_zylinder#272 (1) | – | 1 |
| 28 | 2 Kind 2 (Klasse 8) | gleichungen.ungleichungen / umdrehen | Richtung > → < (die Karte nennt nur „aus < wird >, aus ≤ wird ≥“; BB4) | Wörterbuch: „Zeichen umdrehen“ – aus < wird >, aus > wird <, aus ≤ wird ≥, aus ≥ wird ≤ (ersetzt den Eintrag) | – (0) | – | 44 |
| 29 | 3 übrige Themen | funktionen.trig / bogenmass | Umrechnung Bogenmaß → Grad (die Karte zeigt nur Grad → Bogenmaß) | Regel, Satz dazu: „Zurück geht es umgekehrt: Grad = Bogenmaß · 180° : π.“ | – (0) | – | 22 |
| 30 | 3 übrige Themen | raum.pyramide_kegel_kugel / kugel | womit gerechnet wird (π-Taste oder 3,14); in den BB6-Aufgaben steht es jetzt im Text | Wörterbuch: „π“ – die Kreiszahl. Rechne mit der π-Taste oder mit 3,14. | – (0) | – | 29 |
| 31 | 3 übrige Themen | raum.pyramide_kegel_kugel / kegel_mantel | Oberflächenformel des Kegels (steht nur im Merke) | Regel, Satz dazu: „Oberfläche: O = π · r² + π · r · s, also Boden plus Mantel.“ | – (0) | – | 9 |
| 32 | 3 übrige Themen | trigo.rechtwinklig / seite | Hypotenuse gesucht (die Karte übt nur „Kathete gesucht“) | Schritt dazu: „Ist die Hypotenuse gesucht, teilst du: c = a : sin α.“ | – (0) | – | 9 |
| 33 | 3 übrige Themen | zahlen.schranken / produkt | kleinster Quotient (die Karte nennt nur den größten) | Regel, Satz dazu: „Kleinster Quotient: untere : obere.“ | – (0) | – | 1 |

## Über die Erklärung nicht lösbar

| Aufgabe | Etappe | Grund |
|---|---|---|
| R:A1-V06 | gleichungen.einfach / ohne_loesung | Gerade, Koordinatensystem, Steigung – Stoff einer höheren Klasse: sperren oder ohne Geradenbild neu schreiben |
| T:groessen.proportional#173 | groessen.proportional / dreisatz | schon gesperrt (BB5-42) |
| T:groessen.proportional#45 | groessen.proportional / vervielfachen | Zwischenmenge ist Stoff der Etappe „geschickt“; eine Ergänzung nähme sie vorweg: verschieben |
| T:groessen.proportional#57 | groessen.proportional / vervielfachen | Zwischenmenge ist Stoff der Etappe „geschickt“: verschieben |
| R:R14-V136 | groessen.proportional_teil2 / erkennen | Schluss auf 1 Sekunde ist Stoff der Etappe „einheit“: verschieben |
| R:R14-V138 | groessen.proportional_teil2 / erkennen | überladen (sechs Zahlen, zwei unnötig) und dreischrittig: kürzen |
| R:R14-V140 | groessen.proportional_teil2 / vervielfachen | Schluss auf die Einheit mit Zeitumrechnung (Etappe „einheit“): verschieben |
| R:R14-V087 | messen.koerper_berechnung / quader | Entscheidung Nutzer: in die Volumen-Etappe (messen.volumen) verschieben – dort neu einfügen, hier sperren; Formel nicht vorziehen |
| R:K6-V185 | messen.koerper_berechnung / quader | Entscheidung Nutzer: in die Volumen-Etappe (messen.volumen) verschieben – dort neu einfügen, hier sperren; Formel nicht vorziehen |
| T:gleichungen.formeln#155 | gleichungen.formeln / einsetzen | Entscheidung Nutzer: Physikformel ρ = m : V in den Aufgabentext (nicht ins Wörterbuch der Mathe-Karte) |
| T:groessen.indirekt#268 | groessen.indirekt / sach | Entscheidung Nutzer: Zahnrad-Regel (Zähne · Umdrehungen gleich) in den Aufgabentext |
| T:groessen.indirekt#284 | groessen.indirekt / sach | Entscheidung Nutzer: Zahnrad-Regel (Zähne · Umdrehungen gleich) in den Aufgabentext |
| T:groessen.indirekt#261 | groessen.indirekt / sach | Entscheidung Nutzer: Hebelgesetz (Gewicht · Abstand gleich) in den Aufgabentext |
| R:K6-V198 | messen.koerper_berechnung / verstehen | Foto ohne Zeilenumbrüche: Zeilen untereinander setzen |
| T:funktionen.gebrochen#13 | funktionen.gebrochen / definitionsmenge | Gleichung lösen ist Stoff der Etappe Achsenpunkte: verschieben |
| T:funktionen.gebrochen#39 | funktionen.gebrochen / definitionsmenge | quadratischer Nenner (binomische Formel): in den Vorrat bonus |
| T:gleichungen.formeln#63 | gleichungen.formeln / zwei_schritte | x auf beiden Seiten und Ausklammern: in den Vorrat bonus |
| T:gleichungen.lgs2#85 | gleichungen.lgs2 / einsetzen | Anzahl der Lösungen ist Stoff der Etappe Lösbarkeit: verschieben |
| T:gleichungen.lgs2#117 | gleichungen.lgs2 / einsetzen | Parameter und „keine Lösung“ (Etappe Lösbarkeit): verschieben |
| T:gleichungen.lgs2#174 | gleichungen.lgs2 / gleichsetzen | Zeigerwinkel nur im Tipp, Toleranz lässt 16,3 zu: Angaben in den Text, Toleranz prüfen |
| T:gleichungen.lgs2#283 | gleichungen.lgs2 / loesbarkeit | System aus drei Gleichungen: sperren oder bonus |
| T:gleichungen.lgs2#36 | gleichungen.lgs2 / pruefen | Zählaufgabe über Zahlenpaare: bonus |
| T:gleichungen.lgs2#260 | gleichungen.lgs2 / verfahren | dritte Gleichung mit Parameter: bonus |
| T:groessen.indirekt#161 | groessen.indirekt / dreisatz | beide Größen direkt proportional in der Etappe indirekt/Dreisatz: in die Etappe unterscheiden verschieben |
| T:groessen.indirekt#32 | groessen.indirekt / erkennen | zwei richtige Optionen (falsch gewertet): neu schreiben |
| T:messen.prisma_zylinder#60 | messen.prisma_zylinder / prisma_oberflaeche | überladen (Gewicht und Preis als Köder): streichen |
| R:K9B-V068 | messen.kreisberechnung / umfang | überladen (Weg A und B): Weg B kürzen |
| T:stochastik.grundbegriffe#167 | stochastik.grundbegriffe / gegenereignis | dreimal würfeln (mehrstufig) ist Stoff von „darstellen“: verschieben |
| R:K9A-V120 | stochastik.grundbegriffe_teil2 / gegenereignis | (5/6)³ auf keiner Karte; in BB5 bewusst nicht aufgenommen: neu schreiben oder sperren |
| R:K9A-V113 | stochastik.grundbegriffe_teil2 / laplace | Additionssatz und Gegenereignis vor ihrer Etappe: in die Etappe Gegenereignis verschieben |
| X:8-schulfest:a | stochastik.grundbegriffe_teil2 / laplace | Legende G/N unerklärt und Farben ohne Bezug: Legende im Text ergänzen |
| #47, #49, #55, #58, #70; #51, #52, #74 | messen.koerper_darstellung/netz | Würfelnetz-Aufgaben in der Etappe „Netze von Prismen“: Die Regeln für Würfelnetze passen nicht in einen Satz und gehören nicht zum Lernziel der Etappe. Entscheidung Nutzer: alle acht sperren (eigene Etappe später); Vorratsnachweis an den Live-Zahlen (inhalte/plan/erklaerung-ergaenzungen/wuerfelnetze_lesen.sql). |
| BB6-59 (#150) | raum.pyramide_kegel_kugel/kegel_mantel | r aus dem Umfang (u = 2πr) und Pythagoras: Transfer-Aufgabe; die Kegel-Karte würde mit einem zweiten Satz überladen. Bleibt Stufe-3-Aufgabe. |

## Einzelkorrektur trotz Ergänzung (in ergänzten Etappen)

| Aufgabe | Etappe | Grund |
|---|---|---|
| T:messen.koerper_berechnung#63 | messen.koerper_berechnung / oberflaeche | Tipp verrät Option 0 und spricht vom Volumen (eigenes Thema): Tipp korrigieren |
| T:groessen.einheiten#94 | groessen.einheiten / masse | Option 2,08 kg verlangt die Kommaschreibweise (spätere Etappe): Option in diese Etappe verschieben bzw. ersetzen |
| T:groessen.einheiten#106 | groessen.einheiten / masse | Rechnen mit 2,75 kg verlangt die Kommaschreibweise (spätere Etappe): Aufgabe verschieben |
| R:K6-V194 | messen.koerper_berechnung / zusammengesetzt | überladen: Weg A, Weg B und „Ebene“ in einem Absatz – kürzen |
| R:A1-V01 | gleichungen.einfach / probe | überladen: fünf Lücken in einem Block – neu schreiben mit weniger Lücken |
| X:5-oase:b | groessen.einheiten / massstab | überladen: Koordinaten (−3 | 2) im Text, für die Antwort nicht gebraucht – streichen oder Grafik beilegen |
| T:messen.prisma_zylinder#18 | messen.prisma_zylinder / prisma_volumen | drittes Zeichen h_D, und der Tipp nennt Option 2 fast wörtlich: Text und Tipp korrigieren |
| T:gleichungen.formeln#2 | gleichungen.formeln / ein_schritt | schon berichtigt (BB5-03) |
| T:gleichungen.formeln#7 | gleichungen.formeln / ein_schritt | 1/b als Umstellungsziel geht über die Karte hinaus: in den Vorrat bonus |
| R:K9B-V079 | messen.kreisberechnung / sektor | schon ersetzt (B:BB3-60 sagt Kreisausschnitt) |
| T:messen.kreisberechnung#165 | messen.kreisberechnung / sektor | schon berichtigt (BB5-30) |
| T:stochastik.grundbegriffe#38 | stochastik.grundbegriffe / begriffe | Reihenfolge egal (Paare halbieren) – Stoff der Kombinatorik: in den Vorrat bonus oder sperren |
| T:funktionen.gebrochen#60 | funktionen.gebrochen / asymptoten | verlangt f(x) = 2 zu lösen (Stoff der Etappe Achsenpunkte): verschieben |
| T:funktionen.gebrochen#76 | funktionen.gebrochen / asymptoten | fragt die Nullstelle (Stoff der Etappe Achsenpunkte): verschieben |
| R:K9B-V071 | messen.kreisberechnung / flaeche | überladen (Weg A und B in einem Block): Weg B kürzen |
| T:gleichungen.lgs2#52 | gleichungen.lgs2 / grafisch | genaues Rechnen mit Bruch (Stoff von gleichsetzen): verschieben |
| T:groessen.indirekt#195 | groessen.indirekt / graph | kein Graph, Aufrunden auf ganze Reihen: in die Etappe Sachaufgaben verschieben |
| R:S3-V060 | groessen.indirekt / graph | überladen (über 100 Wörter, Zeichenauftrag): neu schreiben |
| T:groessen.indirekt#94 | groessen.indirekt / produkt | braucht b · b = 9 (Wurzel, auf keiner Karte): Zahlen so wählen, dass es ohne Wurzel geht |
| T:groessen.indirekt#245 | groessen.indirekt / unterscheiden | Kehrwert x → 1/y: zu schwer für eine Übung, in den Vorrat bonus |
| T:groessen.einheiten#103 (teilweise) | groessen.einheiten / masse | Ergebnis 4,5 g ist eine Dezimalzahl vor der Etappe Kommaschreibweise: Zahlen so wählen, dass eine ganze Zahl herauskommt |
| R:R14-V094 (teilweise) | messen.koerper_berechnung / zusammengesetzt | Weg jetzt erklärt, die Aufgabe bleibt sehr schwer: in den Vorrat bonus verschieben |
| R:S3-V023 (teilweise) | stochastik.kombinatorik / systematisch | zusätzlich überladen (Weg A, Weg B und Frage in einem Block): kürzen |
| T:messen.kreisberechnung#201 (teilweise) | messen.kreisberechnung / zusammengesetzt | Bild zeigt einen ganzen Kreis statt des Viertelkreises: Grafik berichtigen |
| T:messen.prisma_zylinder#23 (teilweise) | messen.prisma_zylinder / prisma_volumen | zusätzlich überladen: Beine und Gewicht streichen |
| T:gleichungen.formeln#5 (teilweise) | gleichungen.formeln / ein_schritt | Formel U = R · I (Physik) muss im Text stehen |
| T:gleichungen.formeln#15 (teilweise) | gleichungen.formeln / ein_schritt | Formel U = R · I (Physik) muss im Text stehen |
| T:gleichungen.formeln#27 (teilweise) | gleichungen.formeln / ein_schritt | Formel U = R · I (Physik) muss im Text stehen |
| T:gleichungen.formeln#23 (teilweise) | gleichungen.formeln / ein_schritt | Formel ρ = m : V muss im Text stehen |
