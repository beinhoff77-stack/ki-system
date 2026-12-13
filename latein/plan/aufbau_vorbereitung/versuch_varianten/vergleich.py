# -*- coding: utf-8 -*-
"""Vergleichsprogramm ohne KI-Modell: prueft freie deutsche Uebersetzungen gegen
Variantenvorlagen (Bausteine + Muster). Aufruf: pruefe(satz_id, antwort).

Python 3, nur Standardbibliothek. Als Skript starten: python3 -I vergleich.py <satz_id> "<antwort>"
"""
import itertools
import json
import os
import re
import sys
import time
import unicodedata

HIER = os.path.dirname(os.path.abspath(__file__))
SAETZE_PFAD = os.path.join(HIER, "saetze.json")

MAX_GESAMT_ABSTAND = 2     # Summe der Tippfehler-Edits ueber den ganzen Satz
INF = 99


# ---------------------------------------------------------------- Normalisierung
def norm_text(s):
    """Kleinschreibung, ss=ß, ae/oe/ue=ä/ö/ü (kanonisch ä/ö/ü), Satzzeichen weg, Leerzeichen einfach."""
    s = unicodedata.normalize("NFC", s).lower()
    s = s.replace("ß", "ss")
    s = s.replace("ae", "ä").replace("oe", "ö").replace("ue", "ü")
    s = re.sub(r"[^0-9a-zäöü\s]", " ", s)
    return " ".join(s.split())


def norm_roh(s):
    """Wie norm_text, aber ae/oe/ue werden NICHT zu ä/ö/ü gefaltet (fuer Tippfehler, die zufaellig 'ae' bilden)."""
    s = unicodedata.normalize("NFC", s).lower().replace("ß", "ss")
    s = re.sub(r"[^0-9a-zäöü\s]", " ", s)
    return " ".join(s.split())


def tokens(s):
    n = norm_text(s)
    return tuple(n.split()) if n else ()


def tokens_roh(s):
    n = norm_roh(s)
    return tuple(n.split()) if n else ()


# ---------------------------------------------------------------- Editierabstand
def osa(a, b):
    """Optimal-string-alignment-Abstand (Einfuegen, Loeschen, Ersetzen, Vertauschen = 1).
    Jede Aenderung, die einen Umlaut (ä, ö, ü) betrifft, ist verboten (Kosten INF):
    Umlautpunkte aendern oft den Sinn (wäre/ware, hätten/hatten, könne/kenne)."""
    la, lb = len(a), len(b)
    um = "äöü"
    d = [[0] * (lb + 1) for _ in range(la + 1)]
    for i in range(1, la + 1):
        d[i][0] = d[i - 1][0] + (INF if a[i - 1] in um else 1)
    for j in range(1, lb + 1):
        d[0][j] = d[0][j - 1] + (INF if b[j - 1] in um else 1)
    for i in range(1, la + 1):
        for j in range(1, lb + 1):
            if a[i - 1] == b[j - 1]:
                c = 0
            elif a[i - 1] in um or b[j - 1] in um:
                c = INF
            else:
                c = 1
            v = min(d[i - 1][j] + (INF if a[i - 1] in um else 1),
                    d[i][j - 1] + (INF if b[j - 1] in um else 1),
                    d[i - 1][j - 1] + c)
            if i > 1 and j > 1 and a[i - 1] == b[j - 2] and a[i - 2] == b[j - 1]:
                v = min(v, d[i - 2][j - 2] + 1)
            d[i][j] = v
    return d[la][lb]


def toleranz(wort):
    n = len(wort)
    if n < 5:
        return 0
    return 1 if n < 10 else 2


# ---------------------------------------------------------------- Vorlage kompilieren
_RE_TEIL = re.compile(r"<[^>]*>|\{[^}]*\}|@[A-Za-z0-9_]+|[^\s<{@]+")
_RE_REF = re.compile(r"\{([A-Za-z0-9_]+)(\?)?\}")


