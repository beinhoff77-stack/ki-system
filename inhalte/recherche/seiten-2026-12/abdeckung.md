# Abdeckung unserer App gegenüber realmath.de und den amtlichen Tests (Stand 2026-12-01)

Gesichert = gelesen/ausgezählt; Einschätzung = meine Zuordnung. Nur lesend gearbeitet, nichts im Repo geändert.

## A. Was schon vorliegt (nicht neu gerechnet)

Prüfmaterial Realschule (gesichert, `inhalte/pruefmaterial/rs/`, Stand 22.11.2026; Quellen mit Abrufdatum in `quellen.md`, Kennzahlen in `auswertung.md`, je Aufgabe Thema/Etappe in `katalog.json` und `katalog.md`):
- 125 Arbeiten, 1389 Einzelaufgaben (`auswertung.md` §0). Davon amtlich: Jahrgangsstufentest 8 (prüft Stoff 7) 2007–2025, Grundwissentest 9 (prüft Stoff 8) 2017–2025, Grundwissentest 7 2024/2025.
- Zuordnung zu unseren Etappen, von mir aus `katalog.json` nachgezählt (Feld `luecke`): Jahrgangsstufentest 8, 522 Aufgaben (2007–2025): 14 ohne passende Etappe = **2,7 % Lücke, 97,3 % zugeordnet**. Grundwissentest 9, 400 Aufgaben: 11 Lücken = **2,8 %**. Nur LehrplanPLUS-Jahrgangsstufentests: 252 Aufgaben, 7 Lücken (3 %).
- Lücken laut `auswertung.md` §2: Mittelpunkt einer Strecke (13x), Seiten-Winkel-Beziehung im Dreieck (6x), Verschiebungen verketten/Vektoren addieren (4x), Graph quadratischer Term skizzieren (3x), Teilbarkeit begründen (3x), Würfelnetz (2x).
- Wichtiger als der Prozentwert (`auswertung.md` §3 und §5): Antwortformen. Unser Bestand kennt zahl, auswahl, luecken, markierung; Prüfungen haben zeichnen/konstruieren (9–18 % der Aufgaben), Begründen (4–13 %), Lösungsweg mit Teilpunkten. Der Flug-Test (je Etappe eine Aufgabe) bildet Zeit, Themenmix, Grundwissen (7–12 %) nicht ab.

Prüfmaterial Gymnasium (gesichert, `inhalte/pruefmaterial/gym/auswertung.md`, Stand 22.11.2026, 3. Runde):
- Kl. 5: 53 Arbeiten, 829 Aufgaben, davon 18 Realschul-Jahrgangsstufentests 6 (2005–2025, Kategorie B). Kl. 8: 73 Arbeiten, 854 Aufgaben, davon 20 BMT8, 18 BMT10-Auszüge, 12 Grundwissentests RS 9.
- Von mir nachgezählt (`katalog.json`, Feld `status`): die 18 RS-Jahrgangsstufentests 6 haben 372 Aufgaben, 345 zugeordnet (**92,7 %**), 24 Lücken (6,5 %), 3 ausserhalb. Lücken u. a.: Folgen ergänzen, Würfelnetz/Würfel kippen, Schrägbild vervollständigen (in `gym/auswertung.md` §3 als Vorrang genannt: Netze, Zahlenfolgen).
- `inhalte/recherche/tief-5-massstab-bayern.md`: BMT8-Aufgaben; nur 35 % der Bewertungseinheiten lassen sich mit unseren Grundregeln allein lösen, 16 % mit Übertragungsschritt, 49 % keiner Regel zuordenbar (Begründen 19, Geometrie/Konstruieren 14, Daten lesen 11, Sachaufgaben-Ansatz 5). Das ist eine andere Frage als Themenabdeckung.

realmath: **keine frühere Auswertung im Repo gefunden.** `grep -i realmath` trifft nur `inhalte/recherche/sucher-a-deutsch.md` (Zeilen 29 und 164: Suchtreffer ohne verwertbare Detailseiten). Die vom Auftraggeber genannten Erwähnungen in `inhalte/themen/geometrie.konstruktion.json` und `inhalte/postfach/schwer-kl5/7/10.md` habe ich nicht gefunden (kein Treffer; ggf. andere Schreibweise oder andere Datei).

## B. Antwort auf die Nutzerfrage für die Tests

Für die amtlichen Tests ist sie durch die vorhandene Auswertung beantwortet und wird hier nicht neu gerechnet: etwa 93–97 % der Testaufgaben haben eine passende Etappe, die Lücken sind Mittelpunkt/Vektorkette/Seiten-Winkel (7./8. Stufe RS), Netze und Folgen (Kl. 5/6). Grössere Lücke: Antwortform (Zeichnen, Begründen), nicht Thema.

Neuere Jahrgänge, die noch nicht im Katalog stehen (neu, von mir gelesen, 01.12.2026, per WebFetch; Aufgabentexte nicht abgeschrieben):

**Jahrgangsstufentest 6 RS 2026** (`.../Mathematik/2026/2026_JT_Mathematik_6_Angabe.pdf`): 45 Minuten, 21 Punkte, 18 Aufgaben, Hilfsmittel nicht angegeben (wie im Katalog: keine). Auswertung 2026 (lesbar): 35.099 Teilnehmende, Notenschnitt 3,31, niedrigste Lösungsquote bei Flächeneinheiten umwandeln (8 %). Auswertung ordnet Aufgaben den Leitideen L1–L5 und Kompetenzen K1–K6 zu.
Themen je Aufgabe (Punkte) und Einstufung gegen unsere Etappen (Einschätzung, nach Stichwort):

