"""Baut die Ergänzungs-Aufgaben der Runde vtest-3 (VT3-127 ff.) in ../<thema>.json. Aufruf: python3 -I inhalte/mathe-profi/vtest-3/ergaenzung/bauen.py
Feste Prüfungen am Ende (Abbruch bei Verstoß)."""
import hashlib
import importlib.util
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
import kern_erg as K  # noqa: E402

THEMEN = [("gleichungen.formeln", "e_formeln", 8), ("zahlen.ganz", "e_ganz", 5), ("zahlen.potenzen_basis", "e_potenzen", 5), ("terme.umformen_teil2", "e_umformen2", 7)]
SPERRE = {"4dd68e2ab3a3", "68168224c472", "6a61eb7383e8", "8535e86c8118", "857776461700", "96ae70b8d33e", "97bbc80c5a10", "a26ac014d8b9", "ac818c81a10c", "f7f376a1fcd0"}
KOPF = {"stand": "2026-12-03", "runde": "vtest-3", "kuerzel": "VT3", "hinweis": "Verstehen in Tests, Stufe 1, Runde 3 (Ergänzung für Etappen ohne frühere Verstehens-Aufgaben). Nicht eingespielt."}

baus, klasse = [], {}
for thema, mod, kl in THEMEN:
    p = HIER / f"{mod}.py"
    if not p.exists(): continue
    spec = importlib.util.spec_from_file_location(mod, p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    baus.append(m.B); klasse[thema] = kl
out = K.zusammen(baus)
for thema, liste in out.items():
    d = {**KOPF, "titel": thema, "klasse": klasse[thema], "themen": [thema], "aufgaben": liste}
    (HIER.parent / f"{thema}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(thema, len(liste), liste[0]["kennung"], "-", liste[-1]["kennung"])

fehler = []
alle = [x for l in out.values() for x in l]
# 1. Namen (nur Prüfsummen)
def texte(x):
    a = x["aufgabe"]; f = a["f"]
    t = [f["text"], f.get("schablone", ""), a["w"], x["abgrenzung"]] + list(a.get("a", [])) + [b["beschreibung"] for b in x["fehlbilder"]]
    return " ".join(t)
for x in alle:
    w = {hashlib.sha256(w.lower().encode()).hexdigest()[:12] for w in re.findall(r"\w+", texte(x))}
    if w & SPERRE: fehler.append(f"{x['kennung']}: gesperrter Vorname (Prüfsumme) – anderen neutralen Vornamen wählen")
# 2. Denkfiguren je Lernziel: mindestens 4 verschiedene, keine mehr als zweimal
je = {}
for x in alle: je.setdefault((x["thema"], x["lernkarte"]), []).append(x["idee"].split("|")[0])
for lz, kat in je.items():
    z = {k: kat.count(k) for k in set(kat)}
    if len(z) < 4 or max(z.values()) > 2: fehler.append(f"{lz}: Denkfiguren {z}")
# 3. je Lernziel 1 Test, 2 Korrektur, 2 Sicherung; Test ist Stufe 3; Bauart je Lernziel höchstens zweimal gleich
for lz in je:
    xs = [x for x in alle if (x["thema"], x["lernkarte"]) == lz]
    c = {p: sum(1 for x in xs if x["pool"] == p) for p in ("test", "korrektur", "sicherung")}
    if c != {"test": 1, "korrektur": 2, "sicherung": 2}: fehler.append(f"{lz}: Pools {c}")
    if any(x["pool"] == "test" and x["stufe"] != 3 for x in xs): fehler.append(f"{lz}: Test nicht Stufe 3")
    fo = [x["form"] for x in xs if x["form"]]
    if any(fo.count(f) > 2 for f in set(fo)): fehler.append(f"{lz}: Form mehr als zweimal {fo}")
# 4. Auswahl-Bauweise (wie Runde 3): längste Option, Position, denn/weil gleichmäßig
au = [x for x in alle if x["aufgabe"]["y"] == "auswahl"]
for x in au:
    o = x["aufgabe"]["a"]; r = x["aufgabe"]["o"]["index"]
    if len(o) != 4: fehler.append(f"{x['kennung']}: nicht vier Optionen")
    if len({bool(re.search(r"\b(denn|weil)\b", t, re.I)) for t in o}) > 1: fehler.append(f"{x['kennung']}: denn/weil nicht in allen Optionen")
    if len(o[r]) >= 1.25 * max(len(t) for i, t in enumerate(o) if i != r): fehler.append(f"{x['kennung']}: richtige Option mindestens 25 % länger als jede falsche")
lg = sum(1 for x in au if (lambda L, i: L[i] == max(L) and L.count(max(L)) == 1)([len(t) for t in x["aufgabe"]["a"]], x["aufgabe"]["o"]["index"]))
if au and lg > 0.4 * len(au): fehler.append(f"richtige Option ist in {lg} von {len(au)} Auswahl-Aufgaben die längste (mehr als 40 %)")
if au:
    print("Auswahl", len(au), "Plätze", [sum(1 for x in au if x["aufgabe"]["o"]["index"] == p) for p in range(4)],
          "richtige eindeutig längste", lg)
if fehler:
    print("FESTE PRÜFUNG FEHLGESCHLAGEN:"); [print("  ", f) for f in fehler]; sys.exit(1)
print("feste Prüfungen: ok", len(alle), "Aufgaben")
