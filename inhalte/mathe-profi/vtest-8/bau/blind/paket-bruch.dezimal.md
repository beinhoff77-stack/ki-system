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


## Lernkarten bis „stellenwerte“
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

## Aufgabe VT8-071
Bei der Zahl 4,568 werden die Ziffern an der Hundertstel- und an der Tausendstelstelle vertauscht. Welche Zahl entsteht? Um wie viele Tausendstel ist die neue Zahl größer als 4,568?
Felder zum Ausfüllen: Neue Zahl: 4,5□□, Unterschied: □ Tausendstel  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT8-072
Ein Kind schreibt 6 + 4/100 + 2/1 000 als Dezimalzahl. In welcher Zeile steckt der erste Fehler, und wie heißt die Zahl richtig?
[Tabelle: Zeile / Das Kind schreibt; 1 / Die 6 sind die Einer.; 2 / 4/100 sind 4 Hundertstel, also kommt die 4 direkt hinter das Komma.; 3 / 2/1 000 sind 2 Tausendstel, also kommt die 2 danach.; 4 / Ich schreibe 6,42.]
Felder zum Ausfüllen: Fehler in Zeile □, richtig: 6,□□□  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT8-073
Tim liest 0,306 und sagt: „Die 6 steht bei den Hundertsteln und ist 6/100 wert.“ Was stimmt?
A) Falsch, denn die 6 steht an dritter Stelle und gehört zu den Tausendsteln.
B) Richtig, denn die letzte Ziffer steht immer bei den Hundertsteln.
C) Falsch, denn die 6 steht bei den Zehnteln und ist 6/10 wert.
D) Richtig, denn nach dem Komma ist jede Ziffer ihren Wert in Hundertsteln wert.
Antwort: ein Buchstabe

## Aufgabe VT8-074
Schreibe als Dezimalzahl: 80 Hundertstel und 5 Tausendstel.
Antwort: eine Zahl

## Aufgabe VT8-075
Die Stellenwerttafel zeigt eine Zahl. Schreibe sie mit Komma. Wie viele Tausendstel ist die Ziffer 5 wert?
[Tabelle: E / z / h / t; 3 / 0 / 5 / 2]
Felder zum Ausfüllen: Zahl: □,□□□, die 5 ist □ Tausendstel wert  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Lernkarten bis „vergleichen_ordnen“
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

## Aufgabe VT8-076
Vergleiche die vier Zahlen 12,29 – 12,305 – 12,03 – 12,30 mit der Zahl 12,3. Wie viele sind kleiner, wie viele gleich, wie viele größer als 12,3?
Felder zum Ausfüllen: Kleiner: □, gleich: □, größer: □  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT8-077
Ein Kind vergleicht 3,07 und 3,1. In welcher Zeile steckt der erste Fehler, und welche Zahl ist größer? Gib sie als 3,□ an.
[Tabelle: Zeile / Das Kind schreibt; 1 / Beide Zahlen haben 3 Einer.; 2 / Ich vergleiche die Hundertstel: 7 ist mehr als 0.; 3 / Also ist 3,07 größer als 3,1.]
Felder zum Ausfüllen: Fehler in Zeile □, die größere Zahl ist 3,□  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT8-078
Eva sagt: „2,50 ist größer als 2,5, weil 50 größer ist als 5.“ Was stimmt?
A) Richtig, denn 50 Hundertstel sind mehr als 5 Zehntel.
B) Falsch, denn 2,5 = 2,50: eine Endnull ändert den Wert nicht.
C) Falsch, denn 2,5 ist größer, weil 5 mehr als 0 ist und die 0 nichts zählt.
D) Richtig, denn je mehr Ziffern eine Zahl hat, desto größer ist sie.
Antwort: ein Buchstabe

## Aufgabe VT8-079
Für wie viele Ziffern von 0 bis 9 im Kästchen gilt 3,2□ > 3,27?
Antwort: eine Zahl

## Aufgabe VT8-080
Die Tabelle zeigt Preise je kg. Welche Sorte kostet am zweitmeisten? Gib ihren Preis in Euro an.
[Tabelle: Sorte / Kirschen / Äpfel / Birnen / Beeren; Euro je kg / 1,9 / 1,99 / 2,05 / 2,5]
Antwort: eine Zahl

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

