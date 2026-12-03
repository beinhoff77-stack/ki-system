#!/usr/bin/env python3
"""Bestandsregister "Was liegt im Repo und ist (noch) nicht bei den Kindern".

Erzeugt inhalte/plan/register-offen.md neu. Rein lesend (ausser den beiden Ausgabedateien),
nur Standardbibliothek, keine Netzzugriffe ausser lokalen git-Befehlen im Repo.
Vorher selbst `git fetch` ausfuehren, wenn die Zweige aktuell sein sollen.

Aufruf (im Repo-Wurzelverzeichnis):  python3 -I tools/register_offen.py
Optionen: --basis origin/lernen-app  --haupt origin/main  --aus PFAD

Grundsatz: Das Skript kann NICHT feststellen, was wirklich in der Datenbank steht oder bei den
Kindern live ist. Es liest nur die Unterlagen im Repo. Jede Stand-Angabe ist deshalb als
"Aussage" (ein Satz nennt den Namen UND einen Stand) oder "Vermutung" (Namenstreffer in einer
Zeile, Bereichsangabe, Zusammenhang) gekennzeichnet. Die Spalte "Stand laut Datenbank" wird nur
aus inhalte/plan/register-datenbankstand.json gefuellt (leer, bis jemand mit Datenbankzugang
Werte einträgt). Aus den Unterlagen wird nur zitiert, was der Dateikopf eines Pakets sagt; sonst
stehen nur Dateiname, Zeile, Daten und Nachrichten-/Aenderungsnummern im Register.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUSGABE = "inhalte/plan/register-offen.md"
DBJSON = "inhalte/plan/register-datenbankstand.json"
KORRJSON = "inhalte/plan/register-korrekturen.json"  # von Hand geprüfte Stände, überschreiben die Zeilensuche

# Handgepflegte Zusatz-Schluessel (Kurzname -> weitere Namen, unter denen die Unterlagen das Paket nennen).
ALIASE = {
    "dauer": ["DAUER-S", "dauer-schnittstelle"],
    "fta": ["FTA", "FT-A", "fta-schnittstelle"],
    "form_takt": ["FT-S", "Form-Takt"],
    "kl7l": ["KL7L", "kl7-l"],
    "luecken58": ["Lücken 5", "LUE58", "luecken58"],
    "sj_s3": ["SJ-S3"],
    "wd6": ["WD-S6", "WD6", "WD-6"],
    "erklaerung_ee1": ["EE1", "EE-1"],
}

# Zuordnung Runde -> Paketnamen (nur wo der Name nicht zum normalisierten Namen passt). Vermutung.
RUNDE_PAKET = {
    "vtest-1a": ["vtest_w1", "vtest_w2", "vtest_w3"],
    "vtest-1b": ["vtest_w1", "vtest_w2", "vtest_w3"],
    "vtest-2": ["vtest_s2"],
    "vtest-3": ["vtest_s2"],
    "luecken58": ["luecken58"],
}

NEG = re.compile(
    r"nicht (?:\w+ )?(?:eingespielt|live)|nichts (?:ist )?(?:davon |hiervon )?(?:\w+ )?(?:eingespielt|live)|"
    r"noch nicht (?:live|eingespielt|gebaut)|\bwartet auf\b|vor dem Einspielen|zum Einspielen (?:bereit|fertig)|"
    r"\bnoch einzuspielen|einspielen steht aus|nicht übernommen|draußen geblieben|liegen geblieben|"
    r"liegt (?:fertig )?bereit|\bVorbereitung\b|\(nicht live\)|\bnicht live\b|nur Inhalte",
    re.I)
POS = re.compile(
    r"(?<!nicht )(?<!nichts )(?<!noch )\beingespielt\b|\bist live\b|\blive seit\b|\bLIVE seit\b|"
    r"\bwurde eingespielt\b|\bin die Datenbank (?:gespielt|geschrieben)\b", re.I)
NUMMER = re.compile(
    r"(?:Werkstatt(?:-Änderung)?|Änderung|Aenderung|Nachricht|Urteil|Nr\.)\s*(?:Nr\.?\s*)?(\d{2,4})(?:\s*(?:,|und|/)\s*(\d{3,4}))*", re.I)
NUMMERN_ALLE = re.compile(r"(?:(?:Werkstatt(?:-Änderung)?|Änderung|Aenderung|Nachricht|Urteil|Nr\.)\s*)((?:\d{2,4}(?:\s*(?:,|und|/|–|-)\s*)?)+)", re.I)

# ----------------------------------------------------------------------------------------------
def git(*args, check=False):
    try:
        r = subprocess.run(["git", "-C", str(ROOT)] + list(args), capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
    except OSError:
        return ""
    if r.returncode != 0:
        return ""
    return r.stdout


def md5(p):
    h = hashlib.md5()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def zelle(s, n=200):
    s = re.sub(r"\s+", " ", str(s)).strip().replace("|", "¦")
    s = re.sub(r"\([^()]*\w: [^()]*\)", "(…)", s)  # "(Name: wörtliche Rede)" nicht übernehmen (öffentliches Repo)
    return s if len(s) <= n else s[: n - 1] + "…"


def tabelle(kopf, zeilen):
    out = ["| " + " | ".join(kopf) + " |", "|" + "|".join("---" for _ in kopf) + "|"]
    for z in zeilen:
        out.append("| " + " | ".join(zelle(c, 400) if not isinstance(c, _Roh) else str(c) for c in z) + " |")
    return "\n".join(out)


class _Roh(str):
    pass


# ----------------------------------------------------------------------------------------------
# Datums-Hilfen
DATUM_DMY = re.compile(r"(?<![\d.])(\d{1,2})\.(\d{1,2})\.(\d{4})?(?![\d])")
DATUM_ISO = re.compile(r"(20\d\d)-(\d\d)-(\d\d)")


def datum_in(zeile):
    """Spaetestes Datum in einer Zeile (tt.mm.[jjjj], Jahr ohne Angabe = 2026) oder None."""
    ds = []
    for m in DATUM_DMY.finditer(zeile):
        t, mo, j = int(m.group(1)), int(m.group(2)), int(m.group(3) or 2026)
        if 1 <= t <= 31 and 1 <= mo <= 12 and 2025 <= j <= 2027:
            ds.append(datetime.date(j, mo, t))
    for m in DATUM_ISO.finditer(zeile):
        try:
            ds.append(datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3))))
        except ValueError:
            pass
    return max(ds) if ds else None


def letzte_commit_daten():
    """Pfad -> Datum des letzten Commits (ein einziger git-Aufruf)."""
    out = git("log", "--format=%x01%cs", "--name-only", "--diff-filter=AMR")
    res, d = {}, None
    for z in out.splitlines():
        if z.startswith("\x01"):
            d = datetime.date.fromisoformat(z[1:])
        elif z.strip() and z not in res:
            res[z] = d
    return res


# ----------------------------------------------------------------------------------------------
class Doku:
    """Eine Markdown-Unterlage: Zeilen, Bezugsdatum."""

    def __init__(self, rel, zeilen, commitdatum):
        self.rel = rel
        self.zeilen = zeilen
        kopf = "\n".join(zeilen[:12])
        m = re.search(r"Stand[^\d\n]{0,12}(\d{1,2})\.(\d{1,2})\.(\d{4})?", kopf)
        d = None
        if m:
            try:
                d = datetime.date(int(m.group(3) or 2026), int(m.group(2)), int(m.group(1)))
            except ValueError:
                d = None
        self.datum = d or commitdatum or datetime.date(2026, 11, 26)


def doku_laden(cd):
    muster = ["inhalte/plan", "docs", "inhalte/mathe-profi", "inhalte/design", "tools", "tests", "supabase", "inhalte"]
    gesehen, res = set(), []
    for rel in git("ls-files", "*.md").splitlines():
        p = ROOT / rel
        if rel == AUSGABE or not p.exists() or rel.startswith(("node_modules/", "vendor/")):
            continue
        if not (rel.startswith(("inhalte/plan/", "docs/", "inhalte/mathe-profi/", "inhalte/design/", "tools/", "supabase/"))
                or os.path.basename(rel).lower().startswith("readme") or rel in ("README.md", "AGENTS.md")):
            continue
        if rel in gesehen:
            continue
        gesehen.add(rel)
        try:
            z = p.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            continue
        res.append(Doku(rel, z, cd.get(rel)))
    return res


# ----------------------------------------------------------------------------------------------
def varianten(name):
    """Schreibweisen eines Kurznamens: rollend3 -> rollend-3, rollend 3, rollend_3, rollend3 ..."""
    toks = [t for t in re.split(r"[_\-\s]+", name) if t]
    sp = []
    for t in toks:
        sp += [x for x in re.findall(r"[A-Za-zÄÖÜäöüß]+|\d+[a-z]?", t)] if re.search(r"\d", t) and re.search(r"[A-Za-z]", t) else [t]
    outs = set()
    for toksx in (toks, sp):
        for sep in ("-", "_", " ", ""):
            outs.add(sep.join(toksx))
    return {o for o in outs if len(o) >= 3}


def key_regex(namen):
    teile = sorted({re.escape(n) for n in namen if n}, key=len, reverse=True)
    if not teile:
        return None
    return re.compile(r"(?<![A-Za-z0-9_\-])(?:" + "|".join(teile) + r")(?![A-Za-z0-9])", re.I)


def rollend_refs(zeile):
    """Menge der Rollend-Nummern, die eine Zeile nennt ('rollend-1 bis -4', 'rollend-5', 'Runden 1-4')."""
    s = set()
    for m in re.finditer(r"rollend[- ]?(\d+)\s*(?:bis|–|-|\+|und)\s*(?:rollend)?[- ]?(\d+)", zeile, re.I):
        a, b = int(m.group(1)), int(m.group(2))
        if 0 < a <= b <= 30:
            s.update(range(a, b + 1))
    for m in re.finditer(r"(?<![A-Za-z0-9])rollend[- ]?(\d+)(?![\d])", zeile, re.I):
        s.add(int(m.group(1)))
    return s


class Eintrag:
    def __init__(self, kurz):
        self.kurz = kurz
        self.namen = set()
        self.rollend_n = None
        self.regex = None

    def bauen(self):
        self.regex = key_regex(self.namen)


def klauseln(zeile):
    return [k for k in re.split(r"(?<=[.;!?])\s+|\s+[–—]\s+|\s\|\s", zeile) if k.strip()]


IGNORIERE = re.compile(r"nichts eingespielt seit|Voraussetzung|vorausgesetzt|Reihenfolge|erst [^.]{0,60}(?:einspielen|live)|nach dem Einspielen|Ablauf|wenn [^.]{0,40}eingespielt", re.I)


def stand_von(zeile):
    if IGNORIERE.search(zeile):
        return None
    if NEG.search(zeile):
        return "nein"
    if POS.search(zeile):
        return "ja"
    return None


_STATUS_CACHE = {}


def statuszeilen(dokus):
    """Nur Zeilen, die ueberhaupt einen Stand sagen (beschleunigt die Suche; aendert das Ergebnis nicht)."""
    key = id(dokus)
    if key not in _STATUS_CACHE:
        _STATUS_CACHE[key] = [(d, i, z) for d in dokus for i, z in enumerate(d.zeilen, 1) if (NEG.search(z) or POS.search(z))]
    return _STATUS_CACHE[key]


def beleg_sammeln(eintrag, dokus, eigene=(), extra_zeilen=()):
    """Alle Zeilen, die den Eintrag nennen UND einen Stand sagen.
    eigene: Dateipfade, deren Zeilen ohne Namenstreffer zaehlen (z. B. README der Runde) -> immer Vermutung.
    Rueckgabe: Liste (datum, stand, sicher, quelle, zeilentext, rang)."""
    res, gesehen = [], set()
    for d, i, z in statuszeilen(dokus):
        eig = d.rel in eigene
        treffer = False
        if eintrag.regex and eintrag.regex.search(z):
            treffer = True
        elif eintrag.rollend_n is not None and eintrag.rollend_n in rollend_refs(z):
            treffer = True
        if not treffer and not eig:
            continue
        sicher, st = False, None
        if treffer:
            for k in klauseln(z):
                hit = (eintrag.regex and eintrag.regex.search(k)) or (
                    eintrag.rollend_n is not None and eintrag.rollend_n in rollend_refs(k))
                if hit:
                    st = stand_von(k)
                    if st:
                        sicher = True
                        break
        if not st:
            st = stand_von(z)
        if not st or (d.rel, i) in gesehen:
            continue
        gesehen.add((d.rel, i))
        res.append((datum_in(z) or d.datum, st, sicher and treffer, f"{d.rel}:{i}", z, (d.datum, i), datum_in(z) is not None))
    for dat, z, quelle in extra_zeilen:
        st = stand_von(z)
        if st:
            res.append((dat, st, False, quelle, z, (dat, 0), False))
    return res


def urteil(belege):
    """-> (kategorie, sicherheit, nummern, quellen, daten)"""
    if not belege:
        return "Stand unbekannt", "-", "", "", ""
    pos = [b for b in belege if b[1] == "ja"]
    neg = [b for b in belege if b[1] == "nein"]
    sich_p, sich_n = [b for b in pos if b[2]], [b for b in neg if b[2]]
    # Gibt es nur auf einer Seite Aussagen mit Namen UND Stand im selben Satz, gilt diese Seite.
    if sich_p and not sich_n:
        pos_v, neg_v = sich_p, []
    elif sich_n and not sich_p:
        pos_v, neg_v = [], sich_n
    else:
        pos_v, neg_v = (sich_p, sich_n) if (sich_p and sich_n) else (pos, neg)
    kp = max((b[0], b[5]) for b in pos_v) if pos_v else None
    kn = max((b[0], b[5]) for b in neg_v) if neg_v else None
    # Einmal eingespielt bleibt eingespielt: eine jüngere „nicht eingespielt“-Zeile gewinnt nur mit eigenem Datum in der Zeile.
    neg_datiert = [b for b in neg_v if b[6]]
    if pos_v and neg_v and not neg_datiert:
        neg_v_eff = []
    else:
        neg_v_eff = neg_datiert if (pos_v and neg_v) else neg_v
    kn = max((b[0], b[5]) for b in neg_v_eff) if neg_v_eff else None
    neg_v = neg_v_eff if (pos_v and neg_v) else neg_v
    if pos_v and (not neg_v or kp > kn):
        kat = "eingespielt laut Unterlagen"
    elif neg_v and (not pos_v or kn > kp):
        kat = "nicht eingespielt laut Unterlagen"
    else:
        kat = "widersprüchlich"
    ent = pos_v if kat.startswith("eingespielt") else neg_v if kat.startswith("nicht") else belege
    sichere = [b for b in ent if b[2]]
    sich = "Aussage" if sichere else "Vermutung"
    wahl = sorted(sichere or ent, key=lambda b: b[0], reverse=True)[:3]
    nums = []
    for b in ent:
        for m in NUMMERN_ALLE.finditer(b[4]):
            nums += re.findall(r"\d{2,4}", m.group(1))
    nums = sorted(set(nums), key=lambda x: int(x))[-6:]
    quellen = "; ".join(f"{b[3]} ({b[0].strftime('%d.%m.')})" for b in wahl)
    daten = max(b[0] for b in belege).strftime("%d.%m.%Y")
    return kat, sich, ", ".join(nums), quellen, daten


# ----------------------------------------------------------------------------------------------
def db_lesen(pfad):
    try:
        d = json.loads(Path(pfad).read_text(encoding="utf-8"))
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def db_zelle(db, kurz):
    v = db.get(kurz) or {}
    if v.get("eingespielt") is None and v.get("aenderung") is None and v.get("am") is None:
        return ""
    e = v.get("eingespielt")
    s = "ja" if e in (True, "ja", "Ja", 1) else "nein" if e in (False, "nein", "Nein", 0) else str(e if e is not None else "?")
    if v.get("aenderung") is not None:
        s += f", Änderung {v['aenderung']}"
    if v.get("am") is not None:
        s += f", am {v['am']}"
    return s


def korrigiere(urteil_tuple, korr, *namen):
    for n in namen:
        k = korr.get(n.split("@")[0])
        if isinstance(k, dict) and k.get("stand"):
            return (k["stand"], "von Hand geprüft", k.get("nummern", ""), k.get("beleg", ""), k.get("am", ""))
    return urteil_tuple


# ----------------------------------------------------------------------------------------------
def pakete(dokus, db):
    dateien = []
    for rel in sorted(git("ls-files", "tools/tests/aus", "supabase/migrations").splitlines()):
        b = os.path.basename(rel)
        if not rel.endswith(".sql"):
            continue
        if rel.startswith("supabase/migrations/") or "einspielen" in b:
            if (ROOT / rel).exists():
                dateien.append(rel)
    gruppen = defaultdict(list)
    for rel in dateien:
        gruppen[md5(ROOT / rel)].append(rel)

    def kurz_von(rel):
        b = os.path.basename(rel)[:-4]
        if rel.startswith("supabase/migrations/"):
            return re.sub(r"^\d{8}_", "", b)
        return re.sub(r"_einspielen.*$", "", b) if b.endswith("_einspielen") else b

    def tag_von(kurz):
        toks, out = kurz.split("_"), []
        for t in toks:
            out.append(t)
            if len(t) == 1 or re.search(r"\d", t) or re.fullmatch(r"s\d?[a-z]?", t):
                break
        return "_".join(out) if len(out) < len(toks) else ""

    tags = defaultdict(int)
    for m5, rels in gruppen.items():
        for rel in rels:
            t = tag_von(kurz_von(rel))
            if t:
                tags[t] += 1
    cd_namen = set()
    pk = []
    benutzt = {}
    for m5, rels in sorted(gruppen.items(), key=lambda kv: sorted(kv[1])[0]):
        rels = sorted(rels)
        # Kurzname bevorzugt aus tools/tests/aus
        aus = [r for r in rels if r.startswith("tools/")]
        kurz = kurz_von((aus or rels)[0])
        if kurz in benutzt:
            kurz = kurz + "@migration"
        benutzt[kurz] = True
        e = Eintrag(kurz)
        for rel in rels:
            k = kurz_von(rel)
            b = os.path.basename(rel)
            e.namen.add(b)
            e.namen.add(b[:-4])
            einzel = len(k.split("_")) == 1 and not re.search(r"\d", k)
            if not einzel:
                e.namen |= varianten(k)
            t = tag_von(k)
            if t and tags[t] == 1 and not t.startswith(("w150", "w176", "w177")):
                e.namen |= varianten(t)
            for a in ALIASE.get(k, []):
                e.namen.add(a)
        e.namen.add(m5[:8])
        mm = re.fullmatch(r"rollend(\d+)", kurz)
        if mm:
            e.rollend_n = int(mm.group(1))
        mm = re.fullmatch(r"bestand_berichtigung(\d+)", kurz)
        if mm:
            n = mm.group(1)
            e.namen |= {f"Bestands-Berichtigung {n}", f"Bestandsberichtigung {n}", f"BB{n}", f"bestand-berichtigung-{n}"}
        e.bauen()
        kopf = ""
        try:
            for z in (ROOT / rels[0]).read_text(encoding="utf-8", errors="replace").splitlines()[:25]:
                s = z.strip()
                if s.startswith("--"):
                    t = s.lstrip("-").strip()
                    if t:
                        kopf = t
                        break
        except OSError:
            pass
        pk.append({"e": e, "kurz": kurz, "dateien": rels, "md5": m5, "kopf": kopf or "(kein Dateikopf)"})
    # Belege
    for p in pk:
        p["belege"] = beleg_sammeln(p["e"], dokus)
        p["urteil"] = korrigiere(urteil(p["belege"]), db_lesen(ROOT / KORRJSON), p["kurz"])
        p["db"] = db_zelle(db, p["kurz"])
    return pk


# ----------------------------------------------------------------------------------------------
STUFEN = {
    "vorgeprueft": re.compile(r"Vorpr[üu]f|vorgepr[üu]ft|Vorprüfer", re.I),
    "blind": re.compile(r"\bblind(?:gel|lös|losung|e?r?\b)|Blindlös", re.I),
    "gegen": re.compile(r"Gegenpr[üu]f|gegengepr[üu]ft", re.I),
}


def runden(dokus, pk, db, cd):
    mp = ROOT / "inhalte/mathe-profi"
    pkn = {re.sub(r"[^a-z0-9]", "", p["kurz"].split("@")[0].lower()): p for p in pk}
    pk_by = {p["kurz"]: p for p in pk}
    rs = []
    namen = sorted(x.name for x in mp.iterdir() if x.is_dir() and not x.name.startswith("__"))
    for f in sorted(mp.glob("*.json")):
        namen.append(f.stem)

    def tasks_aus(pfad):
        try:
            d = json.loads(pfad.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None
        meta = {}
        if isinstance(d, dict) and isinstance(d.get("aufgaben"), (list, dict)):
            a = d["aufgaben"]
            a = list(a.values()) if isinstance(a, dict) else a
            meta = {k: d.get(k) for k in ("stand", "runde", "kuerzel", "hinweis", "themen", "thema", "flug", "fuer", "klasse")}
            return a, meta
        if isinstance(d, list) and d and all(isinstance(x, dict) for x in d) and {"l", "t"} <= set(d[0]):
            return d, meta
        return None

    for n in namen:
        pfad = mp / n
        jsons = [pfad] if pfad.is_file() else sorted(pfad.rglob("*.json"))
        anz, bed, themen, kuerzel, hinweise, daten = 0, 0, set(), set(), [], []
        dateien_mit = 0
        for jf in jsons:
            if "__pycache__" in jf.parts:
                continue
            t = tasks_aus(jf)
            if not t:
                continue
            a, meta = t
            if not a:
                continue
            dateien_mit += 1
            anz += len(a)
            for x in a:
                if isinstance(x, dict):
                    if "bedingung" in (x.get("y"), x.get("typ"), x.get("form")):
                        bed += 1
                    th = x.get("thema")
                    if isinstance(th, str):
                        themen.add(th)
            th = meta.get("themen")
            if isinstance(th, list):
                for x in th:
                    themen.add(x if isinstance(x, str) else str(x.get("id", x.get("thema", ""))) if isinstance(x, dict) else str(x))
            elif isinstance(meta.get("thema"), str):
                themen.add(meta["thema"])
            if not isinstance(th, list) and not any(isinstance(x, dict) and x.get("thema") for x in a):
                themen.add(jf.name[:-5])
            if meta.get("kuerzel"):
                kuerzel.add(str(meta["kuerzel"]))
            if isinstance(meta.get("runde"), str):
                kuerzel.add(meta["runde"])
            if meta.get("hinweis"):
                hinweise.append(str(meta["hinweis"]))
            if meta.get("stand"):
                try:
                    daten.append(datetime.date.fromisoformat(str(meta["stand"])[:10]))
                except ValueError:
                    pass
        themen.discard("")
        eigene_md = []
        if pfad.is_dir():
            eigene_md = [str(x.relative_to(ROOT)) for x in sorted(pfad.rglob("*.md"))]
        dateinamen = [x.name for x in pfad.rglob("*")] if pfad.is_dir() else []
        # Schluessel
        e = Eintrag(n)
        e.namen |= {n}
        if re.search(r"\d", n) or "-" in n:
            e.namen |= {x for x in varianten(n) if x != n and len(x) >= 5}
        e.namen |= {k for k in kuerzel if len(k) >= 3 and k != n}
        mm = re.fullmatch(r"rollend-(\d+)", n)
        if mm:
            e.rollend_n = int(mm.group(1))
        mm = re.fullmatch(r"bestand-berichtigung-(\d+)", n)
        if mm:
            e.namen |= {f"BB{mm.group(1)}", f"Bestands-Berichtigung {mm.group(1)}"}
        e.bauen()
        # Zuordnung zu Paketen
        pakete_n = []
        pn = pkn.get(re.sub(r"[^a-z0-9]", "", n.lower()))
        if pn:
            pakete_n = [pn]
        elif n in RUNDE_PAKET:
            pakete_n = [pk_by[x] for x in RUNDE_PAKET[n] if x in pk_by]
        belege = beleg_sammeln(e, dokus, eigene=set(eigene_md))
        for h in hinweise[:1]:
            st = stand_von(h)
            if st:
                dd = max(daten) if daten else datetime.date(2026, 11, 26)
                belege.append((dd, st, False, f"inhalte/mathe-profi/{n}/*.json (Feld hinweis)", h, (dd, 0), False))
        # Zeilen der Unterlagen fuer Stufen
        zeilen_alle = []
        for d in dokus:
            eig = d.rel in set(eigene_md)
            for i, z in enumerate(d.zeilen, 1):
                if eig or (e.regex and e.regex.search(z)) or (e.rollend_n is not None and e.rollend_n in rollend_refs(z)):
                    zeilen_alle.append((d.rel, i, z, eig))
        stufe = {}
        stufe["vorgeprueft"] = bool(any(STUFEN["vorgeprueft"].search(z) for _, _, z, _ in zeilen_alle)
                                   or any("vorpr" in f.lower() for f in dateinamen))
        stufe["blind"] = bool(any(STUFEN["blind"].search(z) for _, _, z, _ in zeilen_alle)
                              or any(f.lower().startswith("blind") for f in dateinamen))
        ge_nr, ge_ja = set(), False
        ge_erwaehnt = any(STUFEN["gegen"].search(z) for _, _, z, _ in zeilen_alle) or any("gegenpr" in f.lower() for f in dateinamen)
        for _, _, z, _ in zeilen_alle:
            if STUFEN["gegen"].search(z):
                for m in NUMMERN_ALLE.finditer(z):
                    ge_nr.update(re.findall(r"\d{3,4}", m.group(1)))
                if re.search(r"\bJa\b|bestanden|freigegeben|Ja für", z):
                    ge_ja = True
        # Urteile
        if pakete_n:
            pb = [(b) for p in pakete_n for b in p["belege"]]
            belege_gesamt = belege + pb
        else:
            belege_gesamt = belege
        kat, sich, nums, quellen, dat = korrigiere(urteil(belege_gesamt), db_lesen(ROOT / KORRJSON), n)
        paket_text = ", ".join(sorted({os.path.basename(r) for p in pakete_n for r in p["dateien"]})) if pakete_n else ""
        einsp_md = any(f == "einspielen.md" for f in dateinamen)
        fehlt = []
        if anz == 0:
            fehlt.append("keine Aufgaben-JSON (Werkzeug/Plan/Papier?)")
        else:
            if not stufe["vorgeprueft"]:
                fehlt.append("Vorprüfung nicht belegt")
            if not stufe["blind"]:
                fehlt.append("Blindlösung nicht belegt")
            if not ge_erwaehnt:
                fehlt.append("Gegenprüfung nicht belegt")
            elif not ge_ja:
                fehlt.append("Gegenprüfung: kein Ja belegt")
            if not pakete_n:
                fehlt.append("kein Einspielpaket gefunden")
            if kat != "eingespielt laut Unterlagen":
                fehlt.append("Einspielen nicht belegt" if kat == "Stand unbekannt" else "Einspielen: " + kat.split(" laut")[0])
        stufen_text = ["geschrieben" if anz else "-"]
        if stufe["vorgeprueft"]:
            stufen_text.append("vorgeprüft")
        if stufe["blind"]:
            stufen_text.append("blind gelöst")
        if ge_erwaehnt:
            stufen_text.append("gegengeprüft" + (f" (Nr. {', '.join(sorted(ge_nr, key=int)[-4:])})" if ge_nr else "") + ("" if ge_ja else " – kein Ja belegt"))
        if pakete_n:
            stufen_text.append("Paket gebaut")
        if kat == "eingespielt laut Unterlagen":
            stufen_text.append("eingespielt laut Unterlagen")
        rs.append({
            "name": n, "anzahl": anz, "bedingung": bed, "themen": sorted(themen), "kuerzel": sorted(kuerzel),
            "stufen": "; ".join(stufen_text), "fehlt": "; ".join(fehlt) or "nichts Auffälliges in den Unterlagen",
            "kat": kat, "sich": sich, "nums": nums, "quellen": quellen, "paket": paket_text,
            "stand": max(daten).isoformat() if daten else "", "db": db_zelle(db, n),
        })
    return rs


# ----------------------------------------------------------------------------------------------
def zweige(basis, haupt):
    fmt = "%(refname:short)\t%(objectname)\t%(committerdate:short)\t%(subject)"
    out = git("for-each-ref", f"--no-merged={basis}", f"--format={fmt}", "refs/remotes/origin")
    zl = []
    for z in out.splitlines():
        p = z.split("\t", 3)
        if len(p) < 4 or p[0] in ("origin/HEAD", "origin"):
            continue
        zl.append(p)

    def pruefe(p):
        name, sha, dat, betr = p
        ahead = int((git("rev-list", "--count", f"{basis}..{name}") or "0").strip() or 0)
        mb = git("merge-base", basis, name).strip()
        if mb:
            files = [f for f in git("diff", "--name-only", mb, name).splitlines() if f]
        else:  # eigene Wurzel (Nachrichten-/Postfachzweig, alter Schnappschuss): nur die Dateien des letzten Commits
            files = [f for f in git("diff-tree", "--no-commit-id", "--name-only", "-r", "--root", name).splitlines() if f]
        gleich, fehlt = 0, 0
        if files:
            abw, da = set(), set()
            for i in range(0, len(files), 150):
                abw.update(git("diff", "--name-only", name, basis, "--", *files[i:i + 150]).splitlines())
                da.update(git("ls-tree", "-r", "--name-only", basis, "--", *files[i:i + 150]).splitlines())
            gleich = sum(1 for f in files if f not in abw)
            fehlt = sum(1 for f in files if f not in da and f in abw and git("cat-file", "-e", f"{name}:{f}") == "" and True)
        cher = git("cherry", basis, name).splitlines() if mb else []
        plus = sum(1 for c in cher if c.startswith("+")) if mb else ahead
        minus = sum(1 for c in cher if c.startswith("-"))
        inmain = subprocess.run(["git", "-C", str(ROOT), "merge-base", "--is-ancestor", name, haupt],
                                capture_output=True).returncode == 0
        dirs = defaultdict(int)
        for f in files:
            dirs["/".join(f.split("/")[:2]) if "/" in f else f] += 1
        top = ", ".join(f"{d} ({c})" for d, c in sorted(dirs.items(), key=lambda kv: -kv[1])[:3])
        wurzel = "" if mb else "eigene Wurzel (Nachrichten-/Postfachzweig oder alter Schnappschuss), Dateien = letzter Commit; "
        if not files:
            v = wurzel + "keine Dateiänderungen erkennbar (Vermutung: überholt)"
        elif mb and plus == 0:
            v = "überholt (Befund `git cherry`: alle Änderungen schon in lernen-app; Schluss „überholt“ = Vermutung)"
        elif gleich == len(files):
            v = wurzel + "wohl überholt (Vermutung): alle betrachteten Dateien in lernen-app inhaltsgleich"
        elif fehlt:
            v = wurzel + f"wohl noch gebraucht (Vermutung): {fehlt} von {len(files)} Dateien fehlen in lernen-app"
        elif inmain and name != haupt:
            v = wurzel + "in main enthalten, nicht in lernen-app (Vermutung: Abweichung der beiden Hauptzweige)"
        else:
            v = wurzel + f"unklar (Vermutung): {len(files) - gleich} von {len(files)} Dateien weichen von lernen-app ab, aber vorhanden (evtl. später weitergeführt)"
        return {"name": name, "sha": sha[:8], "datum": dat, "betreff": betr, "ahead": ahead, "files": len(files),
                "gleich": gleich, "plus": plus, "minus": minus, "inmain": inmain, "top": top, "urteil": v}

    with ThreadPoolExecutor(max_workers=8) as ex:
        res = list(ex.map(pruefe, zl))
    res.sort(key=lambda r: (r["datum"], r["name"]), reverse=True)
    return res


# ----------------------------------------------------------------------------------------------
MARKER = re.compile(r"noch nicht gebaut|nicht gebaut|(?<![A-Za-zäöü])offen(?:e[nmrs]?)?(?![A-Za-zäöü])|(?<![A-Za-zäöü])später(?![A-Za-zäöü])", re.I)
ERLEDIGT = re.compile(r"erledigt|\bfertig\b|eingespielt|\blive\b|entschieden|keine offenen|nichts offen|nicht offen|geklärt|behoben", re.I)


def plaene(dokus):
    res, gesehen = [], set()
    for d in dokus:
        rel = d.rel
        if not (rel.startswith("inhalte/plan/") or (rel.startswith("inhalte/design/") and os.path.basename(rel).startswith("umsetzung"))):
            continue
        kapitel = ""
        for i, z in enumerate(d.zeilen, 1):
            if z.startswith("#"):
                kapitel = z.lstrip("# ").strip()
                continue
            s = z.strip()
            if not s or not (s.startswith(("|", "-", "*")) or re.match(r"\d+\.", s)):
                continue
            if re.fullmatch(r"\|[-| :]+\|", s):
                continue
            m = MARKER.search(s)
            if not m:
                continue
            marker = m.group(0).lower()
            if marker.startswith("offen"):
                marker = "offen"
            schl = (rel, re.sub(r"\W+", " ", s.lower())[:80])
            if schl in gesehen:
                continue
            gesehen.add(schl)
            res.append({"quelle": f"{rel}:{i}", "kapitel": kapitel, "text": s.lstrip("|-* ").strip(), "marker": marker,
                        "vielleicht_erledigt": bool(ERLEDIGT.search(s)), "datum": d.datum})
    return res


# ----------------------------------------------------------------------------------------------
def app_unterschied(basis, haupt):
    pfade = ["lernen.js", "style.css", "sw.js", "index.html", "lernen-regeln.js", "lernen-regeln.css", "lernen-advent.js",
             "lernen-advent.css", "lernen-welt.js"]
    for ref in (basis, haupt):
        for f in git("ls-tree", "-r", "--name-only", ref, "--", "lernen/").splitlines():
            if f not in pfade:
                pfade.append(f)
    zl = []
    for p in pfade:
        a = git("rev-parse", f"{haupt}:{p}").strip()
        b = git("rev-parse", f"{basis}:{p}").strip()
        sz = lambda ref: (git("cat-file", "-s", f"{ref}:{p}").strip() or "-")
        ns = git("diff", "--numstat", haupt, basis, "--", p).split()
        diff = f"+{ns[0]} / -{ns[1]}" if len(ns) >= 2 and a != b else ""
        lc = lambda ref: " ".join((git("log", "-1", "--format=%cs %h", ref, "--", p).strip() or "-").split())
        zl.append({"pfad": p, "haupt": a[:8] or "fehlt", "basis": b[:8] or "fehlt", "gleich": a == b and bool(a),
                   "groesse_h": sz(haupt), "groesse_b": sz(basis), "diff": diff, "lc_h": lc(haupt), "lc_b": lc(basis)})

    def versionen(ref):
        idx = git("show", f"{ref}:index.html")
        m = re.search(r"style\.css\?v=([0-9.]+)", idx)
        sw = git("show", f"{ref}:sw.js")
        c = re.search(r"CACHE\s*=\s*CACHE_PREFIX\s*\+\s*'([^']+)'", sw)
        return (m.group(1) if m else "?", c.group(1) if c else "?")

    return zl, versionen(haupt), versionen(basis)


# ----------------------------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--basis", default="origin/lernen-app")
    ap.add_argument("--haupt", default="origin/main")
    ap.add_argument("--aus", default=AUSGABE)
    a = ap.parse_args()
    if not git("rev-parse", "--verify", a.basis).strip():
        sys.exit(f"Referenz {a.basis} nicht gefunden (vorher: git fetch origin).")
    haupt_da = bool(git("rev-parse", "--verify", a.haupt).strip())
    cd = letzte_commit_daten()
    dokus = doku_laden(cd)
    db = db_lesen(ROOT / DBJSON)

    pk = pakete(dokus, db)
    rs = runden(dokus, pk, db, cd)
    zw = zweige(a.basis, a.haupt)
    pl = plaene(dokus)
    ap_zl, v_h, v_b = app_unterschied(a.basis, a.haupt) if haupt_da else ([], ("?", "?"), ("?", "?"))
    ahead_main = (git("rev-list", "--count", f"{a.haupt}..{a.basis}") or "?").strip()
    behind_main = (git("rev-list", "--count", f"{a.basis}..{a.haupt}") or "?").strip()

    # Vorlage fuer den Datenbankstand (vorhandene Werte bleiben erhalten)
    alle = {p["kurz"]: {"eingespielt": None, "aenderung": None, "am": None} for p in pk}
    alle.update({r["name"]: {"eingespielt": None, "aenderung": None, "am": None} for r in rs})
    for k, v in db.items():
        if k in alle and isinstance(v, dict):
            alle[k] = {"eingespielt": v.get("eingespielt"), "aenderung": v.get("aenderung"), "am": v.get("am")}
        elif isinstance(v, dict):
            alle[k] = v
    (ROOT / DBJSON).write_text(json.dumps(dict(sorted(alle.items())), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    def zaehle(liste, kf):
        n = len(liste)
        nein = sum(1 for x in liste if kf(x) == "nicht eingespielt laut Unterlagen")
        unb = sum(1 for x in liste if kf(x) == "Stand unbekannt")
        wid = sum(1 for x in liste if kf(x) == "widersprüchlich")
        return n, nein, unb, wid

    p_n, p_nein, p_unb, p_wid = zaehle(pk, lambda p: p["urteil"][0])
    aufg = [r for r in rs if r["anzahl"] > 0]
    r_n, r_nein, r_unb, r_wid = zaehle(aufg, lambda r: r["kat"])
    z_nein = sum(1 for z in zw if "wohl noch gebraucht" in z["urteil"] or "unklar" in z["urteil"] or z["urteil"].startswith("in main enthalten"))
    z_ueb = len(zw) - z_nein
    pl_offen = sum(1 for x in pl if not x["vielleicht_erledigt"])
    app_abw = sum(1 for x in ap_zl if not x["gleich"])

    L = []
    L.append("# Register: Was liegt im Repo und ist (noch) nicht bei den Kindern")
    L.append("")
    L.append(f"Erzeugt von `tools/register_offen.py` (nicht von Hand ändern; neu erzeugen mit `python3 -I tools/register_offen.py`). "
             f"Stand des Arbeitsbaums: `{git('rev-parse', '--short=8', 'HEAD').strip()}`; verglichen mit `{a.basis}` (`{git('rev-parse', '--short=8', a.basis).strip()}`) "
             f"und `{a.haupt}` (`{git('rev-parse', '--short=8', a.haupt).strip() if haupt_da else 'fehlt'}`). Die Zweigliste ist so aktuell wie der letzte `git fetch`.")
    L.append("")
    L.append("**Was dieses Register ist und nicht ist.** Es liest nur die Unterlagen im Repo (Dateiköpfe, Berichte, Pläne, READMEs). "
             "Es kann nicht feststellen, was wirklich in der Datenbank steht oder bei den Kindern live ist; dafür ist die Spalte „Stand laut Datenbank“ da – sie bleibt leer, "
             f"bis jemand mit Datenbankzugang Werte in `{DBJSON}` einträgt (Form: `{{\"<kurzname>\": {{\"eingespielt\": true, \"aenderung\": 123, \"am\": \"2026-12-03\"}}}}`), "
             "und das Skript sie beim nächsten Lauf übernimmt.")
    L.append("")
    L.append("**Kennzeichnung.** *Aussage* = ein Satz in den Unterlagen nennt den Namen des Pakets/der Runde **und** einen Stand. "
             "*Vermutung* = Treffer nur über eine Zeile, eine Bereichsangabe („rollend-1 bis -4“), eine Zuordnung per Namen oder einen Schluss des Skripts. "
             "Gilt der Name nur in einer Runden-README („hier liegt …, nichts eingespielt“), ist es immer Vermutung. "
             "Bei widersprüchlichen Unterlagen gewinnt die jüngere Zeile (Datum in der Zeile, sonst „Stand“ der Datei, sonst Datum des letzten Commits). "
             "Nachrichten-/Änderungsnummern stammen aus den Trefferzeilen; Wortlaut aus nichtöffentlichen Quellen steht hier nicht.")
    L.append("")
    L.append("## Übersicht")
    L.append("")
    L.append(tabelle(["Bereich", "Zahl der Einträge", "davon „nicht bei den Kindern laut Unterlagen“", "davon „Stand unbekannt“", "davon widersprüchlich"], [
        ["1 Einspielpakete (SQL, nach Inhalt zusammengefasst)", p_n, p_nein, p_unb, p_wid],
        ["2 Aufgaben-Runden (nur mit Aufgaben-JSON; insgesamt %d Ordner/Dateien in mathe-profi)" % len(rs), r_n, r_nein, r_unb, r_wid],
        ["3 Zweige auf origin, nicht in %s (davon „noch gebraucht“ oder „unklar“ = Vermutung)" % a.basis, len(zw), z_nein, "-", "-"],
        ["4 Pläne/Entwürfe mit „offen/später/nicht gebaut“ (davon ohne Erledigt-Hinweis in derselben Zeile)", len(pl), pl_offen, "-", "-"],
        ["5 App-Dateien (lernen-app ≠ main)", len(ap_zl), app_abw, "-", "-"],
    ]))
    L.append("")
    L.append("Zählweise: „nicht bei den Kindern laut Unterlagen“ = die jüngste dazu passende Unterlagenzeile sagt „nicht eingespielt/nicht live/wartet“. "
             "Bei Zweigen: Urteil „wohl noch gebraucht“, „unklar“ oder „in main, nicht in lernen-app“ (also nicht als überholt erkannt). Bei Plänen: Zeilen ohne „erledigt/fertig/eingespielt/live/entschieden“ in derselben Zeile. "
             "Bei der App: Dateien, die auf lernen-app anders sind als auf main.")
    L.append("")

    # 1
    L.append("## 1 Einspielpakete")
    L.append("")
    L.append(f"{len(pk)} Pakete (SQL-Dateien aus `tools/tests/aus/**/*einspielen*.sql` und `supabase/migrations/*.sql`; byte-gleiche Dateien stehen in einer Zeile). "
             "Probe-, Lese- und Nachtragsdateien (`*_probe.sql`, `*_md5_lesen.sql`, `rb_nachtrag_*`) sind nicht erfasst. "
             "„Eingespielt“ meint in den Unterlagen die Datenbank; ob die zugehörige App live ist, steht in Abschnitt 5 und in `release-*.md`.")
    L.append("")
    zl = []
    for p in pk:
        k, s, n, q, d = p["urteil"]
        zl.append([p["kurz"], "<br>".join(f"`{x}`" for x in p["dateien"]) and _Roh("<br>".join(f"`{x}`" for x in p["dateien"])),
                   p["md5"][:12], p["kopf"], k, s, n, q, d, p["db"]])
    L.append(tabelle(["Kurzname", "Datei(en)", "md5 (12)", "Worum es geht (Dateikopf)", "Stand laut Unterlagen", "Aussage/Vermutung",
                      "Nummern aus den Belegzeilen", "Belege (Datei:Zeile)", "jüngstes Datum", "Stand laut Datenbank"], zl))
    L.append("")

    # 2
    L.append("## 2 Aufgaben-Runden und Schreiber-Abgaben (`inhalte/mathe-profi/`)")
    L.append("")
    L.append("Zahl der Aufgaben = Einträge unter `aufgaben` in den JSON-Dateien der Runde (Vorschläge zählen mit; Auswahl-/Zuordnungsdateien nicht). "
             "„bedingung“ = Aufgaben dieses Typs (brauchen eine App-Seite, siehe `bedingung-format.md`). "
             "Stufen = was die Unterlagen der Runde belegen; „fehlt“ = was nicht belegt ist (Fehlen von Belegen ist nicht Beweis, dass es fehlt). "
             "Ordner ohne Aufgaben-JSON (Werkzeug, Papier, Plan) stehen zur Vollständigkeit am Ende.")
    L.append("")
    zl = []
    for r in sorted(rs, key=lambda r: (r["anzahl"] == 0, r["name"])):
        zl.append([r["name"], ", ".join(r["themen"][:6]) + (" …(+%d)" % (len(r["themen"]) - 6) if len(r["themen"]) > 6 else ""),
                   r["anzahl"] if r["anzahl"] else "-", r["bedingung"] or "", r["stufen"], r["kat"] + (f" ({r['sich']})" if r["sich"] != "-" else ""),
                   r["nums"], r["paket"], r["fehlt"], r["quellen"], r["db"]])
    L.append(tabelle(["Runde", "Themen", "Aufgaben", "davon bedingung", "Stufen laut Unterlagen", "eingespielt laut Unterlagen", "Nummern",
                      "Paket (Vermutung per Name)", "was laut Unterlagen fehlt", "Belege", "Stand laut Datenbank"], zl))
    L.append("")

    # 3
    L.append(f"## 3 Zweige auf origin, die nicht in `{a.basis}` enthalten sind")
    L.append("")
    L.append(f"{len(zw)} Zweige. `lernen-app` liegt {ahead_main} Commits vor `main`, `main` {behind_main} Commits vor `lernen-app` (die beiden Hauptzweige sind auseinandergelaufen). "
             "Spalte „Urteil“ ist durchweg Vermutung aus `git cherry`, Dateivergleich und Betreff; „voraus“ = Commits, die in lernen-app fehlen. "
             "„Dateien gleich“ = geänderte Dateien, die in lernen-app inhaltsgleich vorliegen.")
    L.append("")
    L.append(tabelle(["Zweig", "letzter Commit", "Betreff", "voraus", "Dateien (gleich in lernen-app)", "Schwerpunkt", "in main", "Urteil (Vermutung)", "Stand laut Datenbank"],
                     [[z["name"], f"{z['datum']} `{z['sha']}`", z["betreff"], z["ahead"], f"{z['files']} ({z['gleich']})", z["top"],
                       "ja" if z["inmain"] else "nein", z["urteil"], ""] for z in zw]))
    L.append("")

    # 4
    L.append("## 4 Entwürfe und Pläne mit „offen / später / nicht gebaut“")
    L.append("")
    L.append("Zeilen (Tabellenzeilen, Listenpunkte) aus `inhalte/plan/**/*.md` und `inhalte/design/**/umsetzung*.md`, in denen „noch nicht gebaut“, „nicht gebaut“, „offen“ oder „später“ steht. "
             "Gleiche Zeilen in derselben Datei sind zusammengefasst. „Erledigt-Hinweis“ = in derselben Zeile steht auch erledigt/fertig/eingespielt/live/entschieden/behoben – dann ist das Vorhaben vielleicht schon überholt (Vermutung). "
             "Die Quelle nennt Datei und Zeile; der Auszug ist gekürzt.")
    L.append("")
    L.append(tabelle(["Quelle", "Abschnitt", "Vorhaben (Auszug)", "Marker", "Erledigt-Hinweis in der Zeile"],
                     [[x["quelle"], x["kapitel"], x["text"][:230], x["marker"], "ja" if x["vielleicht_erledigt"] else ""] for x in sorted(pl, key=lambda x: (x["vielleicht_erledigt"], x["quelle"]))]))
    L.append("")

    # 5
    L.append("## 5 App-Dateien: lernen-app gegenüber main")
    L.append("")
    L.append(f"Version laut `index.html` (`style.css?v=`) und Cache-Name in `sw.js`: **main** {v_h[0]} / {v_h[1]}; **lernen-app** {v_b[0]} / {v_b[1]}. "
             f"Commits: lernen-app vor main {ahead_main}, main vor lernen-app {behind_main}. "
             "Welche Version live ist, steht nur in den Unterlagen (`release-*.md`, `offene-punkte.md`), nicht im Git; „main“ gilt dort als live. "
             "Diff = Zeilen lernen-app gegenüber main.")
    L.append("")
    L.append(tabelle(["Datei", "main (Blob)", "lernen-app (Blob)", "gleich", "Diff", "Größe main / lernen-app (Byte)", "letzter Commit main", "letzter Commit lernen-app"],
                     [[x["pfad"], x["haupt"], x["basis"], "ja" if x["gleich"] else "NEIN", x["diff"], f"{x['groesse_h']} / {x['groesse_b']}", x["lc_h"], x["lc_b"]] for x in ap_zl]))
    L.append("")

    L.append("## Was das Skript nicht erkennen kann")
    L.append("")
    for t in [
        "Ob etwas wirklich in der Datenbank steht oder bei den Kindern live ist (kein Datenbankzugang, keine Konten); nur die Unterlagen und die Spalte „Stand laut Datenbank“ aus der JSON-Datei.",
        "Stände, die nur in nichtöffentlichen Quellen (Werkstatt, Council, Chats) stehen. Das Skript sieht nur Nummern, die in Repo-Dateien genannt sind.",
        "Aussagen über mehrere Zeilen (Name in einer Zeile, Stand in der nächsten) und sinngemäße Aussagen ohne Namen (z. B. „alle Pakete der Liste oben“); solche Pakete erscheinen als „Stand unbekannt“.",
        "Veraltete Unterlagen: Eine README „nichts eingespielt“ von früher wird durch die jüngere Zeile in `offene-punkte.md` übertrumpft – aber nur, wenn die jüngere Zeile den Namen oder das Kürzel der Runde/des Pakets nennt.",
        "Teil-Einspielungen („626 von 633“) und Ausnahmen („draußen geblieben“); die Kategorie sagt dann nur „eingespielt laut Unterlagen“ – die Belegzeile prüfen.",
        "Ob ein Zweig inhaltlich noch gebraucht wird (nur Patch-/Dateivergleich und Betreff); umbenannte oder zusammengeführte (squash) Änderungen erscheinen als „noch gebraucht“.",
        "Ob ein Vorhaben in Abschnitt 4 inzwischen erledigt ist, wenn der Erledigt-Vermerk an anderer Stelle steht.",
        "Die Zuordnung Runde → Paket bei abweichenden Namen (nur die Tabelle RUNDE_PAKET im Skript, Vermutung), und Runden, die mehrere Pakete teilen.",
        "Welche App-Version tatsächlich ausgeliefert wird (Cache, Dienst-Arbeiter auf den Geräten).",
    ]:
        L.append(f"- {t}")
    L.append("")
    out = ROOT / a.aus
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(L), encoding="utf-8")
    print(f"{a.aus}: Pakete {p_n}, Runden {r_n}/{len(rs)}, Zweige {len(zw)}, Planzeilen {len(pl)}, App-Dateien {len(ap_zl)}")


if __name__ == "__main__":
    main()
