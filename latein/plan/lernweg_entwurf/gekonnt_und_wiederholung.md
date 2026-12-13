# Entwurf: Wann ist etwas "gekonnt", wie wird wiederholt, was wird gespeichert

Rolle didaktiker, Stand 13.12.2026, VORSCHLAG, ungeprüft. Keine Datei in bestand/ geändert, nicht committet. Rechenskript: `/home/claude/skripte/gekonnt_wiederholung/` (last2.py, last3.py).

**Lesart.** [B] belegt (Quelle mit Link, Abschnitt 6), [A] von mir aus Belegen oder Daten abgeleitet, [E] Einschätzung ohne Beleg, [Z] Setzung: eine Zahl, die ich festlege und die mit den zwei Kindern erprobt werden muss. Fast alle Schwellenzahlen sind [Z]. Für Latein bei Kindern im Selbstlernen gibt es keine Studie (`forschung.md`, Q27, Q28); die Lernforschung unten stammt aus Fremdsprachen, Wortpaaren und Mathematik, überwiegend mit Erwachsenen.

## 0. Folgen der festen Vorgaben (nicht in Frage gestellt)

| Vorgabe | Folge für diesen Entwurf |
|---|---|
| Jeder Versuch wird gespeichert (Antwort, Urteil, Fehlerart, Dauer, Hilfe) | Der Stand je Gegenstand ist nur eine Berechnung aus den Versuchen (Zwischenspeicher). Regeln lassen sich ändern und neu rechnen. Umfang: etwa 30 bis 50 Zeilen je Kind und Tag, rund 10.000 bis 17.000 im Jahr [E], technisch klein. |
| "fällig" und "falsch" getrennt | Zwei unabhängige Merker (`faellig_ab`, `wackelt`), vier Kombinationen, eigene Vorrangregel (2.3). |
| Kein automatischer Verlust von "gekonnt" | "gekonnt" ist ein Eintrittsstatus und sagt nicht, dass es heute noch sitzt. Deshalb braucht das Cockpit eine zweite Zahl "gekonnt und sicher" (nicht wackelnd, nicht überfällig). Rücknahme nur durch Kind ("nochmal lernen") oder Eltern. Die Zahl "gekonnt" überschätzt das aktuelle Können systematisch. |
| Nur freie Übersetzungen bewertet ein Modell, rund 3 bis 4 Anfragen je Kind und Tag | Freie Sätze sind knapp und dürfen nur gezielt als Belege dienen (3.3, 1.5). Ohne Netz bleibt das Urteil "offen" (4.1). Alles andere prüft die App; Hinweistexte kommen aus dem festen Katalog. |
| Fünf getrennte Gegenstandsarten | Eine Aufgabe prüft einen Hauptgegenstand voll und höchstens drei weitere als "Mitläufer" (2.1). Ohne diese Bündelung wird die Wiederholungslast zu groß (Rechnung 2.2). |

## 1. Regel "gekonnt" je Gegenstandsart

### 1.1 Gemeinsame Begriffe

- **Erstversuch:** die erste Antwort auf eine Aufgabe, ohne Hilfe. Nur Erstversuche zählen als Beleg. Zweitversuche nach Tipp dienen der Reparatur (Tipp vor Lösung, Q20, Q22) und zählen nicht.
- **Beleg:** richtiger Erstversuch ohne Hilfe, Aufgabenform nach Regel, nicht als Rateverdacht markiert (3.1). Je Gegenstand und Kalendertag zählen höchstens 3 Belege; Fehler zählen immer.
- **Hilfe:** Tipp (Anfangsbuchstabe, Merkmalshinweis, Regelkarte aufklappen) oder Lösung zeigen. Richtig mit Tipp: weder Beleg noch Fehler, die Wiederholung wird um 1 Tag vorgezogen. Lösung gezeigt oder aufgegeben: Fehler.
- **"sitzt heute"** (Lernregel Regel 2, Sitzungsebene): in dieser Sitzung einmal richtig. Das ist **nicht** "gekonnt". Das Kind sieht beide Stufen getrennt.
- **Leiter** (Wiederholungsabstände, 2.1): s0 = 1 Tag, s1 = 3, s2 = 7, s3 = 14, s4 = 28, s5 = 56, s6 = 112 Tage. Richtig: eine Stufe hoch. Falsch: zwei Stufen runter (mindestens s0).
- **Tag** = Kalendertag nach Ortszeit des Geräts, Tageswechsel um 4 Uhr [Z] (Nachtflüge zählen nicht doppelt).
- **Beleg-Abstände** (R1, R2, R3) sind Mindestabstände in Tagen zwischen den zählenden Belegen. Sie folgen der Leiter (1 / 3 / 7 Tage) und der vorhandenen Lernregel (nächster Tag, Woche, drei Wochen) [A, Setzung].

### 1.2 Wort (Lemma, 1.272)

Prüfpunkte: **P1 Bedeutung** (immer) und **P2 Formangaben** (nur bei Wörtern mit mindestens 3 Merkeinheiten nach `analyse_aufwand.md` A.1: 541 von 1.272 Wörtern = 43 %; je nach Wort Genus, Genitiv, Perfekt, PPP, Rektion).

| Bedingung für "gekonnt" | Zahl [Z] |
|---|---|
| P1: richtige Belege | 3 (bei Wörtern mit mindestens 4 Merkeinheiten: 4, der vierte frühestens 14 Tage nach dem dritten) |
| Abstände | R1 frühestens 1 Tag nach Erstlernen, R2 mindestens 3 Tage nach R1, R3 mindestens 7 Tage nach R2. Frühester Tag: Tag 11. |
| Aufgabenformen | Lateinisch zu Deutsch. Mindestens 2 der 3 Belege durch **Tippen** (A11); höchstens 1 durch Auswahl (A01 mit mindestens 4 Optionen, Störantworten aus der Verwechslungsliste). A19 (Karteikarte mit Selbsteinschätzung) liefert nie einen Beleg. |
| Satzkontext | Stufe-1-Wörter (Kern): mindestens 1 Beleg im Satz (A10 Gitter oder A09). Sonst nicht nötig. |
| Verwechslungspartner | Hat das Wort ein Paar in `analyse_verwechslung.md` (VW, 290 Paare), muss mindestens 1 Beleg eine Aufgabe sein, in der der Partner als Störantwort steht. |
| Hilfe | Kein Beleg mit Hilfe. |
| P2 (falls vorhanden) | 2 richtige getippte Erstversuche (A07) im Abstand von mindestens 3 Tagen. |

