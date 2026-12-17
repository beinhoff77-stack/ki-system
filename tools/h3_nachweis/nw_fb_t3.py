#!/usr/bin/env python3
"""H3-Lücken Tranche 3/4: Nachweis der Fehlbilder. Zwei unabhängige Rechner, beide müssen die gespeicherte Antwort ergeben:
  Rechner A: liest die Zahlen n[0], n[1], … (und tiefgestellte Platznummern u[0], …) aus dem AUFGABENTEXT, bei Grafik-Aufgaben Steigung gm und Achsenabschnitt gt aus der GRAFIK, und rechnet die Fehlhandlung h (Formel) mit Decimal (50 Stellen) nach.
  Rechner B: wertet die von Hand hingeschriebene Rechnung c (nur feste Zahlen) mit Brüchen (fractions; Wurzel über Decimal) aus.
Auswahl-Aufgaben: der gespeicherte Wortlaut muss die Option mit dem Index sein, und der Index ist nicht die Lösung.
Außerdem je Fehlbild: Antwort <> richtige Lösung (außerhalb der Toleranz), Antwort einmalig je Aufgabe und Lücke (auch im Rahmen der Toleranz), bei Lücken eine ganze Zahl,
Text beginnt mit „Prüfe“ oder „Kann es sein“, höchstens 150 Zeichen. Der Abgleich mit antwort_bewerten und fehlbild_finden läuft im Paket U selbst (Selbstprüfung) und im Test.
Aufruf: python3 -I tools/h3_nachweis/nw_fb_t3.py [Einheit ...]   (Exit 1 bei Abweichung)"""
import ast, operator, re, sys
from decimal import Decimal as D, getcontext, ROUND_HALF_UP, ROUND_FLOOR
from fractions import Fraction as F
from pathlib import Path
W = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
import h3_luecken_t3 as G  # noqa: E402
import fb_t3 as S  # noqa: E402
getcontext().prec = 50
PI = D('3.14159265358979323846264338327950288419716939937510')


def zahlen(t):
    t = t.replace('−', '-'); t = re.sub(r'(?<=\d)[  \u202f](?=\d{3}(?!\d))', '', t)
    return [D(x.replace(',', '.')) for x in re.findall(r'\d+(?:,\d+)?', t)]


SUB = str.maketrans('₀₁₂₃₄₅₆₇₈₉', '0123456789')


def tief(t):
    """tiefgestellte Zahlen des Aufgabentextes (Platznummern wie a₁₃) als u[0], u[1], …"""
    return [D(x.translate(SUB)) for x in re.findall(r'[₀-₉]+', t)]


def auswerten(c, zahl, namen):
    """kleiner Ausdrucks-Auswerter: + - * / ** Klammern, Funktionen sqrt, rnd(x, Stellen), ab(x) (abrunden), Namen n[i], pi"""
    def ev(k):
        if isinstance(k, ast.Expression): return ev(k.body)
        if isinstance(k, ast.Constant) and isinstance(k.value, (int, float)): return zahl(str(k.value))
        if isinstance(k, ast.UnaryOp) and isinstance(k.op, ast.USub): return -ev(k.operand)
        if isinstance(k, ast.BinOp) and type(k.op) in (ast.Add, ast.Sub, ast.Mult, ast.Div): return {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}[type(k.op)](ev(k.left), ev(k.right))
        if isinstance(k, ast.BinOp) and isinstance(k.op, ast.Pow): return ev(k.left) ** int(ev(k.right))
        if isinstance(k, ast.Subscript) and isinstance(k.value, ast.Name) and k.value.id in ('n', 'u') and k.value.id in namen: return namen[k.value.id][k.slice.value]
        if isinstance(k, ast.Name) and k.id in ('pi', 'gm', 'gt') and k.id in namen: return namen[k.id]
        if isinstance(k, ast.Call) and isinstance(k.func, ast.Name) and k.func.id == 'log':   # ganzzahliger Logarithmus: log(b, v) = k mit b hoch k = v
            b, v = ev(k.args[0]), ev(k.args[1]); e = [i for i in range(0, 64) if b ** i == v]
            if len(e) != 1: raise ValueError('kein ganzzahliger Logarithmus')
            return zahl(str(e[0]))
        if isinstance(k, ast.Call) and isinstance(k.func, ast.Name) and k.func.id in ('sqrt', 'rnd', 'ab'):
            a = [ev(x) for x in k.args]
            d = D(a[0].numerator) / D(a[0].denominator) if isinstance(a[0], F) else a[0]
            if k.func.id == 'sqrt': r = d.sqrt()
            elif k.func.id == 'rnd': r = d.quantize(D(1).scaleb(-int(a[1])), rounding=ROUND_HALF_UP)
            else: r = d.to_integral_value(rounding=ROUND_FLOOR)
            return F(r) if zahl is F_ else r
        raise ValueError('nicht erlaubt: ' + ast.dump(k))
    return ev(ast.parse(c, mode='eval'))


