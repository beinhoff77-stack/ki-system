# ======================= groessen.proportional_teil2, Etappen faktor und graph (VT5-101 bis 110), unabhängig durch Probieren/Aufzählen =======================
from fractions import Fraction as Fr

# faktor
assert Fr(20, 5) == 4 and (Fr(20, 5) + 2) * 5 == 30 and [m for m in range(1, 50) if m * 5 == 20] == [4]
X[101] = [Fr(20, 5), (Fr(20, 5) + 2) * 5]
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
st1 = [(0, 0, 3, 1200), (3, 1200, 9, 1800)]
assert [Fr(b[3] - b[1], b[2] - b[0]) for b in st1] == [400, 100]      # erst steil (schnell), dann flacher (langsamer), nie waagrecht
X[106] = opt("Erst schnell, dann langsamer")
y5 = Fr(24, 6) * 5
assert y5 == 20
X[107] = opt("Er hat die Zeit als Höhe")
assert Fr(24, 6) == 4 and y5 != 5 and 24 != y5
assert [t for t in range(0, 7) if Fr(30, 6) * t == 20] == [4]
X[108] = 4
assert [st for st in [(0, 0, 4, 12), (4, 12, 8, 12), (8, 12, 10, 18)] if st[1] == st[3]] == [(4, 12, 8, 12)]
X[109] = opt("Der Hahn ist zu")
pt = [(t, h) for t, h in [(2, 10), (4, 20), (6, 30)] if t == 4][0]
assert Fr(10, 2) * 7 == 35
X[110] = [pt[0], pt[1], Fr(10, 2) * 7]
