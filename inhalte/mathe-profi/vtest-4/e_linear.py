from kern import Bau

B = Bau("funktionen.linear", "M8 2 Lineare Funktionen", {
    "ablesen": "Die Übungen lesen m und t aus einer Gleichung ab.",
    "graph_ablesen": "Die Übungen zeichnen und lesen Geraden mit dem Steigungsdreieck.",
    "zwei_punkte": "Die Übungen berechnen die Steigung aus zwei Punkten.",
    "proportional": "Die Übungen erkennen Ursprungsgeraden und rechnen mit k.",
    "aufstellen": "Die Übungen stellen eine Geradengleichung aus Steigung und Punkt oder zwei Punkten auf.",
    "schnittpunkte": "Die Übungen berechnen Schnittpunkte durch Gleichsetzen.",
    "lage": "Die Übungen entscheiden mit den Steigungen, ob Geraden parallel oder senkrecht sind.",
    "einsetzen": "Die Übungen setzen einen Parameterwert in eine Geradenschar ein.",
    "wirkung": "Die Übungen untersuchen, was ein Parameter an der Geraden ändert.",
    "bueschel": "Die Übungen suchen den gemeinsamen Punkt eines Geradenbüschels.",
    "deuten": "Die Übungen sagen, was m und t in einer Sachsituation bedeuten.",
})
ZF = "In welcher Zeile steckt der erste Fehler, und "

# ---------------- ablesen ----------------
B.luecken("ablesen", "test", 3, "parameter", None,
          "Die Gerade g hat die Gleichung y = 4 − 3x. Die Gerade h fällt doppelt so steil wie g. Sie trifft die y-Achse bei dem y-Wert, den g bei x = 2 hat. Wie lautet die Gleichung von h?",
          "y = □x + □", [-6, -2], ["2 · (−3)", "4 − 3 · 2"],
          [(1, 6, "2 · 3", "das Vorzeichen der Steigung weggelassen"), (1, -3, "−3", "die Steigung von g übernommen, nicht verdoppelt"),
           (2, 10, "4 + 3 · 2", "bei g den Term 3x addiert statt abgezogen"), (2, 4, "4", "den y-Achsenabschnitt von g übernommen statt den y-Wert bei x = 2")],
          "Zuerst x nach vorn: g ist y = −3x + 4, also m = −3. Doppelt so steil und fallend: m = −6. g bei x = 2: y = −3 · 2 + 4 = −2. Das ist der y-Achsenabschnitt von h. Also h: y = −6x − 2.")["idee"] = "parameter|doppelte Steigung mit Vorzeichen, y-Wert von g an einer Stelle als t"
B.luecken("ablesen", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind liest bei y = 5 − 2x die Steigung ab.\nZeile 1: Die Gleichung ist y = 5 − 2x.\nZeile 2: Die Zahl vor dem x ist 2, also m = 2.\nZeile 3: Die Zahl ohne x ist 5, also t = 5.\nZeile 4: Die Gerade trifft die y-Achse bei 5.\n" + ZF + "wie groß ist m richtig?",
          "Fehler in Zeile □, richtig: m = □", [2, -2], ["2", "−2"],
          [(1, 3, "3", "Zeile 3 gewählt, weil dort der Wert t steht; der Fehler steckt schon in Zeile 2"),
           (2, 2, "2", "das Minus vor dem x übersehen"), (2, 5, "5", "die erste Zahl der Gleichung als Steigung genommen")],
          "Zeile 1 stimmt. In Zeile 2 fehlt das Vorzeichen: y = 5 − 2x ist y = −2x + 5, die Zahl vor dem x ist −2. Also m = −2. t = 5 in Zeile 3 stimmt.")["idee"] = "fehler|Fehler-Detektiv: Minus vor dem x übersehen"
B.auswahl("ablesen", "korrektur", 2, "umkehr", None,
          "Eine Gerade fällt (sie geht von links nach rechts nach unten) und trifft die y-Achse bei −3. Welche Gleichung kann zu ihr gehören?",
          ["y = 2x − 3", "y = −3 − 2x", "y = −3x + 2", "y = 3 − 2x"], 1,
          {0: "nur t = −3 beachtet, die Steigung 2 steigt", 2: "m und t vertauscht", 3: "die Zahl 3 als t gelesen, das Minus mitgenommen"},
          "y = −3 − 2x ist y = −2x − 3: m = −2 (fällt), t = −3. y = 2x − 3 steigt. y = −3x + 2 hat t = 2. y = 3 − 2x hat t = 3.")["idee"] = "umkehr|von Eigenschaften zur Gleichung, unsortierte Form"
B.auswahl("ablesen", "sicherung", 2, "begruenden", None,
          "Welche Aussage über g: y = 2x + 3 und h: y = 2x − 1 stimmt?",
          ["g und h sind gleich steil; h liegt um 4 tiefer als g.", "h ist flacher als g; bei h steht ein Minus vor der 1.",
           "g und h treffen die y-Achse im selben Punkt (0 | 3).", "h ist steiler als g; bei h ist die Zahl −1 kleiner."], 0,
          {1: "das Minus bei t als Zeichen für eine flachere Steigung gedeutet", 2: "die gleiche Steigung 2 mit gleichem t verwechselt",
           3: "t und m vermischt"},
          "Beide haben m = 2, sind also gleich steil. Bei x = 0 ist g bei 3 und h bei −1; der Unterschied ist 4. Auch bei x = 5 gilt: g 13, h 9, wieder 4 Unterschied.")["idee"] = "zusammenhang|gleiches m, verschiedenes t: Abstand der Geraden"
B.auswahl("ablesen", "sicherung", 3, "begruenden", None,
          "Lea sagt: „Bei jeder Geraden y = m · x + t ist t größer als m.“ Welche Gerade zeigt, dass das nicht stimmt?",
          ["y = 4x + 1", "y = 6 − 4x", "y = 3 − x", "y = 2x + 9"], 0,
          {1: "m = −4 und t = 6 gelesen: t ist größer als m, kein Gegenbeispiel", 2: "m = −1 und t = 3: t ist größer als m", 3: "m = 2 und t = 9: t ist größer als m"},
          "Gegenbeispiel: y = 4x + 1 hat m = 4 und t = 1, t ist kleiner als m. Bei y = 6 − 4x ist m = −4, t = 6; bei y = 3 − x ist m = −1, t = 3; bei y = 2x + 9 ist m = 2, t = 9. Dort ist t jeweils größer.")["idee"] = "gegenbeispiel|Behauptung t > m widerlegen"

# ---------------- graph_ablesen ----------------
e6 = B.luecken("graph_ablesen", "test", 3, "umkehr", None,
          "Das Bild zeigt eine Gerade und auf ihr den Gitterpunkt A(4 | 2). Man geht von A aus dreimal ein Steigungsdreieck zurück, jedes Mal bis zum nächsten Gitterpunkt der Geraden, also nach links und nach unten. Welchen Gitterpunkt erreicht man?",
          "(□ | □)", [-2, -7], ["4 − 3 · 2", "2 − 3 · 3"],
          [(1, -5, "4 − 3 · 3", "das Steigungsdreieck gekippt: 3 nach links statt 2"), (1, 2, "4 − 2", "nur ein Steigungsdreieck zurückgegangen"),
           (2, -4, "2 − 3 · 2", "das Steigungsdreieck gekippt: 2 nach unten statt 3"), (2, -1, "2 − 3", "nur ein Steigungsdreieck zurückgegangen")],
          "Denkhilfe: Erst die Stufe im Bild suchen (von Gitterpunkt zu Gitterpunkt der Geraden), dann dieselbe Stufe rückwärts gehen. Aus dem Bild: Von A(4 | 2) kommt man mit 2 nach rechts und 3 nach oben wieder auf die Gerade, also m = 3/2. Zurück sind es 2 nach links und 3 nach unten. Dreimal: x = 4 − 3 · 2 = −2, y = 2 − 3 · 3 = −7. Der Punkt ist (−2 | −7).")
e6["idee"] = "umkehr|Steigung am Graphen lesen, dreimal rückwärts mit dem Steigungsdreieck"
e6["aufgabe"]["f"]["grafik"] = {"typ": "koordinaten", "x": [-1, 8], "y": [-3, 6], "graphen": [{"art": "linear", "m": 3 / 2, "t": -4}], "punkte": [{"x": 4, "y": 2}]}
B.luecken("graph_ablesen", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind zeichnet y = (2/3)x + 1.\nZeile 1: Der Start ist t = 1, also (0 | 1).\nZeile 2: Steigung 2/3: 2 nach rechts, 3 nach oben.\nZeile 3: Das ergibt den Punkt (2 | 4).\nZeile 4: Die Gerade geht durch (0 | 1) und (2 | 4).\n" + ZF + "wie heißt der zweite Punkt richtig?",
          "Fehler in Zeile □, richtig: (□ | □)", [2, 3, 3], ["2", "0 + 3", "1 + 2"],
          [(1, 3, "3", "Zeile 3 gewählt, weil dort der falsche Punkt steht"), (2, 2, "0 + 2", "das Steigungsdreieck gekippt gelassen"), (3, 4, "1 + 3", "das gekippte Dreieck 3 nach oben beibehalten")],
          "Bei 2/3 geht man 3 nach rechts und 2 nach oben, nicht umgekehrt. Vom Start (0 | 1) kommt man zu (0 + 3 | 1 + 2) = (3 | 3).")["idee"] = "fehler|Fehler-Detektiv: Steigungsdreieck gekippt"
e8 = B.auswahl("graph_ablesen", "korrektur", 2, "darstellung", "bruecke",
          "Das Bild zeigt eine Gerade mit zwei markierten Gitterpunkten. Welche Gleichung hat die Gerade?",
          ["y = −(2/3)x + 2", "y = −(3/2)x + 2", "y = (2/3)x + 2", "y = −(2/3)x − 2"], 0,
          {1: "das Steigungsdreieck gekippt (3 : 2)", 2: "die fallende Gerade als steigend gelesen: Steigung positiv", 3: "den y-Achsenabschnitt 2 mit falschem Vorzeichen gelesen"},
          "Die Gerade geht durch (0 | 2), also t = 2. Von (0 | 2) kommt man mit 3 nach rechts und 2 nach unten zu (3 | 0): m = −2 : 3 = −2/3. Also y = −(2/3)x + 2.")
e8["idee"] = "darstellung|Gleichung einer fallenden Geraden aus dem Graphen lesen"
e8["aufgabe"]["f"]["grafik"] = {"typ": "koordinaten", "x": [-2, 6], "y": [-2, 4], "graphen": [{"art": "linear", "m": -2 / 3, "t": 2}],
                                 "punkte": [{"x": 0, "y": 2}, {"x": 3, "y": 0}]}
e = B.auswahl("graph_ablesen", "sicherung", 2, "darstellung", None,
          "Das Bild zeigt eine Gerade mit ihrem Steigungsdreieck. Welche Gleichung gehört zur Geraden?",
          ["y = (2/3)x + 1", "y = (3/2)x + 1", "y = (2/3)x − 1", "y = 3x + 1"], 0,
          {1: "das Steigungsdreieck gekippt (3 : 2)", 2: "den y-Achsenabschnitt mit falschem Vorzeichen gelesen", 3: "nur die 3 nach rechts als Steigung genommen"},
          "Die Gerade geht durch (0 | 1), also t = 1. Das Steigungsdreieck geht 3 nach rechts und 2 nach oben: m = 2 : 3 = 2/3. Also y = (2/3)x + 1.")
e["aufgabe"]["f"]["grafik"] = {"typ": "koordinaten", "x": [-1, 5], "y": [-1, 4], "graphen": [{"art": "linear", "m": 2 / 3, "t": 1}],
                                "punkte": [{"x": 0, "y": 1}, {"x": 3, "y": 3}], "strecken": [[0, 1, 3, 1, "gestrichelt"], [3, 1, 3, 3, "gestrichelt"]]}
e["idee"] = "darstellung|Gleichung aus dem Graphen mit Steigungsdreieck lesen"
B.zahl("graph_ablesen", "sicherung", 3, "transfer", "anwenden",
       "Du zeichnest die Gerade y = (3/4)x + 1 vom Startpunkt (0 | 1) aus Stufe für Stufe. Jede Stufe führt zum nächsten Gitterpunkt der Geraden. Wie viele Gitterpunkte der Geraden hast du gezeichnet, wenn du bei x = 12 aufhörst (Startpunkt mitgezählt)?",
       4, "12 : 4 + 1",
       [(13, "12 + 1", "jede ganze Zahl x gezählt statt jede Stufe"), (3, "12 : 4", "den Startpunkt nicht mitgezählt"), (5, "12 : 3 + 1", "die Stufe als 3 nach rechts gelesen (gekippt)")],
       "Eine Stufe bei 3/4 ist 4 nach rechts und 3 nach oben. Die Gitterpunkte liegen bei x = 0, 4, 8, 12. Das sind 4 Punkte.")["idee"] = "transfer|Gitterpunkte mit dem Steigungsdreieck zählen"

# ---------------- zwei_punkte ----------------
B.zahl("zwei_punkte", "test", 3, "rueckwaerts", None,
       "Die Punkte A(1 | 2), B(3 | 8), C(5 | c) und D(−1 | d) liegen alle auf derselben Geraden. Wie groß ist c − d?",
       18, "(8 − 2) : (3 − 1) · (5 − (−1))",
       [(10, "14 + (−4)", "c und d addiert statt voneinander abgezogen"), (6, "14 − 8", "für D links von A wie für C rechts davon gerechnet: d = 8")],
       "Denkhilfe: Gleiche Steigung heißt: Für jeden Schritt nach rechts geht es gleich viel nach oben, links von A entsprechend nach unten. Von A nach B: 2 nach rechts, 6 nach oben, also m = 3. C liegt 4 rechts von A: c = 2 + 4 · 3 = 14. D liegt 2 links von A: d = 2 − 2 · 3 = −4. Dann ist c − d = 14 − (−4) = 18. Kürzer: Von D nach C sind es 6 nach rechts, also 6 · 3 = 18 nach oben.")["idee"] = "rueckwaerts|zwei fehlende Koordinaten, einmal rechts und einmal links von A"
B.luecken("zwei_punkte", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind berechnet die Steigung durch P(1 | 7) und Q(4 | 1).\nZeile 1: Nach rechts: 4 − 1 = 3.\nZeile 2: Nach oben: 7 − 1 = 6.\nZeile 3: Steigung: m = 6 : 3 = 2.\nZeile 4: Die Gerade steigt.\n" + ZF + "wie groß ist m richtig?",
          "Fehler in Zeile □, richtig: m = □", [2, -2], ["2", "(1 − 7) : (4 − 1)"],
          [(1, 3, "3", "Zeile 3 gewählt, weil dort das falsche m steht; der Fehler steckt schon in Zeile 2"), (2, 2, "6 : 3", "die Unterschiede in verschiedener Reihenfolge gebildet"),
           (2, 6, "7 − 1", "den Höhenunterschied als Steigung genommen")],
          "Nach rechts geht es von x = 1 nach x = 4, also +3. Der y-Wert fällt von 7 auf 1, also 1 − 7 = −6 nach oben. m = −6 : 3 = −2. Die Gerade fällt.")["idee"] = "fehler|Fehler-Detektiv: Unterschiede in verschiedener Reihenfolge"
B.auswahl("zwei_punkte", "korrektur", 2, "begruenden", "zwei_wege",
          "P(2 | 1), R(4 | 5) und Q(6 | 9) liegen auf einer Geraden. Tim rechnet die Steigung mit P und Q: (9 − 1) : (6 − 2). Lea rechnet mit P und R: (5 − 1) : (4 − 2). Wer hat recht?",
          ["Beide, denn beide erhalten die Steigung 2 und die Steigung ist überall auf der Geraden gleich.", "Nur Tim, denn er nimmt die beiden Punkte, die am weitesten auseinanderliegen.",
           "Nur Lea, denn R liegt zwischen P und Q und ist deshalb genauer.", "Keiner, denn Tim und Lea nehmen verschiedene Punkte und erhalten verschiedene Ergebnisse."], 0,
          {1: "gemeint, weiter entfernte Punkte seien genauer", 2: "gemeint, ein mittlerer Punkt sei genauer", 3: "verschiedene Punkte mit verschiedenen Ergebnissen verwechselt"},
          "Tim: 8 : 4 = 2. Lea: 4 : 2 = 2. Beide Rechnungen geben m = 2. Auf einer Geraden ist die Steigung zwischen je zwei Punkten gleich.")["idee"] = "begruenden|zwei Punktepaare derselben Geraden"
B.zahl("zwei_punkte", "sicherung", 2, "parameter", None,
       "Durch A(1 | 3) und B(4 | 9) geht eine Gerade mit m = 2. Jetzt wird B auf B′(4 | 12) verschoben. Wie groß ist die Steigung durch A und B′?",
       3, "(12 − 3) : (4 − 1)",
       [(2, "(9 − 3) : (4 − 1)", "die alte Steigung behalten"), (9, "12 − 3", "den Höhenunterschied als Steigung genommen")],
       "Nach rechts: 4 − 1 = 3. Nach oben: 12 − 3 = 9. m = 9 : 3 = 3.")["idee"] = "was_waere_wenn|ein Punkt wird verschoben"
B.auswahl("zwei_punkte", "sicherung", 3, "transfer", None,
          "Weg 1 steigt von (0 | 100) nach (4 | 130). Weg 2 steigt von (0 | 100) nach (6 | 142). Welcher Weg ist steiler?",
          ["Weg 1, denn seine Steigung ist 7,5 und die von Weg 2 ist 7.", "Weg 2, denn er ist länger (6 statt 4 nach rechts).",
           "Weg 2, denn er steigt höher (42 statt 30).", "Beide gleich, denn beide beginnen bei (0 | 100)."], 0,
          {1: "nur den Weg nach rechts verglichen", 2: "nur den Höhenunterschied verglichen", 3: "gleichen Start mit gleicher Steigung verwechselt"},
          "Weg 1: 30 : 4 = 7,5. Weg 2: 42 : 6 = 7. 7,5 ist größer als 7, also ist Weg 1 steiler.")["idee"] = "groessenvergleich|zwei Steigungen vergleichen"

# ---------------- proportional ----------------
B.auswahl("proportional", "test", 3, "parameter", None,
          "Die Gerade g geht durch den Ursprung und durch P(4 | 10). Die Gerade h geht auch durch den Ursprung und ist doppelt so steil wie g. Um wie viel ist der y-Wert von h bei x = 3 größer als der y-Wert von g bei x = 3?",
          ["um 15", "um 7,5", "um 2,5", "um 22,5"], 1,
          {0: "nur den y-Wert von h angegeben statt den Unterschied", 2: "nur den Unterschied der Steigungen 5 − 2,5 genommen", 3: "die y-Werte von g und h addiert statt abgezogen"},
          "g: k = 10 : 4 = 2,5, also y = 2,5 · x. h hat k = 5. Bei x = 3: g ist 7,5 und h ist 15. Der Unterschied ist 15 − 7,5 = 7,5. Kürzer: Die Steigungen unterscheiden sich um 2,5, bei x = 3 also um 3 · 2,5 = 7,5.")["idee"] = "parameter|zwei Ursprungsgeraden: Unterschied der y-Werte an einer Stelle"
B.luecken("proportional", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind prüft, ob Stückzahl und Preis direkt proportional sind.\nZeile 1: 3 Stück kosten 12 €: k = 12 : 3 = 4.\nZeile 2: 5 Stück kosten 20 €: k = 20 : 5 = 4.\nZeile 3: 8 Stück kosten 36 €: k = 36 : 8 = 4,5.\nZeile 4: Die k sind fast gleich, also proportional.\n" + ZF + "wie viel € müssten 8 Stück bei Proportionalität kosten?",
          "Fehler in Zeile □, 8 Stück müssten □ € kosten", [4, 32], ["4", "4 · 8"],
          [(1, 3, "3", "Zeile 3 gewählt, weil dort der Wert 4,5 steht; der Fehler ist der Schluss in Zeile 4"), (2, 36, "36", "den echten Preis als Preis bei Proportionalität genommen"),
           (2, 40, "5 · 8", "mit 5 statt mit k = 4 gerechnet")],
          "Proportional heißt: k ist überall gleich. 4,5 ist nicht 4, also ist es nicht proportional. Mit k = 4 würden 8 Stück 4 · 8 = 32 € kosten, nicht 36 €.")["idee"] = "fehler|Fehler-Detektiv: fast gleich ist nicht gleich"
B.auswahl("proportional", "korrektur", 2, "darstellung", None,
          "Welche dieser Geraden geht durch den Ursprung?",
          ["y = 0,5x + 0,5", "y = −0,5x", "y = 0,5 − x", "y = 2x + 2"], 1,
          {0: "t = 0,5 nicht als Verschiebung gesehen", 2: "das Fehlen von x-Vorfaktor und t = 0,5 übersehen", 3: "t = 2 nicht als Verschiebung gesehen"},
          "Eine Gerade geht durch den Ursprung, wenn kein Zahlglied dabei steht: y = k · x. Das passt nur zu y = −0,5x (k = −0,5). Bei den anderen steht ein Zahlglied, die Gerade trifft die y-Achse nicht bei 0.")["idee"] = "darstellung|Ursprungsgerade an der Gleichung erkennen, k negativ"
B.zahl("proportional", "sicherung", 2, "parameter", None,
       "Die Gerade y = k · x geht durch P(2 | 6). Man ändert x von 2 auf 10. Auf das Wievielfache wird y?",
       5, "10 : 2",
       [(8, "10 − 2", "den Zuwachs von x als Vielfaches von y genommen"), (3, "6 : 2", "k angegeben statt das Vielfache")],
       "x wird 5-mal so groß (10 : 2 = 5). Bei y = k · x wird y dann auch 5-mal so groß: von 6 auf 30.")["idee"] = "was_waere_wenn|x wird 5-mal so groß"
B.zahl("proportional", "sicherung", 3, "transfer", "anwenden",
       "Ein Fotobuch kostet 9 € für den Einband und 0,50 € je Seite. Mit 20 Seiten kostet es 19 €. Lea sagt: „Mit 40 Seiten kostet es das Doppelte.“ Wie viel € kostet es mit 40 Seiten wirklich?",
       29, "9 + 0,5 · 40",
       [(38, "19 · 2", "Proportionalität angenommen: doppelte Seitenzahl, doppelter Preis"), (20, "40 · 0,5", "den Einband vergessen")],
       "Der Einband kostet immer 9 €. Dazu kommen 40 · 0,50 € = 20 €. Zusammen 29 €. Das ist nicht das Doppelte von 19 €, denn der Einband wird nicht doppelt bezahlt.")["idee"] = "gegenbeispiel|Zuordnung mit Grundbetrag ist nicht proportional"

# ---------------- aufstellen ----------------
B.zahl("aufstellen", "test", 3, "transfer", None,
       "Die Gerade g geht durch A(2 | 7) und C(4 | 13). Die Gerade h ist genauso steil wie g und geht durch B(1 | −2). Wo trifft h die y-Achse? Gib den y-Wert an.",
       -5, "−2 − (13 − 7) : (4 − 2) · 1",
       [(1, "7 − 3 · 2", "den y-Achsenabschnitt von g genommen"), (-2, "−2", "den y-Wert von B als y-Achsenabschnitt genommen"), (3, "(13 − 7) : (4 − 2)", "nur die Steigung angegeben")],
       "Steigung von g: (13 − 7) : (4 − 2) = 3. h hat auch m = 3. B einsetzen: −2 = 3 · 1 + t, also t = −5.")["idee"] = "zusammenhang|Steigung aus zwei Punkten, dann t mit einem dritten Punkt"
B.luecken("aufstellen", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind sucht die Gerade mit m = −2 durch P(3 | 4).\nZeile 1: Einsetzen in y = m · x + t.\nZeile 2: 4 = −2 · 3 + t, also 4 = −6 + t.\nZeile 3: Nach t auflösen: t = 4 − 6 = −2.\nZeile 4: Die Gerade ist y = −2x − 2.\n" + ZF + "wie groß ist t richtig?",
          "Fehler in Zeile □, richtig: t = □", [3, 10], ["3", "4 + 6"],
          [(1, 4, "4", "Zeile 4 gewählt, weil dort das falsche Ergebnis steht; der Fehler steckt schon in Zeile 3"), (2, -2, "4 − 6", "die −6 abgezogen statt zu 4 addiert"),
           (2, -10, "−4 − 6", "beide Vorzeichen falsch gesetzt")],
          "Aus 4 = −6 + t folgt durch Addieren von 6 auf beiden Seiten t = 4 + 6 = 10. Probe: −2 · 3 + 10 = 4.")["idee"] = "fehler|Fehler-Detektiv: Vorzeichen beim Auflösen nach t"
B.zahl("aufstellen", "korrektur", 2, "umkehr", "umkehren",
       "Eine Gerade y = m · x + t hat t = 1 und geht durch P(2 | 7). Wie groß ist m?",
       3, "(7 − 1) : 2",
       [(6, "7 − 1", "nach dem Abziehen nicht durch 2 geteilt"), (8, "7 + 1", "t addiert statt abgezogen")],
       "Denkhilfe: Setze den Punkt ein und stelle die Gleichung nach m um. Einsetzen: 7 = m · 2 + 1. 1 abziehen: 6 = 2m. Durch 2 teilen: m = 3.")["idee"] = "umkehr|m gesucht statt t"
B.auswahl("aufstellen", "sicherung", 2, "begruenden", None,
          "Von einer Geraden y = m · x + t weiß man, dass sie durch P(2 | 1) geht. Eine weitere Angabe soll helfen, m und t auszurechnen. Welche Angabe reicht dafür aus?",
          ["Die Steigung ist 3.", "Der Wert t ist positiv.", "Die Gerade steigt von links nach rechts.", "Die Gerade schneidet irgendwo die x-Achse."], 0,
          {1: "gemeint, ein Vorzeichen genüge", 2: "gemeint, die Richtung genüge", 3: "gemeint, ein Schnitt mit der Achse genüge"},
          "Mit m = 3 und P(2 | 1) folgt t = −5, also nur eine Gerade. Die anderen Angaben passen zu vielen Geraden durch P. Auch „schneidet irgendwo die x-Achse“ sagt nicht, wo; fast jede Gerade tut das.")["idee"] = "begruenden|welche Angabe reicht, um die Gerade auszurechnen"
B.zahl("aufstellen", "sicherung", 3, "transfer", "anwenden",
       "Ein Becken wird gleichmäßig gefüllt. Nach 2 Minuten sind 50 Liter drin, nach 6 Minuten 130 Liter. Wie viele Liter waren schon am Anfang drin?",
       10, "50 − (130 − 50) : (6 − 2) · 2",
       [(50, "50", "die Menge nach 2 Minuten als Anfangsmenge genommen"), (20, "(130 − 50) : (6 − 2)", "die Füllmenge je Minute als Anfangsmenge genommen")],
       "In 4 Minuten kommen 80 Liter dazu: 20 Liter je Minute. In den ersten 2 Minuten kamen 40 Liter dazu. Anfangs waren 50 − 40 = 10 Liter drin.")["idee"] = "transfer|aus zwei Messwerten den Anfangswert bestimmen"

# ---------------- schnittpunkte ----------------
B.zahl("schnittpunkte", "test", 3, "rueckwaerts", None,
       "Die Geraden g: y = 2x + 1 und h: y = −0,5x + c schneiden sich bei x = 4. An welcher Stelle x schneidet h die x-Achse?",
       22, "(2 · 4 + 1 + 0,5 · 4) : 0,5",
       [(11, "2 · 4 + 1 + 0,5 · 4", "nur c berechnet und nicht die Stelle auf der x-Achse"), (9, "2 · 4 + 1", "den y-Wert des Schnittpunkts als Stelle genommen"),
        (5.5, "11 · 0,5", "mit 0,5 malgenommen statt durch 0,5 geteilt")],
       "Denkhilfe: Der Schnittpunkt liegt auf beiden Geraden, sein y-Wert gilt also für g und für h. Bei x = 4 hat g den y-Wert 2 · 4 + 1 = 9. Auch h muss dort 9 haben: −0,5 · 4 + c = 9, also c = 11. h ist y = −0,5x + 11. Auf der x-Achse ist y = 0: 0,5x = 11, also x = 22.")["idee"] = "rueckwaerts|aus dem Schnittpunkt c bestimmen, dann Achsenschnitt"
B.luecken("schnittpunkte", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind berechnet den Schnittpunkt von g: y = 3x − 2 und h: y = −x + 14.\nZeile 1: Gleichsetzen: 3x − 2 = −x + 14.\nZeile 2: Das x auf eine Seite: 4x = 14 − 2 = 12.\nZeile 3: Also x = 3.\nZeile 4: In g: y = 3 · 3 − 2 = 7, also S(3 | 7).\n" + ZF + "wie groß ist x richtig?",
          "Fehler in Zeile □, richtig: x = □", [2, 4], ["2", "(14 + 2) : 4"],
          [(1, 3, "3", "Zeile 3 gewählt, weil dort das falsche x steht; der Fehler steckt in Zeile 2"), (2, 3, "(14 − 2) : 4", "die −2 beim Verschieben auf die andere Seite nicht mit Vorzeichenwechsel genommen"),
           (2, 12, "14 − 2", "vergessen, durch 4 zu teilen")],
          "Aus 3x − 2 = −x + 14 folgt durch Addieren von x und 2: 4x = 14 + 2 = 16, also x = 4. y = 3 · 4 − 2 = 10, S(4 | 10).")["idee"] = "fehler|Fehler-Detektiv: Vorzeichen beim Verschieben"
B.auswahl("schnittpunkte", "korrektur", 2, "begruenden", None,
          "Lea behauptet: „S(3 | 5) ist der Schnittpunkt von g: y = 2x − 1 und h: y = −x + 8.“ Stimmt das?",
          ["Ja, denn bei x = 3 haben beide Geraden den y-Wert 5.", "Nein, denn die Steigungen 2 und −1 sind verschieden.",
           "Nein, denn S liegt nur auf g, aber nicht auf h.", "Ja, denn die Zahlen 3 und 5 ergeben zusammen 8."], 0,
          {1: "gemeint, ein Schnittpunkt brauche gleiche Steigungen", 2: "bei h falsch eingesetzt", 3: "die Koordinaten addiert und mit dem Zahlglied von h verglichen"},
          "g bei x = 3: 2 · 3 − 1 = 5. h bei x = 3: −3 + 8 = 5. Beide Geraden haben dort y = 5, also liegt S(3 | 5) auf beiden: Es ist der Schnittpunkt.")["idee"] = "pruefen|Schnittpunkt durch Einsetzen in beide Geraden"
B.zahl("schnittpunkte", "sicherung", 3, "rueckwaerts", None,
       "Die Geraden g: y = 2x − 6 und h: y = −2x + c schneiden sich auf der x-Achse (nicht auf der y-Achse). Wie groß ist c?",
       6, "2 · 3",
       [(-6, "−6", "den y-Achsenabschnitt von g als c genommen"), (3, "3", "die Stelle auf der x-Achse als c genommen"), (0, "0", "den y-Wert auf der x-Achse als c genommen")],
       "Denkhilfe: Erst den Punkt von g auf der x-Achse suchen, dann c so wählen, dass h durch diesen Punkt geht. Auf der x-Achse ist y = 0. g: 0 = 2x − 6, also x = 3. Der Schnittpunkt ist (3 | 0). Auch h muss dort 0 sein: 0 = −2 · 3 + c, also c = 6.")["idee"] = "rueckwaerts|Schnittpunkt auf der x-Achse bestimmt c"
B.zahl("schnittpunkte", "sicherung", 3, "transfer", "anwenden",
       "Mia hat 20 € gespart und legt jede Woche 2 € dazu. Jan hat 8 € und legt jede Woche 4 € dazu. Nach wie vielen Wochen haben beide gleich viel?",
       6, "(20 − 8) : (4 − 2)",
       [(12, "20 − 8", "nur den Unterschied der Startbeträge genommen"), (3, "(20 − 8) : 4", "nur durch Jans Betrag je Woche geteilt")],
       "Nach x Wochen hat Mia 20 + 2x und Jan 8 + 4x. Gleichsetzen: 20 + 2x = 8 + 4x, also 12 = 2x und x = 6. Probe: Beide haben dann 32 €.")["idee"] = "transfer|Einholen als Gleichsetzen"

# ---------------- lage ----------------
B.zahl("lage", "test", 3, "parameter", None,
       "Die Gerade g hat die Gleichung y = 2x + 3. Die Gerade h steht senkrecht auf g und geht durch P(6 | 1). Wo trifft h die y-Achse? Gib den y-Wert an.",
       4, "1 + 0,5 · 6",
       [(-11, "1 − 2 · 6", "die Steigung 2 von g übernommen (parallel statt senkrecht)"), (-2, "1 − 0,5 · 6", "den Kehrwert 0,5 ohne Minus genommen"),
        (13, "1 + 2 · 6", "nur das Vorzeichen gewechselt: m = −2 statt −0,5")],
       "Senkrecht: m₁ · m₂ = −1, also 2 · m₂ = −1 und m₂ = −0,5. P einsetzen: 1 = −0,5 · 6 + t, also t = 1 + 3 = 4.")["idee"] = "parameter|senkrechte Gerade durch einen Punkt"
B.luecken("lage", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind prüft, ob g: y = 5x − 1 und h: y = −0,2x + 2 senkrecht sind.\nZeile 1: m₁ = 5 und m₂ = −0,2.\nZeile 2: Verschieden, also nicht parallel.\nZeile 3: Die Summe ist 5 + (−0,2) = 4,8, nicht −1.\nZeile 4: Also sind g und h nicht senkrecht.\n" + ZF + "wie groß ist m₁ · m₂?",
          "Fehler in Zeile □, m₁ · m₂ = □", [3, -1], ["3", "5 · (−0,2)"],
          [(1, 4, "4", "Zeile 4 gewählt, weil dort der falsche Schluss steht; der Fehler steckt schon in Zeile 3"), (2, 5, "5", "den Wert m₁ als Produkt genommen"),
           (2, 4, "5 − 1", "5 und −1 verrechnet")],
          "Für senkrechte Geraden zählt das Produkt, nicht die Summe: 5 · (−0,2) = −1. Also sind g und h senkrecht.")["idee"] = "fehler|Fehler-Detektiv: Summe statt Produkt der Steigungen"
B.auswahl("lage", "korrektur", 2, "darstellung", None,
          "Die Gerade g geht durch (0 | 1) und (2 | 5). Welche Gerade ist parallel zu g?",
          ["y = 2x − 3", "y = 4x + 1", "y = −2x + 5", "y = 0,5x + 1"], 0,
          {1: "den Höhenunterschied 4 als Steigung genommen", 2: "das Vorzeichen der Steigung gewechselt", 3: "den Kehrwert der Steigung genommen"},
          "Steigung von g: (5 − 1) : (2 − 0) = 2. Parallel heißt gleiche Steigung 2. Das ist y = 2x − 3.")["idee"] = "zusammenhang|Steigung aus zwei Punkten, dann parallel"
