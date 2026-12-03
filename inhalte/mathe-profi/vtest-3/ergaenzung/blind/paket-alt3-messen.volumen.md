# Blindlösung messen.volumen (Klasse 6)

Hinweis: Die Bilder der Lernkarten (Zahlengeraden, Skizzen) sind in dieser Textfassung nicht abgedruckt; der Schritt-Text dazu steht da.
Du bist ein Kind der genannten Klassenstufe und löst Aufgaben nur mit dem, was in den Lernkarten (Erklärungen) und im Aufgabentext steht.
Du hast keine anderen Hilfen. Für JEDE Aufgabe gib an:
1. deine Antwort (Auswahl: der Buchstabe A–D; Zahl: die Zahl; Lücken: die Zahlen in der Reihenfolge der Felder □),
2. jedes Wort oder Zeichen, das du aus den Lernkarten nicht kennst oder nicht verstehst (oder „keins“),
3. jede zweite mögliche Lesart des Textes oder der Optionen, bei der eine andere Antwort herauskäme (oder „keine“),
4. ob du die Aufgabe beim ersten Lesen verstanden hast („einmal“) oder zweimal lesen musstest („zweimal“),
5. wenn du dir bei der Antwort unsicher bist: warum.
Format von "antwort" (bitte genau so): Auswahl = ein Buchstabe als Text, z. B. "C"; Zahl = eine Zahl; Lücken/Felder = eine Liste von Zahlen in der Reihenfolge der Felder, z. B. [2, -18] (keine Wörterbücher, kein Text).
Gib das Ergebnis als JSON aus: {"VT3-xxx": {"antwort": ..., "unbekannte_woerter": [...], "zweite_lesart": "...", "lesen": "einmal" oder "zweimal", "unsicher": "..."}, ...}


## Lernkarten bis „quader“
Ziel des Themas: Volumen mit Einheitswürfeln verstehen, mit der Quaderformel berechnen, Volumeneinheiten mit Liter und Milliliter umrechnen, fehlende Kanten und Füllhöhen rückwärts bestimmen, zusammengesetzte Körper zerlegen und ergänzen und Volumen im Alltag abschätzen.
Merke: Volumen: Würfel je Schicht mal Zahl der Schichten. | Quader: V = a · b · c, Würfel: V = a · a · a. | Volumeneinheiten: Umrechnungszahl 1 000. | 1 l = 1 dm³, 1 ml = 1 cm³, 1 m³ = 1 000 l. | Rückwärts: Höhe = Volumen : Grundfläche. | Doppelte Kanten: 8-faches Volumen.
### Lernkarte „Volumen mit Einheitswürfeln“
Einstieg: Beim Umzug soll ein Karton mit Bauklötzen gefüllt werden. Jeder Klotz ist ein Würfel mit 1 cm Kante. Wie viele passen hinein? Das ist das Volumen.
Regel: Volumen: Würfel je Schicht mal Zahl der Schichten. Man misst es in cm³, dm³ oder m³.
Wörter: Volumen: wie viel Raum ein Körper einnimmt; Zeichen V; Einheitswürfel: Würfel mit 1 cm (oder 1 dm, 1 m) Kantenlänge; cm³: Kubikzentimeter: so viel Raum wie ein Würfel mit 1 cm Kante
Schritt 1: Der Karton ist 4 cm lang, 3 cm tief und 2 cm hoch.
Schritt 2: Auf den Boden passt eine Schicht: 4 · 3 = 12 Einheitswürfel. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 3: Es passen 2 Schichten übereinander: 2 · 12 = 24. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 4: Das Volumen ist 24 cm³.
Typischer Fehler: Nur die sichtbaren Würfel zählen ist falsch. Innen und hinten liegen auch Würfel. Rechne Schichten mal Würfel je Schicht.
### Lernkarte „Volumen von Quader und Würfel“
Einstieg: Zum Umzug gibt es Kartons in vielen Größen. Wie viel passt in einen? Mit der Quaderformel rechnest du das Volumen, ohne Würfel zu zählen.
Regel: Quader: V = a · b · c. Rechne vorher alle Kanten in dieselbe Einheit um.
Wörter: Quaderformel: V = a · b · c: Länge mal Breite mal Höhe; Würfel: Quader mit lauter gleich langen Kanten: V = a · a · a
Schritt 1: Der Karton ist 6 dm lang, 4 dm breit und 5 dm hoch.
Schritt 2: Boden: 6 dm · 4 dm = 24 dm². Darauf passen 24 Würfel.
Schritt 3: Er ist 5 Schichten hoch: 24 · 5 = 120 dm³.
Schritt 4: Quaderformel: V = 6 dm · 4 dm · 5 dm = 120 dm³.
Schritt 5: Ein Würfel mit 3 dm Kante: 3 · 3 · 3 = 27 dm³. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: Verschiedene Einheiten nicht einfach malnehmen. Erst umrechnen: 40 cm sind 4 dm. Dann 6 · 4 · 5.

## Aufgabe VT3-001
Bei einem Quader wird die Länge verdoppelt, die Breite verdreifacht und die Höhe halbiert. Das Volumen wird dadurch wie viel Mal so groß?
Antwort: eine Zahl

## Aufgabe VT3-002
Wie viele Würfel mit 2 cm Kante passen genau in einen Quader, der 6 cm lang, 4 cm breit und 8 cm hoch ist?
Antwort: eine Zahl

## Aufgabe VT3-003
Ein Quader ist 4 cm lang, 5 cm breit und 6 cm hoch. Er wird 2 cm höher. Wie viele Würfel mit 1 cm Kante passen danach mehr hinein?
Antwort: eine Zahl

## Aufgabe VT3-005
Ein Quader ist 2 m lang, 30 cm breit und 50 cm hoch (1 m = 10 dm, 1 dm = 10 cm). Welche Rechnung liefert sein Volumen in dm³?
A) 2 · 30 · 50 und das Ergebnis als dm³ lesen, denn alle Kanten sind Zahlen
B) 20 · 3 · 5 mit allen drei Kanten in dm, denn dann ist das Ergebnis in dm³
C) 200 · 30 · 50, denn 2 m sind 200 cm und das Ergebnis darf man dann als dm³ lesen
D) 2 · 3 · 5, denn die Zahlen 2, 3 und 5 stehen schon in passender Einheit und das Ergebnis liest man als dm³

## Aufgabe VT3-006
Ein Quader besteht aus lauter gleichen Würfeln, die jeweils 8 cm³ Volumen haben. Er hat 3 Schichten, in jeder Schicht liegen 4 Reihen mit je 5 Würfeln. Wie groß ist das Volumen des Quaders in cm³?
Antwort: eine Zahl (Einheit cm³)

