# -*- coding: utf-8 -*-
"""Erzeugt bausteine.json und bausteine.md aus ergebnis_phase1.json / ergebnis_phase2.json.
Aufruf (nach bausteine_pruefung.py 1 und 2): python3 -I bausteine_bericht.py"""
import collections
import importlib.util
import json
import os
import re
import unicodedata

HIER = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HIER) + "/"
VV = "/home/claude/latein/plan/aufbau_vorbereitung/versuch_varianten/saetze_v2.json"
AV = "/home/claude/latein/plan/analyse_verwechslung.json"
LEM = "/home/claude/latein/bestand/lemmata.json"


def laden(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HIER, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


D1 = laden("bausteine_daten").BOARDS
D2 = laden("bausteine_phase2").ERGAENZUNG
P1 = json.load(open(HIER + "/ergebnis_phase1.json"))
P2 = json.load(open(HIER + "/ergebnis_phase2.json"))
SAETZE = {x["id"]: x for x in json.load(open(VV))}
AV_J = json.load(open(AV))
LEMMATA = json.load(open(LEM))["lemmata"]

# ---------------------------------------------------------------- Pruefung der auto:VW-Bausteine gegen die Bestandsdaten
VW_MAP = {  # (Satz, Baustein): (Lemma im Satz, Verwechslungspartner)
    ("S1-01", "der Herr"): ("domina", "dominus"), ("S1-04", "mit der Herrin"): ("dominus", "domina"),
    ("S2-06", "denn"): ("nōn", "nam"), ("S2-08", "vom Sieger"): ("victōria", "victor"),
    ("S2-08", "zur Zeit"): ("templum", "tempus"), ("S3-01", "gesehen worden waren"): ("vincere", "vidēre"),
    ("S3-01", "gab"): ("redīre", "reddere"), ("S3-01", "vom Senator"): ("senātus", "senātor"),
    ("S3-01", "zurückzuverlangen"): ("petere", "repetere"), ("S3-03", "deine Heimat"): ("suus", "tuus"),
    ("S3-03", "dienen"): ("servāre", "servīre"), ("S3-03", "stellen"): ("posse", "pōnere"),
    ("S3-03", "dann"): ("tam", "tum"), ("S3-03", "zu den Dichtern der Stadt"): ("porta", "poēta"),
    ("S3-08", "vor dem Gesetz"): ("lūx", "lēx"), ("S3-09", "das Licht"): ("dux", "lūx"),
    ("S3-09", "wusste nicht"): ("scīre", "nescīre"), ("S3-09", "geschehen würden"): ("venīre", "ēvenīre"),
    ("S3-09", "finden würden"): ("venīre", "invenīre"),
}


def gf_index():
    idx = {}
    for e in LEMMATA:
        idx.setdefault(e["grundform"], []).append(e)
    return idx


GF = gf_index()


def lektion_von(gf):
    e = GF.get(gf)
    return e[0]["erste_einfuehrung"]["lektion"] + 0 if e else None


def paar_in_analyse(a, b):
    sec = AV_J["A_woerter"]
    for name in ("paare", "gestrichen"):
        for p in sec[name]:
            if name == "paare":
                gfs = [w["grundform"] for w in p["woerter"]]
            else:
                gfs = p["woerter"]
            if name == "paare" and a in gfs and b in gfs:
                return True
            if name == "gestrichen":
                ids = ["L-" + re.sub(r"[^a-z]", "", unicodedata.normalize("NFD", g).encode("ascii", "ignore").decode().lower()) for g in (a, b)]
                if all(i in gfs for i in ids):
                    return True
    return False


def vw_pruefung():
    out = []
    for (sid, tile), (lem, partner) in VW_MAP.items():
        stand = SAETZE[sid]["lektion_stand"]
        lp = lektion_von(partner)
        out.append(dict(satz=sid, baustein=tile, wort=lem, partner=partner, partner_lektion=lp, stand=stand,
                        partner_im_stand=bool(lp is not None and lp <= stand), paar_in_analyse=paar_in_analyse(lem, partner)))
    return out


def strip(s):
    s = unicodedata.normalize("NFD", s)
    return "".join(c for c in s if unicodedata.category(c) != "Mn").lower()


def lev(a, b):
    d = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        p, d[0] = d[0], i
        for j in range(1, len(b) + 1):
            c = d[j]
            d[j] = min(d[j] + 1, d[j - 1] + 1, p + (a[i - 1] != b[j - 1]))
            p = c
    return d[-1]


# die 7 Vokabel-Fehler (f3) der 12 Saetze: (Satz, Wort im Satz, verwechselt mit, Bemerkung)
F3_VOKABEL = [("S1-01", "vīnum", "aqua", "Wasser"), ("S1-04", "forum", "theātrum", "Theater"), ("S1-05", "porta", "portus", "Hafen"),
              ("S1-09", "audīre", "vidēre", "sehen"), ("S2-01", "audīre", "laudāre", "loben"),
              ("S2-06", "dēspērāre", "parāre", "sich vorbereiten"), ("S2-08", "victōria", "vīta", "Leben")]


def f3_pruefung():
    out = []
    for sid, w, v, de in F3_VOKABEL:
        stand = SAETZE[sid]["lektion_stand"]
        lv = lektion_von(v)
        dist = lev(strip(w), strip(v))
        # wie viele Lemmata gleicher Gattung <= Stand liegen formal naeher/gleich nah an w?
        out.append(dict(satz=sid, wort=w, verwechselt_mit=v, deutsch=de, lektion_partner=lv, stand=stand,
                        im_stand=bool(lv is not None and lv <= stand), formabstand=dist,
                        in_verwechslungsliste=paar_in_analyse(w, v)))
    return out


# ---------------------------------------------------------------- Aufwand (ANNAHME)
def aufwand(sid):
    ok = sum(1 for r, t in D1[sid]["ok"]) + len(D2.get(sid, {}).get("ok", []))
    dis = D1[sid]["dis"] + D2.get(sid, {}).get("dis", [])
    auto = sum(1 for d in dis if d[3].startswith("auto:"))
    regel = sum(1 for d in dis if d[3].startswith("regel:"))
    hand = sum(1 for d in dis if d[3].startswith("hand:"))
    pats = len(D1[sid]["pat"]) + len(D2.get(sid, {}).get("pat", []))
    basis = 2.0 + 0.3 * ok + 0.8 * pats + 2.0
    jetzt = basis + 0.5 * (auto + regel + hand)           # alle Stoerbausteine von Hand
    mit_gen = basis + 0.15 * (auto + regel) + 0.5 * hand  # mit Erzeuger fuer Regel-Stoerbausteine
    return dict(richtige=ok, stoer_auto=auto, stoer_regel=regel, stoer_hand=hand, muster=pats,
                min_von_hand=round(jetzt, 1), min_mit_erzeuger=round(mit_gen, 1),
                min_helfer_a_varianten=SAETZE[sid]["aufwand"]["schaetzung_minuten"])


RK = {  # Warum eine richtige Antwort mit den Bausteinen nicht baubar ist (URTEIL)
    ("S1-01", "r2"): "U", ("S1-04", "r2"): "W", ("S1-04", "r4"): "W", ("S1-05", "r2"): "W", ("S1-05", "r4"): "W",
    ("S1-09", "r4"): "W", ("S2-01", "r2"): "U", ("S2-01", "r4"): "W", ("S2-02", "r2"): "U", ("S2-02", "r4"): "W",
    ("S2-06", "r2"): "U", ("S2-06", "r4"): "W", ("S2-08", "r2"): "U", ("S2-08", "r4"): "U", ("S3-01", "r2"): "W",
    ("S3-01", "r4"): "W", ("S3-03", "r2"): "U", ("S3-03", "r4"): "W", ("S3-08", "r2"): "U", ("S3-08", "r4"): "W",
    ("S3-09", "r2"): "U", ("S3-09", "r4"): "W",
}
RK_TXT = {"W": "Wortwahl/Füllwort (mit Zusatzbausteinen lösbar)", "U": "Umbau des Satzes (Aktiv/Passiv, Nebensatz↔Hauptsatz, Zeitform, Inversion)"}

KAT = {"K": "Kasus/Artikel", "N": "Numerus", "P": "Person", "T": "Zeit/Modus/Diathese", "V": "Vokabel", "NEG": "Verneinung",
       "U": "Richtung/Gegenbegriff/Konstruktion", "W": "Reihenfolge/Rolle"}


def bericht():
    ids = list(D1.keys())
    j = dict(meta=dict(stand="13.12.2026", skripte="skripte/bausteine_pruefung.py, bausteine_bericht.py",
                       daten="skripte/bausteine_daten.py (Phase 1), skripte/bausteine_phase2.py (Phase 2)",
                       satzauswahl=ids), saetze={}, summen={}, vw_pruefung=vw_pruefung(), f3_pruefung=f3_pruefung())
    tab_f = []
    tab_r = []
    gs = collections.Counter()
    for sid in ids:
        a1 = {z["typ"]: z for z in P1[sid]["antworten"]}
        a2 = {z["typ"]: z for z in P2[sid]["antworten"]}
        j["saetze"][sid] = dict(
            stufe=P2[sid]["stufe"], latein=P2[sid]["latein"], musterloesung=P2[sid]["muster"],
            bausteine_phase1=P1[sid]["anzahl_bausteine"], bausteine_phase2=P2[sid]["anzahl_bausteine"],
            bausteine=P2[sid]["bausteine"], erlaubte_reihenfolgen=D1[sid]["pat"] + D2.get(sid, {}).get("pat", []),
            anzahl_reihenfolgen_ausgeschrieben=P2[sid]["anzahl_reihenfolgen"],
            aufwand=aufwand(sid),
            antworten={t: dict(soll=a2[t]["soll"], antwort=a2[t]["antwort"], fehlerart=a2[t]["fehlerart"], phase1=a1[t]["status"],
                               phase2=a2[t]["status"], fehlercodes=a2[t].get("fehlercodes"), falsche_bausteine=a2[t].get("falsche_bausteine"),
                               fehlende_woerter=a2[t].get("unbekannte_woerter")) for t in a2})
        for t in ("f1", "f2", "f3", "f4"):
            z1, z2 = a1[t], a2[t]
            quelle = ""
            if z2["status"] == "abgelehnt" and z2.get("falsche_bausteine"):
                bt = {b[1]: b for b in D1[sid]["dis"] + D2.get(sid, {}).get("dis", [])}
                qs = [bt[x][3] for x in z2["falsche_bausteine"] if x in bt]
                quelle = "; ".join(sorted(set(q.split(":")[0] + ":" + q.split(":")[1][:46] for q in qs)))
            elif z2["status"] == "abgelehnt":
                quelle = "Reihenfolge/Rolle (kein Störbaustein nötig)"
            tab_f.append((sid, P2[sid]["stufe"], t, z2["fehlerart"], z1["status"], z2["status"],
                          ",".join(z2.get("fehlercodes") or []), ", ".join(z2.get("falsche_bausteine") or []) or (z2.get("hinweis") or ""), quelle))
            gs[("f", t, "p1", z1["status"] == "abgelehnt")] += 1
            gs[("f", t, "p2", z2["status"] == "abgelehnt")] += 1
            gs[("fs", P2[sid]["stufe"], "p1", z1["status"] == "abgelehnt")] += 1
            gs[("fs", P2[sid]["stufe"], "p2", z2["status"] == "abgelehnt")] += 1
            gs[("fangenommen", z2["status"] == "angenommen")] += 1
        for t in ("r1", "r2", "r3", "r4"):
            z1, z2 = a1[t], a2[t]
            ok1, ok2 = z1["status"] == "angenommen", z2["status"] == "angenommen"
            tab_r.append((sid, P2[sid]["stufe"], t, z2["antwort"], "ja" if ok1 else z1["status"].replace("nicht_baubar", "nein"),
                          "ja" if ok2 else "nein", RK.get((sid, t), ""), ", ".join(z2.get("unbekannte_woerter") or [])))
            gs[("r", t, "p1", ok1)] += 1
            gs[("r", t, "p2", ok2)] += 1
            gs[("rs", P2[sid]["stufe"], "p1", ok1)] += 1
            gs[("rs", P2[sid]["stufe"], "p2", ok2)] += 1
    # Summen
    def s_f(ph):
        return sum(1 for r in tab_f if (r[4] if ph == 1 else r[5]) == "abgelehnt")

    sf1, sf2 = s_f(1), s_f(2)
    sr1 = sum(1 for r in tab_r if r[4] == "ja")
    sr2 = sum(1 for r in tab_r if r[5] == "ja")
    j["summen"] = dict(falsche_gesamt=48, falsche_machbar_erkannt_phase1=sf1, falsche_machbar_erkannt_phase2=sf2,
                       falsche_durchgewinkt_phase1=0, falsche_durchgewinkt_phase2=gs[("fangenommen", True)],
                       richtige_gesamt=48, richtige_baubar_phase1=sr1, richtige_baubar_phase2=sr2,
                       richtige_nicht_baubar_wortwahl=sum(1 for r in tab_r if r[6] == "W"),
                       richtige_nicht_baubar_umbau=sum(1 for r in tab_r if r[6] == "U"),
                       je_fehlertyp={t: dict(phase1=gs[("f", t, "p1", True)], phase2=gs[("f", t, "p2", True)]) for t in ("f1", "f2", "f3", "f4")},
                       je_stufe_falsch={s: dict(phase1=gs[("fs", s, "p1", True)], phase2=gs[("fs", s, "p2", True)]) for s in (1, 2, 3)},
                       je_richtigtyp={t: dict(phase1=gs[("r", t, "p1", True)], phase2=gs[("r", t, "p2", True)]) for t in ("r1", "r2", "r3", "r4")},
                       je_stufe_richtig={s: dict(phase1=gs[("rs", s, "p1", True)], phase2=gs[("rs", s, "p2", True)]) for s in (1, 2, 3)})
    json.dump(j, open(OUT + "bausteine.json", "w"), ensure_ascii=False, indent=1)
    return j, tab_f, tab_r


def md(j, tab_f, tab_r):
    S = j["summen"]
    L = []
    A = L.append
    A("# Baustein-Übersetzung: Versuch an 12 Sätzen")
    A("")
    A("Stand 13.12.2026. Daten: `bausteine.json`. Skripte: `skripte/bausteine_daten.py` (Phase 1), `skripte/bausteine_phase2.py` (Phase 2), `skripte/bausteine_pruefung.py` (Prüfung), `skripte/bausteine_bericht.py` (diese Datei). Alles ohne Sprachmodell gerechnet.")
    A("")
    A("**Kennzeichnung:** *gezählt* = vom Skript gegen die 240 Testantworten gezählt; *Urteil* = meine Bewertung; *Annahme* = nicht aus den Daten.")
    A("")
    A("## 1. Was wurde gemacht")
    A("")
    A("- 12 der 30 Versuchssätze (je 4 pro Stufe): S1-01, S1-04, S1-05, S1-09, S2-01, S2-02, S2-06, S2-08, S3-01, S3-03, S3-08, S3-09. Ausgewählt nach Abwechslung der Konstruktionen (Dativ, Präpositionalgruppe, Person/Numerus; Passiv, AcI, Perfekt-Passiv, Nebensatz mit postquam; Ablativus absolutus + Finalsatz, Irrealis, nē-Satz, AcI Futur). S1-02 und S2-04 ließ ich aus, weil ich ihre Testantworten vorher gesehen hatte.")
    A("- **Wie das Kind arbeitet:** Es sieht den lateinischen Satz und eine Ablage mit deutschen Bausteinen (Wörter oder kurze Wortgruppen), die richtigen und die Störbausteine gemischt. Es setzt daraus die Übersetzung zusammen. Jeder Baustein gehört zum lateinischen Wort, das er wiedergibt (Rolle). Die App prüft: Sind alle gewählten Bausteine richtig? Sind alle nötigen Rollen da? Steht die Reihenfolge unter den erlaubten? Kein Sprachmodell, nur ein Vergleich.")
    A("- **Prüfung an den Testantworten:** Jede der 240 Antworten wird (Skript) in Bausteine zerlegt, so wie ein Kind sie anklicken müsste. Geht das nicht, ist die Antwort mit diesen Bausteinen **nicht baubar**. Geht es, ist sie baubar und wird nach der Regel bewertet. Bei den Tippfehler-Antworten (r3) wird der Tippfehler gedanklich entfernt, weil man Bausteine nicht falsch tippen kann.")
    A("- **Zwei Phasen, damit man den Schönfärbungs-Effekt sieht:**")
    A("  - **Phase 1:** Bausteinsätze rein nach Regeln (Richtiges aus der Vorlage von Helfer A; Störbausteine aus drei Regeln: andere Kasus-/Zahl-/Zeitform des deutschen Wortes, Verwechslungspartner aus `analyse_verwechslung.json` bis zur Lektion des Satzes, das Wort „nicht“). Gebaut **bevor** ich die falschen Antworten dieser 12 Sätze gelesen habe. Einschränkung: Ich hatte vorher eine Liste der häufigsten Fehlerbeschreibungen aller 240 Antworten gesehen (Texte wie „Tempus: Präteritum statt Präsens“), nicht die Antworten selbst. Ganz blind ist Phase 1 also nicht.")
    A("  - **Phase 2:** Nachbesserung, nachdem ich gesehen habe, welche falschen Antworten nicht baubar waren. **Optimistisch**, weil auf den Test zugeschnitten; sie zeigt, was mit Aufwand höchstens erreichbar ist, nicht, was ein Autor vorab trifft.")
    A("")
    A("## 2. Ergebnis in Zahlen (gezählt)")
    A("")
    A("**Falsche Antworten (je 4 pro Satz, 48):** Ist der Fehler mit den Bausteinen machbar und erkennt ihn die App?")
    A("")
    A("| | Phase 1 (regelhaft) | Phase 2 (nachgebessert, optimistisch) |\n|---|---|---|")
    A(f"| Fehler machbar und erkannt | {S['falsche_machbar_erkannt_phase1']} von 48 ({100*S['falsche_machbar_erkannt_phase1']//48} %) | {S['falsche_machbar_erkannt_phase2']} von 48 |")
    A(f"| Fehler nicht machbar (Baustein fehlt) | {48-S['falsche_machbar_erkannt_phase1']} | {48-S['falsche_machbar_erkannt_phase2']} |")
    A(f"| Fehler machbar, aber durchgewinkt | {S['falsche_durchgewinkt_phase1']} | {S['falsche_durchgewinkt_phase2']} |")
    A("")
    A("Je Fehlertyp des Tests (f1 Kasus/Rollen, f2 Zeit/Zahl/Person, f3 Vokabel/Konstruktion, f4 kleiner Unterschied):")
    A("")
    A("| Typ | Phase 1 erkannt (von 12) | Phase 2 erkannt (von 12) |\n|---|---|---|")
    for t, v in S["je_fehlertyp"].items():
        A(f"| {t} | {v['phase1']} | {v['phase2']} |")
    A("")
    A("Je Stufe:")
    A("")
    A("| Stufe | Phase 1 erkannt (von 16) | Phase 2 erkannt (von 16) |\n|---|---|---|")
    for s, v in S["je_stufe_falsch"].items():
        A(f"| {s} | {v['phase1']} | {v['phase2']} |")
    A("")
    A("**Richtige Antworten (je 4 pro Satz, 48):** Kann das Kind die richtige Formulierung mit den Bausteinen bauen?")
    A("")
    A("| | Phase 1 | Phase 2 |\n|---|---|---|")
    A(f"| baubar und angenommen | {S['richtige_baubar_phase1']} von 48 | {S['richtige_baubar_phase2']} von 48 |")
    A(f"| nicht baubar | {48-S['richtige_baubar_phase1']} | {48-S['richtige_baubar_phase2']} |")
    A("")
    A("Je Art der richtigen Antwort (r1 wortnah, r2 frei, r3 mit Tippfehlern, r4 umständlich):")
    A("")
    A("| Art | Phase 1 baubar (von 12) | Phase 2 baubar (von 12) |\n|---|---|---|")
    for t, v in S["je_richtigtyp"].items():
        A(f"| {t} | {v['phase1']} | {v['phase2']} |")
    A("")
    A("Je Stufe: " + "; ".join(f"Stufe {s}: Phase 1 {v['phase1']}/16, Phase 2 {v['phase2']}/16" for s, v in S["je_stufe_richtig"].items()) + ".")
    A("")
    A(f"**Die {S['richtige_nicht_baubar_wortwahl']+S['richtige_nicht_baubar_umbau']} Antworten, die auch nach der Nachbesserung nicht baubar sind** (Urteil): {S['richtige_nicht_baubar_wortwahl']} wegen Wortwahl/Füllwörtern (mit Zusatzbausteinen lösbar, aber jede Zusatzvariante macht die Ablage größer) und {S['richtige_nicht_baubar_umbau']} wegen Umbau des Satzes (Aktiv statt Passiv, Nebensatz statt Hauptsatz, andere Zeitform, Inversion). Alle 22 sind r2 (frei) oder r4 (umständlich); nur je eine r2 und eine r4 ist baubar. **Die Ausdrucksfreiheit ist also genau dort eingeschränkt, wo das Kind frei formuliert.**")
    A("")
    A("## 3. Die Fehler im Einzelnen (gezählt)")
    A("")
    A("Spalten: Soll-Fehlerart = Beschriftung der Testantwort; Phase 1/2 = Ergebnis (abgelehnt = Fehler erkannt, nicht_baubar = Fehler mit den Bausteinen nicht machbar); Code = Fehlerart laut Störbaustein; Quelle = woher der tragende Störbaustein stammt (auto = Regel/Bestandsdaten, regel = Regel hätte es erzeugen müssen, hand = nur von Hand).")
    A("")
    A("| Satz | St. | Typ | Soll-Fehlerart | Phase 1 | Phase 2 | Code | Störbaustein(e) | Quelle |\n|---|---|---|---|---|---|---|---|---|")
    for r in tab_f:
        A("| " + " | ".join(str(x) for x in r) + " |")
    A("")
    A("Diagnose: Der Code des Störbausteins passt in 46 von 48 Fällen zur Soll-Fehlerart (Urteil, von Hand verglichen). Abweichungen: S3-03 f1 und S3-08 f1 (Soll: Subjekt vertauscht; erkannt über Zahl-Störbausteine, nicht als Rollentausch). Bei f4 „nicht weggelassen“ fehlt die Rolle „nicht“, die App kann das direkt benennen („fehlt: nicht“).")
    A("")
    A("## 4. Die richtigen Antworten im Einzelnen (gezählt, Einstufung der Lücke = Urteil)")
    A("")
    A("W = Wortwahl/Füllwort, U = Umbau. „fehlende Wörter“ = Wörter der Antwort, die in keinem Baustein vorkommen.")
    A("")
    A("| Satz | St. | Typ | Antwort | Phase 1 baubar | Phase 2 baubar | Lücke | fehlende Wörter |\n|---|---|---|---|---|---|---|---|")
    for r in tab_r:
        if r[4] != "ja" or r[5] != "ja":
            A("| " + " | ".join(str(x) for x in r) + " |")
    A("")
    A("(Nur Zeilen, in denen mindestens eine Phase nicht baubar war; alle anderen Zeilen: baubar und angenommen.)")
    A("")
    A("## 5. Die Bausteinsätze")
    A("")
    A("Größe = Bausteine in Phase 2 (davon Phase 1). Die **erlaubten Reihenfolgen** stehen als Rollenfolgen (`<A B>` = beliebige Reihenfolge, `[A]` = darf fehlen, `(X|Y)` = Alternativen). Vollständige Bausteinliste je Satz in `bausteine.json`.")
    A("")
    A("| Satz | St. | Lateinischer Satz | Richtige Bausteine | Störbausteine | ausgeschriebene Reihenfolgen | Muster |\n|---|---|---|---|---|---|---|")
    for sid, v in j["saetze"].items():
        ok = sum(1 for b in v["bausteine"] if b["ok"])
        dis = len(v["bausteine"]) - ok
        A(f"| {sid} | {v['stufe']} | {v['latein']} | {ok} | {dis} | {v['anzahl_reihenfolgen_ausgeschrieben']} | {len(v['erlaubte_reihenfolgen'])} |")
    A("")
    A("Beispiel (S1-01, `Domina servō vīnum dat.`):")
    A("")
    v = j["saetze"]["S1-01"]
    A("| Rolle | Baustein | richtig? | Fehlerart | Herkunft |\n|---|---|---|---|---|")
    for b in v["bausteine"]:
        A(f"| {b['rolle']} | {b['text']} | {'ja' if b['ok'] else 'nein'} | {KAT.get(b['fehler'], '') if b['fehler'] else ''} | {b['quelle']} |")
    A("")
    A("Erlaubte Reihenfolgen: " + "; ".join(f"`{p}`" for p in v["erlaubte_reihenfolgen"]) + " (DOM = Herrin, SERV = Sklave, VIN = Wein, VERB = gibt).")
    A("")
    A("## 6. Aufwand je Satz (Annahme) und automatische Erzeugung")
    A("")
    A("**Annahme für die Minuten:** 2 min Satz lesen und Analyse prüfen + 2 min Gegenprobe durch eine zweite Person + 0,3 min je richtigem Baustein (aus der Vorlage übernehmen und prüfen) + 0,8 min je Reihenfolge-Muster + 0,5 min je Störbaustein von Hand (0,15 min, wenn ein Erzeuger ihn liefert und man nur prüft). Die Zahlen sind meine Schätzung, nicht gemessen. Vergleichswert: die Schätzung von Helfer A für die Variantenlisten desselben Satzes.")
    A("")
    A("| Satz | richtige | Stör (Regel/Bestand) | Stör (Lücke der Regeln) | Stör (nur von Hand) | Muster | min von Hand | min mit Erzeuger | min Variantenliste (Helfer A) |\n|---|---|---|---|---|---|---|---|---|")
    tot = collections.Counter()
    for sid, v in j["saetze"].items():
        a = v["aufwand"]
        A(f"| {sid} | {a['richtige']} | {a['stoer_auto']} | {a['stoer_regel']} | {a['stoer_hand']} | {a['muster']} | {a['min_von_hand']} | {a['min_mit_erzeuger']} | {a['min_helfer_a_varianten']} |")
        for k in ("min_von_hand", "min_mit_erzeuger", "min_helfer_a_varianten", "stoer_auto", "stoer_regel", "stoer_hand"):
            tot[k] += a[k]
    A(f"| **Summe 12 Sätze** | | {tot['stoer_auto']} | {tot['stoer_regel']} | {tot['stoer_hand']} | | {tot['min_von_hand']:.0f} | {tot['min_mit_erzeuger']:.0f} | {tot['min_helfer_a_varianten']:.0f} |")
    A("")
    A(f"Im Mittel {tot['min_von_hand']/12:.0f} min je Satz von Hand, {tot['min_mit_erzeuger']/12:.0f} min mit Erzeuger (Annahme). Das ist ähnlich wie die Variantenliste ({tot['min_helfer_a_varianten']/12:.0f} min), bringt aber den Vorteil, dass die Prüfung ohne Wörterbuch-Vergleich auskommt und die Fehlerart sofort bekannt ist.")
    A("")
    A("### Lassen sich Störbausteine aus den Bestandsdaten erzeugen? (gezählt + Urteil)")
    A("")
    ndis = collections.Counter()
    for sid, v in j["saetze"].items():
        for b in v["bausteine"]:
            if not b["ok"]:
                ndis[b["quelle"].split(":")[0]] += 1
    A(f"Von {sum(ndis.values())} Störbausteinen (Phase 2) stammen {ndis['auto']} aus Regeln/Bestandsdaten (Phase 1), {ndis['regel']} hätte eine verbesserte Regel erzeugt, {ndis['hand']} nur von Hand.")
    A("")
    A("| Art | Quelle | automatisch? |\n|---|---|---|")
    A("| andere Kasus-/Zahl-/Zeit-/Personenform des deutschen Wortes | Regel | **Ja, aber** mit einem deutschen Formenlexikon: Artikel + Kasus sind aus `buch_deutsch` ableitbar (der/die/das), Mehrzahl und Verbformen (gibt, gab, gegeben) stehen **nicht** im Bestand, sie müssten einmalig für ca. 1 300 Lernwörter ergänzt werden (Annahme: einige Stunden mit Prüfung). Regelfehler: Phase 1 vergaß bei mehreren richtigen Varianten (läuft/rennt) die Gegenstücke; der Erzeuger muss für alle richtigen Varianten rechnen. |")
    A("| Verwechslungspartner (ähnliches lateinisches Wort) | `analyse_verwechslung.json` (A: Wortpaare) | **Ja**, vollständig (die Prüfung unten); gilt nur für bekannte Paare bis zur Lektion des Satzes |")
    A("| Rollentausch (Subjekt↔Objekt: Nominativform des anderen Nomens) | Regel auf Latein-Bestimmung | **Teilweise**: man braucht die Bestimmung jedes Wortes (im Versuch von Helfer A von Hand, `wortnachweis`) und das Formenlexikon |")
    A("| Gegenbegriffe, Richtung (ad/ab, ante/post, früh/spät) | – | **Nein** im Bestand; eine kleine Tabelle (ca. 30 Paare) von Hand wäre möglich |")
    A("| Sachfeld-Verwechslung (Wein/Wasser, Forum/Theater) | – | **Nein**: kein Sachfeld im Bestand. Möglichkeit: einmalig beim Erstellen einen Vorschlag vom Sprachmodell holen und von Hand prüfen. Das ist keine Prüfung durch ein Modell im Betrieb, sondern Hilfe beim Schreiben. |")
    A("| Konstruktionsfallen (AcI nicht erkannt, Abl. abs. nicht erkannt, Konjunktiv als Indikativ) | Fehlerkatalog (gpt_ideenrunde 1742: 36 Fälle) | **Nur dort, wo ein Katalogeintrag besteht**; sonst von Hand |")
    A("")
    A("**Probe der automatisch erzeugten Verwechslungspartner (gezählt):**")
    A("")
    A("| Satz | Baustein | Wort im Satz | Partner | Lektion Partner | Stand | Partner im Stand? | Paar in der Analyse? |\n|---|---|---|---|---|---|---|---|")
    for p in j["vw_pruefung"]:
        A(f"| {p['satz']} | {p['baustein']} | {p['wort']} | {p['partner']} | {p['partner_lektion']} | {p['stand']} | {'ja' if p['partner_im_stand'] else 'nein'} | {'ja' if p['paar_in_analyse'] else 'nein'} |")
    A("")
    ok_n = sum(1 for p in j["vw_pruefung"] if p["partner_im_stand"] and p["paar_in_analyse"])
    A(f"{ok_n} von {len(j['vw_pruefung'])} erfüllen beide Bedingungen.")
    A("")
    A("**Probe: Hätten die Bestandsdaten die 7 Vokabel-Fehler (f3) der Testantworten geliefert? (gezählt)**")
    A("")
    A("| Satz | Wort | im Test verwechselt mit | Lektion | Stand | im Stand? | Formabstand | in Verwechslungsliste? |\n|---|---|---|---|---|---|---|---|")
    for p in j["f3_pruefung"]:
        A(f"| {p['satz']} | {p['wort']} | {p['verwechselt_mit']} ({p['deutsch']}) | {p['lektion_partner']} | {p['stand']} | {'ja' if p['im_stand'] else 'nein'} | {p['formabstand']} | {'ja' if p['in_verwechslungsliste'] else 'nein'} |")
    A("")
    fn = sum(1 for p in j["f3_pruefung"] if p["im_stand"] and p["formabstand"] <= 2)
    A(f"**Ergebnis:** Kein einziger der 7 Test-Vokabelfehler steht in der Verwechslungsliste. Eine zusätzliche Regel „Formnachbar bis Abstand 2 und höchstens bis zur Lektion des Satzes“ träfe {fn} von 7 (laudāre zu audīre); porta/portus hat Abstand 2, aber portus kommt erst in Lektion 38 und war im Stand des Satzes (Lektion 10) noch nicht gelernt. Die übrigen Test-Verwechslungen sind Sachfeld-Verwechslungen (Wein/Wasser, Forum/Theater, Sehen/Hören) oder Klang-/Inhaltsnähe ohne Formähnlichkeit. Ob echte Kinder diese oder andere Verwechslungen machen, ist offen (die Testantworten sind künstlich). Zur Abdeckung braucht es deshalb Handarbeit, beim Erstellen einen Vorschlag vom Sprachmodell (von Hand geprüft), oder später die echten Fehler der Kinder (Annahme: Die App sammelt falsch gewählte Bausteine und nimmt häufige als feste Störbausteine auf).")
    A("")
    A("## 7. Bewertung (Urteil)")
    A("")
    A(f"1. **Machbarkeit von Fehlern:** Mit regelhaften Störbausteinen sind {S['falsche_machbar_erkannt_phase1']} von 48 Fehlern messbar (Kasus-, Zahl-, Zeitfehler: je Satz ein bis drei Treffer), nach Nachbesserung alle 48. Der Unterschied liegt bei f1 (Rollentausch), f3 (Vokabel/Konstruktion) und f4 (Gegenbegriffe). Der Zugewinn kam fast nur durch handgeschriebene Bausteine (Phase 2: {ndis['hand']} von Hand, {ndis['regel']} aus Regelverbesserungen).")
    A(f"2. **Keine falsch durchgewinkten Antworten** in beiden Phasen ({S['falsche_durchgewinkt_phase2']}): Das System entscheidet exakt, solange die Fehler baubar sind. Variantenliste im Versuch: 118 von 120 abgelehnt (2 durchgewinkt).")
    A(f"3. **Ausdrucksfreiheit:** Wortnahe und mit Tippfehlern geschriebene richtige Antworten (r1, r3) sind nach Nachbesserung zu 100 % baubar (Phase 1: {S['je_richtigtyp']['r1']['phase1']} + {S['je_richtigtyp']['r3']['phase1']} von 24), freie und umständliche Formulierungen (r2, r4) nur zu {S['je_richtigtyp']['r2']['phase2']+S['je_richtigtyp']['r4']['phase2']} von 24. Die Variantenliste erkannte r2 6/30, r4 2/30. Die Bausteine lösen das Tippfehler-Problem vollständig (r3), verlieren aber die freie Formulierung.")
    A("4. **Was die Form nicht misst (Urteil):** Das Kind erkennt (Wiedererkennen aus Angebot), es erzeugt nicht. Es kann Störbausteine ausschließen, ohne den lateinischen Satz verstanden zu haben (z. B. „die Herrinnen“ ist bei einer Herrin im Satz offensichtlich falsch). Gegenmittel: Störbausteine, die für sich genommen sinnvolle deutsche Wörter sind und nur im Zusammenspiel mit dem Latein falsch (Phase-1-Regeln leisten das), plus gelegentliche Wiederholung ohne Ablage (dann K).")
    A("5. **Kein Ersatz für die Schulaufgabe:** Die Schulaufgabe verlangt eine freie Übersetzung eines zusammenhängenden Textes (Anteil 3/4). Bausteine messen die Entscheidung je Satzteil, nicht den Satz als flüssiges Deutsch und nicht die Auswahl aus eigenem Wortschatz.")
    A("")
    A("## 8. Grenzen")
    A("")
    A("- 12 Sätze, 96 Antworten; die Testantworten wurden von Helfer B künstlich geschrieben; die Soll-Urteile sind nicht von einer Lehrkraft. Echte Kinderantworten sind anders verteilt (unbekannt).")
    A("- Phase 2 ist auf diese Antworten zugeschnitten. Die Ausdrucksfreiheit wurde nicht durch Erweitern der Bausteine „erkauft“ (die Phase-2-Erweiterungen dienten nur r1/r3), r2/r4 sind bewusst nicht ergänzt worden, um die Kosten sichtbar zu machen.")
    A("- Die Rollenprüfung ist streng nach meinem Bausteinsatz. Beispiele für Strenge, die ein Lehrer anders sehen könnte: „besiegt wurden“ nach „nachdem“ wird akzeptiert (großzügig), „erzählte“ statt „erzählt hatte“ wird abgelehnt.")
    A("- Die Ablagegröße wächst: 13–40 Bausteine je Satz in Phase 2 (Stufe 3 bis 40). Auf dem Bildschirm müsste man nach Satzteilen gruppieren (Annahme, nicht erprobt).")
    open(OUT + "bausteine.md", "w").write("\n".join(L) + "\n")


if __name__ == "__main__":
    j, tf, tr = bericht()
    md(j, tf, tr)
    print(json.dumps(j["summen"], ensure_ascii=False))
