# Blindlösung funktionen.gebrochen (Klasse 8)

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

Ziel des Themas: Funktionen f(x) = a/(x + b) + c untersuchen: Definitionsmenge, Asymptoten, Achsenschnittpunkte, Verschiebungen. Grundlage ist die indirekte Proportionalität (voriger Flug).
Merke: Grundlage: y = k/x (indirekte Proportionalität). | f(x) = a/(x + b) + c: D = ℚ \ {−b}, Asymptoten x = −b und y = c. | x − 3 in der Klammer: 3 nach rechts. + c: c nach oben.

### Lernkarte 1: „Definitionsmenge von a/(x + b) + c“
Einstieg: Eine Pizza für 12 € teilen sich x Freunde, dazu zahlt jeder 2 € für Getränke: 12/x + 2 Euro. So eine Funktion mit x im Nenner heißt gebrochen-rational.
Regel: Setze den Nenner gleich 0 und streiche dieses x. Bei a/(x + b) + c ist das x = −b.
Wörter: gebrochen-rational: eine Funktion mit x im Nenner; D: die Definitionsmenge: alle erlaubten x; ℚ \ {2}: alle Bruchzahlen außer 2
Schritt 1: f(x) = 3/(x − 2) + 1. Welches x ist verboten?
Schritt 2: Der Nenner x − 2 wird 0, wenn x = 2 ist. [Bild, hier nur als Text wiedergegeben]
Schritt 3: Durch 0 teilt man nicht: D = ℚ \ {2}.
Typischer Fehler: Nicht −2 streichen: Der Nenner x − 2 wird bei x = +2 null. Das Vorzeichen dreht sich um.

## Aufgabe VT9-079
Vom Tempo v (in km/h) werden 10 km/h abgezogen. Mit dem verminderten Tempo v − 10 dauert eine Fahrt von 60 km t = 60/(v − 10) Stunden. Für welches v wird der Nenner 0, sodass die Formel keinen Sinn ergibt?
Antwortformat: eine Zahl (Einheit km/h)

### Lernkarte 2: „Asymptoten bestimmen“
Einstieg: Je mehr Freunde sich die 12-€-Pizza teilen, desto weniger zahlt jeder. Bei 1200 Freunden ist es 1 Cent, aber nie ganz 0 €. Eine Linie, der sich ein Graph so nähert, heißt Asymptote.
Regel: Asymptoten: x = −b und y = c. Das gilt für f(x) = a/(x + b) + c.
Wörter: Asymptote: eine Linie, der sich der Graph immer mehr nähert, ohne sie zu erreichen; senkrecht: von oben nach unten, wie eine Hauswand; waagrecht: von links nach rechts, wie der Horizont
Schritt 1: f(x) = 2/(x + 4) − 3.
Schritt 2: Der Nenner wird 0 bei x = −4: senkrechte Asymptote x = −4. [Bild, hier nur als Text wiedergegeben]
Schritt 3: Für große x ist 2/(x + 4) fast 0. Waagrecht bleibt y = −3. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: Die waagrechte Asymptote ist nicht y = 2. Nicht der Zähler zählt, sondern die Verschiebung −3 am Ende.

### Lernkarte 3: „Schnittpunkte mit den Achsen“
Einstieg: Wo ein Graph die Achsen trifft, steckt oft das Wichtigste. Dort liest du den Startwert ab und die Stelle, an der der Wert 0 wird. Diese Punkte heißen Achsenschnittpunkte.
Regel: y-Achse: x = 0 einsetzen. Nullstelle: f(x) = 0 lösen. Ist c = 0, gibt es keine Nullstelle.
Wörter: Achsenschnittpunkt: ein Punkt, an dem der Graph eine Achse trifft; Nullstelle: ein x-Wert, bei dem f(x) = 0 ist
Schritt 1: f(x) = 6/(x + 1) − 2.
Schritt 2: y-Achse: f(0) = 6/1 − 2 = 4. Punkt (0 | 4). [Bild, hier nur als Text wiedergegeben]
Schritt 3: Nullstelle: 6/(x + 1) − 2 = 0, also 6/(x + 1) = 2.
Schritt 4: Das gilt für x + 1 = 3, also x = 2. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: f(0) = 4 ist nicht die Nullstelle, sondern der Schnitt mit der y-Achse. Die Nullstelle liegt dort, wo y = 0 ist.

## Aufgabe VT9-090
Warum hat die Hyperbel f(x) = 5/(x − 1) keine Nullstelle?
A) Weil x = 1 nicht zu D gehört und die Nullstelle genau an dieser Stelle liegen müsste.
B) Weil der Graph die y-Achse bei −5 schneidet und deshalb die x-Achse ganz verfehlt.
C) Weil c null ist: Die x-Achse ist dann die waagrechte Asymptote, und der Graph kommt ihr nur beliebig nahe.
D) Weil die Gleichung 5 : (x − 1) = 0 nur eine Lösung hätte, und die wäre dann x = 5 ohne Probe.
Antwortformat: ein Buchstabe A–D

### Lernkarte 4: „Verschieben: Einfluss von b und c“
Einstieg: Ein Bild an der Wand kannst du nach rechts oder nach oben rücken – es bleibt dasselbe Bild. Graphen kann man genauso verschieben.
Regel: Die Lücke liegt bei x = −b. +c schiebt nach oben, −c nach unten.
Wörter: verschieben: den ganzen Graphen rücken, ohne ihn zu verändern; Lücke: die Stelle, an der der Graph nicht definiert ist
Schritt 1: Aus g(x) = 1/x soll f(x) = 1/(x − 3) + 2 werden.
Schritt 2: Die Lücke liegt jetzt bei x = 3: 3 nach rechts. [Bild, hier nur als Text wiedergegeben]
Schritt 3: + 2 hebt jeden Punkt um 2 an. [Bild, hier nur als Text wiedergegeben]
Schritt 4: Die Asymptoten sind x = 3 und y = 2.
Typischer Fehler: Bei 1/(x − 3) geht es nicht nach links. Die Lücke liegt bei x = 3, also rechts.

### Lernkarte 5: „Aussagen über Hyperbeln prüfen“
Einstieg: Jemand behauptet: „Bei genug Freunden zahlt jeder 0 € für die Pizza.“ Der Betrag wird kleiner, aber nie 0. Solche Aussagen prüfst du mit den Asymptoten.
Regel: Der Graph berührt keine Asymptote. Prüfe Aussagen mit D, Asymptoten und Funktionswerten.
Wörter: Asymptote: eine Linie, der sich der Graph nähert, ohne sie zu erreichen
Schritt 1: Aussage: „4/x + 1 nimmt den Wert 1 an.“
Schritt 2: Dann müsste 4/x = 0 sein.
Schritt 3: 4 geteilt durch eine Zahl ist nie 0. Die Aussage ist falsch.
Schritt 4: y = 1 ist die Asymptote. Der Graph erreicht sie nie.
Typischer Fehler: Nah heran heißt nicht erreichen. a/(x + b) wird nie genau 0 – wie der Pizzapreis pro Person.

## Aufgabe VT9-096
Die Hyperbel f(x) = a/(x − 2) + 3 hat die Nullstelle x = 0. Bestimme a. Gib dann den y-Wert an, den der Graph nie annimmt, und die Zahl x, die nicht zu D gehört.
Felder zum Ausfüllen: a = □; nie angenommener y-Wert: □; nicht erlaubtes x: □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 3 Zahlen, in der Reihenfolge der Felder □
