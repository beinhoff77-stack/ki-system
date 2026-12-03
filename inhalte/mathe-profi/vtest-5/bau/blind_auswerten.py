"""Wertet die Antworten des Blindlesers aus: Aufruf python3 -I blind_auswerten.py blind/antworten-<thema>.json
Vergleicht mit der Lösung in ../<thema>.json und listet unbekannte Wörter, zweite Lesarten, Abweichungen und „zweimal gelesen“.
Antwortformat (siehe Kopf des Pakets): Auswahl "A".."D"; Zahl: JSON-Zahl mit Dezimalpunkt; Felder: JSON-Liste von Zahlen."""
import json
import re
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
ant = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
alle = {}
for p in HIER.parent.glob("*.json"):
    d = json.loads(p.read_text(encoding="utf-8"))
    for x in d.get("aufgaben", []) if isinstance(d, dict) else []:
        if isinstance(x, dict) and "aufgabe" in x: alle[x["kennung"]] = x


def zahl(v):
    if isinstance(v, (int, float)): return float(v)
    t = str(v).replace("−", "-").replace("–", "-").replace(" ", "").replace(" ", "")
    if re.fullmatch(r"-?\d+,\d+", t): t = t.replace(",", ".")      # Dezimalkomma
    return float(t)


ab = 0
fehlt = sorted(set(k for k, x in alle.items() if x["thema"] in {alle[a]["thema"] for a in ant}) - set(ant))
for k, r in sorted(ant.items()):
    x = alle[k]; a = x["aufgabe"]; o = a["o"]
    try:
        if a["y"] == "auswahl": soll = "ABCD"[o["index"]]; ist = str(r["antwort"]).strip()[:1].upper()
        elif a["y"] == "zahl": soll = float(o["wert"]); ist = zahl(r["antwort"])
        else:
            soll = [float(v) for v in o["werte"]]
            v = r["antwort"]
            if not isinstance(v, list): v = re.split(r"\s*;\s*|\s+", str(v).strip("[] "))
            ist = [zahl(t) for t in v]
    except Exception as ex:  # noqa: BLE001
        soll, ist = "?", f"nicht lesbar ({ex.__class__.__name__}): {r.get('antwort')!r}"
    ok = soll == ist
    uw = [w for w in r.get("unbekannte_woerter", []) if str(w).lower() not in ("keins", "keine")]
    zl = r.get("zweite_lesart", "keine")
    zl = "" if str(zl).lower().startswith("keine") else zl
    zw = str(r.get("lesen", "einmal")).lower().startswith("zwei")
    if not ok or uw or zl or zw: ab += 1
    print(f"{k}: {'ok ' if ok else 'ABWEICHUNG'} Soll {soll} Ist {ist} | unbekannte Wörter {uw} | zweite Lesart {zl or '-'} | {'ZWEIMAL GELESEN (kürzen)' if zw else 'einmal gelesen'}")
if fehlt: print("FEHLT in den Antworten:", ", ".join(fehlt))
print(f"{len(ant)} Aufgaben, {ab} mit Befund" + (f", {len(fehlt)} ohne Antwort" if fehlt else ""))
