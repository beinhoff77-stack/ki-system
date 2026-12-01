# Lehrplan-Abgleich Mathematik 5-10 (Stand 2026-12-01)

Nur lesend erarbeitet. Gesichert = im Repo oder auf amtlicher Seite gelesen bzw. gezählt. Einschätzung = meine Zuordnung Lehrplan-Punkt zu Etappe.
Maschinenlesbare Einzelpunkte: `punkte_gym.tsv` (188 Punkte) und `punkte_rs.tsv` (190 Punkte, Gruppe I) im selben Ordner.
Kurzfassung der drei Listen: `fehlt-wirklich.md`.

## 1. Stand der Vorarbeit (Pfade unter /home/claude/ki-system/inhalte)

Quellen (gesichert): In der Datenbank liegt eine Kopie des LehrplanPLUS (Tabellen schule.quelle/eintrag/zuordnung): Gym 237, RS 297 Punkte, IB 158 Kapitel. Im Repo selbst liegen keine Lehrplan-Dateien (`mathe-profi/regeln-uebersicht/lehrplan-pruefung.md`, 27.11.2026). Der Stand liegt nur als Auszug vor: `mathe-profi/regeln-uebersicht/lehrplan-kopie-zuordnung.txt` (434 Zeilen) und `pruefung/lehrplan/lk_daten_2211.json`.
IB: nur Schulbuch-Inhaltsverzeichnisse (Haese), laut `lk_pruefung_2211.md` kein amtlicher Jahresplan.

Feinheit und Zuordnung (gesichert): Nach dem Lauf vom 22.11.2026 (`pruefung/lehrplan/lk_pruefung_2211.md`) hat jeder Gym-/RS-Punkt ein Hauptthema (Gym 237, RS 297, IB 156 von 158). Die Zuordnung reicht bis Thema und Etappen-Liste je Punkt (`lk_daten_2211.json`, Feld etappen), nicht bis zur einzelnen Aufgabe. Die DB teilt feiner als der amtliche Text (Gym Kl. 5-10: Original 39/33/32/27/31/26 = 188, DB 38/46/39/39/47/28 = 237). Offen laut `postfach/lehrplan-lb.md`: "Pflicht je Schulart" ist für ungeteilte Themen in der DB nicht gesetzt.

Punkt-für-Punkt-Abgleich gab es schon (gesichert): Realschule am 22.11.2026 (`pruefung/lehrplan/rs_pruefung_2211.md`/.json): 282 Original-Punkte, 5 echte Lücken, 4 teilweise, danach durch neue Etappen geschlossen; Gym am 22.11.2026 nur Stunden und Lernbereichstitel (`lk_pruefung_2211.md`); 27.11.2026 Beispiel-Test der Klassenleitern (174 von 174 bestanden, reicht nur bis Thema, nicht bis Regel). Frühere Lücken: `postfach/lehrplan-rsib.md`, `luecken-kl5...10.md` (Themen 99-101 neu gebaut, 17.11.).
Neu in diesem Lauf: ein eigener Abgleich an den amtlichen Seiten (188 + 190 Punkte), mit Blick auf die Abfrageform. Frühere Prüfungen bewerteten das Thema, nicht die Antwortform.

Testbelege (gesichert): `pruefmaterial/rs/auswertung.md` (125 Arbeiten, 1389 Aufgaben, nur Stoff Kl. 7 und 8), `pruefmaterial/gym/auswertung.md` (Kl. 5: 53 Arbeiten, davon nur 1 Gym-Bayern; Kl. 8: 73), `recherche/seiten-2026-12/abdeckung.md`. Für Kl. 6, 9, 10 gibt es keine ausgewerteten Tests (ausser ISB-Abschlusspruefungen, nur in `rs_pruefung_2211.md` erwähnt).
Übungsseite (Beleg 3): nur Titelabgleich in `recherche/seiten-2026-12/abdeckung.md` (231 Inhalte: 200 abgedeckt, 20 teilweise, 11 fehlt); `/home/claude/arbeit/realmath/browser-inhalte.md` ist nur teilweise fertig.

## 2. Amtliche Vorgabe (Fundstellen)

Gesichert (Abruf 01.12.2026 mit WebFetch, also über Zusammenfassungen des Abrufwerkzeugs, nicht Originalwortlaut): LehrplanPLUS Bayern, Fachlehrplan Mathematik. Gym je Jahrgang `lehrplanplus.bayern.de/fachlehrplan/gymnasium/{5..10}/mathematik`, Realschule `.../realschule/{5,6}/mathematik` und `.../realschule/{7..10}/mathematik/wpfg1` bzw. `/wpfg2-3`. Je Punkt: Kennung "M<Jgst> <Lernbereich>/<laufende Nr.>" (Gym; Lernbereich = Gliederungsnummer der Seite, Nr. in Seitenreihenfolge) bzw. "RS M<Jgst> <Lernbereich>.<Punkt>". Die Kennung ist meine, nicht amtlich nummeriert; Kompetenzerwartungen sind in eigenen Stichworten im TSV.
Gym 10: amtlich 26 Kompetenzerwartungen (die feinere Zerlegung auf 36 war ein Zusammenfassungsfehler des Werkzeugs).
RS Gruppe II/III: nur Abweichungen vermerkt (Abschnitt 5). Quelle der Abweichungen: `rs_pruefung_2211.md` §4, nicht neu am Text gelesen.
IB MYP: Rahmen laut IB (Suchtreffer ibo.org/programmes/middle-years-programme/curriculum/mathematics, nur Auszug gelesen, Seite nicht geöffnet): vier Zweige (Zahl, Algebra, Geometrie und Trigonometrie, Statistik und Wahrscheinlichkeit), zwei Niveaus (standard, extended), keine vorgegebene Jahr-für-Jahr-Liste; Schulen gestalten das selbst. Folge: Ein Punkt-für-Punkt-Pflichtkatalog existiert nicht, ein "fehlt" ist für IB nicht prüfbar. Der Repo-Bezug (Spalte ib_myp, Haese-Kapitel) ist Orientierung, keine Pflicht. Nicht belegt: Inhalt der Skills-Framework-Anhänge (Themenlisten der IB-Anleitung), weil die PDFs nicht geöffnet wurden.

## 3. Zahlen je Schulart und Klasse

Einstufung: A abgedeckt (Etappe mit passender Regel/Frage da), T teilweise (Teilaspekt fehlt), F fehlt (keine Etappe), H Thema da, Abfrageform fehlt (Zeichnen, Konstruieren, Messen, Software, eigene Worte). h = Punkt hat Handlungsanteil, den die App nicht abfragen kann (zusätzlich zur Einstufung; bei A heißt es: Rechen-/Lesepart da, Handlung fehlt). u = unsichere Einstufung.

### Gymnasium Bayern (LehrplanPLUS Mathematik 5-10)

| Kl. | Punkte | abgedeckt | teilweise | fehlt | Form fehlt (H) | A % | A+T+H % (Thema da) | mit Handlungsanteil (h) | unsichere Einstufung (u) |
|---|---|---|---|---|---|---|---|---|---|
| 5 | 39 | 37 | 0 | 0 | 2 | 95 | 100 | 3 | 3 |
| 6 | 33 | 32 | 1 | 0 | 0 | 97 | 100 | 3 | 5 |
| 7 | 32 | 24 | 0 | 0 | 8 | 75 | 100 | 13 | 2 |
| 8 | 27 | 26 | 0 | 0 | 1 | 96 | 100 | 7 | 1 |
| 9 | 31 | 27 | 4 | 0 | 0 | 87 | 100 | 2 | 5 |
| 10 | 26 | 25 | 0 | 0 | 1 | 96 | 100 | 7 | 1 |
| ges. | 188 | 171 | 5 | 0 | 12 | 91 | 100 | 35 | 17 |

### Realschule Bayern, Wahlpflichtfächergruppe I (5-6 für alle Gruppen)

| Kl. | Punkte | abgedeckt | teilweise | fehlt | Form fehlt (H) | A % | A+T+H % (Thema da) | mit Handlungsanteil (h) | unsichere Einstufung (u) |
|---|---|---|---|---|---|---|---|---|---|
| 5 | 38 | 29 | 5 | 0 | 4 | 76 | 100 | 8 | 6 |
| 6 | 32 | 27 | 4 | 0 | 1 | 84 | 100 | 2 | 4 |
| 7 | 35 | 30 | 2 | 0 | 3 | 86 | 100 | 10 | 2 |
| 8 | 23 | 22 | 0 | 0 | 1 | 96 | 100 | 5 | 1 |
| 9 | 38 | 31 | 6 | 1 | 0 | 82 | 97 | 2 | 4 |
| 10 | 24 | 20 | 4 | 0 | 0 | 83 | 100 | 0 | 8 |
| ges. | 190 | 159 | 21 | 1 | 9 | 84 | 99 | 27 | 25 |

Hinweis: Die RS-Zahl (190) ist Gruppe I und kleiner als die 282 Original-Punkte der Vorarbeit, weil die Vorarbeit anders zählte (Grund nicht geklärt, vermutlich Gruppen und Feinheit der Aufteilung); Prozentwerte sind nur untereinander vergleichbar.
Belastbarkeit: Die Prozent "abgedeckt" sind eine Obergrenze (Titelabgleich plus Stichprobe der Lernkarten). Bei 42 Punkten mit u (Gym 17, RS 25) kann sich die Einstufung ändern; davon stehen 15 schon unter T/F/H, 27 unter A (siehe Abschnitt 4).

## 4. Punkte, die nicht voll abgedeckt sind

| Klasse | Kennung | Punkt (eigene Stichworte) | Status | unsicher | was fehlt |
|---|---|---|---|---|---|
| 5 | M5 2/1 | Punkte, Strecken, Geraden, Kreise im Koordinatensystem darstellen, Kurzschreibweisen | H |  | Ablesen/Streckenlänge da; Darstellen (zeichnen) nicht abfragbar |
| 5 | M5 2/4 | Winkel bis 360° messen und zeichnen, Fachbegriffe | H |  | Winkelarten/Berechnen da; Messen und Zeichnen mit Geodreieck nicht abfragbar |
| 6 | M6 2.1/3 | Flächenformeln in Begründungen (Hilfslinien) | T | u | Begründen/Hilfslinie nur als Auswahl |
| 7 | M7 1.1/3 | Tabellenkalkulation für Termwerte, Einsatz abwägen | H |  | Werkzeug Tabellenkalkulation nicht abfragbar; es gibt nur Fragen "welche Formel stimmt" |
| 7 | M7 2.1/1 | achsen-/punktsymmetrische Figuren mit Zirkel/Lineal konstruieren, begründen | H |  | Abbilden per Koordinaten und Eigenschaften da; Konstruieren nicht |
| 7 | M7 2.1/2 | Mittelsenkrechte/Lot/Winkelhalbierende konstruieren, Abstandsprobleme | H |  | Eigenschaften da; Konstruktion nicht |
| 7 | M7 5/3 | gleichschenklige/gleichseitige Dreiecke konstruieren, Gedankengang | H |  | Eigenschaften/Planfigur da; Konstruieren und Beschreiben nicht |
| 7 | M7 5/5 | Dynamische Geometriesoftware: Vermutungen Umkreis/Inkreis/Thales | H |  | Software-Experiment nicht abfragbar |
| 7 | M7 5/7 | Tangentenkonstruktion durch äußeren Punkt begründen | H |  | Tangenteneigenschaften da; Konstruktion nicht |
| 7 | M7 5/8 | Dreiecke aus Bestimmungsstücken (Höhen) konstruieren, Planfigur, dokumentieren | H | u | Planfigur-Etappe da; Konstruktion mit Höhen nicht abfragbar |
| 7 | M7 5/9 | Anwendungsaufgaben mit Dreieckskonstruktionen modellieren | H |  |  |
| 8 | M8 7/2 | Schrägbilder gerader Prismen/Zylinder und Netze zeichnen, Oberflächenformel begründen | H |  | Rechnen/Lesen am Schrägbild da; Zeichnen nicht |
| 9 | M9 2.1/3 | Graph-Eigenschaften: Wertemenge, Nullstellen, Vorzeichenintervalle, Monotonie, Extrema, Achsenschnitt | T | u | Monotonie/Vorzeichenintervalle als eigene Etappe nicht gefunden |
| 9 | M9 2.2/2 | Bruchgleichungen→quadratisch, Schnittpunkte Gerade–Hyperbel | T | u | Schnittpunkte Gerade–Hyperbel nicht gefunden |
| 9 | M9 6/1 | Satz des Pythagoras beweisen, von Umkehrung unterscheiden | T |  | Beweis des Satzes fehlt (keine Etappe) |
| 9 | M9 7.1/1 | Seitenverhältnis legt Winkel fest (begründen) | T | u | Begründung über Ähnlichkeit nicht eigens abgefragt |
| 10 | M10 5/1 | Schrägbilder von Pyramiden/Kegeln skizzieren, Netze zeichnen, Fachbegriffe | H |  | Fachbegriffe da; Skizzieren/Netz zeichnen nicht |

| Klasse | Kennung | Punkt (eigene Stichworte) | Status | unsicher | was fehlt |
|---|---|---|---|---|---|
| 5 | RS M5 1.3/6 | Teilbarkeit, Teilermengen, Primfaktoren, ggT, kgV | T |  | ggT/kgV liegen im Thema 21 (Kl. 6), nicht in Kl. 5 |
| 5 | RS M5 3/2 | Dreiecke und Vierecke erzeugen (Zeichnen, Software, Falten), beschreiben | H |  | Vierecke da; Dreiecksarten fehlen in Kl. 5; Erzeugen nicht abfragbar |
| 5 | RS M5 3/4 | Winkel 0–360° messen, zeichnen; Scheitel-/Nebenwinkel | H |  | Messen/Zeichnen nicht abfragbar |
| 5 | RS M5 3/5 | Körper (Würfel…Kugel) nach Ecken, Kanten, Flächen beschreiben | T | u | Kegel/Kugel beschreiben in Kl. 5 nicht; nur Volumen/Mantel in Kl. 9 (92) |
| 5 | RS M5 3/6 | Netze und Schrägbilder von Würfel/Quader zeichnen, Kopfgeometrie | H |  | Würfelnetz-Lage/Quadernetz zeichnen nicht abfragbar (Tests 7×) |
| 5 | RS M5 4/2 | Geld, Masse, Länge, Zeit, Hohlmaß umrechnen | T |  | Hohlmaß (l/ml) nur in Thema 100 (Kl. 6) |
| 5 | RS M5 4/3 | Kommaschreibweise und Alltagsbrüche (½ kg, ¾ l) | T | u | Alltagsbrüche stehen in Kl.-6-Themen |
| 5 | RS M5 6/1 | Informationen aus Strichlisten, Diagrammen, Tabellen, Vierfeldertafeln, Daten umwandeln | T | u | Vierfeldertafel lesen erst in Etappen Kl. 8/9 (61.darstellen, 63.vierfeld) |
| 5 | RS M5 6/2 | sinnvolle Fragen zu Tabellen/Diagrammen formulieren, Antworten begründen | H |  | Frei formulieren/begründen nicht abfragbar |
| 6 | RS M6 2.3 | Fundamentalkonstruktionen mit Zirkel und Lineal | H |  | Eigenschaften da; Konstruieren nicht |
| 6 | RS M6 5.4 | Äquivalenz von Termen durch Termwert und Umformung | T | u | Äquivalenzbegriff liegt im Kl.-7-Thema 29 |
| 6 | RS M6 6.1 | Zuordnungen (Füllgraphen) grafisch/tabellarisch beschreiben | T |  | Grafische Darstellung/Füllgraph in Kl. 6 nicht; liegt in 32/33 (Kl. 8) |
| 6 | RS M6 6.2 | direkte Proportionalität erkennen/begründen, Proportionalitätsfaktor, Ursprungshalbgerade | T |  | Fachbegriffe Proportionalitätsfaktor/quotientengleich/Ursprungshalbgerade und Graph fehlen in Kl. 6 (33.proportional ist Kl. 8) |
| 6 | RS M6 6.3 | darstellen (Graph, Tabelle, Sprache), Dreisatz und Verhältnisgleichungen | T |  | Graph und Verhältnisgleichung fehlen in Kl. 6 (5.verhaeltnis ist Kl. 8) |
| 7 | RS M7 2.4 | Koordinaten von Vektoren/Punkten (Parallelogramm, Streckenmittelpunkt), Vektoraddition | T |  | Streckenmittelpunkt fehlt (Tests 13×); Verketten von Verschiebungen nur teils |
| 7 | RS M7 3.1 | Existenz von Dreiecken (Seitenlängen, Seiten-Winkel-Beziehungen) | T |  | Seiten-Winkel-Beziehung (größere Seite ↔ größerer Winkel) fehlt (Tests 6×) |
| 7 | RS M7 3.2 | Dreieckskonstruktionen beschreiben und durchführen (Zirkel, Geodreieck, Software) | H |  | Planfigur/Beschreibung da; Konstruieren nicht |
| 7 | RS M7 4.2 | Schrägbilder Prisma/Pyramide zeichnen (Verzerrungswinkel, Maßstab, Achse) | H |  | Rechnen am Schrägbild da; Zeichnen nicht (Tests 5×) |
| 7 | RS M7 5.1 | Ortslinien (Kreis, Mittelsenkrechte, Winkelhalbierende, Parallelenpaar, Thaleskreis), Ortsbereiche zeichnen | H |  | Eigenschaften da; Zeichnen nicht |
| 8 | RS M8 1.2 | Vierecke konstruieren, Software | H |  | Bestimmungsstücke-Etappe da (Tests 19×); Konstruieren nicht |
| 9 | RS M9 2.6 | Parameterverfahren für gestreckte Geraden/Parabeln | T | u | Parameterverfahren (Ortskurve/Trägergraph) nicht gefunden |
| 9 | RS M9 2.7 | Strecken im Verhältnis teilen (Goldener Schnitt), Dreiecksschwerpunkt | T |  | Teilung im Verhältnis/Goldener Schnitt fehlt |
| 9 | RS M9 3.4 | funktionale Abhängigkeiten, Extremwertprobleme mit Pythagoras | T | u | Extremwert/Abhängigkeit mit Pythagoras nicht gefunden |
| 9 | RS M9 5.4 | funktionale Abhängigkeiten, Extremwertprobleme bei Körpern | T | u | Extremwertprobleme an Körpern nicht gefunden |
| 9 | RS M9 7.5 | Parabelscharen, Trägergraph (Parameterverfahren) | F |  | Parabelscharen und Trägergraph der Scheitel: keine Etappe (78.scharen nur Geraden) |
| 9 | RS M9 7.7 | quadratische Gleichungssysteme: Parabel–Gerade, Parabel–Parabel | T |  | Parabel–Parabel fehlt |
| 9 | RS M9 7.8 | Diskriminante geometrisch bei Tangentenproblemen | T |  | Tangentenproblem (Parallelenschar) nur angedeutet |
| 10 | RS M10 1.3 | Graphen von sin, cos, tan, periodische Vorgänge | T |  | Graph der Tangensfunktion fehlt (38 nur sin/cos) |
| 10 | RS M10 1.8 | Ebene/räumliche Geometrie mit Hilfsdreiecken, Extremwerte | T | u | Extremwert/funktionale Abhängigkeit mit Trigonometrie nicht gefunden |
| 10 | RS M10 1.9 | trigonometrische Gleichungen, Trägergraph | T | u | Trägergraph nicht gefunden |
| 10 | RS M10 2.4 | Abbildungen hintereinander, Trägergraphen | T | u | Trägergraph nicht gefunden |

