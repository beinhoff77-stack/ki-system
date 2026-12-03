from kern_erg import Bau

B = Bau("bruch.dezimal", "M6 1.2 Dezimalbrüche", {
    "stellenwerte": "Die Übungen lesen und schreiben Dezimalzahlen mit Zehnteln, Hundertsteln und Tausendsteln.",
    "vergleichen_ordnen": "Die Übungen vergleichen und ordnen Dezimalzahlen mit Endnullen.",
    "runden": "Die Übungen runden Dezimalzahlen auf eine Stelle.",
    "bruch_zu_dezimal": "Die Übungen wandeln Brüche in endliche Dezimalzahlen um.",
    "dezimal_zu_bruch": "Die Übungen schreiben Dezimalzahlen als gekürzte Brüche.",
    "merkwerte": "Die Übungen nutzen die Merkwerte 1/2, 1/4, 3/4, 1/5, 1/8 mit Dezimalzahl und Prozent.",
    "periodisch": "Die Übungen erkennen periodische Dezimalzahlen und bestimmen Perioden.",
    "verstehen": "Die Übungen prüfen Aussagen über Dezimalzahlen mit Gegenbeispielen.",
})


def I(e, idee):
    e["idee"] = idee
    return e


def tab(e, kopf, zeilen):
    e["aufgabe"]["f"]["grafik"] = {"typ": "tabelle", "kopf": kopf, "zeilen": zeilen}
    return e


ZF = "In welcher Zeile steckt der erste Fehler, und "

# ---------------- stellenwerte (VT8-071 bis 075) ----------------
I(B.luecken("stellenwerte", "test", 3, "transfer", "anwenden",
    "Bei der Zahl 4,568 werden die Ziffern an der Hundertstel- und an der Tausendstelstelle vertauscht. Welche Zahl entsteht? Um wie viele Tausendstel ist die neue Zahl größer als 4,568?",
    "Neue Zahl: 4,5□□, Unterschied: □ Tausendstel", [8, 6, 18], ["8", "6", "586 - 568"],
    [(1, 6, "6", "die Ziffern nicht vertauscht"), (2, 8, "8", "die Ziffern nicht vertauscht"), (3, 2, "8 - 6", "nur die beiden Ziffern voneinander abgezogen"), (3, 14, "8 + 6", "die beiden Ziffern addiert")],
    "Die 6 steht bei den Hundertsteln, die 8 bei den Tausendsteln. Vertauscht: 4,586. 586 Tausendstel - 568 Tausendstel = 18 Tausendstel."),
  "transfer|Ziffern tauschen, Wert vergleichen")
I(B.luecken("stellenwerte", "korrektur", 2, "fehler", "fehler_detektiv",
    "Ein Kind schreibt 6 + 4/100 + 2/1 000 als Dezimalzahl.\nZeile 1: Die 6 sind die Einer.\nZeile 2: 4/100 sind 4 Hundertstel, also kommt die 4 direkt hinter das Komma.\nZeile 3: 2/1 000 sind 2 Tausendstel, also kommt die 2 danach.\nZeile 4: Ich schreibe 6,42.\n" + ZF + "wie heißt die Zahl richtig?",
    "Fehler in Zeile □, richtig: 6,□□□", [2, 0, 4, 2], ["2", "0", "4", "2"],
    [(1, 4, "4", "Zeile 4 gewählt, aber sie schreibt nur auf, was vorher falsch war"), (2, 4, "4", "die Hundertstelziffer an die Zehntelstelle gesetzt"), (3, 2, "2", "die Tausendstelziffer an die Hundertstelstelle gesetzt")],
    "Zeile 2 ist falsch: Direkt hinter dem Komma stehen die Zehntel. Die Zehntel sind 0, dann kommen die Hundertstel (4) und die Tausendstel (2): 6,042."),
  "fehler|Nullen an der Zehntelstelle vergessen")
I(B.auswahl("stellenwerte", "korrektur", 2, "begruenden", None,
    "Tim liest 0,306 und sagt: „Die 6 steht bei den Hundertsteln und ist 6/100 wert.“ Was stimmt?",
    ["Falsch, denn die 6 steht an dritter Stelle und gehört zu den Tausendsteln.",
     "Richtig, denn die letzte Ziffer steht immer bei den Hundertsteln.",
     "Falsch, denn die 6 steht bei den Zehnteln und ist 6/10 wert.",
     "Richtig, denn nach dem Komma ist jede Ziffer ihren Wert in Hundertsteln wert."],
    0, {1: "die Stelle der letzten Ziffer fest mit Hundertsteln verbunden", 2: "die Stelle direkt hinter dem Komma für die 6 genommen", 3: "alle Nachkommastellen als Hundertstel gelesen"},
    "Zehntel: 3, Hundertstel: 0, Tausendstel: 6. Die 6 ist 6/1 000 wert."),
  "begruenden|Stelle einer Ziffer")
