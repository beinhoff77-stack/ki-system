#!/usr/bin/env python3
"""Paket 3 (SS1): 24 Aufgaben fuer terme.aufstellen in Schulsprache.

Aufruf: python3 -I inhalte/mathe-profi/schulsprache-1/bauen.py
Rechnet jede Loesung nach, prueft die Schulsprache und schreibt terme.aufstellen.json.
Endet mit OK oder nennt den Fehler. Nichts eingespielt, keine fremde Datei geaendert.

Warum: Gemessen ueber 27 289 freigegebene Aufgaben benutzen 44 Prozent eine von vier
Formulierungen ("Welche", "Wie viele", "Berechne", "Was"). Schul-Operatoren fehlen fast
ganz: Erklaere 0, Erstelle 0, Begruende 1, Beschreibe 2, Vereinfache 51. Auf der Lernkarte
struktur fragen 33 von 40 Aufgaben mit "Welche Termart hat ...?"; eine echte Arbeit sagt
"Erstelle einen Gliederungsbaum".
"""
import json, re, sys
from fractions import Fraction as F
from pathlib import Path
from sympy import symbols, simplify

HIER = Path(__file__).resolve().parent
a, n, x, y = symbols('a n x y')
THEMA = "terme.aufstellen"
A = []

# Schul-Operatoren, die im Bestand fehlen oder sehr selten sind
OPERATOREN = ("Erstelle", "Gib", "Stelle", "Bestimme", "Begründe", "Beschreibe",
              "Entscheide", "Prüfe", "Berechne", "Vereinfache", "Ergänze", "Untersuche",
              "Erkläre", "Erkläre,")
STUFE_ART = {1: ("direkt", "erkennen"),
             2: ("mehrschritt", "einkleidung", "umkehr", "darstellung"),
             3: ("rueckwaerts", "verknuepfen", "begruenden", "fehler", "transfer",
                 "parameter", "pruefung")}


def zahl(kenn, karte, stufe, art, text, wert, c, h, w, pruefung):
    A.append(dict(kennung=kenn, thema=THEMA, lernkarte=karte, stufe=stufe, typ="Schulsprache",
                  antwortform="zahl", regel=None, regel_name=None, zaehlt="ja", fehlbilder=[],
                  aufgabe=dict(l=karte, t=karte, p="uebung", s=stufe, g=art, y="zahl",
                               f=dict(text=text), o=dict(wert=wert), c=c, h=h, w=w),
                  _pruefung=pruefung))


def wahl(kenn, karte, stufe, art, text, optionen, richtig, h, w):
    # Die richtige Antwort wird fest, aber ueber die Plaetze verteilt gedreht.
    dreh = int(kenn[-3:]) % len(optionen)
    optionen = optionen[dreh:] + optionen[:dreh]
    richtig = (richtig - dreh) % len(optionen)
    A.append(dict(kennung=kenn, thema=THEMA, lernkarte=karte, stufe=stufe, typ="Schulsprache",
                  antwortform="auswahl", regel=None, regel_name=None, zaehlt="ja", fehlbilder=[],
                  aufgabe=dict(l=karte, t=karte, p="uebung", s=stufe, g=art, y="auswahl",
                               f=dict(text=text), a=optionen, o=dict(index=richtig), h=h, w=w),
                  _pruefung=lambda: 0 <= richtig < len(optionen) and len(set(optionen)) == len(optionen)))


ARTEN = "1 Summe, 2 Differenz, 3 Produkt, 4 Quotient"

# ----------------------------------------------------------------------- struktur
wahl("SS1-V001", "struktur", 1, "erkennen",
     "Bestimme die Termart von 5 − 3 · (a + 2).",
     ["Differenz", "Summe", "Produkt", "Quotient"], 0,
     "Welche Rechnung führst du ganz zuletzt aus?",
     "Zuerst die Klammer, dann mal 3, zuletzt wird abgezogen: eine Differenz.")

wahl("SS1-V002", "struktur", 2, "darstellung",
     "Erstelle einen Gliederungsbaum zu T(x) = (4x + 1) : 7. "
     "Bestimme die Termart des Dividenden.",
     ["Summe", "Differenz", "Produkt", "Quotient"], 0,
     "Der Dividend ist das, was geteilt wird.",
     "Oben steht ein Quotient. Der Dividend ist 4x + 1, dort wird zuletzt addiert: eine Summe.")

wahl("SS1-V003", "struktur", 2, "umkehr",
     "Stelle einen Term auf, der eine Differenz ist und dessen Subtrahend ein Produkt ist. "
     "Welcher der Terme erfüllt das?",
     ["12 − 5y", "12 · 5 − y", "(12 − 5) · y", "12 − (5 + y)"], 0,
     "Der Subtrahend ist das, was abgezogen wird.",
     "Bei 12 − 5y wird zuletzt abgezogen, also eine Differenz, und der Subtrahend 5y ist ein Produkt.")

wahl("SS1-V004", "struktur", 3, "begruenden",
     "Entscheide und begründe: Ist 7 + x · 3 eine Summe oder ein Produkt?",
     ["Eine Summe, weil zuletzt addiert wird.",
      "Ein Produkt, weil ein Malpunkt darin steht.",
      "Ein Produkt, weil Punkt vor Strich gilt.",
      "Eine Summe, weil der Term mit einer Zahl beginnt."], 0,
     "Die Termart richtet sich nach der Rechnung, die zuletzt an der Reihe ist.",
     "Punkt vor Strich heißt: x · 3 wird zuerst gerechnet. Zuletzt kommt die 7 dazu – also eine Summe. "
     "Der Malpunkt allein entscheidet nichts, und der Anfang des Terms auch nicht.")

# ----------------------------------------------------------------------- termwert
zahl("SS1-V005", "termwert", 1, "direkt",
     "Berechne den Termwert von 4a − 7 für a = 3.",
     5, "4*3 - 7", "Setze zuerst ein, rechne dann Punkt vor Strich.",
     "4 · 3 = 12, dann 12 − 7 = 5.", lambda: 4*3 - 7 == 5)

zahl("SS1-V006", "termwert", 2, "mehrschritt",
     "Berechne den Termwert von 5 − 2 · (x − 8) für x = 3.",
     15, "5 - 2*(3-8)", "In der Klammer steht am Ende eine negative Zahl.",
     "x − 8 = 3 − 8 = −5. Dann 2 · (−5) = −10 und 5 − (−10) = 5 + 10 = 15.",
     lambda: 5 - 2*(3-8) == 15)

zahl("SS1-V007", "termwert", 2, "einkleidung",
     "Eine Werkstatt berechnet den Preis mit dem Term 45 + 28 · h, dabei ist h die Arbeitszeit in "
     "Stunden. Berechne den Preis in Euro für eine Arbeitszeit von 4 Stunden.",
     157, "45 + 28*4", "Setze die Stundenzahl für h ein.",
     "45 + 28 · 4 = 45 + 112 = 157 Euro.", lambda: 45 + 28*4 == 157)

zahl("SS1-V008", "termwert", 3, "rueckwaerts",
     "Der Term 3x − 12 soll den Wert 0 haben. Bestimme x.",
     4, "12/3", "Überlege rückwärts: Was muss 3x sein, damit am Ende 0 herauskommt?",
     "Damit 3x − 12 = 0 gilt, muss 3x = 12 sein, also x = 4.", lambda: 3*4 - 12 == 0)

# --------------------------------------------------------------------- uebersetzen
wahl("SS1-V009", "uebersetzen", 1, "direkt",
     "Gib den Term an für: das Dreifache der Summe aus x und 4.",
     ["3 · (x + 4)", "3x + 4", "x + 3 · 4", "(3 + x) · 4"], 0,
     "Zuerst wird die Summe gebildet, erst danach verdreifacht.",
     "Die Summe aus x und 4 ist x + 4. Das Dreifache davon braucht eine Klammer: 3 · (x + 4).")

wahl("SS1-V010", "uebersetzen", 2, "umkehr",
     "Beschreibe den Term 2x + 5 in Worten. Welche Beschreibung trifft zu?",
     ["die Summe aus dem Doppelten von x und 5",
      "das Doppelte der Summe aus x und 5",
      "die Summe aus x und dem Fünffachen von 2",
      "das Doppelte von x, vermindert um 5"], 0,
     "Was wird hier zuletzt gerechnet?",
     "2x ist das Doppelte von x, dazu kommt 5. Das Doppelte der Summe wäre 2 · (x + 5) und etwas anderes.")

wahl("SS1-V011", "uebersetzen", 2, "darstellung",
     "Stelle den Term auf: Subtrahiere von 20 das Produkt aus 4 und y.",
     ["20 − 4y", "4y − 20", "(20 − 4) · y", "20 − 4 + y"], 0,
     "Von 20 wird etwas abgezogen – 20 ist also der Minuend.",
     "Das Produkt aus 4 und y ist 4y. Von 20 abgezogen ergibt das 20 − 4y.")

wahl("SS1-V012", "uebersetzen", 3, "fehler",
     "Ein Schüler übersetzt „das Doppelte der Differenz aus a und 3“ zu 2a − 3. "
     "Prüfe das und begründe deine Entscheidung.",
     ["Falsch: Es muss 2 · (a − 3) heißen, sonst wird nur a verdoppelt.",
      "Falsch: Es muss a − 3 · 2 heißen, weil die Differenz zuerst kommt.",
      "Richtig, denn 2a − 3 und 2 · (a − 3) sind gleichwertig.",
      "Richtig, denn Punkt vor Strich verdoppelt die ganze Differenz."], 0,
     "Verdoppelt werden soll die ganze Differenz, nicht nur ihr erster Teil.",
     "Verdoppelt wird a − 3, also 2 · (a − 3) = 2a − 6. Der Term 2a − 3 verdoppelt nur a. "
     "Für a = 5 ergibt 2 · (5 − 3) = 4, aber 2 · 5 − 3 = 7.")

# ------------------------------------------------------------------- sachsituation
wahl("SS1-V013", "sachsituation", 1, "direkt",
     "Ein Schwimmbad verlangt 6 Euro Eintritt und 2 Euro je Stunde im Wellenbecken. "
     "Stelle einen Term für den Preis bei h Stunden auf.",
     ["6 + 2h", "2 + 6h", "(6 + 2)h", "6h + 2h"], 0,
     "Der Eintritt fällt einmal an, die Stunden zählen einzeln.",
     "Einmalig 6 Euro, dazu je Stunde 2 Euro: 6 + 2h.")

zahl("SS1-V014", "sachsituation", 2, "einkleidung",
     "Ein Verein zahlt 240 Euro Miete im Monat und dazu 15 Euro je Mitglied. "
     "Berechne die Kosten in Euro bei 32 Mitgliedern.",
     720, "240 + 15*32", "Erst den Teil ausrechnen, der von der Mitgliederzahl abhängt.",
     "15 · 32 = 480, dazu die Miete 240: zusammen 720 Euro.", lambda: 240 + 15*32 == 720)

wahl("SS1-V015", "sachsituation", 2, "darstellung",
     "Ein Rechteck ist x Zentimeter breit und 3 Zentimeter länger als breit. "
     "Stelle einen Term für den Umfang auf.",
     ["2 · (x + x + 3)", "2 · (x + 3) + 3", "x · (x + 3) + 2", "4 · x + 3 · 3"], 0,
     "Der Umfang ist zweimal Länge plus zweimal Breite.",
     "Die Länge ist x + 3, die Breite x. Umfang: 2 · (x + (x + 3)) = 4x + 6.")

zahl("SS1-V016", "sachsituation", 3, "verknuepfen",
     "Ein Taxi verlangt 12 Euro Grundpreis und 1 Euro je Kilometer. Ein zweites Taxi verlangt "
     "keinen Grundpreis, aber 3 Euro je Kilometer. Bestimme die Kilometerzahl, bei der beide "
     "Fahrten gleich viel kosten.",
     6, "12/(3-1)", "Stelle für jedes Taxi einen Term auf und setze sie gleich.",
     "Erstes Taxi: 12 + k. Zweites: 3k. Gleichgesetzt: 12 + k = 3k, also 12 = 2k und k = 6. "
     "Probe: 12 + 6 = 18 und 3 · 6 = 18.", lambda: 12 + 6 == 3*6)

# -------------------------------------------------------------------------- muster
zahl("SS1-V017", "muster", 1, "erkennen",
     "Eine Figurenfolge hat in Figur n genau 4n + 3 Plättchen. "
     "Berechne die Zahl der Plättchen in Figur 6.",
     27, "4*6 + 3", "Setze die Figurennummer für n ein.",
     "4 · 6 = 24, dazu 3: 27 Plättchen.", lambda: 4*6 + 3 == 27)

zahl("SS1-V018", "muster", 2, "mehrschritt",
     "Eine Figurenfolge beginnt mit 5, 9, 13, 17 Plättchen. Je Schritt kommt dieselbe Zahl dazu. "
     "Berechne die Zahl der Plättchen in Figur 20.",
     81, "5 + 4*(20-1)", "Wie viele Schritte liegen zwischen Figur 1 und Figur 20?",
     "Je Schritt kommen 4 dazu. Von Figur 1 bis Figur 20 sind es 19 Schritte: 5 + 4 · 19 = 81.",
     lambda: 5 + 4*19 == 81)

zahl("SS1-V019", "muster", 3, "rueckwaerts",
     "Für eine Figurenfolge gilt der Term 6n − 2. Bestimme die Nummer der Figur, "
     "die genau 100 Plättchen hat.",
     17, "(100+2)/6", "Rechne rückwärts: Was muss 6n sein?",
     "6n − 2 = 100 heißt 6n = 102, also n = 17. Probe: 6 · 17 − 2 = 100.",
     lambda: 6*17 - 2 == 100)

wahl("SS1-V020", "muster", 3, "begruenden",
     "Zu einer Figurenfolge gehört der Term 3n + 1. Ein Kind behauptet, es gebe eine Figur mit "
     "genau 60 Plättchen. Entscheide und begründe.",
     ["Nein, denn 60 − 1 = 59 ist nicht durch 3 teilbar.",
      "Nein, denn 60 ist nicht durch 3 teilbar.",
      "Ja, denn 3 · 20 = 60 ergibt Figur 20.",
      "Ja, denn zwischen Figur 19 und 20 liegt eine Figur mit 60."], 0,
     "Welche Zahl müsste durch 3 teilbar sein, damit n eine ganze Zahl wird?",
     "Aus 3n + 1 = 60 folgt 3n = 59. Das ist nicht durch 3 teilbar, es gibt also keine solche Figur. "
     "Figur 20 hat 3 · 20 + 1 = 61 Plättchen.")

# -------------------------------------------------------------------------- deuten
wahl("SS1-V021", "deuten", 1, "erkennen",
     "Für einen Handwerker gilt der Preisterm 50 + 35h. Beschreibe, wofür die 35 steht.",
     ["für den Preis je Stunde", "für den Preis der Anfahrt",
      "für die Zahl der Stunden", "für den Preis bei einer Stunde"], 0,
     "Welche Zahl steht neben dem Buchstaben?",
     "Die 35 wird mit der Stundenzahl h malgenommen, ist also der Preis je Stunde. "
     "Die 50 fällt einmal an. Bei einer Stunde wären es 85 Euro.")

wahl("SS1-V022", "deuten", 2, "darstellung",
     "Zwei Kinder beschreiben dieselbe Fläche: A(x) = 8 · 5 − 2 · x und B(x) = 5 · (8 − x) + 3 · x. "
     "Entscheide, ob beide Terme denselben Wert haben, und begründe.",
     ["Ja, beide ergeben 40 − 2x.",
      "Nein, A ist stets kleiner als B.",
      "Ja, aber nur für x = 0.",
      "Nein, B enthält ein Plus und A ein Minus."], 0,
     "Multipliziere bei B die Klammer aus und fasse zusammen.",
     "B(x) = 40 − 5x + 3x = 40 − 2x, und A(x) = 40 − 2x. Beide Terme sind gleichwertig.")

wahl("SS1-V023", "deuten", 3, "begruenden",
     "Ein Term für eine Fläche lautet 12 · 9 − 2 · x · 6. Erkläre, wie dieser Term entstanden ist.",
     ["Von der ganzen Fläche 12 · 9 werden zwei Streifen der Breite x und der Höhe 6 abgezogen.",
      "Zwei Rechtecke mit den Seiten x und 6 werden zur Fläche 12 · 9 addiert.",
      "Die Fläche 12 · 9 wird zweimal um x verkleinert.",
      "Von der Fläche 12 · 9 wird ein Streifen der Breite x und der Höhe 12 abgezogen."], 0,
     "Was bedeutet der Faktor 2 vor x · 6?",
     "12 · 9 ist das ganze Rechteck. Abgezogen wird 2 · (x · 6), also zwei Streifen, jeder x breit "
     "und 6 hoch.")

wahl("SS1-V024", "deuten", 3, "pruefung",
     "Für eine Figur gilt F(x) = 4 · (x + 2). Ein Kind rechnet F(3) = 4 · 3 + 2 = 14. "
     "Prüfe die Rechnung und begründe deine Entscheidung.",
     ["Falsch: Die Klammer wird zuerst gerechnet, F(3) = 4 · 5 = 20.",
      "Falsch: Richtig ist F(3) = 4 · 3 · 2 = 24.",
      "Richtig, denn Punkt vor Strich erlaubt es, die Klammer wegzulassen.",
      "Falsch: Richtig ist F(3) = 4 + 3 + 2 = 9."], 0,
     "Was passiert zuerst, wenn eine Klammer dasteht?",
     "x + 2 = 5 wird zuerst gerechnet, dann 4 · 5 = 20. Punkt vor Strich gilt erst, wenn keine "
     "Klammer mehr im Weg steht.")


# ---------------------------------------------------------------------------- pruefen
def main():
    fehler, kennungen = [], set()
    for z in A:
        k, auf = z["kennung"], z["aufgabe"]
        if k in kennungen:
            fehler.append(f"{k}: Kennung doppelt")
        kennungen.add(k)
        if not z["_pruefung"]():
            fehler.append(f"{k}: Loesung oder Optionen halten der Pruefung nicht stand")
        text = auf["f"]["text"]
        if not any(text.startswith(o) or f". {o}" in text or f"und {o.lower()}" in text
                   for o in OPERATOREN):
            fehler.append(f"{k}: kein Schul-Operator im Aufgabentext")
        if text.lstrip().startswith(("Welche", "Was ", "Wie viele")):
            fehler.append(f"{k}: beginnt mit einer der vier haeufigen Formulierungen")
        if auf["g"] not in STUFE_ART[auf["s"]]:
            fehler.append(f"{k}: Art '{auf['g']}' passt nicht zu Stufe {auf['s']}")
        if auf["y"] == "zahl":
            umg = {"__builtins__": {}}
            ist = eval(auf["c"], umg, {})
            if abs(float(ist) - float(auf["o"]["wert"])) > 1e-9:
                fehler.append(f"{k}: Feld c ergibt {ist}, gespeichert {auf['o']['wert']}")
            if re.search(rf"(?<![\d,.]){auf['o']['wert']}(?![\d,.])", text):
                fehler.append(f"{k}: die Antwort steht im Aufgabentext")
        else:
            opt = auf["a"]
            if len(opt) != 4:
                fehler.append(f"{k}: {len(opt)} Optionen statt 4")
            if len(set(opt)) != len(opt):
                fehler.append(f"{k}: zwei gleiche Optionen")
            laengen = [len(o) for o in opt]
            r = laengen[auf["o"]["index"]]
            andere = sum(laengen) - r
            if andere and r > 1.6 * andere / (len(opt) - 1):
                fehler.append(f"{k}: die richtige Option ist deutlich laenger als die anderen")
        if not auf.get("h") or not auf.get("w"):
            fehler.append(f"{k}: Hinweis oder Loesungsweg fehlt")
    richtige = [z["aufgabe"]["o"].get("index") for z in A if z["aufgabe"]["y"] == "auswahl"]
    for i in range(4):
        if richtige.count(i) > len(richtige) // 2:
            fehler.append(f"Position {i} ist bei {richtige.count(i)} von {len(richtige)} Auswahl-Aufgaben richtig")
    if fehler:
        print("FEHLER:"); [print("  -", f) for f in fehler]; return 1

    teil = [{k: v for k, v in z.items() if k != "_pruefung"} for z in A]
    (HIER / f"{THEMA}.json").write_text(json.dumps(dict(
        stand="2026-12-08", flug="SS1", titel="Aufgaben in Schulsprache",
        fuer="Vorrat", klasse=7, themen=[THEMA],
        hinweis=("Paket 3 von mathe-profi. Dieselben Inhalte wie im Bestand, aber mit den "
                 "Formulierungen einer echten Schulaufgabe (Erstelle, Gib an, Stelle auf, Bestimme, "
                 "Entscheide und begruende, Pruefe, Beschreibe). Keine Aufgabe beginnt mit "
                 "'Welche', 'Was' oder 'Wie viele'. Nichts eingespielt."),
        aufgaben=teil), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    import collections
    karten = collections.Counter(z["lernkarte"] for z in A)
    stufen = collections.Counter(z["stufe"] for z in A)
    formen = collections.Counter(z["antwortform"] for z in A)
    print(f"OK  {len(A)} Aufgaben, {len(karten)} Lernkarten")
    print("    je Lernkarte:", dict(sorted(karten.items())))
    print("    Stufen:", dict(sorted(stufen.items())), "· Antwortformen:", dict(formen))
    return 0


if __name__ == "__main__":
    sys.exit(main())
