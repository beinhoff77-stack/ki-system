"""Änderungen der Ergänzung (formeln, ganz, potenzen_basis) nach Werkstatt-Urteil 1368 (einmalig ausführen)."""
from alt4_anwenden import *

F_ = "ergaenzung/e_formeln.py"
Z_ = "ergaenzung/e_ganz.py"
P_ = "ergaenzung/e_potenzen.py"

# ======================= gleichungen.formeln =======================
blk(F_, "Für Taxifahrten gilt K = G + p · s (K Kosten in €, G Grundgebühr 6 €", '''
B.zahl("zwei_schritte", "test", 3, "transfer", None,
       "Für Taxifahrten gilt K = G + p · s (K Kosten in €, G Grundgebühr, p Preis für 1 km, s Strecke in km). Bei 5 km zahlt man 17 €, bei 8 km zahlt man 26 €. Wie groß ist die Grundgebühr G?",
       2, "17 − (26 − 17) : (8 − 5) · 5",
       [(3, "(26 − 17) : (8 − 5)", "den Preis je km als Grundgebühr angegeben"),
        (12, "17 − 5", "vom Preis nur die Strecke abgezogen, ohne den Preis je km zu bestimmen"),
        (9, "26 − 17", "den Unterschied der Preise als Grundgebühr genommen")],
       "Von 5 km auf 8 km sind es 3 km mehr, der Preis steigt von 17 € auf 26 €, also um 9 €. Das sind 9 : 3 = 3 € für 1 km (p = 3). Bei 5 km gilt 17 = G + 3 · 5, also G = 17 − 15 = 2 €. Probe: 2 + 3 · 8 = 26.",
       einheit="€")["idee"] = "umkehr|aus zwei Fahrten Preis je km und Grundgebühr bestimmen"
''')
gxe(127, "17 - F(26 - 17, 8 - 5) * 5")

blk(F_, "Es gilt v = s : t (v in km/h, s in km, t in h). Eine Radfahrerin fährt 12 km", '''
B.zahl("einsetzen", "test", 3, "parameter", None,
       "Für die Fläche eines Dreiecks gilt A = g · h : 2. Ein Dreieck hat die Grundseite 8 cm und die Fläche 24 cm². Ein zweites Dreieck hat dieselbe Grundseite und eine doppelt so große Höhe. Wie groß ist seine Fläche?",
       48, "8 · (2 · 24 : 8 · 2) : 2",
       [(12, "2 · 24 : 8 · 2", "die doppelte Höhe als Fläche angegeben"),
        (96, "8 · (2 · 24 : 8 · 2)", "das „: 2“ der Formel vergessen"),
        (6, "2 · 24 : 8", "nur die Höhe des ersten Dreiecks berechnet")],
       "Erst nach h umstellen: h = 2 · A : g = 2 · 24 : 8 = 6 cm. Das zweite Dreieck hat die Höhe 12 cm. Einsetzen: A = 8 · 12 : 2 = 48 cm². Probe: Doppelte Höhe heißt doppelte Fläche, 2 · 24 = 48.",
       einheit="cm²")["idee"] = "was_waere_wenn|Höhe aus der Fläche bestimmen, dann doppelte Höhe einsetzen"
''')
gxe(132, "F(8) * (2 * F(24) / 8 * 2) / 2")

ers(F_, '"Für ein Rechteck gilt U = 2 · a + 2 · b (U Umfang in cm, a und b Seiten in cm). Ein Kind berechnet b für a = 8 cm und U = 30 cm.\\n" +',
    '"Für ein Rechteck gilt U = 2 · a + 2 · b (Maße in cm). Ein Kind berechnet b für a = 8 und U = 30.\\n" +')
ers(F_, '"Für ein Rechteck gilt A = a · b (A Fläche in cm², a und b Seiten in cm). Ein Kind berechnet b für A = 48 cm² und a = 6 cm.\\n" +',
    '"Für ein Rechteck gilt A = a · b (Maße in cm und cm²). Ein Kind berechnet b für A = 48 und a = 6.\\n" +')

