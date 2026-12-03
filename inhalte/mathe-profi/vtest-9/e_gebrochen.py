from kern import Bau

B = Bau("funktionen.gebrochen", "M8 3 Elementare gebrochen-rationale Funktionen", {
    "definitionsmenge": "Die Übungen bestimmen die Definitionsmenge aus dem Funktionsterm oder dem Graphen.",
    "asymptoten": "Die Übungen lesen und berechnen die Asymptoten einer Hyperbel.",
    "achsenpunkte": "Die Übungen berechnen den Schnittpunkt mit der y-Achse und die Nullstelle.",
    "parameter": "Die Übungen untersuchen, wie b und c den Graphen verschieben.",
    "beurteilen": "Die Übungen prüfen Aussagen über Hyperbeln.",
})
ZF = "In welcher Zeile steckt der erste Fehler, und "


def tab(e, kopf, zeilen):
    e["aufgabe"]["f"]["grafik"] = {"typ": "tabelle", "kopf": kopf, "zeilen": zeilen}


def koord(e, x, y, graphen=None, punkte=None, senkrecht=None, waagrecht=None):
    g = {"typ": "koordinaten", "x": x, "y": y}
    if graphen: g["graphen"] = graphen
    if punkte: g["punkte"] = punkte
    if senkrecht: g["senkrecht"] = senkrecht
    if waagrecht: g["waagrecht"] = waagrecht
    e["aufgabe"]["f"]["grafik"] = g


# ---------------- definitionsmenge ----------------
B.luecken("definitionsmenge", "test", 3, "rueckwaerts", None,
          "Die Funktion f(x) = 8/(x + b) + 2 hat die Definitionsmenge D = ℚ \\ {3}. Wie groß ist b, und wie groß ist f(1)?",
          "b = □; f(1) = □", [-3, -2], ["−3", "8 : (1 − 3) + 2"],
          [(1, 3, "3", "das Vorzeichen nicht gedreht"), (1, 8, "8", "den Zähler als b genommen"),
           (2, 6, "8 : 2 + 2", "im Nenner 1 − 3 als 2 gerechnet: das Minus übersehen"), (2, 10, "8 + 2", "den Nenner vergessen")],
          "Der Nenner x + b wird bei x = 3 zu 0: 3 + b = 0, also b = −3. Dann f(x) = 8/(x − 3) + 2 und f(1) = 8/(1 − 3) + 2 = 8/(−2) + 2 = −4 + 2 = −2.")["idee"] = "rueckwaerts|aus der Definitionsmenge auf b schließen"
B.luecken("definitionsmenge", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind bestimmt die Definitionsmenge von f(x) = 4/(x − 1) + 2.\nZeile 1: Der Nenner ist x − 1.\nZeile 2: Nenner gleich 0: x − 1 = 0, also x = 1.\nZeile 3: Wegen + 2 ist auch x = −2 verboten.\nZeile 4: D = ℚ \\ {1; −2}.\n" + ZF + "wie lautet D richtig?",
          "Fehler in Zeile □, richtig: D = ℚ \\ {□}", [3, 1], ["3", "1"],
          [(1, 2, "2", "Zeile 2 gewählt, obwohl dort der Nenner richtig gleich 0 gesetzt wird"), (2, -1, "−1", "das Vorzeichen gedreht, obwohl x − 1 = 0 zu x = 1 führt"), (2, 2, "2", "die 2 aus dem Term als verbotene Zahl genommen")],
          "Verboten ist nur, was den Nenner 0 macht: x − 1 = 0 bei x = 1. Die +2 steht hinter dem Bruch und verbietet nichts. Also D = ℚ \\ {1}.")["idee"] = "fehler|Fehler-Detektiv: + c verbietet keine Zahl"
B.auswahl("definitionsmenge", "korrektur", 2, "umkehr", None,
          "Der Funktionsterm soll an der Stelle x = 5 nicht definiert sein, an allen anderen Stellen schon. Welcher passt?",
          ["f(x) = 3/(x − 5) + 7", "f(x) = 3/(x + 5) + 7", "f(x) = 5/(x − 3) + 7", "f(x) = 3/x − 5"], 0,
          {1: "das Vorzeichen nicht gedreht: hier fehlt die −5", 2: "Zähler und Zahl im Nenner vertauscht: hier fehlt die 3", 3: "die Zahl 5 hinter dem Bruch als verboten gelesen: hier fehlt die 0"},
          "Der Nenner muss bei x = 5 null werden: x − 5 = 0. Das ist bei f(x) = 3/(x − 5) + 7 der Fall. In den anderen fehlen −5, 3 oder 0.")["idee"] = "umkehr|zur Definitionsmenge eine Funktion finden"
e = B.zahl("definitionsmenge", "sicherung", 2, "transfer", None,
           "Vom Tempo v (in km/h) werden 10 km/h abgezogen. Mit dem verminderten Tempo v − 10 dauert eine Fahrt von 60 km t = 60/(v − 10) Stunden. Für welches v wird der Nenner 0, sodass die Formel keinen Sinn ergibt?",
           10, "10",
           [(-10, "−10", "das Vorzeichen gedreht"), (60, "60", "den Zähler genommen"), (0, "0", "den Nenner nicht gleich 0 gesetzt, sondern v = 0 genommen")],
           "Verboten ist das v, bei dem der Nenner v − 10 gleich 0 ist: v − 10 = 0, also v = 10 km/h. Hier dreht sich das Vorzeichen nicht, weil v − 10 = 0 ist.", einheit="km/h")
e["idee"] = "transfer|verbotenes Tempo in einer Formel"
e = B.auswahl("definitionsmenge", "sicherung", 3, "darstellung", "bruecke",
              "Die Tabelle zeigt einige Werte der Funktion f(x) = 6/(x − 2) + 1. Was gehört in das Feld mit dem Fragezeichen bei x = 2?",
              ["Dort bleibt das Feld leer, denn für die Zahl 2 wäre der Nenner 0.", "Dort steht 1, denn die Zahl 1 hinter dem Bruch bleibt übrig.",
               "Dort steht 0, denn 6 : 0 ist 0.", "Dort steht 6, denn x − 2 ist dort 1."], 0,
              {1: "den Bruch als 0 gerechnet und nur + 1 genommen", 2: "6 : 0 mit 0 verwechselt", 3: "x − 2 mit x − 1 verwechselt"},
              "Bei x = 2 ist der Nenner x − 2 = 0. Durch 0 teilt man nicht, also gibt es dort keinen Wert: 2 gehört nicht zu D. Das Muster 7, 4 bei x = 3, 4 geht von der anderen Seite her nicht über die Lücke.")
tab(e, ["x", "0", "1", "2", "3", "4"], [["f(x)", "−2", "−5", "?", "7", "4"]])
e["idee"] = "tabelle|Lücke in einer Wertetabelle"

# ---------------- asymptoten ----------------
B.luecken("asymptoten", "test", 3, "rueckwaerts", None,
          "Der Graph von f(x) = a/(x + b) + c hat die Asymptoten x = −1 und y = 4 und geht durch den Punkt P(1 | 6). Bestimme b, c und a.",
          "b = □, c = □, a = □", [1, 4, 4], ["1", "4", "(6 − 4) · (1 + 1)"],
          [(1, -1, "−1", "das Vorzeichen nicht gedreht"), (2, -4, "−4", "das Vorzeichen von c gedreht"),
           (3, 2, "6 − 4", "nicht mit dem Nenner 1 + 1 malgenommen"), (3, 6, "6", "den y-Wert des Punktes als a genommen")],
          "Die senkrechte Asymptote x = −b ist x = −1, also b = 1. Die waagrechte y = c ist y = 4, also c = 4. Es ist f(x) = a/(x + 1) + 4. Für P: a/(1 + 1) + 4 = 6, also a/2 = 2 und a = 4.")["idee"] = "rueckwaerts|aus Asymptoten und Punkt den Term bestimmen"
