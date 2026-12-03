"""Wertet die Antworten des Blindlesers aus: python3 -I blind_auswerten.py blind/antworten-<thema>.json
Vergleicht mit der Lösung in <thema>.json und listet falsche Antworten, unbekannte Wörter, zweite Lesarten und „zweimal gelesen“. Formatfehler werden gemeldet, nicht geraten."""
import json
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
ant = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
alle = {}
for p in HIER.glob("*.json"):
    d = json.loads(p.read_text(encoding="utf-8"))
    for x in d.get("aufgaben", []) if isinstance(d, dict) else []:
        if isinstance(x, dict) and "aufgabe" in x: alle[x["kennung"]] = x


def zahl(v):
    return float(str(v).replace(",", ".").replace("−", "-").strip().split()[0])


ab = 0
th = alle[sorted(ant)[0]]["thema"]
fehlen = sorted(k for k, x in alle.items() if x["thema"] == th and k not in ant)
for k in fehlen: print(f"{k}: KEINE ANTWORT"); ab += 1
for k, r in sorted(ant.items()):
    x = alle[k]; a = x["aufgabe"]; o = a["o"]
    try:
        if a["y"] == "auswahl": soll = "ABCD"[o["index"]]; ist = str(r["antwort"]).strip()[:1].upper()
        elif a["y"] == "zahl": soll = float(o["wert"]); ist = zahl(r["antwort"])
        else:
            soll = [float(v) for v in o["werte"]]; v = r["antwort"]
            if not isinstance(v, list): raise ValueError("Lücken-Antwort ist keine Liste")
            ist = [zahl(t) for t in v]
    except Exception as ex:  # noqa: BLE001
        print(f"{k}: FORMATFEHLER {ex} ({r.get('antwort')!r})"); ab += 1; continue
    ok = soll == ist
    uw = [w for w in r.get("unbekannte_woerter", []) if str(w).lower() not in ("keins", "keine", "")]
    zl = str(r.get("zweite_lesart", "") or "")
    zl = "" if zl.lower().startswith("keine") or not zl.strip() else zl
    zw = str(r.get("lesen", "einmal")).lower().startswith("zwei")
    if not ok or uw or zl or zw: ab += 1
    print(f"{k}: {'ok ' if ok else 'ABWEICHUNG'} Soll {soll} Ist {ist} | unbekannte Wörter {uw} | zweite Lesart {zl or '-'} | {'ZWEIMAL GELESEN (kürzen)' if zw else 'einmal gelesen'}")
print(f"{len(ant)} Aufgaben, {ab} mit Befund")
