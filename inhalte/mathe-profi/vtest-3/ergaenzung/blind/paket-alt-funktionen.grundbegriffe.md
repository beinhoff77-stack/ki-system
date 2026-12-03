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
Eine Funktion ordnet jedem der 28 Kinder einer Klasse seinen Geburtsmonat zu (als Zahl von 1 bis 12). Welche Aussage über die Wertemenge W stimmt?
A) W hat genau 28 Elemente, denn jedes der Kinder hat einen Funktionswert.
B) W hat genau 12 Elemente, denn jede der Zahlen 1 bis 12 kommt als Monat vor.
C) W hat höchstens 12 Elemente, denn es gibt nur zwölf mögliche Monatszahlen.
D) W hat mindestens 12 Elemente, denn das Jahr hat zwölf Monate.

## Aufgabe VT3-065
Eine Funktion f hat die Definitionsmenge D = {1; 2; 3; 4; 5}. Welche Aussage über ihre Wertemenge W stimmt auf jeden Fall?
A) W hat höchstens 5 Elemente, denn jede Zahl aus D liefert genau einen Funktionswert.
B) W hat genau 5 Elemente, denn jede Zahl aus D liefert einen eigenen Funktionswert.
C) W hat mindestens 6 Elemente, denn zu jeder Zahl aus D kommt noch ein weiterer Funktionswert dazu.
D) W hat höchstens 3 Elemente, denn bei fünf Zahlen wiederholen sich die Funktionswerte immer.

## Aufgabe VT3-066
Die Funktion f(x) = x² hat die Wertemenge W = {1; 4}. Welche der folgenden Mengen kann ihre Definitionsmenge D sein?
A) D = {1; 4}
B) D = {−1; 2}
C) D = {1; 2; 3}
D) D = {2; 3}

## Aufgabe VT3-067
Tom bestimmt die Wertemenge von f(x) = x² − 4 mit D = {−2; −1; 0; 1; 2}.
Zeile 1: Er berechnet f(−2) = 0, f(−1) = −3, f(0) = −4, f(1) = −3 und f(2) = 0.
Zeile 2: Er schreibt die Funktionswerte der Reihe nach auf: 0; −3; −4; −3; 0.
Zeile 3: Also hat W fünf Elemente.
Zeile 4: Er sagt: W hat genauso viele Elemente wie D. In welcher Zeile steckt der erste Fehler, und wie viele Elemente hat W richtig?
Felder zum Ausfüllen: Fehler in Zeile □, W hat richtig □ Elemente  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-068
Welche der folgenden Zuordnungen, die von den Kindern einer Klasse ausgehen, ist KEINE Funktion?
A) Jedem Kind wird sein Geburtstag (Tag und Monat) zugeordnet.
B) Jedem Kind wird die Nummer seines Sitzplatzes zugeordnet.
C) Jedem Kind wird die Zahl der Buchstaben seines Vornamens zugeordnet.
D) Jedem Kind wird eines seiner Geschwister zugeordnet.

## Aufgabe VT3-069
Gegeben ist f(x) = 4/(2x − 6) + 1/x mit möglichst großer Definitionsmenge D ⊂ ℚ. Für welche zwei Zahlen ist f nicht definiert? Gib die kleinere zuerst an.
Felder zum Ausfüllen: Nicht definiert für x = □ und x = □  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-070
Für f(x) = x − 2 sei die Definitionsmenge D = {2; 4; 6; 8; 10}. Wie viele Zahlen gehören sowohl zur Definitionsmenge D als auch zur Wertemenge W?
Antwort: eine Zahl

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
Für f(x) = x² − 6x gilt f(4) = −8. Es gibt noch eine zweite Stelle, an der f den Wert −8 hat. Wie heißt sie?
Antwort: eine Zahl

## Aufgabe VT3-072
Für f(x) = 2x − 6 (D = ℚ) gilt f(a) = 8 und f(b) = −2. Um wie viel ist a größer als b? Du kannst a und b dafür einzeln bestimmen, es geht aber auch kürzer.
Antwort: eine Zahl

## Aufgabe VT3-073
Jan kennt für f(x) = 3x + 6 den Wert f(4) = 18 und sucht die Stelle x mit f(x) = 36.
Zeile 1: Es ist f(4) = 3 · 4 + 6 = 18.
Zeile 2: Der gesuchte Funktionswert 36 ist doppelt so groß wie 18.
Zeile 3: Also ist auch die gesuchte Stelle doppelt so groß wie 4, das ist x = 8.
Zeile 4: Die Stelle zu f(x) = 36 ist x = 8. In welcher Zeile steckt der erste Fehler, und wie lautet die Stelle richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: x = □  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-074
Ein Wasserbecken enthält anfangs 8 Liter und wird gleichmäßig gefüllt, 2 Liter in jeder Minute: V(t) = 8 + 2 · t (t in Minuten). Nach wie vielen Minuten sind 30 Liter darin? Welcher Ansatz führt zur Lösung?
A) Man berechnet V(30) = 8 + 2 · 30 und liest das Ergebnis ab.
B) Man rechnet 30 : 2 und addiert dann noch die 8 dazu.
C) Man löst die Gleichung 8 + 2 · t = 30 nach t.
D) Man löst die Gleichung 8 + 2 + t = 30.

## Aufgabe VT3-075
Für f(x) = 20 : (x − 1) mit D = ℚ \ {1} gilt f(a) = 4 und f(b) = −5. Bestimme a und b.
Felder zum Ausfüllen: a = □, b = □  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-076
Für f(x) = −2x² mit D = ℚ soll die Gleichung f(x) = 8 gelöst werden. Welche Aussage stimmt?
A) x = 2 ist die Lösung, denn 2² = 4 und 2 · 4 = 8.
B) Es gibt zwei Lösungen, x = −2 und x = 2, denn −2 und 2 haben dasselbe Quadrat.
C) x = −4 ist die Lösung, denn 8 : (−2) = −4.
D) Es gibt keine Lösung, denn −2x² ist nie positiv.

## Aufgabe VT3-077
Ein Parkplatz kostet 5 € Grundgebühr plus 1,20 € pro Stunde (die Zeit wird minutengenau abgerechnet), höchstens aber 17 € am Tag. Nach wie vielen Stunden wird der Höchstpreis zum ersten Mal erreicht?
Antwort: eine Zahl (Einheit h)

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
Die Gerade g geht durch den Punkt P(2 | 5). Welche zusätzliche Angabe reicht NICHT aus, um den Funktionsterm von g eindeutig festzulegen?
A) g geht auch durch den Ursprung, denn mit P und O(0 | 0) kennt man zwei Punkte der Geraden.
B) g geht auch durch Q(2 | 9), denn P und Q haben dieselbe x-Koordinate und liegen übereinander.
C) g hat die Steigung −3, denn zu einem Punkt und der Steigung gibt es genau eine Gerade.
D) g schneidet die y-Achse bei 1, denn mit P und dem Achsenabschnitt kennt man zwei Punkte der Geraden.

## Aufgabe VT3-079
Eine lineare Funktion hat die Wertetabelle: x = 1, 3, 5, 7 und y = 5, 1, −3, −7. Welchen Funktionswert hat sie an der Stelle x = 0?
Antwort: eine Zahl

## Aufgabe VT3-080
Zeile 1: Die Gerade geht durch P(0 | 4) und Q(2 | 0).
Zeile 2: Die Steigung ist m = (0 − 4) : (2 − 0) = −2.
Zeile 3: Der Achsenabschnitt t ist 2.
Zeile 4: Also gilt f(x) = −2x + 2. In welcher Zeile steckt der erste Fehler, und wie groß ist der Achsenabschnitt richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: t = □  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-081
Gegeben sind f(x) = 2x + 1 und g(x) = 2x − 3 (D = ℚ). Welche Aussage über die beiden Graphen stimmt?
A) Die Graphen sind parallel und verschieden, denn sie haben die Steigung 2, aber die Achsenabschnitte 1 und −3.
B) Die Graphen schneiden sich in genau einem Punkt, denn beide Terme enthalten 2x.
C) Die Graphen fallen zusammen, denn beide haben die Steigung 2 und gehen durch dieselben Punkte.
D) Die Graphen schneiden sich auf der y-Achse, denn beide Terme enthalten die Zahl 2.

## Aufgabe VT3-082
Eine Funktion hat die Wertetabelle x = 0, 1, 2, 3 und y = 1, 3, 9, 27. Welche Aussage stimmt?
A) Der Graph ist eine Gerade, denn y wird mit wachsendem x immer größer.
B) Der Graph ist keine Gerade, denn y wächst bei gleichen x-Schritten um 2, um 6, um 18.
C) Der Graph ist die Gerade y = 2x + 1, denn die Punkte (0 | 1) und (1 | 3) liegen darauf.
D) Der Graph ist eine Gerade, denn alle y-Werte sind positiv.