class Vorlage:
    """Kompilierte Vorlage eines Satzes."""

    def __init__(self, v, sperrliste=()):
        self.v = v
        self.roh_bausteine = v["bausteine"]
        self.kopplung = v.get("kopplung", {})
        self.makros = v.get("makros", {})
        self.muster_roh = v["muster"]
        self.name2grp = {}
        for g, namen in self.kopplung.items():
            for n in namen:
                self.name2grp[n] = g
        # Sperrwoerter: echte, sinnverschiedene Woerter, die ein Tippfehler-Treffer NICHT sein darf
        self.exakt = set()
        for gruppe in sperrliste:
            for w in gruppe:
                self.exakt.update(tokens(w))
        self.sperr_auto = set()   # wird nach dem Aufloesen der Bausteine aus dem Satzwortschatz ergaenzt
        self._alts = {}
        self._loese_bausteine()
        self.folgen = []      # flache Elementfolgen (Perm schon aufgeloest)
        self._baue_folgen()
        self._sperr_aus_wortschatz()

    def _sperr_aus_wortschatz(self):
        """Zwei verschiedene Woerter des Satzwortschatzes, die nur einen Tippfehler auseinanderliegen
        (gleiche Endung), gelten als sinnverschieden: keines darf als Tippfehler des anderen durchgehen."""
        vok = set()
        for liste in self.alts.values():
            for _, t, _r in liste:
                vok.update(t)
        for f in self.folgen:
            for e in f:
                if e[0] == "lit":
                    vok.update(e[2])
        lang = sorted(w for w in vok if len(w) >= 5)
        for i, a in enumerate(lang):
            for b in lang[i + 1:]:
                if a[-2:] == b[-2:] and abs(len(a) - len(b)) <= 2 and osa(a, b) <= min(toleranz(a), toleranz(b)):
                    self.sperr_auto.add(a)
                    self.sperr_auto.add(b)

    # -- Bausteine: verschachtelte {Name} aufloesen
    def _alt_liste(self, name, stack=()):
        if name in self._alts:
            return self._alts[name]
        if name in stack:
            raise ValueError("zyklische Referenz " + name)
        raw = self.roh_bausteine[name]
        out = []
        for alt in raw:
            teile = _RE_REF.split(alt)
            # teile: text, name, ?, text, name, ?, ...
            optionen = [[teile[0]]]
            i = 1
            while i < len(teile):
                ref, opt, text = teile[i], teile[i + 1], teile[i + 2]
                sub = list(self._alt_liste(ref, stack + (name,)))
                if opt:
                    sub = sub + [""]
                optionen.append(sub)
                optionen.append([text])
                i += 3
            for kombi in itertools.product(*optionen):
                out.append(" ".join(" ".join(kombi).split()))
        self._alts[name] = out
        return out

    def _loese_bausteine(self):
        self.alts = {}
        for name in self.roh_bausteine:
            liste = self._alt_liste(name)
            if name in self.name2grp:
                # Kopplung: Index muss erhalten bleiben, keine Dedupe
                self.alts[name] = [(a, tokens(a), tokens_roh(a)) for a in liste]
            else:
                seen, res = set(), []
                for a in liste:
                    t = tokens(a)
                    if t not in seen:
                        seen.add(t)
                        res.append((a, t, tokens_roh(a)))
                self.alts[name] = res
        for g, namen in self.kopplung.items():
            laengen = {len(self.alts[n]) for n in namen}
            if len(laengen) != 1:
                raise ValueError("Kopplung %s: ungleiche Laengen %s" % (g, laengen))

    # -- Muster: Makros expandieren, Perm aufloesen
    def _expandiere_makros(self, muster, tiefe=0):
        if "@" not in muster:
            return [muster]
        if tiefe > 4:
            raise ValueError("Makro-Verschachtelung zu tief")
        m = re.search(r"@([A-Za-z0-9_]+)", muster)
        name = m.group(1)
        res = []
        for ersatz in self.makros[name]:
            neu = muster[:m.start()] + ersatz + muster[m.end():]
            res.extend(self._expandiere_makros(neu, tiefe + 1))
        return res

    def _parse(self, muster):
        """-> Liste von Elementen: ('lit', orig, toks) | ('ref', name, optional) | ('perm', [namen])"""
        el = []
        for t in _RE_TEIL.findall(muster):
            if t.startswith("<"):
                refs = _RE_REF.findall(t)
                el.append(("perm", [(n, bool(o)) for n, o in refs]))
            elif t.startswith("{"):
                m = _RE_REF.fullmatch(t)
                el.append(("ref", m.group(1), bool(m.group(2))))
            else:
                tk = tokens(t)
                if tk:
                    el.append(("lit", t, tk, tokens_roh(t)))
        return el

    def _baue_folgen(self):
        self.muster_expandiert = []
        for m in self.muster_roh:
            self.muster_expandiert.extend(self._expandiere_makros(m))
        self.muster_expandiert = list(dict.fromkeys(self.muster_expandiert))
        gesehen = set()
        for m in self.muster_expandiert:
            el = self._parse(m)
            permpos = [i for i, e in enumerate(el) if e[0] == "perm"]
            ordnungen = [itertools.permutations(el[i][1]) for i in permpos]
            for wahl in itertools.product(*ordnungen) if permpos else [()]:
                folge = list(el)
                for i, w in zip(permpos, wahl):
                    folge[i] = ("refs", list(w))
                flach = []
                for e in folge:
                    if e[0] == "refs":
                        flach.extend(("ref", n, o) for n, o in e[1])
                    else:
                        flach.append(e)
                key = tuple((e[0], e[1] if e[0] == "ref" else e[2], e[2] if e[0] == "ref" else None) for e in flach)
                if key not in gesehen:
                    gesehen.add(key)
                    self.folgen.append(flach)

    # -- Zaehlen / Erzeugen
    def _optionen(self, e):
        """Alternativenliste (orig, toks) eines Elements."""
        if e[0] == "lit":
            return [(e[1], e[2], e[3])]
        liste = self.alts[e[1]]
        if e[2]:
            liste = liste + [("", (), ())]
        return liste

    def obergrenze(self):
        """Summe der Produkte (ohne Entdoppelung)."""
        total = 0
        for f in self.folgen:
            p = 1
            gruppen_gezaehlt = set()
            for e in f:
                if e[0] == "ref" and e[1] in self.name2grp:
                    g = self.name2grp[e[1]]
                    if g in gruppen_gezaehlt:
                        continue
                    gruppen_gezaehlt.add(g)
                    p *= len(self.alts[e[1]])
                else:
                    p *= len(self._optionen(e))
            total += p
        return total

    def erzeuge(self):
        """Generator ueber alle (anzeige, normalisiert), entdoppelt nach normalisiertem Text."""
        seen = set()
        for f in self.folgen:
            for teile in self._gen(f, 0, {}):
                anzeige = " ".join(" ".join(teile).split())
                n = norm_text(anzeige)
                h = hash(n)
                if h in seen:
                    continue
                seen.add(h)
                yield anzeige, n

    def _gen(self, f, i, coup):
        if i == len(f):
            yield []
            return
        e = f[i]
        if e[0] == "ref" and e[1] in self.name2grp:
            g = self.name2grp[e[1]]
            idxs = [coup[g]] if g in coup else range(len(self.alts[e[1]]))
            for k in idxs:
                c2 = dict(coup)
                c2[g] = k
                for rest in self._gen(f, i + 1, c2):
                    yield [self.alts[e[1]][k][0]] + rest
        else:
            for orig, _, _r in self._optionen(e):
                for rest in self._gen(f, i + 1, coup):
                    yield [orig] + rest

    # -- Vergleichen
    def _tokcost(self, ziel, ant, ziel_roh, ant_roh):
        """Kosten (0 = gleich, 1-2 = Tippfehler) oder None. Verglichen wird in zwei Schreibungen:
        gefaltet (ae=ä ...) und roh (ae bleibt ae), damit ein Tippfehler, der zufaellig 'ae/oe/ue' bildet
        (Fruend, Ldaen), nicht als Umlaut gelesen wird."""
        if ziel == ant:
            return 0
        if len(ziel) < 5:
            return None
        if ant in self.exakt or ant in self.sperr_auto:
            return None          # Antwortwort ist selbst ein anderes, sinnverschiedenes Wort
        best = None
        for z, a in ((ziel, ant), (ziel_roh, ant_roh)):
            if a[-2:] != z[-2:]:
                continue          # Endung (Kasus/Numerus/Person) muss exakt stimmen
            if abs(len(z) - len(a)) > 2:
                continue
            d = osa(z, a)
            if d <= toleranz(z) and (best is None or d < best):
                best = d
        return best

    def _passt(self, toks, rtoks, ant, pos, budget, roh):
        """Alternative toks ab Position pos; liefert Kosten oder None."""
        if pos + len(toks) > len(ant):
            return None
        kosten = 0
        for k, z in enumerate(toks):
            c = self._tokcost(z, ant[pos + k], rtoks[k], roh[pos + k])
            if c is None:
                return None
            kosten += c
            if kosten > budget:
                return None
        return kosten

    def _rek(self, f, i, pos, ant, budget, coup, roh):
        """Liefert (kosten, gewaehlte_anzeige_liste) minimal oder None."""
        if i == len(f):
            return (0, []) if pos == len(ant) else None
        e = f[i]
        best = None
        if e[0] == "ref" and e[1] in self.name2grp:
            g = self.name2grp[e[1]]
            liste = self.alts[e[1]]
            idxs = [coup[g]] if g in coup else range(len(liste))
            optionen = [(k, liste[k]) for k in idxs]
        else:
            optionen = [(None, o) for o in self._optionen(e)]
        for k, (orig, toks, rtoks) in optionen:
            c = self._passt(toks, rtoks, ant, pos, budget, roh)
            if c is None:
                continue
            c2 = coup
            if k is not None:
                c2 = dict(coup)
                c2[self.name2grp[e[1]]] = k
            r = self._rek(f, i + 1, pos + len(toks), ant, budget - c, c2, roh)
            if r is not None:
                tot = r[0] + c
                if best is None or tot < best[0]:
                    # Anzeige: gewaehlte Teile nach r
                    best = (tot, [orig] + r[1])
                    if tot == 0:
                        return best
        return best

    def vergleiche(self, antwort):
        ant = tokens(antwort)
        roh = tokens_roh(antwort)
        if not ant or len(roh) != len(ant):
            return None
        best = None
        for f in self.folgen:
            r = self._rek(f, 0, 0, ant, MAX_GESAMT_ABSTAND, {}, roh)
            if r is not None and (best is None or r[0] < best[0]):
                best = r
                if r[0] == 0:
                    break
        if best is None:
            return None
        anzeige = " ".join(" ".join(best[1]).split())
        if anzeige:
            anzeige = anzeige[0].upper() + anzeige[1:] + "."
        return best[0], anzeige


# ---------------------------------------------------------------- Zugriff
_CACHE = {"saetze": None, "vorlagen": {}, "aufbau_s": {}}


def _lade():
    if _CACHE["saetze"] is None:
        with open(SAETZE_PFAD, encoding="utf-8") as fh:
            lst = json.load(fh)
        _CACHE["saetze"] = {s["id"]: s for s in lst}
    return _CACHE["saetze"]


def vorlage_fuer(satz_id):
    if satz_id not in _CACHE["vorlagen"]:
        t0 = time.perf_counter()
        s = _lade()[satz_id]
        _CACHE["vorlagen"][satz_id] = Vorlage(s["vorlage"], s.get("sperrliste", []))
        _CACHE["aufbau_s"][satz_id] = time.perf_counter() - t0
    return _CACHE["vorlagen"][satz_id]


def pruefe(satz_id, antwort):
    """-> {urteil: 'richtig'|'fast'|'falsch', treffer_variante, abstand, ms}"""
    t0 = time.perf_counter()
    v = vorlage_fuer(satz_id)
    r = v.vergleiche(antwort)
    ms = (time.perf_counter() - t0) * 1000
    if r is None:
        return {"urteil": "falsch", "treffer_variante": None, "abstand": None, "ms": round(ms, 3)}
    abstand, anzeige = r
    return {"urteil": "richtig" if abstand == 0 else "fast", "treffer_variante": anzeige,
            "abstand": abstand, "ms": round(ms, 3)}


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Aufruf: python3 -I vergleich.py <satz_id> \"<antwort>\"")
        sys.exit(1)
    print(json.dumps(pruefe(sys.argv[1], sys.argv[2]), ensure_ascii=False, indent=1))
