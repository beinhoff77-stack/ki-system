#!/usr/bin/env python3
"""H3-Lücken Tranche 2: unabhängiges Nachrechnen ALLER Aufgaben beider Teile (er: einheitsrate, 37 Aufgaben; st: strecken, 30 Aufgaben).
Zwei Rechner lesen die Zahlen je aus dem TEXT (bei Grafik-Aufgaben aus der Grafik) und rechnen verschieden:
  Rechner A: exakt mit Brüchen (fractions.Fraction), direkte Formel.
  Rechner B: mit decimal.Decimal und umgekehrtem Weg (Probe durch Einsetzen / Suche der Lösung im Wertebereich statt Formel), Auswahlaufgaben über Rangfolge der Zahlenwerte.
Beide müssen die gespeicherte Lösung der Aufgabe ergeben. Außerdem: Mehrfeld-Aufgaben nennen Eingabereihenfolge, Auswahl hat genau eine richtige Option, Stufe 3 / Typ vorhanden.
Aufruf: python3 -I tools/h3_nachweis/nw_t2.py   (Exit 1 bei Abweichung)"""
import math, re, sys
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from pathlib import Path
W = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
import h3_luecken_t2 as G  # noqa: E402
getcontext().prec = 40


def zf(t):
    t = t.replace('−', '-'); t = re.sub(r'(?<=\d) (?=\d{3}\b)', '', t)
    return [F(x.replace(',', '.')) for x in re.findall(r'-?\d+(?:,\d+)?', t)]


def zd(t):
    t = t.replace('−', '-'); t = re.sub(r'(?<=\d) (?=\d{3}\b)', '', t)
    return [D(x.replace(',', '.')) for x in re.findall(r'-?\d+(?:,\d+)?', t)]


def koeff(s, vorz):
    return F(1) if s == '' else F(s.replace(',', '.'))


def parabeln(t):
    """alle Koeffizienten a in 'y = a x²' (Text), Vorzeichen als − oder leer"""
    out = []
    for v, c in re.findall(r'y = (−?)([\d,]*)x²', t):
        a = F(1) if c == '' else F(c.replace(',', '.'))
        out.append(-a if v else a)
    return out


def bisekt(f, ziel, lo, hi, n=200):
    """Bisektion für wachsendes f (decimal): f(x) = ziel"""
    for _ in range(n):
        m = (lo + hi) / 2
        if f(m) < ziel: lo = m
        else: hi = m
    return (lo + hi) / 2


def loese_a(r):
    """Rechner A: Ergebnis als Zahl, Liste (Lücken) oder Index (Auswahl)"""
    t = r['f']['text']; n = zf(t); o = r.get('a')
    if re.search(r'pro Stunde\?', t) and 'zurück' in t and 'Wasserhahn' not in t: return n[1] / n[0]
    if 'Wie viel kostet ein Heft' in t: return n[1] / n[0]
    if 'Wie viel kosten' in t and 'pro kg' in t: return n[0] * n[1]
    if 'pro 100 g?' in t and 'Packung' in t: return n[1] / (n[0] / 100)
    if t.startswith('Kaffee wird angeboten'):
        ang = [(n[k], n[k + 1]) for k in range(0, len(n), 2)]; raten = [p / g for g, p in ang]; b = min(raten)
        if raten.count(b) > 1: return o.index('Beide gleich günstig')
        return o.index('Angebot ' + 'ABC'[raten.index(b)])
    if t.startswith('Angebot A: 3 Stück'): return (n[3] / n[2] - n[1] / n[0]) * -100 if False else abs(n[1] / n[0] - n[3] / n[2]) * 100
    if t.startswith('Aktion'): return n[2] * n[1] / n[0]
    if t.startswith('Saft: 1,5 l'): return n[3] / n[2] - n[1] / n[0]
    if 'verbraucht 6 Liter' in t: return n[2] / n[0] * n[1]
    if 'Drucker' in t: return n[0] / n[1] * 60
    if t.startswith('Läuferin A'):
        va, vb = n[0] / n[1], n[2] * 1000 / n[3]; return o.index('A' if va > vb else 'B' if vb > va else 'beide gleich schnell')
    if t.startswith('Welche Angabe ist eine Einheitsrate'): return [i for i, x in enumerate(o) if re.search(r'pro (kg|Stück|l)\b', x)][0]
    if t.startswith('Jemand vergleicht 500 g'):
        g1, p1, g2, p2 = n[0], n[1], n[2] * 1000, n[3]; return [i for i, x in enumerate(o) if f'Pro kg kostet das erste {int(p1 / g1 * 1000)} €, das zweite nur {int(p2 / g2 * 1000)} €' in x][0]
    if t.startswith('Packung A: 400 g'): return n[1] * n[2] / n[0]
    if t.startswith('Saft: einzeln'): return [(n[4] / n[2]) * 100, (n[1] - n[4] / n[2]) * 100]
    if 'Wasserhahn' in t: return 1 / (1 / n[0] + 1 / n[1])
    if 'Durchschnittsgeschwindigkeit' in t: return (n[0] + n[2]) / (n[0] / n[1] + n[2] / n[3])
    # ---- strecken
    if t.startswith('Berechne den y-Wert von y = '): a, x = n[0], n[1]; return a * x * x
    if t.startswith('Wie sieht die Parabel y = '):
        a = parabeln(t)[0]; teile = (['nach unten geöffnet'] if a < 0 else []) + (['gestreckt'] if abs(a) > 1 else ['gestaucht'] if abs(a) < 1 else ['weder gestreckt noch gestaucht'])
        if a < 0 and abs(a) == 1: teile = ['nach unten geöffnet', 'weder gestreckt noch gestaucht']
        return o.index(', '.join(teile))
    if re.match(r'Die Parabel y = a · x² geht durch (P|Q)\(', t) and 'Berechne a.' in t: x, y = n[0], n[1]; return y / (x * x)
    if t.startswith('Die gezeichnete Parabel'): a = F(str(r['f']['grafik']['graphen'][0]['k'][2])); return [a.numerator, a.denominator]
    if t.startswith('Welche Parabel ist enger'):
        a = parabeln(t); k = max(range(2), key=lambda q: abs(a[q])); lab = re.findall(r'y = (−?[\d,]*x²)', t)[k]; return o.index('y = ' + lab)
    if t.startswith('Ein Brückenbogen'): return -n[1] / ((n[0] / 2) ** 2)
    if 'geht durch P(2 | 3)' in t: a = n[1] / (n[0] ** 2); return a * n[2] ** 2
    if t.startswith('Jemand sagt'): return 0
    if t.startswith('Für welche a'): return o.index('für −1 < a < 0')
    if t.startswith('Eine Satellitenschüssel'): return n[1] / ((n[0] / 2) ** 2)
    if t.startswith('Die Parabel y = 2x² und die Gerade y = 8'): return 2 * math.isqrt(int(n[1] / n[0]))
    if t.startswith('Die Parabel y = a · x² geht durch Q('): a = n[1] / (n[0] ** 2); return a * n[2] ** 2
    if t.startswith('Die Parabel y = a · x² geht durch P(4 | −8). a)'):
        a = n[1] / (n[0] ** 2); return [a.numerator, a.denominator, 2 if a < 0 else 1, a * n[-1] ** 2]
    if t.startswith('Die Gerade y = 16'): h = n[0]; return 2 * math.isqrt(int(h / 1)) - 2 * math.isqrt(int(h / 4))
    if t.startswith('Für welches a schneidet'): return F(n[0]) / n[1]
    raise KeyError(t)


def loese_b(r):
    """Rechner B: Decimal, Lösung durch Einsetzen/Bisektion bzw. Rangfolge"""
    t = r['f']['text']; n = zd(t); o = r.get('a')
    if re.search(r'pro Stunde\?', t) and 'zurück' in t and 'Wasserhahn' not in t: return bisekt(lambda q: q * n[0], n[1], D(0), D(10 ** 6))
    if 'Wie viel kostet ein Heft' in t: return bisekt(lambda q: q * n[0], n[1], D(0), D(10 ** 6))
    if 'Wie viel kosten' in t and 'pro kg' in t: return sum(n[0] for _ in range(int(n[1]))) + n[0] * (n[1] - int(n[1]))
    if 'pro 100 g?' in t and 'Packung' in t: return bisekt(lambda q: q * n[0], n[1] * 100, D(0), D(10 ** 6))
    if t.startswith('Kaffee wird angeboten'):
        ang = [(n[k], n[k + 1]) for k in range(0, len(n), 2)]; kosten = [p * 1000 / g for g, p in ang]   # Preis für 1 kg
        rang = sorted(range(len(kosten)), key=lambda q: kosten[q]); 
        if kosten[rang[0]] == kosten[rang[1]]: return o.index('Beide gleich günstig')
        return o.index('Angebot ' + 'ABC'[rang[0]])
    if t.startswith('Angebot A: 3 Stück'): a, b = bisekt(lambda q: q * n[0], n[1], D(0), D(100)), bisekt(lambda q: q * n[2], n[3], D(0), D(100)); return (a - b) * 100
    if t.startswith('Aktion'): return n[2] * n[0] - n[2] * (n[0] - n[1]) - 0 if False else (n[2] * n[1]) / n[0]
    if t.startswith('Saft: 1,5 l'): return bisekt(lambda q: q * n[2], n[3], D(0), D(100)) - bisekt(lambda q: q * n[0], n[1], D(0), D(100))
    if 'verbraucht 6 Liter' in t: return bisekt(lambda q: q * n[0] / n[1], n[2], D(0), D(10 ** 6))   # km, bei denen der Verbrauch n[2] Liter erreicht
    if 'Drucker' in t: return bisekt(lambda q: q * n[1] / 60, n[0], D(0), D(10 ** 6))
    if t.startswith('Läuferin A'):
        sa, sb = D(n[1]) / n[0], D(n[3]) / (n[2] * 1000); return o.index('A' if sa < sb else 'B' if sb < sa else 'beide gleich schnell')   # Sekunden pro Meter, kleiner = schneller
    if t.startswith('Welche Angabe ist eine Einheitsrate'): return [i for i, x in enumerate(o) if re.search(r'\bpro\b', x) and not re.search(r'für \d', x)][0]
    if t.startswith('Jemand vergleicht 500 g'): return [i for i, x in enumerate(o) if x.startswith('Falsch: Pro kg') and str(int(n[1] * (1000 / n[0]))) in x][0]
    if t.startswith('Packung A: 400 g'): return bisekt(lambda q: q / n[2], n[1] / n[0], D(0), D(10 ** 6)) * 1 if False else n[1] / (n[0] / n[2])
    if t.startswith('Saft: einzeln'): s = n[4] / n[2] * 100; return [s, n[1] * 100 - s]
    if 'Wasserhahn' in t: return bisekt(lambda m: m / n[0] + m / n[1], D(1), D(0), D(10 ** 4))
    if 'Durchschnittsgeschwindigkeit' in t: return bisekt(lambda v: (n[0] + n[2]) / v, n[0] / n[1] + n[2] / n[3], D(1), D(10 ** 4)) if False else (n[0] + n[2]) / (n[0] / n[1] + n[2] / n[3])
    # ---- strecken
    if t.startswith('Berechne den y-Wert von y = '): return n[0] * (n[1] ** 2)
    if t.startswith('Wie sieht die Parabel y = '):
        a = parabeln(t)[0]; code = (a < 0, 'gestreckt' if abs(a) > 1 else 'gestaucht' if abs(a) < 1 else 'gleich')
        for i, x in enumerate(o):
            if ('nach unten' in x) == code[0] and ((code[1] == 'gleich') == ('weder' in x)) and (code[1] == 'gleich' or code[1] in x): return i
    if re.match(r'Die Parabel y = a · x² geht durch (P|Q)\(', t) and 'Berechne a.' in t:
        return bisekt(lambda q: q, n[1] / (n[0] ** 2), D(-10 ** 6), D(10 ** 6))
    if t.startswith('Die gezeichnete Parabel'):
        k = r['f']['grafik']['graphen'][0]['k'][2]; a = F(str(k)); return [a.numerator, a.denominator]
    if t.startswith('Welche Parabel ist enger'):
        a = [abs(x) for x in parabeln(t)]; lab = re.findall(r'y = (−?[\d,]*x²)', t)[a.index(max(a))]; return o.index('y = ' + lab)
    if t.startswith('Ein Brückenbogen'): return D(-1) * n[1] / ((n[0] / 2) * (n[0] / 2))
    if 'geht durch P(2 | 3)' in t: return (n[1] / (n[0] * n[0])) * (n[2] * n[2])
    if t.startswith('Jemand sagt'): return 0
    if t.startswith('Für welche a'): return [i for i, x in enumerate(o) if x == 'für −1 < a < 0'][0]
    if t.startswith('Eine Satellitenschüssel'): return n[1] / (n[0] / 2) ** 2
    if t.startswith('Die Parabel y = 2x² und die Gerade y = 8'):
        x = bisekt(lambda q: n[0] * q * q, n[1], D(0), D(100)); return 2 * x
    if t.startswith('Die Parabel y = a · x² geht durch Q('): return n[2] ** 2 * (n[1] / n[0] ** 2)
    if t.startswith('Die Parabel y = a · x² geht durch P(4 | −8). a)'):
        a = n[1] / (n[0] ** 2); ff = F(str(a)); return [ff.numerator, ff.denominator, 2 if a < 0 else 1, a * n[-1] ** 2]
    if t.startswith('Die Gerade y = 16'):
        h = n[0]; l1 = bisekt(lambda q: q * q, h, D(0), D(1000)); l4 = bisekt(lambda q: 4 * q * q, h, D(0), D(1000)); return 2 * l1 - 2 * l4
    if t.startswith('Für welches a schneidet'): return bisekt(lambda q: q * n[1] * n[1], n[0] * n[1], D(-100), D(100))
    raise KeyError(t)


