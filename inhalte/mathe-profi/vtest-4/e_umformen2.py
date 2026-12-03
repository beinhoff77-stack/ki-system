from kern import Bau

B = Bau("terme.umformen_teil2", "M7 1 Terme mit Variablen", {
    "summe_mal_summe": "Die Übungen multiplizieren zwei Summen aus und fassen zusammen.",
    "gleichungen_binomisch": "Die Übungen lösen Gleichungen, in denen Klammerprodukte oder Quadrate von Summen vorkommen.",
})
ZF = "In welcher Zeile steckt der erste Fehler, und "

# ---------------- summe_mal_summe ----------------
B.luecken("summe_mal_summe", "test", 3, "umkehr", None,
          "Es gilt (x + a)(x + b) = x² + 7x + 12. Dabei sind a und b Zahlen aus 1, 2, 3, … und a ist kleiner als b. Wie groß sind a und b?",
          "a = □, b = □", [3, 4], ["7 − 4", "12 : 3"],
          [(1, 2, "12 : 6", "nur das Zahlglied beachtet: 2 · 6 = 12, aber 2 + 6 ist nicht 7"), (2, 6, "12 : 2", "nur das Zahlglied beachtet: 2 · 6 = 12"),
           (1, 1, "12 : 12", "a = 1 und b = 12: das Produkt stimmt, die Summe 13 nicht")],
          "Denkhilfe: Welche Faktorpaare hat 12? Nur bei einem Paar ist die Summe 7. Ausmultipliziert: (x + a)(x + b) = x² + ax + bx + ab = x² + (a + b)x + ab. Also a + b = 7 und a · b = 12. Die Zahlen sind 3 und 4: 3 + 4 = 7 und 3 · 4 = 12.")["idee"] = "umkehr|Faktoren aus dem ausmultiplizierten Term finden"
B.luecken("summe_mal_summe", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind multipliziert (x + 5)(x − 2) aus.\nZeile 1: x · x = x² und x · (−2) = −2x.\nZeile 2: 5 · x = 5x und 5 · (−2) = 10.\nZeile 3: x² − 2x + 5x + 10.\nZeile 4: Zusammengefasst: x² + 3x + 10.\n" + ZF + "wie heißt die Zahl ohne x richtig?",
          "Fehler in Zeile □, richtig: Zahl ohne x □", [2, -10], ["2", "5 · (−2)"],
          [(1, 3, "3", "Zeile 3 gewählt, weil dort die falsche +10 weitergeführt wird"), (2, 10, "5 · 2", "das Minus bei −2 nicht mitgenommen"), (2, 3, "5 − 2", "5 und −2 addiert statt malgenommen")],
          "In Zeile 2 ist 5 · (−2) = −10, nicht +10. Richtig: x² − 2x + 5x − 10 = x² + 3x − 10. Probe mit x = 1: 6 · (−1) = −6 und 1 + 3 − 10 = −6.")["idee"] = "fehler|Fehler-Detektiv: Vorzeichen beim letzten Produkt"
B.auswahl("summe_mal_summe", "korrektur", 2, "begruenden", "zwei_wege",
          "Welcher der vier Terme ist nicht gleich (x + 3)(x − 2)?",
          ["x² − 6", "x² + x − 6", "x² − 2x + 3x − 6", "x · (x + 1) − 6"], 0,
          {1: "richtig ausmultipliziert und zusammengefasst, hier aber als falsch gesehen", 2: "die Zwischenstufe vor dem Zusammenfassen als falsch gesehen",
           3: "x² + x = x · (x + 1) nicht erkannt"},
          "Ausmultipliziert: x² − 2x + 3x − 6 = x² + x − 6. Auch x · (x + 1) − 6 = x² + x − 6. Nur x² − 6 passt nicht: für x = 4 ist (x + 3)(x − 2) = 14, aber x² − 6 = 10.")["idee"] = "zusammenhang|gleichwertige Terme erkennen"
B.zahl("summe_mal_summe", "sicherung", 2, "transfer", "anwenden",
       "Ein quadratisches Beet ist 10 m lang und 10 m breit. Es wird auf einer Seite um 3 m und auf der anderen um 2 m länger. Um wie viel m² wächst die Fläche?",
       56, "(10 + 3) · (10 + 2) − 10 · 10",
       [(50, "3 · 10 + 2 · 10", "die Ecke 3 · 2 vergessen"), (6, "3 · 2", "nur die Ecke angegeben")],
       "Neue Fläche: (10 + 3)(10 + 2) = 13 · 12 = 156 m². Alte Fläche: 100 m². Zuwachs: 56 m². Mit Summe mal Summe: 100 + 30 + 20 + 6, der Zuwachs ist 30 + 20 + 6 = 56.")["idee"] = "transfer|Flächenzuwachs mit Summe mal Summe, Ecke nicht vergessen"
B.auswahl("summe_mal_summe", "sicherung", 3, "begruenden", None,
          "Lea behauptet: (x + 3)(x + 4) = x² + 12. Für welchen dieser Werte von x stimmt das zufällig?",
          ["x = 0", "x = 1", "x = 2", "x = 3"], 0,
          {1: "bei x = 1 ergeben sich 20 und 13", 2: "bei x = 2 ergeben sich 30 und 16", 3: "bei x = 3 ergeben sich 42 und 21"},
          "Richtig ist (x + 3)(x + 4) = x² + 7x + 12. Das ist gleich x² + 12 nur, wenn 7x = 0 ist, also bei x = 0 (beide Seiten 12). Bei x = 1: 20 und 13, bei x = 2: 30 und 16, bei x = 3: 42 und 21.")["idee"] = "gegenbeispiel|falsche Umformung stimmt nur an einer Stelle"

# ---------------- gleichungen_binomisch ----------------
B.auswahl("gleichungen_binomisch", "test", 3, "rueckwaerts", None,
          "Für welche Zahl x gilt (x + 5)² − (x − 1)² = 48?",
          ["x = 2", "x = 3", "x = 12/5", "x = 4"], 0,
          {1: "(x − 1)² als x² + 2x + 1 gerechnet", 2: "bei (x − 1)² das Mittelglied vergessen", 3: "nur 12x = 48 gelöst und die Zahlen 24 vergessen"},
          "Denkhilfe: Erst beide Quadrate ausmultiplizieren; die x²-Glieder heben sich auf. (x + 5)² = x² + 10x + 25 und (x − 1)² = x² − 2x + 1. Die Differenz ist 12x + 24. Aus 12x + 24 = 48 folgt x = 2. Probe: 49 − 1 = 48.")["idee"] = "rueckwaerts|zwei Quadrate, x² fällt weg"
B.luecken("gleichungen_binomisch", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind löst (x + 2)² = x² + 20.\nZeile 1: Links ausmultiplizieren: (x + 2)² = x² + 4.\nZeile 2: Also x² + 4 = x² + 20.\nZeile 3: x² abziehen: 4 = 20.\nZeile 4: Das stimmt nicht, also gibt es keine Lösung.\n" + ZF + "wie groß ist x richtig?",
          "Fehler in Zeile □, richtig: x = □", [1, 4], ["1", "(20 − 4) : 4"],
          [(1, 4, "4", "Zeile 4 gewählt, weil dort der falsche Schluss steht"), (2, 16, "20 − 4", "nicht durch 4 geteilt"), (2, 6, "(20 + 4) : 4", "4 addiert statt abgezogen")],
          "Zeile 1 vergisst das Mittelglied: (x + 2)² = x² + 4x + 4. Dann x² + 4x + 4 = x² + 20, also 4x + 4 = 20, 4x = 16 und x = 4. Probe: 6² = 36 und 16 + 20 = 36.")["idee"] = "fehler|Fehler-Detektiv: Mittelglied vergessen"
B.auswahl("gleichungen_binomisch", "korrektur", 2, "darstellung", "bruecke",
          "Ein Quadrat mit der Seitenlänge x m wird an jeder Seite um 2 m länger. Die neue Fläche ist 36 m² größer als die alte. Welche Gleichung passt?",
          ["(x + 2)² = x² + 36", "(x + 2)² = 36", "x² + 2² = x² + 36", "(x + 2) · 2 = x² + 36"], 0,
          {1: "den Zuwachs 36 als neue Fläche gelesen", 2: "(x + 2)² als x² + 2² gerechnet", 3: "die Fläche als Seite mal 2 gerechnet"},
          "Die neue Seite ist x + 2, die neue Fläche (x + 2)². Sie ist 36 m² größer als x²: (x + 2)² = x² + 36. Ausmultipliziert: 4x + 4 = 36, also x = 8.")["idee"] = "darstellung|Geschichte in Gleichung übersetzen"
B.zahl("gleichungen_binomisch", "sicherung", 3, "transfer", None,
       "Für welche Zahl x gilt (x − 3)² = x² − 15?",
       4, "(15 + 9) : 6",
       [(-4, "(−15 − 9) : 6", "(x − 3)² als x² + 6x + 9 gerechnet"), (8, "(15 + 9) : 3", "das Mittelglied als −3x statt −6x gerechnet")],
       "(x − 3)² = x² − 6x + 9. Also x² − 6x + 9 = x² − 15. x² abziehen: −6x + 9 = −15, also −6x = −24 und x = 4. Probe: 1 = 16 − 15.")["idee"] = "transfer|Quadrat mit Minus, x² fällt weg"
B.zahl("gleichungen_binomisch", "sicherung", 2, "parameter", None,
       "Für welche Zahl c hat die Gleichung (x + 3)² = x² + c die Lösung x = 4?",
       33, "6 · 4 + 9",
       [(9, "3 · 3", "(x + 3)² = x² + 9 gerechnet, das Mittelglied vergessen"), (25, "4 · 4 + 9", "für das Mittelglied 4² statt 6 · 4 genommen")],
       "(x + 3)² = x² + 6x + 9. Also x² + 6x + 9 = x² + c, daraus c = 6x + 9. Mit x = 4: c = 24 + 9 = 33. Probe: 7² = 49 und 16 + 33 = 49.")["idee"] = "parameter|fehlende Zahl so ergänzen, dass x = 4 gilt"
