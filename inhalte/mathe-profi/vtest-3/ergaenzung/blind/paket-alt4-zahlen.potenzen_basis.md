# Blindlösung zahlen.potenzen_basis (Klasse 5)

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


## Lernkarten bis „berechnen“
Ziel des Themas: Potenzen als Kurzschreibweise lesen, schreiben und berechnen; Quadratzahlen bis 400 kennen; große Zahlen mit Zehnerpotenzen schreiben.
Merke: Potenz = dieselbe Zahl mehrmals malnehmen. Exponent = wie oft. | Basis und Exponent nie vertauschen. | 10 hoch n = eine 1 mit n Nullen. | Negative Basis: gerader Exponent positiv, ungerader negativ.
### Lernkarte „Was ist eine Potenz?“
Einstieg: Ein Kind erzählt ein Geheimnis 2 Freunden. Jeder erzählt es wieder 2 Freunden, und die auch. In Runde 3 hören es 2 · 2 · 2 Kinder, kurz als Potenz 2³.
Regel: Die Basis wird so oft malgenommen, wie der Exponent sagt. 3 · 3 · 3 · 3 = 3⁴.
Wörter: Potenz: Kurzschrift für dieselbe Zahl mehrmals malgenommen, zum Beispiel 2³; Basis: die Zahl, die malgenommen wird; Exponent: die kleine Zahl oben: wie oft die Basis dasteht
Schritt 1: Runde 1: 2 Kinder hören es.
Schritt 2: Runde 2: Jedes erzählt es 2 weiter, also 2 · 2 = 4 Kinder. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 3: Runde 3: 2 · 2 · 2 = 8 Kinder. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 4: Die Basis 2 steht 3-mal da, also Exponent 3: 2³.
Typischer Fehler: 2³ ist nicht 2 · 3 = 6. Der Exponent zählt, wie oft die 2 dasteht: 2 · 2 · 2 = 8.
### Lernkarte „Potenzen ausrechnen“
Einstieg: Ein Bakterium teilt sich jede Stunde in zwei. Nach 5 Stunden sind es 2⁵ Bakterien. Wie viele das sind, heißt Wert der Potenz.
Regel: Eine Potenz rechnest du aus: lang ausschreiben, dann Schritt für Schritt malnehmen.
Wörter: 2⁵: gelesen „2 hoch 5“: 2 · 2 · 2 · 2 · 2; Wert der Potenz: das Ergebnis, wenn man die Potenz ausrechnet
Schritt 1: Schreibe 2⁵ lang aus: 2 · 2 · 2 · 2 · 2.
Schritt 2: Von links: 2 · 2 = 4, dann 4 · 2 = 8. [Tabelle: Stunde / 0 / 1 / 2 / 3 / 4 / 5; Bakterien / 1 / 2 / 4 / 8 / ? / ?]
Schritt 3: Weiter: 8 · 2 = 16 und 16 · 2 = 32. [Tabelle: Stunde / 0 / 1 / 2 / 3 / 4 / 5; Bakterien / 1 / 2 / 4 / 8 / 16 / 32]
Schritt 4: Also ist 2⁵ = 32. Nach 5 Stunden sind es 32 Bakterien.
Typischer Fehler: 2⁵ = 10 ist falsch: Das wäre 2 · 5. Nach 5 Stunden gäbe es dann nur 10 Bakterien statt 32.

## Aufgabe VT3-163
Ein Kind berechnet 6³. Die Schritte stehen in der Tabelle. In welcher Zeile steckt der erste Fehler, und wie groß ist 6³ richtig?
[Tabelle in der Aufgabe]
Zeile | Das Kind schreibt
1 | 6³ = 6 · 6 · 6.
2 | 6 · 6 = 36.
3 | 36 · 36 = 1 296.
4 | Also ist 6³ = 1 296.
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □  (Hinweis: Je Feld eine ganze Zahl.)

## Lernkarten bis „vertauschen“
Ziel des Themas: Potenzen als Kurzschreibweise lesen, schreiben und berechnen; Quadratzahlen bis 400 kennen; große Zahlen mit Zehnerpotenzen schreiben.
Merke: Potenz = dieselbe Zahl mehrmals malnehmen. Exponent = wie oft. | Basis und Exponent nie vertauschen. | 10 hoch n = eine 1 mit n Nullen. | Negative Basis: gerader Exponent positiv, ungerader negativ.
### Lernkarte „Was ist eine Potenz?“
Einstieg: Ein Kind erzählt ein Geheimnis 2 Freunden. Jeder erzählt es wieder 2 Freunden, und die auch. In Runde 3 hören es 2 · 2 · 2 Kinder, kurz als Potenz 2³.
Regel: Die Basis wird so oft malgenommen, wie der Exponent sagt. 3 · 3 · 3 · 3 = 3⁴.
Wörter: Potenz: Kurzschrift für dieselbe Zahl mehrmals malgenommen, zum Beispiel 2³; Basis: die Zahl, die malgenommen wird; Exponent: die kleine Zahl oben: wie oft die Basis dasteht
Schritt 1: Runde 1: 2 Kinder hören es.
Schritt 2: Runde 2: Jedes erzählt es 2 weiter, also 2 · 2 = 4 Kinder. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 3: Runde 3: 2 · 2 · 2 = 8 Kinder. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 4: Die Basis 2 steht 3-mal da, also Exponent 3: 2³.
Typischer Fehler: 2³ ist nicht 2 · 3 = 6. Der Exponent zählt, wie oft die 2 dasteht: 2 · 2 · 2 = 8.
### Lernkarte „Potenzen ausrechnen“
Einstieg: Ein Bakterium teilt sich jede Stunde in zwei. Nach 5 Stunden sind es 2⁵ Bakterien. Wie viele das sind, heißt Wert der Potenz.
Regel: Eine Potenz rechnest du aus: lang ausschreiben, dann Schritt für Schritt malnehmen.
Wörter: 2⁵: gelesen „2 hoch 5“: 2 · 2 · 2 · 2 · 2; Wert der Potenz: das Ergebnis, wenn man die Potenz ausrechnet
Schritt 1: Schreibe 2⁵ lang aus: 2 · 2 · 2 · 2 · 2.
Schritt 2: Von links: 2 · 2 = 4, dann 4 · 2 = 8. [Tabelle: Stunde / 0 / 1 / 2 / 3 / 4 / 5; Bakterien / 1 / 2 / 4 / 8 / ? / ?]
Schritt 3: Weiter: 8 · 2 = 16 und 16 · 2 = 32. [Tabelle: Stunde / 0 / 1 / 2 / 3 / 4 / 5; Bakterien / 1 / 2 / 4 / 8 / 16 / 32]
Schritt 4: Also ist 2⁵ = 32. Nach 5 Stunden sind es 32 Bakterien.
Typischer Fehler: 2⁵ = 10 ist falsch: Das wäre 2 · 5. Nach 5 Stunden gäbe es dann nur 10 Bakterien statt 32.
### Lernkarte „Quadratzahlen bis 400“
Einstieg: Ein quadratischer Badboden hat 14 Reihen mit je 14 Fliesen. Das sind 14 · 14 Fliesen, kurz 14². So ein Ergebnis heißt Quadratzahl.
Regel: Hoch 2 heißt: Zahl mal sich selbst. Lerne die Quadratzahlen bis 20² = 400 auswendig.
Wörter: 14²: gelesen „14 hoch 2“ oder „14 zum Quadrat“: 14 · 14; Quadratzahl: eine Zahl mal sich selbst: 1, 4, 9, 16 …
Schritt 1: Gesucht ist 14² = 14 · 14.
Schritt 2: Teile die 14 Reihen in 10 und 4 Reihen. [Tabelle: Reihen / Rechnung / Fliesen; 10 / 10 · 14 / ?; 4 / 4 · 14 / ?; 14 / zusammen / ?]
Schritt 3: 10 Reihen haben 140 Fliesen, 4 Reihen haben 56. [Tabelle: Reihen / Rechnung / Fliesen; 10 / 10 · 14 / 140; 4 / 4 · 14 / 56; 14 / zusammen / ?]
Schritt 4: Zusammen: 140 + 56 = 196. Also ist 14² = 196. [Tabelle: Reihen / Rechnung / Fliesen; 10 / 10 · 14 / 140; 4 / 4 · 14 / 56; 14 / zusammen / 196]
Typischer Fehler: 14² = 28 ist falsch: Das wäre 14 · 2. Der Boden hat aber 14 Reihen, nicht 2.
### Lernkarte „Basis und Exponent nicht vertauschen“
Einstieg: Geht ein Geheimnis 3 Runden an je 2 Freunde, hören es zuletzt 8 Kinder. Bei 2 Runden an je 3 Freunde sind es 9. Basis und Exponent darf man nicht vertauschen.
Regel: Basis und Exponent darfst du nicht vertauschen. Vergleiche Potenzen, indem du beide ausrechnest.
Wörter: vertauschen: zwei Zahlen ihre Plätze wechseln lassen; 3²: gelesen „3 hoch 2“: 3 · 3; >: „ist größer als“
Schritt 1: 2³ = 2 · 2 · 2 = 8. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 2: 3² = 3 · 3 = 9. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 3: 9 ist mehr als 8: 3² > 2³.
Typischer Fehler: „2³ und 3² sind gleich, es sind ja dieselben Zahlen“ ist falsch. 8 Kinder sind nicht 9 Kinder.

## Aufgabe VT3-167
a² heißt a · a. „2 hoch a“ ist das Produkt aus a Faktoren 2. Für welche der Zahlen a = 3, 4, 5, 6 ist a² gleich 2 hoch a?
Antwort: eine Zahl

## Aufgabe VT3-168
Ein Kind vergleicht 3⁴ und 4³. Die Schritte stehen in der Tabelle. In welcher Zeile steckt der erste Fehler, und um wie viel ist 3⁴ größer als 4³?
[Tabelle in der Aufgabe]
Zeile | Das Kind schreibt
1 | 3⁴ = 3 · 3 · 3 · 3 = 81.
2 | 4³ = 4 · 4 · 4 = 64.
3 | 81 und 64 sind verschiedene Zahlen.
4 | Trotzdem sind 3⁴ und 4³ gleich, es kommen ja 3 und 4 vor.
Felder zum Ausfüllen: Fehler in Zeile □, 3⁴ ist größer um □  (Hinweis: Je Feld eine ganze Zahl.)

## Lernkarten bis „negativ“
Ziel des Themas: Potenzen als Kurzschreibweise lesen, schreiben und berechnen; Quadratzahlen bis 400 kennen; große Zahlen mit Zehnerpotenzen schreiben.
Merke: Potenz = dieselbe Zahl mehrmals malnehmen. Exponent = wie oft. | Basis und Exponent nie vertauschen. | 10 hoch n = eine 1 mit n Nullen. | Negative Basis: gerader Exponent positiv, ungerader negativ.
### Lernkarte „Was ist eine Potenz?“
Einstieg: Ein Kind erzählt ein Geheimnis 2 Freunden. Jeder erzählt es wieder 2 Freunden, und die auch. In Runde 3 hören es 2 · 2 · 2 Kinder, kurz als Potenz 2³.
Regel: Die Basis wird so oft malgenommen, wie der Exponent sagt. 3 · 3 · 3 · 3 = 3⁴.
Wörter: Potenz: Kurzschrift für dieselbe Zahl mehrmals malgenommen, zum Beispiel 2³; Basis: die Zahl, die malgenommen wird; Exponent: die kleine Zahl oben: wie oft die Basis dasteht
Schritt 1: Runde 1: 2 Kinder hören es.
Schritt 2: Runde 2: Jedes erzählt es 2 weiter, also 2 · 2 = 4 Kinder. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 3: Runde 3: 2 · 2 · 2 = 8 Kinder. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 4: Die Basis 2 steht 3-mal da, also Exponent 3: 2³.
Typischer Fehler: 2³ ist nicht 2 · 3 = 6. Der Exponent zählt, wie oft die 2 dasteht: 2 · 2 · 2 = 8.
### Lernkarte „Potenzen ausrechnen“
Einstieg: Ein Bakterium teilt sich jede Stunde in zwei. Nach 5 Stunden sind es 2⁵ Bakterien. Wie viele das sind, heißt Wert der Potenz.
Regel: Eine Potenz rechnest du aus: lang ausschreiben, dann Schritt für Schritt malnehmen.
Wörter: 2⁵: gelesen „2 hoch 5“: 2 · 2 · 2 · 2 · 2; Wert der Potenz: das Ergebnis, wenn man die Potenz ausrechnet
Schritt 1: Schreibe 2⁵ lang aus: 2 · 2 · 2 · 2 · 2.
Schritt 2: Von links: 2 · 2 = 4, dann 4 · 2 = 8. [Tabelle: Stunde / 0 / 1 / 2 / 3 / 4 / 5; Bakterien / 1 / 2 / 4 / 8 / ? / ?]
Schritt 3: Weiter: 8 · 2 = 16 und 16 · 2 = 32. [Tabelle: Stunde / 0 / 1 / 2 / 3 / 4 / 5; Bakterien / 1 / 2 / 4 / 8 / 16 / 32]
Schritt 4: Also ist 2⁵ = 32. Nach 5 Stunden sind es 32 Bakterien.
Typischer Fehler: 2⁵ = 10 ist falsch: Das wäre 2 · 5. Nach 5 Stunden gäbe es dann nur 10 Bakterien statt 32.
### Lernkarte „Quadratzahlen bis 400“
Einstieg: Ein quadratischer Badboden hat 14 Reihen mit je 14 Fliesen. Das sind 14 · 14 Fliesen, kurz 14². So ein Ergebnis heißt Quadratzahl.
Regel: Hoch 2 heißt: Zahl mal sich selbst. Lerne die Quadratzahlen bis 20² = 400 auswendig.
Wörter: 14²: gelesen „14 hoch 2“ oder „14 zum Quadrat“: 14 · 14; Quadratzahl: eine Zahl mal sich selbst: 1, 4, 9, 16 …
Schritt 1: Gesucht ist 14² = 14 · 14.
Schritt 2: Teile die 14 Reihen in 10 und 4 Reihen. [Tabelle: Reihen / Rechnung / Fliesen; 10 / 10 · 14 / ?; 4 / 4 · 14 / ?; 14 / zusammen / ?]
Schritt 3: 10 Reihen haben 140 Fliesen, 4 Reihen haben 56. [Tabelle: Reihen / Rechnung / Fliesen; 10 / 10 · 14 / 140; 4 / 4 · 14 / 56; 14 / zusammen / ?]
Schritt 4: Zusammen: 140 + 56 = 196. Also ist 14² = 196. [Tabelle: Reihen / Rechnung / Fliesen; 10 / 10 · 14 / 140; 4 / 4 · 14 / 56; 14 / zusammen / 196]
Typischer Fehler: 14² = 28 ist falsch: Das wäre 14 · 2. Der Boden hat aber 14 Reihen, nicht 2.
### Lernkarte „Basis und Exponent nicht vertauschen“
Einstieg: Geht ein Geheimnis 3 Runden an je 2 Freunde, hören es zuletzt 8 Kinder. Bei 2 Runden an je 3 Freunde sind es 9. Basis und Exponent darf man nicht vertauschen.
Regel: Basis und Exponent darfst du nicht vertauschen. Vergleiche Potenzen, indem du beide ausrechnest.
Wörter: vertauschen: zwei Zahlen ihre Plätze wechseln lassen; 3²: gelesen „3 hoch 2“: 3 · 3; >: „ist größer als“
Schritt 1: 2³ = 2 · 2 · 2 = 8. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 2: 3² = 3 · 3 = 9. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 3: 9 ist mehr als 8: 3² > 2³.
Typischer Fehler: „2³ und 3² sind gleich, es sind ja dieselben Zahlen“ ist falsch. 8 Kinder sind nicht 9 Kinder.
### Lernkarte „Zehnerpotenzen für große Zahlen“
Einstieg: Ein großes Fußballstadion hat rund 70 000 Plätze. Bei so vielen Nullen verzählt man sich leicht. Darum schreibt man 7 · 10⁴ – mit einer Zehnerpotenz.
Regel: Der Exponent sagt, wie viele Nullen hinter der 1 stehen. 3 · 10⁵ = 300 000.
Wörter: Zehnerpotenz: eine Potenz mit der Basis 10: 10² = 100, 10³ = 1 000; 10⁴: 10 · 10 · 10 · 10 = 10 000: eine 1 mit 4 Nullen; Zehntausender: die Stelle links von den Tausendern (ZT)
Schritt 1: 10⁴ ist eine 1 mit 4 Nullen: 10 000. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 2: 7 · 10 000: Die 7 steht bei den Zehntausendern. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 3: Das Stadion hat rund 70 000 Plätze.
Typischer Fehler: Eine Null zu viel: 7 · 10⁴ ist nicht 700 000. Der Exponent 4 heißt genau 4 Nullen, also 70 000.
### Lernkarte „Potenzen mit negativer Basis“
Einstieg: Mal eine negative Zahl springt das Ergebnis auf die andere Seite der 0. Wie ein Lichtschalter: an, aus, an. So geht es bei einer negativen Basis.
Regel: Bei negativer Basis entscheidet der Exponent über das Vorzeichen. Gerade: plus, ungerade: minus.
Wörter: negative Basis: die Basis hat ein Minus, zum Beispiel (−2)³; (−2)³: (−2) · (−2) · (−2); die Klammer zeigt: Das Minus gehört zur Basis
Schritt 1: (−2)³ hat eine negative Basis: (−2) · (−2) · (−2). Start bei −2. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 2: (−2) · (−2) = 4: Das Ergebnis springt nach rechts. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 3: 4 · (−2) = −8: wieder auf die linke Seite. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: −3² und (−3)² verwechseln. Ohne Klammer gehört das Minus nicht zur Basis: −3² = −9, aber (−3)² = 9.

## Aufgabe VT3-172
Für eine natürliche Zahl n gilt (−1)ⁿ = −1. Wie groß ist (−1)ⁿ⁺¹ + (−1)ⁿ⁺² + (−1)²ⁿ?
Antwort: eine Zahl

## Aufgabe VT3-173
Ein Kind rechnet mit der Zahl 5. Die Schritte stehen in der Tabelle. In welcher Zeile steckt der erste Fehler, und wie groß ist −5² richtig?
[Tabelle in der Aufgabe]
Zeile | Das Kind schreibt
1 | (−5)² = (−5) · (−5) = 25.
2 | −5² = (−5) · (−5) = 25.
3 | Also sind −5² und (−5)² gleich.
4 | Beide haben den Wert 25.
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □  (Hinweis: Je Feld eine ganze Zahl.)
