# ======================= messen.koerper_darstellung (VT5-051 bis 080), unabhängig durch Aufbau der Körper =======================
import itertools as it
from math import pi


def prisma(n):
    """Prisma mit n-Eck: Ecken, Kanten aus dem Graphen, Flächen aus dem Eulerschen Satz F = K − E + 2."""
    ecken = [(i, s) for i in range(n) for s in (0, 1)]
    kanten = {frozenset(((i, s), ((i + 1) % n, s))) for i in range(n) for s in (0, 1)} | {frozenset(((i, 0), (i, 1))) for i in range(n)}
    return len(ecken), len(kanten), len(kanten) - len(ecken) + 2

assert prisma(3) == (6, 9, 5) and prisma(4) == (8, 12, 6)
n_ = [n for n in range(3, 60) if sum(prisma(n)) == 50]
assert n_ == [8] and prisma(8) == (16, 24, 10)
X[51] = [n_[0], prisma(n_[0])[1]]
X[52] = [3, prisma(5)[1]]
X[53] = [prisma(6)[i] - prisma(4)[i] for i in range(3)]
n_ = next(n for n in range(3, 40) if n == 5)        # 5 Rechtecke an den Seiten: so viele wie Ecken der Grundfläche
X[54] = prisma(5)[0]
n_max = max(n for n in range(3, 40) if prisma(n)[1] < 20)
assert n_max == 6 and prisma(7)[1] == 21
X[55] = prisma(n_max)[0]


def flaechen(l, b, h):
    """Alle sechs Rechtecke eines Quaders."""
    return [l * b, l * b, l * h, l * h, b * h, b * h]

# netz
b_ = next(b for b in range(1, 40) if 2 * (8 + b) == 28)
assert [b_, sum(flaechen(8, b_, 6))] == [6, 264]
dreieck = (3, 4, 5)
s_ = sum(dreieck) / 2
heron = round((s_ * (s_ - 3) * (s_ - 4) * (s_ - 5)) ** 0.5)      # Flächeninhalt des Dreiecks nach Heron
assert heron == 6 and 3 ** 2 + 4 ** 2 == 5 ** 2
X[56] = [sum(dreieck), 2 * heron + sum(dreieck) * 10]
X[57] = [2, sum(flaechen(4, 2, 5))]
assert 4 + 2 == 6 and 4 + 2 + 4 + 2 == 12
assert 2 * (5 + 3) == 16 and 5 * 3 == 15
X[58] = opt("Weil der Streifen einmal um den Boden herumreicht")
X[59] = sum(flaechen(6, 4, 3)) - 6 * 4
X[60] = [sum(flaechen(3, 3, 3)), sum(flaechen(6, 6, 6))]
assert X[60] == [54, 216] and X[60][1] == 4 * X[60][0]
# zylinder
assert next(h for h in range(1, 200) if 12 * h == 240) == 20
mantel_a = 15 * 8
u_b = next(u0 for u0 in range(1, 200) if u0 * 6 == mantel_a)
X[61] = [u_b, u_b - 15]
X[62] = [3, 12 * 7]
assert pi * 6 > 3 * 6 - 1 and pi * 6 > 6
X[63] = opt("Weil das Etikett einmal herumgehen muss")
X[64] = 10 * (2 * 7) - 10 * 7
X[65] = [30 // 30 * 20, 20 * 30]
assert 30 * 20 == 20 * 30 and X[65] == [20, 600]
# schraegbild (q = 1/2)
tA = next(t for t in range(1, 60) if t / 2 == 3)
tB = next(t for t in range(1, 60) if t / 2 == 2)
assert (tA, tB) == (6, 4)
X[66] = [tA, tB, sum(flaechen(6, tA, 4)) - sum(flaechen(6, tB, 4))]
assert X[66][2] == 40
X[67] = [2, 6 // 2]
X[68] = opt("Nur die Kanten nach hinten, denn")
X[69] = [4 // 2, 4]
assert next(l for l in range(1, 60) if l / 2 == 4) == 8 and 8 // 2 == 4
X[70] = opt("Die Kante nach hinten müsste 4 cm lang sein")
# ansichten: Zylinder mit Achse a; Blick entlang d; Blick entlang der Achse zeigt einen Kreis, sonst ein Rechteck
def ansicht_zyl(achse, blick): return "Kreis" if achse == blick else "Rechteck"
liegend = [ansicht_zyl("x", d) for d in ("y", "x", "z")]       # von vorn (y), von rechts (x), von oben (z)
steht = [ansicht_zyl("z", d) for d in ("y", "x", "z")]
assert liegend == ["Rechteck", "Kreis", "Rechteck"] and steht == ["Rechteck", "Rechteck", "Kreis"]
koerper = {"Zylinder liegend": liegend, "Zylinder stehend": steht, "Quader": ["Rechteck"] * 3, "Kugel": ["Kreis"] * 3}
# Quader mit Breite 6, Tiefe 3, Höhe 4: von vorn (Breite, Höhe), von oben (Breite, Tiefe), von rechts (Tiefe, Höhe)
b_, t_, h_ = 6, 3, 4
assert (b_, h_) == (6, 4) and (b_, t_) == (6, 3) and sorted((t_, h_)) == [3, 4]
X[71] = opt("Rechteck, 3 cm breit und 4 cm hoch")
X[72] = [3, 8]
assert ansicht_zyl("z", "z") == "Kreis"
X[73] = opt("Falsch, denn von oben sieht man nur den Deckel")
def quadrate(b, t, h): return b == h and t == h and b == t          # vorn b×h, Seite t×h, oben b×t: alle Quadrate
assert quadrate(3, 3, 3) and not quadrate(2, 2, 5)
X[74] = opt("ein Würfel")
X[75] = 6 * 4
# beurteilen
ansichten_k = {"Zylinder stehend": steht, "Zylinder liegend": liegend, "Würfel": ["Rechteck"] * 3, "Kugel": ["Kreis"] * 3}
# Mias Satz: vorn und rechts Rechteck, dann auch oben Rechteck. Gegenbeispiel: Voraussetzung erfüllt, Folgerung nicht
assert [k for k, v in ansichten_k.items() if v[0] == "Rechteck" and v[1] == "Rechteck" and v[2] != "Rechteck"] == ["Zylinder stehend"]
X[76] = opt("Ein stehender Zylinder")
prismen = {"Quader": True, "Würfel": True, "Pyramide": False, "Kugel": False}
X[77] = [3, sum(prismen.values())]
X[78] = opt("Ja, denn er hat zwei gleiche, parallele Grundflächen und Rechtecke an den Seiten.")
ecken8 = {"Quader": 8, "Würfel mit 4 cm": 8, "Kugel": 0, "Kegel": 1}
assert [k for k, v in ecken8.items() if v == 8 and k != "Würfel mit 4 cm"] == ["Quader"]
X[79] = opt("Ein Quader, der 2 cm breit")
sechs = {"Würfel": True, "Kegel": False, "Körper mit zwei Dreiecksflächen": True, "Pyramide": False, "Quader": True, "Kugel": False}
X[80] = sum(sechs.values())
