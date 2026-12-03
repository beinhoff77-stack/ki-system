"""Gegenrechnung der Ergänzung zu Runde 3 (VT3-127 ff.): rechnet die Sollwerte unabhängig vom Bauskript neu (eigene Formeln, Brute-Force, eigener Ausdrucksrechner)
und prüft alle Fehlbild-Rechnungen. Aufruf: python3 -I inhalte/mathe-profi/vtest-3/ergaenzung/gegenrechnung.py  (muss mit „0 Abweichungen“ enden)."""
import ast
import json
import sys
from fractions import Fraction as F
from pathlib import Path

HIER = Path(__file__).resolve().parent
DATEN = HIER.parent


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


# ======================= gleichungen.formeln =======================
# zwei_schritte
for K_, G_, p_ in [(20, 4, 2), (50, 8, 3), (31, 5, 2)]:           # Bens Umstellung gleichwertig zu (K − G) : p, die falsche K : p − G nicht
    assert F(K_) / p_ - F(G_) / p_ == F(K_ - G_) / p_ and F(K_) / p_ - G_ != F(K_ - G_) / p_
X[127] = opt("Beide haben recht")
# Fehler-Detektiv Umfang: U = 2a + 2b, a = 8, U = 30
b_ = next(b for b in range(1, 40) if 2 * 8 + 2 * b == 30)
assert (30 - 8) / 2 == 11 and 2 * 8 + 2 * 11 != 30
X[128] = [2, b_]
# Rätsel A (x -> 2x + 6 = 30), B (x -> (x + 6) · 2 = 30), natürliche Zahlen
X[129] = [next(x for x in range(0, 100) if 2 * x + 6 == 30), next(x for x in range(0, 100) if (x + 6) * 2 == 30)]
assert 30 / 2 - 6 == 9 and (30 - 6) / 2 == 12
# Kletterpark: nur die 24 € gehören zu den Stunden
h_ = next(h for h in range(0, 50) if 6 + 4 * h == 30)
assert h_ == 6 and F(30, 4) - 6 == F(3, 2) and F(30, 4 + 6) == 3
X[130] = opt("Weil nur 24 der 30 €")
# Fotoladen: Abzüge mit G = 3 und G = 1 bei 12 €
n3 = next(n for n in range(0, 500) if F(3) + F(1, 5) * n == 12)
n1 = next(n for n in range(0, 500) if F(1) + F(1, 5) * n == 12)
assert (n3, n1) == (45, 55)
X[131] = n1 - n3
# einsetzen
# Lieferwagen: 60 km hin mit 30, zurück mit 20 km/h
t_hin = next(F(t, 2) for t in range(1, 40) if F(60) / F(t, 2) == 30)
t_rueck = next(F(t, 2) for t in range(1, 40) if F(60) / F(t, 2) == 20)
assert (t_hin, t_rueck) == (2, 3)
X[132] = F(120) / (t_hin + t_rueck)
assert F(30 + 20, 2) != X[132]
# Wanderin: 3 000 m, 6 km/h; richtige Zeit in Minuten; falsche Zeile 3 (m : km/h)
X[133] = [3, next(m for m in range(1, 600) if F(3, 6) * 60 == m)]
assert F(3000) / 6 == 500
# Radfahrer: Strecke aus 12 km/h · 3 h, Zeit bei 18 km/h
s_ = next(s for s in range(1, 200) if F(s, 12) == 3)
X[134] = F(s_, 18)
# Dichte: g/cm³ · cm³ = g (Einheiten als Exponenten: g^a · cm^b)
def einh(g, cm): return (g, cm)
rho = einh(1, -3); V = einh(0, 3)
assert (rho[0] + V[0], rho[1] + V[1]) == (1, 0)                     # ρ · V: nur g
assert (rho[0] - V[0], rho[1] - V[1]) == (1, -6)                    # ρ : V: g/cm⁶
X[135] = opt("Es stimmt nicht, denn aus km · km/h wird km²/h")
# Beet: u = 2 (l + b), l = 6, u = 26
b2 = next(b for b in range(1, 100) if 2 * (6 + b) == 26)
X[136] = [b2, 6 * b2]

# ======================= zahlen.ganz =======================
# deuten
def vorzeichen(richtung, plus_richtung):                  # +1, wenn die Richtung als plus festgelegt ist, sonst −1
    return 1 if richtung == plus_richtung else -1
