from kern_erg import Bau

B = Bau("messen.koerper_berechnung", "M5 4 Größen und ihre Einheiten (Oberflächen von Quadern und zusammengesetzten Körpern)", {
    "quader": "Die Übungen beschreiben Quader und Würfel: Flächen, Kanten, Ecken und die Länge aller Kanten zusammen.",
    "oberflaeche": "Die Übungen berechnen den Oberflächeninhalt von Quader und Würfel aus den drei Flächenpaaren.",
    "sachaufgaben": "Die Übungen zählen nur die Flächen, die wirklich da sind: ohne Deckel, ohne Boden, Fenster und Tür abziehen.",
    "zusammengesetzt": "Die Übungen berechnen die Oberfläche zusammengesetzter Körper: Einzeloberflächen addieren, Berührflächen zweimal abziehen.",
    "verstehen": "Die Übungen prüfen Aussagen über Quader mit einem Zahlenbeispiel und achten auf die Einheit.",
})
ZF = "In welcher Zeile steckt der erste Fehler, und "


def tab(e, idee, kopf, zeilen):
    e["idee"] = idee
    e["aufgabe"]["f"]["grafik"] = {"typ": "tabelle", "kopf": kopf, "zeilen": zeilen}
    return e


# ---------------- quader (VT5-111 bis 115) ----------------
B.luecken("quader", "test", 3, "rueckwaerts", None,
          "Ein Quader hat einen quadratischen Boden mit der Seitenlänge 6 cm. Alle 12 Kanten zusammen sind 80 cm lang. Wie hoch ist der Quader? Ein Würfel hat Kanten, die so lang sind wie diese Höhe. Wie lang sind alle Kanten des Würfels zusammen?",
          "Höhe: □ cm, alle Kanten des Würfels: □ cm", [8, 96], ["80 : 4 − 6 − 6", "12 · 8"],
          [(1, 14, "80 : 4 − 6", "nur eine der beiden Bodenkanten abgezogen"),
           (1, 68, "80 − 6 − 6", "die Länge aller Kanten genommen und nur 6 + 6 abgezogen"),
           (2, 64, "8 · 8", "8 Kanten gezählt, ein Würfel hat 12 Kanten"),
           (2, 48, "6 · 8", "die 6 Flächen als Kanten gezählt")],
          "Denkhilfe: Rückwärts heißt, von der Summe auf die gesuchte Kante zu schließen. Beim Quader kommt jede der drei Kantenlängen viermal vor: 4 · (6 + 6 + Höhe) = 80. Also ist 6 + 6 + Höhe = 80 : 4 = 20. Die Höhe ist 20 − 12 = 8 cm. Der Würfel hat 12 Kanten zu je 8 cm: 12 · 8 = 96 cm.")["idee"] = "rueckwaerts|aus der Länge aller Kanten die Höhe finden, dann den Würfel mit dieser Kante"
B.luecken("quader", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind soll ausrechnen, wie lang alle Kanten eines Würfels mit der Kantenlänge 5 cm zusammen sind.\n" +
          "Zeile 1: Ein Würfel hat 8 Kanten.\nZeile 2: Alle Kanten sind gleich lang, nämlich 5 cm.\nZeile 3: 8 · 5 cm = 40 cm.\nZeile 4: Alle Kanten zusammen sind 40 cm lang.\n" + ZF + "wie lang sind alle Kanten richtig?",
          "Fehler in Zeile □, alle Kanten zusammen □ cm", [1, 60], ["1", "12 · 5"],
          [(1, 3, "3", "Zeile 3 gewählt, aber die Rechnung folgt nur aus der falschen Zahl in Zeile 1"),
           (2, 40, "8 · 5", "die 8 Ecken als Kanten gezählt"),
           (2, 30, "6 · 5", "die 6 Flächen als Kanten gezählt")],
          "Zeile 1 ist falsch: Ein Würfel hat 8 Ecken, aber 12 Kanten. 12 · 5 cm = 60 cm.")["idee"] = "fehler|Fehler-Detektiv: Ecken und Kanten verwechselt"
B.zahl("quader", "korrektur", 2, "parameter", None,
       "Ein Würfel hat die Kantenlänge 4 cm. Jede Kante wird 1 cm länger. Um wie viel cm werden alle Kanten zusammen länger?",
       12, "12 · 5 − 12 · 4",
       [(1, "5 − 4", "nur eine Kante betrachtet"),
        (60, "12 · 5", "die neue Länge aller Kanten genannt, nicht den Unterschied"),
        (4, "4 · 1", "nur 4 Kanten betrachtet")],
       "Ein Würfel hat 12 Kanten. Jede wird 1 cm länger: 12 · 1 cm = 12 cm. Probe: Vorher 12 · 4 = 48 cm, nachher 12 · 5 = 60 cm. Der Unterschied ist 12 cm.")["idee"] = "parameter|jede der 12 Kanten wird 1 cm länger"