### Als abgedeckt geführt, aber mit Zweifel (u)

| Kennung | Punkt | Zweifel |
|---|---|---|
| M5 1.1/7 | Aussagen über ganze Zahlen prüfen, Gegenbeispiel | Gegenbeispiel nur als Auswahl, nicht selbst nennen |
| M5 3.2/4 | Vorwärts-/Rückwärtsarbeiten bewusst einsetzen | Reflexion nicht eigens abgefragt |
| M5 3.2/5 | Anwendungsaufgaben, Lösungsweg dokumentieren/präsentieren | Nur Endergebnis wird geprüft (Lösungsweg-Darstellung siehe H-Liste) |
| M6 1.2/2 | Brüche als Teil/Quotient, endlich oder periodisch am Nenner | Primfaktor-Kriterium nur als Frage "endlich/periodisch" |
| M6 1.5/2 | überschaubare Terme im Kopf |  |
| M6 2.1/1 | Flächenformeln Parallelogramm/Dreieck/Trapez herleiten | Herleitung als Begründung nur indirekt |
| M6 3/2 | Prozentangaben in Texten prüfen, Prozent/Prozentpunkte |  |
| M7 1.2/4 | binomische Formeln begründen und anwenden | Begründung der Gültigkeit nur indirekt |
| M8 5/1 | Zufallsexperiment vs. deterministisch; Ergebnis, Ereignis, Gegenereignis | Abgrenzung zu deterministisch nicht gesehen |
| M9 1/5 | Nenner rational machen, teilweise radizieren, Variablenterme mit Betrag | Wurzelterme mit Variablen/Betrag nicht gefunden |
| M9 7.2/2 | Sinussatz-Beweis, Pythagoras als Spezialfall Kosinussatz, Anwendungen | Beweis des Sinussatzes nicht gefunden |
| M10 3/3 | Werte für Winkel >2π und negative Winkel zurückführen | Eigene Etappe für negative/große Winkel nicht gesehen |

