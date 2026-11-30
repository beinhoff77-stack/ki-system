"""Prüft Aufgabentexte auf zwei Mängel, die Rechenprüfungen nicht finden.

    python3 -I inhalte/mathe-profi/pruefen-aufgabentexte.py            # alle Runden
    python3 -I inhalte/mathe-profi/pruefen-aufgabentexte.py rollend-11 # eine Runde
    python3 -I inhalte/mathe-profi/pruefen-aufgabentexte.py vtest-1a   # ein Prüfordner (alle JSON darin)
    python3 -I inhalte/mathe-profi/pruefen-aufgabentexte.py vtest-1b/gleichungen.bruch.json  # eine Datei
    python3 -I inhalte/mathe-profi/pruefen-aufgabentexte.py --welle1   # die 125 Aufgaben der Welle 1
    python3 -I inhalte/mathe-profi/pruefen-aufgabentexte.py --alle     # rollend-* UND vtest-*

Ohne Argument prüft das Skript wie bisher nur rollend-1 … rollend-15. Die vtest-Ordner haben dieselbe
JSON-Struktur (Liste „aufgaben“, je Eintrag „aufgabe“ mit „f.text“ und optional „f.grafik“, dazu „thema“
und „lernkarte“); es werden nur die JSON-Dateien direkt im Ordner gelesen, nicht „vorrat-folgerunde“.

R1  Eine Rate („… pro Sekunde/Minute/Stunde/Stück/Person“) enthält eine Variable, die der Text nicht
    einführt. Beispiel des Mangels: „Ein Drucker druckt 60/x Seiten pro Sekunde.“
R2  Der Text nennt eine BENANNTE Darstellung (Malgitter, Baumdiagramm, Zahlenstrahl …), die die Erklärung
    der zugehörigen Lernkarte nicht einführt. Beispiel des Mangels: „Das Malgitter gehört zu …“, obwohl
    das Wort im ganzen Bestand nicht vorkommt.

Beide Mängel stammen aus Funden des Nutzers in der laufenden App am 29.11.2026.
H   (nur Hinweis, kein Mangel) Der Text verweist auf „die Tabelle/Abbildung/Skizze“, der Aufgabe liegt
    aber keine Grafik bei.

Endet mit „OK“, wenn keine Aufgabe gegen R1 oder R2 verstößt; Hinweise allein sind kein Fehler.
"""
import json
import os
import re
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.abspath(os.path.join(HIER, "..", ".."))
THEMEN = os.path.join(WURZEL, "inhalte", "themen")

# ---- R1 ---------------------------------------------------------------------
RATE = re.compile(r"(\d+\s*/\s*[a-z]\b|\b[a-z]\s*/\s*\d+|\b\d*[a-z]\s*/\s*\d+)[^.;!?]{0,40}?\b(pro|je)\s+"
                  r"(Sekunde|Minute|Stunde|Tag|Person|Stück|Kind|Liter|Meter)"
                  r"|\b(pro|je)\s+(Sekunde|Minute|Stunde|Tag|Person|Stück|Kind)[^.;!?]{0,30}?"
                  r"(\d+\s*/\s*[a-z]\b|1\s*/\s*\(?\d*[a-z])")
EINGEFUEHRT = re.compile(r"\b(für|in)\s+[^.;!?]{0,30}?\bgenau\s+[a-z]\s+(Sekunden|Minuten|Stunden|Tage)"
                         r"|\bbei\s+[a-z]\s+(Kindern|Stück|Personen|Leuten|Mitfahrern|Teilnehmern)"
                         r"|\b[a-z]\s*=\s*(Anzahl|alle|die)"
                         r"|\(\s*[a-z]\s+(in|=)\s"
                         r"|\bin\s+[a-z]\s+(Sekunden|Minuten|Stunden)")

# ---- R2 ---------------------------------------------------------------------
# Nur BENANNTE Darstellungen: Wörter, die ein bestimmtes Schema bezeichnen, das man kennen muss.
# Zusammensetzungen zählen nur, wenn das Wort am ENDE steht („Baumdiagramm“ ja, „Baumstamm“ nein).
# Gewöhnliche Wörter wie Zeile, Spalte, Tabelle, Netz oder Achse stehen bewusst NICHT hier – sie sind
# normales Deutsch und müssen nicht eigens gelehrt werden. Sie laufen unten als Hinweis mit.
ENDUNGEN = ("gitter", "diagramm", "schema", "raster", "malkreuz", "stellentafel", "zahlenstrahl",
            "zeitstrahl", "koordinatensystem", "schrägbild", "baumbild")
EINZELN = ()
# Nur als Hinweis, kein Mangel: Text verweist auf eine Darstellung, ohne dass der Aufgabe eine beiliegt.
VERWEIS = re.compile(r"\b(die|das|der|dem|den|im|in der)\s+(Tabelle|Abbildung|Bild|Skizze|Grafik|Zeichnung)\b")
# Welcher grafik-Typ zeigt welche benannte Darstellung? Liegt eine passende Grafik bei, ist das Wort in Ordnung,
# auch wenn die Erklärung es nicht nennt – das Kind sieht die Darstellung ja.
ZEIGT = {"kreisdiagramm": ("kreisdiagramm",), "saeulen": ("säulendiagramm", "balkendiagramm"),
         "baum": ("baumdiagramm",), "koordinaten": ("koordinatensystem",), "tabelle": ("tabelle",),
         "zahlengerade": ("zahlenstrahl", "zeitstrahl")}
