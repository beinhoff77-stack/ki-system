# Bestandsaufnahme realmath.de (Stand 2026-12-01)

Methode: nur lesend, ca. 27 Seitenabrufe per WebFetch (Startseite, 6 Klassenübersichten, A-Z, Lernwege, Impressum, FAQ, Datenschutz, 12 Beispiel-Übungen). Keine Texte/Lösungen übernommen. Die Tabellen stammen aus einem Zusammenfassungswerkzeug (WebFetch gibt eine KI-Zusammenfassung, nicht den Rohtext zurück): Adressen und Zählungen sind daher "gesichert gelesen, aber ohne Gewähr auf Einzelfehler". Alle Adressen beginnen mit https://realmath.de/ . Betreiber: Dr. Andreas Meier (Weiden), Seite seit 2004.

## 1. Aufbau der Seite
- Hauptmenü: Mathe 5–10 (`Mathematik/newmath.php`), Mathe A–Z (`Mathematik/abiszmath.php`, rund 62 Themenlinks, alphabetisch, Buchstaben teils fehlend), Lernwege (`Neues/Menue.php`), Neues, Wiki (`schule/index.php`), English (`usindex.php`). Fuß: Spenden, FAQ, Impressum, Datenschutz.
- Klassenübersichten: `Mathematik/newmath5.php` … `newmath10.php`. Je Klasse Kapitel -> Thema -> Liste verlinkter Einzelseiten. Die Klassenverzeichnisse sind nicht streng: Klasse-5-Seite verlinkt Klasse-6/7-Pfade, Klasse 8 verlinkt 6/7, usw. (Pfad `Neues/KlasseN/...` sagt also nicht sicher die Klasse).
- Lernwege: geführte Pfade mit vier Tutor-Figuren (Judith, Jonas, Kira, Keanu), nach Klasse 5–9 gegliedert, dann Themenwahl. Beispiele: `Neues/Klasse5/Menue5.php`, `Neues/Klasse8/Menue8.php`. Ob Anmeldung nötig ist, steht dort nicht; Inhalt der Lernwege selbst nicht weiter geprüft.
- Zugang zu einer Übung: Klasse -> Kapitel -> Thema -> Einzelseite (jede Übung ist eine eigene Seite, meist mit Niveaus "Level 1/2", "Profi", "TopProfi").
- Anmeldung: auf keiner der gelesenen Übungsseiten sichtbar; FAQ nennt keine Pflicht-Registrierung für Schüler. Lehrkräfte können auf Anfrage eine schuleigene Highscore-Liste bekommen.
- Einzeln verlinkbar: ja, jede Übung hat eine feste Adresse, z. B. `https://realmath.de/Neues/Klasse8/binome/binomevar01a.php` oder `https://realmath.de/Neues/Klasse9/quadgleich/pqformel0.php`. Die Links der Themenseiten gehen immer auf die erste Übung des Blocks. Hinweis: eine Seite (`Neues/Klasse9/parabueb/parabelzeichnen1.php`) lieferte beim Abruf einen Fehler (evtl. nur Abrufproblem), Linkprüfung vor Einbau nötig.
- Technik/Gerät: läuft im Browser, laut FAQ auch für Smartphone optimiert; Einzelseiten haben "prüfen"/"neu"-Knöpfe, meist ein Punkteziel (z. B. "über 299 Punkte") und Rangstufen bis "Champion"; Schalter "Tastatur freigeben" (Bildschirmtastatur für Formeleingabe).

## 2. Tabellen je Klasse
Spalte "Zahl": Klasse 5 und 6 = Zahl verlinkter Übungsseiten laut Zählung des Werkzeugs (±1). Klasse 7–10: Seite nennt keine Zahlen; "ca." = von mir aus der Linkliste gezählte Seiten (inkl. Herleitungen/Erklärseiten, daher grob). Adresse = Themenseite bzw. erste Übung; Kurzpfad ab `https://realmath.de/Neues/`.
Aufgabenformen sind für Seiten, die ich geöffnet habe, gelesen; sonst Vermutung nach Titel (mit "?" markiert).

### Klasse 5 (Übersicht: Mathematik/newmath5.php)
| Thema | Adresse (ab Neues/) | Zahl | Aufgabenformen |
|---|---|---|---|
| Zahlenstrahl | Klasse5/zahlenausn/zahlenanordnen.php | 6 | Marke auf Zahlenstrahl ziehen/Pfeiltasten, prüfen, neu, Punkte (gelesen) |
| Große Zahlen | Klasse5/zahlenausn/nerkenn.php | 19 | Eingabe? |
| Römische Zahlen | Klasse5/dual/deziwirdrom.php | 21 | Umwandeln, Eingabe? |
| Dualzahlen | Klasse5/dual/deziwirddual.php | 23 | Umwandeln? |
| Runden | Klasse5/zahlenausn/zahlenrunden.php | 5 | ? |
| Diagramme (Säulen) | Klasse5/diagramm/saeulendiagramm01a.php | 15 | Diagramm lesen/zeichnen? |
| Folgen | Klasse5/folgen/zahlenfolge.php | 7 | ? |
| Potenzieren | Klasse5/basis/begriff-01.php | 19 | ? |
| Addieren / Subtrahieren / gemischt | Klasse5/addieren/zahlenpfeil_add.php; subtrahieren/zahlenpfeil_sub.php; addisubi/addsubimkopf.php | 54 / 36 / 38 | Zahlenpfeil-Modell als Schritt-für-Schritt-Vorführung ohne Eingabe (gelesen), Kopfrechnen |
| Multiplizieren / Dividieren | Klasse5/multiplizieren/einmaleins.php; divimkopf.php | 29 / 26 | Einmaleins: Zahl in 1–100-Raster anklicken (gelesen) |
| Grundrechenarten | Klasse5/grundrechenarten/kopfrechnen.php | 53 | Kopfrechnen? |
| Teiler/Vielfache, Teilbarkeitsregeln, Primzahlen, ggT/kgV | Klasse5/teiler/teiler.php, teildurch3.php, vielfache2.php, primzahlen.php, ggt.php | 11/10/5/7/5 | ? |
| Geld, Zeit, Längen, Masse | Klasse5/geld/euro.php; zeit/zeit.php; laengen/laengen00.php; gewicht/gewicht00.php | 23/44/15/19 | Einheiten umrechnen? |
| Dreisatz anschaulich | Klasse5/dreisatz/dreisatz.php | 2 | ? |
| Geometrie: Punkte/Mengen, Geraden mit Geodreieck, Punkte im KO-System, Winkel (24), Neben-/Scheitelwinkel (16), Figuren | Klasse6/grundbegriffe/punkmengeneu01.php; Klasse5/geogrund/senkrecht01.php; geometrie/gittternetzzeichnen-lernen.php; Klasse6/winkel/winkelart02.php; Klasse6/nebenwinkel/nebenwinkel.php | 4/4/5/24/16/3 | Zeichnen im Gitter? |
| Ganze Zahlen (Grundvorstellung, Zahlengerade 21, Ordnung 16, Anwendung 9) | Klasse6/gegenzahl/negativeinf.php; negativezahlen/ganzzahl-lesen01.php; ganzezahlen/vornachinz1.php; ganzzahl/temperatur-ermitteln-01.php | 11/6/4/21/16/9 | ? |
| Rechnen in ℤ (+ 43, − 25, gemischt 48, · 32, : 15, vermischt 42) | Klasse6/ganzezahlen/ggbaddganzzahl.php; ggbsubganzzahl.php; Klasse6/rechenbaum/termebauen.php; Klasse7/multganz/multinzerkl.php; Klasse7/divganz/divinzerkl.php | s. links | "Rechenbaum"/Terme bauen? |
| Umfang & Fläche Rechteck/Quadrat, Flächeneinheiten | Klasse5/umfang/rechteckumfang01.php; rechtecksflaeche01.php; rechteckuebung20.php; quadratumfang01.php; flaeche/umrechnung.php | 4/4/17/13/3/3/9 | ? |

