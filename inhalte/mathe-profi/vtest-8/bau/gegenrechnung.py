"""Gegenrechnung der Runde vtest-8 (VT8-001 ff.): rechnet die Sollwerte unabhängig vom Bauskript neu (eigene Formeln, Brute-Force, eigener Ausdrucksrechner)
und prüft alle Fehlbild-Rechnungen. Aufruf: python3 -I inhalte/mathe-profi/vtest-8/bau/gegenrechnung.py  (muss mit „0 Abweichungen“ enden)."""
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


def rund(v, n):
    """Kaufmännisch auf n Nachkommastellen (eigene Rechnung mit Brüchen, ohne Decimal) – nur für positive Werte nötig."""
    k = F(10) ** n
    z = v * k
    g = z.numerator // z.denominator
    return F(g + (1 if z - g >= F(1, 2) else 0)) / k


X = {}


def opt(t):
    return ("opt", t)


for _w in sorted(HIER.glob("werte_*.py")):
    exec(compile(_w.read_text(encoding="utf-8"), str(_w), "exec"), globals())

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
        if ev(a["o"]["wert"]) != F(str(soll)): print(f"{k}: Lösung {a['o']['wert']} ≠ {soll}"); abw += 1
        rn = x.get("runden")
        lr = ev(x["loesung_rechnung"])
        if (rund(lr, rn) if rn is not None else lr) != F(str(soll)): print(f"{k}: loesung_rechnung ergibt {lr} (runden {rn}) ≠ {soll}"); abw += 1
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
            if ev(fb["rechnung"]) != F(str(fb["antwort"])) and (fb.get("runden") is None or rund(ev(fb["rechnung"]), fb["runden"]) != F(str(fb["antwort"]))): print(f"{k}: Fehlbild-Rechnung {fb['rechnung']} = {ev(fb['rechnung'])} ≠ {fb['antwort']}"); abw += 1
    n_ok += 1
print(f"{n_ok} Aufgaben gegengerechnet, {abw} Abweichungen")
sys.exit(1 if abw else 0)
