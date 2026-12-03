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

## Aufgabe VT9-076
Die Funktion f(x) = 8/(x + b) + 2 hat die Definitionsmenge D = ℚ \ {3}. Wie groß ist b, und wie groß ist f(1)?
Felder zum Ausfüllen: b = □; f(1) = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-077
Ein Kind bestimmt die Definitionsmenge von f(x) = 4/(x − 1) + 2. In welcher Zeile steckt der erste Fehler, und wie lautet D richtig?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: Der Nenner ist x − 1.
Zeile 2: Nenner gleich 0: x − 1 = 0, also x = 1.
Zeile 3: Wegen + 2 ist auch x = −2 verboten.
Zeile 4: D = ℚ \ {1; −2}.
Felder zum Ausfüllen: Fehler in Zeile □, richtig: D = ℚ \ {□}  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-078
Der Funktionsterm soll an der Stelle x = 5 nicht definiert sein, an allen anderen Stellen schon. Welcher passt?
A) f(x) = 3/(x + 5) + 7
B) f(x) = 5/(x − 3) + 7
C) f(x) = 3/x − 5
D) f(x) = 3/(x − 5) + 7
Antwortformat: ein Buchstabe A–D

## Aufgabe VT9-079
Eine Fahrt von 60 km dauert t = 60/(v − 10) Stunden, wenn v das Tempo in km/h ist. Bei welchem Tempo ergibt die Formel keinen Sinn, weil der Nenner 0 wird?
Antwortformat: eine Zahl (Einheit km/h)

## Aufgabe VT9-080
Die Tabelle zeigt einige Werte der Funktion f(x) = 6/(x − 2) + 1. Was gehört in das Feld mit dem Fragezeichen bei x = 2?
[Tabelle unter dem Text]
x | 0 | 1 | 2 | 3 | 4
f(x) | −2 | −5 | ? | 7 | 4
A) Dort bleibt das Feld leer, denn für die Zahl 2 wäre der Nenner 0.
B) Dort steht 1, denn die Zahl 1 hinter dem Bruch bleibt übrig.
C) Dort steht 0, denn 6 : 0 ist 0.
D) Dort steht 6, denn x − 2 ist dort 1.
Antwortformat: ein Buchstabe A–D

### Lernkarte 2: „Asymptoten bestimmen“
Einstieg: Je mehr Freunde sich die 12-€-Pizza teilen, desto weniger zahlt jeder. Bei 1200 Freunden ist es 1 Cent, aber nie ganz 0 €. Eine Linie, der sich ein Graph so nähert, heißt Asymptote.
Regel: Asymptoten: x = −b und y = c. Das gilt für f(x) = a/(x + b) + c.
Wörter: Asymptote: eine Linie, der sich der Graph immer mehr nähert, ohne sie zu erreichen; senkrecht: von oben nach unten, wie eine Hauswand; waagrecht: von links nach rechts, wie der Horizont
Schritt 1: f(x) = 2/(x + 4) − 3.
Schritt 2: Der Nenner wird 0 bei x = −4: senkrechte Asymptote x = −4. [Bild, hier nur als Text wiedergegeben]
Schritt 3: Für große x ist 2/(x + 4) fast 0. Waagrecht bleibt y = −3. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: Die waagrechte Asymptote ist nicht y = 2. Nicht der Zähler zählt, sondern die Verschiebung −3 am Ende.

## Aufgabe VT9-081
Der Graph von f(x) = a/(x + b) + c hat die Asymptoten x = −1 und y = 4 und geht durch den Punkt P(1 | 6). Bestimme b, c und a.
Felder zum Ausfüllen: b = □, c = □, a = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 3 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-082
Ein Kind untersucht f(x) = 3/(x + 5) − 1. In welcher Zeile steckt der erste Fehler, und wie viele Punkte hat der Graph auf der Geraden x = −5?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: Senkrechte Asymptote: x + 5 = 0, also x = −5.
Zeile 2: Waagrechte Asymptote: y = −1.
Zeile 3: Die Asymptoten kreuzen sich in (−5 | −1), und dieser Punkt liegt auf dem Graphen.
Zeile 4: Der Graph hat also einen Punkt bei x = −5.
Felder zum Ausfüllen: Fehler in Zeile □, Anzahl der Punkte: □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-083
Das Bild zeigt eine Hyperbel mit ihren Asymptoten. Welche Funktionsgleichung passt?
[Bild: Koordinatensystem, x von -3 bis 9, y von -5 bis 7. Gezeichnet ist eine Hyperbel. Gitterpunkte, die im Bild liegen: (1 | 0), (2 | -1), (4 | 3), (5 | 2). Gestrichelt senkrecht bei x = 3. Gestrichelt waagrecht bei y = 1. Im echten Bild ist das eine Zeichnung.]
A) f(x) = 2/(x + 3) + 1
B) f(x) = 2/(x − 3) − 1
C) f(x) = 2/(x − 1) + 3
D) f(x) = 2/(x − 3) + 1
Antwortformat: ein Buchstabe A–D

