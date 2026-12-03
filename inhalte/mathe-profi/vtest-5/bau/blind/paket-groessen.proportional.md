# Blindlösung groessen.proportional (Klasse 5)

Hinweis: Die Bilder der Lernkarten sind hier als Text wiedergegeben (Tabellen, Äste, Linien); Zeichnungen ohne Text fehlen.
Du bist ein Kind der 5. Klasse und löst Aufgaben nur mit dem, was in den Lernkarten (Erklärungen) und im Aufgabentext steht.
Du hast keine anderen Hilfen. Für JEDE Aufgabe gib an:
1. deine Antwort. FORMAT: Auswahl: ein Buchstabe "A" bis "D". Zahl: eine JSON-Zahl mit Dezimalpunkt (zum Beispiel 4 oder 2.5), ohne Einheit. Felder (□): eine JSON-Liste von Zahlen in der Reihenfolge der Felder, zum Beispiel [3, 9],
2. "unbekannte_woerter": jedes Wort oder Zeichen, das du aus den Lernkarten nicht kennst oder nicht verstehst (Liste; wenn keins: ["keins"]),
3. "zweite_lesart": jede zweite mögliche Lesart des Textes oder der Optionen, bei der eine andere Antwort herauskäme (Text; wenn keine: "keine"),
4. "lesen": "einmal", wenn du die Aufgabe beim ersten Lesen verstanden hast, sonst "zweimal",
5. "unsicher": wenn du dir bei der Antwort unsicher bist: warum (sonst "").
Gib das Ergebnis als JSON-Objekt aus, ein Eintrag je Aufgabe: {"VT5-001": {"antwort": ..., "unbekannte_woerter": [...], "zweite_lesart": "...", "lesen": "einmal", "unsicher": ""}, ...}


## Lernkarten bis „dreisatz“
Ziel des Themas: Proportionale Zuordnungen erkennen und mit dem Dreisatz in Sachaufgaben rechnen.
Merke: Proportional: doppelte Menge → doppelter Wert. | Auf beiden Seiten dasselbe: mal oder geteilt, nie plus oder minus. | Dreisatz: wissen → auf 1 schließen → auf das Gesuchte schließen. | Erst prüfen, ob es überhaupt proportional ist.
### Lernkarte „Auf die Einheit schließen“
Einstieg: Im Laden kosten 5 Hefte zusammen 10 €. Du willst wissen, was ein einziges Heft kostet. Das heißt auf die Einheit schließen.
Regel: Wert durch Anzahl teilen ergibt den Preis für 1 Stück.
Wörter: auf die Einheit schließen: ausrechnen, was 1 Stück kostet
Schritt 1: Von 5 Heften auf 1 Heft teilst du durch 5. [Tabelle (Kopfzeile): Hefte / 5 / 1 (: 5)]
Schritt 2: Beim Preis genauso: 10 € : 5 = 2 €. [Tabelle: Preis / 10 € / 2 € (: 5)]
Typischer Fehler: Falsch herum teilen: 5 : 10 = 0,50. Wenn fünf Hefte 10 € kosten, kostet eins nicht nur 50 ct.
### Lernkarte „Der Dreisatz“
Einstieg: 4 kg Äpfel kosten 12 €, gesucht ist der Preis für 7 kg. Du gehst den Umweg über 1 kg, in drei Zeilen: den Dreisatz.
Regel: Erst auf 1 Stück schließen, dann auf das Gesuchte. Was du links tust, tust du auch rechts.
Wörter: Dreisatz: Rechenweg in drei Zeilen: bekannt → 1 Stück → gesucht
Schritt 1: Zeile 1: 4 kg kosten 12 €.
Schritt 2: Zeile 2: beide Seiten durch 4. 1 kg kostet 3 €. [Tabelle: 1: bekannt / 4 kg / 12 €; 2: durch 4 / 1 kg / 3 €]
Schritt 3: Zeile 3: beide Seiten mal 7. 7 kg kosten 21 €. [Tabelle: 1: bekannt / 4 kg / 12 €; 2: durch 4 / 1 kg / 3 €; 3: mal 7 / 7 kg / 21 €]
Typischer Fehler: In Zeile 3 mit der alten Menge malnehmen: 3 € · 4 = 12 €. Das ist wieder der Preis für 4 kg, nicht für 7 kg.

## Aufgabe VT5-081
6 Brötchen kosten 300 ct. Ina und Tom rechnen aus, was 15 Brötchen kosten.
Ina: 300 : 6 = 50 ct für 1 Brötchen. 50 · 15 = 750 ct.
Tom: 6 : 2 = 3 Brötchen kosten 300 : 2 = 150 ct. 15 sind 5 · 3, also 150 · 5 = 750 ct.
Beide kommen auf 750 ct. Warum ist das kein Zufall?
A) Beide gehen über 1 Brötchen, denn jeder Dreisatz muss über genau 1 Stück gehen.
B) Es kommt immer dasselbe heraus, denn mit denselben Zahlen gibt jede Rechnung dasselbe Ergebnis.
C) Nur Toms Weg ist richtig, denn er kommt mit kleineren Zahlen aus und rechnet dadurch genauer.
D) Beide tun bei Brötchen und Preis jedes Mal dasselbe, denn sie teilen beide Seiten und nehmen beide Seiten mal.
Antwort: ein Buchstabe

## Aufgabe VT5-082
6 Eintrittskarten kosten 24 €. Ein Kind rechnet den Preis für 9 Karten über 3 Karten.
Zeile 1: 3 Karten sind die Hälfte, also 24 € : 2 = 12 €.
Zeile 2: 9 Karten sind dreimal 3 Karten.
Zeile 3: Also kosten 9 Karten 12 € · 2 = 24 €.
Zeile 4: 9 Karten kosten 24 €.
In welcher Zeile steckt der erste Fehler, und wie viel Euro kosten 9 Karten richtig?
Felder zum Ausfüllen: Fehler in Zeile □, 9 Karten kosten □ €  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-083
3 kg Birnen kosten 12 €. Wie viele kg bekommt man für 20 €?
Antwort: eine Zahl

## Aufgabe VT5-084
Die Tabelle zeigt einen Dreisatz. 5 Brötchen kosten 200 ct. Wie viel Cent kostet 1 Brötchen, und wie viel kosten 7 Brötchen?
[Tabelle: Zeile / Brötchen / Preis in ct; 1: bekannt / 5 / 200; 2: durch 5 / 1 / ?; 3: mal 7 / 7 / ?]
Felder zum Ausfüllen: 1 Brötchen: □ ct, 7 Brötchen: □ ct  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-085
Ein Drucker druckt gleichmäßig. In 6 Minuten druckt er 90 Seiten. Wie viele Seiten druckt er in 1 Minute? Und wie viele in 10 Minuten?
Felder zum Ausfüllen: In 1 Minute: □ Seiten, in 10 Minuten: □ Seiten  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Lernkarten bis „sach“
Ziel des Themas: Proportionale Zuordnungen erkennen und mit dem Dreisatz in Sachaufgaben rechnen.
Merke: Proportional: doppelte Menge → doppelter Wert. | Auf beiden Seiten dasselbe: mal oder geteilt, nie plus oder minus. | Dreisatz: wissen → auf 1 schließen → auf das Gesuchte schließen. | Erst prüfen, ob es überhaupt proportional ist.
### Lernkarte „Auf die Einheit schließen“
Einstieg: Im Laden kosten 5 Hefte zusammen 10 €. Du willst wissen, was ein einziges Heft kostet. Das heißt auf die Einheit schließen.
Regel: Wert durch Anzahl teilen ergibt den Preis für 1 Stück.
Wörter: auf die Einheit schließen: ausrechnen, was 1 Stück kostet
Schritt 1: Von 5 Heften auf 1 Heft teilst du durch 5. [Tabelle (Kopfzeile): Hefte / 5 / 1 (: 5)]
Schritt 2: Beim Preis genauso: 10 € : 5 = 2 €. [Tabelle: Preis / 10 € / 2 € (: 5)]
Typischer Fehler: Falsch herum teilen: 5 : 10 = 0,50. Wenn fünf Hefte 10 € kosten, kostet eins nicht nur 50 ct.
### Lernkarte „Der Dreisatz“
Einstieg: 4 kg Äpfel kosten 12 €, gesucht ist der Preis für 7 kg. Du gehst den Umweg über 1 kg, in drei Zeilen: den Dreisatz.
Regel: Erst auf 1 Stück schließen, dann auf das Gesuchte. Was du links tust, tust du auch rechts.
Wörter: Dreisatz: Rechenweg in drei Zeilen: bekannt → 1 Stück → gesucht
Schritt 1: Zeile 1: 4 kg kosten 12 €.
Schritt 2: Zeile 2: beide Seiten durch 4. 1 kg kostet 3 €. [Tabelle: 1: bekannt / 4 kg / 12 €; 2: durch 4 / 1 kg / 3 €]
Schritt 3: Zeile 3: beide Seiten mal 7. 7 kg kosten 21 €. [Tabelle: 1: bekannt / 4 kg / 12 €; 2: durch 4 / 1 kg / 3 €; 3: mal 7 / 7 kg / 21 €]
Typischer Fehler: In Zeile 3 mit der alten Menge malnehmen: 3 € · 4 = 12 €. Das ist wieder der Preis für 4 kg, nicht für 7 kg.
### Lernkarte „Geschickte Zwischenschritte“
Einstieg: 6 Eintrittskarten kosten 42 €, ihr braucht aber 9. Über 3 Karten geht es schneller als über 1 Karte. So eine passende Zwischenmenge spart Rechenarbeit.
Regel: Suche eine Zwischenmenge, die in beide Zahlen passt. Von 6 nach 9 geht es über 3.
Wörter: Zwischenmenge: eine Menge auf dem Weg zum Ziel, mit der man bequem rechnet
Schritt 1: 3 passt in 6 und in 9 ohne Rest. Darum geht es über 3 Karten.
Schritt 2: 3 Karten sind die Hälfte: 42 € : 2 = 21 €. [Tabelle: bekannt / 6 / 42 €; durch 2 / 3 / 21 €]
Schritt 3: 9 Karten sind dreimal 3 Karten: 21 € · 3 = 63 €. [Tabelle: bekannt / 6 / 42 €; durch 2 / 3 / 21 €; mal 3 / 9 / 63 €]
Typischer Fehler: Eine Zwischenmenge wählen, die nicht in beide passt, zum Beispiel 4. Von 6 auf 4 müsstest du durch 1,5 teilen.
### Lernkarte „Sachaufgaben mit Dreisatz“
Einstieg: Im Rezept stehen 600 g Nudeln für 4 Personen, heute kommen 6. Mehr Personen essen mehr, im gleichen Verhältnis. Aber nicht alles ist proportional.
Regel: Prüfe zuerst, ob die Zuordnung proportional ist. Nur dann rechnest du mit dem Dreisatz.
Wörter: im gleichen Verhältnis: doppelt so viele Personen brauchen doppelt so viel
Schritt 1: Prüfe zuerst: Doppelt so viele Personen essen doppelt so viel. Proportional!
Schritt 2: Über 2 Personen: 600 g : 2 = 300 g. [Tabelle: bekannt / 4 / 600 g; durch 2 / 2 / 300 g]
Schritt 3: 6 Personen sind dreimal 2: 300 g · 3 = 900 g. [Tabelle: bekannt / 4 / 600 g; durch 2 / 2 / 300 g; mal 3 / 6 / 900 g]
Typischer Fehler: „1 Ei kocht 8 Minuten, also kochen 3 Eier 24 Minuten“ ist falsch. Die Kochzeit hängt nicht von der Zahl der Eier ab.

## Aufgabe VT5-086
Bei welcher Aufgabe darf man mit dem Dreisatz rechnen?
A) Ein Ei kocht 6 Minuten. Wie lange kochen 4 Eier zusammen im selben Topf?
B) Ein Zug fährt gleichmäßig schnell. In 3 Stunden fährt er 240 km. Wie weit fährt er in 5 Stunden?
C) Ein Taxi nimmt 5 € Grundpreis. 2 km kosten 9 €. Wie viel kosten 6 km bei diesem Taxi?
D) Ben ist mit 10 Jahren 140 cm groß. Wie groß ist er wohl mit 20 Jahren, wenn er so weiterwächst?
Antwort: ein Buchstabe

## Aufgabe VT5-087
Ein Maler streicht 3 Stühle in 6 Stunden. Er arbeitet immer gleich schnell. Ein Kind rechnet, wie lange er für 9 Stühle braucht.
Zeile 1: Doppelt so viele Stühle brauchen doppelt so viel Zeit. Das ist proportional.
Zeile 2: Für 1 Stuhl braucht er 6 : 3 = 2 Stunden.
Zeile 3: 9 Stühle brauchen 2 Stunden · 3 = 6 Stunden.
Zeile 4: Der Maler braucht für 9 Stühle 6 Stunden.
In welcher Zeile steckt der erste Fehler, und wie viele Stunden braucht er richtig?
Felder zum Ausfüllen: Fehler in Zeile □, 9 Stühle brauchen □ Stunden  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-088
Das Rezept für 4 Personen braucht 600 g Mehl. Mia lädt 2 Gäste mehr ein, es essen also 6 Personen. Wie viel Gramm Mehl braucht sie mehr als im Rezept?
Antwort: eine Zahl

## Aufgabe VT5-089
Für 4 Hefte bezahlt man 18 €. Welche Rechnung gibt den Preis für 12 Hefte?
A) 18 € · 3, denn 12 Hefte sind dreimal so viele wie 4 Hefte.
B) 18 € · 8, denn 12 Hefte sind 8 Hefte mehr als 4 Hefte.
C) 18 € + 8 €, denn 12 Hefte sind 8 Hefte mehr als 4 Hefte.
D) 18 € : 4, denn man muss den Preis durch die Zahl der Hefte teilen.
Antwort: ein Buchstabe

## Aufgabe VT5-090
Ein Auto verbraucht 6 Liter Benzin auf 100 km. Es fährt immer gleich. Wie viele Liter braucht es auf 250 km? Und wie weit kommt es mit 9 Litern?
Felder zum Ausfüllen: Auf 250 km: □ Liter, mit 9 Litern: □ km  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Lernkarten bis „aenderung“
Ziel des Themas: Proportionale Zuordnungen erkennen und mit dem Dreisatz in Sachaufgaben rechnen.
Merke: Proportional: doppelte Menge → doppelter Wert. | Auf beiden Seiten dasselbe: mal oder geteilt, nie plus oder minus. | Dreisatz: wissen → auf 1 schließen → auf das Gesuchte schließen. | Erst prüfen, ob es überhaupt proportional ist.
### Lernkarte „Auf die Einheit schließen“
Einstieg: Im Laden kosten 5 Hefte zusammen 10 €. Du willst wissen, was ein einziges Heft kostet. Das heißt auf die Einheit schließen.
Regel: Wert durch Anzahl teilen ergibt den Preis für 1 Stück.
Wörter: auf die Einheit schließen: ausrechnen, was 1 Stück kostet
Schritt 1: Von 5 Heften auf 1 Heft teilst du durch 5. [Tabelle (Kopfzeile): Hefte / 5 / 1 (: 5)]
Schritt 2: Beim Preis genauso: 10 € : 5 = 2 €. [Tabelle: Preis / 10 € / 2 € (: 5)]
Typischer Fehler: Falsch herum teilen: 5 : 10 = 0,50. Wenn fünf Hefte 10 € kosten, kostet eins nicht nur 50 ct.
### Lernkarte „Der Dreisatz“
Einstieg: 4 kg Äpfel kosten 12 €, gesucht ist der Preis für 7 kg. Du gehst den Umweg über 1 kg, in drei Zeilen: den Dreisatz.
Regel: Erst auf 1 Stück schließen, dann auf das Gesuchte. Was du links tust, tust du auch rechts.
Wörter: Dreisatz: Rechenweg in drei Zeilen: bekannt → 1 Stück → gesucht
Schritt 1: Zeile 1: 4 kg kosten 12 €.
Schritt 2: Zeile 2: beide Seiten durch 4. 1 kg kostet 3 €. [Tabelle: 1: bekannt / 4 kg / 12 €; 2: durch 4 / 1 kg / 3 €]
Schritt 3: Zeile 3: beide Seiten mal 7. 7 kg kosten 21 €. [Tabelle: 1: bekannt / 4 kg / 12 €; 2: durch 4 / 1 kg / 3 €; 3: mal 7 / 7 kg / 21 €]
Typischer Fehler: In Zeile 3 mit der alten Menge malnehmen: 3 € · 4 = 12 €. Das ist wieder der Preis für 4 kg, nicht für 7 kg.
### Lernkarte „Geschickte Zwischenschritte“
Einstieg: 6 Eintrittskarten kosten 42 €, ihr braucht aber 9. Über 3 Karten geht es schneller als über 1 Karte. So eine passende Zwischenmenge spart Rechenarbeit.
Regel: Suche eine Zwischenmenge, die in beide Zahlen passt. Von 6 nach 9 geht es über 3.
Wörter: Zwischenmenge: eine Menge auf dem Weg zum Ziel, mit der man bequem rechnet
Schritt 1: 3 passt in 6 und in 9 ohne Rest. Darum geht es über 3 Karten.
Schritt 2: 3 Karten sind die Hälfte: 42 € : 2 = 21 €. [Tabelle: bekannt / 6 / 42 €; durch 2 / 3 / 21 €]
Schritt 3: 9 Karten sind dreimal 3 Karten: 21 € · 3 = 63 €. [Tabelle: bekannt / 6 / 42 €; durch 2 / 3 / 21 €; mal 3 / 9 / 63 €]
Typischer Fehler: Eine Zwischenmenge wählen, die nicht in beide passt, zum Beispiel 4. Von 6 auf 4 müsstest du durch 1,5 teilen.
### Lernkarte „Sachaufgaben mit Dreisatz“
Einstieg: Im Rezept stehen 600 g Nudeln für 4 Personen, heute kommen 6. Mehr Personen essen mehr, im gleichen Verhältnis. Aber nicht alles ist proportional.
Regel: Prüfe zuerst, ob die Zuordnung proportional ist. Nur dann rechnest du mit dem Dreisatz.
Wörter: im gleichen Verhältnis: doppelt so viele Personen brauchen doppelt so viel
Schritt 1: Prüfe zuerst: Doppelt so viele Personen essen doppelt so viel. Proportional!
Schritt 2: Über 2 Personen: 600 g : 2 = 300 g. [Tabelle: bekannt / 4 / 600 g; durch 2 / 2 / 300 g]
Schritt 3: 6 Personen sind dreimal 2: 300 g · 3 = 900 g. [Tabelle: bekannt / 4 / 600 g; durch 2 / 2 / 300 g; mal 3 / 6 / 900 g]
Typischer Fehler: „1 Ei kocht 8 Minuten, also kochen 3 Eier 24 Minuten“ ist falsch. Die Kochzeit hängt nicht von der Zahl der Eier ab.
### Lernkarte „Änderungsraten berechnen“
Einstieg: Um 9 Uhr zeigt das Thermometer 12 °C, um 13 Uhr schon 20 °C. Wie schnell wird es wärmer? Das sagt die Änderungsrate.
Regel: Änderungsrate = Änderung : Zeitspanne. Nimmt die Größe ab, ist die Rate negativ.
Wörter: Änderungsrate: wie stark sich eine Größe pro Einheit ändert, z. B. °C pro Stunde; Zeitspanne: wie viel Zeit vergangen ist
Schritt 1: Die Temperatur steigt um 20 − 12 = 8 °C. [Bild ohne Text]
Schritt 2: Zeitspanne: 13 − 9 = 4 Stunden. [Bild ohne Text]
Schritt 3: Rate: 8 : 4 = 2 °C pro Stunde. [Bild ohne Text]
Typischer Fehler: 20 : 13 ≈ 1,5 ist falsch. Teile die Änderungen, nicht die Endwerte: 8 : 4 = 2.

## Aufgabe VT5-091
Ein Becken wird gefüllt. Die Tabelle zeigt, wie viel Wasser zu welcher Uhrzeit im Becken ist. In welchem Zeitraum wird das Becken am schnellsten gefüllt?
[Tabelle: Uhrzeit / 6 Uhr / 8 Uhr / 14 Uhr / 16 Uhr; Wasser in Litern / 100 / 150 / 270 / 300]
A) Von 8 bis 14 Uhr, denn dort kommen insgesamt am meisten Liter dazu.
B) Von 14 bis 16 Uhr, denn dort ist am Ende der höchste Wasserstand erreicht.
C) Von 6 bis 8 Uhr, denn dort kommen 25 Liter pro Stunde dazu und sonst weniger.
D) Alle Zeiträume gleich schnell, denn es kommt immer Wasser dazu und nie weniger.
Antwort: ein Buchstabe

## Aufgabe VT5-092
Ein Wassertank hat um 8 Uhr 50 Liter und um 11 Uhr 80 Liter. Ein Kind berechnet die Änderungsrate.
Zeile 1: Die Änderung ist 80 − 50 = 30 Liter.
Zeile 2: Die Zeitspanne ist 11 − 8 = 3 Stunden.
Zeile 3: Die Änderungsrate ist 30 − 3 = 27 Liter pro Stunde.
Zeile 4: Es kommen 27 Liter pro Stunde dazu.
In welcher Zeile steckt der erste Fehler, und wie groß ist die Änderungsrate richtig?
Felder zum Ausfüllen: Fehler in Zeile □, Rate □ Liter pro Stunde  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-093
Das Wasser in einem Becken sinkt gleichmäßig um 6 cm pro Stunde. Um 14 Uhr steht es 60 cm hoch. Wie hoch stand es um 9 Uhr?
Antwort: eine Zahl

## Aufgabe VT5-094
Lara sagt: „Von 10 Uhr bis 12 Uhr sank die Temperatur von 18 °C auf 14 °C. Die Änderungsrate ist 4 : 2 = 2 °C pro Stunde, es wird also jede Stunde wärmer.“ Was stimmt?
A) Richtig, denn 4 : 2 = 2 ist die Änderung geteilt durch die Zeitspanne.
B) Falsch, denn man muss die Endwerte teilen: 14 : 18 gibt die Änderungsrate.
C) Falsch, denn die Zeitspanne ist 12 Stunden und die Rate ist deshalb 4 : 12.
D) Falsch, denn es wird kälter: Die Änderungsrate ist −2 °C pro Stunde.
Antwort: ein Buchstabe

## Aufgabe VT5-095
Der Graph zeigt die Temperatur an einem Tag. Wie groß ist die Änderungsrate? Und wie warm ist es um 11 Uhr?
[Punkte: (8|6), (14|24) | Koordinatensystem: x-Achse Uhrzeit von 6 bis 16, y-Achse °C von 0 bis 28, Striche alle 2 (x) und alle 4 (y) | Gerade von (8|6) nach (14|24)]
Felder zum Ausfüllen: Rate: □ °C pro Stunde, um 11 Uhr: □ °C  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Lernkarten bis „verhaeltnis“
Ziel des Themas: Proportionale Zuordnungen erkennen und mit dem Dreisatz in Sachaufgaben rechnen.
Merke: Proportional: doppelte Menge → doppelter Wert. | Auf beiden Seiten dasselbe: mal oder geteilt, nie plus oder minus. | Dreisatz: wissen → auf 1 schließen → auf das Gesuchte schließen. | Erst prüfen, ob es überhaupt proportional ist.
### Lernkarte „Auf die Einheit schließen“
Einstieg: Im Laden kosten 5 Hefte zusammen 10 €. Du willst wissen, was ein einziges Heft kostet. Das heißt auf die Einheit schließen.
Regel: Wert durch Anzahl teilen ergibt den Preis für 1 Stück.
Wörter: auf die Einheit schließen: ausrechnen, was 1 Stück kostet
Schritt 1: Von 5 Heften auf 1 Heft teilst du durch 5. [Tabelle (Kopfzeile): Hefte / 5 / 1 (: 5)]
Schritt 2: Beim Preis genauso: 10 € : 5 = 2 €. [Tabelle: Preis / 10 € / 2 € (: 5)]
Typischer Fehler: Falsch herum teilen: 5 : 10 = 0,50. Wenn fünf Hefte 10 € kosten, kostet eins nicht nur 50 ct.
### Lernkarte „Der Dreisatz“
Einstieg: 4 kg Äpfel kosten 12 €, gesucht ist der Preis für 7 kg. Du gehst den Umweg über 1 kg, in drei Zeilen: den Dreisatz.
Regel: Erst auf 1 Stück schließen, dann auf das Gesuchte. Was du links tust, tust du auch rechts.
Wörter: Dreisatz: Rechenweg in drei Zeilen: bekannt → 1 Stück → gesucht
Schritt 1: Zeile 1: 4 kg kosten 12 €.
Schritt 2: Zeile 2: beide Seiten durch 4. 1 kg kostet 3 €. [Tabelle: 1: bekannt / 4 kg / 12 €; 2: durch 4 / 1 kg / 3 €]
Schritt 3: Zeile 3: beide Seiten mal 7. 7 kg kosten 21 €. [Tabelle: 1: bekannt / 4 kg / 12 €; 2: durch 4 / 1 kg / 3 €; 3: mal 7 / 7 kg / 21 €]
Typischer Fehler: In Zeile 3 mit der alten Menge malnehmen: 3 € · 4 = 12 €. Das ist wieder der Preis für 4 kg, nicht für 7 kg.
### Lernkarte „Geschickte Zwischenschritte“
Einstieg: 6 Eintrittskarten kosten 42 €, ihr braucht aber 9. Über 3 Karten geht es schneller als über 1 Karte. So eine passende Zwischenmenge spart Rechenarbeit.
Regel: Suche eine Zwischenmenge, die in beide Zahlen passt. Von 6 nach 9 geht es über 3.
Wörter: Zwischenmenge: eine Menge auf dem Weg zum Ziel, mit der man bequem rechnet
Schritt 1: 3 passt in 6 und in 9 ohne Rest. Darum geht es über 3 Karten.
Schritt 2: 3 Karten sind die Hälfte: 42 € : 2 = 21 €. [Tabelle: bekannt / 6 / 42 €; durch 2 / 3 / 21 €]
Schritt 3: 9 Karten sind dreimal 3 Karten: 21 € · 3 = 63 €. [Tabelle: bekannt / 6 / 42 €; durch 2 / 3 / 21 €; mal 3 / 9 / 63 €]
Typischer Fehler: Eine Zwischenmenge wählen, die nicht in beide passt, zum Beispiel 4. Von 6 auf 4 müsstest du durch 1,5 teilen.
### Lernkarte „Sachaufgaben mit Dreisatz“
Einstieg: Im Rezept stehen 600 g Nudeln für 4 Personen, heute kommen 6. Mehr Personen essen mehr, im gleichen Verhältnis. Aber nicht alles ist proportional.
Regel: Prüfe zuerst, ob die Zuordnung proportional ist. Nur dann rechnest du mit dem Dreisatz.
Wörter: im gleichen Verhältnis: doppelt so viele Personen brauchen doppelt so viel
Schritt 1: Prüfe zuerst: Doppelt so viele Personen essen doppelt so viel. Proportional!
Schritt 2: Über 2 Personen: 600 g : 2 = 300 g. [Tabelle: bekannt / 4 / 600 g; durch 2 / 2 / 300 g]
Schritt 3: 6 Personen sind dreimal 2: 300 g · 3 = 900 g. [Tabelle: bekannt / 4 / 600 g; durch 2 / 2 / 300 g; mal 3 / 6 / 900 g]
Typischer Fehler: „1 Ei kocht 8 Minuten, also kochen 3 Eier 24 Minuten“ ist falsch. Die Kochzeit hängt nicht von der Zahl der Eier ab.
### Lernkarte „Änderungsraten berechnen“
Einstieg: Um 9 Uhr zeigt das Thermometer 12 °C, um 13 Uhr schon 20 °C. Wie schnell wird es wärmer? Das sagt die Änderungsrate.
Regel: Änderungsrate = Änderung : Zeitspanne. Nimmt die Größe ab, ist die Rate negativ.
Wörter: Änderungsrate: wie stark sich eine Größe pro Einheit ändert, z. B. °C pro Stunde; Zeitspanne: wie viel Zeit vergangen ist
Schritt 1: Die Temperatur steigt um 20 − 12 = 8 °C. [Bild ohne Text]
Schritt 2: Zeitspanne: 13 − 9 = 4 Stunden. [Bild ohne Text]
Schritt 3: Rate: 8 : 4 = 2 °C pro Stunde. [Bild ohne Text]
Typischer Fehler: 20 : 13 ≈ 1,5 ist falsch. Teile die Änderungen, nicht die Endwerte: 8 : 4 = 2.
### Lernkarte „Verhältnisgleichungen lösen“
Einstieg: Für 3 Pizzen brauchst du 750 g Mehl. Wie viel Mehl brauchst du für 5 Pizzen? Weil die Zuordnung proportional ist, bleibt das Verhältnis Mehl : Pizzen gleich: 750 : 3 = x : 5. Dabei steht x für die gesuchte Zahl. Eine Gleichung aus zwei gleichen Verhältnissen heißt Verhältnisgleichung.
Regel: Rechne zuerst das bekannte Verhältnis aus (der Faktor). Steht x vorn, multiplizierst du mit der Zahl dahinter. Steht x hinten, teilst du die Zahl davor durch den Faktor. Steht die gesuchte Zahl in der linken Hälfte der Gleichung, vertausche zuerst die beiden Seiten.
Wörter: Verhältnis: der Quotient zweier Größen, geschrieben a : b; Verhältnisgleichung: eine Gleichung, in der zwei gleiche Verhältnisse stehen; x: die gesuchte Zahl; Probe: prüfen, ob beide Verhältnisse nach dem Einsetzen gleich sind
Schritt 1: Rechne zuerst das bekannte Verhältnis aus: 750 : 3 = 250. Das ist der Faktor (Gramm Mehl je Pizza).
Schritt 2: Setze den Faktor in die andere Seite ein: x : 5 = 250.
Schritt 3: x steht vorn, also mal rechnen: x = 250 · 5 = 1 250 g.
Schritt 4: Steht die gesuchte Zahl hinten, zum Beispiel 750 : 3 = 1 250 : y, dann gilt 1 250 : y = 250. Hier rechnest du geteilt: y = 1 250 : 250 = 5.
Schritt 5: Steht die gesuchte Zahl links, vertausche die beiden Seiten: Aus 30 : a = 10 : 2 wird 10 : 2 = 30 : a. Dann rechnest du wie gewohnt.
Schritt 6: Probe: 1 250 : 5 = 250. Beide Verhältnisse sind 250.
Typischer Fehler: Addieren statt mit dem Faktor rechnen: „Von 3 auf 5 Pizzen sind es 2 mehr, also 750 + 2 = 752 g.“ Das ist falsch. Mehl und Pizzen wachsen im gleichen Verhältnis, nicht um dieselbe Zahl.

