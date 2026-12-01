#!/usr/bin/env python3
"""Drei neue Etappen für belegte Lücken der Realschule Bayern, Klasse 7 (Wahlpflichtfächergruppe I), Auftrag schreiber-kl7-luecken (02.12.2026).

Belege: inhalte/recherche/lehrplan-2026-12/fehlt-wirklich.md (Liste 1, Nr. 1–3) und abgleich.md; inhalte/pruefmaterial/rs/auswertung.md
(Abschnitt 2, Etappen-Lücken) und katalog.md (Form der Testaufgaben, nur Typ und Niveau übernommen; Zahlen, Einkleidung und Wortlaut eigen).

  46 abbildungen.kongruenz  · verketten   „Verschiebungen hintereinander“  (RS M7 2.4 Vektoraddition; Tests 4×)   nach vektor_koordinaten
                            · mittelpunkt „Mittelpunkt einer Strecke“      (RS M7 2.4 Streckenmittelpunkt; Tests 13×) nach verketten
  44 geometrie.konstruktion · seite_winkel „Größere Seite, größerer Winkel“ (RS M7 3.1 Seiten-Winkel-Beziehung; Tests 6×) nach konstruierbar

Wie bei luecken-kl7 (Achtzehnte Runde) werden die Karten NACH allen bisherigen Abschnitten des Generators eingesetzt: die Lernkarte an der Stelle
„nach <lernziel>“, das Lernziel in denselben Abschnitt, in teilfaehigkeiten und in bewertung.lernziele_vertiefung (wie die LK-Karten: ob die Etappe
je Schulart Pflicht ist, regelt die Lehrplan-Zuordnung zuordnung.etappen in der Datenbank), die Aufgaben HINTEN an aufgaben.
Alte Karten und Aufgaben bleiben Zeichen für Zeichen gleich (Register-Schlüssel T:<thema>#<Index> der alten Aufgaben unverändert).

Je Karte: 18 Übungen (Stufe 1/2/3 = 4/6/8 mit 2/≥3/≥5 Typen), 2 Knobel (bonus), 1 Test, 3 Korrektur, 6 Sicherung.
Jede Lösung wird hier nachgerechnet (Zahl/Lücken über „c“), jede Auswahl hat genau eine richtige Antwort (eigene Prüffunktion je Aufgabe, wo es
rechnerisch geht). Fehlbilder (typische falsche Antworten) stehen nicht in der Themen-Datei (das Format kennt kein Feld dafür), sondern in
inhalte/plan/luecken-kl7-rs-fehlbilder.json, je Aufgabe mit Register-Schlüssel, nachgerechneter Fehlantwort („c“) und Beschreibung.

Aufruf: aus den Generatoren (Abschnitt „LUECKEN-KL7-RS“) oder  python3 -I inhalte/generatoren/_luecken_kl7_rs.py --blind <ziel.json>  (Blindlösungs-Datei).
"""
import collections
import json
import math
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.dont_write_bytecode = True
HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
from _bausatz import jw, rechne  # noqa: E402

INHALTE = HIER.parent
THEMEN = INHALTE / 'themen'
KANN = INHALTE / 'kann'
FEHLBILDER = INHALTE / 'plan' / 'luecken-kl7-rs-fehlbilder.json'
QUELLE_SCHLUESSEL = 'luecken_kl7_rs'
PLAN = {('uebung', 1): 4, ('uebung', 2): 6, ('uebung', 3): 8, ('bonus', 3): 2, ('test', 2): 1, ('korrektur', 2): 3, ('sicherung', 2): 6}
HP = 'Trage die x- und die y-Koordinate ein.'
HV = 'Trage die erste und die zweite Zahl des Vektors ein.'


# ------------------------------------------------------------------ Schreibweise
def zf(n):
    v = Fr(n)
    s = str(v.numerator) if v.denominator == 1 else f'{float(v):g}'.replace('.', ',')
    return s.replace('-', '−')


def kz(n):
    """Zahl in einer Rechnung: negative Zahlen geklammert."""
    return f'({zf(n)})' if Fr(n) < 0 else zf(n)


def P(name, p):
    return f'{name}({zf(p[0])} | {zf(p[1])})'


def V(v):
    return f'({zf(v[0])} | {zf(v[1])})'


def cz(n):
    """Zahl als Python-Ausdruck für „c“."""
    n = Fr(n)
    s = str(n.numerator) if n.denominator == 1 else f'{n.numerator}/{n.denominator}'
    return f'({s})' if n < 0 else s


def mitte(a, b):
    return (Fr(a[0] + b[0], 2), Fr(a[1] + b[1], 2))


def add(*vs):
    return (sum(v[0] for v in vs), sum(v[1] for v in vs))


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


# ------------------------------------------------------------------ Aufgaben-Bausteine
class Fehlbild(dict):
    pass


def _fb_zahl(fb, wert):
    raus = []
    for x in fb:
        antwort, c, text = x[0], x[1], x[2]
        kennung = x[3] if len(x) > 3 else None
        assert rechne(c) == Fr(antwort), f'Fehlbild falsch nachgerechnet: {c} != {antwort}'
        assert Fr(antwort) != Fr(wert), f'Fehlbild gleich der Lösung: {text}'
        raus.append({'antwort': jw(Fr(antwort)), 'c': c, 'beschreibung': text, 'fehlbild': kennung})
    assert len({json.dumps(r['antwort']) for r in raus}) == len(raus), 'zwei Fehlbilder mit gleicher Antwort'
    return raus


def Z(text, wert, c, w, h=None, einheit=None, grafik=None, fb=()):
    assert rechne(c) == Fr(wert), f'Nachrechnung falsch: {c} = {rechne(c)}, Lösung {wert} ({text})'
    o = {'wert': jw(Fr(wert))}
    if einheit: o['einheit'] = einheit
    a = {'y': 'zahl', 'f': {'text': text}, 'o': o, 'c': c, 'w': w, 'h': h}
    if grafik is not None: a['f']['grafik'] = grafik
    a['_fb'] = _fb_zahl(fb, wert)
    return a


def L(text, schablone, werte, c, w, h, hinweis, grafik=None, fb=()):
    assert schablone.count('□') == len(werte) == len(c), (text, schablone)
    for ci, v in zip(c, werte):
        assert rechne(ci) == Fr(v), f'Lücke falsch: {ci} != {v} ({text})'
        assert Fr(v).denominator == 1, f'Lücke nicht ganzzahlig: {v} ({text})'
    a = {'y': 'luecken', 'f': {'text': text, 'schablone': schablone, 'hinweis': hinweis},
         'o': {'werte': [int(v) for v in werte]}, 'c': list(c), 'w': w, 'h': h}
    if grafik is not None: a['f']['grafik'] = grafik
    fbs = []
    for x in fb:
        luecke, antwort, cc, t = x[0], x[1], x[2], x[3]
        kennung = x[4] if len(x) > 4 else None
        assert 1 <= luecke <= len(werte)
        assert rechne(cc) == Fr(antwort), f'Fehlbild falsch nachgerechnet: {cc} != {antwort} ({text})'
        assert Fr(antwort).denominator == 1, f'Lücken-Fehlbild nicht ganzzahlig: {antwort}'
        assert Fr(antwort) != Fr(werte[luecke - 1]), f'Fehlbild gleich der Lösung: {t} ({text})'
        fbs.append({'luecke': luecke, 'antwort': int(antwort), 'c': cc, 'beschreibung': t, 'fehlbild': kennung})
    assert len({(r['luecke'], r['antwort']) for r in fbs}) == len(fbs), f'zwei Fehlbilder gleich ({text})'
    a['_fb'] = fbs
    return a


class Wahl:
    """Auswahl-Aufgaben mit verteilter Position der richtigen Antwort (fest, ohne Zufall: reihum die seltenste Stelle)."""

    def __init__(self):
        self.pos = collections.Counter()

    def __call__(self, text, richtig, falsche, w, h=None, grafik=None, pruef=None, pos=None):
        """falsche: Liste (Antwort, Beschreibung des Fehlers[, Kennung]). pruef(antwort) -> True, wenn die Antwort richtig ist."""
        opts = [str(f[0]) for f in falsche]
        assert 2 <= len(opts) <= 3 and len(set(opts + [richtig])) == len(opts) + 1, (text, opts)
        if pruef is not None:
            assert pruef(richtig), f'richtige Antwort fällt durch: {text}'
            for x in opts: assert not pruef(x), f'falsche Antwort wäre richtig: {text} / {x}'
        n = len(opts) + 1
        if pos is None:
            pos = min(range(n), key=lambda i: (self.pos[(n, i)], (i * 7 + len(text)) % n))
        self.pos[(n, pos)] += 1
        a_ = opts[:]
        a_.insert(pos, richtig)
        aufg = {'y': 'auswahl', 'f': {'text': text}, 'a': a_, 'o': {'index': pos}, 'w': w, 'h': h}
        if grafik is not None: aufg['f']['grafik'] = grafik
        aufg['_fb'] = [{'index': a_.index(str(f[0])), 'antwort': str(f[0]), 'beschreibung': f[1], 'fehlbild': f[2] if len(f) > 2 else None}
                       for f in falsche]
        return aufg


# ------------------------------------------------------------------ Zeichnungen
def koord(punkte=(), strecken=(), pfeile=(), rand=1):
    xs = [0] + [p[0] for p in punkte] + [s[i] for s in strecken for i in (0, 2)] + [q[i] for q in pfeile for i in (0, 2)]
    ys = [0] + [p[1] for p in punkte] + [s[i] for s in strecken for i in (1, 3)] + [q[i] for q in pfeile for i in (1, 3)]
    g = {'typ': 'koordinaten', 'x': [int(math.floor(min(xs))) - rand, int(math.ceil(max(xs))) + rand],
         'y': [int(math.floor(min(ys))) - rand, int(math.ceil(max(ys))) + rand]}
    if punkte: g['punkte'] = [{'x': jw(Fr(p[0])), 'y': jw(Fr(p[1])), **({'name': p[2]} if len(p) > 2 else {})} for p in punkte]
    if strecken: g['strecken'] = [[jw(Fr(v)) for v in s[:4]] + list(s[4:]) for s in strecken]
    if pfeile: g['pfeile'] = [[jw(Fr(v)) for v in q[:4]] + list(q[4:]) for q in pfeile]
    return g


def dreieck_seiten(a, b, c):
    """Ecken A, B, C eines Dreiecks mit a = BC, b = CA, c = AB (maßstäblich): A im Ursprung, B auf der x-Achse."""
    assert a + b > c and a + c > b and b + c > a
    x = (b * b + c * c - a * a) / (2 * c)
    y = math.sqrt(b * b - x * x)
    return {'A': (0.0, 0.0), 'B': (float(c), 0.0), 'C': (x, y)}


def dreieck_winkel(al, be, c=6.0):
    """Ecken eines Dreiecks mit Winkeln al bei A, be bei B und c = AB (maßstäblich)."""
    ga = 180 - al - be
    b = c * math.sin(math.radians(be)) / math.sin(math.radians(ga))
    return {'A': (0.0, 0.0), 'B': (c, 0.0), 'C': (b * math.cos(math.radians(al)), b * math.sin(math.radians(al)))}


def winkel_bei(pk, s):
    """Winkel (Grad) an der Ecke s."""
    o = [k for k in pk if k != s]
    v1 = (pk[o[0]][0] - pk[s][0], pk[o[0]][1] - pk[s][1])
    v2 = (pk[o[1]][0] - pk[s][0], pk[o[1]][1] - pk[s][1])
    return math.degrees(math.acos((v1[0] * v2[0] + v1[1] * v2[1]) / math.hypot(*v1) / math.hypot(*v2)))


def figur(pk, namen=None, linien=(), winkel=()):
    """pk: {'A': (x, y), …} in der Reihenfolge A, B, C; namen: neue Namen der Ecken."""
    namen = namen or {k: k for k in pk}
    g = {'typ': 'figur', 'punkte': {namen[k]: [round(v[0], 3), round(v[1], 3)] for k, v in pk.items()},
         'flaeche': [namen[k] for k in pk]}
    g['linien'] = [list(x) for x in linien] if linien else [[namen[p], namen[q]] for p, q in (('A', 'B'), ('B', 'C'), ('C', 'A'))]
    if winkel: g['winkel'] = [list(x) for x in winkel]
    return g


