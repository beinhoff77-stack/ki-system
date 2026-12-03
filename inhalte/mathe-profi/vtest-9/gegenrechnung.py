"""Gegenrechnung der Runde 9 (VT9-001 ff.): rechnet die Sollwerte unabhängig vom Bauskript neu (eigene Formeln, Brute-Force, eigener Ausdrucksrechner)
und prüft alle Fehlbild-Rechnungen. Aufruf: python3 -I inhalte/mathe-profi/vtest-9/gegenrechnung.py  (muss mit „0 Abweichungen“ enden)."""
import ast
import itertools
import json
import re
import sys
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction as F
from pathlib import Path

HIER = Path(__file__).resolve().parent
DATEN = HIER


def ev(s):
    s = str(s).replace("−", "-").replace("·", "*").replace(":", "/").replace(",", ".").replace("²", "**2").replace("³", "**3")
    s = " ".join(s.split())
    s = re.sub(r"(?<=\d) (?=\d{3}\b)", "", s)

    def go(n):
        if isinstance(n, ast.Expression): return go(n.body)
        if isinstance(n, ast.Constant): return F(str(n.value))
        if isinstance(n, ast.BinOp):
            a, b = go(n.left), go(n.right)
            if isinstance(n.op, ast.Add): return a + b
            if isinstance(n.op, ast.Sub): return a - b
            if isinstance(n.op, ast.Mult): return a * b
            if isinstance(n.op, ast.Div): return a / b
            if isinstance(n.op, ast.Pow): return a ** int(b)
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub): return -go(n.operand)
        raise ValueError(s)
    return go(ast.parse(s, mode="eval"))


def rund(v, n):
    if n is None: return v
    q = Decimal(v.numerator) / Decimal(v.denominator)
    return F(q.quantize(Decimal(1).scaleb(-n), rounding=ROUND_HALF_UP))


X = {}


def opt(t):
    return ("opt", t)


def ex(t):
    return ("ex", t)


def solve(a1, b1, c1, a2, b2, c2):
    """a1 x + b1 y = c1, a2 x + b2 y = c2 -> (x, y) oder None (Cramer)."""
    d = F(a1) * b2 - F(a2) * b1
    if d == 0: return None
    return (F(c1) * b2 - F(c2) * b1) / d, (F(a1) * c2 - F(a2) * c1) / d


