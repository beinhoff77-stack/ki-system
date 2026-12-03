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
Bei 80 Würfen fiel die Sechs 10-mal. Wie viele Sechsen wären es bei 200 Würfen, wenn die relative Häufigkeit der Sechs gleich bliebe?
Antwort: eine Zahl

## Aufgabe VT3-033
In der Klasse 6a wählen 8 von 25 Kindern Fußball, in der 6b 9 von 30 Kindern. Jonas sagt: „In der 6b wählen mehr Kinder Fußball, also ist Fußball dort bei einem größeren Teil der Klasse beliebt.“ Stimmt das?
A) Ja, denn in der 6b wählen mit 9 mehr Kinder Fußball als mit 8 in der 6a.
B) Nein, denn 8 von 25 und 9 von 30 sind derselbe Anteil, nämlich 30 %.
C) Nein, denn 8 : 25 ergibt 32 % und 9 : 30 ergibt 30 %.
D) Das lässt sich nicht sagen, denn die beiden Klassen haben verschieden viele Kinder.

## Aufgabe VT3-034
Ein Würfel wird 120-mal geworfen. Welche Aussage über die relative Häufigkeit der Sechs stimmt auf jeden Fall?
A) Sie beträgt genau 1/6, denn bei einem Würfel fällt die Sechs in einem von sechs Fällen.
B) Sie liegt im Bereich von 0 % bis 100 %, denn es können nicht mehr Sechsen fallen, als Würfe gemacht werden.
C) Sie ist größer als 0, denn die Sechs steht auf dem Würfel.
D) Sie ist kleiner als die relative Häufigkeit der Eins, denn die Sechs ist die größte Zahl auf dem Würfel und fällt deshalb seltener.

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

## Aufgabe VT3-039
In einem Säulendiagramm mit einem einzigen Maßstab, dessen Achse bei 0 beginnt, ist die Säule „Rad“ 6 cm und die Säule „Bus“ 3 cm hoch. Welche Aussage stimmt?
A) Es fahren 3 Kinder mehr mit dem Rad als mit dem Bus, denn der Höhenunterschied der Säulen beträgt 3 cm.
B) Mit dem Rad fahren doppelt so viele Kinder wie mit dem Bus, denn 6 cm sind doppelt so viel wie 3 cm.
C) Über das Verhältnis lässt sich nichts sagen, denn der Maßstab des Diagramms ist nicht bekannt.
D) Mit dem Rad fahren dreimal so viele Kinder wie mit dem Bus, denn der Höhenunterschied beträgt 3 cm.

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

## Aufgabe VT3-044
Ein Diagramm zeigt statt Säulen Geldsäcke. Der Sack für 2 Millionen Euro ist doppelt so hoch und doppelt so breit gezeichnet wie der Sack für 1 Million Euro. Wie viel Mal so groß ist die gezeichnete Fläche des größeren Sacks?
Antwort: eine Zahl

## Aufgabe VT3-045
Zwei Vereine werben mit ihren neuen Mitgliedern. Verein A: „Wir haben 50 % mehr Mitglieder!“ (von 4 auf 6 Mitglieder). Verein B: „Wir haben 10 % mehr Mitglieder.“ (von 200 auf 220 Mitglieder). Welcher Verein hat, in Personen gezählt, mehr neue Mitglieder dazubekommen? Welche Aussage stimmt?
A) Verein A hat mehr neue Mitglieder gewonnen, denn 50 % sind mehr als 10 %.
B) Verein B hat mehr neue Mitglieder gewonnen, denn 20 neue sind mehr als 2.
C) Beide haben gleich viele neue Mitglieder gewonnen, denn Prozentzahlen sind immer miteinander vergleichbar.
D) Verein A war fünfmal so erfolgreich wie Verein B, denn 50 : 10 ergibt 5.

## Aufgabe VT3-046
Der Anteil der Kinder, die im Verein Fußball spielen, stieg von 20 % auf 30 %.
Zeile 1: Der Anteil ist um 10 gestiegen, denn 30 − 20 = 10.
Zeile 2: Der Anteil ist also um 10 % seines alten Werts gestiegen.
Zeile 3: Der Verein darf werben: „Nur 10 % mehr Fußballer.“
Zeile 4: Das klingt nach wenig. In welcher Zeile steckt der erste Fehler, und um wie viel Prozent seines alten Werts ist der Anteil wirklich gestiegen?
Felder zum Ausfüllen: Fehler in Zeile □, wirklich um □ %  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-047
Eine Zeitung zeigt nur die letzten drei Monate: Dort steigen die Verkäufe von 60 auf 66 Stück. Im ganzen Jahr stiegen sie von 40 auf 66 Stück. Um wie viel Prozent ihres Anfangswerts (40 Stück) sind die Verkäufe im ganzen Jahr gestiegen?
Antwort: eine Zahl (Einheit %)
