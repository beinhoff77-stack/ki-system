# Blindlösung stochastik.grundbegriffe (Klasse 8)

Du bist ein Kind der genannten Klassenstufe und löst Aufgaben nur mit dem, was in den Lernkarten (Erklärungen) und im Aufgabentext steht. Du hast keine anderen Hilfen.
Die Lernkarten stehen in der Reihenfolge, in der das Kind sie lernt. Zu jeder Aufgabe darfst du nur die Karten benutzen, die VOR ihr im Paket stehen (Bilder der Karten sind hier nicht abgedruckt, ihr Schritt-Text steht da).
Für JEDE Aufgabe gib an:
1. antwort (Format siehe „Antwortformat“ unter der Aufgabe),
2. unbekannte_woerter: jedes Wort oder Zeichen, das du aus den Lernkarten nicht kennst oder nicht verstehst (leere Liste, wenn keins),
3. zweite_lesart: jede zweite mögliche Lesart des Textes oder der Optionen, bei der eine andere Antwort herauskäme (leerer Text, wenn keine),
4. lesen: „einmal“, wenn du die Aufgabe beim ersten Lesen verstanden hast, „zweimal“, wenn du sie zweimal lesen musstest,
5. unsicher: warum du dir bei der Antwort unsicher bist (leerer Text, wenn sicher).
Ausgabe: genau EIN JSON-Objekt, Schlüssel = Kennung, z. B.
{"VT4-001": {"antwort": "B", "unbekannte_woerter": [], "zweite_lesart": "", "lesen": "einmal", "unsicher": ""},
 "VT4-002": {"antwort": 7.5, ...}, "VT4-003": {"antwort": [3, -4], ...}}
Antwortformate: Auswahl = ein Buchstabe A, B, C oder D. Zahl = eine Zahl (Dezimalkomma oder -punkt, nur die Zahl, ohne Einheit). Lücken = JSON-Liste mit je einer Zahl pro Feld □, in der Reihenfolge von links nach rechts und von oben nach unten (auch Negatives, z. B. [2, -4]).

Ziel des Themas: Zufallsexperimente beschreiben, relative Häufigkeiten bestimmen und Laplace-Wahrscheinlichkeiten berechnen; das Gesetz der großen Zahlen verstehen.
Merke: Ω = alle Ergebnisse, Ereignis = Teilmenge von Ω. | Relative Häufigkeit = absolute Häufigkeit : Anzahl der Versuche. | Laplace: P(E) = günstige : alle (nur bei gleich wahrscheinlichen Ergebnissen). | P(Ē) = 1 − P(E).

### Lernkarte 1: „Ergebnis, Ergebnisraum, Ereignis“
Einstieg: Beim Spieleabend würfelt Lena. Sie weiß vorher nicht, welche Zahl kommt, aber möglich sind 1 bis 6. So ein Vorgang heißt Zufallsexperiment.
Regel: Erst alle Ergebnisse in Ω aufschreiben. Dann für das Ereignis die passenden heraussuchen.
Wörter: Zufallsexperiment: ein Vorgang, dessen Ausgang man nicht vorhersagen kann; Ergebnisraum Ω: alle möglichen Ergebnisse, hier 1 bis 6; Ereignis: eine Auswahl von Ergebnissen, z. B. „mehr als 4“
Schritt 1: Möglich sind 1 bis 6: Ergebnisraum Ω = {1; 2; 3; 4; 5; 6}.
Schritt 2: Lena gewinnt bei mehr als 4 Augen. Das ist das Ereignis E.
Schritt 3: Mehr als 4 sind nur 5 und 6: E = {5; 6}. [Tabelle: mehr als 4? / nein / nein / nein / nein / ja / ja]
Typischer Fehler: Zwei Münzwürfe haben nicht 3 Ergebnisse. WZ und ZW sind verschieden – der Baum zeigt vier Wege.

## Aufgabe VT4-066
Ein Würfel wird zweimal geworfen. Die Reihenfolge zählt: „erst 1, dann 2“ ist ein anderes Ergebnis als „erst 2, dann 1“. Das Ereignis E heißt „Die Augensumme ist 7“. Wie viele Ergebnisse gehören zu E?
Antwortformat: eine Zahl