## Lernkarten bis „rueckwaerts“
Ziel des Themas: Volumen mit Einheitswürfeln verstehen, mit der Quaderformel berechnen, Volumeneinheiten mit Liter und Milliliter umrechnen, fehlende Kanten und Füllhöhen rückwärts bestimmen, zusammengesetzte Körper zerlegen und ergänzen und Volumen im Alltag abschätzen.
Merke: Volumen: Würfel je Schicht mal Zahl der Schichten. | Quader: V = a · b · c, Würfel: V = a · a · a. | Volumeneinheiten: Umrechnungszahl 1 000. | 1 l = 1 dm³, 1 ml = 1 cm³, 1 m³ = 1 000 l. | Rückwärts: Höhe = Volumen : Grundfläche. | Doppelte Kanten: 8-faches Volumen.
### Lernkarte „Volumen mit Einheitswürfeln“
Einstieg: Beim Umzug soll ein Karton mit Bauklötzen gefüllt werden. Jeder Klotz ist ein Würfel mit 1 cm Kante. Wie viele passen hinein? Das ist das Volumen.
Regel: Volumen: Würfel je Schicht mal Zahl der Schichten. Man misst es in cm³, dm³ oder m³.
Wörter: Volumen: wie viel Raum ein Körper einnimmt; Zeichen V; Einheitswürfel: Würfel mit 1 cm (oder 1 dm, 1 m) Kantenlänge; cm³: Kubikzentimeter: so viel Raum wie ein Würfel mit 1 cm Kante
Schritt 1: Der Karton ist 4 cm lang, 3 cm tief und 2 cm hoch.
Schritt 2: Auf den Boden passt eine Schicht: 4 · 3 = 12 Einheitswürfel. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 3: Es passen 2 Schichten übereinander: 2 · 12 = 24. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 4: Das Volumen ist 24 cm³.
Typischer Fehler: Nur die sichtbaren Würfel zählen ist falsch. Innen und hinten liegen auch Würfel. Rechne Schichten mal Würfel je Schicht.
### Lernkarte „Volumen von Quader und Würfel“
Einstieg: Zum Umzug gibt es Kartons in vielen Größen. Wie viel passt in einen? Mit der Quaderformel rechnest du das Volumen, ohne Würfel zu zählen.
Regel: Quader: V = a · b · c. Rechne vorher alle Kanten in dieselbe Einheit um.
Wörter: Quaderformel: V = a · b · c: Länge mal Breite mal Höhe; Würfel: Quader mit lauter gleich langen Kanten: V = a · a · a
Schritt 1: Der Karton ist 6 dm lang, 4 dm breit und 5 dm hoch.
Schritt 2: Boden: 6 dm · 4 dm = 24 dm². Darauf passen 24 Würfel.
Schritt 3: Er ist 5 Schichten hoch: 24 · 5 = 120 dm³.
Schritt 4: Quaderformel: V = 6 dm · 4 dm · 5 dm = 120 dm³.
Schritt 5: Ein Würfel mit 3 dm Kante: 3 · 3 · 3 = 27 dm³. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: Verschiedene Einheiten nicht einfach malnehmen. Erst umrechnen: 40 cm sind 4 dm. Dann 6 · 4 · 5.
### Lernkarte „Volumeneinheiten umrechnen“
Einstieg: Ein Würfel mit 1 dm Kante ist innen 10 cm lang, breit und hoch. Darin stecken 10 · 10 · 10 Würfelchen mit 1 cm Kante. Darum ist die Umrechnungszahl 1 000.
Regel: Volumen: Umrechnungszahl 1 000. Bei m³, dm³, cm³, mm³ ist jeder Schritt mal oder durch 1 000.
Wörter: Umrechnungszahl: Faktor zwischen zwei benachbarten Einheiten; bei Volumen 1 000; dm³: Kubikdezimeter: Würfel mit 1 dm Kante; m³: Kubikmeter: Würfel mit 1 m Kante
Schritt 1: Gesucht: 2,5 dm³ in cm³. Von dm³ zu cm³ ist es ein Schritt.
Schritt 2: Zur kleineren Einheit mal 1 000: 2,5 · 1 000 = 2 500 cm³.
Schritt 3: Umgekehrt durch 1 000: 3 500 cm³ = 3,5 dm³.
Schritt 4: Von m³ zu cm³ sind es zwei Schritte: mal 1 000 000.
Typischer Fehler: Nicht mit 100 umrechnen wie bei Flächen. 2,5 dm³ sind 2 500 cm³, nicht 250 cm³.
### Lernkarte „Liter und Milliliter“
Einstieg: Auf der Saftpackung steht 1 l, auf der Medizinflasche 50 ml. Liter und Milliliter messen auch Volumen. Ein Liter passt genau in einen Würfel mit 1 dm Kante.
Regel: 1 l = 1 dm³ und 1 ml = 1 cm³. Außerdem: 1 l = 1 000 ml, 1 m³ = 1 000 l.
Wörter: Liter (l): 1 l = 1 dm³; so viel passt in einen Würfel mit 10 cm Kante; Milliliter (ml): 1 ml = 1 cm³; der tausendste Teil eines Liters
Schritt 1: Ein Aquarium ist 50 cm lang, 30 cm breit und 40 cm hoch. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 2: In dm: 5 dm · 3 dm · 4 dm = 60 dm³. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 3: 1 dm³ ist 1 Liter. Das Aquarium fasst 60 l.
Schritt 4: Ein Glas mit 250 cm³ fasst 250 Milliliter.
Typischer Fehler: 1 l ist nicht 1 cm³, sondern 1 dm³. Wer 60 000 cm³ als 60 000 l liest, hat 1 000-mal zu viel.
### Lernkarte „Fehlende Kante und Füllhöhe“
Einstieg: In ein leeres Aquarium werden 48 Liter Wasser gefüllt. Wie hoch steht das Wasser? Du rechnest rückwärts vom Volumen zur Höhe.
Regel: Rückwärts: Höhe = Volumen : Grundfläche. Wähle vorher passende Einheiten.
Wörter: Grundfläche: die Bodenfläche: Länge mal Breite; Füllhöhe: wie hoch das Wasser im Gefäß steht
Schritt 1: Das Aquarium hat eine Grundfläche von 6 dm · 4 dm = 24 dm².
Schritt 2: 48 l sind 48 dm³. Das Wasser ist ein Quader mit diesem Boden.
Schritt 3: Rückwärts: 48 : 24 = 2. Die Füllhöhe ist 2 dm. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: Nicht durch eine Kante teilen: 48 : 6 = 8 ist keine Höhe. Teile durch die ganze Grundfläche 24 dm².