I(B.zahl("stellenwerte", "sicherung", 2, "umkehr", "umkehren",
    "Schreibe als Dezimalzahl: 80 Hundertstel und 5 Tausendstel.",
    0.805, "0,8 + 0,005",
    [(0.085, "0,08 + 0,005", "80 Hundertstel als 8 Hundertstel gelesen"), (0.85, "0,8 + 0,05", "die 5 an die Hundertstelstelle gesetzt"), (0.8005, "0,8 + 0,0005", "die 5 an die Zehntausendstelstelle gesetzt")],
    "80 Hundertstel = 8 Zehntel = 0,80. Dazu 5 Tausendstel: 0,805."),
  "umkehr|Hundertstel in Zehntel umrechnen")
tab(I(B.luecken("stellenwerte", "sicherung", 3, "darstellung", "bruecke",
    "Die Stellenwerttafel zeigt eine Zahl. Schreibe sie mit Komma. Wie viele Tausendstel ist die Ziffer 5 wert?",
    "Zahl: □,□□□, die 5 ist □ Tausendstel wert", [3, 0, 5, 2, 50], ["3", "0", "5", "2", "5 · 10"],
    [(5, 5, "5", "die 5 als 5 Tausendstel gelesen"), (5, 500, "5 · 100", "die 5 als 500 Tausendstel gelesen"), (2, 5, "5", "die Hundertstelziffer an die Zehntelstelle gesetzt")],
    "Die Tafel zeigt: 3 Einer, 0 Zehntel, 5 Hundertstel, 2 Tausendstel: 3,052. 5 Hundertstel sind 50 Tausendstel."),
  "darstellung|Stellenwerttafel lesen"), ["E", "z", "h", "t"], [["3", "0", "5", "2"]])

# ---------------- vergleichen_ordnen (VT8-076 bis 080) ----------------
I(B.luecken("vergleichen_ordnen", "test", 3, "transfer", "anwenden",
    "Vergleiche die vier Zahlen 12,29 – 12,305 – 12,03 – 12,30 mit der Zahl 12,3. Wie viele sind kleiner, wie viele gleich, wie viele größer als 12,3?",
    "Kleiner: □, gleich: □, größer: □", [2, 1, 1], ["2", "1", "1"],
    [(1, 3, "3", "12,30 zu den kleineren Zahlen gezählt"), (2, 0, "0", "12,30 nicht als gleich erkannt"), (3, 2, "2", "12,30 als größer gezählt")],
    "Mit Endnullen: 12,3 = 12,300. 12,290 < 12,300 und 12,030 < 12,300: zwei kleiner. 12,300 ist gleich. 12,305 > 12,300: eine größer."),
  "transfer|Endnullen und Gleichheit")
I(B.luecken("vergleichen_ordnen", "korrektur", 2, "fehler", "fehler_detektiv",
    "Ein Kind vergleicht 3,07 und 3,1.\nZeile 1: Beide Zahlen haben 3 Einer.\nZeile 2: Ich vergleiche die Hundertstel: 7 ist mehr als 0.\nZeile 3: Also ist 3,07 größer als 3,1.\n" + ZF + "welche Zahl ist größer? Gib sie als 3,□ an.",
    "Fehler in Zeile □, die größere Zahl ist 3,□", [2, 1], ["2", "1"],
    [(1, 3, "3", "Zeile 3 gewählt, aber sie folgt nur aus Zeile 2"), (2, 7, "7", "3,07 als größere Zahl genannt")],
    "Zeile 2 ist falsch: Zuerst werden die Zehntel verglichen. 3,07 hat 0 Zehntel, 3,10 hat 1 Zehntel. Also ist 3,1 größer."),
  "fehler|Stellen überspringen")
I(B.auswahl("vergleichen_ordnen", "korrektur", 2, "begruenden", None,
    "Eva sagt: „2,50 ist größer als 2,5, weil 50 größer ist als 5.“ Was stimmt?",
    ["Falsch, denn 2,5 = 2,50: eine Endnull ändert den Wert nicht.",
     "Richtig, denn 50 Hundertstel sind mehr als 5 Zehntel.",
     "Falsch, denn 2,5 ist größer, weil 5 mehr als 0 ist und die 0 nichts zählt.",
     "Richtig, denn je mehr Ziffern eine Zahl hat, desto größer ist sie."],
    0, {1: "Hundertstel und Zehntel nicht umgerechnet", 2: "die Endnull als Wert gewertet", 3: "Länge der Zahl mit Größe verwechselt"},
    "5 Zehntel sind 50 Hundertstel. 2,5 und 2,50 sind dieselbe Zahl."),
  "begruenden|Endnull ändert den Wert nicht")
I(B.zahl("vergleichen_ordnen", "sicherung", 2, "umkehr", "umkehren",
    "Für wie viele Ziffern von 0 bis 9 im Kästchen gilt 3,2□ > 3,27?",
    2, "9 - 7",
    [(3, "9 - 7 + 1", "den Fall 3,27 selbst mitgezählt"), (1, "1", "nur die 9 gezählt")],
    "Gleiche Einer und Zehntel. Bei den Hundertsteln muss die Ziffer größer als 7 sein: 8 und 9. Also 2 Ziffern."),
  "umkehr|Ziffer im Kästchen")
