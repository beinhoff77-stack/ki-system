"""Hilfen für die Runde vtest-3 (Kürzel VT3): baut die Einträge im Format von tools/vtest_pruefen.py.
Nur Inhalte. Nichts wird eingespielt."""
import json
from pathlib import Path

HIER = Path(__file__).resolve().parent
WURZEL = HIER.parent.parent.parent
RBL = json.loads((WURZEL / "inhalte/plan/regelbezug-lernkarten.json").read_text(encoding="utf-8"))["themen"]
STAND = "2026-11-28"
POOLREIHE = {"test": 0, "korrektur": 1, "sicherung": 2}

BAUART = {
    "fehler_detektiv": "Fehler-Detektiv (Zeile finden und richtigstellen)",
    "umkehren": "Umkehren (vom Ergebnis zur Ausgangsgröße)",
    "verfahren_waehlen": "Verfahren wählen",
    "zwei_wege": "zwei Wege vergleichen",
    "bruecke": "Brücke zwischen zwei Darstellungen",
    "anwenden": "Transfer auf eine neue Situation",
}
TYPNAME = {
    "begruenden": "Begründung wählen",
    "parameter": "Was-wäre-wenn",
    "umkehr": "Umkehren",
    "rueckwaerts": "rückwärts denken",
    "transfer": "Transfer",
    "darstellung": "Darstellung wechseln",
    "fehler": "Fehler finden",
    "verknuepfen": "Verknüpfen",
}


class Bau:
    """Sammelt die Aufgaben einer Einheit."""

    def __init__(self, thema, lehrplan, unterschied):
        self.thema = thema
        self.lehrplan = lehrplan
        self.unterschied = unterschied      # lernkarte -> Satz: was die Übungen tun
        self.liste = []

    def _regel(self, lz):
        lk = ((RBL.get(self.thema) or {}).get("lernkarten") or {}).get(lz) or {}
        return lk.get("regel")

    def _basis(self, lz, pool, stufe, typ, form, y, text, w, abgr, runden=None):
        assert pool in POOLREIHE and stufe in (2, 3), (lz, pool, stufe)
        art = BAUART.get(form) or TYPNAME.get(typ) or typ
        e = {
            "kennung": None,
            "thema": self.thema,
            "lernkarte": lz,
            "pool": pool,
            "typ": typ,
            "form": form,
            "stufe": stufe,
            "zaehlt": "ja",
            "lehrplan": self.lehrplan,
            "abgrenzung": (abgr or self.unterschied[lz]) + f" Diese Aufgabe: {art}.",
            "aufgabe": {"l": lz, "t": lz, "p": pool, "s": stufe, "y": y, "f": {"text": text}, "w": w},
        }
        if pool == "test":
            e["ersetzt_test"] = True
        rg = self._regel(lz)
        if rg:
            e["regel"] = rg
        if runden is not None:
            e["runden"] = runden
        self.liste.append(e)
        return e

    # ---- Antworttypen ----
    def zahl(self, lz, pool, stufe, typ, form, text, wert, rech, fb, w, einheit=None, runden=None, abgr=None):
        e = self._basis(lz, pool, stufe, typ, form, "zahl", text, w, abgr, runden)
        e["aufgabe"]["o"] = {"wert": wert} | ({"einheit": einheit} if einheit else {})
        e["loesung_rechnung"] = rech
        e["fehlbilder"] = []
        for f in fb:
            a, r, b = f[:3]
            d = {"antwort": a, "rechnung": r, "beschreibung": b, "fehlbild": None, "regel_des_fehlbilds": None}
            if len(f) > 3:
                d["runden"] = f[3]
            e["fehlbilder"].append(d)
        return e

    def luecken(self, lz, pool, stufe, typ, form, text, schablone, werte, rechs, fb, w, abgr=None):
        e = self._basis(lz, pool, stufe, typ, form, "luecken", text, w, abgr)
        e["aufgabe"]["f"]["schablone"] = schablone
        e["aufgabe"]["f"]["hinweis"] = "Je Feld eine ganze Zahl."
        e["aufgabe"]["o"] = {"werte": werte}
        e["loesung_rechnung"] = rechs
        e["fehlbilder"] = [{"luecke": l, "antwort": a, "rechnung": r, "beschreibung": b, "fehlbild": None, "regel_des_fehlbilds": None}
                           for (l, a, r, b) in fb]
        return e

    def auswahl(self, lz, pool, stufe, typ, form, text, opts, idx, fb, w, abgr=None):
        """fb: {index: Beschreibung} oder {index: (Beschreibung, Rechnung)} für alle falschen Möglichkeiten."""
        e = self._basis(lz, pool, stufe, typ, form, "auswahl", text, w, abgr)
        # Die Reihenfolge der Optionen wird erst in zusammen() festgelegt (Platz der richtigen Option, siehe plaetze()).
        e["aufgabe"]["a"] = list(opts)
        e["aufgabe"]["o"] = {"index": idx}
        e["fehlbilder"] = []
        for i, v in sorted(fb.items()):
            d = {"index": i, "antwort": opts[i], "beschreibung": v if isinstance(v, str) else v[0], "fehlbild": None, "regel_des_fehlbilds": None}
            if not isinstance(v, str):
                d["rechnung"] = v[1]
            e["fehlbilder"].append(d)
        return e


