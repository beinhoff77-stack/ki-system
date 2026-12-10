# H3 Tiefenanalyse der zehn Entwurfs-Flüge (Realschule/IB)

Stand: 11.12.2026 · Basis: origin/lernen-app (0a77e829) · Zweig `helfer-h3-analyse`
Arbeitsweise: an der echten Datenbank (Schema `schule`) nur SELECT, am Repo nur Lesen/lokale Läufe. Nichts eingespielt, nichts geändert. Keine Kindernamen, keine Lerndaten.
Rechen-Nachweis: `tools/h3_nachweis/nw_*.py` (lokal lauffähig, `python3 -I`); deren Ausgabe steht im Anhang A, je Aufgabe mit Rechnung.

## 0. Wichtigster Befund vorweg: Doppelung mit der Entscheidung vom 18.11.

Am 18.11.2026 (24. Runde, `inhalte/postfach/aufloesen.md`, `inhalte/pruefung/klassen/doppelt-rsib.md`) wurde "11 Themen auflösen" entschieden. Diese zehn Entwurfs-Einheiten sind die aufgelösten Themen:
- A-Lernkarten (33) entfielen, weil es Gym-Gegenstücke gibt.
- B/C-Lernkarten wurden in 12 Zielthemen kopiert (Zweig `aufloesen`, in lernen-app enthalten).
- Nachgeprüft per SELECT: 23 von 24 umgezogenen Lernkarten sind live und freigegeben (bruch.brueche, groessen.proportional, stochastik.verknuepft, funktionen.linear, gleichungen.lgs2, funktionen.reihen, bruch.prozent_grundwert, funktionen.quadratisch, funktionen.exponential_log, funktionen.potenz, stochastik.mehrstufig, je 31–46 Aufgaben). Der Vektor-Gegenvektor liegt live in `abbildungen.kongruenz_teil2` (gegenvektor 35, mittelpunkt 30, vektor_koordinaten 26, verketten 31, verschiebung 43 Aufgaben) – er fehlt also nicht.
- Abgleich 5.12. (`origin/helfer-entwurf-abgleich`, `inhalte/plan/entwurf-fluege-abgleich.md`): von 57 Etappen 24 identisch live, 18 inhaltlich abgedeckt, 14 teilweise, 1 fehlt (`groessen.verhaeltnisse/aufteilen`) = 74 % schon live.

Folge: Jede Freigabe der Entwürfe würde live-Inhalt doppeln. Zusätzlich ist die Zuordnung zum Lehrplan nirgends als Haupt-Zuordnung bestätigt. Die Prozentwerte unten messen deshalb nur "handwerklich fertig", nicht "sollte freigegeben werden". Empfehlung: nicht die Einheiten freigeben, sondern die 1 fehlende und die ca. 14 teilweise fehlenden Etappen gezielt in Zielthemen holen (Liste Abschnitt 6).

Bewertete Zweige der Helfer: `origin/helfer-entwurf-pruefung` (Prüfung 5.12.: 10 Themen, 57 Etappen, 2156 Aufgaben; 551 gelesen und blind gelöst, 0 ungeklärte Abweichung, rund 1400 nicht gelesen; 17 Lesefälle) und `origin/helfer-entwurf-abgleich` (Abgleich mit live, Klassen/Lehrplanbelege). Beide sind gründlich und stimmen mit meinen Funden überein; die Dateien der Themen sind seit 5.12. unverändert (mengen-md5 gleich auf beiden Zweigen).

## 1. Identität Datei = Datenbank

- Etappentexte (Titel, Regel, Einstieg, Fehler, Lernziel) md5-identisch DB und Datei bei allen 10 Einheiten; alle Erklärungen (Wörter/Schritte/Merke) per Hash geprüft, dann aus den Dateien gelesen.
- Aufgaben: DB hat 2574 Zeilen, Dateien 2156. Die 418 Mehrzeilen sind alle nicht freigegeben. Freigegeben in der DB: 1911 = 2156 minus 245 gesperrte Übungen (deckt sich mit der Prüfung 5.12.). Mengen: 187 von 187 freigegebenen DB-Hashes stehen im Register. Keine Dubletten (gleiche Frage/Antworten/Lösung) innerhalb einer Einheit.
- Strukturprüfung per SELECT über alle freigegebenen Aufgaben der zehn Einheiten: 0 Auswahlaufgaben ohne Index oder mit Index außerhalb der Optionen, 0 mit weniger als 3 Optionen oder doppelten Optionen, 0 Zahlaufgaben ohne Wert, 0 Lückenaufgaben ohne Lösung, 0 ohne/zu kurzen Lösungsweg, 0 Übungen ohne Tipp, 0 ohne Frage-Text, 0 ohne Punkte, 0 ohne Variantengruppe.

## 2. Übersicht je Einheit (Punkte 1, 2, 4, 6)

DB-Einheiten-ID in Klammern. Etappen in Reihenfolge der Datei. "frei" = freigegeben. Übung S1/S2/S3 = freigegebene Übungen je Stufe.

| Einheit | Schulart / Klasse (Datei; Lehrplan-Beleg) | Etappen | Übung S1/S2/S3 (gesamt) · Test/Korr/Sich/Bonus · gesperrte Übungen |
|---|---|---|---|
| abbildungen.vektoren (69) | RS 7; Beleg RS M7 2 (haupt, ungeprüft) | 6: vektor_bestimmen, bildpunkt, gegenvektor, addition, punkt_berechnen, eigenschaften | 29/39/48 (116) · 6/18/36/12 · 51 |
| funktionen.scharen (71) | RS 8; RS M8 6 (nur neben, Klärungsbedarf) | 6: einsetzen, parallelenschar, bueschel, wirkung, loesung_parameter, sachaufgabe | 36/49/51 (136) · 6/18/36/12 · 21 |
| funktionen.transformation (73) | RS 9 + IB 4; RS M9 7, IB MYP5 (neben) | 6: nach_oben, nach_rechts, strecken, spiegeln, kombiniert, punkte | 35/48/49 (132) · 6/18/36/12 · 25 |
| gleichungen.reinquadratisch (74) | RS 9; RS M9 1 (haupt, ungeprüft), IB MYP4 | 6: schaetzen, grundform, umformen, gerundet, klammer, sachaufgabe | 34/42/50 (126) · 6/18/36/12 · 46 |
| funktionen.umkehr (77) | RS 10 (+IB 4); RS M10 3, IB MYP5 (neben) | 6: umkehrbar, werte, linear, quadratisch, exp_log, spiegeln | 35/47/48 (130) · 6/18/36/12 · 31 |
| mengen.grundbegriffe (78) | IB 1 (Datei) gegen IB MYP3 (lernbereich) – Widerspruch | 5: elemente, schnitt, vereinigung, venn, verstehen | 34/51/42 (127) · 5/15/30/10 · 11 |
| groessen.verhaeltnisse (79) | IB 2; IB MYP2 | 6: kuerzen, gleichwertig, aufteilen, proportion, einheitsrate, aenderung | 34/48/51 (133) · 6/18/36/12 · 31 |
| stochastik.bedingt (82) | IB 4 (Datei) gegen MYP5 (lernbereich) – Widerspruch; kein RS/Gym-Beleg | 6: tafel, formel, baum, unabhaengig, rueckschluss, verstehen | 36/40/49 (125) · 6/18/36/12 · 116 |
| funktionen.folgen (84) | IB 4 (Datei) gegen MYP5 – Widerspruch; kein RS/Gym-Beleg | 5: explizit, rekursiv, arithmetisch, geometrisch, erkennen | 28/41/42 (111) · 5/15/30/10 · 88 |
| finanzen.zinseszins (89) | Zusatz 10; IB MYP4 nur Annahme; kein Beleg | 5: jahr, faktor, formel, rueck, vergleich | 21/30/40 (91) · 5/15/30/10 · 99 |

Zu Punkt 1 (Lehrplan): Alle zehn haben `themenliste.klasse = {}` (stehen in keinem Plan). In `schule.zuordnung` hat nur vektoren (4) und reinquadratisch (1) eine Haupt-Zuordnung, beide "ungeprüft"; alle anderen haben nur "neben, klärungsbedarf" (verhaeltnisse 9, transformation 8, umkehr 4, scharen 3+1, folgen 2, bedingt 2, mengen 2); zinseszins 0. Keine Zuordnung ist auf Etappenebene aufgelöst. Die Sicht `thema_lage_klasse` kennt nur vektoren (RS 7) und reinquadratisch (RS 9). Die Klassenangaben der IB-Einheiten sind laut Abgleich Annahmen (MYP n ≈ Klasse n+5). Für Folgen, Zinseszins, bedingte Wahrscheinlichkeit und Verhältnisse-aufteilen gibt es keinen RS/Gym-Lehrplanbeleg. Ob die Themen den Lehrplanpunkt "vollständig" abdecken, ist deshalb nur für vektoren, reinquadratisch (Wurzelgleichungen der Form x² = c; Klammerform mit drin), umkehr und transformation plausibel, für die übrigen nicht belegbar.

Zu Punkt 2 (Aufbau): Die Reihenfolge der Etappen ist durchweg vom Einfachen zum Zusammengesetzten und nachvollziehbar (z. B. vektoren: bestimmen, Bildpunkt, Gegenvektor, Addition, Punkt berechnen, Eigenschaften). Fehlend bei allen zehn: Eintragungen in `voraussetzung` (0 Zeilen; Maßstab linear 2, quadratisch 3, gleichungen.quadratisch 3), `etappe_text` (0; Maßstab 11/9/8) und keine Einordnung in die Reihenfolge der Themen (in_block 1 je Einheit ist vorhanden). Logisch nötige Voraussetzungen wären z. B. vektoren: Koordinatensystem; scharen: funktionen.linear; transformation/umkehr: funktionen.quadratisch/linear; reinquadratisch: Wurzel; zinseszins: Prozent + Potenz; bedingt: stochastik.mehrstufig.

## 3. Aufgabenmengen und Antwortformen gegen die Hausregeln (Punkt 4)

Hausregeln (`inhalte/plan/aufgaben-vorgaben.md`): je Etappe Stufe 1 mindestens 4 Aufgaben aus 2 Typen, Stufe 2 mindestens 6 aus 3, Stufe 3 mindestens 8 aus 4; fest 18 Übung, 1 Test, 3 Korrektur, 6 Sicherung je Etappe.

Ergebnis: alle zehn Einheiten erfüllen die Mindestmengen je Etappe, Tests/Korrektur/Sicherung ebenfalls, liegen aber am Minimum (je Etappe im Mittel 18–25 freigegebene Übungen).

Maßstäbe (zwei gut gebaute freigegebene Einheiten):
- funktionen.linear (11 Etappen): Übungen 80/117/136 = 333 (Ø 30 je Etappe), Test 22, Korrektur 61, Sicherung 102, Bonus 22; Etappen-Minimum S1 5, S2 9, S3 10, Test mindestens 2, Korrektur mindestens 5, Sicherung mindestens 8.
- funktionen.quadratisch (9 Etappen): Übungen 78/91/87 = 256 (Ø 28), Test 9, Korrektur 27, Sicherung 54, Bonus 18. gleichungen.quadratisch (8 Etappen): 65/90/78 = 233, 8/24/48/16.
- Die Entwürfe haben dasselbe Test/Korr/Sich-Gerüst wie quadratisch (1/3/6 je Etappe); bei Übungen liegen sie je Etappe um 2 bis 10 niedriger. Am dünnsten: zinseszins (Ø 18 je Etappe, S1 nur 21 gesamt), folgen, vektoren.

Antwortformen der freigegebenen Übungen (zahl/auswahl/lücken):

| Einheit | zahl | auswahl | lücken | Auffälligkeit |
|---|---|---|---|---|
| vektoren | 16 | 31 | 69 | wenig Zahlaufgaben |
| scharen | 74 | 39 | 23 | |
| transformation | 22 | 43 | 67 | Typ "transfer" nur 2 |
| reinquadratisch | 48 | 41 | 37 | ausgewogen |
| umkehr | 43 | 52 | 35 | ausgewogen |
| mengen | 64 | 60 | 3 | fast keine Lücken |
| verhaeltnisse | 73 | 31 | 29 | |
| bedingt | 43 | 35 | 47 | Typ "prüfung" 0, "parameter" 1–2 |
| folgen | 84 | 18 | 9 | einseitig, "prüfung" 0, "parameter" 1–2 |
| zinseszins | 64 | 24 | 3 | einseitig, "parameter" 1–2 |
| Maßstab linear | 151 | 108 | 69 (+5 Bedingung) | |
| Maßstab quadratisch | 87 | 81 | 88 | |
| Maßstab gleichungen.quadratisch | 85 | 54 | 94 | |

