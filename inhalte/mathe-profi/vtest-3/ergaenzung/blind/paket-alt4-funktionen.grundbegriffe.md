# Blindlösung funktionen.grundbegriffe (Klasse 8)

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


## Lernkarten bis „mengen“
Ziel des Themas: Funktionen als eindeutige Zuordnungen erkennen; mit Funktionsterm, Wertetabelle und Graph arbeiten; Definitions- und Wertemenge sowie Nullstellen bestimmen.
Merke: Funktion: Jedem x genau ein y. | f(a) berechnen: a einsetzen. f(x) = b lösen: x gesucht. | Nullstelle: f(x) = 0. P(a | b) liegt auf dem Graphen, wenn f(a) = b.
### Lernkarte „Ist die Zuordnung eine Funktion?“
Einstieg: Am Getränkeautomaten gibt Taste 1 immer Cola, Taste 2 immer Wasser und Taste 3 auch Cola. Dieselbe Taste liefert immer dasselbe Getränk. So eine verlässliche Zuordnung heißt Funktion.
Regel: Bei einer Funktion hat jede Eingabe genau eine Ausgabe. Kommt eine Eingabe mit zwei verschiedenen Ausgaben vor, ist es keine.
Wörter: Funktion: zu jeder Eingabe gehört genau eine Ausgabe; Eingabe: was man hineingibt – beim Automaten die Taste, in Mathe x; Ausgabe: was herauskommt – beim Automaten das Getränk, in Mathe y
Schritt 1: Oben stehen die Eingaben 1, 2 und 3 – jede nur einmal.
Schritt 2: Die Ausgabe 5 steht zweimal. Das ist erlaubt, wie zwei Tasten für Cola.
Schritt 3: Keine Eingabe hat zwei Ausgaben. Also ist es eine Funktion.
Typischer Fehler: Gehören zur Eingabe 2 die Ausgaben 4 und 6, ist es keine Funktion. Das wäre eine Taste, die mal Cola und mal Wasser gibt.
### Lernkarte „Definitionsmenge und Wertemenge“
Einstieg: Der Automat hat nur die Tasten 0, 1 und 3. Nur diese Zahlen darfst du hineingeben. Alles Erlaubte heißt Definitionsmenge, alles, was herauskommt, Wertemenge.
Regel: Die Definitionsmenge ist alles, was man einsetzen darf. Die Wertemenge ist alles, was herauskommt. Teilen durch 0 ist nie erlaubt.
Wörter: Definitionsmenge D: alle Zahlen, die man einsetzen darf (alle Tasten); Wertemenge W: alle Zahlen, die herauskommen (alle Getränke); {0; 1; 3}: Mengenklammer: genau die Zahlen 0, 1 und 3
Schritt 1: Die Vorschrift ist 2x + 1, die Definitionsmenge D = {0; 1; 3}.
Schritt 2: Taste 0 ergibt 2 · 0 + 1 = 1. [Tabelle: 2x + 1 / 1 / ? / ?]
Schritt 3: Taste 1 ergibt 3, Taste 3 ergibt 2 · 3 + 1 = 7. [Tabelle: 2x + 1 / 1 / 3 / 7]
Schritt 4: Heraus kommen 1, 3 und 7, die Wertemenge W: W = {1; 3; 7}.
Typischer Fehler: Bei 1/(x − 2) ist die 2 verboten, nicht die −2. Mit x = 2 stünde unten eine 0, und durch 0 kann man nicht teilen.

## Aufgabe VT3-064
Die Funktion f(x) = x² hat die Wertemenge W = {1; 4; 9}. In der Definitionsmenge D stehen nur ganze Zahlen. Wie viele Zahlen kann D höchstens enthalten?
Antwort: eine Zahl

## Aufgabe VT3-065
Eine Funktion f hat die Definitionsmenge D = {1; 2; 3; 4; 5}. Welche Aussage über ihre Wertemenge W stimmt auf jeden Fall?
A) W hat genau 5 verschiedene Werte, denn jede Zahl aus D liefert eine eigene Ausgabe.
B) W hat 6 oder mehr verschiedene Werte, denn zu jeder Zahl aus D kommt noch eine weitere Ausgabe dazu.
C) W hat 5 oder weniger verschiedene Werte, denn jede Zahl aus D liefert genau eine Ausgabe.
D) W hat 3 oder weniger verschiedene Werte, denn bei fünf Zahlen wiederholen sich die Ausgaben immer.

## Aufgabe VT3-067
Tom bestimmt die Wertemenge von f(x) = x² − 4 mit D = {−2; −1; 0; 1; 2}. Die Schritte stehen in der Tabelle. In welcher Zeile steckt der erste Fehler, und wie viele verschiedene Werte hat W richtig?
[Tabelle in der Aufgabe]
Zeile | Das Kind schreibt
1 | f(−2) = 0, f(−1) = −3, f(0) = −4, f(1) = −3, f(2) = 0.
2 | Die Werte der Reihe nach: 0; −3; −4; −3; 0.
3 | Die fünf Werte sind alle verschieden, W hat fünf Zahlen.
4 | W hat genauso viele Werte wie D.
Felder zum Ausfüllen: Fehler in Zeile □, W hat richtig □ verschiedene Werte  (Hinweis: Je Feld eine ganze Zahl.)

