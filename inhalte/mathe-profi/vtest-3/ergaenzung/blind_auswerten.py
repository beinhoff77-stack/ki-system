"""Wertet die Antworten des Blindlesers aus: Aufruf python3 -I blind_auswerten.py blind/antworten-<thema>.json
Vergleicht mit der Lösung in ../<thema>.json und listet unbekannte Wörter, zweite Lesarten und Abweichungen."""
import json
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
ant = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
alle = {}
for p in HIER.parent.glob("*.json"):
    d = json.loads(p.read_text(encoding="utf-8"))
    for x in d.get("aufgaben", []) if isinstance(d, dict) else []:
        if isinstance(x, dict) and "aufgabe" in x: alle[x["kennung"]] = x
import re
def zahlen(v):
    """alle Zahlen einer Antwort (Liste, Wörterbuch, Text) in Reihenfolge"""
    if isinstance(v, dict): v = list(v.values())
    if isinstance(v, (list, tuple)):
        out = []
        for t in v: out += zahlen(t)
        return out
    t = str(v).replace("−", "-").replace(",", ".")
    return [float(m) for m in re.findall(r"-?\d+(?:\.\d+)?", t)]
def buchstabe(v):
    if isinstance(v, dict): v = list(v.values())[0] if v else ""
    if isinstance(v, (list, tuple)): v = v[0] if v else ""
    m = re.search(r"\b([A-Da-d])\b", str(v).strip())
    return m.group(1).upper() if m else str(v).strip()[:1].upper()
ab = 0
for k, r in sorted(ant.items()):
    x = alle[k]; a = x["aufgabe"]; o = a["o"]
    if a["y"] == "auswahl": soll = "ABCD"[o["index"]]; ist = buchstabe(r["antwort"])
    elif a["y"] == "zahl": soll = float(o["wert"]); z = zahlen(r["antwort"]); ist = z[0] if z else None
    else:
        soll = [float(v) for v in o["werte"]]; ist = zahlen(r["antwort"])
    ok = soll == ist
    uw = [w for w in r.get("unbekannte_woerter", []) if str(w).lower() not in ("keins", "keine")]
    zl = r.get("zweite_lesart", "keine")
    zl = "" if str(zl).lower().startswith("keine") else zl
    zw = str(r.get("lesen", "einmal")).lower().startswith("zwei")
    if not ok or uw or zl or zw: ab += 1
    print(f"{k}: {'ok ' if ok else 'ABWEICHUNG'} Soll {soll} Ist {ist} | unbekannte Wörter {uw} | zweite Lesart {zl or '-'} | {'ZWEIMAL GELESEN (kürzen)' if zw else 'einmal gelesen'}")
print(f"{len(ant)} Aufgaben, {ab} mit Befund")
