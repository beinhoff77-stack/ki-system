"""Ergänzung zu Runde 3 (VT3-127 ff.): Verstehens-Aufgaben für Etappen (Lernziele), die in keiner früheren Runde versorgt sind.
Nutzt Bau/plaetze aus ../kern.py. Nur Inhalte, nichts wird eingespielt."""
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER.parent))
import kern  # noqa: E402

Bau = kern.Bau
START = 127          # VT3-001 bis VT3-126 gehören zum ersten Teil der Runde
POOLREIHE = kern.POOLREIHE


def zusammen(baus, kuerzel="VT3", start=START, seed=20261203):
    n = start - 1
    out = {}
    for b in baus:
        lzs = []
        for e in b.liste:
            if e["lernkarte"] not in lzs: lzs.append(e["lernkarte"])
        feste = []
        for lz in lzs:
            xs = sorted((e for e in b.liste if e["lernkarte"] == lz), key=lambda e: POOLREIHE[e["pool"]])
            feste += xs
        for e in feste:
            n += 1
            e["kennung"] = f"{kuerzel}-{n:03d}"
        out.setdefault(b.thema, []).extend(feste)
    kern.plaetze(out, seed=seed)
    return out
