# Blindlösung gleichungen.lgs2 (Klasse 8)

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

Ziel des Themas: Lineare Gleichungssysteme mit zwei Unbekannten rechnerisch lösen, Lösbarkeit begründen, das passende Verfahren wählen und Sachaufgaben lösen.
Merke: Lösung = Zahlenpaar (x | y), das beide Gleichungen erfüllt. | Gleichsetzen, Einsetzen oder Addieren – Ziel: eine Gleichung mit nur einer Variablen. | Falsche Aussage (0 = 5): keine Lösung. Wahre Aussage (0 = 0): unendlich viele Lösungen.

### Lernkarte 1: „Ist das Zahlenpaar eine Lösung?“
Einstieg: Im Laden weißt du: Heft und Stift kosten zusammen 5 €. Zwei Hefte kosten 1 € mehr als ein Stift. Zwei Angaben, die zusammen gelten sollen, bilden ein Gleichungssystem.
Regel: Setze das Paar in beide Gleichungen ein. Nur wenn beide stimmen, ist es eine Lösung.
Wörter: Gleichungssystem: zwei Gleichungen, die gleichzeitig stimmen sollen; I: die erste Gleichung; II ist die zweite; (2 | 3): Zahlenpaar: x = 2 (Heft) und y = 3 (Stift)
Schritt 1: Als Gleichungen: I: x + y = 5, II: 2x − y = 1.
Schritt 2: (2 | 3) heißt: Heft 2 €, Stift 3 €.
Schritt 3: In I: 2 + 3 = 5 ✓ [Tabelle: Paar / I: x + y = 5 / II: 2x − y = 1; (2 | 3) / 5 ✓ / ?]
Schritt 4: In II: 2 · 2 − 3 = 1 ✓ [Tabelle: Paar / I: x + y = 5 / II: 2x − y = 1; (2 | 3) / 5 ✓ / 1 ✓]
Schritt 5: Beide stimmen: (2 | 3) ist die Lösung.
Typischer Fehler: (4 | 1) passt nur zu I. In II gilt 8 − 1 = 7, nicht 1. Ein Paar muss beide Gleichungen erfüllen.

### Lernkarte 2: „Gleichungssystem grafisch lösen“
Einstieg: Zu „Heft und Stift kosten zusammen 5 €“ passen viele Preispaare. Eingezeichnet liegen sie auf einer Geraden, die zweite Angabe gibt eine zweite. Das Paar, das zu beiden passt, ist der Schnittpunkt.
Regel: Die Lösung ist der Schnittpunkt der beiden Geraden. Kontrolliere ihn durch Einsetzen.
Wörter: Gerade: auf ihr liegen alle passenden Paare einer Gleichung; Schnittpunkt: der Punkt, der auf beiden Geraden liegt; nach y umstellen: so umformen, dass y allein links steht
Schritt 1: I nach y umstellen: y = −x + 5. Das ist die Gerade I.
Schritt 2: II nach y umstellen: y = 2x − 1. Das ist die Gerade II.
Schritt 3: Sie schneiden sich in S(2 | 3). Also L = {(2 | 3)}. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: Liegt S zwischen den Kästchen, ist abgelesen nur geschätzt. Setze das Paar zur Kontrolle in beide Gleichungen ein.

## Aufgabe VT9-006
Das Bild zeigt die Geraden zu I: x + y = 6 und zu II. Lies die Lösung des Systems ab und gib die Gleichung von II in der Form y = m · x + t an.
[Bild: Koordinatensystem, x von -1 bis 6, y von -5 bis 7. Gezeichnet ist eine Gerade „I“. Gitterpunkte der Geraden, die im Bild liegen: (-1 | 7), (0 | 6), (1 | 5), (2 | 4), (3 | 3), (4 | 2), (5 | 1), (6 | 0). Gezeichnet ist eine Gerade „II“. Gitterpunkte der Geraden, die im Bild liegen: (-1 | -5), (0 | -3), (1 | -1), (2 | 1), (3 | 3), (4 | 5), (5 | 7). Im echten Bild ist das eine Zeichnung.]
Felder zum Ausfüllen: L = {(□ | □)}; II: y = □ · x + □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 4 Zahlen, in der Reihenfolge der Felder □

### Lernkarte 3: „Einsetzungsverfahren“
Einstieg: Manchmal steht eine Angabe schon fertig da: Ein Stift kostet 1 € weniger als zwei Hefte. Diesen Term setzt du für y in die andere Gleichung. Das heißt Einsetzungsverfahren.
Regel: Steht y = … schon da, setzt du diesen Term ein. Dann bleibt eine Gleichung mit nur x.
Wörter: Einsetzungsverfahren: den Term für y in die andere Gleichung einsetzen; Term: ein Rechenausdruck, z. B. 2x − 1
Schritt 1: I: y = 2x − 1. II: 3x + y = 9.
Schritt 2: Den Term in II einsetzen, mit Klammer: 3x + (2x − 1) = 9.
Schritt 3: Zusammenfassen: 5x − 1 = 9, also 5x = 10 und x = 2.
Schritt 4: x = 2 in I: y = 3. Also L = {(2 | 3)}. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: Die Klammer zählt: 3x − (2x − 1) = 3x − 2x + 1. Ohne Klammer stünde dort fälschlich − 1.

