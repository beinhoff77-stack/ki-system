from kern_erg import Bau

B = Bau("groessen.proportional_teil2", "M5 4 Größen und ihre Einheiten (proportionale Zuordnungen, Dreisatz)", {
    "faktor": "Die Übungen rechnen mit dem Proportionalitätsfaktor (Preis : Menge) und verbinden ihn mit dem Graphen, der im Ursprung beginnt.",
    "graph": "Die Übungen lesen Werte aus Graphen und Tabellen ab und deuten steile, flache und waagrechte Stücke.",
})
ZF = "In welcher Zeile steckt der erste Fehler, und "


def tab(e, idee, kopf, zeilen):
    e["idee"] = idee
    e["aufgabe"]["f"]["grafik"] = {"typ": "tabelle", "kopf": kopf, "zeilen": zeilen}
    return e


def graf(e, idee, g):
    e["idee"] = idee
    e["aufgabe"]["f"]["grafik"] = g
    return e


# ---------------- faktor (VT5-101 bis 105) ----------------
graf(B.auswahl("faktor", "test", 3, "darstellung", "bruecke",
               "Die Zuordnung Menge → Preis ist proportional. Der Faktor ist 4. Im Koordinatensystem sind drei Graphen gezeichnet. Welcher Graph gehört zu dieser Zuordnung?",
               ["Graph A, denn er beginnt im Ursprung, und bei 5 kg steht dort 20 €.",
                "Graph B, denn er steigt auch um 4 € je kg, also ist der Faktor 4.",
                "Graph C, denn er beginnt im Ursprung und ist die flachste Gerade.",
                "Keiner, denn bei einer proportionalen Zuordnung müssen alle Graphen gleich steil sein."],
               0,
               {1: "nur auf die Steigung geachtet: Der Graph beginnt aber bei 2 €, nicht im Ursprung",
                2: "nur auf den Ursprung geachtet und die Werte nicht geprüft: Bei 5 kg steht dort 15 €, der Faktor ist 3",
                3: "geglaubt, es gebe nur eine Möglichkeit für alle proportionalen Zuordnungen"},
               "Bei einer proportionalen Zuordnung gehört zu 0 kg der Preis 0 €: Der Graph beginnt im Ursprung. Mit dem Faktor 4 gehört zu 5 kg der Preis 4 · 5 € = 20 €. Das passt nur zu Graph A. Graph B beginnt bei 2 €. Graph C beginnt im Ursprung, hat bei 5 kg aber nur 15 €."),
     "bruecke|Faktor und Ursprung im Graphen wiederfinden",
     {"typ": "koordinaten", "x": [0, 6], "y": [0, 24], "schritt_x": 1, "schritt_y": 4, "name_x": "Menge in kg", "name_y": "Preis in €",
      "graphen": [{"art": "linear", "m": 4, "t": 0, "bereich": [0, 5], "name": "A"}, {"art": "linear", "m": 4, "t": 2, "bereich": [0, 5], "name": "B"},
                  {"art": "linear", "m": 3, "t": 0, "bereich": [0, 5], "name": "C"}]})
B.luecken("faktor", "korrektur", 2, "fehler", "fehler_detektiv",
          "3 kg Äpfel kosten 12 €. Ein Kind soll den Preis für 7 kg mit dem Faktor berechnen.\n" +
          "Zeile 1: Der Faktor ist Preis : Menge = 12 : 3 = 4.\nZeile 2: Es gilt Preis = 4 · Menge.\nZeile 3: Für 7 kg rechnet man 4 + 7 = 11.\nZeile 4: 7 kg kosten 11 €.\n" + ZF + "wie viel Euro kosten 7 kg richtig?",
          "Fehler in Zeile □, 7 kg kosten □ €", [3, 28], ["3", "4 · 7"],
          [(1, 2, "2", "Zeile 2 gewählt, aber Preis = 4 · Menge stimmt"),
           (2, 11, "4 + 7", "Faktor und Menge addiert"),
           (2, 21, "3 · 7", "die Menge 3 aus der Aufgabe als Faktor genommen")],
          "Zeile 3 ist falsch: Der Preis ist der Faktor mal die Menge, nicht plus. 4 · 7 = 28. 7 kg kosten 28 €. Probe: 28 : 7 = 4, das ist wieder der Faktor.")["idee"] = "fehler|Fehler-Detektiv: Faktor und Menge addiert statt malgenommen"
graf(B.auswahl("faktor", "korrektur", 2, "begruenden", None,
               "Ein Taxi kostet 4 € Grundpreis und dazu 2 € je km. Der Graph zeigt den Preis. Ina sagt: „Der Graph ist eine Gerade, also ist die Zuordnung proportional.“ Was stimmt?",
               ["Falsch, denn bei einer proportionalen Zuordnung beginnt die Gerade im Ursprung.",
                "Richtig, denn jede Gerade zeigt, dass der Faktor immer derselbe ist.",
                "Falsch, denn der Graph müsste krumm sein, damit der Preis immer stärker steigt.",
                "Richtig, denn der Graph steigt, und mehr Kilometer kosten mehr Geld."],
               0,
               {1: "jede Gerade für proportional gehalten; hier beginnt die Gerade aber bei 4 €",
                2: "geglaubt, ein proportionaler Graph müsse krumm sein",
                3: "nur auf „mehr km, mehr Preis“ geachtet"},
               "Bei einer proportionalen Zuordnung gehört zu 0 km der Preis 0 €. Der Graph des Taxis beginnt aber bei 4 €, nicht im Ursprung. Auch Preis : km ist nicht immer gleich: 6 € : 1 km, aber 8 € : 2 km = 4 €. Darum ist die Zuordnung nicht proportional, obwohl der Graph eine Gerade ist."),
     "gegenmeinung|eine Gerade allein genügt nicht, sie muss im Ursprung beginnen",
     {"typ": "koordinaten", "x": [0, 7], "y": [0, 20], "schritt_x": 1, "schritt_y": 4, "name_x": "Strecke in km", "name_y": "Preis in €",
      "graphen": [{"art": "linear", "m": 2, "t": 4, "bereich": [0, 6]}]})
tab(B.luecken("faktor", "sicherung", 2, "darstellung", None,
              "Die Zuordnung Menge → Preis ist proportional. Welchen Faktor hat sie? Und wie viel Euro kosten 10 kg?",
              "Faktor: □ € je kg, 10 kg kosten □ €", [5, 50], ["20 : 4", "20 : 4 · 10"],
              [(1, 20, "20", "den Preis von 4 kg als Faktor genommen"),
               (1, 4, "4", "die Menge von 4 kg als Faktor genommen"),
               (2, 200, "20 · 10", "den Preis von 4 kg mit 10 malgenommen"),
               (2, 40, "20 · 2", "den Preis von 4 kg nur verdoppelt")],
              "Preis : Menge = 20 € : 4 = 5 €. Der Faktor ist 5 € je kg. Für 10 kg: 5 € · 10 = 50 €. Probe: Bei 6 kg stimmt es auch: 5 · 6 = 30 €."), "darstellung|Faktor aus einer Tabelle bestimmen und anwenden",
    ["Menge in kg", "2", "4", "6", "10"], [["Preis in €", "?", "20", "30", "?"]])
B.zahl("faktor", "sicherung", 3, "parameter", None,
       "Beim Obsthändler ist der Preis proportional zur Menge: 4 kg kosten 24 €. Morgen ist der Faktor 1 € größer. Wie viel Euro mehr kosten dann 5 kg als heute?",
       5, "(24 : 4 + 1) · 5 − 24 : 4 · 5",
       [(35, "(24 : 4 + 1) · 5", "den neuen Preis genannt, nicht den Unterschied"),
        (1, "1", "nur den Unterschied des Faktors genannt, nicht mit 5 malgenommen"),
        (30, "24 : 4 · 5", "den heutigen Preis für 5 kg genannt")],
       "Heute ist der Faktor 24 € : 4 = 6 € je kg, morgen 7 € je kg. 5 kg kosten heute 30 €, morgen 35 €. Der Unterschied ist 5 €.")["idee"] = "parameter|der Faktor wird um 1 € größer: Wirkung auf 5 kg"

# ---------------- graph (VT5-106 bis 110) ----------------
graf(B.auswahl("graph", "test", 3, "transfer", "bruecke",
               "Ein Gefäß wird mit gleichmäßig laufendem Wasser gefüllt. Der Graph zeigt, wie hoch das Wasser nach einer gewissen Zeit steht. Wie sieht das Gefäß aus?",
               ["Unten schmal und oben breit, denn erst steigt das Wasser schnell, dann langsam.",
                "Unten breit und oben schmal, denn wo das Wasser schnell steigt, ist das Gefäß weit.",
                "Das Wasser steigt oben gar nicht mehr, denn der Graph wird nach 3 Minuten flacher.",
                "Überall gleich breit, denn der Graph besteht aus Strecken ohne Lücke."],
               0,
               {1: "steil mit breit verwechselt: Wo das Wasser schnell steigt, ist das Gefäß schmal",
                2: "flacher mit waagrecht verwechselt: Der Graph steigt nach 3 Minuten weiter, nur langsamer",
                3: "auf die Lücken im Graphen geachtet statt auf die Steigung"},
               "In den ersten 3 Minuten steigt das Wasser um 12 cm, das sind 4 cm pro Minute. Danach steigt es in 6 Minuten um 6 cm, das ist nur noch 1 cm pro Minute. Der Zulauf ist gleichmäßig. Schnelles Steigen heißt: Das Gefäß ist dort schmal. Langsames Steigen heißt: Es ist dort breiter."),
     "bruecke|aus der Steigung des Graphen die Form des Gefäßes erschließen",
     {"typ": "koordinaten", "x": [0, 10], "y": [0, 20], "schritt_x": 1, "schritt_y": 4, "name_x": "Zeit in min", "name_y": "Höhe in cm",
      "strecken": [[0, 0, 3, 12], [3, 12, 9, 18]]})
graf(B.luecken("graph", "korrektur", 2, "fehler", "fehler_detektiv",
               "Der Graph zeigt, wie hoch das Wasser in einer Wanne steht. Ein Kind liest ab, wie hoch das Wasser nach 5 Minuten steht.\n" +
               "Zeile 1: Gehe bei 5 auf der x-Achse senkrecht nach oben bis zum Graphen.\nZeile 2: Von dort geht man waagrecht zur y-Achse.\nZeile 3: Dort liest man 5 cm ab.\nZeile 4: Nach 5 Minuten steht das Wasser 5 cm hoch.\n" + ZF + "wie hoch steht das Wasser richtig?",
               "Fehler in Zeile □, das Wasser steht □ cm hoch", [3, 20], ["3", "24 : 6 · 5"],
               [(1, 2, "2", "Zeile 2 gewählt, aber der Weg zur y-Achse ist richtig beschrieben"),
                (2, 5, "5", "die 5 von der x-Achse als Höhe genommen"),
                (2, 24, "24", "den Endpunkt des Graphen genommen")],
               "Zeile 3 ist falsch: Die 5 steht auf der x-Achse, das ist die Zeit. Auf der y-Achse liest man bei dem Punkt 20 ab. Nach 5 Minuten steht das Wasser 20 cm hoch."),
     "fehler|Fehler-Detektiv: statt der Höhe die Zeit abgelesen",
     {"typ": "koordinaten", "x": [0, 7], "y": [0, 28], "schritt_x": 1, "schritt_y": 4, "name_x": "Zeit in min", "name_y": "Höhe in cm",
      "strecken": [[0, 0, 6, 24]]})
