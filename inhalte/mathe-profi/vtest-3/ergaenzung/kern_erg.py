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


def _tf(thema, lz):
    """Teilfähigkeit t der Aufgabe = t der alten Test-Aufgabe des Lernziels (inhalte/themen)."""
    import json, re
    d = json.loads((kern.WURZEL / "inhalte/themen" / (re.sub(r"_teil\d+$", "", thema) + ".json")).read_text(encoding="utf-8"))
    ts = {a["t"] for a in d["aufgaben"] if a["l"] == lz and a["p"] == "test" and a.get("t")}
    assert len(ts) == 1, (thema, lz, ts)
    return ts.pop()


# Lernziele, deren Etappe (Teilfähigkeit t) laut Datenbank schon durch ein Geschwister-Lernziel versorgt ist: Vorrat, nicht ins Einspielpaket (Koordinator, 03.12.2026)
VORRAT = {("zahlen.ganz", "deuten"): "zahlengerade", ("zahlen.ganz", "ordnen"): "betrag", ("zahlen.ganz", "sach"): "ketten",
          ("zahlen.potenzen_basis", "berechnen"): "quadrat", ("zahlen.potenzen_basis", "vertauschen"): "schreibweise"}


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
            e["aufgabe"]["t"] = _tf(b.thema, e["lernkarte"])
            g = VORRAT.get((b.thema, e["lernkarte"]))
            if g:
                e["vorrat"] = True
                e["vorrat_grund"] = f"Etappe (Teilfähigkeit {e['aufgabe']['t']}) ist schon durch das Lernziel {g} versorgt; nicht ins Einspielpaket"
            n += 1
            e["kennung"] = f"{kuerzel}-{n:03d}"
        out.setdefault(b.thema, []).extend(feste)
    kern.plaetze(out, seed=seed)
    kern.fd_tabelle(out)
    return out
