#!/usr/bin/env python3
"""Listet Bestands-Aufgaben (inhalte/themen/*.json) mit Text ab 200 Zeichen,
Zahlenvarianten derselben Vorlage zusammengefasst (Ziffern -> #).
Aufruf: python3 -I inhalte/mathe-profi/lesepruefung-bestand-lang.py [--liste|--zaehlen] [thema ...]"""
import json, glob, os, re, sys
AUS = {"zahlen.rechengesetze","zahlen.potenzen_basis","zahlen.natuerlich","gleichungen.bruch","terme.umformen","terme.bruchterme"}
MIN = 200
def vorlagen(thema_filter=None):
    out = {}
    for fn in sorted(glob.glob(os.path.join("inhalte","themen","*.json"))):
        th = os.path.basename(fn)[:-5]
        if th in AUS or (thema_filter and th not in thema_filter): continue
        d = json.load(open(fn, encoding="utf-8"))
        for i, a in enumerate(d.get("aufgaben", [])):
            f = a.get("f") or {}
            txt = f.get("text") or ""
            if len(txt) < MIN: continue
            key = (th, a.get("l"), re.sub(r"\d+", "#", txt))
            e = out.setdefault(key, {"n": 0, "pos": [], "txt": txt, "a": a})
            e["n"] += 1; e["pos"].append(i)
    return out
if __name__ == "__main__":
    args = sys.argv[1:]
    mode = "--liste" if "--liste" in args else "--zaehlen" if "--zaehlen" in args else "--liste"
    flt = set(a for a in args if not a.startswith("--")) or None
    v = vorlagen(flt)
    print("Aufgaben:", sum(e["n"] for e in v.values()), "Vorlagen:", len(v))
    if mode == "--liste":
        for (th, l, _), e in sorted(v.items(), key=lambda kv: (kv[0][0], str(kv[0][1]), kv[1]["pos"][0])):
            a = e["a"]; f = a.get("f") or {}
            print(f"\n=== {th} / {l} / Pos {e['pos'][0]} (x{e['n']}) stufe={a.get('s')} typ={a.get('y')} grafik={'ja' if f.get('grafik') else 'nein'}")
            print("TEXT:", e["txt"])
            if a.get("a"): print("OPT:", a["a"])
            print("W:", a.get("w")); print("H:", a.get("h"))
