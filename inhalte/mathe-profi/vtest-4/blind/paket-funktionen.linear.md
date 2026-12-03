# Blindlösung funktionen.linear (Klasse 8)

Du bist ein Kind der genannten Klassenstufe und löst Aufgaben nur mit dem, was in den Lernkarten (Erklärungen) und im Aufgabentext steht. Du hast keine anderen Hilfen.
Die Lernkarten stehen in der Reihenfolge, in der das Kind sie lernt. Zu jeder Aufgabe darfst du nur die Karten benutzen, die VOR ihr im Paket stehen (Bilder der Karten sind hier nicht abgedruckt, ihr Schritt-Text steht da).
Für JEDE Aufgabe gib an:
1. antwort (Format siehe „Antwortformat“ unter der Aufgabe),
2. unbekannte_woerter: jedes Wort oder Zeichen, das du aus den Lernkarten nicht kennst oder nicht verstehst (leere Liste, wenn keins),
3. zweite_lesart: jede zweite mögliche Lesart des Textes oder der Optionen, bei der eine andere Antwort herauskäme (leerer Text, wenn keine),
4. lesen: „einmal“, wenn du die Aufgabe beim ersten Lesen verstanden hast, „zweimal“, wenn du sie zweimal lesen musstest,
5. unsicher: warum du dir bei der Antwort unsicher bist (leerer Text, wenn sicher).
Ausgabe: genau EIN JSON-Objekt, Schlüssel = Kennung, z. B.
{"VT4-001": {"antwort": "B", "unbekannte_woerter": [], "zweite_lesart": "", "lesen": "einmal", "unsicher": ""},
 "VT4-002": {"antwort": 7.5, ...}, "VT4-003": {"antwort": [3, -4], ...}}
Antwortformate: Auswahl = ein Buchstabe A, B, C oder D. Zahl = eine Zahl (Dezimalkomma oder -punkt, nur die Zahl, ohne Einheit). Lücken = JSON-Liste mit je einer Zahl pro Feld □, in der Reihenfolge von links nach rechts und von oben nach unten (auch Negatives, z. B. [2, -4]).

Ziel des Themas: Lineare Funktionen y = m · x + t deuten, Geradengleichungen aufstellen, Schnittpunkte und Lage von Geraden bestimmen.
Merke: m = Steigung (Änderung pro 1 nach rechts), t = y-Achsenabschnitt. | m = (y₂ − y₁) : (x₂ − x₁). | Parallel: m₁ = m₂. Senkrecht: m₁ · m₂ = −1. | Proportional: y = k · x, Gerade durch den Ursprung.

### Lernkarte 1: „Steigung m und Achsenabschnitt t“
Einstieg: Ein Taxi kostet 3 € Grundpreis und 2 € pro Kilometer. Im Koordinatensystem liegen alle Preise auf einer geraden Linie. So eine Zuordnung heißt lineare Funktion.
Regel: m steht vor dem x, t steht allein. Vorher in die Form y = m · x + t bringen und das Vorzeichen mitnehmen.
Wörter: lineare Funktion: ihr Graph ist eine Gerade: y = m · x + t; m (Steigung): so viel geht es hoch, wenn man 1 nach rechts geht; t (y-Achsenabschnitt): der Startwert: dort trifft die Gerade die y-Achse
Schritt 1: Preis = 3 + 2x. Umsortiert, mit x vorne: y = 2x + 3.
Schritt 2: Die Zahl ohne x ist t = 3: der Grundpreis bei 0 km. [Bild, hier nur als Text wiedergegeben]
Schritt 3: Vor x: m = 2. 2 km kosten 4 € mehr, 2 € je km. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: Bei y = 5 − 2x ist m nicht 5. Die Steigung ist die Zahl vor dem x, mit Vorzeichen: −2. Die Gerade fällt.

