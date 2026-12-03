# Blindlösung geometrie.winkel (Klasse 5)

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


## Lernkarten bis „kreuzung“
Ziel des Themas: Winkel ergänzen und an Geradenkreuzungen, um einen Punkt, an der Uhr, bei Drehungen und in Rechtecken berechnen.
Merke: Nebeneinander liegende Winkel werden addiert. | Gestreckter Winkel 180°, Vollwinkel 360°, rechter Winkel 90°. | Geradenkreuzung: Nachbarwinkel ergeben 180°, gegenüberliegende sind gleich groß. | Uhr: Minutenzeiger 6° pro Minute, zwischen zwei Stundenzahlen 30°. | Windrose: zwischen benachbarten Richtungen 45°.
### Lernkarte „Winkel ergänzen“
Einstieg: Zwei Pizzastücke nebeneinander ergeben zusammen eine breitere Spitze. Bei Winkeln ist es genauso: Nebeneinander werden sie addiert. Fehlt ein Stück bis zu einem bekannten Ganzen, ergänzt du es.
Regel: Fehlender Winkel = Ganzes minus bekannter Winkel. Das Ganze ist 90°, 180° oder 360°.
Wörter: ergänzt: den fehlenden Teil bis zum Ganzen ausgerechnet; gestreckten Winkel: 180°: Die Schenkel bilden eine gerade Linie; β: der griechische Buchstabe „beta“, ein Name für einen Winkel
Schritt 1: α = 50° und β liegen nebeneinander an einer geraden Linie.
Schritt 2: Zusammen bilden sie einen gestreckten Winkel: 180°.
Schritt 3: Also ist β = 180° − 50° = 130°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: β = 90° − 50° = 40° ist falsch. Die Linie ist gerade, das Ganze sind also 180°, nicht 90°.
### Lernkarte „Winkel an einer Geradenkreuzung“
Einstieg: Wo sich zwei gerade Straßen kreuzen, entstehen vier Ecken. Gegenüberliegende Ecken sind gleich groß. Ecken nebeneinander ergeben zusammen eine gerade Straßenseite: So ist es an jeder Geradenkreuzung.
Regel: Gegenüberliegende Winkel sind gleich groß. Nachbarwinkel ergeben zusammen 180°.
Wörter: Nachbarwinkel: zwei Winkel nebeneinander an der Kreuzung; zusammen 180°; gegenüberliegende Winkel: liegen sich gegenüber; sie sind gleich groß
Schritt 1: α = 70°. Sein Nachbarwinkel β ergänzt ihn zu 180°: β = 110°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 2: γ ist Nachbarwinkel von β: 180° − 110° = 70°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 3: Also sind gegenüberliegende Winkel gleich: γ = α = 70°, δ = β = 110°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: β = 70° annehmen, nur weil β neben α liegt, ist falsch. Gleich groß sind nur die gegenüberliegenden Winkel.

## Aufgabe VT3-099
Zwei Geraden schneiden sich. Einer der vier Winkel ist um 30° größer als sein Nachbarwinkel. Wie groß ist der kleinste der vier Winkel?
Antwort: eine Zahl (Einheit °)

## Aufgabe VT3-100
Zwei Geraden schneiden sich. Einer der vier Winkel ist 100° groß. Wie viele der vier Winkel sind kleiner als 90°?
Antwort: eine Zahl

## Aufgabe VT3-101
Zwei Geraden schneiden sich in S; die Winkel α, β, γ, δ liegen der Reihe nach um S, und α liegt gegenüber von γ. Es ist β = 100°.
Zeile 1: Der Winkel δ liegt gegenüber von β, also ist δ = 100°.
Zeile 2: Der Winkel γ liegt ebenfalls gegenüber von β, also ist γ = 100°.
Zeile 3: Alle vier Winkel ergeben zusammen 360°, also ist α = 360° − 100° − 100° − 100° = 60°.
Zeile 4: Nachrechnen: 60° + 100° + 100° + 100° = 360°. In welcher Zeile steckt der erste Fehler, und wie groß ist γ richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: γ = □°  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-103
Welche Aussage über die vier Winkel, die an zwei sich schneidenden Geraden entstehen, stimmt immer?
A) Gegenüberliegende Winkel sind gleich groß, denn beide ergänzen den Nachbarwinkel zu 180°.
B) Gegenüberliegende Winkel ergeben zusammen 180°, denn sie liegen auf zwei Geraden.
C) Mindestens einer der Winkel ist kleiner als 90°, denn die vier Winkel ergeben zusammen 360°.
D) Je zwei benachbarte Winkel sind verschieden groß, denn sie liegen auf verschiedenen Seiten.