## Aufgabe VT3-015
Ein Aquarium hat innen eine Grundfläche von 8 dm mal 5 dm und enthält 48 Liter Wasser. Wie viele Liter müssen noch hinein, damit das Wasser 4 dm hoch steht?
Antwort: eine Zahl (Einheit l)

## Aufgabe VT3-019
Die Quader A und B sind gleich hoch. Das Volumen von A ist doppelt so groß wie das Volumen von B. Welche Aussage über die Grundflächen stimmt?
A) Die Grundfläche von A ist doppelt so groß, denn Grundfläche = Volumen : Höhe und die Höhe ist gleich.
B) Die Grundflächen sind gleich groß, denn die Höhe ist bei beiden Quadern gleich und nur die Höhe zählt.
C) Die Grundfläche von A ist halb so groß, denn A hat das größere Volumen und braucht weniger Platz am Boden.
D) Das lässt sich nicht sagen, denn man kennt weder die Länge noch die Breite der beiden Quader.

## Aufgabe VT3-020
Ein Quader hat die Grundfläche 12 cm² und das Volumen 84 cm³. Wie hoch ist er, und welches Volumen hätte er bei halb so großer Höhe und gleicher Grundfläche?
Felder zum Ausfüllen: Höhe □ cm, Volumen □ cm³  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-021
Ein Quader ist aus Würfeln mit je 2 cm Kantenlänge gebaut. Die Länge besteht aus 3 Würfeln, die Breite aus 2 Würfeln. Der Quader hat das Volumen 192 cm³. Wie hoch ist der Quader in cm?
Antwort: eine Zahl (Einheit cm)

## Lernkarten bis „verstehen“
Ziel des Themas: Volumen mit Einheitswürfeln verstehen, mit der Quaderformel berechnen, Volumeneinheiten mit Liter und Milliliter umrechnen, fehlende Kanten und Füllhöhen rückwärts bestimmen, zusammengesetzte Körper zerlegen und ergänzen und Volumen im Alltag abschätzen.
Merke: Volumen: Würfel je Schicht mal Zahl der Schichten. | Quader: V = a · b · c, Würfel: V = a · a · a. | Volumeneinheiten: Umrechnungszahl 1 000. | 1 l = 1 dm³, 1 ml = 1 cm³, 1 m³ = 1 000 l. | Rückwärts: Höhe = Volumen : Grundfläche. | Doppelte Kanten: 8-faches Volumen.
### Lernkarte „Volumen mit Einheitswürfeln“
Einstieg: Beim Umzug soll ein Karton mit Bauklötzen gefüllt werden. Jeder Klotz ist ein Würfel mit 1 cm Kante. Wie viele passen hinein? Das ist das Volumen.
Regel: Volumen: Würfel je Schicht mal Zahl der Schichten. Man misst es in cm³, dm³ oder m³.
Wörter: Volumen: wie viel Raum ein Körper einnimmt; Zeichen V; Einheitswürfel: Würfel mit 1 cm (oder 1 dm, 1 m) Kantenlänge; cm³: Kubikzentimeter: so viel Raum wie ein Würfel mit 1 cm Kante
Schritt 1: Der Karton ist 4 cm lang, 3 cm tief und 2 cm hoch.
Schritt 2: Auf den Boden passt eine Schicht: 4 · 3 = 12 Einheitswürfel. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 3: Es passen 2 Schichten übereinander: 2 · 12 = 24. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 4: Das Volumen ist 24 cm³.
Typischer Fehler: Nur die sichtbaren Würfel zählen ist falsch. Innen und hinten liegen auch Würfel. Rechne Schichten mal Würfel je Schicht.
### Lernkarte „Volumen von Quader und Würfel“
Einstieg: Zum Umzug gibt es Kartons in vielen Größen. Wie viel passt in einen? Mit der Quaderformel rechnest du das Volumen, ohne Würfel zu zählen.
Regel: Quader: V = a · b · c. Rechne vorher alle Kanten in dieselbe Einheit um.
Wörter: Quaderformel: V = a · b · c: Länge mal Breite mal Höhe; Würfel: Quader mit lauter gleich langen Kanten: V = a · a · a
Schritt 1: Der Karton ist 6 dm lang, 4 dm breit und 5 dm hoch.
Schritt 2: Boden: 6 dm · 4 dm = 24 dm². Darauf passen 24 Würfel.
Schritt 3: Er ist 5 Schichten hoch: 24 · 5 = 120 dm³.
Schritt 4: Quaderformel: V = 6 dm · 4 dm · 5 dm = 120 dm³.
Schritt 5: Ein Würfel mit 3 dm Kante: 3 · 3 · 3 = 27 dm³. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: Verschiedene Einheiten nicht einfach malnehmen. Erst umrechnen: 40 cm sind 4 dm. Dann 6 · 4 · 5.
### Lernkarte „Volumeneinheiten umrechnen“
Einstieg: Ein Würfel mit 1 dm Kante ist innen 10 cm lang, breit und hoch. Darin stecken 10 · 10 · 10 Würfelchen mit 1 cm Kante. Darum ist die Umrechnungszahl 1 000.
Regel: Volumen: Umrechnungszahl 1 000. Bei m³, dm³, cm³, mm³ ist jeder Schritt mal oder durch 1 000.
Wörter: Umrechnungszahl: Faktor zwischen zwei benachbarten Einheiten; bei Volumen 1 000; dm³: Kubikdezimeter: Würfel mit 1 dm Kante; m³: Kubikmeter: Würfel mit 1 m Kante
Schritt 1: Gesucht: 2,5 dm³ in cm³. Von dm³ zu cm³ ist es ein Schritt.
Schritt 2: Zur kleineren Einheit mal 1 000: 2,5 · 1 000 = 2 500 cm³.
Schritt 3: Umgekehrt durch 1 000: 3 500 cm³ = 3,5 dm³.
Schritt 4: Von m³ zu cm³ sind es zwei Schritte: mal 1 000 000.
Typischer Fehler: Nicht mit 100 umrechnen wie bei Flächen. 2,5 dm³ sind 2 500 cm³, nicht 250 cm³.
### Lernkarte „Liter und Milliliter“
Einstieg: Auf der Saftpackung steht 1 l, auf der Medizinflasche 50 ml. Liter und Milliliter messen auch Volumen. Ein Liter passt genau in einen Würfel mit 1 dm Kante.
Regel: 1 l = 1 dm³ und 1 ml = 1 cm³. Außerdem: 1 l = 1 000 ml, 1 m³ = 1 000 l.
Wörter: Liter (l): 1 l = 1 dm³; so viel passt in einen Würfel mit 10 cm Kante; Milliliter (ml): 1 ml = 1 cm³; der tausendste Teil eines Liters
Schritt 1: Ein Aquarium ist 50 cm lang, 30 cm breit und 40 cm hoch. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 2: In dm: 5 dm · 3 dm · 4 dm = 60 dm³. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 3: 1 dm³ ist 1 Liter. Das Aquarium fasst 60 l.
Schritt 4: Ein Glas mit 250 cm³ fasst 250 Milliliter.
Typischer Fehler: 1 l ist nicht 1 cm³, sondern 1 dm³. Wer 60 000 cm³ als 60 000 l liest, hat 1 000-mal zu viel.
### Lernkarte „Fehlende Kante und Füllhöhe“
Einstieg: In ein leeres Aquarium werden 48 Liter Wasser gefüllt. Wie hoch steht das Wasser? Du rechnest rückwärts vom Volumen zur Höhe.
Regel: Rückwärts: Höhe = Volumen : Grundfläche. Wähle vorher passende Einheiten.
Wörter: Grundfläche: die Bodenfläche: Länge mal Breite; Füllhöhe: wie hoch das Wasser im Gefäß steht
Schritt 1: Das Aquarium hat eine Grundfläche von 6 dm · 4 dm = 24 dm².
Schritt 2: 48 l sind 48 dm³. Das Wasser ist ein Quader mit diesem Boden.
Schritt 3: Rückwärts: 48 : 24 = 2. Die Füllhöhe ist 2 dm. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: Nicht durch eine Kante teilen: 48 : 6 = 8 ist keine Höhe. Teile durch die ganze Grundfläche 24 dm².
### Lernkarte „Zusammengesetzte Körper“
Einstieg: Eine Stufe aus Beton ist kein Quader. Sie ist ein zusammengesetzter Körper. Du zerlegst sie in Quader und addierst deren Volumen.
Regel: Zerlegen in Quader und addieren. Oder zum Quader ergänzen und das Fehlende abziehen.
Wörter: zusammengesetzter Körper: Körper aus mehreren Quadern; Restkörper: was übrig bleibt, wenn man ein Stück herausschneidet
Schritt 1: Zerlege die Stufe in zwei Quader. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 2: Unten: 6 dm · 5 dm · 2 dm = 60 dm³.
Schritt 3: Oben: 3 dm · 5 dm · 2 dm = 30 dm³.
Schritt 4: Zusammen: 60 dm³ + 30 dm³ = 90 dm³.
Schritt 5: Oder ergänzen: Quader 120 dm³ minus Restkörper-Lücke 30 dm³.
Typischer Fehler: Nicht die äußeren Maße malnehmen. 6 · 5 · 4 = 120 dm³ wäre ein ganzer Quader. Oben rechts fehlt ein Stück.
### Lernkarte „Volumen schätzen und beurteilen“
Einstieg: Wie viel Luft ist in deinem Klassenzimmer? Genau messen kannst du das nicht. Mit einem Quader findest du aber einen Näherungswert.
Regel: Prüfe Ergebnisse mit einem Näherungswert. Doppelte Kanten ergeben das 8-fache Volumen.
Wörter: Näherungswert: ein ungefähr richtiger Wert; abschätzen: mit runden Zahlen ungefähr ausrechnen
Schritt 1: Das Zimmer ist etwa 9 m lang, 7 m breit und 3 m hoch.
Schritt 2: Abschätzen: 9 m · 7 m · 3 m = 189 m³, rund 190 m³.
Schritt 3: Schränke und Menschen brauchen auch Platz. Es bleibt ein Näherungswert.
Schritt 4: Alle Kanten doppelt so lang: Volumen 2 · 2 · 2 = 8-mal so groß.
Typischer Fehler: Doppelt so lange Kanten heißt nicht doppeltes Volumen. Jede der drei Kanten verdoppelt sich: 8-mal so viel.

