from kern_erg import Bau

B = Bau("zahlen.ganz", "M5 1 Natürliche und ganze Zahlen – Addition und Subtraktion", {
    "deuten": "Die Übungen lesen negative Zahlen am Thermometer oder bei Schulden ab.",
    "ordnen": "Die Übungen vergleichen zwei Zahlen oder ordnen eine kurze Liste auf der Zahlengeraden.",
    "schriftlich_plus_minus": "Die Übungen addieren und subtrahieren große Zahlen schriftlich.",
    "umkehraufgabe": "Die Übungen lösen Gleichungen der Form x + a = b mit einer Umkehraufgabe.",
    "sach": "Die Übungen rechnen kurze Geschichten mit Startwert und Änderung.",
})
ZF = "In welcher Zeile steckt der erste Fehler, und "

# ---------------- deuten ----------------
_e = B.luecken("deuten", "test", 3, "parameter", None,
          "Ein Roboter geht auf einer geraden Linie. Für zwei Regeln steht in der Tabelle, was plus und was minus heißt. Welche Zahl beschreibt den Weg bei der ersten Regel, welche bei der zweiten?",
          "Erste Regel: □, zweite Regel: □", [-3, 2], ["0 − 3", "2"],
          [(1, 3, "3", "die Schritte nach hinten ohne Minus geschrieben"),
           (2, -2, "0 − 2", "die erste Regel auch für den zweiten Weg benutzt: nach hinten wäre dort −2"),
           (1, 2, "2", "die Zahl der Schritte 3 mit der Zahl der zweiten Aufgabe verwechselt")],
          "Bei der ersten Regel zählt „nach hinten“ minus: 3 Schritte nach hinten sind −3. Bei der zweiten Regel zählt „nach hinten“ plus: 2 Schritte nach hinten sind 2. Welche Richtung plus heißt, wird vereinbart; zur Gegenrichtung gehört dann das Minus.")
_e["aufgabe"]["f"]["grafik"] = {"typ": "tabelle", "kopf": ["Regel", "Der Roboter"], "zeilen": [["Erste", "nach vorn plus, nach hinten minus. Er geht 3 Schritte nach hinten."], ["Zweite", "nach hinten plus, nach vorn minus. Er geht 2 Schritte nach hinten."]]}
_e["idee"] = "vereinbarung|das Vorzeichen hängt davon ab, welche Richtung als plus festgelegt ist"
B.luecken("deuten", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind schreibt Angaben als Zahlen mit Einheit.\n" +
          "Zeile 1: Auf dem Konto liegen 25 € Geld: 25 €.\nZeile 2: Im Tiefkühlfach sind es 18 Grad unter null: 18 °C.\nZeile 3: Ein Taucher ist 12 m unter dem Meeresspiegel: −12 m.\nZeile 4: Ein Gipfel ist 800 m über dem Meeresspiegel: 800 m.\n" + ZF + "wie muss die Zahl dort richtig heißen?",
          "Fehler in Zeile □, richtig: □", [2, -18], ["2", "0 − 18"],
          [(1, 3, "3", "Zeile 3 gewählt, weil dort ein Minus steht; die Zeile ist aber richtig"),
           (2, 18, "18", "die Zahl ohne Minus wiederholt")],
          "Zeile 2 ist falsch: „unter null“ schreibt man mit Minus, richtig ist −18 °C. Die anderen Zeilen stimmen: Geld 25 €, 12 m unter dem Meeresspiegel −12 m, 800 m darüber 800 m.")["idee"] = "fehler|Fehler-Detektiv: „unter null“ ohne Minus geschrieben"
B.auswahl("deuten", "korrektur", 2, "begruenden", None,
          "Der Kontostand sagt, wie viel Geld auf dem Konto ist; Schulden schreibt man mit Minus. Eva hat den Kontostand −35 €, Jan hat 35 €. Welche Aussage stimmt?",
          ["Eva hat 35 € Schulden und Jan 35 € Geld, denn das Minus steht für Schulden.",
           "Beide haben gleich viel, denn 35 € sind 35 €, mit oder ohne Minus.",
           "Eva hat 35 € Geld und Jan 35 € Schulden, denn das Minus steht für Geld auf dem Konto.",
           "Beide haben Schulden, denn die Zahl 35 steht bei beiden auf dem Auszug."],
          0,
          {1: "das Minus übersehen: Schulden und Guthaben sind nicht dasselbe",
           2: "das Minus als Guthaben gelesen, obwohl die Aufgabe es für Schulden festlegt",
           3: "nur auf die Zahl 35 geachtet und das Vorzeichen nicht beachtet"},
          "Das Minus steht hier für Schulden. Eva schuldet 35 €. Jan hat 35 € Guthaben, denn bei ihm steht kein Minus.")["idee"] = "kontext|Kontostand: Minus bedeutet hier Schulden"
B.auswahl("deuten", "sicherung", 3, "begruenden", None,
          "Zwei Konten haben die Kontostände −8 € und −3 €. Welches Konto hat mehr Schulden?",
          ["Das Konto mit −8 €, denn es hat 8 € Schulden und das andere nur 3 €.",
           "Das Konto mit −3 €, denn 3 ist kleiner als 8.",
           "Beide gleich viel, denn bei beiden steht ein Minus.",
           "Das Konto mit −3 €, denn die Schulden wachsen mit der Zahl."],
          0,
          {1: "nur auf die Zahlen 3 und 8 geachtet und das Minus als Schulden nicht beachtet",
           2: "das Minus für das einzig Wichtige gehalten",
           3: "gedacht, die größere Zahl bedeute größere Schulden, obwohl −3 die kleineren Schulden sind"},
          "Ein Minus bedeutet hier Schulden. −8 € sind 8 € Schulden, −3 € sind 3 € Schulden. 8 € Schulden sind mehr als 3 € Schulden.")["idee"] = "vergleich|Schulden zweier Konten vergleichen"
B.auswahl("deuten", "sicherung", 2, "darstellung", None,
          "Bei Höhenangaben steht 0 m für den Meeresspiegel. Ort A hat die Angabe 120 m, Ort B hat −5 m. Welche Aussage stimmt?",
          ["Ort A liegt 120 m über dem Meeresspiegel und Ort B liegt 5 m darunter, denn das Minus bedeutet „darunter“.",
           "Ort A liegt 120 m unter dem Meeresspiegel und Ort B liegt 5 m darüber, denn das Minus gehört zur kleineren Zahl.",
           "Beide Orte liegen über dem Meeresspiegel, denn Höhenangaben haben kein Vorzeichen.",
           "Ort B liegt 5 m über dem Meeresspiegel, denn bei einer Höhe zeigt das Minus nach oben."],
          0,
          {1: "das Minus zur kleineren Zahl gezählt statt zur Lage unter null",
           2: "behauptet, Höhen könnten nicht negativ sein",
           3: "das Minus als „nach oben“ gedeutet"},
          "0 m ist der Meeresspiegel. 120 m ist 120 m darüber. −5 m ist 5 m darunter, denn unter null schreibt man ein Minus.")["idee"] = "darstellung|Höhenangaben auf einer Karte lesen"

# ---------------- ordnen ----------------
B.luecken("ordnen", "test", 3, "transfer", None,
          "Die Zahlen −4, 0, −9, 3 und −1 werden von klein nach groß geordnet. Welche Zahl steht an dritter Stelle, und wie viele Zahlen stehen links von 0?",
          "Dritte Zahl: □, links von 0: □ Zahlen", [-1, 3], ["0 − 1", "3"],
          [(1, -4, "0 − 4", "nach dem Abstand zur 0 geordnet: an dritter Stelle steht dann −4"),
           (2, 2, "2", "die Zahl −1 nicht mitgezählt"),
           (2, 4, "4", "die Zahl 0 selbst mitgezählt")],
          "Geordnet: −9 < −4 < −1 < 0 < 3. An dritter Stelle steht −1. Links von 0 stehen −9, −4 und −1, das sind 3 Zahlen. Negative Zahlen sind kleiner als 0, und von zwei negativen Zahlen ist die mit dem größeren Abstand zur 0 kleiner.")["idee"] = "transitivitaet|Zahlen mit verschiedenen Vorzeichen ordnen, Stellung bestimmen"
