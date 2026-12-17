#!/usr/bin/env python3
"""H3-Lücken Tranche 2: Fehlbilder der Übungen der Etappen einheitsrate (Teil er, Einheit 67) und strecken (Teil st, Einheit 19). Quelle der Wahrheit: SPEC unten.
SPEC[teil][Platz] = Liste von Fehlbildern: Lücke l (1-basiert, nur luecken), Index i (nur auswahl), Antwort a, Rechnung/Code c (Rechner B, als Text), Handlung h (Rechner A), Text t (Hinweis fürs Kind).
Alle Texte sind Prüfaufträge oder Möglichkeiten („Prüfe …“, „Kann es sein, dass …“), nie gesicherte Diagnosen.
Aufruf: python3 -I tools/h3_nachweis/fb_t2.py   schreibt inhalte/plan/h3-luecken-t2-fehlbilder.json"""
import json, sys
from pathlib import Path
W = Path(__file__).resolve().parent.parent.parent

def L(l, a, c, h, t): return {'l': l, 'a': a, 'c': c, 'h': h, 't': t}
def I(i, a, c, h, t): return {'i': i, 'a': a, 'c': c, 'h': h, 't': t}
def Z(a, c, h, t): return {'a': a, 'c': c, 'h': h, 't': t}

MAL = 'Kann es sein, dass du die beiden Zahlen malgenommen hast? Eine Rate entsteht durch Teilen.'
KEHR = 'Kann es sein, dass du die Zahlen vertauscht hast? Gefragt ist die Menge pro einer Einheit, geteilt wird durch die Einheit.'
GES = 'Kann es sein, dass du den Gesamtwert aus der Aufgabe übernommen hast? Er gehört zu mehreren Einheiten.'
NUR_PREIS = 'Kann es sein, dass du nur die Gesamtpreise verglichen hast? Die Mengen sind verschieden groß; erst auf gleiche Mengen umrechnen.'
QUAD = 'Kann es sein, dass du x nicht quadriert hast? In y = a · x² wird x erst zum Quadrat genommen.'
OHNEQ = 'Kann es sein, dass du a = y : x gerechnet hast? Bei y = a · x² wird durch x² geteilt, nicht durch x.'