## Aufgabe VT3-104
Zwei Geraden kreuzen sich. Die Winkel α und γ liegen einander gegenüber und sind zusammen 140° groß. Wie groß ist der Winkel β neben α?
Antwort: eine Zahl (Einheit °)

## Lernkarten bis „uhr“
Ziel des Themas: Winkel ergänzen und an Geradenkreuzungen, um einen Punkt, an der Uhr, bei Drehungen und in Rechtecken berechnen.
Merke: Nebeneinander liegende Winkel werden addiert. | Gestreckter Winkel 180°, Vollwinkel 360°, rechter Winkel 90°. | Geradenkreuzung: Nachbarwinkel ergeben 180°, gegenüberliegende sind gleich groß. | Uhr: Minutenzeiger 6° pro Minute, zwischen zwei Stundenzahlen 30°. | Windrose: zwischen benachbarten Richtungen 45°.
### Lernkarte „Winkel ergänzen“
Einstieg: Zwei Pizzastücke nebeneinander ergeben zusammen eine breitere Spitze. Bei Winkeln ist es genauso: Nebeneinander werden sie addiert. Fehlt ein Stück bis zu einem bekannten Ganzen, ergänzt du es.
Regel: Fehlender Winkel = Ganzes minus bekannter Winkel. Das Ganze ist 90°, 180° oder 360°.
Wörter: ergänzt: den fehlenden Teil bis zum Ganzen ausgerechnet; gestreckten Winkel: 180°: Die Schenkel bilden eine gerade Linie; β: der griechische Buchstabe „beta“, ein Name für einen Winkel
Schritt 1: α = 50° und β liegen nebeneinander an einer geraden Linie.
Schritt 2: Zusammen bilden sie einen gestreckten Winkel: 180°.
Schritt 3: Also ist β = 180° − 50° = 130°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: β = 90° − 50° = 40° ist falsch. Die Linie ist gerade, das Ganze sind also 180°, nicht 90°.
### Lernkarte „Winkel an einer Geradenkreuzung“
Einstieg: Wo sich zwei gerade Straßen kreuzen, entstehen vier Ecken. Gegenüberliegende Ecken sind gleich groß. Ecken nebeneinander ergeben zusammen eine gerade Straßenseite: So ist es an jeder Geradenkreuzung.
Regel: Gegenüberliegende Winkel sind gleich groß. Nachbarwinkel ergeben zusammen 180°.
Wörter: Nachbarwinkel: zwei Winkel nebeneinander an der Kreuzung; zusammen 180°; gegenüberliegende Winkel: liegen sich gegenüber; sie sind gleich groß
Schritt 1: α = 70°. Sein Nachbarwinkel β ergänzt ihn zu 180°: β = 110°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 2: γ ist Nachbarwinkel von β: 180° − 110° = 70°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 3: Also sind gegenüberliegende Winkel gleich: γ = α = 70°, δ = β = 110°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: β = 70° annehmen, nur weil β neben α liegt, ist falsch. Gleich groß sind nur die gegenüberliegenden Winkel.
### Lernkarte „Mehrere Winkel um einen Punkt“
Einstieg: Eine runde Torte wird in Stücke geschnitten, die in der Mitte zusammenstoßen. Alle Spitzen zusammen ergeben eine ganze Drehung. So ergeben Winkel um einen Punkt zusammen 360°.
Regel: Winkel um einen Punkt ergeben 360°. Auf einer Seite einer Geraden ergeben sie 180°.
Wörter: lückenlos: ohne Lücke und ohne Überlappung; Vollwinkel: 360°, eine ganze Drehung
Schritt 1: Um einen Punkt liegen lückenlos 100°, 80°, 120° und δ.
Schritt 2: Zusammen bilden sie einen Vollwinkel: 360°.
Schritt 3: δ = 360° − 100° − 80° − 120° = 60°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: Nur einen Winkel abziehen: 360° − 120° = 240°. Das wäre für ein einziges Stück fast die ganze Torte.
### Lernkarte „Winkel an der Uhr“
Einstieg: Der große Uhrzeiger dreht sich in einer Stunde einmal ganz herum, also 360°. Das Zifferblatt hat 12 Zahlen in gleichen Abständen. So rechnest du Winkel an der Uhr aus.
Regel: Zwischen zwei Zahlen liegen 30°. Der Minutenzeiger dreht 6° pro Minute, der Stundenzeiger 1° in 2 Minuten.
Wörter: Zifferblatt: die Scheibe der Uhr mit den Zahlen 1 bis 12; Stundenabstand: Abstand zweier Nachbarzahlen: 360° : 12 = 30°
Schritt 1: Ein Stundenabstand ist 360° : 12 = 30°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 2: Um 4:00 Uhr zeigen die Zeiger auf 12 und auf 4.
Schritt 3: Dazwischen liegen 4 Stundenabstände: 4 · 30° = 120°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: In 15 Minuten dreht sich der Minutenzeiger nicht um 15°. Er schafft 6° pro Minute, also 90°.