## Aufgabe VT9-084
Gegeben sind f(x) = 6/(x − 5) + 2 und g(x) = 6/(x + 2) − 4. Wie weit liegen die senkrechten Asymptoten der beiden Graphen voneinander entfernt?
Antwortformat: eine Zahl

## Aufgabe VT9-085
Ein Ausflug kostet 48 € für den Bus und 3 € Eintritt je Kind. Bei x Kindern zahlt jedes Kind 48/x + 3 Euro. Wie viele Kinder müssen mindestens mitkommen, damit jedes Kind weniger als 4 € zahlt?
Antwortformat: eine Zahl

### Lernkarte 3: „Schnittpunkte mit den Achsen“
Einstieg: Wo ein Graph die Achsen trifft, steckt oft das Wichtigste. Dort liest du den Startwert ab und die Stelle, an der der Wert 0 wird. Diese Punkte heißen Achsenschnittpunkte.
Regel: y-Achse: x = 0 einsetzen. Nullstelle: f(x) = 0 lösen. Ist c = 0, gibt es keine Nullstelle.
Wörter: Achsenschnittpunkt: ein Punkt, an dem der Graph eine Achse trifft; Nullstelle: ein x-Wert, bei dem f(x) = 0 ist
Schritt 1: f(x) = 6/(x + 1) − 2.
Schritt 2: y-Achse: f(0) = 6/1 − 2 = 4. Punkt (0 | 4). [Bild, hier nur als Text wiedergegeben]
Schritt 3: Nullstelle: 6/(x + 1) − 2 = 0, also 6/(x + 1) = 2.
Schritt 4: Das gilt für x + 1 = 3, also x = 2. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: f(0) = 4 ist nicht die Nullstelle, sondern der Schnitt mit der y-Achse. Die Nullstelle liegt dort, wo y = 0 ist.

## Aufgabe VT9-086
Der Graph von f(x) = a/(x + 1) − 3 schneidet die y-Achse bei y = 3. Bestimme a und die Nullstelle von f.
Felder zum Ausfüllen: a = □; Nullstelle x = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-087
Ein Kind sucht die Nullstelle von f(x) = 10/(x − 5) + 2. In welcher Zeile steckt der erste Fehler, und wie lautet die Nullstelle richtig?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: Nullstelle heißt f(x) = 0: 10/(x − 5) + 2 = 0.
Zeile 2: Also 10/(x − 5) = 2.
Zeile 3: Dann ist x − 5 = 5.
Zeile 4: x = 10 ist die Nullstelle.
Felder zum Ausfüllen: Fehler in Zeile □, richtig: x = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-088
Das Bild zeigt den Graphen von f(x) = 8/(x + 1) − 2 mit den Punkten A(0 | 6) und B(3 | 0). Was stimmt?
[Bild: Koordinatensystem, x von -3 bis 6, y von -6 bis 10. Gezeichnet ist eine Hyperbel. Gitterpunkte, die im Bild liegen: (-3 | -6), (0 | 6), (1 | 2), (3 | 0). Markiert sind: (0 | 6), (3 | 0). Im echten Bild ist das eine Zeichnung.]
A) A ist der Schnittpunkt mit der y-Achse, B ist die Nullstelle.
B) A ist die Nullstelle, B ist der Schnittpunkt mit der y-Achse.
C) A und B sind beide Nullstellen.
D) A und B sind beide Schnittpunkte mit der y-Achse.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT9-089
Für welche Zahl c hat f(x) = 4/(x + 2) + c die Nullstelle x = 2?
Antwortformat: eine Zahl

## Aufgabe VT9-090
Warum hat f(x) = 5/(x − 1) keine Nullstelle?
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

