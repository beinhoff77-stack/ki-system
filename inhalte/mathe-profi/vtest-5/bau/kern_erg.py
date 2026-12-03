"""Runde vtest-5 (VT5-001 ff.): Verstehens-Aufgaben für Etappen ohne frühere Verstehens-Aufgaben (Klasse 5).
Nutzt Bau/plaetze aus kern.py. Nur Inhalte, nichts wird eingespielt. Die Platzfolge der richtigen Option wird JE THEMA festgelegt,
damit spätere Themen die Reihenfolge der Optionen früherer Themen nicht ändern."""
import hashlib
import json
import re
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
import kern  # noqa: E402

Bau = kern.Bau
POOLREIHE = kern.POOLREIHE


def _tf(thema, lz):
    """Teilfähigkeit t der Aufgabe = t der alten Test-Aufgabe des Lernziels (inhalte/themen)."""
    d = json.loads((kern.WURZEL / "inhalte/themen" / (re.sub(r"_teil\d+$", "", thema) + ".json")).read_text(encoding="utf-8"))
    ts = {a["t"] for a in d["aufgaben"] if a["l"] == lz and a["p"] == "test" and a.get("t")}
    assert len(ts) == 1, (thema, lz, ts)
    return ts.pop()


def zusammen(baus, kuerzel="VT5", start=1):
    """Je Thema fortlaufende Kennungen (Start = nächste freie Nummer) und Platzfolge je Thema. baus: Liste von (Bau, Startnummer)."""
    out = {}
    for b, start in baus:
        n = start - 1
        lzs = []
        for e in b.liste:
            if e["lernkarte"] not in lzs: lzs.append(e["lernkarte"])
        feste = []
        for lz in lzs:
            feste += sorted((e for e in b.liste if e["lernkarte"] == lz), key=lambda e: POOLREIHE[e["pool"]])
        for e in feste:
            e["aufgabe"]["t"] = _tf(b.thema, e["lernkarte"])
            n += 1
            e["kennung"] = f"{kuerzel}-{n:03d}"
        name = getattr(b, "datei", None) or b.thema          # Ausgabedatei (bei mehreren Bauten derselben Einheit abweichend)
        seed = int(hashlib.sha256(name.encode()).hexdigest()[:6], 16)
        kern.plaetze({name: feste}, seed=seed)
        out[name] = feste
    return out
