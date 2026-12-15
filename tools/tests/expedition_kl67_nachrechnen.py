#!/usr/bin/env python3
"""Zweiter, unabhängiger Rechner für die Expeditionen Klasse 6 und 7 (6-pizzaabend … 6-klassenumfrage, 7-seerosenteich, 7-fliesenornament,
7-taxi_leihrad, 7-sportfest, 7-treffpunkt).
Rechnet jede Teilaufgabe aus der Aufgabenstellung neu (Fraction/Decimal, Geometrie über Koordinaten, Zählen statt Formel), ohne den Generator
und ohne tools/inhalt_pruefen.py. Prüft außerdem
  (1) jede Gleichung „a · b = c“ in jedem Lösungsweg (Teil vor „Falsch:“ muss stimmen) und in den Auswahl-Antworten,
  (2) dass jede falsche Auswahl-Antwort den beschriebenen typischen Fehler wirklich erzeugt und von der Lösung abweicht,
  (3) dass die im Prüfer benutzten Ausgangszahlen im Aufgabentext stehen.
Aufruf: python3 -I -B tools/tests/expedition_kl67_nachrechnen.py   (Rückgabewert 1 bei Abweichung)"""
import json
import math
import re
import sys
from decimal import ROUND_HALF_UP, Decimal as D
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

W = Path(__file__).resolve().parents[2] / 'inhalte' / 'expeditionen'
NAMEN = ['6-pizzaabend', '6-preisschilder', '6-rezept', '6-teppichboden', '6-regentonne', '6-groessenordnungen', '6-sparbuch', '6-klassenumfrage',
         '7-seerosenteich', '7-fliesenornament', '7-taxi_leihrad', '7-sportfest', '7-treffpunkt']
fehler, punkte, ausgelassen = [], [0], []
DAT = {n: json.loads((W / f'{n}.json').read_text(encoding='utf-8')) for n in NAMEN}
T = {n: {t['k']: t for t in d['teile']} for n, d in DAT.items()}


def rund(x, n=2):  # kaufmännisch runden
    return D(str(x)).quantize(D(1).scaleb(-n), rounding=ROUND_HALF_UP)


def ok(name, ist, soll):
    punkte[0] += 1
    if isinstance(soll, (list, tuple)):
        gut = len(ist) == len(soll) and all(F(str(a)) == F(str(b)) for a, b in zip(ist, soll))
    else:
        gut = F(str(ist)) == F(str(soll))
    if not gut:
        fehler.append(name)
        print(f'FEHLER {name}: JSON {ist} · neu gerechnet {soll}')


def wahr(name, bed):
    punkte[0] += 1
    if not bed:
        fehler.append(name)
        print(f'FEHLER {name}')


def im_text(n, k, *zahlen):
    t = T[n][k]['f']['text'] + ' ' + T[n][k]['f'].get('schablone', '')
    for z in zahlen:
        wahr(f'{n} {k}: Zahl {z} steht im Aufgabentext', str(z) in t)


def opt(n, k):
    t = T[n][k]
    return t['a'], t['a'][t['o']['index']]


# ------------------------------------------------------------------ (1) Gleichungen in Lösungswegen und Antworten
ZEICHEN = r'[\d\s,+\-−·×÷()]'
GLEICH = re.compile(rf'(?<![\w/^²³])[\d(−]{ZEICHEN}*(?:=\s*[\d(\-−]{ZEICHEN}*)+')
EINHEIT = re.compile(r'(?<=\d)\s*(?:€|kg|dm³|dm²|m²|cm|dm|km|min|Stücke|Stunden|Sekunden|Minuten|l|g|m|h|s|°)(?![A-Za-zäöüß])')


KOORD = re.compile(r'\(([^()|=]+)\|([^()|=]+)\)\s*=\s*\(([^()|=]+)\|([^()|=]+)\)')


def vorbereiten(text):
    text = text.replace('\u202f', ' ')
    text = re.sub(r'\d[\d ]*\s*g\s*=\s*(?=\()', '', text)  # „2550 g = (2550 : 1000) kg = 2,55 kg“: Einheitenumrechnung, nur der Teil nach dem g wird gerechnet
    text = re.sub(r'\)\s*kg\b', ')', text)
    text = EINHEIT.sub('', text)
    text = re.sub(r'(\d+(?:,\d+)?)\s*%', r'(\1 ÷ 100)', text)
    return text.replace(' : ', ' ÷ ')


def auswerten(s):
    s = s.strip().rstrip('.,;: ')
    while s.endswith('(') or s.startswith(')') or (s.endswith(')') and s.count(')') > s.count('(')) or (s.startswith('(') and s.count('(') > s.count(')')):
        s = s[:-1].rstrip() if s.endswith('(') or s.endswith(')') else s[1:].lstrip()
    s = s.replace('−', '-').replace('·', '*').replace('×', '*').replace('÷', '/')
    if not s or re.search(r'[^\d\s.,+\-*/()]', s):
        raise ValueError(s)
    s = re.sub(r'(?<=\d)\s+(?=\d{3}\b)', '', s)  # Tausenderleerzeichen
    s = re.sub(r'\d+(?:,\d+)?', lambda m: f'F("{m.group().replace(",", ".")}")', s)
    return eval(s, {'F': F, '__builtins__': {}})  # nur Ziffern, Operatoren, Klammern (oben geprüft)


