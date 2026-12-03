# Blindlösung groessen.proportional_teil2 (Klasse 5)

Hinweis: Die Bilder der Lernkarten sind hier als Text wiedergegeben (Tabellen, Äste, Linien); Zeichnungen ohne Text fehlen.
Du bist ein Kind der 5. Klasse und löst Aufgaben nur mit dem, was in den Lernkarten (Erklärungen) und im Aufgabentext steht.
Du hast keine anderen Hilfen. Für JEDE Aufgabe gib an:
1. deine Antwort. FORMAT: Auswahl: ein Buchstabe "A" bis "D". Zahl: eine JSON-Zahl mit Dezimalpunkt (zum Beispiel 4 oder 2.5), ohne Einheit. Felder (□): eine JSON-Liste von Zahlen in der Reihenfolge der Felder, zum Beispiel [3, 9],
2. "unbekannte_woerter": jedes Wort oder Zeichen, das du aus den Lernkarten nicht kennst oder nicht verstehst (Liste; wenn keins: ["keins"]),
3. "zweite_lesart": jede zweite mögliche Lesart des Textes oder der Optionen, bei der eine andere Antwort herauskäme (Text; wenn keine: "keine"),
4. "lesen": "einmal", wenn du die Aufgabe beim ersten Lesen verstanden hast, sonst "zweimal",
5. "unsicher": wenn du dir bei der Antwort unsicher bist: warum (sonst "").
Gib das Ergebnis als JSON-Objekt aus, ein Eintrag je Aufgabe: {"VT5-001": {"antwort": ..., "unbekannte_woerter": [...], "zweite_lesart": "...", "lesen": "einmal", "unsicher": ""}, ...}


## Lernkarten bis „erkennen“
Ziel des Themas: Proportionale Zuordnungen erkennen und mit dem Dreisatz in Sachaufgaben rechnen.
Merke: Proportional: doppelte Menge → doppelter Wert. | Auf beiden Seiten dasselbe: mal oder geteilt, nie plus oder minus. | Dreisatz: wissen → auf 1 schließen → auf das Gesuchte schließen. | Erst prüfen, ob es überhaupt proportional ist.
### Lernkarte „Was heißt proportional?“
Einstieg: Beim Bäcker kostet ein Brötchen 40 ct. Doppelt so viele kosten doppelt so viel, keins kostet nichts. So eine Zuordnung heißt proportional.
Regel: Proportional heißt: doppelte Menge, doppelter Wert. Und zu 0 gehört 0.
Wörter: Zuordnung: zu jeder Menge gehört ein Wert, zum Beispiel zu jeder Anzahl ein Preis; proportional: doppelte Menge → doppelter Wert, halbe Menge → halber Wert
Schritt 1: 2 Brötchen kosten doppelt so viel: 80 ct. [Tabelle: Preis / ? / 40 ct / 80 ct / ?]
Schritt 2: 3 Brötchen kosten dreimal so viel: 120 ct. [Tabelle: Preis / ? / 40 ct / 80 ct / 120 ct]
Schritt 3: 0 Brötchen kosten 0 ct. [Tabelle: Preis / 0 ct / 40 ct / 80 ct / 120 ct]
Schritt 4: Doppelt, dreifach und null passen: Die Zuordnung ist proportional.
Typischer Fehler: Das Taxi ist nicht proportional: Schon das Einsteigen kostet 4 €. 2 km kosten 8 €, nicht das Doppelte von 6 €.

## Aufgabe VT5-036
Welche dieser Zuordnungen ist proportional?
A) Pizzen → Mehl: 0 Pizzen 0 g, 2 Pizzen 500 g, 3 Pizzen 750 g, 5 Pizzen 1 250 g.
B) Karten → Preis: 0 Karten 0 €, 2 Karten 9 €, 4 Karten 18 €, 5 Karten 20 €.
C) Zeit → Wasser: 0 min 5 l, 1 min 8 l, 2 min 11 l, 4 min 17 l.
D) Seitenlänge eines Quadrats → Fläche: 0 cm 0 cm², 1 cm 1 cm², 2 cm 4 cm², 3 cm 9 cm².
Antwort: ein Buchstabe

