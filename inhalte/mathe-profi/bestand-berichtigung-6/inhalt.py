"""Bestands-Berichtigung 6: π-Paket Klasse 9/10 und offene Toleranz-Grenzfälle (nur Daten; gelesen von bauen.py und nachrechnen.py).

Umfang (Auftrag): alle T7_PI-Fälle von tools/aufgaben_technik.py, die BB5 nicht behandelt hat (Kegel/Kugel 54, Trigonometrie 1; Kreis und Zylinder
sind in BB5 vollständig: 16 im Paket, 6 live schon gesperrt), dazu die zehn T3_TOLERANZ-Fälle ohne den BB4-Fall (gleichungen.ungleichungen #311).
Zusätzlich: raum.pyramide_kegel_kugel #232 – von T7 „nicht entscheidbar“ (c ist nur die fertige Zahl), von Hand nachgerechnet: mit 3,14 und mit dem
gerundeten Zwischenergebnis h ≈ 8,94 aus dem Lösungsweg liegt das Ergebnis außerhalb der Toleranz.

Verfahren π (wie BB5, erweitert um gerundete Zwischenergebnisse):
  * richtig müssen gelten: Rechnung mit π-Taste, mit 3,14, und jeweils mit gerundeten Zwischenergebnissen (WEGE). Zwischenergebnisse werden auf
    max(2, Stellen des Ergebnisses) Nachkommastellen gerundet (so rechnen die Lösungswege); dazu die Konstanten 4/3 · π ≈ 4,19 (Kugel) und
    180°/π ≈ 57,3° (Bogenmaß). Nicht abgedeckt (zu grob, im Bericht genannt): 4/3 ≈ 1,33, Zwischenergebnisse auf eine Stelle.
  * Toleranz = kleinste Stufe der Ergebnis-Rundung, die alle richtigen Wege (gerundet und ungerundet) einschließt.
  * kein typischer Fehlwert in der Toleranz: Fehlbilder (je mit π und mit 3,14) und „mit 3 statt π“; nachrechnen.py weist den Abstand nach.
  * Text: Satz „Rechne mit der π-Taste oder mit 3,14.“; die Rundung nennt jeder Text schon.
Verfahren Grenze (T3): Text verlangt eine Grenze (höchstens/mindestens); die Toleranz ließ Werte jenseits der Grenze gelten. Neu: Toleranz 0 (gestrichen),
  alle richtigen Wege führen genau auf den Sollwert; wo die Rundungsrichtung zählt, sagt der Text, wozu gerundet wird („so, dass … sicher …“).
"""
import json
import math
import re
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent.parent
PI_SATZ = 'Rechne mit der π-Taste oder mit 3,14.'
PIZ = re.compile(r'3\.14159\d*')


def _thema(th):
    return json.loads((WURZEL / f'inhalte/themen/{th}.json').read_text(encoding='utf-8'))['aufgaben']


def komma(x, d):
    s = f'{x:.{d}f}'
    ganz, _, rest = s.partition('.')
    g = ganz.lstrip('-')
    if len(g) > 4: g = ' '.join([g[:len(g) % 3]] * bool(len(g) % 3) + [g[i:i + 3] for i in range(len(g) % 3, len(g), 3)])
    return ('−' if x < 0 else '') + g + (',' + rest if rest else '')


def R(x, n):
    return round(x + 0.0, n)


def ev(e, pi):
    """Ausdruck mit PI, R(x, n), sqrt, sin, cos, ceil auswerten."""
    return eval(e, {'__builtins__': {}}, {'PI': pi, 'R': R, 'sqrt': math.sqrt, 'sin': math.sin, 'cos': math.cos, 'rad': math.radians,
                                         'ceil': math.ceil, 'floor': math.floor})


def zahl_txt(w, d):
    return komma(w, d).replace(',', '.').replace(' ', '')


def toleranz(soll, werte, d):
    step = 10 ** -d
    T = max(abs(v - soll) for v in werte)
    return round(math.ceil(round(T / step, 9)) * step, d)


def pi_paar(th, idx, ausdruck, wege, fehl, quelle='T7_PI (tools/aufgaben_technik.py)', grund=None):
    """π-Fall: Soll bleibt (exaktes π), Toleranz deckt π-Taste, 3,14 und gerundete Zwischenergebnisse; π-Satz in den Text; Fehlbilder außerhalb."""
    alt = _thema(th)[idx]
    d = int(re.search(r',\s*(\d)\)\s*$', alt['c']).group(1)) if re.search(r',\s*(\d)\)\s*$', alt['c']) else 0
    soll = alt['o']['wert']
    assert round(ev(ausdruck, math.pi), d) == soll, (th, idx, ev(ausdruck, math.pi), soll)
    assert abs(ev(ausdruck, math.pi) - ev(PIZ.sub('PI', alt['c'].replace('round(', '(', 1).rsplit(',', 1)[0] + ')'), math.pi)) < 1e-6, (th, idx, 'Ausdruck ≠ c')
    werte = []
    for w in [ausdruck] + list(wege):
        for p in (math.pi, 3.14):
            v = ev(w, p); werte += [v, round(v, d)]
    T = toleranz(soll, werte, d)
    o = dict(alt['o']); o['toleranz'] = T if d else int(T)
    r3 = round(ev(ausdruck, 3.14), d)
    fb = []
    for e, txt in fehl:
        w = round(ev(e, math.pi), d)
        fb.append((w if d else int(w), txt, zahl_txt(w, d)))
    return dict(q=('th', th, idx), art='toleranz', quelle=quelle,
                grund=grund or (f'Mit π ≈ 3,14 kommt {komma(r3, d)} heraus, die Toleranz {komma(alt["o"].get("toleranz", 0), d)} lässt nur das Ergebnis mit '
                                f'exaktem π ({komma(soll, d)}) gelten; der Text nennt nicht, womit gerechnet wird.'),
                aenderung=f'Satz „{PI_SATZ}“ in den Text; Toleranz {komma(T, d)} (π-Taste, 3,14 und gerundete Zwischenergebnisse richtig, Fehlwege bleiben '
                          f'falsch); Lösungsweg nennt das Ergebnis mit 3,14.',
                text=alt['f']['text'] + ' ' + PI_SATZ, o=o,
                o_grund=f'Toleranz {alt["o"].get("toleranz")} -> {o["toleranz"]}: mit π ≈ 3,14 ergibt sich {komma(r3, d)}; Wert {komma(soll, d)} bleibt.',
                w=alt['w'].rstrip() + f' Mit π ≈ 3,14 gerechnet: ≈ {komma(r3, d)}; auch das zählt als richtig.',
                fb=fb, r=[(str(soll), soll)], weg=(),
                pi=dict(ausdruck=ausdruck, wege=list(wege), stellen=d, fehl=[e for e, _ in fehl]))


# ---------------------------------------------------------------- Familien (raum.pyramide_kegel_kugel), aus c gelesen
TH = 'raum.pyramide_kegel_kugel'
Z = 2      # Zwischenergebnisse auf zwei Nachkommastellen (Ergebnisse hier mit 1 oder 2 Stellen)


def _num(s):
    return float(s) if '.' in s else int(s)


def kegel_familie(idx):
    a = _thema(TH)[idx]
    c = PIZ.sub('PI', a['c'])
    dg = 'Durchmesser' in a['f']['text']
    m = re.fullmatch(r'round\(\(?([\d.]+)(?: / 2\))? \*\* 2 \* ([\d.]+) \* PI / 3, (\d)\)', c)
    if m:                                                   # Kegelvolumen V = ⅓ π r² h
        r, h = (_num(m.group(1)) / 2 if '/ 2)' in c else _num(m.group(1))), _num(m.group(2))
        aus = f'PI*{r}**2*{h}/3'
        fehl = [(f'PI*{r}**2*{h}', 'das Drittel vergessen (Zylinder statt Kegel)'),
                (f'PI*{2 * r}**2*{h}/3', 'den Durchmesser statt des Radius genommen') if dg else (f'PI*{r}*{h}/3', 'den Radius nicht quadriert')]
        return aus, [f'R(PI*{r}**2,{Z})*{h}/3'], fehl
    m = re.fullmatch(r'round\(PI \* (\d+) \* (\d+), 1\)', c)
    if m:                                                   # Mantel M = π r s
        r, s = int(m.group(1)), int(m.group(2))
        return f'PI*{r}*{s}', [], [(f'PI*{r}**2+PI*{r}*{s}', 'die Grundfläche dazugezählt (Oberfläche statt Mantel)'),
                                    (f'2*PI*{r}*{s}', 'den Durchmesser statt des Radius genommen')]
    m = re.fullmatch(r'round\(PI \* (\d+) \*\* 2 \+ PI \* \1 \* \(\1 \*\* 2 \+ (\d+) \*\* 2\) / (\d+), 1\)', c)
    if m:                                                   # Oberfläche O = πr² + πrs, s aus Pythagoras
        r, h, s = map(int, m.groups())
        assert r * r + h * h == s * s
        return (f'PI*{r}**2+PI*{r}*{s}', [f'R(PI*{r}**2,{Z})+R(PI*{r}*{s},{Z})'],
                [(f'PI*{r}**2+PI*{r}*{h}', 'die Höhe statt der Mantellinie genommen'), (f'PI*{r}*{s}', 'nur den Mantel, die Grundfläche vergessen')])
    m = re.fullmatch(r'round\(4 \* PI \* ([\d.]+) \*\* 3 / 3, 1\)', c)
    if m:                                                   # Kugelvolumen
        r = _num(m.group(1))
        return (f'4*PI*{r}**3/3', [f'R(4*PI/3,{Z})*{r}**3', f'R(PI*{r}**3,{Z})*4/3'],
                [(f'4*PI*{2 * r}**3/3', 'den Durchmesser statt des Radius genommen') if dg else (f'4*PI*{r}**2/3', 'r² statt r³'),
                 (f'4*PI*{r}**2', 'die Oberflächenformel statt der Volumenformel')])
    m = re.fullmatch(r'round\(4 \* PI \* ([\d.]+) \*\* 2, 1\)', c)
    if m:                                                   # Kugeloberfläche
        r = _num(m.group(1))
        return (f'4*PI*{r}**2', [f'4*R(PI*{r}**2,{Z})', f'R(4*PI,{Z})*{r}**2'],                  # 4π ≈ 12,57 (Blindlösung)
                [(f'4*PI*{2 * r}**2', 'den Durchmesser statt des Radius genommen') if dg else (f'4*PI*{r}', 'den Radius nicht quadriert'),
                 (f'PI*{r}**2', 'nur die Kreisfläche (Faktor 4 vergessen)')])
    raise SystemExit(f'{TH} #{idx}: Rechnung {c} keiner Familie zugeordnet')


KEGEL_KUGEL = [84, 86, 88, 93, 97, 98, 99, 102, 114, 116, 117, 118, 120, 121, 125, 126, 127, 131, 133, 139, 141, 143, 145, 155, 156, 157, 158, 159, 160,
               163, 164, 170, 171, 172, 174, 176, 178, 179, 180, 182, 183, 185, 198, 199, 200, 201, 202, 203, 204, 213, 217, 221, 223]

PAARE = [pi_paar(TH, i, *kegel_familie(i)) for i in KEGEL_KUGEL]
PAARE += [
    pi_paar(TH, 222, '4*PI*(20**3-19**3)/3', [f'R(4*PI*20**3/3,{Z})-R(4*PI*19**3/3,{Z})', f'R(4*PI/3,{Z})*(20**3-19**3)'],
            [('4*PI*1**3/3', 'erst die Radien abgezogen, dann hoch 3 (Kugel mit r = 1 cm)'),
             ('4*PI*(20**3-18**3)/3', 'die Wanddicke doppelt abgezogen (Innenradius 18 cm)')]),
    pi_paar(TH, 232, 'PI*64*sqrt(80)/3', [f'PI*64*R(sqrt(80),{Z})/3', f'R(PI*64,{Z})*R(sqrt(80),{Z})/3'],
            [('PI*64*12/3', 'die Mantellinie 12 cm als Höhe genommen'), ('PI*144*sqrt(80)/3', 'den Kreisradius 12 cm als Kegelradius genommen')],
            quelle='π-Prüfung von Hand (T7 „nicht entscheidbar“, c ist nur die Zahl)',
            grund='Mit π ≈ 3,14 kommt 599,1 heraus, mit dem Zwischenergebnis h ≈ 8,94 aus dem Lösungsweg auch mit der π-Taste 599,2; die Toleranz 0,1 '
                  'lässt nur 599,5 gelten; der Text nennt nicht, womit gerechnet wird.'),
    pi_paar('funktionen.trig', 17, '4.9*180/PI', ['4.9*R(180/PI,1)', f'4.9*R(180/PI,{Z})'],
            [('4.9*PI/180', 'falsch herum umgerechnet (mal π : 180)'), ('4.9*180', 'nur mit 180 malgenommen, π vergessen')]),
]

# ---------------------------------------------------------------- Grenzfälle T3 (Toleranz gestrichen)
def grenz_paar(th, idx, text, wege, d, fb, grund, aenderung, art='toleranz', richtung='normal', w=None, quelle='T3_TOLERANZ (tools/aufgaben_technik.py)'):
    """Toleranz gestrichen; wege: richtige Rechnungen (mit PI, falls π vorkommt); richtung normal | auf | ab (Rundung, die der Text verlangt)."""
    alt = _thema(th)[idx]
    rnd = {'normal': lambda v: round(v, d), 'auf': lambda v: math.ceil(round(v * 10 ** d, 9)) / 10 ** d,
           'ab': lambda v: math.floor(round(v * 10 ** d, 9)) / 10 ** d}[richtung]
    pis = (math.pi, 3.14) if any('PI' in x for x in wege) else (math.pi,)
    ist = {round(rnd(ev(x, p)), d) for x in wege for p in pis}
    assert len(ist) == 1, (th, idx, ist)
    soll = ist.pop()
    soll = int(soll) if d == 0 else soll
    o = {k: v for k, v in alt['o'].items() if k != 'toleranz'}
    o['wert'] = soll
    dct = dict(q=('th', th, idx), art=art, quelle=quelle, grund=grund, aenderung=aenderung, text=text, o=o,
               o_grund=f'Toleranz {alt["o"].get("toleranz")} gestrichen: der Text verlangt eine Grenze; alle richtigen Wege führen genau auf '
                       f'{komma(soll, d)}' + ('' if soll == alt['o']['wert'] else f' (bisher {komma(alt["o"]["wert"], d)})') + '.',
               fb=[(x if d else int(x), t, zahl_txt(x, d)) for x, t in fb], r=[(str(soll), soll)], weg=(),
               grenze=dict(wege=list(wege), stellen=d, richtung=richtung))
    if w: dct['w'] = w
    if soll != alt['o']['wert']:                            # neue Lösung: Rechnung c mit der verlangten Rundung (wie trigo.rechtwinklig #117: + 0,05)
        assert richtung == 'auf' and d == 1 and isinstance(alt.get('c'), str) and alt['c'].endswith(', 1)'), (th, idx)
        dct['c'] = alt['c'][:-len(', 1)')] + ' + 0.05, 1)'
    return dct


_A = lambda th, i: _thema(th)[i]
PAARE += [
    grenz_paar('messen.prisma_zylinder', 123,
               'Ein zylinderförmiger Behälter soll 10 l fassen. Sein Radius ist 10 cm. Wie hoch muss er mindestens sein? Runde auf eine Stelle nach dem '
               'Komma so, dass die 10 l sicher hineinpassen. ' + PI_SATZ,
               ['10000/(PI*100)', f'10000/R(PI*100,{Z})'], 1,
               [(31.8, 'normal gerundet – 31,8 cm reichen nicht ganz'), (3.2, '10 l als 1 000 cm³ genommen'), (318.4, 'den Radius nicht quadriert')],
               'Gefragt ist die Mindesthöhe; Soll 31,8 liegt unter dem genauen Wert 31,83 (der Behälter fasst dann keine 10 l), und die Toleranz 0,1 ließ '
               '31,7 gelten. Mit 3,14 kommt 31,85 heraus.',
               'Text: „so, dass die 10 l sicher hineinpassen“ und π-Satz; Lösung 31,9 (aufgerundet), Toleranz gestrichen; Lösungsweg mit dem Aufrunden.',
               art='berichtigt', richtung='auf',
               w='10 l = 10 000 cm³. h = V : (π · r²) = 10 000 : (π · 100) ≈ 31,83 cm (mit 3,14: ≈ 31,85 cm). Damit 10 l sicher hineinpassen, wird '
                 'aufgerundet: 31,9 cm.'),
    grenz_paar('messen.prisma_zylinder', 210,
               'Eine Getränkedose soll 330 ml fassen und innen den Radius 3 cm haben. Wie hoch muss sie innen mindestens sein? Runde auf eine Stelle '
               'nach dem Komma so, dass die 330 ml sicher hineinpassen. ' + PI_SATZ,
               ['330/(PI*9)', f'330/R(PI*9,{Z})'], 1,
               [(35.1, 'den Radius nicht quadriert'), (3.0, 'den Durchmesser 6 cm statt des Radius genommen')],
               'Gefragt ist die Mindesthöhe; die Toleranz 0,1 ließ 11,6 cm gelten – darin haben keine 330 ml Platz.',
               'Text: „so, dass die 330 ml sicher hineinpassen“ und π-Satz; Toleranz gestrichen (π-Taste, 3,14 und Zwischenergebnis ergeben 11,7).',
               richtung='auf',
               w='330 ml = 330 cm³. h = V : (π · r²) = 330 : (π · 9) ≈ 11,67 cm (mit 3,14: ≈ 11,68 cm). Damit 330 ml sicher hineinpassen: 11,7 cm.'),
    grenz_paar(TH, 150,
               'Ein Partyhut (Kegelmantel ohne Boden) soll 20 cm hoch sein und unten 56 cm Umfang haben. Wie viel cm² Papier braucht man für den '
               'Mantel (ohne Klebefalz)? Runde auf ganze cm². ' + PI_SATZ,
               ['28*sqrt(400+(56/(2*PI))**2)', f'28*R(sqrt(400+R(56/(2*PI),{Z})**2),{Z})', f'PI*R(56/(2*PI),{Z})*R(sqrt(400+R(56/(2*PI),{Z})**2),{Z})'], 0,
               [(560, 'die Höhe statt der Mantellinie genommen'), (863, 'die Grundfläche dazugezählt')],
               '„mindestens“ verlangte eine Grenze, die Toleranz 1 ließ 612 cm² gelten. Aufrunden geht hier nicht sicher: der genaue Wert 613,09 liegt so '
               'knapp über 613, dass gerundete Zwischenergebnisse (r ≈ 8,91, s ≈ 21,89) auf 612,7 führen. Normal gerundet ergeben alle Wege 613.',
               '„mindestens“ gestrichen (Frage nach dem Papier für den Mantel), π-Satz; Toleranz gestrichen (alle Wege ergeben 613).'),
    grenz_paar('raum.schraegbilder', 133,
               _A('raum.schraegbilder', 133)['f']['text'] + ' ' + PI_SATZ, ['PI*5**2*12', f'R(PI*5**2,{Z})*12'], 0,
               [(2262, 'um die falsche Seite gedreht (r = 12 cm, h = 5 cm)'), (236, 'die Breite 5 cm als Durchmesser genommen')],
               'Die Toleranz 1 ließ 943 cm³ gelten – mehr, als die Vase höchstens fasst.',
               'π-Satz in den Text; Toleranz gestrichen (π-Taste, 3,14 und Zwischenergebnis ergeben 942).'),
    grenz_paar('stochastik.mehrstufig', 152,
               _A('stochastik.mehrstufig', 152)['f']['text'].replace('Runde auf drei Nachkommastellen.', 'Gib das Ergebnis auf drei Nachkommastellen gerundet an.'),
               ['1-0.96**20', '1-R(0.96**20,3)'], 3,
               [(0.442, 'nur P(keine fällt aus) berechnet'), (0.8, 'die Wahrscheinlichkeiten addiert: 20 · 0,04')],
               '„mindestens“ gehört hier zum Ereignis, nicht zur Rundung; die Toleranz 0,001 ist trotzdem unnötig: alle Wege (auch mit 0,442 als '
               'Zwischenergebnis) ergeben genau 0,558.',
               'Rundungssatz umformuliert (neue Fassung braucht anderen Text); Toleranz gestrichen.'),
    grenz_paar('trigo.pythagoras', 251,
               _A('trigo.pythagoras', 251)['f']['text'].replace('Runde auf ganze cm.', 'Runde auf ganze cm so, dass der Balken sicher aus dem Stamm passt.'),
               ['sqrt(1250)', f'sqrt(R(1250,{Z}))', 'R(50/sqrt(2),2)'], 0,
               [(36, 'aufgerundet – 36 cm passen nicht aus dem Stamm'), (25, 'den Radius als Seite genommen'), (50, 'den Durchmesser als Seite genommen')],
               'Gefragt ist die größte Seite; die Toleranz 1 ließ 36 cm gelten – das Quadrat passt dann nicht mehr in den Stamm.',
               'Text: „so, dass der Balken sicher aus dem Stamm passt“; Toleranz gestrichen.', richtung='ab'),
    grenz_paar('trigo.rechtwinklig', 117,
               _A('trigo.rechtwinklig', 117)['f']['text'].replace('Runde auf eine Nachkommastelle.', 'Runde auf eine Nachkommastelle so, dass die Leiter sicher reicht.'),
               ['4/sin(rad(75))', '4/R(sin(rad(75)),2)', '4/R(sin(rad(75)),3)'], 1,
               [(4.1, 'normal gerundet – 4,1 m sind zu kurz'), (3.9, 'mit sin malgenommen statt geteilt'), (15.5, 'cos statt sin genommen')],
               'Gefragt ist die Mindestlänge (Soll 4,2 aufgerundet); die Toleranz 0,1 ließ 4,1 m gelten – die Leiter reicht dann nicht.',
               'Text: „so, dass die Leiter sicher reicht“ (bisher nur im Tipp); Toleranz gestrichen.', richtung='auf'),
] + [
    grenz_paar('zahlen.schranken', i,
               _A('zahlen.schranken', i)['f']['text'].replace('Wie breit ist es mindestens? (auf zwei Nachkommastellen)',
                                                              'Was ist die größte Breite mit zwei Nachkommastellen, die du als Untergrenze garantieren kannst?'),
               [f'{a}/{l}'], 2, [(round(math.floor(round(a / l * 100, 9)) / 100 - 0.01, 2), 'zu vorsichtig – auch eine Untergrenze, aber nicht die größte')] + fb,
               'Gefragt ist die untere Schranke; die Toleranz 0,01 ließ einen Wert über der Schranke gelten. Blindlösung: die Rundungsrichtung war '
               'nicht erkennbar (wer bei „mindestens“ aufrundet, liegt über der Schranke).',
               'Text: „Gib eine Breite mit zwei Nachkommastellen an, die das Rechteck sicher mindestens hat.“ (Richtung begründbar: abrunden); '
               'Toleranz gestrichen; Fehlbild „aufgerundet“. Gegenprüfung 1314: „eine Breite …, die das Rechteck sicher mindestens hat“ ließ auch '
               'kleinere Untergrenzen zu – jetzt die GRÖSSTE garantierte Untergrenze; Fehlbild „zu vorsichtig“.', richtung='ab',
               w=(f'Breite = Fläche : Länge. Die Fläche ist mindestens {komma(a, 1)} cm². Die Länge ist kleiner als {komma(l, 1)} cm ({komma(l, 1)} cm würde '
                  f'schon aufgerundet) – diese Grenze wird nicht erreicht. Also ist die Breite immer größer als {komma(a, 1)} : {komma(l, 1)} = '
                  f'{komma(math.floor(a / l * 1000) / 1000, 3)}… cm. Die größte Zahl mit zwei Nachkommastellen, die darunter bleibt, ist '
                  f'{komma(math.floor(round(a / l * 100, 9)) / 100, 2)} cm.'))
    for i, a, l, fb in ((114, 76.5, 9.5, [(8.06, 'aufgerundet – über der kleinsten möglichen Breite 8,052…'), (8.56, 'mit den gerundeten Werten 77 : 9 gerechnet'),
                                          (9.12, 'größte Fläche durch kleinste Länge: 77,5 : 8,5')]),
                        (126, 80.5, 6.5, [(12.39, 'aufgerundet – über der kleinsten möglichen Breite 12,384…'), (13.5, 'mit den gerundeten Werten 81 : 6 gerechnet'),
                                          (14.82, 'größte Fläche durch kleinste Länge: 81,5 : 5,5')]),
                        (140, 51.5, 9.5, [(5.43, 'aufgerundet – über der kleinsten möglichen Breite 5,421…'), (5.78, 'mit den gerundeten Werten 52 : 9 gerechnet'),
                                          (6.18, 'größte Fläche durch kleinste Länge: 52,5 : 8,5')]))
]

