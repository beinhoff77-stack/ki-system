"""Änderungen funktionen.grundbegriffe nach Werkstatt-Urteil 1368 (einmalig ausführen)."""
from alt4_anwenden import *

# ---- Test mengen (064): zu den Werten die möglichen Stellen finden und zählen
blk(G, "Eine Funktion ordnet jedem der 28 Kinder einer Klasse", '''
B.zahl("mengen", "test", 3, "umkehr", "umkehren",
       "Die Funktion f(x) = x² hat die Wertemenge W = {1; 4; 9}. In der Definitionsmenge D stehen nur ganze Zahlen. Wie viele Zahlen kann D höchstens enthalten?",
       6, "2 · 3",
       [(3, "6 : 2", "nur die positiven Stellen gezählt"),
        (7, "2 · 3 + 1", "die Stelle 0 mitgezählt, obwohl f(0) = 0 nicht in W liegt")],
       "Man sucht zu jedem Wert die Stellen: x² = 1 gilt für 1 und −1, x² = 4 für 2 und −2, x² = 9 für 3 und −3. Das sind 3 · 2 = 6 Stellen. Die Stelle 0 gehört nicht dazu, weil f(0) = 0 nicht in W liegt. Probe: f(−3) = (−3)² = 9.")
''')
idee(64, "umkehr|Wertemenge von x² gegeben, mögliche Stellen suchen und zählen")

# ---- Test stelle (071): Stelle aus dem Preis, dann Preis an neuer Stelle
blk(G, "Für f(x) = 3x − 5 ist der Funktionswert an einer Stelle a", '''
B.zahl("stelle", "test", 3, "verknuepfen", "bruecke",
       "Ein Taxi kostet t(x) = 2x + 3 Euro bei x Kilometern. Anna zahlt 21 €. Ben fährt 4 km weiter als Anna. Wie viel Euro zahlt Ben?",
       29, "21 + 2 · 4",
       [(25, "21 + 4", "die 4 km direkt zum Preis addiert"),
        (53, "2 · (21 + 4) + 3", "den Preis 21 als Stelle eingesetzt"),
        (9, "(21 − 3) : 2", "nur Annas Strecke berechnet")],
       "Erst Annas Strecke: 2x + 3 = 21, also 2x = 18 und x = 9 km. Ben fährt 9 + 4 = 13 km. Dann t(13) = 2 · 13 + 3 = 29 €. Kürzer: 4 km mehr kosten 4 · 2 = 8 € mehr, also 21 + 8 = 29 €.", einheit="€")
''')
idee(71, "verknuepfen|Preis gegeben, Stelle suchen, neue Strecke, neuer Preis")

# ---- Test graph_lesen (078) mit gezeichnetem Graphen
blk(G, "Auf dem Graphen einer Funktion f liegen die Punkte (0 | 9)", '''
B.zahl("graph_lesen", "test", 3, "umkehr", "umkehren",
       "Der Graph einer Funktion f ist gezeichnet. Für wie viele der sieben Stellen x = 0, 1, 2, 3, 4, 5, 6 ist f(x) kleiner als f(1)?",
       3, "7 − 4",
       [(5, "7 − 2", "auch die Stellen mit gleichem oder größerem Wert wie bei x = 1 teilweise mitgezählt: die Stellen 1 und 5 mit Wert 4 dazugenommen"),
        (4, "7 − 3", "die Stelle x = 1 selbst mitgezählt"),
        (1, "7 − 6", "nur den kleinsten Wert gezählt")],
       "Am Graphen liest man f(1) = 4 ab. Kleiner als 4 ist der Graph bei x = 2 (Wert 1), x = 3 (Wert 0) und x = 4 (Wert 1). Das sind 3 Stellen. Bei x = 0 und x = 6 liegt der Graph bei 9, bei x = 1 und x = 5 genau bei 4.")["aufgabe"]["f"]["grafik"] = {"typ": "koordinaten", "x": [0, 6], "y": [0, 10], "schritt_x": 1, "schritt_y": 1, "name_x": "x", "name_y": "y", "label": "Graph einer Funktion f", "graphen": [{"art": "poly", "k": [9, -6, 1], "bereich": [0, 6], "name": "f", "name_x": 5.4}]}
''')
idee(78, "groessenvergleich|am gezeichneten Graphen Stellen mit f(x) kleiner als f(1) zählen")

