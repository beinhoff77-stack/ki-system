# Blindlösung daten.darstellen (Klasse 6)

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


## Lernkarten bis „relative_haeufigkeit“
Ziel des Themas: Daten erfassen, absolute und relative Häufigkeiten bestimmen, Säulen- und Kreisdiagramme berechnen und irreführende Diagramme erkennen.
Merke: Absolute Häufigkeit: wie oft. Relative Häufigkeit: absolute Häufigkeit : Gesamtzahl. | Alle relativen Häufigkeiten zusammen: 1 = 100 %. | Säulendiagramm: Höhe = Anzahl : Maßstab, Achse ab 0. | Kreisdiagramm: Winkel = relative Häufigkeit · 360°, 1 % = 3,6°. | Täuschung erkennen: Achse ab 0? Gleiche Abstände? Bilder statt Säulen?
### Lernkarte „Absolute Häufigkeit zählen“
Einstieg: In der Pause würfelt ihr: 2, 4, 2, 6, 2, 4. Wie oft kam die 2? Diese Anzahl heißt absolute Häufigkeit.
Regel: Zähle mit einer Strichliste, wie oft ein Wert vorkommt. Alle Striche zusammen ergeben die Zahl der Würfe.
Wörter: Urliste: die Werte in der Reihenfolge, in der sie gesammelt wurden; Strichliste: für jeden Wert ein Strich; absolute Häufigkeit: wie oft ein Wert vorkommt
Schritt 1: Geh die Urliste der Reihe nach durch.
Schritt 2: Mach für jeden Wert einen Strich in der Strichliste. [Tabelle: Striche / ||| / || / |]
Schritt 3: Bei der 2 stehen 3 Striche. Die absolute Häufigkeit ist 3. [Tabelle: Striche / ||| / || / |; Anzahl / 3 / 2 / 1]
Typischer Fehler: 3 verschiedene Augenzahlen sind keine Häufigkeit. Gefragt ist, wie oft die 2 gewürfelt wurde.
### Lernkarte „Relative Häufigkeit bestimmen“
Einstieg: Lena würfelt 25-mal und hat 7 Sechsen, Tom 50-mal und 11 Sechsen. Wer hatte öfter Glück? Vergleiche den Anteil: die relative Häufigkeit.
Regel: Relative Häufigkeit ist Anzahl durch Gesamtzahl. Alle relativen Häufigkeiten zusammen ergeben 100 %.
Wörter: relative Häufigkeit: absolute Häufigkeit geteilt durch die Gesamtzahl; Gesamtzahl: die Anzahl aller Werte, hier aller Würfe
Schritt 1: Lena: 7 Sechsen geteilt durch die Gesamtzahl 25. 7 : 25 = 28 %.
Schritt 2: Tom: 11 : 50 = 0,22 = 22 %.
Schritt 3: 28 % ist mehr als 22 %. Lena hatte öfter eine Sechs. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: 7 Sechsen sind nicht 7 %. 7 % wären 7 Sechsen bei 100 Würfen. Teile durch die Gesamtzahl 25.

## Aufgabe VT3-029
Bei 50 Würfen eines Würfels fiel die Sechs 10-mal. Es wird 50-mal weitergewürfelt. Wie oft muss in diesen weiteren 50 Würfen eine Sechs fallen, damit die relative Häufigkeit der Sechs bei allen 100 Würfen genau 25 % beträgt?
Antwort: eine Zahl

## Aufgabe VT3-030
18 von 24 Kindern einer Klasse antworten bei einer Umfrage mit „ja“. Welche Angabe beschreibt diesen Anteil?
A) 0,18
B) 0,75
C) 4/3
D) 0,24

## Aufgabe VT3-031
Bei 250 Würfen eines Würfels fiel die Sechs 40-mal.
Zeile 1: Die Sechs fiel 40-mal bei 250 Würfen.
Zeile 2: Die relative Häufigkeit ist 250 : 40 = 6,25.
Zeile 3: Das sind 625 %.
Zeile 4: Die Sechs fiel also in 625 % der Würfe. In welcher Zeile steckt der erste Fehler, und wie viel Prozent ist die relative Häufigkeit richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ %  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-032
Ein Würfel wird 8-mal geworfen. Kann die relative Häufigkeit der Sechs dabei genau 30 % betragen?
A) Nein, denn 30 % von 8 sind 2,4 und die Zahl der Sechsen muss eine ganze Zahl sein.
B) Ja, denn 30 % von 8 sind 2,4 Würfe und man rundet auf 2 Sechsen.
C) Ja, denn die relative Häufigkeit kann bei jeder Versuchsreihe jeden Wert zwischen 0 % und 100 % haben.
D) Nein, denn bei 8 Würfen ist die relative Häufigkeit der Sechs höchstens 25 %.

## Aufgabe VT3-033
In der Klasse 6a wählen 8 von 25 Kindern Fußball als Lieblingssport, in der Klasse 6b 9 von 30 Kindern. Jonas sagt: „In der 6b ist Fußball beliebter, denn dort wählen mehr Kinder Fußball.“ Welche Antwort stimmt?
A) Jonas hat recht, denn in der 6b wählen mit 9 mehr Kinder Fußball als mit 8 in der 6a.
B) Die Klassen lassen sich nicht vergleichen, denn sie haben verschieden viele Kinder und die Anzahlen sind nicht gleich.
C) Jonas hat nicht recht, denn 8 : 25 ergibt 32 % und 9 : 30 ergibt 30 %.
D) Jonas hat nicht recht, denn 8 von 25 und 9 von 30 sind derselbe Anteil, nämlich 30 %.

## Aufgabe VT3-034
Ein Würfel wird 120-mal geworfen. Welche Aussage über die relative Häufigkeit der Sechs stimmt auf jeden Fall?
A) Sie beträgt genau 1/6, denn die Sechs hat die Wahrscheinlichkeit 1/6.
B) Sie ist ein Vielfaches von 1/120, denn jede Sechs erhöht die Trefferzahl um genau 1.
C) Sie ist größer als 0, denn die Sechs steht auf dem Würfel.
D) Sie ist kleiner als die relative Häufigkeit der Eins, denn die Sechs ist die größte Zahl.

## Aufgabe VT3-035
Mia würfelt 20-mal und erhält 5 Sechsen. Jonas würfelt 80-mal und erhält 10 Sechsen. Wie groß ist die relative Häufigkeit der Sechs bei allen 100 Würfen zusammen (in Prozent)?
Antwort: eine Zahl (Einheit %)