## Aufgabe VT8-081
Eine Zahl hat drei Nachkommastellen. Auf Hundertstel gerundet ist sie 7,25, auf Zehntel gerundet ist sie 7,3. Welches ist die größte Zahl, die das erfüllt?
Antwort: eine Zahl

## Aufgabe VT8-082
Ein Kind rundet 8,249 auf Zehntel. In welcher Zeile steckt der erste Fehler, und wie heißt das Ergebnis richtig?
[Tabelle: Zeile / Das Kind schreibt; 1 / Die Rundungsstelle ist die Zehntelstelle.; 2 / Ich runde erst auf Hundertstel: 8,249 wird 8,25.; 3 / Dann runde ich 8,25 auf Zehntel: 8,3.; 4 / Also ist 8,249 gerundet 8,3.]
Felder zum Ausfüllen: Fehler in Zeile □, richtig gerundet: 8,□  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT8-083
Jonas rundet 3,996 auf Hundertstel und schreibt 3,99. Was stimmt?
A) Falsch, denn die 6 rechts davon verlangt Aufrunden: 4,00.
B) Richtig, denn beim Runden schneidet man nur die letzte Ziffer ab.
C) Falsch, denn man rundet auf 3,90, weil die Rundungsstelle eine 9 ist.
D) Richtig, denn die 6 ist größer als 5, deshalb bleibt die 9 stehen.
Antwort: ein Buchstabe

## Aufgabe VT8-084
Auf einem Schild steht: „Der Fluss ist 8,4 km lang.“ Das ist auf Zehntel gerundet. Die wirkliche Länge hat zwei Nachkommastellen. Um wie viele Hundertstel unterscheiden sich die kürzeste und die längste mögliche Länge?
Antwort: eine Zahl

## Aufgabe VT8-085
Ein Brett ist 2,3449 m lang. Runde die Länge auf ganze Zentimeter. Gib sie in Metern an.
Antwort: eine Zahl (Einheit m, die Einheit nicht mitschreiben)

## Lernkarten bis „bruch_zu_dezimal“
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

## Aufgabe VT8-086
Ein Bruch hat den Nenner 40 und ist gleich der Dezimalzahl 0,375. Wie heißt sein Zähler? Welcher vollständig gekürzte Bruch ist 0,375?
Felder zum Ausfüllen: Zähler: □, gekürzt: □/□  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT8-087
Ein Kind schreibt 7/20 als Dezimalzahl. In welcher Zeile steckt der erste Fehler, und wie heißt die Dezimalzahl richtig?
[Tabelle: Zeile / Das Kind schreibt; 1 / Ich erweitere auf den Nenner 100: 20 · 5 = 100.; 2 / Der Zähler: 7 · 5 = 35, also 35/100.; 3 / 35/100 sind 35 Tausendstel, also 0,035.; 4 / Es gilt 7/20 = 0,035.]
Felder zum Ausfüllen: Fehler in Zeile □, richtig: 0,□□  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT8-088
Lea sagt: „1/4 = 0,4, denn der Nenner ist 4.“ Was stimmt?
A) Richtig, denn die Ziffer 4 aus dem Nenner kommt hinter das Komma.
B) Falsch, denn 1/4 = 25/100 = 0,25, und 0,4 wären 4/10.
C) Falsch, denn 1/4 = 0,14, weil 1 und 4 hintereinander stehen.
D) Richtig, denn 1 geteilt durch 4 ergibt 0,4.
Antwort: ein Buchstabe

## Aufgabe VT8-089
Der Bruch 9/25 soll als Dezimalzahl geschrieben werden. Mit welcher Zahl muss man erweitern, damit der Nenner 100 wird? Wie lautet die Dezimalzahl?
Felder zum Ausfüllen: Erweitert mit □, Dezimalzahl: 0,□□  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT8-090
Ein Behälter fasst 3/8 Liter. Wie viele Liter sind in 5 solchen Behältern? Schreibe das Ergebnis als Dezimalzahl.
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
Genau in der Mitte zwischen 0,34 und 0,41 liegt eine Zahl. Schreibe sie als vollständig gekürzten Bruch.
Felder zum Ausfüllen: Mitte als Bruch: □/□  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT8-092
Ein Kind schreibt 0,06 als Bruch. In welcher Zeile steckt der erste Fehler, und wie heißt der vollständig gekürzte Bruch richtig?
[Tabelle: Zeile / Das Kind schreibt; 1 / 0,06 hat 2 Nachkommastellen, also ist der Nenner 100.; 2 / Die 6 steht bei den Hundertsteln.; 3 / Also schreibe ich 60/100.; 4 / Gekürzt durch 20 ergibt das 3/5.]
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □/□  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT8-093
Jan schreibt 0,40 = 4/100, denn es sind zwei Nachkommastellen. Was stimmt?
A) Falsch, denn 0,40 sind 40/100, gekürzt 2/5.
B) Richtig, denn die 0 am Ende zählt nicht als Ziffer.
C) Falsch, denn 0,40 sind 4/10, und das ist nicht gleich 2/5.
D) Richtig, denn zwei Nachkommastellen heißen Nenner 100 und Zähler 4.
Antwort: ein Buchstabe

## Aufgabe VT8-094
Für das Kästchen soll eine Ziffer eingesetzt werden, damit 0,□5 gleich 3/20 ist. Welche Ziffer ist es?
Antwort: eine Zahl

## Aufgabe VT8-095
Ein Becher fasst 0,125 Liter. Welcher vollständig gekürzte Bruchteil eines Liters ist das? Wie viele solche Becher kann man mit 2 Litern füllen?
Felder zum Ausfüllen: Bruchteil: □/□ Liter, Becher aus 2 Litern: □  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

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
Ein Fahrrad kostet 240 €. Shop A gibt 1/8 Rabatt, Shop B gibt 15 % Rabatt. Wie viel Euro spart man bei Shop A, wie viel bei Shop B?
Felder zum Ausfüllen: Shop A: □ €, Shop B: □ €  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT8-097
Ein Kind sucht 1/8 als Dezimalzahl. In welcher Zeile steckt der erste Fehler, und wie heißt 1/8 richtig?
[Tabelle: Zeile / Das Kind schreibt; 1 / Es gilt 1/4 = 0,25.; 2 / 1/8 ist die Hälfte von 1/4.; 3 / Die Hälfte von 0,25 ist 0,15.; 4 / Also ist 1/8 = 0,15.]
Felder zum Ausfüllen: Fehler in Zeile □, richtig: 0,□□□  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT8-098
Tim sagt: „Ein Rabatt von 1/4 und ein Rabatt von 0,4 sind dasselbe.“ Was stimmt?
A) Richtig, denn die 4 steht in beiden Zahlen.
B) Falsch, denn 1/4 = 0,5 = 50 %, und das ist mehr als 0,4.
C) Falsch, denn 1/4 = 0,25 = 25 %, aber 0,4 = 40 %.
D) Richtig, denn 1/4 und 0,4 sind beide etwa ein Viertel.
Antwort: ein Buchstabe

## Aufgabe VT8-099
Bei einer Aktion sind 25 % der Plätze reserviert. Das sind 18 Plätze. Wie viele Plätze gibt es insgesamt?
Antwort: eine Zahl

## Aufgabe VT8-100
Die Tabelle zeigt drei Brüche. Wie viel Prozent sind es? Nutze die Merkwerte 3/4 und 1/5.
[Tabelle: Bruch / 3/4 / 2/5 / 3/5; Prozent / ? / ? / ?]
Felder zum Ausfüllen: Prozent: □, □, □  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Lernkarten bis „periodisch“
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
### Lernkarte „Periodische Dezimalzahlen“
Einstieg: Sechs Kinder teilen 5 € gerecht. Rechnest du 5 : 6, kommt 0,8333… heraus, ohne Ende. Solche Dezimalzahlen heißen periodisch.
Regel: Wiederholen sich Ziffern ohne Ende, ist die Zahl periodisch. Das passiert, wenn der gekürzte Nenner andere Primfaktoren als 2 und 5 hat.
Wörter: periodisch: eine Ziffer oder Ziffernfolge wiederholt sich ohne Ende; Periode: die Ziffern, die sich immer wiederholen; Periodenstrich: ein Strich über der Periode: 0,83̅
Schritt 1: 5 : 6 = 0, Rest 5. Dann 50 : 6 = 8, Rest 2. [Tabelle: 5 : 6 / 0 / 5; 50 : 6 / 8 / 2]
Schritt 2: Dann 20 : 6 = 3, Rest 2. Derselbe Rest kommt immer wieder. [Tabelle: 5 : 6 / 0 / 5; 50 : 6 / 8 / 2; 20 : 6 / 3 / 2; 20 : 6 / 3 / 2]
Schritt 3: Die 3 ist die Periode. Mit Periodenstrich: 5/6 = 0,83̅.
Typischer Fehler: 1/3 = 0,3 ist falsch: Drei Kinder mit je 0,30 € hätten nur 0,90 €. Richtig ist 0,3̅.

## Aufgabe VT8-101
Rechne 8 : 15 mit Rest wie in der Lernkarte. Wie viele Ziffern stehen hinter dem Komma, bevor die Periode beginnt? Welcher Rest kommt zum zweiten Mal vor? Welche Ziffer steht an der 40. Nachkommastelle?
Felder zum Ausfüllen: Vor der Periode: □ Ziffer(n), wiederholter Rest: □, 40. Nachkommastelle: □  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT8-102
Ein Kind rechnet 1 : 6 mit Rest. In welcher Zeile steckt der erste Fehler, und welche Ziffer steht richtig hinter der 1 im Ergebnis?
[Tabelle: Zeile / Das Kind schreibt; 1 / 1 : 6 = 0, Rest 1.; 2 / 10 : 6 = 1, Rest 4.; 3 / 40 : 6 = 7, Rest 4.; 4 / Der Rest 4 kommt wieder, also wiederholt sich die Ziffer.]
Felder zum Ausfüllen: Fehler in Zeile □, richtige Ziffer: □  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT8-103
Lisa sagt: „3/20 ist periodisch, denn 20 ist durch 2 teilbar und nicht durch 5.“ Was stimmt?
A) Richtig, denn jede Zahl mit einer geraden Zahl im Nenner ist periodisch.
B) Falsch, denn 3/20 ist periodisch, weil man durch 20 nie glatt teilen kann.
C) Richtig, denn 20 ist keine Primzahl und deshalb periodisch.
D) Falsch, denn 20 = 2 · 2 · 5 hat nur die Primfaktoren 2 und 5: endlich.
Antwort: ein Buchstabe

## Aufgabe VT8-104
Für einen Bruch 1/n ist die Dezimalzahl 0,1666… Wie heißt n?
Antwort: eine Zahl

## Aufgabe VT8-105
Elf Kinder teilen 3 Liter Saft gerecht. Jedes bekommt 3/11 Liter. Es gilt 3/11 = 0,272727… Welche Ziffer steht an der 30. Nachkommastelle?
Antwort: eine Zahl

## Lernkarten bis „verstehen“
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
### Lernkarte „Periodische Dezimalzahlen“
Einstieg: Sechs Kinder teilen 5 € gerecht. Rechnest du 5 : 6, kommt 0,8333… heraus, ohne Ende. Solche Dezimalzahlen heißen periodisch.
Regel: Wiederholen sich Ziffern ohne Ende, ist die Zahl periodisch. Das passiert, wenn der gekürzte Nenner andere Primfaktoren als 2 und 5 hat.
Wörter: periodisch: eine Ziffer oder Ziffernfolge wiederholt sich ohne Ende; Periode: die Ziffern, die sich immer wiederholen; Periodenstrich: ein Strich über der Periode: 0,83̅
Schritt 1: 5 : 6 = 0, Rest 5. Dann 50 : 6 = 8, Rest 2. [Tabelle: 5 : 6 / 0 / 5; 50 : 6 / 8 / 2]
Schritt 2: Dann 20 : 6 = 3, Rest 2. Derselbe Rest kommt immer wieder. [Tabelle: 5 : 6 / 0 / 5; 50 : 6 / 8 / 2; 20 : 6 / 3 / 2; 20 : 6 / 3 / 2]
Schritt 3: Die 3 ist die Periode. Mit Periodenstrich: 5/6 = 0,83̅.
Typischer Fehler: 1/3 = 0,3 ist falsch: Drei Kinder mit je 0,30 € hätten nur 0,90 €. Richtig ist 0,3̅.
### Lernkarte „Aussagen über Dezimalzahlen prüfen“
Einstieg: Jemand behauptet: „Zwischen 0,1 s und 0,2 s gibt es keine Zeit“. Doch die Stoppuhr zeigt 0,15 s. Ein Beispiel gegen eine Aussage heißt Gegenbeispiel.
Regel: Prüfe Aussagen Stelle für Stelle. Ein Gegenbeispiel genügt, um eine Aussage zu widerlegen.
Wörter: Gegenbeispiel: ein Beispiel, das zeigt: Die Aussage stimmt nicht
Schritt 1: Hänge Endnullen an: 0,1 = 0,10 und 0,2 = 0,20.
Schritt 2: Dazwischen liegen 0,11, 0,12 und so weiter bis 0,19. [Bild ohne Text]
Schritt 3: 0,15 ist ein Gegenbeispiel. Die Aussage ist falsch. [Bild ohne Text]
Typischer Fehler: „3,14 ist größer als 3,2, weil 14 > 2“ ist falsch. Bei den Zehnteln gilt 1 < 2, also ist 3,14 kleiner.

## Aufgabe VT8-106
Eine Aussage lautet: „Eine Zahl mit mehr Nachkommastellen ist immer größer als eine mit weniger.“ Die Tabelle zeigt vier Paare. Bei genau zwei Paaren ist die Zahl mit mehr Stellen kleiner (Gegenbeispiele). Welche Paare sind das?
[Tabelle: Paar / Mehr Stellen / Weniger Stellen; 1 / 0,375 / 0,8; 2 / 4,15 / 4,2; 3 / 2,061 / 2,06; 4 / 7,31 / 7,3]
Felder zum Ausfüllen: Gegenbeispiele sind die Paare □ und □  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT8-107
Marc behauptet: „0,125 ist größer als 0,25, weil es mehr Ziffern hat.“ Wie kann man das widerlegen?
A) Man muss mehr Zahlen testen, denn ein Beispiel genügt nicht.
B) Man kann es nicht widerlegen, denn mehr Ziffern sind immer größer.
C) Mit Endnullen: 0,25 = 0,250, denn 125 Tausendstel sind weniger als 250.
D) Mit dem Taschenrechner, denn nur der kann 0,125 und 0,25 vergleichen.
Antwort: ein Buchstabe

## Aufgabe VT8-108
Ein Kind prüft die Behauptung „Beim Runden wird eine Zahl immer kleiner“. In welcher Zeile steckt der erste Fehler, und wie heißt 2,36 richtig gerundet auf Zehntel?
[Tabelle: Zeile / Das Kind schreibt; 1 / Ich teste 2,34 auf Zehntel: 2,3, kleiner.; 2 / Ich teste 2,36 auf Zehntel: 2,3, kleiner.; 3 / Ich teste 2,31 auf Zehntel: 2,3, kleiner.; 4 / Es gibt kein Gegenbeispiel, die Behauptung stimmt.]
Felder zum Ausfüllen: Fehler in Zeile □, richtig gerundet: 2,□  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT8-109
Eine Aussage lautet: „Jeder Bruch 1/n mit geradem Nenner n ist als Dezimalzahl endlich.“ Für welchen kleinsten geraden Nenner n ab 2 ist die Aussage falsch (Gegenbeispiel)?
Antwort: eine Zahl

## Aufgabe VT8-110
Kai rechnet 3 · 0,33 = 0,99 und sagt: „Dann ist 3 · 1/3 nicht 1, sondern 0,99.“ Was stimmt?
A) Richtig, denn 1/3 ist genau 0,33 und 3 · 0,33 ist 0,99.
B) Falsch, denn 1/3 ist 0,13, und 3 · 0,13 ist 0,39.
C) Richtig, denn periodische Zahlen kann man nicht malnehmen, also bleibt es 0,99.
D) Falsch, denn 1/3 = 0,3̅ ist periodisch; 0,33 ist nur gerundet.
Antwort: ein Buchstabe