B.luecken("ordnen", "korrektur", 2, "fehler", "fehler_detektiv",
          "Die Zahlen −9, 4, −2 und 0 sollen von klein nach groß geordnet werden.\n" +
          "Zeile 1: −9 und −2 liegen links von 0 und 4.\nZeile 2: Weiter links heißt kleiner.\nZeile 3: Von −9 und −2 liegt −2 weiter links, denn 2 < 9.\nZeile 4: Von klein nach groß: −2, −9, 0, 4.\n" + ZF + "welche Zahl ist richtig die kleinste?",
          "Fehler in Zeile □, kleinste Zahl: □", [3, -9], ["3", "0 − 9"],
          [(1, 4, "4", "Zeile 4 gewählt, weil dort die falsche Reihenfolge steht; entstanden ist sie aber in Zeile 3"),
           (2, -2, "0 − 2", "die kleinste Zahl aus der falschen Zeile 3 übernommen"),
           (2, 0, "0", "die 0 als kleinste Zahl genommen")],
          "Zeile 3 ist falsch: −9 liegt weiter links als −2, also ist −9 kleiner. Die richtige Reihenfolge ist −9, −2, 0, 4. Die kleinste Zahl ist −9.")["idee"] = "fehler|Fehler-Detektiv: negative Zahlen nach der Ziffer statt nach der Lage geordnet"
B.zahl("ordnen", "korrektur", 2, "transfer", None,
       "Auf einem Zettel stehen die Zahlen −7, 3, −1, 0, −12 und 5. Wie viele dieser Zahlen sind kleiner als −2?",
       2, "2",
       [(3, "3", "alle negativen Zahlen gezählt, auch −1, das rechts von −2 liegt"),
        (4, "4", "alle Zahlen ohne Plus gezählt: −7, −1, 0 und −12")],
       "Kleiner als −2 heißt: weiter links als −2 auf der Zahlengeraden. Das sind −7 und −12. Die Zahl −1 liegt rechts von −2, ebenso 0, 3 und 5. Es sind also 2 Zahlen.")["idee"] = "schwelle|Zahlen links von −2 auswählen"
B.auswahl("ordnen", "sicherung", 3, "begruenden", None,
          "Tim sagt: „Von zwei Zahlen ist die größer, die größer aussieht, wenn man das Minuszeichen weglässt.“ Welches Zahlenpaar zeigt, dass Tim nicht recht hat?",
          ["−9 und 3", "−1 und 6", "4 und 9", "−2 und 7"],
          0,
          {1: "Tim hat hier zufällig recht: 6 ist ohne Minus und mit Minus die größere Zahl",
           2: "Tim hat hier recht: beide Zahlen sind positiv",
           3: "Tim hat hier zufällig recht: 7 ist die größere Zahl und sieht auch ohne Minus größer aus"},
          "Bei −9 und 3 sieht die 9 größer aus als die 3. Aber −9 liegt links von 3, also ist −9 kleiner als 3. Bei den anderen Paaren ist die Zahl, die größer aussieht, wirklich die größere.")["idee"] = "gegenbeispiel|Gegenbeispiel zu „ohne Minus größer“"
B.auswahl("ordnen", "sicherung", 2, "transfer", None,
          "Im Golf gewinnt, wer die kleinste Zahl hat. Vier Spieler haben nach der Runde diese Ergebnisse: Spieler A hat −3, Spieler B hat 2, Spieler C hat −7 und Spieler D hat 0. Wer gewinnt?",
          ["Spieler C, denn −7 ist die kleinste Zahl.",
           "Spieler B, denn 2 ist die kleinste Zahl.",
           "Spieler D, denn 0 ist die kleinste Zahl ohne Minus.",
           "Spieler A, denn −3 hat die kleinste Ziffer unter den Zahlen mit Minus."],
          0,
          {1: "die Zahl mit dem kleinsten Ergebnis aus den positiven gewählt und die negativen übersehen",
           2: "0 für die kleinste Zahl gehalten, weil sie ohne Minus geschrieben wird",
           3: "bei den negativen Zahlen nach der kleinsten Ziffer statt nach der Lage geordnet"},
          "−7 liegt auf der Zahlengeraden am weitesten links, also ist −7 die kleinste Zahl. Spieler C gewinnt. Es folgen A mit −3, D mit 0 und B mit 2.")["idee"] = "transfer|kleinste Zahl im Golf-Ergebnis"

