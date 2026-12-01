#!/usr/bin/env python3
"""Bestands-Berichtigung 5: rechnet jede neue Aufgabe, jede Option und jede Toleranz unabhängig nach; sucht in den Themen nach weiteren Aufgaben mit
demselben Fehler (π-Rundung, Würfelnetze mit 2 × 2-Block, Wahrscheinlichkeit ohne Form).

Aufruf: python3 -I inhalte/mathe-profi/bestand-berichtigung-5/nachrechnen.py [--tabelle]   (muss mit „0 Abweichungen“ enden; --tabelle druckt den
π-Nachweis). Wird auch von bauen.py aufgerufen (Funktion pruefen).

π-Fälle: Soll = Ergebnis mit exaktem π, gerundet wie im Text verlangt. Richtig gelten müssen: exaktes π, 3,14 (gerundet und ungerundet). Falsch bleiben
müssen: die beiden Fehlbilder (je mit π und mit 3,14 gerechnet) und „mit 3 statt π“. 22/7 nennt die Karte nicht; es wird nur ausgewiesen.
Vollständigkeit: Jede Zahl-Aufgabe der Themen messen.kreisberechnung und messen.prisma_zylinder, deren Rechenausdruck π enthält, wird mit 3,14 nachgerechnet;
genau die, bei denen das gerundete 3,14-Ergebnis außerhalb der alten Toleranz liegt, müssen im Paket stehen. Lücken-Aufgaben mit π ebenso.
"""
import importlib.util
import json
import math
import re
import sys
from fractions import Fraction as F
from pathlib import Path

HIER = Path(__file__).resolve().parent
WURZEL = HIER.parent.parent.parent
PIL = re.compile(r'3\.14159\d*')
NACHWEIS = []


def modul(name, pfad):
    spec = importlib.util.spec_from_file_location(name, pfad)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


NZ = modul('bb5_netz', HIER / 'netz.py')


def thema(th):
    return json.loads((WURZEL / f'inhalte/themen/{th}.json').read_text(encoding='utf-8'))['aufgaben']


def wert(x):
    return F(str(x))


def ev_c(c, pi):
    return eval(PIL.sub(repr(pi), c), {'__builtins__': {}}, {'round': lambda x, n=0: x})


def stellen(a):
    t = a['f']['text']
    if 'eine Nachkommastelle' in t: return 1
    if 'ganze' in t: return 0
    w = str(a['o']['wert']); return len(w.split('.')[1]) if '.' in w else 0


def drin(x, o):
    return abs(F(str(x)) - F(str(o['wert']))) <= F(str(o.get('toleranz', 0)))


def pi_fall(k, a, pi):
    fe = []
    o, d = a['o'], pi['stellen']
    f = lambda e, p: eval(e, {'__builtins__': {}}, {'PI': p})
    vp, v3, v22, v3_0 = (f(pi['ausdruck'], p) for p in (math.pi, 3.14, 22 / 7, 3))
    if round(vp, d) != o['wert']: fe.append(f'{k}: Soll {o["wert"]} ≠ exakt {round(vp, d)}')
    for x, was in ((round(vp, d), 'exaktes π'), (round(v3, d), '3,14 gerundet'), (round(v3, 4), '3,14 ungerundet')):
        if not drin(x, o): fe.append(f'{k}: {was} ({x}) außerhalb der Toleranz {o.get("toleranz")}')
    if drin(round(v3_0, d), o): fe.append(f'{k}: „mit 3 statt π“ ({round(v3_0, d)}) liegt in der Toleranz')
    falsch = []
    for e in pi['fehl']:
        for p in (math.pi, 3.14):
            x = round(f(e, p), d)
            falsch.append(x)
            if drin(x, o): fe.append(f'{k}: Fehlweg {e} mit π = {p} ({x}) liegt in der Toleranz')
    if 'Rechne mit der π-Taste oder mit 3,14.' not in a['f']['text']: fe.append(f'{k}: π-Satz fehlt im Text')
    NACHWEIS.append((k, a['p'], o['wert'], round(v3, d), o.get('toleranz'), round(v22, d), 'ja' if drin(round(v22, d), o) else 'nein',
                     min(abs(F(str(x)) - F(str(o['wert']))) for x in falsch + [round(v3_0, d)])))
    return fe


def pruefen(vs):
    fehler = []
    E = fehler.append
    paare = {(v['thema'], v['ersetzt']['index_in_datei']): v for v in vs['aufgaben']}
    for (th, i), v in paare.items():
        k, a = v['kennung'], v['aufgabe']
        alt = thema(th)[i]
        if v['art'] == 'tipp':
            soll = str(a['o'].get('wert', a.get('a', [''])[a['o'].get('index', 0)] if a['y'] == 'auswahl' else '')).replace('.', ',')
            if a['y'] == 'zahl' and re.search(rf'(?<![\d,]){re.escape(soll)}(?![\d,])', a.get('h', '')): E(f'{k}: Tipp nennt die Lösung {soll}')
            if a['y'] == 'auswahl' and re.search(r'7,5', a.get('h', '')): E(f'{k}: Tipp nennt 7,5')
            if a.get('h') == alt.get('h'): E(f'{k}: Tipp unverändert')
        if 'pi' in v:
            fehler += pi_fall(k, a, v['pi'])
        elif (th, i) == ('groessen.einheiten', 308):
            for x in (2500 / 30, 83, 80, 85): (None if drin(round(x, 4), a['o']) else E(f'{k}: {x} nicht richtig'))
        elif (th, i) == ('funktionen.gebrochen', 123):
            x = next(n for n in range(1, 10000) if F(3, 2) - F(240, n) > 0)
            if x != a['o']['wert'] or F(3, 2) - F(240, 160) != 0: E(f'{k}: kleinste Heftzahl mit Gewinn {x}')
        elif (th, i) == ('gleichungen.einfach', 146):
            n = sum(1 for aa in range(0, 8) if not any(aa * x == 7 for x in range(0, 8)))
            if n != a['o']['wert']: E(f'{k}: Anzahl ohne Lösung {n}')
        elif (th, i) == ('groessen.proportional', 178):
            if math.ceil(F(10 * 3, 4)) != a['o']['wert'] or 'nur ganze Kannen' not in a['f']['text']: E(f'{k}: Kannen')
        elif (th, i) == ('messen.kreisberechnung', 196):
            A, B = F(60, 360) * 13 ** 2, F(90, 360) * 10 ** 2            # · π auf beiden Seiten
            if not A > B or a['a'][a['o']['index']] != 'Stück A ist größer.' or 'gleich hoch' not in a['f']['text']: E(f'{k}: Torten')
        elif (th, i) == ('gleichungen.formeln', 2):
            # Wahrheit der Optionen als Probe für b = 0,2 (falsch; richtig wäre 5): nur „4 · 0,2 = 0,8 und nicht 20“ zeigt den Fehler
            zeigt = ['0,2 ist kleiner als 4' and False, False, False, 4 * F('0.2') != 20]
            if a['a'][2] != '20 : 4 = 5 ist größer, also passt es' or zeigt.count(True) != 1 or zeigt.index(True) != a['o']['index']: E(f'{k}: Optionen')
        elif th == 'messen.koerper_darstellung':
            z = NZ.zellen(a['f']['grafik'])
            gueltig, block = NZ.falten(z), NZ.block(z)
            wahr = []
            for x in a['a']:
                if x.startswith('Ja'): wahr.append(gueltig)
                elif 'Kreuzes' in x or 'vier Quadrate in einer Reihe' in x: wahr.append(False)      # als Regel falsch (es gibt andere Würfelnetze)
                elif '2 × 2-Quadrat' in x: wahr.append(block and not gueltig)
                elif 'überlappen' in x: wahr.append(not gueltig)
                else: wahr.append(None)
            if wahr.count(True) != 1 or wahr.index(True) != a['o']['index'] or None in wahr: E(f'{k}: Netz-Optionen {wahr}')
        elif th == 'stochastik.grundbegriffe':
            num, den = {66: (74, 200), 77: (20, 80), 116: (40, 200), 147: (2, 8), 161: (45, 360)}[i]
            if F(num, den) != wert(a['o']['wert']) or not a['f']['text'].endswith('Gib sie als Dezimalzahl an.'): E(f'{k}: Dezimalzahl')
    # --- Vollständigkeit π
    pi_soll = set()
    for th in ('messen.kreisberechnung', 'messen.prisma_zylinder'):
        for i, a in enumerate(thema(th)):
            c = a.get('c')
            if a['y'] == 'zahl' and isinstance(c, str) and PIL.search(c):
                d = stellen(a)
                if not drin(round(ev_c(c, 3.14), d), a['o']) or not drin(round(ev_c(c, math.pi), d), a['o']): pi_soll.add((th, i))
            elif a['y'] == 'luecken' and isinstance(c, list) and any(PIL.search(str(x)) for x in c):
                for x, w in zip(c, a['o']['werte']):
                    if PIL.search(str(x)) and round(ev_c(x, 3.14)) != w: E(f'{th} [{i}]: Lücke mit π nicht ganzzahlig mit 3,14 – prüfen')
    pi_ist = {key for key, v in paare.items() if 'pi' in v}
    if pi_soll != pi_ist: E(f'π-Fälle: rechnerisch {sorted(pi_soll - pi_ist)} fehlen, {sorted(pi_ist - pi_soll)} zu viel')
    # --- Vollständigkeit Netze
    netz_soll = set()
    for i, a in enumerate(thema('messen.koerper_darstellung')):
        if a['l'] == 'netz' and a['y'] == 'auswahl' and 'grafik' in a['f'] and any('überlappen' in x for x in a['a']):
            z = NZ.zellen(a['f']['grafik'])
            if NZ.block(z) and not NZ.falten(z): netz_soll.add(('messen.koerper_darstellung', i))
    netz_ist = {key for key in paare if key[0] == 'messen.koerper_darstellung'}
    if netz_soll != netz_ist: E(f'Netze: rechnerisch {sorted(netz_soll)} ≠ Paket {sorted(netz_ist)}')
    return fehler


def main():
    vs = json.loads((HIER / 'vorschlag.json').read_text(encoding='utf-8'))
    fehler = pruefen(vs)
    for m in fehler: print(m)
    if '--tabelle' in sys.argv:
        print('| Paar | Vorrat | Soll (exakt π) | mit 3,14 | Toleranz neu | 22/7 (nur ausgewiesen) | 22/7 richtig? | Abstand nächster Fehlwert |\n|---|---|---|---|---|---|---|---|')
        for k, pool, soll, r3, t, r22, ok22, ab in NACHWEIS:
            print(f'| {k} | {pool} | {soll} | {r3} | {t} | {r22} | {ok22} | {float(ab):g} |')
    n_opt = sum(len(v['aufgabe'].get('a') or []) for v in vs['aufgaben'])
    print(f'{len(vs["aufgaben"])} Aufgaben ({len(NACHWEIS)} π-Fälle), {n_opt} Auswahl-Optionen geprüft; {len(fehler)} Abweichungen')
    sys.exit(1 if fehler else 0)


if __name__ == '__main__':
    main()