# Arbeitskennungen BB6-01 … in der Reihenfolge der Liste
for _n, _p in enumerate(PAARE, 1):
    _p['bb'] = f'BB6-{_n:02d}'
SPERREN = []


def neue_zahlen(bb, text, ausdruck, wege, fehl, w, c, grund):
    """Stufe 2 (Vorgabe Projektleiter: Toleranz unter ±5): neue Zahlen für einen π-Fall; Art berichtigt, neue Lösung mit π-Taste."""
    i = next(n for n, x in enumerate(PAARE) if x['bb'] == bb)
    x = PAARE[i]
    alt = _thema(x['q'][1])[x['q'][2]]
    d = x['pi']['stellen']
    soll = round(ev(ausdruck, math.pi), d)
    werte = [v for e in [ausdruck] + wege for p in (math.pi, 3.14) for v in (ev(e, p), round(ev(e, p), d))]
    T = toleranz(soll, werte, d)
    assert T <= 5, (bb, T)
    r3 = round(ev(ausdruck, 3.14), d)
    o = dict(alt['o']); o['wert'] = soll; o['toleranz'] = T
    x.update(art='berichtigt', text=text + ' ' + PI_SATZ, o=o, c=c, grund=grund,
             aenderung=f'Neue Zahlen (Toleranz sonst über ±5), Lösung {komma(soll, d)}, Toleranz {komma(T, d)}; π-Satz in den Text; Fehlbilder neu.',
             o_grund=f'Neue Zahlen, neue Lösung {komma(soll, d)} (π-Taste); Toleranz {komma(T, d)} (3,14: {komma(r3, d)}).',
             w=w + f' Mit π ≈ 3,14 gerechnet: ≈ {komma(r3, d)}; auch das zählt als richtig.',
             fb=[(round(ev(e, math.pi), d), s, zahl_txt(round(ev(e, math.pi), d), d)) for e, s in fehl], r=[(str(soll), soll)],
             pi=dict(ausdruck=ausdruck, wege=list(wege), stellen=d, fehl=[e for e, _ in fehl]))


neue_zahlen('BB6-46', 'Eine Kugel hat 24 cm Durchmesser. Berechne das Volumen auf eine Nachkommastelle.', '4*PI*12**3/3',
            [f'R(4*PI/3,{Z})*12**3', f'R(PI*12**3,{Z})*4/3'],
            [('4*PI*24**3/3', 'den Durchmesser statt des Radius genommen'), ('4*PI*12**2', 'die Oberflächenformel statt der Volumenformel')],
            'r = 12 cm; V = ⁴⁄₃ · π · 12³ ≈ 7 238,2 cm³.', 'round(4 * 3.141592653590 * 12 ** 3 / 3, 1)',
            'Kugel mit 60 cm Durchmesser: mit π ≈ 3,14 kommt 113 040,0 statt 113 097,3 heraus; die Toleranz müsste ±57,3 sein (Vorgabe: unter ±5). '
            'Neue Zahlen (d = 24 cm): Toleranz ±3,7.')

# Stufe 2: live schon gesperrt (treffer_frei = 0 in kennnummern_lesen, Auskunft des Projektleiters) – entfallen wie in BB5: keine neue Fassung, nichts sperren.
_SCHON_GESPERRT = {'BB6-01': 15235, 'BB6-03': 15332, 'BB6-04': 10866, 'BB6-05': 15242, 'BB6-07': 10914, 'BB6-15': 15321, 'BB6-16': 10788, 'BB6-17': 15252,
                   'BB6-18': 15323, 'BB6-19': 15342, 'BB6-32': 15336, 'BB6-33': 15339, 'BB6-34': 15255, 'BB6-37': 15278, 'BB6-39': 10780, 'BB6-51': 15307,
                   'BB6-52': 15334, 'BB6-53': 10840, 'BB6-66': 31544}
ENTFALLEN = [dict(bb=_p['bb'], quelle=_p['quelle'], thema=_p['q'][1], index_in_datei=_p['q'][2], kennnummer_live=_SCHON_GESPERRT[_p['bb']],
                  art_vorher=_p['art'], grund='schon gesperrt, entfällt (live freigegeben = false; keine neue Fassung, nichts sperren)')
             for _p in PAARE if _p['bb'] in _SCHON_GESPERRT]
assert len(ENTFALLEN) == 19
PAARE = [_p for _p in PAARE if _p['bb'] not in _SCHON_GESPERRT]

# T7-„nicht entscheidbar“ (c ist nur die Zahl, π im Lösungsweg) in den Themen dieses Pakets und den übrigen Klasse-8–10-Themen mit π: von Hand
# nachgerechnet (Ausdruck mit PI, Stellen). nachrechnen.py prüft: π-Taste = Soll, 3,14 in der alten Toleranz – sonst gehört die Aufgabe ins Paket.
HAND = {
    'funktionen.trig': {0: ('2.5*180/PI', 1), 23: ('180/PI', 1), 25: ('40*PI/2/41', 2), 28: ('12*2*PI/3', 1), 31: ('8*3*PI/4', 1),
                        350: ('25-20*cos(PI/10*13)', 1), 353: ('365/3', 1), 356: ('20/3', 1)},
    'gleichungen.reinquadratisch': {142: ('sqrt(100/PI)', 2), 207: ('sqrt(80/PI)', 1), 217: ('sqrt(200/PI)', 1), 226: ('sqrt(250/PI)', 1),
                                    227: ('sqrt(300/PI)', 1), 234: ('sqrt(12)', 2)},
    'messen.koerper_darstellung': {92: ('22/(2*PI)', 1), 114: ('PI*10+2', 1)},
    'messen.kreisberechnung': {37: ('sqrt(78.5/PI)', 1), 58: ('sqrt(100/PI)', 1), 228: ('sqrt(100/PI+9)', 1), 242: ('2*PI-4', 2), 244: ('75.4/24', 2),
                               248: ('220/70', 2)},
    'messen.prisma_zylinder': {143: ('PI*27*4', 0), 144: ('PI*96*20/(0.01*20)/100', 0), 183: ('8*PI', 1), 185: ('PI/4*100', 1), 217: ('PI*4/2*1000/50', 0)},
    'raum.pyramide_kegel_kugel': {111: ('100*PI', 0), 123: ('0.5**(1/3)', 2), 148: ('sqrt(75)', 1), 154: ('sqrt(375)', 1),
                                  167: ('(3*4900/(4*PI))**(1/3)', 2), 168: ('2*sqrt(3217/(4*PI))', 1), 169: ('(3*4693/(4*PI))**(1/3)', 2),
                                  181: ('(3*4312/(4*PI))**(1/3)', 2), 184: ('sqrt(1167/(4*PI))', 2), 186: ('2*sqrt(7854/(4*PI))', 1),
                                  192: ('4/3*PI*(70/(2*PI))**3/1000', 2), 225: ('2*sqrt(36/(2*PI))', 2), 227: ('78*PI', 1)},
    'stochastik.mehrstufig': {258: ('4*236/300', 2), 262: ('3*PI/16', 3), 268: ('4*193/250', 2), 274: ('2000*PI/4', 0), 275: ('PI*400/2500', 2),
                              276: ('PI/2-1', 3), 280: ('4*470/600', 2)},
}
