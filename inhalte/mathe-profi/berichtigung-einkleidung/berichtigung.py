"""Berichtigung: Sachaufgaben, in denen eine Rate als Term in x steht, ohne dass x eingeführt ist.

Anlass: Die Aufgabe „Ein Drucker druckt 60/x Seiten pro Sekunde …" (terme.bruchterme/multiplizieren),
vom Nutzer in der laufenden App gefunden.

Aufruf: python3 -I inhalte/mathe-profi/berichtigung-einkleidung/berichtigung.py
Rechnet jede Lösung nach, prüft alten und neuen Text gegen den Bestand und schreibt berichtigung.json.
Nur Inhalte. Nichts eingespielt.
"""
import json
import os
import re
import sys
from fractions import Fraction as F

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.abspath(os.path.join(HIER, "..", "..", ".."))
THEMEN = os.path.join(WURZEL, "inhalte", "themen")
fehler = []

# Die Variable muss im neuen Text eingeführt sein: „für 90 km genau x Minuten", „bei x Kindern" …
EINGEFUEHRT = re.compile(r"genau [a-z] (Sekunden|Minuten|Stunden)|bei [a-z] (Kindern|Stück|Personen)")

BERICHTIGUNGEN = [
    {
        "thema": "terme.bruchterme", "lernkarte": "multiplizieren", "stufe": 2, "art": "einkleidung",
        "alt": "Ein Zug fährt 90/x km pro Minute, und zwar 2x Minuten lang. Wie weit fährt er?",
        "neu": "Ein Zug braucht für 90 km genau x Minuten. Er fährt doppelt so lange, also 2x Minuten. "
               "Wie weit fährt er insgesamt?",
        "mangel": "„90/x km pro Minute“ ist eine Geschwindigkeit, die von einem x abhängt, das der Text nie "
                  "einführt. Die Angabe ist für ein Kind nicht vorstellbar.",
        "c": "90 * 2", "erwartet": 180, "einheit": "km",
        "h": "Rechne zuerst, wie weit er in einer Minute kommt.",
        "w": "Für 90 km braucht er x Minuten, pro Minute also 90/x km. In 2x Minuten sind das "
             "(90/x) · 2x = 180x/x = 180. Antwort: Er fährt 180 km.",
    },
    {
        "thema": "terme.bruchterme", "lernkarte": "multiplizieren", "stufe": 3, "art": "pruefung",
        "alt": "Ein Drucker druckt 60/x Seiten pro Sekunde, und zwar 5x/2 Sekunden lang. "
               "Das Papier wiegt 80 g pro m². Wie viele Seiten druckt er?",
        "neu": "Ein Drucker braucht für 60 Seiten genau x Sekunden. Er läuft zweieinhalbmal so lange, "
               "also 5x/2 Sekunden. Das Papier wiegt 80 g pro m². Wie viele Seiten druckt er?",
        "mangel": "Dieselbe Stelle wie beim Zug: „60/x Seiten pro Sekunde“ ohne eingeführtes x. "
                  "Die überflüssige Angabe (Papiergewicht) bleibt, sie gehört zum Aufgabentyp.",
        "c": "60 * 5 / 2", "erwartet": 150, "einheit": None,
        "h": "Welche Angabe brauchst du nicht?",
        "w": "Für 60 Seiten braucht er x Sekunden, pro Sekunde also 60/x Seiten. In 5x/2 Sekunden sind das "
             "(60/x) · (5x/2) = 300x/(2x) = 150. Das Papiergewicht wird nicht gebraucht. "
             "Antwort: Er druckt 150 Seiten.",
    },
    {
        "thema": "terme.bruchterme", "lernkarte": "multiplizieren", "stufe": 3, "art": "transfer",
        "alt": "Ein Becken wird erst 2x/3 Minuten lang mit 300/x Litern pro Minute gefüllt, "
               "danach 4 Minuten mit 50 Litern pro Minute. Wie viele Liter sind dann darin?",
        "neu": "Eine Pumpe braucht für 300 Liter genau x Minuten. Sie läuft zwei Drittel dieser Zeit, "
               "also 2x/3 Minuten. Danach füllt eine zweite Pumpe 4 Minuten lang mit 50 Litern pro Minute. "
               "Wie viele Liter sind dann im Becken?",
        "mangel": "„300/x Liter pro Minute“ ohne eingeführtes x; zusätzlich war unklar, dass die zweite "
                  "Angabe eine andere Pumpe ist.",
        "c": "300 * 2 / 3 + 50 * 4", "erwartet": 400, "einheit": "l",
        "h": "Rechne die beiden Abschnitte getrennt.",
        "w": "Für 300 Liter braucht die erste Pumpe x Minuten, pro Minute also 300/x Liter. "
             "In 2x/3 Minuten sind das (300/x) · (2x/3) = 600x/(3x) = 200 Liter. "
             "Die zweite Pumpe bringt 4 · 50 = 200 Liter. Zusammen 400. Antwort: Es sind 400 Liter darin.",
    },
]

# Grenzfälle: Variable nicht ausdrücklich eingeführt, aber aus der Frage erschließbar. Nicht geändert.
GRENZFAELLE = [
    ("funktionen.gebrochen", "beurteilen", "Ein Fotograf kommt um 8 Uhr in die Schule. Ein Klassenfoto kostet "
     "pro Kind k(x) = 90/x + 2 Euro.", "besser: „bei x Kindern kostet ein Klassenfoto pro Kind …“"),
    ("funktionen.gebrochen", "asymptoten", "Flyer im Format 21 cm × 10 cm kosten pro Stück "
     "k(x) = 1 200/x + 0,8 Euro.", "besser: „bei x Stück kosten Flyer pro Stück …“"),
    ("gleichungen.bruch", "ein_bruch", "Ein Klassenfoto kostet pro Kind 90/x + 2 Euro.",
     "x wird erst durch die Frage klar („Bei wie vielen Kindern …“)"),
    ("gleichungen.bruch", "graphisch", "Für eine Klassenfahrt zeigt der Graph f(x) = 450/x + 12 die Kosten "
     "pro Kind.", "x wird erst durch die Frage klar („Bei welcher Kinderzahl …“)"),
    ("terme.bruchterme", "erweitern", "Zwei Pumpen leeren pro Stunde 1/x und 1/(3x) eines Beckens.",
     "harmlos: gefragt ist nur der Nenner, x wird nie als Größe gebraucht"),
    ("terme.bruchterme", "erweitern", "Pumpe A leert pro Stunde 1/(4x), Pumpe B 1/(6x) eines 50-m³-Beckens.",
     "harmlos: gefragt ist nur der Hauptnenner"),
]


def rechne(ausdruck):
    genau = re.sub(r"(?<![\w.])(\d+)(?![\w.])", r"F(\1)", ausdruck)
    w = F(eval(genau, {"__builtins__": {}}, {"F": F}))
    return int(w) if w.denominator == 1 else float(w)


def bestand(thema):
    return json.load(open(os.path.join(THEMEN, thema + ".json"), encoding="utf-8"))


def main():
    raus = []
    for b in BERICHTIGUNGEN:
        d = bestand(b["thema"])
        treffer = [i for i, a in enumerate(d["aufgaben"]) if a["f"].get("text") == b["alt"]]
        if len(treffer) != 1:
            fehler.append(f"{b['alt'][:40]}…: {len(treffer)} Treffer im Bestand (erwartet genau einer)")
            continue
        i = treffer[0]
        alt = d["aufgaben"][i]
        wert = rechne(b["c"])
        if wert != b["erwartet"]:
            fehler.append(f"{b['alt'][:40]}…: nachgerechnet {wert}, erwartet {b['erwartet']}")
        if wert != alt["o"].get("wert"):
            fehler.append(f"{b['alt'][:40]}…: Lösung {wert} weicht vom Bestand {alt['o'].get('wert')} ab")
        if not EINGEFUEHRT.search(b["neu"]):
            fehler.append(f"{b['neu'][:40]}…: die Variable ist im neuen Text nicht eingeführt")
        if any(a["f"].get("text") == b["neu"] for a in d["aufgaben"]):
            fehler.append(f"{b['neu'][:40]}…: neuer Text steht schon im Bestand")
        if alt.get("s") != b["stufe"] or alt.get("g") != b["art"]:
            fehler.append(f"{b['alt'][:40]}…: Stufe/Art stimmen nicht mit dem Bestand überein")
        raus.append({
            "thema": b["thema"], "lernkarte": b["lernkarte"], "stelle_im_bestand": i,
            "stufe": b["stufe"], "art": b["art"], "antwortform": alt["y"],
            "alter_text": b["alt"], "neuer_text": b["neu"], "mangel": b["mangel"],
            "loesung": wert, "einheit": b["einheit"], "c": b["c"],
            "neuer_hinweis": b["h"], "neuer_weg": b["w"],
            "unveraendert": ["l", "t", "p", "s", "g", "y", "o"],
        })
    datei = {
        "stand": "2026-11-29",
        "titel": "Berichtigung: Rate als Term ohne eingeführte Variable",
        "hinweis": "Nur der Aufgabentext, der Hinweis und der Lösungsweg ändern sich. Lösung, Stufe, Art und "
                   "Antwortform bleiben gleich. Erkennung beim Einspielen über den alten Text, nicht über die "
                   "Stelle im Bestand (Stellen verschieben sich). Nicht eingespielt.",
        "berichtigungen": raus,
        "grenzfaelle": [{"thema": t, "lernkarte": lk, "stelle": s, "vorschlag": v} for t, lk, s, v in GRENZFAELLE],
    }
    with open(os.path.join(HIER, "berichtigung.json"), "w", encoding="utf-8") as f:
        json.dump(datei, f, ensure_ascii=False, indent=1)
        f.write("\n")
    for e in raus:
        print(f"{e['thema']}/{e['lernkarte']} #{e['stelle_im_bestand']}: Lösung {e['loesung']} "
              f"{e['einheit'] or ''} unverändert, Text neu")
    print(f"\n{len(raus)} Berichtigungen, {len(GRENZFAELLE)} Grenzfälle nur gemeldet.")
    if fehler:
        print("\nFEHLER:")
        for f_ in fehler:
            print(" -", f_)
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    main()
