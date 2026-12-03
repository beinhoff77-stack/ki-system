# Blindlösung messen.kreisberechnung (Klasse 8)

Du bist ein Kind der genannten Klassenstufe und löst Aufgaben nur mit dem, was in den Lernkarten (Erklärungen) und im Aufgabentext steht. Du hast keine anderen Hilfen.
Die Lernkarten stehen in der Reihenfolge, in der das Kind sie lernt. Zu jeder Aufgabe darfst du nur die Karten benutzen, die VOR ihr im Paket stehen (Bilder der Karten sind hier nicht abgedruckt, ihr Schritt-Text steht da).
Für JEDE Aufgabe gib an:
1. antwort (Format siehe „Antwortformat“ unter der Aufgabe),
2. unbekannte_woerter: jedes Wort oder Zeichen, das du aus den Lernkarten nicht kennst oder nicht verstehst (leere Liste, wenn keins),
3. zweite_lesart: jede zweite mögliche Lesart des Textes oder der Optionen, bei der eine andere Antwort herauskäme (leerer Text, wenn keine),
4. lesen: „einmal“, wenn du die Aufgabe beim ersten Lesen verstanden hast, „zweimal“, wenn du sie zweimal lesen musstest,
5. unsicher: warum du dir bei der Antwort unsicher bist (leerer Text, wenn sicher).
Ausgabe: genau EIN JSON-Objekt, Schlüssel = Kennung, z. B.
{"VT9-001": {"antwort": "B", "unbekannte_woerter": [], "zweite_lesart": "", "lesen": "einmal", "unsicher": ""},
 "VT9-002": {"antwort": 7.5, ...}, "VT9-003": {"antwort": [3, -4], ...}}
Antwortformate: Auswahl = ein Buchstabe A, B, C oder D. Zahl = eine Zahl (Dezimalkomma oder -punkt, nur die Zahl, ohne Einheit). Lücken = JSON-Liste mit je einer Zahl pro Feld □, in der Reihenfolge von links nach rechts und von oben nach unten (auch Negatives, z. B. [2, -4]).

Ziel des Themas: Umfang und Flächeninhalt von Kreisen, Kreisausschnitten und Kreisringen berechnen – gerundet und exakt mit π. Der Zylinder folgt im Flug zu Prisma und Zylinder.
Merke: u = 2πr = πd, A = πr². | Ausschnitt: Anteil α/360° von Umfang bzw. Fläche.

### Lernkarte 1: „Kreisumfang berechnen“
Einstieg: Für eine Dose soll ein Etikett einmal herumreichen. Um eine Rundung misst du schlecht mit dem Lineal, aber du kannst rechnen. Die Länge einmal herum heißt Umfang.
Regel: Umfang: u = π · d = 2 · π · r. Hast du den Radius, verdopple ihn zuerst.
Wörter: Umfang: die Länge einmal um den Kreis; Durchmesser: einmal quer durch die Mitte: d = 2r; π: die Kreiszahl, etwa 3,14
Schritt 1: Die Dose hat den Radius r = 4 cm.
Schritt 2: Der Durchmesser ist doppelt so lang: d = 8 cm. [Bild, hier nur als Text wiedergegeben]
Schritt 3: Der Umfang ist π-mal der Durchmesser: u = π · 8 cm.
Schritt 4: Mit π ≈ 3,14 gerechnet: u ≈ 25,1 cm.
Schritt 5: Warum etwa 3,14? Sechseck innen hat 3 · d, Quadrat außen 4 · d. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: u = π · r ist falsch. Dann reicht das Etikett nur halb herum: 12,6 cm statt 25,1 cm. Man braucht den Durchmesser.

## Aufgabe VT9-046
Ein Rad hat den Durchmesser 50 cm. Rechne mit π ≈ 3,14. Wie viele cm ist der Umfang, und nach wie vielen Umdrehungen hat das Rad 31,4 m zurückgelegt?
Felder zum Ausfüllen: Umfang: □ cm, Umdrehungen: □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-047
Ein Kind berechnet den Umfang eines Kreises mit r = 7 cm (π ≈ 3,14). In welcher Zeile steckt der erste Fehler, und wie groß ist d richtig?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: Der Radius ist r = 7 cm.
Zeile 2: Der Durchmesser ist d = 7 : 2 = 3,5 cm.
Zeile 3: Der Umfang ist u = 3,14 · 3,5 = 10,99 cm.
Zeile 4: Das Etikett muss also etwa 11 cm lang sein.
Felder zum Ausfüllen: Fehler in Zeile □, richtig: d = □ cm  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-048
Ein Kreis hat den Durchmesser 10 cm. Welche Aussage über den Umfang u stimmt?
A) u liegt zwischen 20 cm und 30 cm, denn u ist ungefähr doppelt so lang wie d.
B) u liegt zwischen 10 cm und 20 cm, denn u ist ungefähr so lang wie d.
C) u liegt zwischen 40 cm und 50 cm, denn u ist ungefähr viermal so lang wie d.
D) u liegt zwischen 30 cm und 40 cm, denn u ist etwas mehr als dreimal so lang wie d.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT9-049
Der Stamm einer Eiche hat den Durchmesser 40 cm und wächst auf 50 cm. Um wie viel cm wird der Umfang größer? Rechne mit π ≈ 3,14 und runde auf eine Nachkommastelle.
Antwortformat: eine Zahl (Einheit cm)

## Aufgabe VT9-050
Zwei Läufer laufen je einen ganzen Kreis, der eine mit dem Radius 30 m, der andere mit dem Radius 33 m. Um wie viel m ist der äußere Weg länger? Rechne mit π ≈ 3,14 und runde auf eine Nachkommastelle.
Antwortformat: eine Zahl (Einheit m)

### Lernkarte 2: „Flächeninhalt eines Kreises“
Einstieg: Eine Pizzeria bietet Pizzen mit 30 cm Durchmesser an. Wie viel Pizza ist das? Gemeint ist die Fläche auf dem Teller, der Flächeninhalt des Kreises.
Regel: Kreisfläche: A = π · r². Hast du den Durchmesser, halbiere ihn zuerst.
Wörter: Flächeninhalt: wie viel Platz eine Figur bedeckt; r²: r mal r, gelesen „r Quadrat“; ≈: „ungefähr gleich“
Schritt 1: Durchmesser 30 cm, also Radius r = 15 cm. [Bild, hier nur als Text wiedergegeben]
Schritt 2: Zuerst quadrieren: r² = 15 · 15 = 225 cm².
Schritt 3: Dann mal π: A = π · 225 cm² ≈ 706,9 cm².
Typischer Fehler: A = π · d² ist falsch: Das wären 2 827 cm², viermal zu viel. In die Formel gehört der Radius.

## Aufgabe VT9-051
Ein Kreis mit dem Durchmesser 20 cm liegt in einem quadratischen Karton mit der Seitenlänge 20 cm. Rechne mit π ≈ 3,14. Wie groß ist die Kreisfläche, und wie viel cm² Karton bleiben frei?
Felder zum Ausfüllen: Kreis: □ cm², frei: □ cm²  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-052
Ein Kind berechnet die Fläche eines Kreises mit d = 14 cm (π ≈ 3,14). In welcher Zeile steckt der erste Fehler, und wie groß ist r² richtig?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: Der Radius ist r = 14 : 2 = 7 cm.
Zeile 2: Zuerst quadrieren: r² = 7 · 2 = 14 cm².
Zeile 3: Dann mal π: A = 3,14 · 14 = 43,96 cm².
Zeile 4: Der Kreis bedeckt also etwa 44 cm².
Felder zum Ausfüllen: Fehler in Zeile □, richtig: r² = □ cm²  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-053
Ein Kreis hat den Durchmesser 12 cm. Welcher Term gibt seinen Flächeninhalt in cm² an (π ≈ 3,14)?
A) 3,14 · 6 · 6
B) 3,14 · 12 · 12
C) 3,14 · 12 : 2
D) 3,14 · 6 · 2
Antwortformat: ein Buchstabe A–D

## Aufgabe VT9-054
Ein runder Teich hat den Durchmesser 8 m. Eine Folie kostet 5 € je m². Wie viel € kostet die Folie für den ganzen Teich? Rechne mit π ≈ 3,14 und runde auf eine Nachkommastelle.
Antwortformat: eine Zahl (Einheit €)

## Aufgabe VT9-055
Eine kreisförmige Tischplatte hat den Durchmesser 1,2 m. Wie groß ist ihre Fläche in cm²? Rechne mit π ≈ 3,14.
Antwortformat: eine Zahl (Einheit cm²)

### Lernkarte 3: „Exakt rechnen mit π“
Einstieg: π hat unendlich viele Nachkommastellen, jedes Runden macht ungenau. Lässt man π als Zeichen stehen, bleibt das Ergebnis genau, etwa 9π cm². So ein Ergebnis heißt exakt.
Regel: Exakt heißt: π als Zeichen stehen lassen. Nur wenn eine Kommazahl gefragt ist, mit π ≈ 3,14 rechnen.
Wörter: exakt: ganz genau, ohne Runden; 6π: 6 mal π – π bleibt als Zeichen stehen
Schritt 1: Ein Kreis hat den Radius r = 3 cm.
Schritt 2: Umfang: 2 · π · 3 cm. Nur die Zahlen rechnen: u = 6π cm.
Schritt 3: Fläche: π · 3² cm². Es ist 3² = 9, also A = 9π cm².
Typischer Fehler: A = 6π ist falsch: Da wurde 2 · 3 statt 3² gerechnet. Das ist der Umfang, nicht die Fläche.

## Aufgabe VT9-056
Der Rand einer runden Scheibe ist 14π cm lang. Wie groß ist der Radius der Scheibe, und wie groß ist ihr Flächeninhalt exakt?
Felder zum Ausfüllen: r = □ cm, A = □ · π cm²  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-057
Ein Kind berechnet die Fläche eines Kreises mit d = 12 cm. Das Ergebnis soll mit π angegeben werden, ohne zu runden. In welcher Zeile steckt der erste Fehler, und wie groß ist A richtig?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: Der Durchmesser ist 12 cm.
Zeile 2: Der Radius ist die Hälfte davon: r = 6 cm.
Zeile 3: Dann ist A = π · 12² = 144π cm².
Zeile 4: Die Fläche ist also 144π cm².
Felder zum Ausfüllen: Fehler in Zeile □, richtig: A = □π cm²  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-058
Ein Kreis hat den Radius 6 cm. Welche Angabe ist sein Umfang, exakt angegeben?
A) 37,7 cm
B) 6π cm
C) 36π cm
D) 12π cm
Antwortformat: ein Buchstabe A–D

## Aufgabe VT9-059
Der Radius eines Kreises wird von 4 cm auf 7 cm vergrößert. Um wie viel π cm² wächst der Flächeninhalt? Gib die Zahl vor π an.
Antwortformat: eine Zahl

## Aufgabe VT9-060
Ein Karussell hat den Radius 4 m. Ein Kind am Rand legt 120π m zurück. Wie viele ganze Umläufe ist es gefahren?
Antwortformat: eine Zahl

### Lernkarte 4: „Wie ändern sich Umfang und Fläche?“
Einstieg: Gleicher Preis: eine große Pizza mit 30 cm Durchmesser oder zwei kleine mit je 20 cm. Zwei kleine klingt nach mehr. Entscheidend ist aber der Flächeninhalt.
Regel: Die Fläche wächst mit r². Doppelter Radius: doppelter Umfang, aber vierfache Fläche.
Wörter: Flächeninhalt: wie viel Pizza auf dem Teller liegt; 225π: 225 mal π
Schritt 1: Groß: r = 15 cm, Fläche π · 15² = 225π cm².
Schritt 2: Klein: r = 10 cm, Fläche π · 10² = 100π cm².
Schritt 3: Zwei kleine zusammen: 2 · 100π = 200π cm².
Schritt 4: 225π ist mehr: Die große Pizza ist größer.
Typischer Fehler: Doppelter Radius heißt nicht doppelte Fläche, sondern vierfache: π · (2r)² = 4 · π · r².

## Aufgabe VT9-061
Der Umfang eines Kreises wird um 50 % größer. Die alte Kreisfläche war 400 cm². Wie groß ist die neue Fläche, und um wie viel Prozent ist sie gewachsen?
Felder zum Ausfüllen: neue Fläche: □ cm², Zuwachs: □ %  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-062
Ein Kind vergleicht zwei Kreise. Beim zweiten Kreis ist der Radius dreimal so groß. In welcher Zeile steckt der erste Fehler, und das Wievielfache wird die Fläche?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: Der Radius wird dreimal so groß.
Zeile 2: Der Umfang wird dreimal so groß.
Zeile 3: Die Fläche wird auch dreimal so groß.
Zeile 4: Man braucht also dreimal so viel Farbe zum Ausmalen.
Felder zum Ausfüllen: Fehler in Zeile □, die Fläche wird das □-fache  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-063
Eine große Pizza hat 40 cm Durchmesser, eine kleine 20 cm, beide sind gleich dick. Drei kleine kosten so viel wie eine große. Womit bekommt man für das Geld mehr Pizza?
A) Mit der großen, denn sie hat 400π cm², die drei kleinen zusammen nur 300π cm².
B) Mit den drei kleinen, denn 3 · 20 cm = 60 cm ist mehr als 40 cm.
C) Es ist gleich viel, denn der doppelte Durchmesser gibt die doppelte Fläche.
D) Mit den drei kleinen, denn eine kleine hat 200π cm² und das ergibt zusammen mehr.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT9-064
Kreis A hat den Umfang 40 cm, Kreis B hat den Umfang 120 cm. Wie viel Mal so groß ist die Fläche von B?
Antwortformat: eine Zahl

## Aufgabe VT9-065
Ein Kreis hat den Radius 5 cm. Sein Radius wird auf 10 cm verdoppelt. Wie viel π cm wächst der Umfang, und wie viel π cm² wächst die Fläche?
Felder zum Ausfüllen: Umfang: +□π cm, Fläche: +□π cm²  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

### Lernkarte 5: „Kreisausschnitt: Bogen und Fläche“
Einstieg: Ein Tortenstück hat eine Spitze in der Mitte und einen gebogenen Rand. Wie viel Torte es ist, hängt vom Winkel an der Spitze ab. So ein Stück heißt Kreisausschnitt.
Regel: Ausschnitt = α/360° vom ganzen Kreis. Das gilt für den Bogen und für die Fläche.
Wörter: Kreisausschnitt: ein Tortenstück aus dem Kreis; Mittelpunktswinkel α: der Winkel an der Spitze in der Mitte; Bogen b: der gebogene Rand außen
Schritt 1: Tortenstück: r = 6 cm, Mittelpunktswinkel α = 120°.
Schritt 2: 120° von 360° ist 1/3 der Torte.
Schritt 3: Bogen b = 1/3 · 2π · 6 cm = 4π cm.
Schritt 4: Fläche: 1/3 · π · 6² = 12π cm² ≈ 37,7 cm².
Typischer Fehler: Der Anteil von 90° ist nicht 90/100. Ein ganzer Kreis hat 360°, also 90/360 = 1/4.

## Aufgabe VT9-066
Ein Kreisausschnitt hat den Radius 12 cm und den Bogen b = 6π cm. Wie groß ist der Mittelpunktswinkel α, und wie groß ist die Fläche des Ausschnitts exakt?
Felder zum Ausfüllen: α = □°, A = □π cm²  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-067
Ein Kind berechnet den Bogen eines Kreisausschnitts mit r = 6 cm und α = 60°. In welcher Zeile steckt der erste Fehler, und wie groß ist b richtig? Gib die Zahl vor π an.
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: 60° von 360° ist 1/6 des Kreises.
Zeile 2: Der Bogen ist b = 1/6 · π · 6 = π cm.
Zeile 3: Die Fläche ist A = 1/6 · π · 6² = 6π cm².
Zeile 4: Der Ausschnitt hat den Bogen π cm und die Fläche 6π cm².
Felder zum Ausfüllen: Fehler in Zeile □, richtig: b = □π cm  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-068
Ein Kreisausschnitt hat 1/5 der Fläche des ganzen Kreises. Welchen Mittelpunktswinkel hat er?
A) 20°
B) 36°
C) 72°
D) 180°
Antwortformat: ein Buchstabe A–D