| Kennung | Punkt | Zweifel |
|---|---|---|
| RS M5 1.1/2 | Stufenzahlen, Dezimalsystem als Stellenwertsystem | Stufenzahlen nicht als Wort gefunden |
| RS M5 1.2/1 | Dual-/römisches System ↔ Dezimal, Vor-/Nachteile | Dualsystem nur 1 Etappe; Tiefe nicht geprüft |
| RS M5 3/1 | Grundbegriffe Punkt/Strecke/Gerade/Halbgerade/Kreisfläche/Kreissektor, Lagebeziehungen | Halbgerade/Kreissektor als Begriff nicht gefunden |
| RS M6 1.1 | Brucheinsatz, Notwendigkeit rationaler Zahlen begründen |  |
| RS M6 5.2 | Darstellungsformen (Tabelle, Skizze, Text) für Terme |  |
| RS M6 5.6 | a·x=c, x+b=c per Äquivalenzumformung, Grundmengen |  |
| RS M7 4.1 | Lagebeziehungen im Raum, Winkel Gerade–Ebene/Ebene–Ebene |  |
| RS M7 5.5 | Umkreis, Inkreis, Schwerpunkt | Höhen/Seitenhalbierende als Linien nicht eigen |
| RS M8 6.4 | Geraden zeichnen, Gleichungen aus Graphen, achsenparallele Sonderfälle | Zeichnen nicht abfragbar; achsenparallele Sonderfälle nur über Schar-Aufgabe |
| RS M9 8.5 | Wahrscheinlichkeiten schätzen, begründen, vergleichen |  |
| RS M10 1.4 | Taschenrechner pos./neg. Winkel, Supplementbeziehung |  |
| RS M10 1.5 | Komplementbeziehungen zum Umformen |  |
| RS M10 2.2 | Bild-/Urpunkte, funktionale Abhängigkeiten |  |
| RS M10 2.3 | Graphen aus Potenz-/Exp-/Log-Funktionen verschieben/strecken/spiegeln |  |
| RS M10 3.4 | Anwendungen funktionale Abhängigkeiten |  |


## 5. Realschule Gruppe II/III: Abweichungen (Quelle `rs_pruefung_2211.md` §4, Einschätzung, nicht neu am Text gelesen)

Keine zusätzlichen inhaltlichen Lücken gefunden. Abweichung nur in Lage und Umfang: Dreiecke/Vierecke erst Kl. 8; y=mx in Kl. 8, y=mx+t in Kl. 9; quadratische Funktionen und Körper erst Kl. 10; keine Matrizen, Potenzfunktionen, Wurzel- und trigonometrischen Gleichungen, keine Vektordrehung; Kl. 7 weniger Ortslinien, keine Dreiecks- und Raumgeometrie; Kl. 8 enthält Orthogonalität m1*m2=-1. Extremwertprobleme (Körper, Trigonometrie) stehen auch in Kl. 10 II/III, die Lücke ist die gleiche. Offen: Pläne für Kl. 6, 7 II/III und 10 II/III waren nicht lesbar.

## 6. Liste 2: Thema da, Abfrageform fehlt (nach Handlung)

Gesichert: Antworttypen im Bestand (26 458 Aufgaben): zahl 14 305, auswahl 8 134, luecken 3 884, markierung 116 (praktisch nur Zahlenstrahl), text 19. Geplante Formen (lueckenweg, fehler_detektiv, verfahren_waehlen, zwei_wege, umkehren, bruecke, anwenden, viele_antworten, punkte) liegen nur als Entwurf in `inhalte/plan/aufgabentypen-auswahl.md` und `form-takt.md`.
Tests (gesichert, `pruefmaterial/*/auswertung.md`): RS zeichnen 112, konstruieren 30, begründen 84 Aufgaben (Stoff 7/8); Gym zeichnen 100 (68 in Kl. 5), begründen 81, konstruieren 28, messen 10. Anteil RS zeichnen/konstruieren 9-18 %, begründen 4-13 % je Test.

| Handlung | Lehrplan-Punkte (Kennung) | Test-Beleg |
|---|---|---|
| Konstruieren mit Zirkel/Lineal | Gym M7 2.1/1, 2.1/2, 5/3, 5/7, 5/8, 5/9; RS M6 2.3, RS M7 3.2, 5.1 (Ortslinien), RS M8 1.2 (Vierecke) | konstruieren 30 (RS); Tangentenkonstruktion und Schwerpunkt in JT8 2026 teilweise |
| Zeichnen von Winkeln, Koordinatensystem | Gym M5 2/1, 2/4; RS M5 3/4; mit Handlungsanteil (A mit h): Gym M9 2.1/2, RS M8 6.4, RS M9 7.3 | JT6 2026 Aufg. 10 teilweise |
| Netze und Schrägbilder zeichnen | RS M5 3/6, RS M7 4.2, Gym M8 7/2, Gym M10 5/1 | Quadernetz 7x (Gym 5, +2 Kl. 8), Würfelnetz-Lage 7x, Schrägbild Quader 5x, RS Schrägbild 5x, JT6 2026 Netz |
| Software (Tabellenkalkulation, dynamische Geometrie) | Gym M7 1.1/3, M7 5/5; RS M9 2.2 (h), Gym M10 2/3 (Simulation, h) | Tabellenkalkulation 3x (Gym 8) |
| Begründen, beweisen, Gegenbeispiel in eigenen Worten | als A mit u: Gym M5 1.1/7, M6 2.1/1, M7 1.2/4, M9 7.2/2; als T: Gym M6 2.1/3, M9 6/1, M9 7.1/1; RS M5 6/2 (Fragen formulieren) | begründen 84 (RS), 81 (Gym); mit Termen beweisen 3x, Teilbarkeit begründen 3x |
| Lösungsweg dokumentieren/präsentieren (Querkompetenz) | Gym M5 3.2/5, M7 5/8; als eigener Cluster geführt, nicht bei jedem Punkt | nur Endergebnis wird geprüft |
| Messen (Geodreieck, Pi experimentell) | Gym M5 2/4, RS M5 3/4 | messen 10 (Gym) |