tab(I(B.zahl("vergleichen_ordnen", "sicherung", 3, "transfer", None,
    "Die Tabelle zeigt Preise je kg. Welche Sorte kostet am zweitmeisten? Gib ihren Preis in Euro an.",
    2.05, "2,05",
    [(1.99, "1,99", "die zweitgünstigste Sorte genannt"), (2.5, "2,5", "die teuerste Sorte genannt"), (1.9, "1,9", "die billigste Sorte genannt, weil 1,9 mehr Ziffern hat")],
    "Mit Endnullen: 1,90 – 1,99 – 2,05 – 2,50. Am meisten kostet 2,50 €, am zweitmeisten 2,05 €."),
  "transfer|Reihenfolge in einer Tabelle"), ["Sorte", "Kirschen", "Äpfel", "Birnen", "Beeren"], [["Euro je kg", "1,9", "1,99", "2,05", "2,5"]])

# ---------------- runden (VT8-081 bis 085) ----------------
I(B.zahl("runden", "test", 3, "rueckwaerts", None,
    "Eine Zahl hat drei Nachkommastellen. Auf Hundertstel gerundet ist sie 7,25, auf Zehntel gerundet ist sie 7,3. Welches ist die größte Zahl, die das erfüllt?",
    7.254, "7,254",
    [(7.255, "7,255", "7,255 gewählt, aber sie wird auf Hundertstel zu 7,26"), (7.299, "7,299", "nur auf die Zehntel geachtet"), (7.249, "7,249", "die kleinste mit Hundertstel 7,25 gewählt, aber sie wird auf Zehntel zu 7,2")],
    "Auf Hundertstel zu 7,25 ergeben 7,245 bis 7,254. Auf Zehntel zu 7,3 ergeben 7,25 bis 7,349. Beides: 7,250 bis 7,254. Die größte ist 7,254.", runden=3),
  "rueckwaerts|Zahl aus zwei Rundungen")
I(B.luecken("runden", "korrektur", 2, "fehler", "fehler_detektiv",
    "Ein Kind rundet 8,249 auf Zehntel.\nZeile 1: Die Rundungsstelle ist die Zehntelstelle.\nZeile 2: Ich runde erst auf Hundertstel: 8,249 wird 8,25.\nZeile 3: Dann runde ich 8,25 auf Zehntel: 8,3.\nZeile 4: Also ist 8,249 gerundet 8,3.\n" + ZF + "wie heißt das Ergebnis richtig?",
    "Fehler in Zeile □, richtig gerundet: 8,□", [2, 2], ["2", "2"],
    [(1, 3, "3", "Zeile 3 gewählt, aber sie folgt nur aus Zeile 2"), (2, 3, "3", "zweimal gerundet statt nur auf die Nachbarziffer geachtet"), (2, 4, "4", "die Ziffer rechts neben der Rundungsstelle genommen")],
    "Zeile 2 ist falsch: Es zählt nur die Ziffer direkt rechts der Rundungsstelle. Das ist die 4, also abrunden: 8,2."),
  "fehler|zweimal gerundet")
I(B.auswahl("runden", "korrektur", 2, "begruenden", None,
    "Jonas rundet 3,996 auf Hundertstel und schreibt 3,99. Was stimmt?",
    ["Falsch, denn die 6 rechts davon verlangt Aufrunden: 4,00.",
     "Richtig, denn beim Runden schneidet man nur die letzte Ziffer ab.",
     "Falsch, denn man rundet auf 3,90, weil die Rundungsstelle eine 9 ist.",
     "Richtig, denn die 6 ist größer als 5, deshalb bleibt die 9 stehen."],
    0, {1: "Runden mit Abschneiden verwechselt", 2: "die Rundungsstelle für abzurunden gehalten", 3: "die Aufrunde-Regel falsch angewandt"},
    "Rundungsstelle ist die 9 (zweite Stelle). Rechts davon steht 6: aufrunden. 3,99 + 0,01 = 4,00."),
  "begruenden|Aufrunden über eine 9")
I(B.zahl("runden", "sicherung", 2, "umkehr", "umkehren",
    "Auf einem Schild steht: „Der Fluss ist 8,4 km lang.“ Das ist auf Zehntel gerundet. Die wirkliche Länge hat genau zwei Nachkommastellen. Alle Längen, die auf Zehntel gerundet 8,4 ergeben, kommen infrage (8,35 gehört dazu, 8,45 nicht). Um wie viele Hundertstel ist die längste infrage kommende Länge größer als die kürzeste?",
    9, "44 - 35",
    [(10, "44 - 35 + 1", "beide Grenzen mitgezählt"), (5, "5", "nur die Hälfte genommen")],
    "Auf Zehntel zu 8,4 ergeben 8,35 bis 8,44. Von 35 bis 44 Hundertstel ist der Unterschied 9 Hundertstel.", runden=0),
  "umkehr|mögliche Werte vor dem Runden")