tab(B.luecken("quader", "sicherung", 2, "darstellung", None,
              "Ein Quader ist 6 cm lang, 3 cm breit und 2 cm hoch. Die Tabelle zeigt, wie lang die Kanten jeder Sorte zusammen sind. Wie lang sind die vier Kanten mit 3 cm zusammen? Und wie lang sind alle 12 Kanten?",
              "4 Kanten mit 3 cm: □ cm, alle 12 Kanten: □ cm", [12, 44], ["4 · 3", "4 · (6 + 3 + 2)"],
              [(1, 7, "4 + 3", "plus statt mal gerechnet"),
               (2, 11, "6 + 3 + 2", "nur eine Kante jeder Sorte addiert"),
               (2, 36, "24 + 12", "die vier Kanten mit 2 cm vergessen")],
              "Je 4 Kanten sind gleich lang. Die vier Kanten mit 3 cm sind zusammen 4 · 3 cm = 12 cm lang. Die vier Kanten mit 2 cm sind 8 cm lang. Alle Kanten zusammen: 24 cm + 12 cm + 8 cm = 44 cm."), "darstellung|Tabelle der Kantenlängen ergänzen",
    ["Länge einer Kante", "6 cm", "3 cm", "2 cm"], [["Zahl solcher Kanten", "4", "4", "4"], ["zusammen", "24 cm", "?", "?"]])
B.auswahl("quader", "sicherung", 3, "begruenden", None,
          "Mia sagt: „Ein Würfel ist auch ein Quader.“ Stimmt das?",
          ["Ja, denn alle sechs Flächen sind Rechtecke (auch Quadrate) und stoßen im rechten Winkel zusammen.",
           "Nein, denn ein Würfel hat nur Quadrate als Flächen, ein Quader dagegen nur Rechtecke.",
           "Nein, denn ein Würfel hat 12 Kanten, ein Quader dagegen nur 8 Kanten und 6 Ecken.",
           "Ja, denn jeder Körper mit 6 Flächen, 12 Kanten und 8 Ecken ist ein Quader, mehr braucht man nicht."],
          0,
          {1: "nicht beachtet, dass ein Quadrat auch ein Rechteck ist und ein Quader auch Quadrate haben darf",
           2: "Kanten und Ecken verwechselt: Auch ein Quader hat 12 Kanten und 8 Ecken",
           3: "nur Zahlen gezählt: Ein schiefer Körper kann auch 6 Flächen, 12 Kanten und 8 Ecken haben, ohne dass die Flächen Rechtecke sind"},
          "Ein Quader hat 6 Flächen, die alle Rechtecke sind und im rechten Winkel zusammenstoßen. Beim Würfel sind alle 6 Flächen Quadrate, und ein Quadrat ist ein Rechteck mit gleich langen Seiten. Die Winkel sind rechte Winkel. Also ist der Würfel ein Quader. Nur die Zahlen der Flächen, Kanten und Ecken genügen nicht: Ein schiefer Körper kann dieselben Zahlen haben.")["idee"] = "begruenden|ist der Würfel ein Quader: Rechtecke und rechte Winkel"

# ---------------- oberflaeche (VT5-116 bis 120) ----------------
B.luecken("oberflaeche", "sicherung", 3, "transfer", None,
          "Ein Quader hat einen quadratischen Boden mit der Seitenlänge 3 cm und ist 11 cm hoch. Ein Würfel hat die Kantenlänge 6 cm. Wie groß ist die Oberfläche des Quaders? Um wie viele cm² ist die Oberfläche des Würfels größer?",
          "Oberfläche des Quaders: □ cm², Unterschied: □ cm²", [150, 66], ["2 · (3 · 3 + 3 · 11 + 3 · 11)", "6 · 6 · 6 − 150"],
          [(1, 141, "3 · 3 + 4 · 3 · 11", "den Deckel vergessen"),
           (1, 99, "3 · 3 · 11", "Länge mal Breite mal Höhe gerechnet"),
           (2, 216, "6 · 6 · 6", "die Oberfläche des Würfels genannt, nicht den Unterschied"),
           (2, 366, "216 + 150", "die beiden Oberflächen addiert statt den Unterschied gebildet")],
          "Boden und Deckel: 2 · 3 · 3 = 18 cm². Die vier Seiten sind je 3 · 11 = 33 cm², zusammen 4 · 33 = 132 cm². Oberfläche des Quaders: 18 + 132 = 150 cm². Würfel: 6 Quadrate zu 6 · 6 = 36 cm², zusammen 216 cm². Unterschied: 216 − 150 = 66 cm².")["idee"] = "vergleich|Oberfläche eines Quaders berechnen und mit der eines Würfels vergleichen"