### Klasse 6 (Mathematik/newmath6.php)
Hier nennt die Seite 63 Themenblöcke mit Zählung. Auswahl nach Gebiet (Adresse ab Neues/Klasse6/ wenn nicht anders):
| Thema | Adresse | Zahl | Aufgabenformen |
|---|---|---|---|
| Bruchteile (von Zahl/Größen), Das Ganze bestimmen, Ganzes oder Bruchteil | bruchteil/bruchteil.php; brueche/tankinhalt01.php; brueche/dasganze-a.php | 25/23/9/10 | ? |
| Gemischte Zahl, Bruchart | bruchsub/gemischtzahl.php; brueche/bruchart.php | 20/2 | ? |
| Erweitern / Kürzen / Wertgleiche / Ordnen | erweitern/brucherweitern.php; erweitern/kuerzenerkennen.php; brueche/wertgleiche-brueche.php; brueche/bruecheanordnen.php | 13/14/14/13 | Erweiterungszahl eintippen, optional Veranschaulichung (gelesen) |
| Brüche + − · : , gemischt | addition/gleichnamigver.php; bruchsub/bruchsubbruch.php; bruchmult/bruchmalzahl01.php; bruchdiv/saftteilen01.php; kuerzen/dreiterm01.php | 38/30/38/20/12 | ? |
| Dezimalzahlen: Stellenwerte, Bruch<->Dezimal (35), periodisch (12), ordnen, runden, + − · : , Anwendung | dezimalzahlen/stellwert001.php; dezibruch/bruchwirddezi.php; dezimal/bruchindezimal-neu.php; dezimalzahlen/dezordnen.php; dezimal/runden01.php; dezimalrechnung/zurnatzahl01.php; dezimal/dezzahlsubtrahieren1a.php; dezimalzahlen/dezimultivar.php; dezimalzahlen/dezidivvar.php; datenundzufall/notenschnitt.php | 10/35/12/19/3/44/23/34/18/11/24/16 | ? |
| Rationale Zahlen (Zahlengerade, Ordnung, + −, ·, :, gemischt, vereinfachte Schreibweise) | Klasse7/rationalezahlen/ratzahllesen00.php; ratzahlord01.php; Klasse7/rationalzahl/zurratzahl01.php; rationalmultivar.php; rationaldivvar.php; rationalzahl/rechneninq.php; kombiterme-neu-3a.php | 19/5/55/21/11/10/8/9 | ? |
| Terme, erste Gleichungen, Gleichungen mit Brüchen, Kompetenztests | gleichungen/zugmodellvar.php; Klasse5/gleichung/mittabelle.php; gleichungen/gleichbruch.php; gleichungen/gleichungnat-1a.php | 15/29/3/12 | ? |
| Direkte Proportionalität | dreisatz/tankstelle.php | 25 | ? |
| Prozent: Bruch, anschaulich, Rechnung, Formeln, Diagramme, Promille | prozentrechnung/prozentbegriff.php; prozentteilkreis.php; grundbegriffe.php; prozent/prozentwertformel.php; prozentneu/formelprozentwert.php; prozentrechnung/zur-realmath-schule-1a.php; promille/promillebegriff.php | 12/10/9/6/4/18/12 | Bruch UND Prozent in je zwei Felder eintragen, mehrere Lösungen möglich (gelesen) |
| Quader: Volumen, Oberfläche, Umrechnung, Anwendung | Klasse5/volumen/quadervolumen.php; oberflaeche/quaderoberflaeche.php; volumen/volumrech.php; volumen/quader-voll.php | 18/5/6/9 | ? |
| Achsenspiegelung (Grundaufgaben, im KO-System, Achsensymmetrie, Anwendung); Fundamentalkonstruktionen und "Eigenschaften" nur Erarbeitung ohne Übung | achsenspiegelung/achsaufg1.php; achsdreieck01.php; geogrund/lp-gleichschenk.php; achsenspiegelung/billard-neu.php | 2/7/8/2 | Zeichnen im Gitter? |
| Grundwissen-Seiten: Maßstab, Große Zahlen, Rechteck, ggT/kgV, Diagramme, Termbegriffe | grundwissen/massstab.php usw. | 2–5 | Kurzwiederholung |

