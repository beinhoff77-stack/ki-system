# ======================= groessen.proportional_teil2 (VT5-036 bis 050), unabhängig durch Probieren/Aufzählen =======================
from fractions import Fraction as Fr


def prop(paare):
    """Paare (Menge, Wert) gehören zu einer proportionalen Zuordnung: Wert : Menge überall gleich; zu 0 gehört 0."""
    q = {Fr(w, m) for m, w in paare if m != 0}
    return len(q) <= 1 and all(w == 0 for m, w in paare if m == 0)

# erkennen
st = {"Pizzen": [(0, 0), (2, 500), (3, 750), (5, 1250)], "Karten": [(0, 0), (2, 9), (4, 18), (5, 20)], "Wasser": [(0, 5), (1, 8), (2, 11), (4, 17)],
      "Quadrat": [(0, 0), (1, 1), (2, 4), (3, 9)]}
assert [k for k, v in st.items() if prop(v)] == ["Pizzen"]
X[36] = opt("0 Pizzen 0 g")
tretboot = lambda h: 3 + 2 * h
assert tretboot(1) == 5 and tretboot(2) == 7 and tretboot(0) == 3 and not prop([(0, tretboot(0)), (1, tretboot(1)), (2, tretboot(2))])
X[37] = [4, tretboot(0)]
assert not prop([(1, 3), (2, 5), (3, 7)]) and 2 * 3 == 6 != 5
X[38] = opt("Falsch, denn 2 Stunden kosten nicht das Doppelte")
einheit = Fr(4, 1)
X[39] = [0 * einheit, 2 * einheit]
assert prop([(0, 0), (1, 4), (2, 8), (3, 12)])
v = Fr(400, 2)
X[40] = [0 * v, 3 * v, Fr(1200) / v]
assert X[40] == [0, 600, 6]
# vervielfachen
p1 = Fr(6, 4)
pk = {6: 9, 10: 15}
f_ = Fr(15, 10)
assert Fr(9, 6) == f_ and f_ * 16 == pk[6] + pk[10] == 24 and Fr(30) / f_ == 20 and 9 * 16 != 24
X[41] = opt("24 € und 20 kg, denn")
p2 = Fr(6, 3)
X[42] = [1, 12 * p2]
assert 12 / 3 == 4 and 6 * 4 == 24
X[43] = Fr(50) / Fr(10, 4)
X[44] = opt("Weil die 5 weiteren Brötchen auch nur 2 €")
assert 2 * 2 == 4 != 7
zug = Fr(30, 20)
X[45] = [60 * zug, Fr(15) / zug]
assert X[45] == [90, 10]
# pruefen
tab46 = [(2, 6), (8, 24), (12, 36)]
ws = [w for w in range(0, 200) if prop(tab46[:1] + [(6, w)] + tab46[1:])]
assert ws == [18] and (6 + 24) // 2 == 15 != 18 and Fr(6, 2) != Fr(24 - 6, 1)
X[46] = opt("Ja, mit 18 €")
assert [Fr(a, b) for a, b in [(6, 2), (20, 5), (24, 8)]] == [3, 4, 3] and not prop([(2, 6), (5, 20), (8, 24)])
X[47] = [4, 5 * Fr(6, 2)]
assert prop([(2, 6), (5, 15)])
X[48] = 8 * Fr(6, 2) - 20
assert Fr(15, 5) == Fr(6, 2)
haendler_a = [(5, 10), (10, 20), (15, 30)]; haendler_b = [(5, 10), (10, 19), (15, 27)]
assert prop(haendler_a) and not prop(haendler_b) and [Fr(19, 10), Fr(27, 15)] == [Fr(19, 10), Fr(9, 5)]
X[49] = opt("Nur bei B, denn")
q = Fr(18, 6)
assert [m for m in range(1, 100) if q * m == 30] == [10]
X[50] = [q * 4, Fr(30) / q]