## Aufgabe VT3-022
In einen Karton, der innen 50 cm lang, 40 cm breit und 30 cm hoch ist, werden würfelförmige Päckchen mit 15 cm Kantenlänge gestapelt. Die Päckchen stehen gerade (Kanten parallel zu den Kartonkanten). Wie viele Päckchen passen hinein? Es zählen nur ganze Päckchen.
Antwort: eine Zahl

## Aufgabe VT3-024
Lena berechnet die Luft in einem Zimmer.
Zeile 1: Das Zimmer ist 4 m lang, 3 m breit und 250 cm hoch.
Zeile 2: Das Volumen ist 4 · 3 · 250 = 3 000 m³.
Zeile 3: Das sind 3 000 000 Liter Luft.
Zeile 4: Das ist sehr viel für ein Zimmer. In welcher Zeile steckt der erste Fehler, und wie viele m³ hat das Zimmer richtig? (1 m = 100 cm)
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ m³  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-027
Ein quaderförmiges Becken, das überall gleich breit ist, wird mit gleichmäßigem Zufluss gefüllt, das Wasser steigt in jeder Stunde gleich viel. Nach 2 Stunden steht das Wasser 30 cm hoch. Wann steht es 90 cm hoch?
A) Nach 4 Stunden, denn zu den 30 cm kommen 60 cm dazu und dafür braucht man 2 Stunden mehr.
B) Nach 6 Stunden, denn die dreifache Höhe braucht bei gleichem Zufluss die dreifache Zeit.
C) Nach 8 Stunden, denn je höher das Wasser steht, desto langsamer steigt es weiter.
D) Das lässt sich nicht sagen, denn Länge und Breite des Beckens sind nicht bekannt.
