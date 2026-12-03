"""Änderungen geometrie.winkel nach Werkstatt-Urteil 1368 (einmalig ausführen)."""
from alt4_anwenden import *

# Test uhr: aus dem Drehwinkel des Stundenzeigers die Uhrzeit schließen, dann den Winkel zwischen den Zeigern bestimmen
blk(W, "Wie groß ist um 4:30 Uhr der kleinere Winkel zwischen den beiden Zeigern?", '''
B.zahl("uhr", "test", 3, "umkehr", "umkehren",
       "Um 12:00 Uhr stehen beide Zeiger oben. Seitdem hat sich der Stundenzeiger um 75° gedreht. Wie groß ist jetzt der kleinere Winkel zwischen den beiden Zeigern?",
       105, "180 − 75",
       [(75, "75", "den Drehwinkel des Stundenzeigers als Winkel zwischen den Zeigern angegeben"),
        (255, "180 + 75", "den Minutenzeiger bei 180° und den Stundenzeiger bei 75° addiert statt abgezogen"),
        (45, "75 − 30", "den Minutenzeiger bei 30° statt bei 180° angesetzt: 30 Minuten als 30° gerechnet")],
       "Der Stundenzeiger dreht sich 1° in 2 Minuten. 75° sind also 150 Minuten, das ist 2 Stunden 30 Minuten: Es ist 2:30 Uhr. Der Minutenzeiger steht auf der 6, das sind 6 · 30° = 180°. Der Winkel zwischen den Zeigern ist 180° − 75° = 105°. Probe: Um 2:30 Uhr steht der Stundenzeiger bei 2 · 30° + 15° = 75°.", einheit="°")
''')
idee(106, "umkehr|Drehwinkel des Stundenzeigers gegeben, Uhrzeit erschließen, Winkel zwischen den Zeigern")
gx(106, "min(abs(75 - 6 * (75 * 2 % 60)), 360 - abs(75 - 6 * (75 * 2 % 60)))")

# 111: nur volle Stunden, ein Vergleich statt vier verschiedener Uhrzeiten
blk(W, "Bei welcher der folgenden Uhrzeiten ist der kleinere Winkel", '''
B.auswahl("uhr", "sicherung", 2, "transfer", "anwenden",
          "Bei welcher der folgenden Uhrzeiten ist der kleinere Winkel zwischen den Zeigern am größten?",
          ["2:00 Uhr", "4:00 Uhr", "5:00 Uhr", "10:00 Uhr"],
          2,
          {0: "um 2:00 Uhr sind es nur 60°",
           1: "um 4:00 Uhr sind es 120°, weniger als die 150° um 5:00 Uhr",
           3: "um 10:00 Uhr den großen Winkel 300° als kleineren Winkel genommen: der kleinere Winkel ist 60°"},
          "Der Minutenzeiger steht auf der 12. 5:00 Uhr: 5 · 30° = 150°. 2:00 Uhr: 60°. 4:00 Uhr: 120°. 10:00 Uhr: 300°, der kleinere Winkel ist 360° − 300° = 60°.")
''')
idee(111, "groessenvergleich|volle Stunden, an welcher ist der kleinere Winkel am größten")
gx(111, 'opt("5:00 Uhr")')

# Test figuren (113): drei Teile mit Unterschieden, nicht mit gleichen Stücken lösbar
blk(W, "Der zweite Teilwinkel ist doppelt so groß wie der erste", '''
B.zahl("figuren", "test", 3, "transfer", "anwenden",
       "Von der Ecke A eines Rechtecks ABCD gehen zwei Linien ins Innere und teilen den rechten Winkel in drei Teile. Der zweite Teil ist 10° größer als der erste, der dritte 10° größer als der zweite. Wie groß ist der dritte Teil?",
       40, "(90 − 10 − 20) : 3 + 20",
       [(30, "90 : 3", "alle drei Teile gleich groß gerechnet"),
        (20, "(90 − 10 − 20) : 3", "den ersten Teil als Antwort angegeben"),
        (50, "(90 − 10) : 2 + 10", "nur zwei Teile angesetzt")],
       "Die drei Teile ergeben 90°. Der zweite Teil ist 10° größer als der erste, der dritte 10° + 10° = 20° größer als der erste. Zieht man diese Unterschiede ab (10° + 20° = 30°), bleiben drei gleich große Teile: (90° − 30°) : 3 = 20°. Der erste Teil ist 20°, der zweite 30°, der dritte 40°. Probe: 20° + 30° + 40° = 90°.", einheit="°")
''')
idee(113, "was_waere_wenn|rechter Winkel in drei Teile, jeder 10° größer als der vorige")
gx(113, "F(90 - 10 - 20, 3) + 20")

# 118: Gedankenanstoß zuerst
ers(W, '"Ein rechter Winkel wird in drei Teilwinkel geteilt, die nebeneinander liegen (jeder Teilwinkel ist größer als 0°). Welche Aussage gilt für jede solche Teilung?"',
    '"Was wäre, wenn alle drei Teilwinkel größer als 30° wären? Ein rechter Winkel wird in drei Teilwinkel geteilt, die nebeneinander liegen (jeder ist größer als 0°). Welche Aussage gilt für jede solche Teilung?"')
# 125: gezeichnete Schenkelstücke (die Schenkel selbst sind Strahlen)
ers(W, '"Winkel α hat die Größe 40° und Schenkel von 5 cm Länge, Winkel β hat die Größe 60° und Schenkel von 3 cm Länge. Welche Aussage stimmt?"',
    '"Winkel α hat die Größe 40°, seine gezeichneten Schenkelstücke sind 5 cm lang. Winkel β hat die Größe 60°, seine gezeichneten Schenkelstücke sind 3 cm lang. Welche Aussage stimmt?"')
ers(W, '"α ist größer als β, denn die Schenkel von α sind mit 5 cm länger als die von β mit 3 cm."', '"α ist größer als β, denn die gezeichneten Schenkelstücke von α sind mit 5 cm länger als die von β mit 3 cm."')
ers(W, '"α und β sind gleich groß, denn nur die Länge der Schenkel ist verschieden."', '"α und β sind gleich groß, denn nur die Länge der gezeichneten Schenkelstücke ist verschieden."')
ers(W, '"Man kann α und β nicht vergleichen, weil die Schenkel verschieden lang sind."', '"Man kann α und β nicht vergleichen, weil die gezeichneten Schenkelstücke verschieden lang sind."')
ers(W, "Die Schenkel kann man beliebig verlängern, ohne den Winkel zu ändern.", "Die Schenkel sind Strahlen ohne Ende; wie lang das gezeichnete Stück ist, ändert den Winkel nicht.")
# Fehler-Detektiv: kürzere Zeilen
ers(W, "Zeile 3: Alle vier Winkel ergeben zusammen 360°, also ist α = 360° − 100° − 100° − 100° = 60°.\\nZeile 4: Nachrechnen: 60° + 100° + 100° + 100° = 360°.", "Zeile 3: Zusammen 360°, also α = 360° − 3 · 100° = 60°.\\nZeile 4: Probe: 60° + 100° + 100° + 100° = 360°.")
ers(W, "Zeile 2: Der Stundenzeiger zeigt auf die 8, das sind 8 · 30° = 240° von der 12 aus.\\nZeile 3: Der kleinere Winkel zwischen den Zeigern ist also 240°.\\nZeile 4: Also bilden die Zeiger um 8:00 Uhr einen Winkel von 240°.", "Zeile 2: Der Stundenzeiger zeigt auf die 8: 8 · 30° = 240°.\\nZeile 3: Der kleinere Winkel ist also 240°.\\nZeile 4: Um 8:00 Uhr bilden die Zeiger 240°.")
ers(W, "Zeile 1: Der kleine Teil ist ein Stück, der große Teil sind drei gleich große Stücke.", "Zeile 1: Kleiner Teil: 1 Stück, großer Teil: 3 Stücke.")