I(B.zahl("runden", "sicherung", 2, "transfer", None,
    "Ein Brett ist 2,3449 m lang. Runde die Länge auf ganze Zentimeter. Gib sie in Metern an.",
    2.34, "2,3449",
    [(2.35, "2,35", "erst auf Tausendstel (2,345), dann auf Hundertstel gerundet"), (2.3, "2,3", "auf Zehntel statt auf Zentimeter gerundet")],
    "Zentimeter sind Hundertstel eines Meters. Rechts der Hundertstelstelle steht die 4: abrunden, 2,34 m.", einheit="m", runden=2),
  "transfer|Meter auf Zentimeter")

# ---------------- bruch_zu_dezimal (VT8-086 bis 090) ----------------
I(B.luecken("bruch_zu_dezimal", "test", 3, "rueckwaerts", None,
    "Ein Bruch hat den Nenner 40 und ist gleich der Dezimalzahl 0,375. Wie heißt sein Zähler? Welcher vollständig gekürzte Bruch ist 0,375?",
    "Zähler: □, gekürzt: □/□", [15, 3, 8], ["0,375 · 40", "15 : 5", "40 : 5"],
    [(1, 375, "375", "die Ziffern ohne Komma als Zähler genommen"), (1, 3, "3", "den Zähler des gekürzten Bruchs 3/8 genommen"), (2, 15, "15", "nicht gekürzt (15/40)"), (3, 40, "40", "nicht gekürzt (15/40)")],
    "0,375 = 375/1 000 = 3/8 (durch 125 gekürzt). Mit Nenner 40 = 8 · 5: Zähler 3 · 5 = 15. Probe: 15 : 40 = 0,375."),
  "rueckwaerts|vom Dezimalbruch zum Zähler")
I(B.luecken("bruch_zu_dezimal", "korrektur", 2, "fehler", "fehler_detektiv",
    "Ein Kind schreibt 7/20 als Dezimalzahl.\nZeile 1: Ich erweitere auf den Nenner 100: 20 · 5 = 100.\nZeile 2: Der Zähler: 7 · 5 = 35, also 35/100.\nZeile 3: 35/100 sind 35 Tausendstel, also 0,035.\nZeile 4: Es gilt 7/20 = 0,035.\n" + ZF + "wie heißt die Dezimalzahl richtig?",
    "Fehler in Zeile □, richtig: 0,□□", [3, 3, 5], ["3", "3", "5"],
    [(1, 4, "4", "Zeile 4 gewählt, aber sie schreibt nur den Fehler auf"), (2, 0, "0", "die Null von 0,035 als Zehntelziffer genannt"), (3, 3, "3", "die Ziffern 3 und 5 vertauscht")],
    "Zeile 3 ist falsch: 35/100 sind 35 Hundertstel, also 0,35. Probe: 7 : 20 = 0,35."),
  "fehler|Nenner 100 mit Tausendstel verwechselt")
I(B.auswahl("bruch_zu_dezimal", "korrektur", 2, "begruenden", None,
    "Lea sagt: „1/4 = 0,4, denn der Nenner ist 4.“ Was stimmt?",
    ["Falsch, denn 1/4 = 25/100 = 0,25, und 0,4 wären 4/10.",
     "Richtig, denn die Ziffer 4 aus dem Nenner kommt hinter das Komma.",
     "Falsch, denn 1/4 = 0,14, weil 1 und 4 hintereinander stehen.",
     "Richtig, denn 1 geteilt durch 4 ergibt 0,4."],
    0, {1: "den Nenner einfach hinter das Komma geschrieben", 2: "Zähler und Nenner als Ziffern hintereinander gelesen", 3: "1 : 4 falsch gerechnet"},
    "Erweitere 1/4 mit 25: 25/100 = 0,25. 0,4 = 4/10 = 2/5, das ist mehr als 1/4."),
  "begruenden|Nenner wird nicht einfach Nachkommastelle")
I(B.luecken("bruch_zu_dezimal", "sicherung", 2, "darstellung", "bruecke",
    "Der Bruch 9/25 soll als Dezimalzahl geschrieben werden. Mit welcher Zahl muss man erweitern, damit der Nenner 100 wird? Wie lautet die Dezimalzahl?",
    "Erweitert mit □, Dezimalzahl: 0,□□", [4, 3, 6], ["100 : 25", "3", "6"],
    [(1, 5, "5", "mit 5 erweitert (Nenner 125)"), (2, 9, "9", "den Zähler ohne Erweitern hinter das Komma gesetzt"), (3, 9, "9", "den Zähler ohne Erweitern genommen")],
    "25 · 4 = 100. 9/25 = 36/100 = 0,36."),
  "darstellung|auf Hundertstel erweitern")
I(B.zahl("bruch_zu_dezimal", "sicherung", 3, "transfer", "anwenden",
    "Ein Behälter fasst 3/8 Liter. Wie viele Liter sind in 5 solchen Behältern? Schreibe das Ergebnis als Dezimalzahl.",
    1.875, "5 · 0,375",
    [(0.375, "0,375", "nur den Inhalt eines Behälters genannt"), (15, "5 · 3", "mit dem Zähler gerechnet, ohne zu teilen"), (1.5, "5 · 0,3", "3/8 als 0,3 gerechnet")],
    "3/8 = 375/1 000 = 0,375. 5 · 0,375 = 1,875 Liter."),
  "transfer|Mehrfaches eines Bruchs als Dezimalzahl")

# ---------------- dezimal_zu_bruch (VT8-091 bis 095) ----------------
I(B.luecken("dezimal_zu_bruch", "test", 3, "umkehr", "umkehren",
    "Genau in der Mitte zwischen einer Zahl und 0,41 liegt 0,375. Wie heißt die Zahl? Schreibe sie als vollständig gekürzten Bruch.",
    "Die Zahl ist 0,□□, als Bruch □/□", [3, 4, 17, 50], ["3", "4", "34 : 2", "100 : 2"],
    [(1, 4, "4", "die Ziffern 3 und 4 vertauscht"), (2, 3, "3", "die Ziffern 3 und 4 vertauscht"), (3, 34, "34", "nicht gekürzt (34/100)"), (4, 100, "100", "nicht gekürzt (34/100)")],
    "Von 0,41 bis zur Mitte 0,375 sind es 0,035. Dieselbe Strecke geht es auf der anderen Seite weiter: 0,375 - 0,035 = 0,34. Als Bruch 34/100 = 17/50 (durch 2 gekürzt)."),
  "umkehr|Zahl aus der Mitte bestimmen")
I(B.luecken("dezimal_zu_bruch", "korrektur", 2, "fehler", "fehler_detektiv",
    "Ein Kind schreibt 0,06 als Bruch.\nZeile 1: 0,06 hat 2 Nachkommastellen, also ist der Nenner 100.\nZeile 2: Die 6 steht bei den Hundertsteln.\nZeile 3: Also schreibe ich 60/100.\nZeile 4: Gekürzt durch 20 ergibt das 3/5.\n" + ZF + "wie heißt der vollständig gekürzte Bruch richtig?",
    "Fehler in Zeile □, richtig: □/□", [3, 3, 50], ["3", "6 : 2", "100 : 2"],
    [(1, 4, "4", "Zeile 4 gewählt, aber sie kürzt nur den falschen Bruch"), (2, 6, "6", "nicht gekürzt (6/100)"), (3, 5, "100 : 20", "den falschen Bruch weiter gekürzt")],
    "Zeile 3 ist falsch: Die 6 steht bei den Hundertsteln, also 6/100, nicht 60/100. Durch 2 gekürzt: 3/50."),
  "fehler|Zähler mit Nachkommastellen verwechselt")
I(B.auswahl("dezimal_zu_bruch", "korrektur", 2, "begruenden", None,
    "Jan schreibt 0,40 = 4/100, denn es sind zwei Nachkommastellen. Was stimmt?",
    ["Falsch, denn 0,40 sind 40/100, gekürzt 2/5.",
     "Richtig, denn die 0 am Ende zählt nicht als Ziffer.",
     "Falsch, denn 0,40 sind 4/10, und das ist nicht gleich 2/5.",
     "Richtig, denn zwei Nachkommastellen heißen Nenner 100 und Zähler 4."],
    0, {1: "die Endnull weggelassen und den Nenner trotzdem 100 gelassen", 2: "4/10 und 2/5 für verschieden gehalten", 3: "den Zähler nur aus der ersten Ziffer gebildet"},
    "Der Zähler ist die Zahl ohne Komma: 40. 40/100 = 2/5. 4/100 wäre 0,04."),
  "begruenden|Endnull gehört zum Zähler")
I(B.luecken("dezimal_zu_bruch", "sicherung", 3, "transfer", "anwenden",
    "Genau in der Mitte zwischen 0,34 und 0,41 liegt eine Zahl. Schreibe sie als vollständig gekürzten Bruch.",
    "Mitte als Bruch: □/□", [3, 8], ["375 : 125", "1000 : 125"],
    [(1, 375, "375", "nicht gekürzt (375/1 000)"), (1, 15, "375 : 25", "nur durch 25 gekürzt (15/40)"), (2, 1000, "1000", "nicht gekürzt (375/1 000)"), (2, 40, "1000 : 25", "nur durch 25 gekürzt (15/40)")],
    "Die Summe 0,34 + 0,41 = 0,75, die Hälfte davon ist 0,375. Das sind 375/1 000, durch 125 gekürzt: 3/8."),
  "transfer|Mitte zweier Dezimalzahlen")
I(B.zahl("dezimal_zu_bruch", "sicherung", 2, "transfer", "anwenden",
    "Ein Becher fasst 0,125 Liter. Das ist ein Bruchteil eines Liters. Wie viele solche Becher kann man mit 2 Litern füllen?",
    16, "2 · 8",
    [(8, "1000 : 125", "nur die Becher für 1 Liter genannt"), (250, "2 · 125", "2 mit den 125 aus der Dezimalzahl malgenommen"), (4, "2 : 0,5", "mit 0,5 Liter je Becher gerechnet")],
    "0,125 = 125/1 000 = 1/8. In 1 Liter sind 8 Becher, in 2 Litern 16."),
  "transfer|Becher füllen")

# ---------------- merkwerte (VT8-096 bis 100) ----------------
I(B.luecken("merkwerte", "test", 3, "umkehr", "umkehren",
    "Ein Fahrrad wird mit Rabatt verkauft. Shop A gibt 1/8 Rabatt, und man spart dort 30 €. Shop B gibt 15 % Rabatt auf denselben Preis. Wie viel Euro kostet das Fahrrad ohne Rabatt? Wie viel Euro spart man bei Shop B (gesparter Betrag in Euro)?",
    "Preis: □ €, bei Shop B gesparter Betrag: □ €", [240, 36], ["30 · 8", "240 : 100 · 15"],
    [(1, 38, "30 + 8", "den Nenner addiert"), (1, 15, "30 : 2", "die Ersparnis halbiert statt mit dem Nenner malgenommen"), (2, 15, "15", "die 15 % als 15 € gerechnet"), (2, 90, "30 · 3", "die Ersparnis von Shop A mit 3 malgenommen")],
    "1/8 des Preises sind 30 €, also ist der Preis 30 · 8 = 240 €. 15 % sind 15 Hundertstel: 240 : 100 · 15 = 36 €."),
  "umkehr|Preis aus dem Bruchteil")
I(B.luecken("merkwerte", "korrektur", 2, "fehler", "fehler_detektiv",
    "Ein Kind sucht 1/8 als Dezimalzahl.\nZeile 1: Es gilt 1/4 = 0,25.\nZeile 2: 1/8 ist die Hälfte von 1/4.\nZeile 3: Die Hälfte von 0,25 ist 0,15.\nZeile 4: Also ist 1/8 = 0,15.\n" + ZF + "wie heißt 1/8 richtig?",
    "Fehler in Zeile □, richtig: 0,□□□", [3, 1, 2, 5], ["3", "1", "2", "5"],
    [(1, 4, "4", "Zeile 4 gewählt, aber sie schreibt nur den Fehler auf"), (2, 2, "2", "die Hälfte von 0,25 mit 0,2 verwechselt"), (3, 0, "0", "eine Ziffer ausgelassen")],
    "Zeile 3 ist falsch: Die Hälfte von 25 Hundertsteln ist 12,5 Hundertstel, also 0,125. Probe: 8 · 0,125 = 1."),
  "fehler|Hälfte falsch gebildet")
I(B.auswahl("merkwerte", "korrektur", 2, "begruenden", None,
    "Tim sagt: „Ein Rabatt von 1/4 und ein Rabatt von 0,4 sind dasselbe.“ Was stimmt?",
    ["Falsch, denn 1/4 = 0,25 = 25 %, aber 0,4 = 40 %.",
     "Richtig, denn die 4 steht in beiden Zahlen.",
     "Falsch, denn 1/4 = 0,5 = 50 %, und das ist mehr als 0,4.",
     "Richtig, denn 1/4 und 0,4 sind beide etwa ein Viertel."],
    0, {1: "die Ziffer 4 für den Wert gehalten", 2: "1/4 mit 1/2 verwechselt", 3: "gerundet und nicht genau gerechnet"},
    "1/4 = 25/100 = 0,25. 0,4 = 40/100 = 40 %. Ein Rabatt von 0,4 ist größer."),
  "begruenden|Viertel ist nicht 0,4")
I(B.zahl("merkwerte", "sicherung", 3, "umkehr", "umkehren",
    "Bei einer Aktion sind 25 % der Plätze reserviert. Das sind 18 Plätze. Wie viele Plätze gibt es insgesamt?",
    72, "18 · 4",
    [(4.5, "18 : 4", "18 als Ganzes genommen und davon 25 % gebildet"), (450, "18 · 25", "mit 25 malgenommen"), (13.5, "18 · 0,75", "75 % von 18 gerechnet")],
    "25 % = 1/4. 18 Plätze sind ein Viertel, also ist das Ganze 4 · 18 = 72 Plätze."),
  "umkehr|Ganzes aus Prozent")
tab(I(B.luecken("merkwerte", "sicherung", 2, "darstellung", "bruecke",
    "Die Tabelle zeigt drei Brüche. Wie viel Prozent sind es? Nutze die Merkwerte 3/4 und 1/5.",
    "Prozent: 3/4 = □ %, 2/5 = □ %, 3/5 = □ %", [75, 40, 60], ["75", "2 · 20", "3 · 20"],
    [(1, 34, "34", "3/4 als 34 % gelesen"), (2, 20, "20", "nur das Fünftel als Prozent genannt"), (3, 30, "3 · 10", "mit 10 statt 20 gerechnet")],
    "3/4 = 0,75 = 75 %. 1/5 = 20 %, also 2/5 = 2 · 20 % = 40 % und 3/5 = 3 · 20 % = 60 %."),
  "darstellung|Merkwerte weiterdenken"), ["Bruch", "3/4", "2/5", "3/5"], [["Prozent", "?", "?", "?"]])