# ---------------- schriftlich_plus_minus ----------------
B.auswahl("schriftlich_plus_minus", "test", 3, "begruenden", None,
          "Ein Kind rundet 4 873 auf 5 000 und 2 968 auf 3 000 und rechnet den Überschlag 5 000 + 3 000 = 8 000. Welche Aussage über das genaue Ergebnis von 4 873 + 2 968 stimmt, ohne schriftlich zu rechnen?",
          ["Es ist kleiner als 8 000, denn beide Zahlen wurden aufgerundet.",
           "Es ist größer als 8 000, denn beim Runden geht immer etwas verloren.",
           "Es ist genau 8 000, denn ein Überschlag ist das richtige Ergebnis.",
           "Das lässt sich nicht sagen, denn ein Überschlag ist nur ungefähr."],
          0,
          {1: "gedacht, dass Runden immer etwas wegnimmt, obwohl hier beide Zahlen nach oben gerundet wurden",
           2: "den Überschlag mit dem genauen Ergebnis verwechselt: er rechnet mit gerundeten Zahlen",
           3: "nicht erkannt, dass die Richtung des Rundens etwas über das Ergebnis aussagt"},
          "5 000 ist größer als 4 873 und 3 000 ist größer als 2 968. Wer zwei Zahlen vergrößert, bekommt eine größere Summe. Also ist 4 873 + 2 968 kleiner als 8 000. Der Überschlag gibt hier eine obere Grenze. (Schriftlich: 7 841, das ist tatsächlich kleiner als 8 000.)")["idee"] = "ueberschlag|aus der Richtung des Rundens auf eine Grenze für das Ergebnis schließen"
B.luecken("schriftlich_plus_minus", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind rechnet schriftlich 468 + 357.\n" +
          "Zeile 1: Einer: 8 + 7 = 15, schreibe 5, Übertrag 1.\nZeile 2: Zehner: 6 + 5 + 1 = 12, schreibe 2, Übertrag 1.\nZeile 3: Hunderter: 4 + 3 = 7, schreibe 7.\nZeile 4: Das Ergebnis ist 725.\n" + ZF + "wie heißt das Ergebnis richtig?",
          "Fehler in Zeile □, richtig: □", [3, 825], ["3", "468 + 357"],
          [(1, 4, "4", "Zeile 4 gewählt, weil dort das falsche Ergebnis steht; entstanden ist es aber in Zeile 3"),
           (2, 725, "468 + 357 − 100", "das Ergebnis des Kindes übernommen"),
           (2, 815, "468 + 357 − 10", "beim Übertrag der Zehner statt der Hunderter einen Fehler gemacht")],
          "In Zeile 3 fehlt der Übertrag 1 aus den Zehnern: 4 + 3 + 1 = 8. Das Ergebnis ist 825. Überschlag: 470 + 360 = 830.")["idee"] = "fehler|Fehler-Detektiv: Übertrag bei den Hundertern vergessen"
B.zahl("schriftlich_plus_minus", "korrektur", 2, "umkehr", None,
       "Beim schriftlichen Addieren ist die mittlere Ziffer der zweiten Zahl unleserlich: 354 + 2?8 = 602. Welche Ziffer gehört auf das Fragezeichen?",
       4, "(602 − 354 − 200 − 8) : 10",
       [(5, "10 − 5", "den Übertrag aus den Einern vergessen: dann müsste 5 + ? = 10 sein"),
        (0, "0", "die Ziffer der Summe an der Zehnerstelle übernommen")],
       "Einer: 4 + 8 = 12, schreibe 2, Übertrag 1. Zehner: 5 + ? + 1 muss mit der Ziffer 0 enden, also 5 + ? + 1 = 10 und ? = 4. Probe: 354 + 248 = 602.")["idee"] = "ziffernraetsel|fehlende Ziffer bei Übertrag"
B.auswahl("schriftlich_plus_minus", "sicherung", 2, "begruenden", None,
          "Beim schriftlichen Addieren steht in der Einerstelle 8 + 7 = 15. Man schreibt nur die 5 hin und merkt sich die 1. Warum ist das so?",
          ["Weil die 1 für 1 Zehner steht und deshalb zu den Zehnern gezählt wird.",
           "Weil die 1 für 1 Einer steht und deshalb im nächsten Schritt wieder abgezogen wird.",
           "Weil in jeder Stelle die Ziffer 1 nur einmal vorkommen darf.",
           "Weil die 5 die größere der beiden Ziffern ist und die kleinere nicht mitgerechnet wird."],
          0,
          {1: "den Übertrag für Einer gehalten, die man später wieder abzieht",
           2: "eine erfundene Regel über die Ziffer 1",
           3: "gemeint, die kleinere Ziffer werde weggelassen, obwohl 5 und 1 gar nicht verglichen werden"},
          "Die 15 bedeuten 1 Zehner und 5 Einer. In die Einerstelle passt nur die 5. Der eine Zehner kommt als Übertrag zu den Zehnern.")["idee"] = "begruenden|warum ein Übertrag entsteht"
B.zahl("schriftlich_plus_minus", "sicherung", 3, "umkehr", None,
       "Zu 387 654 soll eine Zahl addiert werden, sodass genau 1 000 000 herauskommt. Wie heißt diese Zahl?",
       612346, "1 000 000 − 387 654",
       [(1387654, "1 000 000 + 387 654", "addiert statt die Differenz zu bilden"),
        (612345, "999 999 − 387 654", "von 999 999 statt von 1 000 000 abgezogen"),
        (612446, "1 000 000 − 387 554", "beim Subtrahieren mit der Stelle der Zehner verrechnet")],
       "Gesucht ist die Differenz 1 000 000 − 387 654 = 612 346. Probe: 387 654 + 612 346 = 1 000 000. Überschlag: 400 000 + 600 000 = 1 000 000.")["idee"] = "ergaenzen|auf eine runde Zahl ergänzen"

# ---------------- umkehraufgabe ----------------
B.zahl("umkehraufgabe", "test", 3, "umkehr", None,
       "Für zwei ganze Zahlen gilt x + 7 = −3 und y − 4 = x. Wie groß ist y?",
       -6, "((0 − 3) − 7) + 4",
       [(-14, "((0 − 3) − 7) − 4", "bei y − 4 = x die Umkehraufgabe falsch herum gerechnet: minus 4 statt plus 4"),
        (-10, "(0 − 3) − 7", "nur x bestimmt und y vergessen"),
        (8, "((0 − 3) + 7) + 4", "bei x + 7 = −3 die Umkehraufgabe falsch herum gerechnet: plus 7 statt minus 7")],
       "Erst x: Die Umkehraufgabe zu „+ 7“ ist „− 7“, also x = −3 − 7 = −10. Dann y: Aus y − 4 = x folgt y = x + 4 = −10 + 4 = −6. Probe: −10 + 7 = −3 und −6 − 4 = −10.")["idee"] = "kette|zwei Gleichungen nacheinander umkehren"
B.luecken("umkehraufgabe", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind löst die Gleichung x − 6 = −2.\n" +
          "Zeile 1: Die Umkehraufgabe zu − 6 ist + 6.\nZeile 2: Also gilt x = −2 + 6.\nZeile 3: Das ergibt x = −8.\nZeile 4: Die Lösung ist x = −8.\n" + ZF + "wie lautet die richtige Lösung?",
          "Fehler in Zeile □, richtig: x = □", [3, 4], ["3", "(0 − 2) + 6"],
          [(1, 4, "4", "Zeile 4 gewählt, weil dort die falsche Lösung steht; entstanden ist sie aber in Zeile 3"),
           (2, -8, "(0 − 2) − 6", "die falsche Lösung des Kindes übernommen"),
           (2, 8, "2 + 6", "das Minus von −2 weggelassen")],
          "Zeile 3 ist falsch: −2 + 6 = 4. Von −2 geht man 6 Schritte nach rechts und landet bei 4. Probe: 4 − 6 = −2.")["idee"] = "fehler|Fehler-Detektiv: −2 + 6 falsch gerechnet"
B.zahl("umkehraufgabe", "korrektur", 2, "transfer", "anwenden",
       "Jan hebt 40 € von seinem Konto ab. Danach zeigt das Konto −15 € (15 € Schulden). Wie viel € waren vor dem Abheben auf dem Konto?",
       25, "(0 − 15) + 40",
       [(-55, "(0 − 15) − 40", "die Abhebung noch einmal abgezogen statt rückgängig gemacht"),
        (55, "15 + 40", "die Schulden als Guthaben gerechnet"),
        (-25, "(0 − 15) + 40 − 50", "das Ergebnis mit falschem Vorzeichen übernommen: 25 mit Minus")],
       "Die Gleichung ist x − 40 = −15. Die Umkehraufgabe zu − 40 ist + 40: x = −15 + 40 = 25. Probe: 25 − 40 = −15.",
       einheit="€")["idee"] = "anwenden|Abhebung rückgängig machen"