## Lernkarten bis „stelle“
Ziel des Themas: Funktionen als eindeutige Zuordnungen erkennen; mit Funktionsterm, Wertetabelle und Graph arbeiten; Definitions- und Wertemenge sowie Nullstellen bestimmen.
Merke: Funktion: Jedem x genau ein y. | f(a) berechnen: a einsetzen. f(x) = b lösen: x gesucht. | Nullstelle: f(x) = 0. P(a | b) liegt auf dem Graphen, wenn f(a) = b.
### Lernkarte „Ist die Zuordnung eine Funktion?“
Einstieg: Am Getränkeautomaten gibt Taste 1 immer Cola, Taste 2 immer Wasser und Taste 3 auch Cola. Dieselbe Taste liefert immer dasselbe Getränk. So eine verlässliche Zuordnung heißt Funktion.
Regel: Bei einer Funktion hat jede Eingabe genau eine Ausgabe. Kommt eine Eingabe mit zwei verschiedenen Ausgaben vor, ist es keine.
Wörter: Funktion: zu jeder Eingabe gehört genau eine Ausgabe; Eingabe: was man hineingibt – beim Automaten die Taste, in Mathe x; Ausgabe: was herauskommt – beim Automaten das Getränk, in Mathe y
Schritt 1: Oben stehen die Eingaben 1, 2 und 3 – jede nur einmal.
Schritt 2: Die Ausgabe 5 steht zweimal. Das ist erlaubt, wie zwei Tasten für Cola.
Schritt 3: Keine Eingabe hat zwei Ausgaben. Also ist es eine Funktion.
Typischer Fehler: Gehören zur Eingabe 2 die Ausgaben 4 und 6, ist es keine Funktion. Das wäre eine Taste, die mal Cola und mal Wasser gibt.
### Lernkarte „Definitionsmenge und Wertemenge“
Einstieg: Der Automat hat nur die Tasten 0, 1 und 3. Nur diese Zahlen darfst du hineingeben. Alles Erlaubte heißt Definitionsmenge, alles, was herauskommt, Wertemenge.
Regel: Die Definitionsmenge ist alles, was man einsetzen darf. Die Wertemenge ist alles, was herauskommt. Teilen durch 0 ist nie erlaubt.
Wörter: Definitionsmenge D: alle Zahlen, die man einsetzen darf (alle Tasten); Wertemenge W: alle Zahlen, die herauskommen (alle Getränke); {0; 1; 3}: Mengenklammer: genau die Zahlen 0, 1 und 3
Schritt 1: Die Vorschrift ist 2x + 1, die Definitionsmenge D = {0; 1; 3}.
Schritt 2: Taste 0 ergibt 2 · 0 + 1 = 1. [Tabelle: 2x + 1 / 1 / ? / ?]
Schritt 3: Taste 1 ergibt 3, Taste 3 ergibt 2 · 3 + 1 = 7. [Tabelle: 2x + 1 / 1 / 3 / 7]
Schritt 4: Heraus kommen 1, 3 und 7, die Wertemenge W: W = {1; 3; 7}.
Typischer Fehler: Bei 1/(x − 2) ist die 2 verboten, nicht die −2. Mit x = 2 stünde unten eine 0, und durch 0 kann man nicht teilen.
### Lernkarte „Funktionswerte berechnen“
Einstieg: Ein Taxi kostet 3 € Grundpreis und 2 € pro Kilometer. Die Rechenvorschrift ist wie eine Maschine: Kilometer hinein, Preis heraus. Was herauskommt, heißt Funktionswert.
Regel: Für t(5) ersetzt du jedes x durch 5. Negative Zahlen setzt du dabei in Klammern: (−2)² = 4.
Wörter: t(x): gelesen „t von x“: der Preis für x Kilometer; t(5): der Preis für 5 Kilometer; Funktionswert: das Ergebnis der Maschine, also der y-Wert
Schritt 1: Die Taxi-Maschine heißt t(x) = 2x + 3. Gesucht ist t(5).
Schritt 2: Überall, wo x steht, eine 5 einsetzen: t(5) = 2 · 5 + 3. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 3: Ausrechnen: 10 + 3 = 13. Also t(5) = 13, die Fahrt kostet 13 €. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: t(5) ist nicht (2 + 3) · 5 = 25. Die 3 € Grundpreis zahlst du nur einmal, nicht für jeden Kilometer.
### Lernkarte „Zu einem y-Wert das x finden“
Einstieg: Diesmal kennst du den Preis: Die Taxifahrt hat 15 € gekostet. Wie viele Kilometer waren das? Du kennst das Ergebnis und suchst die Eingabe, die Stelle.
Regel: Ist das Ergebnis gegeben, löst du f(x) = Ergebnis nach x auf. Das Ergebnis selbst setzt du nicht für x ein.
Wörter: Stelle: die Eingabe x, die zu einem Ergebnis gehört; t(x) = 15: die Frage: Für welches x kommt 15 heraus?; Gleichung: zwei Seiten, die gleich groß sein sollen
Schritt 1: Die Frage t(x) = 15 wird zur Gleichung: 2x + 3 = 15. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 2: Auf beiden Seiten 3 abziehen: 2x = 12.
Schritt 3: Beide Seiten durch 2 teilen: x = 6. Die Fahrt war 6 km lang. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: Nicht die 15 für x einsetzen! t(15) wäre der Preis für 15 km, also 33 €. Die 15 ist hier das Ergebnis.

## Aufgabe VT3-071
Ein Taxi kostet t(x) = 2x + 3 Euro bei x Kilometern. Anna zahlt 21 €. Ben fährt 4 km weiter als Anna. Wie viel Euro zahlt Ben?
Antwort: eine Zahl (Einheit €)

## Aufgabe VT3-073
Jan kennt für f(x) = 3x + 6 den Wert f(4) = 18 und sucht x mit f(x) = 36. Die Schritte stehen in der Tabelle. In welcher Zeile steckt der erste Fehler, und wie lautet die Stelle richtig?
[Tabelle in der Aufgabe]
Zeile | Das Kind schreibt
1 | f(4) = 3 · 4 + 6 = 18.
2 | Es ist 36 = 2 · 18.
3 | Doppelter Wert, also doppelte Stelle: x = 2 · 4 = 8.
4 | Die Stelle zu f(x) = 36 ist x = 8.
Felder zum Ausfüllen: Fehler in Zeile □, richtig: x = □  (Hinweis: Je Feld eine ganze Zahl.)