# ---------------- periodisch (VT8-101 bis 105) ----------------
I(B.luecken("periodisch", "test", 3, "transfer", "anwenden",
    "Rechne 8 : 15 mit Rest wie in der Lernkarte. Wie viele Ziffern stehen hinter dem Komma, bevor die Periode beginnt? Welcher Rest kommt zum zweiten Mal vor? Welche Ziffer steht an der 40. Nachkommastelle?",
    "Vor der Periode: □ Ziffer(n), wiederholter Rest: □, 40. Nachkommastelle: □", [1, 5, 3], ["1", "5", "3"],
    [(1, 0, "0", "gemeint, die Periode beginne sofort"), (2, 8, "8", "den ersten Rest (8) als wiederholt genommen"), (3, 5, "5", "die erste Nachkommaziffer für die 40. gehalten"), (3, 0, "0", "eine Null gesetzt")],
    "8 : 15 = 0, Rest 8. 80 : 15 = 5, Rest 5. 50 : 15 = 3, Rest 5. Der Rest 5 kommt wieder: 8/15 = 0,53̅. Nur die 5 steht vor der Periode, danach lauter 3: Die 40. Nachkommastelle ist 3."),
  "transfer|Rest erkennen und Stelle bestimmen")
I(B.luecken("periodisch", "korrektur", 2, "fehler", "fehler_detektiv",
    "Ein Kind rechnet 1 : 6 mit Rest.\nZeile 1: 1 : 6 = 0, Rest 1.\nZeile 2: 10 : 6 = 1, Rest 4.\nZeile 3: 40 : 6 = 7, Rest 4.\nZeile 4: Der Rest 4 kommt wieder, also wiederholt sich die Ziffer.\n" + ZF + "welche Ziffer steht richtig hinter der 1 im Ergebnis?",
    "Fehler in Zeile □, richtige Ziffer: □", [3, 6], ["3", "6"],
    [(1, 2, "2", "Zeile 2 gewählt, aber 10 : 6 = 1 Rest 4 stimmt"), (2, 7, "7", "die falsche Ziffer aus Zeile 3 übernommen"), (2, 4, "4", "den Rest als Ziffer genommen")],
    "Zeile 3 ist falsch: 6 · 6 = 36, Rest 4. 40 : 6 = 6, Rest 4. 1/6 = 0,16̅."),
  "fehler|Rechenfehler beim Teilen mit Rest")
I(B.auswahl("periodisch", "korrektur", 2, "begruenden", None,
    "Lisa sagt: „3/20 ist periodisch, denn 20 ist durch 2 teilbar und nicht durch 5.“ Was stimmt?",
    ["Falsch, denn 20 = 2 · 2 · 5 hat nur die Primfaktoren 2 und 5: endlich.",
     "Richtig, denn jede Zahl mit einer geraden Zahl im Nenner ist periodisch.",
     "Falsch, denn 3/20 ist periodisch, weil man durch 20 nie glatt teilen kann.",
     "Richtig, denn 20 ist keine Primzahl und deshalb periodisch."],
    0, {1: "gerade Nenner mit periodisch gleichgesetzt", 2: "glatt teilen mit Teilen ohne Rest verwechselt", 3: "Primzahl-Eigenschaft für entscheidend gehalten"},
    "3/20 = 15/100 = 0,15. Der gekürzte Nenner 20 hat nur die Primfaktoren 2 und 5: endliche Dezimalzahl."),
  "begruenden|wann ist ein Bruch endlich")
I(B.zahl("periodisch", "sicherung", 2, "umkehr", "umkehren",
    "Für einen Bruch 1/n ist die Dezimalzahl 0,1666… Wie heißt n?",
    6, "6",
    [(16, "16", "die Ziffern 1 und 6 als Nenner gelesen"), (3, "3", "den Nenner von 1/3 = 0,333… genommen"), (7, "7", "den Nenner von 1/7 = 0,142857… genommen")],
    "1 : 6 = 0, Rest 1; 10 : 6 = 1, Rest 4; 40 : 6 = 6, Rest 4. Es kommt 0,16̅ heraus: n = 6."),
  "umkehr|Nenner aus der Periode")
I(B.zahl("periodisch", "sicherung", 3, "transfer", "anwenden",
    "Elf Kinder teilen 3 Liter Saft gerecht. Jedes bekommt 3/11 Liter. Es gilt 3/11 = 0,272727… Welche Ziffer steht an der 30. Nachkommastelle?",
    7, "7",
    [(2, "2", "die erste Ziffer der Periode genommen"), (27, "27", "die ganze Periode genannt"), (3, "3", "den Zähler genannt")],
    "Die Periode 27 hat 2 Ziffern: Ungerade Stellen sind 2, gerade Stellen sind 7. 30 ist gerade: Die Ziffer ist 7."),
  "transfer|Stelle in der Periode")

