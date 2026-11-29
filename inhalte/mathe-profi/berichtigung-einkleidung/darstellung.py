"""Berichtigung 2: Aufgabe nennt eine Darstellung, die ihre Lernkarte nie einführt.

Anlass: Der Nutzer fand in der laufenden App die Aufgabe S3-V013 („Das Malgitter gehört zu einer
schriftlichen Multiplikation …", zahlen.rechengesetze/schriftlich, Stufe 3) – aus meinem eigenen
Vorrat rollend-11.

Aufruf: python3 -I inhalte/mathe-profi/berichtigung-einkleidung/darstellung.py
Prüft den Befund, rechnet die Lösung auf zwei Wegen nach und schreibt darstellung.json.
Nur Inhalte. Nichts eingespielt.
"""
import json
import os
import re
import sys
from fractions import Fraction as F

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.abspath(os.path.join(HIER, "..", "..", ".."))
fehler = []

THEMA = "zahlen.rechengesetze"
LERNKARTE = "schriftlich"
QUELLE = os.path.join(WURZEL, "inhalte", "mathe-profi", "rollend-11", THEMA + ".json")

ALT = ("Das Malgitter gehört zu einer schriftlichen Multiplikation. Die Zahlen am Rand fehlen, das Feld "
       "unten rechts ist verdeckt. Die linke Spalte gehört zum Zehnerwert des zweiten Faktors, die rechte "
       "Spalte zum Einerwert. Kim rechnet dieselbe Aufgabe schriftlich. Seine erste Zeile (die Multiplikation "
       "mit dem Zehnerwert) ergibt 1 380. Welche Zahl gehört in das Feld mit dem Fragezeichen?")

NEU = ("Kim rechnet 46 · 38 schriftlich. Seine erste Zeile ist das Teilprodukt 46 · 30 = 1 380. "
       "Diese Zeile lässt sich noch einmal zerlegen: 40 · 30 = 1 200 und 6 · 30 = ?. "
       "Welche Zahl gehört an die Stelle des Fragezeichens?")

NEUER_HINWEIS = "Die erste Zeile ist die Summe von zwei kleineren Teilprodukten."
NEUER_WEG = ("Die erste Zeile 46 · 30 besteht aus 40 · 30 = 1 200 und 6 · 30. "
             "Also ist 6 · 30 = 1 380 − 1 200 = 180. Probe: 6 · 30 = 180 und 1 200 + 180 = 1 380.")
NEUE_FEHLBILDER = [
    (1380, "die ganze erste Zeile genannt statt des fehlenden Teilprodukts"),
    (1200, "das schon bekannte Teilprodukt genannt"),
    (48, "6 · 8 gerechnet statt 6 · 30 – der Einerwert statt des Zehnerwerts"),
]

# Wörter, die eine mathematische Darstellung benennen. Sie müssen in der Erklärung der Lernkarte vorkommen.
DARSTELLUNG = re.compile(r"\b\w*(gitter|schema|diagramm|strahl|matrix|netz|raster|tafel|skala|zeile|spalte|"
                         r"teilprodukt|stellengerecht)\w*\b", re.I)


def rechne(a):
    return F(eval(re.sub(r"(?<![\w.])(\d+)(?![\w.])", r"F(\1)", a), {"__builtins__": {}}, {"F": F}))


def main():
    quelle = json.load(open(QUELLE, encoding="utf-8"))
    treffer = [e for e in quelle["aufgaben"] if e["aufgabe"]["f"].get("text") == ALT]
    if len(treffer) != 1:
        fehler.append(f"alter Text {len(treffer)}-mal in rollend-11 gefunden (erwartet genau einmal)")
        alt = None
    else:
        alt = treffer[0]

    thema = json.load(open(os.path.join(WURZEL, "inhalte", "themen", THEMA + ".json"), encoding="utf-8"))
    etappe = next(e for e in thema["inhalt"]["etappen"] if e["lernziel"] == LERNKARTE)
    erklaerung = json.dumps(etappe, ensure_ascii=False).lower()

    # Befund belegen: „Malgitter“ kommt in der Erklärung nicht vor, „Zeile“ schon.
    befund = {
        "malgitter_in_erklaerung": "gitter" in erklaerung,
        "malgitter_im_ganzen_bestand": any(
            "gitter" in json.dumps(json.load(open(os.path.join(WURZEL, "inhalte", "themen", f), encoding="utf-8")),
                                   ensure_ascii=False).lower().split("malgitter")[0:0] or []
            for f in []),  # Platzhalter, echte Prüfung unten
        "zeile_in_erklaerung": "zeile" in erklaerung or "347 · 20" in erklaerung,
        "teilprodukt_in_erklaerung": "teilprodukt" in erklaerung,
    }
    # „Malgitter“ im ganzen Themenordner?
    ordner = os.path.join(WURZEL, "inhalte", "themen")
    befund["malgitter_im_ganzen_bestand"] = any(
        "malgitter" in open(os.path.join(ordner, f), encoding="utf-8").read().lower()
        for f in os.listdir(ordner) if f.endswith(".json"))
    if befund["malgitter_in_erklaerung"] or befund["malgitter_im_ganzen_bestand"]:
        fehler.append("Annahme widerlegt: „Malgitter“ kommt doch im Bestand vor – Befund neu prüfen")
    if not befund["teilprodukt_in_erklaerung"]:
        fehler.append("„Teilprodukt“ steht nicht in der Erklärung – der neue Text darf es dann nicht benutzen")

    # Lösung auf zwei Wegen
    w1, w2 = rechne("1380 - 1200"), rechne("6 * 30")
    if w1 != w2 or int(w1) != 180:
        fehler.append(f"Lösung uneinheitlich: {w1} und {w2}")
    if alt is not None and alt["aufgabe"]["o"].get("wert") != int(w1):
        fehler.append("Lösung weicht von der alten Aufgabe ab – sie sollte gleich bleiben")

    # Regel auf den neuen Text anwenden: jedes Darstellungswort muss die Erklärung kennen
    unbekannt = sorted({m.group(0) for m in DARSTELLUNG.finditer(NEU) if m.group(0).lower() not in erklaerung})
    if unbekannt:
        fehler.append(f"neuer Text nennt Darstellungen, die die Lernkarte nicht einführt: {unbekannt}")

    # keine Dopplung im Bestand
    if any(a["f"].get("text") == NEU for a in thema["aufgaben"]):
        fehler.append("neuer Text steht schon im Bestand")

    datei = {
        "stand": "2026-11-29",
        "titel": "Berichtigung: Aufgabe nennt eine Darstellung, die die Lernkarte nicht einführt",
        "hinweis": "Erkennung beim Einspielen über den alten Text. Lösung (180), Lernkarte, Stufe, Art und "
                   "Antwortform bleiben. Die Tabelle („Malgitter“) entfällt ersatzlos. Nicht eingespielt.",
        "befund": befund,
        "berichtigung": {
            "kennung": "S3-V013", "herkunft": "inhalte/mathe-profi/rollend-11/" + THEMA + ".json",
            "thema": THEMA, "lernkarte": LERNKARTE, "stufe": 3, "typ": "Brücke", "art": "verknuepfen",
            "antwortform": "zahl",
            "alter_text": ALT, "neuer_text": NEU,
            "grafik_alt": "Tabelle mit den Spalten Feld / linke Spalte / rechte Spalte",
            "grafik_neu": None,
            "mangel": [
                "Das Wort „Malgitter“ kommt in der Erklärung der Lernkarte nicht vor und im ganzen Bestand nicht – "
                "die Aufgabe verlangt eine Darstellung, die das Kind nie gesehen hat.",
                "Die Erklärung zeigt die Teilprodukte als ZEILEN (347 · 20, dann 347 · 6). Die Aufgabe nennt den "
                "Zehnerwert eine SPALTE und widerspricht damit dem Gelernten.",
                "Fünf Bedingungen in einem Textblock, dazu eine zweite Person mit einem zweiten Verfahren.",
                "„das Feld unten rechts ist verdeckt“ wird für die Lösung nicht gebraucht.",
            ],
            "loesung": int(w1), "c": "1380 - 1200", "probe": "6 * 30",
            "neuer_hinweis": NEUER_HINWEIS, "neuer_weg": NEUER_WEG,
            "neue_fehlbilder": [{"antwort": a, "beschreibung": b} for a, b in NEUE_FEHLBILDER],
        },
        "beobachtung_app": "Das Zahlenfeld zeigte vier Kästchen (T H Z E) für die dreistellige Antwort 180. "
                           "Nicht geprüft, woher die Zahl der Kästchen kommt; gehört zur App, nicht zum Inhalt.",
    }
    with open(os.path.join(HIER, "darstellung.json"), "w", encoding="utf-8") as f:
        json.dump(datei, f, ensure_ascii=False, indent=1)
        f.write("\n")

    print("Befund:", json.dumps(befund, ensure_ascii=False))
    print(f"Lösung 1 380 − 1 200 = {int(w1)}, Probe 6 · 30 = {int(w2)} – unverändert")
    print("Darstellungswörter im neuen Text, die die Lernkarte kennt:",
          sorted({m.group(0) for m in DARSTELLUNG.finditer(NEU)}))
    if fehler:
        print("\nFEHLER:")
        for e in fehler:
            print(" -", e)
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    main()