# ================================================================== Karte 1: verketten (46)
def karte_verketten():
    v, w = (3, 1), (2, -4)
    s = add(v, w)
    bild = koord(pfeile=[(0, 0, 3, 1, 'v'), (3, 1, 5, -3, 'w')], rand=1)
    karte = {
        'lernziel': 'verketten', 'titel': 'Verschiebungen hintereinander',
        'einstieg': 'Ein Lieferroboter fährt erst 3 Felder nach rechts und 1 nach oben. Dann fährt er 2 nach rechts und 4 nach unten. '
                    'Eine einzige Fahrt ersetzt beide. Man sagt: Die Verschiebungen werden ⟦verkettet⟧.',
        'woerter': [['verkettet', 'zwei Verschiebungen direkt hintereinander ausgeführt'],
                    ['Pfeilkette', 'Pfeile, bei denen der nächste an der Spitze des vorigen beginnt'],
                    ['v + w', 'Summe der Vektoren: ein Pfeil für „erst v, dann w“']],
        'bild': bild,
        'schritte': [
            {'text': f'Erst v = {V(v)}, dann w = {V(w)}: eine Pfeilkette.', 'bild': {'pfeile': bild['pfeile']}},
            {'text': 'Rechts zusammen: 3 + 2 = 5. Oben zusammen: 1 + (−4) = −3.'},
            {'text': f'Also ist v + w = ⟦{V(s)}⟧. Ein Pfeil ersetzt beide Fahrten.',
             'bild': {'pfeile': bild['pfeile'] + [[0, 0, 5, -3, 'v + w']]}},
            {'text': 'Probe: Auch w + v ergibt (5 | −3). Die Reihenfolge ist egal.'},
            {'text': 'Rückwärts: w = (5 | −3) − (3 | 1) = ⟦(2 | −4)⟧.'},
        ],
        'fehler': 'Nicht über Kreuz rechnen: 3 + (−4) und 1 + 2 mischt rechts und oben. Der Roboter käme bei (−1 | 3) an statt bei (5 | −3).',
        'fehler_bild': {'pfeile': bild['pfeile'] + [[0, 0, -1, 3, 'falsch']]},
        'regel': 'Hintereinander verschieben heißt: Vektoren ⟦addieren⟧. Rechne v + w = (erste Zahlen addiert | zweite Zahlen addiert).',
    }
    kann = 'zwei oder mehr Verschiebungen zu einer einzigen zusammenfassen und den fehlenden Vektor einer Pfeilkette berechnen'
    A = Wahl()
    VW = lambda x: x
    L_ = 'verketten'
    aufg = []

    def U(s_, g, a):
        aufg.append(('uebung', s_, g, a))

    def kreuz(v_, w_):
        return (v_[0] + w_[1], v_[1] + w_[0])

    # ---- Stufe 1
    v1, w1 = (3, -5), (-1, 2)
    U(1, 'direkt', L(f'Berechne v + w für v = {V(v1)} und w = {V(w1)}.', '(□ | □)', add(v1, w1),
                     [f'{cz(v1[0])} + {cz(w1[0])}', f'{cz(v1[1])} + {cz(w1[1])}'],
                     f'Erste Zahlen: {zf(v1[0])} + {kz(w1[0])} = {zf(v1[0] + w1[0])}. Zweite Zahlen: {zf(v1[1])} + {kz(w1[1])} = {zf(v1[1] + w1[1])}. '
                     f'v + w = {V(add(v1, w1))}.',
                     'Addiere die ersten Zahlen und die zweiten Zahlen getrennt.', HV,
                     fb=[(1, kreuz(v1, w1)[0], f'{cz(v1[0])} + {cz(w1[1])}', 'über Kreuz addiert (erste Zahl von v mit zweiter Zahl von w)'),
                         (1, v1[0] - w1[0], f'{cz(v1[0])} - {cz(w1[0])}', 'subtrahiert statt addiert (v − w)')]))
    v2, w2 = (4, 1), (-2, 3)
    s2 = add(v2, w2)
    g2 = koord(pfeile=[(0, 0, 4, 1, 'v'), (4, 1, 2, 4, 'w')])
    U(1, 'erkennen', A('Die Zeichnung zeigt eine Pfeilkette: erst v, dann w. Welcher Vektor ersetzt beide Verschiebungen?', V(s2),
                       [(V(sub(v2, w2)), 'v − w gerechnet'), (V(kreuz(v2, w2)), 'über Kreuz addiert'), (V(w2), 'nur den zweiten Pfeil abgelesen')],
                       f'Abgelesen: v = {V(v2)}, w = {V(w2)}. v + w = (4 + (−2) | 1 + 3) = {V(s2)}. Das ist der Pfeil vom Anfang von v zur Spitze von w.',
                       'Der neue Pfeil geht vom Anfang des ersten Pfeils zur Spitze des letzten.', grafik=g2))
    v3, w3 = (-4, 1), (6, 3)
    U(1, 'direkt', L(f'Ein Punkt wird erst mit v = {V(v3)} und danach mit w = {V(w3)} verschoben. Mit welchem einzelnen Vektor geht das in einem Schritt?',
                     '(□ | □)', add(v3, w3), [f'{cz(v3[0])} + {cz(w3[0])}', f'{cz(v3[1])} + {cz(w3[1])}'],
                     f'v + w = ({zf(v3[0])} + {zf(w3[0])} | {zf(v3[1])} + {zf(w3[1])}) = {V(add(v3, w3))}.',
                     'Zwei Verschiebungen hintereinander: Vektoren addieren.', HV,
                     fb=[(1, w3[0] - v3[0], f'{cz(w3[0])} - {cz(v3[0])}', 'w − v gerechnet'),
                         (1, kreuz(v3, w3)[0], f'{cz(v3[0])} + {cz(w3[1])}', 'über Kreuz addiert')]))
    v4, w4 = (2, 5), (-3, 1)
    U(1, 'erkennen', A(f'Welche Rechnung beschreibt: erst mit v = {V(v4)} verschieben, dann mit w = {V(w4)}?',
                       '(2 + (−3) | 5 + 1)',
                       [('(2 + 5 | −3 + 1)', 'die Zahlen innerhalb eines Vektors addiert'),
                        ('(2 − (−3) | 5 − 1)', 'subtrahiert statt addiert'),
                        ('(2 · (−3) | 5 · 1)', 'multipliziert statt addiert')],
                       'Erste Zahlen zusammen, zweite Zahlen zusammen: (2 + (−3) | 5 + 1) = (−1 | 6).',
                       'Was gehört bei beiden Vektoren zu „nach rechts“, was zu „nach oben“?'))
    # ---- Stufe 2
    v5, ges5 = (5, -2), (1, 4)
    w5 = sub(ges5, v5)
    U(2, 'umkehr', L(f'Ein Punkt wird erst mit v = {V(v5)} und dann mit einem Vektor w verschoben. Insgesamt ist er um {V(ges5)} gewandert. Berechne w.',
                     'w = (□ | □)', w5, [f'{cz(ges5[0])} - {cz(v5[0])}', f'{cz(ges5[1])} - {cz(v5[1])}'],
                     f'v + w = {V(ges5)}, also w = {V(ges5)} − {V(v5)} = ({zf(ges5[0])} − {zf(v5[0])} | {zf(ges5[1])} − {kz(v5[1])}) = {V(w5)}. '
                     f'Probe: {V(v5)} + {V(w5)} = {V(ges5)}.',
                     'Was muss zu v noch dazukommen, damit das Ganze herauskommt?', HV,
                     fb=[(1, ges5[0] + v5[0], f'{cz(ges5[0])} + {cz(v5[0])}', 'v zum Gesamtvektor addiert statt abgezogen'),
                         (1, v5[0] - ges5[0], f'{cz(v5[0])} - {cz(ges5[0])}', 'falsch herum abgezogen (v − Gesamtvektor)')]))
    v6, w6 = (7, -2), (-3, 6)
    U(2, 'einkleidung', L('Ein Schiff fährt erst 7 km nach Osten und 2 km nach Süden, danach 3 km nach Westen und 6 km nach Norden. '
                          'Schreibe Vektoren als (nach Osten | nach Norden) in km; Westen und Süden sind negativ. Mit welchem Vektor wäre es direkt zum Ziel gefahren?',
                          '(□ | □)', add(v6, w6), [f'{cz(v6[0])} + {cz(w6[0])}', f'{cz(v6[1])} + {cz(w6[1])}'],
                          f'Erste Fahrt (7 | −2), zweite Fahrt (−3 | 6). Zusammen: (7 + (−3) | −2 + 6) = {V(add(v6, w6))}: 4 km nach Osten und 4 km nach Norden.',
                          'Schreibe beide Fahrten als Vektoren und addiere sie.', HV,
                          fb=[(1, 10, '7 + 3', 'Vorzeichen weggelassen: Westen nicht negativ geschrieben'),
                              (1, 5, '7 + (-2)', 'die beiden Zahlen der ersten Fahrt addiert')]))
    p7, v7, w7 = (-2, 3), (4, -6), (-1, 5)
    e7 = add(p7, v7, w7)
    U(2, 'mehrschritt', L(f'{P("P", p7)} wird erst mit v = {V(v7)} und danach mit w = {V(w7)} verschoben. Wo liegt der Bildpunkt P″?',
                          'P″(□ | □)', e7, [f'{cz(p7[0])} + {cz(v7[0])} + {cz(w7[0])}', f'{cz(p7[1])} + {cz(v7[1])} + {cz(w7[1])}'],
                          f'P′ = ({zf(p7[0])} + {zf(v7[0])} | {zf(p7[1])} + {kz(v7[1])}) = {V(add(p7, v7))}. '
                          f'P″ = ({zf(add(p7, v7)[0])} + {kz(w7[0])} | {zf(add(p7, v7)[1])} + {zf(w7[1])}) = {V(e7)}. Oder gleich mit v + w = {V(add(v7, w7))}.',
                          'Verschiebe zweimal hintereinander – oder addiere zuerst die Vektoren.', HP,
                          fb=[(1, p7[0] + v7[0], f'{cz(p7[0])} + {cz(v7[0])}', 'nur mit v verschoben, w vergessen'),
                              (1, v7[0] + w7[0], f'{cz(v7[0])} + {cz(w7[0])}', 'nur v + w berechnet, den Startpunkt vergessen')]))
    v8, w8 = (3, -2), (2, 5)
    g8 = koord(pfeile=[(-3, 1, 0, -1, 'v'), (0, -1, 2, 4, 'w')])
    U(2, 'darstellung', L('Lies die Vektoren v und w aus der Zeichnung ab und gib v + w an.', 'v + w = (□ | □)', add(v8, w8),
                          [f'{cz(v8[0])} + {cz(w8[0])}', f'{cz(v8[1])} + {cz(w8[1])}'],
                          f'v geht 3 nach rechts und 2 nach unten: v = {V(v8)}. w geht 2 nach rechts und 5 nach oben: w = {V(w8)}. v + w = {V(add(v8, w8))}.',
                          'Zähle bei jedem Pfeil die Kästchen nach rechts und nach oben (nach unten negativ).', HV, grafik=g8,
                          fb=[(1, kreuz(v8, w8)[0], f'{cz(v8[0])} + {cz(w8[1])}', 'über Kreuz addiert')]))
    v9, w9s = (-3, 8), (2, 5)
    U(2, 'umkehr', L(f'Für zwei Vektoren gilt v + w = {V(v9)}. Es ist w = {V(w9s)}. Gib v an.', 'v = (□ | □)', sub(v9, w9s),
                     [f'{cz(v9[0])} - {cz(w9s[0])}', f'{cz(v9[1])} - {cz(w9s[1])}'],
                     f'v = {V(v9)} − {V(w9s)} = ({zf(v9[0])} − {zf(w9s[0])} | {zf(v9[1])} − {zf(w9s[1])}) = {V(sub(v9, w9s))}. '
                     f'Probe: {V(sub(v9, w9s))} + {V(w9s)} = {V(v9)}.',
                     'Ziehe den bekannten Vektor von der Summe ab.', HV,
                     fb=[(1, v9[0] + w9s[0], f'{cz(v9[0])} + {cz(w9s[0])}', 'addiert statt abgezogen'),
                         (1, w9s[0] - v9[0], f'{cz(w9s[0])} - {cz(v9[0])}', 'falsch herum abgezogen (w − Summe)')]))
    u10, v10, w10 = (2, -1), (-5, 4), (6, 3)
    U(2, 'mehrschritt', L(f'Berechne u + v + w für u = {V(u10)}, v = {V(v10)} und w = {V(w10)}.', '(□ | □)', add(u10, v10, w10),
                          [f'{cz(u10[0])} + {cz(v10[0])} + {cz(w10[0])}', f'{cz(u10[1])} + {cz(v10[1])} + {cz(w10[1])}'],
                          f'Erste Zahlen: 2 + (−5) + 6 = 3. Zweite Zahlen: −1 + 4 + 3 = 6. Ergebnis {V(add(u10, v10, w10))}.',
                          'Bei drei Vektoren genauso: alle ersten Zahlen, dann alle zweiten Zahlen addieren.', HV,
                          fb=[(1, 2 + 5 + 6, '2 + 5 + 6', 'das Minus bei −5 übersehen'),
                              (1, -3, '2 + (-5)', 'den dritten Vektor vergessen')]))
    # ---- Stufe 3
    U(3, 'fehler', A('Ein Kind rechnet: (4 | −2) + (−1 | 5) = (4 + 5 | −2 + (−1)) = (9 | −3). Was stimmt?',
                     'Falsch: Es hat über Kreuz addiert. Richtig ist (3 | 3).',
                     [('Richtig: Man addiert die Zahlen über Kreuz.', 'Fehler nicht erkannt'),
                      ('Falsch: Man muss abziehen. Richtig ist (5 | −7).', 'Addition mit Subtraktion verwechselt'),
                      ('Falsch: Richtig ist (9 | 3), nur ein Vorzeichen stimmt nicht.', 'Kreuzrechnung beibehalten, nur Vorzeichen geändert')],
                     'Erste Zahlen gehören zusammen: 4 + (−1) = 3. Zweite Zahlen: −2 + 5 = 3. Richtig ist (3 | 3); das Kind hat 4 mit 5 und −2 mit −1 verbunden.',
                     'Rechne selbst und vergleiche, welche Zahlen das Kind zusammengezählt hat.'))
    p13, v13, w13 = (5, 8), (3, -4), (-6, 1)
    e13 = add(p13, v13, w13)
    U(3, 'rueckwaerts', L(f'Ein Punkt P wird erst mit v = {V(v13)} und dann mit w = {V(w13)} verschoben. Er landet bei {P("P″", e13)}. Wo lag P?',
                          'P(□ | □)', p13, [f'{cz(e13[0])} - {cz(v13[0])} - {cz(w13[0])}', f'{cz(e13[1])} - {cz(v13[1])} - {cz(w13[1])}'],
                          f'v + w = {V(add(v13, w13))}. Rückwärts: P = P″ − (v + w) = ({zf(e13[0])} − {kz(add(v13, w13)[0])} | {zf(e13[1])} − {kz(add(v13, w13)[1])}) = {V(p13)}. '
                          f'Probe: {V(p13)} + {V(add(v13, w13))} = {V(e13)}.',
                          'Gehe den Weg zurück: Welche Verschiebung macht beide zusammen rückgängig?', HP,
                          fb=[(1, e13[0] + v13[0] + w13[0], f'{cz(e13[0])} + {cz(v13[0])} + {cz(w13[0])}', 'die Vektoren noch einmal addiert statt abgezogen'),
                              (2, e13[1] - v13[1], f'{cz(e13[1])} - {cz(v13[1])}', 'nur v rückgängig gemacht, w vergessen')]))
    U(3, 'begruenden', A('Stimmt: Erst mit v und dann mit w verschieben führt immer zum selben Punkt wie erst mit w und dann mit v?',
                         'Ja: v + w und w + v haben dieselben Zahlen, weil man beim Addieren tauschen darf.',
                         [('Nein: Die Reihenfolge ändert immer den Endpunkt.', 'Reihenfolge für wichtig gehalten'),
                          ('Nur, wenn v und w gleich lang sind.', 'unnötige Bedingung'),
                          ('Nur, wenn beide Vektoren nach rechts zeigen.', 'unnötige Bedingung')],
                         'v + w = (v₁ + w₁ | v₂ + w₂) und w + v = (w₁ + v₁ | w₂ + v₂). Beim Addieren darf man tauschen, also ist das derselbe Vektor. '
                         'Beispiel: (3 | 1) + (2 | −4) = (5 | −3) = (2 | −4) + (3 | 1).',
                         'Probiere es mit zwei Vektoren aus und denke an die Regel für Plus.'))
    ab, ad = (5, 1), (2, 4)
    U(3, 'verknuepfen', L(f'ABCD ist ein Parallelogramm. Zur Erinnerung: Gegenüberliegende Seiten eines Parallelogramms sind gleich lang und parallel. '
                          f'Der Vektor von A nach B ist {V(ab)}, der Vektor von A nach D ist {V(ad)}. Welcher Vektor führt von A nach C?',
                          '(□ | □)', add(ab, ad), [f'{cz(ab[0])} + {cz(ad[0])}', f'{cz(ab[1])} + {cz(ad[1])}'],
                          f'Im Parallelogramm ist der Vektor von B nach C gleich dem von A nach D: {V(ad)}. Von A nach C: erst A → B, dann B → C. '
                          f'{V(ab)} + {V(ad)} = {V(add(ab, ad))}.',
                          'Von A nach C kommst du über B. Welcher Vektor führt im Parallelogramm von B nach C?', HV,
                          fb=[(1, ab[0] - ad[0], f'{cz(ab[0])} - {cz(ad[0])}', 'AB − AD gerechnet (das ist der Vektor von D nach B)')]))
    s15, z15, v15, w15 = (1, 2), (9, -3), (4, 3), (-2, -1)
    d15 = sub(sub(z15, s15), add(v15, w15))
    U(3, 'transfer', L(f'Eine Drohne soll von {P("S", s15)} nach {P("Z", z15)}. Sie fliegt erst mit v = {V(v15)} und dann mit w = {V(w15)}. '
                       'Mit welchem dritten Vektor kommt sie genau ans Ziel?',
                       '(□ | □)', d15, [f'{cz(z15[0])} - {cz(s15[0])} - {cz(v15[0])} - {cz(w15[0])}', f'{cz(z15[1])} - {cz(s15[1])} - {cz(v15[1])} - {cz(w15[1])}'],
                       f'Ganzer Weg: Z − S = {V(sub(z15, s15))}. Schon geflogen: v + w = {V(add(v15, w15))}. '
                       f'Rest: {V(sub(z15, s15))} − {V(add(v15, w15))} = {V(d15)}. Probe: {V(add(v15, w15))} + {V(d15)} = {V(sub(z15, s15))}.',
                       'Der ganze Weg von S nach Z ist eine Pfeilkette aus drei Pfeilen.', HV,
                       fb=[(1, z15[0] - s15[0], f'{cz(z15[0])} - {cz(s15[0])}', 'nur Z − S, die schon geflogenen Vektoren vergessen'),
                           (1, z15[0] - v15[0] - w15[0], f'{cz(z15[0])} - {cz(v15[0])} - {cz(w15[0])}', 'den Startpunkt S vergessen')]))
    U(3, 'pruefung', A('A, B, C und D sind vier Punkte. Man verschiebt erst mit dem Vektor von A nach B, dann mit dem von B nach C und dann mit dem von C nach D. '
                       'Welcher einzelne Vektor ersetzt diese drei Verschiebungen?',
                       'der Vektor von A nach D',
                       [('der Vektor von D nach A', 'Richtung verwechselt'),
                        ('der Vektor von A nach C', 'die letzte Verschiebung vergessen'),
                        ('der Vektor von B nach D', 'die erste Verschiebung vergessen')],
                       'Die drei Pfeile bilden eine Pfeilkette A → B → C → D. Der Ersatzpfeil geht vom Anfang der Kette (A) zu ihrem Ende (D).',
                       'Wo beginnt die Pfeilkette, und wo endet sie?'))
    U(3, 'parameter', Z('Für eine Zahl a ist v = (a | 3) und w = (5 | 2 − a). Für welche Zahl a verschiebt v + w einen Punkt nur nach oben oder unten, '
                        'aber nicht nach links oder rechts?', -5, '-5',
                        'v + w = (a + 5 | 3 + 2 − a) = (a + 5 | 5 − a). Nicht nach links oder rechts heißt: erste Zahl 0. a + 5 = 0, also a = −5. '
                        'Dann ist v + w = (0 | 10).',
                        'Welche Zahl von v + w gibt an, wie weit nach rechts oder links es geht?',
                        fb=[(5, '5', 'Vorzeichen beim Umstellen falsch (a + 5 = 0 als a = 5 gelesen)'),
                            (2, '2', 'die zweite Zahl 0 gesetzt (2 − a = 0) und nur w betrachtet')]))
    p18, v18, w18 = (4, -1), (-3, 5), (6, -2)
    p18s = add(p18, v18)
    U(3, 'pruefung', L(f'{P("P", p18)} wird mit v = {V(v18)} auf P′ verschoben, danach P′ mit w = {V(w18)} auf P″. '
                       'a) Berechne P′. b) Gib den Vektor an, der P direkt auf P″ verschiebt.',
                       'P′(□ | □); (□ | □)', [p18s[0], p18s[1], add(v18, w18)[0], add(v18, w18)[1]],
                       [f'{cz(p18[0])} + {cz(v18[0])}', f'{cz(p18[1])} + {cz(v18[1])}', f'{cz(v18[0])} + {cz(w18[0])}', f'{cz(v18[1])} + {cz(w18[1])}'],
                       f'a) P′ = (4 + (−3) | −1 + 5) = {V(p18s)}. b) v + w = (−3 + 6 | 5 + (−2)) = {V(add(v18, w18))}. '
                       f'Probe: P″ = {V(add(p18s, w18))} = {V(p18)} + {V(add(v18, w18))}.',
                       'Teil b brauchst du P′ nicht: Zwei Verschiebungen hintereinander ergeben v + w.', 'Erst P′ (x, y), dann den Vektor.',
                       fb=[(3, add(p18s, w18)[0], f'{cz(p18s[0])} + {cz(w18[0])}', 'in b) den Bildpunkt P″ statt des Vektors angegeben')]))
    # ---- Knobel
    aufg.append(('bonus', 3, 'knobel', L(
        'Ein Roboter startet bei (0 | 0). Seine 1. Fahrt ist 1 Einheit lang, die 2. Fahrt 2 Einheiten, die 3. Fahrt 3 Einheiten und so weiter. '
        'Die Richtungen wechseln der Reihe nach: rechts, oben, links, unten, rechts, oben, … Wo steht er nach 8 Fahrten?',
        '(□ | □)', [-4, -4], ['1 - 3 + 5 - 7', '2 - 4 + 6 - 8'],
        'Als Vektoren: (1 | 0), (0 | 2), (−3 | 0), (0 | −4), (5 | 0), (0 | 6), (−7 | 0), (0 | −8). '
        'Erste Zahlen: 1 − 3 + 5 − 7 = −4. Zweite Zahlen: 2 − 4 + 6 − 8 = −4. Er steht bei (−4 | −4).',
        'Schreibe jede Fahrt als Vektor. Addiere dann getrennt die ersten und die zweiten Zahlen – vielleicht paarweise.', HP)))
    aufg.append(('bonus', 3, 'knobel', Z(
        'Ein Roboter macht genau 7 Fahrten. Jede Fahrt ist entweder a = (2 | 1) oder b = (1 | 3). Er startet bei (0 | 0) und kommt bei (11 | 13) an. '
        'Wie oft ist er die Fahrt b gefahren?', 3, '7 - (11 - 7)',
        'Wären alle 7 Fahrten b, käme er bei x = 7 an. Jede Fahrt a statt b bringt 1 mehr nach rechts (2 statt 1). Für x = 11 braucht er 11 − 7 = 4 Fahrten a, '
        'also 7 − 4 = 3 Fahrten b. Probe: 4 · (2 | 1) + 3 · (1 | 3) = (8 + 3 | 4 + 9) = (11 | 13).',
        'Stell dir vor, alle Fahrten wären b. Was ändert sich, wenn du eine davon durch a ersetzt?',
        fb=[(4, '11 - 7', 'die Zahl der Fahrten a angegeben'), (7, '7', 'alle Fahrten als b gezählt')])))
    # ---- Test, Korrektur, Sicherung (ohne Tipp)
    v_t, ges_t = (-2, 7), (3, -1)
    aufg.append(('test', 2, None, L(f'Ein Punkt wird erst mit v = {V(v_t)} und dann mit einem Vektor w verschoben. Insgesamt wandert er um {V(ges_t)}. Berechne w.',
                                    'w = (□ | □)', sub(ges_t, v_t), [f'{cz(ges_t[0])} - {cz(v_t[0])}', f'{cz(ges_t[1])} - {cz(v_t[1])}'],
                                    f'w = {V(ges_t)} − {V(v_t)} = (3 − (−2) | −1 − 7) = {V(sub(ges_t, v_t))}. Probe: {V(v_t)} + {V(sub(ges_t, v_t))} = {V(ges_t)}.',
                                    None, HV, fb=[(1, ges_t[0] + v_t[0], f'{cz(ges_t[0])} + {cz(v_t[0])}', 'v addiert statt abgezogen')])))
    for vv, ww in (((-6, 2), (4, 3)), ((1, -7), (5, -2))):
        aufg.append(('korrektur', 2, None, L(f'Berechne v + w für v = {V(vv)} und w = {V(ww)}.', '(□ | □)', add(vv, ww),
                                             [f'{cz(vv[0])} + {cz(ww[0])}', f'{cz(vv[1])} + {cz(ww[1])}'],
                                             f'({zf(vv[0])} + {kz(ww[0])} | {zf(vv[1])} + {kz(ww[1])}) = {V(add(vv, ww))}.', None, HV,
                                             fb=[(1, kreuz(vv, ww)[0], f'{cz(vv[0])} + {cz(ww[1])}', 'über Kreuz addiert')])))
    s_k, v_k = (4, 0), (7, -3)
    aufg.append(('korrektur', 2, None, L(f'Für zwei Vektoren gilt v + w = {V(s_k)}. Es ist v = {V(v_k)}. Gib w an.', 'w = (□ | □)', sub(s_k, v_k),
                                         [f'{cz(s_k[0])} - {cz(v_k[0])}', f'{cz(s_k[1])} - {cz(v_k[1])}'],
                                         f'w = {V(s_k)} − {V(v_k)} = (4 − 7 | 0 − (−3)) = {V(sub(s_k, v_k))}.', None, HV,
                                         fb=[(1, s_k[0] + v_k[0], f'{cz(s_k[0])} + {cz(v_k[0])}', 'addiert statt abgezogen')])))
    for vv, ww in (((-8, 5), (3, -2)), ((0, -4), (-5, 9))):
        aufg.append(('sicherung', 2, None, L(f'Berechne v + w für v = {V(vv)} und w = {V(ww)}.', '(□ | □)', add(vv, ww),
                                             [f'{cz(vv[0])} + {cz(ww[0])}', f'{cz(vv[1])} + {cz(ww[1])}'],
                                             f'({zf(vv[0])} + {kz(ww[0])} | {zf(vv[1])} + {kz(ww[1])}) = {V(add(vv, ww))}.', None, HV,
                                             fb=[(1, kreuz(vv, ww)[0], f'{cz(vv[0])} + {cz(ww[1])}', 'über Kreuz addiert')])))
    vv, ww = (6, 1), (-2, -5)
    aufg.append(('sicherung', 2, None, L(f'Ein Punkt wird erst mit v = {V(vv)} und danach mit w = {V(ww)} verschoben. Mit welchem einzelnen Vektor geht das in einem Schritt?',
                                         '(□ | □)', add(vv, ww), [f'{cz(vv[0])} + {cz(ww[0])}', f'{cz(vv[1])} + {cz(ww[1])}'],
                                         f'v + w = (6 + (−2) | 1 + (−5)) = {V(add(vv, ww))}.', None, HV,
                                         fb=[(1, vv[0] - ww[0], f'{cz(vv[0])} - {cz(ww[0])}', 'v − w gerechnet')])))
    pp, vv, ww = (3, -4), (-5, 2), (1, 6)
    aufg.append(('sicherung', 2, None, L(f'{P("P", pp)} wird erst mit v = {V(vv)} und danach mit w = {V(ww)} verschoben. Wo liegt der Bildpunkt P″?',
                                         'P″(□ | □)', add(pp, vv, ww), [f'{cz(pp[0])} + {cz(vv[0])} + {cz(ww[0])}', f'{cz(pp[1])} + {cz(vv[1])} + {cz(ww[1])}'],
                                         f'v + w = {V(add(vv, ww))}. P″ = (3 + (−4) | −4 + 8) = {V(add(pp, vv, ww))}.', None, HP,
                                         fb=[(1, pp[0] + vv[0], f'{cz(pp[0])} + {cz(vv[0])}', 'w vergessen')])))
    ss, ww = (2, -6), (-3, -1)
    aufg.append(('sicherung', 2, None, L(f'Ein Punkt wird erst mit einem Vektor v und dann mit w = {V(ww)} verschoben. Insgesamt wandert er um {V(ss)}. Berechne v.',
                                         'v = (□ | □)', sub(ss, ww), [f'{cz(ss[0])} - {cz(ww[0])}', f'{cz(ss[1])} - {cz(ww[1])}'],
                                         f'v = {V(ss)} − {V(ww)} = (2 − (−3) | −6 − (−1)) = {V(sub(ss, ww))}.', None, HV,
                                         fb=[(1, ss[0] + ww[0], f'{cz(ss[0])} + {cz(ww[0])}', 'addiert statt abgezogen')])))
    aufg.append(('sicherung', 2, None, A('Welche Rechnung beschreibt: erst mit v = (−4 | 3) verschieben, dann mit w = (6 | −1)?', '(−4 + 6 | 3 + (−1))',
                                         [('(−4 + 3 | 6 + (−1))', 'die Zahlen innerhalb eines Vektors addiert'),
                                          ('(−4 − 6 | 3 − (−1))', 'subtrahiert statt addiert'),
                                          ('(−4 + (−1) | 3 + 6)', 'über Kreuz addiert')],
                                         'Erste Zahlen zusammen, zweite Zahlen zusammen: (−4 + 6 | 3 + (−1)) = (2 | 2).')))
    return karte, kann, aufg, 'Verschiebungen hintereinander', 'vektor_koordinaten'


# ================================================================== Karte 2: mittelpunkt (46)
def karte_mittelpunkt():
    a0, b0 = (-2, 1), (6, 5)
    m0 = mitte(a0, b0)
    bild = koord(punkte=[(a0[0], a0[1], 'A'), (b0[0], b0[1], 'B')], strecken=[(a0[0], a0[1], b0[0], b0[1])])
    karte = {
        'lernziel': 'mittelpunkt', 'titel': 'Mittelpunkt einer Strecke',
        'einstieg': 'Zwei Freunde wohnen auf einem Stadtplan bei A und bei B. Sie treffen sich auf dem geraden Weg dazwischen, genau in der Mitte. '
                    'Dieser Treffpunkt ist der ⟦Mittelpunkt⟧ der Strecke [AB].',
        'woerter': [['Mittelpunkt', 'der Punkt auf der Strecke, der von beiden Enden gleich weit weg ist'],
                    ['[AB]', 'die Strecke von A nach B; A und B sind ihre Endpunkte'],
                    ['Endpunkt', 'Anfang oder Ende einer Strecke']],
        'bild': bild,
        'schritte': [
            {'text': f'Gegeben sind die Endpunkte {P("A", a0)} und {P("B", b0)}.'},
            {'text': 'x-Wert: (−2 + 6) : 2 = 2, die Mitte zwischen −2 und 6.',
             'bild': {'strecken': [[-2, 0, 6, 0, 'gestrichelt']], 'punkte': bild['punkte'] + [{'x': 2, 'y': 0, 'name': 'x = 2'}]}},
            {'text': f'y-Wert: (1 + 5) : 2 = 3. Also ist ⟦{P("M", m0)}⟧.',
             'bild': {'strecken': bild['strecken'], 'punkte': bild['punkte'] + [{'x': 2, 'y': 3, 'name': 'M'}]}},
            {'text': 'Von A nach M ist der Vektor (4 | 2), von M nach B auch.',
             'bild': {'strecken': bild['strecken'], 'punkte': bild['punkte'] + [{'x': 2, 'y': 3, 'name': 'M'}],
                      'pfeile': [[-2, 1, 2, 3, '(4 | 2)'], [2, 3, 6, 5, '(4 | 2)']]}},
            {'text': 'Rückwärts: Kennst du A und M, gehe denselben Schritt von M noch einmal: ⟦B⟧.'},
        ],
        'fehler': 'Nicht abziehen: (6 − (−2)) : 2 = 4 ist nur der halbe Weg. Der Treffpunkt liegt bei x = 2, nicht bei x = 4.',
        'fehler_bild': {'strecken': bild['strecken'], 'punkte': bild['punkte'] + [{'x': 2, 'y': 3, 'name': 'M'}, {'x': 4, 'y': 2, 'name': 'falsch'}]},
        'regel': 'Mittelpunkt: von x-Werten und y-Werten je die ⟦Mitte⟧ nehmen. M = ((xA + xB) : 2 | (yA + yB) : 2).',
    }
    kann = 'den Mittelpunkt einer Strecke aus den Koordinaten der Endpunkte berechnen und aus Mittelpunkt und einem Endpunkt den anderen Endpunkt finden'
    A = Wahl()
    aufg = []

    def U(s_, g, a):
        aufg.append(('uebung', s_, g, a))

    def ml(a, b, frage, w_extra=''):
        m = mitte(a, b)
        return m, [f'({cz(a[0])} + {cz(b[0])}) / 2', f'({cz(a[1])} + {cz(b[1])}) / 2'], \
            f'M = (({zf(a[0])} + {kz(b[0])}) : 2 | ({zf(a[1])} + {kz(b[1])}) : 2) = {V(m)}.' + w_extra

    def fb_mitte(a, b):
        return [(1, (b[0] - a[0]) // 2 if (b[0] - a[0]) % 2 == 0 else None, f'({cz(b[0])} - {cz(a[0])}) / 2', 'halbe Differenz statt Mitte (abgezogen statt addiert)'),
                (1, a[0] + b[0], f'{cz(a[0])} + {cz(b[0])}', 'addiert, aber nicht durch 2 geteilt')]

    def fbs(a, b, m):
        raus = []
        for x in fb_mitte(a, b):
            if x[1] is not None and x[1] != m[0]: raus.append(x)
        if m[1] != m[0] and all(int(m[1]) != r[1] for r in raus):
            raus.append((1, int(m[1]), f'({cz(a[1])} + {cz(b[1])}) / 2', 'x- und y-Koordinate vertauscht', 'fb.abstand.koordinaten_vertauscht'))
        return raus

    def fb_end(m, a, i=1, ziel='B'):
        """Fehlbilder für B = 2M − A (Lücke i = x-Koordinate)."""
        raus = []
        for wert, c, t in ((Fr(a[0] + m[0], 2), f'({cz(a[0])} + {cz(m[0])}) / 2', f'Mittelpunkt von A und M statt des Endpunkts {ziel}'),
                           (m[0] - a[0], f'{cz(m[0])} - {cz(a[0])}', 'nur den Vektor von A nach M angegeben'),
                           (m[0] + a[0], f'{cz(m[0])} + {cz(a[0])}', 'M + A statt 2 · M − A')):
            if wert.denominator == 1 if isinstance(wert, Fr) else True:
                if wert != 2 * m[0] - a[0] and all(wert != r[1] for r in raus): raus.append((i, int(wert), c, t))
        return raus

    # ---- Stufe 1
    a1, b1 = (1, -3), (7, 5)
    m1, c1, w1 = ml(a1, b1, '')
    U(1, 'direkt', L(f'Berechne den Mittelpunkt M der Strecke [AB] mit {P("A", a1)} und {P("B", b1)}.', 'M(□ | □)', m1, c1, w1,
                     'Addiere die beiden x-Werte und teile durch 2. Mache dasselbe mit den y-Werten.', HP, fb=fbs(a1, b1, m1)))
    a2, b2 = (-3, -1), (5, 3)
    m2 = mitte(a2, b2)
    g2 = koord(punkte=[(a2[0], a2[1], 'A'), (b2[0], b2[1], 'B'), (4, 2, 'R'), (1, 1, 'S'), (3, 2, 'T')], strecken=[(a2[0], a2[1], b2[0], b2[1])])
    U(1, 'erkennen', A('Im Koordinatensystem sind die Strecke [AB] und drei Punkte R, S und T eingezeichnet. Welcher Punkt ist der Mittelpunkt von [AB]?', 'S',
                       [('R', 'halbe Differenz der Koordinaten (4 | 2) statt Mitte'), ('T', 'liegt auf der Strecke, aber näher bei B')],
                       f'A(−3 | −1), B(5 | 3). M = ((−3 + 5) : 2 | (−1 + 3) : 2) = (1 | 1). Das ist S. T(3 | 2) liegt auch auf [AB], aber näher bei B.',
                       'Lies A und B ab und rechne die Mitte der x-Werte und der y-Werte aus.', grafik=g2,
                       pruef=lambda x: {'R': (4, 2), 'S': (1, 1), 'T': (3, 2)}[x] == m2))
    p3, q3 = (-6, 2), (4, 8)
    U(1, 'direkt', Z(f'Die Strecke [PQ] hat die Endpunkte {P("P", p3)} und {P("Q", q3)}. Welche x-Koordinate hat ihr Mittelpunkt?', -1, f'({cz(p3[0])} + {cz(q3[0])}) / 2',
                     f'x-Wert des Mittelpunkts: (−6 + 4) : 2 = −2 : 2 = −1. (Der y-Wert wäre (2 + 8) : 2 = 5.)',
                     'Nur die x-Werte der beiden Endpunkte werden gebraucht.',
                     fb=[(5, f'({cz(q3[0])} - {cz(p3[0])}) / 2', 'halbe Differenz statt Mitte'),
                         (-2, f'{cz(p3[0])} + {cz(q3[0])}', 'nicht durch 2 geteilt')]))
    a4, b4 = (2, 9), (8, 3)
    m4 = mitte(a4, b4)
    U(1, 'erkennen', A(f'Welcher Punkt ist der Mittelpunkt der Strecke [AB] mit {P("A", a4)} und {P("B", b4)}?', P('M', m4),
                       [(P('M', ((b4[0] - a4[0]) // 2, (b4[1] - a4[1]) // 2)), 'halbe Differenz statt Mitte'),
                        (P('M', add(a4, b4)), 'addiert, aber nicht durch 2 geteilt'),
                        (P('M', (m4[1], m4[0])), 'x und y vertauscht', 'fb.abstand.koordinaten_vertauscht')],
                       f'M = ((2 + 8) : 2 | (9 + 3) : 2) = {V(m4)}.',
                       'Mitte der x-Werte, Mitte der y-Werte.'))
    # ---- Stufe 2
    m5, a5 = (3, -2), (-1, 4)
    b5 = (2 * m5[0] - a5[0], 2 * m5[1] - a5[1])
    U(2, 'umkehr', L(f'{P("M", m5)} ist der Mittelpunkt der Strecke [AB]. Es ist {P("A", a5)}. Berechne B.', 'B(□ | □)', b5,
                     [f'2 * {cz(m5[0])} - {cz(a5[0])}', f'2 * {cz(m5[1])} - {cz(a5[1])}'],
                     f'Von A nach M: (3 − (−1) | −2 − 4) = (4 | −6). Von M nach B ist es genauso weit: B = (3 + 4 | −2 + (−6)) = {V(b5)}. '
                     f'Kurz: B = 2 · M − A. Probe: ((−1 + 7) : 2 | (4 + (−8)) : 2) = (3 | −2).',
                     'Gehe von A nach M – und noch einmal denselben Weg weiter.', HP, fb=fb_end(m5, a5)))
    h6, s6 = (-5, 3), (7, -1)
    m6, c6, w6 = ml(h6, s6, '')
    U(2, 'einkleidung', L(f'Auf einer Wanderkarte (1 Kästchen = 1 km) liegt die Hütte bei {P("H", h6)} und der See bei {P("S", s6)}. '
                          'Auf dem geraden Weg dazwischen soll genau in der Mitte ein Rastplatz R entstehen. Wo liegt er?',
                          'R(□ | □)', m6, c6, f'R = ((−5 + 7) : 2 | (3 + (−1)) : 2) = {V(m6)}.',
                          'Der Rastplatz ist der Mittelpunkt der Strecke [HS].', HP, fb=fbs(h6, s6, m6)))
    a7, b7 = (-4, -1), (6, 7)
    am7 = (Fr(b7[0] - a7[0], 2), Fr(b7[1] - a7[1], 2))
    U(2, 'mehrschritt', L(f'Gegeben sind {P("A", a7)} und {P("B", b7)}. M ist der Mittelpunkt der Strecke [AB]. Gib den Vektor von A nach M an.',
                          '(□ | □)', am7, [f'({cz(b7[0])} - {cz(a7[0])}) / 2', f'({cz(b7[1])} - {cz(a7[1])}) / 2'],
                          f'Vektor von A nach B: (6 − (−4) | 7 − (−1)) = (10 | 8). Bis zur Mitte ist es die Hälfte: {V(am7)}. '
                          f'Probe: M = A + {V(am7)} = {V(add(a7, am7))} = ((−4 + 6) : 2 | (−1 + 7) : 2).',
                          'Der Weg von A zur Mitte ist halb so lang wie der Weg von A nach B.', HV,
                          fb=[(1, 10, f'{cz(b7[0])} - {cz(a7[0])}', 'ganzen Vektor von A nach B angegeben, nicht halbiert'),
                              (1, int(mitte(a7, b7)[0]), f'({cz(a7[0])} + {cz(b7[0])}) / 2', 'Koordinaten von M statt des Vektors angegeben')]))
    a8, b8 = (-2, 5), (4, -3)
    m8 = mitte(a8, b8)
    g8 = koord(punkte=[(a8[0], a8[1], 'A'), (b8[0], b8[1], 'B')], strecken=[(a8[0], a8[1], b8[0], b8[1])])
    U(2, 'darstellung', L('Lies die Endpunkte A und B der Strecke ab und berechne ihren Mittelpunkt M.', 'M(□ | □)', m8,
                          [f'({cz(a8[0])} + {cz(b8[0])}) / 2', f'({cz(a8[1])} + {cz(b8[1])}) / 2'],
                          f'Abgelesen: {P("A", a8)}, {P("B", b8)}. M = ((−2 + 4) : 2 | (5 + (−3)) : 2) = {V(m8)}.',
                          'Erst die Koordinaten von A und B ablesen, dann die Mitte berechnen.', HP, grafik=g8, fb=fbs(a8, b8, m8)))
    m9, p9 = (0, 5), (-3, 2)
    U(2, 'umkehr', Z(f'Der Mittelpunkt der Strecke [PQ] ist {P("M", m9)}. Der Endpunkt P liegt bei {V(p9)}. Welche y-Koordinate hat Q?',
                     2 * m9[1] - p9[1], f'2 * {cz(m9[1])} - {cz(p9[1])}',
                     f'Von P nach M geht es in y-Richtung 5 − 2 = 3 nach oben. Von M nach Q noch einmal 3: 5 + 3 = 8. (Ganz: Q = (3 | 8).)',
                     'Q liegt hinter M genauso weit wie P davor.',
                     fb=[(Fr(7, 2), f'({cz(p9[1])} + {cz(m9[1])}) / 2', 'Mittelpunkt von P und M statt Endpunkt Q'),
                         (3, f'{cz(m9[1])} - {cz(p9[1])}', 'nur den Abstand von P bis M angegeben'),
                         (7, f'{cz(m9[1])} + {cz(p9[1])}', 'M + P statt 2 · M − P')]))
    a10, b10, v10 = (-3, 4), (5, 0), (2, -5)
    m10 = mitte(a10, b10)
    U(2, 'mehrschritt', L(f'Gegeben sind {P("A", a10)} und {P("B", b10)}. M ist der Mittelpunkt von [AB]. M wird mit v = {V(v10)} verschoben. Wo liegt M′?',
                          'M′(□ | □)', add(m10, v10), [f'({cz(a10[0])} + {cz(b10[0])}) / 2 + {cz(v10[0])}', f'({cz(a10[1])} + {cz(b10[1])}) / 2 + {cz(v10[1])}'],
                          f'M = ((−3 + 5) : 2 | (4 + 0) : 2) = {V(m10)}. M′ = (1 + 2 | 2 + (−5)) = {V(add(m10, v10))}.',
                          'Zuerst den Mittelpunkt, dann verschieben.', HP,
                          fb=[(1, (b10[0] - a10[0]) // 2 + v10[0], f'({cz(b10[0])} - {cz(a10[0])}) / 2 + {cz(v10[0])}', 'halbe Differenz statt Mitte, dann verschoben'),
                              (1, int(m10[0]), f'({cz(a10[0])} + {cz(b10[0])}) / 2', 'M berechnet, aber nicht verschoben')]))
    # ---- Stufe 3
    U(3, 'fehler', A('Ein Kind berechnet den Mittelpunkt von A(−4 | 6) und B(8 | 2) so: M((8 − (−4)) : 2 | (6 − 2) : 2) = M(6 | 2). Was stimmt?',
                     'Falsch: Es hat die Koordinaten abgezogen. Richtig ist M(2 | 4).',
                     [('Richtig: Der Mittelpunkt ist die halbe Differenz der Koordinaten.', 'Fehler nicht erkannt'),
                      ('Falsch: Man muss durch 4 teilen. Richtig ist M(3 | 1).', 'Teiler verändert statt Rechenart'),
                      ('Falsch: Es hat nur das Vorzeichen vergessen. Richtig ist M(−6 | −2).', 'nur Vorzeichen geändert')],
                     'Richtig: M = ((−4 + 8) : 2 | (6 + 2) : 2) = (2 | 4). (6 | 2) ist die Hälfte des Vektors von A nach B, also nur der halbe Weg – nicht der Punkt.',
                     'Rechne den Mittelpunkt selbst aus und vergleiche mit dem Rechenweg.',
                     pruef=None))
    U(3, 'parameter', Z('Für eine Zahl a liegen die Punkte A(2a | 5) und B(6 | 2a − 1). Für welche Zahl a liegt der Mittelpunkt von [AB] auf der x-Achse?',
                        -2, '-(5 - 1) / 2',
                        'Auf der x-Achse ist die y-Koordinate 0. y-Wert von M: (5 + 2a − 1) : 2 = (4 + 2a) : 2 = 2 + a. 2 + a = 0, also a = −2. '
                        'Probe: A(−4 | 5), B(6 | −5), M(1 | 0).',
                        'Welche Koordinate ist bei einem Punkt auf der x-Achse gleich 0?',
                        fb=[(2, '(5 - 1) / 2', 'Vorzeichen beim Umstellen falsch'),
                            (-3, '-6 / 2', 'x-Koordinate statt y-Koordinate gleich 0 gesetzt')]))
    a13, b13 = (-3, 2), (5, -4)
    m13 = mitte(a13, b13)
    c13 = (2 * b13[0] - a13[0], 2 * b13[1] - a13[1])
    U(3, 'pruefung', L(f'Gegeben sind {P("A", a13)} und {P("B", b13)}. a) Berechne den Mittelpunkt M von [AB]. '
                       'b) Der Punkt C ist so gewählt, dass B der Mittelpunkt der Strecke [AC] ist. Berechne C.',
                       'M(□ | □); C(□ | □)', [m13[0], m13[1], c13[0], c13[1]],
                       [f'({cz(a13[0])} + {cz(b13[0])}) / 2', f'({cz(a13[1])} + {cz(b13[1])}) / 2', f'2 * {cz(b13[0])} - {cz(a13[0])}', f'2 * {cz(b13[1])} - {cz(a13[1])}'],
                       f'a) M = ((−3 + 5) : 2 | (2 + (−4)) : 2) = {V(m13)}. b) Von A nach B: (8 | −6). Von B noch einmal so weit: C = (5 + 8 | −4 + (−6)) = {V(c13)}. '
                       f'Kurz: C = 2 · B − A.',
                       'In b) ist B die Mitte von [AC]: Von A nach B ist es genauso weit wie von B nach C.', 'Erst M (x, y), dann C (x, y).',
                       fb=[(1, 4, f'({cz(b13[0])} - {cz(a13[0])}) / 2', 'halbe Differenz statt Mitte'),
                           (3, 2 * b13[0] + a13[0], f'2 * {cz(b13[0])} + {cz(a13[0])}', 'in b) 2 · B + A statt 2 · B − A'),
                           (3, int(m13[0]), f'({cz(a13[0])} + {cz(b13[0])}) / 2', 'in b) noch einmal den Mittelpunkt M angegeben')]))
    U(3, 'begruenden', A('M ist der Mittelpunkt der Strecke [AB]. Stimmt: Der Vektor von A nach M ist derselbe wie der Vektor von M nach B?',
                         'Ja: Beide Hälften sind gleich lang und zeigen in dieselbe Richtung.',
                         [('Nein: Die beiden Vektoren sind Gegenvektoren.', 'Richtung verwechselt (M → A wäre der Gegenvektor)'),
                          ('Nein: Der Vektor von M nach B ist doppelt so lang.', 'Hälfte mit Ganzem verwechselt'),
                          ('Nur, wenn die Strecke [AB] waagrecht liegt.', 'unnötige Bedingung')],
                         'M teilt [AB] in zwei gleich lange Hälften. Beide Pfeile zeigen von A in Richtung B. Beispiel: A(−2 | 1), M(2 | 3), B(6 | 5): '
                         'beide Vektoren sind (4 | 2).',
                         'Probiere es an einem Beispiel aus: Rechne beide Vektoren aus.'))
    a15, c15, b15 = (-2, -1), (6, 5), (5, 0)
    m15 = mitte(a15, c15)
    d15 = (2 * m15[0] - b15[0], 2 * m15[1] - b15[1])
    U(3, 'verknuepfen', L(f'ABCD ist ein Parallelogramm. Seine Diagonalen [AC] und [BD] halbieren sich gegenseitig. Es ist {P("A", a15)}, {P("C", c15)} und {P("B", b15)}. '
                          'Berechne D.', 'D(□ | □)', d15, [f'2 * ({cz(a15[0])} + {cz(c15[0])}) / 2 - {cz(b15[0])}', f'2 * ({cz(a15[1])} + {cz(c15[1])}) / 2 - {cz(b15[1])}'],
                          f'Die Diagonalen schneiden sich in ihrer Mitte M = ((−2 + 6) : 2 | (−1 + 5) : 2) = {V(m15)}. M ist auch die Mitte von [BD]: '
                          f'D = 2 · M − B = (4 − 5 | 4 − 0) = {V(d15)}. Probe: Vektor von A nach B (7 | 1) = Vektor von D nach C (7 | 1).',
                          'Der Schnittpunkt der Diagonalen ist der Mittelpunkt von [AC] – und auch von [BD].', HP,
                          fb=[(1, int(m15[0]), f'({cz(a15[0])} + {cz(c15[0])}) / 2', 'nur den Schnittpunkt der Diagonalen angegeben'),
                              (1, int(m15[0]) + b15[0], f'({cz(a15[0])} + {cz(c15[0])}) / 2 + {cz(b15[0])}', 'M + B statt 2 · M − B')]))
    U(3, 'pruefung', A('Die Strecke [AB] hat den Mittelpunkt M. Nur der Endpunkt B wird mit v = (6 | −4) verschoben; A bleibt liegen. '
                       'Mit welchem Vektor wandert dabei der Mittelpunkt?', 'mit (3 | −2)',
                       [('mit (6 | −4)', 'angenommen, M wandert so weit wie B'),
                        ('gar nicht, weil A liegen bleibt', 'Mitte hängt von beiden Enden ab'),
                        ('mit (12 | −8)', 'verdoppelt statt halbiert')],
                       'M ist der Durchschnitt von A und B. Ändert sich nur B um (6 | −4), ändert sich der Durchschnitt um die Hälfte: (3 | −2). '
                       'Beispiel: A(0 | 0), B(2 | 2), M(1 | 1); B′(8 | −2), M′(4 | −1); M wandert um (3 | −2).',
                       'Probiere es mit A(0 | 0) und B(2 | 2) aus.'))
    s17, z17 = (-4, 2), (12, 10)
    m17 = mitte(s17, z17)
    bank = mitte(s17, m17)
    U(3, 'transfer', L(f'Ein gerader Radweg führt von {P("S", s17)} nach {P("Z", z17)} (1 Einheit = 100 m). Nach einem Viertel des Weges, von S aus gemessen, '
                       'steht eine Bank. Wo steht sie?', 'Bank(□ | □)', bank,
                       [f'({cz(s17[0])} + ({cz(s17[0])} + {cz(z17[0])}) / 2) / 2', f'({cz(s17[1])} + ({cz(s17[1])} + {cz(z17[1])}) / 2) / 2'],
                       f'Mitte des Weges: M = ((−4 + 12) : 2 | (2 + 10) : 2) = {V(m17)}. Ein Viertel ist die Mitte zwischen S und M: '
                       f'((−4 + 4) : 2 | (2 + 6) : 2) = {V(bank)}.',
                       'Ein Viertel des Weges ist die Hälfte der Hälfte.', HP,
                       fb=[(1, int(m17[0]), f'({cz(s17[0])} + {cz(z17[0])}) / 2', 'nur die Mitte des ganzen Weges'),
                           (2, 2, f'({cz(z17[1])} - {cz(s17[1])}) / 4', 'nur ein Viertel des Vektors, nicht zu S addiert')]))
    v18, ms18, a18 = (-2, 3), (1, 5), (-4, 0)
    m18 = sub(ms18, v18)
    b18 = (2 * m18[0] - a18[0], 2 * m18[1] - a18[1])
    U(3, 'rueckwaerts', L(f'Die Strecke [AB] wird mit v = {V(v18)} verschoben. Der Mittelpunkt der Bildstrecke ist {P("M′", ms18)}. Außerdem ist {P("A", a18)}. Berechne B.',
                          'B(□ | □)', b18, [f'2 * ({cz(ms18[0])} - {cz(v18[0])}) - {cz(a18[0])}', f'2 * ({cz(ms18[1])} - {cz(v18[1])}) - {cz(a18[1])}'],
                          f'Die Verschiebung rückgängig machen: M = M′ − v = (1 − (−2) | 5 − 3) = {V(m18)}. Dann B = 2 · M − A = (6 − (−4) | 4 − 0) = {V(b18)}. '
                          f'Probe: Mitte von A und B ist ((−4 + 10) : 2 | (0 + 4) : 2) = (3 | 2).',
                          'Zuerst den Mittelpunkt der ursprünglichen Strecke finden.', HP,
                          fb=[(1, 2 * ms18[0] - a18[0], f'2 * {cz(ms18[0])} - {cz(a18[0])}', 'mit M′ statt M gerechnet (Verschiebung nicht rückgängig gemacht)'),
                              (1, 2 * (ms18[0] + v18[0]) - a18[0], f'2 * ({cz(ms18[0])} + {cz(v18[0])}) - {cz(a18[0])}', 'v addiert statt abgezogen')]))
    # ---- Knobel
    aufg.append(('bonus', 3, 'knobel', L(
        'Im Dreieck ABC ist (1 | 2) der Mittelpunkt von [AB], (5 | 4) der Mittelpunkt von [BC] und (3 | 6) der Mittelpunkt von [CA]. Berechne A.',
        'A(□ | □)', [-1, 4], ['1 + 3 - 5', '2 + 6 - 4'],
        'Nenne die Mitten M(1 | 2) auf [AB], N(5 | 4) auf [BC], K(3 | 6) auf [CA]. Es gilt A + B = 2 · M, B + C = 2 · N, C + A = 2 · K. '
        'Alle drei addiert: 2 · (A + B + C) = 2 · (M + N + K), also A + B + C = M + N + K = (9 | 12). A = (A + B + C) − (B + C) = (9 | 12) − (10 | 8) = (−1 | 4). '
        'Probe: B = (2 | 4) − (−1 | 4) = (3 | 0), C = (10 | 8) − (3 | 0) = (7 | 8); Mitte von C und A: (3 | 6).',
        'Schreibe für jede Seite auf, was die beiden Ecken zusammen ergeben (Ecke plus Ecke = 2 · Mitte).', HP)))
    aufg.append(('bonus', 3, 'knobel', L(
        'Es ist A(0 | 0) und B(64 | 32). M₁ ist der Mittelpunkt von [AB], M₂ der Mittelpunkt von [AM₁], M₃ der Mittelpunkt von [AM₂] und so weiter. Wo liegt M₅?',
        'M₅(□ | □)', [2, 1], ['64 / 2 / 2 / 2 / 2 / 2', '32 / 2 / 2 / 2 / 2 / 2'],
        'Weil A im Ursprung liegt, halbiert jeder Schritt beide Koordinaten: M₁(32 | 16), M₂(16 | 8), M₃(8 | 4), M₄(4 | 2), M₅(2 | 1).',
        'Was passiert mit den Koordinaten, wenn ein Endpunkt im Ursprung liegt?', HP)))
    # ---- Test, Korrektur, Sicherung
    m_t, b_t = (-1, 3), (5, -2)
    a_t = (2 * m_t[0] - b_t[0], 2 * m_t[1] - b_t[1])
    aufg.append(('test', 2, None, L(f'Der Mittelpunkt der Strecke [AB] ist {P("M", m_t)}. Der Endpunkt B liegt bei {V(b_t)}. Berechne A.', 'A(□ | □)', a_t,
                                    [f'2 * {cz(m_t[0])} - {cz(b_t[0])}', f'2 * {cz(m_t[1])} - {cz(b_t[1])}'],
                                    f'Von B nach M: (−1 − 5 | 3 − (−2)) = (−6 | 5). Von M noch einmal so weit: A = (−1 + (−6) | 3 + 5) = {V(a_t)}. '
                                    f'Probe: ((−7 + 5) : 2 | (8 + (−2)) : 2) = (−1 | 3).', None, HP, fb=fb_end(m_t, b_t, ziel='A'))))
    for a_, b_ in (((-5, 7), (3, -1)), ((4, -6), (10, 2))):
        m_, c_, w_ = ml(a_, b_, '')
        aufg.append(('korrektur', 2, None, L(f'Berechne den Mittelpunkt M der Strecke [AB] mit {P("A", a_)} und {P("B", b_)}.', 'M(□ | □)', m_, c_, w_, None, HP,
                                             fb=fbs(a_, b_, m_))))
    m_, a_ = (2, 2), (-3, 5)
    b_ = (2 * m_[0] - a_[0], 2 * m_[1] - a_[1])
    aufg.append(('korrektur', 2, None, L(f'{P("M", m_)} ist der Mittelpunkt der Strecke [AB]. Es ist {P("A", a_)}. Berechne B.', 'B(□ | □)', b_,
                                         [f'2 * {cz(m_[0])} - {cz(a_[0])}', f'2 * {cz(m_[1])} - {cz(a_[1])}'],
                                         f'B = 2 · M − A = (4 − (−3) | 4 − 5) = {V(b_)}.', None, HP, fb=fb_end(m_, a_))))
    for a_, b_ in (((0, -8), (6, 4)), ((-7, -3), (-1, 9))):
        m_, c_, w_ = ml(a_, b_, '')
        aufg.append(('sicherung', 2, None, L(f'Berechne den Mittelpunkt M der Strecke [AB] mit {P("A", a_)} und {P("B", b_)}.', 'M(□ | □)', m_, c_, w_, None, HP,
                                             fb=fbs(a_, b_, m_))))
    m_, a_ = (-2, 1), (4, 6)
    b_ = (2 * m_[0] - a_[0], 2 * m_[1] - a_[1])
    aufg.append(('sicherung', 2, None, L(f'{P("M", m_)} ist der Mittelpunkt der Strecke [AB]. Es ist {P("A", a_)}. Berechne B.', 'B(□ | □)', b_,
                                         [f'2 * {cz(m_[0])} - {cz(a_[0])}', f'2 * {cz(m_[1])} - {cz(a_[1])}'],
                                         f'B = 2 · M − A = (−4 − 4 | 2 − 6) = {V(b_)}.', None, HP, fb=fb_end(m_, a_))))
    m_, b_ = (5, 0), (9, -3)
    a_ = (2 * m_[0] - b_[0], 2 * m_[1] - b_[1])
    aufg.append(('sicherung', 2, None, L(f'Der Mittelpunkt der Strecke [AB] ist {P("M", m_)}. Der Endpunkt B liegt bei {V(b_)}. Berechne A.', 'A(□ | □)', a_,
                                         [f'2 * {cz(m_[0])} - {cz(b_[0])}', f'2 * {cz(m_[1])} - {cz(b_[1])}'],
                                         f'A = 2 · M − B = (10 − 9 | 0 − (−3)) = {V(a_)}.', None, HP, fb=fb_end(m_, b_, ziel='A'))))
    a_, b_ = (-6, 1), (2, 7)
    m_ = mitte(a_, b_)
    aufg.append(('sicherung', 2, None, A(f'Welcher Punkt ist der Mittelpunkt der Strecke [AB] mit {P("A", a_)} und {P("B", b_)}?', P('M', m_),
                                         [(P('M', ((b_[0] - a_[0]) // 2, (b_[1] - a_[1]) // 2)), 'halbe Differenz statt Mitte'),
                                          (P('M', add(a_, b_)), 'addiert, aber nicht durch 2 geteilt'),
                                          (P('M', (m_[1], m_[0])), 'x und y vertauscht', 'fb.abstand.koordinaten_vertauscht')],
                                         f'M = ((−6 + 2) : 2 | (1 + 7) : 2) = {V(m_)}.')))
    c_, d_ = (3, -5), (13, 9)
    aufg.append(('sicherung', 2, None, Z(f'Die Strecke [CD] hat die Endpunkte {P("C", c_)} und {P("D", d_)}. Welche y-Koordinate hat ihr Mittelpunkt?',
                                         Fr(c_[1] + d_[1], 2), f'({cz(c_[1])} + {cz(d_[1])}) / 2',
                                         f'y-Wert: (−5 + 9) : 2 = 4 : 2 = 2. (Der x-Wert wäre (3 + 13) : 2 = 8.)',
                                         fb=[(7, f'({cz(d_[1])} - {cz(c_[1])}) / 2', 'halbe Differenz statt Mitte'),
                                             (Fr(c_[0] + d_[0], 2), f'({cz(c_[0])} + {cz(d_[0])}) / 2', 'x-Koordinate statt y-Koordinate', 'fb.abstand.koordinaten_vertauscht')])))
    return karte, kann, aufg, 'Mittelpunkt einer Strecke', 'verketten'


# ================================================================== Karte 3: seite_winkel (44)
GR = {'α': 'a', 'β': 'b', 'γ': 'c'}


def karte_seite_winkel():
    pk0 = dreieck_seiten(7, 5, 4)
    lin0 = [['B', 'C', 'a = 7 cm'], ['C', 'A', 'b = 5 cm'], ['A', 'B', 'c = 4 cm']]
    bild = figur(pk0, linien=lin0)
    karte = {
        'lernziel': 'seite_winkel', 'titel': 'Größere Seite, größerer Winkel',
        'einstieg': 'Öffnest du einen Zirkel weiter, rücken seine Spitzen weiter auseinander. Im Dreieck ist es genauso: '
                    'Dem größten Winkel liegt die längste Seite gegenüber. Das ist die ⟦Seiten-Winkel-Beziehung⟧.',
        'woerter': [['gegenüber', 'die Seite, die eine Ecke nicht berührt: a liegt α gegenüber, b liegt β gegenüber, c liegt γ gegenüber'],
                    ['Seiten-Winkel-Beziehung', 'der größeren Seite liegt der größere Winkel gegenüber, und umgekehrt']],
        'bild': bild,
        'schritte': [
            {'text': 'Im Dreieck ist a = 7 cm, b = 5 cm, c = 4 cm.'},
            {'text': 'Die längste Seite ist a. Ihr gegenüber liegt der Winkel α bei A.',
             'bild': {'winkel': [['A', 'B', 'C', 'α']]}},
            {'text': 'Also ist ⟦α der größte Winkel⟧. Der kürzesten Seite c liegt γ gegenüber.',
             'bild': {'winkel': [['A', 'B', 'C', 'α'], ['C', 'A', 'B', 'γ']]}},
            {'text': 'Winkel wie Seiten geordnet: γ < β < α, denn c < b < a.',
             'bild': {'winkel': [['A', 'B', 'C', 'α'], ['B', 'C', 'A', 'β'], ['C', 'A', 'B', 'γ']]}},
            {'text': 'Hier ist α über 90°. Ein solcher Winkel ist immer der größte im Dreieck.'},
        ],
        'fehler': 'Nicht den Winkel an der längsten Seite nehmen: β und γ liegen an a. Gegenüber von a liegt nur α, die Ecke, die a nicht berührt.',
        'fehler_bild': {'winkel': [['B', 'C', 'A', 'an a'], ['C', 'A', 'B', 'an a'], ['A', 'B', 'C', 'gegenüber']]},
        'regel': 'Der größeren Seite liegt der ⟦größere Winkel⟧ gegenüber. Das gilt auch umgekehrt. Gleich lange Seiten haben gleich große Gegenwinkel.',
    }
    kann = 'aus den Seitenlängen erkennen, welcher Winkel am größten oder kleinsten ist, und umgekehrt – und damit prüfen, ob Angaben zu einem Dreieck passen'
    A = Wahl()
    aufg = []
    W3 = ['α', 'β', 'γ']
    S3 = ['a', 'b', 'c']

    def U(s_, g, a):
        aufg.append(('uebung', s_, g, a))

    def groesster_winkel(a, b, c, klein=False):
        s = [a, b, c]
        assert len(set(s)) == 3 and a + b > c and a + c > b and b + c > a
        i = s.index(min(s) if klein else max(s))
        return W3[i]

    def seiten_frage(a, b, c, klein=False):
        r = groesster_winkel(a, b, c, klein)
        wort = 'kleinste' if klein else 'größte'
        lang = 'kürzesten' if klein else 'längsten'
        seite = S3[W3.index(r)]
        falsch = [(x, f'liegt an der {lang} Seite {seite}, nicht gegenüber') for x in W3 if x != r]
        pk = dreieck_seiten(a, b, c)
        ist = {w: winkel_bei(pk, e) for w, e in zip(W3, 'ABC')}
        ziel = (min if klein else max)(ist, key=ist.get)
        assert ziel == r
        return r, falsch, f'Die {lang[:-1]} Seite ist {seite} = {zf(dict(zip(S3, [a, b, c]))[seite])} cm. Ihr liegt {r} gegenüber, also ist {r} der {wort} Winkel.'

    def drei(al, be):
        ga = 180 - al - be
        assert ga > 0 and len({al, be, ga}) == 3
        return ga

    # ---- Stufe 1
    r, f_, w_ = seiten_frage(6, 9, 7)
    U(1, 'direkt', A('Im Dreieck ABC ist a = 6 cm, b = 9 cm und c = 7 cm. Welcher Winkel ist der größte?', r, f_, w_,
                     'Suche zuerst die längste Seite. Welcher Winkel liegt ihr gegenüber?'))
    pk2 = dreieck_seiten(5, 7, 6)
    U(1, 'erkennen', A('Im Dreieck PQR: Welche Seite liegt dem Winkel bei Q gegenüber?', '[PR]',
                       [('[PQ]', 'Seite am Winkel bei Q, nicht gegenüber'), ('[QR]', 'Seite am Winkel bei Q, nicht gegenüber')],
                       'Die Seiten [PQ] und [QR] berühren die Ecke Q. Gegenüber liegt die Seite, die Q nicht berührt: [PR].',
                       'Gegenüber liegt die Seite, die die Ecke Q nicht berührt.', grafik=figur(pk2, {'A': 'P', 'B': 'Q', 'C': 'R'}),
                       pos=None))
    r, f_, w_ = seiten_frage(8, 5, 11, klein=True)
    U(1, 'direkt', A('Im Dreieck ABC ist a = 8 cm, b = 5 cm und c = 11 cm. Welcher Winkel ist der kleinste?', r, f_, w_,
                     'Der kleinste Winkel liegt der kürzesten Seite gegenüber.'))
    pk4 = dreieck_winkel(35, 60)
    assert abs(winkel_bei(pk4, 'C') - 85) < 1e-6
    U(1, 'erkennen', A('Das Dreieck KLM hat bei K einen Winkel von 35°, bei L 60° und bei M 85°. Welche Seite ist die längste?', '[KL]',
                       [('[LM]', 'Seite gegenüber dem kleinsten Winkel (bei K)'), ('[KM]', 'Seite gegenüber dem mittleren Winkel (bei L)')],
                       'Der größte Winkel ist 85° bei M. Ihm gegenüber liegt [KL]; das ist die längste Seite.',
                       'Welcher Winkel ist der größte? Welche Seite berührt seine Ecke nicht?',
                       grafik=figur(pk4, {'A': 'K', 'B': 'L', 'C': 'M'}, winkel=[['K', 'L', 'M', '35°'], ['L', 'M', 'K', '60°'], ['M', 'K', 'L', '85°']])))
    # ---- Stufe 2
    ga = drei(48, 67)
    U(2, 'mehrschritt', A('Im Dreieck ABC ist α = 48° und β = 67°. Welche Seite ist die längste?', 'b',
                          [('c', f'angenommen, der berechnete Winkel γ = {ga}° sei der größte (ist er nicht)'), ('a', 'Seite gegenüber dem kleinsten Winkel')],
                          f'γ = 180° − 48° − 67° = {ga}°. Der größte Winkel ist β = 67°. Ihm liegt b gegenüber: b ist die längste Seite.',
                          'Berechne zuerst den dritten Winkel.'))
    U(2, 'einkleidung', A('Drei Orte bilden ein Dreieck. Von A nach B sind es 12 km, von B nach C 9 km und von A nach C 15 km. An welchem Ort hat das Dreieck seinen größten Winkel?',
                          'bei B', [('bei A', 'Ort an der längsten Strecke, nicht gegenüber'), ('bei C', 'Ort an der längsten Strecke, nicht gegenüber')],
                          'Die längste Strecke ist [AC] = 15 km. Sie berührt den Ort B nicht, liegt ihm also gegenüber. Der größte Winkel ist bei B.',
                          'Welche Strecke ist die längste, und welcher Ort liegt ihr gegenüber?'))
    U(2, 'umkehr', A('Im Dreieck ABC gilt β < γ < α. Welche Seite ist die kürzeste?', 'b',
                     [('a', 'Seite gegenüber dem größten Winkel'), ('c', 'Seite gegenüber dem mittleren Winkel')],
                     'Der kleinste Winkel ist β. Ihm gegenüber liegt b. Also ist b die kürzeste Seite (b < c < a).',
                     'Welcher Winkel ist der kleinste, und welche Seite liegt ihm gegenüber?'))
    pk8 = dreieck_seiten(5, 7, 4)
    ist8 = {w: winkel_bei(pk8, e) for w, e in zip(W3, 'ABC')}
    assert ist8['γ'] < ist8['α'] < ist8['β']
    U(2, 'darstellung', A('Die Zeichnung zeigt ein Dreieck ABC mit den Seitenlängen. Welche Reihenfolge der Winkel stimmt?', 'γ < α < β',
                          [('α < β < γ', 'nach dem Alphabet geordnet, nicht nach den Seiten'),
                           ('β < α < γ', 'umgekehrt geordnet'),
                           ('α < γ < β', 'zwei Winkel vertauscht')],
                          'Seiten: c = 4 cm < a = 5 cm < b = 7 cm. Die Gegenwinkel sind genauso geordnet: γ < α < β.',
                          'Ordne zuerst die Seiten. Jeder Winkel gehört zu der Seite, die ihm gegenüber liegt.',
                          grafik=figur(pk8, linien=[['B', 'C', 'a = 5 cm'], ['C', 'A', 'b = 7 cm'], ['A', 'B', 'c = 4 cm']])))
    U(2, 'einkleidung', A('Ein dreieckiges Segel hat zwei Kanten von je 4 m und eine Kante von 3 m. Welche zwei Winkel des Segels sind gleich groß?',
                          'die beiden Winkel an den Enden der 3-m-Kante',
                          [('der Winkel zwischen den beiden 4-m-Kanten und einer der beiden anderen Winkel', 'Winkel an der Seite statt gegenüber gewählt'),
                           ('alle drei Winkel', 'nur bei drei gleich langen Kanten'),
                           ('keine zwei Winkel', 'gleich lange Seiten übersehen')],
                          'Den beiden 4-m-Kanten liegen gleich große Winkel gegenüber. Diese Winkel sitzen an den Enden der 3-m-Kante.',
                          'Gleich lange Seiten – gleich große Gegenwinkel. Wo liegen diese Winkel?'))
    ga = drei(52, 61)
    U(2, 'mehrschritt', A('Im Dreieck ABC ist α = 52° und γ = 61°. Welcher Winkel ist der größte, und welche Seite liegt ihm gegenüber?', 'β und b',
                          [('γ und c', 'dritten Winkel nicht berechnet, größten gegebenen gewählt'),
                           ('β und c', 'Seite an β statt gegenüber'),
                           ('α und a', 'den ersten gegebenen Winkel gewählt')],
                          f'β = 180° − 52° − 61° = {ga}°. β ist der größte Winkel, ihm gegenüber liegt b.',
                          'Berechne zuerst den dritten Winkel.'))
    # ---- Stufe 3
    U(3, 'begruenden', A('Ein Dreieck soll a = 5 cm, b = 8 cm und α = 95° haben. Gibt es so ein Dreieck?',
                         'Nein: α wäre der größte Winkel. Dann müsste a die längste Seite sein, aber b ist länger.',
                         [('Ja: Ein Winkel über 90° darf an jeder Ecke liegen, egal wie lang die Seiten sind.', 'Seiten-Winkel-Beziehung übersehen'),
                          ('Ja: Zwei Seiten und ein Winkel legen immer ein Dreieck fest.', 'SsW ohne Bedingung angewandt'),
                          ('Das kann man ohne Zeichnung nicht entscheiden.', 'Seiten-Winkel-Beziehung nicht genutzt')],
                         'Ein Winkel über 90° ist der größte im Dreieck (die anderen zwei haben zusammen weniger als 90°). Dem größten Winkel α liegt a gegenüber, '
                         'also müsste a die längste Seite sein. Aber b = 8 cm > a = 5 cm. Widerspruch: Es gibt kein solches Dreieck.',
                         'Welcher Winkel wäre der größte, und welche Seite müsste dann die längste sein?'))
    U(3, 'fehler', A('Jemand sagt: „Im Dreieck mit a = 4 cm, b = 6 cm und c = 9 cm ist α der größte Winkel, weil α an der längsten Seite c liegt.“ Was stimmt?',
                     'Falsch: Der längsten Seite c liegt γ gegenüber. γ ist der größte Winkel.',
                     [('Richtig: Der Winkel an der längsten Seite ist der größte.', 'an und gegenüber verwechselt'),
                      ('Falsch: β ist der größte, weil b die mittlere Seite ist.', 'mittlere Seite gewählt'),
                      ('Falsch: Ohne Winkelmesser lässt sich das nicht sagen.', 'Seiten-Winkel-Beziehung nicht genutzt')],
                     'α liegt an c, aber nicht gegenüber. Gegenüber von c = 9 cm liegt γ (die Ecke C berührt c nicht). Also ist γ der größte Winkel.',
                     'Welche Ecke berührt die Seite c nicht?'))
    n13 = len([x for x in range(1, 20) if x > 7 and x < 7 + 4])
    U(3, 'parameter', Z('Im Dreieck ABC ist a = 7 cm, b = 4 cm und c = x cm, wobei x eine ganze Zahl ist. γ soll größer sein als jeder der beiden anderen Winkel. '
                        'Zur Erinnerung: In jedem Dreieck sind zwei Seiten zusammen länger als die dritte. '
                        'Wie viele Werte kann x haben?', n13, '(7 + 4 - 1) - 7',
                        'γ ist größer als α und β genau dann, wenn c länger als a und b ist: x > 7. Damit es ein Dreieck gibt, muss x < 7 + 4 = 11 sein. '
                        'Also x = 8, 9 oder 10: 3 Werte.',
                        'Zwei Bedingungen: c muss die längste Seite sein, und es muss ein Dreieck geben.',
                        fb=[(7, '10 - 4 + 1', 'nur geprüft, ob es ein Dreieck gibt (x von 4 bis 10)'),
                            (4, '11 - 8 + 1', 'x = 11 mitgezählt (dann liegen die Seiten flach aufeinander)')]))
    U(3, 'verknuepfen', A('In einem gleichschenkligen Dreieck ist der Winkel an der Spitze 70°. Ist die Basis länger als ein Schenkel, kürzer oder gleich lang?',
                          'länger', [('kürzer', 'Spitzenwinkel für kleiner als die Basiswinkel gehalten'), ('gleich lang', 'mit gleichseitigem Dreieck verwechselt')],
                          'Basiswinkel: (180° − 70°) : 2 = 55°. Der Basis liegt der Spitzenwinkel 70° gegenüber, einem Schenkel ein Basiswinkel von 55°. '
                          '70° > 55°, also ist die Basis länger.',
                          'Berechne die Basiswinkel. Welcher Winkel liegt der Basis gegenüber?'))
    U(3, 'pruefung', A('Von einem Dreieck kennt man α = 40°, β = 75° und a = 9 cm. Kann die Seite c 8 cm lang sein?',
                       'Nein: γ = 65° ist größer als α = 40°. Also ist c länger als a = 9 cm.',
                       [('Ja: c muss nur kürzer als a + b sein, mehr gilt nicht.', 'nur Seitenbedingung geprüft'),
                        ('Ja: γ ist kleiner als α, also ist c kürzer als a.', 'γ falsch berechnet oder falsch verglichen'),
                        ('Ohne die Länge von b lässt sich das nicht entscheiden.', 'Seiten-Winkel-Beziehung nicht genutzt')],
                       'γ = 180° − 40° − 75° = 65°. Weil γ > α, ist c > a = 9 cm. 8 cm ist zu kurz.',
                       'Berechne γ und vergleiche ihn mit dem Winkel, dessen Gegenseite du kennst.'))
    U(3, 'begruenden', A('Stimmt: In jedem Dreieck mit einem rechten Winkel liegt dem rechten Winkel die längste Seite gegenüber?',
                         'Ja: Die beiden anderen Winkel sind zusammen 90°, also ist jeder kleiner als 90°.',
                         [('Nein: Die längste Seite liegt immer am rechten Winkel.', 'an und gegenüber verwechselt'),
                          ('Nur, wenn das Dreieck gleichschenklig ist.', 'unnötige Bedingung'),
                          ('Nur, wenn alle Seitenlängen ganze Zahlen sind.', 'unnötige Bedingung')],
                         '180° − 90° = 90° bleiben für die beiden anderen Winkel, jeder ist also kleiner als 90°. Der rechte Winkel ist der größte, '
                         'ihm liegt deshalb die längste Seite gegenüber.',
                         'Wie groß können die beiden anderen Winkel höchstens sein?'))
    U(3, 'pruefung', A('In einem Dreieck verhalten sich die Winkel wie α : β : γ = 3 : 1 : 2. Welche Anordnung der Seiten stimmt?', 'b < c < a',
                       [('a < b < c', 'nach dem Alphabet geordnet'),
                        ('a < c < b', 'umgekehrt geordnet'),
                        ('c < b < a', 'zwei Seiten vertauscht')],
                       'Die Winkel sind 90°, 30° und 60° (6 Teile zu je 30°). Also β < γ < α, und die Gegenseiten genauso: b < c < a.',
                       'Ordne zuerst die Winkel der Größe nach.'))
    U(3, 'transfer', Z('In einem Dreieck sind die Seiten b und c gleich lang. Die Seite a ist länger als b. Alle Winkel sind ganze Gradzahlen. '
                       'Wie viel Grad kann β höchstens haben?', 59, '59',
                       'b = c, also β = γ. a ist die längste Seite, also ist α größer als β: 180° − 2 · β > β, also 3 · β < 180°, β < 60°. '
                       'Höchstens β = 59°. Probe: β = γ = 59°, α = 62° > 59°.',
                       'Wegen b = c sind β und γ gleich. Welcher Winkel muss der größte sein?',
                       fb=[(60, '180 / 3', 'Grenze 60° mitgenommen (dann wären alle Seiten gleich lang)'),
                           (89, '90 - 1', 'nur geprüft, dass β ein spitzer Winkel ist')]))
    # ---- Knobel
    aufg.append(('bonus', 3, 'knobel', Z(
        'Ein Dreieck hat ganzzahlige Seitenlängen (in cm) und den Umfang 12 cm. Keine zwei seiner Winkel sind gleich groß. '
        'Zur Erinnerung: In jedem Dreieck sind zwei Seiten zusammen länger als die dritte. Wie lang ist seine längste Seite?',
        5, '12 - 3 - 4',
        'Keine zwei gleichen Winkel heißt: keine zwei gleich langen Seiten. Die längste Seite muss kürzer sein als die beiden anderen zusammen, also kürzer als 6 cm. '
        'Mögliche Seiten mit Umfang 12: 2, 5, 5 · 3, 4, 5 · 4, 4, 4. Nur 3, 4, 5 hat drei verschiedene Seiten. Die längste ist 5 cm.',
        'Was heißt „keine zwei gleichen Winkel“ für die Seiten? Und wie lang darf die längste Seite höchstens sein?', einheit='cm')))
    aufg.append(('bonus', 3, 'knobel', Z(
        'In einem Dreieck gilt a < b < c und β = 50°. Alle Winkel sind Vielfache von 10°. Wie viele verschiedene Möglichkeiten gibt es für die drei Winkel?',
        4, '4',
        'a < b < c heißt α < β < γ. Also α < 50° und α + γ = 130°. α kann 10°, 20°, 30° oder 40° sein; dann ist γ = 120°, 110°, 100° oder 90°, '
        'jeweils größer als 50°. Das sind 4 Dreiecke.',
        'Übersetze die Reihenfolge der Seiten in eine Reihenfolge der Winkel.')))
    # ---- Test, Korrektur, Sicherung
    drei(52, 71)
    aufg.append(('test', 2, None, A('Ein Dreieck ABC hat α = 52° und γ = 71°. Welche Seite ist die kürzeste?', 'a',
                                    [('b', 'Seite gegenüber dem berechneten Winkel β = 57°'), ('c', 'Seite gegenüber dem größten Winkel')],
                                    'β = 180° − 52° − 71° = 57°. Der kleinste Winkel ist α = 52°, ihm gegenüber liegt a: a ist die kürzeste Seite.')))
    r, f_, w_ = seiten_frage(10, 7, 12)
    aufg.append(('korrektur', 2, None, A('Im Dreieck ABC ist a = 10 cm, b = 7 cm und c = 12 cm. Welcher Winkel ist der größte?', r, f_, w_)))
    drei(63, 39)
    aufg.append(('korrektur', 2, None, A('Im Dreieck ABC ist α = 63° und β = 39°. Welche Seite ist die längste?', 'c',
                                         [('a', 'größten gegebenen Winkel gewählt, γ nicht berechnet'), ('b', 'Seite gegenüber dem kleinsten Winkel')],
                                         'γ = 180° − 63° − 39° = 78°. γ ist der größte Winkel, ihm gegenüber liegt c.')))
    r, f_, w_ = seiten_frage(9, 13, 6, klein=True)
    aufg.append(('korrektur', 2, None, A('Im Dreieck ABC ist a = 9 cm, b = 13 cm und c = 6 cm. Welcher Winkel ist der kleinste?', r, f_, w_)))
    r, f_, w_ = seiten_frage(5, 4, 8)
    aufg.append(('sicherung', 2, None, A('Im Dreieck ABC ist a = 5 cm, b = 4 cm und c = 8 cm. Welcher Winkel ist der größte?', r, f_, w_)))
    drei(28, 81)
    aufg.append(('sicherung', 2, None, A('Im Dreieck ABC ist α = 28° und β = 81°. Welche Seite ist die kürzeste?', 'a',
                                         [('b', 'Seite gegenüber dem größten Winkel'), ('c', 'Seite gegenüber dem berechneten Winkel γ = 71°')],
                                         'γ = 180° − 28° − 81° = 71°. Der kleinste Winkel ist α, ihm gegenüber liegt a.')))
    aufg.append(('sicherung', 2, None, A('Im Dreieck ABC gilt γ < α < β. Welche Seite ist die längste?', 'b',
                                         [('c', 'Seite gegenüber dem kleinsten Winkel'), ('a', 'Seite gegenüber dem mittleren Winkel')],
                                         'Der größte Winkel ist β, ihm gegenüber liegt b: b ist die längste Seite.')))
    drei(34, 56)
    aufg.append(('sicherung', 2, None, A('Im Dreieck ABC ist α = 34° und β = 56°. Welche Seite ist die längste?', 'c',
                                         [('b', 'größten gegebenen Winkel gewählt, γ nicht berechnet'), ('a', 'Seite gegenüber dem kleinsten Winkel')],
                                         'γ = 180° − 34° − 56° = 90°. γ ist der größte Winkel, ihm gegenüber liegt c.')))
    aufg.append(('sicherung', 2, None, A('Kann es ein Dreieck mit b = 6 cm, c = 4 cm und γ = 100° geben?',
                                         'Nein: γ wäre der größte Winkel. Dann müsste c die längste Seite sein, aber b ist länger.',
                                         [('Ja: Zwei Seiten und ein Winkel legen immer ein Dreieck fest.', 'SsW ohne Bedingung angewandt'),
                                          ('Ja: Ein Winkel über 90° darf an jeder Ecke liegen, egal wie lang die Seiten sind.', 'Seiten-Winkel-Beziehung übersehen'),
                                          ('Das kann man ohne Zeichnung nicht entscheiden.', 'Seiten-Winkel-Beziehung nicht genutzt')],
                                         'Ein Winkel über 90° ist der größte. Ihm (γ) liegt c gegenüber, also müsste c die längste Seite sein. Aber b = 6 cm > c = 4 cm.')))
    r, f_, w_ = seiten_frage(11, 6, 8, klein=True)
    aufg.append(('sicherung', 2, None, A('Im Dreieck ABC ist a = 11 cm, b = 6 cm und c = 8 cm. Welcher Winkel ist der kleinste?', r, f_, w_)))
    return karte, kann, aufg, 'Größere Seite, größerer Winkel', 'konstruierbar'


# ================================================================== Einsetzen
NEU = {
    'abbildungen.kongruenz': {'karten': [karte_verketten, karte_mittelpunkt], 'abschnitt': 'Lehrplan-Ergänzung (LK)'},
    'geometrie.konstruktion': {'karten': [karte_seite_winkel], 'abschnitt': 'Kongruenz und Konstruktion'},
}
QUELLE = {
    'abbildungen.kongruenz': 'LehrplanPLUS Realschule Bayern, M7 Lernbereich 2 (Wahlpflichtfächergruppe I, https://www.lehrplanplus.bayern.de/fachlehrplan/realschule/7/mathematik/wpfg1): '
                             'Koordinaten von Vektoren und Punkten berechnen, u. a. Mittelpunkt einer Strecke, auch mithilfe der Vektoraddition. Testbelege (nur Typ und Niveau, '
                             'eigene Zahlen und Einkleidung): inhalte/pruefmaterial/rs/katalog.md – Jahrgangsstufentest 8 und Klassenarbeiten Kl. 7 (Streckenmittelpunkt 13×, '
                             'Vektoraddition/Verketten 4×).',
    'geometrie.konstruktion': 'LehrplanPLUS Realschule Bayern, M7 Lernbereich 3 (Wahlpflichtfächergruppe I): Existenz von Dreiecken mithilfe der Beziehungen zwischen Seitenlängen '
                              'und Winkelmaßen begründen. Testbelege (nur Typ und Niveau): inhalte/pruefmaterial/rs/katalog.md (Seiten-Winkel-Beziehung 6×: längste Seite '
                              'begründen, Nichtexistenz begründen, unmögliche Seitenlänge, Seiten nach Winkeln ordnen).',
}
OFFEN = {
    'abbildungen.kongruenz': ['Auftrag schreiber-kl7-luecken (02.12.): neue Lernkarten verketten (Verschiebungen hintereinander, Vektoraddition) und mittelpunkt '
                              '(Mittelpunkt einer Strecke, auch rückwärts) nach vektor_koordinaten, im Abschnitt „Lehrplan-Ergänzung (LK)“ (Teil 2 von 3 „Verschieben und Vektoren“). '
                              'Pflicht laut Lehrplan nur Realschule (RS M7 2.4, Gruppe I und II/III), im Gymnasium nicht verlangt (dort Kür wie verschiebung/gegenvektor/'
                              'vektor_koordinaten); deshalb in dieser Datei unter lernziele_vertiefung – die Pflicht je Schulart setzt die Lehrplan-Zuordnung. In Tests wird '
                              'auch gezeichnet (Pfeilkette, Mittelpunkt einzeichnen); die App fragt Koordinaten, Vektoren, Auswahl und Ablesen aus dem Koordinatensystem.'],
    'geometrie.konstruktion': ['Auftrag schreiber-kl7-luecken (02.12.): neue Lernkarte seite_winkel (Größere Seite, größerer Winkel) nach konstruierbar. '
                               'Pflicht laut Lehrplan in der Realschule (RS M7 3.1 Gruppe I; Gruppe II/III mit den Dreiecken in Kl. 8). Im Gymnasium nicht ausdrücklich verlangt '
                               '(LehrplanPLUS M7 5 nennt sie nicht; mittelbar im Kongruenzsatz SsW) – deshalb unter lernziele_vertiefung. Begründen in eigenen Worten '
                               'kann die App nicht abfragen; das Kind wählt die richtige Begründung aus.'],
}


def _schluessel(a):
    f = a['f']
    return f['text'].strip() + '|' + json.dumps(a.get('a'), ensure_ascii=False) + '|' + json.dumps(f.get('schablone'), ensure_ascii=False) + '|' + \
        json.dumps(f.get('grafik'), sort_keys=True)


def bauen(thema):
    """Liefert [(karte, kann, aufgaben-Liste fertig, tf_text, nach)] mit geprüften Mengen und Typen."""
    raus = []
    for fn in NEU[thema]['karten']:
        karte, kann, roh, tf, nach = fn()
        l = karte['lernziel']
        zaehl = collections.Counter((p, s) for p, s, g, a in roh)
        assert dict(zaehl) == {k: v for k, v in PLAN.items()}, (l, dict(zaehl))
        typen = collections.defaultdict(list)
        vorher = None
        for p, s, g, a in roh:
            if p == 'uebung':
                typen[s].append(g)
                assert g != vorher, f'{l}: zwei Übungen vom Typ {g} hintereinander'
                vorher = g
        assert len(set(typen[1])) >= 2 and len(set(typen[2])) >= 3 and len(set(typen[3])) >= 4, (l, dict(typen))
        fertig = []
        for p, s, g, a in roh:
            b = {'l': l, 't': l, 'p': p, 's': s}
            if g: b['g'] = g
            b.update(a)
            if p in ('uebung', 'bonus'):
                assert b.get('h'), f'{l}: Tipp fehlt ({b["f"]["text"][:40]})'
            else:
                b.pop('h', None)
            fertig.append(b)
        raus.append((karte, kann, fertig, tf, nach))
    return raus


def anhaengen(thema):
    """Abschnitt LUECKEN-KL7-RS der Generatoren: setzt die Karten ein, hängt die Aufgaben an, schreibt Kann-Sätze und Fehlbilder."""
    pfad = THEMEN / f'{thema}.json'
    roh = pfad.read_text(encoding='utf-8')
    d = json.loads(roh)
    inh = d['inhalt']
    gesehen = {_schluessel(a) for a in d['aufgaben']}
    beispiele = set()
    fb_liste = []
    neu_k = neu_a = 0
    kann_neu = {}
    for karte, kann, aufg, tf, nach in bauen(thema):
        l = karte['lernziel']
        lz = [x['lernziel'] for x in inh['etappen']]
        assert l not in lz, f'{l} gibt es schon in {thema}'
        inh['etappen'].insert(lz.index(nach) + 1, karte)
        ab = [x for x in inh['abschnitte'] if x['titel'] == NEU[thema]['abschnitt']]
        assert len(ab) == 1 and nach in ab[0]['lernziele'], (thema, nach)
        ab[0]['lernziele'].insert(ab[0]['lernziele'].index(nach) + 1, l)
        tfs = inh['teilfaehigkeiten']
        j = next(n for n, t in enumerate(tfs) if nach in t['lernziele'])
        tfs.insert(j + 1, {'k': l, 'text': tf, 'lernziele': [l]})
        inh['bewertung'].setdefault('lernziele_vertiefung', []).append(l)
        beispiele |= {(s['text'] if isinstance(s, dict) else s) for s in karte['schritte']}
        kann_neu[l] = kann
        neu_k += 1
        for a in aufg:
            fb = a.pop('_fb')
            k = _schluessel(a)
            assert k not in gesehen, f'doppelt: {a["f"]["text"][:60]}'
            assert a['f']['text'] not in beispiele, f'gleich dem Beispiel: {a["f"]["text"][:60]}'
            gesehen.add(k)
            i = len(d['aufgaben'])
            d['aufgaben'].append(a)
            neu_a += 1
            if fb:
                fb_liste.append({'schluessel': f'T:{thema}#{i}', 'thema': thema, 'lernkarte': l, 'pool': a['p'], 'stufe': a['s'], 'typ': a.get('g'),
                                 'antwortform': a['y'], 'frage': a['f']['text'], 'fehlbilder': fb})
    inh.setdefault('quellen', {})[QUELLE_SCHLUESSEL] = QUELLE[thema]
    d.setdefault('offen', []).extend(OFFEN[thema])
    pfad.write_text(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if roh.endswith('\n') else ''), encoding='utf-8')
    kp = KANN / f'{thema}.json'
    kr = kp.read_text(encoding='utf-8')
    kd = json.loads(kr)
    for l, s in kann_neu.items(): kd['etappen'].setdefault(l, s)
    kp.write_text(json.dumps(kd, ensure_ascii=False, indent=1) + ('\n' if kr.endswith('\n') else ''), encoding='utf-8')
    # Fehlbilder-Datei: Einträge dieses Themas ersetzen, andere behalten (feste Reihenfolge nach Schlüssel)
    alt = json.loads(FEHLBILDER.read_text(encoding='utf-8')) if FEHLBILDER.exists() else {}
    eintraege = [e for e in alt.get('aufgaben', []) if e['thema'] != thema] + fb_liste
    eintraege.sort(key=lambda e: (e['thema'], int(e['schluessel'].split('#')[1])))
    aus = {'stand': '2026-12-02', 'auftrag': 'schreiber-kl7-luecken',
           'hinweis': 'Typische falsche Antworten der neuen Aufgaben (Lernkarten verketten, mittelpunkt in abbildungen.kongruenz; seite_winkel in geometrie.konstruktion). '
                      'Erzeugt von inhalte/generatoren/_luecken_kl7_rs.py, nicht von Hand ändern. Schlüssel wie im Aufgaben-Register (T:<thema>#<Index in aufgaben>). '
                      'zahl/luecken: antwort und Rechnung c (beim Bauen nachgerechnet); luecken: Nummer der Lücke (nur die erste falsche Lücke ist erkennbar); '
                      'auswahl: index der falschen Option. fehlbild = Kennung aus inhalte/mathe-profi/regeln-uebersicht/kennungen.json nur, wenn der Katalog genau '
                      'diesen Fehler beschreibt, sonst null. In die Datenbank kommen sie erst über einen eigenen Schritt (tools/regelbezug_sql.py liest nur rollend-Runden).',
           'aufgaben': eintraege}
    FEHLBILDER.write_text(json.dumps(aus, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'  LUECKEN-KL7-RS {thema}: {neu_k} neue Lernkarten, {neu_a} neue Aufgaben, {sum(len(e["fehlbilder"]) for e in fb_liste)} Fehlbilder')


def blind(ziel):
    """Blindlösungs-Datei: je Thema alle Lernkarten (Reihenfolge der Themen-Datei) und die neuen Aufgaben OHNE Lösung, Tipp, Lösungsweg, Fehlbilder."""
    raus, soll = [], []
    nr = 0
    for thema in NEU:
        d = json.loads((THEMEN / f'{thema}.json').read_text(encoding='utf-8'))
        neue = {k['lernziel'] for k, *_ in bauen(thema)}
        karten = []
        for e in d['inhalt']['etappen']:
            karten.append({'lernziel': e['lernziel'], 'titel': e['titel'], 'einstieg': e.get('einstieg'), 'regel': e['regel'],
                           'schritte': [s['text'] if isinstance(s, dict) else s for s in e['schritte']], 'fehler': e['fehler'], 'woerter': e.get('woerter', [])})
        aufg = []
        for i, a in enumerate(d['aufgaben']):
            if a['l'] not in neue: continue
            nr += 1
            k = f'KL7L-{nr:03d}'
            frage = {x: a['f'][x] for x in ('text', 'schablone', 'hinweis', 'grafik') if x in a['f']}
            aufg.append({'kennung': k, 'etappe': a['l'], 'rolle': a['p'], 'stufe': a['s'], 'antwortform': a['y'], 'frage': frage, 'optionen': a.get('a')})
            soll.append({'kennung': k, 'schluessel': f'T:{thema}#{i}', 'o': a['o'], 'w': a['w']})
        raus.append({'thema': thema, 'klasse': d['klasse'], 'lernkarte_etappen_in_reihenfolge': karten, 'aufgaben': aufg})
    Path(ziel).parent.mkdir(parents=True, exist_ok=True)
    Path(ziel).write_text(json.dumps(raus, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    return soll


if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] == '--blind':
        s = blind(sys.argv[2])
        if len(sys.argv) >= 4:
            Path(sys.argv[3]).write_text(json.dumps(s, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
        print(f'{len(s)} Aufgaben in {sys.argv[2]}')
    else:
        for t in NEU: bauen(t)
        print('Bau geprüft (nichts geschrieben).')
