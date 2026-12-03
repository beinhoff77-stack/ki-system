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

## Aufgabe VT9-001
Das Zahlenpaar (−1 | 4) ist die Lösung des Gleichungssystems I: a · x + y = 1 und II: x − b · y = −9. Welche Zahlen sind a und b?
Felder zum Ausfüllen: a = □, b = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-002
Ein Kind prüft, ob (2 | 4) eine Lösung von I: x + y = 6 und II: 3x − y = 1 ist. In welcher Zeile steckt der erste Fehler, und wie viele der beiden Gleichungen muss ein Lösungspaar erfüllen?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: In I: 2 + 4 = 6. Das stimmt.
Zeile 2: In II: 3 · 2 − 4 = 2, nicht 1. Das stimmt nicht.
Zeile 3: Eine stimmende Gleichung genügt.
Zeile 4: Also ist (2 | 4) die Lösung.
Felder zum Ausfüllen: Fehler in Zeile □, nötig sind □ Gleichungen  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-003
Ein Kiosk: 1 Eis und 1 Wasser kosten 3 €, 2 Eis und 1 Wasser kosten 5 €. Mia rät, dass ein Eis und ein Wasser je 1,50 € kosten. Hat Mia recht?
A) Ja, denn 1,50 € und 1,50 € geben die 3 € aus der ersten Angabe.
B) Nein, denn bei ihren Preisen kosten 1 Eis und 1 Wasser 3,50 € statt 3 €.
C) Ja, denn es genügt, wenn die Preise zu einer der beiden Angaben passen.
D) Nein, denn bei ihren Preisen kosten 2 Eis und 1 Wasser 4,50 € statt 5 €.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT9-004
Für das System I: x + y = 8, II: 2x − y = 1 hat jemand vier Paare eingesetzt und nur die linken Seiten ausgerechnet. Welches Paar ist die Lösung?
[Tabelle unter dem Text]
Paar | I: x + y | II: 2x − y
(2 | 6) | 8 | −2
(3 | 5) | 8 | 1
(4 | 4) | 8 | 4
(5 | 3) | 8 | 7
A) (3 | 5)
B) (2 | 6)
C) (4 | 4)
D) (5 | 3)
Antwortformat: ein Buchstabe A–D

## Aufgabe VT9-005
Mia sagt: „Jedes Paar, das I: x + y = 6 erfüllt, ist auch eine Lösung des Systems mit II: x − y = 2.“ Welches Paar zeigt, dass Mia nicht recht hat?
A) (4 | 2)
B) (3 | 1)
C) (2 | 3)
D) (5 | 1)
Antwortformat: ein Buchstabe A–D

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

## Aufgabe VT9-007
Ein Kind löst I: 2x + y = 8, II: y = x − 1 grafisch. In welcher Zeile steckt der erste Fehler, und wie lautet I richtig umgestellt?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: I nach y umgestellt: y = 8 + 2x.
Zeile 2: II steht schon da: y = x − 1.
Zeile 3: Die Geraden schneiden sich bei (−9 | −10).
Zeile 4: Also ist L = {(−9 | −10)}.
Felder zum Ausfüllen: Fehler in Zeile □, richtig: y = □x + □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 3 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-008
Das Bild zeigt eine Gerade mit zwei markierten Punkten. Welche Gleichung gehört zu ihr?
[Bild: Koordinatensystem, x von -2 bis 6, y von -2 bis 6. Gezeichnet ist eine Gerade. Gitterpunkte der Geraden, die im Bild liegen: (-2 | 6), (-1 | 5), (0 | 4), (1 | 3), (2 | 2), (3 | 1), (4 | 0), (5 | -1), (6 | -2). Markiert sind: (0 | 4), (4 | 0). Im echten Bild ist das eine Zeichnung.]
A) x + y = 4
B) x − y = 4
C) y − x = 4
D) 2x + y = 4
Antwortformat: ein Buchstabe A–D