# ======================= gleichungen.lgs2 =======================
# pruefen (1-5)
ab = [(a, b) for a in range(-20, 21) for b in range(-20, 21) if a * -1 + 4 == 1 and -1 - b * 4 == -9]
assert len(ab) == 1; X[1] = list(ab[0])
p2 = (2, 4); assert p2[0] + p2[1] == 6 and 3 * p2[0] - p2[1] != 1       # I stimmt, II nicht
X[2] = [3, 2]
assert 1.5 + 1.5 == 3 and 2 * F(3, 2) + F(3, 2) != 5 and solve(1, 1, 3, 2, 1, 5) == (2, 1)
X[3] = opt("Nein, denn bei ihren Preisen kosten 2 Eis und 1 Wasser 4,50")
tp = [(2, 6), (3, 5), (4, 4), (5, 3)]
lo = [p for p in tp if p[0] + p[1] == 8 and 2 * p[0] - p[1] == 1]; assert lo == [(3, 5)]
X[4] = ex("(3 | 5)")
cand = [(5, 1), (4, 2), (3, 1), (2, 3)]
gb = [p for p in cand if p[0] + p[1] == 6 and p[0] - p[1] != 2]; assert gb == [(5, 1)]
X[5] = ex("(5 | 1)")
# grafisch (6-10)
s6 = solve(1, 1, 6, -2, 1, -3)                         # I: x + y = 6, II: y = 2x − 3
assert s6 == (3, 3)
t6 = 2 * 0 - 3; m6 = F(2 * 3 - 3 - t6, 3); assert m6 == 2 and 2 * 3 + t6 == 3
X[6] = [s6[0], s6[1], m6, t6]
kid = solve(-2, 1, 8, -1, 1, -1)                       # Kind: y = 8 + 2x -> −2x + y = 8
assert kid == (-9, -10)
X[7] = [1, -2, 8]; assert all(8 - 2 * x == (8 - 2 * x) for x in range(5)) and solve(2, 1, 8, -1, 1, -1) == (3, 2)
og = {"x + y = 4": (1, 1), "x − y = 4": (1, -1), "y − x = 4": (-1, 1), "2x + y = 4": (2, 1)}
fit = [k for k, (a, b) in og.items() if a * 0 + b * 4 == 4 and a * 4 + b * 0 == 4]; assert fit == ["x + y = 4"]
X[8] = ex("x + y = 4")
gl = [x for x in range(0, 6) if x + 1 == -x + 7]; assert gl == [3]
X[9] = 3 + 1
assert -2 + 5 == 3 and 2 * 2 - 2 != 3
X[10] = opt("S liegt auf I, aber auf II liegt S nicht")
# einsetzen (11-15)
a11 = [a for a in range(-20, 21) if a + 2 == 5]; assert a11 == [3]
x11 = next(F(x) for x in range(-50, 50) if 5 * x + 1 == 21)
assert 3 * x11 + (2 * x11 + 1) == 21
X[11] = [3, x11, 2 * x11 + 1]
s12 = solve(-4, 1, -5, 1, 1, 10); assert s12 == (3, 7)
X[12] = [5, s12[0], s12[1]]
t13 = [(F(x), F(y)) for x in range(-20, 20) for y in range(-50, 50) if y == 2 * x + 1 and x + y == 10]; assert t13 == [(3, 7)]
lea = [x for x in range(-20, 20) if 10 - x == 2 * x + 1]; assert lea == [3]
X[13] = opt("Es gelingt beiden")
b14 = [x for x in range(0, 40) if x + (x + 4) == 30]; assert b14 == [13]
X[14] = 13
sub15 = {"A": "4x − 3 · (5 − 2x) = 7", "B": "4x − 3 · 5 − 2x = 7", "C": "4x − (5 − 2x) = 7", "D": "4x − 3 · (5 + 2x) = 7"}
# Probe mit x = 1: Original 4x − 3y = 7, y = 5 − 2x -> linke Seite als Funktion
f_ok = lambda x: 4 * x - 3 * (5 - 2 * x)
assert all(f_ok(x) == 10 * x - 15 for x in range(-3, 4))
assert [k for k, t in sub15.items() if t == "4x − 3 · (5 − 2x) = 7"] == ["A"]
assert 4 * 2 - 3 * 5 - 2 * 2 != f_ok(2) and 4 * 2 - (5 - 4) != f_ok(2) and 4 * 2 - 3 * (5 + 4) != f_ok(2)
X[15] = ex("4x − 3 · (5 − 2x) = 7")
# gleichsetzen (16-20)
b16 = next(b for b in range(-100, 100) if 35 * 3 + 20 == 25 * 3 + b)
X[16] = [b16, 35 * 3 + 20]
s17 = [x for x in range(-30, 30) if 4 * x - 3 == x + 6]; assert s17 == [3]
X[17] = [3, 3, 4 * 3 - 3]
assert 6 * 3 + 12 == 9 * 3 + 3 == 30
X[18] = opt("Die Stundenzahl, bei der beide Verleihe gleich viel kosten")
X[19] = next(x for x in range(0, 200) if 3 * x + 40 == 5 * x)
sx = next(x for x in range(-50, 50) if 2 * x + 1 == 4 * x - 5); sy = 2 * sx + 1
X[20] = next(c for c in range(-50, 50) if sy == -sx + c)
# addition (21-25)
fs = [f for f in range(-6, 7) if f != 0 and -2 * f + 4 == 0]; assert fs == [2]
f21 = fs[0]
x21 = solve(3, 4, 18, 5 * f21, -4, 4 * f21)         # I und II·f lösen -> x
assert x21 == (2, 3)
X[21] = [f21, 4 * f21, x21[0]]   # rechte Seite der neuen II: 4 · 2 = 8
s22 = solve(1, 2, 11, 3, -2, 1); assert s22 == (3, 4) and (11 - 1) / 4 != s22[0]
X[22] = [3, s22[0]]
def opt23(m, links_y, rhs):
    return (m * 1, m * -1)          # II mal m: m·x − m·y = m
