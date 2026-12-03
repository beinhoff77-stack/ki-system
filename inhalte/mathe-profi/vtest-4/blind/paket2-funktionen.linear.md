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
Die Gerade g hat die Gleichung y = 4 − 3x. Die Gerade h fällt doppelt so steil wie g. Sie trifft die y-Achse bei dem y-Wert, den g bei x = 2 hat. Wie lautet die Gleichung von h?
Felder zum Ausfüllen: y = □x + □  (Hinweis: Je Feld eine ganze Zahl.)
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

## Aufgabe VT4-009
Das Bild zeigt eine Gerade mit ihrem Steigungsdreieck. Welche Gleichung gehört zur Geraden?
[Bild: Koordinatensystem, x von -1 bis 5, y von -1 bis 4. Gezeichnet ist eine Gerade; sie geht durch (0 | 1), (3 | 3). Gestrichelt: das Steigungsdreieck (von (0 | 1) nach (3 | 1); von (3 | 1) nach (3 | 3)). Im echten Bild ist das eine Zeichnung.]
A) y = (3/2)x + 1
B) y = (2/3)x − 1
C) y = (2/3)x + 1
D) y = 3x + 1
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-010
Du zeichnest die Gerade y = (3/4)x + 1 vom Startpunkt (0 | 1) aus Stufe für Stufe. Jede Stufe führt zum nächsten Gitterpunkt der Geraden. Wie viele Gitterpunkte der Geraden hast du gezeichnet, wenn du bei x = 12 aufhörst (Startpunkt mitgezählt)?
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
Die Punkte A(1 | 2), B(3 | 8) und C(5 | c) liegen alle auf derselben Geraden. Wie groß ist c?
Antwortformat: eine Zahl

## Aufgabe VT4-013
P(2 | 1), R(4 | 5) und Q(6 | 9) liegen auf einer Geraden. Tim rechnet die Steigung mit P und Q: (9 − 1) : (6 − 2). Lea rechnet mit P und R: (5 − 1) : (4 − 2). Wer hat recht?
A) Nur Tim, denn er nimmt die beiden Punkte, die am weitesten auseinanderliegen.
B) Beide, denn beide erhalten die Steigung 2 und die Steigung ist überall auf der Geraden gleich.
C) Nur Lea, denn R liegt zwischen P und Q und ist deshalb genauer.
D) Keiner, denn Tim und Lea nehmen verschiedene Punkte und erhalten verschiedene Ergebnisse.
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
Die Gerade y = k · x geht durch P(4 | 10). Um wie viel wird y größer, wenn x von 4 auf 7 wächst?
A) um 7,5
B) um 3
C) um 17,5
D) um 10
Antwortformat: ein Buchstabe A–D

### Lernkarte 5: „Geradengleichung aufstellen“
Einstieg: Du kennst die Steigung eines Weges und einen Punkt, an dem du gerade bist. Daraus berechnest du, wo der Weg beginnt. So stellst du die Geradengleichung auf.
Regel: Setze den Punkt ein und löse nach t auf. Bei zwei Punkten berechnest du zuerst m.
Wörter: Geradengleichung: y = m · x + t mit festen Zahlen für m und t
Schritt 1: Gegeben: m = 3 und P(2 | 1). Gesucht ist t.
Schritt 2: P einsetzen: 1 = 3 · 2 + t, also 1 = 6 + t.
Schritt 3: 6 abziehen: t = −5. [Bild, hier nur als Text wiedergegeben]
Schritt 4: Die Geradengleichung lautet y = 3x − 5. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: Bei P(2 | 1) ist x = 2 und y = 1, nicht umgekehrt. Vertauscht kommt t = −1 heraus – die Gerade verfehlt P.

## Aufgabe VT4-024
Eine Gerade y = m · x + t geht durch P(2 | 1). Welche weitere Angabe legt die Gleichung genau fest?
A) Der Wert t ist positiv.
B) Die Steigung ist 3.
C) Die Gerade steigt von links nach rechts.
D) Die Gerade schneidet die x-Achse.
Antwortformat: ein Buchstabe A–D

### Lernkarte 6: „Schnittpunkte berechnen“
Einstieg: Zwei Freunde laufen dieselbe Strecke, einer startet früher, der andere ist schneller. Beim Einholen sind beide zur selben Zeit am selben Ort. Im Bild ist das der Schnittpunkt.
Regel: Für den Schnittpunkt setzt du die Terme gleich. Mit der x-Achse: y = 0. Mit der y-Achse: x = 0.
Wörter: Schnittpunkt: der Punkt, der auf beiden Geraden liegt; gleichsetzen: die beiden Terme für y gleich setzen
Schritt 1: g: y = 2x − 1 und h: y = −x + 5.
Schritt 2: Im Schnittpunkt ist y gleich, also gleichsetzen: 2x − 1 = −x + 5.
Schritt 3: x und 1 dazuzählen: 3x = 6, also x = 2.
Schritt 4: In g: y = 2 · 2 − 1 = 3. S(2 | 3) [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: (0 | −1) ist der Schnitt mit der y-Achse, nicht mit der x-Achse. Für die x-Achse setzt du y = 0: x = 0,5.

## Aufgabe VT4-028
Lea behauptet: „S(3 | 5) ist der Schnittpunkt von g: y = 2x − 1 und h: y = −x + 8.“ Stimmt das?
A) Nein, denn die Steigungen 2 und −1 sind verschieden.
B) Nein, denn S liegt nur auf g, aber nicht auf h.
C) Ja, denn bei x = 3 haben beide Geraden den y-Wert 5.
D) Ja, denn die Zahlen 3 und 5 ergeben zusammen 8.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-029
Die Geraden g: y = 2x − 6 und h: y = −2x + c schneiden sich auf der x-Achse. Wie groß ist c?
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