# 129: Rätsel als Tabelle
blk(F_, "Zwei Zahlenrätsel, gesucht ist jeweils eine natürliche Zahl", '''
_e = B.luecken("zwei_schritte", "korrektur", 2, "rueckwaerts", "umkehren",
          "Zwei Zahlenrätsel, gesucht ist jeweils eine natürliche Zahl (0, 1, 2, 3, …). Die Rätsel stehen in der Tabelle. Wie heißt die gesuchte Zahl bei A, wie bei B?",
          "Rätsel A: □, Rätsel B: □", [12, 9], ["(30 − 6) : 2", "30 : 2 − 6"],
          [(1, 9, "30 : 2 − 6", "bei Rätsel A zuerst durch 2 geteilt und dann 6 abgezogen: die Reihenfolge der Rückwärts-Schritte vertauscht"),
           (1, 18, "(30 + 6) : 2", "bei Rätsel A statt der Umkehrung (minus 6) noch einmal plus 6 gerechnet"),
           (2, 12, "(30 − 6) : 2", "bei Rätsel B zuerst 6 abgezogen und dann halbiert: die Reihenfolge der Rückwärts-Schritte vertauscht"),
           (2, 18, "(30 + 6) : 2", "bei Rätsel B die Umkehrung des Addierens falsch herum gerechnet")],
          "Rückwärts rechnet man in umgekehrter Reihenfolge. Rätsel A: zuletzt wurde 6 addiert, also zuerst 30 − 6 = 24, dann 24 : 2 = 12. Rätsel B: zuletzt wurde verdoppelt, also zuerst 30 : 2 = 15, dann 15 − 6 = 9. Denkhilfe: Schreibe die Schritte vorwärts auf und kehre jeden um, von hinten nach vorn. Probe A: 2 · 12 + 6 = 30. Probe B: (9 + 6) · 2 = 30.")
_e["aufgabe"]["f"]["grafik"] = {"typ": "tabelle", "kopf": ["Rätsel", "Anweisung"], "zeilen": [["A", "Verdopple die Zahl, addiere danach 6. Ergebnis: 30."], ["B", "Addiere zur Zahl zuerst 6, verdopple danach. Ergebnis: 30."]]}
_e["idee"] = "umkehr|zwei Rätsel mit gleichen Schritten in anderer Reihenfolge"
''')

# ======================= zahlen.ganz =======================
# 137: Regeln als Tabelle
blk(Z_, "Ein Roboter geht auf einer geraden Linie.", '''
_e = B.luecken("deuten", "test", 3, "parameter", None,
          "Ein Roboter geht auf einer geraden Linie. Für zwei Regeln steht in der Tabelle, was plus und was minus heißt. Welche Zahl beschreibt den Weg bei der ersten Regel, welche bei der zweiten?",
          "Erste Regel: □, zweite Regel: □", [-3, 2], ["0 − 3", "2"],
          [(1, 3, "3", "die Schritte nach hinten ohne Minus geschrieben"),
           (2, -2, "0 − 2", "die erste Regel auch für den zweiten Weg benutzt: nach hinten wäre dort −2"),
           (1, 2, "2", "die Zahl der Schritte 3 mit der Zahl der zweiten Aufgabe verwechselt")],
          "Bei der ersten Regel zählt „nach hinten“ minus: 3 Schritte nach hinten sind −3. Bei der zweiten Regel zählt „nach hinten“ plus: 2 Schritte nach hinten sind 2. Welche Richtung plus heißt, wird vereinbart; zur Gegenrichtung gehört dann das Minus.")
_e["aufgabe"]["f"]["grafik"] = {"typ": "tabelle", "kopf": ["Regel", "Der Roboter"], "zeilen": [["Erste", "nach vorn plus, nach hinten minus. Er geht 3 Schritte nach hinten."], ["Zweite", "nach hinten plus, nach vorn minus. Er geht 2 Schritte nach hinten."]]}
_e["idee"] = "vereinbarung|das Vorzeichen hängt davon ab, welche Richtung als plus festgelegt ist"
''')

