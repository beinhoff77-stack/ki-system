
---

## 4. Wiederholung, „gekonnt“ und Tag-für-Tag-Plan

### 4.1 Regeln aus `gekonnt_und_wiederholung.md` (übernommen, alle Zahlen [Setzung])

| Baustein | Regel | Anpassung für L1/L2 |
|---|---|---|
| Leiter | 1, 3, 7, 14, 28, 56, 112 Tage; richtig: eine Stufe hoch; falsch: zwei Stufen runter (mindestens s0); mit Hilfe: Stufe bleibt, morgen wieder | Rand-Wörter (Stufe 3) enden bei 56 Tagen: in L1/L2 4 Lemmata |
| Beleg | richtiger Erstversuch ohne Hilfe; je Gegenstand und Tag höchstens 3 Belege, Fehler zählen immer; Tageswechsel 4 Uhr | unverändert |
| Wort „gekonnt“ | 3 Belege im Abstand 1 / 3 / 7 Tage (frühestens Tag 11 nach dem Erstlernen), mindestens 2 getippt (A11), höchstens 1 Auswahl; Kern-Wörter mindestens 1 Beleg im Satz; A19 liefert nie einen Beleg | Satzbeleg für die 22 Kern-Wörter aus kurzen Sätzen der Stoffgrenze (Abschnitt 5, Zeile „Kern-Wörter im Satz“) |
| Ziel „gekonnt“ | 6 Belege an mindestens 3 Tagen, Spanne mindestens 6 Tage, mindestens 3 Items, die das Kind vorher nie sah; in den letzten 8 Versuchen höchstens 1 Fehler und die letzten 2 richtig; bilden: 4 von 6 getippt (A07); erkennen: 2 von 6 im ganzen Satz | Für Form-Ziele „im ganzen Satz“ nur dort, wo die Form im Satz mehrdeutig ist (Vokativ, Nom. Pl. -a); sonst Wortform mit Genus/Lemma als Kontext |
| Satz-Gegenstand „gekonnt“ | im Entwurf: mindestens 4 verschiedene Sätze, **davon 2 frei (Modell)** | **Für L1/L2 geändert (Entscheidung 1):** 4 verschiedene Sätze aus A09/A10/A17 über mindestens 3 Tage; freie Sätze zählen nur, wenn vorhanden. Sonst kann „gekonnt“ ohne Modell nie erreicht werden |
| Schritt „gekonnt“ | abgeleitet: Stationen 1 bis 7 bestanden, alle Ziele gekonnt, bei Satzlehre der Satz-Gegenstand, dazu Mischrunde mit 5 von 6 richtig, mindestens 3 Tage danach | 2 Mischrunden im Plan (Tag 18, Tag 22) |
| Anzeige zweistufig | **„sitzt heute“**: in dieser Sitzung einmal richtig (nur Sitzungsebene); **„gekonnt“**: Regel oben, bleibt nach späterem Fehler bestehen, dann „gekonnt, wackelt“; Cockpit zusätzlich „gekonnt und sicher“ (nicht wackelnd, nichts überfällig) | Kind sieht beide Stufen getrennt, Eltern zusätzlich die dritte Zahl |
| Reihenfolge | **Wiederholungsblock zuerst** (Reparatur 8 je Tag, dann fällig nach Dringlichkeit, dann Neues). Wörter in Päckchen zu 8 bis 10, Formen und Ziele gemischt ab Tag 2, Sätze zuletzt | unverändert |
| Menge | Zielwert 20 bis 25 Aufgaben, Deckel 40 Aufgaben oder 12 Minuten; Neu-Drossel bei mehr als 35 offenen (nur 1 Runde Neues), bei mehr als 75 Aufholtag | als Obergrenzen, nicht als Pflicht |
| Pausen | G 0 bis 2 normal; 3 bis 6 ohne Strafe; 7 bis 14 Wiedereinstieg; über 14 Kurzcheck; Mini-Tag mit 8 Aufgaben | unverändert |
| **Bündelung** | eine Aufgabe hat einen Hauptgegenstand und höchstens 3 Mitläufer (Mitläufer rücken eine Stufe vor, bekommen keinen Beleg) | **Bauvorgabe an die Aufgabenautoren**, Details unten |

**Bündelung als Bauvorgabe (für Autor, Skript und Prüfer) [Setzung, Ableitung]:**
1. Jede Satzaufgabe nennt in ihren Metadaten Hauptgegenstand und bis zu 3 Mitläufer (Wort, Ziel, Satz-Gegenstand). Ein Satz wie Subjekt + Adverb + Prädikat bucht damit zwei bis vier Gegenstände.
2. Form-Aufgaben aus der Formen-Erzeugung buchen als Hauptgegenstand das Ziel, als Mitläufer das Lemma (ein Wort wird bei jeder Formaufgabe mitgeprüft).
3. Jedes der 22 Kern-Wörter muss in mindestens einem Satz mit Beleg-Aufgabe vorkommen; der Abdeckungsplan wird per Skript geprüft (Wort ↔ Satz-ID).
4. Ohne Bündelung steigt die Last auf das Doppelte (Tabelle 4.3, Spalte „fällig gesamt“ gegen „Aufgaben bei Bündelung 2“). In L1/L2 ist die Bündelung schwächer als später, weil es nur kurze Sätze und wenige Wörter pro Satz gibt [Einschätzung]; die Tabelle rechnet trotzdem mit Faktor 2.

