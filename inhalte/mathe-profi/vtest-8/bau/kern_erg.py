"""Runde vtest-8 (VT8-001 ff.): Verstehens-Aufgaben für Etappen ohne frühere Verstehens-Aufgaben (Klasse 6, Brüche und Dezimalzahlen).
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


def _fest():
    """Plätze der richtigen Option aus der ersten Blindlesung (bau/plaetze-blindlauf-1.json): bleiben bei Überarbeitungen unverändert,
    damit die Antworten der Blindleser zu unveränderten Aufgaben weiter gelten."""
    p = HIER / "plaetze-blindlauf-1.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def _setze(e, ziel):
    a = e["aufgabe"]
    idx = a["o"]["index"]
    opts = a["a"]
    rest = [i for i in range(len(opts)) if i != idx]
    reihe = rest[:ziel] + [idx] + rest[ziel:]
    neu = {alt: pos for pos, alt in enumerate(reihe)}
    a["a"] = [opts[i] for i in reihe]
    a["o"] = {"index": ziel}
    for f in e["fehlbilder"]:
        f["index"] = neu[f["index"]]
    e["fehlbilder"].sort(key=lambda f: f["index"])


def _zeilen_gliedern(e):
    """Fehler-Detektiv: Die Zeilen „Zeile n: …“ kommen aus dem Fragetext in eine Tabelle (f.grafik, typ tabelle; Werkstatt-Urteil 1368).
    Der Fragetext behält Einleitung und Frage. Übernommen aus vtest-4/kern.py."""
    f = e["aufgabe"]["f"]
    if e.get("form") != "fehler_detektiv": return
    teile = f["text"].split("\n")
    zl = [re.match(r"Zeile (\d+): (.*)$", t) for t in teile]
    if sum(1 for m in zl if m) < 3: return
    assert not f.get("grafik"), e.get("kennung")
    f["text"] = " ".join(t for t, m in zip(teile, zl) if not m)
    f["grafik"] = {"typ": "tabelle", "kopf": ["Zeile", "Das Kind schreibt"], "zeilen": [[m.group(1), m.group(2)] for m in zl if m]}


def zusammen(baus, kuerzel="VT8", start=1):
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
            _zeilen_gliedern(e)
        name = getattr(b, "datei", None) or b.thema          # Ausgabedatei (bei mehreren Bauten derselben Einheit abweichend)
        seed = int(hashlib.sha256(name.encode()).hexdigest()[:6], 16)
        fest = _fest()
        for e in feste:
            if e["aufgabe"]["y"] == "auswahl" and e["kennung"] in fest: _setze(e, fest[e["kennung"]])
        neu = [e for e in feste if e["aufgabe"]["y"] == "auswahl" and e["kennung"] not in fest]
        if neu: kern.plaetze({name: neu}, seed=seed)
        out[name] = feste
    return out