## Aufgabe VT3-106
Wie groß ist um 4:30 Uhr der kleinere Winkel zwischen den beiden Zeigern? (Der Stundenzeiger wandert gleichmäßig weiter.)
Antwort: eine Zahl (Einheit °)

## Aufgabe VT3-109
Um 3:00 Uhr bilden die Zeiger einen Winkel von 90°. Welche Aussage über 3:15 Uhr stimmt?
A) Der kleinere Winkel ist 15°, denn der Minutenzeiger hat sich um 15 Minuten gedreht.
B) Der kleinere Winkel ist 0°, denn beide Zeiger zeigen genau auf die 3.
C) Der kleinere Winkel ist 90°, denn der Stundenzeiger bleibt bis 4:00 Uhr auf der 3.
D) Der kleinere Winkel ist 7,5°, denn der Stundenzeiger ist schon weitergewandert.

## Aufgabe VT3-110
Welche Aussage über den kleineren Winkel zwischen den Zeigern zu einer vollen Stunde (1:00 Uhr bis 12:00 Uhr) stimmt?
A) Er ist bei jeder vollen Stunde stumpf, also größer als 90°, denn die Zeiger stehen weit auseinander.
B) Zu jeder vollen Stunde gibt es eine andere volle Stunde mit demselben Winkel, denn 5:00 Uhr und 7:00 Uhr haben beide 150°.
C) Er ist durch 30 teilbar, denn der Minutenzeiger steht auf der 12 und der Stundenzeiger auf einer Zahl.
D) Er ist bei jeder vollen Stunde kleiner als 180°, denn der größere Winkel wird nicht mitgezählt.