## Aufgabe VT4-067
Ein Kind beschreibt zweimal Münzwurf (W = Wappen, Z = Zahl).
Zeile 1: Mögliche Ausgänge: WW, WZ, ZZ.
Zeile 2: Das sind 3 Ergebnisse.
Zeile 3: E heißt „genau einmal Zahl“, also E = {WZ}.
Zeile 4: E hat 1 Ergebnis.
In welcher Zeile steckt der erste Fehler, und wie viele Ergebnisse hat E richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ Ergebnisse  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT4-068
Ein Würfel wird einmal geworfen. Was ist der Unterschied zwischen den Ereignissen „mindestens 5“ und „mehr als 5“?
A) „Mindestens 5“ und „mehr als 5“ sind beide {5; 6}.
B) „Mindestens 5“ ist {6}, „mehr als 5“ ist {5; 6}.
C) „Mindestens 5“ ist {1; 2; 3; 4; 5}, „mehr als 5“ ist {6}.
D) „Mindestens 5“ ist {5; 6}, „mehr als 5“ ist {6}.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-069
Bei einem Würfelwurf ist ein Ereignis E = {2; 4; 6}. Welche Beschreibung passt zu E?
A) Die Augenzahl ist gerade.
B) Die Augenzahl ist größer als 1.
C) Die Augenzahl ist kleiner als 7.
D) Die Augenzahl ist durch 3 teilbar.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-070
Ein Würfel wird zweimal geworfen, die Reihenfolge zählt. Das Ereignis E heißt „mindestens eine Sechs“. Wie viele Ergebnisse gehören zu E?
Antwortformat: eine Zahl

### Lernkarte 2: „Relative Häufigkeit“
Einstieg: Lena hat 50-mal gewürfelt und 12-mal eine Sechs bekommen. Ist das viel? Das zeigt erst der Anteil an allen Würfen, die relative Häufigkeit.
Regel: Relative Häufigkeit = absolute Häufigkeit : Anzahl der Versuche. Sie liegt immer zwischen 0 und 1.
Wörter: absolute Häufigkeit: wie oft etwas vorkam, hier 12; relative Häufigkeit: der Anteil: absolute Häufigkeit : Anzahl der Versuche
Schritt 1: 12 Sechsen: Das ist die absolute Häufigkeit.
Schritt 2: Für den Anteil teilst du durch alle Würfe: 12 : 50.
Schritt 3: Die relative Häufigkeit ist 0,24 = 24 %. [Bild, hier nur als Text wiedergegeben]
Typischer Fehler: Die relative Häufigkeit ist nicht 12. Das ist die absolute Häufigkeit; relativ heißt im Vergleich zu allen 50 Würfen.

## Aufgabe VT4-071
Lena würfelt 50-mal und bekommt 12 Sechsen. Danach würfelt sie noch 150-mal und bekommt 18 Sechsen. Wie groß ist die relative Häufigkeit der Sechs bei allen Würfen zusammen?
Antwortformat: eine Zahl

## Aufgabe VT4-072
In einer Klasse mit 20 Kindern fahren 5 mit dem Rad zur Schule.
Zeile 1: 5 ist die absolute Häufigkeit.
Zeile 2: Die relative Häufigkeit ist 20 : 5 = 4.
Zeile 3: Das ist mehr als 1, also fahren alle mit dem Rad.
Zeile 4: Die relative Häufigkeit ist 400 %.
In welcher Zeile steckt der erste Fehler, und wie viel Prozent sind es richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ %  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT4-073
In Klasse A haben 6 von 20 Kindern ein Haustier, in Klasse B 8 von 40 Kindern. In welcher Klasse ist der Anteil größer?
A) In Klasse B, denn dort haben 8 Kinder ein Haustier und in A nur 6.
B) In beiden gleich, denn der Unterschied der Kinderzahlen ist 20 und der der Tiere 2.
C) In Klasse B, denn dort sind mehr Kinder in der Klasse und es gibt mehr Haustiere.
D) In Klasse A, denn 6 von 20 ist ein größerer Anteil als 8 von 40.
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-074
Bei 50 Würfen kam 12-mal eine Sechs. Wie viele Sechsen müssten bei 200 Würfen kommen, damit die relative Häufigkeit gleich bleibt?
Antwortformat: eine Zahl