X[137] = [3 * vorzeichen("hinten", "vorn"), 2 * vorzeichen("hinten", "hinten")]
assert X[137] == [-3, 2]
X[138] = [2, -18]                                          # nur „unter null“ braucht ein Minus, Zeile 2
X[139] = opt("Eva hat 35 € Schulden und Jan")
X[140] = opt("denn ein Taucher ist 2 m unter")
X[141] = opt("Ort A liegt 120 m über dem Meeresspiegel und Ort B liegt 5 m darunter")
# ordnen
lsg = [(a, b, c) for a in range(-3, 0) for b in range(-3, 0) for c in range(-3, 0) if len({a, b, c}) == 3 and a < b and c < a]
assert len(lsg) == 1
X[142] = list(lsg[0])
assert min([-9, 4, -2, 0]) == -9 and sorted([-9, 4, -2, 0]) != [-2, -9, 0, 4]
X[143] = [3, min([-9, 4, -2, 0])]
X[144] = len([z for z in (-7, 3, -1, 0, -12, 5) if z < -2])
paare = {"−9 und 3": (-9, 3), "−1 und 6": (-1, 6), "4 und 9": (4, 9), "−2 und 7": (-2, 7)}
gegen = [t for t, (p, q) in paare.items() if (abs(p) > abs(q)) != (p > q)]
assert gegen == ["−9 und 3"]
X[145] = opt(gegen[0])
ergebn = {"A": -3, "B": 2, "C": -7, "D": 0}
X[146] = opt("Spieler " + min(ergebn, key=ergebn.get) + ", denn")
# schriftlich
assert 4873 + 2968 == 7841 and 4873 + 2968 - 100 == 7741
X[147] = opt("Falsch, richtig ist 7 841")
def schriftlich_ohne_uebertrag_hunderter(a, b):          # Fehlerbild: Übertrag der Zehner vergessen
    e, z, h = a % 10 + b % 10, (a // 10) % 10 + (b // 10) % 10, a // 100 + b // 100
    ue = e // 10; z += ue; uz = z // 10
    return (h) * 100 + (z % 10) * 10 + e % 10
assert schriftlich_ohne_uebertrag_hunderter(468, 357) == 725
X[148] = [3, 468 + 357]
X[149] = next(d for d in range(10) if 354 + 200 + 10 * d + 8 == 602)
X[150] = opt("Weil die 1 für 1 Zehner steht")
X[151] = 1000000 - 387654
assert 387654 + X[151] == 1000000
# umkehraufgabe
X[152] = next(a for a in range(-50, 50) if 5 + a == -2)
X[153] = [3, next(x for x in range(-50, 50) if x - 6 == -2)]
X[154] = next(x for x in range(-200, 200) if x - 40 == -15)
gl = {"x − (−4) = 1": lambda x: x + 4 == 1, "x + (−4) = 1": lambda x: x - 4 == 1, "x − (−4) = −7": lambda x: x + 4 == -7, "x + 4 = 7": lambda x: x + 4 == 7}
assert [t for t, f in gl.items() if f(-3)] == ["x − (−4) = 1"]
X[155] = opt("x − (−4) = 1")
x_l = next(x for x in range(-50, 50) if x - 5 == -9)
assert x_l == -4 and -14 - 5 != -9 and 4 - 5 != -9
X[156] = opt("richtig ist x = −4")
# sach
t_m, t_mi, t_a = -3, -3 + 8, -3 + 8 - 9
X[157] = max(t_m, t_mi, t_a) - min(t_m, t_mi, t_a)
X[158] = [2, -12 + 20 - 15]
assert -12 + 20 == 8
X[159] = -18 + 7 - 4
terme = {"Ein Taucher ist 8 m unter Wasser und taucht 5 m nach oben": -8 + 5, "Ein Taucher ist 8 m unter Wasser und taucht 5 m weiter nach unten": -8 - 5, "Ein Taucher ist 5 m unter Wasser und taucht 8 m nach oben": -5 + 8, "Ein Kind hat 8 € Schulden und bekommt 13 € geschenkt": -8 + 13}
assert [k for k, v in terme.items() if v == -8 + 5] == ["Ein Taucher ist 8 m unter Wasser und taucht 5 m nach oben"] and len(set(terme.values())) == 4
X[160] = opt("Ein Taucher ist 8 m unter Wasser und taucht 5 m nach oben")
anna, tim = -30 + 20, -45 + 40
X[161] = [anna, tim, tim - anna]

# ======================= zahlen.potenzen_basis =======================
X[162] = next(n for n in range(1, 40) if 2 ** n > 200)
assert 2 ** 7 < 200
X[163] = [3, 6 ** 3]
assert 36 * 36 != 6 ** 3
assert 2 ** 8 == 2 * 2 ** 7 == 256 and 128 + 1 != 256
X[164] = opt("256, denn bei 2⁸")
X[165] = 5 ** 4
assert 4 ** 5 == 1024
X[166] = next(b for b in range(1, 100) if b ** 4 == 81)
paare_ab = [(a, b) for a in range(1, 6) for b in range(1, 6) if a < b and a ** b == b ** a]
assert paare_ab == [(2, 4)]
X[167] = list(paare_ab[0])
X[168] = [4, 3 ** 4 - 4 ** 3]
assert 3 ** 4 != 4 ** 3
X[169] = opt("In Fall A hören es mehr Personen, denn 3⁴ = 81")
paare = {"5 und 1": (5, 1), "4 und 3": (4, 3), "2 und 1": (2, 1), "7 und 1": (7, 1)}
neg = [t for t, (p, q) in paare.items() if not (p ** q > q ** p)]
assert neg == ["4 und 3"] and 3 ** 2 > 2 ** 3
X[170] = opt(neg[0])
X[171] = opt("3⁴")
assert 3 ** 4 == 81 and 4 ** 3 == 64 and 3 * 4 == 12
X[172] = (-1) ** 99 + (-1) ** 100 + (-1) ** 101
assert (-5) ** 2 == 25 and -(5 ** 2) == -25
X[173] = [2, -(5 ** 2)]
assert (-3) ** 4 > 0 > (-3) ** 5
X[174] = opt("(−3)⁴ ist positiv, (−3)⁵ ist negativ")
X[175] = (-3) ** 4 - (-(3 ** 4))
assert not [x for x in range(-200, 200) if x ** 2 == -9]
X[176] = opt("Es gibt keine solche Zahl")

# ======================= Ersätze nach dem zweiten Blindlauf (VT3-127, 132, 133, 135, 140, 142, 155, 157, 167, 169, 170, 171, 175, 176) =======================
X[127] = max(s for s in range(0, 100) if 6 + 4 * s <= 53)
assert 6 + 4 * 12 > 53 and X[127] == 11
X[132] = next(F(v) for v in range(1, 200) if F(v) * F(1, 2) == 12)
b_ = next(b for b in range(1, 100) if 6 * b == 48)
X[133] = [1, b_]
X[135] = opt("s = v · t, denn")
assert all(F(60) / 2 * 2 == 60 for _ in [0])
X[140] = opt("Das Konto mit −8 €, denn")
X[142] = sorted([-4, 0, -9, 3, -1])
X[155] = opt("x + 6 = 2")
assert [g for g in ("x + 6 = 2", "x − 6 = 2", "x + 6 = −2", "x − 6 = −2") if {"x + 6 = 2": -4 + 6 == 2, "x − 6 = 2": -4 - 6 == 2, "x + 6 = −2": -4 + 6 == -2, "x − 6 = −2": -4 - 6 == -2}[g]] == ["x + 6 = 2"]
X[157] = 6 - 11 - 4
X[167] = next(a for a in (3, 4, 5, 6) if a ** 2 == 2 ** a)
assert [a for a in (3, 4, 5, 6) if a ** 2 == 2 ** a] == [4]
assert 5 ** 3 != 3 ** 5
X[169] = opt("Das ist falsch, denn die Basis ist 5")
assert 2 ** 5 == 32 and 5 ** 2 != 32
X[170] = opt("2⁵, denn")
assert 5 ** 2 < 2 ** 5
X[171] = opt("2⁵ ist größer")
X[175] = (-4) ** 2
X[176] = len([x for x in range(-100, 101) if x * x == 25])

# ======================= (weitere Themen: unten anfügen) =======================

X[127] = 17 - F(26 - 17, 8 - 5) * 5
X[132] = next(F(h) for h in range(1, 400) if F(8, 2) * h / 2 == 2 * 24)
X[142] = [sorted([-4, 0, -9, 3, -1])[2], len([z for z in (-4, 0, -9, 3, -1) if z < 0])]
X[147] = opt("Es ist kleiner als 8 000")
X[152] = (-3 - 7) + 4
X[157] = 3 - (6 - 11 - 4)
X[172] = next(s for s in [(-1) ** (n + 1) + (-1) ** (n + 2) + (-1) ** (2 * n) for n in (1, 3, 5, 7, 9)] if all((-1) ** n == -1 for n in (1, 3, 5, 7, 9)))

def lade():
    for p in sorted(DATEN.glob("*.json")):
        try: d = json.loads(p.read_text(encoding="utf-8"))
        except Exception: continue
        if not isinstance(d, dict): continue
        for x in d.get("aufgaben", []):
            if isinstance(x, dict) and "aufgabe" in x:
                try: n = int(x["kennung"].split("-")[1])
                except Exception: continue
                if n >= 127: yield n, x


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