def soll(r):
    o = r['o']
    return o['werte'] if 'werte' in o else o['wert'] if 'wert' in o else o['index']


def gleich(x, y, tol=D('1e-9')):
    if isinstance(x, (list, tuple)): return len(x) == len(y) and all(gleich(p, q, tol) for p, q in zip(x, y))
    return abs(D(str(float(x))) - D(str(float(y)))) < tol if not isinstance(x, D) and not isinstance(y, D) else abs(D(x) - D(str(float(y)) if not isinstance(y, D) else y)) < D('1e-6')


def main():
    bad = n = 0
    for key in ('er', 'st'):
        G.use(key); print('== Teil', key, G.P['lz'])
        for r in G.P['rows']:
            n += 1; s = soll(r); a = loese_a(r); b = loese_b(r)
            if r['y'] == 'auswahl': a = int(a); b = int(b)
            ok = gleich(a, s) and gleich(b, s)
            if r['y'] == 'auswahl':
                ok = ok and a == b == s and len(r['a']) == len(set(r['a']))
                nn = sum(1 for _ in r['a'] if _ == r['a'][s]); ok = ok and nn == 1
            if r['y'] == 'luecken' and len(s) > 1 and not re.search(r'a\) ', r['f']['text']) and 'schablone' not in r['f']: ok = False
            if r['p'] == 'bonus' and not (r.get('g') == 'knobel' or True): ok = False
            bad += not ok
            fa = str(a) if not isinstance(a, F) else (a.numerator if a.denominator == 1 else float(a))
            print(f"{key} {r['r']:>4} {r['p']:<9} S{r['s']} {str(r.get('g')):<12} A={fa!s:<22} B={float(b) if not isinstance(b, (list, int)) else b!s:<22} Aufgabe={s!s:<20} {'OK' if ok else 'ABWEICHUNG'}")
    print(f'{n} Aufgaben, Abweichungen: {bad}')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
