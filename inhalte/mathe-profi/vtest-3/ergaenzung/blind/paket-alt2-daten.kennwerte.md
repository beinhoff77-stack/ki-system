# Blindlösung daten.kennwerte (Klasse 6)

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


## Lernkarten bis „mittelwert“
Ziel des Themas: Das arithmetische Mittel bestimmen und deuten – auch aus Häufigkeitstabellen und rückwärts. Median, Modalwert und Spannweite folgen in Klasse 7.
Merke: Mittelwert = Summe : Anzahl. | Häufigkeitstabelle: Wert · Häufigkeit addieren, durch Gesamtzahl teilen. | Summe = Mittelwert · Anzahl.
### Lernkarte „Arithmetisches Mittel berechnen“
Einstieg: Vier Kinder haben 7, 9, 4 und 8 Punkte. Die hohen Stapel geben ab, bis alle gleich hoch sind. Diese Höhe heißt Mittelwert.
Regel: Mittelwert ist Summe durch Anzahl. So viel hätte jeder bei gerechter Verteilung.
Wörter: Mittelwert: Summe aller Werte geteilt durch ihre Anzahl; Summe: alle Werte zusammengezählt
Schritt 1: Die Summe ist 7 + 9 + 4 + 8 = 28 Punkte.
Schritt 2: Verteile auf 4 Kinder: 28 : 4 = 7. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 3: B gibt 2 ab, D gibt 1 ab. So hat C auch 7.
Typischer Fehler: Durch 2 statt durch 4 zu teilen ergibt 14 Punkte. Das ist mehr, als irgendein Kind hat.

## Aufgabe VT3-050
Fünf Zahlen werden jeweils verdreifacht und danach um 4 verkleinert. Die fünf neuen Zahlen haben den Mittelwert 26. Wie groß war der Mittelwert der fünf ursprünglichen Zahlen?
Antwort: eine Zahl

## Aufgabe VT3-051
In einer Klasse mit 20 Kindern haben 16 Kinder im Mittel 10 € gespart. Die übrigen 4 Kinder haben nichts gespart. Wie viel Euro hat ein Kind der Klasse im Mittel gespart?
A) Im Mittel 10 €, denn Kinder ohne Erspartes zählen beim Mittelwert nicht mit.
B) Im Mittel 6 €, denn die 4 Kinder ohne Erspartes senken den Mittelwert um 4 €.
C) Im Mittel 8 €, denn die gesamten 160 € werden auf alle 20 Kinder verteilt.
D) Im Mittel 5 €, denn weil ein Teil der Kinder nichts hat, halbiert sich der Wert von 10 €.

## Aufgabe VT3-052
Mia hat die Noten 2, 3, 2 und 5.
Zeile 1: Die Summe der Noten ist 2 + 3 + 2 + 5 = 12.
Zeile 2: Es sind vier Noten.
Zeile 3: Der Mittelwert ist 12 : 3 = 4.
Zeile 4: Mias Durchschnitt ist also 4. In welcher Zeile steckt der erste Fehler, und wie groß ist der Mittelwert richtig?
Felder zum Ausfüllen: Fehler in Zeile □, Mittelwert richtig: □  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-053
Gruppe A hat 10 Personen mit dem Mittelwert 8, Gruppe B hat 20 Personen mit dem Mittelwert 11. Welche Aussage über den Mittelwert aller 30 Personen stimmt?
A) Er beträgt 9,5, denn der Mittelwert liegt in der Mitte zwischen 8 und 11.
B) Er liegt über 11, denn die größere Gruppe zählt doppelt.
C) Er lässt sich nicht bestimmen, denn die Werte der einzelnen Personen sind nicht bekannt und es fehlen Angaben.
D) Er liegt näher bei 11, denn Gruppe B hat doppelt so viele Personen wie A.

## Aufgabe VT3-054
Der Mittelwert der Zahlen 3, 5, 7 und 9 ist 6. Welche Veränderung lässt den Mittelwert unverändert bei 6?
A) Man streicht die 3.
B) Man ersetzt die 3 durch 4 und die 9 durch 7.
C) Man fügt eine weitere 6 hinzu.
D) Man fügt die Zahlen 5 und 8 hinzu.

## Aufgabe VT3-055
Ein Kind legt jede Woche gleich viel mehr in die Spardose als in der Woche davor. In Woche 1 sind es 4 €, in Woche 9 sind es 20 €. Wie viel Euro legt es im Mittel pro Woche in die Spardose (Woche 1 bis Woche 9)?
Antwort: eine Zahl (Einheit €)

## Aufgabe VT3-056
Fünf Hunde wiegen 8 kg, 9 kg, 10 kg, 11 kg und 12 kg, im Mittel also 10 kg. Ein sechster Hund mit 60 kg kommt dazu. Welche Aussage über den neuen Mittelwert stimmt?
A) Er bleibt bei 10 kg, denn es kommt nur ein einzelner Wert dazu.
B) Er beträgt 35 kg, denn man bildet den Mittelwert aus 10 kg und 60 kg: (10 + 60) : 2.
C) Er sinkt unter 10 kg, denn nun sind mehr Werte vorhanden und der Durchschnitt wird dadurch kleiner.
D) Er beträgt etwa 18 kg, denn (50 + 60) : 6 ist etwa 18,3 und das liegt über fünf Hunden.

## Lernkarten bis „mittel_rueckwaerts“
Ziel des Themas: Das arithmetische Mittel bestimmen und deuten – auch aus Häufigkeitstabellen und rückwärts. Median, Modalwert und Spannweite folgen in Klasse 7.
Merke: Mittelwert = Summe : Anzahl. | Häufigkeitstabelle: Wert · Häufigkeit addieren, durch Gesamtzahl teilen. | Summe = Mittelwert · Anzahl.
### Lernkarte „Arithmetisches Mittel berechnen“
Einstieg: Vier Kinder haben 7, 9, 4 und 8 Punkte. Die hohen Stapel geben ab, bis alle gleich hoch sind. Diese Höhe heißt Mittelwert.
Regel: Mittelwert ist Summe durch Anzahl. So viel hätte jeder bei gerechter Verteilung.
Wörter: Mittelwert: Summe aller Werte geteilt durch ihre Anzahl; Summe: alle Werte zusammengezählt
Schritt 1: Die Summe ist 7 + 9 + 4 + 8 = 28 Punkte.
Schritt 2: Verteile auf 4 Kinder: 28 : 4 = 7. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 3: B gibt 2 ab, D gibt 1 ab. So hat C auch 7.
Typischer Fehler: Durch 2 statt durch 4 zu teilen ergibt 14 Punkte. Das ist mehr, als irgendein Kind hat.
### Lernkarte „Mittelwert aus einer Häufigkeitstabelle“
Einstieg: Der Notenspiegel zeigt: zweimal die 1, fünfmal die 2, dreimal die 3. Wie lautet die Durchschnittsnote?
Regel: Nimm jeden Wert mal seine Anzahl und addiere. Teile durch die Gesamtzahl der Werte.
Wörter: Notenspiegel: eine Tabelle: wie oft kam jede Note vor; Durchschnittsnote: der Mittelwert aller Noten
Schritt 1: Jede Note zählt so oft, wie sie vorkommt: Note mal Anzahl. [Tabelle: Anzahl / 2 / 5 / 3 / 10; Note · Anzahl / 2 / 10 / 9 / 21]
Schritt 2: Summe aller Noten: 2 + 10 + 9 = 21. Es sind 10 Noten.
Schritt 3: Die Durchschnittsnote ist 21 : 10 = 2,1.
Typischer Fehler: (1 + 2 + 3) : 3 = 2 ist falsch. Dann zählt die 1 so viel wie die 2, obwohl die 2 fünfmal kam.
### Lernkarte „Rückwärts rechnen mit dem Mittelwert“
Einstieg: Du hast in drei Tests im Mittel 8 Punkte. Zwei Ergebnisse kennst du: 7 und 10. Das dritte rechnest du rückwärts aus.
Regel: Rückwärts gilt: Summe = Mittelwert · Anzahl. Zieh davon die bekannten Werte ab.
Wörter: rückwärts: aus dem Mittelwert die Summe zurückrechnen: Summe = Mittelwert · Anzahl
Schritt 1: Summe aller drei Tests: 8 · 3 = 24 Punkte.
Schritt 2: Bekannt sind 7 + 10 = 17 Punkte.
Schritt 3: Test 3 hatte 24 − 17 = 7 Punkte. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: Den fehlenden Test mit 8 anzunehmen ist falsch. Dann wäre der Mittelwert (7 + 10 + 8) : 3, also etwa 8,3.

## Aufgabe VT3-057
In einer Klasse mit 24 Kindern haben die Mädchen im Mittel 14 Punkte erreicht, die Jungen im Mittel 8 Punkte. Die ganze Klasse hat im Mittel 10 Punkte. Wie viele Mädchen sind in der Klasse?
Antwort: eine Zahl

## Aufgabe VT3-058
Fünf Zahlen haben den Mittelwert 12. Vier dieser Zahlen liegen 5 unter, 2 über, 6 über und 1 unter dem Mittelwert. Wie groß ist die fünfte Zahl?
Antwort: eine Zahl

## Aufgabe VT3-059
Eine Läuferin hat in vier Läufen im Mittel 50 Sekunden gebraucht. Im fünften Lauf will sie den Mittelwert aller fünf Läufe auf 48 Sekunden senken.
Zeile 1: Der Mittelwert soll um 2 Sekunden sinken.
Zeile 2: Also muss der fünfte Lauf 2 Sekunden schneller sein als der Mittelwert, 50 − 2 = 48 Sekunden.
Zeile 3: Kontrolle: Das passt zum Ziel 48.
Zeile 4: Sie braucht im fünften Lauf 48 Sekunden. In welcher Zeile steckt der erste Fehler, und wie lange darf der fünfte Lauf höchstens dauern?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ Sekunden  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-060
Der Mittelwert von vier Zahlen ist 10. Welche Aussage über diese vier Zahlen stimmt auf jeden Fall?
A) Mindestens eine der Zahlen ist größer als 10, denn der Mittelwert liegt in der Mitte der Zahlen.
B) Mindestens eine der Zahlen ist genau 10, denn der Mittelwert muss unter den Zahlen vorkommen.
C) Mindestens eine der Zahlen ist mindestens 10, denn sonst läge der Mittelwert unter 10.
D) Höchstens zwei der Zahlen sind kleiner als 10, denn die Hälfte muss darüber liegen.

## Aufgabe VT3-061
Mia berechnet den Mittelwert der Zahlen 98, 101, 103, 99 und 104 über den Abstand jeder Zahl von 100 (Zahl minus 100, also −2, +1, +3, −1, +4 mit Vorzeichen). Wie groß ist die Summe dieser fünf Abstände, und wie groß ist der Mittelwert der fünf Zahlen?
Felder zum Ausfüllen: Summe der Abweichungen: □, Mittelwert: □  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-062
Der Mittelwert von sechs Zahlen ist 20. Eine dieser Zahlen wird um 18 vergrößert, eine andere um 6 verkleinert, die übrigen vier bleiben gleich. Wie groß ist der neue Mittelwert?
Antwort: eine Zahl

## Aufgabe VT3-063
Fünf Zahlen haben den Mittelwert 12. Man streicht die größte dieser Zahlen. Welche Aussage über den Mittelwert der übrigen vier Zahlen stimmt auf jeden Fall?
A) Er liegt mindestens 1 unter 12, denn die größte Zahl fehlt jetzt und die übrigen Zahlen sind kleiner.
B) Er bleibt 12, denn der Mittelwert hängt nicht davon ab, welche Zahl man streicht.
C) Er steigt über 12, denn bei weniger Zahlen zählt jede einzelne Zahl stärker.
D) Er ist höchstens 12, denn die größte Zahl ist mindestens so groß wie der Mittelwert.