## Aufgabe VT4-001
Die Gerade g hat die Gleichung y = 4 − 3x. Die Gerade h ist genauso steil wie g und trifft die y-Achse 5 Einheiten höher als g. Wie lautet die Gleichung von h?
Felder zum Ausfüllen: y = □x + □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT4-002
Ein Kind liest bei y = 5 − 2x die Steigung ab.
Zeile 1: Die Gleichung ist y = 5 − 2x.
Zeile 2: Die Zahl vor dem x ist 2, also m = 2.
Zeile 3: Die Zahl ohne x ist 5, also t = 5.
Zeile 4: Die Gerade trifft die y-Achse bei 5.
In welcher Zeile steckt der erste Fehler, und wie groß ist m richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: m = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT4-003
Eine Gerade fällt (sie geht von links nach rechts nach unten) und trifft die y-Achse bei −3. Welche Gleichung kann zu ihr gehören?
A) y = 2x − 3
B) y = −3x + 2
C) y = 3 − 2x
D) y = −3 − 2x
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-004
Welche Aussage über g: y = 2x + 3 und h: y = 2x − 1 stimmt?
A) g und h sind gleich steil; h liegt um 4 tiefer als g.
B) h ist flacher als g; bei h steht ein Minus vor der 1.
C) g und h treffen die y-Achse im selben Punkt (0 | 3).
D) h ist steiler als g; bei h ist die Zahl −1 kleiner.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-005
Lea sagt: „Bei jeder Geraden y = m · x + t ist t größer als m.“ Welche Gerade zeigt, dass das nicht stimmt?
A) y = 6 − 4x
B) y = 3 − x
C) y = 2x + 9
D) y = 4x + 1
Antwortformat: ein Buchstabe A–D

### Lernkarte 2: „Gerade zeichnen und am Graphen ablesen“
Einstieg: Eine Treppe beginnt auf einem Podest, 1 dm über dem Boden. Jede Stufe ist 3 dm tief und 2 dm hoch. Die Linie über die Stufenkanten ist eine Gerade; eine Stufe ist ihr Steigungsdreieck.
Regel: Erst t auf der y-Achse, dann das Steigungsdreieck. Bei m = a/b: b nach rechts, a nach oben (bei negativem m nach unten).
Wörter: Steigungsdreieck: Dreieck unter der Geraden: so weit nach rechts, so weit nach oben – wie eine Treppenstufe; Gitterpunkt: Punkt, an dem sich zwei Kästchenlinien kreuzen; beide Koordinaten sind ganze Zahlen
Schritt 1: Der Start liegt auf der y-Achse bei t = 1: der Gitterpunkt (0 | 1). [Bild, hier nur als Text wiedergegeben]
Schritt 2: Eine Stufe: 3 nach rechts, 2 nach oben. So kommst du zu (3 | 3). [Bild, hier nur als Text wiedergegeben]
Schritt 3: Die Gerade durch beide Punkte ist der Graph von y = (2/3)x + 1. [Bild, hier nur als Text wiedergegeben]
Schritt 4: Rückwärts liest du ab: Höhe durch Tiefe der Stufe, also m = 2 : 3.
Typischer Fehler: Die Stufe nicht kippen: 2 nach rechts und 3 nach oben ergibt m = 3 : 2. Das wäre eine viel steilere Treppe.

## Aufgabe VT4-006
Eine Gerade hat die Steigung 3/2 und geht durch den Gitterpunkt A(4 | 2). Man geht von A aus dreimal ein Steigungsdreieck zurück, also nach links und nach unten. Welchen Gitterpunkt erreicht man?
Felder zum Ausfüllen: (□ | □)  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT4-007
Ein Kind zeichnet y = (2/3)x + 1.
Zeile 1: Der Start ist t = 1, also (0 | 1).
Zeile 2: Die Steigung 2/3 heißt: 2 nach rechts und 3 nach oben.
Zeile 3: Das ergibt den Punkt (2 | 4).
Zeile 4: Die Gerade geht durch (0 | 1) und (2 | 4).
In welcher Zeile steckt der erste Fehler, und wie heißt der zweite Punkt richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: (□ | □)  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 3 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT4-008
Man zeichnet eine Gerade so: Start bei (0 | 2), dann immer 3 nach rechts und 2 nach unten. Welche Gleichung hat die Gerade?
A) y = −(2/3)x + 2
B) y = −(3/2)x + 2
C) y = (2/3)x + 2
D) y = −(2/3)x − 2
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-009
Lea sagt: „Der Punkt (6 | 5) liegt auf der Geraden y = (2/3)x + 1.“ Wie kann man das mit Steigungsdreiecken zeigen?
A) Von (0 | 1) einmal 6 nach rechts und 5 nach oben gehen.
B) Von (0 | 1) zweimal 2 nach rechts und 3 nach oben gehen: man landet bei (4 | 7).
C) Von (0 | 1) zweimal 3 nach rechts und 2 nach oben gehen: man landet bei (6 | 5).
D) Von (0 | 1) sechsmal 1 nach rechts und 2 nach oben gehen.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-010
Auf der Geraden y = (3/4)x + 1 liegen Punkte, bei denen x und y ganze Zahlen sind (Gitterpunkte). Wie viele solche Punkte gibt es für x = 0, 1, 2, …, 12?
Antwortformat: eine Zahl

### Lernkarte 3: „Steigung aus zwei Punkten“
Einstieg: Ein Wanderweg steigt gleichmäßig. Von Kilometer 1 bis Kilometer 4 gewinnst du 6 m Höhe. Höhenunterschied geteilt durch Wegunterschied ist die Steigung.
Regel: Steigung = nach oben : nach rechts. Mit zwei Punkten: m = (y₂ − y₁) : (x₂ − x₁).
Wörter: Steigung: Höhenunterschied : Unterschied nach rechts; P(1 | 3): Punkt bei x = 1 und y = 3
Schritt 1: Die Punkte sind P(1 | 3) und Q(4 | 9).
Schritt 2: Nach rechts: 4 − 1 = 3. [Bild, hier nur als Text wiedergegeben]
Schritt 3: Nach oben: 9 − 3 = 6. [Bild, hier nur als Text wiedergegeben]
Schritt 4: Steigung: 6 : 3, also m = 2.
Typischer Fehler: m = 3 : 6 = 0,5 ist falsch. Der Höhenunterschied kommt nach oben in den Bruch, die Strecke nach rechts nach unten.

## Aufgabe VT4-011
Die Punkte A(1 | 2), B(3 | 8) und C(5 | c) liegen auf einer Geraden. Wie groß ist c?
Antwortformat: eine Zahl

## Aufgabe VT4-012
Ein Kind berechnet die Steigung durch P(1 | 7) und Q(4 | 1).
Zeile 1: Nach rechts: 4 − 1 = 3.
Zeile 2: Nach oben: 7 − 1 = 6.
Zeile 3: Steigung: m = 6 : 3 = 2.
Zeile 4: Die Gerade steigt.
In welcher Zeile steckt der erste Fehler, und wie groß ist m richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: m = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT4-013
Für A(1 | 3) und B(5 | 11) rechnet Tim (11 − 3) : (5 − 1) und Ben (3 − 11) : (1 − 5). Wer hat recht?
A) Nur Tim, denn man muss mit dem Punkt mit dem größeren x beginnen.
B) Beide, denn Ben vertauscht in Zähler und Nenner gleichzeitig; beide erhalten 2.
C) Nur Ben, denn man muss mit dem Punkt mit dem kleineren x beginnen.
D) Keiner, denn bei Ben kommt ein negativer Wert heraus.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-014
Durch A(1 | 3) und B(4 | 9) geht eine Gerade mit m = 2. Jetzt wird B auf B′(4 | 12) verschoben. Wie groß ist die Steigung durch A und B′?
Antwortformat: eine Zahl

## Aufgabe VT4-015
Weg 1 steigt von (0 | 100) nach (4 | 130). Weg 2 steigt von (0 | 100) nach (6 | 142). Welcher Weg ist steiler?
A) Weg 2, denn er ist länger (6 statt 4 nach rechts).
B) Weg 2, denn er steigt höher (42 statt 30).
C) Beide gleich, denn beide beginnen bei (0 | 100).
D) Weg 1, denn seine Steigung ist 7,5 und die von Weg 2 ist 7.
Antwortformat: ein Buchstabe A–D

### Lernkarte 4: „Proportionalität: Ursprungsgerade“
Einstieg: Am Obststand kostet 1 kg Äpfel 2,50 €. Doppelt so viel kostet doppelt so viel, nichts kostet nichts. So eine Zuordnung heißt direkt proportional.
Regel: Proportional heißt y = k · x, Gerade durch den Ursprung. k berechnest du als y : x.
Wörter: direkt proportional: doppelt so viel → doppelt so teuer, 0 → 0; k: der Preis für 1 kg, allgemein y : x; Ursprung O: der Nullpunkt (0 | 0)
Schritt 1: 3 kg kosten 7,50 €. [Bild, hier nur als Text wiedergegeben]
Schritt 2: Preis für 1 kg: 7,50 € : 3 = 2,50 €. Das ist k. [Bild, hier nur als Text wiedergegeben]
Schritt 3: Die Funktion heißt y = 2,5 · x. Sie geht durch den Ursprung O.
Typischer Fehler: y = 2x + 1 ist nicht proportional: Bei 0 kg müsstest du 1 € zahlen. Die Gerade verfehlt den Ursprung.

## Aufgabe VT4-016
Die Gerade y = k · x geht durch P(4 | 10). Lea sagt: „Wird x verdreifacht, wird auch y verdreifacht.“ Ben sagt: „Wird x um 3 größer, wird y auch um 3 größer.“ Wer hat recht?
A) Nur Lea, denn x = 12 gibt y = 30, das Dreifache von 10; bei Ben wächst y auf 17,5.
B) Beide, denn bei einer Ursprungsgeraden wächst y um genauso viel wie x wächst.
C) Nur Ben, denn aus x = 4 wird x = 7 und y wächst dabei um 3 mit.
D) Keiner, denn k = 2,5 ist keine ganze Zahl.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-017
Ein Kind prüft, ob Stückzahl und Preis direkt proportional sind.
Zeile 1: 3 Stück kosten 12 €: k = 12 : 3 = 4.
Zeile 2: 5 Stück kosten 20 €: k = 20 : 5 = 4.
Zeile 3: 8 Stück kosten 36 €: k = 36 : 8 = 4,5.
Zeile 4: Die drei k sind fast gleich, also ist es proportional.
In welcher Zeile steckt der erste Fehler, und wie viel € müssten 8 Stück bei Proportionalität kosten?
Felder zum Ausfüllen: Fehler in Zeile □, 8 Stück müssten □ € kosten  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT4-018
Welche dieser Geraden geht durch den Ursprung?
A) y = 0,5x + 0,5
B) y = 0,5 − x
C) y = 2x + 2
D) y = −0,5x
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-019
Die Gerade y = k · x geht durch P(2 | 6). Man ändert x von 2 auf 10. Auf das Wievielfache wird y?
Antwortformat: eine Zahl

## Aufgabe VT4-020
Ein Fotobuch kostet 9 € für den Einband und 0,50 € je Seite. Mit 20 Seiten kostet es 19 €. Lea sagt: „Mit 40 Seiten kostet es das Doppelte.“ Wie viel € kostet es mit 40 Seiten wirklich?
Antwortformat: eine Zahl

### Lernkarte 5: „Geradengleichung aufstellen“
Einstieg: Du kennst die Steigung eines Weges und einen Punkt, an dem du gerade bist. Daraus berechnest du, wo der Weg beginnt. So stellst du die Geradengleichung auf.
Regel: Setze den Punkt ein und löse nach t auf. Bei zwei Punkten berechnest du zuerst m.
Wörter: Geradengleichung: y = m · x + t mit festen Zahlen für m und t
Schritt 1: Gegeben: m = 3 und P(2 | 1). Gesucht ist t.
Schritt 2: P einsetzen: 1 = 3 · 2 + t, also 1 = 6 + t.
Schritt 3: 6 abziehen: t = −5. [Bild, hier nur als Text wiedergegeben]
Schritt 4: Die Geradengleichung lautet y = 3x − 5. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: Bei P(2 | 1) ist x = 2 und y = 1, nicht umgekehrt. Vertauscht kommt t = −1 heraus – die Gerade verfehlt P.

## Aufgabe VT4-021
Die Gerade g geht durch A(2 | 7) und C(4 | 13). Die Gerade h ist genauso steil wie g und geht durch B(1 | −2). Wo trifft h die y-Achse? Gib den y-Wert an.
Antwortformat: eine Zahl

## Aufgabe VT4-022
Ein Kind sucht die Gerade mit m = −2 durch P(3 | 4).
Zeile 1: Einsetzen von x = 3 und y = 4 in y = m · x + t.
Zeile 2: 4 = −2 · 3 + t, also 4 = −6 + t.
Zeile 3: Nach t auflösen: t = 4 − 6 = −2.
Zeile 4: Die Gerade ist y = −2x − 2.
In welcher Zeile steckt der erste Fehler, und wie groß ist t richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: t = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT4-023
Eine Gerade y = m · x + t hat t = 1 und geht durch P(2 | 7). Wie groß ist m?
Antwortformat: eine Zahl

## Aufgabe VT4-024
Eine Gerade y = m · x + t geht durch P(2 | 1). Welche weitere Angabe legt die Gleichung genau fest?
A) Der Wert t ist positiv.
B) Die Steigung ist m = 3.
C) Die Gerade steigt von links nach rechts.
D) Die Gerade schneidet die x-Achse.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-025
Ein Becken wird gleichmäßig gefüllt. Nach 2 Minuten sind 50 Liter drin, nach 6 Minuten 130 Liter. Wie viele Liter waren schon am Anfang drin?
Antwortformat: eine Zahl