### Klasse 7 (Mathematik/newmath7.php) – Seite nennt kaum Zahlen
| Thema | Adresse (ab Neues/Klasse7/) | Zahl ca. | Aufgabenformen |
|---|---|---|---|
| Potenzen (Begriff, multiplizieren, potenzieren, dividieren, variabel, Zehnerpotenzen) | potenzen/potenzbegriff.php; potenzgesetz1.php; potenzgesetz-ueb-1.php; zehnerpotenzen2.php | 10 | Unbekanntes x in Feld eintippen, Stufe "Profi" (gelesen) |
| Parallelverschiebung, Vektoren (Begriff, ablesen, zeichnen, addieren, Gegenvektor, Mittelpunkt, Parallelogramm-Koordinaten) | parallelverschiebung/parallelverschiebung.php; vektor/vektorbegriff.php; vektor/vektorkoordinaten-01.php; mittelpunkt/mittelpunkt1.php; vektor/parazeich.php | 26 | Vektor im Gitter durch Verschieben des Endpunkts zeichnen, Punkte und Ränge (gelesen) |
| Winkel an Parallelen, Winkelsumme Dreieck/Viereck, Außenwinkel | wechselwinkel/winkelanpar.php; parallelen/parallueb01.php; winkelsumme/dreieckuebung1.php; viereck/viereckuebung01.php | 10 | ? |
| Terme (zusammenfassen, ergänzen, Produktterme, Memory, Texte in Terme) | Klasse8/summenterme/termumformung.php; terme/memoryterm01.php; textterm/textterm.php | 13 | Memory (Termkarten) |
| Gleichungen (Fehler finden, Lösungsweg ergänzen, Mauer-Gleichungen, "fehlerfrei lösen") | gleichungen/fehlerfinden.php; gleichung-loes-weg-1a.php; gleichmauer01.php; gleichung.php | 5 | Fehlersuche: zwei erfundene Schüler haben gerechnet, man markiert wer sich verrechnet hat (gelesen); Lösungsweg ergänzen; Mauer |
| Intervalle, Ungleichungen | ungleich/intervalle1.php; ungleichung/ungleichloes.php | 7 | Lösungsmengen darstellen/angeben? |
| Indirekte Proportionalität, Wachstumsfaktor, Anwendungsaufgaben (Stufen Profi/Champion) | indprop/indirekteproportion.php; prozent/wachstumsfaktor.php; prozent/prozent01.php | 12 | Rechnung erstellen (Schrittfolge?) |
| Zinsrechnung (Grundbegriffe, Formeln, Monats-/Tageszinsen) | zinsrechnung/zinsrechnung.php | 6 | ? |
| Auswerten von Daten (Mittelwert, Temperatur, Notenschnitt) | Klasse6/datenundzufall/arithmetischesmittel.php | 3 | ? |
| Dreiecke (Linien, Kongruenz, Konstruktion, Beweise) | Klasse8/dreieck/seitenwinkel.php; Klasse8/kongruenz/lp-kongruenzsatzsss.php | 6 | Konstruktion am Bildschirm ("lp-" = Lernpfad?) |
| Geometrische Orte (Kreis, Mittelsenkrechte, Winkelhalbierende, In-/Umkreis, Thales, Randwinkel, Tangenten) | ortslinien/lp-kreislinie.php; thaleskreis/lp-thaleskreis.php | 9 | Konstruktion/Erarbeitung |
| Raumgeometrie (Prismen, Schrägbilder Quader/Pyramide) | Klasse8/raumgeometrie/raumgeometrie01.php; schraeg/quadererst.php | 3 | ? |

### Klasse 8 (Mathematik/newmath8.php) – Zählung des Werkzeugs
| Thema | Adresse (ab Neues/Klasse8/) | Zahl | Aufgabenformen |
|---|---|---|---|
| Terme: Summenterme, Termpyramiden, Distributivgesetz, Multiplizieren, Geometrie-Anwendung | summenterme/addundsub01.php; pyramidesum.php; distributivgesetz.php; multsummenterm.php | 7/5/17/9/3 | Termpyramide? |
| Binomische Formeln (Grundlagen, "mit Klick" vs. "freie Eingabe", mit/ohne Faktor, knifflig) | binome/quadrat15.php; binomei01a.php; binomevar01a.php; binomevar02a-1.php | 4/7/3/8/3/2 | Term in Raster-Felder ergänzen mit Formeleditor-Tastatur, Punkteziel >295 (gelesen); Klick-Auswahl-Variante |
| Extremwerte, quadratische Ergänzung | extrem/wertetabellen.php; quaderg01.php | 3/7/4/3/4/6/3 | ? |
| Lineare Funktion (Steigung, Ursprungsgeraden 14, Geraden 40, Berechnungen 33, Abhängigkeiten 6, Anwendungen 10, Büschel, Schar, Ungleichungen, Betrag) | steigung/steigungschild.php; linfkt/linfkteigen.php; linearefunktion/findesteigung.php; koordberechnen.php | s. links | dynamische Zeichnungen? |
| Gleichungen, Gleichungen mit Betrag | gleichungen/gleichungvar0.php; betrag/betraggleichung1.php | 10/6 | ? |
| Drehung / Punktspiegelung | Klasse7/drehungneu/drehung.php | 7/8/4/4 | ? |
| Daten und Zufall: Häufigkeiten 24, Boxplot 7, Laplace 17 | Klasse6/zufall/zufall21.php; Klasse7/stochastik/boxplot.php; kugelnziehen.php | 48 | ? |
| Bruchterme (Definitionsmenge, + −, · :), Bruchgleichungen | bruchterm/bruchterme.php; bruchgleichung01.php; bruchtermwahl-1.php | 4/3/3/2/6 | ? |
| Hyperbeln | hyperbel/hyperbelquiz.php; hyperbel2.php | 5/6 (+Erklärung) | Quiz? |
| Vierecke | vierecke/Sehnenviereck.php; vierquiz.php | 7/7/3/1 | Quiz? |
| Raumgeometrie (3D-Koordinaten) | raumgeometrie/3D-koordinaten-zeichnen.php | 4/2/2 | ? |

### Klasse 9 (Mathematik/newmath9.php) – Zahlen ca. nach Linkliste, sehr umfangreich (ca. 500 Links)
| Thema | Adresse (ab Neues/Klasse9/) | Zahl ca. | Aufgabenformen |
|---|---|---|---|
| Reelle Zahlen: Quadratwurzel, irrationale Zahlen, Definitionsmenge, Wurzeln berechnen, Radikand finden, Rechengesetze, Distributiv, Binome mit Wurzeln, teilweise Radizieren, Nenner rational machen | reellezahlen/quadratwurzel.php; radizieren1.php; rueckradizieren1.php; wurzelbinom01.php; nennerrational.php | 60 | je Level 1/2/Profi/TopProfi |
| Wurzel- und Dezimal-Memory (je 5 Stufen) | wurzel/wurzelmemory1.php | 10 | Memory-Kartenspiel mit Punkteziel (gelesen) |
| Quadratische Funktion (Normalparabel, Scheitelform, Spiegeln, quadratische Ergänzung, pq-/abc-Scheitelformel, Parameter, Wurzelfunktion) | parabueb/parabelzeichnen01.php; parabelmemory1.php; parabelquiz.php; pqscheitelueb.php; Parabel/parabel.php | 75 | Scheitelpunkt S auf Gitter ziehen, Parabel wird gezeichnet und geprüft (gelesen); Memory; Auswahl; Berechnung |
| Quadratische Gleichungen (rein-, gemischtquadratisch, pq-, abc-Formel, Wurzelgleichungen) | quadgleich/quagleich01.php; pqformel0.php; abcformel00.php; wurzel/wurzelgleichung01.php | 18 | Schritt-für-Schritt mit Zwischenergebnissen (p, q, D), dann Anzahl der Lösungen wählen und Lösungsmenge eintragen, Hilfe-Symbol (gelesen) |
| Gleichungssysteme (Gokarts-Modell, graphisch, Gleichsetzen, Einsetzen, Addition, Determinante, Parabel/Gerade-Schnitt, Tangenten) | gleichungssysteme/gokarts.php; loesunggraph.php; gleichsetzungsverfahren.php; einsetzungsverfahren.php; addverueb.php; detverf.php | 20 | ? |
| Zentrische Streckung, Strahlensatz (k>0, k<0), Vektoren der Streckung | zentrischestreckung/zent-erklaer-1.php; zent-dreieck-1a.php; vierstreckensatz/vierstreckaufg1a.php | 50 | Zeichnen im Gitter, Smartphone-Varianten |
| Ähnlichkeit (Sätze SSS/SWS…, Försterdreieck) | aehnlich/aehnlichkeit.php; foersterdreieck.php | 10 | Erklärung, wenig Übung |
| Flächensätze: Höhen-, Kathetensatz, Pythagoras (Dreiecke, Pyramide, Quader, Vektoren) | pythagoras/hoehsatz.php; pythauebung/pythaoriginal.php; pythagoras/pythagoras-und-quader1.php | 37 | ? |
| Flächeninhalte (Dreieck, Parallelogramm, Drachen, Trapez, per Determinante, Vergleichsaufgaben, Grundstücke) | dreieck/flaechedreieck.php; determinante/determherleit.php; flaeche/para-drach-1.php | 85 | Lesen-Zeichnen-Berechnen; Level L1/Profi/TopProfi |
| Kreis und Kreisteile (Kreisfläche, Restflächen 1–8, π-Näherung Monte-Carlo, Kreisring, Rohrleitung, Bogen, Sektor) | Klasse7/kreis/kreisflaech01.php; kreis/kreisbogen.php; kreis/kreissektor.php | 31 | ? |
| Raumgeometrie (Prisma, Pyramide, Zylinder, Kegel, Doppelkegel) | prisma/prismaquadrat.php; cavalieri/pyramidenvolumen.php; zylinder/zylindervolumen.php; kegel/kegelvolumen.php | 27 | ? |
| Daten und Zufall (Kugeln/Würfel/Glücksrad, Pfadregeln mit/ohne Zurücklegen, Baumdiagramm) | Klasse7/stochastik/kugelnziehen.php; Klasse8/wahrscheinlichkeit/baumdiagramm.php | 24 | Fehlende Werte in vorgegebenes Baumdiagramm eintippen (gelesen) |
| Schwerpunkt | schwerpunkt/schwerpunkt.php | 6 | Konstruktion + Berechnung |