Deutsch zu Latein wird nicht verlangt (13 von 886 Buchübungen, `forschung.md` Abschn. 4) [A].

**Späterer Fehler:** "gekonnt" bleibt. Folgen: `wackelt` = ja, Leiter zwei Stufen runter (frühester nächster Termin: morgen bis in 3 Tage), ein Beleg aus der Zählung wird nicht gelöscht, das Wort bleibt in der Anzeige "gekonnt, wackelt". `wackelt` endet nach **einem** richtigen getippten Erstversuch frühestens 1 Tag nach dem Fehler. Zweiter Fehler innerhalb von 14 Tagen: Markierung `schwer`, Merkhilfe-Karte (Lernregel Regel 5), künftig bei Kontrollen eine Aufgabe mehr. Dritter Fehler innerhalb von 30 Tagen: Hinweis im Cockpit; Rücknahme von "gekonnt" bleibt Entscheidung von Kind oder Eltern.

### 1.3 Wendung (293)

| Bedingung | Zahl [Z] |
|---|---|
| Freischaltung | Das zugehörige Lemma hat mindestens R1 (sonst ist die Wendung Rauschen). |
| Belege | 3, Abstände wie Wort (1 / 3 / 7 Tage), Frühester Tag 11. |
| Formen | Ganze Wendung lateinisch zu Deutsch: Tippen mit geschlossener Lösungsmenge (A11) oder Bausteine (A09); mindestens 2 der 3 getippt; mindestens 1 im Satz. |
| Teilantwort | Nur ein Teil der Bedeutung: "teilweise", weder Beleg noch Fehler, Leiter bleibt. |
| Mitläufer | Steht eine Wendung in einer Satzaufgabe, bucht das Lemma einen Mitläufer-Beleg (2.1). |

Später falsch: wie Wort (bleibt "gekonnt", wackelt, Leiter runter).

### 1.4 Form / Kann-Ziel (496: 203 erkennen, 127 bilden, 166 übersetzen)

Gegenstand ist das einzelne Kann-Ziel (`Z-...`). Der Typ (`art`) steuert die Aufgabenformen.

| Bedingung für "gekonnt" | Zahl [Z] |
|---|---|
| Belege | mindestens 6 richtige Erstversuche, verteilt auf mindestens 3 Tage; Spanne vom ersten bis zum letzten Beleg mindestens 6 Tage; mindestens 3 verschiedene Aufgaben-Items, die dem Kind vorher nie vorkamen (dasselbe Item zählt nur einmal) |
| Fehlerfenster | In den letzten 8 zählenden Erstversuchen (Belege plus alle Fehler) höchstens 1 Fehler, und die letzten 2 sind richtig |
| Hilfe | Beleg nur ohne Hilfe |
| Frühester Tag | Tag 6 bei fehlerfreiem Lauf; in der Praxis Tag 11 (Leiter 1 / 3 / 7) |
| erkennen | mindestens 2 der 6 Belege mit ganzem Satz (A06, A08), nie nackte Endung allein (`konzept.md`, Formenlehre); mindestens 1 Beleg mit Kontrastpartner (Nominativ/Akkusativ, -um/-am usw.), wenn es einen gibt |
| bilden | mindestens 4 der 6 Belege **getippt** (A07), höchstens 2 durch Auswahl (A05). Längenzeichen werden nicht geprüft (`katalog.md` Abschn. 2) |
| übersetzen | mindestens 4 Belege als Entscheidungen (A09, A10, A17). Freie Sätze zählen hier nicht; sie laufen über den Gegenstand "Übersetzen im Satz" (1.6). "gekonnt (Entscheidung)" ist die genaue Anzeige für diese Ziele |

Später falsch: "gekonnt" bleibt, `wackelt`, Leiter minus 2. Bleibt der Fehler im Fenster (letzte 8 zählende Versuche mit 2 Fehlern), kommt die isolierte Gegenfrage (3.3) und eine Station-5-Aufgabe "Unterscheiden", nicht mehr Wiederholung desselben Typs.

### 1.5 Grammatikschritt (205)

Der Schritt hat keine eigene Leiter und keine eigenen Abruf-Aufgaben. Er ist ein **abgeleiteter** Status.

"gekonnt" wenn alle vier gelten [Z]:
1. Stationen 1 bis 7 des Schritts bestanden (`konzept.md`).
2. Alle seine Kann-Ziele sind "gekonnt" (Schnitt etwa 2,4 je Schritt: 496 / 205).
3. Bei Satzlehre (92 Schritte): der Gegenstand "Übersetzen im Satz" des Schritts ist "gekonnt" (1.6). Bei Formenlehre (86) entfällt das; bei Wiederholung/Überblick (26) gilt statt 1 bis 3 ein Mischtest über alle zugehörigen Ziele mit mindestens 80 % richtig, und jedes durchgefallene Ziel ist danach selbst "gekonnt".
4. Eine **Mischrunde** (Station 8): 6 Aufgaben, mindestens 3 Tage nach Erfüllung von 2 und 3, Items aus mindestens 2 verschiedenen Schritten gemischt (nur ähnliche Kategorien, Q12, Q13), mindestens 5 von 6 richtig ohne Hilfe.

Später falsch: Der Schritt bleibt "gekonnt". Das Cockpit zeigt "gekonnt, 1 Ziel wackelt". Ein wackelndes Ziel sperrt keinen Folgeschritt; Station 0 des Folgeschritts fragt es erneut ab (`entscheidungen.md`, Entscheidung 2). Fällig ist ein Schritt, wenn eines seiner Ziele fällig ist.

### 1.6 Übersetzen im Satz

Gegenstand = ein Satzlehre-Schritt oder eine Konstruktion in der Fähigkeit "übersetzen" (92 Gegenstände) [A]. Textproben (A13) sind keine eigenen Gegenstände; sie buchen Mitläufer.

| Bedingung für "gekonnt" | Zahl [Z] |
|---|---|
| Sätze | mindestens 4 **verschiedene** Sätze (nie zweimal derselbe), davon mindestens 2 **frei** (A12, Modell) und mindestens 2 aus Bausteinen oder Gitter (A09, A10) |
| Urteil | gewertet wird das **Phänomen-Urteil** ("AcI/Objekt/... richtig übersetzt"), nicht der ganze Satz. Fehler an anderer Stelle (Vokabel, Deutsch) sind `nebenfehler` und kosten hier nichts |
| Verteilung | mindestens 3 Tage, Spanne mindestens 7 Tage |
| Fenster | die letzten 2 freien Sätze richtig |
| Hilfe | keine Regelkarte oder Tipp vor der Antwort |

Modellbudget [A]: bis "gekonnt" 2 freie Sätze (1 bei Fehlerlauf zusätzlich), danach ein freier Satz bei jeder zweiten Wiederholung (s2, s4, s6). Je Gegenstand etwa 5 freie Sätze in der gesamten Laufzeit, also rund 92 x 5 = 460, dazu Textproben (alle 3 Wochen 6 Sätze, rund 140 bei 68 Wochen). Bei 3 bis 4 Anfragen am Tag und etwa 340 Lerntagen sind das 600 von rund 1.200 verfügbaren Anfragen (3,5 x 340 = 1.190) [Rechnung auf Annahme 1 Lektion je Woche, E]. Es bleibt Luft.

Modellurteil falsch: zählt als Fehler und setzt `wackelt`. Die Leiter geht erst runter, wenn die Fehlerart durch die isolierte Gegenfrage bestätigt wird oder der Gegenstand in 7 Tagen ein zweites Mal vom Modell abgelehnt wird. Grund: Luna nahm im Modelltest 112 von 120 richtigen Antworten an (8 zu Unrecht abgelehnt, künstliche Antworten) [B, eigener Test]. Das Kind kann "war doch richtig" melden (höchstens 3 am Tag, `katalog.md`).

Später falsch: bleibt "gekonnt", Regeln wie oben.

## 2. Wiederholungsmodus

### 2.1 Abstände und Buchung

- Leiter 1, 3, 7, 14, 28, 56, 112 Tage. Richtig = eine Stufe hoch; falsch = zwei Stufen runter; mit Hilfe oder "langsam richtig" (Dauer mehr als das Dreifache des Kind-Medians für diese Form) = Stufe bleibt, nächster Termin morgen bzw. gleiche Stufe; "teilweise" = Stufe bleibt [Z].
- **Streuung** der Termine um etwa plus/minus 1/7 des Abstands, sonst fallen alle Gegenstände einer Lektion am selben Tag fällig (Rechnung: Spitzen bis über 150 Aufgaben).
- **Rand-Wörter** (Stufe S3 in `wichtigkeit_woerter_v2.json`): Leiter endet bei s5 (56 Tage). Kern und wichtig bis s6 [E, spart Last].
- **Mitläufer:** Eine Aufgabe hat einen Hauptgegenstand (voller Beleg und volle Leiter) und bis zu 3 Mitläufer. Richtig: der Mitläufer rückt eine Stufe vor, bekommt aber keinen Beleg für "gekonnt". Falsch: bei Mitläufern keine Buchung als Fehler, nur `nebenfehler` (3.3). Das senkt die Last und stoppt Fehlerketten.
- Warum aufsteigende Abstände: Der beste Abstand wächst mit der Zeit, die man behalten will; bei einer Woche etwa 20 bis 40 %, bei einem Jahr 5 bis 10 % [B, Cepeda 2008, Erwachsene]. Ob wachsende oder gleiche Abstände besser sind, ist offen: bei vielen Abrufen ist wachsend besser [B, Meta-Analyse, nur Ausschnitt gelesen]; für Behalten bis etwa eine Woche war enger werdend besser [B, Küpper-Tetzel 2014, Erwachsene]. Die Leiter ist deshalb [E] und eine Setzung.

### 2.2 Tagesmenge

Rechnung (`last2.py`, `last3.py`), Annahmen: 1 Lektion je Woche (19 Wörter und 7 Ziele neu), 5 Lerntage je Woche, 15 % Fehler, jeder fällige Gegenstand wird bearbeitet, 68 Wochen [Annahme, E]:

| Variante | fällige Aufgaben je Lerntag |
|---|---|
| jeder Gegenstand eigene Aufgabe, Leiter bis 56 | Median 54 (ab Woche 20), 66 (ab Woche 50), Spitze 171 |
| jeder Gegenstand eigene Aufgabe, Leiter bis 112 | Median 44 bzw. 50, Spitze 151 |
| mit Mitläufern (halbe Zahl Aufgaben, "Bündelung 2") | Median 23 bzw. 24, 90 %-Wert 52, Spitze 73 |
| Bündelung 2 mit Tagesdeckel 40 | Median 25 bzw. 34, 90 %-Wert 54, Rückstand bleibt stabil |

Folgerung [A]: Ohne Bündelung ist die Last bei 10 bis 15 Sekunden je Aufgabe 8 bis 12 Minuten im Schnitt und mehr als 25 an Spitzentagen. Mit Bündelung 4 bis 6 Minuten im Schnitt. **Die Bündelung ist eine Bauvorgabe für die Aufgabenautoren**: Sätze und Textaufgaben müssen so gebaut sein, dass sie Wort, Form und Ziel gleichzeitig prüfen.

Vorschlag [Z]: Wiederholungsblock je Sitzung **Zielwert 20 bis 25 Aufgaben, Deckel 40 Aufgaben oder 12 Minuten** (was zuerst erreicht ist), davon höchstens 2 Modellaufgaben. Der Rest bleibt fällig.

### 2.3 Vorrang: fällig, falsch, neu

Reihenfolge innerhalb einer Sitzung:

1. **Reparatur:** `wackelt` und fällig (der Fehler liegt höchstens 3 Tage zurück). Höchstens 8 je Tag. Ablauf Tipp, zweiter Versuch, dann Lösung (Q22).
2. **Fällig**, geordnet nach Dringlichkeit = (Tage überfällig / Abstand der Leiterstufe) mal Gewicht. Gewicht: Fundamentschritte (die 20 aus `analyse_aufwand.md` C.2) 1,5; Kern 1,2; wichtig 1,0; Rand 0,7 [Z].
3. **Nur wackelnd, nicht fällig:** (z. B. Nebenfehler ohne Bestätigung) als Gegenfrage in die Fälligen eingestreut.
4. **Neu:** erst danach (3 Arten von Mischung unten).

