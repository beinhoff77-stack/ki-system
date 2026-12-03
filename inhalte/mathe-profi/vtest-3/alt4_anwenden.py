"""Einmaliges Änderungsskript (Runde vtest-3, nach Werkstatt-Urteil 1368): Hilfsfunktionen; die Änderungen je Thema stehen in alt4_<thema>.py."""
import re
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent


def lesen(n):
    return (HIER / n).read_text(encoding="utf-8")


def schreiben(n, s):
    (HIER / n).write_text(s, encoding="utf-8")


def ers(datei, alt, neu, anz=1):
    s = lesen(datei)
    n = s.count(alt)
    if n != anz:
        sys.exit(f"{datei}: {n}x gefunden statt {anz}x: {alt[:70]}")
    schreiben(datei, s.replace(alt, neu))


def blk(datei, anker, neu):
    s = lesen(datei)
    z = s.split("\n")
    treffer = [i for i, l in enumerate(z) if anker in l]
    if not treffer:
        sys.exit(f"{datei}: Anker nicht gefunden: {anker[:70]}")
    i = treffer[0]
    a = i
    while not z[a].startswith("B."):
        a -= 1
    e = i + 1
    while e < len(z) and not (z[e].startswith("B.") or z[e].startswith("#")):
        e += 1
    while z[e - 1].strip() == "":
        e -= 1
    # alle Treffer müssen im selben Block liegen
    assert all(a <= t < e for t in treffer), (anker, treffer, a, e)
    z[a:e] = neu.strip("\n").split("\n")
    schreiben(datei, "\n".join(z))


def idee(n, text):
    s = lesen("ideen.py")
    m = re.search(rf"^{n:03d} .*$", s, re.M)
    assert m, n
    schreiben("ideen.py", s[:m.start()] + f"{n:03d} {text}" + s[m.end():])


W = "e_winkel.py"
D = "e_darstellen.py"
G = "e_grundbegriffe.py"
K = "e_kennwerte.py"
V = "e_volumen.py"


def gx(n, ausdruck, datei="gegenrechnung.py"):
    """Erwartungswert X[n] neu setzen (vor def gleich eingefügt, überschreibt frühere Zeilen)."""
    s = lesen(datei)
    k = s.index("\n\ndef gleich(")
    schreiben(datei, s[:k] + f"\nX[{n}] = {ausdruck}" + s[k:])


def gxe(n, ausdruck):
    """Wie gx für die Ergänzung (ergaenzung/gegenrechnung.py)."""
    s = lesen("ergaenzung/gegenrechnung.py")
    k = s.index("\n\ndef lade():")
    schreiben("ergaenzung/gegenrechnung.py", s[:k] + f"\nX[{n}] = {ausdruck}" + s[k:])
