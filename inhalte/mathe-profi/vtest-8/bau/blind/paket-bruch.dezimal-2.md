# Blindlösung bruch.dezimal (Klasse 6)

Hinweis: Die Bilder der Lernkarten sind hier als Text wiedergegeben (Tabellen, Äste, Linien); Zeichnungen ohne Text fehlen.
Du bist ein Kind der 6. Klasse und löst Aufgaben nur mit dem, was in den Lernkarten (Erklärungen) und im Aufgabentext steht.
Du hast keine anderen Hilfen. Für JEDE Aufgabe gib an:
1. deine Antwort. FORMAT: Auswahl: ein Buchstabe "A" bis "D". Zahl: eine JSON-Zahl mit Dezimalpunkt (zum Beispiel 4 oder 2.5), ohne Einheit. Felder (□): eine JSON-Liste von Zahlen in der Reihenfolge der Felder, zum Beispiel [3, 9],
2. "unbekannte_woerter": jedes Wort oder Zeichen, das du aus den Lernkarten nicht kennst oder nicht verstehst (Liste; wenn keins: ["keins"]),
3. "zweite_lesart": jede zweite mögliche Lesart des Textes oder der Optionen, bei der eine andere Antwort herauskäme (Text; wenn keine: "keine"),
4. "lesen": "einmal", wenn du die Aufgabe beim ersten Lesen verstanden hast, sonst "zweimal",
5. "unsicher": wenn du dir bei der Antwort unsicher bist: warum (sonst "").
Gib das Ergebnis als JSON-Objekt aus, ein Eintrag je Aufgabe: {"VT8-001": {"antwort": ..., "unbekannte_woerter": [...], "zweite_lesart": "...", "lesen": "einmal", "unsicher": ""}, ...}


## Lernkarten bis „runden“
Ziel des Themas: Dezimalzahlen lesen, vergleichen, runden und zwischen Bruch und Dezimalzahl umwandeln – endlich und periodisch.
Merke: Stellen nach dem Komma: Zehntel, Hundertstel, Tausendstel. | Vergleichen: Nullen anhängen, Stelle für Stelle von links. | Runden: nur die Ziffer rechts neben der Rundungsstelle zählt (ab 5 aufrunden). | Bruch → Dezimalzahl: auf 10, 100, 1 000 erweitern oder Zähler : Nenner. | Endlich nur, wenn der gekürzte Nenner nur 2 und 5 enthält; sonst periodisch (0,3̅).
### Lernkarte „Stellenwerte nach dem Komma“
Einstieg: Die Waage auf dem Markt zeigt 3,472 kg Äpfel. Vor dem Komma stehen ganze Kilogramm, dahinter Teile davon. Jede Ziffer hat einen Stellenwert.
Regel: Der Platz bestimmt den Wert einer Ziffer. Nach dem Komma kommen Zehntel, Hundertstel und Tausendstel.
Wörter: Stellenwert: wie viel eine Ziffer an ihrem Platz wert ist; Stellenwerttafel: eine Tabelle mit einer Spalte für jede Stelle: E, z, h, t; Hundertstel: die 2. Stelle nach dem Komma: 1/100
Schritt 1: Trage 3,472 in die Stellenwerttafel ein.
Schritt 2: Die 7 steht in der Spalte h, bei den Hundertsteln. [Bild ohne Text]
Schritt 3: Die 7 ist also 7/100 = 0,07 kg wert. Das sind 70 g.
Typischer Fehler: Die 7 ist nicht 7 wert. Sonst lägen 7 kg mehr auf der Waage. Sie bedeutet 7 Hundertstel, also 70 g.
### Lernkarte „Dezimalzahlen vergleichen“
Einstieg: Ein Apfel kostet 0,45 €, eine Birne 0,5 €. In Cent ist es leicht: 45 gegen 50 Cent. So kannst du Dezimalzahlen vergleichen.
Regel: Fülle mit Endnullen auf und vergleiche von links. Erst die Ganzen, dann Zehntel, dann Hundertstel.
Wörter: Dezimalzahl: eine Zahl mit Komma, z. B. 0,45; Endnull: eine 0 ganz hinten nach dem Komma; sie ändert den Wert nicht
Schritt 1: Hänge an 0,5 eine Endnull an: 0,5 = 0,50. Das sind 50 Cent.
Schritt 2: Vergleiche bei den Zehnteln: 4 gegen 5.
Schritt 3: 4 ist kleiner als 5, also 0,45 < 0,5. Der Apfel ist billiger. [Bild ohne Text]
Typischer Fehler: „0,45 ist größer, weil 45 > 5“ ist falsch. 0,5 sind 5 Zehntel, also 50 Cent.
### Lernkarte „Dezimalzahlen runden“
Einstieg: Die Waage zeigt 4,368 kg Kartoffeln. So genau will das niemand aufschreiben, „etwa 4,4 kg“ genügt. Das heißt Runden.
Regel: Schau nur auf die Ziffer direkt rechts der Rundungsstelle. Bei 0 bis 4 abrunden, bei 5 bis 9 aufrunden.
Wörter: Runden: eine Zahl auf weniger Stellen abkürzen, möglichst nah am echten Wert; Rundungsstelle: die letzte Stelle, die stehen bleibt
Schritt 1: Runde auf Zehntel: Die Rundungsstelle ist die 3.
Schritt 2: Rechts daneben steht eine 6. Das ist 5 oder mehr, also aufrunden.
Schritt 3: 4,368 liegt näher an 4,4 als an 4,3: 4,4 kg. [Bild ohne Text]
Typischer Fehler: 2,349 erst zu 2,35 und dann zu 2,4 runden ist falsch. Es zählt nur die Ziffer direkt rechts: 2,3.

## Aufgabe VT8-084
Auf einem Schild steht: „Der Fluss ist 8,4 km lang.“ Das ist auf Zehntel gerundet. Die wirkliche Länge hat genau zwei Nachkommastellen. Um wie viele Hundertstel ist die längste mögliche Länge größer als die kürzeste mögliche Länge?
Antwort: eine Zahl

## Lernkarten bis „dezimal_zu_bruch“
Ziel des Themas: Dezimalzahlen lesen, vergleichen, runden und zwischen Bruch und Dezimalzahl umwandeln – endlich und periodisch.
Merke: Stellen nach dem Komma: Zehntel, Hundertstel, Tausendstel. | Vergleichen: Nullen anhängen, Stelle für Stelle von links. | Runden: nur die Ziffer rechts neben der Rundungsstelle zählt (ab 5 aufrunden). | Bruch → Dezimalzahl: auf 10, 100, 1 000 erweitern oder Zähler : Nenner. | Endlich nur, wenn der gekürzte Nenner nur 2 und 5 enthält; sonst periodisch (0,3̅).
### Lernkarte „Stellenwerte nach dem Komma“
Einstieg: Die Waage auf dem Markt zeigt 3,472 kg Äpfel. Vor dem Komma stehen ganze Kilogramm, dahinter Teile davon. Jede Ziffer hat einen Stellenwert.
Regel: Der Platz bestimmt den Wert einer Ziffer. Nach dem Komma kommen Zehntel, Hundertstel und Tausendstel.
Wörter: Stellenwert: wie viel eine Ziffer an ihrem Platz wert ist; Stellenwerttafel: eine Tabelle mit einer Spalte für jede Stelle: E, z, h, t; Hundertstel: die 2. Stelle nach dem Komma: 1/100
Schritt 1: Trage 3,472 in die Stellenwerttafel ein.
Schritt 2: Die 7 steht in der Spalte h, bei den Hundertsteln. [Bild ohne Text]
Schritt 3: Die 7 ist also 7/100 = 0,07 kg wert. Das sind 70 g.
Typischer Fehler: Die 7 ist nicht 7 wert. Sonst lägen 7 kg mehr auf der Waage. Sie bedeutet 7 Hundertstel, also 70 g.
### Lernkarte „Dezimalzahlen vergleichen“
Einstieg: Ein Apfel kostet 0,45 €, eine Birne 0,5 €. In Cent ist es leicht: 45 gegen 50 Cent. So kannst du Dezimalzahlen vergleichen.
Regel: Fülle mit Endnullen auf und vergleiche von links. Erst die Ganzen, dann Zehntel, dann Hundertstel.
Wörter: Dezimalzahl: eine Zahl mit Komma, z. B. 0,45; Endnull: eine 0 ganz hinten nach dem Komma; sie ändert den Wert nicht
Schritt 1: Hänge an 0,5 eine Endnull an: 0,5 = 0,50. Das sind 50 Cent.
Schritt 2: Vergleiche bei den Zehnteln: 4 gegen 5.
Schritt 3: 4 ist kleiner als 5, also 0,45 < 0,5. Der Apfel ist billiger. [Bild ohne Text]
Typischer Fehler: „0,45 ist größer, weil 45 > 5“ ist falsch. 0,5 sind 5 Zehntel, also 50 Cent.
### Lernkarte „Dezimalzahlen runden“
Einstieg: Die Waage zeigt 4,368 kg Kartoffeln. So genau will das niemand aufschreiben, „etwa 4,4 kg“ genügt. Das heißt Runden.
Regel: Schau nur auf die Ziffer direkt rechts der Rundungsstelle. Bei 0 bis 4 abrunden, bei 5 bis 9 aufrunden.
Wörter: Runden: eine Zahl auf weniger Stellen abkürzen, möglichst nah am echten Wert; Rundungsstelle: die letzte Stelle, die stehen bleibt
Schritt 1: Runde auf Zehntel: Die Rundungsstelle ist die 3.
Schritt 2: Rechts daneben steht eine 6. Das ist 5 oder mehr, also aufrunden.
Schritt 3: 4,368 liegt näher an 4,4 als an 4,3: 4,4 kg. [Bild ohne Text]
Typischer Fehler: 2,349 erst zu 2,35 und dann zu 2,4 runden ist falsch. Es zählt nur die Ziffer direkt rechts: 2,3.
### Lernkarte „Bruch in Dezimalzahl umwandeln“
Einstieg: Im Rezept steht 3/8 Liter Milch. Dein Messbecher zeigt aber nur Kommazahlen. Du musst den Bruch in eine Dezimalzahl umwandeln.
Regel: Erweitere auf 10, 100 oder 1 000 und schreibe mit Komma. Geht das nicht, teile den Zähler durch den Nenner.
Wörter: Dezimalzahl: eine Zahl mit Komma, z. B. 0,375; Zehnerbruch: ein Bruch mit dem Nenner 10, 100 oder 1 000
Schritt 1: 3/8 liegt beim 3. von 8 Strichen. [Bild ohne Text]
Schritt 2: Mach daraus einen Zehnerbruch: 8 · 125 = 1 000.
Schritt 3: Erweitere mit 125: 3/8 = 375/1 000.
Schritt 4: 375 Tausendstel sind 0,375 Liter. [Bild ohne Text]
Typischer Fehler: 3/8 = 3,8 ist falsch: Dann bräuchtest du fast 4 Liter Milch. Der Bruchstrich bedeutet 3 : 8.
### Lernkarte „Dezimalzahl als Bruch schreiben“
Einstieg: An der Kasse bekommst du 0,35 € zurück, also 35 Cent. Ein Euro hat 100 Cent. So schreibst du die Zahl als Bruch: 35/100.
Regel: Der Nenner bekommt so viele Nullen wie Nachkommastellen. Danach kürzt du.
Wörter: Nachkommastelle: eine Ziffer hinter dem Komma
Schritt 1: 0,35 hat 2 Nachkommastellen. Die 5 steht bei den Hundertsteln. [Bild ohne Text]
Schritt 2: Also kommt 100 in den Nenner: 0,35 = 35/100.
Schritt 3: Kürze durch 5: 35/100 = 7/20. [Bild ohne Text]
Typischer Fehler: 0,35 = 35/10 ist falsch: Das wären 3,50 €, zehnmal zu viel. Zwei Nachkommastellen heißen Nenner 100.

## Aufgabe VT8-091
Genau in der Mitte zwischen einer Zahl und 0,41 liegt 0,375. Wie heißt die Zahl? Schreibe sie als vollständig gekürzten Bruch.
Felder zum Ausfüllen: Die Zahl ist 0,□□, als Bruch □/□  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT8-094
Genau in der Mitte zwischen 0,34 und 0,41 liegt eine Zahl. Schreibe sie als vollständig gekürzten Bruch.
Felder zum Ausfüllen: Mitte als Bruch: □/□  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT8-095
Ein Becher fasst 0,125 Liter. Das ist ein Bruchteil eines Liters. Wie viele solche Becher kann man mit 2 Litern füllen?
Antwort: eine Zahl

## Lernkarten bis „merkwerte“
Ziel des Themas: Dezimalzahlen lesen, vergleichen, runden und zwischen Bruch und Dezimalzahl umwandeln – endlich und periodisch.
Merke: Stellen nach dem Komma: Zehntel, Hundertstel, Tausendstel. | Vergleichen: Nullen anhängen, Stelle für Stelle von links. | Runden: nur die Ziffer rechts neben der Rundungsstelle zählt (ab 5 aufrunden). | Bruch → Dezimalzahl: auf 10, 100, 1 000 erweitern oder Zähler : Nenner. | Endlich nur, wenn der gekürzte Nenner nur 2 und 5 enthält; sonst periodisch (0,3̅).
### Lernkarte „Stellenwerte nach dem Komma“
Einstieg: Die Waage auf dem Markt zeigt 3,472 kg Äpfel. Vor dem Komma stehen ganze Kilogramm, dahinter Teile davon. Jede Ziffer hat einen Stellenwert.
Regel: Der Platz bestimmt den Wert einer Ziffer. Nach dem Komma kommen Zehntel, Hundertstel und Tausendstel.
Wörter: Stellenwert: wie viel eine Ziffer an ihrem Platz wert ist; Stellenwerttafel: eine Tabelle mit einer Spalte für jede Stelle: E, z, h, t; Hundertstel: die 2. Stelle nach dem Komma: 1/100
Schritt 1: Trage 3,472 in die Stellenwerttafel ein.
Schritt 2: Die 7 steht in der Spalte h, bei den Hundertsteln. [Bild ohne Text]
Schritt 3: Die 7 ist also 7/100 = 0,07 kg wert. Das sind 70 g.
Typischer Fehler: Die 7 ist nicht 7 wert. Sonst lägen 7 kg mehr auf der Waage. Sie bedeutet 7 Hundertstel, also 70 g.
### Lernkarte „Dezimalzahlen vergleichen“
Einstieg: Ein Apfel kostet 0,45 €, eine Birne 0,5 €. In Cent ist es leicht: 45 gegen 50 Cent. So kannst du Dezimalzahlen vergleichen.
Regel: Fülle mit Endnullen auf und vergleiche von links. Erst die Ganzen, dann Zehntel, dann Hundertstel.
Wörter: Dezimalzahl: eine Zahl mit Komma, z. B. 0,45; Endnull: eine 0 ganz hinten nach dem Komma; sie ändert den Wert nicht
Schritt 1: Hänge an 0,5 eine Endnull an: 0,5 = 0,50. Das sind 50 Cent.
Schritt 2: Vergleiche bei den Zehnteln: 4 gegen 5.
Schritt 3: 4 ist kleiner als 5, also 0,45 < 0,5. Der Apfel ist billiger. [Bild ohne Text]
Typischer Fehler: „0,45 ist größer, weil 45 > 5“ ist falsch. 0,5 sind 5 Zehntel, also 50 Cent.
### Lernkarte „Dezimalzahlen runden“
Einstieg: Die Waage zeigt 4,368 kg Kartoffeln. So genau will das niemand aufschreiben, „etwa 4,4 kg“ genügt. Das heißt Runden.
Regel: Schau nur auf die Ziffer direkt rechts der Rundungsstelle. Bei 0 bis 4 abrunden, bei 5 bis 9 aufrunden.
Wörter: Runden: eine Zahl auf weniger Stellen abkürzen, möglichst nah am echten Wert; Rundungsstelle: die letzte Stelle, die stehen bleibt
Schritt 1: Runde auf Zehntel: Die Rundungsstelle ist die 3.
Schritt 2: Rechts daneben steht eine 6. Das ist 5 oder mehr, also aufrunden.
Schritt 3: 4,368 liegt näher an 4,4 als an 4,3: 4,4 kg. [Bild ohne Text]
Typischer Fehler: 2,349 erst zu 2,35 und dann zu 2,4 runden ist falsch. Es zählt nur die Ziffer direkt rechts: 2,3.
### Lernkarte „Bruch in Dezimalzahl umwandeln“
Einstieg: Im Rezept steht 3/8 Liter Milch. Dein Messbecher zeigt aber nur Kommazahlen. Du musst den Bruch in eine Dezimalzahl umwandeln.
Regel: Erweitere auf 10, 100 oder 1 000 und schreibe mit Komma. Geht das nicht, teile den Zähler durch den Nenner.
Wörter: Dezimalzahl: eine Zahl mit Komma, z. B. 0,375; Zehnerbruch: ein Bruch mit dem Nenner 10, 100 oder 1 000
Schritt 1: 3/8 liegt beim 3. von 8 Strichen. [Bild ohne Text]
Schritt 2: Mach daraus einen Zehnerbruch: 8 · 125 = 1 000.
Schritt 3: Erweitere mit 125: 3/8 = 375/1 000.
Schritt 4: 375 Tausendstel sind 0,375 Liter. [Bild ohne Text]
Typischer Fehler: 3/8 = 3,8 ist falsch: Dann bräuchtest du fast 4 Liter Milch. Der Bruchstrich bedeutet 3 : 8.
### Lernkarte „Dezimalzahl als Bruch schreiben“
Einstieg: An der Kasse bekommst du 0,35 € zurück, also 35 Cent. Ein Euro hat 100 Cent. So schreibst du die Zahl als Bruch: 35/100.
Regel: Der Nenner bekommt so viele Nullen wie Nachkommastellen. Danach kürzt du.
Wörter: Nachkommastelle: eine Ziffer hinter dem Komma
Schritt 1: 0,35 hat 2 Nachkommastellen. Die 5 steht bei den Hundertsteln. [Bild ohne Text]
Schritt 2: Also kommt 100 in den Nenner: 0,35 = 35/100.
Schritt 3: Kürze durch 5: 35/100 = 7/20. [Bild ohne Text]
Typischer Fehler: 0,35 = 35/10 ist falsch: Das wären 3,50 €, zehnmal zu viel. Zwei Nachkommastellen heißen Nenner 100.
### Lernkarte „Merkwerte: Bruch, Dezimalzahl, Prozent“
Einstieg: Im Laden steht „Die Hälfte gratis!“. Die Waage zeigt 0,5 kg, der Prospekt 50 %. Das ist immer derselbe Anteil. Solche Merkwerte kennst du am besten auswendig.
Regel: Merke 1/2, 1/4, 3/4, 1/5, 1/8 als Dezimalzahl und Prozent. Andere Werte leitest du davon ab.
Wörter: Merkwert: ein Bruch mit seiner Dezimalzahl, den man auswendig weiß, z. B. 1/2 = 0,5; Prozent: Hundertstel: 25 % = 25/100 = 0,25
Schritt 1: Die Hälfte: 1/2 = 0,5. Die Hälfte davon: 1/4 = 0,25. [Tabelle: Dezimal / 0,5 / 0,25 / ? / ? / ?]
Schritt 2: Drei Viertel sind dreimal so viel: 3/4 = 0,75. [Tabelle: Dezimal / 0,5 / 0,25 / 0,75 / ? / ?]
Schritt 3: 1/5 = 2/10 = 0,2. Und 1/8 ist die Hälfte von 1/4: 0,125. [Tabelle: Dezimal / 0,5 / 0,25 / 0,75 / 0,2 / 0,125]
Schritt 4: Prozent heißt Hundertstel: 0,25 = 25/100 = 25 %. [Tabelle: Dezimal / 0,5 / 0,25 / 0,75 / 0,2 / 0,125; Prozent / 50 % / 25 % / 75 % / 20 % / 12,5 %]
Typischer Fehler: 1/5 ist nicht 0,5. Ein Fünftel ist viel weniger als die Hälfte: 1/5 = 2/10 = 0,2.

## Aufgabe VT8-096
Ein Fahrrad wird mit Rabatt verkauft. Shop A gibt 1/8 Rabatt, und man spart dort 30 €. Shop B gibt 15 % Rabatt auf denselben Preis. Wie viel Euro kostet das Fahrrad ohne Rabatt? Wie viel Euro spart man bei Shop B?
Felder zum Ausfüllen: Preis: □ €, Ersparnis bei B: □ €  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder
