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
Bei einem Quader wird die Länge um 50 % vergrößert, die Breite um 20 % verkleinert und die Höhe verdoppelt. Um wie viel Prozent ändert sich das Volumen?
Antwort: eine Zahl (Einheit %)

## Aufgabe VT3-002
Die drei Kanten eines Quaders verhalten sich wie 1 : 2 : 3. Das Volumen des Quaders ist 48 cm³. Wie lang ist die kürzeste Kante in cm?
Antwort: eine Zahl (Einheit cm)

## Aufgabe VT3-003
Ein Papierstapel ist 21 cm lang, 30 cm breit und 3 cm hoch und besteht aus 120 gleichen Blättern. Wie viele Blätter gehören zu einem Stapel mit derselben Länge und Breite, der 5 cm hoch ist?
Antwort: eine Zahl

## Aufgabe VT3-004
Tom berechnet das Volumen eines Quaders, der 8 cm lang, 3 cm breit und 5 cm hoch ist.
Zeile 1: Die Grundfläche ist 8 · 3 = 24 cm².
Zeile 2: Die Höhe ist 5 cm.
Zeile 3: Das Volumen ist 24 + 5 = 29 cm³.
Zeile 4: Es passen also 29 Würfel mit 1 cm Kante hinein. In welcher Zeile steckt der erste Fehler, und wie groß ist das Volumen richtig?
Felder zum Ausfüllen: Fehler in Zeile □, Volumen richtig: □ cm³  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-005
Ein Quader ist 2 m lang, 30 cm breit und 50 cm hoch. Welche Rechnung liefert sein Volumen in dm³?
A) 2 · 30 · 50 und das Ergebnis als dm³ lesen, denn alle Kanten sind Zahlen
B) 20 · 3 · 5 mit allen drei Kanten in dm, denn dann ist das Ergebnis in dm³
C) 200 · 30 · 50, denn 2 m sind 200 cm und das Ergebnis darf man dann als dm³ lesen
D) 2 · 3 · 5, denn die Zahlen 2, 3 und 5 stehen schon in passender Einheit und das Ergebnis liest man als dm³

## Aufgabe VT3-006
Aus lauter gleichen Quadern mit den Kanten 1 cm, 2 cm und 4 cm soll ein möglichst kleiner Würfel gebaut werden. Wie viele Quader braucht man dafür?
Antwort: eine Zahl

## Aufgabe VT3-007
Ein Würfel mit 4 cm Kantenlänge und ein Quader mit den Kanten 3 cm, 4 cm und 5 cm haben beide die Summe aller zwölf Kantenlängen gleich 48 cm. Welche Aussage über ihre Volumen stimmt?
A) Beide Körper haben dasselbe Volumen, denn die Summe aller Kantenlängen ist bei beiden 48 cm.
B) Der Quader hat das größere Volumen, denn seine längste Kante mit 5 cm ist länger als die des Würfels.
C) Das lässt sich nicht entscheiden, denn ein Würfel und ein Quader haben verschiedene Formen.
D) Der Würfel hat das größere Volumen, denn 4 · 4 · 4 ergibt 64 cm³, mehr als 3 · 4 · 5 mit 60 cm³.

## Lernkarten bis „liter“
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

## Aufgabe VT3-008
Ein würfelförmiger Behälter fasst genau einen Liter und ist 10 cm hoch. Wie viele solche Behälter braucht man, um einen würfelförmigen Behälter mit 1,5 m Kantenlänge vollständig zu füllen?
Antwort: eine Zahl

## Aufgabe VT3-009
Mia behauptet: „Ein Würfel mit 1 m Kantenlänge fasst 100 Liter, denn 1 m sind 100 cm.“ Welche Antwort zeigt den Fehler richtig auf?
A) Mia irrt sich, denn 100 cm · 100 cm = 10 000 cm² sind 10 000 Liter, viel mehr als Mia sagt.
B) Mia hat recht, denn 1 m ist 100 cm und 1 Liter sind 100 cm³, also passen 100 Liter hinein.
C) Mia hat nur die Kante umgerechnet, denn 100 · 100 · 100 ergibt 1 000 000 cm³, also 1 000 Liter.
D) Mia irrt sich um den Faktor 100, denn 1 · 1 · 1 = 1 und 1 m³ ist genau 1 Liter.

## Aufgabe VT3-010
Ein Aquarium ist 50 cm lang, 30 cm breit und 40 cm hoch. Jana will wissen, wie viele Liter hineinpassen.
Zeile 1: Das Volumen ist 60 000 cm³, denn 50 · 30 · 40 = 60 000.
Zeile 2: Ein Liter sind 100 cm³.
Zeile 3: Es passen 60 000 : 100 = 600 Liter hinein.
Zeile 4: Das Aquarium fasst also 600 l. In welcher Zeile steckt der erste Fehler, und wie viele Liter passen wirklich hinein?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ l  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-011
Ein quaderförmiges Gefäß soll genau 2 Liter fassen. Welches der folgenden Gefäße fasst NICHT genau 2 Liter?
A) 15 cm lang, 15 cm breit und 10 cm hoch
B) 10 cm lang, 10 cm breit und 20 cm hoch
C) 25 cm lang, 8 cm breit und 10 cm hoch
D) 1 dm lang, 2 dm breit und 1 dm hoch

## Aufgabe VT3-012
Behälter A ist quaderförmig (40 cm lang, 20 cm breit, 10 cm hoch), Behälter B ist ein Würfel mit 20 cm Kantenlänge. Welche Aussage über ihren Inhalt in Litern stimmt?
A) A fasst mehr, denn A hat mit 40 cm die längste Kante und ist deshalb der größere Behälter.
B) B fasst mehr, denn bei B sind alle drei Kanten mit 20 cm gleich lang und der Körper ist regelmäßig.
C) Das lässt sich nicht entscheiden, denn der Quader und der Würfel haben nicht dieselbe Form und andere Kantenlängen.
D) Beide fassen gleich viel, denn 40 · 20 · 10 ergibt 8 000 cm³ und 20 · 20 · 20 ebenfalls 8 000 cm³.

## Aufgabe VT3-013
Welche der folgenden Angaben beschreibt NICHT dasselbe Volumen wie 2,5 Liter?
A) 0,25 m³
B) 2 500 cm³
C) 2,5 dm³
D) 2 500 ml

## Aufgabe VT3-014
Eine Dusche verbraucht 9 Liter Wasser pro Minute. Ein quaderförmiger Wassertank (1,5 m lang, 1,2 m breit, 1 m hoch) ist randvoll. Wie viele Minuten lang könnte man mit diesem Wasser duschen?
Antwort: eine Zahl (Einheit min)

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
Ein Quader ist 10 cm lang und hat das Volumen 270 cm³. Seine Höhe ist dreimal so groß wie seine Breite. Wie breit ist der Quader?
Antwort: eine Zahl (Einheit cm)

## Aufgabe VT3-016
Ein Quader hat das Volumen 308 cm³, ist 7 cm lang und 4 cm breit. Lena will die Höhe berechnen.
Zeile 1: Gesucht ist h mit 7 · 4 · h = 308.
Zeile 2: Das heißt 28 · h = 308.
Zeile 3: h = 308 · 28 = 8 624.
Zeile 4: Die Höhe beträgt 8 624 cm. In welcher Zeile steckt der erste Fehler, und wie hoch ist der Quader richtig (in cm)?
Felder zum Ausfüllen: Fehler in Zeile □, Höhe richtig: □ cm  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-017
Ein Quader hat das Volumen 1 200 cm³, ist 20 cm lang und 5 cm breit. Welche Rechnung liefert seine Höhe in cm?
A) 1 200 : 20 · 5
B) 1 200 − 20 · 5
C) 1 200 : (20 + 5)
D) 1 200 : (20 · 5)

## Aufgabe VT3-018
Zwei Quader haben dasselbe Volumen von 120 cm³. Quader A hat eine Grundfläche von 24 cm², Quader B eine Grundfläche von 40 cm². Welche Aussage stimmt?
A) Quader B ist höher als Quader A, denn seine Grundfläche ist größer.
B) Quader A ist höher als B, denn 120 : 24 ergibt 5 cm, mehr als 120 : 40 mit 3 cm.
C) Beide Quader sind gleich hoch, denn sie haben dasselbe Volumen von 120 cm³.
D) Das lässt sich nicht sagen, denn Länge und Breite der Quader sind nicht bekannt.

## Aufgabe VT3-019
Ein Quader hat das Volumen 36 cm³ und Kantenlängen, die alle ganze Zahlen in cm sind. Welche Länge kann keine seiner Kanten sein?
A) 5 cm, denn 36 : 5 = 7,2 ist keine ganze Zahl und 5 teilt das Volumen nicht
B) 4 cm, denn 36 : 4 = 9 ist eine ganze Zahl und 4 teilt das Volumen
C) 6 cm, denn 36 : 6 = 6 ist eine ganze Zahl und 6 teilt das Volumen
D) 9 cm, denn 36 : 9 = 4 ist eine ganze Zahl und 9 teilt das Volumen

## Aufgabe VT3-020
Ein Quader hat das Volumen 180 cm³. Bei gleicher Grundfläche und einer um 3 cm größeren Höhe hätte er das Volumen 240 cm³. Wie groß ist die Grundfläche, und wie hoch ist der Quader?
Felder zum Ausfüllen: Grundfläche □ cm², Höhe □ cm  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-021
Ein Quader ist aus Würfeln mit je 2 cm Kantenlänge gebaut. In der Länge liegen 3 Würfel, in der Breite 2 Würfel. Der Quader hat das Volumen 192 cm³. Wie hoch ist der Quader in cm?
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
In einen Karton, der innen 50 cm lang, 40 cm breit und 30 cm hoch ist, werden würfelförmige Päckchen mit 15 cm Kantenlänge gestapelt. Die Päckchen stehen gerade (Kanten parallel zu den Kartonkanten). Wie viele Päckchen passen höchstens hinein?
Antwort: eine Zahl

## Aufgabe VT3-023
Bei einem Quader wird die Höhe um 2 cm größer, Länge und Breite bleiben gleich. Wie ändert sich das Volumen?
A) Es wächst um 2 cm³, denn die Höhe wächst um 2 cm und Länge und Breite bleiben gleich.
B) Es verdoppelt sich, denn die Höhe wird um 2 cm größer und das Volumen folgt der Höhe.
C) Es wächst um 2 cm · Länge · Breite, denn darüber liegt eine 2 cm dicke Schicht.
D) Es wächst um 2 cm, denn Volumen und Höhe ändern sich bei gleicher Grundfläche gleich stark.

## Aufgabe VT3-024
Lena berechnet die Luft in einem Zimmer.
Zeile 1: Das Zimmer ist 4 m lang, 3 m breit und 250 cm hoch.
Zeile 2: Das Volumen ist 4 · 3 · 250 = 3 000 m³.
Zeile 3: Das sind 3 000 000 Liter Luft.
Zeile 4: Das ist sehr viel für ein Zimmer. In welcher Zeile steckt der erste Fehler, und wie viele m³ hat das Zimmer richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ m³  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-025
Zwei Quader sind gleich hoch. Quader A hat die Grundfläche 12 cm², Quader B die Grundfläche 18 cm². Das Volumen von B ist um 30 cm³ größer als das Volumen von A. Wie hoch sind die beiden Quader in cm?
Antwort: eine Zahl (Einheit cm)

## Aufgabe VT3-026
Quader A ist 10 cm lang, 4 cm breit und 6 cm hoch. Quader B ist 10 cm lang, 6 cm breit und 4 cm hoch. Welche Aussage über ihre Volumen stimmt?
A) A hat das größere Volumen, denn A ist höher als B und die Höhe zählt besonders stark.
B) B hat das größere Volumen, denn B ist breiter als A und hat damit die größere Grundfläche.
C) Das lässt sich nicht sagen, denn man muss beide Volumen vorher ausrechnen.
D) Beide haben dasselbe Volumen, denn es werden dieselben drei Zahlen malgenommen.

## Aufgabe VT3-027
Ein quaderförmiges Becken, das überall gleich breit ist, wird mit gleichmäßigem Zufluss gefüllt. Nach 2 Stunden steht das Wasser 30 cm hoch. Wann steht es 90 cm hoch?
A) Nach 4 Stunden, denn zu den 30 cm kommen 60 cm dazu und dafür braucht man 2 Stunden mehr.
B) Nach 6 Stunden, denn die dreifache Höhe braucht bei gleichem Zufluss die dreifache Zeit.
C) Nach 8 Stunden, denn je höher das Wasser steht, desto langsamer steigt es weiter.
D) Das lässt sich nicht sagen, denn Länge und Breite des Beckens sind nicht bekannt.

## Aufgabe VT3-028
Bei einem Quader wird die Länge verdoppelt und die Breite halbiert, die Höhe bleibt gleich. Wie ändert sich das Volumen?
A) Es bleibt gleich, denn das Doppelte mal die Hälfte ergibt wieder das Ganze und die Höhe ändert sich nicht.
B) Es wird doppelt so groß, denn die Länge wird verdoppelt und die Breite fällt nicht ins Gewicht.
C) Es wird halb so groß, denn die Breite wird halbiert und die Länge fällt nicht ins Gewicht.
D) Es wird kleiner, denn das Halbieren der Breite wirkt stärker als das Verdoppeln der Länge.