Texteingabe, Markierung und Bedingungs-Antworten kommen in keinem Entwurf vor. Tipp und Lösungsweg sind bei allen freigegebenen Übungen vorhanden (100 %; Test/Korrektur/Sicherung haben designbedingt keinen Tipp, aber Lösungsweg).

Fehlbilder, Regelzuordnung (Punkt 6): `aufgabe_fehlbild` 0, `aufgabe_regel` 0, `aufgabe_vtest` 0 bei allen zehn. Maßstab: funktionen.linear 127 Regelzuordnungen, 125 Aufgaben mit Fehlbild (345 Fehlbilder), quadratisch 40/43 (126), gleichungen.quadratisch 40/42 (120). Im Gesamtsystem haben 86 von 95 freigegebenen Einheiten Regelzuordnungen und 91 Fehlbilder. Das ist keine harte Freigabesperre, aber eine Lücke gegenüber dem Maßstab (Größe: groß, siehe Abschnitt 6; läuft über das Paket RB-S, nicht von Hand).

## 4. Erklärungen (Punkt 3)

Alle Erklärungen aller 59 Etappen (Regel, Wörter, Schritte, Merke, Fehler) wurden gelesen. Sie sind vorhanden, im Ton kindgerecht (Alltagsbeispiele, Wörterliste, Fehler-Kästen). Alle Zahlenbeispiele in den Erklärungen wurden nachgerechnet und stimmen (Vektoren, Schablonen, Wurzeln, Logarithmus, Zinseszins 1,02⁶ ≈ 1,126162 → 5 630,81 €, 1,07¹¹ ≈ 2,105, 0,8⁴ ≈ 0,41, 1,05¹⁵ u. a.). Funde (wörtlich):

| Einheit / Etappe | Fund | Größe |
|---|---|---|
| zinseszins E2 (Wörter) | „Wachstumsfaktor q = q = 1 + p/100“ – doppeltes „q =“ | klein |
| zinseszins E5 | Titel „Angebote vergleichen“, Inhalt behandelt nur Verdopplung; Aufgaben vergleichen aber Angebot A/B. Wörter: „einfachen Zinsen = jedes Jahr Zinsen nur vom Startkapital“ (Kasus) | mittel |
| scharen E5 (Regel) | „Wann ist der Term mit k gleich 0? Dann gibt es ⟦keine Lösung⟧.“ gegen Merke „Wird der Faktor vor x null, gibt es keine oder unendlich viele Lösungen.“ – Regel zu allgemein (Hausregel A.11) | klein |
| reinquadratisch E2 (Regel) | nennt a = 0 nicht (steht nur in den Schritten) | klein |
| umkehr E3 (Regel) | f⁻¹(x) = (x − t) : m ohne Bedingung m ≠ 0 | klein |
| folgen E5 | „Man braucht ⟦mindestens drei Glieder⟧“ – zu allgemein | klein |
| bedingt E4 (Fehler) | „A und B können nie zusammen eintreten, also unabhängig“ – gilt nur für P > 0 | klein |
| bedingt E3 (baum) | lehrt nur Pfad-Multiplikation; Pfadsumme und Gegenereignis fehlen, obwohl Aufgaben (Prüfung 5.12. #77 #81 #82 #86 #92 (Test) #93 #95) sie brauchen | mittel |
| vektoren E6 (Schritte) | „⟦4 lang⟧“, „⟦6 Kästchen⟧“ nur mit Bild prüfbar | klein |
| reinquadratisch E1 | bereitet Aufgabe 35740 (√0,25 > 0,25) nicht vor (nur 49 < 55 < 64), Hausregel A.1 | klein |

Es gibt keinen fachlichen Fehler in den Erklärungen; die Funde sind Ungenauigkeiten der Regelformulierung.

## 5. Rechen-Stichprobe (Punkt 5)

Vollständig nachgerechnet: 90 Aufgaben (9–10 je Einheit), Pool Übung, ohne Grafik/Tabelle. Je Aufgabe Lösung und Lösungsweg unabhängig neu gerechnet; bei Auswahlaufgaben jede Option einzeln (siehe Anhang A, Spalte Rechnung). Ergebnis: 0 Abweichungen zwischen Lösung und eigener Rechnung, 0 Rechenfehler. Auswahl der Aufgaben nach `md5(id||'h3')`, damit sie nicht handverlesen sind.

Befunde ohne Rechenfehler:
- 35544 (vektoren, bildpunkt): Lesart "fünfmal verschoben" ergibt 5 oder 6 Dreiecke; der Lösungsweg nimmt 6. Mehrdeutig, klein.
- 35519 (vektoren): Lösungsweg „zweite Koordinaten abgezogen statt addiert“ ungenau – beide Koordinaten wurden subtrahiert, Ergebnis (8|−6) (Hausregel B.12). klein.
- 35740 (reinquadratisch): siehe Abschnitt 4. klein.
- 30287 (mengen): Weg-Zusatz „wenn alle mindestens eins fahren“ ist unnötig. klein.
- 35732 (reinquadratisch): Option „x = 0,3“ unvollständig (beabsichtigtes Fehlbild, in Ordnung).

Ausdrücklich NICHT nachgerechnet:
- alle Aufgaben mit Grafik oder Tabelle (freigegeben: 3/11/8/0/22/28/1/52/0/0 in der Reihenfolge der Tabelle oben, zusammen 125);
- alle Pools außer Übung (Test, Korrektur, Sicherung, Bonus) – in der Stichprobe nicht enthalten, Test-Befunde stammen nur aus der Prüfung 5.12.;
- ca. 95 % der 1911 freigegebenen Übungen/Aufgaben und alle 245 gesperrten;
- die Prüfung 5.12. hat 551 Aufgaben blind gelöst (485 Vorrang + 49 Tests + 17 Lesefälle); diese Arbeit habe ich nicht wiederholt, nur übernommen;
- die Nachrechnung über das Feld `c` in `tools/inhalt_pruefen.py` (190/169/167/174/149/96/193/158/152/161 von 235/224/222/239/227/194/230/214/182/189 Aufgaben) ist generatorintern und gilt nicht als unabhängige Rechnung.

Aus der Prüfung 5.12. übernommene und von mir in der Live-DB bestätigte Aufgabenmängel:
- mengen/venn: die Antwort steht im Diagramm-Beschriftungstext (Gesamtzahl „N Kinder/Jugendliche“, Frage „insgesamt“): DB-IDs 21513 (Korrektur), 21544 (Sicherung), 21577 (Übung S2), 21600 (Korrektur), 21606 (TEST, „33 Jugendliche“ – einziger Test der Etappe venn, also ist die Etappe bis zu einem Ersatz-Test nicht freigabefähig), 21626 (Sicherung); die Prüfung nennt außerdem #117, #141, #142, #147, #148.
- verhaeltnisse 35940 (gleichwertig, Übung S2, freigegeben): Text „Ein Bild zeigt 2 Becher Mehl und 1 Becher Milch“, Tipp „Lies erst das Verhältnis am Bild ab.“ – ohne Bild (Prüfung: verhaeltnisse#52). Das Bild fehlt in einer freigegebenen Aufgabe.
- umkehr #162 „f(x) = 2ˣ⁻¹. Berechne f⁻¹(16).“ und #188 (Bonus) „Für welches x gilt 2ˣ = 4ˣ⁻¹?“: Schreibweise mehrdeutig (^(x−1) gegen ^x − 1).
- zinseszins #160 (Stufe 3): Angebot A 1,6 gegen B ≈ 1,601; eigene Rechnung 1,04¹² = 1,60103 gegen 1,6; Antwort 12 korrekt, aber knapp.
- nicht neu geprüft (aus Prüfung 5.12.): umkehr#172 zwei vertretbare Optionen; transformation#185 (Fläche/Umfang), #155 (Tipp nennt Spiegeln); reinquadratisch#156 künstliches Eingabeformat, sechs fast gleiche „Anzahl Lösungen x² = −N“; Stufe zu hoch: umkehr#186, #170; transformation#3, #10, #12, #22; reinquadratisch#46, #72, #197; mengen#91, #110; Beschriftungen überlappen.

## 6. Technische Prüfungen (Punkt 7) und Fehlliste (Punkt 8)

Lokal gelaufen, nur lesend (erzeugte Dateien wieder zurückgesetzt):
- `tools/inhalt_pruefen.py` auf die zehn Dateien: Exit 0, alle "OK", 142 Hinweise (V-L/V-K/V-Z/V-D); "gleich gebaut hintereinander" 0.
- `tools/aufgaben_register.py --schreiben` (30 840 Zeilen) und `tools/aufgaben_technik.py --schreiben`: 0 FEHLER in allen zehn Themen. Lesefälle 17 gesamt (wie 5.12.): scharen T6 1; transformation T4 1; umkehr T6 9 + T4 1; verhaeltnisse T6 2 + T4 1; folgen T6 1 + T4 1; zinseszins T5_STELLEN 1. IP_WARN-Hinweise: vektoren 7, scharen 43, transformation 13, reinquadratisch 15, umkehr 7, mengen 8, verhaeltnisse 17, bedingt 15, folgen 5, zinseszins 5.
- `tools/aufgaben_kennzahlen.py` (ohne Live-Stand): "Etappen voll/alle" bei allen zehn voll.
- Die üblichen Paketprüfungen würden also technisch bestehen. Sie prüfen aber weder Doppelung mit live noch Lehrplan-Haupt-Zuordnung noch Fehlbilder/Regeln als Pflicht.

Was bis zur Freigabe fehlt (Größen: klein = unter 1 Std., mittel = einige Stunden, groß = Paket):

| Lücke | betrifft | Größe |
|---|---|---|
| Entscheidung: Entwürfe stilllegen oder fehlende Etappen in Zielthemen holen (Widerspruch zu 18.11.) | alle | klein (Entscheidung), danach mittel je Thema |
| Lehrplan-Haupt-Zuordnung und Prüfstatus, Klassen (Datei gegen lernbereich) | alle, am meisten zinseszins, bedingt, folgen, mengen | mittel |
| `voraussetzung` und `etappe_text` anlegen | alle | klein bis mittel |
| Fehlbilder und Regelzuordnung (RB-S) | alle | groß |
| Ersatz für Aufgaben mit Antwort im Diagramm-Label (u. a. Test 21606) | mengen | mittel |
| Bild fehlt (35940), mehrdeutige Schreibweisen (#162, #188), Lesart 35544 | verhaeltnisse, umkehr, vektoren | klein |
| Pfadsumme/Gegenereignis in der Erklärung baum oder Aufgaben anpassen; 116 gesperrte Übungen klären | bedingt | mittel bis groß |
| Etappe zinseszins/vergleich: Titel und Inhalt angleichen; 99 gesperrte Übungen, nur 21 Übungen S1 | zinseszins | mittel |
| Erklärungs-Feinschliff (Abschnitt 4) | 7 Einheiten | klein |
| Die rund 1400 nie gelesenen Aufgaben und alle Bild-Aufgaben durchsehen | alle | groß |
| Aufgabenzahl auf Maßstab-Niveau (Ø 28–30 je Etappe) | alle, am meisten zinseszins, folgen, vektoren | groß |

## 7. Reifegrad (Schätzung, nur "handwerklich fertig")

Grundlage: technische Prüfung 100 %, Mindestmengen 100 %, Stichprobe fehlerfrei, aber Zuordnung/Voraussetzung/Fehlbilder/Regeln 0 %, rund 95 % der Aufgaben nicht unabhängig geprüft.

| Einheit | Reifegrad | Begründung |
|---|---|---|
| reinquadratisch | 70 % | eigener Lehrplanpunkt (haupt), keine Bilder, wenige Mängel; 4 von 6 Etappen live gedeckt |
| vektoren | 68 % | Lehrplan RS 7 (haupt); Gegenvektor live in kongruenz_teil2; 51 gesperrt |
| umkehr | 66 % | RS 10 belegt; mehrdeutige Schreibweise und Stufenfragen |
| transformation | 65 % | RS 9/10 belegt; parameter/transfer dünn; 4 Etappen live in quadratisch |
| scharen | 60 % | nur neben-Zuordnung; Regel E5 ungenau |
| verhaeltnisse | 58 % | Bild fehlt in einer freigegebenen Aufgabe, aufteilen live fehlend |
| mengen | 55 % | Test der Etappe venn mit Antwort im Diagramm; Klasse widersprüchlich |
| folgen | 50 % | kein Lehrplanbeleg, 88 gesperrt, einseitige Antwortformen |
| zinseszins | 45 % | kein Lehrplanbeleg, 99 gesperrt, nur 91 Übungen, Etappe vergleich |
| bedingt | 42 % | kein Beleg, 116 gesperrt, Pfadsumme ungelehrt |

Am schnellsten freigabefähig (falls entgegen 18.11. freigegeben würde): gleichungen.reinquadratisch, abbildungen.vektoren, funktionen.umkehr (knapp vor transformation).

---

## Anhang A – Rechen-Nachweis (Ausgabe von `tools/h3_nachweis/nw_*.py`)

Je Zeile: Aufgaben-ID (DB), Etappe/Stufe, Aufgabe, Rechnung, Ergebnis gegenüber Soll. Bei Auswahl: je Option wahr/falsch mit Begründung. Leere Klammern "()" bedeuten: Option ist ohne Besonderheit offensichtlich falsch, keine eigene Begründung notiert.

### nw_vek_sch_tra.py

| 20188 | vek/addition S1 | auswahl Summe (6|8)+(7|4) | 0:falsch (falsch) | 1:WAHR (6+7=13, 8+4=12) | 2:falsch (Differenz) | 3:falsch (Produkt) -> wahr=[1]; Soll index=1; OK |
| 20061 | vek/bildpunkt S1 | auswahl P(7|-5)+v(7|-6) | 0:WAHR ((14, -11)) | 1:falsch (wuerde P-v sein: (0, 1)) | 2:falsch () | 3:falsch () -> wahr=[0]; Soll index=0; OK |
| 35544 | vek/eigenschaften S3 | zahl Fries 6 cm2, 5 mal verschoben (Original+5 Bilder) | 6 cm2 * (1+5) = 36 -> 36; Soll 36; OK |
| 35544 | vek/eigenschaften S3 | BEFUND | Lesart: „fünfmal verschoben“ ergibt 6 Dreiecke (Original + 5 Bilder); wer 5 Dreiecke liest, kommt auf 30. Der Text sagt es nicht ausdrücklich; Lösungsweg tut es. Grenzfall, kein Rechenfehler. |
| 20204 | vek/gegenvektor S2 | auswahl P'(5|1), v=(5|1): Urpunkt | 0:falsch (waere P'+v: (10, 2)) | 1:WAHR (P'-v=(0|0)) | 2:falsch () | 3:falsch (waere -v) -> wahr=[1]; Soll index=1; OK |
| 29166 | vek/punkt_berechnen S3 | zahl C=D+AB=(x+5|4) auf y-Achse: x+5=0 | C = D + AB = (x+5 | 3+1); x+5=0 -> x=-5 -> -5; Soll -5; OK |
| 29159 | vek/vektor_bestimmen S3 | zahl AB=(x-1|2x-3) waagrecht: 2x-3=0 | 2x-3=0 -> x=3/2 -> 1.5; Soll 1.5; OK |
| 29151 | vek/bildpunkt S3 | zahl P'(x+3|2x-1) auf x-Achse | 2x-1=0 -> x=1/2 -> 0.5; Soll 0.5; OK |
| 29156 | vek/punkt_berechnen S3 | auswahl 4. Ecke: welcher Punkt ist KEINE der drei Moeglichkeiten | 0:falsch (Moeglichkeiten [(-1, -3), (1, 3), (9, 3)]) | 1:falsch (Moeglichkeiten [(-1, -3), (1, 3), (9, 3)]) | 2:falsch (Moeglichkeiten [(-1, -3), (1, 3), (9, 3)]) | 3:WAHR (Moeglichkeiten [(-1, -3), (1, 3), (9, 3)]) -> wahr=[3]; Soll index=3; OK |
| 35519 | vek/addition S3 | auswahl (3|-2)+(-5|4) = (8|-6)?  | 0:falsch (richtig ist (-2, 2)) | 1:falsch () | 2:WAHR ((-2, 2)) | 3:falsch () -> wahr=[2]; Soll index=2; OK |
| 35519 | vek/addition S3 | BEFUND | Lösungsweg sagt „zweite Koordinaten abgezogen statt addiert“. Gerechnet: (3|−2) − (−5|4) = (8|−6), also wurden BEIDE Koordinaten abgezogen (der ganze Vektor subtrahiert). Beschreibung des Fehlwegs ungenau (Hausregel B.12). |
| 20459 | sch/bueschel S2 | zahl y=m(x+1)+4 durch Q(-3|3,5) | 3,5 = m*(-2)+4 -> m = (-0,5)/(-2) -> 0.25; Soll 0.25; OK |
| 20405 | sch/einsetzen S1 | auswahl y=3x+k, k=5 | 0:falsch (Vorzeichen) | 1:falsch (k addiert zu 3) | 2:WAHR (nur k ersetzt) | 3:falsch (vertauscht) -> wahr=[2]; Soll index=2; OK |
| 20465 | sch/loesung_parameter S3 | auswahl (k+4)x=5, Loesungsanzahl | 0:falsch (k=-4: 0*x=5 hat keine) | 1:falsch (k=-4: 0=5 unmoeglich, also keine, nicht unendlich) | 2:WAHR (0*x=5 unmoeglich) | 3:falsch (k=0: 4x=5 hat x=5/4) -> wahr=[2]; Soll index=2; OK |
| 20496 | sch/parallelenschar S1 | zahl y=-5x+t durch P(-1|-1) | -1 = -5*(-1)+t = 5+t -> t=-6 -> -6; Soll -6; OK |
| 20511 | sch/sachaufgabe S1 | zahl 30 EUR + 55 EUR/h, 3 h | 55*3+30 -> 195; Soll 195; OK |
| 35614 | sch/wirkung S3 | zahl y=(k-1)x+2 durch P(3|8), Nullstelle | 8=(k-1)*3+2 -> k-1=2; 2x+2=0 -> x=-1 -> -1; Soll -1; OK |
| 20355 | sch/parallelenschar S3 | auswahl y=-2,5x+t, P(-5|-7): t=5,5? | 0:WAHR (t = -7 - (-2,5)*(-5) = -7 - 12,5 = -19.5) | 1:falsch () | 2:falsch () | 3:falsch () -> wahr=[0]; Soll index=0; OK |
| 20443 | sch/einsetzen S2 | zahl y=-2x+1 bei x=-6 | -2*(-6)+1 -> 13; Soll 13; OK |
| 35602 | sch/loesung_parameter S2 | zahl 2x+4=3x | x=4 -> 4; Soll 4; OK |
| 20725 | tra/kombiniert S2 | zahl 3(x-4)^2-6 bei x=3 | 3*1-6 -> -3; Soll -3; OK |
| 35689 | tra/nach_oben S3 | auswahl y=x^2-4 "4 nach oben"? | 0:falsch (-4 verschiebt nach unten) | 1:falsch () | 2:WAHR (x^2-4 bei x=0 gibt -4) | 3:falsch () -> wahr=[2]; Soll index=2; OK |
| 30177 | tra/nach_rechts S3 | auswahl (x+5)^2 "5 nach rechts"? | 0:WAHR (x+5=0 -> x=-5) | 1:falsch () | 2:falsch () | 3:falsch () -> wahr=[0]; Soll index=0; OK |
| 20820 | tra/punkte S2 | zahl g(x)=2f(x-4)+2, P(-4|-3) -> P' | x:-4+4=0; y:2*(-3)+2=-4 ; Option P(0|-4) -> -4; Soll -4; OK |
| 20702 | tra/spiegeln S3 | auswahl welche Parabel bleibt bei Spiegelung an der y-Achse gleich | 0:falsch (Scheitel d=-1) | 1:falsch (Scheitel d=-1) | 2:WAHR (Scheitel d=0) | 3:falsch (Scheitel d=-1) -> wahr=[2]; Soll index=2; OK |
| 35683 | tra/strecken S3 | zahl 2x^2=8 -> x=+-2, Abstand 4 | x=+-2; 2-(-2) -> 4; Soll 4; OK |
| 20719 | tra/kombiniert S2 | auswahl 4 links, 4 oben: S(-4|4) | 0:falsch (a=-1) | 1:falsch (Scheitel (4|4)) | 2:WAHR (S(-4|4)) | 3:falsch () -> wahr=[2]; Soll index=2; OK |
| 20759 | tra/nach_oben S2 | zahl x^2-6 bei x=2 | 4-6 -> -2; Soll -2; OK |
| 35695 | tra/strecken S3 | zahl Schuessel y=a x^2: x=30,y=9 | a=9/900 -> 0.01; Soll 0.01; OK |
ABWEICHUNGEN: []

### nw_rein_umk.py

| 20867 | rein/gerundet S2 | zahl x^2=233, negative Loesung | -sqrt(233) = 15.2643 -> -15.26; Soll -15.26; OK |
| 20877 | rein/sachaufgabe S2 | zahl a^2=136 | sqrt(136) = 11.6619 -> 11.7; Soll 11.7; OK |
| 20941 | rein/sachaufgabe S3 | auswahl Kreisbeet 250 m2: r=sqrt(250)? | 0:WAHR (r=sqrt(250/pi)=8.921) | 1:falsch (sqrt(250)=15.811 ist nicht r) | 2:falsch (79,6 = 250/pi = r^2) | 3:falsch () -> wahr=[0]; Soll index=0; OK |
| 30205 | rein/gerundet S2 | zahl Quadrat gleich Rechteck 6x15 | sqrt(90)=9.4868 -> 9.49; Soll 9.49; OK |
| 35706 | rein/umformen S3 | zahl x^2+4*9=100 | x^2=64 -> 8; Soll 8; OK |
| 35710 | rein/klammer S2 | zahl (x+2)^2=25 | x+2=5 (positiv) -> 3; Soll 3; OK |
| 35716 | rein/grundform S2 | zahl x=-0,7 -> a=(-0,7)^2 | 0,49 -> 0.49; Soll 0.49; OK |
| 35732 | rein/grundform S2 | auswahl x^2=0,09 | 0:falsch (0,03^2=0.0009) | 1:falsch (0,3^2=0,09 stimmt, aber -0,3 fehlt: Loesungsmenge unvollstaendig) | 2:WAHR (0,3^2=0,09) | 3:falsch (a>0) -> wahr=[2]; Soll index=2; OK |
| 35740 | rein/schaetzen S3 | auswahl sqrt(0,25)>0,25? | 0:WAHR (sqrt(0,25)=0,5) | 1:falsch (Gegenbeispiel 0,25) | 2:falsch () | 3:falsch (laesst sich ausrechnen) -> wahr=[0]; Soll index=0; OK |
| 35740 | rein/schaetzen S3 | BEFUND | Die Aufgabe (Wurzel einer Zahl zwischen 0 und 1 ist größer als die Zahl) wird in der Erklärung der Etappe „Wurzeln einschätzen“ nicht vorbereitet (dort nur 49 < 55 < 64). Hausregel A.1: Wissen muss in der Aufgabe oder Erklärung stehen. Grenzfall, kein Rechenfehler. |
| 21347 | umk/linear S3 | auswahl f=-0,25x-1,75, g=-4x-1,75, Probe x=-4 | 0:falsch (echte Umkehrfunktion ist y=-4x-7, nicht 4x+1,75) | 1:WAHR (f(-4)=-0.75, g(-0,75)=1.25) | 2:falsch (Probe misslingt) | 3:falsch (Probe moeglich) -> wahr=[1]; Soll index=1; OK |
| 21386 | umk/spiegeln S2 | auswahl P(1|5),Q(5|2) auf f: Punkt auf f^-1 | 0:falsch (Q selbst; f^-1 hat (2|5) und (5|1)) | 1:WAHR (Koordinaten von Q vertauscht) | 2:falsch (P selbst) | 3:falsch (Punktspiegelung am Ursprung) -> wahr=[1]; Soll index=1; OK |
| 21402 | umk/exp_log S3 | auswahl Umkehrfunktion von 10^x+3 | 0:falsch (f(lg x -3)... x=10^y+3 -> y=lg(x-3)) | 1:WAHR (10^lg(x-3)+3 = x) | 2:falsch () | 3:falsch () -> wahr=[1]; Soll index=1; OK |
| 21492 | umk/quadratisch S1 | auswahl Umkehrfunktion x^2 (x>=0) | 0:falsch () | 1:falsch () | 2:WAHR (sqrt(x)^2=x) | 3:falsch () -> wahr=[2]; Soll index=2; OK |
| 21494 | umk/exp_log S1 | zahl log_3 3 | 3^1=3 -> 1; Soll 1; OK |
| 30183 | umk/werte S3 | zahl f=3x-5, f^-1(x)=(x+5)/3; f(x)=f^-1(x): 9x-15=x+5 | 8x=20 -> x=2,5; Probe f(2,5)=2,5 -> 2.5; Soll 2.5; OK |
| 30186 | umk/werte S3 | auswahl f=0,5x+2: f^-1(x)=2x-4 = 2x? | 0:falsch (f^-1(4)=4 != 8) | 1:falsch (f^-1(2)=0 != 4) | 2:WAHR (2x-4=2x -> -4=0 unmoeglich) | 3:falsch () -> wahr=[2]; Soll index=2; OK |
| 35857 | umk/linear S2 | zahl f=4x+8, f^-1(x)=(x-8)/4, f^-1(0) | (0-8)/4 -> -2; Soll -2; OK |
| 35876 | umk/umkehrbar S1 | auswahl x^2: y=9 zweimal, umkehrbar? | 0:falsch (Frage der Funktion) | 1:WAHR (x=3 und x=-3 geben 9) | 2:falsch () -> wahr=[1]; Soll index=1; OK |
ABWEICHUNGEN: []

### nw_men_ver_bed.py

| 21498 | men/schnitt S2 | zahl A=13..24, B=Quadratzahlen<=24 | B=[1, 4, 9, 16], A∩B=[16] -> 1; Soll 1; OK |
| 21527 | men/vereinigung S2 | zahl 9+18-5 | 9+18-5 -> 22; Soll 22; OK |
| 21607 | men/schnitt S1 | zahl A={5,10,15,20},B={1,2,4,5,10,20} | A∩B=[5, 10, 20] -> 3; Soll 3; OK |
| 21611 | men/verstehen S3 | auswahl n(A)=12,n(B)=8,n(A∩B)=2: Tom 12+8 | 0:falsch (12+8-2=18) | 1:falsch (Gegenbeispiel: Schnitt nicht leer) | 2:WAHR (12+8-2=18) | 3:falsch () -> wahr=[2]; Soll index=2; OK |
| 30283 | men/venn S3 | zahl 40 Gaeste, 25 Fleisch, 22 Gemuese, alle mind. eins | beides=25+22-40=7; nur Gemuese=22-7 -> 15; Soll 15; OK |
| 30284 | men/elemente S3 | auswahl Menge gleich {2;4;6} | 0:falsch (hat 8) | 1:falsch (fehlt 6) | 2:WAHR (gleiche Elemente, Reihenfolge egal) | 3:falsch (hat 7) -> wahr=[2]; Soll index=2; OK |
| 30285 | men/elemente S3 | auswahl Zahl mit genau 5 Teilern | 0:WAHR (Teiler [1, 2, 4, 8, 16]) | 1:falsch (Teiler [1, 2, 3, 4, 6, 12]) | 2:falsch (Teiler [1, 2, 5, 10]) | 3:falsch (Teiler [1, 3, 5, 15]) -> wahr=[0]; Soll index=0; OK |
| 30287 | men/venn S3 | zahl 25 Kinder, 18 Rad, 14 Roller: mindestens beides | max(0,18+14-25)=7 -> 7; Soll 7; OK |
| 30287 | men/venn S3 | BEFUND | Lösungsweg setzt „wenn alle mindestens eins fahren“ voraus, das ist für die Untergrenze 7 gar nicht nötig (Vereinigung ≤ 25 genügt). Der Satz ist überflüssig, nicht falsch. |
| 35888 | men/vereinigung S3 | zahl Hotel: 12 EN, 8 FR, 5 beides, 3 keine | 12+8-5+3 -> 18; Soll 18; OK |
| 21673 | ver/einheitsrate S3 | auswahl Kaffee A 1000 g 8,70 EUR, B 250 g 4 EUR | 0:falsch (B 4:2,5=1.60 EUR/100g) | 1:falsch () | 2:WAHR (A 8,70:10=0,87 EUR/100g) -> wahr=[2]; Soll index=2; OK |
| 21692 | ver/proportion S2 | zahl Massstab 1:50000, 9 cm | 9*50000 cm = 450000 cm = 4,5 km -> 4.5; Soll 4.5; OK |
| 21754 | ver/gleichwertig S1 | zahl 5:8=45:x | 45/5=9 -> 8*9 -> 72; Soll 72; OK |
| 21770 | ver/einheitsrate S2 | zahl 250 g 8,25 EUR je 100 g | 8,25:2,5 -> 3.3; Soll 3.3; OK |
| 30252 | ver/kuerzen S3 | zahl 2:3, +2 Maedchen -> 1:1 | 2k+2=3k -> k=2; 4+6 -> 10; Soll 10; OK |
| 30261 | ver/aenderung S3 | zahl 30-2t=24-t | t=6; Hoehe 18 cm -> 6; Soll 6; OK |
| 30269 | ver/aenderung S2 | zahl (3000-9000):20 | -6000:20 -> -300; Soll -300; OK |
| 30276 | ver/aufteilen S3 | zahl Umfang 64, 5:3 | l+b=32, 8 Teile -> 4 cm; l=5*4 -> 20; Soll 20; OK |
| 35927 | ver/aufteilen S3 | zahl 240 EUR im Verhaeltnis 5:10:15 | 240/6=40; 2*40 -> 80; Soll 80; OK |
| 35940 | ver/gleichwertig S2 | auswahl Mehl:Milch=2:1, gleichwertig | 0:falsch (=2/3) | 1:falsch (=1/2) | 2:WAHR (=2) | 3:falsch (=4/3) -> wahr=[2]; Soll index=2; OK |
| 22170 | bed/formel S2 | zahl P(B)*P(A|B) | 0,02*0,9 -> 0.018; Soll 0.018; OK |
| 31287 | bed/verstehen S1 | auswahl 30 % der Zugfahrer zu spaet | 0:falsch (ohne Bedingung) | 1:falsch (Schnitt, nicht bedingt) | 2:falsch (Bedingung vertauscht) | 3:WAHR (Gruppe Zug hinter dem Strich) -> wahr=[3]; Soll index=3; OK |
| 31309 | bed/baum S3 | zahl r/10*(r-1)/9=1/45 | r(r-1)=2 -> Probieren r in 0..10: [2] -> 2; Soll 2; OK |
| 31336 | bed/rueckschluss S2 | zahl 1000 Pflanzen, 500 gesund, 5 % | 500*0,05 -> 25; Soll 25; OK |
| 31357 | bed/formel S3 | zahl P(A)=P(A∩B):P(B|A) | 0,1:0,2; Probe P(B)=0.125, P(A|B)=0.8 -> 0.5; Soll 0.5; OK |
| 31367 | bed/baum S3 | auswahl 4 weisse von 9: mit oder ohne Zuruecklegen groesser | 0:falsch (beides exakt berechenbar) | 1:WAHR (16/81=0.1975 > 1/6=0.1667) | 2:falsch () | 3:falsch () -> wahr=[1]; Soll index=1; OK |
| 31376 | bed/unabhaengig S3 | zahl P(A)P(B)*500 | 0,8*0,4*500 -> 160; Soll 160; OK |
| 35164 | bed/tafel S1 | auswahl P(Brille|Rad): durch welche Gruppe teilen | 0:falsch (das waere P(Rad|Brille)) | 1:falsch (Zaehler) | 2:falsch (Gesamtmenge) | 3:WAHR (Bedingung Rad) -> wahr=[3]; Soll index=3; OK |
| 35165 | bed/tafel S3 | auswahl 20 von 50 Radfahrern mit Brille, 80 Brillentraeger gesamt | 0:WAHR (20:50=0.4) | 1:falsch (20:80=0,25 ist P(Rad|Brille)) | 2:falsch () | 3:falsch () -> wahr=[0]; Soll index=0; OK |
| 35190 | bed/rueckschluss S2 | zahl 1000 Naechte: 50*0,98+950*0,02 | 49+19 -> 68; Soll 68; OK |
ABWEICHUNGEN: []

### nw_fol_zin.py

| 29883 | fol/erkennen S3 | auswahl Folge zugleich arithmetisch und geometrisch? | 0:falsch (Quotienten 2; 1,5; 1,33 verschieden -> nur arithmetisch) | 1:falsch (Differenzen 1;2;4 verschieden -> nur geometrisch) | 2:WAHR (Differenzen 0, Quotienten 1) | 3:falsch (Gegenbeispiel 5;5;5) -> wahr=[2]; Soll index=2; OK |
| 29885 | fol/erkennen S3 | auswahl geometrisch a1=5,q=2: a5=(5*2)^4? | 0:falsch (5*2^4=80) | 1:falsch (arithmetisch) | 2:WAHR (a5=a1*q^(n-1)) | 3:falsch ((5*2)^4=10000, aber a1*q^4 = 80) -> wahr=[2]; Soll index=2; OK |
| 29892 | fol/rekursiv S2 | zahl a1=5,a_{n+1}=2a_n-3: [5, 7, 11, 19] | a4=19 -> 19; Soll 19; OK |
| 29895 | fol/arithmetisch S3 | zahl 64;55;46; erstes negatives Glied | a9 = -8 -> -8; Soll -8; OK |
| 29927 | fol/geometrisch S3 | zahl a2=3,a4=27: q^2=9,q=3 | a1=3:3 -> 1; Soll 1; OK |
| 29940 | fol/geometrisch S2 | zahl 1;-3;9;-27 a9 | (-3)^8 -> 6561; Soll 6561; OK |
| 29994 | fol/arithmetisch S2 | zahl a1=-2,a5=18 | d=(18+2):4 -> 5; Soll 5; OK |
| 29997 | fol/explizit S3 | zahl 2n^2-4>100 | a7=94, a8=124 -> 8; Soll 8; OK |
| 35218 | fol/rekursiv S3 | zahl a_{n+1}=2a_n-1, a4=17 | a3=(17+1)/2=9, a2=5, a1=3; Probe 3->5->9->17 -> 3; Soll 3; OK |
| 23109 | zin/jahr S1 | zahl 1200 EUR 4 % | 1200*0,04 -> 48; Soll 48; OK |
| 23118 | zin/vergleich S2 | zahl 1,04^n>=2 | 1,04^17=1.9479, 1,04^18=2.0258 -> 18; Soll 18; OK |
| 29640 | zin/rueck S3 | zahl 10000 : 1,03^4 | 10000/1,03^4=8884.8705 -> 8884.87; Soll 8884.87; OK |
| 29675 | zin/rueck S2 | zahl 1764 : 1,05^2 | 1764/1,1025 -> 1600; Soll 1600; OK |
| 29686 | zin/formel S3 | zahl Zinsen im 6. Jahr: K5*0,05 | K5=12762.8156; *0,05=638.1408 -> 638.14; Soll 638.14; OK |
| 29719 | zin/faktor S1 | zahl q=1+12/100 | 1,12 -> 1.12; Soll 1.12; OK |
| 35386 | zin/jahr S3 | auswahl 1000 EUR 2 Jahre 5 %: 2*50=100? | 0:falsch (K2=1102.50) | 1:falsch () | 2:falsch () | 3:WAHR (1000*1,05^2=1102,50) -> wahr=[3]; Soll index=3; OK |
| 35409 | zin/formel S1 | auswahl Kapital nach 7 Jahren 3 % | 0:WAHR (K7=1229.87) | 1:falsch (einfache Zinsen 1210) | 2:falsch (fast 0) | 3:falsch (7210) -> wahr=[0]; Soll index=0; OK |
| 35412 | zin/faktor S3 | auswahl zweimal +10 % = 20 %? | 0:falsch (1,1*1,1=1.21) | 1:WAHR (1,21) | 2:falsch () | 3:falsch () -> wahr=[1]; Soll index=1; OK |
ABWEICHUNGEN: []