Fälligkeit und Fehler sind getrennt gespeichert: Fehler setzen nur `wackelt` und verlegen `faellig_ab` auf frühestens morgen; ein fälliger Gegenstand, der nicht wackelt, kommt in Schritt 2.

### 2.4 Mischung alt und neu

- Reihenfolge der Sitzung: zuerst Wiederholung (Abrufen vor Neuem, Station 0 als Teil davon), dann der neue Schritt (Planung 25 bis 30 Minuten, `entscheidungen.md`). Je Runde höchstens 2 neue Dinge (Q26).
- Innerhalb Wiederholung: **Wörter in festen Päckchen zu 8 bis 10** (Block; bei Wörtern sprach die Meta-Analyse für Blöcke, g = -0,39, Q12), **Formen und Ziele gemischt**, aber nur zwischen ähnlichen Kategorien und erst ab Tag 2 (Q12, Q13), **Sätze zuletzt**.
- **Neu-Drossel:** Bleiben nach dem Wiederholungsblock mehr als 1,5 Tagesmengen (rund 35) fällig, gibt es nur 1 Runde Neues. Mehr als 3 Tagesmengen (rund 75): kein neuer Schritt, sondern Aufholtag, mit freundlicher Meldung ("heute holen wir nach") [Z]. Rechnung: Nach 14 Tagen Pause sind rund 175 Aufgaben fällig, nach 7 Tagen 68, nach 14 weiteren Tagen 27 (Deckel 40, Bündelung 2).

### 2.5 Pausen (Familie reist)

Pausendauer G = Tage seit der letzten Sitzung.

| G | Verhalten |
|---|---|
| 0 bis 2 | normal |
| 3 bis 6 | normal nach Dringlichkeit; Neu-Drossel nach 2.4; keine Strafe, kein Verschieben der Termine |
| 7 bis 14 | Wiedereinstieg: Tag 1 nur Wiederholung (Fundament und Kern zuerst, Deckel 40), Tag 2 und 3 Wiederholung plus 1 neue Runde, danach normal |
| über 14 | zuerst **Kurzcheck** (15 Aufgaben quer: Fundamentschritte, Kern-Wörter der letzten 3 Lektionen). 80 % oder mehr: wie 7 bis 14. Sonst Rückstand über 5 Tage strecken, 2 Tage kein Neues, Hinweis im Cockpit |

Weitere Regeln [Z]:
- Termine werden **nicht eingefroren**: das Vergessen läuft in der Pause weiter, und ein fälliger Gegenstand nach langer Pause ist ein guter Test.
- "gekonnt" verfällt nie, auch nicht nach Monaten.
- Ein Fehler bei mehr als doppelt überfälligem Gegenstand setzt die Leiter nur eine Stufe zurück (Vergessen ist häufiger als Nichtkönnen) [E].
- Ein richtiger Beleg nach langer Pause zählt voll (größerer Abstand schadet dem Beleg nicht).
- **Mini-Tag** für Reisetage: 8 Aufgaben (fällige Kern-Gegenstände und Wackelnde), etwa 3 Minuten. Er zählt als Lerntag und hält die Serie [E, Motivation]. Neue Schritte starten im Mini-Tag nicht.

## 3. Schutz gegen Scheinsicherheit und Fehlerketten

### 3.1 Richtig geraten, nur Erkennen

| Gefahr | Regel [Z, außer wo vermerkt] |
|---|---|
| Raten bei Auswahl (4 Optionen: 25 %) | Auswahl (A01, A05) zählt als Beleg nur mit mindestens 4 Optionen, gemischter Reihenfolge, Störantworten aus Fehlerkatalog oder Verwechslungsliste. Je Gegenstand höchstens 1 von 3 (Wort) bzw. 2 von 6 (Ziel) Belegen durch Auswahl. Reines Raten bei 6 von 6 Auswahlbelegen: etwa 0,02 % [Rechnung], aber **Ausschließen mit Teilwissen** ist das eigentliche Risiko [E]; deshalb Tippen als Pflichtanteil |
| Nur erkennen, nicht bilden | Wörter: mindestens 2 von 3 getippt. Ziele "bilden": mindestens 4 von 6 getippt. Karteikarte (A19) nie Beleg (`katalog.md`). Ankreuzen bringt rund die Hälfte des Behaltens von Tippen [B, über `Lernregel Auswendiglernen.md`, nicht selbst nachgelesen] |
| Dieselbe Aufgabe auswendig | Item zählt nur einmal als Beleg; mindestens 3 neue Items im Ziel; Transfer in einen neuen Satz (1.4, 1.6) |
| Zu schnell geklickt | Auswahlantwort in weniger als 0,3 mal dem Median des Kindes für diese Form (vor 20 Versuchen fest 2 Sekunden): `raten_verdacht`. Richtig zählt halb (kein Beleg, Leiter bleibt). Fünf Verdachtsfälle in Folge: Hinweis "kurze Pause?" |
| Zu langsam richtig | Mehr als 3 mal Median: Beleg zählt, Leiter steigt nicht (`muehsam`) |
| Glückstreffer / feste Fehlvorstellung | **Sicherheitsfrage** (sicher / unsicher, vor der Auflösung) bei etwa einer von vier Auswahlaufgaben zu Zielen und Sätzen, nicht bei Wörtern. "sicher falsch": sofort Gegenbeispiel mit Merkmal, Reparatur zuerst. "unsicher richtig": früher frei abfragen (Leiter bleibt). Begründung [B]: Fehler mit hoher Sicherheit werden nach Rückmeldung eher korrigiert (auch bei Kindern), kommen aber nach einer Woche wieder, wenn keine Wiederholung folgt. Offene Entscheidung 3 |
| Selbsteinschätzung | Wird nie als Beleg gewertet, nur gespeichert (`selbsteinschaetzung`). Zweck: später vergleichen mit dem Urteil, Cockpit zeigt "Kind überschätzt sich" erst nach mindestens 30 Vergleichen [E] |

### 3.2 Hilfe

Tipp vor Lösung (Q22: Aufforderung zur Selbstkorrektur wirkt stärker als Vorsagen; Kinder profitierten stärker). Jede Hilfestufe wird gespeichert (`hilfe_stufe`: 1 Anfangsbuchstabe oder Merkmal, 2 Regelkarte, 3 Lösung). Hilfe 1 und 2 machen den Versuch zum Reparaturversuch, nicht zum Beleg.