### Lernkarte 6: „Schnittpunkte berechnen“
Einstieg: Zwei Freunde laufen dieselbe Strecke, einer startet früher, der andere ist schneller. Beim Einholen sind beide zur selben Zeit am selben Ort. Im Bild ist das der Schnittpunkt.
Regel: Für den Schnittpunkt setzt du die Terme gleich. Mit der x-Achse: y = 0. Mit der y-Achse: x = 0.
Wörter: Schnittpunkt: der Punkt, der auf beiden Geraden liegt; gleichsetzen: die beiden Terme für y gleich setzen
Schritt 1: g: y = 2x − 1 und h: y = −x + 5.
Schritt 2: Im Schnittpunkt ist y gleich, also gleichsetzen: 2x − 1 = −x + 5.
Schritt 3: x und 1 dazuzählen: 3x = 6, also x = 2.
Schritt 4: In g: y = 2 · 2 − 1 = 3. S(2 | 3) [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: (0 | −1) ist der Schnitt mit der y-Achse, nicht mit der x-Achse. Für die x-Achse setzt du y = 0: x = 0,5.

## Aufgabe VT4-026
Die Geraden g: y = 2x + 1 und h: y = −0,5x + c schneiden sich bei x = 4. An welcher Stelle x schneidet h die x-Achse?
Antwortformat: eine Zahl

## Aufgabe VT4-027
Ein Kind berechnet den Schnittpunkt von g: y = 3x − 2 und h: y = −x + 14.
Zeile 1: Gleichsetzen: 3x − 2 = −x + 14.
Zeile 2: Das x auf eine Seite: 4x = 14 − 2 = 12.
Zeile 3: Also x = 3.
Zeile 4: In g: y = 3 · 3 − 2 = 7, also S(3 | 7).
In welcher Zeile steckt der erste Fehler, und wie groß ist x richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: x = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT4-028
Beim Gleichsetzen von y = 2x + 1 und y = 2x − 3 entsteht 2x + 1 = 2x − 3. Das führt auf 1 = −3. Was bedeutet das?
A) Die Geraden schneiden sich bei x = 0.
B) Die beiden Geraden sind dieselbe Gerade.
C) Die Geraden haben keinen Schnittpunkt.
D) Die Geraden schneiden sich bei x = −4.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-029
Die Gerade y = 2x − 6 trifft die x-Achse im Punkt A und die y-Achse im Punkt B. Mit dem Ursprung O(0 | 0) bilden A und B ein Dreieck. Wie groß ist seine Fläche (eine Einheit = 1 cm, Ergebnis in cm²)?
Antwortformat: eine Zahl

## Aufgabe VT4-030
Mia hat 20 € gespart und legt jede Woche 2 € dazu. Jan hat 8 € und legt jede Woche 4 € dazu. Nach wie vielen Wochen haben beide gleich viel?
Antwortformat: eine Zahl

### Lernkarte 7: „Parallel oder senkrecht?“
Einstieg: Bahngleise treffen sich nie, sie sind parallel. Eine Straße, die eine andere im rechten Winkel kreuzt, steht senkrecht auf ihr. Das erkennst du an den Steigungen.
Regel: Gleiche Steigung: parallel. Produkt der Steigungen −1: senkrecht.
Wörter: parallel: gleich steil, ohne Schnittpunkt; senkrecht: im rechten Winkel, wie ein Kreuz; m₁: die Steigung der ersten Geraden; m₂ die der zweiten
Schritt 1: g: y = 2x + 1 hat m₁ = 2: 2 nach rechts, 4 hoch. [Bild, hier nur als Text wiedergegeben]
Schritt 2: h: y = −0,5x + 3 hat m₂ = −0,5: 2 rechts, 1 runter. [Bild, hier nur als Text wiedergegeben]
Schritt 3: Verschiedene Steigungen: nicht parallel. Produkt: 2 · (−0,5) = −1.
Schritt 4: Produkt −1 heißt: g und h stehen senkrecht.
Typischer Fehler: y = 2x + 1 und y = −2x + 1 sind nicht senkrecht: 2 · (−2) = −4. Nötig ist der negative Kehrwert −1/2.

## Aufgabe VT4-031
Die Gerade g hat die Gleichung y = 2x + 3. Die Gerade h steht senkrecht auf g und geht durch P(6 | 1). Wo trifft h die y-Achse? Gib den y-Wert an.
Antwortformat: eine Zahl