def plaetze(out, seed=20261128):
    """Legt für alle Auswahl-Aufgaben den Platz der richtigen Option fest: unregelmäßig (festes Seed, Rückverfolgung),
    jeder Platz etwa ein Viertel, nie zweimal derselbe Platz hintereinander (auch über Lernziele hinweg),
    keine Folge von drei Aufgaben mit gleichem Schritt (mod 4). Ordnet Optionen und Fehlbilder entsprechend um."""
    import random
    es = [e for liste in out.values() for e in liste if e["aufgabe"]["y"] == "auswahl"]
    n = len(es)
    rng = random.Random(seed)
    grenze = -(-n // 4)
    folge = []
    zaehl = [0, 0, 0, 0]

    def geht(p):
        if folge and folge[-1] == p: return False
        if zaehl[p] >= grenze: return False
        if len(folge) >= 2:
            d1 = (folge[-1] - folge[-2]) % 4
            d2 = (p - folge[-1]) % 4
            if d1 == d2: return False
        return True

    def los(i):
        if i == n: return min(zaehl) >= n // 4
        if n - i < sum(max(0, n // 4 - z) for z in zaehl): return False
        cand = [0, 1, 2, 3]
        rng.shuffle(cand)
        for p in cand:
            if geht(p):
                folge.append(p); zaehl[p] += 1
                if los(i + 1): return True
                folge.pop(); zaehl[p] -= 1
        return False

    assert los(0), "keine Platzfolge gefunden"
    for e, ziel in zip(es, folge):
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


def _alt_vorrat():
    import auswahl_alt
    return auswahl_alt.VORRAT


def fd_tabelle(out):
    """Fehler-Detektiv-Aufgaben: Die Zeilen "Zeile n: ..." kommen als Tabelle (f.grafik, typ tabelle, wird von der App gezeichnet),
    im Text bleiben der Anlass und die Frage. Die App zeigt keine Zeilenumbrüche im Text, deshalb keine Zeilen im Fließtext."""
    import re
    for liste in out.values():
        for e in liste:
            f = e["aufgabe"]["f"]
            zl = f["text"].split("\n")
            idx = [i for i, z in enumerate(zl) if re.match(r"Zeile \d+: ", z)]
            if not idx or "grafik" in f: continue
            assert idx == list(range(idx[0], idx[-1] + 1)), (e.get("kennung"), "Zeilen nicht zusammenhängend")
            rows = [[re.match(r"Zeile (\d+): ", zl[i]).group(1), re.sub(r"^Zeile \d+: ", "", zl[i])] for i in idx]
            vor = " ".join(zl[:idx[0]]).strip(); nach = " ".join(zl[idx[-1] + 1:]).strip()
            m = re.search(r" (In welcher Zeile|Wo steckt|In welcher|Welche Zeile)", rows[-1][1])
            if m:    # Frage steht am Ende der letzten Zeile: abtrennen
                nach = (rows[-1][1][m.start() + 1:] + " " + nach).strip(); rows[-1][1] = rows[-1][1][:m.start()]
            f["text"] = (vor + " Die Schritte stehen in der Tabelle. " + nach).strip()
            f["grafik"] = {"typ": "tabelle", "kopf": ["Zeile", "Das Kind schreibt"], "zeilen": rows}


def zusammen(baus, kuerzel="VT3"):
    """Kennungen fortlaufend vergeben, Lernziele in Reihenfolge der Bauten."""
    n = 0
    out = {}
    for b in baus:
        # innerhalb jedes Lernziels: Pool-Reihenfolge test, korrektur, sicherung (Reihenfolge des Hinzufügens bleibt sonst erhalten)
        lzs = []
        for e in b.liste:
            if e["lernkarte"] not in lzs:
                lzs.append(e["lernkarte"])
        feste = []
        for lz in lzs:
            xs = [e for e in b.liste if e["lernkarte"] == lz]
            xs.sort(key=lambda e: POOLREIHE[e["pool"]])
            feste += xs
        for e in feste:
            n += 1
            e["kennung"] = f"{kuerzel}-{n:03d}"
            if n in _alt_vorrat():
                e["vorrat"] = True
                e["vorrat_grund"] = "Überzählig: je Lernziel werden 1 Test, 2 Korrektur und 2 Sicherung gespielt (" + _alt_vorrat()[n] + "); bleibt Vorrat, nicht im Einspielpaket"
        out[b.thema] = feste
    plaetze(out)
    fd_tabelle(out)
    return out