SPEC = {'er': {
    73: [Z(0.05, '5/100', 'umgekehrt', KEHR), Z(500, '100*5', 'mal', MAL)],
    74: [Z(35.2, '8.8*4', 'mal', MAL), Z(8.8, '8.8', 'gesamt', GES)],
    75: [Z(960, '240*4', 'mal', MAL), Z(240, '240', 'gesamt', GES)],
    76: [Z(300, '60*5', 'mal', MAL), Z(60, '60', 'gesamt', GES)],
    77: [Z(9.9, '3.3*3', 'mal', MAL), Z(3.3, '3.3', 'gesamt', GES)],
    78: [Z(0.01, '1.5/150', 'umgekehrt', KEHR), Z(225, '150*1.5', 'mal', MAL)],
    80: [I(2, 'Angebot B', '1+(9.15>3.30)', 'kleinster_preis', NUR_PREIS)],
    81: [Z(0.0395, '7.9/200', 'pro_g', 'Kann es sein, dass du den Preis pro Gramm ausgerechnet hast? Gefragt ist der Preis pro 100 g.'),
         Z(7.9, '7.9', 'gesamt', 'Kann es sein, dass du den Preis der ganzen Packung angegeben hast? Gefragt ist der Preis pro 100 g.'),
         Z(15.8, '7.9*2', 'mal_faktor', 'Kann es sein, dass du mit 2 malgenommen statt geteilt hast? 200 g sind mehr als 100 g, also ist 100 g billiger als die Packung.')],
    82: [I(0, 'Angebot B', '1+(8.70>4)', 'kleinster_preis', NUR_PREIS)],
    83: [I(0, 'Angebot B', '1+(17.20>9.15)', 'kleinster_preis', NUR_PREIS)],
    84: [Z(0.033, '8.25/250', 'pro_g', 'Kann es sein, dass du den Preis pro Gramm ausgerechnet hast? Gefragt ist der Preis pro 100 g.'),
         Z(8.25, '8.25', 'gesamt', 'Kann es sein, dass du den Preis der ganzen Packung angegeben hast? Gefragt ist der Preis pro 100 g.'),
         Z(20.625, '8.25*2.5', 'mal_faktor', 'Kann es sein, dass du mit 2,5 malgenommen statt geteilt hast? 100 g sind weniger als die Packung, also billiger.')],
    85: [Z(0.25, '1.5/6', 'durch', 'Kann es sein, dass du den Preis durch die Menge geteilt hast? Der Preis gilt für 1 kg, die Menge wird mit ihm malgenommen.'),
         Z(7.5, '1.5+6', 'plus', 'Kann es sein, dass du Preis und Menge addiert hast? Preis und Menge werden malgenommen.')],
    86: [Z(0.2, '2.4/12', 'durch', 'Kann es sein, dass du den Preis durch die Menge geteilt hast? Der Preis gilt für 1 kg, die Menge wird mit ihm malgenommen.'),
         Z(14.4, '2.4+12', 'plus', 'Kann es sein, dass du Preis und Menge addiert hast? Preis und Menge werden malgenommen.')],
    87: [I(0, 'Angebot A', '1+(3.30>7.20)', 'kleinster_preis', NUR_PREIS)],
    89: [I(1, 'Angebot B', '1+(12.30>6.90)', 'kleinster_preis', NUR_PREIS)],
    350: [Z(135, '375-240', 'gesamt_diff', 'Kann es sein, dass du die beiden Gesamtpreise voneinander abgezogen hast? Gefragt ist der Unterschied pro Stück.'),
          Z(80, '240/3', 'nur_a', 'Kann es sein, dass du nur den Preis eines Stücks bei A angegeben hast? Gefragt ist der Unterschied zu B.'),
          Z(75, '375/5', 'nur_b', 'Kann es sein, dass du nur den Preis eines Stücks bei B angegeben hast? Gefragt ist der Unterschied zu A.')],
    351: [Z(1.2, '3.6/3', 'durch_bezahlt', 'Kann es sein, dass du durch die 3 bezahlten Stücke geteilt hast? Die Aktion gilt für alle 4 Stücke, die man mitnimmt.'),
          Z(3.6, '1.2*3', 'gesamt', 'Kann es sein, dass du den Preis für alle Stücke zusammen angegeben hast? Gefragt ist der Preis für ein Stück.')],
    352: [Z(0.9, '1.95-1.05', 'diff_preise', 'Kann es sein, dass du die beiden Flaschenpreise voneinander abgezogen hast? Die Flaschen enthalten verschieden viel Saft.'),
          Z(1.3, '1.95/1.5', 'nur_gross', 'Kann es sein, dass du nur den Preis pro Liter der großen Flasche angegeben hast? Gefragt ist die Ersparnis.'),
          Z(1.4, '1.05/0.75', 'nur_klein', 'Kann es sein, dass du nur den Preis pro Liter der kleinen Flasche angegeben hast? Gefragt ist die Ersparnis.')],
    353: [Z(270, '6*45', 'mal', MAL), Z(7.5, '45/6', 'durch', 'Kann es sein, dass du 45 durch 6 geteilt hast? Die 6 Liter gehören zu 100 km, nicht zu einem Kilometer.'),
          Z(27000, '45*6*100', 'mal_alles', 'Kann es sein, dass du alle drei Zahlen malgenommen hast? Mit mehr Benzin kommt man weiter, aber nicht so weit.')],
    354: [Z(0.4, '18/45', 'pro_sek', 'Kann es sein, dass du die Seiten pro Sekunde ausgerechnet hast? Gefragt ist die Zahl pro Minute.'),
          Z(0.3, '18/60', 'durch_60', 'Kann es sein, dass du 18 durch 60 geteilt hast? Erst die Seiten pro Sekunde ausrechnen, dann auf 60 Sekunden hochrechnen.'),
          Z(2.5, '45/18', 'kehrwert', 'Kann es sein, dass du die Sekunden pro Seite ausgerechnet hast? Gefragt sind die Seiten pro Minute.')],
    355: [I(0, 'B', '1+(400<1000)', 'weitere_strecke', 'Kann es sein, dass du nur die längere Strecke verglichen hast? Auch die Zeiten sind verschieden; vergleiche die Meter pro Sekunde.')],
    393: [I(2, '3 € für 2 kg', '2', 'menge_nicht_eins', 'Kann es sein, dass du jede Angabe mit Preis und Menge für eine Einheitsrate hältst? Prüfe, ob die Menge genau eine Einheit ist.')],
    394: [I(0, 'Falsch: Das zweite kostet 14 € pro kg.', '7*2', 'doppelt', 'Prüfe: Was kostet bei dem zweiten Angebot 1 kg? Rechne die Zahl aus der Aufgabe nicht mit 2 mal.'),
          I(1, 'Richtig.', '4<7', 'nur_preis', 'Prüfe: Sind die Mengen gleich? 500 g und 1 kg lassen sich erst vergleichen, wenn man auf gleiche Mengen umrechnet.')],
    395: [Z(5.2, '5.2', 'gleicher_preis', 'Kann es sein, dass du den Preis von A übernommen hast? B enthält mehr Gramm, kostet also mehr.'),
          Z(1.3, '5.2/4', 'pro_100', 'Kann es sein, dass du den Preis pro 100 g angegeben hast? Gefragt ist der Preis für die ganze Packung B.'),
          Z(0.013, '5.2/400', 'pro_g', 'Kann es sein, dass du den Preis pro Gramm angegeben hast? Gefragt ist der Preis für die ganze Packung B.')],
    396: [L(1, 630, '6.3*100', 'gesamtpreis', 'Kann es sein, dass du den Preis des ganzen 6er-Packs in Cent angegeben hast? Gefragt ist 1 l.'),
          L(2, 90, '6*120-630', 'gesamt_ersparnis', 'Kann es sein, dass du die Ersparnis für alle 6 Liter berechnet hast? Gefragt ist die Ersparnis pro Liter.')],
}, 'st': {
    37: [Z(-0.5, '0.25*(-2)', 'nicht_quadriert', QUAD),
         Z(0.25, '(0.25*(-2))^2', 'a_quadriert', 'Kann es sein, dass du a mit x zusammen quadriert hast? Quadriert wird nur x.'),
         Z(-1, '0.25*(-4)', 'minus_quadrat', 'Prüfe das Vorzeichen: (−2)² ist das Quadrat von −2 und damit nicht negativ.')],
    38: [Z(1.25, '0.25+1', 'plus', 'Kann es sein, dass du a und x² addiert hast? Die beiden Zahlen werden malgenommen.'),
         Z(0.5, '0.25*2', 'x_mal_2', 'Kann es sein, dass du x mit 2 malgenommen hast statt zu quadrieren?'),
         Z(0.0625, '0.25*0.25', 'a_quadriert', 'Kann es sein, dass du a quadriert hast statt x? Quadriert wird x.')],
    43: [I(0, 'gestaucht', '(0.25>1)', 'vorzeichen_ignoriert', 'Kann es sein, dass du das Minus vor 0,25 übersehen hast? Es sagt, ob die Parabel nach oben oder unten geöffnet ist.'),
         I(3, 'nach unten geöffnet, gestreckt', '2+(0.25<1)', 'streckung_vertauscht', 'Prüfe, ob a (ohne Vorzeichen) kleiner oder größer als 1 ist: Kleiner heißt weiter als die Normalparabel.')],
    44: [Z(4, '-16/-4', 'ohne_quadrat', OHNEQ), Z(2, '-16/(2*-4)', 'x_mal_2', 'Kann es sein, dass du x mit 2 malgenommen hast statt zu quadrieren?'),
         Z(-256, '-16*16', 'mal', 'Kann es sein, dass du y mit x² malgenommen hast? Um a zu bekommen, wird durch x² geteilt.')],
    46: [Z(-6, '-12/2', 'ohne_quadrat', OHNEQ), Z(3, '12/4', 'betrag', 'Prüfe das Vorzeichen: Der Punkt liegt unterhalb der x-Achse, die Parabel ist nach unten geöffnet.'),
         Z(-48, '-12*4', 'mal', 'Kann es sein, dass du y mit x² malgenommen hast? Um a zu bekommen, wird durch x² geteilt.')],
    49: [L(1, 4, '1/0.25', 'kehrwert', 'Kann es sein, dass du x : y statt y : x² gerechnet hast? Der Zähler ist der y-Wert.'),
         L(2, 2, '2', 'y_durch_x', 'Kann es sein, dass du y durch x geteilt hast? Geteilt wird durch x².')],
    50: [I(1, 'y = 0,5x²', '1+(-1<0.5)', 'groessere_zahl', 'Kann es sein, dass du die Zahl mit dem Vorzeichen verglichen hast? Es zählt der Betrag von a: Probiere x = 1 aus.')],
    51: [L(1, 2, '1/0.5', 'kehrwert', 'Kann es sein, dass du x : y statt y : x² gerechnet hast? Der Zähler ist der y-Wert.'),
         L(2, 1, '1', 'y_durch_x', 'Kann es sein, dass du y durch x geteilt hast? Geteilt wird durch x².')],
    52: [I(2, 'y = 1,5x²', '1+(1.5>2)', 'kleinere_zahl', 'Kann es sein, dass du die kleinere Zahl für die engere Parabel gehalten hast? Probiere x = 1 aus: Bei welcher Parabel ist y größer?')],
    348: [Z(0.05, '5/100', 'vorzeichen', 'Prüfe das Vorzeichen: Der Bogen öffnet sich nach unten, der Scheitel liegt oben.'),
          Z(-0.0125, '-5/400', 'breite_ganz', 'Kann es sein, dass du die ganze Breite als x genommen hast? Vom Scheitel bis zum Rand ist es nur die halbe Breite.'),
          Z(-0.5, '-5/10', 'ohne_quadrat', 'Kann es sein, dass du durch x statt durch x² geteilt hast?')],
    349: [Z(24, '(3/2)*16', 'ohne_quadrat', 'Kann es sein, dass du a = y : x gerechnet hast? Bei y = a · x² wird durch x² geteilt.'),
          Z(-12, '0.75*(-16)', 'minus_quadrat', 'Prüfe das Vorzeichen: (−4)² ist das Quadrat von −4 und damit nicht negativ.'),
          Z(-3, '0.75*(-4)', 'nicht_quadriert', QUAD)],
    373: [I(1, 'Richtig.', '0.5<1', 'kleine_zahl_eng', 'Prüfe: Berechne y für x = 2 bei der Normalparabel und bei y = 0,5x². Welcher Wert ist größer?'),
          I(3, 'Falsch: Sie ist nach unten geöffnet.', '1+(0.5<1)', 'unter_1_negativ', 'Prüfe: Ob die Parabel nach oben oder unten geöffnet ist, sagt das Vorzeichen von a, nicht ob a kleiner als 1 ist.')],
    374: [I(0, 'für 0 < a < 1', '0', 'vorzeichen_ignoriert', 'Kann es sein, dass du nur an „weiter“ gedacht hast? Nach unten geöffnet heißt: a ist negativ.'),
          I(1, 'für a < −1', '3', 'streckung_vertauscht', 'Kann es sein, dass du „weiter“ mit „enger“ verwechselt hast? Weiter heißt: der Betrag von a ist kleiner als 1.')],
    375: [Z(0.0025, '9/3600', 'breite_ganz', 'Kann es sein, dass du die ganze Breite als x genommen hast? Vom tiefsten Punkt bis zum Rand ist es nur die halbe Breite.'),
          Z(0.3, '9/30', 'ohne_quadrat', 'Kann es sein, dass du durch x statt durch x² geteilt hast?')],
    376: [Z(2, '2', 'ein_punkt', 'Kann es sein, dass du nur einen der beiden Schnittpunkte betrachtet hast? Die Parabel ist symmetrisch, gefragt ist der Abstand beider.'),
          Z(8, '2*(8/2)', 'ohne_wurzel', 'Kann es sein, dass du die Wurzel nicht gezogen hast? Gesucht ist die Zahl, die mit sich selbst malgenommen den Wert von x² ergibt.')],
    377: [Z(-4.5, '(0.5/-1)*9', 'ohne_quadrat', 'Kann es sein, dass du a = y : x gerechnet hast? Bei y = a · x² wird durch x² geteilt.'),
          Z(1.5, '0.5*3', 'nicht_quadriert', QUAD), Z(9.5, '0.5+9', 'plus', 'Kann es sein, dass du a und x² addiert hast? Die beiden Zahlen werden malgenommen.')],
    378: [L(1, -2, '-8/4', 'ohne_quadrat', 'Kann es sein, dass du −8 durch 4 geteilt hast? Geteilt wird durch x², also durch 4 · 4.'),
          L(1, 1, '1', 'vorzeichen_verloren', 'Prüfe das Vorzeichen von a: Der Punkt liegt unterhalb der x-Achse.'),
          L(2, 4, '4', 'nenner_x', 'Kann es sein, dass du den Nenner mit x statt mit x² gebildet hast?'),
          L(3, 1, '1', 'oben', 'Prüfe, ob a positiv oder negativ ist: Das Vorzeichen von a entscheidet über die Öffnungsrichtung.'),
          L(4, 2, '2', 'vorzeichen_verloren_c', 'Prüfe das Vorzeichen: a ist negativ, also ist auch der y-Wert negativ.'),
          L(4, 1, '(-1/2)*(-2)', 'nicht_quadriert', QUAD)],
}}