## Lernkarten bis „graph_lesen“
Ziel des Themas: Funktionen als eindeutige Zuordnungen erkennen; mit Funktionsterm, Wertetabelle und Graph arbeiten; Definitions- und Wertemenge sowie Nullstellen bestimmen.
Merke: Funktion: Jedem x genau ein y. | f(a) berechnen: a einsetzen. f(x) = b lösen: x gesucht. | Nullstelle: f(x) = 0. P(a | b) liegt auf dem Graphen, wenn f(a) = b.
### Lernkarte „Ist die Zuordnung eine Funktion?“
Einstieg: Am Getränkeautomaten gibt Taste 1 immer Cola, Taste 2 immer Wasser und Taste 3 auch Cola. Dieselbe Taste liefert immer dasselbe Getränk. So eine verlässliche Zuordnung heißt Funktion.
Regel: Bei einer Funktion hat jede Eingabe genau eine Ausgabe. Kommt eine Eingabe mit zwei verschiedenen Ausgaben vor, ist es keine.
Wörter: Funktion: zu jeder Eingabe gehört genau eine Ausgabe; Eingabe: was man hineingibt – beim Automaten die Taste, in Mathe x; Ausgabe: was herauskommt – beim Automaten das Getränk, in Mathe y
Schritt 1: Oben stehen die Eingaben 1, 2 und 3 – jede nur einmal.
Schritt 2: Die Ausgabe 5 steht zweimal. Das ist erlaubt, wie zwei Tasten für Cola.
Schritt 3: Keine Eingabe hat zwei Ausgaben. Also ist es eine Funktion.
Typischer Fehler: Gehören zur Eingabe 2 die Ausgaben 4 und 6, ist es keine Funktion. Das wäre eine Taste, die mal Cola und mal Wasser gibt.
### Lernkarte „Definitionsmenge und Wertemenge“
Einstieg: Der Automat hat nur die Tasten 0, 1 und 3. Nur diese Zahlen darfst du hineingeben. Alles Erlaubte heißt Definitionsmenge, alles, was herauskommt, Wertemenge.
Regel: Die Definitionsmenge ist alles, was man einsetzen darf. Die Wertemenge ist alles, was herauskommt. Teilen durch 0 ist nie erlaubt.
Wörter: Definitionsmenge D: alle Zahlen, die man einsetzen darf (alle Tasten); Wertemenge W: alle Zahlen, die herauskommen (alle Getränke); {0; 1; 3}: Mengenklammer: genau die Zahlen 0, 1 und 3
Schritt 1: Die Vorschrift ist 2x + 1, die Definitionsmenge D = {0; 1; 3}.
Schritt 2: Taste 0 ergibt 2 · 0 + 1 = 1. [Tabelle: 2x + 1 / 1 / ? / ?]
Schritt 3: Taste 1 ergibt 3, Taste 3 ergibt 2 · 3 + 1 = 7. [Tabelle: 2x + 1 / 1 / 3 / 7]
Schritt 4: Heraus kommen 1, 3 und 7, die Wertemenge W: W = {1; 3; 7}.
Typischer Fehler: Bei 1/(x − 2) ist die 2 verboten, nicht die −2. Mit x = 2 stünde unten eine 0, und durch 0 kann man nicht teilen.
### Lernkarte „Funktionswerte berechnen“
Einstieg: Ein Taxi kostet 3 € Grundpreis und 2 € pro Kilometer. Die Rechenvorschrift ist wie eine Maschine: Kilometer hinein, Preis heraus. Was herauskommt, heißt Funktionswert.
Regel: Für t(5) ersetzt du jedes x durch 5. Negative Zahlen setzt du dabei in Klammern: (−2)² = 4.
Wörter: t(x): gelesen „t von x“: der Preis für x Kilometer; t(5): der Preis für 5 Kilometer; Funktionswert: das Ergebnis der Maschine, also der y-Wert
Schritt 1: Die Taxi-Maschine heißt t(x) = 2x + 3. Gesucht ist t(5).
Schritt 2: Überall, wo x steht, eine 5 einsetzen: t(5) = 2 · 5 + 3. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 3: Ausrechnen: 10 + 3 = 13. Also t(5) = 13, die Fahrt kostet 13 €. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: t(5) ist nicht (2 + 3) · 5 = 25. Die 3 € Grundpreis zahlst du nur einmal, nicht für jeden Kilometer.
### Lernkarte „Zu einem y-Wert das x finden“
Einstieg: Diesmal kennst du den Preis: Die Taxifahrt hat 15 € gekostet. Wie viele Kilometer waren das? Du kennst das Ergebnis und suchst die Eingabe, die Stelle.
Regel: Ist das Ergebnis gegeben, löst du f(x) = Ergebnis nach x auf. Das Ergebnis selbst setzt du nicht für x ein.
Wörter: Stelle: die Eingabe x, die zu einem Ergebnis gehört; t(x) = 15: die Frage: Für welches x kommt 15 heraus?; Gleichung: zwei Seiten, die gleich groß sein sollen
Schritt 1: Die Frage t(x) = 15 wird zur Gleichung: 2x + 3 = 15. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 2: Auf beiden Seiten 3 abziehen: 2x = 12.
Schritt 3: Beide Seiten durch 2 teilen: x = 6. Die Fahrt war 6 km lang. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: Nicht die 15 für x einsetzen! t(15) wäre der Preis für 15 km, also 33 €. Die 15 ist hier das Ergebnis.
### Lernkarte „Wertetabellen lesen und ergänzen“
Einstieg: Der Taxifahrer hat eine Preisliste: oben die Kilometer, darunter der Preis. So siehst du viele Werte auf einen Blick. So eine Liste heißt Wertetabelle.
Regel: In der Wertetabelle steht oben x, darunter f(x). Fehlende Werte rechnest du mit dem Term aus. Ein gesuchter Term muss zu allen Spalten passen.
Wörter: Wertetabelle: oben die Eingaben x, darunter die Ergebnisse f(x); Term: die Rechenvorschrift, hier 2x + 3
Schritt 1: Bei 3 km fehlt der Preis. Der Term ist 2x + 3.
Schritt 2: Setze 3 ein: 2 · 3 + 3 = 9. [Tabelle: Preis (€) / 5 / 7 / 9 / 11]
Schritt 3: Kontrolle: Pro Kilometer kommen immer 2 € dazu. 5, 7, 9, 11 passt.
Typischer Fehler: Ein Term muss zu allen Spalten passen. 4x + 1 passt bei 1 km, aber bei 2 km gäbe es 9 € statt 7 €.
### Lernkarte „Werte am Graphen ablesen“
Einstieg: Ein Ball wird hochgeworfen. Das Bild zeigt, wie hoch er nach jeder Sekunde ist: unten die Zeit, links die Höhe. So ein Bild einer Funktion heißt Graph.
Regel: Ablesen: senkrecht zur Kurve, dann waagrecht zur Achse. Zu einem y-Wert kann es mehrere x-Werte geben.
Wörter: Graph: die Linie, die alle Paare (x | y) einer Funktion zeigt; x-Achse: die waagrechte Achse, hier die Zeit in Sekunden; y-Achse: die senkrechte Achse, hier die Höhe in Metern
Schritt 1: Wie hoch ist der Ball nach 1 Sekunde? Suche die 1 auf der x-Achse. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 2: Senkrecht hoch zur Kurve, dann waagrecht zur y-Achse: f(1) = 3. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 3: Rückwärts: Wann ist er 3 m hoch? Die waagrechte Linie trifft zweimal. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 4: Also nach 1 s und nach 3 s – einmal steigend, einmal fallend.
Typischer Fehler: Bei „Wann ist er 3 m hoch?“ nur 1 s angeben. Auf dem Weg nach unten ist der Ball noch einmal 3 m hoch: nach 3 s.