## Lernkarten bis „figuren“
Ziel des Themas: Winkel ergänzen und an Geradenkreuzungen, um einen Punkt, an der Uhr, bei Drehungen und in Rechtecken berechnen.
Merke: Nebeneinander liegende Winkel werden addiert. | Gestreckter Winkel 180°, Vollwinkel 360°, rechter Winkel 90°. | Geradenkreuzung: Nachbarwinkel ergeben 180°, gegenüberliegende sind gleich groß. | Uhr: Minutenzeiger 6° pro Minute, zwischen zwei Stundenzahlen 30°. | Windrose: zwischen benachbarten Richtungen 45°.
### Lernkarte „Winkel ergänzen“
Einstieg: Zwei Pizzastücke nebeneinander ergeben zusammen eine breitere Spitze. Bei Winkeln ist es genauso: Nebeneinander werden sie addiert. Fehlt ein Stück bis zu einem bekannten Ganzen, ergänzt du es.
Regel: Fehlender Winkel = Ganzes minus bekannter Winkel. Das Ganze ist 90°, 180° oder 360°.
Wörter: ergänzt: den fehlenden Teil bis zum Ganzen ausgerechnet; gestreckten Winkel: 180°: Die Schenkel bilden eine gerade Linie; β: der griechische Buchstabe „beta“, ein Name für einen Winkel
Schritt 1: α = 50° und β liegen nebeneinander an einer geraden Linie.
Schritt 2: Zusammen bilden sie einen gestreckten Winkel: 180°.
Schritt 3: Also ist β = 180° − 50° = 130°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: β = 90° − 50° = 40° ist falsch. Die Linie ist gerade, das Ganze sind also 180°, nicht 90°.
### Lernkarte „Winkel an einer Geradenkreuzung“
Einstieg: Wo sich zwei gerade Straßen kreuzen, entstehen vier Ecken. Gegenüberliegende Ecken sind gleich groß. Ecken nebeneinander ergeben zusammen eine gerade Straßenseite: So ist es an jeder Geradenkreuzung.
Regel: Gegenüberliegende Winkel sind gleich groß. Nachbarwinkel ergeben zusammen 180°.
Wörter: Nachbarwinkel: zwei Winkel nebeneinander an der Kreuzung; zusammen 180°; gegenüberliegende Winkel: liegen sich gegenüber; sie sind gleich groß
Schritt 1: α = 70°. Sein Nachbarwinkel β ergänzt ihn zu 180°: β = 110°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 2: γ ist Nachbarwinkel von β: 180° − 110° = 70°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 3: Also sind gegenüberliegende Winkel gleich: γ = α = 70°, δ = β = 110°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: β = 70° annehmen, nur weil β neben α liegt, ist falsch. Gleich groß sind nur die gegenüberliegenden Winkel.
### Lernkarte „Mehrere Winkel um einen Punkt“
Einstieg: Eine runde Torte wird in Stücke geschnitten, die in der Mitte zusammenstoßen. Alle Spitzen zusammen ergeben eine ganze Drehung. So ergeben Winkel um einen Punkt zusammen 360°.
Regel: Winkel um einen Punkt ergeben 360°. Auf einer Seite einer Geraden ergeben sie 180°.
Wörter: lückenlos: ohne Lücke und ohne Überlappung; Vollwinkel: 360°, eine ganze Drehung
Schritt 1: Um einen Punkt liegen lückenlos 100°, 80°, 120° und δ.
Schritt 2: Zusammen bilden sie einen Vollwinkel: 360°.
Schritt 3: δ = 360° − 100° − 80° − 120° = 60°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: Nur einen Winkel abziehen: 360° − 120° = 240°. Das wäre für ein einziges Stück fast die ganze Torte.
### Lernkarte „Winkel an der Uhr“
Einstieg: Der große Uhrzeiger dreht sich in einer Stunde einmal ganz herum, also 360°. Das Zifferblatt hat 12 Zahlen in gleichen Abständen. So rechnest du Winkel an der Uhr aus.
Regel: Zwischen zwei Zahlen liegen 30°. Der Minutenzeiger dreht 6° pro Minute, der Stundenzeiger 1° in 2 Minuten.
Wörter: Zifferblatt: die Scheibe der Uhr mit den Zahlen 1 bis 12; Stundenabstand: Abstand zweier Nachbarzahlen: 360° : 12 = 30°
Schritt 1: Ein Stundenabstand ist 360° : 12 = 30°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 2: Um 4:00 Uhr zeigen die Zeiger auf 12 und auf 4.
Schritt 3: Dazwischen liegen 4 Stundenabstände: 4 · 30° = 120°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: In 15 Minuten dreht sich der Minutenzeiger nicht um 15°. Er schafft 6° pro Minute, also 90°.
### Lernkarte „Drehungen und Himmelsrichtungen“
Einstieg: Ein Kompass zeigt Norden, Osten, Süden, Westen und die Richtungen dazwischen. Von einer Richtung zur anderen drehst du dich um einen Winkel. So rechnest du mit Drehungen.
Regel: Zwischen zwei Nachbarrichtungen liegen 45°. Ganze Drehung 360°, halbe 180°, Vierteldrehung 90°.
Wörter: Windrose: Bild mit 8 Himmelsrichtungen: N, NO, O, SO, S, SW, W, NW; im Uhrzeigersinn: rechts herum, wie die Uhrzeiger
Schritt 1: Die Windrose teilt 360° in 8 gleiche Teile: je 45°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 2: Von N im Uhrzeigersinn bis SO: N → NO → O → SO.
Schritt 3: Das sind 3 Schritte: 3 · 45° = 135°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: Von Norden nach Osten 180° annehmen ist falsch. Das ist eine Vierteldrehung, also 90°. 180° wäre bis Süden.
### Lernkarte „Winkel in Rechteck und Quadrat“
Einstieg: Ein Blatt Papier hat vier rechte Ecken. Faltest du es schräg von Ecke zu Ecke, teilt der Knick eine Ecke. Diese schräge Linie heißt Diagonale.
Regel: In Rechteck und Quadrat ist jede Ecke 90°. Die Teile einer geteilten Ecke ergeben zusammen 90°.
Wörter: Diagonale: die Strecke zwischen zwei gegenüberliegenden Ecken; [AC]: die Diagonale von A nach C
Schritt 1: Im Rechteck ABCD ist der Winkel bei A ein rechter Winkel: 90°.
Schritt 2: Die Diagonale [AC] teilt ihn. Ein Teil ist 35°.
Schritt 3: Der andere Teil ist 90° − 35° = 55°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: Den zweiten Teil auch 35° nennen ist falsch. Gleich groß sind die beiden Teile nur im Quadrat: je 45°.