def zeilen(key):
    """Liste (platz, nr, art, luecke, wert, text) wie in aufgabe_fehlbild (nr je Aufgabe ab 1 in Reihenfolge von SPEC); art/wert nach Antworttyp der Aufgabe."""
    sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
    import h3_luecken_t2 as G, regelbezug_sql as R
    G.use(key)
    je = {r['r']: r for r in G.P['rows'] if r['p'] == 'uebung'}
    out = []
    for platz, fbs in SPEC[key].items():
        row = je[platz]
        e = {'fehlbilder': [{'antwort': f['a'], 'index': f.get('i'), 'luecke': f.get('l'), 'beschreibung': f['t'], 'fehlbild': None} for f in fbs]}
        gut, weg = R.fehlbilder(e, row)
        assert not weg, (key, platz, dict(weg))
        assert len(gut) == len(fbs), (key, platz)
        for g in gut: out.append((platz, g['nr'], g['art'], g['luecke'], g['wert'], g['text']))
    return out


if __name__ == '__main__':
    sys.path.insert(0, str(W / 'tools'))
    import h3_luecken_t2 as G
    j = {'stand': '2026-12-14', 'auftrag': 'helfer-h3-luecken',
         'hinweis': 'Fehlbilder der Übungen der Etappen einheitsrate und strecken (Tranche 2). Jeder Eintrag: antwort und Rechnung c, von zwei unabhängigen Rechnern geprüft (tools/h3_nachweis/nw_fb_t2.py). Quelle: tools/h3_nachweis/fb_t2.py', 'teile': {}}
    for key in ('er', 'st'):
        G.use(key); je = {r['r']: r for r in G.P['rows'] if r['p'] == 'uebung'}
        j['teile'][key] = {'etappe': G.P['lz'], 'einheit': G.P['eid'], 'aufgaben': [{'platz': p, 'frage': je[p]['f']['text'], 'fehlbilder': [dict({'antwort': f['a'], 'c': f['c'], 'beschreibung': f['t'], 'fehlfall': f['h']}, **({'luecke': f['l']} if 'l' in f else {}), **({'index': f['i']} if 'i' in f else {})) for f in fbs]} for p, fbs in sorted(SPEC[key].items())],
                           'ohne_fehlbild': sorted(p for p in je if p not in SPEC[key])}
        print(key, len(SPEC[key]), 'Aufgaben,', len(zeilen(key)), 'Fehlbilder; ohne:', j['teile'][key]['ohne_fehlbild'])
    (W / 'inhalte/plan/h3-luecken-t2-fehlbilder.json').write_text(json.dumps(j, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
