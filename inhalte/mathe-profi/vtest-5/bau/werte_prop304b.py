# ======================= groessen.proportional_teil2, Etappen faktor und graph (VT5-101 bis 110), unabhängig durch Probieren/Aufzählen =======================
from fractions import Fraction as Fr

# faktor
geraden = {"A": (4, 0), "B": (4, 2), "C": (3, 0)}                # y = m x + t
passend = [k for k, (m, t) in geraden.items() if t == 0 and m == 4]
assert passend == ["A"] and 4 * 5 == 20 and geraden["B"][0] * 0 + geraden["B"][1] == 2 and 3 * 5 == 15
X[101] = opt("Graph A, denn")
fk = Fr(12, 3)
assert fk == 4 and [p for p in range(1, 200) if p == fk * 7] == [28]
X[102] = [3, fk * 7]
assert [Fr(a, b) for a, b in [(6, 1), (8, 2)]] == [6, 4] and 4 + 2 * 0 != 0
X[103] = opt("Falsch, denn bei einer proportionalen")
q = [Fr(p, m) for m, p in [(4, 20), (6, 30)]]
assert q == [5, 5]
X[104] = [q[0], q[0] * 10]
alt, neu = Fr(24, 4), Fr(24, 4) + 1
assert neu * 5 - alt * 5 == 5
X[105] = neu * 5 - alt * 5
# graph
st1 = [(0, 0, 3, 12), (3, 12, 9, 18)]
assert [Fr(b[3] - b[1], b[2] - b[0]) for b in st1] == [4, 1]      # erst steil (schmal), dann flach (breit)
X[106] = opt("Unten schmal")
y5 = Fr(24, 6) * 5
assert y5 == 20
X[107] = [3, y5]
assert [t for t in range(0, 7) if Fr(30, 6) * t == 20] == [4]
X[108] = 4
assert [st for st in [(0, 0, 4, 12), (4, 12, 8, 12), (8, 12, 10, 18)] if st[1] == st[3]] == [(4, 12, 8, 12)]
X[109] = opt("Der Hahn ist zu")
pt = [(t, h) for t, h in [(2, 10), (4, 20), (6, 30)] if t == 4][0]
assert Fr(10, 2) * 7 == 35
X[110] = [pt[0], pt[1], Fr(10, 2) * 7]