| Nr. | Thema | P. | Einstufung |
|---|---|---|---|
| 1 | schriftliches Rechnen | 2 | abgedeckt (zahlen.rechengesetze) |
| 2 | Grundrechenarten | 2 | abgedeckt |
| 3 | Ziffern bilden, ungerade Zahlen | 1 | abgedeckt (zahlen.natuerlich, zahlen.teilbarkeit) |
| 4 | Mengen schätzen | 1 | teilweise (Größen schätzen vorhanden, Mengen nicht) |
| 5 | Runden auf Tausender | 1 | abgedeckt |
| 6 | Teilbarkeit durch 3 | 1 | abgedeckt |
| 7 | Zahlenstrahl und Null | 1 | abgedeckt |
| 8 | Temperaturdifferenz | 1 | abgedeckt (zahlen.ganz) |
| 9 | Winkel an sich schneidenden Geraden | 1 | abgedeckt (geometrie.winkel) |
| 10 | Winkel zeichnen | 1 | teilweise (Zeichnen nicht prüfbar) |
| 11 | Koordinaten im Rechteck | 1 | abgedeckt |
| 12 | Maßstab und Strecke | 1 | abgedeckt |
| 13 | Quadernetz ergänzen | 1 | teilweise (Netze nur als Auswahl; bekannte Lücke) |
| 14 | Größen schätzen | 1 | abgedeckt |
| 15 | Längen in Sachaufgaben | 1 | abgedeckt |
| 16 | Fläche und Umfang Rechteck | 1 | abgedeckt |
| 17 | Flächeneinheiten umwandeln | 1 | abgedeckt |
| 18 | Säulendiagramm | 2 | abgedeckt (daten.darstellen) |

Ergebnis: 15 von 18 Aufgaben (18 von 21 Punkten) thematisch abgedeckt = **86 % der Punkte**, alle 18 mindestens teilweise (**0 % ohne Thema**). Die 3 teilweisen Aufgaben (3 Punkte) scheitern an der Antwortform (zeichnen, Netz, Mengen schätzen).

**Jahrgangsstufentest 8 WPFG I 2026** (`.../2026/2026_JT_Mathematik_8I_Angabe.pdf`): 45 Minuten, 21 Punkte laut Kopf, 19 Aufgaben (1 und 3 mit zwei Teilen), Hilfsmittel nicht angegeben. Meine Einzelpunkte summieren sich auf 20, 1 Punkt Abweichung (Zusammenfassung des Werkzeugs; ungeklärt). Lösung und Auswertung 2026 nicht geöffnet.

| Nr. | Thema | Einstufung |
|---|---|---|
| 1 | Potenzrechnung (2 P.) | abgedeckt (terme.potenzgesetze_natuerlich, zahlen.potenzen_zehner) |
| 2 | Determinante maximieren | teilweise (Determinante ja, Optimierung nicht) |
| 3 | Winkelmaße im Dreieck (2 P.) | abgedeckt |
| 4 | Vektoren und Koordinaten | abgedeckt |
| 5 | Seitenlänge und Existenz | abgedeckt (konstruierbar? ja; Begründung nur Auswahl) |
| 6 | Winkel in Figuren | abgedeckt |
| 7 | Kongruenz | abgedeckt |
| 8 | Schrägbild Pyramide | teilweise (Zeichnen) |
| 9 | Festlegung von Ebenen | teilweise (unklar, ob Etappe in raum.schraegbilder trifft) |
| 10 | Schwerpunkt konstruieren | teilweise (Schwerpunkt vorhanden, Konstruieren nicht) |
| 11 | Tangentenkonstruktion | teilweise (Tangenten ja, Konstruktion nicht) |
| 12 | Terme vereinfachen | abgedeckt |
| 13 | Ungleichungen | abgedeckt |
| 14 | Fehleranalyse | abgedeckt (Fehler-finden-Etappen) |
| 15 | Gleichung aufstellen | abgedeckt |
| 16 | Prozentrechnung | abgedeckt |
| 17 | Zinssatz | abgedeckt |
| 18 | Indirekte Proportionalität | abgedeckt |
| 19 | Statistische Kenngrößen | abgedeckt |

Ergebnis: 14 von 19 Aufgaben abgedeckt, 5 teilweise (Konstruktion/Zeichnen/Optimierung), keine ohne Thema: **ca. 75 % vollständig, 100 % thematisch vorhanden**. Passt zum bekannten Befund (Form statt Thema). Mittelpunkt einer Strecke (bekannte Lücke) kommt 2026 nicht als eigener Eintrag vor, ist aber bis 2025 häufig.
Jahrgangsstufentest 8 II/III 2026 sowie Lösungen/Auswertung 8: nicht gelesen.
Einschränkung: Einstufung nur nach Themenstichwort aus der Werkzeug-Zusammenfassung des PDF, nicht nach Aufgabentext.

## C. realmath: Abdeckung je Klasse (neu)

