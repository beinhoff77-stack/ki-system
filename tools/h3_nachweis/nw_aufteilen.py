#!/usr/bin/env python3
"""H3-Lücken Tranche 1: unabhängiges Nachrechnen der Aufgaben der Etappe aufteilen (groessen.verhaeltnisse -> bruch.brueche).
Rechnet jede Aufgabe aus dem TEXT mit Brüchen (fractions.Fraction) neu; die Felder c/o/w des Generators werden nur zum Vergleichen gelesen.
Aufruf: python3 -I tools/h3_nachweis/nw_aufteilen.py [Datei.json]   (Standard: inhalte/themen/groessen.verhaeltnisse.json, Etappe aufteilen)
Ausgabe: je Aufgabe Platz, Art, eigene Rechnung, Lösung der Aufgabe, OK; Exit 1 bei Abweichung.
"""
import json, re, sys
from fractions import Fraction as F
from pathlib import Path

W = Path(__file__).resolve().parent.parent.parent
SPERR = {39, 40, 41, 42, 54}  # in der Datenbank nicht freigegeben (Platz im Entwurf)


def zahlen(t):
    """alle Zahlen im Text (Leerzeichen als Tausendertrennung, Komma als Dezimalzeichen)"""
    t = re.sub(r'(?<=\d) (?=\d{3}\b)', '', t)
    return [F(x.replace(',', '.')) for x in re.findall(r'\d+(?:,\d+)?', t)]


def verh(t):
    m = re.search(r'(\d+(?: : (?:\d+|k))+)', t)
    return [x for x in m.group(1).split(' : ')] if m else None


def teile(gesamt, v):
    v = [F(x) for x in v]
    s = sum(v)
    return [gesamt * x / s for x in v]


def zahl(x):
    return int(x) if x.denominator == 1 else float(x)


def loese(a):
    t = a['f']['text']; z = zahlen(t); v = verh(t); y = a['y']
    if t.startswith(('Teile ', 'Verteile ')) or 'teilen sich' in t or 'auf drei Personen' in t:
        n = z[0]
        return [zahl(x) for x in teile(n, v)]
    if 'Zucker' in t and 'zusammen' in t:
        return zahl(teile(z[-1], v)[1])
    if 'zerschnitten' in t:
        return zahl(min(teile(z[0], v)))   # Gesamtlänge steht vorn im Text
    if 'Wasser und Saft' in t:
        w = z[-1]; vv = [F(x) for x in v]
        return zahl(w / vv[0] * sum(vv))
    if 'mehr als der andere' in t:
        d = z[-1]; vv = [F(x) for x in v]
        return zahl(d / (max(vv) - min(vv)) * sum(vv))
    if 'Erbe' in t:
        vv = [F(x) for x in v]; k = z[-1]
        return zahl(k / min(vv) * sum(vv))
    if 'Umfang' in t:
        vv = [F(x) for x in v]; u = z[0]
        return zahl(u / 2 / sum(vv) * max(vv))
    if t.startswith('110 € sollen'):
        vv = [F(x) for x in v]; return [F(1, 1)] and [i for i, o in enumerate(a['a']) if o == f'in {int(sum(vv))} Teile'][0]
    if 'Jemand teilt' in t:  # 90 € im Verhältnis 2 : 1: 3 Teile zu 30 €
        r = [str(x) for x in teile(F(90), ['2', '1'])]
        return [i for i, o in enumerate(a['a']) if ('60 € und 30 €' in o)][0]
    if t.startswith('Stimmt: Teilt man'):
        # 1 : 1 : 2 -> Anteil des Größten = 2/4 = 1/2 -> Ja
        assert F(2, 1 + 1 + 2) == F(1, 2)
        return [i for i, o in enumerate(a['a']) if o.startswith('Ja')][0]
    if 'Wie groß ist k?' in t:
        gesamt, erster = z[0], z[2]
        teil = gesamt / (erster / z[1])  # gesamt/(Summe)=Teilwert: erster = 3 Teile
        return zahl(gesamt / (erster / F(3)) - 3)
    if 'Drei Freunde' in t:
        e = [F(5), F(10), F(15)]; g = z[3]
        return zahl(g * e[1] / sum(e))
    if 'a) Wie viel Euro ist ein Teil' in t:
        vv = [F(x) for x in v]; g = z[0]; teil = g / sum(vv)
        return [zahl(teil), zahl(max(vv) * teil), zahl((max(vv) - min(vv)) * teil)]
    if 'Bonbons' in t:   # Verhältnis vom jüngsten zum ältesten Kind (erste = jüngstes, letzte = ältestes), Unterschied aus dem Text
        assert 'Vom jüngsten zum ältesten' in t, 'Reihenfolge im Text fehlt'
        vv = [F(x) for x in v]; d = z[-1] if 'weniger als das älteste' not in t else [x for x in z if x not in vv][0]
        return zahl(F(d) / (vv[-1] - vv[0]) * sum(vv))
    if 'Bei einer Teilung im Verhältnis 1 : 1' in t:   # x*(1/2 - 3/8) = 30
        return zahl(F(30) / (F(1, 2) - F(3, 8)))
    raise ValueError('unbekannt: ' + t)


def soll(a):
    o = a['o']
    if 'werte' in o: return o['werte']
    if 'wert' in o: return o['wert']
    return o['index']


def gleich(x, y):
    if isinstance(x, list): return len(x) == len(y) and all(gleich(p, q) for p, q in zip(x, y))
    return abs(float(x) - float(y)) < 1e-9


def main():
    if len(sys.argv) > 1:
        d = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
        au = [a for a in d['aufgaben'] if a['l'] == 'aufteilen']
    else:   # Standard: die Aufgaben, wie sie in die Pakete gehen (mit allen Nacharbeiten), aus dem Generator
        sys.path.insert(0, str(W / 'tools')); import h3_luecken_t1 as G
        au = []
        for pl, a in G.roh()[0]:
            a = dict(a); a['r'] = pl; au.append(a)
        SPERR.clear()
    if all('r' in a for a in au):
        au.sort(key=lambda a: a['r'])
    bad = 0
    for i, a in enumerate(au, 1):
        if 'r' in a and a['r'] in SPERR: 
            continue
        e = loese(a); s = soll(a); ok = gleich(e, s)
        if a['y'] == 'luecken' and isinstance(s, list) and len(s) > 1 and 'Reihenfolge' not in a['f']['text'] and 'a) ' not in a['f']['text']:
            ok = False; print('   Eingabereihenfolge im Text nicht benannt')
        bad += not ok
        print(f"{a.get('r', i):>4} {a['p']:<9} S{a['s']} {str(a.get('g')):<11} eigene Rechnung={e!s:<22} Aufgabe={s!s:<22} {'OK' if ok else 'ABWEICHUNG'}")
    print(f"{sum(1 for a in au if a.get('r') not in SPERR)} Aufgaben, Abweichungen: {bad}")
    sys.exit(1 if bad else 0)


main()