### 4.2 Annahmen der Rechnung (Skript `sitzungsplan.py`, Monte-Carlo, 2.000 Läufe, Zufallskern 7) [Annahme]

- 1 Sitzung je Lerntag; Lerntage Montag bis Freitag, Wochenende frei (Variante in 4.4). Reihenfolge der Sitzungen wie in Abschnitt 3.
- Neue Gegenstände am Sitzungstag (kein Beleg am Erstlerntag). Erste Fälligkeit 1 Tag später; Leiter 1/3/7/14/28/56/112; was an einem freien Tag fällig wird, kommt am nächsten Lerntag dran.
- Jede fällige Wiederholung wird am Lerntag bearbeitet; Fehlerquote 15 % [Annahme aus gekonnt-Entwurf]; richtig: eine Stufe hoch, falsch: zwei runter.
- „gekonnt“ in der Tabelle = mindestens 3 richtige Wiederholungen (Vereinfachung: die Zusatzbedingungen aus 4.1 gelten als erfüllt).
- Gegenstände: 60 Wörter, 29 Ziele (23 + 6 Vorschritt-Ziele), 2 Satz-Gegenstände = 91. Die Mischrunden (+6 Aufgaben) stehen nicht in den Zahlen, sondern als Zusatz in der Spalte „Neue Sitzung“. Streuung der Termine entfällt (bei Abständen bis 7 Tage wirkungslos).
- „Aufgaben bei Bündelung 2“ = fällige Gegenstände ÷ 2 [Setzung aus gekonnt-Entwurf]. Sekunden je Aufgabe sind nicht angenommen (es gibt keine festen Tagesminuten).

### 4.3 Tag-für-Tag-Plan, erste 3 Wochen (Tag 1 bis 21) plus Tage 22 bis 28

Spalten: neue Gegenstände je Art (nur Neues der Sitzung), fällige Wiederholungen (Mittel der 2.000 Läufe; 90 %-Wert = Tag, an dem 1 von 10 Läufen darüber liegt), Aufgaben bei Bündelung 2, Zahl der als „gekonnt“ erreichten Gegenstände (von 91). „Satz“ = Satz-Gegenstände (Übersetzen im Satz).

| Tag | Wo | Neue Sitzung | neu: Wörter | neu: Ziele | neu: Satz-Geg. | fällig: Wörter | fällig: Ziele + Satz | fällig gesamt (Mittel / 90 %) | Aufgaben bei Bündelung 2 | gekonnt (Gegenstände) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Mo | V1 | 0 | 3 | 0 | 0.0 | 0.0 | 0.0 / 0 | 0.0 | 0 |
| 2 | Di | V2 | 0 | 3 | 0 | 0.0 | 3.0 | 3.0 / 3 | 1.5 | 0 |
| 3 | Mi | R1 | 8 | 2 | 0 | 0.0 | 3.5 | 3.5 / 4 | 1.7 | 0 |
| 4 | Do | R2 | 0 | 1 | 0 | 8.0 | 2.5 | 10.5 / 11 | 5.3 | 0 |
| 5 | Fr | R3 | 8 | 2 | 0 | 1.2 | 3.9 | 5.1 / 7 | 2.6 | 0 |
| 6 | Sa | frei | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | So | frei | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | Mo | R4 | 0 | 1 | 0 | 16.0 | 8.8 | 24.8 / 26 | 12.4 | 0 |
| 9 | Di | R5 | 8 | 2 | 0 | 2.4 | 2.3 | 4.7 / 7 | 2.4 | 0 |
| 10 | Mi | R6 | 0 | 2 | 0 | 8.4 | 2.4 | 10.7 / 12 | 5.4 | 0 |
| 11 | Do | R7 | 0 | 1 | 1 | 8.2 | 4.5 | 12.7 / 15 | 6.3 | 0 |
| 12 | Fr | R8 | 3 | 2 | 0 | 3.2 | 6.9 | 10.1 / 13 | 5.1 | 4 |
| 13 | Sa | frei | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| 14 | So | frei | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| 15 | Mo | R9 | 0 | 2 | 0 | 19.3 | 14.7 | 34.0 / 36 | 17.0 | 16 |
| 16 | Di | R10 | 8 | 2 | 0 | 2.9 | 4.2 | 7.1 / 10 | 3.6 | 17 |
| 17 | Mi | R11 | 8 | 2 | 0 | 8.4 | 2.6 | 11.1 / 12 | 5.5 | 18 |
| 18 | Do | R12 + Mischrunde 1 (6) | 1 | 2 | 1 | 18.1 | 6.8 | 24.9 / 28 | 12.5 | 24 |
| 19 | Fr | R13 | 8 | 2 | 0 | 7.9 | 9.4 | 17.3 / 21 | 8.6 | 29 |
| 20 | Sa | frei | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 29 |
| 21 | So | frei | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 29 |
| 22 | Mo | T0 + Mischrunde 2 (6) | 8 | 0 | 0 | 35.2 | 16.4 | 51.7 / 55 | 25.8 | 40 |
| 23 | Di | T1 | 0 | 0 | 0 | 13.2 | 2.5 | 15.8 / 19 | 7.9 | 42 |
| 24 | Mi | (nur Wiederholung) | 0 | 0 | 0 | 2.1 | 0.4 | 2.4 / 4 | 1.2 | 42 |
| 25 | Do | (nur Wiederholung) | 0 | 0 | 0 | 10.6 | 5.1 | 15.7 / 19 | 7.9 | 46 |
| 26 | Fr | (nur Wiederholung) | 0 | 0 | 0 | 14.9 | 7.8 | 22.6 / 27 | 11.3 | 51 |
| 27 | Sa | frei | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 51 |
| 28 | So | frei | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 51 |

