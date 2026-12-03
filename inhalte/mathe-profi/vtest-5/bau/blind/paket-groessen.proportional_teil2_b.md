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


## Lernkarten bis „graph“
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
### Lernkarte „Zuordnungen im Graphen lesen“
Einstieg: Eine Badewanne wird gefüllt. Zu jeder Minute gehört eine Füllhöhe des Wassers. Zeichnest du diese Paare als Punkte in ein Koordinatensystem und verbindest sie, entsteht der Graph der Zuordnung.
Regel: Ein Paar (Zeit | Höhe) ist ein Punkt: erst nach rechts, dann nach oben. Zum Ablesen: vom x-Wert senkrecht zum Graphen, dann waagrecht zur y-Achse.
Wörter: Graph: die Linie im Koordinatensystem, die zeigt, welcher y-Wert zu welchem x-Wert gehört; x-Achse: die waagrechte Achse, hier die Zeit; y-Achse: die senkrechte Achse, hier die Höhe des Wassers; Füllgraph: ein Graph, der zeigt, wie hoch eine Flüssigkeit in einem Gefäß nach einer gewissen Zeit steht
Schritt 1: Die Tabelle: nach 2 Minuten 8 cm, nach 4 Minuten 16 cm, nach 6 Minuten 24 cm. [Tabelle: Zeit in min / 2 / 4 / 6; Höhe in cm / 8 / 16 / 24]
Schritt 2: Jedes Paar ist ein Punkt (x | y): erst die Zeit nach rechts, dann die Höhe nach oben. Zum Beispiel (2 | 8). [Punkte: (2|8), (4|16), (6|24) | Koordinatensystem: x-Achse Zeit in min von 0 bis 7, y-Achse Höhe in cm von 0 bis 28, Striche alle 1 (x) und alle 4 (y) | Strecke von (0|0) nach (6|24)]
Schritt 3: Ablesen für 5 Minuten: Gehe bei 5 auf der x-Achse senkrecht nach oben bis zum Graphen und dann waagrecht zur y-Achse. Dort steht 20 cm.
Schritt 4: Ist der Graph ein Stück waagrecht, ändert sich die Höhe dort nicht: Der Hahn ist zu. Ein steilerer Graph heißt: In derselben Zeit steigt das Wasser um mehr. Bei einem Gefäß und gleichmäßigem Zulauf heißt das: Steigt das Wasser schnell, ist das Gefäß dort schmal; steigt es langsamer, ist es dort breiter.
Typischer Fehler: Die Achsen vertauschen: Für 5 Minuten und 20 cm ist der Punkt (5 | 20), nicht (20 | 5). In diesen Graphen steht die Zeit immer auf der x-Achse.

## Aufgabe VT5-106
Ein Gefäß wird mit gleichmäßig laufendem Wasser gefüllt. Der Graph zeigt, wie hoch das Wasser nach einer gewissen Zeit steht. Wie sieht das Gefäß aus?
[Koordinatensystem: x-Achse Zeit in min von 0 bis 10, y-Achse Höhe in cm von 0 bis 20, Striche alle 1 (x) und alle 4 (y) | Strecke von (0|0) nach (3|12) | Strecke von (3|12) nach (9|18)]
A) Unten breit und oben schmal, denn wo das Wasser schnell steigt, ist das Gefäß weit.
B) Unten schmal und oben breit, denn erst steigt das Wasser schnell, dann langsam.
C) Das Wasser steigt oben gar nicht mehr, denn der Graph wird nach 3 Minuten flacher.
D) Überall gleich breit, denn der Graph besteht aus Strecken ohne Lücke.
Antwort: ein Buchstabe

## Aufgabe VT5-107
Der Graph zeigt, wie hoch das Wasser in einer Wanne steht. Ein Kind liest ab, wie hoch das Wasser nach 5 Minuten steht.
Zeile 1: Gehe bei 5 auf der x-Achse senkrecht nach oben bis zum Graphen.
Zeile 2: Von dort geht man waagrecht zur y-Achse.
Zeile 3: Dort liest man 5 cm ab.
Zeile 4: Nach 5 Minuten steht das Wasser 5 cm hoch.
In welcher Zeile steckt der erste Fehler, und wie hoch steht das Wasser richtig?
[Koordinatensystem: x-Achse Zeit in min von 0 bis 7, y-Achse Höhe in cm von 0 bis 28, Striche alle 1 (x) und alle 4 (y) | Strecke von (0|0) nach (6|24)]
Felder zum Ausfüllen: Fehler in Zeile □, das Wasser steht □ cm hoch  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-108
Ein Tank wird gleichmäßig gefüllt. Der Graph zeigt, wie viele Liter nach einer gewissen Zeit im Tank sind. Nach wie vielen Minuten sind 20 Liter im Tank?
[Koordinatensystem: x-Achse Zeit in min von 0 bis 7, y-Achse Liter von 0 bis 35, Striche alle 1 (x) und alle 5 (y) | Strecke von (0|0) nach (6|30)]
Antwort: eine Zahl

## Aufgabe VT5-109
Ein Gefäß wird gefüllt. Der Graph zeigt die Höhe des Wassers. Was bedeutet das waagrechte Stück von 4 bis 8 Minuten?
[Koordinatensystem: x-Achse Zeit in min von 0 bis 11, y-Achse Höhe in cm von 0 bis 20, Striche alle 1 (x) und alle 4 (y) | Strecke von (0|0) nach (4|12) | Strecke von (4|12) nach (8|12) | Strecke von (8|12) nach (10|18)]
A) Das Wasser steigt am schnellsten, denn der Graph liegt dort hoch.
B) Das Gefäß ist leer, denn der Graph läuft dort nicht nach oben.
C) Der Hahn ist zu, denn die Höhe bleibt gleich, die Zeit läuft.
D) Das Gefäß ist dort sehr breit, denn der Graph ist flach geworden.
Antwort: ein Buchstabe

## Aufgabe VT5-110
Die Tabelle zeigt, wie hoch das Wasser nach einer gewissen Zeit steht. Ein Kind zeichnet daraus Punkte (Zeit | Höhe). Wie heißt der Punkt für 4 Minuten? Und wie hoch steht das Wasser nach 7 Minuten, wenn es gleichmäßig weitersteigt?
[Tabelle: Zeit in min / 2 / 4 / 6; Höhe in cm / 10 / 20 / 30]
Felder zum Ausfüllen: Punkt für 4 Minuten: (□ | □), nach 7 Minuten: □ cm  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Lernkarten bis „faktor“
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
### Lernkarte „Zuordnungen im Graphen lesen“
Einstieg: Eine Badewanne wird gefüllt. Zu jeder Minute gehört eine Füllhöhe des Wassers. Zeichnest du diese Paare als Punkte in ein Koordinatensystem und verbindest sie, entsteht der Graph der Zuordnung.
Regel: Ein Paar (Zeit | Höhe) ist ein Punkt: erst nach rechts, dann nach oben. Zum Ablesen: vom x-Wert senkrecht zum Graphen, dann waagrecht zur y-Achse.
Wörter: Graph: die Linie im Koordinatensystem, die zeigt, welcher y-Wert zu welchem x-Wert gehört; x-Achse: die waagrechte Achse, hier die Zeit; y-Achse: die senkrechte Achse, hier die Höhe des Wassers; Füllgraph: ein Graph, der zeigt, wie hoch eine Flüssigkeit in einem Gefäß nach einer gewissen Zeit steht
Schritt 1: Die Tabelle: nach 2 Minuten 8 cm, nach 4 Minuten 16 cm, nach 6 Minuten 24 cm. [Tabelle: Zeit in min / 2 / 4 / 6; Höhe in cm / 8 / 16 / 24]
Schritt 2: Jedes Paar ist ein Punkt (x | y): erst die Zeit nach rechts, dann die Höhe nach oben. Zum Beispiel (2 | 8). [Punkte: (2|8), (4|16), (6|24) | Koordinatensystem: x-Achse Zeit in min von 0 bis 7, y-Achse Höhe in cm von 0 bis 28, Striche alle 1 (x) und alle 4 (y) | Strecke von (0|0) nach (6|24)]
Schritt 3: Ablesen für 5 Minuten: Gehe bei 5 auf der x-Achse senkrecht nach oben bis zum Graphen und dann waagrecht zur y-Achse. Dort steht 20 cm.
Schritt 4: Ist der Graph ein Stück waagrecht, ändert sich die Höhe dort nicht: Der Hahn ist zu. Ein steilerer Graph heißt: In derselben Zeit steigt das Wasser um mehr. Bei einem Gefäß und gleichmäßigem Zulauf heißt das: Steigt das Wasser schnell, ist das Gefäß dort schmal; steigt es langsamer, ist es dort breiter.
Typischer Fehler: Die Achsen vertauschen: Für 5 Minuten und 20 cm ist der Punkt (5 | 20), nicht (20 | 5). In diesen Graphen steht die Zeit immer auf der x-Achse.
### Lernkarte „Faktor und Ursprungshalbgerade“
Einstieg: Ein Kilogramm Äpfel kostet 3 €. Zwei Kilogramm kosten 6 €, fünf Kilogramm 15 €. Der Preis für 1 kg ist immer derselbe. Diese feste Zahl heißt Proportionalitätsfaktor.
Regel: Proportional heißt: Preis : Menge ergibt immer denselben Faktor. Der Graph ist eine Halbgerade, die im Ursprung (0 | 0) beginnt.
Wörter: Proportionalitätsfaktor: die feste Zahl, mit der man die Menge malnimmt, um den Preis zu bekommen; quotientengleich: bei jedem Paar kommt beim Teilen Preis : Menge dieselbe Zahl heraus; Ursprung: der Punkt (0 | 0) im Koordinatensystem; Halbgerade: eine Gerade, die an einem Punkt beginnt und nur in eine Richtung weitergeht
Schritt 1: Die Tabelle: 2 kg kosten 6 €, 5 kg kosten 15 €, 8 kg kosten 24 €. Rechne bei jedem Paar Preis : Menge. [Tabelle: Menge in kg / 2 / 5 / 8; Preis in € / 6 / 15 / 24]
Schritt 2: 6 : 2 = 3, 15 : 5 = 3, 24 : 8 = 3. Immer 3: Die Tabelle ist quotientengleich, der Faktor ist 3. [Tabelle: Menge in kg / 2 / 5 / 8; Preis in € / 6 / 15 / 24; Preis : Menge / 3 / 3 / 3]
Schritt 3: Mit dem Faktor rechnest du jeden Preis: Preis = 3 € · Menge. Für 7 kg: 3 · 7 = 21 €.
Schritt 4: Zeichnest du die Punkte und den Ursprung (0 | 0), liegen alle auf einer Halbgeraden, die im Ursprung beginnt: der Ursprungshalbgerade. [Punkte: (2|6), (5|15), (8|24) | Koordinatensystem: x-Achse Menge von 0 bis 9, y-Achse Preis von 0 bis 28, Striche alle 1 (x) und alle 4 (y) | Strecke von (0|0) nach (8|24)]
Typischer Fehler: Eine Gerade, die nicht im Ursprung beginnt, gehört nicht zu einer proportionalen Zuordnung. Beim Taxi mit 4 € Grundgebühr und 2 € je km liegt der Punkt (0 | 4), nicht (0 | 0). Preis : km ist nicht immer gleich.