def F_(s): return F(s)
def gleich(x, a): return abs((D(x.numerator) / D(x.denominator) if isinstance(x, F) else x) - D(str(a))) < D('1e-9')


def pruefe(key):
    G.use(key); bad = 0; n = 0
    rows = {(r['l'], r['r']): r for r in G.P['rows']}
    for lz, d in S.SPEC[key].items():
        for platz, fl in d.items():
            row = rows[(lz, platz)]; assert row['p'] == 'uebung'
            nt = zahlen(row['f']['text']); ut = tief(row['f']['text']); g0 = (row['f'].get('grafik') or {}).get('graphen') or [{}]
            gr = {'gm': D(str(g0[0]['m'])), 'gt': D(str(g0[0]['t']))} if 'm' in g0[0] else {}; gesehen = []; tol = max(D('1e-9'), D(str(row['o'].get('toleranz', 0))))
            for f in fl:
                n += 1; err = []
                t = f['t']
                if not (t.startswith('Prüfe') or t.startswith('Kann es sein')): err.append('Textanfang')
                if len(t) > 150: err.append('Text zu lang (%d)' % len(t))
                if 'i' in f:
                    if row['y'] != 'auswahl': err.append('kein Auswahl')
                    elif row['a'][f['i']] != f['a']: err.append('Wortlaut der Option: ' + row['a'][f['i']])
                    elif f['i'] == row['o']['index']: err.append('ist die Lösung')
                    k = ('i', f['i'])
                    if k in gesehen: err.append('doppelt')
                    gesehen.append(k)
                else:
                    try: A = auswerten(f['h'], D, dict({'n': nt, 'u': ut, 'pi': PI}, **gr)); B = auswerten(f['c'], F_, {})
                    except Exception as ex: err.append('Rechner: %r' % ex); A = B = None
                    if A is not None and not gleich(A, f['a']): err.append('Rechner A: %s' % A)
                    if B is not None and not gleich(B, f['a']): err.append('Rechner B: %s' % B)
                    if 'l' in f:
                        if row['y'] != 'luecken': err.append('keine Lücken-Aufgabe')
                        soll = D(str(row['o']['werte'][f['l'] - 1]))
                        if D(str(f['a'])) != D(str(f['a'])).to_integral_value(): err.append('Lücke braucht ganze Zahl')
                        if D(str(f['a'])) == soll: err.append('ist die Lösung')
                        k = ('l', f['l'], D(str(f['a'])))
                        if k in gesehen: err.append('doppelt')
                        gesehen.append(k)
                    else:
                        if row['y'] != 'zahl': err.append('keine Zahl-Aufgabe')
                        if abs(D(str(f['a'])) - D(str(row['o']['wert']))) <= tol: err.append('innerhalb der Toleranz der Lösung')
                        if any(g[0] == 'z' and abs(g[1] - D(str(f['a']))) <= 2 * tol for g in gesehen): err.append('nicht eindeutig (Toleranz)')
                        gesehen.append(('z', D(str(f['a']))))
                if err: bad += 1; print('FEHLER', key, lz, platz, f.get('a'), err)
    ue = [k for k, r in rows.items() if r['p'] == 'uebung']; mit = {(lz, p) for lz, d in S.SPEC[key].items() for p in d}
    print(f'Einheit {key}: {n} Fehlbilder an {len(mit)} von {len(ue)} Übungen, {bad} Abweichungen; ohne Fehlbild: {sorted(set(ue) - mit)}')
    return bad


if __name__ == '__main__':
    keys = [a for a in sys.argv[1:] if a in S.SPEC] or list(S.SPEC)
    sys.exit(1 if sum(pruefe(k) for k in keys) else 0)