bew = {"II mal 2: 2x − 2y = 2": (2, -2, 2, 2), "II mal 2: 2x − 2y = 1": (2, -2, 1, 2), "II mal −2: −2x − 2y = −2": (-2, -2, -2, -2), "II mal 3: 3x − 3y = 3": (3, -3, 3, 3)}
gut = []
for k, (ax, by, rhs, m) in bew.items():
    ok_rechnung = (ax == m * 1 and by == m * -1 and rhs == m * 1)
    hebt = (2 + by == 0)
    if ok_rechnung and hebt: gut.append(k)
assert gut == ["II mal 2: 2x − 2y = 2"]
X[23] = ex("II mal 2: 2x − 2y = 2")
a24 = [a for a in range(-20, 21) if 4 + a == 10 and 23 + 7 == 30]; assert a24 == [6]
X[24] = 6
sy25 = {"I: 2x + 3y = 5 und II: 4x + 3y = 1": ((2, 3), (4, 3)), "I: x + y = 4 und II: x − y = 2": ((1, 1), (1, -1)),
        "I: 3x + 2y = 7 und II: −3x + 5y = 4": ((3, 2), (-3, 5)), "I: x − 4y = 1 und II: 2x + 4y = 8": ((1, -4), (2, 4))}
gg = [k for k, ((a1, b1), (a2, b2)) in sy25.items() if a1 + a2 != 0 and b1 + b2 != 0]; assert gg == ["I: 2x + 3y = 5 und II: 4x + 3y = 1"]
X[25] = ex(gg[0])
# verfahren (26-30)
def verf(i, ii):
    """i, ii = (a, b, c, ypur): ypur = Gleichung steht als y = … da. Rückgabe 1 Gleichsetzen, 2 Einsetzen, 3 Addieren."""
    if i[3] and ii[3]: return 1
    if i[0] + ii[0] == 0 and i[0] != 0 or i[1] + ii[1] == 0 and i[1] != 0: return 3
    if i[3] or ii[3]: return 2
    return None
A = ((0, 1, 0, True), (0, 1, 0, True))
Bs = ((2, 1, 7, False), (3, -1, 8, False))
C = ((0, 1, 0, True), (4, 3, 17, False))
xc = [x for x in range(-20, 21) if 4 * x + 3 * (5 - 2 * x) == 17]; assert xc == [-1]
X[26] = [verf(*A), verf(*Bs), verf(*C), xc[0]]; assert X[26] == [1, 3, 2, -1]
X[27] = [2, verf((0, 1, 0, True), (3, 2, 12, False))]; assert X[27][1] == 2
X[28] = opt("Addieren, denn y und −y sind Gegenzahlen")
assert verf((2, 1, 10, False), (2, -1, 2, False)) == 3 and solve(2, 1, 10, 2, -1, 2) == (3, 4)
sys29 = [((3, 1), (2, -1)), ((0, 1), (0, 1)), ((4, 3), (4, -3)), ((1, 2), (3, 2))]
sys29[1] = ((-1, 1), (-2, 1))    # B: y − x = 1 / y − 2x = 0, keine Gegenzahlen
X[29] = sum(1 for (a1, b1), (a2, b2) in sys29 if a1 + a2 == 0 or b1 + b2 == 0)
r30 = solve(1, 1, 8, 2, 1, 11)
assert r30 == (3, 5) and (2 - 1) * 3 + (1 - 1) * 5 == 11 - 8
X[30] = opt("Ja: −x − y = −8 zu II addiert ergibt x = 3")
# loesbarkeit (31-35)
def anzahl(m1, t1, m2, t2):
    if m1 != m2: return 1
    return "inf" if t1 == t2 else 0