B.luecken("asymptoten", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind untersucht f(x) = 3/(x + 5) − 1.\nZeile 1: Senkrechte Asymptote: x + 5 = 0, also x = −5.\nZeile 2: Waagrechte Asymptote: y = −1.\nZeile 3: Die Asymptoten kreuzen sich in (−5 | −1), und dieser Punkt liegt auf dem Graphen.\nZeile 4: Der Graph hat also einen Punkt bei x = −5.\n" + ZF + "wie viele Punkte hat der Graph auf der Geraden x = −5?",
          "Fehler in Zeile □, Anzahl der Punkte: □", [3, 0], ["3", "0"],
          [(1, 4, "4", "Zeile 4 gewählt, weil dort die falsche Folgerung steht; der Fehler steckt schon in Zeile 3"), (2, 1, "1", "gemeint, der Graph berühre die Asymptote"), (2, 2, "2", "gemeint, beide Äste des Graphen träfen die Asymptote")],
          "Zeile 1 und 2 stimmen. In Zeile 3 steckt der Fehler: Ein Graph nähert sich seiner Asymptote nur an, ohne sie zu erreichen. Bei x = −5 ist f nicht definiert, also gibt es dort keinen Punkt.")["idee"] = "fehler|Fehler-Detektiv: der Graph erreicht die Asymptote nie"
e = B.auswahl("asymptoten", "korrektur", 2, "darstellung", "bruecke",
              "Das Bild zeigt eine Hyperbel mit ihren Asymptoten. Welche Funktionsgleichung passt?",
              ["f(x) = 2/(x − 3) + 1", "f(x) = 2/(x + 3) + 1", "f(x) = 2/(x − 3) − 1", "f(x) = 2/(x − 1) + 3"], 0,
              {1: "das Vorzeichen der senkrechten Asymptote nicht gedreht", 2: "das Vorzeichen der waagrechten Asymptote nicht übernommen", 3: "senkrechte und waagrechte Asymptote vertauscht"},
              "Die senkrechte Asymptote x = 3 gehört zu x − 3 im Nenner, die waagrechte y = 1 zu + 1 am Ende: f(x) = 2/(x − 3) + 1.")
koord(e, [-3, 9], [-5, 7], graphen=[{"art": "hyperbel", "a": 2, "b": -3, "c": 1}], senkrecht=[3], waagrecht=[1])
e["idee"] = "darstellung|Gleichung aus Asymptoten im Bild"
B.zahl("asymptoten", "sicherung", 2, "transfer", None,
       "Gegeben sind f(x) = 6/(x − 5) + 2 und g(x) = 6/(x + 2) − 4. Wie weit liegen die senkrechten Asymptoten der beiden Graphen voneinander entfernt?",
       7, "5 − (−2)",
       [(3, "5 − 2", "bei g das Vorzeichen nicht gedreht: Asymptote x = 2"), (6, "2 − (−4)", "die waagrechten Asymptoten verglichen")],
       "Bei f ist die senkrechte Asymptote x = 5, bei g ist sie x = −2. Der Abstand ist 5 − (−2) = 7.")["idee"] = "vergleich|Abstand zweier Asymptoten"
B.zahl("asymptoten", "sicherung", 3, "transfer", "anwenden",
       "Ein Ausflug kostet 48 € für den Bus und 3 € Eintritt je Kind. Bei x Kindern zahlt jedes Kind 48/x + 3 Euro. Wie viele Kinder müssen mindestens mitkommen, damit jedes Kind weniger als 4 € zahlt?",
       49, "48 + 1",
       [(48, "48", "bei 48 Kindern ist der Preis genau 4 €, nicht darunter"), (12, "48 : 4", "den Zähler durch 4 geteilt"), (16, "48 : 3", "den Zähler durch 3 geteilt")],
       "Die Asymptote y = 3 wird nie erreicht. Unter 4 € heißt 48/x + 3 < 4, also 48/x < 1 und x > 48. Bei x = 48 sind es genau 4 €, ab 49 Kindern darunter: 48/49 + 3 ist etwa 3,98 €.")["idee"] = "transfer|Preis je Kind nähert sich der Asymptote"