### Lernkarte 4: „Gleichsetzungsverfahren“
Einstieg: Verleih A kostet 10 € plus 2 € pro Stunde, Verleih B 4 € plus 4 € pro Stunde. Wann kosten beide gleich viel? Dann ist Preis A gleich Preis B: Gleichsetzungsverfahren.
Regel: Steht zweimal y = …, setzt du die Terme gleich. Dann x ausrechnen und für y einsetzen.
Wörter: Gleichsetzungsverfahren: die beiden Terme für y gleichsetzen; Zahlenpaar: die Lösung (x | y), hier Stunden und Preis
Schritt 1: A: y = 2x + 10. B: y = 4x + 4.
Schritt 2: Gleich viel heißt gleichsetzen: 2x + 10 = 4x + 4.
Schritt 3: 2x und 4 abziehen: 6 = 2x, also x = 3. [Bild, hier nur als Text wiedergegeben]
Schritt 4: y = 2 · 3 + 10 = 16. Das Zahlenpaar ist (3 | 16). [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: Mit x = 3 ist nicht Schluss: Die Lösung ist ein Zahlenpaar. Erst y = 16 sagt, was die 3 Stunden kosten.

### Lernkarte 5: „Additionsverfahren“
Einstieg: Zwei Waagen sind im Gleichgewicht. Legst du beide linken Schalen zusammen und beide rechten auch, bleibt es im Gleichgewicht. So darfst du Gleichungen addieren: das Additionsverfahren.
Regel: Mach vor einer Variablen Gegenzahlen, dann addiere. Diese Variable fällt weg.
Wörter: Additionsverfahren: zwei Gleichungen zusammenzählen, damit eine Variable wegfällt; Gegenzahlen: gleiche Zahl, anderes Vorzeichen: 3 und −3
Schritt 1: I: 2x + 3y = 12, II: x − y = 1.
Schritt 2: II mal 3: 3x − 3y = 3. Vor y stehen jetzt Gegenzahlen. [Tabelle:  / links / rechts; I / 2x + 3y / 12; 3 · II / 3x − 3y / 3]
Schritt 3: Addieren: 5x = 15, also x = 3. [Tabelle:  / links / rechts; I / 2x + 3y / 12; 3 · II / 3x − 3y / 3; Summe / 5x / 15]
Schritt 4: Aus II folgt y = 2. L = {(3 | 2)}.
Typischer Fehler: Mal 3 gilt für jedes Glied, auch rechts: 3x − 3y = 3, nicht = 1. Sonst wird nur eine Waagschale verdreifacht.

## Aufgabe VT9-021
Gegeben: I: 3x + 4y = 18, II: 5x − 2y = 4. Man multipliziert II mit einer Zahl, damit vor y Gegenzahlen stehen, und addiert dann. Mit welcher Zahl wird II multipliziert, welche Zahl steht danach auf der rechten Seite der neuen Gleichung II (vor dem Addieren), und wie groß ist x?
Felder zum Ausfüllen: II mal □; rechte Seite der neuen II: □; x = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 3 Zahlen, in der Reihenfolge der Felder □

### Lernkarte 6: „Welches Verfahren ist geschickt?“
Einstieg: Zur Schule kommst du mit dem Rad, zu Fuß oder mit dem Bus. Alle kommen an, einer ist am schnellsten. Bei Gleichungssystemen siehst du das schnellste Verfahren an der Form.
Regel: Wähle das Verfahren nach der Form der Gleichungen. Zweimal y = …: gleichsetzen. Einmal: einsetzen. Gegenzahlen: addieren.
Wörter: Verfahren: ein fester Rechenweg: Einsetzen, Gleichsetzen oder Addieren; Gegenzahlen: gleiche Zahl, anderes Vorzeichen: 5 und −5
Schritt 1: I: 4x + 5y = 3, II: 2x − 5y = 9.
Schritt 2: Keine Gleichung ist nach x oder y aufgelöst.
Schritt 3: Vor y stehen 5 und −5, also Gegenzahlen.
Schritt 4: Am geschicktesten ist hier Addieren: y fällt sofort weg.
Typischer Fehler: Bei y = 3x und y = x + 4 erst umzustellen kostet unnötig Zeit. Beide sind schon nach y aufgelöst: gleichsetzen.

## Aufgabe VT9-026
Für jedes System soll das geschickteste Verfahren gewählt werden: 1 = Gleichsetzen, 2 = Einsetzen, 3 = Addieren. Welche Zahl gehört zu A, B und C? Löse dann System C mit diesem Verfahren: Wie groß ist x?
[Tabelle unter dem Text]
System | I | II
A | y = 4x − 1 | y = −x + 9
B | 2x + y = 7 | 3x − y = 8
C | y = 5 − 2x | 4x + 3y = 17
Felder zum Ausfüllen: A: □, B: □, C: □; x in C: □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 4 Zahlen, in der Reihenfolge der Felder □

### Lernkarte 7: „Wie viele Lösungen hat das System?“
Einstieg: Zwei Sonnenblumen wachsen beide 2 cm pro Tag, eine ist 4 cm größer. Sie werden nie gleich groß. Dann hat das Gleichungssystem keine Lösung.
Regel: Fällt x weg, entscheidet der Rest: falsch heißt keine Lösung. Wahr, wie 0 = 0, heißt unendlich viele.
Wörter: parallel: gleich steil – die Geraden treffen sich nie; unendlich viele Lösungen: beide Gleichungen beschreiben dieselbe Gerade
Schritt 1: I: y = 2x + 1, II: y = 2x − 3.
Schritt 2: Gleichsetzen: 2x + 1 = 2x − 3. 2x abziehen: 1 = −3.
Schritt 3: Das ist falsch. Die Geraden sind parallel: keine Lösung.
Schritt 4: Kommt dagegen 0 = 0 heraus, gibt es unendlich viele Lösungen. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: Bei 0 = 0 ist nicht x = 0 die Lösung. Die Aussage stimmt immer: Es gibt unendlich viele Lösungen.

## Aufgabe VT9-034
Im Bild liegen vier Geraden A, B, C und D. Wie viele der sechs möglichen Paare von Geraden bilden ein System ohne Lösung?
[Bild: Koordinatensystem, x von -4 bis 5, y von -5 bis 6. Gezeichnet ist eine Gerade „A“. Gitterpunkte der Geraden, die im Bild liegen: (-4 | -3), (-3 | -2), (-2 | -1), (-1 | 0), (0 | 1), (1 | 2), (2 | 3), (3 | 4), (4 | 5), (5 | 6). Gezeichnet ist eine Gerade „B“. Gitterpunkte der Geraden, die im Bild liegen: (-3 | -5), (-2 | -4), (-1 | -3), (0 | -2), (1 | -1), (2 | 0), (3 | 1), (4 | 2), (5 | 3). Gezeichnet ist eine Gerade „C“. Gitterpunkte der Geraden, die im Bild liegen: (-3 | 6), (-2 | 5), (-1 | 4), (0 | 3), (1 | 2), (2 | 1), (3 | 0), (4 | -1), (5 | -2). Gezeichnet ist eine Gerade „D“. Gitterpunkte der Geraden, die im Bild liegen: (-4 | 3), (-3 | 2), (-2 | 1), (-1 | 0), (0 | -1), (1 | -2), (2 | -3), (3 | -4), (4 | -5). Im echten Bild ist das eine Zeichnung.]
Antwortformat: eine Zahl

### Lernkarte 8: „Lösungen, die vom Parameter abhängen“
Einstieg: Taxi A kostet 4 € Grundgebühr und 2 € pro Kilometer. Taxi B hat keine Grundgebühr, aber k € pro Kilometer. Ab wann sind beide gleich teuer? Das hängt von k ab.
Regel: Vor dem Teilen prüfen: Wann ist der Term mit k gleich 0? Dann gibt es keine Lösung.
Wörter: Schnittpunkt: die Stelle, an der beide Taxis gleich viel kosten; durch 0: durch null teilen ist verboten; dann gibt es keine Lösung
Schritt 1: Gleich teuer: 2x + 4 = kx, also (k − 2) · x = 4.
Schritt 2: Lösung: x = 4 : (k − 2).
Schritt 3: Für k = 4: x = 4 : 2 = 2. Schnittpunkt bei 2 km. [Bild, hier nur als Text wiedergegeben]
Schritt 4: Für k = 2 teilst du durch 0: keine Lösung, die Geraden sind parallel. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: Nur „x = 4 : (k − 2)“ hinschreiben ist unvollständig. Für k = 2 ist das Teilen verboten, es gibt keine Lösung.

### Lernkarte 9: „Sachaufgaben mit zwei Unbekannten“
Einstieg: Auf einem Hof zählst du 10 Köpfe und 28 Beine, nur Hühner und Kaninchen. Wie viele sind es von jeder Sorte? So eine Textaufgabe ist eine Sachaufgabe.
Regel: Für jede gesuchte Größe eine Variable, für jede Angabe eine Gleichung. Dann lösen und im Satz antworten.
Wörter: Sachaufgabe: eine Rechenaufgabe als Geschichte; Variable: ein Buchstabe für eine gesuchte Zahl, hier x und y
Schritt 1: Variable festlegen: x Hühner, y Kaninchen.
Schritt 2: Köpfe: x + y = 10. Beine: 2x + 4y = 28.
Schritt 3: Beine minus zweimal Köpfe: 2y = 8, also y = 4.
Schritt 4: Dann ist x = 6. Antwort: 6 Hühner und 4 Kaninchen. [Tabelle:  / Hühner / Kaninchen / zusammen; Köpfe / 6 / 4 / 10; Beine / 12 / 16 / 28]
Typischer Fehler: Die Beine-Gleichung ist nicht x + y = 28: Ein Huhn hat 2 Beine, ein Kaninchen 4.