a31 = [a for a in range(-20, 21) if anzahl(3, 4, a, 7) == 0]; b31 = [b for b in range(-20, 21) if anzahl(3, 4, 3, b) == "inf"]
assert a31 == [3] and b31 == [4]
X[31] = [3, 4]
assert anzahl(2, -4, 2, 3) == 0 and -4 != 3
X[32] = opt("In Zeile 3, weil eine falsche Aussage bedeutet: keine Lösung")
w33 = {"y = 2x − 3": (2, -3), "y = 2x + 1": (2, 1), "y = 3x + 1": (3, 1), "y = −2x + 1": (-2, 1)}
k33 = [k for k, (m, t) in w33.items() if anzahl(2, 1, m, t) == 0]; assert k33 == ["y = 2x − 3"]
X[33] = ex(k33[0])
ger = {"A": (1, 1), "B": (1, -2), "C": (-1, 3), "D": (-1, -1)}
X[34] = sum(1 for p, q in itertools.combinations(ger, 2) if anzahl(*ger[p], *ger[q]) == 0); assert X[34] == 2
o35 = {"I: y = 3x + 1 und II: y = 3x + 1": (3, 1, 3, 1), "I: y = 2x + 1 und II: y = 2x − 5": (2, 1, 2, -5), "I: y = x und II: y = −x": (1, 0, -1, 0), "I: y = 4x + 1 und II: y = 4x + 2": (4, 1, 4, 2)}
g35 = [k for k, v in o35.items() if v[0] == v[2] and anzahl(*v) != 0]; assert g35 == ["I: y = 3x + 1 und II: y = 3x + 1"]
X[35] = ex(g35[0])
# loesung_parameter (36-40)
xk = lambda k: F(6) / (k - 3)
k0 = [k for k in range(-20, 21) if k - 3 == 0]; k2 = [k for k in range(-20, 21) if k != 3 and xk(k) == 2]
assert k0 == [3] and k2 == [6]
X[36] = [xk(9), k0[0], k2[0]]
kk = [k for k in range(-20, 21) if 5 - k == 0]; assert kk == [5]
X[37] = [3, kk[0]]
X[38] = opt("Dort steht „keine Lösung“")
assert [k for k in range(-5, 12) if k - 2 == 0] == [2] and all(0 * x != 12 for x in range(-10, 10))
k39 = [F(k, 4) for k in range(-400, 400) if 2 * 4 + 1 == F(k, 4) * 4 - 3]; assert k39 == [3]
X[39] = k39[0]
assert anzahl(3, 5, 3, 0) == 0
assert all((3 * x + 5) - 3 * x == 5 for x in range(0, 50))
X[40] = opt("Die Taxis haben bei jeder Strecke verschiedene Preise")
# sachaufgabe (41-45)
s41 = solve(1, 1, 24, 5, 3, 100); assert s41 == (14, 10)
X[41] = [s41[0], s41[1] * 3]
h = [(x, y) for x in range(0, 6) for y in range(0, 6) if 3 * x + 2 * y == 7 and x + 3 * y == 7]; assert h == [(1, 2)]
c42 = [c for c in range(0, 10) if 1 + 2 * c == 7]; X[42] = [3, c42[0]]; assert c42 == [3]
s43 = solve(1, 1, 5, 2, 3, 12); assert s43 == (3, 2) and 2 * 3 + 3 * 2 == 12
X[43] = opt("5 Personen zahlen zusammen 12 €; ein Kind zahlt 2 €, ein Erwachsener 3 €.")
l44 = [l for b in range(1, 20) for l in [b + 5] if 2 * l + 2 * b == 34]; assert l44 == [11]
X[44] = l44[0]
m45 = [(h_, 10 - h_) for h_ in range(0, 11) if 2 * h_ + 4 * (10 - h_) == 27]; assert m45 == []
assert 2 * F(13, 2) + 4 * F(7, 2) == 27
X[45] = opt("Das ist unmöglich")

