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

### Lernkarte 2: „Flächeninhalt eines Kreises“
Einstieg: Eine Pizzeria bietet Pizzen mit 30 cm Durchmesser an. Wie viel Pizza ist das? Gemeint ist die Fläche auf dem Teller, der Flächeninhalt des Kreises.
Regel: Kreisfläche: A = π · r². Hast du den Durchmesser, halbiere ihn zuerst.
Wörter: Flächeninhalt: wie viel Platz eine Figur bedeckt; r²: r mal r, gelesen „r Quadrat“; ≈: „ungefähr gleich“
Schritt 1: Durchmesser 30 cm, also Radius r = 15 cm. [Bild, hier nur als Text wiedergegeben]
Schritt 2: Zuerst quadrieren: r² = 15 · 15 = 225 cm².
Schritt 3: Dann mal π: A = π · 225 cm² ≈ 706,9 cm².
Typischer Fehler: A = π · d² ist falsch: Das wären 2 827 cm², viermal zu viel. In die Formel gehört der Radius.

### Lernkarte 3: „Exakt rechnen mit π“
Einstieg: π hat unendlich viele Nachkommastellen, jedes Runden macht ungenau. Lässt man π als Zeichen stehen, bleibt das Ergebnis genau, etwa 9π cm². So ein Ergebnis heißt exakt.
Regel: Exakt heißt: π als Zeichen stehen lassen. Nur wenn eine Kommazahl gefragt ist, mit π ≈ 3,14 rechnen.
Wörter: exakt: ganz genau, ohne Runden; 6π: 6 mal π – π bleibt als Zeichen stehen
Schritt 1: Ein Kreis hat den Radius r = 3 cm.
Schritt 2: Umfang: 2 · π · 3 cm. Nur die Zahlen rechnen: u = 6π cm.
Schritt 3: Fläche: π · 3² cm². Es ist 3² = 9, also A = 9π cm².
Typischer Fehler: A = 6π ist falsch: Da wurde 2 · 3 statt 3² gerechnet. Das ist der Umfang, nicht die Fläche.

## Aufgabe VT9-057
Ein Kind berechnet die Fläche eines Kreises mit d = 12 cm. Das Ergebnis soll mit π angegeben werden, ohne zu runden. In welcher Zeile steckt der erste Fehler, und wie groß ist A richtig?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: Der Durchmesser ist 12 cm.
Zeile 2: Der Radius ist die Hälfte davon: r = 6 cm.
Zeile 3: Dann ist A = π · 12² = 144π cm².
Zeile 4: Die Fläche ist also 144π cm².
Felder zum Ausfüllen: Fehler in Zeile □, richtig: A = □π cm²  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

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

## Aufgabe VT9-063
Eine große Pizza hat 40 cm Durchmesser, eine kleine 20 cm, beide sind gleich dick. Drei kleine kosten so viel wie eine große. Womit bekommt man für das Geld mehr Pizza?
A) Mit der großen, denn sie hat 400π cm², die drei kleinen zusammen nur 300π cm².
B) Mit den drei kleinen, denn 3 · 20 cm = 60 cm ist mehr als 40 cm.
C) Es ist gleich viel, denn der doppelte Durchmesser gibt die doppelte Fläche.
D) Mit den drei kleinen, denn eine kleine hat 200π cm² und das ergibt zusammen mehr.
Antwortformat: ein Buchstabe A–D

### Lernkarte 5: „Kreisausschnitt: Bogen und Fläche“
Einstieg: Ein Tortenstück hat eine Spitze in der Mitte und einen gebogenen Rand. Wie viel Torte es ist, hängt vom Winkel an der Spitze ab. So ein Stück heißt Kreisausschnitt.
Regel: Ausschnitt = α/360° vom ganzen Kreis. Das gilt für den Bogen und für die Fläche.
Wörter: Kreisausschnitt: ein Tortenstück aus dem Kreis; Mittelpunktswinkel α: der Winkel an der Spitze in der Mitte; Bogen b: der gebogene Rand außen
Schritt 1: Tortenstück: r = 6 cm, Mittelpunktswinkel α = 120°.
Schritt 2: 120° von 360° ist 1/3 der Torte.
Schritt 3: Bogen b = 1/3 · 2π · 6 cm = 4π cm.
Schritt 4: Fläche: 1/3 · π · 6² = 12π cm² ≈ 37,7 cm².
Typischer Fehler: Der Anteil von 90° ist nicht 90/100. Ein ganzer Kreis hat 360°, also 90/360 = 1/4.

### Lernkarte 6: „Kreisring und Kreisabschnitt“
Einstieg: Ein Donut ist ein großer Kreis, aus dem in der Mitte ein kleiner fehlt. Seine Fläche ist also groß minus klein. So eine Form heißt Kreisring.
Regel: Kreisring: großer Kreis minus kleiner Kreis. Ein Kreisabschnitt bei 90° ist Viertelkreis minus Dreieck.
Wörter: Kreisring: großer Kreis ohne den kleinen Kreis in der Mitte; R: der äußere Radius; r ist der innere
Schritt 1: Der Ring hat außen R = 5 cm und innen r = 3 cm.
Schritt 2: Groß: π · 5² = 25π cm². Klein: π · 3² = 9π cm².
Schritt 3: Abziehen: 25π − 9π = 16π cm² ≈ 50,3 cm².
Typischer Fehler: π · (5 − 3)² = 4π ist falsch. Erst jeden Radius quadrieren, dann abziehen: π · (25 − 9).

## Aufgabe VT9-075
Eine Zielscheibe besteht aus einem inneren Kreis mit Radius 5 cm und einem Ring darum, der außen den Radius 10 cm hat. Wie viel Mal so groß wie die Fläche des inneren Kreises ist die Fläche des Rings allein?
Antwortformat: eine Zahl
