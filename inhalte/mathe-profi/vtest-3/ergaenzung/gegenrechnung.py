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
X[127] = opt("Ben hat recht")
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
X[130] = opt("Weil von den 30 € nur 24 €")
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
X[135] = opt("Nur wenn man ρ mit V malnimmt")
# Beet: u = 2 (l + b), l = 6, u = 26
b2 = next(b for b in range(1, 100) if 2 * (6 + b) == 26)
X[136] = [b2, 6 * b2]

# ======================= (weitere Themen: unten anfügen) =======================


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