## Aufgabe VT4-075
Lea sagt: „Eine relative Häufigkeit kann nicht größer als 1 sein.“ Warum stimmt das?
A) Weil man bei der relativen Häufigkeit immer durch 100 teilt.
B) Weil die absolute Häufigkeit kleiner oder gleich der Zahl der Versuche ist.
C) Weil bei mehr Versuchen die relative Häufigkeit kleiner wird.
D) Weil die absolute Häufigkeit nur 0 oder 1 sein kann.
Antwortformat: ein Buchstabe A–D

### Lernkarte 3: „Laplace-Wahrscheinlichkeit“
Einstieg: In der Lostrommel liegen 3 rote, 5 blaue und 2 grüne Kugeln, gut gemischt. Jede Kugel hat dieselbe Chance. Dann kannst du die Wahrscheinlichkeit für „rot“ ausrechnen.
Regel: P = günstige : alle Ergebnisse. Das gilt nur, wenn alle gleich wahrscheinlich sind.
Wörter: Wahrscheinlichkeit: wie groß die Chance ist, als Zahl von 0 bis 1; günstig: passend zum Ereignis, hier: rot; P(rot): die Wahrscheinlichkeit für „rot“
Schritt 1: Günstig für „rot“ sind die 3 roten Kugeln.
Schritt 2: Möglich sind alle 3 + 5 + 2 = 10 Kugeln.
Schritt 3: Also ist P(rot) = 3/10 = 0,3.
Typischer Fehler: P(rot) ist nicht 3/7, also rot zu nicht-rot. Im Nenner stehen alle 10 Kugeln: 3/10.

### Lernkarte 4: „Ist es ein Laplace-Experiment?“
Einstieg: Ein Glücksrad hat drei Felder, aber Feld A ist halb so groß wie das ganze Rad. Hat trotzdem jedes Feld die Chance 1/3? Nur bei gleichen Chancen ist es ein Laplace-Experiment.
Regel: Laplace heißt: alle Ergebnisse gleich wahrscheinlich. Unterschiedlich große Felder sind kein Laplace-Experiment.
Wörter: Laplace-Experiment: alle Ergebnisse haben dieselbe Chance
Schritt 1: Feld A hat 180°, B und C haben je 90°.
Schritt 2: A ist doppelt so groß wie B. Der Zeiger bleibt öfter auf A stehen.
Schritt 3: Also kein Laplace-Experiment: P(A) = 180/360 = 1/2.
Typischer Fehler: Drei Felder bedeuten nicht automatisch je 1/3. Das gilt nur bei gleich großen Feldern wie hier.

### Lernkarte 5: „Das Gegenereignis“
Einstieg: Lena darf keine Sechs würfeln, sonst muss sie zurück. Statt „1, 2, 3, 4 oder 5“ zu zählen, rechnet sie: alles außer der Sechs. Das heißt Gegenereignis.
Regel: P(Ē) = 1 − P(E). Nutze das, wenn „nicht E“ leichter zu zählen ist.
Wörter: Gegenereignis Ē: „nicht E“: alle Ergebnisse, die nicht zu E gehören; P(E): die Wahrscheinlichkeit von E
Schritt 1: E heißt „Sechs würfeln“, also P(E) = 1/6.
Schritt 2: Das Gegenereignis Ē heißt „keine Sechs“. [Tabelle: E: Sechs / – / – / – / – / – / ✓; Ē: keine / ✓ / ✓ / ✓ / ✓ / ✓ / –]
Schritt 3: Zusammen ergeben beide 1: P(Ē) = 1 − 1/6 = 5/6.
Typischer Fehler: Das Gegenteil von „mindestens eine Sechs“ ist nicht „höchstens eine“, sondern „keine Sechs“.