## Aufgabe VT3-083
Welche Aussage über die Schnittpunkte des Graphen von f(x) = 2x − 4 mit den Koordinatenachsen stimmt?
A) Der Graph schneidet die y-Achse bei −4 und die x-Achse bei 2, denn f(0) = −4 und 2x − 4 = 0 ergibt x = 2.
B) Der Graph schneidet die y-Achse bei 2 und die x-Achse bei −4, denn die Zahlen des Terms gehören in dieser Reihenfolge zu den Achsen.
C) Der Graph schneidet beide Achsen bei −4, denn der Achsenabschnitt gilt für die x-Achse genauso.
D) Der Graph schneidet die y-Achse bei 4 und die x-Achse bei 2, denn beim Ablesen ändert man das Vorzeichen.

## Aufgabe VT3-084
Jonas sagt: „Der Graph von f(x) = −3x + 1 verläuft von links unten nach rechts oben, weil die 3 groß ist.“ Welche Aussage stimmt?
A) Jonas hat recht, denn je größer die Zahl vor x ist, desto steiler steigt der Graph.
B) Jonas hat recht, denn die +1 am Ende verschiebt den Graphen nach oben, also steigt er.
C) Jonas hat nicht recht, denn die Steigung −3 ist negativ: Der Graph fällt von links nach rechts.
D) Jonas hat nicht recht, denn der Graph fällt nur flach, weil −3 kleiner als 0 ist.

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
Der Graph von f(x) = b · x² − 5 geht durch den Punkt P(2 | 7). Welchen Funktionswert hat f an der Stelle −3?
Antwort: eine Zahl

## Aufgabe VT3-086
Liegt der Punkt P(4 | −5) auf dem Graphen von f(x) = 3 − 2x? Welche Antwort mit Begründung stimmt?
A) Nein, denn für x = −5 ergibt sich f(−5) = 3 + 10 = 13 und nicht 4.
B) Nein, denn 3 − 2 · 1 = 1 ergibt eine Zahl, die nicht −5 ist.
C) Ja, denn die Koordinaten 4 und −5 sind verschieden, das gilt immer.
D) Ja, denn setzt man 4 ein, ergibt sich 3 − 8 und damit −5, das passt zu P.

## Aufgabe VT3-087
Lena prüft, ob P(3 | 5) auf dem Graphen von f(x) = x² − 1 liegt.
Zeile 1: Sie setzt x = 3 ein.
Zeile 2: Gesucht ist f(3) = 3² − 1.
Zeile 3: Sie rechnet 3² = 6, also f(3) = 6 − 1 = 5.
Zeile 4: Wegen 5 = 5 liegt P auf dem Graphen. In welcher Zeile steckt der erste Fehler, und wie groß ist f(3) richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: f(3) = □  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-088
Der Punkt P(a | b) liegt auf dem Graphen von f(x) = 2x + 1 (D = ℚ). Welche Aussage stimmt für jeden solchen Punkt?
A) Ist die Zahl b ganz, so ist auch die Zahl a ganz.
B) Ist die Zahl a ganz, so ist auch die Zahl b ganz.
C) Ist die Zahl a negativ, so ist auch die Zahl b negativ.
D) Ist die Zahl a positiv, so ist die Zahl b kleiner als a.

## Aufgabe VT3-089
Der Punkt S(4 | c) liegt auf dem Graphen von f(x) = 3x − 2 und auch auf dem Graphen von g(x) = 2x + a. Wie groß ist a?
Antwort: eine Zahl

## Aufgabe VT3-090
Für welche Funktionen der Form f(x) = a · x (D = ℚ, a eine feste Zahl) liegt der Punkt P(0 | 0) auf dem Graphen?
A) Nur für a = 0, denn sonst ist der Funktionswert an der Stelle 0 nicht gleich 0.
B) Nur für positive a, denn negative Zahlen verschieben den Graphen nach unten und er geht dann nicht durch P(0 | 0).
C) Für jede Zahl a, denn a · 0 ist immer 0, also liegt der Punkt P(0 | 0) auf dem Graphen.
D) Für keine Zahl a, denn die Zahl 0 gehört nicht zur Definitionsmenge.

## Aufgabe VT3-091
Eine Leiter kostet beim Ausleihen K(x) = 12 + 5x Euro (x Tage). Der Punkt P(7 | 47) liegt auf dem Graphen von K. Was bedeutet das?
A) Wer die Leiter 47 Tage ausleiht, zahlt 7 Euro, denn die Reihenfolge der Koordinaten ist beliebig.
B) Wer die Leiter 7 Tage ausleiht, zahlt 47 Euro, denn die erste Koordinate sind die Tage, die zweite der Preis.
C) Die Leiter kostet 7 Euro Grundgebühr und 47 Euro je Tag, denn die Zahlen von P stehen im Term.
D) Nach 7 Tagen sind 47 Euro Grundgebühr bezahlt, denn P zeigt den Preis ohne die Tagesgebühr.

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
Eine Jahreskarte im Schwimmbad kostet 60 €, danach kostet jeder Besuch 1,50 €. Ohne Karte kostet jeder Besuch 4 €. Ab wie vielen Besuchen im Jahr ist man mit der Jahreskarte echt günstiger?
Antwort: eine Zahl (Einheit Besuche)