Übungsseite (Beleg 3, Einschätzung): realmath bietet interaktives Zeichnen (Marker verschieben, Geodreieck-Werkzeug, Aufgabenarten A5/A17 in `realmath/aufgabenarten.md`); das stützt die Form-Lücke "zeichnen", nicht mehr.
## 7. Liste 1: fehlt wirklich (Inhalt, nicht nur Form)

Etappen = grobe Größe in neuen Etappen (Schätzung). "Pflicht" = steht im amtlichen Text der genannten Schulart (gelesen). Beleg 3 = Titelabgleich Übungsseite aus `abdeckung.md` (bei uns fehlt es dort ebenfalls als Titel; ob die Übungsseite es hat, ist über die Spalte "Übung" angegeben, nur Titel-Ebene).

| Nr | Kl. | Schulart | Kennung | Was fehlt | Beleg 2 Tests | Beleg 3 Übung | Dringlichkeit | Etappen |
|---|---|---|---|---|---|---|---|---|
| 1 | 7 | RS I | RS M7 2.4 | Koordinaten des Streckenmittelpunkts / Endpunkt aus Mittelpunkt | 13x (RS JT8) | ja (Titel) | Pflicht und geprüft | 1 |
| 2 | 7 | RS I | RS M7 3.1 | Seiten-Winkel-Beziehung im Dreieck (größere Seite, größerer Winkel) | 6x | ja | Pflicht und geprüft | 1 |
| 3 | 7 | RS I | RS M7 2.4 | Verschiebungen verketten / Vektoren addieren (Teil) | 4x | ja | Pflicht und geprüft | 1 |
| 4 | 9 | RS I | RS M9 7.5, 2.6; RS M10 1.9, 2.4 | Parabelscharen, Trägergraph, Parameterverfahren | nein (Kl. 9/10 ungeprüft) | Parabel als Ortslinie: ja | Pflicht, ISB-Abschluss (Einschätzung) | 2 bis 3 |
| 5 | 9 | RS I | RS M9 7.7, 7.8 | Parabel-Parabel-Systeme; Tangentenproblem (Diskriminante geometrisch) | nein | Tangenten an Parabel: ja | Pflicht | 2 |
| 6 | 9/10 | RS I | RS M9 3.4, 5.4; RS M10 1.8 | Extremwertaufgaben mit Pythagoras, an Körpern, mit Trigonometrie (auch II/III Kl. 10) | nein | Optimierung teilw. | Pflicht | 2 bis 3 |
| 7 | 9 | RS I | RS M9 2.7 | Strecke im Verhältnis teilen, Goldener Schnitt | nein | unklar | Pflicht | 1 |
| 8 | 10 | RS I | RS M10 1.3 | Graph der Tangensfunktion | nein | ja | Pflicht | 1 |
| 9 | 6 | RS I | RS M6 6.1 bis 6.3 | Zuordnungen grafisch, Proportionalitätsfaktor, Ursprungshalbgerade, Verhältnisgleichung (Inhalt liegt bei uns in Kl. 8 Thema 33/5) | Jgst.-Test 6: nicht ausgewertet | ja | Pflicht (Klassenlage) | 2 bis 3 |
| 10 | 5/6 | RS I | RS M5 1.3/6, 3/2, 3/5, 4/2, 4/3, 6/1; RS M6 5.4 | Klassenlage: ggT/kgV, Dreiecksarten, Kegel/Kugel beschreiben, Hohlmaß, Alltagsbrüche, Vierfeldertafel, Termäquivalenz liegen bei uns erst in späterer Klasse | ggT in Gym-Tests 5 "erst Kl. 6" | teils | Pflicht (Klassenlage, u) | 4 bis 6 |
| 11 | 9 | Gym | M9 6/1 | Beweis des Satzes des Pythagoras | nein | Höhensatz/Kathetensatz: nur Titel | Pflicht (u) | 1 |
| 12 | 9 | Gym | M9 2.1/3, 2.2/2, 7.1/1 | Monotonie/Vorzeichenintervalle; Schnittpunkte Gerade-Hyperbel; Seitenverhältnis legt Winkel fest (begründen) | nein | nein | Pflicht (u, Einstufung unsicher) | 2 bis 3 |
| 13 | 6 | Gym | M6 2.1/3 | Flächenformeln in Begründungen (Hilfslinien) | nein | nein | Pflicht (T, u) | 1 |
| 14 | 5 | Gym/RS | kein Lehrplanpunkt gefunden | Zahlenfolgen fortsetzen | 8x (RS JT6 in Gym-Auswertung) | fehlt auch dort bei uns | geprüft, aber nicht im Lehrplan (Einschätzung) | 1 |