### 3.3 Fehlerketten

1. **Ein Satzfehler, eine Buchung.** Bei einem Fehler in einer Satzaufgabe verbucht die App den Fehler nur auf dem **Hauptgegenstand** der Aufgabe. Andere mögliche Ursachen (Vokabel, Form, Deutsch) werden als `nebenfehler` mit Gegenstand gespeichert, ohne Wirkung auf Leiter und `wackelt`. Zweck: ein Satzfehler wird nicht als fünf Lücken gezählt (`konzept.md`, Fehlerbehandlung 3).
2. **Isolierte Gegenfrage.** Bestehen zwei Verdächtige, stellt die App eine Frage, die nur einen trennt (z. B. "Wer ruft? Wer wird gerufen?" bei vertauschten Rollen). Erst das Ergebnis bestätigt den Verursacher (`ursache_bestaetigt`). Der Fehlerkatalog deckt nur etwa 31 der 205 Schritte [E, `konzept.md`]; sonst gelten die allgemeinen Typen Form, Satzbau, Zeit, Wortschatz.
3. **Zwei Fehler, Stopp.** Zwei Fehler am selben Gegenstand am selben Tag: Station endet für heute, `wackelt`, "morgen weiter", Cockpit-Hinweis (`entscheidungen.md`, Entscheidung 2).
4. **Rückverweis.** Drei Fehlertage am selben Gegenstand in 7 Tagen (nur bei bestätigter Ursache): Station 0 des Vorgängers und Nachfrage der Voraussetzungen; Eltern-Hinweis. Nur bei einem Ziel mit festen Vorgängern; heute haben nur 12 von 205 Schritten feste Nummern (`verweist_auf`), die Vorarbeit fehlt [Fakt, `konzept.md`].
5. **Verwechslungspaar.** Wird A statt B gewählt, ist A der Fehler; B bekommt `verwechselt_mit` = A. Zwei Verwechslungen desselben Paares in 14 Tagen: Paaraufgabe (Station 5) mit trennendem Merkmal.
6. **Lawinenschutz.** Neu in Reparatur höchstens 8 je Tag; weitere Wackelnde werden vorgemerkt.
7. **Modellfehler.** Modell-Ablehnungen werden mit Anweisungsversion und Modellkennung gespeichert, damit sich Fehlurteile später auswerten lassen. Stichprobe 10 % je Aufgabentyp durch Eltern/Autor (`LIESMICH.md` Arbeitsweise 8).

## 4. Datenfelder

### 4.1 Je Versuch (Tabelle `versuch`, unveränderlich, nur anhängen)

| Feld | Bedeutung | Beispiel |
|---|---|---|
| versuch_id | eindeutige Nummer | 48211 |
| kind_id | welches Kind | kind_a |
| sitzung_id | Sitzung des Tages | s-2026-12-15-1 |
| zeit_utc | Zeitpunkt der Antwort | 2026-12-15T08:42:10Z |
| tag_lokal | Kalendertag nach Ortszeit (Tageswechsel 4 Uhr) | 2026-12-15 |
| zeitzone | Ortszeit-Versatz zum Zeitpunkt | +04:00 |
| gegenstand_art | wort, wendung, ziel, schritt, satz | wort |
| gegenstand_id | Haupt-Gegenstand | L-dicere |
| mitlaeufer | Liste von (art, id) der mitgeprüften Gegenstände, höchstens 3 | [(wendung, ...)] |
| aufgabe_id | Aufgabe samt Fassung | A-W-0312-v2 |
| item_id | konkrete Aufgabeninstanz (Satz, Wort, Störantworten) | sat-0457 |
| aufgabenform | A01 bis A19 | A11 |
| modus | neu, wiederholung, reparatur, mischrunde, kurzcheck, probe | wiederholung |
| versuch_nr | 1 = Erstversuch, 2 = nach Tipp | 1 |
| antwort_roh | genau wie eingegeben oder gewählt | "sagen" |
| antwort_norm | nach Normalisierung (Kleinschreibung, ohne Längenzeichen, ß=ss) | "sagen" |
| optionen_reihenfolge | Auswahl: gezeigte Optionen in Reihenfolge | [lehren, sagen, führen, gehen] |
| urteil | richtig, teilweise, falsch, offen | richtig |
| urteil_quelle | app, modell, kind, eltern | app |
| modell_kennung | bei Modellurteil: Modell, Denkstufe, Anweisungsversion | luna-low / v3 |
| phaenomen_urteil | bei Sätzen: Phänomen richtig? (getrennt vom Gesamturteil) | richtig |
| fehlerart | Code aus dem Katalog bzw. allgemeiner Typ | rolle_vertauscht |
| fehler_gegenstand | vermuteter Verursacher | satz:G-B1-L03-G2S |
| ursache_bestaetigt | durch isolierte Gegenfrage bestätigt | ja / nein / offen |
| nebenfehler | Liste weiterer Fehler (Art, Gegenstand), ohne Wirkung | [(vokabel, L-amicus)] |
| verwechselt_mit | bei Auswahl: gewählte Störantwort-Kennung | L-docere |
| dauer_ms | aktive Zeit von Anzeige bis Antwort (ohne Hintergrund) | 5200 |
| hilfe_stufe | 0 keine, 1 Merkmal/Buchstabe, 2 Regelkarte, 3 Lösung | 0 |
| konfidenz | sicher, unsicher, leer (nur bei Stichprobe) | leer |
| selbsteinschaetzung | A19 und freie Sätze: gewusst / nicht / halb | gewusst |
| offline | Antwort ohne Netz gegeben | nein |
| nachbewertet_am | wann das Urteil nachgetragen wurde | |
| reklamation | "war doch richtig" gemeldet und Ausgang | keine |
| flags | raten_verdacht, muehsam, kurz_nach_pause | [] |
| zaehlt_als | beleg, beleg_halb, mitlaeufer, nur_reparatur, fehler, keine | beleg |
| zaehlt_grund | Kurzgrund der Berechnung | "3. Beleg, Abstand 7 Tage" |
| regel_version | Version der Regeln bei der Buchung | R1 |
| leiter_vorher, leiter_nachher | Stufe vor und nach dem Versuch | 2 → 3 |

### 4.2 Je Gegenstand und Kind (Tabelle `stand`, abgeleitet, jederzeit neu rechenbar)