## Aufgabe VT4-032
Ein Kind prüft, ob g: y = 5x − 1 und h: y = −0,2x + 2 senkrecht sind.
Zeile 1: m₁ = 5 und m₂ = −0,2.
Zeile 2: Die Steigungen sind verschieden, also nicht parallel.
Zeile 3: Die Summe ist 5 + (−0,2) = 4,8, nicht −1.
Zeile 4: Also sind g und h nicht senkrecht.
In welcher Zeile steckt der erste Fehler, und wie groß ist m₁ · m₂?
Felder zum Ausfüllen: Fehler in Zeile □, m₁ · m₂ = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT4-033
Die Gerade g geht durch (0 | 1) und (2 | 5). Welche Gerade ist parallel zu g?
A) y = 2x − 3
B) y = 4x + 1
C) y = −2x + 5
D) y = 0,5x + 1
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-034
Die Geraden g: y = 4x + 2 und h: y = −0,25x + 2 haben den gleichen y-Achsenabschnitt. Welche Aussage stimmt?
A) Sie sind parallel.
B) Sie sind weder parallel noch senkrecht, schneiden sich aber in (0 | 2).
C) Sie sind dieselbe Gerade.
D) Sie sind senkrecht und schneiden sich in (0 | 2).
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-035
Vier Geraden: a: y = 2x + 1, b: y = −0,5x + 3, c: y = 2x − 4, d: y = 0,5x. Wie viele der sechs Paare (a und b, a und c, …) stehen senkrecht aufeinander?
Antwortformat: eine Zahl

### Lernkarte 8: „Einen Parameterwert einsetzen“
Einstieg: Ein Taxi kostet 2 € Grundgebühr plus einen Preis pro Kilometer. Jede Stadt legt diesen Preis anders fest. Die offene Zahl k heißt Parameter.
Regel: Parameter einsetzen: nur k ersetzen, alles andere bleibt. Jedes k gibt eine Gerade der Geradenschar.
Wörter: Parameter: eine Zahl in der Gleichung, die man frei wählen kann, hier k; Geradenschar: alle Geraden, die zu den verschiedenen Werten von k gehören
Schritt 1: Der Tarif y = k · x + 2 ist eine Geradenschar.
Schritt 2: Die Stadt legt k = 3 fest: y = 3x + 2. [Bild, hier nur als Text wiedergegeben]
Schritt 3: Für 4 km: y = 3 · 4 + 2 = 14, also 14 €. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: Für k = 3 nicht y = 3x + 3 schreiben. Der Parameter ersetzt nur das k, die Grundgebühr 2 bleibt.

## Aufgabe VT4-036
In der Schar y = k · x + 2 (k ist ein Parameter) geht eine Gerade durch P(3 | 11). Welchen Wert hat k, und welchen y-Wert hat diese Gerade bei x = 5?
Felder zum Ausfüllen: k = □, y = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT4-037
Ein Kind setzt k = 2 in die Schar y = (k + 1) · x − 3 ein.
Zeile 1: Aus (k + 1) wird (2 + 1).
Zeile 2: y = 2 + 1 · x − 3.
Zeile 3: Also y = x − 1.
Zeile 4: Bei x = 4 ist y = 4 − 1 = 3.
In welcher Zeile steckt der erste Fehler, und wie groß ist y bei x = 4 richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: y = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT4-038
Für k = 0, 1 und 2 entstehen aus y = k · x + 2 die Geraden y = 2, y = x + 2 und y = 2x + 2. Was haben alle Geraden dieser Schar gemeinsam?
A) Sie haben dieselbe Steigung.
B) Sie gehen durch den Punkt (0 | 2).
C) Sie gehen durch den Ursprung.
D) Sie schneiden die x-Achse an derselben Stelle.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-039
Ein Taxitarif lautet y = k · x + 2 (x in km, y in €; k ist der Preis je km). Eine Fahrt von 4 km kostet 14 €. Wie viel € kostet eine Fahrt von 10 km?
Antwortformat: eine Zahl

## Aufgabe VT4-040
Lea behauptet: „Bei jeder Geraden der Schar y = k · x + 2 ist der y-Wert bei x = 1 größer als 2.“ Für welches k stimmt das nicht?
A) k = 4
B) k = 1
C) k = −3
D) k = 0,5
Antwortformat: ein Buchstabe A–D