## Aufgabe VT3-078
Der Graph einer Funktion f ist gezeichnet. Für wie viele der sieben Stellen x = 0, 1, 2, 3, 4, 5, 6 ist f(x) kleiner als f(1)?
[Bild in der Aufgabe, hier als Text beschrieben]
Koordinatensystem, x von 0 bis 6, y von 0 bis 10; gezeichnet sind:
- Graph f, eine zusammenhängende Linie von x = 0 bis x = 6; sie geht durch (0 | 9); (1 | 4); (2 | 1); (3 | 0); (4 | 1); (5 | 4); (6 | 9) (die Gitterlinien liegen bei ganzen Zahlen)
Antwort: eine Zahl

## Aufgabe VT3-079
Der Graph einer Funktion f ist eine Gerade, die erst ab x = 1 gezeichnet ist. Welchen Funktionswert hat f an der Stelle x = 0?
[Bild in der Aufgabe, hier als Text beschrieben]
Koordinatensystem, x von 0 bis 8, y von -8 bis 8; gezeichnet sind:
- Graph f, eine zusammenhängende Linie von x = 1 bis x = 7; sie geht durch (1 | 5); (2 | 3); (3 | 1); (4 | -1); (5 | -3); (6 | -5); (7 | -7) (die Gitterlinien liegen bei ganzen Zahlen)
Antwort: eine Zahl

## Aufgabe VT3-081
Die Graphen von f und g sind Geraden, die nur für x von 0 bis 3 gezeichnet sind. Wie groß ist der Unterschied f(10) − g(10)?
[Bild in der Aufgabe, hier als Text beschrieben]
Koordinatensystem, x von 0 bis 4, y von -4 bis 8; gezeichnet sind:
- Graph f, eine zusammenhängende Linie von x = 0 bis x = 3; sie geht durch (0 | 1); (1 | 3); (2 | 5); (3 | 7) (die Gitterlinien liegen bei ganzen Zahlen)
- Graph g, eine zusammenhängende Linie von x = 0 bis x = 3; sie geht durch (0 | -3); (1 | -1); (2 | 1); (3 | 3) (die Gitterlinien liegen bei ganzen Zahlen)
Antwort: eine Zahl

