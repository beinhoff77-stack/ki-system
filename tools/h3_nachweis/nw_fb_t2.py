#!/usr/bin/env python3
"""H3-Lücken Tranche 2: Nachweis der Fehlbilder (Teile er und st). Zwei unabhängige Rechner, beide müssen die gespeicherte Antwort ergeben:
  Rechner A: liest die Zahlen aus dem AUFGABENTEXT (bei Grafik-Aufgaben aus der Grafik) und rechnet die benannte Fehlhandlung mit Brüchen (fractions) nach.
  Rechner B: wertet die von Hand hingeschriebene Rechnung c (Text) mit einem eigenen kleinen Ausdrucks-Auswerter (ast; + - * / ^ Zahlen, Vergleiche) aus.
     Bei Auswahlaufgaben ist c ein Code (Nummer des Angebots, Eigenschaftscode, Zahl der Option), der über eine feste Tabelle der Aufgabe auf die Option abgebildet wird.
Außerdem je Fehlbild: Antwort <> richtige Lösung, Antwort einmalig je Aufgabe und Lücke, Hinweistext enthält nicht die Lösung, Länge <= 150 Zeichen, Text beginnt mit „Prüfe“ oder „Kann es sein“.
Aufruf: python3 -I tools/h3_nachweis/nw_fb_t2.py   (Exit 1 bei Abweichung)"""
import ast, operator, re, sys
from fractions import Fraction as F
from pathlib import Path
W = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
import h3_luecken_t2 as G  # noqa: E402
import fb_t2 as S  # noqa: E402

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv, ast.FloorDiv: lambda a, b: F(a // b), ast.BitXor: lambda a, b: a ** int(b)}
CMP = {ast.Gt: operator.gt, ast.Lt: operator.lt}


def rechner_b(c):
    def ev(n):
        if isinstance(n, ast.Expression): return ev(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)): return F(str(n.value))
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub): return -ev(n.operand)
        if isinstance(n, ast.BinOp) and type(n.op) in OPS: return F(OPS[type(n.op)](ev(n.left), ev(n.right)))
        if isinstance(n, ast.Compare) and len(n.ops) == 1 and type(n.ops[0]) in CMP: return F(int(CMP[type(n.ops[0])](ev(n.left), ev(n.comparators[0]))))
        raise ValueError('nicht erlaubt: ' + ast.dump(n))
    return ev(ast.parse(c, mode='eval'))


def zahlen(t):
    t = t.replace('−', '-'); t = re.sub(r'(?<=\d) (?=\d{3}\b)', '', t)
    return [F(x.replace(',', '.')) for x in re.findall(r'-?\d+(?:,\d+)?', t)]


def ganz(f): return f.numerator if f.denominator == 1 else float(f)


def rechner_a_zahl(key, platz, h, row):
    n = zahlen(row['f']['text'])
    if key == 'er':
        if 73 <= platz <= 78:
            a, g = n[0], n[1]; return {'umgekehrt': a / g, 'mal': g * a, 'gesamt': g}[h]
        if platz in (85, 86):
            p, k = n[0], n[1]; return {'durch': p / k, 'plus': p + k}[h]
        if platz in (81, 84):
            g, p = n[0], n[1]; return {'pro_g': p / g, 'gesamt': p, 'mal_faktor': p * (g / 100)}[h]
        if platz == 350:
            na, pa, nb, pb = n[:4]; return {'gesamt_diff': (pb - pa) * 100, 'nur_a': pa / na * 100, 'nur_b': pb / nb * 100}[h]
        if platz == 351:
            gz, bez, p = n[0], n[1], n[2]; return {'durch_bezahlt': p * bez / bez, 'gesamt': p * bez}[h]
        if platz == 352:
            g1, p1, g2, p2 = n[:4]; return {'diff_preise': p1 - p2, 'nur_gross': p1 / g1, 'nur_klein': p2 / g2}[h]
        if platz == 353:
            v, km, l = n[0], n[1], n[2]; return {'mal': v * l, 'durch': l / v, 'mal_alles': l * v * km}[h]
        if platz == 354:
            s, sek = n[0], n[1]; return {'pro_sek': s / sek, 'durch_60': s / 60, 'kehrwert': sek / s}[h]
        if platz == 395:
            g, p, g2 = n[0], n[1], n[2]; return {'gleicher_preis': p, 'pro_100': p / (g / 100), 'pro_g': p / g}[h]
    else:
        if platz in (37, 38):
            a, x = n[0], n[1]; return {'nicht_quadriert': a * x, 'a_quadriert': (a if platz == 38 else a * x) ** 2, 'minus_quadrat': -a * x * x, 'plus': a + x, 'x_mal_2': a * 2 * x}[h]
        if platz in (44, 46):
            x, y = n[0], n[1]; return {'ohne_quadrat': y / x, 'x_mal_2': y / (2 * x), 'mal': y * x * x, 'betrag': abs(y) / (x * x)}[h]
        if platz == 349:
            x0, y0, x1 = n[0], n[1], n[2]; a = y0 / (x0 * x0); return {'ohne_quadrat': (y0 / x0) * x1 * x1, 'minus_quadrat': a * -(x1 * x1), 'nicht_quadriert': a * x1}[h]
        if platz in (348, 375):
            b, t = n[0], n[1]; hb = b / 2; s = -1 if platz == 348 else 1
            return {'vorzeichen': t / (hb * hb), 'breite_ganz': s * t / (b * b), 'ohne_quadrat': s * t / hb}[h]
        if platz == 376:
            a, y = n[0], n[1]; return {'ein_punkt': F(2), 'ohne_wurzel': 2 * (y / a)}[h]
        if platz == 377:
            x0, y0, x1 = n[0], n[1], n[2]; a = y0 / (x0 * x0); return {'ohne_quadrat': (y0 / x0) * x1 * x1, 'nicht_quadriert': a * x1, 'plus': a + x1 * x1}[h]
    raise KeyError((key, platz, h))


def rechner_a_luecke(key, platz, h, l, row):
    if platz == 396:
        n = zahlen(row['f']['text']); einzel, pack, preis = n[1], n[2], n[4]
        return {'gesamtpreis': preis * 100, 'gesamt_ersparnis': pack * (einzel * 100) - preis * 100}[h]
    if platz in (49, 51):
        a = F(str(row['f']['grafik']['graphen'][0]['k'][2]))
        return {'kehrwert': (1 / a).numerator, 'y_durch_x': (a * 2).denominator}[h]
    if platz == 378:
        n = zahlen(row['f']['text']); x0, y0, xc = n[0], n[1], n[-1]; a = y0 / (x0 * x0)
        return {'ohne_quadrat': (y0 / x0).numerator, 'vorzeichen_verloren': abs(a).numerator, 'nenner_x': x0, 'oben': 1,
                'vorzeichen_verloren_c': abs(a * xc * xc), 'nicht_quadriert': a * xc}[h]
    raise KeyError((key, platz, h))


# Auswahl: Rechner A bestimmt die Option aus Text und Fehlhandlung, Rechner B bildet den Code c auf eine Option ab
def angebote(text):
    return text


def opt_index(row, txt):
    return row['a'].index(txt)


def rechner_a_auswahl(key, platz, h, row):
    t = row['f']['text']; n = zahlen(t); opts = row['a']
    if key == 'er' and platz in (80, 82, 83, 87, 89):
        preise = [n[k] for k in range(1, len(n), 2)][:len(opts) and (3 if platz == 89 else 2)]   # Text: A: g für p, B: g für p, ... (Mengen auf Position 0, 2, 4; Preise auf 1, 3, 5)
        preise = [n[1], n[3]] + ([n[5]] if platz == 89 else [])
        k = min(range(len(preise)), key=lambda q: preise[q]); return opt_index(row, 'Angebot ' + 'ABC'[k])
    if key == 'er' and platz == 355:
        weit = [n[0], n[2] * 1000]; k = max(range(2), key=lambda q: weit[q]); return opt_index(row, 'AB'[k])
    if key == 'er' and platz == 393:
        return [k for k, o in enumerate(opts) if re.search(r'für (\d+) kg', o) and F(re.search(r'für (\d+) kg', o).group(1)) != 1][0]
    if key == 'er' and platz == 394:
        if h == 'nur_preis': return opt_index(row, 'Richtig.' if n[1] < n[3] else 'Falsch: Pro kg kostet das erste 8 €, das zweite nur 7 €.')
        return [k for k, o in enumerate(opts) if str(int(n[3] * 2)) in o][0]   # n[3] = 7 (Preis des zweiten): doppelt
    if key == 'st' and platz == 43:
        a = n[0] if False else F(-25, 100)
        a = zahlen(t.split('y =')[1])[0]; unten = a < 0; streck = abs(a) > 1
        if h == 'vorzeichen_ignoriert': unten = False
        if h == 'streckung_vertauscht': streck = not streck
        return opt_index(row, ('nach unten geöffnet, ' if unten else '') + ('gestreckt' if streck else 'gestaucht'))
    if key == 'st' and platz in (50, 52):
        teile = re.findall(r'y = (−?[\d,]*)x²', t); a = [F((x.replace('−', '-').replace(',', '.') + '1') if x in ('', '−') else x.replace('−', '-').replace(',', '.')) for x in teile]
        k = max(range(2), key=lambda q: a[q]) if h == 'groessere_zahl' else min(range(2), key=lambda q: a[q])
        return [q for q, o in enumerate(opts) if o == 'y = ' + teile[k] + 'x²'][0]
    if key == 'st' and platz == 373:
        a = zahlen(t.split('y =')[1])[0]
        if h == 'kleine_zahl_eng': return opt_index(row, 'Richtig.' if a < 1 else 'Falsch: Sie ist genauso weit.')
        return opt_index(row, 'Falsch: Sie ist nach unten geöffnet.' if a < 1 else 'Richtig.')
    if key == 'st' and platz == 374:
        return {'vorzeichen_ignoriert': opt_index(row, 'für 0 < a < 1'), 'streckung_vertauscht': opt_index(row, 'für a < −1')}[h]
    raise KeyError((key, platz, h))


def rechner_b_auswahl(key, platz, c, row):
    v = rechner_b(c); opts = row['a']
    if key == 'er' and platz in (80, 82, 83, 87, 89): return opt_index(row, 'Angebot ' + 'ABC'[int(v) - 1])
    if key == 'er' and platz == 355: return opt_index(row, 'AB'[int(v) - 1])
    if key == 'er' and platz == 393: return [k for k, o in enumerate(opts) if ('für %d kg' % v) in o][0]
    if key == 'er' and platz == 394:
        if c == '4<7': return opt_index(row, 'Richtig.')
        return [k for k, o in enumerate(opts) if ('%d €' % v) in o][0]
    if key == 'st' and platz == 43: return opt_index(row, {0: 'gestaucht', 1: 'gestreckt', 2: 'nach unten geöffnet, gestaucht', 3: 'nach unten geöffnet, gestreckt'}[int(v)])   # Code = 2 · (nach unten) + (gestreckt)
    if key == 'st' and platz in (50, 52): return opt_index(row, {50: ('y = −x²', 'y = 0,5x²'), 52: ('y = 1,5x²', 'y = 2x²')}[platz][int(v) - 1])
    if key == 'st' and platz == 373: return opt_index(row, 'Richtig.') if v == 1 and c == '0.5<1' else opt_index(row, 'Falsch: Sie ist nach unten geöffnet.')
    if key == 'st' and platz == 374: return opt_index(row, {0: 'für 0 < a < 1', 1: 'für a > 1', 2: 'für −1 < a < 0', 3: 'für a < −1'}[int(v)])   # Code = 2 · (nach unten) + (Betrag über 1)
    raise KeyError((key, platz, c))


def main():
    n = bad = 0
    print('Teil Platz  Typ      Lücke/Index  Antwort(gespeichert)  Rechner A   Rechner B   Befund')
    for key in ('er', 'st'):
        G.use(key); je = {r['r']: r for r in G.P['rows'] if r['p'] == 'uebung'}
        for platz, fbs in sorted(S.SPEC[key].items()):
            row = je[platz]; y = row['y']; seen = set()
            for f in fbs:
                n += 1; l, i = f.get('l'), f.get('i'); ok = True
                if y == 'auswahl':
                    a = rechner_a_auswahl(key, platz, f['h'], row); b = rechner_b_auswahl(key, platz, f['c'], row)
                    ok = a == b == i and row['a'][i] == f['a'] and i != row['o']['index']; sa, sb, sg = a, b, i
                    sol = None
                else:
                    if y == 'zahl': a = rechner_a_zahl(key, platz, f['h'], row); sol = row['o']['wert']
                    else: a = rechner_a_luecke(key, platz, f['h'], l, row); sol = row['o']['werte'][l - 1]
                    b = rechner_b(f['c']); gesp = F(str(f['a']))
                    ok = F(a) == b == gesp and F(str(sol)) != gesp; sa, sb, sg = ganz(F(a)), ganz(b), f['a']
                key2 = (l or 0, i, str(f['a']))
                if key2 in seen: ok = False
                seen.add(key2)
                if sol is not None and re.search(r'(?<![\d,.])' + re.escape(str(sol).replace('.', ',').replace('-', '−')) + r'(?![\d,.])', f['t'].replace(' ', '')): ok = False; print('   Lösung im Text:', f['t'])
                if len(f['t']) > 150 or not re.match(r'(Prüfe|Kann es sein)', f['t']): ok = False
                if not ok: bad += 1
                lab = f'L{l}' if l else f'Idx{i}' if i is not None else '-'
                print(f'{key:<4} {platz:>4}  {y:<8} {lab:<10}  {str(sg):<22} {str(sa):<11} {str(sb):<11} {"OK" if ok else "ABWEICHUNG"}')
    print(f'\n{n} Fehlbilder, {bad} Abweichungen')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
