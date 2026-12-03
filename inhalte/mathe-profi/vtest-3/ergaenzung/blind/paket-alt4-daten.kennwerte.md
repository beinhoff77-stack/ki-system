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
Jede von fünf Zahlen wird erst mit 3 malgenommen und dann um 4 verringert. Die fünf neuen Zahlen haben den Mittelwert 26. Wie groß war der Mittelwert der fünf ursprünglichen Zahlen?
Antwort: eine Zahl

## Aufgabe VT3-052
Mia hat die Noten 2, 3, 2 und 5. Die Schritte stehen in der Tabelle. In welcher Zeile steckt der erste Fehler, und wie groß ist der Mittelwert richtig?
[Tabelle in der Aufgabe]
Zeile | Das Kind schreibt
1 | Die Summe der Noten ist 2 + 3 + 2 + 5 = 12.
2 | Es sind vier Noten.
3 | Der Mittelwert ist 12 : 3 = 4.
4 | Mias Durchschnitt ist also 4.
Felder zum Ausfüllen: Fehler in Zeile □, Mittelwert richtig: □  (Hinweis: Je Feld eine ganze Zahl.)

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

## Aufgabe VT3-059
Eine Läuferin hat in vier Läufen im Mittel 50 Sekunden gebraucht. Im fünften Lauf will sie den Mittelwert aller fünf Läufe auf 48 Sekunden senken. Die Schritte stehen in der Tabelle. In welcher Zeile steckt der erste Fehler, und wie lange darf der fünfte Lauf höchstens dauern?
[Tabelle in der Aufgabe]
Zeile | Das Kind schreibt
1 | Der Mittelwert soll um 2 Sekunden sinken.
2 | Also muss der fünfte Lauf 50 − 2 = 48 Sekunden brauchen.
3 | Kontrolle: Das passt zum Ziel 48.
4 | Sie braucht im fünften Lauf 48 Sekunden.
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ Sekunden  (Hinweis: Je Feld eine ganze Zahl.)