## Aufgabe VT9-009
Die Tabelle zeigt für zwei Geraden I und II die y-Werte an einigen Stellen x. Welchen y-Wert hat der Schnittpunkt der beiden Geraden?
[Tabelle unter dem Text]
x | 0 | 1 | 2 | 3 | 4 | 5
y bei I | 1 | 2 | 3 | 4 | 5 | 6
y bei II | 7 | 6 | 5 | 4 | 3 | 2
Antwortformat: eine Zahl

## Aufgabe VT9-010
Ben zeichnet I: y = −x + 5 und II: y = 2x − 2 und liest den Schnittpunkt S(2 | 3) ab. Lea rechnet zur Kontrolle nach. Was findet sie?
A) S liegt auf II, aber auf I liegt S nicht; Ben hat zu grob abgelesen.
B) S liegt auf beiden Geraden; Ben hat richtig abgelesen.
C) S liegt auf I, aber auf II liegt S nicht; Ben hat zu grob abgelesen.
D) S liegt auf keiner der beiden Geraden; Ben hat die Geraden falsch gezeichnet.
Antwortformat: ein Buchstabe A–D

### Lernkarte 3: „Einsetzungsverfahren“
Einstieg: Manchmal steht eine Angabe schon fertig da: Ein Stift kostet 1 € weniger als zwei Hefte. Diesen Term setzt du für y in die andere Gleichung. Das heißt Einsetzungsverfahren.
Regel: Steht y = … schon da, setzt du diesen Term ein. Dann bleibt eine Gleichung mit nur x.
Wörter: Einsetzungsverfahren: den Term für y in die andere Gleichung einsetzen; Term: ein Rechenausdruck, z. B. 2x − 1
Schritt 1: I: y = 2x − 1. II: 3x + y = 9.
Schritt 2: Den Term in II einsetzen, mit Klammer: 3x + (2x − 1) = 9.
Schritt 3: Zusammenfassen: 5x − 1 = 9, also 5x = 10 und x = 2.
Schritt 4: x = 2 in I: y = 3. Also L = {(2 | 3)}. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: Die Klammer zählt: 3x − (2x − 1) = 3x − 2x + 1. Ohne Klammer stünde dort fälschlich − 1.

## Aufgabe VT9-011
Beim Einsetzungsverfahren wird y = 2x + 1 in II: a · x + y = 21 eingesetzt. Danach steht dort 5x + 1 = 21. Wie groß ist a, und wie lautet die Lösung (x | y)?
Felder zum Ausfüllen: a = □; L = {(□ | □)}  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 3 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-012
Ein Kind löst I: y = 4x − 5, II: x + y = 10 mit dem Einsetzungsverfahren. In welcher Zeile steckt der erste Fehler, und wie lautet die Lösung richtig?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: In II für y einsetzen: x + (4x − 5) = 10.
Zeile 2: Zusammenfassen: 5x − 5 = 10, also 5x = 15.
Zeile 3: Daraus folgt x = 3.
Zeile 4: y = 4 · 3 − 5 = 7.
Zeile 5: Also ist L = {(7 | 3)}.
Felder zum Ausfüllen: Fehler in Zeile □, richtig: L = {(□ | □)}  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 3 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-013
Tim setzt in I: y = 2x + 1 und II: x + y = 10 den Term 2x + 1 für y in II ein. Lea stellt II nach y um (y = 10 − x) und setzt das in I ein. Wer kommt auf die richtige Lösung?
A) Nur Tim, denn bei ihm steht y schon allein da.
B) Es gelingt beiden, denn beide Wege führen auf x = 3 und y = 7.
C) Nur Lea, denn sie hat II nach y umgestellt.
D) Keinem von beiden, denn sie setzen in verschiedene Gleichungen ein.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT9-014
Mit x = Alter von Ben und y = Alter von Lea gilt: I: y = x + 4 und II: x + y = 30 (Alter in Jahren). Wie alt ist Ben?
Antwortformat: eine Zahl (Einheit Jahre)

## Aufgabe VT9-015
Gegeben: I: y = 5 − 2x, II: 4x − 3y = 7. Setzt man I in II ein, welche Gleichung entsteht?
A) 4x − 3 · 5 − 2x = 7
B) 4x − (5 − 2x) = 7
C) 4x − 3 · (5 + 2x) = 7
D) 4x − 3 · (5 − 2x) = 7
Antwortformat: ein Buchstabe A–D

