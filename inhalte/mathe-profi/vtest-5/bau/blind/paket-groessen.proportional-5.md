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
Jedes Brötchen kostet gleich viel: 6 Brötchen kosten 300 Cent. Ina und Tom rechnen auf verschiedenen Wegen den Preis von 15 Brötchen aus und kommen beide auf 750 Cent. Warum ist das kein Zufall?
[Tabelle: Schritt / Ina / Tom; 1 / 300 : 6 = 50 Cent für 1 Brötchen / 300 : 2 = 150 Cent für 3 Brötchen; 2 / 50 · 15 = 750 Cent / 150 · 5 = 750 Cent]
A) Beide gehen über 1 Brötchen, denn jeder Dreisatz muss über genau 1 Stück gehen.
B) Das Ergebnis hängt nur vom Preis ab, denn die 300 Cent bleiben auf beiden Wegen gleich.
C) Nur Toms Weg ist richtig, denn er kommt mit kleineren Zahlen aus und rechnet dadurch genauer.
D) Beide tun bei Brötchen und Preis jedes Mal dasselbe, denn bei proportionalen Größen bleibt das dann immer richtig.
Antwort: ein Buchstabe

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
Ein Auto verbraucht 6 Liter Benzin auf 100 km. Es fährt immer gleich. Wie viele Liter braucht es auf 250 km? Und wie weit kommt es mit 9 Litern?
Felder zum Ausfüllen: Auf 250 km: □ Liter, mit 9 Litern: □ km  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-089
Eine dieser Aufgaben passt zum Dreisatz. Welche, und welches Ergebnis kommt heraus?
A) Zug: In 3 Stunden fährt er gleichmäßig 240 km. Für 5 Stunden: 240 : 3 · 5 = 400 km.
B) Ei: Ein Ei kocht 6 Minuten. 4 Eier im Topf brauchen 6 · 4 = 24 Minuten.
C) Taxi: 5 € Grundpreis, 2 km kosten 9 €. 6 km kosten 9 : 2 · 6 = 27 €.
D) Ben: Mit 10 Jahren ist er 140 cm groß. Mit 20 Jahren: 140 · 2 = 280 cm.
Antwort: ein Buchstabe

## Aufgabe VT5-090
Für 4 Hefte bezahlt man 18 €. Welche Rechnung gibt den Preis für 12 Hefte?
A) 18 € · 8, denn 12 Hefte sind 8 Hefte mehr als 4 Hefte.
B) 18 € + 8 €, denn 12 Hefte sind 8 Hefte mehr als 4 Hefte.
C) 18 € : 4, denn man muss den Preis durch die Zahl der Hefte teilen.
D) 18 € · 3, denn 12 Hefte sind dreimal so viele wie 4 Hefte.
Antwort: ein Buchstabe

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
4 Becher Saft brauchen 12 Orangen. Anna fragt nach den Orangen für 7 Becher: 12 : 4 = x : 7. Ben fragt nach den Bechern für 21 Orangen: 12 : 4 = 21 : x. Was stimmt?
A) Beide haben x = 21, denn x wird immer mit dem Faktor 3 malgenommen: 7 · 3 = 21.
B) Beide haben x = 7, denn x wird immer durch den Faktor 3 geteilt: 21 : 3 = 7.
C) Bei Anna ist x = 21 Orangen, bei Ben ist x = 7 Becher, denn bei Anna wird mit 3 malgenommen, bei Ben durch 3 geteilt.
D) Bei Anna ist x = 7 Orangen, bei Ben ist x = 21 Becher, denn wo x vorn steht, wird geteilt, und wo x hinten steht, wird malgenommen.
Antwort: ein Buchstabe
