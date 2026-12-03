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
def norm(v): return str(v).replace(",", ".").replace("−", "-").strip().rstrip(".0") if not isinstance(v, str) else v.replace(",", ".").replace("−", "-").strip()
ab = 0
for k, r in sorted(ant.items()):
    x = alle[k]; a = x["aufgabe"]; o = a["o"]
    if a["y"] == "auswahl": soll = "ABCD"[o["index"]]; ist = str(r["antwort"]).strip()[:1].upper()
    elif a["y"] == "zahl": soll = float(o["wert"]); ist = float(str(r["antwort"]).replace(",", ".").replace("−", "-").split()[0])
    else:
        soll = [float(v) for v in o["werte"]]; v = r["antwort"]
        ist = [float(str(t).replace(",", ".").replace("−", "-")) for t in (v if isinstance(v, list) else str(v).replace(";", " ").replace(",", " ").split())]
    ok = soll == ist
    uw = [w for w in r.get("unbekannte_woerter", []) if str(w).lower() not in ("keins", "keine")]
    zl = r.get("zweite_lesart", "keine")
    zl = "" if str(zl).lower().startswith("keine") else zl
    zw = str(r.get("lesen", "einmal")).lower().startswith("zwei")
    if not ok or uw or zl or zw: ab += 1
    print(f"{k}: {'ok ' if ok else 'ABWEICHUNG'} Soll {soll} Ist {ist} | unbekannte Wörter {uw} | zweite Lesart {zl or '-'} | {'ZWEIMAL GELESEN (kürzen)' if zw else 'einmal gelesen'}")
print(f"{len(ant)} Aufgaben, {ab} mit Befund")