# ---------------- achsenpunkte ----------------
B.luecken("achsenpunkte", "test", 3, "rueckwaerts", None,
          "Der Graph von f(x) = a/(x + 1) − 3 schneidet die y-Achse bei y = 3. Bestimme a und die Nullstelle von f.",
          "a = □; Nullstelle x = □", [6, 1], ["3 + 3", "6 : 3 − 1"],
          [(1, 0, "3 − 3", "die −3 abgezogen statt addiert"), (1, 3, "3", "den y-Wert als a genommen"),
           (2, 2, "6 : 3", "x + 1 = 2 als x = 2 gelesen"), (2, -1, "−1", "mit der Lücke x = −1 verwechselt")],
          "Bei x = 0: f(0) = a/1 − 3 = 3, also a = 6. Nullstelle: 6/(x + 1) − 3 = 0, also 6/(x + 1) = 3. Das gilt für x + 1 = 2, also x = 1. Probe: f(1) = 6/2 − 3 = 0.")["idee"] = "rueckwaerts|aus dem y-Achsenpunkt auf a schließen"
B.luecken("achsenpunkte", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind sucht die Nullstelle von f(x) = 10/(x − 5) + 2.\nZeile 1: Nullstelle heißt f(x) = 0: 10/(x − 5) + 2 = 0.\nZeile 2: Also 10/(x − 5) = 2.\nZeile 3: Dann ist x − 5 = 5.\nZeile 4: x = 10 ist die Nullstelle.\n" + ZF + "wie lautet die Nullstelle richtig?",
          "Fehler in Zeile □, richtig: x = □", [2, 0], ["2", "5 − 5"],
          [(1, 3, "3", "Zeile 3 gewählt, weil dort der falsche Nenner steht; der Fehler steckt schon in Zeile 2"), (2, 10, "10", "die falsche Nullstelle aus Zeile 4 übernommen"), (2, 5, "5", "mit der Lücke x = 5 verwechselt")],
          "Aus 10/(x − 5) + 2 = 0 folgt 10/(x − 5) = −2, die +2 wechselt mit Vorzeichen die Seite. Dann x − 5 = −5 und x = 0. Probe: f(0) = 10/(−5) + 2 = 0.")["idee"] = "fehler|Fehler-Detektiv: + c wechselt mit Minus die Seite"
e = B.auswahl("achsenpunkte", "korrektur", 2, "darstellung", None,
              "Das Bild zeigt den Graphen von f(x) = 8/(x + 1) − 2 mit den Punkten A(0 | 6) und B(3 | 0). Was stimmt?",
              ["A ist der Schnittpunkt mit der y-Achse, B ist die Nullstelle.", "A ist die Nullstelle, B ist der Schnittpunkt mit der y-Achse.",
               "A und B sind beide Nullstellen.", "A und B sind beide Schnittpunkte mit der y-Achse."], 0,
              {1: "y-Achsenpunkt und Nullstelle vertauscht", 2: "beide Punkte für Nullstellen gehalten", 3: "beide Punkte für y-Achsenpunkte gehalten"},
              "Bei x = 0 liegt der Schnitt mit der y-Achse: f(0) = 8/1 − 2 = 6, das ist A. Nullstelle heißt y = 0: bei x = 3 ist f(3) = 8/4 − 2 = 0, das ist B.")
koord(e, [-3, 6], [-6, 10], graphen=[{"art": "hyperbel", "a": 8, "b": 1, "c": -2}], punkte=[{"x": 0, "y": 6, "name": "A"}, {"x": 3, "y": 0, "name": "B"}])
e["idee"] = "darstellung|y-Achsenpunkt und Nullstelle im Bild unterscheiden"
B.zahl("achsenpunkte", "sicherung", 2, "umkehr", None,
       "Für welche Zahl c hat f(x) = 4/(x + 2) + c die Nullstelle x = 2?",
       -1, "−4 : 4",
       [(1, "4 : 4", "das Vorzeichen von c nicht gedreht"), (-4, "−4", "den Zähler mit Minus als c genommen")],
       "Bei x = 2 muss f(2) = 0 sein: 4/(2 + 2) + c = 0, also 1 + c = 0 und c = −1.")["idee"] = "umkehr|c aus einer bekannten Nullstelle"