## Aufgabe VT4-035
Drei Geraden: a: y = 2x + 1, b: y = −0,5x + 3, c: y = 2x − 4. Wie viele der drei Paare (a und b, a und c, b und c) stehen senkrecht aufeinander?
Antwortformat: eine Zahl

### Lernkarte 8: „Einen Parameterwert einsetzen“
Einstieg: Ein Taxi kostet 2 € Grundgebühr plus einen Preis pro Kilometer. Jede Stadt legt diesen Preis anders fest. Die offene Zahl k heißt Parameter.
Regel: Parameter einsetzen: nur k ersetzen, alles andere bleibt. Jedes k gibt eine Gerade der Geradenschar.
Wörter: Parameter: eine Zahl in der Gleichung, die man frei wählen kann, hier k; Geradenschar: alle Geraden, die zu den verschiedenen Werten von k gehören
Schritt 1: Der Tarif y = k · x + 2 ist eine Geradenschar.
Schritt 2: Die Stadt legt k = 3 fest: y = 3x + 2. [Bild, hier nur als Text wiedergegeben]
Schritt 3: Für 4 km: y = 3 · 4 + 2 = 14, also 14 €. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: Für k = 3 nicht y = 3x + 3 schreiben. Der Parameter ersetzt nur das k, die Grundgebühr 2 bleibt.

## Aufgabe VT4-037
Ein Kind setzt k = −2 in die Schar y = 5 − k · x ein.
Zeile 1: Aus 5 − k · x wird 5 − (−2) · x.
Zeile 2: Also y = 5 − 2x.
Zeile 3: Bei x = 3 ist y = 5 − 2 · 3 = −1.
Zeile 4: Der Punkt (3 | −1) liegt auf der Geraden.
In welcher Zeile steckt der erste Fehler, und wie groß ist y bei x = 3 richtig?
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

## Aufgabe VT4-041
Eine Gerade fällt, wenn sie von links nach rechts nach unten geht. Für welche k ist die Gerade y = (k − 4) · x + 5 waagrecht, und für welche fällt sie?
A) waagrecht für k gleich 0, fallend für k kleiner als 0
B) waagrecht für k gleich 4, fallend für k kleiner als 4
C) waagrecht für k gleich 4, fallend für k größer als 4
D) waagrecht für k gleich −4, fallend für k kleiner als −4
Antwortformat: ein Buchstabe A–D

### Lernkarte 10: „Geraden durch einen Punkt“
Einstieg: Ein Leuchtturm schickt Lichtstrahlen in viele Richtungen. Alle Strahlen starten am selben Punkt, nur die Steigung ist anders. So eine Schar heißt Geradenbüschel.
Regel: Parameter in der Steigung: Alle Geraden gehen durch einen Punkt Z. Z liegt dort, wo der Parameter keinen Einfluss hat.
Wörter: Geradenbüschel: alle Geraden der Schar gehen durch denselben Punkt; Z: der gemeinsame Punkt aller Geraden – der Leuchtturm
Schritt 1: Büschel y = m · (x − 1) + 3. Setze x = 1.
Schritt 2: Die Klammer wird 0, also y = 3 für jedes m.
Schritt 3: Gemeinsamer Punkt: Z(1 | 3). [Bild, hier nur als Text wiedergegeben]
Schritt 4: Durch Q(3 | 7): 7 = m · 2 + 3, also m = 2. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: Z(−1 | 3) ist falsch. Die Klammer (x − 1) wird null bei x = +1, das Vorzeichen dreht sich um.

## Aufgabe VT4-048
Alle Geraden y = m · (x − 1) + 3 gehen durch Z(1 | 3). Wie viele dieser Geraden gehen durch Q(1 | 5)?
A) Genau eine, denn für ein passendes m geht eine Gerade durch jeden Punkt.
B) Keine, denn bei x gleich 1 ist y für jedes m gleich 3.
C) Genau zwei, denn Q liegt über Z, eine Gerade steigt und eine fällt.
D) Unendlich viele, denn alle Geraden gehen durch denselben Punkt.
Antwortformat: ein Buchstabe A–D

### Lernkarte 11: „Lineare Funktionen im Sachzusammenhang“
Einstieg: Eine Kerze ist anfangs 20 cm hoch und wird pro Stunde 1,5 cm kürzer. Jede Zahl der Funktion erzählt davon. Diese Bedeutung herauszulesen heißt deuten.
Regel: t ist der Start, m die Änderung pro Einheit. Ein negatives m heißt: Die Größe nimmt ab.
Wörter: deuten: sagen, was eine Zahl in der Geschichte bedeutet; h(x): die Höhe der Kerze nach x Stunden; ≈: „ungefähr gleich“
Schritt 1: Die Funktion ist h(x) = −1,5x + 20.
Schritt 2: t = 20 ist der Start: 20 cm bei x = 0. [Bild, hier nur als Text wiedergegeben]
Schritt 3: m = −1,5: In 2 Stunden wird sie 3 cm kürzer, 1,5 cm je Stunde. [Bild, hier nur als Text wiedergegeben]
Schritt 4: Abgebrannt bei h = 0: 1,5x = 20, also x ≈ 13,3 h. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: m = −1,5 heißt nicht, dass die Kerze 1,5 cm hoch ist. m ist eine Änderung pro Stunde, keine Höhe.