### Klasse 10 (Mathematik/newmath10.php) – Seite nennt keine Zahlen; Zahl ca. = Links
| Thema | Adresse (ab Neues/Klasse10/ bzw. 10zwo/) | Zahl ca. | Aufgabenformen |
|---|---|---|---|
| Potenzfunktion (Erarbeitung, verschobene Graphen, Def./Wertemenge, n-te Wurzeln) | potenzfunktion/ggbxhochn.php; defpotquiz.php; n-te-wurzel.php | 17 | "ggb…" im Namen deutet auf GeoGebra-Zeichnung (Vermutung); Funktionsgraph-Quiz |
| Exponentialfunktion, Wachstumsprozesse (Zinseszins, Zerfall) | exponentialfunktion/exponentialfunktion.php; exponentialquiz.php; wachstum/zinseszins.php; wachstum/abkling2.php | 11 | Graphen zuordnen/zeichnen |
| Logarithmus & Logarithmusfunktion (Definition, 3 Gesetze, Übungen, Funktion, Graphen) | logarithmusfunktion/logarithmus.php; logarithmus-rechnen-1.php; logarithmusquiz.php | 22 | Term zu einem Logarithmus zusammenfassen in Raster-Feldern, Tastaturhilfe, Punkteziel >299 (gelesen) |
| Trigonometrie (Sin/Cos/Tan am Einheitskreis, Winkelmaße, Steigungswinkel, rechtwinklig, Flächenformel mit Sinus, Sinus-/Kosinussatz) | trigo/eisico.php; tangens/goniosin01.php; 10zwo/trigo/sinus.php; 10zwo/sinsatz/sinsatz1.php | 85 | Aufgabe im Dreieck: richtige Seiten durch Anklicken beschriftter Größen wählen (gelesen); Werte zuordnen |
| Polarkoordinaten; Trigonometrische Funktionen; Additionstheoreme | polar/polarkoordinaten.php; trifkt/sinusfunktion.php; additionstheoreme/sinaddtheorem.php | 11 | Erarbeitung |
| Raumgeometrie mit Winkeln (Neigungswinkel Quader/Pyramide) | 10zwo/pyramide/tangens-und-pyramide.php | 7 | ? |
| Skalarprodukt | skalarprodukt/skalarprodukt.php | 7 | ? |
| Abbildungen (Spiegel-/Drehmatrix, orthogonale Affinität) | abbildung/spiegel.php; drehung.php; orthoaffini1.php | 12 | ? |
| Abschlussprüfungen Gruppe I und II/III, Jahrgänge 2003 und 2004 (Parabel+Gerade, ebene Geometrie, Pyramiden, Rotationskörper) | 10zwo/ap2003a1/ap2003a1.php; Klasse10/ap2004a1/ap2004a1.php | 25 | Ganze Prüfungsaufgaben, interaktiv geführt? Vermutung: bayerische Realschule, Gruppen I/II/III |

## 3. Aufgabenformen (gelesen, Beispielseiten)
1. Zahl/Term in Raster- oder Einzelfelder eintippen mit Formel-Bildschirmtastatur ("Tastatur freigeben"), Prüfen-Knopf, Neu-Knopf (Binome, Potenzgesetze, Logarithmus).
2. Marker verschieben/ziehen (Zahl auf Zahlenstrahl; Endpunkt eines Vektors im Gitter; Scheitelpunkt einer Parabel), Prüfen bewertet die Zeichnung.
3. Anklicken: Zahl im 1–100-Raster (Einmaleins), beschriftete Größen im Dreieck (Sinus), Zuordnung in Fehlerfindung.
4. Schritt-für-Schritt mit Zwischenergebnissen (pq-Formel: p, q, Diskriminante; dann Anzahl wählen, Lösungsmenge eintragen) plus Hilfe-Symbol.
5. Fehlersuche: zwei fiktive Schüler rechnen dieselben Aufgaben verschieden, man bestimmt, wer falsch liegt.
6. Memory-Kartenspiele (Wurzeln, Dezimalzahlen, Parabeln, Terme).
7. Schrittweise Vorführung ohne Eingabe (Zahlenpfeil-Modell mit "weiter/zurück").
8. Mehrere gültige Antworten möglich (Bruch + Prozent einer Skizze).
9. Auswahlaufgabe/Quiz (Parabel-Quiz, Graphen zuordnen) – nach Titeln, nicht geöffnet.
10. Dynamische Erarbeitungen und Lernpfade ("lp-…", "Erarbeitung", "Herleitung", Interaktives mit Parametern) – nach Titeln, nicht geöffnet.
11. Gamification: Punkteziel je Seite (Werte um 200–300), Rangstufen bis "Champion", Stufen Level 1/2/Profi/TopProfi, Schulranglisten auf Anfrage.
12. Zufallsaufgaben ("neu"): Aufgaben werden bei jedem Aufruf neu erzeugt, ohne Anmeldung.

## 4. Nutzungs-/Rechtehinweise (gelesen)
- Impressum: Inhalte (Texte, Fotos, Grafiken, Marken) urheber- und markenrechtlich geschützt; Nutzung/Vervielfältigung nur nach Rechten des Betreibers; "© 2004-2026, Andreas Meier". Haftungsausschluss für verlinkte Fremdseiten.
- Zu Verlinken, Einbetten (iframe), Kopieren, Lizenz (z. B. Creative Commons), kommerzieller Nutzung: **nichts** auf Impressum, FAQ und Datenschutz. Es gibt keine eigene Nutzungsbedingungen-Seite (im Menü nicht gefunden).
- FAQ: Angebot kostenlos, nicht kommerziell, Finanzierung nur über Spenden, als Ergänzung für den Unterricht gedacht; Kontakt per Formular/Mail möglich (a.meier[at]realmath.de).
- Datenschutz: Cookie-Einwilligungswerkzeug, Server-Logs bis 30 Tage, externe Dienste (PayPal, IONOS, Facebook/Meta, Twitter, YouTube, Google). Keine Konten.
- Einordnung (Vermutung, keine Rechtsberatung): einfaches Verlinken auf Einzelseiten ist üblich und zulässig; Einbetten (iframe) und Kopieren von Inhalten sind nicht erlaubt ausgewiesen, vorher beim Betreiber anfragen. Beim Verlinken aus der App wird ein Aufruf mit Cookie-Banner/Spendenbanner der Fremdseite sichtbar; für Kinder-App Datenschutz bedenken.

## 5. Abgleich mit unserer Themenliste
Quelle: `/home/claude/ki-system/inhalte/themenliste.json` (97 Themen; Felder gym_by/rs_by/ib_myp-Klasse). Abgleich nur nach Titeln/Schlüsseln, nicht nach Aufgabeninhalten; Dateien unter `inhalte/themen/` nicht einzeln verglichen.

**Bei realmath, bei uns nicht eigenständig (oder dünn):**
- Promille (Kl. 6) – kein Thema "Promille" (evtl. unter bruch.prozent).
- Periodische Dezimalbrüche (Kl. 6) – nur evtl. in bruch.dezimal; unklar.
- Römische und Dualzahlen (Kl. 5) – bei uns nur als Satz im Umfang von zahlen.natuerlich (RS-Lehrplan nennt sie).
- Zahlenfolgen einfach (Kl. 5) – bei uns funktionen.folgen ohne Klasse.
- Schwerpunkt im Dreieck (Kl. 9) – fehlt.
- Polarkoordinaten, Additionstheoreme, Skalarprodukt (Kl. 10) – fehlen (nur "abbildungen.vektoren" ohne Klasse).
- Spiegel-/Drehmatrix und orthogonale Affinität (Kl. 10) – bei uns abbildungen.matrizen nur RS 10/IB.
- Extremwerte/quadratische Ergänzung (Kl. 8) – bei uns terme.quadratische_extreme nur RS 8.
- Binomische Formeln als eigenes Thema (Kl. 8) – vermutlich in terme.umformen (Kl. 7).
- Kreisbogen, Kreissektor, Kreisring, Doppelkegel, 3D-Koordinaten (Kl. 7–9) – evtl. in messen.kreisberechnung/raum.*, nicht eigens aufgeführt.
- Zentrische Streckung, Strahlensatz (Kl. 9) – in abbildungen.aehnlichkeit, wirkt aber gebündelt.
- Determinanten für Flächen (Kl. 9) – bei uns nur RS 7 (abbildungen.determinanten2), Gymnasium ohne.
- Vierecke und Beweise (Kl. 8), Geometrische Beweise, Kongruenzbeweise – teilweise bei geometrie.konstruktion.
- Wachstumsfaktor, Zerfall/Abklingen (Kl. 7/10) – prozent_grundwert und exponential_log, aber keine eigenen Wachstumsprozesse.
- Abschlussprüfungsaufgaben RS (Kl. 10) – bei uns kein Thema, nur Prüfmaterial (nicht abgeglichen).
- Spiel-/Memory-Formen für viele Themen.

**Bei uns, bei realmath nicht gefunden (Titelabgleich):** Zählen/Kombinatorik, Mengen und Venn-Diagramme, Verhältnisse und Raten (nur Dreisatz/Prop.), Bedingte Wahrscheinlichkeit, Standardabweichung, Normalverteilung, Zweidimensionale Daten, Stichproben, Simulation (nur Monte-Carlo-π), Graphentheorie, Lineare Optimierung, Aussagenlogik, Schranken/Genauigkeit, Reihen, Umkehrfunktionen, Funktionenscharen/Graphentransformation (nur Geradenbüschel/Verschiebung), Gleichungssysteme mit 3 Unbekannten, Polynomgleichungen/ganzrationale Funktionen, Exponentialgleichungen (nur Nullstelle), Trigonometrische Gleichungen, Formeln umstellen, Rationale Exponenten (nur Potenzfunktion rationaler Exponent), Zinseszins eigenständig ist vorhanden (Kl. 10).
IB MYP: realmath folgt deutschen Lehrplänen (Realschule/Gymnasium); MYP-spezifische Themen (Bedingte Wsk., Normalverteilung, Reihen usw.) dort nicht vorhanden.

## 6. Nicht geprüft
- Rohtext der Seiten: Werkzeug lieferte Zusammenfassungen; Zählungen und Adressen können einzelne Fehler enthalten. Die Seite enthält rund 600 (Kl. 5) bzw. mehr Einzel-Links; ich habe nur die ersten Links der Themenblöcke.
- Aufgabenformen: nur 16 Einzelseiten tatsächlich geöffnet (K5: 2, K6: 2, K7: 2, K8: 2, K9: 4, K10: 2 + 1 Fehlschlag); übrige Aufgabenformen mit "?" als Vermutung.
- Lernwege-Inhalt (nur Menü), Wiki, English-Version, "Neues"-Seite.
- Ob Links dauerhaft stabil sind; Seite meldet bei einer Adresse Fehler; keine Linkprüfung aller Adressen.
- Ob Klassenzuordnung bayerischem Lehrplan entspricht (Seite sagt "alle Bundesländer").
- Cookie-/Werbeverhalten beim tatsächlichen Seitenaufruf, mobile Darstellung, Einbettbarkeit (X-Frame-Header) technisch.
- Genaue Gym-Bayern-Zuordnung je Thema.
