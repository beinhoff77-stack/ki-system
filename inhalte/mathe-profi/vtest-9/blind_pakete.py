"""Erzeugt die Blindlösungs-Pakete (Punkt 20): blind/paket-<thema>.md mit den Lernkarten (je Lernziel zuerst die Karte, danach die Aufgaben dazu) und den Aufgaben
(Text, Optionen/Schablone) – OHNE Lösung, Lösungsweg, Fehlbilder, Pool, Stufe, Typ. Aufruf: python3 -I blind_pakete.py [thema]
Antwortformat je Aufgabe steht im Paket; Auswertung: python3 -I blind_auswerten.py blind/antworten-<thema>.json"""
import json
import re
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
WURZEL = HIER.parents[2]
PLAN = json.loads((WURZEL / "inhalte/plan/rollend-einheiten.json").read_text(encoding="utf-8"))["einheiten"]
KOPF = """Du bist ein Kind der genannten Klassenstufe und löst Aufgaben nur mit dem, was in den Lernkarten (Erklärungen) und im Aufgabentext steht. Du hast keine anderen Hilfen.
Die Lernkarten stehen in der Reihenfolge, in der das Kind sie lernt. Zu jeder Aufgabe darfst du nur die Karten benutzen, die VOR ihr im Paket stehen (Bilder der Karten sind hier nicht abgedruckt, ihr Schritt-Text steht da).
Für JEDE Aufgabe gib an:
1. antwort (Format siehe „Antwortformat“ unter der Aufgabe),
2. unbekannte_woerter: jedes Wort oder Zeichen, das du aus den Lernkarten nicht kennst oder nicht verstehst (leere Liste, wenn keins),
3. zweite_lesart: jede zweite mögliche Lesart des Textes oder der Optionen, bei der eine andere Antwort herauskäme (leerer Text, wenn keine),
4. lesen: „einmal“, wenn du die Aufgabe beim ersten Lesen verstanden hast, „zweimal“, wenn du sie zweimal lesen musstest,
5. unsicher: warum du dir bei der Antwort unsicher bist (leerer Text, wenn sicher).
Ausgabe: genau EIN JSON-Objekt, Schlüssel = Kennung, z. B.
{"VT9-001": {"antwort": "B", "unbekannte_woerter": [], "zweite_lesart": "", "lesen": "einmal", "unsicher": ""},
 "VT9-002": {"antwort": 7.5, ...}, "VT9-003": {"antwort": [3, -4], ...}}
Antwortformate: Auswahl = ein Buchstabe A, B, C oder D. Zahl = eine Zahl (Dezimalkomma oder -punkt, nur die Zahl, ohne Einheit). Lücken = JSON-Liste mit je einer Zahl pro Feld □, in der Reihenfolge von links nach rechts und von oben nach unten (auch Negatives, z. B. [2, -4]).
"""


def klar(t):
    return re.sub(r"[⟦⟧]", "", str(t))


def karte(e, nr):
    out = [f"\n### Lernkarte {nr}: „{klar(e['titel'])}“", f"Einstieg: {klar(e['einstieg'])}", f"Regel: {klar(e['regel'])}",
           "Wörter: " + "; ".join(f"{w}: {klar(x)}" for w, x in e.get("woerter", []))]
    for i, s in enumerate(e["schritte"], 1):
        b = s.get("bild"); z = ""
        if b and b.get("zeilen"): z = " [Tabelle: " + "; ".join(" / ".join(r) for r in ([b["kopf"]] if b.get("kopf") else []) + b["zeilen"]) + "]"
        elif b: z = " [Bild, hier nur als Text wiedergegeben]"
        out.append(f"Schritt {i}: {klar(s['text'])}{z}")
    if e.get("fehler"): out.append(f"Typischer Fehler: {klar(e['fehler'])}")
    return "\n".join(out)