Methode: Klassenseiten newmath5.php bis newmath10.php je einmal gelesen (WebFetch gibt Zusammenfassungen; Listen bei K7–K10 vollständig ausgegeben, K5/K6 nur auf Themenblock-Ebene mit Zählung, ohne Nachlesen mit offset). Die ca. 3000 Einzelübungen wurden zu **231 Lerninhalten** gebündelt (ein Inhalt = eine abgrenzbare Fähigkeit; Übungsvarianten, Level, Memory-Spiele, reine Erklär-/Herleitungsseiten und die Abschlussprüfungsseiten K10 zählen nicht mit). Klassenzuordnung = Klassenseite von realmath, nicht unser Lehrplan (Seite verlinkt quer durch Klassen). Eingestuft nach Titel gegen unsere 675 Etappen (`inhalte/themen/*.json`, Etappentitel) und `themenliste.json`; Übungsinhalt auf realmath nur teils gelesen.
Status: abgedeckt = passende Etappe vorhanden; teilweise = Thema da, Teil oder Antwortform fehlt (Zeichnen, Konstruieren, Beweisen); fehlt = keine Etappe.

| Klasse | Inhalte | abgedeckt | teilweise | fehlt | abgedeckt % | abgedeckt+teilweise % |
|---|---|---|---|---|---|---|
| 5 | 37 | 33 | 3 | 1 | 89 % | 97 % |
| 6 | 44 | 41 | 2 | 1 | 93 % | 98 % |
| 7 | 34 | 27 | 5 | 2 | 79 % | 94 % |
| 8 | 34 | 29 | 4 | 1 | 85 % | 97 % |
| 9 | 54 | 45 | 5 | 4 | 83 % | 93 % |
| 10 | 28 | 25 | 1 | 2 | 89 % | 93 % |
| **gesamt** | **231** | **200** | **20** | **11** | **87 %** | **95 %** |

Unsicherheit: Bündelung ist meine; bei 20 teilweise/11 fehlt ist die Einstufung sicherer als bei "abgedeckt" (dort habe ich Titel verglichen, nicht Tiefe/Zahlenräume). Realistisch +-5 Prozentpunkte. Pflicht-Einschätzung "sicher" nur, wo die ISB-Tests es belegen (Mittelpunkt, Seiten-Winkel); sonst wahrscheinlich/eher Zusatz/unklar, ohne den LehrplanPLUS selbst geöffnet zu haben.

### Alle fehlenden und teilweisen Inhalte

| Kl. | Inhalt | Status | Was bei uns vorhanden / fehlt | Pflicht Lehrplan RS/Gym Bayern? |
|---|---|---|---|---|
| 5 | Zahlenfolgen (Muster fortsetzen) | fehlt | funktionen.folgen hat keine Klasse für Gym/RS, nur IB; in ISB-Test Jgst. 6 mehrfach als Lücke geführt (gym/auswertung.md §3) | wahrscheinlich |
| 5 | Punkte, Geraden, Mengen (Grundbegriffe) | teilweise | Punkte/Geraden ja (geometrie.grundbegriffe); Mengenbegriffe nur IB (mengen.grundbegriffe) | eher Zusatz |
| 5 | Geraden mit Geodreieck (senkrecht/parallel zeichnen) | teilweise | Thema parallel/senkrecht vorhanden; Zeichnen mit Werkzeug nicht prüfbar | wahrscheinlich (Zeichnen in JT6 2026, Aufg. 10) |
| 5 | Winkel: Arten, messen, zeichnen | teilweise | Winkelarten ja; Messen/Zeichnen nicht | wahrscheinlich (JT6 2026 Aufg. 10) |
| 6 | Gleichungen mit Brüchen | teilweise | gleichungen.einfach ohne Brüche; gleichungen.bruch erst Kl. 8 | unklar |
| 6 | Promille | fehlt | kein Thema, keine Etappe | eher Zusatz |
| 6 | Achsenspiegelung: Anwendungen (Billard) | teilweise | Sachanwendung/Reflexion fehlt | eher Zusatz |
| 7 | Mittelpunkt einer Strecke | fehlt | fehlt, in rs/auswertung.md §2 als Etappen-Lücke (13x in ISB-Tests) mit Vorschlag | sicher (ISB-Tests 13x) |
| 7 | Monats- und Tageszinsen | teilweise | Monate/Bruchteile des Jahres ja; Tage nicht | unklar |
| 7 | Dreieck: Seiten-Winkel-Beziehung | teilweise | fehlt als Etappe (6x in ISB-Tests, rs/auswertung.md §2) | sicher (ISB-Tests 6x) |
| 7 | Besondere Linien im Dreieck (Höhe, Seitenhalbierende) | teilweise | Um-/Inkreis, Schwerpunkt vorhanden; Höhen/Seitenhalbierende nicht eigen | wahrscheinlich |
| 7 | Kongruenzbeweise | teilweise | Satz/Kehrsatz ja; Beweis schreiben nicht prüfbar | wahrscheinlich |
| 7 | Randwinkelsatz | fehlt | kein Etappe | eher Zusatz |
| 7 | Schrägbilder zeichnen (Quader, Pyramide) | teilweise | Thema/Längen ja; Zeichnen nicht prüfbar | wahrscheinlich (JT8 2025 Aufg. 12a) |
| 8 | Betragsfunktion | teilweise | funktionen.betrag nur IB | eher Zusatz |
| 8 | Gleichungen mit Betrag | teilweise | nur in IB-Thema Betragsfunktion | eher Zusatz |
| 8 | Schrägbilder zeichnen | teilweise | Zeichnen nicht prüfbar | wahrscheinlich |
| 8 | Sehnenviereck | fehlt | kein Etappe | unklar |
| 8 | Geometrische Beweise (Vierecke) | teilweise | Begründen nur als Auswahl | wahrscheinlich |
| 9 | Distributivgesetz und Binome mit Wurzeln | teilweise | Binome mit Wurzeln nicht eigen | wahrscheinlich |
| 9 | Parabel zeichnen | teilweise | Verlauf/Scheitel ja; Zeichnen nicht prüfbar | wahrscheinlich |
| 9 | Parabel als Ortslinie | fehlt | kein Etappe | eher Zusatz |
| 9 | LGS: Determinantenverfahren | fehlt | kein Etappe | eher Zusatz |
| 9 | Tangenten an Parabel | fehlt | kein Etappe | eher Zusatz |
| 9 | Ähnlichkeitssätze für Dreiecke | teilweise | Ähnliche Figuren ja; Sätze SSS/SWS nicht eigen | wahrscheinlich (Gym 9) |
| 9 | Höhensatz, Kathetensatz | fehlt | kein Etappe | unklar |
| 9 | Flächeninhalte vergleichen (gleich/verschieden) | teilweise | Vergleichen vorhanden; Mischaufgaben nicht | eher Zusatz |
| 9 | Doppelkegel | teilweise | Rotationskörper/Axialschnitte vorhanden, Doppelkegel nicht | eher Zusatz |
| 10 | Polarkoordinaten | fehlt | kein Thema | eher Zusatz |
| 10 | Tangensfunktion | teilweise | funktionen.trig nur sin/cos | unklar |
| 10 | Orthogonale Affinität | fehlt | kein Thema | unklar |