### Lernkarte 9: „Was bewirkt der Parameter?“
Einstieg: Ein Schieberegler in einer Mathe-App verändert die Zahl k. Je nachdem, wo k steht, dreht sich die Gerade oder sie rutscht hoch und runter.
Regel: Schau, wo der Parameter steht. Vor dem x dreht er die Gerade, als Zahlglied verschiebt er sie.
Wörter: Faktor vor x: die ganze Zahl oder Klammer, mit der x malgenommen wird – die Steigung; parallel zur x-Achse: waagrecht, Steigung 0
Schritt 1: In y = (k − 2)x + 1 steht k im Faktor vor x.
Schritt 2: Das Zahlglied ist immer 1: Alle Geraden gehen durch (0 | 1). [Bild, hier nur als Text wiedergegeben]
Schritt 3: Parallel zur x-Achse heißt Steigung 0: k − 2 = 0, k = 2. [Bild, hier nur als Text wiedergegeben]
Schritt 4: Fallend heißt k − 2 < 0, also k < 2. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: „k ist die Steigung“ ist falsch. Die Steigung ist der ganze Faktor vor x: für k = 5 also 3, nicht 5.

## Aufgabe VT4-041
Eine Gerade fällt, wenn sie von links nach rechts nach unten geht. Für welche k fällt die Gerade y = (4 − 2k) · x + 5?
A) k < 2
B) k > 2
C) k > −2
D) k < −2
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-042
Ein Kind sucht k, damit die Gerade y = (2k − 8) · x + 1 waagrecht ist.
Zeile 1: Waagrecht heißt: Die Steigung ist 0.
Zeile 2: Die Steigung ist k, also k = 0.
Zeile 3: Die gesuchte Gerade ist y = (2 · 0 − 8) · x + 1.
Zeile 4: Das ist die waagrechte Gerade.
In welcher Zeile steckt der erste Fehler, und für welches k ist die Gerade richtig waagrecht?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: k = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT4-043
In der Schar y = 2x + k ändert sich k. Welche Aussage stimmt?
A) Alle Geraden gehen durch den Ursprung; k dreht sie.
B) Alle Geraden gehen durch (0 | 2); k dreht sie.
C) Alle Geraden sind gleich steil; k verschiebt sie.
D) Alle Geraden schneiden die x-Achse an derselben Stelle.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-044
In der Schar y = (3k − 2) · x + 1 wird k um 2 größer. Um wie viel wird die Steigung größer?
Antwortformat: eine Zahl

## Aufgabe VT4-045
Für welchen Wert von k steht die Gerade y = (k − 2) · x + 1 senkrecht auf der Geraden y = 0,25x − 5?
Antwortformat: eine Zahl

### Lernkarte 10: „Geraden durch einen Punkt“
Einstieg: Ein Leuchtturm schickt Lichtstrahlen in viele Richtungen. Alle Strahlen starten am selben Punkt, nur die Steigung ist anders. So eine Schar heißt Geradenbüschel.
Regel: Parameter in der Steigung: Alle Geraden gehen durch einen Punkt Z. Z liegt dort, wo der Parameter keinen Einfluss hat.
Wörter: Geradenbüschel: alle Geraden der Schar gehen durch denselben Punkt; Z: der gemeinsame Punkt aller Geraden – der Leuchtturm
Schritt 1: Büschel y = m · (x − 1) + 3. Setze x = 1.
Schritt 2: Die Klammer wird 0, also y = 3 für jedes m.
Schritt 3: Gemeinsamer Punkt: Z(1 | 3). [Bild, hier nur als Text wiedergegeben]
Schritt 4: Durch Q(3 | 7): 7 = m · 2 + 3, also m = 2. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: Z(−1 | 3) ist falsch. Die Klammer (x − 1) wird null bei x = +1, das Vorzeichen dreht sich um.

## Aufgabe VT4-046
Alle Geraden y = m · (x − 2) + 5 gehen durch einen gemeinsamen Punkt. Eine davon geht auch durch Q(6 | 13). Wie groß ist m bei ihr, und welchen y-Wert hat sie bei x = 0?
Felder zum Ausfüllen: m = □, y = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT4-047
Ein Kind sucht den gemeinsamen Punkt Z des Büschels y = m · (x + 4) − 1.
Zeile 1: Der Parameter m soll keinen Einfluss haben.
Zeile 2: Das klappt, wenn die Klammer (x + 4) den Wert 0 hat.
Zeile 3: Also ist x = 4.
Zeile 4: Dann ist y = −1, also Z(4 | −1).
In welcher Zeile steckt der erste Fehler, und wie heißt Z richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: Z(□ | □)  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 3 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT4-048
Alle Geraden y = m · (x − 1) + 3 gehen durch Z(1 | 3). Wie viele dieser Geraden gehen durch Q(1 | 5)?
A) Genau eine, denn für ein passendes m geht eine Gerade durch jeden Punkt.
B) Keine, denn bei x = 1 ist y für jedes m gleich 3.
C) Genau zwei, denn Q liegt über Z, eine Gerade steigt und eine fällt.
D) Unendlich viele, denn alle Geraden gehen durch denselben Punkt.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-049
Welche Gleichung beschreibt alle Geraden mit der Steigung m, die durch Z(2 | −1) gehen?
A) y = m · (x + 2) − 1
B) y = m · (x − 2) + 1
C) y = m · x − 1
D) y = m · (x − 2) − 1
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-050
Zwei Geraden des Büschels y = m · (x − 2) + 1 stehen senkrecht aufeinander. Eine hat m = 2. In welchem Punkt schneiden sich die beiden Geraden?
Felder zum Ausfüllen: (□ | □)  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

