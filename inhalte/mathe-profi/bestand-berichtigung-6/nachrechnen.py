#!/usr/bin/env python3
"""Bestands-Berichtigung 6: rechnet jede neue Aufgabe, jede Toleranz und jeden Fehlwert unabhängig nach und prüft die Vollständigkeit.

Aufruf: python3 -I inhalte/mathe-profi/bestand-berichtigung-6/nachrechnen.py [--tabelle]   (muss mit „0 Abweichungen“ enden; --tabelle druckt den
Toleranz-Nachweis). Wird auch von bauen.py aufgerufen (Funktion pruefen).

π-Fälle: Soll = Ergebnis mit π-Taste, gerundet wie im Text verlangt. Richtig gelten müssen: π-Taste, 3,14 und jeder Weg mit gerundeten
Zwischenergebnissen (inhalt.py, pi.wege), je gerundet und ungerundet. Falsch bleiben müssen: alle Fehlbilder (mit π und mit 3,14) und „mit 3 statt π“.
Die Toleranz muss die kleinste Rundungsstufe sein, die alle richtigen Wege einschließt (so eng wie möglich). 22/7 nennt keine Karte; nur ausgewiesen.
Grenzfälle (T3): keine Toleranz; jeder richtige Weg (π-Taste und 3,14) ergibt, in der verlangten Richtung gerundet, genau den Sollwert; Fehlbilder ≠ Soll.
Vollständigkeit: T7_PI und T3_TOLERANZ von tools/aufgaben_technik.py (Lauf über die Themen-Dateien) = dieses Paket + BB4/BB5 (dort berichtigt oder live
schon gesperrt); dazu die von Hand nachgerechneten „nicht entscheidbaren“ T7-Aufgaben (inhalt.py, HAND): π-Taste und 3,14 je in der alten Toleranz,
sonst gehört die Aufgabe ins Paket.
"""
import glob
import importlib.util
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

HIER = Path(__file__).resolve().parent
WURZEL = HIER.parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
NACHWEIS = []


def modul(name, pfad):
    spec = importlib.util.spec_from_file_location(name, pfad)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


M = modul('bb6_inhalt_nr', HIER / 'inhalt.py')
ev, R = M.ev, M.R


def thema(th):
    return json.loads((WURZEL / f'inhalte/themen/{th}.json').read_text(encoding='utf-8'))['aufgaben']


def drin(x, o):
    return abs(F(str(x)) - F(str(o['wert']))) <= F(str(o.get('toleranz', 0)))


def pi_fall(k, a, alt, pi):
    fe = []
    o, d = a['o'], pi['stellen']
    vp = ev(pi['ausdruck'], math.pi)
    if round(vp, d) != o['wert']: fe.append(f'{k}: Soll {o["wert"]} ≠ π-Taste {round(vp, d)}')
    richtig = []
    for w in [pi['ausdruck']] + pi['wege']:
        for p in (math.pi, 3.14):
            v = ev(w, p); richtig += [(v, f'{w} mit {p}'), (round(v, d), f'{w} mit {p}, gerundet')]
    for x, was in richtig:
        if not drin(round(x, 6), o): fe.append(f'{k}: richtiger Weg {was} ({x:.4f}) außerhalb der Toleranz {o.get("toleranz")}')
    step = F(1, 10 ** d)
    weiter = max(abs(F(str(round(x, 6))) - F(str(o['wert']))) for x, _ in richtig)
    if F(str(o.get('toleranz', 0))) - step >= weiter: fe.append(f'{k}: Toleranz {o.get("toleranz")} enger möglich ({float(weiter):g})')
    falsch = [(round(ev('*'.join(['3' if t == 'PI' else t for t in [pi['ausdruck']]]).replace('PI', '3'), 3), d), 'mit 3 statt π')]
    falsch[0] = (round(ev(pi['ausdruck'], 3), d), 'mit 3 statt π')
    for e in pi['fehl']:
        for p in (math.pi, 3.14):
            falsch.append((round(ev(e, p), d), f'Fehlweg {e} mit {p}'))
    for x, was in falsch:
        if drin(x, o): fe.append(f'{k}: {was} ({x}) liegt in der Toleranz')
    if M.PI_SATZ not in a['f']['text']: fe.append(f'{k}: π-Satz fehlt im Text')
    if F(str(o.get('toleranz', 0))) > 5: fe.append(f'{k}: Toleranz {o.get("toleranz")} über ±5 (Vorgabe: Zahlen verkleinern)')
    ab = min(abs(F(str(x)) - F(str(o['wert']))) for x, _ in falsch)
    naechst = min(falsch, key=lambda xw: abs(F(str(xw[0])) - F(str(o['wert']))))
    NACHWEIS.append((k, a['p'], o['wert'], round(ev(pi['ausdruck'], 3.14), d), float(weiter), o.get('toleranz'), round(ev(pi['ausdruck'], 22 / 7), d),
                     'ja' if drin(round(ev(pi['ausdruck'], 22 / 7), d), o) else 'nein', float(ab), naechst[1]))
    return fe


def grenz_fall(k, a, g, fbs):
    fe = []
    o, d = a['o'], g['stellen']
    if 'toleranz' in o: fe.append(f'{k}: Grenzfall mit Toleranz {o["toleranz"]}')
    rnd = {'normal': lambda v: round(v, d), 'auf': lambda v: math.ceil(round(v * 10 ** d, 9)) / 10 ** d,
           'ab': lambda v: math.floor(round(v * 10 ** d, 9)) / 10 ** d}[g['richtung']]
    for w in g['wege']:
        for p in ((math.pi, 3.14) if 'PI' in w else (math.pi,)):
            x = round(rnd(ev(w, p)), d)
            if x != o['wert']: fe.append(f'{k}: Weg {w} mit {p} ergibt {x} ≠ Soll {o["wert"]}')
    for f in fbs:
        if F(str(f['antwort'])) == F(str(o['wert'])): fe.append(f'{k}: Fehlbild = Soll')
    NACHWEIS.append((k, a['p'], o['wert'], '–', 0, 'keine', '–', '–', float(min(abs(F(str(f['antwort'])) - F(str(o['wert']))) for f in fbs)),
                     f'Grenze, Rundung {g["richtung"]}'))
    return fe


def technik():
    """T7_PI und T3_TOLERANZ über alle Themen-Dateien mit den Regeln von tools/aufgaben_technik.py."""
    AT = modul('aufgaben_technik_bb6', WURZEL / 'tools/aufgaben_technik.py')
    t7, t3, t7_nicht = set(), set(), set()
    for f in sorted(glob.glob(str(WURZEL / 'inhalte/themen/*.json'))):
        th = Path(f).stem
        for i, a in enumerate(json.loads(Path(f).read_text(encoding='utf-8'))['aufgaben']):
            st, t = AT.t7(a)
            if t and t[0] == 'T7_PI': t7.add((th, i))
            if st == 'nicht': t7_nicht.add((th, i))
    import subprocess
    out = subprocess.run([sys.executable, '-I', str(WURZEL / 'tools/aufgaben_technik.py'), '--ohne-bestehende', '--regel', 'T3_TOLERANZ'],
                         capture_output=True, text=True, cwd=str(WURZEL)).stdout
    for z in out.splitlines():
        s = json.loads(z)['schluessel']
        if s.startswith('T:'): t3.add((s[2:].split('#')[0], int(s.split('#')[1])))
    return t7, t3, t7_nicht