WORT = re.compile(r"\b[A-ZÄÖÜ][\wäöüß]*\b")

_inhalt = {}


def erklaerung(thema, lernkarte):
    schluessel = (thema, lernkarte)
    if schluessel not in _inhalt:
        pfad = os.path.join(THEMEN, thema.replace("_teil2", "") + ".json")
        if not os.path.exists(pfad):
            _inhalt[schluessel] = None
        else:
            d = json.load(open(pfad, encoding="utf-8"))
            e = next((x for x in d["inhalt"]["etappen"] if x["lernziel"] == lernkarte), None)
            allgemein = {k: v for k, v in d["inhalt"].items() if k != "etappen"}
            _inhalt[schluessel] = json.dumps([e, allgemein], ensure_ascii=False).lower() if e else None
    return _inhalt[schluessel]


def darstellungswoerter(text):
    raus = set()
    for m in WORT.finditer(text):
        w = m.group(0)
        klein = w.lower()
        if w in EINZELN or any(klein.endswith(e) for e in ENDUNGEN):
            raus.add(w)
    return raus


def pruefe(eintrag):
    """Gibt eine Liste von (Regel, Meldung) zurück."""
    a = eintrag.get("aufgabe") or {}
    text = (a.get("f") or {}).get("text", "")
    thema, lk = eintrag.get("thema", ""), eintrag.get("lernkarte", "")
    mangel = []
    if RATE.search(text) and not EINGEFUEHRT.search(text):
        mangel.append(("R1", "Rate mit Variable, die der Text nicht einführt"))
    erkl = erklaerung(thema, lk)
    if erkl is not None:
        grafik = (a.get("f") or {}).get("grafik") or {}
        gezeigt = ZEIGT.get(str(grafik.get("typ", "")).lower(), ())
        unbekannt = sorted(w for w in darstellungswoerter(text)
                           if w.lower() not in erkl and not any(w.lower().endswith(z) for z in gezeigt))
        if unbekannt:
            mangel.append(("R2", "benannte Darstellung nicht in der Erklärung: " + ", ".join(unbekannt)))
    if VERWEIS.search(text) and not (a.get("f") or {}).get("grafik"):
        mangel.append(("H", "Text verweist auf eine Darstellung, der Aufgabe liegt aber keine bei"))
    return mangel


WELLE1 = ["vtest-1a", "vtest-1b/gleichungen.bruch.json", "vtest-2/zahlen.natuerlich.json",
          "vtest-2/terme.umformen.json"]


def ziele(nur, alle, welle1):
    """Liefert [(Name, [Dateipfade])]. Ohne Argument: nur rollend-* (bisheriges Verhalten)."""
    ordner = sorted(d for d in os.listdir(HIER) if os.path.isdir(os.path.join(HIER, d)))
    rollend = [d for d in ordner if d.startswith("rollend-")]
    vtest = [d for d in ordner if d.startswith("vtest-")]

    def jsons(d):
        return [os.path.join(HIER, d, f) for f in sorted(os.listdir(os.path.join(HIER, d)))
                if f.endswith(".json")]
    if welle1:
        wahl = list(WELLE1)
    elif alle:
        wahl = rollend + vtest
    elif nur:
        wahl = list(nur)
    else:
        wahl = rollend
    out = []
    for w in wahl:
        w = w.rstrip("/")
        pfad = os.path.join(HIER, w)
        if os.path.isdir(pfad) and (w.startswith("rollend-") or w.startswith("vtest-")):
            out.append((w, jsons(w)))
        elif os.path.isfile(pfad):
            out.append((w, [pfad]))
        # unbekannte Namen werden wie bisher stillschweigend übergangen
    return out


def main():
    args = sys.argv[1:]
    alle = "--alle" in args
    welle1 = "--welle1" in args
    nur = [a for a in args if not a.startswith("--")]
    gesamt = 0
    treffer = []
    for runde, dateien in ziele(nur, alle, welle1):
        n = 0
        for datei in dateien:
            try:
                d = json.load(open(datei, encoding="utf-8"))
            except Exception:
                continue
            for e in d.get("aufgaben", []):
                if not isinstance(e, dict) or "aufgabe" not in e:
                    continue
                n += 1
                for regel, meldung in pruefe(e):
                    treffer.append((runde, e.get("kennung"), e.get("thema"), e.get("lernkarte"), regel,
                                    meldung, (e["aufgabe"]["f"].get("text") or "")[:70]))
        gesamt += n
        print(f"{runde:34s} {n:4d} Aufgaben")
    print(f"\n{gesamt} Aufgaben geprüft, {len(treffer)} auffällig\n")
    for r in treffer:
        print(f"  [{r[4]}] {r[0]:11s} {str(r[1]):10s} {r[2]}/{r[3]}")
        print(f"        {r[5]}")
        print(f"        {r[6]}…")
    harte = [r for r in treffer if r[4] in ("R1", "R2")]
    if harte:
        sys.exit(1)
    print("OK (nur Hinweise)" if treffer else "OK")


if __name__ == "__main__":
    main()
