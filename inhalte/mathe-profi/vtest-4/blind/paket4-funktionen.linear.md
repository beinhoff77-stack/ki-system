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

## Aufgabe VT4-002
Ein Kind liest bei y = 5 − 2x die Steigung ab. In welcher Zeile steckt der erste Fehler, und wie groß ist m richtig?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: Die Gleichung ist y = 5 − 2x.
Zeile 2: Die Zahl vor dem x ist 2, also m = 2.
Zeile 3: Die Zahl ohne x ist 5, also t = 5.
Zeile 4: Die Gerade trifft die y-Achse bei 5.
Felder zum Ausfüllen: Fehler in Zeile □, richtig: m = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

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
Das Bild zeigt eine Gerade und auf ihr den Gitterpunkt A(4 | 2). Man geht von A aus dreimal ein Steigungsdreieck zurück, jedes Mal bis zum nächsten Gitterpunkt der Geraden, also nach links und nach unten. Welchen Gitterpunkt erreicht man?
[Bild: Koordinatensystem, x von -1 bis 8, y von -3 bis 6. Gezeichnet ist eine Gerade. Gitterpunkte der Geraden, die im Bild liegen: (2 | -1), (4 | 2), (6 | 5). Markiert sind: (4 | 2). Im echten Bild ist das eine Zeichnung.]
Felder zum Ausfüllen: (□ | □)  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT4-007
Ein Kind zeichnet y = (2/3)x + 1. In welcher Zeile steckt der erste Fehler, und wie heißt der zweite Punkt richtig?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: Der Start ist t = 1, also (0 | 1).
Zeile 2: Steigung 2/3: 2 nach rechts, 3 nach oben.
Zeile 3: Das ergibt den Punkt (2 | 4).
Zeile 4: Die Gerade geht durch (0 | 1) und (2 | 4).
Felder zum Ausfüllen: Fehler in Zeile □, richtig: (□ | □)  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 3 Zahlen, in der Reihenfolge der Felder □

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
Die Punkte A(1 | 2), B(3 | 8), C(5 | c) und D(−1 | d) liegen alle auf derselben Geraden. Wie groß ist c − d?
Antwortformat: eine Zahl

## Aufgabe VT4-012
Ein Kind berechnet die Steigung durch P(1 | 7) und Q(4 | 1). In welcher Zeile steckt der erste Fehler, und wie groß ist m richtig?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: Nach rechts: 4 − 1 = 3.
Zeile 2: Nach oben: 7 − 1 = 6.
Zeile 3: Steigung: m = 6 : 3 = 2.
Zeile 4: Die Gerade steigt.
Felder zum Ausfüllen: Fehler in Zeile □, richtig: m = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

### Lernkarte 4: „Proportionalität: Ursprungsgerade“
Einstieg: Am Obststand kostet 1 kg Äpfel 2,50 €. Doppelt so viel kostet doppelt so viel, nichts kostet nichts. So eine Zuordnung heißt direkt proportional.
Regel: Proportional heißt y = k · x, Gerade durch den Ursprung. k berechnest du als y : x.
Wörter: direkt proportional: doppelt so viel → doppelt so teuer, 0 → 0; k: der Preis für 1 kg, allgemein y : x; Ursprung O: der Nullpunkt (0 | 0)
Schritt 1: 3 kg kosten 7,50 €. [Bild, hier nur als Text wiedergegeben]
Schritt 2: Preis für 1 kg: 7,50 € : 3 = 2,50 €. Das ist k. [Bild, hier nur als Text wiedergegeben]
Schritt 3: Die Funktion heißt y = 2,5 · x. Sie geht durch den Ursprung O.
Typischer Fehler: y = 2x + 1 ist nicht proportional: Bei 0 kg müsstest du 1 € zahlen. Die Gerade verfehlt den Ursprung.

## Aufgabe VT4-017
Ein Kind prüft, ob Stückzahl und Preis direkt proportional sind. In welcher Zeile steckt der erste Fehler, und wie viel € müssten 8 Stück bei Proportionalität kosten?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: 3 Stück kosten 12 €: k = 12 : 3 = 4.
Zeile 2: 5 Stück kosten 20 €: k = 20 : 5 = 4.
Zeile 3: 8 Stück kosten 36 €: k = 36 : 8 = 4,5.
Zeile 4: Die k sind fast gleich, also proportional.
Felder zum Ausfüllen: Fehler in Zeile □, 8 Stück müssten □ € kosten  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

### Lernkarte 5: „Geradengleichung aufstellen“
Einstieg: Du kennst die Steigung eines Weges und einen Punkt, an dem du gerade bist. Daraus berechnest du, wo der Weg beginnt. So stellst du die Geradengleichung auf.
Regel: Setze den Punkt ein und löse nach t auf. Bei zwei Punkten berechnest du zuerst m.
Wörter: Geradengleichung: y = m · x + t mit festen Zahlen für m und t
Schritt 1: Gegeben: m = 3 und P(2 | 1). Gesucht ist t.
Schritt 2: P einsetzen: 1 = 3 · 2 + t, also 1 = 6 + t.
Schritt 3: 6 abziehen: t = −5. [Bild, hier nur als Text wiedergegeben]
Schritt 4: Die Geradengleichung lautet y = 3x − 5. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: Bei P(2 | 1) ist x = 2 und y = 1, nicht umgekehrt. Vertauscht kommt t = −1 heraus – die Gerade verfehlt P.

## Aufgabe VT4-022
Ein Kind sucht die Gerade mit m = −2 durch P(3 | 4). In welcher Zeile steckt der erste Fehler, und wie groß ist t richtig?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: Einsetzen in y = m · x + t.
Zeile 2: 4 = −2 · 3 + t, also 4 = −6 + t.
Zeile 3: Nach t auflösen: t = 4 − 6 = −2.
Zeile 4: Die Gerade ist y = −2x − 2.
Felder zum Ausfüllen: Fehler in Zeile □, richtig: t = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT4-023
Eine Gerade y = m · x + t hat t = 1 und geht durch P(2 | 7). Wie groß ist m?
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
Ein Kind berechnet den Schnittpunkt von g: y = 3x − 2 und h: y = −x + 14. In welcher Zeile steckt der erste Fehler, und wie groß ist x richtig?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: Gleichsetzen: 3x − 2 = −x + 14.
Zeile 2: Das x auf eine Seite: 4x = 14 − 2 = 12.
Zeile 3: Also x = 3.
Zeile 4: In g: y = 3 · 3 − 2 = 7, also S(3 | 7).
Felder zum Ausfüllen: Fehler in Zeile □, richtig: x = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT4-029
Die Geraden g: y = 2x − 6 und h: y = −2x + c schneiden sich auf der x-Achse (nicht auf der y-Achse). Wie groß ist c?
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

## Aufgabe VT4-032
Ein Kind prüft, ob g: y = 5x − 1 und h: y = −0,2x + 2 senkrecht sind. In welcher Zeile steckt der erste Fehler, und wie groß ist m₁ · m₂?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: m₁ = 5 und m₂ = −0,2.
Zeile 2: Verschieden, also nicht parallel.
Zeile 3: Die Summe ist 5 + (−0,2) = 4,8, nicht −1.
Zeile 4: Also sind g und h nicht senkrecht.
Felder zum Ausfüllen: Fehler in Zeile □, m₁ · m₂ = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

### Lernkarte 8: „Einen Parameterwert einsetzen“
Einstieg: Ein Taxi kostet 2 € Grundgebühr plus einen Preis pro Kilometer. Jede Stadt legt diesen Preis anders fest. Die offene Zahl k heißt Parameter.
Regel: Parameter einsetzen: nur k ersetzen, alles andere bleibt. Jedes k gibt eine Gerade der Geradenschar.
Wörter: Parameter: eine Zahl in der Gleichung, die man frei wählen kann, hier k; Geradenschar: alle Geraden, die zu den verschiedenen Werten von k gehören
Schritt 1: Der Tarif y = k · x + 2 ist eine Geradenschar.
Schritt 2: Die Stadt legt k = 3 fest: y = 3x + 2. [Bild, hier nur als Text wiedergegeben]
Schritt 3: Für 4 km: y = 3 · 4 + 2 = 14, also 14 €. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: Für k = 3 nicht y = 3x + 3 schreiben. Der Parameter ersetzt nur das k, die Grundgebühr 2 bleibt.

## Aufgabe VT4-036
In der Schar y = (k + 1) · x + k geht eine Gerade durch P(2 | 11). Welchen Wert hat k, und welchen y-Wert hat diese Gerade bei x = 5?
Felder zum Ausfüllen: k = □, y = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT4-037
Ein Kind setzt k = −2 in die Schar y = 5 − k · x ein. In welcher Zeile steckt der erste Fehler, und wie groß ist y bei x = 3 richtig?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: Aus 5 − k · x wird 5 − (−2) · x.
Zeile 2: Also y = 5 − 2x.
Zeile 3: Bei x = 3 ist y = 5 − 2 · 3 = −1.
Zeile 4: Der Punkt (3 | −1) liegt auf der Geraden.
Felder zum Ausfüllen: Fehler in Zeile □, richtig: y = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