## Lernkarten bis „pruefen“
Ziel des Themas: Proportionale Zuordnungen erkennen und mit dem Dreisatz in Sachaufgaben rechnen.
Merke: Proportional: doppelte Menge → doppelter Wert. | Auf beiden Seiten dasselbe: mal oder geteilt, nie plus oder minus. | Dreisatz: wissen → auf 1 schließen → auf das Gesuchte schließen. | Erst prüfen, ob es überhaupt proportional ist.
### Lernkarte „Was heißt proportional?“
Einstieg: Beim Bäcker kostet ein Brötchen 40 ct. Doppelt so viele kosten doppelt so viel, keins kostet nichts. So eine Zuordnung heißt proportional.
Regel: Proportional heißt: doppelte Menge, doppelter Wert. Und zu 0 gehört 0.
Wörter: Zuordnung: zu jeder Menge gehört ein Wert, zum Beispiel zu jeder Anzahl ein Preis; proportional: doppelte Menge → doppelter Wert, halbe Menge → halber Wert
Schritt 1: 2 Brötchen kosten doppelt so viel: 80 ct. [Tabelle: Preis / ? / 40 ct / 80 ct / ?]
Schritt 2: 3 Brötchen kosten dreimal so viel: 120 ct. [Tabelle: Preis / ? / 40 ct / 80 ct / 120 ct]
Schritt 3: 0 Brötchen kosten 0 ct. [Tabelle: Preis / 0 ct / 40 ct / 80 ct / 120 ct]
Schritt 4: Doppelt, dreifach und null passen: Die Zuordnung ist proportional.
Typischer Fehler: Das Taxi ist nicht proportional: Schon das Einsteigen kostet 4 €. 2 km kosten 8 €, nicht das Doppelte von 6 €.
### Lernkarte „Verdoppeln, verdreifachen, halbieren“
Einstieg: Auf dem Markt kosten 3 kg Äpfel 6 €. Du brauchst 9 kg für Apfelmus. 9 kg sind dreimal so viel, also kosten sie dreimal so viel.
Regel: Auf beiden Seiten dasselbe tun: Menge mal 3, Preis mal 3. Gerechnet wird mit mal und geteilt.
Wörter: vervielfachen: mit einer Zahl malnehmen; verdreifacht: mal 3 genommen
Schritt 1: Von 3 kg auf 9 kg: 9 : 3 = 3. Die Menge wird verdreifacht. [Tabelle (Kopfzeile): Menge / 3 kg / 9 kg (· 3)]
Schritt 2: Den Preis vervielfachen wir genauso: 6 € · 3 = 18 €. [Tabelle: Preis / 6 € / 18 € (· 3)]
Typischer Fehler: Plus statt mal: 9 kg sind 6 kg mehr als 3 kg. Der Preis wird aber nicht 6 € + 6 € = 12 €.
### Lernkarte „Ist die Tabelle proportional?“
Einstieg: Der Obsthändler hat eine Preisliste für 2 kg, 5 kg und 8 kg. Gibt es irgendwo Rabatt? Du rechnest für jede Spalte den Preis für 1 kg aus.
Regel: Rechne für jede Spalte Preis : Menge. Kommt überall dieselbe Zahl heraus, ist die Tabelle proportional.
Wörter: Rabatt: ein Preisnachlass: Man zahlt weniger; Preis : Menge: der Preis geteilt durch die Menge, also der Preis für 1 kg
Schritt 1: Erste Spalte, Preis : Menge: 6 € : 2 = 3 €. [Tabelle: Preis / 6 € / 15 € / 24 €; Preis : Menge / 3 € / ? / ?]
Schritt 2: 15 € : 5 = 3 € und 24 € : 8 = 3 €. [Tabelle: Preis / 6 € / 15 € / 24 €; Preis : Menge / 3 € / 3 € / 3 €]
Schritt 3: Überall 3 € für 1 kg: Die Tabelle ist proportional.
Typischer Fehler: Nur zwei Spalten prüfen reicht nicht. Ein Rabatt kann in der letzten Spalte stecken: 20 € : 8 = 2,50 €.

## Aufgabe VT5-047
Ein Kind prüft die Tabelle mit Preis : Menge.
Zeile 1: 6 € : 2 = 3 €.
Zeile 2: 20 € : 5 = 4 €.
Zeile 3: 24 € : 8 = 3 €.
Zeile 4: Zweimal kommt 3 € heraus, also ist die Zuordnung proportional.
Die Rechnungen in den Zeilen 1 bis 3 stimmen. In welcher Zeile steht ein falscher Schluss, und wie viel Euro müssten 5 kg kosten, damit die Zuordnung proportional ist?
[Tabelle: Menge in kg / 2 / 5 / 8; Preis in € / 6 / 20 / 24]
Felder zum Ausfüllen: Fehler in Zeile □, 5 kg müssten □ € kosten  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder
