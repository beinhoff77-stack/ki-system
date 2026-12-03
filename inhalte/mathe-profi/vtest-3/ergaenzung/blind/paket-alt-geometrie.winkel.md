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
Zwei Geraden schneiden sich. Mia behauptet: „Wenn einer der vier Winkel 90° groß ist, sind alle vier Winkel 90° groß.“ Welche Begründung zeigt, dass Mia recht hat?
A) Das lässt sich nicht folgern, denn gegenüberliegende Winkel sind gleich groß und es gibt höchstens zwei verschiedene Winkelgrößen.
B) Mia hat recht, denn bei jeder Geradenkreuzung ist jeder Winkel 360° : 4 = 90° groß.
C) Mia hat nicht recht, denn nur gegenüberliegende Winkel sind gleich groß, Nachbarwinkel sind immer verschieden groß.
D) Mia hat recht, denn ein Nachbarwinkel ist 180° − 90° = 90° und gegenüberliegende Winkel sind gleich groß.

## Aufgabe VT3-100
Drei verschiedene Geraden gehen durch denselben Punkt S. Dadurch entstehen sechs Winkel um S. Einer dieser Winkel ist 100° groß. Wie viele der sechs Winkel sind spitz?
Antwort: eine Zahl

## Aufgabe VT3-101
Zwei Geraden schneiden sich in S; die Winkel α, β, γ, δ liegen der Reihe nach um S, und α liegt gegenüber von γ. Es ist β = 100°.
Zeile 1: Der Winkel δ liegt gegenüber von β, also ist δ = 100°.
Zeile 2: Der Winkel γ liegt ebenfalls gegenüber von β, also ist γ = 100°.
Zeile 3: Alle vier Winkel ergeben zusammen 360°, also ist α = 360° − 100° − 100° − 100° = 60°.
Zeile 4: Probe: 60° + 100° + 100° + 100° = 360°. In welcher Zeile steckt der erste Fehler, und wie groß ist γ richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: γ = □°  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-102
Zwei Geraden schneiden sich in S; die Winkel α, β, γ, δ liegen der Reihe nach um S, und α liegt gegenüber von γ. Es gilt β + γ + δ = 310°. Bestimme α und β.
Felder zum Ausfüllen: α = □°, β = □°  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-103
Welche Aussage über die vier Winkel, die an zwei sich schneidenden Geraden entstehen, stimmt immer?
A) Gegenüberliegende Winkel ergeben zusammen 180°, denn sie liegen auf zwei Geraden.
B) Mindestens einer der Winkel ist spitz, denn die vier Winkel ergeben zusammen 360°.
C) Gegenüberliegende Winkel sind gleich groß, denn beide ergänzen den Nachbarwinkel zu 180°.
D) Je zwei benachbarte Winkel sind verschieden groß, denn sie liegen auf verschiedenen Seiten.

## Aufgabe VT3-104
Die Geraden g und h stehen senkrecht aufeinander und schneiden sich in S. Eine dritte Gerade k geht ebenfalls durch S und bildet mit g einen spitzen Winkel von 25°. Wie groß ist der spitze Winkel zwischen k und h?
Antwort: eine Zahl (Einheit °)

## Aufgabe VT3-105
Zwei Geraden schneiden sich. Die vier Winkel α, β, γ, δ liegen der Reihe nach um den Schnittpunkt herum. Welche Folge von Winkeln kann so vorkommen?
A) α = 72°, β = 108°, γ = 72°, δ = 108°
B) α = 72°, β = 108°, γ = 108°, δ = 72°
C) α = 72°, β = 72°, γ = 108°, δ = 108°
D) α = 72°, β = 108°, γ = 72°, δ = 98°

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
Eine Uhr geht jede Stunde 10 Minuten vor. Um 12:00 Uhr wird sie richtig gestellt. Wie groß ist der kleinere Winkel zwischen ihren Zeigern, wenn die richtige Zeit 15:00 Uhr ist? (Der Stundenzeiger wandert gleichmäßig.)
Antwort: eine Zahl (Einheit °)

## Aufgabe VT3-107
Der Minutenzeiger einer Uhr dreht sich um 180°. Um wie viel Grad dreht sich in derselben Zeit der Stundenzeiger?
Antwort: eine Zahl (Einheit °)

## Aufgabe VT3-108
Hannah berechnet den kleineren Winkel zwischen den Zeigern um 8:00 Uhr.
Zeile 1: Der Minutenzeiger zeigt auf die 12.
Zeile 2: Der Stundenzeiger zeigt auf die 8, das sind 8 · 30° = 240° von der 12 aus.
Zeile 3: Der kleinere Winkel zwischen den Zeigern ist also 240°.
Zeile 4: Also bilden die Zeiger um 8:00 Uhr einen Winkel von 240°. In welcher Zeile steckt der erste Fehler, und wie groß ist der kleinere Winkel richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □°  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-109
Mia sagt: „Um 9:00 Uhr und um 3:00 Uhr bilden die Zeiger denselben Winkel.“ Jonas sagt: „Um 9:15 Uhr beträgt der Winkel ebenfalls 90°, denn der Minutenzeiger zeigt auf die 3 und der Stundenzeiger auf die 9.“ Welche Aussage stimmt?
A) Beide haben recht, denn um 9:15 Uhr zeigt der Minutenzeiger auf die 3 und der Stundenzeiger auf die 9.
B) Nur Jonas hat recht, denn um 3:00 Uhr beträgt der Winkel zwischen den Zeigern nicht 90°, sondern 270°.
C) Beide haben nicht recht, denn um 9:00 Uhr beträgt der Winkel zwischen den Zeigern 270° und nicht 90°.
D) Nur Mia hat recht, denn um 9:15 Uhr ist der Stundenzeiger weitergewandert (Winkel über 90°).

## Aufgabe VT3-110
Welche Aussage über den kleineren Winkel zwischen den Zeigern zu den vollen Stunden (1:00 Uhr bis 12:00 Uhr) stimmt?
A) Er ist ein Vielfaches von 30° und höchstens 180°, denn der Minutenzeiger steht auf der 12.
B) Er ist bei jeder vollen Stunde stumpf, also größer als 90°, denn die Zeiger stehen weit auseinander.
C) Zu jeder vollen Stunde gibt es genau eine andere volle Stunde mit demselben Winkel, denn die Zeiger spiegeln sich an der Linie 12–6.
D) Er ist bei jeder vollen Stunde kleiner als 180°, denn der größere Winkel wird nicht mitgezählt.

## Aufgabe VT3-111
Bei welcher der folgenden Uhrzeiten ist der kleinere Winkel zwischen den Zeigern am kleinsten?
A) 3:00 Uhr
B) 6:00 Uhr
C) 12:15 Uhr
D) 1:05 Uhr

## Aufgabe VT3-112
Um 7:00 Uhr beträgt der kleinere Winkel zwischen den Zeigern 150°. Zu welcher anderen vollen Stunde zwischen 1:00 Uhr und 12:00 Uhr (einschließlich) beträgt der kleinere Winkel ebenfalls genau 150°? Gib die Stunde an.
Antwort: eine Zahl (Einheit Uhr)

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
Ein rechter Winkel wird durch drei Strahlen in vier Teile geteilt: zwei gleich große äußere Teile und zwei mittlere Teile, jeder doppelt so groß wie ein äußerer.
Zeile 1: Ein äußerer Teil sei x, ein mittlerer Teil ist dann 2x.
Zeile 2: Zusammen gilt x + 2x + 2x = 90°.
Zeile 3: Also ist 5x = 90° und x = 18°.
Zeile 4: Ein mittlerer Teil ist 2 · 18° = 36° groß. In welcher Zeile steckt der erste Fehler, und wie groß ist ein mittlerer Teil richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □°  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-114
Ein rechter Winkel wird von einem Strahl in zwei Teile geteilt, ein Teil ist dreimal so groß wie der andere. Tom rechnet.
Zeile 1: Der kleine Teil ist ein Stück, der große Teil sind drei gleich große Stücke.
Zeile 2: Zusammen sind es 3 Stücke.
Zeile 3: Ein Stück ist 90° : 3 = 30°.
Zeile 4: Der große Teil ist 3 · 30° = 90°.
Wo steckt der erste Fehler?
A) In Zeile 1, denn der große Teil besteht nur aus zwei Stücken und nicht aus dreien.
B) In Zeile 2, denn 1 + 3 ergibt 4 Stücke zusammen, ein Stück ist 90° : 4 und damit 22,5°.
C) In Zeile 3, denn man muss 90° durch die 3 Stücke und dann noch einmal durch 3 teilen.
D) In Zeile 4, denn der große Teil kann nicht so groß wie der ganze rechte Winkel sein.

## Aufgabe VT3-115
Eine kreisförmige Torte wird mit geraden Schnitten, die alle durch den Mittelpunkt gehen, in gleich große Stücke geteilt. Jedes Stück soll am Mittelpunkt einen Winkel von 20° haben. Wie viele Schnitte braucht man?
Antwort: eine Zahl

## Aufgabe VT3-116
Der Winkel α ist ein Drittel eines rechten Winkels, der Winkel β ist ein Viertel eines gestreckten Winkels. Welche Aussage stimmt?
A) β ist größer als α, denn 180° : 4 ergibt 45°, mehr als 90° : 3 mit 30°.
B) α ist größer als β, denn ein Drittel ist größer als ein Viertel.
C) α und β sind gleich groß, denn 90° : 3 und 180° : 4 ergeben beide 45°.
D) Man kann α und β nicht vergleichen, denn sie gehören zu verschiedenen Winkelarten.

