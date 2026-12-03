"""Erzeugt die Blindlösungs-Pakete (Punkt 20): je Thema eine Markdown-Datei mit Erklärung der Lernkarten (bis zum Lernziel der Aufgabe) und den Aufgaben
(Text, Optionen/Schablone) – OHNE Lösung, Lösungsweg, Fehlbilder, Pool, Stufe, Typ. Aufruf: python3 -I blind_pakete.py
Auswertung: python3 -I blind_auswerten.py blind/antworten-<thema>.json"""
import json
import re
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
WURZEL = HIER.parents[3]
DATEN = HIER.parent
PLAN = json.loads((WURZEL / "inhalte/plan/rollend-einheiten.json").read_text(encoding="utf-8"))["einheiten"]
KOPF = """Hinweis: Die Bilder der Lernkarten (Zahlengeraden, Skizzen) sind in dieser Textfassung nicht abgedruckt; der Schritt-Text dazu steht da.
Du bist ein Kind der genannten Klassenstufe und löst Aufgaben nur mit dem, was in den Lernkarten (Erklärungen) und im Aufgabentext steht.
Du hast keine anderen Hilfen. Für JEDE Aufgabe gib an:
1. deine Antwort (Auswahl: der Buchstabe A–D; Zahl: die Zahl; Lücken: die Zahlen in der Reihenfolge der Felder □),
2. jedes Wort oder Zeichen, das du aus den Lernkarten nicht kennst oder nicht verstehst (oder „keins“),
3. jede zweite mögliche Lesart des Textes oder der Optionen, bei der eine andere Antwort herauskäme (oder „keine“),
4. ob du die Aufgabe beim ersten Lesen verstanden hast („einmal“) oder zweimal lesen musstest („zweimal“),
5. wenn du dir bei der Antwort unsicher bist: warum.
Format von "antwort" (bitte genau so): Auswahl = ein Buchstabe als Text, z. B. "C"; Zahl = eine Zahl; Lücken/Felder = eine Liste von Zahlen in der Reihenfolge der Felder, z. B. [2, -18] (keine Wörterbücher, kein Text).
Gib das Ergebnis als JSON aus: {"VT3-xxx": {"antwort": ..., "unbekannte_woerter": [...], "zweite_lesart": "...", "lesen": "einmal" oder "zweimal", "unsicher": "..."}, ...}
"""


def klar(t):
    return re.sub(r"[⟦⟧]", "", str(t))


def karten(basis, lzs):
    d = json.loads((WURZEL / f"inhalte/themen/{basis}.json").read_text(encoding="utf-8"))
    et = {e["lernziel"]: e for e in d["inhalt"]["etappen"]}
    out = [f"Ziel des Themas: {klar(d['inhalt']['ziel'])}", "Merke: " + " | ".join(klar(m) for m in d["inhalt"]["merke"])]
    for lz in lzs:
        e = et[lz]
        out.append(f"### Lernkarte „{klar(e['titel'])}“")
        out.append(f"Einstieg: {klar(e['einstieg'])}")
        out.append(f"Regel: {klar(e['regel'])}")
        out.append("Wörter: " + "; ".join(f"{w}: {klar(x)}" for w, x in e.get("woerter", [])))
        for i, s in enumerate(e["schritte"], 1):
            b = s.get("bild")
            zusatz = ""
            if b and b.get("zeilen"): zusatz = " [Tabelle: " + "; ".join(" / ".join(z) for z in ([b["kopf"]] if b.get("kopf") else []) + b["zeilen"]) + "]"
            elif b: zusatz = " [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]"
            out.append(f"Schritt {i}: {klar(s['text'])}{zusatz}")
        if e.get("fehler"): out.append(f"Typischer Fehler: {klar(e['fehler'])}")
    return "\n".join(out)


NAME = "2"


