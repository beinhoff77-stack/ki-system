# Blindlösung terme.umformen_teil2 (Klasse 7)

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

Ziel des Themas: Terme vereinfachen: gleichartige Glieder zusammenfassen, Produkte vereinfachen, Klammern auflösen und ausmultiplizieren, ausklammern, Äquivalenz prüfen und die binomischen Formeln anwenden. Die Potenzgesetze stehen im Flug „Potenzgesetze“.
Merke: Nur gleichartige Glieder zusammenfassen. | Minus vor der Klammer: jedes Vorzeichen darin wechselt. | Ausmultiplizieren: Der Faktor kommt zu jedem Glied. | Summe mal Summe: jedes Glied mal jedes Glied. | (a + b)² = a² + 2ab + b², (a − b)² = a² − 2ab + b², (a + b)(a − b) = a² − b².

### Lernkarte 1: „Gleichartige Glieder zusammenfassen“
Einstieg: Im Korb liegen 3 Hefte und 5 Stifte. Du legst 1 Heft zurück und nimmst 2 Stifte dazu. Jetzt sind es 2 Hefte und 7 Stifte. Man zählt gleichartige Glieder zusammen.
Regel: Nur gleichartige Glieder zusammenfassen. Die Zahlen davor werden addiert, der Buchstabenteil bleibt.
Wörter: Term: Rechenausdruck mit Zahlen und Variablen, z. B. 3x + 5y; Glied: ein Teil des Terms mit seinem Vorzeichen, z. B. −x; gleichartige Glieder: Glieder mit demselben Buchstabenteil, z. B. 3x und −x
Schritt 1: Der Term 3x + 5y − x + 2y hat vier Glieder.
Schritt 2: Sortieren: 3x − x + 5y + 2y. Jedes Vorzeichen wandert mit. [Tabelle: Glieder / 3x und −x / +5y und +2y]
Schritt 3: −x heißt −1x. Also 3x − 1x = 2x und 5y + 2y = 7y. [Tabelle: Glieder / 3x und −x / +5y und +2y; zusammen / 2x / 7y]
Schritt 4: Ergebnis: 2x + 7y.
Typischer Fehler: 3x + 5y ist nicht 8xy. 3 Hefte und 5 Stifte sind keine 8 „Heftstifte“. x und y sind verschieden, der Term bleibt so.

### Lernkarte 2: „Produkte vereinfachen“
Einstieg: Ein Beet ist 3 Steine lang und 2 Steine breit. Ein Stein ist a Meter lang. Die Fläche ist 3a · 2a. So eine Malrechnung heißt Produkt.
Regel: Zahlen malnehmen, gleiche Variablen werden zur Potenz. Plus mal minus ist minus, minus mal minus ist plus.
Wörter: Produkt: eine Malaufgabe oder ihr Ergebnis; a²: kurz für a · a, gelesen „a Quadrat“
Schritt 1: Ordnen: 3 · 2 · a · a. Beim Malnehmen darf man tauschen.
Schritt 2: 3 · 2 = 6 und a · a = a²: zusammen 6a². [Bild, hier nur als Text wiedergegeben]
Schritt 3: Mit Minus: 3a · (−2a). Plus mal minus ergibt minus.
Schritt 4: Also 3a · (−2a) = −6a².
Typischer Fehler: 3a · 2a ist nicht 6a. Das a kommt zweimal als Faktor vor: a · a = a². Eine Fläche ist keine Länge.

### Lernkarte 3: „Minus vor der Klammer“
Einstieg: Auf deinem Konto sind 5x €. Eine Rechnung kostet 2x €, abzüglich 3 € Rabatt. Abgebucht werden also (2x − 3) €. Es bleiben 5x − (2x − 3) €: eine Minusklammer.
Regel: Minus vor der Klammer: jedes Vorzeichen wechselt. Dann Klammer weglassen und zusammenfassen.
Wörter: Minusklammer: eine Klammer mit einem Minus direkt davor; Vorzeichen: das + oder − vor einem Glied
Schritt 1: Vor der Klammer steht ein Minus. Die ganze Klammer wird abgezogen.
Schritt 2: Jedes Vorzeichen in der Klammer wechselt: 5x − 2x + 3. [Tabelle: +2x / −2x; −3 / +3]
Schritt 3: Zusammenfassen: 5x − 2x = 3x. Ergebnis: 3x + 3.
Typischer Fehler: Nur das erste Vorzeichen wechseln ist falsch: 5x − 2x − 3. Der Rabatt bleibt dir, also kommen 3 € dazu.