## Aufgabe VT3-117
Von einem Quadrat liegt nur die Ecke A auf der Geraden g. Die Seite [AB] bildet mit g den Winkel α, die Seite [AD] auf der anderen Seite den Winkel β (beide außerhalb des Quadrats). Welche Aussage stimmt immer?
A) α und β sind gleich groß, denn das Quadrat hat gleich lange Seiten.
B) α und β ergeben zusammen 90°, denn α, der Eckwinkel des Quadrats und β füllen den gestreckten Winkel an A.
C) α und β ergeben zusammen 180°, denn beide Winkel liegen an derselben Geraden.
D) α ist größer als β, denn [AB] steht im Namen des Quadrats vor [AD].

## Aufgabe VT3-118
Ein rechter Winkel wird lückenlos in drei Teilwinkel zerlegt (jeder Teilwinkel ist größer als 0°). Welche Aussage gilt für jede solche Zerlegung?
A) Mindestens ein Teilwinkel ist höchstens 30° groß.
B) Jeder Teilwinkel ist mindestens 20° groß.
C) Mindestens ein Teilwinkel ist größer als 30°.
D) Die drei Teilwinkel sind paarweise verschieden groß.

## Aufgabe VT3-119
Zwei gleich große Quadrate haben die Ecke A gemeinsam und liegen auf derselben Seite der Geraden durch [AB]. Das zweite ist um A um 25° gegen das erste gedreht, beide überlappen sich. Wie groß ist an A der gemeinsame Winkel, wie groß der Winkel, den beide zusammen überdecken?
Felder zum Ausfüllen: gemeinsamer Winkel: □°, überdeckter Winkel: □°  (Hinweis: Je Feld eine ganze Zahl.)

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
Ein Winkel α wird verdreifacht. Dadurch wird sein Nebenwinkel um 40° kleiner. Wie groß war α vor dem Verdreifachen?
Antwort: eine Zahl (Einheit °)

## Aufgabe VT3-121
Ein Winkel sieht deutlich stumpf aus. Jonas liest am Geodreieck 64° ab. Das Geodreieck hat zwei Skalen, eine von links nach rechts und eine von rechts nach links. Welche Antwort stimmt?
A) Der Winkel ist 64° groß, denn Jonas hat den Wert am Geodreieck genau abgelesen.
B) Jonas hat an der falschen Skala abgelesen, denn der Winkel ist stumpf: 180° − 64° = 116°.
C) Jonas hat an der falschen Skala abgelesen, denn 90° − 64° = 26° ergänzt auf den rechten Winkel.
D) Der Winkel ist 244° groß, denn 180° + 64° = 244°, weil er stumpf aussieht.

## Aufgabe VT3-122
Ein spitzer und ein stumpfer Winkel liegen nebeneinander. Welche Aussage über den entstehenden Gesamtwinkel stimmt immer?
A) Er ist größer als 90°, denn schon der stumpfe Winkel allein ist größer als 90° und der spitze kommt noch dazu.
B) Er ist ein gestreckter Winkel, denn ein spitzer und ein stumpfer Winkel ergänzen sich.
C) Er ist ein stumpfer Winkel, denn der stumpfe Winkel bestimmt die Art des Gesamtwinkels.
D) Er ist kleiner als 180°, denn der spitze Winkel ist kleiner als der stumpfe Winkel.

## Aufgabe VT3-123
Mia ordnet fünf Winkel nach ihrer Art: 35°, 90°, 110°, 180° und 250°.
Zeile 1: Spitz ist nur der Winkel 35°.
Zeile 2: Stumpf sind alle Winkel größer als 90° und höchstens 180°, also 110° und 180°.
Zeile 3: Überstumpf ist der Winkel 250°.
Zeile 4: Ein rechter Winkel ist 90°. In welcher Zeile steckt der erste Fehler, und wie viele stumpfe Winkel gibt es richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ stumpfe Winkel  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-124
Ein Rad dreht sich um 900°. Wie viele volle Umdrehungen sind das, und um wie viel Grad dreht es sich darüber hinaus noch?
Felder zum Ausfüllen: volle Umdrehungen: □, darüber hinaus: □°  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-125
Winkel α hat die Größe 40° und Schenkel von 5 cm Länge, Winkel β hat die Größe 60° und Schenkel von 3 cm Länge. Welche Aussage stimmt?
A) α ist größer als β, denn die Schenkel von α sind mit 5 cm länger als die von β mit 3 cm.
B) α und β sind gleich groß, denn nur die Länge der Schenkel ist verschieden.
C) β ist größer als α, denn die Größe eines Winkels hängt nur von der Öffnung ab.
D) Man kann α und β nicht vergleichen, weil die Schenkel verschieden lang sind.

## Aufgabe VT3-126
Zwei Winkel liegen nebeneinander und bilden zusammen einen überstumpfen Winkel von 210°. Der eine Winkel ist um 30° größer als der andere. Wie groß sind die beiden Winkel? Gib den kleineren zuerst an.
Felder zum Ausfüllen: □° und □°  (Hinweis: Je Feld eine ganze Zahl.)
