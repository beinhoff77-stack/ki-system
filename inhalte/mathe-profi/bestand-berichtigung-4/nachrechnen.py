#!/usr/bin/env python3
"""Bestands-Berichtigung 4: rechnet JEDE Option und jede Lösung der 13 neuen Aufgaben unabhängig nach (eigener Vergleichs-Leser, Brüche exakt).

Aufruf: python3 -I inhalte/mathe-profi/bestand-berichtigung-4/nachrechnen.py   (liest vorschlag.json; muss mit „0 Abweichungen“ enden)
Wird auch von bauen.py aufgerufen (Funktion pruefen).

Was geprüft wird:
  Auftragspunkt 1 (Karte umdrehen): Jede Option „X < Y“, „X > Y“, „X = Y“ wird gelesen und ausgewertet. Genau eine Option ist wahr, und es ist die
    Lösung. Die richtige Option ist zusätzlich aus der Aufgabe selbst gerechnet (a·k bzw. a : k, Zeichen umgedreht). Beim Vorgänger waren es genau zwei
    wahre Optionen (Nachweis des Fehlers). Dazu werden ALLE Aufgaben des Themas gleichungen.ungleichungen gelesen, deren Optionen nur aus solchen
    Vergleichen bestehen: In der Karte umdrehen darf außer den acht ersetzten Vorgängern keine mit ≠ 1 wahrer Option übrig sein.
  Auftragspunkt 2 (Taxi): Preis 4 + 2x für Strecken x ≥ 0 (viele Werte, auch Bruchteile): genau eine Option trifft zu.
  Auftragspunkt 3 (Aufzug): größtes k mit 73 + 10k ≤ 400 exakt = 32,7; 32,8 ist zu schwer; keine Toleranz mehr.
  Auftragspunkt 4 (Übernachtung): größte ganze Personenzahl n mit 40 + 18n ≤ 410 durch Probieren.
  Auftragspunkt 5 (Wanderung): ab 2 h gleichmäßig -> Stand nach 5 h; die Angaben nach 2 h und 3 h passen zur Rate.
  Auftragspunkt 6 (Intervall): Jede Option wird als Aussage über die Schreibweise von −9 ≤ x ≤ 6 gelesen (Klammern an Probezahlen ausgewertet).
"""
import json
import re
import sys
from fractions import Fraction as F
from pathlib import Path

HIER = Path(__file__).resolve().parent
WURZEL = HIER.parent.parent.parent

VERGLEICH = re.compile(r'^\s*(−?\d+)\s*([<>=])\s*(−?\d+)\s*$')


def zahl(s):
    return F(int(s.replace('−', '-')))


def wahr(option):
    """Wahrheitswert einer Option „X rel Y“ (None, wenn die Option kein reiner Zahlvergleich ist)."""
    m = VERGLEICH.match(option)
    if not m: return None
    x, rel, y = zahl(m.group(1)), m.group(2), zahl(m.group(3))
    return {'<': x < y, '>': x > y, '=': x == y}[rel]


def aufgabe_lesen(text):
    """„Es gilt a < b. Multipliziere beide Seiten mit (k). …“ bzw. „Teile beide Seiten durch (k).“ -> (a, b, k, art)."""
    m = re.match(r'Es gilt (−?\d+) < (−?\d+)\. (Multipliziere beide Seiten mit|Teile beide Seiten durch) \((−?\d+)\)\. Was stimmt dann\?$', text)
    assert m, text
    return zahl(m.group(1)), zahl(m.group(2)), zahl(m.group(4)), ('mal' if m.group(3).startswith('Multipl') else 'teile')


def fmt(x):
    assert x.denominator == 1, x
    return f'−{-x.numerator}' if x < 0 else str(x.numerator)


def umdrehen(k, a_neu, o, alt_a):
    fehler = []
    a, b, f, art = aufgabe_lesen(k['aufgabe']['f']['text'])
    p, q = (a * f, b * f) if art == 'mal' else (a / f, b / f)
    richtig = f'{fmt(p)} > {fmt(q)}'
    werte = [wahr(x) for x in a_neu]
    if None in werte: fehler.append(f'{k["kennung"]}: Option ist kein Zahlvergleich')
    if werte.count(True) != 1: fehler.append(f'{k["kennung"]}: {werte.count(True)} wahre Optionen {a_neu}')
    if a_neu[o['index']] != richtig or werte[o['index']] is not True: fehler.append(f'{k["kennung"]}: Lösung {a_neu[o["index"]]} ≠ gerechnet {richtig}')
    if [wahr(x) for x in alt_a].count(True) != 2: fehler.append(f'{k["kennung"]}: Vorgänger hatte nicht genau zwei wahre Optionen')
    if len({len(x) for x in a_neu}) and max(map(len, a_neu)) - min(map(len, a_neu)) > 4: fehler.append(f'{k["kennung"]}: Optionen ungleich lang {a_neu}')
    return fehler


def taxi(k, opts, o):
    xs = [F(n, 4) for n in range(0, 401)]                       # Strecken 0 km bis 100 km in Vierteln
    preise = [4 + 2 * x for x in xs]
    urteil = [all(0 <= p <= 4 for p in preise),                 # „liegt immer zwischen 0 € und 4 €“
              all(p == 6 for p in preise),                      # „ist immer 6 €“
              min(preise) == 4 and all(p >= 4 for p in preise),  # „mindestens 4 €“ (und 4 € kommt vor)
              F(2) in preise or F(0) in preise]                 # „Richtig.“ = jeder Betrag ab 0 € möglich -> 0 € bzw. 2 € müsste vorkommen
    assert opts[0].startswith('Falsch: Der Preis liegt immer zwischen 0 € und 4 €') and opts[1].startswith('Falsch: Der Preis ist immer 6 €')
    assert opts[2].startswith('Falsch: Der Preis ist mindestens 4 €') and opts[3] == 'Richtig.'
    f = []
    if urteil.count(True) != 1 or urteil.index(True) != o['index']: f.append(f'{k["kennung"]}: Taxi-Optionen {urteil}')
    return f


def main_pruefen(vs):
    themen = {}
    fehler = []
    for k in vs['aufgaben']:
        er, a = k['ersetzt'], k['aufgabe']
        th = themen.setdefault(er['thema'], json.loads((WURZEL / er['datei']).read_text(encoding='utf-8'))['aufgaben'])
        alt = th[er['index_in_datei']]
        g = k['gruppe']
        if g == '1':
            fehler += umdrehen(k, a['a'], a['o'], alt['a'])
        elif g == '2':
            fehler += taxi(k, a['a'], a['o'])
        elif g == '3':
            grenze = F(400 - 73, 10)
            if F(str(a['o']['wert'])) != grenze or 'toleranz' in a['o']: fehler.append(f'{k["kennung"]}: Lösung {a["o"]} ≠ {grenze} ohne Toleranz')
            if not 73 + 10 * F('32.8') > 400 or not 73 + 10 * grenze <= 400: fehler.append(f'{k["kennung"]}: Grenze falsch')
            if 'toleranz' not in alt['o'] or F(str(alt['o']['wert'])) + F(str(alt['o']['toleranz'])) != F('32.8'): fehler.append(f'{k["kennung"]}: Vorgänger anders als gemeldet')
        elif g == '4':
            n = max(n for n in range(0, 100) if 40 + 18 * n <= 410)
            if n != a['o']['wert']: fehler.append(f'{k["kennung"]}: Personen {n} ≠ {a["o"]["wert"]}')
            if 'eine Nacht' not in a['f']['text']: fehler.append(f'{k["kennung"]}: Zahl der Nächte fehlt')
        elif g == '5':
            rate = F(11 - 8, 3 - 2)
            if 8 + rate * (5 - 2) != a['o']['wert'] or 8 + rate * (3 - 2) != 11: fehler.append(f'{k["kennung"]}: Wanderung')
        elif g == '6':
            soll = {-9: True, 6: True, 0: True, -10: False, 7: False}

            def menge(s):
                m = re.search(r'([\[\]])(−?\d+); (−?\d+)([\[\]])', s)
                l, r = int(m.group(2).replace('−', '-')), int(m.group(3).replace('−', '-'))
                return {x: (l < x or (x == l and m.group(1) == '[')) and (x < r or (x == r and m.group(4) == ']')) for x in soll}
            gezeigt = menge(a['f']['text'])
            urteil = []
            for opt in a['a']:
                if opt == 'Richtig.': urteil.append(gezeigt == soll)
                else: urteil.append(gezeigt != soll and menge(opt) == soll)
            if urteil.count(True) != 1 or urteil.index(True) != a['o']['index']: fehler.append(f'{k["kennung"]}: Intervall-Optionen {urteil}')
            if 'beide Klammern' not in a['a'][a['o']['index']]: fehler.append(f'{k["kennung"]}: richtige Option nennt nicht beide Klammern')
            links, rechts = gezeigt[-9] == soll[-9], gezeigt[6] == soll[6]
            if links or rechts: fehler.append(f'{k["kennung"]}: nicht beide Klammern falsch')
    # Vollständigkeit: alle reinen Vergleichs-Aufgaben der Karte umdrehen (nach dem Ersetzen)
    ersetzt = {k['ersetzt']['index_in_datei'] for k in vs['aufgaben'] if k['thema'] == 'gleichungen.ungleichungen' and k['gruppe'] == '1'}
    th = json.loads((WURZEL / 'inhalte/themen/gleichungen.ungleichungen.json').read_text(encoding='utf-8'))['aufgaben']
    gefunden = set()
    for i, a in enumerate(th):
        if a['y'] != 'auswahl' or not all(wahr(x) is not None for x in a['a']): continue
        n = [wahr(x) for x in a['a']].count(True)
        if n != 1 or [wahr(x) for x in a['a']].index(True) != a['o']['index']:
            gefunden.add(i)
            if i not in ersetzt: fehler.append(f'gleichungen.ungleichungen [{i}] ({a["l"]}): {n} wahre Optionen, nicht im Paket')
        if 'Was stimmt dann?' in a['f']['text'] and i not in ersetzt: fehler.append(f'gleichungen.ungleichungen [{i}]: gleich gebaut, nicht im Paket')
    if gefunden != ersetzt: fehler.append(f'Vorgänger mit Fehler {sorted(gefunden)} ≠ Paket {sorted(ersetzt)}')
    return fehler


pruefen = main_pruefen


def main():
    vs = json.loads((HIER / 'vorschlag.json').read_text(encoding='utf-8'))
    fehler = main_pruefen(vs)
    for m in fehler: print(m)
    n_opt = sum(len(k['aufgabe']['a']) for k in vs['aufgaben'] if k['aufgabe']['y'] == 'auswahl')
    print(f'{len(vs["aufgaben"])} Aufgaben, {n_opt} Auswahl-Optionen einzeln nachgerechnet; {len(fehler)} Abweichungen')
    sys.exit(1 if fehler else 0)


if __name__ == '__main__':
    main()
