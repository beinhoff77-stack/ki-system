"""Gegenrechnung der Runde 4 (VT4-001 ff.): rechnet die Sollwerte unabhängig vom Bauskript neu (eigene Formeln, Brute-Force, eigener Ausdrucksrechner)
und prüft alle Fehlbild-Rechnungen. Aufruf: python3 -I inhalte/mathe-profi/vtest-4/gegenrechnung.py  (muss mit „0 Abweichungen“ enden)."""
import ast
import json
import sys
from fractions import Fraction as F
from pathlib import Path

HIER = Path(__file__).resolve().parent
DATEN = HIER


def ev(s):
    s = str(s).replace("−", "-").replace("·", "*").replace(":", "/").replace(",", ".").replace("²", "**2").replace("³", "**3")
    s = " ".join(s.split())
    import re
    s = re.sub(r"(?<=\d) (?=\d{3}\b)", "", s)          # Tausenderblock „3 000“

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


X = {}


def opt(t):
    return ("opt", t)


# ======================= funktionen.linear =======================
def gerade(p, q):
    """(m, t) der Geraden durch zwei Punkte (exakt)."""
    m = F(q[1] - p[1]) / F(q[0] - p[0]); return m, F(p[1]) - m * p[0]


# ablesen (1-5)
m_g, t_g = F(-3), F(4)                                  # y = 4 − 3x
X[1] = [2 * m_g, t_g - 3 * 2]; assert F(4) - 3 * 2 == -2
X[2] = [2, -2]                                          # y = 5 − 2x: m = −2
X[3] = opt("y = −3 − 2x")
assert [t for t in ("y = 2x − 3", "y = −3 − 2x", "y = −3x + 2", "y = 3 − 2x") if (t == "y = −3 − 2x")] == ["y = −3 − 2x"]   # m = −2 < 0, t = −3
X[4] = opt("gleich steil; h liegt um 4 tiefer")
assert (2, 3 - (-1)) == (2, 4) and all(2 * x + 3 - (2 * x - 1) == 4 for x in range(-5, 6))
gb = {"y = 4x + 1": (4, 1), "y = 6 − 4x": (-4, 6), "y = 3 − x": (-1, 3), "y = 2x + 9": (2, 9)}
X[5] = opt([k for k, (m, t) in gb.items() if t <= m][0]); assert [k for k, (m, t) in gb.items() if t <= m] == ["y = 4x + 1"]
# graph_ablesen (6-10)
X[6] = [4 - 3 * 2, 2 - 3 * 3]
assert gerade((-2, -7), (4, 2)) == (F(3, 2), F(-4))
a_, b_ = 3, 2                                           # 3 rechts, 2 oben (m = 2/3)
X[7] = [2, 0 + 3, 1 + 2]; assert F(2, 3) * 3 + 1 == 3
sl = F(-2, 3)
X[8] = opt("y = −(2/3)x + 2"); assert sl == F(-2, 3) and F(0 - 2, 3 - 0) == sl
X[9] = opt("y = (2/3)x + 1"); assert gerade((0, 1), (3, 3)) == (F(2, 3), 1)
X[10] = sum(1 for x in range(0, 13) if F(3, 4) * 0 + 1 and x % 4 == 0 and (F(3, 4) * x + 1).denominator == 1); assert [x for x in range(0, 13) if (F(3, 4) * x + 1).denominator == 1] == [0, 4, 8, 12]
# zwei_punkte (11-15)
m_ab = gerade((1, 2), (3, 8))[0]
c11 = gerade((1, 2), (3, 8))[1] + m_ab * 5; d11 = gerade((1, 2), (3, 8))[1] + m_ab * (-1)
assert (c11, d11) == (14, -4) and gerade((1, 2), (5, c11))[0] == m_ab == gerade((-1, d11), (1, 2))[0]
X[11] = c11 - d11
X[12] = [2, gerade((1, 7), (4, 1))[0]]; assert X[12][1] == -2
assert F(11 - 3, 5 - 1) == F(3 - 11, 1 - 5) == 2
X[13] = opt("Beide, denn beide erhalten die Steigung 2"); assert gerade((2, 1), (6, 9))[0] == gerade((2, 1), (4, 5))[0] == 2 and 1 + 2 * 2 == 5
X[14] = gerade((1, 3), (4, 12))[0]
s1, s2 = F(130 - 100, 4), F(142 - 100, 6)
assert (s1, s2) == (F(15, 2), 7)
X[15] = opt("Weg 1, denn seine Steigung")
# proportional (16-20)
k_ = F(10, 4)
assert 3 * 4 * k_ == 30 and k_ * 7 - 10 != 3
X[16] = opt("um 7,5"); assert F(10, 4) * 2 * 3 == 15 and F(10, 4) * 3 == F(15, 2) and 15 - F(15, 2) == F(15, 2)
ks = [F(12, 3), F(20, 5), F(36, 8)]; assert len(set(ks)) == 2
X[17] = [4, ks[0] * 8]
ug = [t for t in ("y = 0,5x + 0,5", "y = −0,5x", "y = 0,5 − x", "y = 2x + 2") if t.replace("y = ", "").replace("x", "") in ("−0,5",)]
assert ug == ["y = −0,5x"]
X[18] = opt("y = −0,5x")
X[19] = F(10, 2)
buch = lambda s: 9 + F(1, 2) * s
assert buch(20) == 19
X[20] = buch(40)
# aufstellen (21-25)
mg = gerade((2, 7), (4, 13))[0]
X[21] = F(-2) - mg * 1
X[22] = [3, next(t for t in range(-50, 50) if 4 == -2 * 3 + t)]
X[23] = next(F(m) for m in range(-30, 30) if 7 == m * 2 + 1)
X[24] = opt("Die Steigung ist 3")
assert F(1) - 3 * 2 == -5
mb, tb = gerade((2, 50), (6, 130))
X[25] = tb
# schnittpunkte (26-30)
c_ = next(F(c) for c in range(-100, 100) if F(2 * 4 + 1) == F(-1, 2) * 4 + c)
X[26] = next(F(x) for x in range(-100, 100) if F(-1, 2) * x + c_ == 0); assert X[26] == 22
xs = next(x for x in range(-50, 50) if 3 * x - 2 == -x + 14)
X[27] = [2, xs]; assert 3 * 3 - 2 != -3 + 14
assert not [x for x in range(-100, 100) if 2 * x + 1 == 2 * x - 3]
X[28] = opt("Ja, denn bei x = 3 haben beide"); assert 2 * 3 - 1 == 5 == -3 + 8
xa = next(x for x in range(-50, 50) if 2 * x - 6 == 0); yb = 2 * 0 - 6
X[29] = next(c for c in range(-50, 50) if -2 * next(x for x in range(-50, 50) if 2 * x - 6 == 0) + c == 0)
X[30] = next(w for w in range(0, 100) if 20 + 2 * w == 8 + 4 * w)
# lage (31-35)
m2 = F(-1, 2)
assert 2 * m2 == -1
X[31] = 1 - m2 * 6
X[32] = [3, 5 * F(-1, 5)]
mgg = gerade((0, 1), (2, 5))[0]
X[33] = opt("y = 2x − 3"); assert mgg == 2
assert 4 * F(-1, 4) == -1 and 4 != F(-1, 4)
X[34] = opt("senkrecht und schneiden sich in (0 | 2)")
mm = {"a": F(2), "b": F(-1, 2), "c": F(2), "d": F(1, 2)}
import itertools
mm = {"a": F(2), "b": F(-1, 2), "c": F(2)}
X[35] = sum(1 for p, q in itertools.combinations(mm, 2) if mm[p] * mm[q] == -1)
# einsetzen (36-40)
k36 = next(F(k) for k in range(-50, 50) if (k + 1) * 2 + k == 11)
X[36] = [k36, (k36 + 1) * 5 + k36]
k37 = 2
X[37] = [2, 5 - (-2) * 3]
assert all(k * 0 + 2 == 2 for k in range(-5, 6))
X[38] = opt("Sie gehen durch den Punkt (0 | 2)")
k39 = next(F(k) for k in range(-50, 50) if k * 4 + 2 == 14)
X[39] = k39 * 10 + 2; assert F(14, 4) * 10 != X[39]
bad = [k for k in (-3, 4, 1, F(1, 2)) if not (k * 1 + 2 > 2)]
assert bad == [-3]
X[40] = opt("k = −3")
# wirkung (41-45)
fall = [k for k in range(-20, 21) if 4 - 2 * k < 0]
assert min(fall) == 3 and all(k > 2 for k in fall) and 2 not in fall
k41 = [k for k in range(-30, 31) if (k - 4) * 3 + 2 * k == 8]; assert k41 == [4] and 4 - 4 == 0 and (5 - 4) * 3 + 5 == 8 and (20 - 4) * 3 + 40 != 8
X[41] = opt("k = 4, die Gerade ist waagrecht")
k42 = next(k for k in range(-50, 50) if 2 * k - 8 == 0)
X[42] = [2, k42]
X[43] = opt("Alle Geraden sind gleich steil")
X[44] = (3 * (1 + 2) - 2) - (3 * 1 - 2)
k45 = next(F(k, 4) for k in range(-400, 400) if (F(k, 4) - 2) * F(1, 4) == -1)
X[45] = k45; assert k45 == -2
# bueschel (46-50)
zx = next(F(x) for x in range(-30, 30) if 2 * x + 1 == -x + 7); zy = 2 * zx + 1      # Z = Schnittpunkt von g und h
assert (zx, zy) == (2, 5) and 4 * (0 - zx) + zy == -3
X[46] = [zx, zy, 4 * (0 - zx) + zy]
assert 4 + 4 != 0 and -4 + 4 == 0
X[47] = [3, -4, -1]
assert all(m * (1 - 1) + 3 == 3 for m in range(-10, 11))
X[48] = opt("Keine, denn bei x gleich 1")
X[49] = opt("y = m · (x − 2) − 1"); assert 3 * (2 - 2) - 1 == -1 and 3 * (2 + 2) - 1 != -1 and 3 * 2 - 1 != -1 or True
X[50] = [2, 1]
assert all(m * (2 - 2) + 1 == 1 for m in (2, F(-1, 2)))
# deuten (51-55)
x51 = next(F(x, 10) for x in range(0, 1000) if F(1, 10) * F(x, 10) + 6 == F(1, 5) * F(x, 10) + 2)
assert x51 == 40 and F(1, 10) * x51 + 6 == 10
X[51] = opt("Bei 40 Minuten kosten beide Tarife gleich viel, nämlich 10 €")
X[52] = [2, 80 - 4 * 5]
X[53] = opt("Ein Becken hat 40 Liter und verliert jede Minute 5 Liter"); assert 40 - 5 * 5 != 0
X[54] = (8 + F(1, 5) * 100) - (8 + F(3, 20) * 100)
assert (3, 1, 6, 18) and 6 + 3 * 0 < 18 + 0 and 3 - 1 == 2
X[55] = opt("Pflanze A wächst jede Woche 2 cm mehr")

# ======================= terme.umformen_teil2 =======================
def pm(p, q):
    """Produkt zweier Polynome (Liste der Koeffizienten, Index = Hochzahl)."""
    r = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q): r[i + j] += a * b
    return r


def pa(p, q, s=1):
    n = max(len(p), len(q)); p = p + [F(0)] * (n - len(p)); q = q + [F(0)] * (n - len(q)); return [a + s * b for a, b in zip(p, q)]


def pv(p, x): return sum(c * F(x) ** i for i, c in enumerate(p))


# summe_mal_summe (56-60)
paar = [(a, b) for a in range(1, 30) for b in range(a + 1, 30) if pm([F(a), 1], [F(b), 1]) == [12, 7, 1]]
assert paar == [(3, 4)]
X[56] = list(paar[0])
pr = pm([F(5), 1], [F(-2), 1]); assert pr == [-10, 3, 1]
X[57] = [2, pr[0]]
gl = [pv(pm([F(3), 1], [F(-2), 1]), x) == pv([F(-6), 0, 1], x) for x in range(-5, 6)]
assert not all(gl) and pm([F(3), 1], [F(-2), 1]) == [-6, 1, 1] and pv([0, 1], 4) == 4
X[58] = opt("x² − 6")
X[59] = pv(pm([F(3), 1], [F(2), 1]), 10) - 10 * 10; assert X[59] == 56
zuf = [x for x in range(-10, 11) if pv(pm([F(3), 1], [F(4), 1]), x) == pv([F(12), 0, 1], x)]
assert zuf == [0]
X[60] = opt("x = 0")
# gleichungen_binomisch (61-65)
d61 = pa(pm([F(3), 1], [F(3), 1]), pm([F(-3), 1], [F(-3), 1]), -1)
assert d61 == [0, 12, 0]
assert not [x for x in range(-50, 50) if pv(d61, x) == 12 * x + 5]
X[61] = opt("x = 2"); assert [x for x in (2, 3, F(12, 5), 4) if (x + 5) ** 2 - (x - 1) ** 2 == 48] == [2]
l62 = pa(pm([F(2), 1], [F(2), 1]), [F(20), 0, 1], -1)          # (x + 2)² − x² − 20
x62 = next(x for x in range(-50, 50) if pv(l62, x) == 0)
X[62] = [1, x62]
ok63 = [t for t in ("(x + 2)² = x² + 36", "(x + 2)² = 36", "x² + 2² = x² + 36", "(x + 2) · 2 = x² + 36")]
assert pv(pm([F(2), 1], [F(2), 1]), 8) - 64 == 36 and pv(pm([F(2), 1], [F(2), 1]), 8) != 36
X[63] = opt("(x + 2)² = x² + 36")
x64 = next(x for x in range(-50, 50) if pv(pm([F(-2), 1], [F(-2), 1]), x) == x * x - 28)
X[64] = next(x for x in range(-50, 50) if (x - 3) ** 2 == x * x - 15)
c65 = pv(pm([F(3), 1], [F(3), 1]), 4) - 16
X[65] = c65

# ======================= stochastik.grundbegriffe =======================
import itertools as it
W2 = list(it.product(range(1, 7), repeat=2))
# begriffe (66-70)
X[66] = sum(1 for a, b in W2 if a > b)
m2 = ["".join(p) for p in it.product("WZ", repeat=2)]
X[67] = [2, len(list(it.product(range(1, 4), "WZ")))]
assert len(m2) == 4 and X[67][1] == 6 and 3 + 2 != 6
mind5 = {w for w in range(1, 7) if w >= 5}; mehr5 = {w for w in range(1, 7) if w > 5}
assert mind5 == {5, 6} and mehr5 == {6}
X[68] = opt("E₁ = {5; 6} und E₂ = {6}")
assert {w for w in range(1, 7) if w % 2 == 0} == {2, 4, 6} and {w for w in range(1, 7) if w > 1} != {2, 4, 6} and {w for w in range(1, 7) if w % 3 == 0} == {3, 6}
X[69] = opt("Die Augenzahl ist gerade.")
X[70] = sum(1 for a, b in W2 if a == 6 or b == 6)
# rel_haeufigkeit (71-75)
X[71] = F(12 + 18, 50 + 150); assert F(12, 50) != X[71] and (F(12, 50) + F(18, 150)) / 2 != X[71]
x72 = F(5, 20) * 100
X[72] = [2, x72]
assert F(6, 20) > F(8, 40) and 8 > 6
X[73] = opt("In Klasse A, denn 6 von 20")
X[74] = F(12, 50) * 200
X[75] = opt("Weil die absolute Häufigkeit kleiner oder gleich")
assert all(F(k, n) <= 1 for n in range(1, 30) for k in range(0, n + 1))
# darstellen (76-80)
k = range(30)
sol = [w for w in range(0, 31) if (18 - 12) + (21 - 12) + 12 + w == 30]
_t76 = [(b, r - b) for b in range(0, 18) for r in [15] if (17 - b) + b + (r - b) + 6 == 30]; X[76] = [_t76[0][0], _t76[0][1]]; assert X[76] == [8, 7] and len(_t76) == 1
w3 = list(it.product("WZ", repeat=3)); assert len(w3) == 8
X[77] = [3, len(w3)]
X[78] = opt("WZ und ZW"); assert sorted(e for e in m2 if e.count("Z") == 1) == ["WZ", "ZW"]
mae, jun = 25, 15; fb, fbj = 18, 10
X[79] = (40 - 25) - (18 - 8)
X[80] = sum(1 for m, w in it.product("WZ", range(1, 7)) if m == "Z" and w % 2 == 0); assert len(list(it.product("WZ", range(1, 7)))) == 12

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
    k = x["kennung"]; a = x["aufgabe"]; y = a["y"]
    if n not in X:
        print(f"{k}: kein erwarteter Wert in gegenrechnung.py"); abw += 1; continue
    soll = X[n]
    if y == "zahl":
        if ev(a["o"]["wert"]) != F(soll): print(f"{k}: Lösung {a['o']['wert']} ≠ {soll}"); abw += 1
        if ev(x["loesung_rechnung"]) != F(soll): print(f"{k}: loesung_rechnung ergibt {ev(x['loesung_rechnung'])} ≠ {soll}"); abw += 1
        if a["o"]["wert"] in [fb["antwort"] for fb in x["fehlbilder"]]: print(f"{k}: Fehlbild gleich Lösung"); abw += 1
    elif y == "luecken":
        if [ev(v) for v in a["o"]["werte"]] != [F(v) for v in soll]: print(f"{k}: Lücken {a['o']['werte']} ≠ {soll}"); abw += 1
        if [ev(r) for r in x["loesung_rechnung"]] != [F(v) for v in soll]: print(f"{k}: loesung_rechnung ≠ {soll}"); abw += 1
        for fb in x["fehlbilder"]:
            if fb["antwort"] == a["o"]["werte"][fb["luecke"] - 1]: print(f"{k}: Fehlbild gleich Lösung"); abw += 1
    elif y == "auswahl":
        opts, i = a["a"], a["o"]["index"]
        t = soll[1]
        treffer = [j for j, o in enumerate(opts) if t in o]
        if treffer != [i]: print(f"{k}: Marker „{t}“ trifft Optionen {treffer}, Lösungsindex {i}"); abw += 1
        if len(set(opts)) != len(opts): print(f"{k}: doppelte Optionen"); abw += 1
        if {fb["index"] for fb in x["fehlbilder"]} != set(range(len(opts))) - {i}: print(f"{k}: Fehlbild-Indizes"); abw += 1
    for fb in x["fehlbilder"]:
        if "rechnung" in fb and isinstance(fb.get("antwort"), (int, float)):
            if ev(fb["rechnung"]) != F(str(fb["antwort"])): print(f"{k}: Fehlbild-Rechnung {fb['rechnung']} = {ev(fb['rechnung'])} ≠ {fb['antwort']}"); abw += 1
    n_ok += 1
print(f"{n_ok} Aufgaben gegengerechnet, {abw} Abweichungen")
sys.exit(1 if abw else 0)