### Lernkarte 11: „Lineare Funktionen im Sachzusammenhang“
Einstieg: Eine Kerze ist anfangs 20 cm hoch und wird pro Stunde 1,5 cm kürzer. Jede Zahl der Funktion erzählt davon. Diese Bedeutung herauszulesen heißt deuten.
Regel: t ist der Start, m die Änderung pro Einheit. Ein negatives m heißt: Die Größe nimmt ab.
Wörter: deuten: sagen, was eine Zahl in der Geschichte bedeutet; h(x): die Höhe der Kerze nach x Stunden; ≈: „ungefähr gleich“
Schritt 1: Die Funktion ist h(x) = −1,5x + 20.
Schritt 2: t = 20 ist der Start: 20 cm bei x = 0. [Bild, hier nur als Text wiedergegeben]
Schritt 3: m = −1,5: In 2 Stunden wird sie 3 cm kürzer, 1,5 cm je Stunde. [Bild, hier nur als Text wiedergegeben]
Schritt 4: Abgebrannt bei h = 0: 1,5x = 20, also x ≈ 13,3 h. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: m = −1,5 heißt nicht, dass die Kerze 1,5 cm hoch ist. m ist eine Änderung pro Stunde, keine Höhe.

## Aufgabe VT4-051
Zwei Handytarife: Tarif A kostet A(x) = 0,10x + 6 und Tarif B kostet B(x) = 0,20x + 2 (x in Minuten, Kosten in €). Die beiden Geraden schneiden sich in einem Punkt S. Was bedeutet S?
A) Bei 10 Minuten kosten beide Tarife gleich viel, nämlich 40 €.
B) Bei 40 Minuten kostet Tarif A 10 € mehr als Tarif B.
C) Bei 40 Minuten kosten beide Tarife gleich viel, nämlich 10 €.
D) Bei 4 Minuten kosten beide Tarife gleich viel, nämlich 6,40 €.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-052
Die Funktion V(x) = 80 − 4x gibt an, wie viele Liter nach x Minuten in einem Tank sind.
Zeile 1: t = 80: Am Anfang sind 80 Liter im Tank.
Zeile 2: m = 4: In jeder Minute kommen 4 Liter dazu.
Zeile 3: Nach 5 Minuten sind 80 + 4 · 5 = 100 Liter im Tank.
Zeile 4: Der Tank wird also voller.
In welcher Zeile steckt der erste Fehler, und wie viele Liter sind nach 5 Minuten richtig im Tank?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ Liter  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT4-053
Welche Geschichte passt zu W(x) = 40 − 5x (x in Minuten, W in Litern)?
A) Ein Becken hat 40 Liter und verliert jede Minute 5 Liter.
B) Ein Becken hat 5 Liter und bekommt jede Minute 40 Liter dazu.
C) Ein Becken hat 40 Liter und bekommt jede Minute 5 Liter dazu.
D) Ein Becken hat 40 Liter und ist nach 5 Minuten leer.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-054
Ein Handytarif kostet K(x) = 8 + 0,15x (x in Minuten, K in €). Der Anbieter erhöht den Preis je Minute von 0,15 € auf 0,20 €; die Grundgebühr bleibt. Um wie viel € steigt die Rechnung bei 100 Minuten?
Antwortformat: eine Zahl

## Aufgabe VT4-055
Pflanze A ist nach x Wochen 6 + 3x cm hoch, Pflanze B 18 + x cm. Welche Aussage stimmt?
A) Pflanze B wächst jede Woche mehr als Pflanze A, sie startet höher.
B) Pflanze A wächst jede Woche 2 cm mehr als Pflanze B.
C) Pflanze A ist von Beginn an höher als Pflanze B.
D) Beide Pflanzen wachsen gleich schnell, nur A startet tiefer.
Antwortformat: ein Buchstabe A–D
