# ======================= messen.koerper_berechnung (VT5-111 bis 135), unabhängig durch Aufzählen/Probieren =======================
from fractions import Fraction as Fr
from itertools import product


def kanten(a, b, c):
    return 4 * (a + b + c)


def O(a, b, c):
    return 2 * (a * b + a * c + b * c)


def klebe(wuerfel):
    """Oberfläche eines Körpers aus Einheitswürfeln (Koordinaten): Seitenflächen zählen, die kein Nachbar verdeckt."""
    s = set(wuerfel)
    n = 0
    for (x, y, z) in s:
        for d in [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]:
            if (x + d[0], y + d[1], z + d[2]) not in s: n += 1
    return n


# quader
hh = [h for h in range(1, 100) if kanten(6, 6, h) == 80]
assert hh == [8]
X[111] = [hh[0], kanten(hh[0], hh[0], hh[0])]
assert X[111] == [8, 96]
assert 12 != 8 and 12 * 5 == 60
X[112] = [1, 12 * 5]
assert kanten(5, 5, 5) - kanten(4, 4, 4) == 12
X[113] = kanten(5, 5, 5) - kanten(4, 4, 4)
X[114] = [4 * 3, kanten(6, 3, 2)]
assert X[114][1] == 44
X[115] = opt("Ja, denn alle sechs Flächen sind Rechtecke")
# oberflaeche
assert O(3, 3, 11) == 150 and O(6, 6, 6) == 216
X[119] = [O(3, 3, 11), O(6, 6, 6) - O(3, 3, 11)]
assert O(6, 4, 3) == 108 and 6 * 6 * 4 == 144
X[117] = [3, O(6, 4, 3)]
assert O(5, 3, 2) == 62 and 2 * 5 * 3 + 2 * 5 * 2 + 2 * 3 * 2 == 62 and 5 * 3 * 2 != 62 and 5 * 3 + 5 * 2 + 3 * 2 != 62 and 6 * 5 * 5 != 62
X[118] = opt("2 · 5 · 3 + 2 · 5 · 2")
assert O(8, 5, 3) == 158 and 2 * 8 * 3 == 48
X[120] = [2 * 8 * 3, O(8, 5, 3)]
assert [a for a in range(1, 50) if O(a, a, a) == 150] == [5]
ka = [a for a in range(1, 50) if O(a, a, a) == 150][0]
assert O(ka, ka, 2) == 90 and 2 * 25 + 4 * 10 == 90
X[116] = O(ka, ka, 2)
# sachaufgaben
zimmer = 2 * 6 * 3 + 2 * 4 * 3 + 6 * 4 - (2 + 3)
assert zimmer == 79
eimer = next(n for n in range(1, 100) if 20 * n >= zimmer)
assert eimer == 4 and 20 * 3 < zimmer and 2 * 6 * 3 + 2 * 4 * 3 + 6 * 4 + 6 * 4 - 5 == 103 and next(n for n in range(1, 100) if 20 * n >= 103) == 6
X[121] = [zimmer, eimer]
offen = 50 * 30 + 2 * 50 * 20 + 2 * 30 * 20
assert offen == 4700 and O(50, 30, 20) == 6200 and O(50, 30, 20) - 50 * 30 == offen
X[122] = [4, offen]
assert O(50, 30, 40) - 50 * 30 == 7900 and 2 * 50 * 30 + 2 * 50 * 40 + 2 * 30 * 40 - 7900 == 50 * 30
X[123] = opt("Oben fehlt das Glas")
becken = 10 * 5 + 2 * 10 * 2 + 2 * 5 * 2
assert becken == 110
X[124] = [2 * 10 * 2, becken]
assert [h for h in range(1, 100) if 20 * 20 + 4 * 20 * h == 1200] == [10]
X[125] = 10
# zusammengesetzt
reihe = klebe([(i, 0, 0) for i in range(4)])
block = klebe([(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0)])
wuerfel = klebe([(i, j, k) for i in range(2) for j in range(2) for k in range(2)])
flach = klebe([(i, j, 0) for i in range(4) for j in range(2)])
assert (wuerfel, flach) == (24, 28)
X[126] = flach - wuerfel
a3 = O(3, 3, 3)
assert klebe([(i, j, k) for i in range(6) for j in range(3) for k in range(3)]) == O(6, 3, 3) and a3 == 54
assert 2 * a3 - 2 * 9 == O(6, 3, 3) == 90
X[127] = [4, 2 * a3 - 2 * 9]
assert klebe([(i, 0, 0) for i in range(4)]) - klebe([(i, 0, 0) for i in range(3)]) == 4
X[128] = klebe([(i, 0, 0) for i in range(4)]) - klebe([(i, 0, 0) for i in range(3)])
assert [klebe([(i, 0, 0) for i in range(n)]) for n in (1, 2, 3, 4, 6)] == [6, 10, 14, 18, 26]
X[129] = [klebe([(i, 0, 0) for i in range(4)]), klebe([(i, 0, 0) for i in range(6)])]
X[130] = opt("je eine Fläche von jedem")
# verstehen
assert O(1, 1, 1) == 6 and O(3, 3, 3) == 54 and Fr(54, 6) == 9 and O(3, 3, 3) != 3 * O(1, 1, 1)
assert kanten(3, 3, 3) == 3 * kanten(1, 1, 1) and O(3, 3, 3) == 9 * O(1, 1, 1)
X[134] = opt("Die Länge aller Kanten wird dreimal so groß")
assert O(6, 6, 6) == 216 and Fr(O(6, 6, 6), O(3, 3, 3)) == 4
X[132] = [2, O(6, 6, 6)]
assert O(2, 3, 4) == 52 and 2 * 3 * 4 == 24
X[133] = opt("Es sind 52 cm²")
assert O(3, 3, 3) == 54 and Fr(O(6, 6, 6), O(3, 3, 3)) == 4
X[135] = [O(3, 3, 3), Fr(O(6, 6, 6), O(3, 3, 3))]
assert kanten(6, 2, 2) == kanten(4, 3, 3) == 40 and O(6, 2, 2) == 56 and O(4, 3, 3) == 66
X[131] = [kanten(6, 2, 2), O(6, 2, 2), O(4, 3, 3)]
