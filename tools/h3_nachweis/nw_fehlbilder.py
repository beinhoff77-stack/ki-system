#!/usr/bin/env python3
"""H3-Lücken Tranche 1: Nachweis der Fehlbilder. Zwei unabhängige Rechner, beide müssen die gespeicherte Antwort ergeben:
  Rechner A: liest die Zahlen aus dem AUFGABENTEXT und rechnet die benannte Fehlhandlung mit Brüchen (fractions) nach.
  Rechner B: wertet die von Hand hingeschriebene Rechnung c (Text) mit einem eigenen, kleinen Ausdrucks-Auswerter (ast, nur + - * / // und Zahlen) aus.
Außerdem je Fehlbild: Antwort <> richtige Lösung, Antwort einmalig je Aufgabe und Lücke, Hinweistext enthält nicht die Lösungszahl, Länge <= 150 Zeichen.
Aufruf: python3 -I tools/h3_nachweis/nw_fehlbilder.py   (Exit 1 bei Abweichung)"""
import ast, operator, re, sys
from fractions import Fraction as F
from pathlib import Path
W = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
import h3_luecken_t1 as G  # noqa: E402
import fb_t1 as S  # noqa: E402

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv, ast.FloorDiv: lambda a, b: F(a // b)}


def rechner_b(c):
    def ev(n):
        if isinstance(n, ast.Expression): return ev(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)): return F(str(n.value))
        if isinstance(n, ast.BinOp) and type(n.op) in OPS:
            a, b = ev(n.left), ev(n.right)
            if isinstance(n.op, ast.FloorDiv): return F(a // b)
            return OPS[type(n.op)](a, b)
        raise ValueError('nicht erlaubt: ' + ast.dump(n))
    return ev(ast.parse(c, mode='eval'))


def zahlen(t):
    t = re.sub(r'(?<=\d) (?=\d{3}\b)', '', t)
    return [F(x.replace(',', '.')) for x in re.findall(r'\d+(?:,\d+)?', t)]


def verh(t):
    m = re.search(r'(\d+(?: : \d+)+)', t)
    return [F(x) for x in m.group(1).split(' : ')] if m else None


def rechner_a(platz, h, l, i, row):
    """Wert, den ein Kind mit der Fehlhandlung h bei dieser Aufgabe (und Lücke l) eintragen würde."""
    t = row['f']['text']; z = zahlen(t); r = verh(t); S_ = sum(r) if r else None
    if platz in (37, 38, 380, 44, 46, 53):       # Gesamtmenge G im Verhältnis r auf Anteile aufteilen; Lücke l = Anteil l
        G_ = z[0]; teil = G_ / S_; n = len(r)
        return {'swap': lambda: G_ * r[2 - l] / S_,                 # nur zwei Anteile: Lücke 1 bekommt den Anteil von Zahl 2 und umgekehrt
                'ein_teil': lambda: teil, 'halb': lambda: G_ / 2, 'gleich_n': lambda: G_ / n,
                'tausch23': lambda: teil * r[2]}[h]()
    if platz == 385:                              # 1800 im Verhältnis 2 : 3 : 4: a) Teil, b) Größter, c) Größter minus Kleinster
        G_ = z[0]
        return {'anzahl': lambda: G_ / len(r), 'kleinster': lambda: G_ / S_ * min(r), 'summe_statt_diff': lambda: G_ / S_ * (max(r) + min(r))}[h]()
    if platz in (43, 45):                         # Mehl : Zucker = r, zusammen G; gefragt Zucker = zweite Zahl
        G_ = z[-1]
        return {'anderer': lambda: G_ / S_ * r[0], 'ein_teil': lambda: G_ / S_, 'halb': lambda: G_ / 2,
                'durch_erste': lambda: G_ / r[0], 'diff': lambda: G_ / abs(r[0] - r[1]) * r[1]}[h]()
    if platz in (47, 48):                         # Seil G im Verhältnis r; gefragt kürzeres Stück
        G_ = z[0]
        return {'laenger': lambda: G_ / S_ * max(r), 'ein_teil': lambda: G_ / S_, 'halb': lambda: G_ / 2}[h]()
    if platz in (50, 51):                         # Wasser : Saft = r, W Wasser gegeben; gefragt Gesamtmenge
        W_ = z[-1]
        return {'nur_saft': lambda: W_ / r[0] * r[1], 'teil_dazu': lambda: W_ + W_ / r[0]}[h]()
    if platz in (49, 52):                         # Verhältnis r, Unterschied D; gefragt Gesamtzahl
        D = z[-1]; teil = D / abs(r[0] - r[1])
        return {'groesserer': lambda: teil * max(r), 'ein_teil': lambda: teil, 'differenz': lambda: D}[h]()
    if platz == 344:                              # Erbe 2 : 3 : 5, kleinster Anteil K gegeben; gefragt Erbe
        K = z[-1]; teil = K / min(r)
        return {'groesster': lambda: teil * max(r), 'ein_teil': lambda: teil, 'mal_summe': lambda: K * S_}[h]()
    if platz == 345:                              # Rechteck Umfang U, Länge : Breite = 5 : 3; gefragt Länge
        U = z[0]
        return {'umfang_ganz': lambda: U / S_ * r[0], 'breite': lambda: U / 2 / S_ * r[1], 'ein_teil': lambda: U / 2 / S_}[h]()
    if platz == 383:                              # G im Verhältnis 3 : k, erster Anteil A; gefragt k
        G_, A, r0 = z[0], z[-1], z[1]
        return {'teil_als_k': lambda: A / r0, 'alle_teile': lambda: G_ / (A / r0)}[h]()
    if platz == 384:                              # Einsätze 5, 10, 15; Gewinn 240; gefragt der mit 10 €
        e = z[:3]; gew = z[3]
        return {'kleinster': lambda: gew * min(e) / sum(e), 'groesster': lambda: gew * max(e) / sum(e), 'je_euro': lambda: gew / sum(e)}[h]()
    # Auswahlaufgaben: die Zahl, die die Option nennt, muss sich aus der Fehlhandlung ergeben
    if platz == 379:
        return {'nur_zweite': lambda: r[1], 'nur_erste': lambda: r[0], 'mal': lambda: r[0] * r[1]}[h]()
    if platz == 381:                              # 90 : 2 + 90 : 1 = 135 > 90, also "Richtig" ist falsch -> Summe der Teile größer als G
        G_ = z[0]; r2 = [F(2), F(1)]
        return G_ / r2[0] + G_ / r2[1]
    if platz == 382:
        return {'betrag': lambda: F(0), 'gleich_n_teil': lambda: F(1, len(r))}[h]()
    raise KeyError((platz, h))


def optionszahl(opt):
    m = re.search(r'\d+', opt)
    if m: return F(m.group())
    return {'ein Drittel': F(1, 3)}.get(re.sub(r'^Nein, ', '', opt).rstrip('.'), None)


def main():
    rows, _ = G.daten()
    je = {r['r']: r for r in rows if r['p'] == 'uebung'}
    n = bad = 0
    print('Platz  Typ        Lücke/Index  Antwort(gespeichert)   Rechner A        Rechner B        Befund')
    for platz, fbs in sorted(S.SPEC.items()):
        row = je[platz]; y = row['y']; seen = set()
        loesung = row['o'].get('wert') if y == 'zahl' else None
        for f in fbs:
            n += 1; l, i = f.get('l'), f.get('i')
            a = rechner_a(platz, f['h'], l, i, row); b = rechner_b(f['c'])
            if y == 'auswahl':
                opt = row['a'][i]; soll = optionszahl(opt) if platz != 382 or f['h'] != 'betrag' else F(0)
                gesp = soll if soll is not None else None
                ok = opt == f['a'] and i != row['o']['index'] and (platz == 381 and a > zahlen(row['f']['text'])[0] and opt == 'Richtig.' or platz != 381 and a == b == soll)
                shown = f'{opt!r}'
            else:
                gesp = F(str(f['a'])); ok = a == b == gesp
                if y == 'luecken': ok = ok and F(str(row['o']['werte'][l - 1])) != gesp
                if y == 'zahl': ok = ok and F(str(loesung)) != gesp
                shown = str(f['a'])
            key = (l or 0, i, str(f['a']))
            if key in seen: ok = False
            seen.add(key)
            sol = row['o'].get('wert') if y == 'zahl' else (row['o']['werte'][l - 1] if y == 'luecken' else None)
            if sol is not None and re.search(r'(?<![\d,.])' + re.escape(str(sol).replace('.', ',')) + r'(?![\d,.])', f['t'].replace(' ', '')): ok = False
            if len(f['t']) > 150: ok = False
            if not ok: bad += 1
            lab = (f'L{l}' if l else f'Idx{i}' if i is not None else '-')
            print(f'{platz:>4}  {y:<9}  {lab:<10}  {shown:<22} {str(float(a)) if not isinstance(a, F) or a.denominator != 1 else a.numerator:<16} {str(float(b)) if b.denominator != 1 else b.numerator:<16} {"OK" if ok else "ABWEICHUNG"}')
    print(f'\n{n} Fehlbilder, {bad} Abweichungen, {len(S.SPEC)} Aufgaben')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