Summe grob 24 bis 33 Etappen, davon 1 bis 3 (Nr. 1 bis 3) mit sicherer Pflicht plus Test-Beleg. Nr. 1 bis 3 sind die einzigen Einträge, die zugleich Lehrplan-Punkt und wiederholt geprüft sind (gesichert). Nr. 11 bis 13 hängen an unsicheren Einstufungen.
Nicht in der Liste: Randwinkelsatz, Sehnenviereck, Polarkoordinaten, Determinantenverfahren, orthogonale Affinität, Höhen-/Kathetensatz (Titel auf der Übungsseite) - im Lehrplanbild der beiden Schulen nicht gefunden, also nicht Pflicht (Einschätzung; Höhen-/Kathetensatz am Gymnasium nicht geprüft).

## 8. Liste 3: vorhanden, aber in keinem der beiden bayerischen Lehrpläne Pflicht

Einschätzung: aus 97 Themen minus die Themen, die ich Lehrplan-Punkten zugeordnet habe (Gym oder RS I). Nur IB oder Zusatz laut Spalte klasse:
- Nur IB MYP: 41 Folgen, 76 Reihen, 75 Betrag, 79 Standardabweichung, 80 Normalverteilung, 59 zweidimensionale Daten, 82 bedingte Wahrscheinlichkeit, 83 Mengen-Grundbegriffe, 27 Verhältnisse (Größen), 70 Schranken, 65 Graphentheorie, 66 Optimierung, 84 Logik.
- Zusatz: 72 Zinseszins (klasse zusatz 10).
- Unklar, keinem Punkt zugeordnet: 12 reinquadratische Gleichungen (RS 9; wahrscheinlich in RS M9 1.2 oder 7.x enthalten, Zuordnung fehlt), 63 verknüpfte Wahrscheinlichkeiten und 64 Simulation (RS 9: in RS M9 8.x nicht gefunden, in Gym M10 2/3 als Simulation enthalten), 48 Vektoren, 77 Umkehrfunktion, 78 Scharen, 40 Transformation (alle RS 9/10, vermutlich Pflicht in RS M9/M10, im TSV unter anderen Nummern geführt - nicht geprüft).
Achtung: Die Liste `kein_pflichtstoff` in `lk_daten_2211.json` (Gym 17, RS I 21 Themen) ist gegenüber dem amtlichen Text zu streng. Nach meiner Lektüre sind Pflicht: 69 Intervalle (Gym M8 2/4, RS M7 6.3), 71 Zinsen (Gym M6 3/1, RS M7 7.2), 74 Determinanten (RS M7 2.5, M8 6.6), 81 Stichproben (RS M7 8.3), 97 Extremwerte (RS M8 4.2), 103 Potenzgesetze (Gym M8 4/3, RS M7 1.1), 13 Wurzelgleichungen (RS M9 7.9), 49 Matrizen (RS M10 2.1), 43 Winkel (RS M5 3/4), 68 Wurzeln (RS M9 1.2). Die DB-Zuordnung sollte dort die Pflicht je Schulart setzen (Hinweis, nicht geändert).

## 9. Grenzen der Prüfung

Gesichert: Zahlen in Abschnitt 3 sind Auszählungen meiner TSV-Dateien; Testzahlen stammen aus den `auswertung.md`/`katalog.json`.
Einschätzung: Lehrplantext nur als Zusammenfassung des Abrufwerkzeugs, nicht im Originalwortlaut; Einstufung nach Titel der Etappen und Stichproben der Lernkarten, nicht jede Aufgabe gelesen; 42 Punkte mit u. Die Kennungen sind meine. Gruppe II/III nicht neu geprüft. IB: kein Pflichtkatalog, daher keine Zahlen. Testbelege nur für RS Kl. 7/8 und Gym Kl. 5/8; Kl. 6, 9, 10 ohne Test-Beleg. Beleg 3 ist reiner Titelabgleich (`browser-inhalte.md` unvollständig). Abfrageform "eigene Worte/Begründen" kann ich am Bestand nur über Antworttypen (text 19) belegen.