### Lernkarte 4: „Ausmultiplizieren“
Einstieg: Du packst 3 gleiche Tüten. In jede kommen ein Brötchen für x € und ein Getränk für 2 €. Zusammen kostet das 3(x + 2) = 3x + 6. Das heißt ausmultiplizieren.
Regel: Faktor mit jedem Glied malnehmen, samt Vorzeichen. Danach zusammenfassen, wenn möglich.
Wörter: Faktor: Zahl oder Term, mit dem malgenommen wird; ausmultiplizieren: den Faktor vor der Klammer mit jedem Glied darin malnehmen
Schritt 1: Bei −2(3x − 4) ist −2 der Faktor vor der Klammer. [Tabelle: · / 3x / −4; −2 / ? / ?]
Schritt 2: Erstes Glied: (−2) · 3x = −6x. [Tabelle: −2 / −6x / ?]
Schritt 3: Zweites Glied: (−2) · (−4) = +8. Minus mal minus ergibt plus. [Tabelle: −2 / −6x / +8]
Schritt 4: Ergebnis: −2(3x − 4) = −6x + 8.
Typischer Fehler: 3(x + 2) ist nicht 3x + 2. Sonst hätten 3 Tüten zusammen nur ein Getränk. Richtig ist 3x + 6.

### Lernkarte 5: „Summe mal Summe“
Einstieg: Ein quadratischer Garten hat x Meter Seitenlänge. Er wird 3 m länger und 2 m schmaler. Die neue Fläche ist (x + 3)(x − 2). Das ist Summe mal Summe.
Regel: Jedes Glied mal jedes Glied, dann zusammenfassen. Bei 2 und 2 Gliedern sind das 4 Produkte.
Wörter: Summe: Plusaufgabe; auch x − 2 ist eine, denn x − 2 = x + (−2); x²: kurz für x · x
Schritt 1: Jedes Glied der ersten Klammer mal jedes Glied der zweiten.
Schritt 2: Erste Zeile: x · x = x² und x · (−2) = −2x. [Tabelle: x / x² / −2x; +3 / ? / ?]
Schritt 3: Zweite Zeile: 3 · x = 3x und 3 · (−2) = −6. [Tabelle: x / x² / −2x; +3 / +3x / −6]
Schritt 4: Zusammen: x² − 2x + 3x − 6 = x² + x − 6.
Typischer Fehler: (x + 3)(x − 2) ist nicht x² − 6. Für x = 4 ist der Garten 7 m mal 2 m: 14 m². x² − 6 ergibt nur 10.

## Aufgabe VT4-056
Es gilt (x + a)(x + b) = x² + 7x + 12. Dabei sind a und b natürliche Zahlen (1, 2, 3, …) und a ist kleiner als b. Wie groß sind a und b?
Felder zum Ausfüllen: a = □, b = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT4-057
Ein Kind multipliziert (x + 5)(x − 2) aus.
Zeile 1: x · x = x² und x · (−2) = −2x.
Zeile 2: 5 · x = 5x und 5 · (−2) = 10.
Zeile 3: x² − 2x + 5x + 10.
Zeile 4: Zusammengefasst: x² + 3x + 10.
In welcher Zeile steckt der erste Fehler, und wie heißt das Zahlglied richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: Zahlglied □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT4-058
Welcher der vier Terme ist nicht gleich (x + 3)(x − 2)?
A) x² + x − 6
B) x² − 2x + 3x − 6
C) x · (x + 1) − 6
D) x² − 6
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-059
Ein quadratisches Beet hat die Seitenlänge x m. Es wird auf einer Seite 4 m länger und auf der anderen 1 m schmaler. Um wie viel m² ist die neue Fläche größer als die alte, wenn x = 10 ist?
Antwortformat: eine Zahl

## Aufgabe VT4-060
Lea behauptet: (x + 3)(x + 4) = x² + 12. Für welchen dieser Werte von x stimmt das zufällig?
A) x = 0
B) x = 1
C) x = 2
D) x = 3
Antwortformat: ein Buchstabe A–D

### Lernkarte 6: „Gemeinsamen Faktor ausklammern“
Einstieg: Auf einem Kassenzettel steht 6x + 12. Das können 6 Tüten sein. Jede hat ein Brötchen (x €) und ein Getränk (2 €): 6(x + 2). Das ist ausklammern: Ausmultiplizieren rückwärts.
Regel: Den größten gemeinsamen Faktor vor die Klammer holen. Prüfe durch Ausmultiplizieren.
Wörter: gemeinsamer Faktor: ein Faktor, der in jedem Glied steckt; ausklammern: den gemeinsamen Faktor vor die Klammer holen
Schritt 1: Zerlegen: 12x² = 4x · 3x und 4x = 4x · 1.
Schritt 2: Gemeinsamer Faktor in beiden Gliedern: 4x. [Tabelle: · / 3x / +1; 4x / 12x² / +4x]
Schritt 3: Ergebnis: 12x² + 4x = 4x(3x + 1).
Typischer Fehler: Bleibt von einem Glied nichts übrig, steht in der Klammer 1. Denn 4x · 1 = 4x, aber 4x · 0 = 0. 2x(6x + 2) ist nicht vollständig ausgeklammert.