## Lernkarten bis „punkt_graph“
Ziel des Themas: Funktionen als eindeutige Zuordnungen erkennen; mit Funktionsterm, Wertetabelle und Graph arbeiten; Definitions- und Wertemenge sowie Nullstellen bestimmen.
Merke: Funktion: Jedem x genau ein y. | f(a) berechnen: a einsetzen. f(x) = b lösen: x gesucht. | Nullstelle: f(x) = 0. P(a | b) liegt auf dem Graphen, wenn f(a) = b.
### Lernkarte „Ist die Zuordnung eine Funktion?“
Einstieg: Am Getränkeautomaten gibt Taste 1 immer Cola, Taste 2 immer Wasser und Taste 3 auch Cola. Dieselbe Taste liefert immer dasselbe Getränk. So eine verlässliche Zuordnung heißt Funktion.
Regel: Bei einer Funktion hat jede Eingabe genau eine Ausgabe. Kommt eine Eingabe mit zwei verschiedenen Ausgaben vor, ist es keine.
Wörter: Funktion: zu jeder Eingabe gehört genau eine Ausgabe; Eingabe: was man hineingibt – beim Automaten die Taste, in Mathe x; Ausgabe: was herauskommt – beim Automaten das Getränk, in Mathe y
Schritt 1: Oben stehen die Eingaben 1, 2 und 3 – jede nur einmal.
Schritt 2: Die Ausgabe 5 steht zweimal. Das ist erlaubt, wie zwei Tasten für Cola.
Schritt 3: Keine Eingabe hat zwei Ausgaben. Also ist es eine Funktion.
Typischer Fehler: Gehören zur Eingabe 2 die Ausgaben 4 und 6, ist es keine Funktion. Das wäre eine Taste, die mal Cola und mal Wasser gibt.
### Lernkarte „Definitionsmenge und Wertemenge“
Einstieg: Der Automat hat nur die Tasten 0, 1 und 3. Nur diese Zahlen darfst du hineingeben. Alles Erlaubte heißt Definitionsmenge, alles, was herauskommt, Wertemenge.
Regel: Die Definitionsmenge ist alles, was man einsetzen darf. Die Wertemenge ist alles, was herauskommt. Teilen durch 0 ist nie erlaubt.
Wörter: Definitionsmenge D: alle Zahlen, die man einsetzen darf (alle Tasten); Wertemenge W: alle Zahlen, die herauskommen (alle Getränke); {0; 1; 3}: Mengenklammer: genau die Zahlen 0, 1 und 3
Schritt 1: Die Vorschrift ist 2x + 1, die Definitionsmenge D = {0; 1; 3}.
Schritt 2: Taste 0 ergibt 2 · 0 + 1 = 1. [Tabelle: 2x + 1 / 1 / ? / ?]
Schritt 3: Taste 1 ergibt 3, Taste 3 ergibt 2 · 3 + 1 = 7. [Tabelle: 2x + 1 / 1 / 3 / 7]
Schritt 4: Heraus kommen 1, 3 und 7, die Wertemenge W: W = {1; 3; 7}.
Typischer Fehler: Bei 1/(x − 2) ist die 2 verboten, nicht die −2. Mit x = 2 stünde unten eine 0, und durch 0 kann man nicht teilen.
### Lernkarte „Funktionswerte berechnen“
Einstieg: Ein Taxi kostet 3 € Grundpreis und 2 € pro Kilometer. Die Rechenvorschrift ist wie eine Maschine: Kilometer hinein, Preis heraus. Was herauskommt, heißt Funktionswert.
Regel: Für t(5) ersetzt du jedes x durch 5. Negative Zahlen setzt du dabei in Klammern: (−2)² = 4.
Wörter: t(x): gelesen „t von x“: der Preis für x Kilometer; t(5): der Preis für 5 Kilometer; Funktionswert: das Ergebnis der Maschine, also der y-Wert
Schritt 1: Die Taxi-Maschine heißt t(x) = 2x + 3. Gesucht ist t(5).
Schritt 2: Überall, wo x steht, eine 5 einsetzen: t(5) = 2 · 5 + 3. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 3: Ausrechnen: 10 + 3 = 13. Also t(5) = 13, die Fahrt kostet 13 €. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: t(5) ist nicht (2 + 3) · 5 = 25. Die 3 € Grundpreis zahlst du nur einmal, nicht für jeden Kilometer.
### Lernkarte „Zu einem y-Wert das x finden“
Einstieg: Diesmal kennst du den Preis: Die Taxifahrt hat 15 € gekostet. Wie viele Kilometer waren das? Du kennst das Ergebnis und suchst die Eingabe, die Stelle.
Regel: Ist das Ergebnis gegeben, löst du f(x) = Ergebnis nach x auf. Das Ergebnis selbst setzt du nicht für x ein.
Wörter: Stelle: die Eingabe x, die zu einem Ergebnis gehört; t(x) = 15: die Frage: Für welches x kommt 15 heraus?; Gleichung: zwei Seiten, die gleich groß sein sollen
Schritt 1: Die Frage t(x) = 15 wird zur Gleichung: 2x + 3 = 15. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 2: Auf beiden Seiten 3 abziehen: 2x = 12.
Schritt 3: Beide Seiten durch 2 teilen: x = 6. Die Fahrt war 6 km lang. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: Nicht die 15 für x einsetzen! t(15) wäre der Preis für 15 km, also 33 €. Die 15 ist hier das Ergebnis.
### Lernkarte „Wertetabellen lesen und ergänzen“
Einstieg: Der Taxifahrer hat eine Preisliste: oben die Kilometer, darunter der Preis. So siehst du viele Werte auf einen Blick. So eine Liste heißt Wertetabelle.
Regel: In der Wertetabelle steht oben x, darunter f(x). Fehlende Werte rechnest du mit dem Term aus. Ein gesuchter Term muss zu allen Spalten passen.
Wörter: Wertetabelle: oben die Eingaben x, darunter die Ergebnisse f(x); Term: die Rechenvorschrift, hier 2x + 3
Schritt 1: Bei 3 km fehlt der Preis. Der Term ist 2x + 3.
Schritt 2: Setze 3 ein: 2 · 3 + 3 = 9. [Tabelle: Preis (€) / 5 / 7 / 9 / 11]
Schritt 3: Kontrolle: Pro Kilometer kommen immer 2 € dazu. 5, 7, 9, 11 passt.
Typischer Fehler: Ein Term muss zu allen Spalten passen. 4x + 1 passt bei 1 km, aber bei 2 km gäbe es 9 € statt 7 €.
### Lernkarte „Werte am Graphen ablesen“
Einstieg: Ein Ball wird hochgeworfen. Das Bild zeigt, wie hoch er nach jeder Sekunde ist: unten die Zeit, links die Höhe. So ein Bild einer Funktion heißt Graph.
Regel: Ablesen: senkrecht zur Kurve, dann waagrecht zur Achse. Zu einem y-Wert kann es mehrere x-Werte geben.
Wörter: Graph: die Linie, die alle Paare (x | y) einer Funktion zeigt; x-Achse: die waagrechte Achse, hier die Zeit in Sekunden; y-Achse: die senkrechte Achse, hier die Höhe in Metern
Schritt 1: Wie hoch ist der Ball nach 1 Sekunde? Suche die 1 auf der x-Achse. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 2: Senkrecht hoch zur Kurve, dann waagrecht zur y-Achse: f(1) = 3. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 3: Rückwärts: Wann ist er 3 m hoch? Die waagrechte Linie trifft zweimal. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 4: Also nach 1 s und nach 3 s – einmal steigend, einmal fallend.
Typischer Fehler: Bei „Wann ist er 3 m hoch?“ nur 1 s angeben. Auf dem Weg nach unten ist der Ball noch einmal 3 m hoch: nach 3 s.
### Lernkarte „Nullstellen berechnen“
Einstieg: Du hast 7 € Schulden und zahlst jede Woche 2 € zurück. Nach x Wochen ist dein Kontostand 2x − 7 Euro. Die Stelle, an der er genau 0 ist, heißt Nullstelle.
Regel: Für die Nullstelle setzt du f(x) = 0. Dort schneidet der Graph die x-Achse.
Wörter: Nullstelle: ein x, bei dem 0 herauskommt; Kontostand: wie viel Geld du hast; Schulden sind negativ
Schritt 1: Gesucht ist das x mit f(x) = 0. Also 2x − 7 = 0.
Schritt 2: Auf beiden Seiten 7 dazuzählen: 2x = 7.
Schritt 3: Durch 2 teilen: x = 3,5. Nach 3,5 Wochen bist du schuldenfrei. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 4: Im Bild trifft die Gerade genau dort die x-Achse.
Typischer Fehler: Die Nullstelle ist nicht −7. f(0) = −7 ist dein Start: am Anfang 7 € Schulden. Für die Nullstelle muss f(x) = 0 sein.
### Lernkarte „Liegt der Punkt auf dem Graphen?“
Einstieg: Auf einem Zettel steht: „4 km kosten 11 €.“ Passt das zum Taxi-Tarif? Du musst nicht zeichnen, du kannst es ausrechnen: Liegt der Punkt auf dem Graphen?
Regel: Setze x in den Term ein und vergleiche mit y. Kommt genau y heraus, liegt der Punkt auf dem Graphen.
Wörter: P(4 | 11): Punkt mit x = 4 (erste Zahl) und y = 11 (zweite Zahl); Koordinaten: die beiden Zahlen eines Punktes: erst x, dann y; ≠: „ist nicht gleich“
Schritt 1: Der Zettel als Punkt: P(4 | 11), mit den Koordinaten 4 und 11. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 2: Setze x = 4 in den Tarif ein: 2 · 4 + 3 = 11.
Schritt 3: Es kommt genau 11 heraus. Also liegt P auf dem Graphen.
Schritt 4: Q(4 | 10) passt nicht, denn 11 ≠ 10. Q liegt daneben. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: Bei P(4 | 11) nicht die 11 für x einsetzen. Die erste Zahl ist immer x, hier die Kilometer.