def beschreibe(g):
    """Text-Fassung einer beiliegenden Grafik (der Blindleser sieht kein Bild)."""
    from fractions import Fraction as Fr
    if g.get("typ") == "tabelle":
        if (g.get("kopf") or [""])[0] == "Zeile":
            return "[Tabelle unter dem Text, " + " | ".join(g.get("kopf") or []) + "]\n" + "\n".join(f"Zeile {r[0]}: " + " ".join(r[1:]) for r in g["zeilen"])
        return "[Tabelle unter dem Text]\n" + " | ".join(g.get("kopf") or []) + "\n" + "\n".join(" | ".join(r) for r in g["zeilen"])
    if g.get("typ") == "figur":
        t = "[Bild: Figur."
        for k in g.get("kreise", []): t += f" Kreis um {k['m']} mit Radius {k['r']}."
        for l in g.get("linien", []): t += f" Strecke {l[0]}-{l[1]}" + (f" mit Beschriftung „{l[2]}“" if len(l) > 2 and l[2] else "") + "."
        return t + " Im echten Bild ist das eine Zeichnung.]"
    t = f"[Bild: Koordinatensystem, x von {g['x'][0]} bis {g['x'][1]}, y von {g['y'][0]} bis {g['y'][1]}."
    for gr in g.get("graphen", []):
        nm = f" „{gr['name']}“" if gr.get("name") else ""
        if gr.get("art") == "hyperbel":
            a, b, c = Fr(gr["a"]), Fr(gr["b"]), Fr(gr["c"])
            pts = [(x, a / (x + b) + c) for x in range(g["x"][0], g["x"][1] + 1) if x + b != 0 and (a / (x + b) + c).denominator == 1 and g["y"][0] <= a / (x + b) + c <= g["y"][1]]
            t += f" Gezeichnet ist eine Hyperbel{nm}. Gitterpunkte, die im Bild liegen: " + ", ".join(f"({x} | {int(y)})" for x, y in pts) + "."
            continue
        m, c = Fr(gr["m"]).limit_denominator(100), Fr(gr["t"]).limit_denominator(100)
        gp = [(x, m * x + c) for x in range(g["x"][0], g["x"][1] + 1) if (m * x + c).denominator == 1 and g["y"][0] <= m * x + c <= g["y"][1]]
        t += f" Gezeichnet ist eine Gerade{nm}. Gitterpunkte der Geraden, die im Bild liegen: " + ", ".join(f"({x} | {int(y)})" for x, y in gp) + "."
    if g.get("senkrecht"): t += " Gestrichelt senkrecht bei x = " + ", ".join(str(v) for v in g["senkrecht"]) + "."
    if g.get("waagrecht"): t += " Gestrichelt waagrecht bei y = " + ", ".join(str(v) for v in g["waagrecht"]) + "."
    if g.get("punkte"): t += " Markiert sind: " + ", ".join(f"({p['x']} | {p['y']})" for p in g["punkte"]) + "."
    if g.get("strecken"): t += " Gestrichelt: das Steigungsdreieck (" + "; ".join(f"von ({a} | {b}) nach ({c} | {d})" for a, b, c, d, _ in g["strecken"]) + ")."
    return t + " Im echten Bild ist das eine Zeichnung.]"


def main():
    args = sys.argv[1:]
    nurk = set(args[args.index("--nur") + 1].split(",")) if "--nur" in args else None
    NAME = args[args.index("--name") + 1] if "--name" in args else "2"
    nur = {a for i, a in enumerate(args) if not a.startswith("--") and (i == 0 or args[i - 1] not in ("--nur", "--name"))}
    (HIER / "blind").mkdir(exist_ok=True)
    for p in sorted(HIER.glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        if not isinstance(d, dict) or "aufgaben" not in d or (nur and d["titel"] not in nur): continue
        s = d["titel"]; basis = re.sub(r"_teil\d+$", "", s)
        th = json.loads((WURZEL / f"inhalte/themen/{basis}.json").read_text(encoding="utf-8"))
        et = {e["lernziel"]: e for e in th["inhalt"]["etappen"]}
        teile = [f"# Blindlösung {s} (Klasse {d['klasse']})\n", KOPF, f"Ziel des Themas: {klar(th['inhalt']['ziel'])}",
                 "Merke: " + " | ".join(klar(m) for m in th["inhalt"]["merke"])]
        for nr, lz in enumerate([e["lernziel"] for e in th["inhalt"]["etappen"]], 1):
            teile.append(karte(et[lz], nr))
            for x in [x for x in d["aufgaben"] if x["lernkarte"] == lz and (nurk is None or x["kennung"] in nurk)]:
                a = x["aufgabe"]; f = a["f"]
                teile.append(f"\n## Aufgabe {x['kennung']}\n{f['text']}")
                if f.get("grafik"): teile.append(beschreibe(f["grafik"]))
                if a["y"] == "auswahl":
                    teile.append("\n".join(f"{'ABCD'[i]}) {o}" for i, o in enumerate(a["a"])))
                    teile.append("Antwortformat: ein Buchstabe A–D")
                elif a["y"] == "luecken":
                    n = f["schablone"].count("□")
                    teile.append(f"Felder zum Ausfüllen: {f['schablone']}  (Hinweis: {f.get('hinweis', '')})")
                    teile.append(f"Antwortformat: JSON-Liste mit genau {n} Zahlen, in der Reihenfolge der Felder □")
                else:
                    teile.append("Antwortformat: eine Zahl" + (f" (Einheit {a['o']['einheit']})" if a["o"].get("einheit") else ""))
        (HIER / "blind" / f"paket{NAME if nurk else ''}-{s}.md").write_text("\n".join(teile) + "\n", encoding="utf-8")
        print("Paket", s, len(d["aufgaben"]))


if __name__ == "__main__":
    main()
