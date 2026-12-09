#!/usr/bin/env python3
"""Vergleicht zwei Fassungen von Themen-Dateien Aufgabe für Aufgabe.

Zweck: beim Nachbessern sichtbar machen, welche Aufgaben sich geändert haben
und in welchem Feld – damit man eingespielte von zurückgehaltenen Aufgaben
trennen kann, statt den Rohtext-Diff zu lesen.

Aufruf:
    python3 fassungsvergleich.py <ordner-alt> <ordner-neu>

Beide Ordner enthalten Themen-Dateien im Format inhalte/themen/*.json.
Schlüssel ist das Feld "kennung" der Aufgabe.
"""
import glob
import json
import os
import sys

FELDER_AUFGABE = ("f", "a", "o", "c", "h", "w", "s", "g", "y")
FELDER_OBEN = ("fehlbilder", "regel", "stufe", "typ", "antwortform", "lernkarte")


def lade(ordner):
    aus = {}
    for pfad in sorted(glob.glob(os.path.join(ordner, "*.json"))):
        with open(pfad, encoding="utf-8") as f:
            daten = json.load(f)
        for aufgabe in daten.get("aufgaben", []):
            kennung = aufgabe["kennung"]
            if kennung in aus:
                raise SystemExit(f"Kennung doppelt: {kennung}")
            aus[kennung] = aufgabe
    return aus


def text(wert):
    return json.dumps(wert, ensure_ascii=False, sort_keys=True)


def main():
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    alt, neu = lade(sys.argv[1]), lade(sys.argv[2])
    print(f"alt: {len(alt)} Aufgaben, neu: {len(neu)} Aufgaben\n")

    gleich = 0
    for kennung in sorted(set(alt) | set(neu)):
        if kennung not in alt:
            print(f"{kennung}: nur in neu")
            continue
        if kennung not in neu:
            print(f"{kennung}: nur in alt")
            continue
        a, n = alt[kennung], neu[kennung]
        geaendert = [f for f in FELDER_OBEN if text(a.get(f)) != text(n.get(f))]
        geaendert += [
            "aufgabe." + f
            for f in FELDER_AUFGABE
            if text(a["aufgabe"].get(f)) != text(n["aufgabe"].get(f))
        ]
        if geaendert:
            print(f"{kennung}: " + ", ".join(geaendert))
        else:
            gleich += 1
    print(f"\nunverändert: {gleich}")


if __name__ == "__main__":
    main()