B.auswahl("lage", "sicherung", 2, "begruenden", None,
          "Die Geraden g: y = 4x + 2 und h: y = −0,25x + 2 haben den gleichen y-Achsenabschnitt. Welche Aussage stimmt?",
          ["Sie sind senkrecht und schneiden sich in (0 | 2).", "Sie sind parallel.", "Sie sind weder parallel noch senkrecht, schneiden sich aber in (0 | 2).", "Sie sind dieselbe Gerade."], 0,
          {1: "gleiches t mit gleicher Steigung verwechselt", 2: "das Produkt 4 · (−0,25) = −1 nicht gebildet", 3: "gleiches t als dieselbe Gerade gedeutet"},
          "m₁ · m₂ = 4 · (−0,25) = −1: senkrecht. Beide gehen durch (0 | 2), dort schneiden sie sich.")["idee"] = "pruefen|gleiches t, senkrechte Steigungen"
B.zahl("lage", "sicherung", 3, "transfer", None,
       "Drei Geraden: a: y = 2x + 1, b: y = −0,5x + 3, c: y = 2x − 4. Wie viele der drei Paare (a und b, a und c, b und c) stehen senkrecht aufeinander?",
       2, "1 + 1",
       [(3, "2 + 1", "das parallele Paar a und c mitgezählt"), (1, "1", "nur das Paar a und b gefunden")],
       "Senkrecht heißt m₁ · m₂ = −1. a und b: 2 · (−0,5) = −1. b und c: −0,5 · 2 = −1. a und c haben beide m = 2, sie sind parallel. Es sind 2 Paare.")["idee"] = "mengen_zaehlen|Paare mit Produkt −1 zählen"

# ---------------- einsetzen ----------------
B.luecken("einsetzen", "test", 3, "umkehr", None,
          "In der Schar y = (k + 1) · x + k geht eine Gerade durch P(2 | 11). Welchen Wert hat k, und welchen y-Wert hat diese Gerade bei x = 5?",
          "k = □, y = □", [3, 23], ["(11 − 2) : 3", "(3 + 1) · 5 + 3"],
          [(1, 9, "11 − 2", "nach dem Abziehen der 2 nicht durch 3 geteilt"), (1, 13, "11 + 2", "die 2 addiert statt abgezogen"),
           (2, 20, "(3 + 1) · 5", "das Zahlglied k vergessen"), (2, 18, "3 · 5 + 3", "(k + 1) als k gelesen")],
          "Denkhilfe: k steht zweimal in der Gleichung. Erst P einsetzen und die k zusammenfassen, dann k ausrechnen. P einsetzen: 11 = (k + 1) · 2 + k, also 11 = 3k + 2 und k = 3. Die Gerade ist y = 4x + 3. Bei x = 5: y = 4 · 5 + 3 = 23.")["idee"] = "umkehr|k aus einem Punkt (k kommt zweimal vor), dann weiter einsetzen"
B.luecken("einsetzen", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind setzt k = −2 in die Schar y = 5 − k · x ein.\nZeile 1: Aus 5 − k · x wird 5 − (−2) · x.\nZeile 2: Also y = 5 − 2x.\nZeile 3: Bei x = 3 ist y = 5 − 2 · 3 = −1.\nZeile 4: Der Punkt (3 | −1) liegt auf der Geraden.\n" + ZF + "wie groß ist y bei x = 3 richtig?",
          "Fehler in Zeile □, richtig: y = □", [2, 11], ["2", "5 + 2 · 3"],
          [(1, 3, "3", "Zeile 3 gewählt, weil dort das falsche y steht; der Fehler steckt schon in Zeile 2"), (2, -1, "5 − 2 · 3", "minus mal minus nicht zu plus gemacht"),
           (2, -11, "−5 − 2 · 3", "das Vorzeichen von 5 und von 2x falsch gesetzt")],
          "5 − (−2) · x ist 5 + 2x, denn minus mal minus ergibt plus. Bei x = 3: y = 5 + 2 · 3 = 11. Zeile 1 stimmt.")["idee"] = "fehler|Fehler-Detektiv: minus mal minus beim Einsetzen"
B.auswahl("einsetzen", "korrektur", 2, "begruenden", None,
          "Für k = 0, 1 und 2 entstehen aus y = k · x + 2 die Geraden y = 2, y = x + 2 und y = 2x + 2. Was haben alle Geraden dieser Schar gemeinsam?",
          ["Sie gehen durch den Punkt (0 | 2).", "Sie haben dieselbe Steigung.", "Sie gehen durch den Ursprung.", "Sie schneiden die x-Achse an derselben Stelle."], 0,
          {1: "gemeint, das Zahlglied lege die Steigung fest", 2: "t = 2 als Ursprung gelesen", 3: "x-Achse und y-Achse verwechselt"},
          "Bei x = 0 ist y immer 2, denn k · 0 = 0. Die Steigungen sind 0, 1 und 2 und die Geraden schneiden die x-Achse bei verschiedenen Stellen (oder gar nicht). Gemeinsam ist der Punkt (0 | 2).")["idee"] = "zusammenhang|was bei einer Schar gleich bleibt"
B.zahl("einsetzen", "sicherung", 3, "transfer", "anwenden",
       "Ein Taxitarif lautet y = k · x + 2 (x in km, y in €; k ist der Preis je km). Eine Fahrt von 4 km kostet 14 €. Wie viel € kostet eine Fahrt von 10 km?",
       32, "(14 − 2) : 4 · 10 + 2",
       [(35, "14 : 4 · 10", "die Grundgebühr nicht beachtet, nur 14 : 4 gerechnet"), (140, "14 · 10", "mit der Streckenzahl 10 einfach malgenommen")],
       "k bestimmen: 14 = k · 4 + 2, also k = 3. Der Tarif ist y = 3x + 2. Bei x = 10: 3 · 10 + 2 = 32.")["idee"] = "transfer|k aus einer Fahrt, Grundgebühr beachten"
B.auswahl("einsetzen", "sicherung", 2, "begruenden", None,
          "Lea behauptet: „Bei jeder Geraden der Schar y = k · x + 2 ist der y-Wert bei x = 1 größer als 2.“ Für welches k stimmt das nicht?",
          ["k = −3", "k = 4", "k = 1", "k = 0,5"], 0,
          {1: "k = 4 gibt y = 6, das ist größer als 2", 2: "k = 1 gibt y = 3, das ist größer als 2", 3: "k = 0,5 gibt y = 2,5, das ist größer als 2"},
          "Bei x = 1 ist y = k + 2. Für k = −3 ist y = −1, das ist nicht größer als 2. Bei k = 4, 1 und 0,5 ergibt sich 6, 3 und 2,5.")["idee"] = "gegenbeispiel|Behauptung über die Schar widerlegen"

# ---------------- wirkung ----------------
B.auswahl("wirkung", "test", 3, "parameter", None,
          "Die Gerade der Schar y = (k − 4) · x + 2k geht durch den Punkt P(3 | 8). Welche Angabe stimmt für diese Gerade?",
          ["k = 4, die Gerade ist waagrecht", "k = 5, die Gerade ist steigend", "k = 20, die Gerade ist steigend", "k = −4, die Gerade ist fallend"], 0,
          {1: "2k nur als k gerechnet: (k − 4) · 3 + k = 8 gibt k = 5", 2: "5k = 20 nicht durch 5 geteilt", 3: "die Steigung k − 4 = 0 zu k = −4 gelöst"},
          "P einsetzen: (k − 4) · 3 + 2k = 8, also 3k − 12 + 2k = 8 und 5k = 20, also k = 4. Die Steigung ist der ganze Faktor k − 4 = 0, die Gerade ist waagrecht: y = 0 · x + 8. Probe: bei x = 3 ist y = 8.")["idee"] = "parameter|Punkt einsetzen gibt k, dann die Steigung k − 4 deuten"
B.luecken("wirkung", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind sucht k, damit die Gerade y = (2k − 8) · x + 1 waagrecht ist.\nZeile 1: Waagrecht heißt: Die Steigung ist 0.\nZeile 2: Die Steigung ist k, also k = 0.\nZeile 3: Gerade: y = (2 · 0 − 8) · x + 1.\nZeile 4: Das ist die waagrechte Gerade.\n" + ZF + "für welches k ist die Gerade richtig waagrecht?",
          "Fehler in Zeile □, richtig: k = □", [2, 4], ["2", "8 : 2"],
          [(1, 3, "3", "Zeile 3 gewählt, weil dort die falsche Gerade entsteht"), (2, 0, "0", "k selbst als Steigung genommen"), (2, 8, "8", "nur 2k = 8 gelöst, ohne durch 2 zu teilen")],
          "Die Steigung ist der ganze Faktor vor x: 2k − 8. Er soll 0 sein: 2k = 8, also k = 4. Dann ist y = 0 · x + 1 = 1, waagrecht.")["idee"] = "fehler|Fehler-Detektiv: k statt des ganzen Faktors als Steigung"
B.auswahl("wirkung", "korrektur", 2, "darstellung", None,
          "In der Schar y = 2x + k ändert sich k. Welche Aussage stimmt?",
          ["Alle Geraden sind gleich steil; k verschiebt sie.", "Alle Geraden gehen durch den Ursprung; k dreht sie.", "Alle Geraden gehen durch (0 | 2); k dreht sie.", "Alle Geraden schneiden die x-Achse an derselben Stelle."], 0,
          {1: "k als Faktor vor x gelesen", 2: "die Zahl 2 als Zahlglied gelesen", 3: "Verschiebung mit gleicher Nullstelle verwechselt"},
          "Die Steigung 2 bleibt für jedes k gleich, die Geraden sind parallel. k ist das Zahlglied und verschiebt die Gerade: k = 0 gibt y = 2x, k = 3 gibt y = 2x + 3.")["idee"] = "darstellung|Parameter im Zahlglied verschiebt"
B.zahl("wirkung", "sicherung", 2, "parameter", None,
       "In der Schar y = (3k − 2) · x + 1 wird k um 2 größer. Um wie viel wird die Steigung größer?",
       6, "3 · 2",
       [(2, "2", "die Änderung von k als Änderung der Steigung genommen"), (4, "3 · 2 − 2", "von der Änderung noch die 2 abgezogen")],
       "Die Steigung ist 3k − 2. Wird k um 2 größer, wird 3k um 3 · 2 = 6 größer. Die Steigung wächst um 6. Probe: k = 1 gibt 1, k = 3 gibt 7; 7 − 1 = 6.")["idee"] = "was_waere_wenn|k ändert sich, wie ändert sich die Steigung"
B.zahl("wirkung", "sicherung", 3, "transfer", None,
       "Für welchen Wert von k steht die Gerade y = (k − 2) · x + 1 senkrecht auf der Geraden y = 0,25x − 5?",
       -2, "−1 : 0,25 + 2",
       [(6, "1 : 0,25 + 2", "den Kehrwert ohne Minus genommen"), (1.75, "−0,25 + 2", "nur das Vorzeichen gewechselt"), (-4, "−1 : 0,25", "k − 2 mit k verwechselt")],
       "Senkrecht heißt: Produkt der Steigungen −1. (k − 2) · 0,25 = −1, also k − 2 = −4 und k = −2. Probe: Steigung −4, und −4 · 0,25 = −1.")["idee"] = "zusammenhang|Parameter im Faktor, senkrechte Lage"

# ---------------- bueschel ----------------
B.luecken("bueschel", "test", 3, "umkehr", None,
          "Die Geraden g: y = 2x + 1 und h: y = −x + 7 gehören zu einem Büschel, dessen Geraden alle durch denselben Punkt Z gehen. Eine dritte Gerade des Büschels hat die Steigung 4. Wo liegt Z, und welchen y-Wert hat die dritte Gerade bei x = 0?",
          "Z(□ | □), y = □", [2, 5, -3], ["(7 − 1) : (2 + 1)", "2 · 2 + 1", "5 − 4 · 2"],
          [(1, 6, "7 − 1", "beim Gleichsetzen nicht durch 3 geteilt"), (2, 7, "2 · 3 + 1", "mit x = 3 gerechnet"),
           (3, 13, "5 + 4 · 2", "von Z aus nach rechts statt nach links zu x = 0 gegangen"), (3, 5, "5", "den y-Wert von Z als y-Wert bei x = 0 genommen")],
          "Denkhilfe: Alle Geraden des Büschels gehen durch Z. Z liegt also auf g und auf h. Gleichsetzen: 2x + 1 = −x + 7, also 3x = 6 und x = 2. y = 2 · 2 + 1 = 5, also Z(2 | 5). Die dritte Gerade geht durch Z mit m = 4: y = 4 · (x − 2) + 5. Bei x = 0: y = −8 + 5 = −3.")["idee"] = "umkehr|gemeinsamen Punkt aus zwei Geraden bestimmen, dritte Gerade durch Z"
B.luecken("bueschel", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind sucht den gemeinsamen Punkt Z des Büschels y = m · (x + 4) − 1.\nZeile 1: m soll keinen Einfluss haben.\nZeile 2: Dazu muss (x + 4) gleich 0 sein.\nZeile 3: Also ist x = 4.\nZeile 4: Dann ist y = −1, also Z(4 | −1).\n" + ZF + "wie heißt Z richtig?",
          "Fehler in Zeile □, richtig: Z(□ | □)", [3, -4, -1], ["3", "−4", "−1"],
          [(1, 4, "4", "Zeile 4 gewählt, weil dort der falsche Punkt steht"), (2, 4, "4", "das Vorzeichen der Klammer nicht gedreht"), (3, 1, "1", "y-Wert mit dem falschen Vorzeichen übernommen")],
          "x + 4 = 0 heißt x = −4. Dort ist die Klammer 0, y = −1. Also Z(−4 | −1).")["idee"] = "fehler|Fehler-Detektiv: Vorzeichen der Klammer"
B.auswahl("bueschel", "korrektur", 2, "begruenden", None,
          "Alle Geraden y = m · (x − 1) + 3 gehen durch Z(1 | 3). Wie viele dieser Geraden gehen durch Q(1 | 5)?",
          ["Keine, denn bei x gleich 1 ist y für jedes m gleich 3.", "Genau eine, denn für ein passendes m geht eine Gerade durch jeden Punkt.",
           "Genau zwei, denn Q liegt über Z, eine Gerade steigt und eine fällt.", "Unendlich viele, denn alle Geraden gehen durch denselben Punkt."], 0,
          {1: "gemeint, ein passendes m gebe es immer", 2: "mit zwei Richtungen argumentiert", 3: "gemeint, alle gingen auch durch Q"},
          "Bei x = 1 ist die Klammer 0, also y = 3 für jedes m. Q hat bei x = 1 den y-Wert 5, das passt zu keinem m. Es gibt keine solche Gerade.")["idee"] = "gegenbeispiel|ein Punkt, den keine Gerade des Büschels trifft"
B.auswahl("bueschel", "sicherung", 2, "darstellung", None,
          "Welche Gleichung beschreibt alle Geraden mit der Steigung m, die durch Z(2 | −1) gehen?",
          ["y = m · (x − 2) − 1", "y = m · (x + 2) − 1", "y = m · (x − 2) + 1", "y = m · x − 1"], 0,
          {1: "die Klammer mit dem falschen Vorzeichen geschrieben", 2: "das Vorzeichen des y-Werts von Z gedreht", 3: "den Punkt (0 | −1) statt Z benutzt"},
          "Bei x = 2 muss die Klammer 0 werden, also (x − 2). Dann ist y = −1. Das ergibt y = m · (x − 2) − 1.")["idee"] = "darstellung|Büschel aus dem gemeinsamen Punkt aufstellen"
B.luecken("bueschel", "sicherung", 3, "transfer", None,
          "Zwei Geraden des Büschels y = m · (x − 2) + 1 stehen senkrecht aufeinander. Eine hat m = 2. In welchem Punkt schneiden sich die beiden Geraden?",
          "(□ | □)", [2, 1], ["2", "1"],
          [(1, 0, "0", "den Schnitt mit der y-Achse gemeint"), (2, -3, "2 · (0 − 2) + 1", "den y-Wert der Geraden bei x = 0 angegeben"), (2, 5, "2 · (4 − 2) + 1", "irgendeinen Punkt der Geraden m = 2 genannt")],
          "Alle Geraden des Büschels gehen durch den gemeinsamen Punkt Z. Der Wert von m ist egal: Jede zwei Geraden des Büschels schneiden sich in Z(2 | 1).")["idee"] = "zusammenhang|zwei Geraden eines Büschels schneiden sich im gemeinsamen Punkt"

# ---------------- deuten ----------------
B.auswahl("deuten", "test", 3, "transfer", None,
          "Zwei Handytarife: Tarif A kostet A(x) = 0,10x + 6 und Tarif B kostet B(x) = 0,20x + 2 (x in Minuten, Kosten in €). Die beiden Geraden schneiden sich in einem Punkt S. Was bedeutet S?",
          ["Bei 40 Minuten kosten beide Tarife gleich viel, nämlich 10 €.", "Bei 10 Minuten kosten beide Tarife gleich viel, nämlich 40 €.",
           "Bei 40 Minuten kostet Tarif A 10 € mehr als Tarif B.", "Bei 4 Minuten kosten beide Tarife gleich viel, nämlich 6,40 €."], 0,
          {1: "x und y des Schnittpunkts vertauscht", 2: "den Schnittpunkt als Unterschied der Preise gedeutet", 3: "falsch gerechnet: 0,1x = 4 zu x = 4 verkürzt"},
          "Gleichsetzen: 0,10x + 6 = 0,20x + 2, also 4 = 0,10x und x = 40. Kosten: 0,10 · 40 + 6 = 10. S(40 | 10) heißt: Bei 40 Minuten kosten beide 10 €.")["idee"] = "zusammenhang|Schnittpunkt zweier Tarife deuten"
B.luecken("deuten", "korrektur", 2, "fehler", "fehler_detektiv",
          "Die Funktion V(x) = 80 − 4x gibt die Liter im Tank nach x Minuten an.\nZeile 1: t = 80: Am Anfang sind 80 Liter im Tank.\nZeile 2: m = 4: In jeder Minute kommen 4 Liter dazu.\nZeile 3: Nach 5 Minuten: 80 + 4 · 5 = 100.\nZeile 4: Der Tank wird also voller.\n" + ZF + "wie viele Liter sind es nach 5 Minuten richtig?",
          "Fehler in Zeile □, richtig: □ Liter", [2, 60], ["2", "80 − 4 · 5"],
          [(1, 3, "3", "Zeile 3 gewählt, weil dort die falsche Zahl 100 steht"), (2, 100, "80 + 4 · 5", "das Minus vor 4x übersehen"), (2, 20, "4 · 5", "nur die Änderung 4 · 5 ohne den Anfangswert")],
          "Zeile 1 stimmt. In Zeile 2 steht m = −4, nicht 4: Es fließen 4 Liter je Minute ab. Nach 5 Minuten: 80 − 4 · 5 = 60 Liter.")["idee"] = "fehler|Fehler-Detektiv: Vorzeichen von m deuten"
B.auswahl("deuten", "korrektur", 2, "darstellung", "bruecke",
          "Welche Geschichte passt zu W(x) = 40 − 5x (x in Minuten, W in Litern)?",
          ["Ein Becken hat 40 Liter und verliert jede Minute 5 Liter.", "Ein Becken hat 5 Liter und bekommt jede Minute 40 Liter dazu.",
           "Ein Becken hat 40 Liter und bekommt jede Minute 5 Liter dazu.", "Ein Becken hat 40 Liter und ist nach 5 Minuten leer."], 0,
          {1: "t und m vertauscht", 2: "das Minus vor 5x übersehen", 3: "40 : 5 falsch gedeutet: nach 5 Minuten wären es 15 Liter"},
          "t = 40: Anfangs 40 Liter. m = −5: Jede Minute 5 Liter weniger. Nach 5 Minuten sind es 40 − 25 = 15 Liter, nicht 0.")["idee"] = "darstellung|Gleichung in eine Geschichte übersetzen"
B.zahl("deuten", "sicherung", 2, "parameter", None,
       "Ein Handytarif kostet K(x) = 8 + 0,15x (x in Minuten, K in €). Der Anbieter erhöht den Preis je Minute von 0,15 € auf 0,20 €; die Grundgebühr bleibt. Um wie viel € steigt die Rechnung bei 100 Minuten?",
       5, "0,20 · 100 − 0,15 · 100",
       [(20, "0,20 · 100", "nur den neuen Minutenpreis gerechnet"), (15, "0,15 · 100", "den alten Minutenpreis genommen")],
       "Alt: 8 + 0,15 · 100 = 23 €. Neu: 8 + 0,20 · 100 = 28 €. Unterschied 5 €.")["idee"] = "was_waere_wenn|Preis je Minute ändert sich"
B.auswahl("deuten", "sicherung", 3, "transfer", None,
          "Pflanze A ist nach x Wochen 6 + 3x cm hoch, Pflanze B 18 + x cm. Welche Aussage stimmt?",
          ["Pflanze A wächst jede Woche 2 cm mehr als Pflanze B.", "Pflanze B wächst jede Woche mehr als Pflanze A, sie startet höher.",
           "Pflanze A ist von Beginn an höher als Pflanze B.", "Beide Pflanzen wachsen gleich schnell, nur A startet tiefer."], 0,
          {1: "Startwert und Wachstum je Woche verwechselt", 2: "t = 6 und t = 18 vertauscht", 3: "die Steigungen 3 und 1 nicht verglichen"},
          "A: t = 6, m = 3. B: t = 18, m = 1. A startet tiefer (6 gegen 18), wächst aber 3 − 1 = 2 cm je Woche mehr.")["idee"] = "groessenvergleich|Startwerte und Wachstum vergleichen"