### Umgekehrt: bei uns, bei realmath nicht gefunden
Kombinatorik/Zählprinzip, Mengen/Venn (nur IB), Verhältnisse und Raten, bedingte Wahrscheinlichkeit, Vierfeldertafel, Standardabweichung, Normalverteilung, zweidimensionale Daten, Stichproben, Simulation (nur Monte-Carlo-π dort), Graphentheorie, Optimierung, Logik, Folgen/Reihen (nur K5-Folgen dort), Umkehrfunktionen, Graphentransformation, Funktionsscharen höherer Art, LGS 3x3, Polynomgleichungen, ganzrationale Funktionen, Exponentialgleichungen (nur Nullstelle), trigonometrische Gleichungen, Formeln umstellen, Schranken/Genauigkeit, Wachstum IB-Themen. Dazu Fehlerfinden/Aussagen prüfen als Etappenform (bei realmath nur vereinzelt). Titelabgleich, nicht geprüft, ob Teilaspekte doch dort stehen.

## D. Vollständige Einstufungen (Anhang)

### Klasse 5 (realmath 5. Klasse): alle Einstufungen

| Inhalt | Status | Unsere Etappen / was fehlt |
|---|---|---|
| Zahlenstrahl ablesen/einordnen | abgedeckt | zahlen.natuerlich: Zahlenstrahl ablesen, Zahl am Zahlenstrahl finden |
| Große Zahlen lesen/schreiben | abgedeckt | zahlen.natuerlich |
| Runden natürlicher Zahlen | abgedeckt | zahlen.natuerlich: Runden, Runden mit der 9 |
| Römische Zahlen | abgedeckt | zahlen.natuerlich: Römische Zahlen schreiben |
| Dualzahlen | abgedeckt | zahlen.natuerlich: Zahlen im Zweiersystem (nur 1 Etappe, Tiefe ungeprüft) |
| Säulendiagramme lesen/zeichnen | abgedeckt | daten.darstellen |
| Zahlenfolgen (Muster fortsetzen) | fehlt | funktionen.folgen hat keine Klasse für Gym/RS, nur IB; in ISB-Test Jgst. 6 mehrfach als Lücke geführt (gym/auswertung.md §3) |
| Potenzbegriff, Quadratzahlen | abgedeckt | zahlen.potenzen_basis |
| Addieren und Subtrahieren (schriftlich/im Kopf) | abgedeckt | zahlen.ganz: schriftlich add./subtr.; zahlen.rechengesetze |
| Multiplizieren, Einmaleins | abgedeckt | zahlen.rechengesetze: Kopfrechnen, schriftlich mal |
| Dividieren | abgedeckt | zahlen.rechengesetze: schriftlich teilen |
| Grundrechenarten/Kopfrechnen gemischt | abgedeckt | zahlen.rechengesetze: Punkt vor Strich, geschickt rechnen |
| Teiler und Vielfache | abgedeckt | zahlen.teilbarkeit |
| Teilbarkeitsregeln | abgedeckt | zahlen.teilbarkeit: 2,5,10,3,9 |
| Primzahlen | abgedeckt | zahlen.teilbarkeit: Primzahlen, Zerlegung |
| ggT und kgV | abgedeckt | bruch.brueche: ggT, kgV (Kl. 6 bei uns) |
| Rechnen mit Geld | abgedeckt | groessen.einheiten: Kommaschreibweise, Mit Größen rechnen |
| Zeit | abgedeckt | groessen.einheiten: Mit Zeit rechnen |
| Längen | abgedeckt | groessen.einheiten |
| Masse | abgedeckt | groessen.einheiten |
| Dreisatz anschaulich | abgedeckt | groessen.proportional |
| Punkte, Geraden, Mengen (Grundbegriffe) | teilweise | Punkte/Geraden ja (geometrie.grundbegriffe); Mengenbegriffe nur IB (mengen.grundbegriffe) |
| Geraden mit Geodreieck (senkrecht/parallel zeichnen) | teilweise | Thema parallel/senkrecht vorhanden; Zeichnen mit Werkzeug nicht prüfbar |
| Punkte im Koordinatensystem | abgedeckt | geometrie.grundbegriffe |
| Winkel: Arten, messen, zeichnen | teilweise | Winkelarten ja; Messen/Zeichnen nicht |
| Neben- und Scheitelwinkel | abgedeckt | geometrie.winkel: Geradenkreuzung |
| Figuren: Kreise, Würfel | abgedeckt | geometrie.grundbegriffe |
| Ganze Zahlen: Grundvorstellung, Gegenzahl | abgedeckt | zahlen.ganz |
| Ganze Zahlen: Zahlengerade, Ordnung | abgedeckt | zahlen.ganz |
| Ganze Zahlen: Anwendungen (Temperatur) | abgedeckt | zahlen.ganz: Alltag |
| Ganze Zahlen addieren/subtrahieren | abgedeckt | zahlen.ganz |
| Ganze Zahlen multiplizieren/dividieren | abgedeckt | zahlen.rechengesetze |
| Gemischte Aufgaben/Rechenbaum | abgedeckt | zahlen.rechengesetze: Terme lesen und aufstellen |
| Umfang und Fläche Rechteck | abgedeckt | messen.flaechen |
| Flächeneinheiten umwandeln | abgedeckt | messen.flaechen |
| Quadrat: Umfang, Fläche | abgedeckt | messen.flaechen |
| Eigenschaften Quadrat/besondere Vierecke | abgedeckt | geometrie.grundbegriffe: Besondere Vierecke |

### Klasse 6 (realmath 6. Klasse): alle Einstufungen

| Inhalt | Status | Unsere Etappen / was fehlt |
|---|---|---|
| Bruchteile von Zahlen und Größen | abgedeckt | bruch.brueche |
| Das Ganze bestimmen | abgedeckt | bruch.brueche |
| Anteil/Ganzes oder Bruchteil | abgedeckt | bruch.brueche: Welcher Anteil |
| Gemischte Zahl, unechter Bruch, Bruchart | abgedeckt | bruch.brueche |
| Brüche erweitern | abgedeckt | bruch.brueche |
| Brüche kürzen | abgedeckt | bruch.brueche |
| Wertgleiche Brüche | abgedeckt | bruch.brueche, Verhältnisse |
| Brüche ordnen/vergleichen | abgedeckt | bruch.brueche: vergleichen, Zahlenstrahl |
| Brüche addieren | abgedeckt | bruch.rechnen |
| Brüche subtrahieren | abgedeckt | bruch.rechnen |
| Brüche multiplizieren | abgedeckt | bruch.rechnen |
| Brüche dividieren | abgedeckt | bruch.rechnen |
| Grundrechenarten mit Brüchen gemischt | abgedeckt | bruch.rechnen: Gemischte Rechnungen |
| Dezimalzahlen: Stellenwerte | abgedeckt | bruch.dezimal |
| Bruch und Dezimalbruch umwandeln | abgedeckt | bruch.dezimal |
| Periodische Dezimalbrüche | abgedeckt | bruch.dezimal |
| Dezimalzahlen ordnen | abgedeckt | bruch.dezimal |
| Dezimalzahlen runden | abgedeckt | bruch.dezimal |
| Dezimalzahlen addieren/subtrahieren | abgedeckt | bruch.rechnen |
| Dezimalzahlen multiplizieren/dividieren | abgedeckt | bruch.rechnen |
| Dezimalrechnung anwenden (Sachaufgaben) | abgedeckt | bruch.rechnen: Sachaufgaben |
| Rationale Zahlen: Zahlengerade, Ordnung | abgedeckt | bruch.brueche: Brüche als Zahlen, auch negativ |
| Rationale Zahlen rechnen | abgedeckt | bruch.rechnen: mit Vorzeichen |
| Terme und Termwerte | abgedeckt | terme.aufstellen |
| Erste Gleichungen | abgedeckt | gleichungen.einfach |
| Gleichungen mit Brüchen | teilweise | gleichungen.einfach ohne Brüche; gleichungen.bruch erst Kl. 8 |
| Gleichungen: Kompetenztests/Textaufgaben | abgedeckt | gleichungen.einfach: Textaufgaben |
| Direkte Proportionalität | abgedeckt | groessen.proportional |
| Prozent und Bruch | abgedeckt | bruch.prozent; bruch.dezimal Merkwerte |
| Prozent anschaulich | abgedeckt | bruch.prozent: Was bedeutet Prozent |
| Prozentrechnung (Wert, Satz, Grundwert, Formeln) | abgedeckt | bruch.prozent |
| Prozent: Diagramme (Kreisdiagramm) | abgedeckt | daten.darstellen: Kreisdiagramme |
| Promille | fehlt | kein Thema, keine Etappe |
| Quader: Volumen | abgedeckt | messen.volumen |
| Quader: Oberfläche | abgedeckt | messen.koerper_berechnung |
| Volumeneinheiten umrechnen | abgedeckt | messen.volumen |
| Quader: Anwendungen | abgedeckt | messen.volumen: Füllhöhe, zusammengesetzte Körper |
| Achsenspiegelung: Grundaufgaben/im Koordinatensystem | abgedeckt | abbildungen.kongruenz: An einer Achse spiegeln |
| Fundamentalkonstruktionen (Mittelsenkrechte, Winkelhalbierende) | abgedeckt | abbildungen.kongruenz (Konzept; Zeichnen nicht prüfbar) |
| Eigenschaften der Achsenspiegelung | abgedeckt | abbildungen.kongruenz: Was bleibt gleich |
| Achsensymmetrie | abgedeckt | abbildungen.kongruenz: Symmetrische Figuren |
| Achsenspiegelung: Anwendungen (Billard) | teilweise | Sachanwendung/Reflexion fehlt |
| Grundwissen: Maßstab | abgedeckt | groessen.einheiten: Maßstab |
| Grundwissen: große Zahlen | abgedeckt | zahlen.natuerlich |

### Klasse 7 (realmath 7. Klasse): alle Einstufungen

| Inhalt | Status | Unsere Etappen / was fehlt |
|---|---|---|
| Potenzbegriff, Potenzgesetze (mal, geteilt, Potenz von Potenz) | abgedeckt | terme.potenzgesetze_natuerlich |
| Zehnerpotenzen | abgedeckt | zahlen.potenzen_zehner |
| Potenzen mit Brüchen/Basis und Exponent | abgedeckt | bruch.rechnen: Potenzen von Brüchen |
| Parallelverschiebung (Abbildung) | abgedeckt | abbildungen.kongruenz: Figuren verschieben |
| Vektorbegriff, ablesen, zeichnen | abgedeckt | abbildungen.vektoren; kongruenz: Vektoren in Koordinaten |
| Gegenvektor, Vektoren addieren, Rechengesetze | abgedeckt | abbildungen.vektoren: Vektoren addieren (Rechengesetze nur teilweise) |
| Mittelpunkt einer Strecke | fehlt | fehlt, in rs/auswertung.md §2 als Etappen-Lücke (13x in ISB-Tests) mit Vorschlag |
| Parallelogramm: vierten Punkt berechnen | abgedeckt | abbildungen.vektoren: Punkte mit Vektoren berechnen |
| Winkel an Parallelen | abgedeckt | geometrie.winkelsaetze |
| Winkelsumme Dreieck/Viereck, Außenwinkel | abgedeckt | geometrie.winkelsaetze |
| Terme zusammenfassen/ergänzen | abgedeckt | terme.umformen |
| Produktterme | abgedeckt | terme.umformen: Produkte vereinfachen |
| Termwerte, Texte in Terme | abgedeckt | terme.aufstellen |
| Gleichungen: Fehler finden, Lösungsweg, Mauer | abgedeckt | gleichungen.linear |
| Intervalle | abgedeckt | zahlen.intervalle |
| Ungleichungen | abgedeckt | gleichungen.ungleichungen |
| Indirekte Proportionalität | abgedeckt | groessen.indirekt |
| Wachstumsfaktor | abgedeckt | bruch.prozent_grundwert |
| Prozent: Anwendungsaufgaben | abgedeckt | bruch.prozent_grundwert |
| Zinsrechnung: Grundbegriffe, Formel | abgedeckt | finanzen.zinsen |
| Monats- und Tageszinsen | teilweise | Monate/Bruchteile des Jahres ja; Tage nicht |
| Statistische Kenngrößen, Notendurchschnitt | abgedeckt | daten.kennwerte |
| Dreieck: Seiten-Winkel-Beziehung | teilweise | fehlt als Etappe (6x in ISB-Tests, rs/auswertung.md §2) |
| Besondere Linien im Dreieck (Höhe, Seitenhalbierende) | teilweise | Um-/Inkreis, Schwerpunkt vorhanden; Höhen/Seitenhalbierende nicht eigen |
| Kongruenzsätze, Konstruktion | abgedeckt | geometrie.konstruktion |
| Besondere Dreiecke konstruieren | abgedeckt | geometrie.konstruktion: Gleichschenklige |
| Kongruenzbeweise | teilweise | Satz/Kehrsatz ja; Beweis schreiben nicht prüfbar |
| Geometrische Orte (Kreis, Mittelsenkrechte, Streifen, Winkelhalbierende) | abgedeckt | geometrie.ortslinien |
| Inkreis und Umkreis | abgedeckt | geometrie.kreis |
| Thaleskreis | abgedeckt | geometrie.kreis |
| Randwinkelsatz | fehlt | kein Etappe |
| Tangentenkonstruktion | abgedeckt | geometrie.kreis: Tangenten und Berührradius |
| Raumgeometrie: senkrecht/parallel in Prismen | abgedeckt | raum.schraegbilder: parallel/schneidend/windschief |
| Schrägbilder zeichnen (Quader, Pyramide) | teilweise | Thema/Längen ja; Zeichnen nicht prüfbar |

### Klasse 8 (realmath 8. Klasse): alle Einstufungen

| Inhalt | Status | Unsere Etappen / was fehlt |
|---|---|---|
| Summenterme zusammenfassen | abgedeckt | terme.umformen |
| Distributivgesetz, Ausmultiplizieren | abgedeckt | terme.umformen |
| Summenterme multiplizieren | abgedeckt | terme.umformen: Summe mal Summe |
| Geometrische Termanwendungen | abgedeckt | terme.aufstellen: Sachsituationen |
| Binomische Formeln | abgedeckt | terme.umformen |
| Extremwerte: Wertetabelle, ablesen, Terme finden | abgedeckt | terme.quadratische_extreme (nur RS 8 in Themenliste) |
| Quadratische Ergänzung | abgedeckt | terme.quadratische_extreme |
| Extremwert-Anwendungen | abgedeckt | terme.quadratische_extreme: Optimierungsaufgaben |
| Lineare Funktion: Steigung, Ursprungsgerade | abgedeckt | funktionen.linear |
| Geraden zeichnen, ablesen, berechnen | abgedeckt | funktionen.linear |
| Abhängigkeiten, Anwendungen (Füllgraphen) | abgedeckt | funktionen.linear: Sachzusammenhang; funktionen.grundbegriffe |
| Geradenbüschel, Parallelenschar | abgedeckt | funktionen.scharen (RS 8) |
| Lineare Ungleichungen am Graphen | abgedeckt | gleichungen.ungleichungen: am Graphen |
| Betragsfunktion | teilweise | funktionen.betrag nur IB |
| Gleichungen (Klammern, beide Seiten) | abgedeckt | gleichungen.linear |
| Gleichungen mit Betrag | teilweise | nur in IB-Thema Betragsfunktion |
| Raumgeometrie: Prismen senkrecht/parallel | abgedeckt | raum.schraegbilder |
| Schrägbilder zeichnen | teilweise | Zeichnen nicht prüfbar |
| 3D-Koordinaten | abgedeckt | raum.schraegbilder: Punkte im Raum |
| Drehung (Abbildung) | abgedeckt | abbildungen.kongruenz: Um einen Punkt drehen |
| Drehung von Vektoren | abgedeckt | abbildungen.kongruenz: Vektoren um 90°/180° drehen |
| Punktspiegelung/Drehung 180° | abgedeckt | abbildungen.kongruenz |
| Häufigkeiten | abgedeckt | daten.darstellen; stochastik.grundbegriffe |
| Boxplot | abgedeckt | daten.boxplot |
| Laplace einstufig | abgedeckt | stochastik.grundbegriffe |
| Bruchterme: Definitionsmenge | abgedeckt | terme.bruchterme |
| Bruchterme addieren/subtrahieren | abgedeckt | terme.bruchterme |
| Bruchterme multiplizieren/dividieren | abgedeckt | terme.bruchterme |
| Bruchgleichungen | abgedeckt | gleichungen.bruch |
| Hyperbeln (Graphen, verschoben) | abgedeckt | funktionen.gebrochen (nur Gym 8) |
| Besondere Vierecke | abgedeckt | geometrie.grundbegriffe/geometrie.konstruktion |
| Achsensymmetrische Vierecke | abgedeckt | abbildungen.kongruenz: Symmetrische Vierecke ordnen |
| Sehnenviereck | fehlt | kein Etappe |
| Geometrische Beweise (Vierecke) | teilweise | Begründen nur als Auswahl |

### Klasse 9 (realmath 9. Klasse): alle Einstufungen

| Inhalt | Status | Unsere Etappen / was fehlt |
|---|---|---|
| Quadratwurzel, Radizieren | abgedeckt | zahlen.wurzeln_basis |
| Irrationale Zahlen | abgedeckt | zahlen.reell |
| Definitionsmenge von Wurzeltermen | abgedeckt | gleichungen.wurzel: Wann ist die Wurzel definiert? |
| Wurzeln berechnen, Radikand ermitteln | abgedeckt | zahlen.wurzeln_basis |
| Wurzeln multiplizieren/dividieren | abgedeckt | zahlen.reell |
| Wurzelterme addieren/subtrahieren | abgedeckt | zahlen.reell: Wurzelterme zusammenfassen |
| Distributivgesetz und Binome mit Wurzeln | teilweise | Binome mit Wurzeln nicht eigen |
| Teilweise Radizieren | abgedeckt | zahlen.reell |
| Wurzelterme ordnen | abgedeckt | zahlen.reell: eingrenzen |
| Nenner rational machen | abgedeckt | zahlen.reell |
| Parabel verschieben/Scheitelform | abgedeckt | funktionen.quadratisch |
| Parabel spiegeln | abgedeckt | funktionen.quadratisch |
| Scheitel per quadratischer Ergänzung / pq-Scheitelformel | abgedeckt | terme.quadratische_extreme; funktionen.quadratisch |
| Parabel zeichnen | teilweise | Verlauf/Scheitel ja; Zeichnen nicht prüfbar |
| Punkte/Parameter berechnen (Parabel) | abgedeckt | funktionen.quadratisch: Funktionsterm bestimmen |
| Allgemeine Parabel (Parameter a) | abgedeckt | funktionen.quadratisch |
| Anwendung Parabel (Basketball, Extremwert) | abgedeckt | funktionen.quadratisch: Extremwertprobleme |
| Parabel als Ortslinie | fehlt | kein Etappe |
| Wurzelfunktion, Definitions-/Wertemenge | abgedeckt | funktionen.potenz: Wurzelfunktionen |
| Quadratische Gleichungen (rein, gemischt) | abgedeckt | gleichungen.quadratisch; gleichungen.reinquadratisch |
| pq- und abc-Formel | abgedeckt | gleichungen.quadratisch: Lösungsformel |
| Wurzelgleichungen | abgedeckt | gleichungen.wurzel |
| LGS: graphisch, Gleich-/Einsetzen/Addition | abgedeckt | gleichungen.lgs2 |
| LGS: Anzahl der Lösungen | abgedeckt | gleichungen.lgs2 |
| LGS: Determinantenverfahren | fehlt | kein Etappe |
| Parabel und Gerade schneiden, zwei Parabeln | abgedeckt | funktionen.quadratisch: Schnittpunkte |
| Tangenten an Parabel | fehlt | kein Etappe |
| Zentrische Streckung | abgedeckt | abbildungen.aehnlichkeit |
| Strahlensätze (k>0, k<0) | abgedeckt | abbildungen.aehnlichkeit |
| Streckung mit Vektoren | abgedeckt | abbildungen.aehnlichkeit: Strecken mit Vektoren rechnen |
| Bildgerade, Bildparabel | abgedeckt | abbildungen.aehnlichkeit |
| Ähnlichkeitssätze für Dreiecke | teilweise | Ähnliche Figuren ja; Sätze SSS/SWS nicht eigen |
| Höhensatz, Kathetensatz | fehlt | kein Etappe |
| Pythagoras in Figuren | abgedeckt | trigo.pythagoras |
| Pythagoras in Pyramide/Quader | abgedeckt | trigo.pythagoras: Längen im Raum |
| Streckenlänge aus Vektor/Formel | abgedeckt | trigo.pythagoras: Abstand im Koordinatensystem |
| Dreiecksfläche | abgedeckt | messen.flaechen_vielecke |
| Parallelogramm, Drachen, Trapez: Fläche | abgedeckt | messen.flaechen_vielecke |
| Flächen mit Determinante | abgedeckt | abbildungen.determinanten2 (nur RS 7) |
| Flächeninhalte vergleichen (gleich/verschieden) | teilweise | Vergleichen vorhanden; Mischaufgaben nicht |
| Zusammengesetzte Flächen, Grundstücke | abgedeckt | messen.flaechen_vielecke |
| Kreisfläche, Umfang | abgedeckt | messen.kreisberechnung |
| Restflächen | abgedeckt | messen.kreisberechnung; messen.flaechen |
| π-Näherung (Monte-Carlo) | abgedeckt | stochastik.simulation: Monte-Carlo |
| Kreisring | abgedeckt | messen.kreisberechnung |
| Kreisbogen, Kreissektor | abgedeckt | messen.kreisberechnung |
| Prisma: Volumen/Oberfläche | abgedeckt | messen.prisma_zylinder |
| Pyramide | abgedeckt | raum.pyramide_kegel_kugel |
| Zylinder | abgedeckt | messen.prisma_zylinder |
| Kegel | abgedeckt | raum.pyramide_kegel_kugel |
| Doppelkegel | teilweise | Rotationskörper/Axialschnitte vorhanden, Doppelkegel nicht |
| Wahrscheinlichkeit: Kugeln, Würfel, Glücksrad | abgedeckt | stochastik.grundbegriffe |
| Pfadregeln, Baumdiagramm | abgedeckt | stochastik.mehrstufig; stochastik.verknuepft |
| Schwerpunkt Dreieck | abgedeckt | abbildungen.aehnlichkeit: Schwerpunkt eines Dreiecks |