### Lernkarte 4: „Gleichsetzungsverfahren“
Einstieg: Verleih A kostet 10 € plus 2 € pro Stunde, Verleih B 4 € plus 4 € pro Stunde. Wann kosten beide gleich viel? Dann ist Preis A gleich Preis B: Gleichsetzungsverfahren.
Regel: Steht zweimal y = …, setzt du die Terme gleich. Dann x ausrechnen und für y einsetzen.
Wörter: Gleichsetzungsverfahren: die beiden Terme für y gleichsetzen; Zahlenpaar: die Lösung (x | y), hier Stunden und Preis
Schritt 1: A: y = 2x + 10. B: y = 4x + 4.
Schritt 2: Gleich viel heißt gleichsetzen: 2x + 10 = 4x + 4.
Schritt 3: 2x und 4 abziehen: 6 = 2x, also x = 3. [Bild, hier nur als Text wiedergegeben]
Schritt 4: y = 2 · 3 + 10 = 16. Das Zahlenpaar ist (3 | 16). [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: Mit x = 3 ist nicht Schluss: Die Lösung ist ein Zahlenpaar. Erst y = 16 sagt, was die 3 Stunden kosten.

## Aufgabe VT9-016
Zwei Handwerker: A verlangt y = 35x + 20, B verlangt y = 25x + b (x Stunden, y Preis in €). Bei 3 Stunden kosten beide gleich viel. Wie groß ist b, und wie viel € kosten beide dann?
Felder zum Ausfüllen: b = □; Preis □ €  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-017
Ein Kind löst I: y = 4x − 3, II: y = x + 6 mit dem Gleichsetzungsverfahren. In welcher Zeile steckt der erste Fehler, und wie lautet die Lösung richtig?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: Gleichsetzen: 4x − 3 = x + 6.
Zeile 2: x abziehen: 3x − 3 = 6.
Zeile 3: Die −3 auf die rechte Seite: 3x = 6 − 3 = 3.
Zeile 4: Also x = 1 und y = 1 + 6 = 7.
Felder zum Ausfüllen: Fehler in Zeile □, richtig: (□ | □)  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 3 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-018
Verleih A kostet y = 6x + 12, Verleih B kostet y = 9x + 3 (x Stunden, y Preis in €). Man löst die Gleichung 6x + 12 = 9x + 3 und erhält x = 3. Was gibt dieses x an?
A) Die Stundenzahl, bei der beide Verleihe gleich viel kosten.
B) Den Preis, den beide Verleihe bei 3 Stunden haben.
C) Die Grundgebühr, die beide Verleihe gemeinsam haben.
D) Den Preis pro Stunde, den beide Verleihe gemeinsam haben.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT9-019
Ben startet 40 m vor Lena. Nach x Sekunden ist Ben bei y = 3x + 40 und Lena bei y = 5x (y in Metern). Nach wie vielen Sekunden holt Lena Ben ein?
Antwortformat: eine Zahl (Einheit s)

## Aufgabe VT9-020
Die Geraden I: y = 2x + 1 und II: y = 4x − 5 schneiden sich in S. Für welche Zahl c geht auch III: y = −x + c durch S?
Antwortformat: eine Zahl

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
Gegeben: I: 3x + 4y = 18, II: 5x − 2y = 4. Man multipliziert II mit einer Zahl, damit vor y Gegenzahlen stehen, und addiert dann. Mit welcher Zahl wird II multipliziert, welche Zahl steht dann rechts, und wie groß ist x?
Felder zum Ausfüllen: II mal □; rechts □; x = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 3 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-022
Ein Kind löst I: x + 2y = 11, II: 3x − 2y = 1 mit dem Additionsverfahren. In welcher Zeile steckt der erste Fehler, und wie groß ist x richtig?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: Vor y stehen 2 und −2: Das sind Gegenzahlen.
Zeile 2: Addieren: x + 3x = 4x, und 2y − 2y = 0.
Zeile 3: Rechts: 11 − 1 = 10, also 4x = 10.
Zeile 4: Das gibt x = 2,5.
Felder zum Ausfüllen: Fehler in Zeile □, richtig: x = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-023
Gegeben: I: 3x + 2y = 7, II: x − y = 1. II soll so umgeformt werden, dass beim Addieren mit I die Variable y wegfällt. Welche Umformung ist richtig gerechnet und erreicht das?
A) II mal 2: 2x − 2y = 1
B) II mal −2: −2x − 2y = −2
C) II mal 3: 3x − 3y = 3
D) II mal 2: 2x − 2y = 2
Antwortformat: ein Buchstabe A–D

## Aufgabe VT9-024
Beim Additionsverfahren werden I: 4x + 5y = 23 und II: a · x − 5y = 7 addiert. Es entsteht die Gleichung 10x = 30. Wie groß ist a?
Antwortformat: eine Zahl

## Aufgabe VT9-025
Ben sagt: „Wenn man zwei Gleichungen einfach addiert, fällt immer eine Variable weg.“ Bei welchem System stimmt das nicht?
A) I: x + y = 4 und II: x − y = 2
B) I: 2x + 3y = 5 und II: 4x + 3y = 1
C) I: 3x + 2y = 7 und II: −3x + 5y = 4
D) I: x − 4y = 1 und II: 2x + 4y = 8
Antwortformat: ein Buchstabe A–D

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
Für jedes System soll das geschickteste Verfahren gewählt werden: 1 = Gleichsetzen, 2 = Einsetzen, 3 = Addieren. Welche Zahl gehört zu A, B und C?
[Tabelle unter dem Text]
System | I | II
A | y = 4x − 1 | y = −x + 9
B | 2x + y = 7 | 3x − y = 8
C | y = 5 − 2x | 4x + 3y = 9
Felder zum Ausfüllen: A: □, B: □, C: □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 3 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-027
Ein Kind wählt ein Verfahren für I: y = 2x − 3, II: 3x + 2y = 12. In welcher Zeile steckt der erste Fehler, und welches Verfahren ist geschickt (1 = Gleichsetzen, 2 = Einsetzen, 3 = Addieren)?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: In I steht y allein, in II steht auch y.
Zeile 2: Beide Gleichungen enthalten y, also setze ich gleich.
Zeile 3: Ich schreibe 2x − 3 = 3x + 2y.
Zeile 4: Dann habe ich noch eine Gleichung mit x und y.
Felder zum Ausfüllen: Fehler in Zeile □, geschickt ist □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-028
Gegeben: I: 2x + y = 10, II: 2x − y = 2. Welche Aussage über das geschickteste Verfahren stimmt?
A) Gleichsetzen, denn in beiden Gleichungen steht 2x.
B) Einsetzen, denn in I steht y schon allein.
C) Addieren, denn y und −y sind Gegenzahlen.
D) Gleichsetzen, denn beide Gleichungen enthalten y.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT9-029
Bei wie vielen der vier Systeme stehen vor x oder vor y schon Gegenzahlen, sodass man sofort addieren kann?
[Tabelle unter dem Text]
System | I | II
A | 3x + y = 5 | 2x − y = 0
B | y = x + 1 | y = 2x
C | 4x + 3y = 1 | 4x − 3y = 2
D | x + 2y = 3 | 3x + 2y = 5
Antwortformat: eine Zahl

## Aufgabe VT9-030
Gegeben: I: x + y = 8, II: 2x + y = 11. Lena sagt: „Man kann hier auch addieren, wenn man zuerst I mit −1 multipliziert.“ Was stimmt?
A) Ja: −x − y = −8 zu II addiert ergibt x = 3.
B) Ja: −x − y = −8 zu II addiert ergibt y = 3.
C) Nein: vor y stehen in I und II gleiche Zahlen, also Gegenzahlen.
D) Nein: Mal −1 verändert die Lösung des Systems.
Antwortformat: ein Buchstabe A–D

### Lernkarte 7: „Wie viele Lösungen hat das System?“
Einstieg: Zwei Sonnenblumen wachsen beide 2 cm pro Tag, eine ist 4 cm größer. Sie werden nie gleich groß. Dann hat das Gleichungssystem keine Lösung.
Regel: Fällt x weg, entscheidet der Rest: falsch heißt keine Lösung. Wahr, wie 0 = 0, heißt unendlich viele.
Wörter: parallel: gleich steil – die Geraden treffen sich nie; unendlich viele Lösungen: beide Gleichungen beschreiben dieselbe Gerade
Schritt 1: I: y = 2x + 1, II: y = 2x − 3.
Schritt 2: Gleichsetzen: 2x + 1 = 2x − 3. 2x abziehen: 1 = −3.
Schritt 3: Das ist falsch. Die Geraden sind parallel: keine Lösung.
Schritt 4: Kommt dagegen 0 = 0 heraus, gibt es unendlich viele Lösungen. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: Bei 0 = 0 ist nicht x = 0 die Lösung. Die Aussage stimmt immer: Es gibt unendlich viele Lösungen.

## Aufgabe VT9-031
System A: I: y = 3x + 4, II: y = a · x + 7. System B: I: y = 3x + 4, II: y = 3x + b. Für welche Zahl a hat System A keine Lösung, und für welche Zahl b hat System B unendlich viele Lösungen?
Felder zum Ausfüllen: a = □; b = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-032
Ein Kind löst I: y = 2x − 4, II: y = 2x + 3 durch Gleichsetzen. In welcher Zeile steckt der erste Fehler?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: Gleichsetzen: 2x − 4 = 2x + 3.
Zeile 2: 2x abziehen: −4 = 3.
Zeile 3: Das ist eine falsche Aussage, also gibt es unendlich viele Lösungen.
Zeile 4: Die beiden Geraden liegen also aufeinander.
A) In Zeile 2, weil man 2x nicht auf beiden Seiten abziehen darf.
B) In Zeile 1, weil man bei y = … nicht gleichsetzen darf.
C) In Zeile 4, weil die beiden Geraden verschieden steil sind.
D) In Zeile 3, weil eine falsche Aussage bedeutet: keine Lösung.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT9-033
Die Gerade I hat die Gleichung y = 2x + 1. Gleichung II soll so gewählt werden, dass das System keine Lösung hat. Welche Gleichung passt?
A) y = 2x + 1
B) y = 2x − 3
C) y = 3x + 1
D) y = −2x + 1
Antwortformat: ein Buchstabe A–D

## Aufgabe VT9-034
Im Bild liegen vier Geraden A, B, C und D. Wie viele der sechs möglichen Paare von Geraden bilden ein System ohne Lösung?
[Bild: Koordinatensystem, x von -4 bis 5, y von -5 bis 6. Gezeichnet ist eine Gerade „A“. Gitterpunkte der Geraden, die im Bild liegen: (-4 | -3), (-3 | -2), (-2 | -1), (-1 | 0), (0 | 1), (1 | 2), (2 | 3), (3 | 4), (4 | 5), (5 | 6). Gezeichnet ist eine Gerade „B“. Gitterpunkte der Geraden, die im Bild liegen: (-3 | -5), (-2 | -4), (-1 | -3), (0 | -2), (1 | -1), (2 | 0), (3 | 1), (4 | 2), (5 | 3). Gezeichnet ist eine Gerade „C“. Gitterpunkte der Geraden, die im Bild liegen: (-3 | 6), (-2 | 5), (-1 | 4), (0 | 3), (1 | 2), (2 | 1), (3 | 0), (4 | -1), (5 | -2). Gezeichnet ist eine Gerade „D“. Gitterpunkte der Geraden, die im Bild liegen: (-4 | 3), (-3 | 2), (-2 | 1), (-1 | 0), (0 | -1), (1 | -2), (2 | -3), (3 | -4), (4 | -5). Im echten Bild ist das eine Zeichnung.]
Antwortformat: eine Zahl

## Aufgabe VT9-035
Jonas sagt: „Wenn beide Geraden gleich steil sind, hat das System keine Lösung.“ Welches System zeigt, dass das nicht stimmt?
A) I: y = 2x + 1 und II: y = 2x − 5
B) I: y = x und II: y = −x
C) I: y = 3x + 1 und II: y = 3x + 1
D) I: y = 4x + 1 und II: y = 4x + 2
Antwortformat: ein Buchstabe A–D

### Lernkarte 8: „Lösungen, die vom Parameter abhängen“
Einstieg: Taxi A kostet 4 € Grundgebühr und 2 € pro Kilometer. Taxi B hat keine Grundgebühr, aber k € pro Kilometer. Ab wann sind beide gleich teuer? Das hängt von k ab.
Regel: Vor dem Teilen prüfen: Wann ist der Term mit k gleich 0? Dann gibt es keine Lösung.
Wörter: Schnittpunkt: die Stelle, an der beide Taxis gleich viel kosten; durch 0: durch null teilen ist verboten; dann gibt es keine Lösung
Schritt 1: Gleich teuer: 2x + 4 = kx, also (k − 2) · x = 4.
Schritt 2: Lösung: x = 4 : (k − 2).
Schritt 3: Für k = 4: x = 4 : 2 = 2. Schnittpunkt bei 2 km. [Bild, hier nur als Text wiedergegeben]
Schritt 4: Für k = 2 teilst du durch 0: keine Lösung, die Geraden sind parallel. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: Nur „x = 4 : (k − 2)“ hinschreiben ist unvollständig. Für k = 2 ist das Teilen verboten, es gibt keine Lösung.

## Aufgabe VT9-036
Taxi A: y = 3x + 6, Taxi B: y = k · x (x in km, y in €). Gleichsetzen führt auf (k − 3) · x = 6, also x = 6 : (k − 3). Wie groß ist x für k = 9? Für welches k gibt es keine Lösung? Für welches k ist x = 2?
Felder zum Ausfüllen: x = □; k = □; k = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 3 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-037
Ein Kind löst I: y = 5x − 3, II: y = k · x + 7 durch Gleichsetzen. In welcher Zeile steckt der erste Fehler, und für welche Zahl k gibt es richtig keine Lösung?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: 5x − 3 = kx + 7.
Zeile 2: kx abziehen und 3 addieren: 5x − kx = 10.
Zeile 3: x ausklammern: (5 + k) · x = 10.
Zeile 4: Also x = 10 : (5 + k).
Felder zum Ausfüllen: Fehler in Zeile □, keine Lösung bei k = □  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-038
Die Tabelle zeigt die Lösung x der Gleichung (k − 2) · x = 12 für einige Werte von k. Was gehört in das Feld mit dem Fragezeichen für k = 2?
[Tabelle unter dem Text]
k | 8 | 6 | 5 | 4 | 3 | 2
x | 2 | 3 | 4 | 6 | 12 | ?
A) Dort steht 24, denn bei kleinerem k wird x größer.
B) Dort steht „keine Lösung“, denn 0 · x = 12 ist falsch.
C) Dort steht 0, denn k − 2 ist dort 0.
D) Dort steht 12, denn bei k = 2 ändert sich nichts.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT9-039
Die Geraden y = 2x + 1 und y = k · x − 3 schneiden sich bei x = 4. Wie groß ist k?
Antwortformat: eine Zahl

## Aufgabe VT9-040
Taxi A kostet y = 3x + 5, Taxi B kostet y = k · x (x in km, y in €). Beim Gleichsetzen entsteht (k − 3) · x = 5. Was bedeutet das für k = 3, also wenn beide Preise je km um gleich viel steigen?
A) Die Taxis sind bei 5 km gleich teuer, denn dann ist x = 5 : (k − 3).
B) Die Taxis sind bei jeder Strecke gleich teuer, denn beide Preise wachsen um gleich viel je km.
C) Die Taxis haben bei jeder Strecke verschiedene Preise, denn B ist immer genau 5 € billiger als A.
D) Die Taxis sind bei 0 km gleich teuer, denn dann ist die Grundgebühr gleich.
Antwortformat: ein Buchstabe A–D

### Lernkarte 9: „Sachaufgaben mit zwei Unbekannten“
Einstieg: Auf einem Hof zählst du 10 Köpfe und 28 Beine, nur Hühner und Kaninchen. Wie viele sind es von jeder Sorte? So eine Textaufgabe ist eine Sachaufgabe.
Regel: Für jede gesuchte Größe eine Variable, für jede Angabe eine Gleichung. Dann lösen und im Satz antworten.
Wörter: Sachaufgabe: eine Rechenaufgabe als Geschichte; Variable: ein Buchstabe für eine gesuchte Zahl, hier x und y
Schritt 1: Variable festlegen: x Hühner, y Kaninchen.
Schritt 2: Köpfe: x + y = 10. Beine: 2x + 4y = 28.
Schritt 3: Beine minus zweimal Köpfe: 2y = 8, also y = 4.
Schritt 4: Dann ist x = 6. Antwort: 6 Hühner und 4 Kaninchen. [Tabelle:  / Hühner / Kaninchen / zusammen; Köpfe / 6 / 4 / 10; Beine / 12 / 16 / 28]
Typischer Fehler: Die Beine-Gleichung ist nicht x + y = 28: Ein Huhn hat 2 Beine, ein Kaninchen 4.

## Aufgabe VT9-041
Eine Gruppe hat 24 Personen. Erwachsene zahlen 5 € Eintritt, Kinder 3 €. Zusammen werden 100 € bezahlt. Wie viele Erwachsene sind es, und wie viel € haben die Kinder zusammen bezahlt?
Felder zum Ausfüllen: Erwachsene: □, Kinder zahlen zusammen □ €  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-042
Ein Kind löst: 3 Hefte und 2 Blöcke kosten 7 €, 1 Heft und 3 Blöcke kosten auch 7 €. In welcher Zeile steckt der erste Fehler, und wie lautet II richtig?
[Tabelle unter dem Text, Zeile | Das Kind schreibt]
Zeile 1: Ein Heft kostet x €, ein Block y €.
Zeile 2: I: 3x + 2y = 7.
Zeile 3: II: 3x + y = 7.
Zeile 4: Dann löse ich I und II.
Felder zum Ausfüllen: Fehler in Zeile □, richtig: II: x + □y = 7  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT9-043
Mit x = Zahl der Kinder und y = Zahl der Erwachsenen gilt I: x + y = 5 und II: 2x + 3y = 12. Welche Geschichte passt dazu?
A) 5 Personen zahlen zusammen 12 €; ein Kind zahlt 3 €, ein Erwachsener 2 €.
B) 5 Personen zahlen zusammen 12 €; ein Kind zahlt 2 €, ein Erwachsener 3 €.
C) 12 Personen zahlen zusammen 5 €; ein Kind zahlt 2 €, ein Erwachsener 3 €.
D) 5 Personen zahlen zusammen 12 €; ein Kind zahlt 2 €, ein Erwachsener 1 €.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT9-044
Ein Rechteck hat den Umfang 34 cm, das ist die Summe aller vier Seiten. Die längere Seite ist 5 cm länger als die kürzere. Wie lang ist die längere Seite?
Antwortformat: eine Zahl (Einheit cm)

## Aufgabe VT9-045
Auf einem Hof zählt Mia 10 Tiere, nur Hühner (2 Beine) und Kaninchen (4 Beine). Zusammen sind es 27 Beine. Was stimmt?
A) Es sind 7 Hühner und 3 Kaninchen, denn 7 · 2 + 3 · 4 sind 27 Beine.
B) Es sind 6 Hühner und 4 Kaninchen, denn 6 · 2 + 4 · 4 sind 27 Beine.
C) Das ist unmöglich, denn Hühner und Kaninchen haben zusammen eine gerade Zahl von Beinen.
D) Es sind 6,5 Hühner und 3,5 Kaninchen, denn 6,5 · 2 + 3,5 · 4 sind 27 Beine.
Antwortformat: ein Buchstabe A–D