### Lernkarte 7: „Äquivalente Terme“
Einstieg: Zwei Tüten mit Brötchen (x €) und Getränk (3 €) kosten 2(x + 3). Kasse A tippt 2x + 6, Kasse B 2x + 3. Welche Kasse ist bei jedem Preis richtig, also äquivalent?
Regel: Äquivalent heißt: bei jeder Zahl gleich. Für „nicht äquivalent“ reicht ein Gegenbeispiel.
Wörter: äquivalent: für jede eingesetzte Zahl gleich viel; Gegenbeispiel: eine Zahl, bei der es nicht passt
Schritt 1: Ausmultipliziert ist 2(x + 3) = 2x + 6. Kasse A stimmt immer.
Schritt 2: Für Kasse B setze x = 0 ein.
Schritt 3: 2 · (0 + 3) = 6, aber 2 · 0 + 3 = 3. [Tabelle: 0 / 6 / 6 / 3]
Schritt 4: x = 0 ist ein Gegenbeispiel: 2x + 3 ist nicht äquivalent.
Typischer Fehler: Eine passende Zahl beweist nichts. Bei x = 2 ergeben 2x und x + 2 beide 4. Bei x = 3 aber 6 und 5. Ein Gegenbeispiel widerlegt.

### Lernkarte 8: „Binomische Formeln“
Einstieg: Ein quadratisches Beet mit Seite x wird auf zwei Seiten um 4 m verlängert. Die neue Fläche ist (x + 4)². Dafür gibt es Abkürzungen: die binomischen Formeln.
Regel: Das Mittelglied 2ab nie vergessen. (a + b)² = a² + 2ab + b². (a + b)(a − b) = a² − b².
Wörter: (x + 4)²: kurz für (x + 4) · (x + 4); Mittelglied: das Glied in der Mitte, z. B. 8x
Schritt 1: Die Fläche besteht aus x², zwei Streifen mit je 4x und 16.
Schritt 2: Also (x + 4)² = x² + 8x + 16. 8x ist das Mittelglied.
Schritt 3: Genauso: (x − 3)² = x² − 6x + 9. [Tabelle: · / x / −3; x / x² / −3x; −3 / −3x / +9]
Schritt 4: (x + 6)(x − 6) = x² − 36: Das Mittelglied fällt weg. [Tabelle: · / x / −6; x / x² / −6x; +6 / +6x / −36]
Typischer Fehler: (x + 4)² ist nicht x² + 16: Die zwei Streifen fehlen. Mit x = 1: (1 + 4)² = 25, aber 1 + 16 = 17.

### Lernkarte 9: „Gleichungen mit Klammerprodukten“
Einstieg: Ein quadratisches Beet wird an jeder Seite um 3 m länger und ist dann 51 m² größer. Wie lang war die Seite? In der Gleichung stehen Klammern mit Quadrat. Nach dem Ausmultiplizieren fällt x² weg.
Regel: Erst beide Seiten ausmultiplizieren (binomische Formeln), dann zusammenfassen. Hebt sich x² auf, bleibt eine lineare Gleichung.
Wörter: 
Schritt 1: (x + 3)² = x² + 51. Links: x² + 6x + 9 = x² + 51.
Schritt 2: x² auf beiden Seiten abziehen: 6x + 9 = 51, also 6x = 42 und x = 7.
Typischer Fehler: (x + 3)² ist nicht x² + 9. Es fehlt das Doppelte Produkt 2 · 3 · x = 6x.

## Aufgabe VT4-061
Eine Lösung ist eine Zahl für x, die die Gleichung wahr macht. Wie viele Lösungen hat die Gleichung (x + 3)² − (x − 3)² = 12x + 5?
A) Genau eine Lösung, nämlich x = 5, denn 12x steht danach nicht mehr da.
B) Jede Zahl ist eine Lösung, denn auf beiden Seiten steht 12x.
C) Es gibt keine Lösung, denn nach dem Ausmultiplizieren bleibt 0 = 5.
D) Genau eine Lösung, nämlich x = 0, denn x² bleibt nicht übrig.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-062
Ein Kind löst (x + 2)² = x² + 20.
Zeile 1: Links ausmultiplizieren: (x + 2)² = x² + 4.
Zeile 2: Also x² + 4 = x² + 20.
Zeile 3: x² abziehen: 4 = 20.
Zeile 4: Das stimmt nicht, also gibt es keine Lösung.
In welcher Zeile steckt der erste Fehler, und wie groß ist x richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: x = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT4-063
Ein Quadrat mit der Seitenlänge x m wird an jeder Seite um 2 m länger. Die neue Fläche ist 36 m² größer als die alte. Welche Gleichung passt?
A) (x + 2)² = 36
B) (x + 2)² = x² + 36
C) x² + 2² = x² + 36
D) (x + 2) · 2 = x² + 36
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-064
Ein quadratischer Teppich hat die Seitenlänge x m. Wird er auf jeder Seite um 2 m kürzer, ist seine Fläche 28 m² kleiner. Wie groß ist x?
Antwortformat: eine Zahl

## Aufgabe VT4-065
Für welche Zahl c hat die Gleichung (x + 3)² = x² + c die Lösung x = 4?
Antwortformat: eine Zahl