## Aufgabe VT9-091
Der Graph von g(x) = 1/x wird so verschoben, dass die Asymptoten x = −2 und y = 3 entstehen. Der neue Graph gehört zu f(x) = 1/(x + b) + c. Der Punkt (1 | 1) von g liegt nach der Verschiebung bei (u | v). Bestimme b, c, u und v.
Felder zum Ausfüllen: b = □, c = □, u = □, v = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 4 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-092
Ein Kind untersucht f(x) = 1/(x + 2) − 4. In welcher Zeile steckt der erste Fehler, und wie lautet die waagrechte Asymptote richtig?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: x + 2 im Nenner: Der Graph wird 2 nach links verschoben.
Zeile 2: − 4 hinten: Der Graph wird 4 nach oben verschoben.
Zeile 3: Die senkrechte Asymptote liegt bei x = −2.
Zeile 4: Die waagrechte Asymptote liegt bei y = 4.
Felder zum Ausfüllen: Fehler in Zeile □, richtig: y = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-093
Das Bild zeigt den Graphen g von g(x) = 1/x und einen zweiten Graphen f, der durch Verschieben aus g entsteht. Welche Gleichung hat f?
[Bild: Koordinatensystem, x von -4 bis 6, y von -4 bis 6. Gezeichnet ist eine Hyperbel „g“. Gitterpunkte, die im Bild liegen: (-1 | -1), (1 | 1). Gezeichnet ist eine Hyperbel „f“. Gitterpunkte, die im Bild liegen: (1 | 0), (3 | 2). Gestrichelt senkrecht bei x = 2. Gestrichelt waagrecht bei y = 1. Im echten Bild ist das eine Zeichnung.]
A) f(x) = 1/(x + 2) + 1
B) f(x) = 1/(x − 2) + 1
C) f(x) = 1/(x − 2) − 1
D) f(x) = 1/(x − 1) + 2
Antwortformat: ein Buchstabe A–D

## Aufgabe VT9-094
Der Punkt (2 | 5) liegt auf dem Graphen von g(x) = 10/x. Der Graph wird 3 nach links und 4 nach unten verschoben. Welche x-Koordinate hat der verschobene Punkt?
Antwortformat: eine Zahl

## Aufgabe VT9-095
Der Graph von g(x) = 1/x wird so verschoben, dass der Punkt (1 | 1) auf den Punkt (4 | 3) fällt. Welche Gleichung hat der neue Graph?
A) f(x) = 1/(x + 3) + 2
B) f(x) = 1/(x − 3) − 2
C) f(x) = 1/(x − 3) + 2
D) f(x) = 1/(x − 4) + 3
Antwortformat: ein Buchstabe A–D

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
Gegeben ist f(x) = 6/(x − 2) + 3. Gib für jede Aussage 1 (wahr) oder 0 (falsch) an. (a) f hat die Nullstelle x = 0. (b) f nimmt den Wert 3 an. (c) Der Graph hat bei x = 2 einen Punkt.
Felder zum Ausfüllen: (a) □  (b) □  (c) □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 3 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-097
Ein Kind prüft die Aussage: „f(x) = 2/(x + 1) − 3 nimmt den Wert −3 an.“ In welcher Zeile steckt der erste Fehler, und wie oft nimmt f den Wert −3 an?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: Dafür müsste 2/(x + 1) − 3 = −3 sein.
Zeile 2: Also müsste 2/(x + 1) = 0 sein.
Zeile 3: Das gilt für x + 1 = 0, also x = −1.
Zeile 4: Die Aussage stimmt: Bei x = −1 ist f(x) = −3.
Felder zum Ausfüllen: Fehler in Zeile □, der Wert −3 wird □-mal angenommen  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-098
Mia sagt: „Die Funktion f(x) = 1/(x − 2) wird bei x = 2 gleich 0.“ Was stimmt?
A) Das ist richtig, denn der Nenner wird 0 und damit auch der Bruch.
B) Das ist falsch, denn x = 2 liegt außerhalb von D, und 1 ist ungleich 0.
C) Das ist falsch, denn f(2) = −1.
D) Das ist richtig, denn der Graph berührt dort die Asymptote.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT9-099
Für große x kommt f(x) = 5/(x − 1) + 2 dem Wert 2 beliebig nahe. Wie lautet die kleinste ganze Zahl x > 1, für die f(x) kleiner als 2,5 ist? (Genau 2,5 zählt nicht.)
Antwortformat: eine Zahl

## Aufgabe VT9-100
Welche der Funktionen nimmt den Wert 4 nie an?
A) f(x) = 5/(x − 2) − 4
B) f(x) = 4/(x − 2) + 3
C) f(x) = 5/(x − 2) + 4
D) f(x) = 4/(x − 3) + 5
Antwortformat: ein Buchstabe A–D