B.auswahl("umkehraufgabe", "sicherung", 3, "umkehr", None,
          "Welche dieser Gleichungen hat die Lösung x = −4? Setze −4 für x ein.",
          ["x + 6 = 2", "x − 6 = 2", "x + 6 = −2", "x − 6 = −2"],
          0,
          {1: ("als Lösung x = 8 erhalten: 2 + 6 = 8", "2 + 6"),
           2: ("als Lösung x = −8 erhalten: −2 − 6 = −8", "(0 − 2) − 6"),
           3: ("als Lösung x = 4 erhalten: −2 + 6 = 4", "(0 − 2) + 6")},
          "Probe mit x = −4: (−4) + 6 = 2, das passt zur ersten Gleichung. Bei den anderen ergibt die Probe nicht die rechte Seite: (−4) − 6 = −10 statt 2, (−4) + 6 = 2 statt −2 und (−4) − 6 = −10 statt −2.")["idee"] = "probe|Gleichung zur gegebenen Lösung finden"
B.auswahl("umkehraufgabe", "sicherung", 2, "begruenden", None,
          "Lena löst x − 5 = −9 so: x = −9 − 5 = −14. Welche Aussage stimmt?",
          ["Nein, denn die Probe (−14) − 5 ergibt −19, nicht −9; richtig ist x = −4.",
           "Ja, denn die Probe (−14) − 5 ergibt −9.",
           "Nein, denn die Probe (−14) − 5 ergibt −19, nicht −9; richtig ist x = 4.",
           "Nein, denn die Lösung darf nicht negativ sein; richtig ist x = 14."],
          0,
          {1: ("die Probe falsch gerechnet: (−14) − 5 ist −19 und nicht −9", "(0 − 14) − 5"),
           2: ("die Probe richtig erkannt, aber −9 + 5 ohne Beachtung des Minus als 4 gerechnet", "9 − 5"),
           3: "behauptet, eine Lösung dürfe nicht negativ sein"},
          "Die Umkehraufgabe zu − 5 ist + 5: x = −9 + 5 = −4. Probe: (−4) − 5 = −9, das stimmt. Lenas Wert −14 ergibt (−14) − 5 = −19.")["idee"] = "probe|falsche Umkehraufgabe mit der Probe erkennen"

# ---------------- sach ----------------
B.zahl("sach", "test", 3, "transfer", "anwenden",
       "Mittags zeigt das Thermometer 6 °C. Bis Mitternacht sinkt es um 11 Grad, bis zum Morgen um weitere 4 Grad. Bis zum nächsten Mittag steigt es auf 3 °C. Um wie viele Grad ist es vom Morgen bis zu diesem Mittag gestiegen?",
       12, "3 − ((6 − 11) − 4)",
       [(6, "9 − 3", "die Morgentemperatur −9 °C als +9 °C gerechnet"),
        (3, "3", "den Mittagswert als Anstieg angegeben"),
        (-6, "(0 − 9) + 3", "Morgenwert und Mittagswert addiert statt den Unterschied gebildet")],
       "Bis Mitternacht: 6 − 11 = −5 °C. Bis zum Morgen: −5 − 4 = −9 °C. Vom Morgen (−9 °C) bis 3 °C sind es erst 9 Grad bis zur 0 und dann noch 3 Grad: 12 Grad. Probe: −9 + 12 = 3.",
       einheit="Grad")["idee"] = "kette|zwei Temperaturabfälle, dann Anstieg über die Null"
