"""Erzeugt die Blindlösungs-Pakete (Punkt 20): je Thema eine Markdown-Datei mit Erklärung der Lernkarten (bis zum Lernziel der Aufgabe) und den Aufgaben
(Text, Optionen/Felder, Grafik als Text) – OHNE Lösung, Lösungsweg, Fehlbilder, Pool, Stufe, Typ. Aufruf: python3 -I blind_pakete.py [thema ...]
Antworten des Lesers: blind/antworten-<thema>.json, Auswertung: python3 -I blind_auswerten.py blind/antworten-<thema>.json"""
import json
import re
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
WURZEL = HIER.parents[3]
DATEN = HIER.parent
PLAN = json.loads((WURZEL / "inhalte/plan/rollend-einheiten.json").read_text(encoding="utf-8"))["einheiten"]
KOPF = """Hinweis: Die Bilder der Lernkarten sind hier als Text wiedergegeben (Tabellen, Äste, Linien); Zeichnungen ohne Text fehlen.
Du bist ein Kind der 5. Klasse und löst Aufgaben nur mit dem, was in den Lernkarten (Erklärungen) und im Aufgabentext steht.
Du hast keine anderen Hilfen. Für JEDE Aufgabe gib an:
1. deine Antwort. FORMAT: Auswahl: ein Buchstabe "A" bis "D". Zahl: eine JSON-Zahl mit Dezimalpunkt (zum Beispiel 4 oder 2.5), ohne Einheit. Felder (□): eine JSON-Liste von Zahlen in der Reihenfolge der Felder, zum Beispiel [3, 9],
2. "unbekannte_woerter": jedes Wort oder Zeichen, das du aus den Lernkarten nicht kennst oder nicht verstehst (Liste; wenn keins: ["keins"]),
3. "zweite_lesart": jede zweite mögliche Lesart des Textes oder der Optionen, bei der eine andere Antwort herauskäme (Text; wenn keine: "keine"),
4. "lesen": "einmal", wenn du die Aufgabe beim ersten Lesen verstanden hast, sonst "zweimal",
5. "unsicher": wenn du dir bei der Antwort unsicher bist: warum (sonst "").
Gib das Ergebnis als JSON-Objekt aus, ein Eintrag je Aufgabe: {"VT5-001": {"antwort": ..., "unbekannte_woerter": [...], "zweite_lesart": "...", "lesen": "einmal", "unsicher": ""}, ...}
"""


def klar(t):
    return re.sub(r"[⟦⟧]", "", str(t))


def baum(ae, tiefe=0):
    z = []
    for a in ae:
        z.append("  " * tiefe + "- " + str(a.get("text", "")) + (f" (p = {a['p']})" if a.get("p") else ""))
        z += baum(a.get("aeste", []), tiefe + 1)
    return z


def bildtext(b):
    """Text für ein Bild der Lernkarte oder eine Grafik der Aufgabe."""
    if not b: return ""
    t = []
    if b.get("zeilen"):
        t.append("Tabelle: " + "; ".join(" / ".join(map(str, z)) for z in ([b["kopf"]] if b.get("kopf") else []) + b["zeilen"]))
    elif b.get("kopf"):
        t.append("Tabelle (Kopfzeile): " + " / ".join(map(str, b["kopf"])))
    if b.get("aeste"):
        t.append("Baumdiagramm (Einrückung = Stufe):\n" + "\n".join(baum(b["aeste"])))
    if b.get("linien"):
        t.append("Linien: " + "; ".join(" – ".join(str(x) for x in l[:2]) + (f" ({l[2]})" if len(l) > 2 and l[2] else "") + (f" [{l[3]}]" if len(l) > 3 and l[3] else "") for l in b["linien"]))
    if b.get("kreise"): t.append("Kreis mit Mittelpunkt und Radius")
    if b.get("flaeche") and not b.get("linien"): t.append("Fläche mit den Ecken " + ", ".join(x.lstrip("_") for x in b["flaeche"]))
    if b.get("punkte") and b.get("typ") == "koordinaten": t.append("Punkte: " + ", ".join(f"({q['x']}|{q['y']})" for q in b["punkte"]))
    return " [" + " | ".join(t) + "]" if t else " [Bild ohne Text]"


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
            out.append(f"Schritt {i}: {klar(s['text'])}{bildtext(s.get('bild'))}")
        if e.get("fehler"): out.append(f"Typischer Fehler: {klar(e['fehler'])}")
    return "\n".join(out)


def main():
    nur = set(sys.argv[1:])
    (HIER / "blind").mkdir(exist_ok=True)
    for p in sorted(DATEN.glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        xs = [x for x in d.get("aufgaben", []) if isinstance(x, dict) and "aufgabe" in x]
        if not xs or (nur and xs[0]["thema"] not in nur): continue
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
                teile.append(f"\n## Aufgabe {x['kennung']}\n{f['text']}" + (("\n" + bildtext(f["grafik"]).strip()) if f.get("grafik") else ""))
                if a["y"] == "auswahl":
                    teile.append("\n".join(f"{'ABCD'[i]}) {o}" for i, o in enumerate(a["a"])))
                    teile.append("Antwort: ein Buchstabe")
                if a["y"] == "luecken":
                    teile.append(f"Felder zum Ausfüllen: {f['schablone']}  (Hinweis: {f.get('hinweis', '')})\nAntwort: Liste der Zahlen in der Reihenfolge der Felder")
                if a["y"] == "zahl":
                    teile.append("Antwort: eine Zahl" + (f" (Einheit {a['o']['einheit']}, die Einheit nicht mitschreiben)" if a["o"].get("einheit") else ""))
        (HIER / "blind" / f"paket-{s}.md").write_text("\n".join(teile) + "\n", encoding="utf-8")
        print("Paket", s, len(xs))


if __name__ == "__main__":
    main()
