"""Erzeugt die Tabelle Punkte 1–17 (Datei pruefung-<thema>.md) aus den gebauten JSON-Dateien und den von Hand gesetzten Anmerkungen unten.
Der Haken je Punkt ist Ergebnis der Durchsicht jeder einzelnen Aufgabe (siehe Anmerkungen); automatisch gesetzt sind nur die Spalten 4 (keine benannte Darstellung ohne Bild), 10 (Auswahl: genau eine richtige, vier Optionen) und 17 (Schema)."""
import json
import sys
from pathlib import Path
HIER = Path(__file__).resolve().parent
thema, ueberschrift = sys.argv[1], sys.argv[2]
notes = json.loads((HIER / f"anmerkungen-{thema}.json").read_text(encoding="utf-8"))
d = json.loads((HIER.parent / f"{thema}.json").read_text(encoding="utf-8"))
z = [f"# Eigene Prüfung {thema} ({d['aufgaben'][0]['kennung']} bis {d['aufgaben'][-1]['kennung']}), Punkte 1–17 nach `inhalte/plan/aufgaben-vorgaben.md`", "",
     ueberschrift, "",
     "j = erfüllt, – = trifft nicht zu, n = siehe Anmerkung. Punkte: 1 Erklärung/Wortliste, 2 kein Widerspruch zur Lernkarte, 3 Variable zuerst, 4 Darstellung, 5 höchstens vier Angaben, 6 vorstellbar, 7 Zahlenbereich, 8 Modell vollständig, 9 Frage trifft, 10 Auswahl genau eine richtige, 11 keine Allgemeinsätze, 12 Fehlbilder, 13 Antwort nicht im Text, 14 Stufe, 15/16 Gleichartigkeit, 17 Schema.", "",
     "| Kennung | Lernziel / Pool / Stufe / Typ / Form | " + " | ".join(str(i) for i in range(1, 18)) + " | Anmerkung |", "|---|---|" + "---|" * 17 + "---|"]
for x in d["aufgaben"]:
    a = x["aufgabe"]; n = notes.get(x["kennung"], {})
    sp = []
    for i in range(1, 18):
        if str(i) in n.get("punkte", {}): sp.append(n["punkte"][str(i)]); continue
        if i in (3, 4) and n.get("variable", False) is False and n.get("darstellung", False) is False: sp.append("–")
        elif i == 10: sp.append("j (4 Optionen, 1 richtige)" if a["y"] == "auswahl" else "–")
        elif i == 17: sp.append("j (nein)" if x.get("schema") != "ja" else "ja, 1 je Lernziel")
        elif i == 7: sp.append("j" if n.get("zahlenbereich", True) else "–")
        else: sp.append("j")
    z.append(f"| {x['kennung']} | {x['lernkarte']} / {x['pool']} / {x['stufe']} / {x['typ']} / {x['form'] or '–'} | " + " | ".join(sp) + f" | {n.get('text', '')} |")
z += ["", n_ if (n_ := notes.get("_schluss")) else ""]
(HIER.parent / f"pruefung-{thema}.md").write_text("\n".join(z) + "\n", encoding="utf-8")