# ---- 079: Gerade gezeichnet, nach links verlängern
blk(G, "Eine Funktion hat diese Wertetabelle: x = 1, 3, 5, 7", '''
B.zahl("graph_lesen", "korrektur", 2, "darstellung", None,
       "Der Graph einer Funktion f ist eine Gerade, die erst ab x = 1 gezeichnet ist. Welchen Funktionswert hat f an der Stelle x = 0?",
       7, "5 + 2",
       [(5, "5", "den ersten gezeichneten Wert als Wert an der Stelle 0 genommen"),
        (9, "5 + 4", "den Zuwachs für zwei Schritte statt für einen Schritt nach links angesetzt (y steigt um 4 statt um 2)"),
        (3, "5 − 2", "in die falsche Richtung weitergerechnet: y fällt nach rechts, also steigt y nach links")],
       "Am Graphen liest man (1 | 5) und (3 | 1) ab. Pro 2 Schritte nach rechts sinkt y um 4, also pro Schritt um 2. Von x = 1 geht man einen Schritt nach links, dabei steigt y um 2: 5 + 2 = 7. Es gilt y = −2x + 7, und f(0) = 7.")["aufgabe"]["f"]["grafik"] = {"typ": "koordinaten", "x": [0, 8], "y": [-8, 8], "schritt_x": 1, "schritt_y": 2, "name_x": "x", "name_y": "y", "label": "Gerade ab x = 1", "graphen": [{"art": "linear", "m": -2, "t": 7, "bereich": [1, 7], "name": "f", "name_x": 6}]}
''')
idee(79, "darstellung|am Graphen der Geraden nach links weiterlesen")

# ---- 081: zwei Geraden gezeichnet, Abstand bleibt gleich
blk(G, "Zwei Funktionen haben diese Wertetabellen.", '''
B.zahl("graph_lesen", "korrektur", 2, "darstellung", None,
       "Die Graphen von f und g sind Geraden, die nur für x von 0 bis 3 gezeichnet sind. Wie groß ist der Unterschied f(10) − g(10)?",
       4, "(1 + 2 · 10) − (−3 + 2 · 10)",
       [(-4, "(−3 + 2 · 10) − (1 + 2 · 10)", "g(10) minus f(10) gerechnet"),
        (2, "1 − (−1)", "f(0) mit g(1) verglichen, also verschiedene Stellen"),
        (21, "1 + 2 · 10", "nur f(10) angegeben")],
       "Am Graphen liest man f(0) = 1, f(1) = 3 und g(0) = −3, g(1) = −1 ab. Beide steigen je Schritt in x um 2, die Geraden laufen parallel. Also ist f(10) = 1 + 2 · 10 = 21 und g(10) = −3 + 2 · 10 = 17. Der Unterschied ist 21 − 17 = 4, genauso groß wie bei x = 0.")["aufgabe"]["f"]["grafik"] = {"typ": "koordinaten", "x": [0, 4], "y": [-4, 8], "schritt_x": 1, "schritt_y": 1, "name_x": "x", "name_y": "y", "label": "Zwei Geraden f und g", "graphen": [{"art": "linear", "m": 2, "t": 1, "bereich": [0, 3], "name": "f", "name_x": 2.6}, {"art": "linear", "m": 2, "t": -3, "bereich": [0, 3], "name": "g", "name_x": 2.6}]}
''')
idee(81, "groessenvergleich|zwei gezeichnete Geraden, Unterschied bleibt gleich")

# ---- Test punkt_graph (085): Parameter aus Punkten bestimmen, y-Achsenabschnitte vergleichen
blk(G, "Welche der folgenden Funktionen hat die beiden Punkte", '''
B.zahl("punkt_graph", "test", 3, "verknuepfen", "bruecke",
       "Der Punkt P(3 | 11) liegt auf dem Graphen von f(x) = 2x + b, der Punkt Q(−2 | 7) auf dem Graphen von g(x) = x² + c. Um wie viel ist f(0) größer als g(0)?",
       2, "(11 − 2 · 3) − (7 − (−2) · (−2))",
       [(4, "11 − 7", "die y-Koordinaten der Punkte verglichen statt f(0) und g(0)"),
        (5, "11 − 3 − 3", "b ohne den Faktor 2 bestimmt: 11 − 3 = 8"),
        (-6, "(11 − 2 · 3) − (7 + (−2) · (−2) · 2 − 4 + 4 + 4)", "(−2)² als −4 gerechnet: c = 7 + 4 = 11")],
       "Weil P auf f liegt, gilt 11 = 2 · 3 + b, also b = 5 und f(0) = 5. Weil Q auf g liegt, gilt 7 = (−2)² + c = 4 + c, also c = 3 und g(0) = 3. Der Unterschied ist 5 − 3 = 2.")
''')
idee(85, "bruecke|Parameter aus zwei Punkten bestimmen, Werte bei x = 0 vergleichen")

# ---- 089: Sachzusammenhang, gleicher Preis
blk(G, "Der Punkt S(4 | c) liegt auf dem Graphen von f(x) = 3x − 2", '''
B.zahl("punkt_graph", "sicherung", 3, "transfer", "anwenden",
       "Tarif A kostet K(x) = 6 + 2x Euro, Tarif B kostet L(x) = 4x Euro bei x GB. Ein Punkt S liegt auf beiden Graphen. Wie viel Euro kosten beide Tarife dort?",
       12, "4 · ((6 − 0) : (4 − 2))",
       [(3, "(6 − 0) : (4 − 2)", "nur die Stelle x angegeben, nicht den Preis"),
        (6, "6", "die Grundgebühr von Tarif A als gemeinsamen Preis genommen"),
        (18, "6 + 2 · 6", "bei der falschen Stelle x = 6 gerechnet")],
       "Im gemeinsamen Punkt gilt K(x) = L(x), also 6 + 2x = 4x. Dann 6 = 2x und x = 3 GB. Der Preis ist L(3) = 4 · 3 = 12 € und K(3) = 6 + 2 · 3 = 12 €. Probe: beide Werte stimmen überein.", einheit="€")
''')
idee(89, "transfer|gemeinsamer Punkt zweier Tarifgraphen, gleicher Preis")

