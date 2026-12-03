# ======================= bruch.dezimal (VT8-071 bis 110), unabhängig durch Aufzählen/Probieren =======================
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_FLOOR
from fractions import Fraction as Fr

def runde(z, st): return D(z).quantize(D(1).scaleb(-st), rounding=ROUND_HALF_UP)
def ziffern(z, n): return str(D(z).quantize(D("0.00000001")))[2 + n - 1 + 0] if False else None
def nk(z, n):                          # n-te Nachkommastelle (1-basiert) einer Fraction, durch Langdivision
    r = (z.numerator % z.denominator)
    for _ in range(n):
        r *= 10
        d, r = divmod(r, z.denominator)
    return d
def dez_bruch(z, n):                   # gekürzter Bruch einer endlichen Dezimalzahl (als Text)
    f = Fr(D(z)); return (f.numerator, f.denominator)

# stellenwerte
alt, neu = D("4.568"), D("4.586")
X[71] = [8, 6, int((neu - alt) * 1000)]
assert 6 + D("0.04") + D("0.002") == D("6.042")
X[72] = [2, 0, 4, 2]
assert D("0.306") * 10 // 1 == 3 and D("0.306") * 1000 % 10 == 6
X[73] = opt("Falsch, denn die 6 steht an dritter")
X[74] = D(80) / 100 + D(5) / 1000
t = D("3.052")
X[75] = [int(t), int(t * 10 % 10), int(t * 100 % 10), int(t * 1000 % 10), int(D("0.05") * 1000)]

# vergleichen_ordnen
zs = [D(s) for s in ("12.29", "12.305", "12.03", "12.30")]
X[76] = [sum(z < D("12.3") for z in zs), sum(z == D("12.3") for z in zs), sum(z > D("12.3") for z in zs)]
assert D("3.1") > D("3.07")
X[77] = [2, 1]
assert D("2.50") == D("2.5")
X[78] = opt("Falsch, denn 2,5 = 2,50")
X[79] = sum(1 for k in range(10) if D("3.2%d" % k) > D("3.27"))
X[80] = sorted([D("1.9"), D("1.99"), D("2.05"), D("2.5")])[-2]

# runden
kand = [D("7.%03d" % k) for k in range(0, 1000) if runde(D("7.%03d" % k), 2) == D("7.25") and runde(D("7.%03d" % k), 1) == D("7.3")]
X[81] = max(kand)
assert runde(D("8.249"), 1) == D("8.2") and runde(runde(D("8.249"), 2), 1) == D("8.3")
X[82] = [2, 2]
assert runde(D("3.996"), 2) == D("4.00")
X[83] = opt("Falsch, denn die 6 rechts davon")
w = [D("8.%02d" % k) for k in range(0, 100) if runde(D("8.%02d" % k), 1) == D("8.4")]
X[84] = int((max(w) - min(w)) * 100)
X[85] = runde(D("2.3449"), 2)

# bruch_zu_dezimal
x = [z for z in range(1, 100) if Fr(z, 40) == Fr(375, 1000)][0]
X[86] = [x, *dez_bruch("0.375", 3)]
assert Fr(7, 20) == Fr(35, 100) and Fr(7, 20) != Fr(35, 1000)
X[87] = [3, 3, 5]
assert Fr(1, 4) == Fr(25, 100) != Fr(4, 10)
X[88] = opt("Falsch, denn 1/4 = 25/100")
m = [k for k in range(1, 30) if 25 * k == 100][0]
X[89] = [m, *[int(c) for c in str(int(Fr(9, 25) * 100))]]
X[90] = Fr(5 * 3, 8)

# dezimal_zu_bruch
mitte = (D("0.34") + D("0.41")) / 2
X[94] = list(dez_bruch(mitte, 3))
zahl = 2 * D("0.375") - D("0.41")
X[91] = [int(zahl * 10), int(zahl * 100 % 10), *dez_bruch(zahl, 2)]
assert Fr(6, 100) == Fr(3, 50) != Fr(60, 100)
X[92] = [3, *dez_bruch("0.06", 2)]
assert Fr(40, 100) == Fr(2, 5) != Fr(4, 100)
X[93] = opt("Falsch, denn 0,40 sind 40/100")
b = Fr(D("0.125"))
X[95] = 2 * b.denominator

# merkwerte
pr = [p for p in range(1, 1000) if Fr(1, 8) * p == 30][0]
X[96] = [pr, Fr(15, 100) * pr]
assert Fr(1, 4) == D("0.25") and Fr(1, 8) == D("0.125") and D("0.25") / 2 == D("0.125")
X[97] = [3, 1, 2, 5]
assert Fr(1, 4) == Fr(25, 100) and Fr(2, 5) != Fr(1, 4)
X[98] = opt("Falsch, denn 1/4 = 0,25 = 25 %")
X[99] = [g for g in range(1, 500) if Fr(25, 100) * g == 18][0]
X[100] = [Fr(3, 4) * 100, Fr(2, 5) * 100, Fr(3, 5) * 100]

# periodisch
z = Fr(8, 15); resten = []; r = 8 % 15
while r not in resten:
    resten.append(r); r = r * 10 % 15
vor = resten.index(r)                  # Ziffern vor der Periode
X[101] = [vor, r, nk(z, 40)]
assert nk(Fr(1, 6), 3) == 6 and 6 * 6 + 4 == 40
X[102] = [3, 6]
assert Fr(3, 20) == Fr(15, 100)
X[103] = opt("Falsch, denn 20 = 2 · 2 · 5 hat")
X[104] = [n for n in range(2, 50) if [nk(Fr(1, n), i) for i in (1, 2, 3, 4)] == [1, 6, 6, 6]][0]
X[105] = nk(Fr(3, 11), 30)

# verstehen
paare = [("0.375", "0.8"), ("4.15", "4.2"), ("2.061", "2.06"), ("7.31", "7.3")]
X[106] = [i + 1 for i, (a, b) in enumerate(paare) if D(a) < D(b)]
assert D("0.25") == D("0.250") and D("0.125") < D("0.25")
X[107] = opt("Mit Endnullen: 0,25 = 0,250")
assert runde(D("2.36"), 1) == D("2.4") and runde(D("2.36"), 1) > D("2.36")
X[108] = [2, 4]
def endlich(n): 
    while n % 2 == 0: n //= 2
    while n % 5 == 0: n //= 5
    return n == 1
X[109] = [n for n in range(2, 50, 2) if not endlich(n)][0]
assert Fr(3, 1) * Fr(1, 3) == 1 and D("0.33") * 3 != 1
X[110] = opt("Falsch, denn 1/3 = 0,3̅")