**Lesehilfe [Ableitung aus der Tabelle]:**
- **Neues je Lerntag:** 0 bis 10 Gegenstände (Spitzen mit Päckchen: R1, R3, R5, R10, R11, R13 je 10, R12 4, T0 8). Insgesamt 91 neue Gegenstände in 17 Sitzungen.
- **Fällig:** Median 11 Gegenstände je Lerntag, das sind etwa 6 Aufgaben bei Bündelung 2. An den Spitzentagen sind etwa 55 bis 70 % der Fälligen Wörter.
- **Montagsspitzen:** Tag 8 (25), Tag 15 (34), Tag 22 (52). Sie entstehen, weil Samstag und Sonntag fällige Gegenstände auf Montag schieben. Tag 22 liegt über dem Deckel von 40, bei Bündelung 2 mit 26 Aufgaben knapp über dem Zielwert 20 bis 25: der Rest bleibt fällig (Deckel greift). Gegenmittel [Einschätzung, nicht gerechnet]: am Freitag Fälligkeiten des Wochenendes vorziehen (frühestens 1 Tag) oder freiwillige Mini-Runde am Wochenende.
- **„gekonnt“:** nach 3 Wochen (Tag 21) erst 29 von 91 Gegenständen, nach 4 Wochen (Tag 28) 51. Das frühestmögliche „gekonnt“ (Tag 11 nach Erstlernen) wird durch Wochenenden und Fehler hinausgeschoben; das Kind sieht deshalb von Anfang an „sitzt heute“ (Entscheidung 3 des gekonnt-Entwurfs).
- Nach dem Transfer (Tage 24 bis 26, nur Wiederholung) liegen die Fälligen zwischen 2 und 23; der Höchstwert in 28 Tagen ist 52 (Tag 22).

### 4.4 Empfindlichkeit (Skript `sitzungsplan.py`, 1.000 Läufe je Variante)

| Variante | letzte Sitzung (Kalendertag) | Spitze fällig (Mittel, Tag) | Spitze 90 %-Wert | Median fällig je Lerntag | Lerntage über 35 Aufgaben (Bündelung 2) |
|---|---|---|---|---|---|
| A Basis: 5 Lerntage/Woche, 1 Sitzung/Lerntag | 23 | 52 (Tag 22) | 55 | 11 | 0 |
| B 7 Lerntage/Woche, 1 Sitzung/Tag | 17 | 30 (Tag 16) | 33 | 13 | 0 |
| C 5 Lerntage/Woche, 2 Sitzungen/Lerntag | 11 | 67 (Tag 15) | 71 | 15 | 0 |
| D wie A, aber Reisepause 10 Tage ab Tag 12 | 28 | 42 (Tag 22) | 42 | 8 | 0 |

Folge [Ableitung]: Wer täglich lernt (B), erreicht den Transfer an Tag 17 mit geringer Spitze (30 Fällige). Wer zwei Sitzungen je Lerntag macht (C), ist an Tag 11 fertig, aber mit Spitze 67 Fälligen (Bündelung 2: 34 Aufgaben); das liegt nahe an der Neu-Drossel (35 offen). Eine Reisepause von 10 Tagen (D) verschiebt nichts Verlorenes, senkt den Median, aber die Rückkehr (Tag 22) bringt 42 Fällige auf einmal; Wiedereinstieg nach Pausenregel 7 bis 14 Tage (Tag 1 nur Wiederholung).