def gleichungen(text, wo, streng=True):
    n_ok = 0
    text = vorbereiten(text)
    # Koordinatenpaare „(2 + 6|3 − 4) = (8|−1)“: x- und y-Wert getrennt rechnen, dann aus dem Text nehmen
    for m in KOORD.finditer(text):
        links, rechts = m.group(1, 2), m.group(3, 4)
        try:
            werte = [(auswerten(a), auswerten(b)) for a, b in (links, rechts)]
        except (ValueError, SyntaxError, ZeroDivisionError, TypeError, AttributeError, NameError):
            ausgelassen.append(f'{wo}: „{m.group().strip()}“')
            continue
        for i, name in enumerate('xy'):
            punkte[0] += 1
            n_ok += 1
            if werte[0][i] != werte[1][i]:
                if streng:
                    fehler.append(f'{wo}: {m.group().strip()}')
                    print(f'FEHLER Koordinate {name} {wo}: „{m.group().strip()}“ → {float(werte[0][i])} ≠ {float(werte[1][i])}')
                else:
                    print(f'  (falsche Beispielrechnung im Fehler-Teil, gewollt) {wo}: „{m.group().strip()}“')
    text = KOORD.sub(' ', text)
    for m in GLEICH.finditer(text):
        nach = text[m.end():m.end() + 1]
        werte = []
        try:
            if nach in ('/', '^') or (nach.isalpha() and text[m.end() - 1].isdigit()):
                raise ValueError('Bruch/Potenz/Variable')
            vor2 = text[max(0, m.start() - 2):m.start()]
            if '^(' in vor2 or '|' in text[max(0, m.start() - 3):m.end() + 2]:
                raise ValueError('Exponent oder Koordinatenpaar (wird in eigenen Prüfpunkten gerechnet)')
            if not re.search(r'[+\-−·×÷]', re.sub(r'^\s*[(−-]', '', m.group().replace(' ', ''))) and m.group().count('=') == 1 and not re.search(r'[+·×÷]', m.group()):
                raise ValueError('Einheitenumrechnung ohne Rechenzeichen')
            werte = [auswerten(t) for t in m.group().split('=')]
        except (ValueError, SyntaxError, ZeroDivisionError, TypeError, AttributeError, NameError):
            ausgelassen.append(f'{wo}: „{m.group().strip()}“')
            continue
        punkte[0] += 1
        n_ok += 1
        if any(v != werte[0] for v in werte[1:]):
            if streng:
                fehler.append(f'{wo}: {m.group().strip()}')
                print(f'FEHLER Gleichung {wo}: „{m.group().strip()}“ → {[float(v) for v in werte]}')
            else:
                print(f'  (falsche Beispielrechnung im Fehler-Teil, gewollt) {wo}: „{m.group().strip()}“')
    return n_ok


gl_gesamt = 0
for n, d in DAT.items():
    for t in d['teile']:
        vor, _, nach = t['w'].partition('Falsch:')
        gl_gesamt += gleichungen(vor, f'{n} {t["k"]} Lösungsweg')
        gleichungen(nach, f'{n} {t["k"]} Fehler-Teil', streng=False)
        for o in t.get('a', []):
            r = o == t['a'][t['o']['index']]
            gleichungen(o, f'{n} {t["k"]} richtige Antwort', streng=True) if r else gleichungen(o, f'{n} {t["k"]} falsche Antwort', streng=False)

# ------------------------------------------------------------------ 6-pizzaabend
n = '6-pizzaabend'; t = T[n]
im_text(n, 'a', 24, '3/8'); ok(n + ' a', t['a']['o']['wert'], F(3, 8) * 24)
br = [F(3, 8), F(5, 12), F(5, 24)]; im_text(n, 'b', '3/8', '5/12', '5/24'); ok(n + ' b Gruppe C isst den Rest', 1 - F(3, 8) - F(5, 12), F(5, 24)); ok(n + ' b alle Anteile zusammen', sum(br), 1)
richtig = sorted(br); txt = lambda L: ' < '.join(f'{x.numerator}/{x.denominator}' for x in L)
a_, r_ = opt(n, 'b'); ok(n + ' b richtige Reihenfolge', 1 if r_ == txt(richtig) else 0, 1)
nur_zaehler = sorted(br, key=lambda x: (x.numerator, -x.denominator)); nur_nenner = sorted(br, key=lambda x: -x.denominator)
wahr(n + ' b falsch 1 = nur Zähler', txt(nur_zaehler) in a_ and txt(nur_zaehler) != r_)
wahr(n + ' b falsch 2 = größerer Nenner kleiner', txt(nur_nenner) in a_ and txt(nur_nenner) != r_)
ok(n + ' b in Stücken', [x * 24 for x in richtig], [5, 9, 10])
im_text(n, 'c', 36, 24, 9); ok(n + ' c', t['c']['o']['wert'], D(36) / 24 * 9)
wahr(n + ' d Frage nennt „kleinste positive Stückzahl“, „ganzen Pizzen“, „ganzen Blechen“', all(w in t['d']['f']['text'] for w in ('kleinste positive Stückzahl', 'ganzen Pizzen', 'ganzen Blechen')))
ok(n + ' d kgV(8,12)', t['d']['o']['wert'], math.lcm(8, 12))
ok(n + ' d erste gemeinsame Zahl durch Aufzählen', t['d']['o']['wert'], next(x for x in range(1, 200) if x % 8 == 0 and x % 12 == 0))
im_text(n, 'e', 12, '16,80'); pz, bl = D(12) / 8, D('16.80') / 12
ok(n + ' e Preis Pizza je Stück', pz, '1.5'); ok(n + ' e Preis Blech je Stück', bl, '1.4')
a_, r_ = opt(n, 'e'); wahr(n + ' e richtige Option nennt Blech', r_.startswith('Das Blech') and bl < pz and '1,40' in r_ and '1,50' in r_)
wahr(n + ' e falsche Optionen sagen „Pizza“', all(o.startswith('Die Pizza') for o in a_ if o != r_))
wahr(n + ' e Frage und alle Optionen sagen ausdrücklich „je Stück“', 'je Stück' in t['e']['f']['text'] and all('je Stück' in o for o in a_))