B.luecken("sach", "korrektur", 2, "fehler", "fehler_detektiv",
          "Eva hat −12 € auf dem Konto (12 € Schulden). Sie zahlt 20 € ein und hebt dann 15 € ab.\n" +
          "Zeile 1: Der Startwert ist −12 €.\nZeile 2: Einzahlen ist plus: −12 + 20 = −8.\nZeile 3: Abheben ist minus: −8 − 15 = −23.\nZeile 4: Eva hat jetzt −23 €.\n" + ZF + "wie viel € zeigt das Konto richtig am Ende?",
          "Fehler in Zeile □, richtig: □ €", [2, -7], ["2", "(0 − 12) + 20 − 15"],
          [(1, 4, "4", "Zeile 4 gewählt, weil dort das falsche Endergebnis steht; entstanden ist es aber in Zeile 2"),
           (2, -23, "(0 − 8) − 15", "mit dem falschen Zwischenwert −8 weitergerechnet"),
           (2, 17, "12 + 20 − 15", "die Schulden als Guthaben gerechnet")],
          "Zeile 2 ist falsch: Von −12 geht man 20 Schritte nach rechts und landet bei 8. Dann 8 − 15 = −7. Das Konto zeigt −7 €, also 7 € Schulden.")["idee"] = "fehler|Fehler-Detektiv: Einzahlung auf Schulden falsch verrechnet"
B.zahl("sach", "korrektur", 2, "transfer", None,
       "Ein Taucher ist 18 m unter der Wasseroberfläche (−18 m). Er taucht 7 m nach oben und dann 4 m nach unten. Auf welcher Höhe ist er jetzt? Die Wasseroberfläche ist die 0.",
       -15, "(0 − 18) + 7 − 4",
       [(-29, "(0 − 18) − 7 − 4", "„nach oben“ als minus gerechnet"),
        (-11, "(0 − 18) + 7", "die zweite Änderung vergessen"),
        (15, "18 − 7 + 4", "den Startwert ohne Minus genommen und die Richtungen vertauscht")],
       "Start: −18. Nach oben ist plus: −18 + 7 = −11. Nach unten ist minus: −11 − 4 = −15. Der Taucher ist auf −15 m, also 15 m unter Wasser.",
       einheit="m")["idee"] = "anwenden|Tauchgang mit zwei Änderungen"
B.auswahl("sach", "sicherung", 2, "darstellung", None,
          "Welche Geschichte passt zur Rechnung −8 + 5?",
          ["Ein Taucher ist 8 m unter Wasser und taucht 5 m nach oben.",
           "Ein Taucher ist 8 m unter Wasser und taucht 5 m weiter nach unten.",
           "Ein Taucher ist 5 m unter Wasser und taucht 8 m nach oben.",
           "Ein Kind hat 8 € Schulden und bekommt 13 € geschenkt."],
          0,
          {1: ("passt zu −8 − 5 = −13: „weiter nach unten“ ist minus", "(0 − 8) − 5"),
           2: ("passt zu −5 + 8 = 3: Start und Änderung vertauscht", "(0 − 5) + 8"),
           3: ("passt zu −8 + 13 = 5: Änderung falsch gewählt", "(0 − 8) + 13")},
          "−8 + 5 heißt: Start −8 (8 m unter Wasser), dann plus 5 (5 m nach oben). Man landet bei −3, also 3 m unter Wasser.")["idee"] = "darstellung|Geschichte zu einer Rechnung wählen"
B.luecken("sach", "sicherung", 3, "transfer", None,
          "Annas Konto zeigt −30 €, Tims Konto zeigt −45 €. Anna zahlt 20 € ein, Tim zahlt 40 € ein. Wie viel € zeigt danach Annas Konto, wie viel Tims Konto, und um wie viel € zeigt Tims Konto danach mehr als Annas?",
          "Anna □ €, Tim □ €, Unterschied □ €", [-10, -5, 5], ["(0 − 30) + 20", "(0 − 45) + 40", "((0 − 45) + 40) − ((0 − 30) + 20)"],
          [(1, 10, "30 − 20", "die Schulden von 30 € als Guthaben gerechnet"),
           (2, -85, "(0 − 45) − 40", "die Einzahlung abgezogen statt addiert"),
           (3, -5, "((0 − 30) + 20) − ((0 − 45) + 40)", "Anna minus Tim gerechnet statt Tim minus Anna"),
           (3, 15, "10 + 5", "die beiden Kontostände ohne Minus addiert")],
          "Anna: −30 + 20 = −10. Tim: −45 + 40 = −5. Tims Konto zeigt −5, Annas −10; −5 liegt weiter rechts. Unterschied: (−5) − (−10) = −5 + 10 = 5 €.")["idee"] = "vergleich|zwei Kontostände nach Einzahlungen vergleichen"
