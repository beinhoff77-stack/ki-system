#!/usr/bin/env python3
"""FB-ROLLEN Paket 1: 20 Worterklaerungen + 1 Schritt, im Format von EE1.

Aufruf: python3 -I inhalte/mathe-profi/fachbegriffe-rollen/bauen.py
Prueft jede Etappe gegen inhalte/themen/*.json und schreibt ergaenzungen.json.
Endet mit OK oder nennt den Fehler. Aendert keine fremde Datei und spielt nichts ein.
"""
import json, os, sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
THEMEN = HIER.parent.parent / "themen"

# (thema, etappe, ort, wortlaut, fehlt)
E = []

def w(thema, etappe, wort, erklaerung, fehlt):
    E.append((thema, etappe, "woerter", [wort, erklaerung], fehlt))

ROLLEN = "Rollenname einer Rechenart; im Bestand nirgends erklaert (FB-ROLLEN, 47 Fundstellen)."
TERMART = "Die Aufgaben dieser Lernkarte fragen danach, die Wortliste erklaert nur Term, Termart, Produkt."

# 1 ---- zahlen.rechengesetze / termaufbau (Gym 5) – die Heimat der Rollennamen
T, Z = "zahlen.rechengesetze", "termaufbau"
E.append((T, Z, "schritte",
  "Jede Rechnung hat Namen für ihre Teile. 3 + 4 = 7: 3 und 4 sind Summanden, 7 ist die Summe. "
  "9 − 4 = 5: 9 ist der Minuend, 4 der Subtrahend, 5 die Differenz. 6 · 7 = 42: 6 und 7 sind "
  "Faktoren, 42 ist das Produkt. 12 : 4 = 3: 12 ist der Dividend, 4 der Divisor, 3 der Quotient.",
  "Die Namen der Rechenteile kommen im ganzen Bestand nicht vor."))
w(T, Z, "Differenz", "das Ergebnis von minus; auch ein Term, bei dem zuletzt minus gerechnet wird",
  "Die Regel dieser Etappe nennt die Differenz, die Wortliste erklaert sie nicht.")
w(T, Z, "Quotient", "das Ergebnis von geteilt; auch ein Term, bei dem zuletzt geteilt wird",
  "Die Regel dieser Etappe nennt den Quotienten, die Wortliste erklaert ihn nicht.")
w(T, Z, "Summand", "eine Zahl, die bei plus dazukommt: in 3 + 4 sind 3 und 4 Summanden",
  "Das Wort kommt in 36 Lernkarten in Aufgaben vor und ist nur in einem Thema ohne Gym-Klasse erklaert.")
w(T, Z, "Minuend", "die Zahl, von der abgezogen wird: in 9 − 4 ist 9 der Minuend", ROLLEN)
w(T, Z, "Subtrahend", "die Zahl, die abgezogen wird: in 9 − 4 ist 4 der Subtrahend", ROLLEN)
w(T, Z, "Faktor", "eine Zahl, die malgenommen wird: in 6 · 7 sind 6 und 7 Faktoren", ROLLEN)
w(T, Z, "Dividend", "die Zahl, die geteilt wird: in 12 : 4 ist 12 der Dividend", ROLLEN)
w(T, Z, "Divisor", "die Zahl, durch die geteilt wird: in 12 : 4 ist 4 der Divisor", ROLLEN)

# 2 ---- terme.aufstellen / struktur (Gym 7) – Termarten und Rollen im Term
T, Z = "terme.aufstellen", "struktur"
w(T, Z, "Summe", "ein Term, bei dem zuletzt plus gerechnet wird", TERMART)
w(T, Z, "Differenz", "ein Term, bei dem zuletzt minus gerechnet wird", TERMART)
w(T, Z, "Quotient", "ein Term, bei dem zuletzt geteilt wird", TERMART)
w(T, Z, "Subtrahend", "der Teil, der abgezogen wird: in 12 − 3 · (x + 1) ist 3 · (x + 1) der Subtrahend",
  "Die richtige Antwort einer Aufgabe dieser Lernkarte lautet „eine Differenz, deren Subtrahend ein Produkt ist“.")
w(T, Z, "Dividend", "der Teil, der geteilt wird: in (x + 3) : 2 ist x + 3 der Dividend",
  "Eine Aufgabe dieser Lernkarte nennt den Dividenden im Text.")
w(T, Z, "Divisor", "der Teil, durch den geteilt wird: in (x + 3) : 2 ist 2 der Divisor", ROLLEN)

# 3 ---- zahlen.ganz / zahlengerade (Gym 5) – Wort wird vor seiner Etappe benutzt
w("zahlen.ganz", "zahlengerade", "Gegenzahl",
  "die Zahl auf der anderen Seite der Null, gleich weit weg: die Gegenzahl von 7 ist −7",
  "Die Aufgaben der Etappen 2 und 3 benutzen das Wort; erklaert wird es erst in Etappe 4 (betrag).")

# 4 ---- Potenzwert, zweimal
w("zahlen.potenzen_basis", "schreibweise", "Potenzwert",
  "das Ergebnis der Potenz: bei 2³ = 8 ist 8 der Potenzwert",
  "Das Wort kommt im Bestand nicht vor; die App schreibt „Wert der Potenz“, Schulaufgaben schreiben „Potenzwert“.")
w("terme.potenzgesetze", "potenz_begriff", "Potenzwert",
  "das Ergebnis der Potenz: bei 2⁴ = 16 ist 16 der Potenzwert",
  "Wie oben: das Wort kommt im Bestand nicht vor.")

# 5 ---- Wurzel, Klasse 9
w("zahlen.reell", "teilweise", "Wurzelwert",
  "das Ergebnis der Wurzel: bei √49 = 7 ist 7 der Wurzelwert",
  "Das Wort kommt im Bestand nicht vor (Radikand steht in dieser Etappe schon).")
w("zahlen.rationale_exponenten", "nte_wurzel", "Radikand",
  "die Zahl unter dem Wurzelzeichen: bei ³√8 ist 8 der Radikand",
  "Diese Etappe erklaert den Wurzelexponenten, aber nicht den Radikanden.")
w("zahlen.rationale_exponenten", "nte_wurzel", "Wurzelwert",
  "das Ergebnis der Wurzel: bei ³√8 = 2 ist 2 der Wurzelwert",
  "Das Wort kommt im Bestand nicht vor.")


def main():
    fehler, eintraege = [], []
    dateien = {}
    for thema, etappe, ort, wortlaut, fehlt in E:
        if thema not in dateien:
            p = THEMEN / f"{thema}.json"
            if not p.exists():
                fehler.append(f"Themen-Datei fehlt: {thema}"); continue
            dateien[thema] = json.loads(p.read_text(encoding="utf-8"))
        d = dateien[thema]
        tr = [x for x in d["inhalt"]["etappen"] if x["lernziel"] == etappe]
        if len(tr) != 1:
            fehler.append(f"{thema}/{etappe}: {len(tr)} Etappen gefunden, erwartet 1"); continue
        et = tr[0]
        if ort == "woerter":
            vorhanden = {x[0] for x in (et.get("woerter") or [])}
            if wortlaut[0] in vorhanden:
                fehler.append(f"{thema}/{etappe}: '{wortlaut[0]}' steht schon in der Wortliste"); continue
            if not (6 <= len(wortlaut[1]) <= 160):
                fehler.append(f"{thema}/{etappe}: Erklaerung zu '{wortlaut[0]}' hat {len(wortlaut[1])} Zeichen"); continue
        eintraege.append({
            "thema": thema, "etappe": etappe, "etappe_titel": et["titel"],
            "klasse_lesung": (d.get("klasse") or {}).get("gym_by"),
            "quelle": "FB-ROLLEN", "ort": ort, "neuer_wortlaut": wortlaut, "fehlt": fehlt,
        })
    if fehler:
        print("FEHLER:"); [print("  -", f) for f in fehler]; return 1

    woerter = [x for x in eintraege if x["ort"] == "woerter"]
    paket = {
        "stand": "2026-12-08", "auftrag": "FB-ROLLEN", "fassung": 2,
        "hinweis": ("VORSCHLAG von mathe-profi, Paket 1. Keine Themen-Datei und keine fremde Datei geaendert, "
                    "nichts eingespielt. Eintragsformat wie inhalte/plan/erklaerung-ergaenzungen-vorschlag.json (EE1): "
                    "zum Einspielen an die Liste ergaenzungen dort anhaengen und tools/erklaerung_sql.py laufen lassen. "
                    "Die statistischen Felder von EE1 (rang, im_bestand, erledigt, …) fehlen hier, weil dieses Paket "
                    "nicht aus einer Lesung stammt, sondern aus der Messung in pruefen.py."),
        "zahlen": {"eintraege": len(eintraege), "woerter": len(woerter),
                   "schritte": len(eintraege) - len(woerter),
                   "themen": len({x["thema"] for x in eintraege}),
                   "etappen": len({(x["thema"], x["etappe"]) for x in eintraege}),
                   "klassen": sorted({x["klasse_lesung"] for x in eintraege if x["klasse_lesung"]})},
        "offen_kein_eintrag": [{
            "was": "termaufbau vor punkt_strich ziehen",
            "thema": "zahlen.rechengesetze",
            "grund": ("Die Etappen 1 (punkt_strich) und 2 (klammern) benutzen Term, Produkt und Differenz; "
                      "erklaert werden sie in Etappe 3 (termaufbau). EE1 kann keine Reihenfolge aendern, und "
                      "freigegebene Einheiten sind unveraenderlich – braucht eine Entscheidung des Projektleiters."),
        }],
        "ergaenzungen": eintraege,
    }
    (HIER / "ergaenzungen.json").write_text(json.dumps(paket, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"OK  {len(eintraege)} Eintraege: {len(woerter)} Woerter, {len(eintraege)-len(woerter)} Schritt")
    print(f"    {paket['zahlen']['etappen']} Etappen in {paket['zahlen']['themen']} Themen, Klassen {paket['zahlen']['klassen']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