graf(B.zahl("graph", "korrektur", 2, "umkehr", "umkehren",
            "Ein Tank wird gleichmäßig gefüllt. Der Graph zeigt, wie viele Liter nach einer gewissen Zeit im Tank sind. Nach wie vielen Minuten sind 20 Liter im Tank?",
            4, "20 : 30 · 6",
            [(20, "20", "den Wert der y-Achse als Zeit gelesen"),
             (100, "20 · 5", "die Liter mit den Litern je Minute malgenommen"),
             (6, "6", "den Endpunkt des Graphen genommen")],
            "Der Graph geht von (0 | 0) nach (6 | 30). Gehe bei 20 auf der y-Achse waagrecht zum Graphen und dann senkrecht nach unten zur x-Achse. Dort steht 4. Probe: 5 Liter je Minute, 4 · 5 = 20 Liter."),
     "umkehr|vom Wert der y-Achse auf die Zeit schließen",
     {"typ": "koordinaten", "x": [0, 7], "y": [0, 35], "schritt_x": 1, "schritt_y": 5, "name_x": "Zeit in min", "name_y": "Liter",
      "strecken": [[0, 0, 6, 30]]})
graf(B.auswahl("graph", "sicherung", 2, "begruenden", None,
               "Ein Gefäß wird gefüllt. Der Graph zeigt die Höhe des Wassers. Was bedeutet das waagrechte Stück von 4 bis 8 Minuten?",
               ["Der Hahn ist zu, denn die Höhe bleibt gleich, die Zeit läuft.",
                "Das Wasser steigt am schnellsten, denn der Graph liegt dort hoch.",
                "Das Gefäß ist leer, denn der Graph läuft dort nicht nach oben.",
                "Das Gefäß ist dort sehr breit, denn der Graph ist flach geworden."],
               0,
               {1: "hoch liegen mit schnell steigen verwechselt",
                2: "waagrecht mit „nichts im Gefäß“ verwechselt; die Höhe ist 12 cm",
                3: "flach mit waagrecht verwechselt: Bei einem breiten Gefäß steigt das Wasser langsam, es bleibt aber nicht gleich"},
               "Im waagrechten Stück bleibt die Höhe bei 12 cm, obwohl die Zeit von 4 bis 8 Minuten läuft. Es kommt kein Wasser dazu: Der Hahn ist zu. Danach steigt der Graph wieder."),
     "begruenden|waagrechtes Stück im Füllgraphen deuten",
     {"typ": "koordinaten", "x": [0, 11], "y": [0, 20], "schritt_x": 1, "schritt_y": 4, "name_x": "Zeit in min", "name_y": "Höhe in cm",
      "strecken": [[0, 0, 4, 12], [4, 12, 8, 12], [8, 12, 10, 18]]})
tab(B.luecken("graph", "sicherung", 3, "darstellung", None,
              "Die Tabelle zeigt, wie hoch das Wasser nach einer gewissen Zeit steht. Ein Kind zeichnet daraus Punkte (Zeit | Höhe). Wie heißt der Punkt für 4 Minuten? Und wie hoch steht das Wasser nach 7 Minuten, wenn es gleichmäßig weitersteigt?",
              "Punkt für 4 Minuten: (□ | □), nach 7 Minuten: □ cm", [4, 20, 35], ["4", "20", "10 : 2 · 7"],
              [(1, 20, "20", "Zeit und Höhe vertauscht"),
               (2, 4, "4", "Zeit und Höhe vertauscht"),
               (3, 30, "30", "den letzten Wert der Tabelle genommen"),
               (3, 32, "30 + 2", "2 Minuten zum Wert bei 6 Minuten addiert")],
              "Der Punkt für 4 Minuten ist (4 | 20): erst die Zeit, dann die Höhe. Das Wasser steigt 10 : 2 = 5 cm je Minute. Nach 7 Minuten: 5 · 7 = 35 cm."), "darstellung|Tabelle als Punkt schreiben und weiterführen",
    ["Zeit in min", "2", "4", "6"], [["Höhe in cm", "10", "20", "30"]])