# ---- Test sachzusammenhang (092): selbst die Menge bestimmen
blk(G, "Tarif A kostet 5 € Grundgebühr und 2 € je GB. Tarif B kostet 11 €", '''
B.zahl("sachzusammenhang", "test", 3, "transfer", "anwenden",
       "Tarif A kostet 5 € Grundgebühr und 2 € je GB. Tarif B kostet 11 € Grundgebühr und 1 € je GB. Ab wie vielen GB (ganze Zahl) ist Tarif B billiger als Tarif A?",
       7, "(11 − 5) : (2 − 1) + 1",
       [(6, "(11 − 5) : (2 − 1)", "die Menge angegeben, bei der beide Tarife gleich viel kosten"),
        (3, "(11 − 5) : 2", "nur durch den Preis je GB von Tarif A geteilt")],
       "Tarif B hat 6 € mehr Grundgebühr, spart aber je GB 1 €. Nach 6 GB ist der Unterschied aufgebraucht: A kostet 5 + 2 · 6 = 17 €, B kostet 11 + 6 = 17 €. Erst bei 7 GB ist B billiger: A 19 €, B 18 €.", einheit="GB")
''')
idee(92, "zusammenhang|zwei Tarife, ab welcher Menge ist der andere billiger")

# ---- Fehler-Detektiv: kürzere Zeilen
ers(G, '"Tom bestimmt die Wertemenge von f(x) = x² − 4 mit D = {−2; −1; 0; 1; 2}.\\nZeile 1: Er berechnet f(−2) = 0, f(−1) = −3, f(0) = −4, f(1) = −3 und f(2) = 0.\\nZeile 2: Er schreibt die Funktionswerte der Reihe nach auf: 0; −3; −4; −3; 0.\\nZeile 3: Also sind die fünf aufgeschriebenen Werte alle verschieden und W hat fünf Zahlen.\\nZeile 4: Er sagt: W hat genauso viele verschiedene Werte wie D. "',
    '"Tom bestimmt die Wertemenge von f(x) = x² − 4 mit D = {−2; −1; 0; 1; 2}.\\nZeile 1: f(−2) = 0, f(−1) = −3, f(0) = −4, f(1) = −3, f(2) = 0.\\nZeile 2: Die Werte der Reihe nach: 0; −3; −4; −3; 0.\\nZeile 3: Die fünf Werte sind alle verschieden, W hat fünf Zahlen.\\nZeile 4: W hat genauso viele Werte wie D. "')
ers(G, '"Jan kennt für f(x) = 3x + 6 den Wert f(4) = 18 und sucht die Stelle x mit f(x) = 36.\\nZeile 1: Es ist f(4) = 3 · 4 + 6 = 18.\\nZeile 2: Es ist 36 = 2 · 18.\\nZeile 3: Weil 36 doppelt so groß ist wie 18, ist auch die gesuchte Stelle doppelt so groß wie 4: x = 8.\\nZeile 4: Die Stelle zu f(x) = 36 ist x = 8. "',
    '"Jan kennt für f(x) = 3x + 6 den Wert f(4) = 18 und sucht x mit f(x) = 36.\\nZeile 1: f(4) = 3 · 4 + 6 = 18.\\nZeile 2: Es ist 36 = 2 · 18.\\nZeile 3: Doppelter Wert, also doppelte Stelle: x = 2 · 4 = 8.\\nZeile 4: Die Stelle zu f(x) = 36 ist x = 8. "')
ers(G, '"Zeile 1: Ein Handytarif kostet 8 € Grundgebühr und 0,10 € je SMS.\\nZeile 2: Die Kosten für x SMS sind K(x) = 8 · x + 0,10.\\nZeile 3: Für 50 SMS gilt K(50) = 8 · 50 + 0,10 = 400,10 €.\\nZeile 4: Das ist ein teurer Tarif. "',
    '"Ein Handytarif kostet 8 € Grundgebühr und 0,10 € je SMS. Tom stellt einen Term auf.\\nZeile 1: x ist die Zahl der SMS.\\nZeile 2: K(x) = 8 · x + 0,10.\\nZeile 3: K(50) = 8 · 50 + 0,10 = 400,10 €.\\nZeile 4: Das ist ein teurer Tarif. "')
# ---- Denkhilfe Rückwärts (stelle)
ers(G, "Gesucht ist die Stelle t mit f(t) = 30, also 8 + 2t = 30. Dann 2t = 22 und t = 11 Minuten.", "Gesucht ist die Stelle t mit f(t) = 30, also 8 + 2t = 30. Dann 2t = 22 und t = 11 Minuten. Denkhilfe: Ist der Funktionswert gegeben und die Stelle gesucht, setzt man den Wert nicht ein, sondern löst die Gleichung rückwärts. Probe: f(11) = 8 + 22 = 30.")