def main():
    global NAME
    nur = None
    alt = len(sys.argv) > 1 and sys.argv[1] in ("--alt", "--alt2")
    alt2 = len(sys.argv) > 1 and sys.argv[1] == "--alt2"   # --alt2 <Kennungsliste|alle>: nur geänderte alte Aufgaben -> paket-alt2-<thema>.md
    ALTN = sys.argv[3] if alt2 and len(sys.argv) > 3 else "2"   # Name des Pakets: paket-alt<ALTN>-<thema>.md
    sub = None if (not alt2 or sys.argv[2] == "alle") else {int(z) for z in sys.argv[2].split(",")}
    if len(sys.argv) > 1 and sys.argv[1] == "--nur":
        nur = {int(z) for z in sys.argv[2].split(",")}
        if len(sys.argv) > 3: NAME = sys.argv[3]
    (HIER / "blind").mkdir(exist_ok=True)
    for p in sorted(DATEN.glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        xs = [x for x in d.get("aufgaben", []) if isinstance(x, dict) and "aufgabe" in x and int(x["kennung"].split("-")[1]) >= 127 and (nur is None or int(x["kennung"].split("-")[1]) in nur)] if not alt else [x for x in d.get("aufgaben", []) if isinstance(x, dict) and "aufgabe" in x and int(x["kennung"].split("-")[1]) < 127 and (sub is None or int(x["kennung"].split("-")[1]) in sub)]
        if not xs: continue
        s = xs[0]["thema"]
        basis = re.sub(r"_teil\d+$", "", s)
        lzplan = PLAN[s]["lz"]
        teile = [f"# Blindlösung {s} (Klasse {d['klasse']})\n", KOPF]
        gesehen = []
        for lz in lzplan:
            gesehen.append(lz)
            ys = [x for x in xs if x["lernkarte"] == lz]
            if not ys: continue
            teile.append(f"\n## Lernkarten bis „{lz}“\n" + karten(basis, gesehen))
            for x in ys:
                a = x["aufgabe"]; f = a["f"]
                teile.append(f"\n## Aufgabe {x['kennung']}\n{f['text']}")
                g = f.get("grafik")
                if g and g.get("typ") == "tabelle":
                    teile.append("[Tabelle in der Aufgabe]\n" + "\n".join(" | ".join(z) for z in ([g["kopf"]] if g.get("kopf") else []) + g["zeilen"]))
                elif g and g.get("typ") == "koordinaten" and g.get("graphen"):
                    zl = [f"Koordinatensystem, x von {g['x'][0]} bis {g['x'][1]}, y von {g['y'][0]} bis {g['y'][1]}; gezeichnet sind:"]
                    for gr in g["graphen"]:
                        a0, a1 = gr.get("bereich", g["x"])
                        wert = (lambda x, gr=gr: gr["m"] * x + gr["t"]) if gr["art"] == "linear" else (lambda x, gr=gr: sum(c * x ** i for i, c in enumerate(gr["k"])))
                        pts = "; ".join(f"({x} | {wert(x):g})" for x in range(int(a0), int(a1) + 1))
                        zl.append(f"- Graph {gr.get('name', '')}, eine zusammenhängende Linie von x = {a0} bis x = {a1}; sie geht durch " + pts + " (die Gitterlinien liegen bei ganzen Zahlen)")
                    teile.append("[Bild in der Aufgabe, hier als Text beschrieben]\n" + "\n".join(zl))
                elif g:
                    teile.append("[Bild in der Aufgabe (Angaben zur Zeichnung)]\n" + json.dumps(g, ensure_ascii=False))
                if a["y"] == "auswahl":
                    teile.append("\n".join(f"{'ABCD'[i]}) {o}" for i, o in enumerate(a["a"])))
                if a["y"] == "luecken":
                    teile.append(f"Felder zum Ausfüllen: {f['schablone']}  (Hinweis: {f.get('hinweis', '')})")
                if a["y"] == "zahl":
                    teile.append("Antwort: eine Zahl" + (f" (Einheit {a['o']['einheit']})" if a["o"].get("einheit") else ""))
        (HIER / "blind" / ((f"paket-alt{ALTN}-{s}.md" if alt2 else f"paket-alt-{s}.md") if alt else f"paket{NAME if nur else ''}-{s}.md")).write_text("\n".join(teile) + "\n", encoding="utf-8")
        print("Paket", s, len(xs))


if __name__ == "__main__":
    main()