# 142 (Vorrat): sortieren und die mittlere Zahl bestimmen
blk(Z_, "Die Zahlen −4, 0, −9, 3 und −1 sollen von der kleinsten zur größten Zahl geordnet werden.", '''
B.luecken("ordnen", "test", 3, "transfer", None,
          "Die Zahlen −4, 0, −9, 3 und −1 werden von klein nach groß geordnet. Welche Zahl steht an dritter Stelle, und wie viele Zahlen stehen links von 0?",
          "Dritte Zahl: □, links von 0: □ Zahlen", [-1, 3], ["0 − 1", "3"],
          [(1, -4, "0 − 4", "nach dem Abstand zur 0 geordnet: an dritter Stelle steht dann −4"),
           (2, 2, "2", "die Zahl −1 nicht mitgezählt"),
           (2, 4, "4", "die Zahl 0 selbst mitgezählt")],
          "Geordnet: −9 < −4 < −1 < 0 < 3. An dritter Stelle steht −1. Links von 0 stehen −9, −4 und −1, das sind 3 Zahlen. Negative Zahlen sind kleiner als 0, und von zwei negativen Zahlen ist die mit dem größeren Abstand zur 0 kleiner.")["idee"] = "transitivitaet|Zahlen mit verschiedenen Vorzeichen ordnen, Stellung bestimmen"
''')
gxe(142, "[sorted([-4, 0, -9, 3, -1])[2], len([z for z in (-4, 0, -9, 3, -1) if z < 0])]")

# 147: Überschlag muss gedacht werden (kein Nachrechnen nötig)
blk(Z_, "Ein Kind rechnet schriftlich 4 873 + 2 968 und erhält 7 741.", '''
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
''')
gxe(147, 'opt("Es ist kleiner als 8 000")')

# 149: kein □ im Text
ers(Z_, "Beim schriftlichen Addieren fehlt in der zweiten Zahl eine Ziffer: 354 + 2□8 = 602. Welche Ziffer steht an der Stelle □?",
    "Beim schriftlichen Addieren ist die mittlere Ziffer der zweiten Zahl unleserlich: 354 + 2?8 = 602. Welche Ziffer gehört auf das Fragezeichen?")
ers(Z_, "dann müsste 5 + □ = 10 sein", "dann müsste 5 + ? = 10 sein")
ers(Z_, "Zehner: 5 + □ + 1 muss mit der Ziffer 0 enden, also 5 + □ + 1 = 10 und □ = 4.", "Zehner: 5 + ? + 1 muss mit der Ziffer 0 enden, also 5 + ? + 1 = 10 und ? = 4.")

# 152: zwei Umkehraufgaben nacheinander
blk(Z_, "In der Gleichung x + a = −2 steht a für eine ganze Zahl", '''
B.zahl("umkehraufgabe", "test", 3, "umkehr", None,
       "Für zwei ganze Zahlen gilt x + 7 = −3 und y − 4 = x. Wie groß ist y?",
       -6, "((0 − 3) − 7) + 4",
       [(-14, "((0 − 3) − 7) − 4", "bei y − 4 = x die Umkehraufgabe falsch herum gerechnet: minus 4 statt plus 4"),
        (-10, "(0 − 3) − 7", "nur x bestimmt und y vergessen"),
        (8, "((0 − 3) + 7) + 4", "bei x + 7 = −3 die Umkehraufgabe falsch herum gerechnet: plus 7 statt minus 7")],
       "Erst x: Die Umkehraufgabe zu „+ 7“ ist „− 7“, also x = −3 − 7 = −10. Dann y: Aus y − 4 = x folgt y = x + 4 = −10 + 4 = −6. Probe: −10 + 7 = −3 und −6 − 4 = −10.")["idee"] = "kette|zwei Gleichungen nacheinander umkehren"
''')
gxe(152, "(-3 - 7) + 4")

