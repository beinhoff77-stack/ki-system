#!/usr/bin/env python3
"""H3-Lücken Tranche 3/4: Nachrechnen der übernommenen Aufgaben (alle Töpfe) mit unabhängigen Rechnern.
  Rechner C: wertet die Rechnung c der Entwurfs-Datei (Feld „c“, nicht in der Datenbank) mit einem eigenen Auswerter (Brüche) aus und vergleicht mit der Lösung.
  Rechner T: liest die Zahlen aus dem AUFGABENTEXT (Muster je Aufgabenfamilie) und rechnet die Lösung mit Decimal neu.
  Auswahl-Übungen: Gegenprobe über die Fehlbilder (fb_t3.py): Dort ist jede falsche Option einzeln begründet; die Lösung muss die einzige nicht begründet-falsche Option sein.
Ausgabe je Einheit: Zahl der Aufgaben, je Rechner bestätigt, mit zwei Rechnern, mit einem, ohne. Exit 1 bei einer Abweichung (ein Rechner widerspricht der Lösung).
Aufruf: python3 -I tools/h3_nachweis/nw_t3.py [Einheit ...] [--liste]"""
import ast, operator, re, sys
from decimal import Decimal as D, getcontext, ROUND_HALF_UP
from fractions import Fraction as F
from pathlib import Path
W = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
import h3_luecken_t3 as G  # noqa: E402
import fb_t3 as S  # noqa: E402
getcontext().prec = 40
SUB = str.maketrans('₀₁₂₃₄₅₆₇₈₉', '0123456789')
Z = r'(−?\d+(?:,\d+)?)'


def z(s): return D(s.replace('−', '-').replace(',', '.').replace(' ', '').replace('\u202f', '').replace('\u00a0', ''))
def rnd(x, n): return x.quantize(D(1).scaleb(-n), rounding=ROUND_HALF_UP)
def vz(s): return -1 if s == '−' else 1
def koef(s): return D(-1) if s == '−' else D(1) if s == '' else z(s)


def log(b, v):
    e = [i for i in range(64) if b ** i == v]; assert len(e) == 1
    return D(e[0])


def rechner_c(c):
    """Rechnung der Entwurfs-Datei: + - * / // ** round(x, n), Klammern"""
    def ev(k):
        if isinstance(k, ast.Expression): return ev(k.body)
        if isinstance(k, ast.Constant) and isinstance(k.value, (int, float)): return F(str(k.value))
        if isinstance(k, ast.UnaryOp) and isinstance(k.op, ast.USub): return -ev(k.operand)
        if isinstance(k, ast.BinOp) and type(k.op) in OPS: return F(OPS[type(k.op)](ev(k.left), ev(k.right)))
        if isinstance(k, ast.Call) and isinstance(k.func, ast.Name) and k.func.id == 'round':
            a = [ev(x) for x in k.args]; n = int(a[1]) if len(a) > 1 else 0
            return F(rnd(D(a[0].numerator) / D(a[0].denominator), n))
        raise ValueError(ast.dump(k))
    return ev(ast.parse(c, mode='eval'))


OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv, ast.FloorDiv: lambda a, b: a // b, ast.Pow: lambda a, b: a ** int(b)}


def folge(t):
    g = [z(x) for x in t.split('; ')]
    d = [b - a for a, b in zip(g, g[1:])]
    if len(set(d)) == 1: return g[-1] + d[0]
    if all(x != 0 for x in g) and len({b / a for a, b in zip(g, g[1:])}) == 1: return g[-1] * g[1] / g[0]
    dd = [b - a for a, b in zip(d, d[1:])]
    if len(set(dd)) == 1: return g[-1] + d[-1] + dd[0]
    raise ValueError('Folge nicht erkannt')


# Muster je Aufgabenfamilie: (regulärer Ausdruck auf den Aufgabentext, Funktion der Treffer -> Lösung (Zahl oder Liste))
FAM = [
 (r'^Löse \(x ([−+]) (\d+)\)² = (−?\d+)\.$', lambda s, p, q: [-vz(s) * z(p) - z(q).sqrt(), -vz(s) * z(p) + z(q).sqrt()]),
 (r'Löse (\d+)\(x ([−+]) (\d+)\)² ([−+]) (\d+) = ([\d \u202f\u00a0]+)\.', lambda a, s, p, s2, c, d: [-vz(s) * z(p) - ((z(d) - vz(s2) * z(c)) / z(a)).sqrt(), -vz(s) * z(p) + ((z(d) - vz(s2) * z(c)) / z(a)).sqrt()]),
 (r'Löse a\) \(x \+ (\d+)\)² = (\d+); b\) (\d+)\(x − (\d+)\)² = (\d+)\.', lambda p, q, a, p2, q2: [-z(p) - z(q).sqrt(), -z(p) + z(q).sqrt(), z(p2) - (z(q2) / z(a)).sqrt(), z(p2) + (z(q2) / z(a)).sqrt()]),
 (r'Löse x² = (\d+)\. Gib die (positive|negative) Lösung auf (eine|zwei) Dezimalen? gerundet an\.', lambda a, v, n: (1 if v == 'positive' else -1) * rnd(z(a).sqrt(), 1 if n == 'eine' else 2)),
 (r'Löse (\d+)x² ([−+]) (\d+) = ([\d \u202f\u00a0]+)\. Gib die positive Lösung auf zwei Dezimalen gerundet an\.', lambda a, s, c, d: rnd(((z(d) - vz(s) * z(c)) / z(a)).sqrt(), 2)),
 (r'Löse \(x \+ (\d+)\)² = (\d+)\. Gib die größere Lösung auf zwei Dezimalen gerundet an\.', lambda p, q: rnd(-z(p) + z(q).sqrt(), 2)),
 (r'f\(x\) = (\d+)ˣ\. Berechne f⁻¹\((\d+)\) = ', lambda b, v: log(z(b), z(v))),
 (r'f\(x\) = (\d+)ˣ ([−+]) (\d+)\. Berechne f⁻¹\((\d+)\)\.', lambda b, s, c, v: log(z(b), z(v) - vz(s) * z(c))),
 (r'P\((\d+) \| (\d+)\) liegt auf dem Graphen von y = \d+ˣ\.', lambda a, b: [z(b), z(a)]),
 (r'^aₙ = (−?\d*)n ([−+]) (\d+)\. Berechne a([₀-₉]+)\.', lambda m, s, c, n: koef(m) * z(n.translate(SUB)) + vz(s) * z(c)),
 (r'^Gib die ersten drei Glieder von aₙ = (−?\d*)n ([−+]) (\d+) an\.', lambda m, s, c: [koef(m) * k + vz(s) * z(c) for k in (1, 2, 3)]),
 (r'^aₙ = (−?\d*)n ([−+]) (\d+)\. Das wievielte Glied hat den Wert (\d+)\?', lambda m, s, c, w: (z(w) - vz(s) * z(c)) / koef(m)),
 (r'^aₙ = (−?\d*)n² ([−+]) (\d+)\. Berechne a([₀-₉]+)\.', lambda m, s, c, n: koef(m) * z(n.translate(SUB)) ** 2 + vz(s) * z(c)),
 (r'Setze die Folge (?:fort: )?(.*?)(?:; …| fort\.) Wie heißt das nächste Glied\?', lambda t: folge(t.replace('; …', ''))),
 (r'Die Seite \[\w+\] ist ' + Z + r' (?:mm|cm) lang\. Wie lang ist', lambda a: z(a)),
 (r'Der Winkel α misst (\d+)°\. Wie groß ist α', lambda a: z(a)),
 (r'Ein Viereck mit (\d+) cm² Fläche wird mit', lambda a: z(a)),
 (r"A\(" + Z + r" \| " + Z + r"\), B\(" + Z + r" \| " + Z + r"\), v = \(.*?\)\. Berechne Vektor A[′']B[′']\.", lambda a, b, c, d: [z(c) - z(a), z(d) - z(b)]),
 (r'Welche Gerade der Schar y = (−?[\d,]*)x \+ t geht durch P\(' + Z + r' \| ' + Z + r'\)\? Berechne t\.', lambda m, a, b: z(b) - koef(m) * z(a)),
 (r'Die Schar lautet y = (−?[\d,]+)x \+ t\. Bestimme t so, dass die Gerade durch P\(' + Z + r' \| ' + Z + r'\) verläuft\.', lambda m, a, b: z(b) - koef(m) * z(a)),
 (r'parallel zu y = (−?[\d,]*)x [−+] \d+ ist und durch P\(' + Z + r' \| ' + Z + r'\) geht', lambda m, a, b: [koef(m), z(b) - koef(m) * z(a)]),
 (r'(?:kostet|nimmt|berechnet) (\d+) € (?:Grundgebühr|Anfahrt).*? beträgt m = ' + Z + r' €\. Wie viel kostet es für (\d+) ', lambda g, m, x: z(g) + z(m) * z(x)),
 (r'(?:kostet|nimmt|berechnet) (\d+) € (?:Grundgebühr|Anfahrt).*?\. Für (\d+) \S+ bezahlt man ' + Z + r' €\. Berechne m\.', lambda g, x, y: (z(y) - z(g)) / z(x)),
 (r'Von (\d+) Hundebesitzern gehen (\d+) täglich spazieren', lambda a, b: z(b) / z(a)),
]


def rechner_t(text):
    for muster, f in FAM:
        m = re.search(muster, text)
        if m: return f(*m.groups())
    return None


def gleich(ist, row):
    o = row['o']
    if row['y'] == 'luecken':
        ist = ist if isinstance(ist, list) else [ist]
        return len(ist) == len(o['werte']) and all(D(str(a)) == D(str(b)) for a, b in zip([float(x) if isinstance(x, F) else x for x in ist], o['werte']))
    if row['y'] == 'zahl':
        if isinstance(ist, list): return False
        ist = D(ist.numerator) / D(ist.denominator) if isinstance(ist, F) else ist
        return abs(ist - D(str(o['wert']))) <= max(D('1e-9'), D(str(o.get('toleranz', 0)))) if 'toleranz' not in o else rnd(ist, 2) == rnd(D(str(o['wert'])), 2) or abs(ist - D(str(o['wert']))) <= D('1e-9')
    return False


def pruefe(key, liste):
    G.use(key); bad = 0; st = {'n': 0, 'C': 0, 'T': 0, 'A': 0, 'zwei': 0, 'eins': 0, 'ohne': 0}; offen = []
    for e in G.P['etappen']:
        roh, _ = G.lade_entwurf(e)
        for platz, a in roh:
            st['n'] += 1; n = 0; wo = f"{key} {e['lz']} {platz} {a['p']}"
            if a.get('c') is not None and a['y'] in ('zahl', 'luecken'):
                try: ist = [rechner_c(x) for x in a['c']] if isinstance(a['c'], list) else rechner_c(a['c'])
                except Exception as ex: ist = None; print('Rechner C nicht auswertbar', wo, ex)
                if ist is not None:
                    if gleich(ist, a): st['C'] += 1; n += 1
                    else: bad += 1; print('ABWEICHUNG Rechner C', wo, ist, a['o'])
            if a['y'] in ('zahl', 'luecken'):
                try: ist = rechner_t(a['f']['text'])
                except Exception as ex: ist = None; print('Rechner T Fehler', wo, ex)
                if ist is not None:
                    if gleich(ist, a): st['T'] += 1; n += 1
                    else: bad += 1; print('ABWEICHUNG Rechner T', wo, ist, a['o'])
            if a['y'] == 'auswahl' and a['p'] == 'uebung':
                fl = [f['i'] for f in S.SPEC[key][e['lz']].get(platz, []) if 'i' in f]
                if a['o']['index'] in fl: bad += 1; print('ABWEICHUNG Auswahl', wo)
                elif fl: st['A'] += 1; n += 1 + (len(fl) == len(a['a']) - 1)   # alle anderen Optionen einzeln als falsch begründet: zählt als zweite Bestätigung
            st['zwei' if n >= 2 else 'eins' if n == 1 else 'ohne'] += 1
            if n < 2: offen.append(f"{e['lz']}#{platz}({a['p']},{a['y']},{n})")
    print(f"Einheit {key}: {st['n']} Aufgaben; Rechner C bestätigt {st['C']}, Rechner T bestätigt {st['T']}, Auswahl-Gegenprobe {st['A']}; zweifach bestätigt {st['zwei']}, einfach {st['eins']}, ohne {st['ohne']}; Abweichungen {bad}")
    if liste: print('   nicht zweifach:', ' '.join(offen))
    return bad


if __name__ == '__main__':
    keys = [a for a in sys.argv[1:] if a in G.CFG] or list(G.FERTIG)
    sys.exit(1 if sum(pruefe(k, '--liste' in sys.argv) for k in keys) else 0)
