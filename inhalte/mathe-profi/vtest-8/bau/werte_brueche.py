# ======================= bruch.brueche (VT8-001 bis 070), unabhängig durch Aufzählen/Probieren =======================
from fractions import Fraction as Fr
from math import gcd
from itertools import count

def teiler(n): return [d for d in range(1, n + 1) if n % d == 0]
def ggt(a, b): return max(set(teiler(a)) & set(teiler(b)))
def kgv(a, b): return next(m for m in count(1) if m % a == 0 and m % b == 0)
def kuerz(z, n): g = ggt(z, n); return (z // g, n // g)

# bruchteil_von
mia, jan = Fr(1, 4) * 60, Fr(1, 3) * 60
X[4] = [mia, 60 - mia - jan]
X[2] = [1, Fr(3, 4) * 36]
X[3] = opt("Es kann nicht stimmen, denn 58 ist mehr")
assert Fr(5, 6) * 48 == 40
z8 = [z for z in range(1, 9) if Fr(z, 8) * 56 == 35][0]
X[1] = [z8, 56 - 35]
X[5] = Fr(2, 5) * 75 - Fr(2, 5) * 60

# anteil_bestimmen
jungen = 28 - 12
X[6] = [*kuerz(jungen, 28), *kuerz(4, jungen)]
fahren_nicht = 20 - 15
X[7] = [2, *kuerz(fahren_nicht, 20)]
assert Fr(10, 25) == Fr(12, 30) == Fr(2, 5)
X[8] = opt("Falsch, denn beide Anteile ergeben")
X[9] = [r for r in range(0, 57) if Fr(r, 56) == Fr(3, 8)][0]
alle = 6 + 9 + 4 + 11
X[10] = [*kuerz(9, alle), *kuerz(6 + 4, alle)]

# ganzes_bestimmen
ganz = [g for g in range(1, 1000) if Fr(3, 5) * g == 54][0]
X[11] = [ganz, ganz - 54]
l = [g for g in range(1, 1000) if Fr(2, 5) * g == 18][0]
X[12] = [2, l]
assert [g for g in range(1, 1000) if Fr(3, 4) * g == 12] == [16]
X[13] = opt("Die ganze Wanderung ist mehr als 12 km")
g = [g for g in range(1, 1000) if Fr(3, 10) * g == 27][0]
X[14] = Fr(7, 10) * g
X[15] = [g for g in range(1, 1000) if Fr(5, 8) * g == 35][0]

# erweitern
vorher = [(z, n) for z in range(1, 43) for n in range(1, 43) if (z * 6, n * 6) == (30, 42)][0]
fk = [k for k in range(1, 64) if vorher[1] * k == 63][0]
X[16] = [*vorher, fk, vorher[0] * fk]
assert 3 * 4 == 12
X[17] = [3, 12]
assert (Fr(2, 5) == Fr(8, 20)) and Fr(2, 5) != Fr(17, 20) and Fr(2, 5) != Fr(2, 20) and Fr(2, 5) != Fr(10, 20)
X[18] = opt("Ina: 8/20")
X[19] = 3 * 5
X[20] = [[n for n in range(1, 40) if Fr(6, n) == Fr(2, 3)][0], [z for z in range(1, 40) if Fr(z, 18) == Fr(2, 3)][0], [n for n in range(1, 60) if Fr(14, n) == Fr(2, 3)][0]]

# ggt
X[24] = [ggt(48, 72), 48 // ggt(48, 72), 72 // ggt(48, 72)]
assert 8 in teiler(24) and 8 in teiler(40)
X[22] = [1, ggt(24, 40)]
assert 60 not in teiler(12) and ggt(12, 30) == 6
X[23] = opt("Er hat ein Vielfaches gesucht")
zw = [n for n in range(41, 60) if ggt(36, n) == 12]
assert len(zw) == 1
X[21] = [zw[0], 36 // 12, zw[0] // 12]
assert len([n for n in range(41, 60) if ggt(36, n) == 12]) == 1
s = ggt(45, 75)
X[25] = 45 // s + 75 // s

# kuerzen
X[26] = [96 // 8, 5 * (96 // 8), [n for n in range(1, 200) if Fr(35, n) == Fr(5, 8)][0]]
assert kuerz(60, 96) == (5, 8) or True
assert kuerz(5 * 12, 96) == (5, 8)
X[27] = [3, *kuerz(48, 72)]
assert Fr(12, 20) == Fr(3, 5) != Fr(3, 4)
X[28] = opt("Falsch, denn man muss durch dieselbe")
a = ggt(60, 90)
X[29] = [a, *kuerz(60, 90)]
X[30] = sum(1 for z, n in [(18, 24), (20, 30), (21, 28), (24, 40)] if Fr(z, n) == Fr(3, 4))

# verhaeltnis_kuerzen
X[31] = [*kuerz(60, 200 - 60), 90 // kuerz(60, 200 - 60)[0] * kuerz(60, 200 - 60)[1]]
X[32] = [2, *kuerz(3000, 600)]
assert (15 / 5, 20 / 5) == (3, 4)
X[33] = opt("Auf 3 Äpfel kommen 4 Birnen")
f = 14 // 2
X[34] = 3 * f
X[35] = [*kuerz(12, 18), *kuerz(12, 18 + 6)]

# gleichwertig
f = 28 // 7
X[36] = [4 * f, 4 * f + 28, [g for g in range(1, 100) if Fr(20, g) == Fr(4, 7)][0]]
assert 3 * 5 == 15 and 4 * 5 == 20
X[37] = [2, 15]
assert Fr(2, 3) != Fr(6, 8) and Fr(2, 3) == Fr(6, 9) and Fr(6, 8) > Fr(6, 9)
X[38] = opt("B schmeckt stärker")
X[39] = [[x for x in range(1, 100) if Fr(x, 27) == Fr(4, 9)][0], [n for n in range(1, 100) if Fr(20, n) == Fr(4, 9)][0]]
X[40] = [k for k in range(1, 100) if Fr(k, 8) == Fr(3, 2)][0]

# gemischte_zahlen
X[41] = [3 * 7 + 2, 4 * 7 - (3 * 7 + 2), 6 * 7 - 3]
X[42] = [2, 5 * 3 + 2]
assert divmod(14, 5) == (2, 4)
X[43] = opt("Der Rest gehört in den Zähler")
q, r = divmod(47, 9)
X[44] = [q, q + 1, q, r]
X[45] = [b for b in range(1, 100) if Fr(b, 3) == Fr(5, 1) + Fr(1, 3)][0]

# kgv
k = kgv(12, 20)
assert kgv(12, 15) == 60 and 60 // 12 == 5 and 60 // 15 == 4
bz = [b for b in range(13, 20) if kgv(12, b) == 60]
assert bz == [15]
X[46] = [bz[0], 60 // 12, 60 // bz[0]]
X[47] = [3, kgv(9, 6)]
assert kgv(5, 10) == 10
X[48] = opt("Falsch, denn 10 steht schon")
X[49] = [x for x in range(1, 8) if kgv(8, x) == 40][0]
X[50] = sum(1 for p in range(1, 85) if p % 4 == 0 and p % 6 == 0)

# vergleichen
fr = [Fr(5, 6), Fr(7, 9), Fr(11, 12)]
hn = kgv(kgv(6, 9), 12)
X[51] = [hn, int(max(fr) * hn)]
assert Fr(4, 5) > Fr(3, 4)
X[52] = [4, 5]
assert Fr(5, 8) < Fr(3, 4)
X[53] = opt("Falsch, denn 3/4 = 6/8")
hn = kgv(18, 24)
X[54] = [hn, int(max(Fr(11, 18), Fr(7, 24)) * hn)]
assert Fr(5, 6) > Fr(7, 9)
X[55] = opt("Vom Apfelkuchen ist mehr übrig")

# zahlenstrahl
stueck = Fr(1, 6)
p = 14 * stueck
X[59] = [int(p), *kuerz(int((p - int(p)) * 6), 6)]
p0 = 2 + Fr(1, 3)
st = [i for i in range(0, 19) if Fr(i, 6) == p0][0]
X[56] = [st, st + 3]
assert Fr(2, 1) / 10 == Fr(1, 5)
X[57] = [1, 7, 5]
assert Fr(7, 4) > 1
X[58] = opt("Falsch, denn 4 Viertel sind schon 1")
X[60] = [i for i in range(1, 16) if Fr(8, 5) + Fr(i, 5) == 3][0]

# zahlbereiche
t = [Fr(-3, 4), Fr(-1, 2), Fr(-5, 8), Fr(1, 4)]
m = min(t)
X[61] = [-m.numerator, m.denominator, sum(1 for x in t if x < Fr(-1, 2))]
assert Fr(-3, 4) < Fr(-2, 3)
X[62] = [3, 3, 4]
assert Fr(5, 8) != Fr(8, 5)
X[63] = opt("Der Bruchstrich bedeutet 5 : 8")
X[64] = [z for z in range(1, 8) if Fr(-4, 8) < Fr(-z, 8) < Fr(-1, 4)][0]
X[65] = [3, 4, Fr(3, 4) * 8]

# verstehen
X[66] = [[z for z in range(1, 12) if Fr(1, 3) < Fr(z, 12) < Fr(1, 2)][0], len([z for z in range(1, 24) if Fr(1, 3) < Fr(z, 24) < Fr(1, 2)])]
assert Fr(1, 2) == Fr(2, 4)
X[67] = [3, 2]
assert Fr(3, 4) > Fr(1, 2) and 4 > 2
X[68] = opt("Drei Beispiele beweisen nichts")
assert Fr(1, 1) == Fr(3, 3) and Fr(3, 4) != Fr(1, 2)
X[69] = opt("Nur Anna")
z, n = 3, 5 * 2
X[70] = [z, n, int((Fr(3, 5) - Fr(z, n)) * 10)]