## Aufgabe VT3-093
Ein Taxi kostet K(x) = 3 + 2x Euro für x Kilometer. Eine Fahrt über 8 km wird mit einer Fahrt über 4 km verglichen. Welche Aussage stimmt?
A) Die Fahrt über 8 km kostet doppelt so viel, denn 8 km sind doppelt so viele Kilometer wie 4 km.
B) Die Fahrt über 8 km kostet genau 4 € mehr, denn die zusätzlichen 4 km kosten je 1 €.
C) Die Fahrt über 8 km kostet weniger als das Doppelte, denn die Grundgebühr zahlt man nur einmal.
D) Die Fahrt über 8 km kostet mehr als das Doppelte, denn die Grundgebühr fällt zweimal an.

## Aufgabe VT3-094
Zeile 1: Ein Handytarif kostet 8 € Grundgebühr und 0,10 € je SMS.
Zeile 2: Die Kosten für x SMS sind K(x) = 8 · x + 0,10.
Zeile 3: Für 50 SMS gilt K(50) = 8 · 50 + 0,10 = 400,10 €.
Zeile 4: Das ist ein teurer Tarif. In welcher Zeile steckt der erste Fehler, und wie viel Euro kosten 50 SMS richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ €  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-095
Aus Streichhölzern werden Quadrate in einer Reihe gelegt. Das erste Quadrat braucht 4 Hölzer, jedes weitere Quadrat braucht 3 weitere Hölzer. Mia behauptet: „Für n Quadrate braucht man 4n Hölzer.“ Welche Antwort stimmt?
A) Mia hat recht, denn jedes Quadrat hat vier Hölzer, also braucht man 4n Hölzer.
B) Mia hat nicht recht, denn für 2 Quadrate braucht man 7 Hölzer und 4n ergäbe 8; richtig ist 3n + 1.
C) Mia hat nicht recht, denn für 2 Quadrate braucht man 6 Hölzer; richtig wäre der Term 3n.
D) Mia hat nicht recht, denn der richtige Term lautet 4 + 3n, weil das erste Quadrat vier Hölzer hat.

## Aufgabe VT3-096
Ein Zug fährt gleichmäßig mit 90 km je Stunde. Die zurückgelegte Strecke nach t Stunden ist s(t) = 90t (in km). Wie lautet der Term, wenn t in Minuten gemessen wird?
A) s(t) = 90t, denn die Geschwindigkeit ändert sich nicht, wenn man die Zeiteinheit wechselt.
B) s(t) = 5 400t, denn eine Stunde hat 60 Minuten und 90 · 60 = 5 400.
C) s(t) = 60t, denn eine Stunde hat 60 Minuten und die Zahl der Minuten gehört in den Term.
D) s(t) = 1,5t, denn in einer Minute legt der Zug 90 : 60 ergibt 1,5 km zurück.

## Aufgabe VT3-097
Welcher der folgenden Zusammenhänge lässt sich durch eine lineare Funktion beschreiben?
A) Der Preis von Äpfeln in Abhängigkeit von der Menge bei 2 Euro je Kilogramm, denn jedes weitere Kilogramm kostet gleich viel.
B) Die Fläche eines Quadrats in Abhängigkeit von seiner Seitenlänge, denn mit der Seite wächst auch die Fläche.
C) Die Höhe eines hochgeworfenen Balls in Abhängigkeit von der Zeit, denn die Zeit läuft gleichmäßig weiter.
D) Die Körpergröße eines Kindes in Abhängigkeit vom Alter, denn Kinder wachsen jedes Jahr.

## Aufgabe VT3-098
Ein Fass enthält am Anfang 120 Liter Wasser. Es läuft gleichmäßig aus, und zwar 15 Liter pro Stunde. Welcher Term gibt den Inhalt I(t) nach t Stunden an, und für welche Zeiten ist er sinnvoll?
A) I(t) = 120 − 15t, sinnvoll für 0 ≤ t ≤ 15
B) I(t) = 15 − 120t, sinnvoll für 0 ≤ t ≤ 8
C) I(t) = 120 − 15t, sinnvoll für 0 ≤ t ≤ 8
D) I(t) = 120 + 15t, sinnvoll für 0 ≤ t ≤ 8