### Lernkarte 9: „Was bewirkt der Parameter?“
Einstieg: Ein Schieberegler in einer Mathe-App verändert die Zahl k. Je nachdem, wo k steht, dreht sich die Gerade oder sie rutscht hoch und runter.
Regel: Schau, wo der Parameter steht. Vor dem x dreht er die Gerade, als Zahlglied verschiebt er sie.
Wörter: Faktor vor x: die ganze Zahl oder Klammer, mit der x malgenommen wird – die Steigung; parallel zur x-Achse: waagrecht, Steigung 0
Schritt 1: In y = (k − 2)x + 1 steht k im Faktor vor x.
Schritt 2: Das Zahlglied ist immer 1: Alle Geraden gehen durch (0 | 1). [Bild, hier nur als Text wiedergegeben]
Schritt 3: Parallel zur x-Achse heißt Steigung 0: k − 2 = 0, k = 2. [Bild, hier nur als Text wiedergegeben]
Schritt 4: Fallend heißt k − 2 < 0, also k < 2. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: „k ist die Steigung“ ist falsch. Die Steigung ist der ganze Faktor vor x: für k = 5 also 3, nicht 5.

## Aufgabe VT4-042
Ein Kind sucht k, damit die Gerade y = (2k − 8) · x + 1 waagrecht ist. In welcher Zeile steckt der erste Fehler, und für welches k ist die Gerade richtig waagrecht?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: Waagrecht heißt: Die Steigung ist 0.
Zeile 2: Die Steigung ist k, also k = 0.
Zeile 3: Gerade: y = (2 · 0 − 8) · x + 1.
Zeile 4: Das ist die waagrechte Gerade.
Felder zum Ausfüllen: Fehler in Zeile □, richtig: k = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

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
Die Geraden g: y = 2x + 1 und h: y = −x + 7 gehören zu einem Büschel, dessen Geraden alle durch denselben Punkt Z gehen. Eine dritte Gerade des Büschels hat die Steigung 4. Wo liegt Z, und welchen y-Wert hat die dritte Gerade bei x = 0?
Felder zum Ausfüllen: Z(□ | □), y = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 3 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT4-047
Ein Kind sucht den gemeinsamen Punkt Z des Büschels y = m · (x + 4) − 1. In welcher Zeile steckt der erste Fehler, und wie heißt Z richtig?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: m soll keinen Einfluss haben.
Zeile 2: Dazu muss (x + 4) gleich 0 sein.
Zeile 3: Also ist x = 4.
Zeile 4: Dann ist y = −1, also Z(4 | −1).
Felder zum Ausfüllen: Fehler in Zeile □, richtig: Z(□ | □)  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 3 Zahlen, in der Reihenfolge der Felder □

### Lernkarte 11: „Lineare Funktionen im Sachzusammenhang“
Einstieg: Eine Kerze ist anfangs 20 cm hoch und wird pro Stunde 1,5 cm kürzer. Jede Zahl der Funktion erzählt davon. Diese Bedeutung herauszulesen heißt deuten.
Regel: t ist der Start, m die Änderung pro Einheit. Ein negatives m heißt: Die Größe nimmt ab.
Wörter: deuten: sagen, was eine Zahl in der Geschichte bedeutet; h(x): die Höhe der Kerze nach x Stunden; ≈: „ungefähr gleich“
Schritt 1: Die Funktion ist h(x) = −1,5x + 20.
Schritt 2: t = 20 ist der Start: 20 cm bei x = 0. [Bild, hier nur als Text wiedergegeben]
Schritt 3: m = −1,5: In 2 Stunden wird sie 3 cm kürzer, 1,5 cm je Stunde. [Bild, hier nur als Text wiedergegeben]
Schritt 4: Abgebrannt bei h = 0: 1,5x = 20, also x ≈ 13,3 h. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: m = −1,5 heißt nicht, dass die Kerze 1,5 cm hoch ist. m ist eine Änderung pro Stunde, keine Höhe.

## Aufgabe VT4-052
Die Funktion V(x) = 80 − 4x gibt die Liter im Tank nach x Minuten an. In welcher Zeile steckt der erste Fehler, und wie viele Liter sind es nach 5 Minuten richtig?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: t = 80: Am Anfang sind 80 Liter im Tank.
Zeile 2: m = 4: In jeder Minute kommen 4 Liter dazu.
Zeile 3: Nach 5 Minuten: 80 + 4 · 5 = 100.
Zeile 4: Der Tank wird also voller.
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ Liter  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □
