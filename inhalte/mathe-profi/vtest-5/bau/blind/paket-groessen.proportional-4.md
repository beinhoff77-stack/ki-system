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

## Aufgabe VT5-082
6 Eintrittskarten kosten 24 €. Ein Kind rechnet den Preis für 9 Karten über 3 Karten. In welcher Zeile steckt der erste Fehler, und wie viel Euro kosten 9 Karten richtig?
[Tabelle: Zeile / Das Kind schreibt; 1 / 3 Karten sind die Hälfte, also 24 € : 2 = 12 €.; 2 / 9 Karten sind dreimal 3 Karten.; 3 / Also kosten 9 Karten 12 € · 2 = 24 €.; 4 / 9 Karten kosten 24 €.]
Felder zum Ausfüllen: Fehler in Zeile □, 9 Karten kosten □ €  (Hinweis: Je Feld eine ganze Zahl.)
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

## Aufgabe VT5-087
Ein Maler streicht 3 Stühle in 6 Stunden. Er arbeitet immer gleich schnell. Ein Kind rechnet, wie lange er für 9 Stühle braucht. In welcher Zeile steckt der erste Fehler, und wie viele Stunden braucht er richtig?
[Tabelle: Zeile / Das Kind schreibt; 1 / Mehr Stühle, entsprechend mehr Zeit: proportional.; 2 / Für 1 Stuhl braucht er 6 : 3 = 2 Stunden.; 3 / 9 Stühle brauchen 2 Stunden · 3 = 6 Stunden.; 4 / Der Maler braucht für 9 Stühle 6 Stunden.]
Felder zum Ausfüllen: Fehler in Zeile □, 9 Stühle brauchen □ Stunden  (Hinweis: Je Feld eine ganze Zahl.)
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
Ein Becken wird gefüllt. Die Tabelle zeigt, wie viel Wasser zu welcher Uhrzeit im Becken ist. Wie groß ist die Änderungsrate von 6 bis 8 Uhr und von 14 bis 16 Uhr? Von 8 bis 14 Uhr kommt das Wasser gleichmäßig dazu. Um wie viel Uhr sind 210 Liter im Becken?
[Tabelle: Uhrzeit / 6 Uhr / 8 Uhr / 14 Uhr / 16 Uhr; Wasser in Litern / 100 / 150 / 270 / 300]
Felder zum Ausfüllen: 6 bis 8 Uhr: □ Liter pro Stunde, 14 bis 16 Uhr: □ Liter pro Stunde, 210 Liter um □ Uhr  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-092
Ein Wassertank hat um 8 Uhr 50 Liter und um 11 Uhr 80 Liter. Ein Kind berechnet die Änderungsrate. In welcher Zeile steckt der erste Fehler, und wie groß ist die Änderungsrate richtig?
[Tabelle: Zeile / Das Kind schreibt; 1 / Die Änderung ist 80 − 50 = 30 Liter.; 2 / Die Zeitspanne ist 11 − 8 = 3 Stunden.; 3 / Die Änderungsrate ist 30 − 3 = 27 Liter pro Stunde.; 4 / Es kommen 27 Liter pro Stunde dazu.]
Felder zum Ausfüllen: Fehler in Zeile □, Rate □ Liter pro Stunde  (Hinweis: Je Feld eine ganze Zahl.)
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

## Aufgabe VT5-097
Für 2 Brote braucht man 8 Eier. Wie viele Brote kann man mit 20 Eiern backen? Die Gleichung ist 8 : 2 = 20 : x. Dabei steht x für die gesuchte Zahl. In welcher Zeile steckt der erste Fehler, und wie viele Brote sind es richtig?
[Tabelle: Zeile / Das Kind schreibt; 1 / Der Faktor ist 8 : 2 = 4.; 2 / Also gilt 20 : x = 4.; 3 / x steht hinten, also rechnet man mal: x = 20 · 4 = 80.; 4 / Man kann 80 Brote backen.]
Felder zum Ausfüllen: Fehler in Zeile □, man kann □ Brote backen  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder
