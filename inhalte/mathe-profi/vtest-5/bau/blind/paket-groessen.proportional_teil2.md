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
A) Äpfel: 0 kg kosten 0 €, 2 kg kosten 5 €, 4 kg kosten 10 €.
B) Kletterhalle: Schon der Eintritt kostet 4 €. 1 Stunde kostet 7 €, 2 Stunden 10 €.
C) Nüsse: 0 kg kosten 0 €, 1 kg kostet 6 €, 2 kg kosten 10 €.
D) Ein Kind ist mit 4 Jahren 100 cm groß und mit 8 Jahren 130 cm.
Antwort: ein Buchstabe

## Aufgabe VT5-037
Ein Kind prüft, ob die Zuordnung Stunden → Preis beim Tretboot proportional ist. Schon das Einsteigen kostet 3 €, jede Stunde kostet dann 2 € dazu.
Zeile 1: 1 Stunde kostet 3 € + 2 € = 5 €.
Zeile 2: 2 Stunden kosten 3 € + 4 € = 7 €.
Zeile 3: 7 € sind nicht das Doppelte von 5 €, also ist die Zuordnung nicht proportional.
Zeile 4: Bei 0 Stunden bezahlt man nichts, also 0 €.
In welcher Zeile steckt der erste Fehler, und wie viele Euro kosten 0 Stunden richtig?
Felder zum Ausfüllen: Fehler in Zeile □, 0 Stunden kosten □ €  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-038
Lena sagt: „1 Stunde kostet 3 €, 2 Stunden kosten 5 € und 3 Stunden 7 €. Es kommen immer 2 € dazu, also ist die Zuordnung Stunden → Preis proportional.“ Was stimmt?
A) Richtig, denn der Preis steigt bei jeder Stunde um denselben Betrag.
B) Falsch, denn 2 Stunden kosten nicht das Doppelte von 1 Stunde: 5 € statt 6 €.
C) Falsch, denn der Preis müsste von Stunde zu Stunde immer stärker steigen.
D) Richtig, denn bei mehr Stunden ist der Preis höher.
Antwort: ein Buchstabe

## Aufgabe VT5-039
Die Zuordnung Menge → Preis ist proportional. In der Tabelle fehlen zwei Preise. Welcher Preis gehört zu 0 kg, und welcher zu 2 kg?
[Tabelle: Menge in kg / 0 / 1 / 2 / 3; Preis in € / ? / 4 / ? / 12]
Felder zum Ausfüllen: Preis bei 0 kg: □ €, Preis bei 2 kg: □ €  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-040
Ein Läufer läuft gleichmäßig, immer gleich schnell. In 2 Minuten läuft er 400 m. Wie viele Meter läuft er in 0 Minuten und in 3 Minuten? Und wie viele Minuten braucht er für 1 200 m?
Felder zum Ausfüllen: 0 Minuten: □ m, 3 Minuten: □ m, 1 200 m: □ Minuten  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Lernkarten bis „vervielfachen“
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

## Aufgabe VT5-041
Die Zuordnung Menge → Preis ist proportional. 4 kg kosten 6 €. Wie viel Euro kosten 6 kg? Und wie viele kg bekommt man für 15 €?
Felder zum Ausfüllen: 6 kg kosten □ €, für 15 € bekommt man □ kg  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-042
Die Zuordnung Menge → Preis ist proportional. 3 Hefte kosten 6 €. Ein Kind berechnet den Preis von 12 Heften.
Zeile 1: Von 3 auf 12 Hefte: 12 − 3 = 9. Die Menge wird mit 9 malgenommen.
Zeile 2: Der Preis wird auch mit 9 malgenommen.
Zeile 3: 6 € · 9 = 54 €.
Zeile 4: 12 Hefte kosten 54 €.
In welcher Zeile steckt der erste Fehler, und wie viel Euro kosten 12 Hefte richtig?
Felder zum Ausfüllen: Fehler in Zeile □, 12 Hefte kosten □ €  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-043
Beim Kiosk kosten 4 Stifte 10 €. Der Preis ist proportional zur Zahl der Stifte. Wie viele Stifte bekommt man für 50 €?
Antwort: eine Zahl