B.auswahl("achsenpunkte", "sicherung", 3, "begruenden", None,
          "Warum hat die Hyperbel f(x) = 5/(x − 1) keine Nullstelle?",
          ["Weil c null ist: Die x-Achse ist dann die waagrechte Asymptote, und der Graph kommt ihr nur beliebig nahe.", "Weil x = 1 nicht zu D gehört und die Nullstelle genau an dieser Stelle liegen müsste.",
           "Weil der Graph die y-Achse bei −5 schneidet und deshalb die x-Achse ganz verfehlt.", "Weil die Gleichung 5 : (x − 1) = 0 nur eine Lösung hätte, und die wäre dann x = 5 ohne Probe."], 0,
          {1: "die verbotene Stelle mit der Nullstelle verwechselt", 2: "y-Achsenpunkt mit Nullstelle verwechselt (f(0) = −5 ist nur ein Wert)", 3: "die Zahl 5 als Lösung genommen, ohne die Probe zu machen"},
          "Bei der Hyperbel f(x) = 5/(x − 1) steht hinter dem Bruch nichts: c = 0. Dann ist die x-Achse (y = 0) die waagrechte Asymptote, und die erreicht der Graph dieser Hyperbel nicht. Darum gibt es keine Nullstelle. Probe: f(5) = 5/4 und nicht 0.")["idee"] = "begruenden|c = 0: die x-Achse ist Asymptote"

# ---------------- parameter ----------------
B.luecken("parameter", "test", 3, "parameter", None,
          "Der Graph von g(x) = 1/x wird so verschoben, dass die Asymptoten x = −2 und y = 3 entstehen. Der neue Graph gehört zu f(x) = 1/(x + b) + c. Der Punkt (1 | 1) von g liegt nach der Verschiebung bei (u | v). Bestimme b, c, u und v.",
          "b = □, c = □, u = □, v = □", [2, 3, -1, 4], ["2", "3", "1 − 2", "1 + 3"],
          [(1, -2, "−2", "das Vorzeichen nicht gedreht"), (2, -3, "−3", "die Verschiebung nach oben als nach unten gelesen"),
           (3, 3, "1 + 2", "nach rechts statt nach links verschoben"), (4, -2, "1 − 3", "nach unten statt nach oben verschoben")],
          "Die Lücke liegt bei x = −2: Das ist 2 nach links, also x + 2 im Nenner, b = 2. Die waagrechte Asymptote y = 3: 3 nach oben, c = 3. Der Punkt (1 | 1) wandert 2 nach links und 3 nach oben: (1 − 2 | 1 + 3) = (−1 | 4).")["idee"] = "parameter|Verschiebung aus den Asymptoten und ein Punkt"
B.luecken("parameter", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind untersucht f(x) = 1/(x + 2) − 4.\nZeile 1: x + 2 im Nenner: Der Graph wird 2 nach links verschoben.\nZeile 2: − 4 hinten: Der Graph wird 4 nach oben verschoben.\nZeile 3: Die senkrechte Asymptote liegt bei x = −2.\nZeile 4: Die waagrechte Asymptote liegt bei y = 4.\n" + ZF + "wie lautet die waagrechte Asymptote richtig?",
          "Fehler in Zeile □, richtig: y = □", [2, -4], ["2", "−4"],
          [(1, 4, "4", "Zeile 4 gewählt, weil dort die falsche Asymptote steht; der Fehler steckt schon in Zeile 2"), (2, 4, "4", "das Vorzeichen von c nicht übernommen")],
          "Die Zahl − 4 schiebt den Graphen um 4 nach unten, nicht nach oben. Die waagrechte Asymptote ist y = c = −4. Zeile 1 und 3 stimmen: 2 nach links, Lücke bei x = −2.")["idee"] = "fehler|Fehler-Detektiv: − c schiebt nach unten"
e = B.auswahl("parameter", "korrektur", 2, "darstellung", "bruecke",
              "Das Bild zeigt den Graphen g von g(x) = 1/x und einen zweiten Graphen f, der durch Verschieben aus g entsteht. Welche Gleichung hat f?",
              ["f(x) = 1/(x − 2) + 1", "f(x) = 1/(x + 2) + 1", "f(x) = 1/(x − 2) − 1", "f(x) = 1/(x − 1) + 2"], 0,
              {1: "die Verschiebung nach rechts als nach links gelesen", 2: "die Verschiebung nach oben als nach unten gelesen", 3: "die beiden Verschiebungen vertauscht"},
              "Die Lücke liegt bei x = 2: 2 nach rechts, also x − 2. Der Graph liegt um 1 höher: + 1. Also f(x) = 1/(x − 2) + 1.")
koord(e, [-4, 6], [-4, 6], graphen=[{"art": "hyperbel", "a": 1, "b": 0, "c": 0, "name": "g"}, {"art": "hyperbel", "a": 1, "b": -2, "c": 1, "name": "f"}], senkrecht=[2], waagrecht=[1])
e["idee"] = "darstellung|Verschiebung gegenüber g ablesen"
B.zahl("parameter", "sicherung", 2, "transfer", None,
       "Der Punkt (2 | 5) liegt auf dem Graphen von g(x) = 10/x. Der Graph wird 3 nach links und 4 nach unten verschoben. Welche x-Koordinate hat der verschobene Punkt?",
       -1, "2 − 3",
       [(5, "2 + 3", "nach rechts statt nach links verschoben"), (1, "5 − 4", "die y-Koordinate angegeben"), (-2, "2 − 4", "um 4 statt um 3 verschoben")],
       "Nach links heißt: von der x-Koordinate 3 abziehen: 2 − 3 = −1. Nach unten ändert nur die y-Koordinate: 5 − 4 = 1. Der neue Punkt ist (−1 | 1).")["idee"] = "transfer|Punkt mit dem Graphen verschieben"
B.auswahl("parameter", "sicherung", 3, "transfer", "anwenden",
          "Der Graph von g(x) = 1/x wird so verschoben, dass der Punkt (1 | 1) auf den Punkt (4 | 3) fällt. Welche Gleichung hat der neue Graph?",
          ["f(x) = 1/(x − 3) + 2", "f(x) = 1/(x + 3) + 2", "f(x) = 1/(x − 3) − 2", "f(x) = 1/(x − 4) + 3"], 0,
          {1: "die Verschiebung nach rechts als nach links gelesen", 2: "die Verschiebung nach oben als nach unten gelesen", 3: "die Zielkoordinaten statt der Verschiebung als b und c genommen"},
          "Von (1 | 1) nach (4 | 3): 3 nach rechts und 2 nach oben. Nach rechts heißt x − 3, nach oben heißt + 2: f(x) = 1/(x − 3) + 2.")["idee"] = "zusammenhang|aus zwei Punkten die Verschiebung bestimmen"

# ---------------- beurteilen ----------------
B.luecken("beurteilen", "test", 3, "rueckwaerts", None,
          "Die Hyperbel f(x) = a/(x − 2) + 3 hat die Nullstelle x = 0. Bestimme a. Gib dann den y-Wert an, den der Graph nie annimmt, und die Zahl x, die nicht zu D gehört.",
          "a = □; nie angenommener y-Wert: □; nicht erlaubtes x: □", [6, 3, 2], ["6", "3", "2"],
          [(1, -6, "3 · (−2)", "bei a/(−2) = −3 das Vorzeichen übersehen"), (1, 3, "3", "die Zahl c als a genommen"),
           (2, 0, "0", "den Wert 0 der Nullstelle mit dem nie angenommenen Wert verwechselt"), (2, -3, "−3", "das Vorzeichen von c gedreht"),
           (3, -2, "−2", "das Vorzeichen nicht gedreht"), (3, 0, "0", "die Nullstelle als verbotene Zahl genommen")],
          "Nullstelle x = 0: f(0) = a/(0 − 2) + 3 = 0, also −a/2 = −3 und a = 6. Es ist f(x) = 6/(x − 2) + 3. Der Wert 3 ist die waagrechte Asymptote und wird von dieser Hyperbel nie angenommen, denn 6/(x − 2) wird nie 0. Nicht zu D gehört x = 2.")["idee"] = "rueckwaerts|Parameter aus der Nullstelle, dann unmöglicher Wert"
B.luecken("beurteilen", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind prüft die Aussage: „f(x) = 2/(x + 1) − 3 nimmt den Wert −3 an.“\nZeile 1: Dafür müsste 2/(x + 1) − 3 = −3 sein.\nZeile 2: Also müsste 2/(x + 1) = 0 sein.\nZeile 3: Das gilt für x + 1 = 0, also x = −1.\nZeile 4: Die Aussage stimmt: Bei x = −1 ist f(x) = −3.\n" + ZF + "wie oft nimmt f den Wert −3 an?",
          "Fehler in Zeile □, der Wert −3 wird □-mal angenommen", [3, 0], ["3", "0"],
          [(1, 4, "4", "Zeile 4 gewählt, weil dort die falsche Aussage steht; der Fehler steckt schon in Zeile 3"), (2, 1, "1", "gemeint, bei x = −1 werde der Wert angenommen"), (2, 2, "2", "gemeint, jeder Ast nehme den Wert einmal an")],
          "Bei dieser Hyperbel wird 2/(x + 1) nie 0. Bei x = −1 ist der Nenner 0, dort ist f nicht definiert. Der Wert −3 ist die waagrechte Asymptote und wird nie angenommen: 0-mal.")["idee"] = "fehler|Fehler-Detektiv: die Asymptote wird nie angenommen"
B.auswahl("beurteilen", "korrektur", 2, "begruenden", None,
          "Mia sagt: „Die Funktion f(x) = 1/(x − 2) wird bei x = 2 gleich 0.“ Was stimmt?",
          ["Das ist falsch, denn x = 2 liegt außerhalb von D, und 1 ist ungleich 0.", "Das ist richtig, denn der Nenner wird 0 und damit auch der Bruch.",
           "Das ist falsch, denn f(2) = −1.", "Das ist richtig, denn der Graph berührt dort die Asymptote."], 0,
          {1: "Nenner 0 mit Wert 0 verwechselt", 2: "f(2) mit f(1) = −1 verwechselt", 3: "gemeint, der Graph berühre die Asymptote"},
          "Bei x = 2 wäre der Nenner 0, also ist 2 nicht in D. Außerdem ist 1/(x − 2) bei dieser Hyperbel nie 0, weil der Zähler 1 ist. Der Graph berührt die Asymptote x = 2 nicht.")["idee"] = "begruenden|Nenner null heißt nicht Wert null"
B.zahl("beurteilen", "sicherung", 2, "transfer", None,
       "Für große x kommt f(x) = 5/(x − 1) + 2 dem Wert 2 beliebig nahe. Wie lautet die kleinste ganze Zahl x > 1, für die f(x) kleiner als 2,5 ist? (Genau 2,5 zählt nicht.)",
       12, "5 : 0,5 + 2",
       [(11, "5 : 0,5 + 1", "bei x = 11 ist f genau 2,5, nicht kleiner"), (10, "5 : 0,5", "den Nenner x − 1 mit x verwechselt")],
       "f(x) < 2,5 heißt 5/(x − 1) < 0,5, also x − 1 > 10 und x > 11. Bei x = 11 ist f genau 2,5, bei x = 12 ist f = 5/11 + 2, etwa 2,45. Die kleinste ganze Zahl ist 12.")["idee"] = "zusammenhang|Annäherung an die Asymptote"
B.auswahl("beurteilen", "sicherung", 3, "umkehr", None,
          "Welche der Funktionen nimmt den Wert 4 nie an?",
          ["f(x) = 5/(x − 2) + 4", "f(x) = 5/(x − 2) − 4", "f(x) = 4/(x − 2) + 3", "f(x) = 4/(x − 3) + 5"], 0,
          {1: "bei x = 2,625 ist f(x) = 4: der Wert wird angenommen", 2: "bei x = 6 ist f(x) = 4: der Wert wird angenommen", 3: "bei x = −1 ist f(x) = 4: der Wert wird angenommen"},
          "Bei einer Hyperbel dieser Form heißt „den Wert 4 nie annehmen“: 4 ist die waagrechte Asymptote y = c. Das ist nur bei f(x) = 5/(x − 2) + 4 der Fall. Bei den anderen gibt es ein x mit f(x) = 4.")["idee"] = "umkehr|Funktion mit Asymptote y = 4"
