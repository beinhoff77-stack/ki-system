"""Baut die Aufgaben der Runde vtest-5 (VT5-001 ff.) in ../<thema>.json. Aufruf: python3 -I inhalte/mathe-profi/vtest-5/bau/bauen.py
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

# (Thema, Modul, Klasse, erste Nummer)
# (Ausgabedatei = Thema, Modul, Klasse, erste Nummer); Bau.datei weicht ab, wenn dieselbe Einheit ein zweites Mal gebaut wird
THEMEN = [("stochastik.kombinatorik", "e_kombinatorik", 5, 1), ("groessen.proportional_teil2", "e_proportional", 5, 36), ("messen.koerper_darstellung", "e_koerper", 8, 51),
          ("groessen.proportional", "e_prop67", 5, 81), ("groessen.proportional_teil2_b", "e_prop304b", 5, 101), ("messen.koerper_berechnung", "e_berechnung", 5, 111)]
SPERRE = {"4dd68e2ab3a3", "68168224c472", "6a61eb7383e8", "8535e86c8118", "857776461700", "96ae70b8d33e", "97bbc80c5a10", "a26ac014d8b9", "ac818c81a10c", "f7f376a1fcd0"}
KOPF = {"stand": "2026-12-03", "runde": "vtest-5", "kuerzel": "VT5", "hinweis": "Verstehen in Tests, Stufe 1, Runde 5 (Klasse {kl}, Etappen ohne frühere Verstehens-Aufgaben). Nicht eingespielt."}

baus, klasse = [], {}
for thema, mod, kl, start in THEMEN:
    p = HIER / f"{mod}.py"
    if not p.exists(): continue
    spec = importlib.util.spec_from_file_location(mod, p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    m.B.datei = thema
    baus.append((m.B, start)); klasse[thema] = kl
out = K.zusammen(baus)
for thema, liste in out.items():
    d = {**KOPF, "hinweis": KOPF["hinweis"].format(kl=klasse[thema]), "titel": thema, "klasse": klasse[thema], "themen": [liste[0]["thema"]], "aufgaben": liste}
    (HIER.parent / f"{thema}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(thema, len(liste), liste[0]["kennung"], "-", liste[-1]["kennung"])

fehler = []
def texte(x):
    a = x["aufgabe"]; f = a["f"]
    t = [f["text"], f.get("schablone", ""), a["w"], x["abgrenzung"]] + list(a.get("a", [])) + [b["beschreibung"] for b in x["fehlbilder"]]
    return " ".join(t)
for thema, alle in out.items():
    for x in alle:
        w = {hashlib.sha256(w.lower().encode()).hexdigest()[:12] for w in re.findall(r"\w+", texte(x))}
        if w & SPERRE: fehler.append(f"{x['kennung']}: gesperrter Vorname (Prüfsumme) – anderen neutralen Vornamen wählen")
    je = {}
    for x in alle: je.setdefault(x["lernkarte"], []).append(x["idee"].split("|")[0])
    for lz, kat in je.items():
        z = {k: kat.count(k) for k in set(kat)}
        if len(z) < 4 or max(z.values()) > 2: fehler.append(f"{lz}: Denkfiguren {z}")
    for lz in je:
        xs = [x for x in alle if x["lernkarte"] == lz]
        c = {p: sum(1 for x in xs if x["pool"] == p) for p in ("test", "korrektur", "sicherung")}
        if c != {"test": 1, "korrektur": 2, "sicherung": 2}: fehler.append(f"{lz}: Pools {c}")
        if any(x["pool"] == "test" and x["stufe"] != 3 for x in xs): fehler.append(f"{lz}: Test nicht Stufe 3")
        fo = [x["form"] for x in xs if x["form"]]
        if any(fo.count(f) > 2 for f in set(fo)): fehler.append(f"{lz}: Form mehr als zweimal {fo}")
        ty = [x["aufgabe"]["y"] for x in xs]
        if max(ty.count(t) for t in set(ty)) > 3: fehler.append(f"{lz}: Antworttyp zu einseitig {ty}")
    au = [x for x in alle if x["aufgabe"]["y"] == "auswahl"]
    for x in au:
        o = x["aufgabe"]["a"]; r = x["aufgabe"]["o"]["index"]
        if len(o) != 4: fehler.append(f"{x['kennung']}: nicht vier Optionen")
        if len({bool(re.search(r"\b(denn|weil)\b", t, re.I)) for t in o}) > 1: fehler.append(f"{x['kennung']}: denn/weil nicht in allen Optionen")
        if len(o[r]) >= 1.25 * max(len(t) for i, t in enumerate(o) if i != r): fehler.append(f"{x['kennung']}: richtige Option mindestens 25 % länger als jede falsche")
    lg = sum(1 for x in au if (lambda L, i: L[i] == max(L) and L.count(max(L)) == 1)([len(t) for t in x["aufgabe"]["a"]], x["aufgabe"]["o"]["index"]))
    if au and lg > 0.4 * len(au): fehler.append(f"{thema}: richtige Option ist in {lg} von {len(au)} Auswahl-Aufgaben die längste (mehr als 40 %)")
    if au:
        print(thema, "Auswahl", len(au), "Plätze", [sum(1 for x in au if x["aufgabe"]["o"]["index"] == p) for p in range(4)], "richtige eindeutig längste", lg)
    for x in alle:   # Textlast: Sätze vor der Frage
        t = x["aufgabe"]["f"]["text"].split("\n")[0]
        if len(t) > 330 and "\n" not in x["aufgabe"]["f"]["text"]: fehler.append(f"{x['kennung']}: Text sehr lang ({len(t)} Zeichen)")
if fehler:
    print("FESTE PRÜFUNG FEHLGESCHLAGEN:"); [print("  ", f) for f in fehler]; sys.exit(1)
print("feste Prüfungen: ok", sum(len(v) for v in out.values()), "Aufgaben")