# ------------------------------------------------------------------ 6-preisschilder
n = '6-preisschilder'; t = T[n]
ok(n + ' a', t['a']['o']['wert'], F(3 * 850, 1000)); im_text(n, 'a', 850)
ok(n + ' b', t['b']['o']['wert'], rund(D('2.55') * D('2.48'))); im_text(n, 'b', '2,48', '2,55')
ok(n + ' b Rundungsstelle (6,324 → 3. Stelle 4 → abrunden)', D('2.55') * D('2.48'), D('6.324'))
g = F(375, 1000); ok(n + ' c gekürzt', [g.numerator, g.denominator], t['c']['o']['werte']); ok(n + ' c Probe 3:8', F(3, 8), F('0.375'))
wahr(n + ' c Bruch ist vollständig gekürzt', math.gcd(*t['c']['o']['werte']) == 1)
vals = {'3/8': F(3, 8), '0,38': F('0.38'), '37/100': F(37, 100)}; a_, r_ = opt(n, 'd')
rr = ' < '.join(k for k, _ in sorted(vals.items(), key=lambda kv: kv[1])); ok(n + ' d richtige Reihenfolge', 1 if r_ == rr else 0, 1)
umg = ' < '.join(k for k, _ in sorted(vals.items(), key=lambda kv: -kv[1])); wahr(n + ' d falsch 1 = umgekehrt', umg in a_)
f2 = dict(vals, **{'3/8': F('0.3')}); fr = ' < '.join(k for k, _ in sorted(f2.items(), key=lambda kv: kv[1])); wahr(n + ' d falsch 2 = 3/8 als 0,3', fr in a_ and fr != r_)
ok(n + ' e Kirschen', rund(D('0.375') * D('7.90')), '2.96'); ok(n + ' e Rückgeld', t['e']['o']['wert'], D(20) - D('6.32') - D('2.96')); im_text(n, 'e', '7,90', 20)

# ------------------------------------------------------------------ 6-rezept
n = '6-rezept'; t = T[n]
ok(n + ' a', t['a']['o']['werte'], [7 // 2, 7 % 2, 2]); ok(n + ' a Probe 3·2+1', 3 * 2 + 1, 7)
ok(n + ' b Faktor 18/4', F(18, 4), F(9, 2)); ok(n + ' b', t['b']['o']['wert'], F(2, 3) * F(9, 2))
ok(n + ' c', t['c']['o']['wert'], D(3) * D('1.35')); ok(n + ' d (Dreisatz über 1 Schüssel)', t['d']['o']['wert'], F('3.5') / 4 * 18); ok(n + ' d (Verhältnis 18/4)', t['d']['o']['wert'], F('3.5') * F(18, 4))
kart = D('15.75') * D('1.20'); ok(n + ' e Kartoffeln', kart, '18.9'); ges = kart + D('4.05'); ok(n + ' e Gesamt', ges, '22.95'); ok(n + ' e Rest', D(25) - ges, '2.05')
a_, r_ = opt(n, 'e'); wahr(n + ' e richtige Option', '22,95' in r_ and '2,05' in r_ and r_.startswith('Es reicht:'))
ok(n + ' e falsch 1 (Komma): 1575·120', 1575 * 120, 189000); wahr(n + ' e falsch 1 weicht ab', D(189) != kart)
ok(n + ' e falsch 2 (addiert)', D('15.75') + D('1.20') + D('4.05'), 21); wahr(n + ' e falsch 2 weicht ab', D(21) != ges)
im_text(n, 'e', '15,75', '1,20', '4,05', 25)
ok(n + ' Zielwerte a–e', [*t['a']['o']['werte'], t['b']['o']['wert'], t['c']['o']['wert'], t['d']['o']['wert'], ges, D(25) - ges], [3, 1, 2, 3, '4.05', '15.75', '22.95', '2.05'])
alles = ' '.join(x['f']['text'] + ' ' + x['w'] + ' ' + x['h'] + ' ' + ' '.join(x.get('a', [])) for x in DAT[n]['teile']) + DAT[n]['einleitung']
wahr(n + ' keine Personen mehr (nur Bleche/Schüsseln)', 'Person' not in alles and 'Klassenkasse' not in alles)
wahr(n + ' Einleitung: je 18 Bleche/Schüsseln', 'statt 4 Blechen Kuchen und 4 Schüsseln Salat jeweils 18' in DAT[n]['einleitung'])
wahr(n + ' Mengen je Blech/Schüssel plausibel (Kartoffeln < 1 kg, Zucker < 200 g)', D('3.5') / 4 < 1 and D(2) / 3 / 4 * 1000 < 200)

# ------------------------------------------------------------------ 6-teppichboden
n = '6-teppichboden'; t = T[n]
ok(n + ' a', t['a']['o']['wert'], D(6) * D('4.5')); trap = (D(4) + D(2)) / 2 * D('1.5'); ok(n + ' b', t['b']['o']['wert'], trap)
ok(n + ' b Gegenprobe über Zerlegung (Rechteck 2·1,5 + Dreieck ½·2·1,5)', 2 * D('1.5') + D('0.5') * 2 * D('1.5'), trap)
c = D(27) + trap - D(2) * D('0.6'); ok(n + ' c', t['c']['o']['wert'], c); ok(n + ' d', t['d']['o']['wert'], c * D('14.5')); im_text(n, 'd', '14,50')
a_, r_ = opt(n, 'e'); ok(n + ' e richtige Option', 1 if r_ == '27 + 4,5 − 1,2 = 30,3' else 0, 1)
fw = {'27 + 6 − 1,2 = 31,8': D(27) + 6 - D('1.2'), '27 + 4,5 + 1,2 = 32,7': D(27) + D('4.5') + D('1.2'), '27 + 4,5 − 2 − 0,6 = 28,9': D(27) + D('4.5') - 2 - D('0.6')}
for o, v in fw.items():
    wahr(f'{n} e falsche Option „{o}“ rechnerisch wie angegeben und ≠ {c}', o in a_ and v == D(o.split('=')[1].replace(',', '.')) and v != c)

# ------------------------------------------------------------------ 6-regentonne
n = '6-regentonne'; t = T[n]
ok(n + ' a', t['a']['o']['wert'], 12 * 5 * 8)
ok(n + ' b', t['b']['o']['wert'], 12 * 5 * 8 + 5 * 5 * 8)
bo, la, ku = 12 * 5, 2 * 12 * 8, 2 * 5 * 8; ok(n + ' c', t['c']['o']['werte'], [bo, la, ku, bo + la + ku])
fl = {(x, y, z) for x in range(12) for y in range(5) for z in range(8)}  # Gegenprobe: Zählen der Würfelflächen einer Kiste ohne Deckel
fläche = sum((x == 0) + (x == 11) + (y == 0) + (y == 4) + (z == 0) for x, y, z in fl)
ok(n + ' c Gegenprobe Zählen der Außenflächen ohne Deckel', t['c']['o']['werte'][3], fläche)
ok(n + ' d', t['d']['o']['wert'], F(480, 64) * 60); im_text(n, 'd', 64)
a_, r_ = opt(n, 'e'); ok(n + ' e Bedarf 14 Tage', 3 * 12 * 14, 504); ok(n + ' e volle Tage', 480 // 36, 13); wahr(n + ' e Vorrat reicht nicht', 480 < 504)
wahr(n + ' e richtige Option nennt 504 und 13', '504' in r_ and '13' in r_ and r_.startswith('Nein'))
wahr(n + ' e Text: drei volle Kannen zu je 12 Litern, kein Wasser nach', 'drei volle Kannen zu je 12 Litern' in t['e']['f']['text'] and 'kein Wasser nach' in t['e']['f']['text'])
wahr(n + ' e falsch 1 „13,3 Tage auf 14 aufrunden“: 480:36 ist 13,3 und 14 Tage brauchen mehr als 480 l', 'rund 13,3 Tage' in ' '.join(a_) and F(480, 36) != 14 and round(float(F(480, 36)), 1) == 13.3 and 14 * 36 > 480)
ok(n + ' e nach 13 Tagen bleiben 12 l, 14. Tag braucht 36 l', [480 - 13 * 36, 36], [12, 36]); wahr(n + ' e falsch 2: 36·14 ist nicht 480', 36 * 14 != 480)

# ------------------------------------------------------------------ 6-groessenordnungen
n = '6-groessenordnungen'; t = T[n]
def wiss(x):  # Mantisse und Exponent
    e = 0
    x = D(str(x))
    while abs(x) >= 10: x /= 10; e += 1
    while abs(x) < 1: x *= 10; e -= 1
    return x.normalize(), e
mA, eA = wiss(384000); ok(n + ' a', t['a']['o']['werte'], [mA, eA]); mB, eB = wiss('0.00005'); ok(n + ' b', t['b']['o']['werte'], [mB, -eB])
ok(n + ' b Probe', D(5) * D(10) ** -5, '0.00005'); ok(n + ' a Probe', D('3.84') * 10 ** 5, 384000)
ok(n + ' c', t['c']['o']['wert'], D('0.001') / D('0.00005')); wahr(n + ' c Pflichtweg ist der Dezimalweg (kein Quotientengesetz im Lösungsweg)', '0,001 : 0,00005 = 20' in t['c']['w'] and '10^(−3 − (−5))' not in t['c']['w'])
ok(n + ' d', t['d']['o']['wert'], D(384000) / D(300000)); im_text(n, 'd', '3,84', '10^5')
a_, r_ = opt(n, 'e'); ok(n + ' e Verhältnis', D('0.0004') / D('0.00005'), 8); wahr(n + ' e richtige Option „8-mal“', '8-mal' in r_)
wahr(n + ' e falsch 1: Haar nicht dicker', D('0.00005') < D('0.0004')); ok(n + ' e falsch 2: 10^-4:10^-5 ist 10 (nicht 100)', D('1E-4') / D('1E-5'), 10)
wahr(n + ' e Lösungsweg mit Klammern, ohne Quotientengesetz', '(40 · 10^(−5)) : (5 · 10^(−5)) = 40 : 5 = 8' in t['e']['w'] and '10^(−4 − (−5))' not in t['e']['w'])
ok(n + ' e Klammerrechnung', (D(40) * D('1E-5')) / (D(5) * D('1E-5')), 8)
ok(n + ' e falsch 2: 0,8 · 100 = 80 (Fehlerweg wie beschrieben)', D('0.8') * 100, 80)

# ------------------------------------------------------------------ 6-sparbuch
n = '6-sparbuch'; t = T[n]
ok(n + ' a', t['a']['o']['wert'], D(340) * (1 - D('0.15'))); ok(n + ' b', t['b']['o']['wert'], D(340) * D('0.025'))
ok(n + ' c', t['c']['o']['wert'], D(44) / D(1600) * 100); ok(n + ' c Probe 1600·2,75 %', D(1600) * D('0.0275'), 44)
ok(n + ' d', t['d']['o']['wert'], rund(D(289) * D('0.0275'))); ok(n + ' d ungerundet', D(289) * D('0.0275'), '7.9475')
a_, r_ = opt(n, 'e'); rab = D(340) * D('0.15'); zin = D(340) * D('0.0275'); ok(n + ' e Rabatt', rab, 51); ok(n + ' e Zinsen', zin, '9.35')
wahr(n + ' e richtige Option', r_.startswith('Der Rabatt') and '51' in r_ and '9,35' in r_ and rab > zin)
ok(n + ' e falsch 1: 340·2,75', 340 * D('2.75'), 935)
ok(n + ' e falsch 2: 1,5 % statt 15 % von 340 €', D(340) * D('1.5') / 100, '5.10'); wahr(n + ' e falsch 2: 9,35 > 5,10 (der Fehler führt zu „Zinsen“), richtig 51 > 9,35', zin > D('5.10') and rab > zin)
wahr(n + ' e falsch 2 wörtlich', 'Die Zinsen, denn 9,35 € sind mehr als 5,10 € Rabatt' in a_)
wahr(n + ' e Frage „Welcher Eurobetrag ist größer?“, Hinweis erklärt 1,5 % statt 15 %', 'Welcher Eurobetrag ist größer?' in t['e']['f']['text'] and '1,5 %' in t['e']['h'] and '15 %' in t['e']['h'] and '1,5 % statt 15 %' in t['e']['w'])

# ------------------------------------------------------------------ 6-klassenumfrage
n = '6-klassenumfrage'; t = T[n]; kinder = {'Fußball': 8, 'Schwimmen': 5, 'Tanzen': 4, 'Tischtennis': 3}; N = sum(kinder.values()); ok(n + ' Summe der Kinder', N, 20)
ok(n + ' a', t['a']['o']['wert'], F(8, 20)); winkel = [F(360 * v, N) for v in kinder.values()]; ok(n + ' b', t['b']['o']['werte'], winkel); ok(n + ' b Summe 360°', sum(winkel), 360)
ok(n + ' c', t['c']['o']['wert'], F(sum([3, 4, 4, 5, 2, 6, 4, 4]), 8)); im_text(n, 'c', '3, 4, 4, 5, 2, 6, 4 und 4'); ok(n + ' c Anzahl Fußballkinder', len([3, 4, 4, 5, 2, 6, 4, 4]), kinder['Fußball'])
ok(n + ' d', t['d']['o']['wert'], F(5 + 3, 20) * 100)
a_, r_ = opt(n, 'e'); anteil = F(8 + 4, 20); ok(n + ' e Anteil', anteil, F(3, 5)); ok(n + ' e Winkel', anteil * 360, 216); ok(n + ' e Winkel aus Teil b', winkel[0] + winkel[2], 216)
wahr(n + ' e richtige Option', '60 %' in r_ and '216°' in r_); wahr(n + ' e falsch 1 (12 % ≠ 60 %)', F(12, 100) != anteil); wahr(n + ' e falsch 2 (60° ≠ 216°)', 60 != anteil * 360)

# ------------------------------------------------------------------ 7-seerosenteich
n = '7-seerosenteich'; t = T[n]
folge = [3]
for _ in range(6): folge.append(folge[-1] * 2)
ok(n + ' a (Folge 3,6,12,24 … = 3·2^n)', t['a']['o']['werte'], [folge[0], folge[1] // folge[0]]); ok(n + ' a Probe n=3', folge[3], 24)
ok(n + ' b (Folge, Woche 6)', t['b']['o']['wert'], F(folge[6]) / 2); im_text(n, 'b', '0,5')
ok(n + ' c', t['c']['o']['wert'], F(3 * 2 ** 7, 3 * 2 ** 3)); ok(n + ' c vier Verdopplungen', 2 * 2 * 2 * 2, 16)
wahr(n + ' c Text eindeutig (nur Faktor, Woche 3 → Woche 7), kein Quotientengesetz', 'Gib nur den Faktor an' in t['c']['f']['text'] and 'Woche 3' in t['c']['f']['text'] and 'Woche 7' in t['c']['f']['text'] and '2^(7−3)' not in t['c']['w'])
wahr(n + ' a Hinweis: Startzahl und Faktor', 'Startzahl und den Faktor' in t['a']['f']['hinweis']); wahr(n + ' b: Flächen überlappen sich nicht', 'überlappen sich nicht' in t['b']['f']['text'])
ok(n + ' c Pflanzen', [3 * 2 ** 7, 3 * 2 ** 3], [384, 24])
w4 = 3 * 2 ** 4 + 5 * 2 ** 4; ok(n + ' d', t['d']['o']['werte'], [8, w4]); ok(n + ' d Einzelteiche', [3 * 16, 5 * 16], [48, 80])
erste = next(k for k in range(0, 100) if 8 * 2 ** k > 1000); ok(n + ' e erstes n mit mehr als 1000', erste, 7); ok(n + ' e Werte n=6,7', [8 * 2 ** 6, 8 * 2 ** 7], [512, 1024])
a_, r_ = opt(n, 'e'); wahr(n + ' e richtige Option', r_.startswith('7 Wochen') and '1 024' in r_)
ok(n + ' e falsch 1: 1000:8', F(1000, 8), 125); wahr(n + ' e falsch 1: bei n=125 ist 8·2^n riesig, nicht 1000 (keine Übereinstimmung mit Ziel)', 8 * 2 ** 125 != 1000)
ok(n + ' e falsch 2: 2n = 125 → n = 62,5', F(125, 2), F('62.5')); wahr(n + ' e falsch 2: aufgerundet 63', math.ceil(F('62.5')) == 63)

# ------------------------------------------------------------------ 7-fliesenornament
n = '7-fliesenornament'; t = T[n]
A, Bp, C = (1, 1), (4, 1), (2, 3)
sp_y = lambda p: (-p[0], p[1]); sp_x = lambda p: (p[0], -p[1]); vs = lambda p, dx=6, dy=-4: (p[0] + dx, p[1] + dy)
ok(n + ' a', t['a']['o']['werte'], list(sp_y(C)))
punktmenge = {A, Bp, C} | {sp_y(p) for p in (A, Bp, C)}
# Symmetrieachsen der Eckpunktmenge: alle Geraden, die als Mittelsenkrechte zweier Punkte oder als Verbindungsgerade zweier Punkte auftreten
def spiegle(p, a, b, c):  # Gerade a·x + b·y = c
    d = F(a * p[0] + b * p[1] - c, a * a + b * b)
    return (p[0] - 2 * a * d, p[1] - 2 * b * d)
kand = set()
for p, q in combinations(punktmenge, 2):
    kand.add((q[0] - p[0], q[1] - p[1], F((q[0] ** 2 - p[0] ** 2) + (q[1] ** 2 - p[1] ** 2), 2)))   # Mittelsenkrechte von pq
    a, b = -(q[1] - p[1]), q[0] - p[0]; kand.add((a, b, a * p[0] + b * p[1]))                       # Gerade durch p und q
norm = lambda g: (lambda s: (g[0] / s, g[1] / s, g[2] / s))(next(x for x in g[:2] if x != 0))
achsen = {norm(g) for g in kand if all(spiegle(p, *g) in punktmenge for p in punktmenge)}
ok(n + ' b (Achsen der Eckpunktmenge durch Probieren)', t['b']['o']['wert'], len(achsen)); wahr(n + ' b die eine Achse ist die y-Achse', achsen == {(F(1), F(0), F(0))})
dreieck_achsen = sum(1 for g in kand if all(spiegle(p, *g) in {A, Bp, C} for p in (A, Bp, C))); sl = lambda p, q: (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
Ap_, Bpp, Cp_ = sp_y(A), sp_y(Bp), sp_y(C)
paare = lambda P, X, Y: sorted([sl(P, X), sl(P, Y)])
ok(n + ' b Seitenpaar bei B und B′ gleich', paare(Bp, A, C), paare(Bpp, Ap_, Cp_)); wahr(n + ' b Seitenpaar bei A bzw. C ist anders als bei B', paare(A, Bp, C) != paare(Bp, A, C) and paare(C, A, Bp) != paare(Bp, A, C))
ok(n + ' b Mittelsenkrechte von BB′ ist die y-Achse', ((Bp[0] + Bpp[0]) / 2, Bp[1] - Bpp[1]), (0, 0))
wahr(n + ' b Lösungsweg nennt die Begründungsschritte', all(x in t['b']['w'] for x in ('Die Seiten sind verschieden lang', 'keine Spiegelung ABC auf sich selbst abbilden', 'die Dreiecke tauschen', 'B muss zu B′', 'Die Mittelsenkrechte von BB′ ist die y-Achse', 'Nur sie kommt infrage')))
ok(n + ' b Dreieck allein hat keine Achse', dreieck_achsen, 0)
seiten = sorted([(A[0] - Bp[0]) ** 2 + (A[1] - Bp[1]) ** 2, (A[0] - C[0]) ** 2 + (A[1] - C[1]) ** 2, (Bp[0] - C[0]) ** 2 + (Bp[1] - C[1]) ** 2]); wahr(n + ' b drei verschiedene Seiten', len(set(seiten)) == 3)
ok(n + ' c', t['c']['o']['werte'], list(vs(sp_y(Bp)))); ok(n + ' d', t['d']['o']['wert'], abs(Bp[0] - sp_y(Bp)[0]) * 10)
a_, r_ = opt(n, 'e'); ziel = sp_y(vs(C)); ok(n + ' e richtiger Punkt', 1 if r_ == f'({ziel[0]}|{ziel[1]})'.replace('-', '−') else 0, 1)
wrong = {'(4|−1)': sp_y(C) and vs(sp_y(C)), '(8|1)': sp_x(vs(C)), '(8|−1)': vs(C)}
for o, p in wrong.items():
    wahr(f'{n} e falsche Option {o} = {p} (Fehler wie beschrieben)', o in a_ and f'({p[0]}|{p[1]})'.replace('-', '−') == o and p != ziel)

# ------------------------------------------------------------------ 7-taxi_leihrad
n = '7-taxi_leihrad'; t = T[n]; taxi = lambda x: F(4) + F('1.5') * x; rad = lambda x: F(10) + F('0.5') * x
ok(n + ' a', t['a']['o']['werte'], [taxi(0), taxi(1) - taxi(0)])
ok(n + ' b (Koeffizienten)', t['b']['o']['werte'], [3 * taxi(0), 3 * (taxi(1) - taxi(0))]); wahr(n + ' b Probe an 5 Stellen', all(3 * taxi(x) == 12 + F('4.5') * x for x in range(0, 50)))
gleich = [x for x in range(0, 1000) if taxi(x) == rad(x)]; ok(n + ' c (Suche ganzzahlig)', t['c']['o']['wert'], gleich[0]); ok(n + ' c eindeutig', len(gleich), 1)
ok(n + ' d', t['d']['o']['wert'], next(x for x in range(0, 100) if taxi(x) == 25)); ok(n + ' d Probe', taxi(14), 25)
a_, r_ = opt(n, 'e'); wahr(n + ' e Rad günstiger ab 7 km, Taxi bis 5 km', all(rad(x) < taxi(x) for x in range(7, 200)) and all(rad(x) > taxi(x) for x in range(0, 6)))
ok(n + ' e Unterschied Kilometerpreis Taxi − Rad', F('1.5') - F('0.5'), 1); ok(n + ' e Unterschied Grundgebühr Rad − Taxi', F(10) - F(4), 6)
wahr(n + ' e Lösungsweg begründet statt Stichproben', all(x in t['e']['w'] for x in ('Bei 6 km sind beide gleich teuer', 'Jeder weitere Kilometer kostet beim Taxi 1 € mehr', 'genau für Strecken über 6 km günstiger')) and 'x = 10' not in t['e']['w'])
ok(n + ' e Beispiel 10 km', [rad(10), taxi(10)], [15, 19]); ok(n + ' e Beispiel 2 km', [taxi(2), rad(2)], [7, 11])
wahr(n + ' e falsch 1/2 widerlegt durch 2 km', taxi(2) < rad(2))

# ------------------------------------------------------------------ 7-sportfest
n = '7-sportfest'; t = T[n]
def median(L):
    L = sorted(L); m = len(L)
    return L[m // 2] if m % 2 else (L[m // 2 - 1] + L[m // 2]) / 2
za = [D(x) for x in '9.2 9.5 9.8 10.0 10.3 10.5 10.8 11.2 11.6'.split()]; im_text(n, 'a', '9,2; 9,5; 9,8; 10,0; 10,3; 10,5; 10,8; 11,2; 11,6')
ok(n + ' a', t['a']['o']['wert'], median(za)); ok(n + ' b', t['b']['o']['werte'], [median(za[:4]), median(za[5:])])
ok(n + ' b Hälften zählen je 4 Werte', [len(za[:4]), len(za[5:])], [4, 4])
tb = {D('9.8'): 2, D('10.2'): 4, D('10.6'): 3, D('11.2'): 1}; liste = [k for k, v in tb.items() for _ in range(v)]; ok(n + ' c Kinderzahl', len(liste), 10)
ok(n + ' c', t['c']['o']['wert'], sum(liste) / len(liste)); ok(n + ' d', t['d']['o']['wert'], F(sum(v for k, v in tb.items() if k < D('10.5')), 10) * 100)
ok(n + ' e Median 7b', median(liste), '10.2'); a_, r_ = opt(n, 'e'); wahr(n + ' e richtige Option 7b', r_.startswith('Klasse 7b') and median(liste) < median(za))
wahr(n + ' e falsch 1: Bestzeit 7a ist besser (stimmt), sagt aber nichts über die Klasse', min(za) < min(liste) and median(liste) < median(za))
wahr(n + ' Einleitung und e: gemessen am Median', 'gemessen am Median schneller' in DAT[n]['einleitung'] and 'gemessen am Median schneller' in t['e']['f']['text'])
wahr(n + ' d ohne Diagramm, mit Häufigkeiten', 'Säulendiagramm' not in t['d']['f']['text'] + t['d']['w'] + t['d']['h'] and 'grafik' not in t['d']['f'])
im_text(n, 'd', 10, '9,8', '10,2', '10,6', '11,2')
bz = lambda x: (x['thema_schluessel'], x['lernziel'])
wahr(n + ' d Bezug: relative Häufigkeit (Anteil in Prozent aus Häufigkeiten), kein Säulendiagramm', bz(t['d']['bezug']) == ('daten.darstellen', 'relative_haeufigkeit'))
wahr(n + ' Voraussetzungen = genau die in den Teilen geprüften Lernziele', [bz(x) for x in DAT[n]['voraussetzungen']] == [('daten.boxplot', 'median'), ('daten.boxplot', 'quartile'), ('daten.kennwerte', 'mittel_tabelle'), ('daten.darstellen', 'relative_haeufigkeit')]
     and {bz(x) for x in DAT[n]['voraussetzungen']} == {bz(x['bezug']) for x in DAT[n]['teile']})
im_text(n, 'e', '9,8; 9,8; 10,2; 10,2; 10,2; 10,2; 10,6; 10,6; 10,6; 11,2')

# ------------------------------------------------------------------ 7-treffpunkt
n = '7-treffpunkt'; t = T[n]
Ap, Bq, Cq = (F(0), F(0)), (F(8), F(0)), (F(0), F(6))   # Koordinaten der Bänke (rechter Winkel bei A, AB = 8, AC = 6)
dist = lambda p, q: math.sqrt(float((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2))
mAB = ((Ap[0] + Bq[0]) / 2, (Ap[1] + Bq[1]) / 2); ok(n + ' a', t['a']['o']['wert'], dist(Ap, mAB))
wB = math.degrees(math.atan2(dist(Ap, Cq), dist(Ap, Bq))); wC = math.degrees(math.atan2(dist(Ap, Bq), dist(Ap, Cq)))   # tan β = AC/AB, tan γ = AB/AC
wahr(n + ' b Winkel aus Koordinaten: bei B rund 36,87°, bei C rund 53,13°, bei A 90°', abs(wB - 36.8699) < 1e-3 and abs(wC - 53.1301) < 1e-3 and abs(wB + wC - 90) < 1e-9)
ok(n + ' b Rundung der Winkel (53 bei C, 37 bei B)', [round(wC), round(wB)], [53, 37]); ok(n + ' b', t['b']['o']['wert'], 180 - 90 - round(wC)); ok(n + ' b = gerundeter Winkel bei B', t['b']['o']['wert'], round(wB))
wahr(n + ' b Text: bei A 90°, bei C rund 53°, β ganze Grad', 'Bei A sind es 90°, bei C rund 53°' in t['b']['f']['text'] and 'Gib ganze Grad an' in t['b']['f']['text'] and 'γ = 37' not in t['b']['f']['text'] + t['b']['w'])
ok(n + ' c BC = 10 (8-6-Dreieck)', dist(Bq, Cq), 10); ok(n + ' c', t['c']['o']['wert'], dist(Bq, Cq) / 2)
M = ((Bq[0] + Cq[0]) / 2, (Bq[1] + Cq[1]) / 2); ok(n + ' e M = Mitte BC, gleich weit zu A, B, C', [dist(M, Ap), dist(M, Bq), dist(M, Cq)], [5, 5, 5]); ok(n + ' e M-Koordinaten', list(M), [4, 3])
ok(n + ' d', t['d']['o']['wert'], D('2') * D('3.14') * D(5)); im_text(n, 'd', '3,14'); wahr(n + ' d Formel vorgegeben', 'U = 2 · π · r' in t['d']['f']['text'])
wahr(n + ' c Umkehrung des Satzes von Thales', 'Umkehrung des Satzes von Thales' in t['c']['f']['text'])
Mi = (F(2), F(2)); wahr(n + ' e Inkreismittelpunkt (r=2) hat gleichen Abstand zu den Seiten, nicht zu den Ecken', len({round(dist(Mi, p), 6) for p in (Ap, Bq, Cq)}) == 3)
ok(n + ' e falsch 2: Mitte AC ist 3 m von A und C, aber von B', [dist((F(0), F(3)), Ap), dist((F(0), F(3)), Cq)], [3, 3]); wahr(n + ' e falsch 2: Mitte AC ≠ gleichweit zu B', dist((F(0), F(3)), Bq) != 3)

# ------------------------------------------------------------------ Format
for n_, d_ in DAT.items():
    for t_ in d_['teile']:
        wahr(f'{n_} {t_["k"]}: Lösungsweg hat Gegeben/Gesucht/Ansatz/Rechnung/Antwort', all(w in t_['w'] for w in ('Gegeben:', 'Gesucht:', 'Ansatz:', 'Antwort:')) or t_['y'] == 'luecken')

print(f'\nPrüfpunkte: {punkte[0]} (davon Gleichungen in Lösungswegen/Antworten: {gl_gesamt}); nicht auswertbare Textstellen (nur gelesen): {len(ausgelassen)}')
for a in ausgelassen[:40]: print('  nicht auswertbar:', a)
print('\nFEHLER: %d' % len(fehler) if fehler else '\nalles stimmt überein')
sys.exit(1 if fehler else 0)