### Lernkarte 6: „Gesetz der großen Zahlen“
Einstieg: Wirfst du eine Münze 10-mal, kommt vielleicht 7-mal Wappen. Bei 1000 Würfen liegt der Anteil fast immer nahe der Hälfte. Das ist das Gesetz der großen Zahlen.
Regel: Bei n Versuchen erwartest du etwa n · P Treffer. Genau vorhersagen kann man es nie.
Wörter: Gesetz der großen Zahlen: bei vielen Versuchen liegt der Anteil nahe der Wahrscheinlichkeit; erwartest: du schätzt vorher, was ungefähr herauskommt
Schritt 1: Eine Münze wird 1000-mal geworfen. P(Wappen) = 0,5.
Schritt 2: Du erwartest 1000 · 0,5 = etwa 500-mal Wappen.
Schritt 3: Es kommt zum Beispiel 488-mal. Der Anteil 0,488 liegt nahe 0,5.
Typischer Fehler: Nach fünfmal keiner Sechs ist die Sechs nicht wahrscheinlicher. Der Würfel hat kein Gedächtnis: P bleibt 1/6.

### Lernkarte 7: „Baumdiagramm und Vierfeldertafel“
Einstieg: Bei einem Schulfest wird zweimal eine Münze geworfen. Wie viele Ausgänge gibt es, und wie viele davon gehören zu „mindestens einmal Zahl“? Ein Baumdiagramm oder eine Tabelle zeigt es auf einen Blick.
Regel: Im Baumdiagramm ist jeder Weg ein Ergebnis; ein Ereignis ist eine Auswahl von Wegen. In der Vierfeldertafel ergeben die vier Felder zusammen die Gesamtzahl; jede Zeile und Spalte hat ihre Summe am Rand.
Wörter: Baumdiagramm: Jede Stufe des Versuchs ist eine Verzweigung; jeder Weg ist ein Ergebnis; Vierfeldertafel: Tabelle mit zwei Merkmalen, je ja/nein, und den Summen am Rand
Schritt 1: Zweimal Münze: Wege WW, WZ, ZW, ZZ – also 4 Ergebnisse.
Schritt 2: „Mindestens einmal Zahl“ sind WZ, ZW, ZZ: 3 Wege.
Schritt 3: Vierfeldertafel: 30 Kinder, 18 mit Fahrrad, davon 10 mit Helm. Ohne Helm mit Fahrrad: 18 − 10 = 8.
Typischer Fehler: WZ und ZW als ein Ergebnis zählen: Im Baum sind das zwei verschiedene Wege.

## Aufgabe VT4-076
In einer Klasse mit 30 Kindern haben 18 ein Fahrrad und 21 einen Roller. 12 Kinder haben beides. Wie viele Kinder haben weder Fahrrad noch Roller?
Antwortformat: eine Zahl

## Aufgabe VT4-077
Ein Kind zählt die Wege im Baumdiagramm für drei Münzwürfe.
Zeile 1: Beim ersten Wurf gibt es 2 Wege.
Zeile 2: Jeder Weg teilt sich beim zweiten Wurf in zwei, also 2 · 2 = 4.
Zeile 3: Beim dritten Wurf kommen wieder 2 Wege dazu: 4 + 2 = 6.
Zeile 4: Es gibt 6 Ergebnisse.
In welcher Zeile steckt der erste Fehler, und wie viele Ergebnisse sind es richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ Ergebnisse  (Hinweis: Je Feld eine ganze Zahl.)
Antwortformat: JSON-Liste mit genau 2 Zahlen, in der Reihenfolge der Felder □

## Aufgabe VT4-078
Das Baumdiagramm für zweimal Münzwurf (W = Wappen, Z = Zahl) hat die vier Wege WW, WZ, ZW, ZZ. Welche Wege gehören zu „genau einmal Zahl“?
A) nur WZ
B) WZ, ZW und ZZ
C) WZ und ZW
D) nur ZZ
Antwortformat: ein Buchstabe A–D

## Aufgabe VT4-079
In einer Gruppe von 40 Kindern sind 25 Mädchen. 18 Kinder spielen Fußball, davon sind 10 Jungen. Wie viele Mädchen spielen nicht Fußball?
Antwortformat: eine Zahl

## Aufgabe VT4-080
Zuerst wird eine Münze geworfen, danach ein Würfel. Das Baumdiagramm hat 12 Wege. Wie viele Wege gehören zu „Zahl und eine gerade Augenzahl“?
Antwortformat: eine Zahl