| Feld | Bedeutung | Beispiel |
|---|---|---|
| kind_id, gegenstand_art, gegenstand_id | Schlüssel | kind_a, wort, L-dicere |
| zustand | neu, in_arbeit, gekonnt | in_arbeit |
| gekonnt_seit | Datum des Eintritts, bleibt auch nach Fehlern | 2026-01-20 |
| gekonnt_regel_version | Regelversion beim Eintritt | R1 |
| zurueckgenommen_von | kind, eltern oder leer (einzige Rücknahme) | leer |
| beleg_anzahl | Belege seit letztem Verlust (Stand für die Regel) | 2 |
| beleg_tage | Liste der Belegtage | [2026-01-13, 2026-01-16] |
| erstkontakt | erster Tag | 2026-01-05 |
| letzter_versuch, letzter_beleg | Tage | 2026-01-16 |
| fenster | die letzten 8 zählenden Erstversuche als Zeichenfolge | "++-++++" |
| leiter | Stufe s0 bis s6 | 2 |
| faellig_ab | nächster Termin (mit Streuung) | 2026-01-23 |
| wackelt, wackelt_seit | Merker nach Fehler | nein |
| schwer | zweiter Fehler in 14 Tagen | nein |
| fehler_gesamt, fehler_serie | Zähler | 1, 0 |
| fehlerarten | Häufigkeit je Art | {verwechslung: 1} |
| teilpunkte | bei Wörtern: Stand von P1 und P2 getrennt | {P1: 2, P2: 1} |
| eingabe_belege | Belege durch Tippen (für Formpflicht) | 2 |
| satz_belege, frei_belege | Belege im Satz, davon frei | 1, 0 |
| partner_beleg | Beleg mit Verwechslungspartner vorhanden | nein |
| modell_anfragen | Zahl verbrauchter freier Sätze | 0 |
| mitlaeufer_stufen | Mitläuferbuchungen seit letztem Beleg | 3 |
| rand | Wichtigkeitsstufe (steuert Leiterende) | S1 |
| voraussetzungen | feste Vorgänger (Schritte, Ziele) | [Z-B1-L03-G2S-1] |

Kinderebene (`kind_stand`): `rueckstand_anzahl`, `letzte_sitzung`, `pause_tage`, `tagesmenge_median`, `median_dauer_je_form` (für 3.1).

## 5. Zwei durchgerechnete Beispiele (3 Wochen)

Tag 0 ist ein Montag. Lateinische Formen aus dem Bestand (`lemmata.json`, `lernziele.json`); alle Versuchsdaten sind **erfunden** (Beispiel, nicht gemessen). "n" = gültige Belege. Leiter nach Regel 2.1.

### 5.1 Wort: dīcere (L-dicere, Lektion 4, Stufe Kern)

Merkeinheiten 3 (Grundform, Perfekt dīxī, PPP dictum; eigene Rechnung nach A.1 `analyse_aufwand.md`, nicht aus der Datei gelesen). Verwechslungspartner: docēre (VW-011, ab L4) und dūcere (VW-003, ab L15, hier noch nicht eingeführt). Pflicht: P1 mit 3 Belegen, P2 mit 2 Belegen. Reise: Tag 5 bis 9 keine Sitzung.

| Tag | Versuch | Ergebnis | Zustand danach |
|---|---|---|---|
| 0 | Karte A19 (Neulernen, kein Beleg), dann A11 tippen "sagen": mit Tipp (Anfangsbuchstabe s) richtig; später in der Sitzung ohne Tipp richtig | kein Beleg, kein Fehler; "sitzt heute" | in_arbeit, n = 0, s0, fällig Tag 1 |
| 1 | A11 "sagen" richtig, 5 s, Erstversuch | Beleg R1 | n = 1, s1, fällig Tag 4, wackelt nein (richtiger Erstversuch ≥ 1 Tag danach) |
| 4 | A01, 4 Optionen mit Störantwort docēre: Kind wählt "lehren", 1,1 s | Fehler, `verwechselt_mit` = docēre, Raten-Verdacht (schnell) | n = 0, s0, fällig Tag 5, wackelt. Tipp: "dīcere: Merkwort Diktat". Zweitversuch richtig, kein Beleg |
| 5 bis 9 | keine Sitzung (Reise, G = 6, Regelbereich 3 bis 6) | nichts verfällt, Termine bleiben | nichts verschoben |
| 10 | A11 "sagen" richtig, 6 s | Beleg R1 (Abstand zum Fehler 6 Tage) | n = 1, s1, fällig Tag 13, `wackelt` ende |
| 13 | A10 Gitter im Satz, docēre als Störwort in Nachbarzeile: richtig. Dazu A07 "dixi" richtig | Beleg R2 (Abstand 3 zu R1, Satzbeleg erfüllt), P2 erster Beleg | n = 2, s2, fällig Tag 20 |
| 20 | A11 "sagen" richtig, 4 s; A07 "dictum" richtig | Beleg R3 (Abstand 7), P2 zweiter Beleg (Abstand 7 ≥ 3). Getippte Belege: Tag 10, Tag 20 = 2 von 3; Satz 1 von 3; Partnerbeleg Tag 13 | **gekonnt** seit Tag 20, s3, fällig Tag 34 |

Was das Beispiel zeigt: Früheste Möglichkeit wäre Tag 11; Fehler (Tag 4) und Reise (Tag 5 bis 9) verschieben den Eintritt auf Tag 20. Der Fehler nimmt einen Beleg weg und senkt die Leiter, aber kein Beleg wird rückwirkend gelöscht, und die Pause kostet nichts außer Zeit. Modellanfragen: 0.

### 5.2 Grammatikschritt: G-B1-L03-G2S "Akkusativ als Objekt" (Satzlehre)

Kann-Ziele: Z-1 (erkennen, "Akkusativobjekt an der Endung"), Z-2 (übersetzen, "Wortstellung ans Deutsche anpassen"). Dazu der Gegenstand SG "Übersetzen im Satz" des Schritts. Beispielsatz aus dem Buchbestand: "Scintilla amīcum vocat." Reise: Tag 6 bis 10.