## Aufgabe VT9-069
Der Minutenzeiger einer Uhr ist 12 cm lang. Welche Fläche überstreicht er in 10 Minuten? Rechne mit π ≈ 3,14 und runde auf ganze cm².
Antwortformat: eine Zahl (Einheit cm²)

## Aufgabe VT9-070
Ein Kreisausschnitt mit α = 40° hat die Fläche 8π cm². Wie groß ist die Fläche des ganzen Kreises? Gib die Zahl vor π an.
Antwortformat: eine Zahl

### Lernkarte 6: „Kreisring und Kreisabschnitt“
Einstieg: Ein Donut ist ein großer Kreis, aus dem in der Mitte ein kleiner fehlt. Seine Fläche ist also groß minus klein. So eine Form heißt Kreisring.
Regel: Kreisring: großer Kreis minus kleiner Kreis. Ein Kreisabschnitt bei 90° ist Viertelkreis minus Dreieck.
Wörter: Kreisring: großer Kreis ohne den kleinen Kreis in der Mitte; R: der äußere Radius; r ist der innere
Schritt 1: Der Ring hat außen R = 5 cm und innen r = 3 cm.
Schritt 2: Groß: π · 5² = 25π cm². Klein: π · 3² = 9π cm².
Schritt 3: Abziehen: 25π − 9π = 16π cm² ≈ 50,3 cm².
Typischer Fehler: π · (5 − 3)² = 4π ist falsch. Erst jeden Radius quadrieren, dann abziehen: π · (25 − 9).

## Aufgabe VT9-071
Ein Kreisring hat den Außenradius 15 cm und den Innenradius 9 cm. Wie groß ist seine Fläche exakt, und wie viel Prozent der großen Kreisfläche sind das?
Felder zum Ausfüllen: A = □π cm², Anteil □ %  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-072
Ein Kind berechnet einen Kreisabschnitt: Viertelkreis mit r = 8 cm minus das Dreieck aus den beiden Radien (π ≈ 3,14). In welcher Zeile steckt der erste Fehler, und wie groß ist das Dreieck richtig?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: Viertelkreis: 3,14 · 8 · 8 : 4 = 50,24 cm².
Zeile 2: Dreieck: 8 · 8 = 64 cm².
Zeile 3: Abschnitt: 50,24 − 64 = −13,76 cm².
Zeile 4: Der Abschnitt hat also −13,76 cm².
Felder zum Ausfüllen: Fehler in Zeile □, richtig: Dreieck □ cm²  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-073
Das Bild zeigt einen Kreisring. Welcher Term gibt seinen Flächeninhalt an?
[Bild: Figur. Kreis um M mit Radius 9. Kreis um M mit Radius 5. Strecke M-_P mit Beschriftung „R = 9 cm“. Strecke M-_Q mit Beschriftung „r = 5 cm“. Im echten Bild ist das eine Zeichnung.]
A) π · (9 − 5)²
B) π · 9² − π · 5²
C) π · 9² + π · 5²
D) π · 9 · 5
Antwortformat: ein Buchstabe A–D

## Aufgabe VT9-074
Ein runder Teich hat den Radius 3 m und ist von einem 1 m breiten Weg umgeben. Wie viele m² hat der Weg? Rechne mit π ≈ 3,14 und runde auf ganze m².
Antwortformat: eine Zahl (Einheit m²)

## Aufgabe VT9-075
Eine Zielscheibe besteht aus einem inneren Kreis mit Radius 5 cm und einem Ring darum, der außen den Radius 10 cm hat. Wie viel Mal so groß wie die Fläche des inneren Kreises ist die Fläche des Rings allein?
Antwortformat: eine Zahl