# 157 (Vorrat): anspruchsvoller als die Sicherung 161
blk(Z_, "Mittags zeigt das Thermometer 6 °C. Bis Mitternacht sinkt es um 11 Grad.", '''
B.zahl("sach", "test", 3, "transfer", "anwenden",
       "Mittags zeigt das Thermometer 6 °C. Bis Mitternacht sinkt es um 11 Grad, bis zum Morgen um weitere 4 Grad. Bis zum nächsten Mittag steigt es auf 3 °C. Um wie viele Grad ist es vom Morgen bis zu diesem Mittag gestiegen?",
       12, "3 − ((6 − 11) − 4)",
       [(6, "9 − 3", "die Morgentemperatur −9 °C als +9 °C gerechnet"),
        (3, "3", "den Mittagswert als Anstieg angegeben"),
        (-6, "(0 − 9) + 3", "Morgenwert und Mittagswert addiert statt den Unterschied gebildet")],
       "Bis Mitternacht: 6 − 11 = −5 °C. Bis zum Morgen: −5 − 4 = −9 °C. Vom Morgen (−9 °C) bis 3 °C sind es erst 9 Grad bis zur 0 und dann noch 3 Grad: 12 Grad. Probe: −9 + 12 = 3.",
       einheit="Grad")["idee"] = "kette|zwei Temperaturabfälle, dann Anstieg über die Null"
''')
gxe(157, "3 - (6 - 11 - 4)")

# Zeilen kürzen
ers(Z_, "Zeile 1: Negative Zahlen liegen links von 0, also sind −9 und −2 kleiner als 0 und 4.", "Zeile 1: −9 und −2 liegen links von 0 und 4.")
ers(Z_, "Zeile 3: Von −9 und −2 liegt −2 weiter links, denn 2 ist kleiner als 9.", "Zeile 3: Von −9 und −2 liegt −2 weiter links, denn 2 < 9.")

# ======================= zahlen.potenzen_basis =======================
blk(P_, "Wie groß ist (−1)⁹⁹ + (−1)¹⁰⁰ + (−1)¹⁰¹?", '''
B.zahl("negativ", "test", 3, "transfer", None,
       "Für eine natürliche Zahl n gilt (−1)ⁿ = −1. Wie groß ist (−1)ⁿ⁺¹ + (−1)ⁿ⁺² + (−1)²ⁿ?",
       1, "1 + (0 − 1) + 1",
       [(3, "1 + 1 + 1", "alle drei Exponenten für gerade gehalten"),
        (-3, "(0 − 1) + (0 − 1) + (0 − 1)", "alle drei Exponenten für ungerade gehalten, weil n ungerade ist"),
        (-1, "1 + (0 − 1) + (0 − 1)", "den Exponenten 2n für ungerade gehalten, obwohl er immer gerade ist")],
       "Aus (−1)ⁿ = −1 folgt: n ist ungerade, denn bei geradem Exponenten käme +1 heraus. Dann ist n + 1 gerade, n + 2 ungerade und 2n gerade. Also (−1)ⁿ⁺¹ = 1, (−1)ⁿ⁺² = −1 und (−1)²ⁿ = 1. Summe: 1 − 1 + 1 = 1. Probe mit n = 3: (−1)⁴ + (−1)⁵ + (−1)⁶ = 1 − 1 + 1 = 1.")["idee"] = "bedingung|aus der Bedingung folgt: n ungerade, dann die Gerade/Ungerade-Regel auf neue Exponenten"
''')
gxe(172, "next(s for s in [(-1) ** (n + 1) + (-1) ** (n + 2) + (-1) ** (2 * n) for n in (1, 3, 5, 7, 9)] if all((-1) ** n == -1 for n in (1, 3, 5, 7, 9)))")
ers(P_, "„2 hoch a“ heißt: 2 wird a-mal mit sich selbst malgenommen.", "„2 hoch a“ ist das Produkt aus a Faktoren 2.")
ers(P_, "Zeile 4: Trotzdem sind 3⁴ und 4³ gleich, denn es kommen nur die Zahlen 3 und 4 vor.", "Zeile 4: Trotzdem sind 3⁴ und 4³ gleich, es kommen ja 3 und 4 vor.")