| Tag | Gegenstand: Ereignis | Folge |
|---|---|---|
| 0 | Station 0: 2 Fragen zu Nominativ/Akkusativ richtig (Fundamentschritt, Nebenfrage). Z-1: 8 Items, 7 richtig; Item 6 Fehler ("Rolle vertauscht"); drei Belege gezählt (Tageshöchstzahl) | Z-1: 3 Belege + 1 Fehler, s0, fällig Tag 1 |
| 0 | Z-2: A09 Bausteine 2 richtig, A17 1 richtig | Z-2: 3 Belege, s0 |
| 0 | SG: freier Satz 1 an das Modell, Phänomen richtig, Nebenfehler Vokabel | SG: 1 freier Beleg, Modellanfrage 1 |
| 1 | Z-1: 2 richtig (neue Items); Z-2: 2 richtig | beide s1, fällig Tag 4 |
| 1 | SG: freier Satz 2 ("Scintilla amīcum vocat.") übersetzt als "Der Freund ruft Scintilla": Modell falsch, Fehlerart Rolle vertauscht. **Gegenfrage** "Wer ruft? Wer wird gerufen?" richtig beantwortet | Ursache = Übersetzen, nicht Erkennen: **nur SG** bekommt den Fehler (SG wackelt, s0, fällig Tag 2); Z-1 unberührt. Modellanfrage 2 |
| 2 | SG: A09 Bausteine richtig (Reparatur-Erstversuch) | SG: wackelt weg, s1, fällig Tag 5. Beleg Baustein 1 |
| 4 | Z-1: 2 richtig; Z-2: 1 richtig, 1 Fehler ("lateinische Wortstellung übernommen") | Z-1: 7 Belege an 3 Tagen, s2, fällig Tag 11. Z-2: Fehler, s1 → s0, wackelt, fällig Tag 5 |
| 5 | Z-2: 2 richtig (neue Sätze). SG: freier Satz 3 richtig; A09 richtig | Z-2: wackelt weg, s1, fällig Tag 8. SG: 2 freie richtige (Tag 0, Tag 5), davon letzter richtig, ein Fehler dazwischen; 2 Baustein-Belege; s2, fällig Tag 12. Modellanfrage 3 |
| 6 bis 10 | Reise, G = 6 (Regelbereich 3 bis 6) | Z-2 war am Tag 8 fällig: 3 Tage überfällig, kein Verlust |
| 11 | Wiedereinstieg. Z-1: 2 richtig (Tag 11 = Spanne 11, 7 von 8 im Fenster, letzte 2 richtig, mindestens 2 Satzbelege, 1 Kontrast Nominativ/Akkusativ) | Z-1 **gekonnt**, s3, fällig Tag 25. Z-2: 2 richtig (Fenster 7 von 8, Spanne 11, 11 Belege, 5 Tage): **gekonnt**, s2, fällig Tag 18 |
| 12 | SG: freier Satz 4 richtig, A09 richtig | Letzte 2 freie richtig (Tag 5, 12), 5 Tage, Spanne 12: SG **gekonnt**, s3, fällig Tag 26. Modellanfrage 4 |
| 15 | Mischrunde mit Nominativ-Schritt, 6 Aufgaben (3 Tage nach Tag 12), 5 richtig; Fehler: -us/-um Nominativ/Akkusativ verwechselt (Hauptgegenstand Z-1) | Bedingungen 1 bis 4 erfüllt: **Schritt gekonnt** (Tag 15). Z-1 bleibt gekonnt, wackelt, s3 → s1, fällig Tag 18. Cockpit: "gekonnt, 1 Ziel wackelt" |
| 18 | Z-1: Station 5 (Paar -us/-um), 2 getippte Items richtig | wackelt weg, s2, fällig Tag 25 |
| 21 | Stand | Schritt gekonnt und sicher (kein Wackeln, nichts überfällig). Nächste Termine: Z-2 Tag 18+7 = 25, Z-1 Tag 25, SG Tag 26 |

Zähler Modellanfragen: 4 in 21 Tagen für diesen Schritt (Obergrenze 3 bis 4 je Tag).

## 6. Belegt, abgeleitet, Einschätzung; offene Entscheidungen

### 6.1 Was die Forschung stützt (Befund getrennt von meiner Ableitung)

| Punkt | Befund | Ableitung für die App | Status |
|---|---|---|---|
| Verteiltes Wiederholen schlägt gebündelt | Der beste Abstand wächst mit der gewünschten Behaltensdauer: bei 1 Woche rund 20 bis 40 %, bei 1 Jahr 5 bis 10 % der Zeit. Mehr als 1.350 Erwachsene. [Cepeda u. a. 2008](https://pubmed.ncbi.nlm.nih.gov/19076480/) | Aufsteigende Leiter; Zahlen 1, 3, 7, ... sind Setzungen | Prinzip [B], Zahlen [Z] |
| Wachsend, gleich oder enger werdend | Für Behalten bis 7 Tage war enger werdend besser, für längere gleich oder wachsend (Erwachsene, Wortpaare). [Küpper-Tetzel, Kapler & Wiseheart 2014](https://eprints.gla.ac.uk/232765). Bei vielen Abrufen ist wachsend besser. [Meta-Analyse zu Abständen bei Abrufübung](https://link.springer.com/10.1007/s10648-020-09572-8) (nur Ausschnitt gelesen) | Wachsende Leiter für langes Behalten | [E], Befund uneinheitlich |
| Abrufübung wirkt bei Kindern | Robuster Effekt bei Grundschulkindern. [Karpicke, Blunt & Smith 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC4786565). Der Nutzen ist am größten, wenn die erste Abfrage anstrengend, aber erfolgreich ist (Übersicht in Current Directions 2018). Nur bei ausreichend gelerntem Stoff (Ausschnitt aus [Kaldi 2025](https://real.mtak.hu/223324/1/2025_Kaldi_Child_Development.pdf)) | "sitzt heute" in der Sitzung vor Zählung; Belege erst an Folgetagen | [B] für Prinzip, nicht für die Zahlen |
| Abstände bei Kindern | 6.-Klässler und Schüler 11 bis 18 Jahre: längerer Abstand etwas besser (Küpper-Tetzel 2014 Schulklassen, Serfaty & Serrano 2024; beide nur über `Lernregel Auswendiglernen.md`, nicht selbst gelesen); 8- bis 11-Jährige, 3,5 gegen 7 Tage: kleiner Unterschied (Q06) | Leiter nicht als scharfe Grenze behandeln | [B] mit Lücken |
| Tippen vor Ankreuzen | Etwa die Hälfte des Behaltens bei Ankreuzen (Rowland 2014, über `Lernregel`) | Pflichtanteil getippter Belege | [B], nicht selbst gelesen |
| Mischen | Vorteil bei ähnlichen Kategorien, bei Wörtern eher Blöcke (Q12). Bei Verbformen nur mit Verteilung über Tage (Q13, Q14). Kinder in Mathematik (Q16) | Wörter in Päckchen, Formen gemischt ab Tag 2 | [B], Sprache bei Kindern dünn |
| Rückmeldung | Erklärende Rückmeldung 0,49 gegen richtig/falsch 0,05 (Q20); Aufforderung zur Selbstkorrektur stärker (Q22) | Tipp vor Lösung, Hilfestufen speichern | [B] |
| Sicherheit und Fehlerkorrektur | Fehler mit hoher Sicherheit werden eher korrigiert, auch bei Kindern ([Metcalfe & Finn 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3079415), nur Zusammenfassung); nach einer Woche kehren sie zurück ([Butterfield & Metcalfe 2011](https://pubmed.ncbi.nlm.nih.gov/21989771/)) | Sicherheitsfrage als Messung, nicht als Beleg | [B] mit Lücken |
| Lernen bis zum Beherrschen | Effekt 0,52 bei selbst erstellten Tests, nur 0,1 bei standardisierten (Q24) | Beleg-Anzahl und "gekonnt" an eigene Aufgaben gebunden | [B] mittel |
| Modellgüte freie Übersetzung | Luna 112 von 120 richtige angenommen, 120 von 120 falsche abgelehnt, Antworten künstlich (`modelltest_ergebnis.md`) | Modell-Fehler wirken nur gebremst | [B, eigener Test], Fehlerart nicht geprüft |

### 6.2 Reine Einschätzung oder Setzung (nicht belegt)

- Alle Schwellen: 3 Belege / 4 bei schweren Wörtern, Abstände 1 / 3 / 7 / 14, 6 Belege an 3 Tagen mit Spanne 6, Fenster 7 von 8, 4 freie Sätze, Mischrunde 5 von 6, Mindestanteile getippt.
- Dass 3 Belege "gekonnt" tragen; ob 80 % im Fenster zu streng oder zu lasch sind.
- Leiter-Rückfall um 2 Stufen, nur 1 Stufe nach langer Pause.
- Zeitgrenzen für Rateverdacht (0,3 mal Median) und Mühsamkeit (3 mal Median).
- Der Mitläufer-Mechanismus (Bündelung halbiert die Last) beruht auf der Annahme, dass Aufgabenbau und Zuordnung das hergeben; er ist nicht getestet.
- Das Lastmodell: 1 Lektion je Woche, 15 % Fehler, alle Fälligen werden bearbeitet; echte Kinder werden abweichen.
- Alle Zeiten je Aufgabe (10 bis 15 Sekunden).
- Mini-Tag, Neu-Drossel, Kurzcheck nach 14 Tagen.
- Keine Studie zu Latein oder zur Mischung der fünf Gegenstandsarten; die Latein-Fachdidaktik hat keine Wirksamkeitsmessung (`forschung.md`).
- Ob Kinder die Sicherheitsfrage mögen, ob ein Mini-Tag motiviert oder stört.

### 6.3 Offene Entscheidungen für den Projektleiter (höchstens 5)

1. **Wann sieht das Kind "gekonnt"?** Frühester Tag 11, bei Fehlern und Reisen oft drei Wochen. Das kann demotivieren. *Empfehlung:* Anzeige in zwei Stufen ("sitzt heute" sofort, "gekonnt" nach Regel) und Schwellen im Probelauf mit beiden Kindern anpassen. Alle Zahlen in einer Konfigurationsdatei, damit Änderungen kein Umbau sind.
2. **Darf ein wackelnder gekonnter Gegenstand Folgeschritte freigeben?** Das ist die Folge des "kein Verlust". *Empfehlung:* Ja, ohne Sperre, Station 0 fragt nach; im Cockpit zusätzlich "gekonnt und sicher" ausweisen, damit die Zahl "gekonnt" nicht täuscht.
3. **Sicherheitsfrage (sicher / unsicher) einführen?** Kostet einen Klick je Aufgabe, liefert Scheinsicherheit-Daten (Idee 07 der Ideenrunde: bisher keine Messdaten). *Empfehlung:* Nur im Probelauf bei etwa jeder vierten Auswahlaufgabe zu Zielen und Sätzen speichern, noch nicht auswerten; erst nach Daten entscheiden.
4. **Bündelung als Bauvorgabe für Aufgaben.** Ohne Mitläufer liegt die Last bei 8 bis 12 Minuten Wiederholung am Tag im Schnitt, mit Mitläufern bei 4 bis 6 (Rechnung, Annahmen). *Empfehlung:* Autoren-Auftrag: jede Satzaufgabe nennt Hauptgegenstand und bis zu 3 Mitläufer; Rand-Wörter enden bei 56 Tagen. Wenn das nicht gewollt ist, muss die Tagesmenge auf 40 steigen oder der Stoff pro Woche sinken.
5. **Neu-Drossel und Reisezeiten.** Wie streng darf die App neuen Stoff bremsen (1,5 und 3 Tagesmengen), und soll es den Mini-Tag geben? *Empfehlung:* Drossel mit freundlicher Meldung (kein hartes Sperren), Mini-Tag ja, Wiedereinstieg-Kurzcheck ab 14 Tagen Pause; Rückmeldung der Eltern nach der ersten Reise einholen.

### 6.4 Zweifel

- Die Regeln sind für 2 Kinder und eine Familie unterwegs gedacht und nur auf dem Papier und per Rechnung geprüft; die Last (Abschnitt 2.2) hängt an der Annahme "1 Lektion je Woche", die mir nicht vorlag.
- Aufgabenform A11 (Tippen mit geschlossener Lösungsmenge) erkennt laut Katalog nur einen Teil der richtigen Antworten; zu viele Fehlablehnungen würden die Beleg-Regeln aushöhlen. Das wird erst mit echten Kinderantworten sichtbar (`entscheidungen.md`, Versuch 9).
- Was die Quellen angeht, habe ich mehrere nur als Ausschnitt oder Zusammenfassung gelesen (vermerkt).