## Lernkarten bis „saeulendiagramm“
Ziel des Themas: Daten erfassen, absolute und relative Häufigkeiten bestimmen, Säulen- und Kreisdiagramme berechnen und irreführende Diagramme erkennen.
Merke: Absolute Häufigkeit: wie oft. Relative Häufigkeit: absolute Häufigkeit : Gesamtzahl. | Alle relativen Häufigkeiten zusammen: 1 = 100 %. | Säulendiagramm: Höhe = Anzahl : Maßstab, Achse ab 0. | Kreisdiagramm: Winkel = relative Häufigkeit · 360°, 1 % = 3,6°. | Täuschung erkennen: Achse ab 0? Gleiche Abstände? Bilder statt Säulen?
### Lernkarte „Absolute Häufigkeit zählen“
Einstieg: In der Pause würfelt ihr: 2, 4, 2, 6, 2, 4. Wie oft kam die 2? Diese Anzahl heißt absolute Häufigkeit.
Regel: Zähle mit einer Strichliste, wie oft ein Wert vorkommt. Alle Striche zusammen ergeben die Zahl der Würfe.
Wörter: Urliste: die Werte in der Reihenfolge, in der sie gesammelt wurden; Strichliste: für jeden Wert ein Strich; absolute Häufigkeit: wie oft ein Wert vorkommt
Schritt 1: Geh die Urliste der Reihe nach durch.
Schritt 2: Mach für jeden Wert einen Strich in der Strichliste. [Tabelle: Striche / ||| / || / |]
Schritt 3: Bei der 2 stehen 3 Striche. Die absolute Häufigkeit ist 3. [Tabelle: Striche / ||| / || / |; Anzahl / 3 / 2 / 1]
Typischer Fehler: 3 verschiedene Augenzahlen sind keine Häufigkeit. Gefragt ist, wie oft die 2 gewürfelt wurde.
### Lernkarte „Relative Häufigkeit bestimmen“
Einstieg: Lena würfelt 25-mal und hat 7 Sechsen, Tom 50-mal und 11 Sechsen. Wer hatte öfter Glück? Vergleiche den Anteil: die relative Häufigkeit.
Regel: Relative Häufigkeit ist Anzahl durch Gesamtzahl. Alle relativen Häufigkeiten zusammen ergeben 100 %.
Wörter: relative Häufigkeit: absolute Häufigkeit geteilt durch die Gesamtzahl; Gesamtzahl: die Anzahl aller Werte, hier aller Würfe
Schritt 1: Lena: 7 Sechsen geteilt durch die Gesamtzahl 25. 7 : 25 = 28 %.
Schritt 2: Tom: 11 : 50 = 0,22 = 22 %.
Schritt 3: 28 % ist mehr als 22 %. Lena hatte öfter eine Sechs. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: 7 Sechsen sind nicht 7 %. 7 % wären 7 Sechsen bei 100 Würfen. Teile durch die Gesamtzahl 25.
### Lernkarte „Häufigkeitstabellen auswerten“
Einstieg: Eure Klasse hat gefragt: Wie kommst du zur Schule? Jede Antwort steht mit ihrer Anzahl in einer Tabelle. Das ist eine Häufigkeitstabelle.
Regel: Bilde zuerst die Summe aller Anzahlen. Der Anteil ist Anzahl geteilt durch Summe.
Wörter: Häufigkeitstabelle: eine Tabelle mit jeder Antwort und ihrer Anzahl; Summe: alles zusammengezählt
Schritt 1: Die Summe aller Anzahlen: 12 + 9 + 6 + 3 = 30. [Tabelle: Anzahl / 12 / 9 / 6 / 3 / 30]
Schritt 2: Anteil Rad: 9 : 30 = 0,3.
Schritt 3: Mit dem Rad kommen 30 % der Klasse. [Tabelle: Anzahl / 12 / 9 / 6 / 3 / 30; Anteil / 40 % / 30 % / 20 % / 10 % / 100 %]
Typischer Fehler: Die größte Zahl ist nicht die Gesamtzahl. Befragt wurden nicht 12, sondern alle 30 Kinder.
### Lernkarte „Säulendiagramme und Maßstab“
Einstieg: Die Klasse zeichnet ihre Lieblingssportarten als Säulen. 18 Kinder mögen Fußball, aber 18 cm passen nicht ins Heft. Darum legt ihr einen Maßstab fest.
Regel: Säulenhöhe ist Anzahl durch Maßstab. Die Achse beginnt bei 0.
Wörter: Säulendiagramm: ein Bild, in dem die Höhe jeder Säule eine Anzahl zeigt; Maßstab: wie viel 1 cm bedeutet, hier 4 Kinder
Schritt 1: Der Maßstab ist 1 cm für 4 Kinder.
Schritt 2: Für Fußball rechnest du 18 : 4 = 4,5.
Schritt 3: Die Fußball-Säule im Säulendiagramm wird 4,5 cm hoch.
Typischer Fehler: Die Säule 18 cm hoch zu zeichnen sprengt die Heftseite. Erst den Maßstab wählen, dann teilen.

## Aufgabe VT3-036
Ein Säulendiagramm (Hochachse beginnt bei 0) wird mit einem anderen Maßstab neu gezeichnet. Zwei Säulen unterscheiden sich vorher um 2 cm, nachher um 5 cm; nachher ist die kleinere 10 cm hoch. Wie hoch war sie vorher (in cm)?
Antwort: eine Zahl (Einheit cm)

## Aufgabe VT3-037
Zeile 1: In einem Säulendiagramm (Hochachse beginnt bei 0) steht 1 cm für 6 Kinder.
Zeile 2: Die Säule für „Rad“ ist 5,5 cm hoch, die Säule für „Bus“ ist 2 cm hoch.
Zeile 3: Mit dem Rad fahren also 5,5 − 2 = 3,5 Kinder mehr als mit dem Bus.
Zeile 4: Das sind nicht viele Kinder mehr. In welcher Zeile steckt der erste Fehler, und wie viele Kinder fahren richtig mehr mit dem Rad?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ Kinder  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-038
Ein Säulendiagramm (Hochachse beginnt bei 0) soll höchstens 12 cm hoch werden, die höchste Säule soll aber möglichst hoch sein. Der größte Wert ist 90 Kinder. Welcher Maßstab ist von diesen Möglichkeiten am besten geeignet?
A) 1 cm für 5 Kinder, denn dann ist die höchste Säule 18 cm hoch und gut zu lesen
B) 1 cm für 20 Kinder, denn dann ist die höchste Säule 4,5 cm hoch und passt auf die Achse
C) 1 cm für 10 Kinder, denn dann ist die höchste Säule 9 cm hoch und passt auf die Achse
D) 1 cm für 100 Kinder, denn dann ist die höchste Säule 0,9 cm hoch und passt auf die Achse

## Aufgabe VT3-039
In einem Säulendiagramm, dessen Hochachse bei 0 beginnt, ist die Säule „Rad“ 6 cm und die Säule „Bus“ 3 cm hoch. Welche Aussage stimmt?
A) Es fahren 3 Kinder mehr mit dem Rad als mit dem Bus, denn der Höhenunterschied der Säulen beträgt 3 cm.
B) Mit dem Rad fahren doppelt so viele Kinder wie mit dem Bus, denn 6 cm sind doppelt so viel wie 3 cm.
C) Über das Verhältnis lässt sich nichts sagen, denn der Maßstab des Diagramms ist nicht bekannt.
D) Mit dem Rad fahren dreimal so viele Kinder wie mit dem Bus, denn der Höhenunterschied beträgt 3 cm.

## Aufgabe VT3-040
Eine Umfrage ergibt: Rad 18 Kinder, Bus 12, zu Fuß 6, Auto 24. Das Säulendiagramm (Hochachse beginnt bei 0) soll so gezeichnet werden, dass 1 cm für 6 Kinder steht. Welche Säulenhöhen in der Reihenfolge Rad, Bus, zu Fuß, Auto sind richtig?
A) 6 cm, 4 cm, 2 cm, 8 cm
B) 4 cm, 2 cm, 1 cm, 3 cm
C) 18 cm, 12 cm, 6 cm, 24 cm
D) 3 cm, 2 cm, 1 cm, 4 cm

## Aufgabe VT3-041
Anna und Ben zeichnen Säulendiagramme (Hochachsen beginnen bei 0). In Annas Diagramm ist eine Säule 6 cm hoch, und 1 cm steht für 5 Kinder. In Bens Diagramm ist eine Säule 4 cm hoch, und 1 cm steht für 8 Kinder. Welche der beiden Säulen steht für mehr Kinder?
A) Annas Säule steht für mehr Kinder, denn sie ist mit 6 cm höher gezeichnet als Bens Säule.
B) Beide Säulen stehen für gleich viele Kinder, denn beide Diagramme zeigen eine Umfrage.
C) Bens Säule steht für mehr Kinder, denn 4 · 8 ergibt 32 Kinder und 6 · 5 ergibt 30 Kinder.
D) Das lässt sich nicht vergleichen, denn die Säulen stehen in verschiedenen Diagrammen und sind verschieden hoch.

## Aufgabe VT3-042
Eine gestapelte Säule (Hochachse beginnt bei 0) zeigt die Klasse 6a: unten die Mädchen, oben die Jungen. Die Säule ist 9 cm hoch, der Teil der Mädchen 5 cm; 1 cm steht für 3 Kinder. Wie viele Jungen gehören zur Klasse?
A) 12 Jungen, denn der obere Teil der Säule ist 4 cm hoch und 1 cm steht für 3 Kinder.
B) 27 Jungen, denn die ganze Säule ist 9 cm hoch und 1 cm steht für 3 Kinder.
C) 15 Jungen, denn der untere Teil der Säule ist 5 cm hoch und 1 cm steht für 3 Kinder.
D) 4 Jungen, denn der obere Teil der Säule ist 4 cm hoch.

## Lernkarten bis „irrefuehrend“
Ziel des Themas: Daten erfassen, absolute und relative Häufigkeiten bestimmen, Säulen- und Kreisdiagramme berechnen und irreführende Diagramme erkennen.
Merke: Absolute Häufigkeit: wie oft. Relative Häufigkeit: absolute Häufigkeit : Gesamtzahl. | Alle relativen Häufigkeiten zusammen: 1 = 100 %. | Säulendiagramm: Höhe = Anzahl : Maßstab, Achse ab 0. | Kreisdiagramm: Winkel = relative Häufigkeit · 360°, 1 % = 3,6°. | Täuschung erkennen: Achse ab 0? Gleiche Abstände? Bilder statt Säulen?
### Lernkarte „Absolute Häufigkeit zählen“
Einstieg: In der Pause würfelt ihr: 2, 4, 2, 6, 2, 4. Wie oft kam die 2? Diese Anzahl heißt absolute Häufigkeit.
Regel: Zähle mit einer Strichliste, wie oft ein Wert vorkommt. Alle Striche zusammen ergeben die Zahl der Würfe.
Wörter: Urliste: die Werte in der Reihenfolge, in der sie gesammelt wurden; Strichliste: für jeden Wert ein Strich; absolute Häufigkeit: wie oft ein Wert vorkommt
Schritt 1: Geh die Urliste der Reihe nach durch.
Schritt 2: Mach für jeden Wert einen Strich in der Strichliste. [Tabelle: Striche / ||| / || / |]
Schritt 3: Bei der 2 stehen 3 Striche. Die absolute Häufigkeit ist 3. [Tabelle: Striche / ||| / || / |; Anzahl / 3 / 2 / 1]
Typischer Fehler: 3 verschiedene Augenzahlen sind keine Häufigkeit. Gefragt ist, wie oft die 2 gewürfelt wurde.
### Lernkarte „Relative Häufigkeit bestimmen“
Einstieg: Lena würfelt 25-mal und hat 7 Sechsen, Tom 50-mal und 11 Sechsen. Wer hatte öfter Glück? Vergleiche den Anteil: die relative Häufigkeit.
Regel: Relative Häufigkeit ist Anzahl durch Gesamtzahl. Alle relativen Häufigkeiten zusammen ergeben 100 %.
Wörter: relative Häufigkeit: absolute Häufigkeit geteilt durch die Gesamtzahl; Gesamtzahl: die Anzahl aller Werte, hier aller Würfe
Schritt 1: Lena: 7 Sechsen geteilt durch die Gesamtzahl 25. 7 : 25 = 28 %.
Schritt 2: Tom: 11 : 50 = 0,22 = 22 %.
Schritt 3: 28 % ist mehr als 22 %. Lena hatte öfter eine Sechs. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: 7 Sechsen sind nicht 7 %. 7 % wären 7 Sechsen bei 100 Würfen. Teile durch die Gesamtzahl 25.
### Lernkarte „Häufigkeitstabellen auswerten“
Einstieg: Eure Klasse hat gefragt: Wie kommst du zur Schule? Jede Antwort steht mit ihrer Anzahl in einer Tabelle. Das ist eine Häufigkeitstabelle.
Regel: Bilde zuerst die Summe aller Anzahlen. Der Anteil ist Anzahl geteilt durch Summe.
Wörter: Häufigkeitstabelle: eine Tabelle mit jeder Antwort und ihrer Anzahl; Summe: alles zusammengezählt
Schritt 1: Die Summe aller Anzahlen: 12 + 9 + 6 + 3 = 30. [Tabelle: Anzahl / 12 / 9 / 6 / 3 / 30]
Schritt 2: Anteil Rad: 9 : 30 = 0,3.
Schritt 3: Mit dem Rad kommen 30 % der Klasse. [Tabelle: Anzahl / 12 / 9 / 6 / 3 / 30; Anteil / 40 % / 30 % / 20 % / 10 % / 100 %]
Typischer Fehler: Die größte Zahl ist nicht die Gesamtzahl. Befragt wurden nicht 12, sondern alle 30 Kinder.
### Lernkarte „Säulendiagramme und Maßstab“
Einstieg: Die Klasse zeichnet ihre Lieblingssportarten als Säulen. 18 Kinder mögen Fußball, aber 18 cm passen nicht ins Heft. Darum legt ihr einen Maßstab fest.
Regel: Säulenhöhe ist Anzahl durch Maßstab. Die Achse beginnt bei 0.
Wörter: Säulendiagramm: ein Bild, in dem die Höhe jeder Säule eine Anzahl zeigt; Maßstab: wie viel 1 cm bedeutet, hier 4 Kinder
Schritt 1: Der Maßstab ist 1 cm für 4 Kinder.
Schritt 2: Für Fußball rechnest du 18 : 4 = 4,5.
Schritt 3: Die Fußball-Säule im Säulendiagramm wird 4,5 cm hoch.
Typischer Fehler: Die Säule 18 cm hoch zu zeichnen sprengt die Heftseite. Erst den Maßstab wählen, dann teilen.
### Lernkarte „Kreisdiagramme berechnen“
Einstieg: In einer Klasse mit 40 Kindern fahren 12 Rad. Das soll ein Tortenstück zeigen, so groß wie sein Anteil. So ein Bild heißt Kreisdiagramm.
Regel: Der Winkel ist Anteil · 360°. Alle Winkel zusammen ergeben 360°.
Wörter: Kreisdiagramm: ein Kreis aus Stücken; jedes Stück zeigt einen Anteil; Winkel: wie weit ein Stück geöffnet ist, in Grad (°)
Schritt 1: Anteil Rad: 12 : 40 = 0,3 = 30 %.
Schritt 2: Der ganze Kreis hat 360°. Der Winkel für Rad ist 0,3 · 360° = 108°.
Schritt 3: Bus 144°, zu Fuß 72°, Auto 36°. Zusammen sind es 360°.
Typischer Fehler: 30 % sind nicht 30°. Dann wäre die ganze Torte nur 100° groß. Rechne mit 360°.
### Lernkarte „Irreführende Diagramme erkennen“
Einstieg: Ein Freibad wirbt: „Sonntag doppelt so viele Besucher!“ Die Säule ist doppelt so hoch. Doch es waren 980 und 1 000 Besucher: ein irreführendes Diagramm.
Regel: Lies immer Achse und Zahlen. Beginnt die Achse nicht bei 0, wirken Unterschiede größer.
Wörter: irreführend: erzeugt einen falschen Eindruck, obwohl die Zahlen stimmen; abgeschnittene Achse: die Achse beginnt nicht bei 0
Schritt 1: Die Achse beginnt erst bei 960. Das ist eine abgeschnittene Achse.
Schritt 2: Sichtbar sind nur 20 und 40 Besucher. Darum wirkt Sonntag doppelt.
Schritt 3: Mit Achse ab 0 sieht man: nur 20 Besucher mehr. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Typischer Fehler: Nur auf die Höhe der Säulen zu schauen ist ein Fehler. Lies immer zuerst die Zahlen an der Achse.

## Aufgabe VT3-043
Ein Säulendiagramm zeigt die Besucher eines Museums: Die Hochachse beginnt bei 4 700, 1 cm steht für 100 Besucher. Die Säule für Mai ist 1 cm hoch, die für Juni 3,4 cm. Um wie viel Prozent sind es im Juni wirklich mehr als im Mai?
Antwort: eine Zahl (Einheit %)

## Aufgabe VT3-044
Auf einer Hochachse stehen die Marken 0, 10, 20, 40, 80 und 160 im gleichen Abstand. Die erste Säule reicht bis zur vierten Marke über der 0, die zweite bis zur zweiten. Wie viel Mal so groß ist der Wert der ersten Säule wie der der zweiten?
Antwort: eine Zahl

## Aufgabe VT3-045
Zwei Vereine werben mit ihrem Zuwachs. Verein A: „Wir haben 50 % mehr Mitglieder!“ (von 4 auf 6 Mitglieder). Verein B: „Wir haben 10 % mehr Mitglieder.“ (von 200 auf 220 Mitglieder). Welche Aussage stimmt?
A) Verein A hat mehr neue Mitglieder gewonnen, denn 50 % sind mehr als 10 %.
B) Verein B hat mehr neue Mitglieder gewonnen, denn 20 neue sind mehr als 2.
C) Beide haben gleich viele neue Mitglieder gewonnen, denn Prozentzahlen sind immer miteinander vergleichbar.
D) Verein A war fünfmal so erfolgreich wie Verein B, denn 50 : 10 ergibt 5.

## Aufgabe VT3-046
Der Anteil der Kinder, die im Verein Fußball spielen, stieg von 20 % auf 30 %.
Zeile 1: Das sind 10 Prozentpunkte mehr.
Zeile 2: Der Anteil ist also um 10 % gestiegen.
Zeile 3: Der Verein darf werben: „Nur 10 % mehr Fußballer.“
Zeile 4: Eine Zunahme von 10 Prozentpunkten ist immer eine Zunahme um 10 %. In welcher Zeile steckt der erste Fehler, und um wie viel Prozent ist der Anteil wirklich gestiegen?
Felder zum Ausfüllen: Fehler in Zeile □, wirklich um □ %  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-047
Eine Zeitung zeigt nur die letzten drei Monate: Dort steigen die Verkäufe von 60 auf 66 Stück. Im ganzen Jahr stiegen sie von 40 auf 66 Stück. Um wie viele Prozentpunkte ist der Anstieg im ganzen Jahr größer als im Ausschnitt?
Antwort: eine Zahl (Einheit Prozentpunkte)

## Aufgabe VT3-048
Zwei Säulen in einem Säulendiagramm sind gleich hoch, die rechte ist aber doppelt so breit gezeichnet wie die linke. Die Hochachse beginnt bei 0. Was bedeutet das?
A) Die rechte Säule steht für doppelt so viel, weil sie doppelt so viel Platz einnimmt.
B) Die linke Säule steht für mehr, weil sie schmaler ist und deshalb steiler wirkt.
C) Man kann nichts sagen, weil sich die Breiten der beiden Säulen deutlich unterscheiden und die Höhen nichts aussagen.
D) Beide Säulen stehen für gleich viel, weil nur die Höhe zählt und die breitere nur größer wirkt.

## Aufgabe VT3-049
Zwei Diagramme zeigen denselben Verkauf von 40 auf 60 Stück. Im Diagramm A reicht die Hochachse von 0 bis 100 über 10 cm, im Diagramm B von 0 bis 100 über 2 cm. Welche Aussage ist richtig?
A) Beide zeigen dieselben Werte, denn in A wirkt der Anstieg nur steiler.
B) In B ist der Anstieg stärker, denn die Säulen sind dort deutlich kleiner gezeichnet und eng beisammen.
C) In A ist der Verkauf stärker gestiegen, denn der Anstieg beträgt 2 cm gegenüber 0,4 cm in B.
D) Mindestens eines der beiden Diagramme ist falsch, denn sie widersprechen sich.