# ---------------- verstehen (VT8-106 bis 110) ----------------
tab(I(B.luecken("verstehen", "test", 3, "begruenden", "bruecke",
    "Eine Aussage lautet: „Eine Zahl mit mehr Nachkommastellen ist immer größer als eine mit weniger.“ Die Tabelle zeigt vier Paare. Bei genau zwei Paaren ist die Zahl mit mehr Stellen kleiner (Gegenbeispiele). Welche Paare sind das? Gib zuerst die kleinere Paarnummer ein.",
    "Gegenbeispiele sind die Paare □ und □ (kleinere Nummer zuerst)", [1, 2], ["1", "2"],
    [(1, 3, "3", "2,061 für kleiner als 2,06 gehalten"), (1, 4, "4", "7,31 für kleiner als 7,3 gehalten"), (2, 3, "3", "2,061 für kleiner als 2,06 gehalten"), (2, 4, "4", "7,31 für kleiner als 7,3 gehalten")],
    "Mit Endnullen: 0,375 < 0,800 (Paar 1), 4,15 < 4,20 (Paar 2). Aber 2,061 > 2,060 und 7,31 > 7,30: dort passt die Aussage."),
  "bruecke|Gegenbeispiele in einer Tabelle finden"),
  ["Paar", "Mehr Stellen", "Weniger Stellen"], [["1", "0,375", "0,8"], ["2", "4,15", "4,2"], ["3", "2,061", "2,06"], ["4", "7,31", "7,3"]])
I(B.auswahl("verstehen", "korrektur", 2, "begruenden", None,
    "Marc behauptet: „0,125 ist größer als 0,25, weil es mehr Ziffern hat.“ Wie kann man das widerlegen?",
    ["Mit Endnullen: 0,25 = 0,250, denn 125 Tausendstel sind weniger als 250.",
     "Man muss mehr Zahlen testen, denn ein Beispiel genügt nicht.",
     "Man kann es nicht widerlegen, denn mehr Ziffern sind immer größer.",
     "Mit dem Taschenrechner, denn nur der kann 0,125 und 0,25 vergleichen."],
    0, {1: "gemeint, ein Gegenbeispiel genüge nicht", 2: "die Behauptung für richtig gehalten", 3: "Vergleichen ohne Hilfsmittel für unmöglich gehalten"},
    "0,25 = 0,250. 125 < 250. Also ist 0,125 kleiner. Dieses eine Beispiel widerlegt die Aussage."),
  "begruenden|mehr Ziffern heißt nicht größer")
I(B.luecken("verstehen", "korrektur", 2, "fehler", "fehler_detektiv",
    "Ein Kind prüft die Behauptung „Beim Runden wird eine Zahl immer kleiner“.\nZeile 1: Ich teste 2,34 auf Zehntel: 2,3, kleiner.\nZeile 2: Ich teste 2,36 auf Zehntel: 2,3, kleiner.\nZeile 3: Ich teste 2,31 auf Zehntel: 2,3, kleiner.\nZeile 4: Es gibt kein Gegenbeispiel, die Behauptung stimmt.\n" + ZF + "wie heißt 2,36 richtig gerundet auf Zehntel?",
    "Fehler in Zeile □, richtig gerundet: 2,□", [2, 4], ["2", "4"],
    [(1, 4, "4", "Zeile 4 gewählt, aber sie folgt aus dem Fehler"), (2, 3, "3", "abgeschnitten statt gerundet")],
    "Zeile 2 ist falsch: Rechts der Zehntelstelle steht die 6, also wird aufgerundet: 2,4. Das ist größer als 2,36 und damit ein Gegenbeispiel."),
  "fehler|Gegenbeispiel übersehen")
I(B.zahl("verstehen", "sicherung", 3, "umkehr", "umkehren",
    "Eine Aussage lautet: „Jeder Bruch 1/n mit geradem Nenner n ist als Dezimalzahl endlich.“ Für welchen kleinsten geraden Nenner n ab 2 ist die Aussage falsch (Gegenbeispiel)?",
    6, "6",
    [(3, "3", "einen ungeraden Nenner genannt"), (12, "12", "ein Gegenbeispiel genannt, aber nicht das kleinste"), (4, "4", "1/4 = 0,25 ist endlich und deshalb kein Gegenbeispiel")],
    "1/2 = 0,5 und 1/4 = 0,25 sind endlich. 1/6 = 0,16̅ ist periodisch, denn 6 hat den Primfaktor 3. n = 6."),
  "umkehr|kleinstes Gegenbeispiel")
I(B.auswahl("verstehen", "sicherung", 2, "begruenden", None,
    "Kai rechnet 3 · 0,33 = 0,99 und sagt: „Dann ist 3 · 1/3 nicht 1, sondern 0,99.“ Was stimmt?",
    ["Falsch, denn 1/3 = 0,3̅ ist periodisch; 0,33 ist nur gerundet.",
     "Richtig, denn 1/3 ist genau 0,33 und 3 · 0,33 ist 0,99.",
     "Falsch, denn 1/3 ist 0,13, und 3 · 0,13 ist 0,39.",
     "Richtig, denn periodische Zahlen kann man nicht malnehmen, also bleibt es 0,99."],
    0, {1: "0,33 für den genauen Wert von 1/3 gehalten", 2: "1/3 falsch geschrieben", 3: "Malnehmen periodischer Zahlen für unmöglich gehalten"},
    "1/3 = 0,3̅ = 0,333… ohne Ende. 0,33 ist nur gerundet. Genau gilt 3 · 1/3 = 1."),
  "gegenmeinung|gerundeter Wert statt genauer Wert")
