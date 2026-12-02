#!/usr/bin/env python3
"""Gegenrechnung Bestands-Berichtigung 8: rechnet jede Gleichungskette aus Zahlen („a op b = c“, auch Ketten a = b = c, mit %, Einheiten, ·, :, −)
in der RICHTIGEN Option, im Lösungsweg und in jeder Fehlbild-Beschreibung nach (eigener Leser für Zahlen mit Tausender-Leerzeichen, Komma, Hochzahl,
Einheit und %, exakt mit Brüchen über tools/vorrat_pruefen.rechne).
Falsche Optionen enthalten absichtlich falsche Rechnungen (das Fehlbild beschreibt sie) und werden nicht nachgerechnet; ihre Zahlen stehen in der
Fehlbild-Beschreibung richtig gerechnet und in inhalt.py, Feld c.
Aufruf: python3 -I inhalte/mathe-profi/bestand-berichtigung-8/gegenrechnung.py   (Rückgabe 0 = 0 Abweichungen)
"""
import json
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
import vorrat_pruefen as VP  # noqa: E402  (nur der exakte Rechner rechne)

HOCH = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹', '0123456789')
EINHEIT = r'(?:\s?(?:cm²|cm³|dm²|m²|m³|cm|dm|mm|km|kg|FE|ml|€|°)|\s(?:h|m|g|s))'      # einbuchstabige Einheiten nur mit Abstand (2m ist ein Term)
TOKEN = re.compile(r'\s*(?:(?P<zahl>\d{1,3}(?: \d{3})+(?:,\d+)?|\d+(?:,\d+)?)(?P<hoch>[⁰¹²³⁴⁵⁶⁷⁸⁹]*)(?:' + EINHEIT + r'(?![A-Za-zÄÖÜäöüß]))?(?P<proz>\s?%)?'
                   r'|(?P<op>[+\-−·×:/=()])|(?P<wort>[A-Za-zÄÖÜäöüßα-ω√∑^]+)|(?P<sonst>\S))')
# Absichtlich wahre Aussagen, die wie falsche Rechnungen aussehen (Widerspruch beim Eliminieren)
AUSNAHMEN = {'0 = 2', '0 = 6 - 4 = 2'}
FUNKTIONEN = {'sin', 'cos', 'tan', 'von'}


def tokens(s):
    out, i = [], 0
    while i < len(s):
        m = TOKEN.match(s, i)
        if not m or m.end() == i: break
        leer = m.group(0)[:1].isspace() or i == 0
        if m.group('zahl'):
            z = m.group('zahl').replace(' ', '').replace(',', '.')
            if m.group('hoch'): z = f'({z}**{m.group("hoch").translate(HOCH)})'
            if m.group('proz'): z = f'({z}/100)'
            out.append(('z', z, leer))
        elif m.group('op') == ':' and not leer and s[m.end():m.end() + 1].isspace(): out.append(('s', ':', leer))   # „Probe:“, „100: …“ = Doppelpunkt als Satzzeichen
        elif m.group('op'): out.append(('o', {'−': '-', '·': '*', '×': '*', ':': '/'}.get(m.group('op'), m.group('op')), leer))
        elif m.group('wort'): out.append(('w', m.group('wort'), leer))
        else: out.append(('s', m.group('sonst'), leer))
        i = m.end()
    return out


def ketten(s):
    """Gleichungsketten aus reinen Zahlen. Nicht ausgewertet: Läufe, vor denen ein Wort ohne Abstand, eine Variable (ein Buchstabe),
    sin/cos/tan/„von“ oder ein ^ steht, die mit einem Rechenzeichen beginnen oder an die ein Buchstabe ohne Abstand anschließt (3x, 4a)."""
    t = tokens(s)
    out, i = [], 0
    while i < len(t):
        if t[i][0] in 'zo' and t[i][1] != '=':
            j = i
            while j < len(t) and t[j][0] in 'zo': j += 1
            lauf = t[i:j]
            vor = t[i - 1] if i else None
            while lauf and lauf[0][0] == 'o' and lauf[0][1] not in '(-': lauf = lauf[1:]     # Rechenzeichen am Anfang (nach Variable) gehört nicht dazu
            nach = t[j] if j < len(t) else None
            ok = bool(lauf) and (lauf[0][0] == 'z' or lauf[0][1] in '(-') and len(lauf) > 1 and len(lauf) == j - i
            if ok and vor and (vor[0] == 'w' and (not lauf[0][2] or len(vor[1]) == 1 or vor[1] in FUNKTIONEN or vor[1].endswith('^'))): ok = False
            if vor and (vor[1] in (')', '^') or vor[1] in '⁰¹²³⁴⁵⁶⁷⁸⁹'): ok = False      # nach (−5)² oder x⁶ beginnt kein eigener Ausdruck
            if nach and nach[0] == 'w' and not nach[2]: ok = False
            if ok and any(x[1] == '=' for x in lauf):
                # Läufe an Satzzeichen-Doppelpunkten („Probe: 42 : 6“) sind schon getrennt; ein Komma zwischen Zahlen trennt Aufzählungen
                text = ' '.join(x[1] for x in lauf)
                seiten = [x.strip() for x in text.split('=')]
                while seiten and seiten[-1].endswith(('-', '+', '*', '/')): seiten[-1] = seiten[-1][:-1].strip()
                if all(seiten):
                    try:
                        w = [VP.rechne(x) for x in seiten]
                        lesbar = re.sub(r'\s+', ' ', ' = '.join(seiten))
                        out.append((lesbar, len(set(w)) == 1 or lesbar in AUSNAHMEN))
                    except Exception:  # noqa: BLE001
                        pass
            i = j
        else:
            i += 1
    return out


def pruefen(vs):
    fehl = []
    for v in vs['aufgaben']:
        a = v['aufgabe']
        texte = [('richtige Option', a['a'][a['o']['index']]), ('Lösungsweg', a['w'])] + [(f'Fehlbild {f["index"]}', f['beschreibung']) for f in v['fehlbilder']]
        for wo, t in texte:
            for kette, ok in ketten(t):
                if not ok: fehl.append(f'{v["kennung"]} {wo}: {kette}')
    return fehl


def zaehlen(vs):
    n = 0
    for v in vs['aufgaben']:
        a = v['aufgabe']
        for t in [a['a'][a['o']['index']], a['w']] + [f['beschreibung'] for f in v['fehlbilder']]:
            n += len(ketten(t))
    return n + sum(len(v['nachrechnung']) for v in vs['aufgaben'])


if __name__ == '__main__':
    vs = json.loads((Path(__file__).resolve().parent / 'vorschlag.json').read_text(encoding='utf-8'))
    f = pruefen(vs)
    print('\n'.join(f))
    print(f'Gegenrechnung: {zaehlen(vs)} Rechnungen (Ketten im Text und Feld c), {len(f)} Abweichungen')
    sys.exit(1 if f else 0)