## Aufgabe VT5-044
Die Zuordnung Menge → Preis ist proportional. 5 Brötchen kosten 2 €. Ben rechnet: „10 Brötchen sind 5 mehr, also kosten sie 5 € mehr: 7 €.“ Warum stimmt das nicht?
A) Weil die 5 weiteren Brötchen auch nur 2 € kosten: Der Preis verdoppelt sich auf 4 €.
B) Weil die Menge verdoppelt wird, muss man 2 € mit 5 malnehmen: Es sind 10 €.
C) Weil der Preis bei größerer Menge sinkt: 10 Brötchen kosten weniger als 2 €.
D) Weil Brötchen und Euro verschiedene Dinge sind, kann man hier den Preis nicht ausrechnen, auch nicht mit Malnehmen.
Antwort: ein Buchstabe

## Aufgabe VT5-045
Ein Zug fährt gleichmäßig. In 20 Minuten fährt er 30 km. Wie viele km fährt er in 1 Stunde? Wie viele Minuten braucht er für 15 km?
Felder zum Ausfüllen: In 1 Stunde: □ km, für 15 km: □ Minuten  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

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

## Aufgabe VT5-046
In der Tabelle fehlt der Preis für 6 kg. Kann man ihn so wählen, dass die Zuordnung proportional ist?
[Tabelle: Menge in kg / 3 / 6 / 9; Preis in € / 12 / ? / 30]
A) Ja, mit 24 €, denn 6 kg sind das Doppelte von 3 kg, also 12 € · 2 = 24 €.
B) Ja, mit 21 €, denn 21 € liegt genau in der Mitte zwischen 12 € und 30 €.
C) Nein, denn 12 € : 3 und 30 € : 9 sind verschieden, egal was in der Mitte steht.
D) Das kann man nicht sagen, denn in der Tabelle fehlt ja der Preis für 6 kg.
Antwort: ein Buchstabe

## Aufgabe VT5-047
Ein Kind prüft die Tabelle mit Preis : Menge.
Zeile 1: 6 € : 2 = 3 €.
Zeile 2: 20 € : 5 = 4 €.
Zeile 3: 24 € : 8 = 3 €.
Zeile 4: Zweimal kommt 3 € heraus, also ist die Zuordnung proportional.
In welcher Zeile steckt der erste Fehler, und wie viel Euro müssten 5 kg kosten, damit die Zuordnung proportional ist?
[Tabelle: Menge in kg / 2 / 5 / 8; Preis in € / 6 / 20 / 24]
Felder zum Ausfüllen: Fehler in Zeile □, 5 kg müssten □ € kosten  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-048
Die Tabelle zeigt die Preise eines Händlers. Bei 8 kg gibt es Rabatt. Ohne Rabatt würde 1 kg so viel kosten wie bei 2 kg und 5 kg. Wie viel Euro spart man bei 8 kg?
[Tabelle: Menge in kg / 2 / 5 / 8; Preis in € / 6 / 15 / 20]
Antwort: eine Zahl

## Aufgabe VT5-049
Händler A verlangt: 5 kg 10 €, 10 kg 20 €, 15 kg 30 €. Händler B verlangt: 5 kg 10 €, 10 kg 19 €, 15 kg 27 €. Bei wem gibt es einen Rabatt?
A) Nur bei A, denn dort kostet 1 kg ab 10 kg weniger.
B) Bei beiden, denn bei beiden ist 1 kg ab 10 kg billiger als bei 5 kg.
C) Bei keinem, denn bei beiden kostet 1 kg bei 5 kg gleich viel, und nur das zählt.
D) Nur bei B, denn 19 € : 10 und 27 € : 15 sind weniger als 2 €.
Antwort: ein Buchstabe

## Aufgabe VT5-050
In einer proportionalen Tabelle gehört zur Menge 6 der Preis 18 €. Welcher Preis gehört zur Menge 4? Zu welcher Menge gehört der Preis 30 €?
Felder zum Ausfüllen: Menge 4: □ €, Preis 30 €: Menge □  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder
