# -*- coding: utf-8 -*-
"""Prueft Bausteinsaetze gegen die 240 Testantworten. Aufruf: python3 -I bausteine_pruefung.py <phase> <ausgabe.json>
phase 1 = nur bausteine_daten.BOARDS; phase 2 = zusaetzlich bausteine_phase2.ERGAENZUNG (nach Lesen der Antworten).
Nur Standardbibliothek."""
import importlib.util
import itertools
import json
import os
import re
import sys
import unicodedata

HIER = os.path.dirname(os.path.abspath(__file__))
ROOT = "/home/claude/latein/plan/aufbau_vorbereitung/"


def laden(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HIER, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def norm(s):
    s = unicodedata.normalize("NFC", s).lower().replace("ß", "ss")
    s = s.replace("ae", "ä").replace("oe", "ö").replace("ue", "ü")
    s = re.sub(r"[^0-9a-zäöü\s]", " ", s)
    return tuple(s.split())


def osa1(a, b, limit):
    la, lb = len(a), len(b)
    if abs(la - lb) > limit:
        return limit + 1
    d = list(range(lb + 1))
    for i in range(1, la + 1):
        prev, d[0] = d[0], i
        for j in range(1, lb + 1):
            cur = d[j]
            d[j] = min(d[j] + 1, d[j - 1] + 1, prev + (a[i - 1] != b[j - 1]))
            prev = cur
    return d[lb]


# ---------------- Muster-Grammatik -> Menge von Rollenfolgen
def parse_alt(toks, i, closer):
    """liefert (Menge von Folgen, neuer Index). Folge = Tupel."""
    alts = [[()]]
    cur = [()]
    res = []
    while i < len(toks):
        t = toks[i]
        if t == closer:
            break
        if t == "|":
            res.extend(cur)
            cur = [()]
            i += 1
            continue
        if t == "(":
            sub, i = parse_alt(toks, i + 1, ")")
            cur = [a + b for a in cur for b in sub]
            i += 1
        elif t == "<":
            j = i + 1
            items = []
            while toks[j] != ">":
                items.append(toks[j])
                j += 1
            perms = [tuple(p) for p in itertools.permutations(items)]
            cur = [a + b for a in cur for b in perms]
            i = j + 1
        elif t == "[":
            r = toks[i + 1]
            cur = [a + b for a in cur for b in ((), (r,))]
            i += 3
        else:
            cur = [a + (t,) for a in cur]
            i += 1
    res.extend(cur)
    return res, i


def expand(pattern):
    toks = re.findall(r"\(|\)|\||<|>|\[|\]|[A-Z0-9]+", pattern)
    seqs, _ = parse_alt(toks, 0, None)
    return set(seqs)


# ---------------- Tiles
class Tile:
    __slots__ = ("id", "rolle", "text", "tok", "ok", "fehler", "quelle", "phase")

    def __init__(self, i, rolle, text, ok, fehler, quelle, phase):
        self.id, self.rolle, self.text, self.tok = i, rolle, text, norm(text)
        self.ok, self.fehler, self.quelle, self.phase = ok, fehler, quelle, phase


def board_bauen(satz_id, d1, d2):
    tiles, pats = [], []
    n = 0
    for phase, d in ((1, d1), (2, d2)):
        if not d:
            continue
        for r, t in d.get("ok", []):
            n += 1
            tiles.append(Tile(n, r, t, True, None, "bestand:vorlage" if phase == 1 else "hand:phase2", phase))
        for r, t, f, q in d.get("dis", []):
            n += 1
            tiles.append(Tile(n, r, t, False, f, q, phase))
        pats += d.get("pat", [])
    seqs = set()
    for p in pats:
        seqs |= expand(p)
    return tiles, seqs


def segmentieren(tokens, tiles, cap=3000):
    out = []

    def rec(pos, used, acc):
        if len(out) >= cap:
            return
        if pos == len(tokens):
            out.append(list(acc))
            return
        for t in tiles:
            if t.id in used:
                continue
            L = len(t.tok)
            if tokens[pos:pos + L] == t.tok:
                used.add(t.id)
                acc.append(t)
                rec(pos + L, used, acc)
                acc.pop()
                used.discard(t.id)
    rec(0, set(), [])
    return out


def bewerten(seg, seqs):
    rollen = tuple(t.rolle for t in seg)
    falsch = [t for t in seg if not t.ok]
    if falsch:
        return "abgelehnt", sorted({t.fehler for t in falsch}), [t.text for t in falsch]
    if rollen in seqs:
        return "angenommen", [], []
    return "abgelehnt", ["W"], []   # nur Reihenfolge/fehlende oder ueberzaehlige Bausteine


def hinweis_w(seg, seqs, tiles):
    """Was fehlt/ist zu viel/ist falsch geordnet? (naechstes erlaubtes Muster)"""
    rollen = [t.rolle for t in seg]
    best = min(seqs, key=lambda s: (len(set(s) ^ set(rollen)), sum(a != b for a, b in zip(s, rollen)) + abs(len(s) - len(rollen))))
    fehlt = [r for r in best if r not in rollen]
    zuviel = [r for r in rollen if r not in best]
    bsp = {}
    for t in tiles:
        if t.ok:
            bsp.setdefault(t.rolle, t.text)
    if fehlt:
        return "fehlt: " + ", ".join(bsp.get(r, r) for r in fehlt)
    if zuviel:
        return "zu viel: " + ", ".join(bsp.get(r, r) for r in zuviel)
    return "Reihenfolge/Rollen vertauscht"


def snap(tokens, vocab):
    out, geaendert = [], False
    for w in tokens:
        if w in vocab:
            out.append(w)
            continue
        lim = 1 if len(w) < 8 else 2
        best = None
        for v in vocab:
            dd = osa1(w, v, lim)
            if dd <= lim and (best is None or dd < best[0]):
                best = (dd, v)
        if best:
            out.append(best[1])
            geaendert = True
        else:
            out.append(w)
    return tuple(out), geaendert


def pruefe_antwort(tokens, tiles, seqs, tippfehler_erlaubt):
    """tippfehler_erlaubt nur fuer Typ r3: Die Bausteinoberflaeche kennt keine Tippfehler; eine r3-Antwort steht
    hier fuer 'das Kind hat richtig verstanden und baut es' -> Tippfehler werden auf Baustein-Woerter zurueckgefuehrt."""
    segs = segmentieren(tokens, tiles)
    typo = False
    vocab = {w for t in tiles for w in t.tok}
    if not segs and tippfehler_erlaubt:
        tk2, ch = snap(tokens, vocab)
        if ch:
            segs = segmentieren(tk2, tiles)
            typo = bool(segs)
        if not segs:
            for i, w in enumerate(tokens):
                lim = 1 if len(w) < 8 else 2
                for v in vocab:
                    if v != w and osa1(w, v, lim) <= lim:
                        tk3 = tokens[:i] + (v,) + tokens[i + 1:]
                        segs = segmentieren(snap(tk3, vocab)[0], tiles)
                        if segs:
                            typo = True
                            break
                if segs:
                    break
    if not segs:
        unb = [w for w in tokens if w not in vocab]
        return dict(status="nicht_baubar", unbekannte_woerter=unb, typo=False)
    best = None
    for s in segs:
        st, f, ft = bewerten(s, seqs)
        if st == "angenommen":
            return dict(status="angenommen", typo=typo, baustein_folge=[t.text for t in s])
        if best is None:
            best = (f, ft, s)
    hw = hinweis_w(best[2], seqs, tiles) if best[0] == ["W"] else None
    return dict(status="abgelehnt", typo=typo, fehlercodes=best[0], falsche_bausteine=best[1], hinweis=hw,
                baustein_folge=[t.text for t in best[2]])


def main():
    phase = int(sys.argv[1])
    ziel = sys.argv[2]
    d1 = laden("bausteine_daten").BOARDS
    d2 = laden("bausteine_phase2").ERGAENZUNG if phase == 2 else {}
    saetze = {x["id"]: x for x in json.load(open(ROOT + "versuch_varianten/saetze_v2.json"))}
    ant = json.load(open(ROOT + "versuch_antworten/antworten.json"))
    res = {}
    for sid in d1:
        tiles, seqs = board_bauen(sid, d1[sid], d2.get(sid))
        zeilen = []
        for a in ant:
            if a["satz_id"] != sid:
                continue
            r = pruefe_antwort(norm(a["antwort"]), tiles, seqs, a["typ"] == "r3")
            r.update(typ=a["typ"], soll=a["soll"], antwort=a["antwort"], fehlerart=a["fehlerart"])
            zeilen.append(r)
        res[sid] = dict(
            stufe=saetze[sid]["stufe"], latein=saetze[sid]["latein"], muster=saetze[sid]["musterloesung"],
            anzahl_bausteine=len(tiles), richtige_bausteine=sum(t.ok for t in tiles),
            stoerbausteine=sum(not t.ok for t in tiles), anzahl_reihenfolgen=len(seqs),
            bausteine=[dict(rolle=t.rolle, text=t.text, ok=t.ok, fehler=t.fehler, quelle=t.quelle, phase=t.phase) for t in tiles],
            muster_rollen=sorted(" ".join(s) for s in seqs)[:40],
            antworten=zeilen)
    json.dump(res, open(ziel, "w"), ensure_ascii=False, indent=1)
    # nur Zaehlung ausgeben
    tot = {}
    for sid, v in res.items():
        for z in v["antworten"]:
            k = (z["soll"], z["status"])
            tot[k] = tot.get(k, 0) + 1
    for k in sorted(tot):
        print(k, tot[k])


if __name__ == "__main__":
    main()