def frueher():
    """(thema, index) der Themen-Vorgänger von BB1–BB5 (Paare, nur sperren, entfallen)."""
    out = set()
    for p in sorted(glob.glob(str(WURZEL / 'inhalte/mathe-profi/bestand-berichtigung-[1-5]/vorschlag.json'))):
        v = json.loads(Path(p).read_text(encoding='utf-8'))
        for x in v['aufgaben'] + v.get('nur_sperren', []):
            er = x['ersetzt']
            if er.get('datei', '').startswith('inhalte/themen/'): out.add((er['datei'][15:-5], er['index_in_datei']))
        for x in v.get('entfallen', []): out.add((x['thema'], x['index_in_datei']))
    return out


def pruefen(vs):
    fehler = []
    E = fehler.append
    NACHWEIS.clear()
    paare = {(v['thema'], v['ersetzt']['index_in_datei']): v for v in vs['aufgaben']}
    for (th, i), v in sorted(paare.items()):
        a, alt = v['aufgabe'], thema(th)[i]
        if 'pi' in v: fehler += pi_fall(v['kennung'], a, alt, v['pi'])
        elif 'grenze' in v: fehler += grenz_fall(v['kennung'], a, v['grenze'], v['fehlbilder'])
        else: E(f'{v["kennung"]}: weder π-Fall noch Grenzfall')
    # --- Vollständigkeit
    t7, t3, t7_nicht = technik()
    alt = frueher()
    weg = {(x['thema'], x['index_in_datei']) for x in vs.get('entfallen', [])}        # live schon gesperrt (Stufe 2)
    pi_ist = {key for key, v in paare.items() if 'pi' in v} | {x for x in weg if x not in t3}
    gr_ist = {key for key, v in paare.items() if 'grenze' in v} | {x for x in weg if x in t3}
    hand_extra = {('raum.pyramide_kegel_kugel', 232)}
    if t7 - alt != pi_ist - hand_extra: E(f'T7_PI: fehlen {sorted(t7 - alt - pi_ist)}, zu viel {sorted(pi_ist - hand_extra - t7)}')
    if t3 - alt != gr_ist: E(f'T3: fehlen {sorted(t3 - alt - gr_ist)}, zu viel {sorted(gr_ist - t3)}')
    # --- von Hand: „nicht entscheidbar“ mit gerundeter fertiger Zahl
    for th, faelle in M.HAND.items():
        A = thema(th)
        for i, (e, d) in faelle.items():
            a = A[i]
            if (th, i) not in t7_nicht: E(f'HAND {th} #{i}: nicht (mehr) „nicht entscheidbar“')
            for p, was in ((math.pi, 'π-Taste'), (3.14, '3,14')):      # beide Wege müssen in der alten Toleranz liegen (Soll mit π oder mit 3,14 gerechnet)
                if not drin(round(ev(e, p), d), a['o']) and (th, i) not in paare and (th, i) not in alt:
                    E(f'HAND {th} #{i}: mit {was} {round(ev(e, p), d)} außerhalb der Toleranz {a["o"].get("toleranz", 0)} um {a["o"]["wert"]} – gehört ins Paket')
    return fehler


def main():
    vs = json.loads((HIER / 'vorschlag.json').read_text(encoding='utf-8'))
    fehler = pruefen(vs)
    for m in fehler: print(m)
    if '--tabelle' in sys.argv:
        print('| Paar | Vorrat | Soll | mit 3,14 | weitester richtiger Weg | Toleranz neu | 22/7 | 22/7 richtig? | Abstand nächster Fehlwert | nächster Fehlwert |\n'
              '|---|---|---|---|---|---|---|---|---|---|')
        for z in NACHWEIS:
            print('| ' + ' | '.join(str(x) for x in z) + ' |')
    print(f'{len(vs["aufgaben"])} Aufgaben ({sum(1 for v in vs["aufgaben"] if "pi" in v)} π-Fälle, {sum(1 for v in vs["aufgaben"] if "grenze" in v)} '
          f'Grenzfälle), {sum(len(f) for f in M.HAND.values())} von Hand nachgerechnet; {len(fehler)} Abweichungen')
    sys.exit(1 if fehler else 0)


if __name__ == '__main__':
    main()