## Aufgabe VT5-101
Die Zuordnung Menge → Preis ist proportional. Der Faktor ist 4. Im Koordinatensystem sind drei Graphen gezeichnet. Welcher Graph gehört zu dieser Zuordnung?
[Koordinatensystem: x-Achse Menge in kg von 0 bis 6, y-Achse Preis in € von 0 bis 24, Striche alle 1 (x) und alle 4 (y) | Gerade A von (0|0) nach (5|20) | Gerade B von (0|2) nach (5|22) | Gerade C von (0|0) nach (5|15)]
A) Graph A, denn er beginnt im Ursprung, und bei 5 kg steht dort 20 €.
B) Graph B, denn er steigt auch um 4 € je kg, also ist der Faktor 4.
C) Graph C, denn er beginnt im Ursprung und ist die flachste Gerade.
D) Keiner, denn bei einer proportionalen Zuordnung müssen alle Graphen gleich steil sein.
Antwort: ein Buchstabe

## Aufgabe VT5-102
3 kg Äpfel kosten 12 €. Ein Kind soll den Preis für 7 kg mit dem Faktor berechnen.
Zeile 1: Der Faktor ist Preis : Menge = 12 : 3 = 4.
Zeile 2: Es gilt Preis = 4 · Menge.
Zeile 3: Für 7 kg rechnet man 4 + 7 = 11.
Zeile 4: 7 kg kosten 11 €.
In welcher Zeile steckt der erste Fehler, und wie viel Euro kosten 7 kg richtig?
Felder zum Ausfüllen: Fehler in Zeile □, 7 kg kosten □ €  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-103
Ein Taxi kostet 4 € Grundpreis und dazu 2 € je km. Der Graph zeigt den Preis. Ina sagt: „Der Graph ist eine Gerade, also ist die Zuordnung proportional.“ Was stimmt?
[Koordinatensystem: x-Achse Strecke in km von 0 bis 7, y-Achse Preis in € von 0 bis 20, Striche alle 1 (x) und alle 4 (y) | Gerade von (0|4) nach (6|16)]
A) Richtig, denn jede Gerade zeigt, dass der Faktor immer derselbe ist.
B) Falsch, denn der Graph müsste krumm sein, damit der Preis immer stärker steigt.
C) Richtig, denn der Graph steigt, und mehr Kilometer kosten mehr Geld.
D) Falsch, denn bei einer proportionalen Zuordnung beginnt die Gerade im Ursprung.
Antwort: ein Buchstabe

## Aufgabe VT5-104
Die Zuordnung Menge → Preis ist proportional. Welchen Faktor hat sie? Und wie viel Euro kosten 10 kg?
[Tabelle: Menge in kg / 2 / 4 / 6 / 10; Preis in € / ? / 20 / 30 / ?]
Felder zum Ausfüllen: Faktor: □ € je kg, 10 kg kosten □ €  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-105
Beim Obsthändler ist der Preis proportional zur Menge: 4 kg kosten 24 €. Morgen ist der Faktor 1 € größer. Wie viel Euro mehr kosten dann 5 kg als heute?
Antwort: eine Zahl