## Aufgabe VT3-113
Ein rechter Winkel wird in drei Teilwinkel geteilt. Der zweite Teilwinkel ist doppelt so groß wie der erste, der dritte dreimal so groß wie der erste. Wie groß ist der dritte Teilwinkel?
Antwort: eine Zahl (Einheit °)

## Aufgabe VT3-115
Eine Torte wird vom Mittelpunkt aus in gleich große Stücke geteilt. Jedes Stück hat am Mittelpunkt einen Winkel von 20°. Wie viele Stücke sind es?
Antwort: eine Zahl

## Aufgabe VT3-117
Ein gestreckter Winkel wird in drei Winkel geteilt, die nebeneinander liegen: α, ein rechter Winkel und β. Welche Aussage stimmt immer?
A) α und β sind gleich groß, denn sie liegen links und rechts vom rechten Winkel.
B) α und β ergeben zusammen 90°, denn alle drei Winkel ergeben zusammen 180°.
C) α und β ergeben zusammen 180°, denn sie liegen an derselben Geraden.
D) α ist größer als β, denn α wird zuerst genannt.

## Aufgabe VT3-118
Ein rechter Winkel wird in drei Teilwinkel geteilt, die nebeneinander liegen (jeder Teilwinkel ist größer als 0°). Welche Aussage gilt für jede solche Teilung?
A) Mindestens ein Teilwinkel ist höchstens 30° groß.
B) Jeder Teilwinkel ist mindestens 20° groß.
C) Mindestens ein Teilwinkel ist größer als 30°.
D) Keine zwei der Teilwinkel sind gleich groß.

## Aufgabe VT3-119
Von der Ecke A eines Rechtecks ABCD geht eine Linie ins Innere und teilt den rechten Winkel an A in zwei Teile. Der Teil an der Seite [AB] ist um 20° größer als der Teil an der Seite [AD]. Wie groß ist der Teil an [AB]?
Antwort: eine Zahl (Einheit °)

## Lernkarten bis „verstehen“
Ziel des Themas: Winkel ergänzen und an Geradenkreuzungen, um einen Punkt, an der Uhr, bei Drehungen und in Rechtecken berechnen.
Merke: Nebeneinander liegende Winkel werden addiert. | Gestreckter Winkel 180°, Vollwinkel 360°, rechter Winkel 90°. | Geradenkreuzung: Nachbarwinkel ergeben 180°, gegenüberliegende sind gleich groß. | Uhr: Minutenzeiger 6° pro Minute, zwischen zwei Stundenzahlen 30°. | Windrose: zwischen benachbarten Richtungen 45°.
### Lernkarte „Winkel ergänzen“
Einstieg: Zwei Pizzastücke nebeneinander ergeben zusammen eine breitere Spitze. Bei Winkeln ist es genauso: Nebeneinander werden sie addiert. Fehlt ein Stück bis zu einem bekannten Ganzen, ergänzt du es.
Regel: Fehlender Winkel = Ganzes minus bekannter Winkel. Das Ganze ist 90°, 180° oder 360°.
Wörter: ergänzt: den fehlenden Teil bis zum Ganzen ausgerechnet; gestreckten Winkel: 180°: Die Schenkel bilden eine gerade Linie; β: der griechische Buchstabe „beta“, ein Name für einen Winkel
Schritt 1: α = 50° und β liegen nebeneinander an einer geraden Linie.
Schritt 2: Zusammen bilden sie einen gestreckten Winkel: 180°.
Schritt 3: Also ist β = 180° − 50° = 130°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: β = 90° − 50° = 40° ist falsch. Die Linie ist gerade, das Ganze sind also 180°, nicht 90°.
### Lernkarte „Winkel an einer Geradenkreuzung“
Einstieg: Wo sich zwei gerade Straßen kreuzen, entstehen vier Ecken. Gegenüberliegende Ecken sind gleich groß. Ecken nebeneinander ergeben zusammen eine gerade Straßenseite: So ist es an jeder Geradenkreuzung.
Regel: Gegenüberliegende Winkel sind gleich groß. Nachbarwinkel ergeben zusammen 180°.
Wörter: Nachbarwinkel: zwei Winkel nebeneinander an der Kreuzung; zusammen 180°; gegenüberliegende Winkel: liegen sich gegenüber; sie sind gleich groß
Schritt 1: α = 70°. Sein Nachbarwinkel β ergänzt ihn zu 180°: β = 110°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 2: γ ist Nachbarwinkel von β: 180° − 110° = 70°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 3: Also sind gegenüberliegende Winkel gleich: γ = α = 70°, δ = β = 110°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: β = 70° annehmen, nur weil β neben α liegt, ist falsch. Gleich groß sind nur die gegenüberliegenden Winkel.
### Lernkarte „Mehrere Winkel um einen Punkt“
Einstieg: Eine runde Torte wird in Stücke geschnitten, die in der Mitte zusammenstoßen. Alle Spitzen zusammen ergeben eine ganze Drehung. So ergeben Winkel um einen Punkt zusammen 360°.
Regel: Winkel um einen Punkt ergeben 360°. Auf einer Seite einer Geraden ergeben sie 180°.
Wörter: lückenlos: ohne Lücke und ohne Überlappung; Vollwinkel: 360°, eine ganze Drehung
Schritt 1: Um einen Punkt liegen lückenlos 100°, 80°, 120° und δ.
Schritt 2: Zusammen bilden sie einen Vollwinkel: 360°.
Schritt 3: δ = 360° − 100° − 80° − 120° = 60°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: Nur einen Winkel abziehen: 360° − 120° = 240°. Das wäre für ein einziges Stück fast die ganze Torte.
### Lernkarte „Winkel an der Uhr“
Einstieg: Der große Uhrzeiger dreht sich in einer Stunde einmal ganz herum, also 360°. Das Zifferblatt hat 12 Zahlen in gleichen Abständen. So rechnest du Winkel an der Uhr aus.
Regel: Zwischen zwei Zahlen liegen 30°. Der Minutenzeiger dreht 6° pro Minute, der Stundenzeiger 1° in 2 Minuten.
Wörter: Zifferblatt: die Scheibe der Uhr mit den Zahlen 1 bis 12; Stundenabstand: Abstand zweier Nachbarzahlen: 360° : 12 = 30°
Schritt 1: Ein Stundenabstand ist 360° : 12 = 30°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 2: Um 4:00 Uhr zeigen die Zeiger auf 12 und auf 4.
Schritt 3: Dazwischen liegen 4 Stundenabstände: 4 · 30° = 120°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: In 15 Minuten dreht sich der Minutenzeiger nicht um 15°. Er schafft 6° pro Minute, also 90°.
### Lernkarte „Drehungen und Himmelsrichtungen“
Einstieg: Ein Kompass zeigt Norden, Osten, Süden, Westen und die Richtungen dazwischen. Von einer Richtung zur anderen drehst du dich um einen Winkel. So rechnest du mit Drehungen.
Regel: Zwischen zwei Nachbarrichtungen liegen 45°. Ganze Drehung 360°, halbe 180°, Vierteldrehung 90°.
Wörter: Windrose: Bild mit 8 Himmelsrichtungen: N, NO, O, SO, S, SW, W, NW; im Uhrzeigersinn: rechts herum, wie die Uhrzeiger
Schritt 1: Die Windrose teilt 360° in 8 gleiche Teile: je 45°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 2: Von N im Uhrzeigersinn bis SO: N → NO → O → SO.
Schritt 3: Das sind 3 Schritte: 3 · 45° = 135°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: Von Norden nach Osten 180° annehmen ist falsch. Das ist eine Vierteldrehung, also 90°. 180° wäre bis Süden.
### Lernkarte „Winkel in Rechteck und Quadrat“
Einstieg: Ein Blatt Papier hat vier rechte Ecken. Faltest du es schräg von Ecke zu Ecke, teilt der Knick eine Ecke. Diese schräge Linie heißt Diagonale.
Regel: In Rechteck und Quadrat ist jede Ecke 90°. Die Teile einer geteilten Ecke ergeben zusammen 90°.
Wörter: Diagonale: die Strecke zwischen zwei gegenüberliegenden Ecken; [AC]: die Diagonale von A nach C
Schritt 1: Im Rechteck ABCD ist der Winkel bei A ein rechter Winkel: 90°.
Schritt 2: Die Diagonale [AC] teilt ihn. Ein Teil ist 35°.
Schritt 3: Der andere Teil ist 90° − 35° = 55°. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: Den zweiten Teil auch 35° nennen ist falsch. Gleich groß sind die beiden Teile nur im Quadrat: je 45°.
### Lernkarte „Winkelaussagen prüfen“
Einstieg: Jemand behauptet: „Zwei stumpfe Winkel nebeneinander ergeben immer mehr als 180°.“ Stimmt das immer? So eine Behauptung ist eine Aussage, die du prüfst.
Regel: Für „immer“ brauchst du eine Begründung für alle Fälle. Zum Widerlegen genügt ein Gegenbeispiel.
Wörter: Aussage: ein Satz, der richtig oder falsch ist; stumpf: zwischen 90° und 180°; überstumpf: zwischen 180° und 360°
Schritt 1: Beispiel: 100° + 100° = 200°. Ein Beispiel reicht aber nicht für „immer“.
Schritt 2: Jeder stumpfe Winkel ist größer als 90°. Zwei sind größer als 180°.
Schritt 3: Jeder ist kleiner als 180°. Zwei sind kleiner als 360°.
Schritt 4: Die Summe ist immer überstumpf. Die Aussage ist richtig.
Typischer Fehler: Nur ein Beispiel prüfen, das zufällig passt, ist unsicher. Für „immer“ brauchst du eine Begründung oder ein Gegenbeispiel.

## Aufgabe VT3-120
Ein Winkel α wird verdreifacht. Dadurch wird sein Nachbarwinkel um 40° kleiner. Wie groß war α vor dem Verdreifachen?
Antwort: eine Zahl (Einheit °)

## Aufgabe VT3-121
Mia sagt: „Ein Winkel von 135° ist überstumpf, denn er ist größer als 90°.“ Welche Antwort stimmt?
A) Mia hat recht, denn jeder Winkel über 90° ist überstumpf, also auch 135°.
B) Mia hat nicht recht, denn 135° liegt zwischen 90° und 180°, ist also stumpf.
C) Mia hat nicht recht, denn 135° ist größer als 90° und damit ein gestreckter Winkel.
D) Mia hat nicht recht, denn überstumpf heißt kleiner als 90° und 135° ist größer.

## Aufgabe VT3-122
Ein spitzer Winkel (kleiner als 90°) und ein stumpfer Winkel (zwischen 90° und 180°) liegen nebeneinander. Welche Aussage über den entstehenden Gesamtwinkel stimmt immer?
A) Er ist ein gestreckter Winkel, denn ein spitzer und ein stumpfer Winkel ergänzen sich.
B) Er ist ein stumpfer Winkel, denn der stumpfe Winkel bestimmt die Art des Gesamtwinkels.
C) Er ist kleiner als 180°, denn der spitze Winkel ist kleiner als der stumpfe Winkel.
D) Er ist größer als 90°, denn schon der stumpfe Winkel allein ist größer als 90° und der spitze kommt noch dazu.

## Aufgabe VT3-123
Fünf Winkel sind 35°, 90°, 110°, 180° und 250° groß. Wie viele davon sind stumpfe Winkel?
Antwort: eine Zahl