B.luecken("oberflaeche", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Quader ist 6 cm lang, 4 cm breit und 3 cm hoch. Ein Kind berechnet die Oberfläche.\n" +
          "Zeile 1: Ein Quader hat 6 Flächen.\nZeile 2: Beim Würfel rechnet man O = 6 · a · a.\nZeile 3: Hier gilt das auch: O = 6 · 6 · 4 = 144 cm².\nZeile 4: Die Oberfläche ist 144 cm².\n" + ZF + "wie groß ist die Oberfläche richtig?",
          "Fehler in Zeile □, Oberfläche □ cm²", [3, 108], ["3", "2 · (6 · 4 + 6 · 3 + 4 · 3)"],
          [(1, 2, "2", "Zeile 2 gewählt, aber für den Würfel stimmt die Formel"),
           (2, 144, "6 · 6 · 4", "mit der Würfel-Formel gerechnet"),
           (2, 54, "6 · 4 + 6 · 3 + 4 · 3", "jede der drei Flächen nur einmal gezählt")],
          "Zeile 3 ist falsch: 6 · a · a gilt nur, wenn alle 6 Flächen gleich groß sind. Der Quader hat drei verschiedene Flächenpaare: 2 · 6 · 4 = 48, 2 · 6 · 3 = 36 und 2 · 4 · 3 = 24. Zusammen 108 cm².")["idee"] = "fehler|Fehler-Detektiv: Würfel-Formel auf einen Quader angewendet"
B.auswahl("oberflaeche", "korrektur", 2, "begruenden", "verfahren_waehlen",
          "Ein Quader ist 5 cm lang, 3 cm breit und 2 cm hoch. Welche Rechnung gibt seinen Oberflächeninhalt?",
          ["2 · 5 · 3 + 2 · 5 · 2 + 2 · 3 · 2, denn jedes Flächenpaar kommt zweimal vor.",
           "5 · 3 · 2, denn man multipliziert alle drei Kantenlängen miteinander.",
           "5 · 3 + 5 · 2 + 3 · 2, denn man addiert die drei verschiedenen Flächen einmal.",
           "6 · 5 · 5, denn ein Quader hat 6 gleich große Flächen."],
          0,
          {1: "mit dem Rauminhalt verwechselt: Alle Kanten malnehmen gibt keine Fläche",
           2: "jede der drei Flächen nur einmal gezählt; oben und unten, vorne und hinten, links und rechts gibt es je zweimal",
           3: "die Würfel-Formel benutzt, obwohl die Flächen verschieden groß sind"},
          "Ein Quader hat drei Flächenpaare: oben und unten 2 · 5 · 3, vorne und hinten 2 · 5 · 2, links und rechts 2 · 3 · 2. Man addiert alle drei Paare. Das sind 30 + 20 + 12 = 62 cm².")["idee"] = "verfahren|die Rechnung für alle sechs Flächen wählen"
tab(B.luecken("oberflaeche", "sicherung", 2, "darstellung", None,
              "Ein Quader ist 8 cm lang, 5 cm breit und 3 cm hoch. Die Tabelle zeigt die Flächenpaare. Wie groß sind die Flächen vorne und hinten zusammen? Und wie groß ist die ganze Oberfläche?",
              "vorne und hinten: □ cm², ganze Oberfläche: □ cm²", [48, 158], ["2 · 8 · 3", "2 · 8 · 5 + 2 · 8 · 3 + 2 · 5 · 3"],
              [(1, 24, "8 · 3", "nur eine der beiden Flächen gerechnet"),
               (2, 79, "158 : 2", "jede Fläche nur einmal gezählt"),
               (2, 128, "80 + 48", "die Flächen links und rechts vergessen")],
              "Vorne und hinten: 2 · 8 · 3 = 48 cm². Links und rechts: 2 · 5 · 3 = 30 cm². Oben und unten sind 80 cm². Zusammen: 80 + 48 + 30 = 158 cm²."), "darstellung|Tabelle der drei Flächenpaare ergänzen",
    ["Flächenpaar", "Anzahl", "Rechnung", "cm²"], [["oben und unten", "2", "8 · 5", "80"], ["vorne und hinten", "2", "8 · 3", "?"], ["links und rechts", "2", "5 · 3", "?"]])
B.zahl("oberflaeche", "test", 3, "rueckwaerts", "umkehren",
       "Ein Würfel hat eine Oberfläche von 150 cm². Ein Quader hat als Boden ein Quadrat, das genauso groß ist wie eine Fläche des Würfels. Der Quader ist 2 cm hoch. Wie groß ist die Oberfläche des Quaders?",
       90, "2 · (5 · 5 + 5 · 2 + 5 · 2)",
       [(50, "2 · 5 · 5", "nur Boden und Deckel gerechnet"),
        (70, "2 · 5 · 5 + 2 · 5 · 2", "nur zwei der vier Seitenflächen gezählt"),
        (150, "6 · 5 · 5", "die Oberfläche des Würfels genannt"),
        (25, "150 : 6", "die Fläche eines Quadrats genannt")],
       "Denkhilfe: Erst rückwärts auf die Würfelkante schließen, dann mit dem Quader weiterrechnen. Ein Würfel hat 6 gleich große Quadrate. Ein Quadrat hat 150 : 6 = 25 cm². Welche Zahl mal sich selbst gibt 25? 5 · 5 = 25. Die Kante ist 5 cm. Der Quader ist 5 cm lang, 5 cm breit und 2 cm hoch. Boden und Deckel: 2 · 5 · 5 = 50 cm². Die vier Seiten: 4 · 5 · 2 = 40 cm². Oberfläche: 50 + 40 = 90 cm².")["idee"] = "umkehr|von der Oberfläche auf die Würfelkante schließen, dann einen Quader berechnen"

# ---------------- sachaufgaben (VT5-121 bis 125) ----------------
B.luecken("sachaufgaben", "test", 3, "transfer", None,
          "Ein Kinderzimmer ist 6 m lang, 4 m breit und 3 m hoch. Angestrichen werden die vier Wände und die Decke, der Boden bleibt frei. Eine Tür (2 m²) und ein Fenster (3 m²) bekommen keine Farbe. Wie viele m² werden angestrichen? Ein Eimer Farbe reicht für 20 m². Wie viele Eimer muss man mindestens kaufen?",
          "angestrichen: □ m², Eimer: □", [79, 4], ["2 · 6 · 3 + 2 · 4 · 3 + 6 · 4 − 2 − 3", "3 + 1"],
          [(1, 84, "2 · 6 · 3 + 2 · 4 · 3 + 6 · 4", "Tür und Fenster nicht abgezogen"),
           (1, 103, "2 · 6 · 3 + 2 · 4 · 3 + 2 · 6 · 4 − 2 − 3", "Decke und Boden gestrichen, der Boden gehört nicht dazu"),
           (2, 3, "3", "79 : 20 abgerundet, dann bleibt ein Rest ungestrichen"),
           (2, 6, "6", "mit 103 m² gerechnet, 103 : 20 aufgerundet")],
          "Wände: 2 · 6 · 3 = 36 m² und 2 · 4 · 3 = 24 m². Decke: 6 · 4 = 24 m². Zusammen 84 m². Tür und Fenster fallen weg: 2 m² + 3 m² = 5 m². 84 − 5 = 79 m². 3 Eimer reichen für 60 m², das genügt nicht. 4 Eimer reichen für 80 m². Man braucht mindestens 4 Eimer.")["idee"] = "transfer|Zimmer: Wände und Decke, Tür und Fenster abziehen, dann Farbe einkaufen"
B.luecken("sachaufgaben", "korrektur", 2, "fehler", "fehler_detektiv",
          "Eine Holzkiste ist oben offen, sie hat keinen Deckel. Sie ist 50 cm lang, 30 cm breit und 20 cm hoch. Ein Kind berechnet das Holz.\n" +
          "Zeile 1: Boden: 50 · 30 = 1 500 cm².\nZeile 2: Vorne und hinten: 2 · 50 · 20 = 2 000 cm².\nZeile 3: Links und rechts: 2 · 30 · 20 = 1 200 cm².\nZeile 4: Mit Deckel (1 500 cm²) sind es 6 200 cm².\n" + ZF + "wie viel cm² Holz braucht man richtig?",
          "Fehler in Zeile □, Holz □ cm²", [4, 4700], ["4", "50 · 30 + 2 · 50 · 20 + 2 · 30 · 20"],
          [(1, 3, "3", "Zeile 3 gewählt, aber 2 · 30 · 20 = 1 200 stimmt"),
           (2, 6200, "4 700 + 1 500", "mit Deckel gerechnet, obwohl er fehlt"),
           (2, 3200, "2 000 + 1 200", "den Boden vergessen")],
          "Zeile 4 ist falsch: Die Kiste hat keinen Deckel, also zählt man ihn nicht. Es bleiben Boden und vier Wände: 1 500 + 2 000 + 1 200 = 4 700 cm².")["idee"] = "fehler|Fehler-Detektiv: den fehlenden Deckel mitgezählt"
B.auswahl("sachaufgaben", "korrektur", 2, "begruenden", None,
          "Ein Aquarium ist oben offen. Es ist 50 cm lang, 30 cm breit und 40 cm hoch. Ben rechnet das Glas mit 2 · 50 · 30 + 2 · 50 · 40 + 2 · 30 · 40. Sein Ergebnis ist zu groß. Warum?",
          ["Oben fehlt das Glas, denn deshalb darf man die Fläche 50 · 30 nur einmal rechnen.",
           "Der Boden braucht kein Glas, denn das Aquarium steht ja darauf.",
           "Die Wände zählt man nur einmal, denn sie liegen doppelt aufeinander.",
           "Das Ergebnis ist nicht zu groß, denn zu einem Aquarium gehören alle sechs Flächen."],
          0,
          {1: "geglaubt, der Boden brauche kein Glas; der Boden ist aber Glas",
           2: "geglaubt, die Wände lägen doppelt aufeinander",
           3: "die Frage nicht ernst genommen: Ein offenes Aquarium hat nur fünf Flächen"},
          "Ben hat alle sechs Flächen gerechnet: 2 · 50 · 30 sind Boden und Deckel zusammen. Das Aquarium hat aber keinen Deckel. Man rechnet die Fläche 50 · 30 nur einmal: 1 500 + 4 000 + 2 400 = 7 900 cm².")["idee"] = "gegenmeinung|warum die volle Oberfläche beim offenen Aquarium zu groß ist"
tab(B.luecken("sachaufgaben", "sicherung", 2, "darstellung", None,
              "Ein Schwimmbecken ist 10 m lang, 5 m breit und 2 m tief. Es ist oben offen. Innen werden Boden und Wände gefliest. Wie viel m² sind die langen Wände zusammen? Und wie viel m² werden insgesamt gefliest?",
              "lange Wände: □ m², insgesamt: □ m²", [40, 110], ["2 · 10 · 2", "10 · 5 + 2 · 10 · 2 + 2 · 5 · 2"],
              [(1, 20, "10 · 2", "nur eine lange Wand gerechnet"),
               (2, 160, "110 + 50", "oben auch gefliest, obwohl das Becken offen ist"),
               (2, 90, "50 + 40", "die kurzen Wände vergessen")],
              "Lange Wände: 2 · 10 · 2 = 40 m². Kurze Wände: 2 · 5 · 2 = 20 m². Boden: 10 · 5 = 50 m². Oben ist offen. Zusammen: 50 + 40 + 20 = 110 m²."), "darstellung|Tabelle für ein offenes Becken ergänzen",
    ["Fläche", "Rechnung", "m²"], [["Boden", "10 · 5", "50"], ["lange Wände", "2 · 10 · 2", "?"], ["kurze Wände", "2 · 5 · 2", "?"], ["oben", "fehlt", "0"]])
B.zahl("sachaufgaben", "sicherung", 3, "rueckwaerts", "umkehren",
       "Eine Kiste ist oben offen und hat vier Wände. Der Boden ist ein Quadrat: 20 cm lang und 20 cm breit. Für Boden und vier Wände braucht man zusammen 1 200 cm² Holz. Rechne zuerst die Fläche des Bodens aus. Wie hoch ist die Kiste in cm?",
       10, "(1 200 − 20 · 20) : (4 · 20)",
       [(15, "1 200 : (4 · 20)", "den Boden nicht abgezogen"),
        (20, "(1 200 − 20 · 20) : (2 · 20)", "nur zwei Wände gerechnet"),
        (40, "(1 200 − 20 · 20) : 20", "nur eine Wand gerechnet")],
       "Denkhilfe: Erst das abziehen, was schon bekannt ist (den Boden). Dann bleibt der Rest für die gesuchte Größe. Der Boden hat 20 · 20 = 400 cm². Für die vier Wände bleiben 1 200 − 400 = 800 cm². Jede Wand ist 20 cm breit, zusammen sind es 4 · 20 = 80 cm Breite. Die Höhe ist 800 : 80 = 10 cm.")["idee"] = "umkehr|von der Holzfläche auf die Höhe der offenen Kiste schließen"