### Klasse 10 (realmath 10. Klasse): alle Einstufungen

| Inhalt | Status | Unsere Etappen / was fehlt |
|---|---|---|
| Potenzfunktion a·x^n | abgedeckt | funktionen.potenz |
| Potenzfunktion negative Exponenten | abgedeckt | funktionen.potenz: x^-n |
| Rationale Exponenten, n-te Wurzeln | abgedeckt | zahlen.rationale_exponenten |
| Verschobene Potenzgraphen | abgedeckt | funktionen.transformation (RS 9) |
| Definitions-/Wertemenge Potenzfunktion | abgedeckt | funktionen.potenz: Verlauf |
| Exponentialfunktion (a^x, k·a^x) | abgedeckt | funktionen.exponential_log |
| Exponentialfunktion: Graphen, Funktionswerte, Nullstelle | abgedeckt | funktionen.exponential_log; gleichungen.exponential |
| Zinseszins | abgedeckt | finanzen.zinseszins |
| Zerfall/Abklingen | abgedeckt | funktionen.exponential_log; gleichungen.exponential |
| Logarithmus: Definition | abgedeckt | gleichungen.exponential |
| Logarithmusgesetze | abgedeckt | gleichungen.exponential: Potenzregel (3 Gesetze nur teilweise) |
| Logarithmusfunktion | abgedeckt | funktionen.exponential_log; funktionen.umkehr |
| sin, cos, tan: Werte/Einheitskreis | abgedeckt | trigo.allgemein; funktionen.trig |
| Winkelmaße aus sin/cos/tan | abgedeckt | trigo.rechtwinklig: Winkel berechnen |
| Tangens und Steigung, Schnittwinkel | abgedeckt | trigo.rechtwinklig: Schnittwinkel |
| Trigonometrie im rechtwinkligen Dreieck | abgedeckt | trigo.rechtwinklig |
| Flächeninhalt mit dem Sinus | abgedeckt | trigo.allgemein |
| Sinussatz | abgedeckt | trigo.allgemein |
| Kosinussatz | abgedeckt | trigo.allgemein |
| Polarkoordinaten | fehlt | kein Thema |
| Graphen sin x, cos x | abgedeckt | funktionen.trig |
| Tangensfunktion | teilweise | funktionen.trig nur sin/cos |
| Additionstheoreme | abgedeckt | trigo.allgemein |
| Neigungswinkel im Raum | abgedeckt | raum.schraegbilder: Winkel im Raum |
| Skalarprodukt, Orthogonalität | abgedeckt | abbildungen.matrizen: Skalarprodukt und Winkel (nur RS 10/IB) |
| Winkel zwischen Vektoren/Geraden | abgedeckt | abbildungen.matrizen; trigo.rechtwinklig |
| Spiegel-/Drehmatrix | abgedeckt | abbildungen.matrizen |
| Orthogonale Affinität | fehlt | kein Thema |