## Aufgabe VT3-085
Der Punkt P(3 | 11) liegt auf dem Graphen von f(x) = 2x + b, der Punkt Q(−2 | 7) auf dem Graphen von g(x) = x² + c. Um wie viel ist f(0) größer als g(0)?
Antwort: eine Zahl

## Aufgabe VT3-087
Lena prüft, ob P(3 | 5) auf dem Graphen von f(x) = x² − 1 liegt. Die Schritte stehen in der Tabelle. In welcher Zeile steckt der erste Fehler, und wie groß ist f(3) richtig?
[Tabelle in der Aufgabe]
Zeile | Das Kind schreibt
1 | Sie setzt x = 3 ein.
2 | Gesucht ist f(3) = 3² − 1.
3 | Sie rechnet 3² = 6, also f(3) = 6 − 1 = 5.
4 | Wegen 5 = 5 liegt P auf dem Graphen.
Felder zum Ausfüllen: Fehler in Zeile □, richtig: f(3) = □  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-089
Tarif A kostet K(x) = 6 + 2x Euro, Tarif B kostet L(x) = 4x Euro bei x GB. Ein Punkt S liegt auf beiden Graphen. Wie viel Euro kosten beide Tarife dort?
Antwort: eine Zahl (Einheit €)

## Lernkarten bis „sachzusammenhang“
Ziel des Themas: Funktionen als eindeutige Zuordnungen erkennen; mit Funktionsterm, Wertetabelle und Graph arbeiten; Definitions- und Wertemenge sowie Nullstellen bestimmen.
Merke: Funktion: Jedem x genau ein y. | f(a) berechnen: a einsetzen. f(x) = b lösen: x gesucht. | Nullstelle: f(x) = 0. P(a | b) liegt auf dem Graphen, wenn f(a) = b.
### Lernkarte „Ist die Zuordnung eine Funktion?“
Einstieg: Am Getränkeautomaten gibt Taste 1 immer Cola, Taste 2 immer Wasser und Taste 3 auch Cola. Dieselbe Taste liefert immer dasselbe Getränk. So eine verlässliche Zuordnung heißt Funktion.
Regel: Bei einer Funktion hat jede Eingabe genau eine Ausgabe. Kommt eine Eingabe mit zwei verschiedenen Ausgaben vor, ist es keine.
Wörter: Funktion: zu jeder Eingabe gehört genau eine Ausgabe; Eingabe: was man hineingibt – beim Automaten die Taste, in Mathe x; Ausgabe: was herauskommt – beim Automaten das Getränk, in Mathe y
Schritt 1: Oben stehen die Eingaben 1, 2 und 3 – jede nur einmal.
Schritt 2: Die Ausgabe 5 steht zweimal. Das ist erlaubt, wie zwei Tasten für Cola.
Schritt 3: Keine Eingabe hat zwei Ausgaben. Also ist es eine Funktion.
Typischer Fehler: Gehören zur Eingabe 2 die Ausgaben 4 und 6, ist es keine Funktion. Das wäre eine Taste, die mal Cola und mal Wasser gibt.
### Lernkarte „Definitionsmenge und Wertemenge“
Einstieg: Der Automat hat nur die Tasten 0, 1 und 3. Nur diese Zahlen darfst du hineingeben. Alles Erlaubte heißt Definitionsmenge, alles, was herauskommt, Wertemenge.
Regel: Die Definitionsmenge ist alles, was man einsetzen darf. Die Wertemenge ist alles, was herauskommt. Teilen durch 0 ist nie erlaubt.
Wörter: Definitionsmenge D: alle Zahlen, die man einsetzen darf (alle Tasten); Wertemenge W: alle Zahlen, die herauskommen (alle Getränke); {0; 1; 3}: Mengenklammer: genau die Zahlen 0, 1 und 3
Schritt 1: Die Vorschrift ist 2x + 1, die Definitionsmenge D = {0; 1; 3}.
Schritt 2: Taste 0 ergibt 2 · 0 + 1 = 1. [Tabelle: 2x + 1 / 1 / ? / ?]
Schritt 3: Taste 1 ergibt 3, Taste 3 ergibt 2 · 3 + 1 = 7. [Tabelle: 2x + 1 / 1 / 3 / 7]
Schritt 4: Heraus kommen 1, 3 und 7, die Wertemenge W: W = {1; 3; 7}.
Typischer Fehler: Bei 1/(x − 2) ist die 2 verboten, nicht die −2. Mit x = 2 stünde unten eine 0, und durch 0 kann man nicht teilen.
### Lernkarte „Funktionswerte berechnen“
Einstieg: Ein Taxi kostet 3 € Grundpreis und 2 € pro Kilometer. Die Rechenvorschrift ist wie eine Maschine: Kilometer hinein, Preis heraus. Was herauskommt, heißt Funktionswert.
Regel: Für t(5) ersetzt du jedes x durch 5. Negative Zahlen setzt du dabei in Klammern: (−2)² = 4.
Wörter: t(x): gelesen „t von x“: der Preis für x Kilometer; t(5): der Preis für 5 Kilometer; Funktionswert: das Ergebnis der Maschine, also der y-Wert
Schritt 1: Die Taxi-Maschine heißt t(x) = 2x + 3. Gesucht ist t(5).
Schritt 2: Überall, wo x steht, eine 5 einsetzen: t(5) = 2 · 5 + 3. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 3: Ausrechnen: 10 + 3 = 13. Also t(5) = 13, die Fahrt kostet 13 €. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: t(5) ist nicht (2 + 3) · 5 = 25. Die 3 € Grundpreis zahlst du nur einmal, nicht für jeden Kilometer.
### Lernkarte „Zu einem y-Wert das x finden“
Einstieg: Diesmal kennst du den Preis: Die Taxifahrt hat 15 € gekostet. Wie viele Kilometer waren das? Du kennst das Ergebnis und suchst die Eingabe, die Stelle.
Regel: Ist das Ergebnis gegeben, löst du f(x) = Ergebnis nach x auf. Das Ergebnis selbst setzt du nicht für x ein.
Wörter: Stelle: die Eingabe x, die zu einem Ergebnis gehört; t(x) = 15: die Frage: Für welches x kommt 15 heraus?; Gleichung: zwei Seiten, die gleich groß sein sollen
Schritt 1: Die Frage t(x) = 15 wird zur Gleichung: 2x + 3 = 15. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 2: Auf beiden Seiten 3 abziehen: 2x = 12.
Schritt 3: Beide Seiten durch 2 teilen: x = 6. Die Fahrt war 6 km lang. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: Nicht die 15 für x einsetzen! t(15) wäre der Preis für 15 km, also 33 €. Die 15 ist hier das Ergebnis.
### Lernkarte „Wertetabellen lesen und ergänzen“
Einstieg: Der Taxifahrer hat eine Preisliste: oben die Kilometer, darunter der Preis. So siehst du viele Werte auf einen Blick. So eine Liste heißt Wertetabelle.
Regel: In der Wertetabelle steht oben x, darunter f(x). Fehlende Werte rechnest du mit dem Term aus. Ein gesuchter Term muss zu allen Spalten passen.
Wörter: Wertetabelle: oben die Eingaben x, darunter die Ergebnisse f(x); Term: die Rechenvorschrift, hier 2x + 3
Schritt 1: Bei 3 km fehlt der Preis. Der Term ist 2x + 3.
Schritt 2: Setze 3 ein: 2 · 3 + 3 = 9. [Tabelle: Preis (€) / 5 / 7 / 9 / 11]
Schritt 3: Kontrolle: Pro Kilometer kommen immer 2 € dazu. 5, 7, 9, 11 passt.
Typischer Fehler: Ein Term muss zu allen Spalten passen. 4x + 1 passt bei 1 km, aber bei 2 km gäbe es 9 € statt 7 €.
### Lernkarte „Werte am Graphen ablesen“
Einstieg: Ein Ball wird hochgeworfen. Das Bild zeigt, wie hoch er nach jeder Sekunde ist: unten die Zeit, links die Höhe. So ein Bild einer Funktion heißt Graph.
Regel: Ablesen: senkrecht zur Kurve, dann waagrecht zur Achse. Zu einem y-Wert kann es mehrere x-Werte geben.
Wörter: Graph: die Linie, die alle Paare (x | y) einer Funktion zeigt; x-Achse: die waagrechte Achse, hier die Zeit in Sekunden; y-Achse: die senkrechte Achse, hier die Höhe in Metern
Schritt 1: Wie hoch ist der Ball nach 1 Sekunde? Suche die 1 auf der x-Achse. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 2: Senkrecht hoch zur Kurve, dann waagrecht zur y-Achse: f(1) = 3. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 3: Rückwärts: Wann ist er 3 m hoch? Die waagrechte Linie trifft zweimal. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 4: Also nach 1 s und nach 3 s – einmal steigend, einmal fallend.
Typischer Fehler: Bei „Wann ist er 3 m hoch?“ nur 1 s angeben. Auf dem Weg nach unten ist der Ball noch einmal 3 m hoch: nach 3 s.
### Lernkarte „Nullstellen berechnen“
Einstieg: Du hast 7 € Schulden und zahlst jede Woche 2 € zurück. Nach x Wochen ist dein Kontostand 2x − 7 Euro. Die Stelle, an der er genau 0 ist, heißt Nullstelle.
Regel: Für die Nullstelle setzt du f(x) = 0. Dort schneidet der Graph die x-Achse.
Wörter: Nullstelle: ein x, bei dem 0 herauskommt; Kontostand: wie viel Geld du hast; Schulden sind negativ
Schritt 1: Gesucht ist das x mit f(x) = 0. Also 2x − 7 = 0.
Schritt 2: Auf beiden Seiten 7 dazuzählen: 2x = 7.
Schritt 3: Durch 2 teilen: x = 3,5. Nach 3,5 Wochen bist du schuldenfrei. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 4: Im Bild trifft die Gerade genau dort die x-Achse.
Typischer Fehler: Die Nullstelle ist nicht −7. f(0) = −7 ist dein Start: am Anfang 7 € Schulden. Für die Nullstelle muss f(x) = 0 sein.
### Lernkarte „Liegt der Punkt auf dem Graphen?“
Einstieg: Auf einem Zettel steht: „4 km kosten 11 €.“ Passt das zum Taxi-Tarif? Du musst nicht zeichnen, du kannst es ausrechnen: Liegt der Punkt auf dem Graphen?
Regel: Setze x in den Term ein und vergleiche mit y. Kommt genau y heraus, liegt der Punkt auf dem Graphen.
Wörter: P(4 | 11): Punkt mit x = 4 (erste Zahl) und y = 11 (zweite Zahl); Koordinaten: die beiden Zahlen eines Punktes: erst x, dann y; ≠: „ist nicht gleich“
Schritt 1: Der Zettel als Punkt: P(4 | 11), mit den Koordinaten 4 und 11. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 2: Setze x = 4 in den Tarif ein: 2 · 4 + 3 = 11.
Schritt 3: Es kommt genau 11 heraus. Also liegt P auf dem Graphen.
Schritt 4: Q(4 | 10) passt nicht, denn 11 ≠ 10. Q liegt daneben. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: Bei P(4 | 11) nicht die 11 für x einsetzen. Die erste Zahl ist immer x, hier die Kilometer.
### Lernkarte „Zusammenhänge aus dem Alltag beschreiben“
Einstieg: Ein Handytarif kostet 5 € Grundgebühr im Monat und 2 € je GB. Der Preis hängt von den GB ab. Das ist ein funktionaler Zusammenhang: Man zeigt ihn als Tabelle, Term oder Graph.
Regel: Erst die feste Größe, dann die Änderung pro Einheit. Tabelle, Term und Graph zeigen denselben Zusammenhang.
Wörter: funktionaler Zusammenhang: eine Größe hängt eindeutig von einer anderen ab, z. B. der Preis von den GB; Grundgebühr: fester Betrag, den man immer zahlt, auch bei 0 GB
Schritt 1: Tabelle: 0 GB kosten 5 €, 1 GB 7 €, 2 GB 9 €. [Tabelle: GB (Eingabe) / 0 / 1 / 2 / 3; Preis in € / 5 / 7 / 9 / 11]
Schritt 2: Je GB kommen 2 € dazu. Term: K(x) = 5 + 2 · x.
Schritt 3: Im Graphen liegen diese Punkte auf einer Linie, Start bei 5 €. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 4: Am Graphen abgelesen: Für 15 € bekommt man 5 GB. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: Die Grundgebühr nicht vergessen: 3 GB kosten 5 € + 3 · 2 € = 11 €, nicht 6 €. Wie eine Rechnung ohne den festen Monatspreis.

## Aufgabe VT3-092
Tarif A kostet 5 € Grundgebühr und 2 € je GB. Tarif B kostet 11 € Grundgebühr und 1 € je GB. Ab wie vielen GB (ganze Zahl) ist Tarif B billiger als Tarif A?
Antwort: eine Zahl (Einheit GB)

## Aufgabe VT3-094
Ein Handytarif kostet 8 € Grundgebühr und 0,10 € je SMS. Tom stellt einen Term auf. Die Schritte stehen in der Tabelle. In welcher Zeile steckt der erste Fehler, und wie viel Euro kosten 50 SMS richtig?
[Tabelle in der Aufgabe]
Zeile | Das Kind schreibt
1 | x ist die Zahl der SMS.
2 | K(x) = 8 · x + 0,10.
3 | K(50) = 8 · 50 + 0,10 = 400,10 €.
4 | Das ist ein teurer Tarif.
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ €  (Hinweis: Je Feld eine ganze Zahl.)