# ---------------- zusammengesetzt (VT5-126 bis 130) ----------------
B.zahl("zusammengesetzt", "test", 3, "transfer", None,
       "Acht gleiche Würfel mit der Kantenlänge 1 cm werden zuerst zu einem großen Würfel (2 mal 2 mal 2) geklebt. Dieselben acht Würfel werden dann umgebaut zu einem flachen Quader aus 2 mal 4 Würfeln, der auf dem Tisch liegt. Um wie viele cm² ist die Oberfläche des flachen Quaders größer als die des großen Würfels?",
       4, "(8 · 6 − 10 · 2) − (8 · 6 − 12 · 2)",
       [(0, "(8 · 6 − 10 · 2) − (8 · 6 − 10 · 2)", "für beide Körper 10 Klebestellen gezählt"),
        (8, "(8 · 6 − 8 · 2) − (8 · 6 − 12 · 2)", "beim Rechteck nur 8 Klebestellen gezählt"),
        (24, "8 · 6 − (8 · 6 − 12 · 2)", "die acht einzelnen Würfel (48) mit dem großen Würfel verglichen")],
       "Acht einzelne Würfel haben 8 · 6 = 48 Quadrate. Großer Würfel: Jeder der 8 Würfel berührt 3 Nachbarn, das sind 8 · 3 : 2 = 12 Klebestellen. 48 − 12 · 2 = 24 cm². Rechteck 2 mal 4: In jeder der 2 Reihen sind es 3 Klebestellen, das sind 6. Dazu kommen 4 Klebestellen zwischen den Reihen. Das sind 10 Klebestellen: 48 − 20 = 28 cm². B ist um 28 − 24 = 4 cm² größer.")["idee"] = "vergleich|Würfel und flaches Rechteck aus acht Würfeln vergleichen"
B.luecken("zusammengesetzt", "korrektur", 2, "fehler", "fehler_detektiv",
          "Zwei Würfel mit der Kantenlänge 3 cm werden mit einer Fläche zusammengeklebt. Ein Kind berechnet die Oberfläche.\n" +
          "Zeile 1: Ein Würfel hat O = 6 · 3 · 3 = 54 cm².\nZeile 2: Zwei Würfel haben 2 · 54 = 108 cm².\nZeile 3: Die Berührfläche ist 3 · 3 = 9 cm².\nZeile 4: Die Oberfläche ist 108 − 9 = 99 cm².\n" + ZF + "wie groß ist die Oberfläche richtig?",
          "Fehler in Zeile □, Oberfläche □ cm²", [4, 90], ["4", "108 − 2 · 9"],
          [(1, 3, "3", "Zeile 3 gewählt, aber 3 · 3 = 9 stimmt"),
           (2, 99, "108 − 9", "die Berührfläche nur einmal abgezogen"),
           (2, 117, "108 + 9", "die Berührfläche dazugezählt")],
          "Zeile 4 ist falsch: Bei den Würfeln verschwindet an der Klebestelle eine Fläche von jedem Würfel. Man zieht die Berührfläche zweimal ab: 108 − 2 · 9 = 90 cm².")["idee"] = "fehler|Fehler-Detektiv: Berührfläche nur einmal abgezogen"
B.zahl("zusammengesetzt", "korrektur", 2, "parameter", None,
       "Drei Würfel mit der Kantenlänge 1 cm sind in einer Reihe verklebt. Ein vierter Würfel wird an das Ende der Reihe geklebt. Um wie viele cm² wird die Oberfläche größer?",
       4, "6 − 2",
       [(6, "6", "den ganzen Würfel gezählt und die Klebestelle vergessen"),
        (5, "6 − 1", "nur eine der beiden Berührflächen abgezogen"),
        (2, "2", "nur die zwei verdeckten Quadrate genannt")],
       "Der neue Würfel hat 6 Quadrate. An der Klebestelle liegt eines von ihm auf dem Ende der Reihe, und das Ende der Reihe wird auch verdeckt: 2 Quadrate fallen weg. 6 − 2 = 4 cm² mehr.")["idee"] = "parameter|ein Würfel kommt an die Reihe dazu"
tab(B.luecken("zusammengesetzt", "sicherung", 2, "darstellung", None,
              "Würfel mit der Kantenlänge 1 cm liegen in einer Reihe. Die Tabelle zeigt die Oberfläche für 1, 2, 3 und 4 Würfel. Es kommt von Würfel zu Würfel immer gleich viel dazu. Welche Oberfläche hat die Reihe aus 4 Würfeln? Und die aus 6 Würfeln?",
              "4 Würfel: □ cm², 6 Würfel: □ cm²", [18, 26], ["4 · 6 − 3 · 2", "6 · 6 − 5 · 2"],
              [(1, 16, "14 + 2", "nur 2 dazugezählt statt 4"),
               (1, 24, "4 · 6", "die Klebestellen vergessen"),
               (2, 36, "6 · 6", "die Klebestellen vergessen"),
               (2, 20, "14 + 2 · 3", "bei jedem weiteren Würfel nur 2 cm² dazugezählt")],
              "Jeder neue Würfel macht die Oberfläche um 6 − 2 = 4 cm² größer. 3 Würfel haben 14 cm², 4 Würfel 14 + 4 = 18 cm², 5 Würfel 22 cm², 6 Würfel 26 cm². Probe: 6 · 6 − 5 · 2 = 26."), "darstellung|Reihe aus Würfeln: Tabelle fortsetzen",
    ["Zahl der Würfel", "1", "2", "3", "4"], [["Oberfläche in cm²", "6", "10", "14", "?"]])
B.auswahl("zusammengesetzt", "sicherung", 3, "begruenden", None,
          "Zwei Würfel werden mit einer Fläche zusammengeklebt. Warum zieht man die Berührfläche bei der Oberfläche zweimal ab?",
          ["Denn an der Klebestelle verschwindet je eine Fläche von jedem der beiden Würfel.",
           "Denn Flächen, die innen liegen, zählen doppelt so viel wie die außen.",
           "Denn dann ist die Oberfläche am Ende immer eine gerade Zahl.",
           "Denn die Berührfläche ist beim zweiten Würfel größer als beim ersten."],
          0,
          {1: "geglaubt, innen liegende Flächen zählten doppelt",
           2: "eine Regel über gerade Zahlen erfunden",
           3: "geglaubt, die beiden Flächen seien verschieden groß"},
          "Jeder der beiden Würfel hat an der Klebestelle eine Fläche, die nun innen liegt. Beide Flächen sind gleich groß und gehören nicht mehr zur Oberfläche. Darum zieht man die Berührfläche zweimal ab.")["idee"] = "begruenden|warum die Berührfläche zweimal abgezogen wird"

# ---------------- verstehen (VT5-131 bis 135) ----------------
B.auswahl("verstehen", "sicherung", 3, "begruenden", None,
          "Mia macht bei einem Würfel jede Kante dreimal so lang. Was passiert mit der Länge aller Kanten zusammen und mit der Oberfläche?",
          ["Die Länge aller Kanten wird dreimal so groß, die Oberfläche neunmal so groß, denn Kanten sind Längen und Flächen sind Länge mal Breite.",
           "Beides wird dreimal so groß, denn wenn jede Kante dreimal so lang ist, wird auch alles andere dreimal so groß.",
           "Beides wird neunmal so groß, denn bei einem Würfel muss man jede Zahl mit sich selbst malnehmen, auch bei den Kanten.",
           "Die Länge aller Kanten wird neunmal so groß, die Oberfläche dreimal so groß, denn bei Flächen zählt nur die Kante dreimal."],
          0,
          {1: "Länge und Fläche über einen Kamm geschoren: Die Oberfläche besteht aus Längen mal Längen",
           2: "auch die Länge aller Kanten mit sich selbst malgenommen",
           3: "die beiden Faktoren vertauscht"},
          "Prüfe mit einem Zahlenbeispiel. Kante 1 cm: alle Kanten 12 · 1 = 12 cm, O = 6 · 1 · 1 = 6 cm². Kante 3 cm: alle Kanten 12 · 3 = 36 cm, O = 6 · 3 · 3 = 54 cm². 36 : 12 = 3, aber 54 : 6 = 9. Die Kanten werden dreimal so lang, die Oberfläche wird neunmal so groß.")["idee"] = "zahlenbeispiel|Aussage über die Kante mit einem Beispiel prüfen"
B.luecken("verstehen", "korrektur", 2, "fehler", "fehler_detektiv",
          "Würfel A hat die Kantenlänge 3 cm, Würfel B die Kantenlänge 6 cm. Ein Kind berechnet die Oberfläche von Würfel B.\n" +
          "Zeile 1: Würfel A: O = 6 · 3 · 3 = 54 cm².\nZeile 2: B hat doppelte Kante, also doppelte Oberfläche.\nZeile 3: Würfel B: O = 2 · 54 = 108 cm².\nZeile 4: Würfel B hat die Oberfläche 108 cm².\n" + ZF + "wie groß ist die Oberfläche von Würfel B richtig?",
          "Fehler in Zeile □, Oberfläche von B □ cm²", [2, 216], ["2", "6 · 6 · 6"],
          [(1, 3, "3", "Zeile 3 gewählt, aber sie folgt aus Zeile 2"),
           (2, 108, "2 · 54", "die Oberfläche nur verdoppelt"),
           (2, 162, "3 · 54", "die Oberfläche nur verdreifacht")],
          "Zeile 2 ist falsch: Bei doppelter Kante wird jedes Quadrat doppelt so lang und doppelt so breit, also viermal so groß. Würfel B: 6 · 6 · 6 = 216 cm². Das ist das Vierfache von 54.")["idee"] = "fehler|Fehler-Detektiv: doppelte Kante, aber die Oberfläche nur verdoppelt"
B.auswahl("verstehen", "korrektur", 2, "begruenden", None,
          "Tom rechnet die Oberfläche eines Quaders mit den Kanten 2 cm, 3 cm und 4 cm so: 2 · 3 · 4 = 24 cm². Was stimmt?",
          ["Falsch, denn die sechs Flächen müssen addiert werden: Es sind 52 cm².",
           "Richtig, denn man muss die drei Kantenlängen miteinander malnehmen.",
           "Falsch, denn nur die Einheit stimmt nicht: Es müsste cm sein, die 24 bleibt.",
           "Richtig, denn die Oberfläche rechnet man mit Länge mal Breite mal Höhe."],
          0,
          {1: "mit dem Rauminhalt verwechselt",
           2: "geglaubt, nur die Einheit sei falsch",
           3: "Länge mal Breite mal Höhe als Formel für die Oberfläche benutzt"},
          "Länge mal Breite mal Höhe ist kein Flächeninhalt. Für die Oberfläche addiert man alle sechs Flächen: 2 · 2 · 3 = 12, 2 · 2 · 4 = 16 und 2 · 3 · 4 = 24. 12 + 16 + 24 = 52 cm².")["idee"] = "gegenmeinung|falsche Formel für die Oberfläche erkennen"
B.luecken("verstehen", "sicherung", 2, "parameter", None,
          "Ein Würfel hat die Kantenlänge 6 cm. Dann wird die Kante halbiert. Wie groß ist die Oberfläche des kleinen Würfels? Die Oberfläche des großen Würfels ist wievielmal so groß wie die des kleinen?",
          "kleiner Würfel: □ cm², großer Würfel ist □-mal so groß wie der kleine", [54, 4], ["6 · 3 · 3", "6 · 6 · 6 : (6 · 3 · 3)"],
          [(1, 108, "6 · 6 · 6 : 2", "die Oberfläche des großen Würfels nur halbiert"),
           (1, 18, "6 · 3", "für den kleinen Würfel nur 6 · 3 gerechnet"),
           (2, 2, "6 : 3", "nur die Kanten verglichen"),
           (2, 8, "2 · 2 · 2", "achtmal gerechnet, mit dem Rauminhalt verwechselt")],
          "Großer Würfel: O = 6 · 6 · 6 = 216 cm². Kleiner Würfel mit Kante 3 cm: O = 6 · 3 · 3 = 54 cm². 216 : 54 = 4. Die Oberfläche des großen Würfels ist viermal so groß.")["idee"] = "parameter|Kante halbieren: die Oberfläche wird viertel so groß"
B.luecken("verstehen", "test", 3, "transfer", "anwenden",
          "Lena sagt: „Sind bei zwei Quadern alle Kanten zusammen gleich lang, haben sie dieselbe Oberfläche.“ Quader A ist 6 cm lang, 2 cm breit, 2 cm hoch. Quader B ist 4 cm lang, 3 cm breit, 3 cm hoch. Wie lang sind alle Kanten von A zusammen? Wie groß ist die Oberfläche von A? Und die von B?",
          "Kanten von A: □ cm, O von A: □ cm², O von B: □ cm²", [40, 56, 66], ["4 · (6 + 2 + 2)", "2 · (6 · 2 + 6 · 2 + 2 · 2)", "2 · (4 · 3 + 4 · 3 + 3 · 3)"],
          [(1, 10, "6 + 2 + 2", "nur eine Kante jeder Sorte addiert"),
           (2, 24, "6 · 2 · 2", "alle Kanten miteinander malgenommen"),
           (2, 28, "6 · 2 + 6 · 2 + 2 · 2", "jede der drei Flächen nur einmal gezählt"),
           (3, 36, "4 · 3 · 3", "alle Kanten miteinander malgenommen")],
          "Kanten von B: 4 · (4 + 3 + 3) = 40 cm, also gleich viel wie bei A. Oberfläche A: 2 · (12 + 12 + 4) = 56 cm². Oberfläche B: 2 · (12 + 12 + 9) = 66 cm². 56 ist nicht 66. Lenas Satz ist falsch, die zwei Quader sind ein Gegenbeispiel.")["idee"] = "gegenbeispiel|zwei Quader mit gleicher Kantenlänge, aber verschiedener Oberfläche"
