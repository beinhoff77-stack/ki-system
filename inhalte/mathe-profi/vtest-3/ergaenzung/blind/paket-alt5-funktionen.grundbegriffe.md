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
Ein Taxi kostet t(x) = 2x + 3 Euro bei x Kilometern. Anna zahlt 21 €. Ben fährt doppelt so weit wie Anna. Wie viele Kilometer ist Anna gefahren, und wie viel Euro zahlt Ben?
Felder zum Ausfüllen: Anna: □ km, Ben zahlt □ €  (Hinweis: Je Feld eine ganze Zahl.)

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

## Aufgabe VT3-079
Der Graph einer Funktion f ist eine Gerade, die erst ab x = 1 gezeichnet ist; links davon geht sie gleichmäßig (linear) weiter. Welchen Funktionswert hat f an der Stelle x = 0?
[Bild in der Aufgabe, hier als Text beschrieben]
Koordinatensystem, x von 0 bis 8, y von -8 bis 8; gezeichnet sind:
- Graph f, eine zusammenhängende Linie von x = 1 bis x = 7; sie geht durch (1 | 5); (2 | 3); (3 | 1); (4 | -1); (5 | -3); (6 | -5); (7 | -7) (die Gitterlinien liegen bei ganzen Zahlen)
Antwort: eine Zahl

## Aufgabe VT3-081
Die Graphen von f und g sind Geraden, die nur für x von 0 bis 3 gezeichnet sind; rechts davon gehen sie gleichmäßig (linear) weiter. Wie groß ist der Unterschied f(10) − g(10)?
[Bild in der Aufgabe, hier als Text beschrieben]
Koordinatensystem, x von 0 bis 4, y von -4 bis 8; gezeichnet sind:
- Graph f, eine zusammenhängende Linie von x = 0 bis x = 3; sie geht durch (0 | 1); (1 | 3); (2 | 5); (3 | 7) (die Gitterlinien liegen bei ganzen Zahlen)
- Graph g, eine zusammenhängende Linie von x = 0 bis x = 3; sie geht durch (0 | -3); (1 | -1); (2 | 1); (3 | 3) (die Gitterlinien liegen bei ganzen Zahlen)
Antwort: eine Zahl