## Aufgabe VT5-096
Aufgabe A: 12 : 4 = x : 7. Aufgabe B: 12 : 4 = 21 : x. In beiden steht x für die gesuchte Zahl. Was stimmt?
A) In beiden ist x = 21, denn x wird immer mit dem Faktor 3 malgenommen: 7 · 3 = 21.
B) In beiden ist x = 7, denn x wird immer durch den Faktor 3 geteilt: 21 : 3 = 7.
C) In A ist x = 21 und in B ist x = 7, denn in A wird mit dem Faktor 3 malgenommen und in B durch 3 geteilt.
D) In A ist x = 7 und in B ist x = 21, denn wo x vorn steht, wird geteilt, und wo x hinten steht, wird malgenommen.
Antwort: ein Buchstabe

## Aufgabe VT5-097
Für 2 Brote braucht man 8 Eier. Wie viele Brote kann man mit 20 Eiern backen? Die Gleichung ist 8 : 2 = 20 : x. Dabei steht x für die gesuchte Zahl.
Zeile 1: Der Faktor ist 8 : 2 = 4.
Zeile 2: Also gilt 20 : x = 4.
Zeile 3: x steht hinten, also rechnet man mal: x = 20 · 4 = 80.
Zeile 4: Man kann 80 Brote backen.
In welcher Zeile steckt der erste Fehler, und wie viele Brote sind es richtig?
Felder zum Ausfüllen: Fehler in Zeile □, man kann □ Brote backen  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-098
5 Hefte kosten 15 €. Wie viel kosten 8 Hefte? Anna schreibt 15 : 5 = x : 8. Ben schreibt 15 : 5 = 8 : x. Dabei steht x für den gesuchten Preis. Wer hat recht?
A) Nur Anna, denn auf beiden Seiten steht Preis : Anzahl.
B) Nur Ben, denn die 8 muss neben der 5 stehen.
C) Beide, denn man darf die Zahlen in der Gleichung beliebig tauschen.
D) Keiner, denn bei einer Verhältnisgleichung muss x immer ganz links stehen.
Antwort: ein Buchstabe

## Aufgabe VT5-099
Lena kauft 7 Stifte für 28 €. Die Gleichung für 12 Stifte ist 28 : 7 = x : 12. Dabei steht x für den Preis der 12 Stifte in Euro. Wie viel Euro kosten 12 Stifte?
Antwort: eine Zahl

## Aufgabe VT5-100
Für 6 Becher Kakao braucht man 450 g Zucker. Die Gleichung ist 450 : 6 = 1 125 : x. Dabei steht x für die Zahl der Becher, die man mit 1 125 g Zucker machen kann. Wie viel Gramm Zucker braucht man für 1 Becher? Und wie viele Becher kann man mit 1 125 g machen?
Felder zum Ausfüllen: Zucker für 1 Becher: □ g, Becher mit 1 125 g: □  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder
