#!/usr/bin/env python3
"""R3: Fachwoerter in Aufgaben muessen erklaert sein, bevor das Kind sie trifft.

Lauf: python3 -I inhalte/mathe-profi/fachbegriffe-rollen/pruefen.py
Liest nur inhalte/themen/*.json (kein Netz, keine Datenbank).

Zwei Stufen, weil nicht jeder Treffer gleich schwer ist:
  A  Das Wort ist im GANZEN Bestand nirgends erklaert, oder nur in einem Thema, das spaeter
     oder gar nicht einsortiert ist. Dann kann das Kind es nicht nachschlagen -> echter Mangel.
  B  Das Wort ist erklaert, aber in einem anderen Thema. Nur ein Hinweis: eine Wiederholung in
     der eigenen Wortliste waere besser, ist aber keine Luecke.

"Erklaert" heisst: das Wort steht in woerter, regel, einstieg, schritte oder fehler einer Etappe.
Klassenmarke eines Themas: klasse.gym_by, sonst klasse.rs_by. Ist eine der beiden Marken unbekannt,
wird nicht gemeldet (keine Behauptung ohne Beleg).
"""
import json, glob, os, re, sys

WOERTER = ["Summand", "Summe", "Minuend", "Subtrahend", "Differenz", "Faktor", "Produkt",
           "Dividend", "Divisor", "Quotient", "Potenz", "Potenzwert", "Basis", "Exponent",
           "Radikand", "Wurzelexponent", "Wurzelwert", "Term", "Termart", "Termwert",
           "Variable", "Koeffizient", "Gegenzahl", "Kehrwert"]
MUSTER = {w: re.compile(r"(?<![A-Za-zÄÖÜäöüß])" + w + r"(?:en|e|n|s)?(?![A-Za-zÄÖÜäöüß])") for w in WOERTER}
WURZEL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "themen")


def etappen_text(e):
    t = [e.get("regel", "") or "", str(e.get("einstieg", "") or ""), str(e.get("fehler", "") or "")]
    for s in e.get("schritte", []) or []:
        t.append(s if isinstance(s, str) else str(s.get("text", "")))
    return " ".join(t)


def erklaert_in(e):
    aus = {w[0] for w in (e.get("woerter") or []) if w}
    t = etappen_text(e)
    return aus | {w for w, m in MUSTER.items() if m.search(t)}


def aufgabe_text(a):
    return " ".join([json.dumps(a.get("f", {}), ensure_ascii=False), json.dumps(a.get("a", []), ensure_ascii=False),
                     json.dumps(a.get("o", {}), ensure_ascii=False), str(a.get("h", "") or ""), str(a.get("w", "") or "")])


def main():
    dateien = sorted(glob.glob(os.path.join(WURZEL, "*.json")))
    if not dateien:
        print("keine Themen-Dateien gefunden:", WURZEL); return 2
    themen = {}
    for f in dateien:
        d = json.load(open(f, encoding="utf-8"))
        sch = d.get("thema_schluessel") or os.path.basename(f)[:-5]
        kl = d.get("klasse") or {}
        et = d.get("inhalt", {}).get("etappen", []) or []
        themen[sch] = {"stufe": kl.get("gym_by") if kl.get("gym_by") is not None else kl.get("rs_by"),
                       "reihe": [e.get("lernziel") for e in et],
                       "erklaert": {e.get("lernziel"): erklaert_in(e) for e in et},
                       "aufgaben": d.get("aufgaben", []) or []}
    # Wo ist ein Wort ueberhaupt erklaert?
    quelle = {w: [] for w in WOERTER}
    for sch, T in themen.items():
        for lz, s in T["erklaert"].items():
            for w in s:
                if w in quelle:
                    quelle[w].append((sch, lz, T["stufe"]))
    A, B, aufgaben_A, aufgaben_B, gezaehlt = {}, {}, 0, 0, 0
    for sch, T in themen.items():
        stufe = T["stufe"]
        bis = {}
        for a in T["aufgaben"]:
            lz = a.get("l")
            if lz not in T["erklaert"]:
                continue
            gezaehlt += 1
            if lz not in bis:
                s = set()
                for x in T["reihe"]:
                    s |= T["erklaert"].get(x, set())
                    if x == lz:
                        break
                bis[lz] = s
            txt = aufgabe_text(a)
            traf_a = traf_b = False
            for w, m in MUSTER.items():
                if not m.search(txt) or w in bis[lz]:
                    continue
                frueher = [q for q in quelle[w] if q[0] != sch and q[2] is not None and stufe is not None and q[2] <= stufe]
                k = (sch, lz, w)
                if frueher:
                    B.setdefault(k, (frueher[0][0], frueher[0][1])); traf_b = True
                elif stufe is None or not quelle[w]:
                    if not quelle[w]:
                        A.setdefault(k, "nirgends erklaert"); traf_a = True
                else:
                    A.setdefault(k, "nur spaeter/anders einsortiert: " + ", ".join(f"{q[0]}/{q[1]} (Kl. {q[2]})" for q in quelle[w][:2])); traf_a = True
            aufgaben_A += traf_a
            aufgaben_B += traf_b
    print(f"Themen {len(themen)} · Aufgaben geprueft {gezaehlt} · Woerterliste {len(WOERTER)}")
    print(f"A Mangel: {len(A)} Stellen in {aufgaben_A} Aufgaben · B Hinweis: {len(B)} Stellen in {aufgaben_B} Aufgaben")
    if A:
        print("\n-- A: Wort fuer das Kind nicht nachschlagbar")
        for (sch, lz, w), grund in sorted(A.items()):
            print(f"   {sch} / {lz}: '{w}' – {grund}")
    if B:
        print("\n-- B: anderswo erklaert (Wiederholung in der eigenen Wortliste waere besser)")
        for (sch, lz, w), (q1, q2) in sorted(B.items())[:12]:
            print(f"   {sch} / {lz}: '{w}' – steht in {q1}/{q2}")
        if len(B) > 12:
            print(f"   … und {len(B) - 12} weitere")
    return 1 if A else 0


if __name__ == "__main__":
    sys.exit(main())
