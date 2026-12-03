"""Baut die Aufgaben der Runde vtest-9 (VT9-001 ff.) in <thema>.json. Aufruf: python3 -I inhalte/mathe-profi/vtest-9/bauen.py [thema ...]
Feste Prüfungen am Ende je Thema (Abbruch bei Verstoß)."""
import hashlib
import importlib.util
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
import kern as K  # noqa: E402

THEMEN = [("gleichungen.lgs2", "e_lgs2", 8, 1), ("messen.kreisberechnung", "e_kreis", 8, 46), ("funktionen.gebrochen", "e_gebrochen", 8, 76)]
SPERRE = {"4dd68e2ab3a3", "68168224c472", "6a61eb7383e8", "8535e86c8118", "857776461700", "96ae70b8d33e", "97bbc80c5a10", "a26ac014d8b9", "ac818c81a10c", "f7f376a1fcd0"}
KOPF = {"stand": K.STAND, "runde": "vtest-9", "kuerzel": "VT9", "hinweis": "Verstehen in Tests, Runde 9 (Klasse 8, Themen gleichungen.lgs2, messen.kreisberechnung, funktionen.gebrochen ohne frühere Verstehens-Aufgaben). Nicht eingespielt."}
nur = set(sys.argv[1:])
fehler = []
for thema, mod, kl, start in THEMEN:
    p = HIER / f"{mod}.py"
    if not p.exists() or (nur and thema not in nur): continue
    spec = importlib.util.spec_from_file_location(mod, p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    alle = K.zusammen(m.B, start)
    d = {**KOPF, "titel": thema, "klasse": kl, "themen": [thema], "aufgaben": alle}
    (HIER / f"{thema}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(thema, len(alle), alle[0]["kennung"], "-", alle[-1]["kennung"])
    f0 = len(fehler)
    for x in alle:
        a = x["aufgabe"]; fz = a["f"]
        t = " ".join([fz["text"], fz.get("schablone", ""), a["w"], x["abgrenzung"]] + list(a.get("a", [])) + [b["beschreibung"] for b in x["fehlbilder"]])
        if {hashlib.sha256(w.lower().encode()).hexdigest()[:12] for w in re.findall(r"\w+", t)} & SPERRE:
            fehler.append(f"{x['kennung']}: gesperrter Vorname (Prüfsumme) – anderen neutralen Vornamen wählen")
        if len(fz["text"].split("\n")[0]) > 0 and "□" in fz["text"]: fehler.append(f"{x['kennung']}: Platzhalter im Text")
    je = {}
    for x in alle: je.setdefault(x["lernkarte"], []).append(x)
    for lz, xs in je.items():
        kat = [x["idee"].split("|")[0] for x in xs]
        z = {k: kat.count(k) for k in set(kat)}
        if len(z) < 4 or max(z.values()) > 2: fehler.append(f"{lz}: Denkfiguren {z}")
        c = {pl: sum(1 for x in xs if x["pool"] == pl) for pl in ("test", "korrektur", "sicherung")}
        if c != {"test": 1, "korrektur": 2, "sicherung": 2}: fehler.append(f"{lz}: Pools {c}")
        if any(x["pool"] == "test" and x["stufe"] != 3 for x in xs): fehler.append(f"{lz}: Test nicht Stufe 3")
        fo = [x["form"] for x in xs if x["form"]]
        if any(fo.count(f) > 2 for f in set(fo)): fehler.append(f"{lz}: Form mehr als zweimal {fo}")
        ys = [x["aufgabe"]["y"] for x in xs]
        if any(ys.count(y) > 3 for y in set(ys)): fehler.append(f"{lz}: Antwortform mehr als dreimal {ys}")
        if sum(1 for x in xs if x.get("schema") == "ja") > 1: fehler.append(f"{lz}: mehr als eine Schema-Aufgabe")
        folge = [x["aufgabe"]["o"]["index"] for x in xs if x["aufgabe"]["y"] == "auswahl"]
        if any(a == b for a, b in zip(folge, folge[1:])): fehler.append(f"{lz}: richtige Position zweimal hintereinander {folge}")
    au = [x for x in alle if x["aufgabe"]["y"] == "auswahl"]
    lg = 0; rr = {k: [0, 0] for k in "eq sam ab he ne dw".split()}; n = [0, 0]
    pat = {"eq": r"=", "sam": r"^(Beide|Kein|Keine|Alle)\b", "ab": r"\b(immer|nie|niemals|alle|stets|jede|jeder|jedes)\b", "he": r"\b(höchstens|mindestens|wenigstens)\b",
           "ne": r"\b(nicht|kein|keine|keiner|keinen|nie|niemals)\b", "dw": r"\b(denn|weil)\b"}
    for x in au:
        o = x["aufgabe"]["a"]; r = x["aufgabe"]["o"]["index"]
        if len(o) != 4: fehler.append(f"{x['kennung']}: nicht vier Optionen")
        if len({bool(re.search(pat["dw"], t)) for t in o}) > 1: fehler.append(f"{x['kennung']}: denn/weil nicht in allen Optionen")
        if len(o[r]) >= 1.25 * max(len(t) for i, t in enumerate(o) if i != r): fehler.append(f"{x['kennung']}: richtige Option mindestens 25 % länger als jede falsche")
        L = [len(t) for t in o]
        lg += L[r] == max(L) and L.count(max(L)) == 1
        for i, t in enumerate(o):
            k = 0 if i == r else 1; n[k] += 1
            for key in ("eq", "sam", "ab", "he", "ne"): rr[key][k] += bool(re.search(pat[key], t, re.I if key != "sam" else 0))
    if au:
        if lg > 0.4 * len(au): fehler.append(f"richtige Option in {lg} von {len(au)} die längste (über 40 %)")
        for key, gr in (("eq", .10), ("sam", .10), ("ab", .10), ("he", .05), ("ne", .10)):
            if abs(rr[key][0] / n[0] - rr[key][1] / n[1]) > gr: fehler.append(f"Optionen verzerrt ({key}): richtig {rr[key][0]}/{n[0]}, falsch {rr[key][1]}/{n[1]}")
        plz = [sum(1 for x in au if x["aufgabe"]["o"]["index"] == q) for q in range(4)]
        print(f"  Auswahl {len(au)}, Plätze {plz}, richtige eindeutig längste {lg}; " + ", ".join(f"{k} {rr[k][0]}/{n[0]} gegen {rr[k][1]}/{n[1]}" for k in ("eq", "ab", "ne")))
    print("  Pools:", {pl: sum(1 for x in alle if x["pool"] == pl) for pl in ("test", "korrektur", "sicherung")},
          "Antwortform:", {y: sum(1 for x in alle if x["aufgabe"]["y"] == y) for y in ("zahl", "auswahl", "luecken")})
if fehler:
    print("FESTE PRÜFUNG FEHLGESCHLAGEN:"); [print("  ", f) for f in fehler]; sys.exit(1)
print("feste Prüfungen: ok")