# ======================= messen.kreisberechnung =======================
PI = F("3.14")
# umfang (46-50)
u46 = PI * 50; n46 = [n for n in range(1, 500) if n * u46 == 31.4 * 100]; assert n46 == [20]
X[46] = [u46, n46[0]]
X[47] = [2, 2 * 7]
assert 3 * 10 < PI * 10 < 4 * 10
X[48] = opt("u liegt zwischen 30 cm und 40 cm")
X[49] = rund(PI * 50 - PI * 40, 1)
X[50] = rund(2 * PI * 33 - 2 * PI * 30, 1)
# flaeche (51-55)
A51 = PI * 10 * 10
X[51] = [A51, 20 * 20 - A51]
X[52] = [2, 7 * 7]; assert 14 // 2 == 7
A53 = PI * 6 * 6
opt53 = {"3,14 · 6 · 6": ev("3,14 · 6 · 6"), "3,14 · 12 · 12": ev("3,14 · 12 · 12"), "3,14 · 12 : 2": ev("3,14 · 12 : 2"), "3,14 · 6 · 2": ev("3,14 · 6 · 2")}
assert [k for k, v in opt53.items() if v == A53] == ["3,14 · 6 · 6"]
X[53] = ex("3,14 · 6 · 6")
X[54] = rund(PI * 4 * 4 * 5, 1)
X[55] = PI * 60 * 60; assert F(12, 10) * 100 / 2 == 60
# exakt (56-60)
r56 = F(14, 2)
X[56] = [r56, r56 * r56]
X[57] = [3, (12 // 2) ** 2]
cu = 2 * 6
X[58] = ex("12π cm"); assert cu == 12 and {"12π cm": 12, "6π cm": 6}["12π cm"] == cu
X[59] = 7 ** 2 - 4 ** 2
u60 = 2 * 4; X[60] = next(n for n in range(1, 200) if n * u60 == 120)
# verstehen (61-65)
f61 = F(3, 2) ** 2; X[61] = [400 * f61, (f61 - 1) * 100]
X[62] = [3, 3 ** 2]
a_gross, a_klein = 20 ** 2, 10 ** 2
assert a_gross > 3 * a_klein and a_gross == 400 and 3 * a_klein == 300
X[63] = opt("Mit der großen, denn sie hat 400π cm², die drei kleinen zusammen nur 300π cm²")
X[64] = F(120, 40) ** 2
X[65] = [2 * 10 - 2 * 5, 10 ** 2 - 5 ** 2]
# sektor (66-70)
anteil66 = F(6, 2 * 12)
X[66] = [anteil66 * 360, anteil66 * 12 * 12]
X[67] = [2, F(1, 6) * 2 * 6]
assert F(360, 5) == 72
X[68] = ex("72°")
X[69] = rund(F(360 * 10, 60) / 360 * PI * 12 * 12, 0)
X[70] = 8 * F(360, 40)
# zusammengesetzt (71-75)
X[71] = [15 ** 2 - 9 ** 2, F(15 ** 2 - 9 ** 2, 15 ** 2) * 100]
dreieck = F(8 * 8, 2); assert PI * 64 / 4 - dreieck > 0 and PI * 64 / 4 - 64 < 0
X[72] = [2, dreieck]
ring = {"π · 9² − π · 5²": "1 · 9² − 1 · 5²", "π · (9 − 5)²": "1 · (9 − 5)²", "π · 9² + π · 5²": "1 · 9² + 1 · 5²", "π · 9 · 5": "1 · 9 · 5"}
g73 = [k for k, v in ring.items() if ev(v) == 9 ** 2 - 5 ** 2]; assert g73 == ["π · 9² − π · 5²"]
X[73] = ex(g73[0])
X[74] = rund(PI * (4 ** 2 - 3 ** 2), 0)
X[75] = F(10 ** 2 - 5 ** 2, 5 ** 2)

# ======================= funktionen.gebrochen =======================
def hyp(a, b, c, x):
    return F(a) / (F(x) + b) + c


# definitionsmenge (76-80)
b76 = [b for b in range(-20, 21) if 3 + b == 0]; assert b76 == [-3]
X[76] = [b76[0], hyp(8, b76[0], 2, 1)]
assert 1 - 1 == 0
X[77] = [3, [x for x in range(-10, 11) if x - 1 == 0][0]]
nen = {"f(x) = 3/(x − 5) + 7": 5, "f(x) = 3/(x + 5) + 7": -5, "f(x) = 5/(x − 3) + 7": 3, "f(x) = 3/x − 5": 0}
g78 = [k for k, v in nen.items() if v == 5]; assert g78 == ["f(x) = 3/(x − 5) + 7"]
X[78] = ex(g78[0])
X[79] = [v for v in range(1, 100) if v - 10 == 0][0]
assert [hyp(6, -2, 1, x) for x in (0, 1, 3, 4)] == [-2, -5, 7, 4]
X[80] = opt("Dort bleibt das Feld leer")
# asymptoten (81-85)
b81, c81 = 1, 4
a81 = [a for a in range(-20, 21) if hyp(a, b81, c81, 1) == 6]; assert a81 == [4]
X[81] = [b81, c81, a81[0]]
X[82] = [3, 0]
as83 = {"f(x) = 2/(x − 3) + 1": (3, 1), "f(x) = 2/(x + 3) + 1": (-3, 1), "f(x) = 2/(x − 3) − 1": (3, -1), "f(x) = 2/(x − 1) + 3": (1, 3)}
g83 = [k for k, v in as83.items() if v == (3, 1)]; assert g83 == ["f(x) = 2/(x − 3) + 1"]
X[83] = ex(g83[0])
X[84] = 5 - (-2)
X[85] = next(n for n in range(1, 1000) if F(48, n) + 3 < 4)
# achsenpunkte (86-90)
a86 = [a for a in range(-20, 21) if hyp(a, 1, -3, 0) == 3]; assert a86 == [6]
n86 = [x for x in range(-20, 21) if x != -1 and hyp(6, 1, -3, x) == 0]; assert n86 == [1]
X[86] = [a86[0], n86[0]]
n87 = [x for x in range(-20, 21) if x != 5 and hyp(10, -5, 2, x) == 0]; assert n87 == [0]
X[87] = [2, n87[0]]
assert hyp(8, 1, -2, 0) == 6 and hyp(8, 1, -2, 3) == 0
X[88] = opt("A ist der Schnittpunkt mit der y-Achse, B ist die Nullstelle.")
c89 = [c for c in range(-20, 21) if hyp(4, 2, c, 2) == 0]; assert c89 == [-1]
X[89] = c89[0]
assert not [x for x in range(-200, 200) if x != 1 and hyp(5, -1, 0, x) == 0]
X[90] = opt("Weil c null ist: Die x-Achse ist dann die waagrechte Asymptote")
# parameter (91-95)
b91 = [b for b in range(-9, 10) if -b == -2]; c91 = 3
assert b91 == [2]
X[91] = [b91[0], c91, 1 - 2, 1 + 3]
X[92] = [2, -4]
as93 = {"f(x) = 1/(x − 2) + 1": (2, 1), "f(x) = 1/(x + 2) + 1": (-2, 1), "f(x) = 1/(x − 2) − 1": (2, -1), "f(x) = 1/(x − 1) + 2": (1, 2)}
g93 = [k for k, v in as93.items() if v == (2, 1)]; assert g93 == ["f(x) = 1/(x − 2) + 1"]
X[93] = ex(g93[0])
assert 2 * 5 == 10
X[94] = 2 - 3
as95 = {"f(x) = 1/(x − 3) + 2": (-3, 2), "f(x) = 1/(x + 3) + 2": (3, 2), "f(x) = 1/(x − 3) − 2": (-3, -2), "f(x) = 1/(x − 4) + 3": (-4, 3)}
g95 = [k for k, v in as95.items() if 4 + v[0] == 1 and 1 + v[1] == 3]
assert g95 == ["f(x) = 1/(x − 3) + 2"]
X[95] = ex(g95[0])
# beurteilen (96-100)
a96 = [a for a in range(-30, 31) if hyp(a, -2, 3, 0) == 0]; assert a96 == [6]
b96 = not [x for x in range(-300, 300) if x != 2 and hyp(6, -2, 3, x) == 3]; assert b96
c96 = False  # x = 2 ist nicht in D
X[96] = [a96[0], 3, 2]  # 3: Asymptote, nie angenommen (b96); 2: Lücke
assert not [x for x in range(-300, 300) if x != -1 and hyp(2, 1, -3, x) == -3]
X[97] = [3, 0]
X[98] = opt("Das ist falsch, denn x = 2 liegt außerhalb von D")
X[99] = next(x for x in range(2, 1000) if hyp(5, -1, 2, x) < F(5, 2))
fs = {"f(x) = 5/(x − 2) + 4": (5, -2, 4), "f(x) = 5/(x − 2) − 4": (5, -2, -4), "f(x) = 4/(x − 2) + 3": (4, -2, 3), "f(x) = 4/(x − 3) + 5": (4, -3, 5)}
nie = [k for k, (a, b, c) in fs.items() if not [x for x in (F(n, 8) for n in range(-2400, 2400)) if x + b != 0 and hyp(a, b, c, x) == 4]]
assert nie == ["f(x) = 5/(x − 2) + 4"]
X[100] = ex(nie[0])


def lade():
    for p in sorted(DATEN.glob("*.json")):
        try: d = json.loads(p.read_text(encoding="utf-8"))
        except Exception: continue
        if not isinstance(d, dict): continue
        for x in d.get("aufgaben", []):
            if isinstance(x, dict) and "aufgabe" in x:
                try: n = int(x["kennung"].split("-")[1])
                except Exception: continue
                yield n, x


abw = 0
n_ok = 0
for n, x in sorted(lade(), key=lambda t: t[0]):
    k = x["kennung"]; a = x["aufgabe"]; y = a["y"]; rd = x.get("runden")
    if n not in X:
        print(f"{k}: kein erwarteter Wert in gegenrechnung.py"); abw += 1; continue
    soll = X[n]
    if y == "zahl":
        if ev(a["o"]["wert"]) != F(soll): print(f"{k}: Lösung {a['o']['wert']} ≠ {soll}"); abw += 1
        if rund(ev(x["loesung_rechnung"]), rd) != rund(F(soll), rd): print(f"{k}: loesung_rechnung ergibt {rund(ev(x['loesung_rechnung']), rd)} ≠ {soll}"); abw += 1
        if a["o"]["wert"] in [fb["antwort"] for fb in x["fehlbilder"]]: print(f"{k}: Fehlbild gleich Lösung"); abw += 1
    elif y == "luecken":
        if [ev(v) for v in a["o"]["werte"]] != [F(v) for v in soll]: print(f"{k}: Lücken {a['o']['werte']} ≠ {soll}"); abw += 1
        if [ev(r) for r in x["loesung_rechnung"]] != [F(v) for v in soll]: print(f"{k}: loesung_rechnung ≠ {soll}"); abw += 1
        for fb in x["fehlbilder"]:
            if fb["antwort"] == a["o"]["werte"][fb["luecke"] - 1]: print(f"{k}: Fehlbild gleich Lösung"); abw += 1
    elif y == "auswahl":
        opts, i = a["a"], a["o"]["index"]
        art, t = soll
        treffer = [j for j, o in enumerate(opts) if (o == t if art == "ex" else t in o)]
        if treffer != [i]: print(f"{k}: Marker „{t}“ trifft Optionen {treffer}, Lösungsindex {i}"); abw += 1
        if len(set(opts)) != len(opts): print(f"{k}: doppelte Optionen"); abw += 1
        if {fb["index"] for fb in x["fehlbilder"]} != set(range(len(opts))) - {i}: print(f"{k}: Fehlbild-Indizes"); abw += 1
    for fb in x["fehlbilder"]:
        if "rechnung" in fb and isinstance(fb.get("antwort"), (int, float)):
            if rund(ev(fb["rechnung"]), rd) != F(str(fb["antwort"])): print(f"{k}: Fehlbild-Rechnung {fb['rechnung']} = {rund(ev(fb['rechnung']), rd)} ≠ {fb['antwort']}"); abw += 1
    n_ok += 1
print(f"{n_ok} Aufgaben gegengerechnet, {abw} Abweichungen")
sys.exit(1 if abw else 0)
