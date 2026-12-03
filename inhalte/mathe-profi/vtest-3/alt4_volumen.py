"""Änderungen messen.volumen nach Werkstatt-Urteil 1368 (einmalig ausführen)."""
from alt4_anwenden import *

# Test quader: zwei Schritte (Einheiten angleichen, gleiches Volumen wie ein Würfel, Kante suchen)
blk(V, "Bei einem Quader wird die Länge verdoppelt, die Breite verdreifacht", '''
B.zahl("quader", "test", 3, "umkehr", "umkehren",
       "Ein Quader ist 9 dm lang, 30 cm breit und 10 cm hoch. Ein Würfel hat dasselbe Volumen. Wie lang ist die Kante des Würfels in cm?",
       30, "3 · 10",
       [(3, "9 · 3 · 1 : 9", "die Kante in dm statt in cm angegeben"),
        (90, "9 · 10", "die Länge des Quaders (9 dm) als Würfelkante genommen und in cm umgerechnet"),
        (2700, "9 · 30 · 10", "die Maße ohne Umrechnen malgenommen und das Volumen als Kante angegeben")],
       "Erst alle Kanten in dm: 9 dm, 3 dm, 1 dm. Volumen 9 · 3 · 1 = 27 dm³. Beim Würfel gilt V = a · a · a, und 3 · 3 · 3 = 27, also a = 3 dm = 30 cm. Probe: 30 · 30 · 30 = 27 000 cm³ = 90 · 30 · 10.", einheit="cm")
''')
idee(1, "umkehr|Quader mit gemischten Einheiten, Würfel mit gleichem Volumen, Kante gesucht")

# Test liter: cm³ = ml nutzen, Hälfte, Gläser zählen
blk(V, "Ein würfelförmiger Behälter fasst genau einen Liter", '''
B.zahl("liter", "test", 3, "verknuepfen", "bruecke",
       "Ein Becken ist innen 60 cm lang, 50 cm breit und 40 cm hoch und zur Hälfte mit Wasser gefüllt. Wie viele Gläser mit je 250 ml kann man damit füllen?",
       240, "60 · 50 · 40 : 2 : 250",
       [(480, "60 · 50 · 40 : 250", "das ganze Becken gerechnet, die Hälfte vergessen"),
        (0.24, "60 : 250", "die Liter durch die Milliliter geteilt, ohne umzurechnen"),
        (2400, "60 · 50 · 40 : 2 : 25", "250 ml als 25 ml gerechnet")],
       "Das Becken hat 60 · 50 · 40 = 120 000 cm³. Die Hälfte sind 60 000 cm³, und 1 cm³ ist 1 ml, also 60 000 ml. 60 000 : 250 = 240 Gläser. Kontrolle: 60 000 cm³ = 60 dm³ = 60 l, und 4 Gläser sind 1 l: 4 · 60 = 240.")
''')
idee(8, "bruecke|Becken zur Hälfte gefüllt, Gläser in ml (cm³ gleich ml)")

# Test rueckwaerts: echt rückwärts (Höhe aus Volumen), zwei Schritte
blk(V, "Ein Aquarium hat innen eine Grundfläche von 8 dm mal 5 dm und enthält 48 Liter", '''
B.zahl("rueckwaerts", "test", 3, "umkehr", "umkehren",
       "Ein Aquarium hat innen eine Grundfläche von 8 dm mal 5 dm. Das Wasser steht 3 dm hoch. Dann werden noch 80 Liter hineingegossen. Wie hoch steht das Wasser danach in dm?",
       5, "(8 · 5 · 3 + 80) : (8 · 5)",
       [(2, "80 : (8 · 5)", "nur die Höhe der neuen 80 Liter berechnet, die alte Höhe 3 dm vergessen"),
        (13, "3 + 80 : 8", "durch eine Kante statt durch die ganze Grundfläche geteilt"),
        (200, "8 · 5 · 3 + 80", "das Gesamtvolumen in Litern als Höhe angegeben")],
       "Grundfläche 8 · 5 = 40 dm². Schon drin: 40 · 3 = 120 dm³ = 120 l. Danach 120 + 80 = 200 l = 200 dm³. Rückwärts: Höhe = 200 : 40 = 5 dm. Kürzer: 80 l machen 80 : 40 = 2 dm mehr, also 3 + 2 = 5 dm.", einheit="dm")
''')
idee(15, "umkehr|Wasser steht schon, Zugießen, neue Füllhöhe gesucht")

# 027: Becken zu Beginn leer
ers(V, "Ein quaderförmiges Becken, das überall gleich breit ist, wird mit gleichmäßigem Zufluss gefüllt, das Wasser steigt in jeder Stunde gleich viel. Nach 2 Stunden steht das Wasser 30 cm hoch. Wann steht es 90 cm hoch?",
    "Ein leeres quaderförmiges Becken wird mit gleichmäßigem Zufluss gefüllt: Das Wasser steigt in jeder Stunde gleich viel. Nach 2 Stunden steht es 30 cm hoch. Wann steht es 90 cm hoch?")
# Denkhilfen Rückwärts (Korrektur 016, 017, 018)
ers(V, '"Zeile 3 ist falsch: Aus 28 · h = 308 folgt h = 308 : 28 = 11. Die Höhe ist 11 cm.")',
    '"Zeile 3 ist falsch: Aus 28 · h = 308 folgt h = 308 : 28 = 11. Die Höhe ist 11 cm. Denkhilfe: Schreibe zuerst die Vorwärts-Rechnung auf (Grundfläche mal Höhe gibt das Volumen) und kehre sie um: Teilen macht das Malnehmen rückgängig. Probe: 28 · 11 = 308.")')
ers(V, '"V = Länge · Breite · Höhe, also Höhe = V : (Länge · Breite) = 1 200 : 100 = 12 cm. Die Klammer ist nötig.")',
    '"V = Länge · Breite · Höhe, also Höhe = V : (Länge · Breite) = 1 200 : 100 = 12 cm. Die Klammer ist nötig, denn durch beide Kanten zusammen wird geteilt. Denkhilfe: Frage dich, welche Rechnung das Volumen erzeugt hat, und kehre sie um. Probe: 20 · 5 · 12 = 1 200.")')
ers(V, '"Höhe = Volumen : Grundfläche. A: 120 : 24 = 5 cm, B: 120 : 40 = 3 cm. A ist höher.")',
    '"Höhe = Volumen : Grundfläche. A: 120 : 24 = 5 cm, B: 120 : 40 = 3 cm. A ist höher. Denkhilfe: Bei gleichem Volumen braucht die größere Grundfläche weniger Höhe. Probe: 24 · 5 = 40 · 3 = 120.")')

gx(1, "next(a for a in range(1, 100) if a ** 3 == 9 * 3 * 1) * 10")   # Kante a mit a³ = 9 dm · 3 dm · 1 dm, in cm
gx(8, "F(60 * 50 * 40, 2) / 250")                                      # 1 cm³ = 1 ml
gx(15, "F(8 * 5 * 3 + 80, 8 * 5)")                                     # (Volumen vorher + 80 dm³) : Grundfläche
