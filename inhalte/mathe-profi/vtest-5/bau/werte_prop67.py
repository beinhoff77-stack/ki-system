# ======================= groessen.proportional (VT5-081 bis 100), unabhängig durch Probieren/Aufzählen =======================
from fractions import Fraction as Fr

# dreisatz
assert 300 // 6 == 50 and 50 * 15 == 750 and (300 // 2) * 5 == 750
X[81] = opt("jedes Mal dasselbe")
assert 24 // 2 == 12 and [k for k in range(1, 100) if k * 12 == 36] == [3]
X[82] = [3, 12 * 3]
assert Fr(24, 6) * 9 == 36
X[83] = [k for k in range(1, 100) if 4 * k == 20][0]
assert 4 * 5 == 20 and 12 * 5 == 20 * 3
p = [c for c in range(1, 1000) if 5 * c == 200][0]
X[84] = [p, 7 * p]
assert 6 * 15 == 90 and 6 * 15 * 10 // 6 == 150
d = [s for s in range(1, 100) if 6 * s == 90][0]
X[85] = [d, 10 * d]
# sach
# Dreisatz passt nur, wenn zu 0 auch 0 gehört: Zug (0 h: 0 km) ja; Taxi mit Grundpreis: 0 km kosten 5 €, also nein
assert Fr(240, 3) * 5 == 400 and 5 + Fr(9 - 5, 2) * 6 == 17 and Fr(9, 2) * 6 == 27 != 17
X[89] = opt("Zug: In 3 Stunden")
assert 3 * 2 * 6 // 3 == 12 and (6 // 3) * 9 == 18
ein = [h for h in range(1, 100) if h * 3 == 6][0]       # 1 Stuhl: 2 Stunden
X[87] = [3, ein * 9]
assert X[87][1] == 18 and ein * 3 == 6
X[88] = [m for m in range(0, 2000) if Fr(600, 4) * 6 - 600 == m][0]
assert X[88] == 300
X[90] = opt("18 € · 3,")
assert 4 * 3 == 12 and 18 * 3 == 54
l = Fr(6, 100)
assert l * 250 == 15 and Fr(9) / l == 150
X[86] = [l * 250, Fr(9) / l]
# aenderung
raten = {(6, 8): Fr(150 - 100, 8 - 6), (8, 14): Fr(270 - 150, 14 - 8), (14, 16): Fr(300 - 270, 16 - 14)}
assert max(raten, key=raten.get) == (6, 8) and raten[(6, 8)] == 25 and raten[(8, 14)] == 20 and raten[(14, 16)] == 15
roh = {6: 100, 8: 150, 14: 270, 16: 300}
r1, r2, r3 = Fr(roh[8] - roh[6], 8 - 6), Fr(roh[16] - roh[14], 16 - 14), Fr(roh[14] - roh[8], 14 - 8)
uhr = [h for h in range(8, 15) if roh[8] + r3 * (h - 8) == 210]
assert (r1, r2, r3) == (25, 15, 20) and uhr == [11]
X[91] = [r1, r2, uhr[0]]
assert Fr(80 - 50, 11 - 8) == 10
X[92] = [3, Fr(80 - 50, 11 - 8)]
assert [h for h in range(0, 200) if h - 6 * 5 == 60] == [90]
X[93] = 90
assert Fr(14 - 18, 12 - 10) == -2
X[94] = opt("Falsch, denn es wird kälter")
m = Fr(24 - 6, 14 - 8)
assert m == 3 and 6 + m * (11 - 8) == 15
X[95] = [m, 6 + m * 3]
# verhaeltnis
fa = Fr(12, 4)
assert [x for x in range(1, 100) if Fr(x, 7) == fa] == [21] and [x for x in range(1, 100) if Fr(21, x) == fa] == [7]
X[96] = opt("Bei Anna ist x = 21 Orangen, bei Ben ist x = 7 Becher")
assert Fr(8, 2) == 4 and [x for x in range(1, 100) if Fr(20, x) == 4] == [5]
X[97] = [3, 5]
assert Fr(15, 5) == 3 and 3 * 8 == 24
X[98] = opt("Nur Anna")
assert [x for x in range(1, 500) if Fr(x, 12) == Fr(28, 7)] == [48]
X[99] = 48
f = Fr(450, 6)
assert [x for x in range(1, 500) if Fr(1125, x) == f] == [15]
X[100] = [f, 15]
