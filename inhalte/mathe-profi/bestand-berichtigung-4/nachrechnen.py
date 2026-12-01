#!/usr/bin/env python3
"""Bestands-Berichtigung 4 (zweite Fassung): rechnet JEDE Option und jede Lösung der 11 neuen Aufgaben unabhängig nach (eigener Vergleichs-Leser,
Brüche exakt). Aufruf: python3 -I inhalte/mathe-profi/bestand-berichtigung-4/nachrechnen.py [--tabelle]   (muss mit „0 Abweichungen“ enden;
--tabelle druckt den Nachweis je Aufgabe). Wird auch von bauen.py aufgerufen (Funktion pruefen).

Was geprüft wird:
  Auftragspunkt 1 (Karte umdrehen): Gefragt ist nach dem ERGEBNIS der Umformung („Welche Ungleichung kommt heraus?“). Aus dem Text wird a < b, der Faktor
    bzw. Teiler k und die Rechenart gelesen und das Ergebnis „a·k > b·k“ bzw. „a:k > b:k“ gerechnet. Genau eine Option ist dieses Ergebnis (und keine ist
    nur eine andere Schreibweise davon, etwa „b·k < a·k“), und es ist die Lösung. Mindestens zwei Optionen sind als Zahlenaussage wahr (darum hilft
    bloßes Vergleichen nicht). Das Wort „stimmt“ kommt in der Frage nicht vor. Beim Vorgänger waren genau zwei Optionen wahr (Nachweis des Fehlers);
    im ganzen Thema hat sonst keine Aufgabe mit reinen Zahlvergleichen ≠ 1 wahre Option.
  Auftragspunkt 2 (Taxi): Preis 4 + 2x für Strecken x > 0 (auch sehr kurze): genau eine Option trifft zu; Optionen etwa gleich lang.
  Auftragspunkt 3 (Aufzug): größtes k mit 73 + 10k ≤ 400 exakt = 32,7; 32,8 ist zu schwer; keine Toleranz; „auf eine Nachkommastelle genau“, kein „abrunden“.
  Auftragspunkt 6 (Intervall): Jede Option als Aussage über die Schreibweise von −9 ≤ x ≤ 6 (Klammern an Probezahlen); gleich gebaut, etwa gleich lang.
"""
import json
import re
import sys
from fractions import Fraction as F
from pathlib import Path

HIER = Path(__file__).resolve().parent
WURZEL = HIER.parent.parent.parent

VERGLEICH = re.compile(r'^\s*(−?\d+)\s*([<>=≤≥])\s*(−?\d+)\s*$')


def zahl(s):
    return F(int(s.replace('−', '-')))


def wahr(option):
    """Wahrheitswert einer Option „X rel Y“ (None, wenn die Option kein reiner Zahlvergleich ist)."""
    m = VERGLEICH.match(option)
    if not m: return None
    x, rel, y = zahl(m.group(1)), m.group(2), zahl(m.group(3))
    return {'<': x < y, '>': x > y, '=': x == y, '≤': x <= y, '≥': x >= y}[rel]


def aufgabe_lesen(text):
    """„Es gilt a < b. …“ bzw. „Es gilt a > b. …“ mit „Multipliziere beide Seiten mit (k).“ oder „Teile beide Seiten durch (k).“ -> (a, rel, b, k, art)."""
    m = re.match(r'Es gilt (−?\d+) ([<>≤≥]) (−?\d+)\. (Multipliziere beide Seiten mit|Teile beide Seiten durch) \((−?\d+)\)\. Welche Ungleichung kommt heraus\?$', text)
    assert m, text
    a, rel, b = zahl(m.group(1)), m.group(2), zahl(m.group(3))
    assert {'<': a < b, '>': a > b, '≤': a <= b, '≥': a >= b}[rel], text                 # die Ausgangsungleichung stimmt
    return a, rel, b, zahl(m.group(5)), ('mal' if m.group(4).startswith('Multipl') else 'teile')


def fmt(x):
    assert x.denominator == 1, x
    return f'−{-x.numerator}' if x < 0 else str(x.numerator)


def lesen_opt(option):
    m = VERGLEICH.match(option)
    return (zahl(m.group(1)), m.group(2), zahl(m.group(3))) if m else None


NACHWEIS = []


def umdrehen(k, a_neu, o, alt_a):
    fehler = []
    a, rel0, b, f, art = aufgabe_lesen(k['aufgabe']['f']['text'])
    um = {'<': '>', '>': '<', '≤': '≥', '≥': '≤'}[rel0]
    p, q = (a * f, b * f) if art == 'mal' else (a / f, b / f)
    ergebnis = [(p, um, q), (q, rel0, p)]                         # das Ergebnis und seine gleichwertige Schreibweise
    gelesen = [lesen_opt(x) for x in a_neu]
    werte = [wahr(x) for x in a_neu]
    ist_erg = [g in ergebnis for g in gelesen]
    if None in gelesen: fehler.append(f'{k["kennung"]}: Option ist kein Zahlvergleich')
    if ist_erg.count(True) != 1 or not ist_erg[o['index']] or a_neu[o['index']] != f'{fmt(p)} {um} {fmt(q)}':
        fehler.append(f'{k["kennung"]}: Ergebnis {fmt(p)} {um} {fmt(q)} nicht genau einmal bzw. nicht die Lösung: {a_neu}')
    falsch_opt = [i for i in range(len(a_neu)) if i != o['index']]
    streng = {'≥': '>', '≤': '<'}.get(um)               # bei „≤/≥“: die strenge Fassung des Ergebnisses folgt auch und darf keine Option sein
    if streng and any(g in [(p, streng, q), (q, {'>': '<', '<': '>'}[streng], p)] for g in gelesen):
        fehler.append(f'{k["kennung"]}: strenge Fassung des Ergebnisses als Option (zweite richtige Lesart)')
    if not any(werte[i] for i in falsch_opt): fehler.append(f'{k["kennung"]}: alle falschen Optionen sind schon als Aussage falsch')
    if not any(gelesen[i] and gelesen[i][1] == um for i in falsch_opt): fehler.append(f'{k["kennung"]}: die richtige Option ist die einzige mit „{um}“ (Ratemuster)')
    if werte.count(True) < 2: fehler.append(f'{k["kennung"]}: nur {werte.count(True)} Option(en) als Aussage wahr – dann reicht Vergleichen')
    if 'stimmt' in k['aufgabe']['f']['text']: fehler.append(f'{k["kennung"]}: „stimmt“ in der Frage')
    if [wahr(x) for x in alt_a].count(True) != 2: fehler.append(f'{k["kennung"]}: Vorgänger hatte nicht genau zwei wahre Optionen')
    if max(map(len, a_neu)) - min(map(len, a_neu)) > 4: fehler.append(f'{k["kennung"]}: Optionen ungleich lang {a_neu}')
    NACHWEIS.append((k['kennung'], k['aufgabe']['p'], k['aufgabe']['f']['text'].split('. ')[0] + '. ' + k['aufgabe']['f']['text'].split('. ')[1] + '.',
                     f'{fmt(p)} {um} {fmt(q)}', [x for x, w in zip(a_neu, werte) if w], [x for x, w in zip(a_neu, werte) if not w]))
    return fehler


def taxi(k, opts, o):
    xs = [F(n, 100) for n in range(1, 10001)]                    # Strecken von 0,01 km bis 100 km (sehr kurze Fahrten eingeschlossen)
    preise = [4 + 2 * x for x in xs]
    urteil = [all(0 <= p <= 4 for p in preise),                  # „Er liegt immer zwischen 0 € und 4 €.“
              all(p == 6 for p in preise),                       # „Er beträgt immer genau 6 €.“
              all(p >= 4 for p in preise),                       # „Er beträgt immer mindestens 4 €.“
              any(p in (1, 2) for p in preise)]                  # „Richtig: Auch 1 € oder 2 € sind möglich.“
    assert opts == ['Falsch: Er liegt immer zwischen 0 € und 4 €.', 'Falsch: Er beträgt immer genau 6 €.', 'Falsch: Er beträgt immer mindestens 4 €.',
                    'Richtig: Auch 1 € oder 2 € sind möglich.'], opts
    f = []
    if urteil.count(True) != 1 or urteil.index(True) != o['index']: f.append(f'{k["kennung"]}: Taxi-Optionen {urteil}')
    if max(map(len, opts)) - min(map(len, opts)) > 10 or len(opts[o['index']]) == max(map(len, opts)): f.append(f'{k["kennung"]}: Längen {list(map(len, opts))}')
    if 'bei jeder Fahrt' not in k['aufgabe']['f']['text']: f.append(f'{k["kennung"]}: Grundpreis bei jeder Fahrt fehlt im Text')
    return f


def main_pruefen(vs):
    themen = {}
    fehler = []
    for k in vs['aufgaben']:
        er, a = k['ersetzt'], k['aufgabe']
        th = themen.setdefault(er['thema'], json.loads((WURZEL / er['datei']).read_text(encoding='utf-8'))['aufgaben'])
        alt = th[er['index_in_datei']]
        g = k['gruppe']
        if g == '1':
            fehler += umdrehen(k, a['a'], a['o'], alt['a'])
        elif g == '2':
            fehler += taxi(k, a['a'], a['o'])
        elif g == '3':
            grenze = F(400 - 73, 10)
            if F(str(a['o']['wert'])) != grenze or 'toleranz' in a['o']: fehler.append(f'{k["kennung"]}: Lösung {a["o"]} ≠ {grenze} ohne Toleranz')
            if not 73 + 10 * F('32.8') > 400 or not 73 + 10 * grenze <= 400: fehler.append(f'{k["kennung"]}: Grenze falsch')
            if 'toleranz' not in alt['o'] or F(str(alt['o']['wert'])) + F(str(alt['o']['toleranz'])) != F('32.8'): fehler.append(f'{k["kennung"]}: Vorgänger anders als gemeldet')
            if 'auf eine Nachkommastelle genau' not in a['f']['text'] or 'rund' in a['f']['text']: fehler.append(f'{k["kennung"]}: Text verleitet zum Runden')
            if 32 not in [f_['antwort'] for f_ in k['fehlbilder']]: fehler.append(f'{k["kennung"]}: Fehlbild 32 fehlt')
        elif g == '6':
            soll = {-9: True, 6: True, 0: True, -10: False, 7: False}

            def menge(s):
                m = re.search(r'([\[\]])(−?\d+); (−?\d+)([\[\]])', s)
                l, r = int(m.group(2).replace('−', '-')), int(m.group(3).replace('−', '-'))
                return {x: (l < x or (x == l and m.group(1) == '[')) and (x < r or (x == r and m.group(4) == ']')) for x in soll}
            gezeigt = menge(a['f']['text'])
            urteil = []
            for opt in a['a']:
                if opt == 'Richtig.': urteil.append(gezeigt == soll)
                else: urteil.append(gezeigt != soll and menge(opt) == soll)
            if urteil.count(True) != 1 or urteil.index(True) != a['o']['index']: fehler.append(f'{k["kennung"]}: Intervall-Optionen {urteil}')
            if max(map(len, a['a'])) - min(map(len, a['a'])) > 3: fehler.append(f'{k["kennung"]}: Optionen ungleich lang {list(map(len, a["a"]))}')
            if not all(re.fullmatch(r'(Falsch: richtig ist|Richtig: es bleibt) [\[\]]−9; 6[\[\]]\.', x) for x in a['a']): fehler.append(f'{k["kennung"]}: Optionen nicht gleich gebaut')
            links, rechts = gezeigt[-9] == soll[-9], gezeigt[6] == soll[6]
            if links or rechts: fehler.append(f'{k["kennung"]}: nicht beide Klammern falsch')
    # Vollständigkeit: alle reinen Vergleichs-Aufgaben der Karte umdrehen (nach dem Ersetzen)
    ersetzt = {k['ersetzt']['index_in_datei'] for k in vs['aufgaben'] if k['thema'] == 'gleichungen.ungleichungen' and k['gruppe'] == '1'}
    th = json.loads((WURZEL / 'inhalte/themen/gleichungen.ungleichungen.json').read_text(encoding='utf-8'))['aufgaben']
    gefunden = set()
    for i, a in enumerate(th):
        if a['y'] != 'auswahl' or not all(wahr(x) is not None for x in a['a']): continue
        n = [wahr(x) for x in a['a']].count(True)
        if n != 1 or [wahr(x) for x in a['a']].index(True) != a['o']['index']:
            gefunden.add(i)
            if i not in ersetzt: fehler.append(f'gleichungen.ungleichungen [{i}] ({a["l"]}): {n} wahre Optionen, nicht im Paket')
        if 'Was stimmt dann?' in a['f']['text'] and i not in ersetzt: fehler.append(f'gleichungen.ungleichungen [{i}]: gleich gebaut, nicht im Paket')
    # die nur-Sperren-Fälle haben keine neue Aufgabe
    if any('aufgabe' in v for v in vs.get('nur_sperren', [])): fehler.append('nur_sperren mit neuer Aufgabe')
    if gefunden != ersetzt: fehler.append(f'Vorgänger mit Fehler {sorted(gefunden)} ≠ Paket {sorted(ersetzt)}')
    return fehler


pruefen = main_pruefen


def main():
    vs = json.loads((HIER / 'vorschlag.json').read_text(encoding='utf-8'))
    fehler = main_pruefen(vs)
    for m in fehler: print(m)
    n_opt = sum(len(k['aufgabe']['a']) for k in vs['aufgaben'] if k['aufgabe']['y'] == 'auswahl')
    if '--tabelle' in sys.argv:
        print('| Paar | Vorrat | Aufgabe | Ergebnis (= Lösung) | als Aussage wahr | als Aussage falsch |\n|---|---|---|---|---|---|')
        for kk, pool, t, erg, w, f in NACHWEIS:
            print(f'| {kk} | {pool} | {t} | {erg} | {", ".join(w)} | {", ".join(f)} |')
    print(f'{len(vs["aufgaben"])} Aufgaben, {n_opt} Auswahl-Optionen einzeln nachgerechnet; {len(fehler)} Abweichungen')
    sys.exit(1 if fehler else 0)


if __name__ == '__main__':
    main()
