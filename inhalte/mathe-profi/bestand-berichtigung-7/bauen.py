#!/usr/bin/env python3
"""Bestands-Berichtigung 7 (Stufe 1): Vorschlag, Nachrechnung, Lese-Abfragen, Blindlösung. Nur LESEND gegenüber den Quelldateien.

Aufruf:  python3 -I inhalte/mathe-profi/bestand-berichtigung-7/bauen.py [--pruefen] [--blind ORDNER]
         -> vorschlag.json, kennnummern_lesen/NN.sql (je ≤ 4 kB, nur SELECT); --pruefen schreibt nichts (Rückgabe 1, wenn nicht auf dem Stand)

Auftrag (Projektleiter, nach EE1 und den Entscheidungen des Nutzers):
  1. Würfelnetze NUR SPERREN: messen.koerper_darstellung/netz #47, #51, #52, #55, #74 (Übung) und #58 (Korrektur); live-ids vom Projektleiter.
  2. Volumen-Verschiebung: R:R14-V087 und R:K6-V185 (messen.koerper_berechnung/quader) neu in messen.volumen (rueckwaerts bzw. quader), alte sperren;
     eigener Block mit Vorratsprüfung beider Etappen.
  3. Formel in den Aufgabentext: T:gleichungen.formeln#155 (ρ = m : V), T:groessen.indirekt#268, #284 (Zahnrad-Regel), #261 (Hebel/Wippe),
     T:gleichungen.formeln#5, #15, #27 (U = R · I) und #23 (ρ = m : V); T:messen.prisma_zylinder#18 (h_D erklären, Tipp verrät Option 2 nicht mehr).
  4. T:funktionen.quadratisch#19 (live 13228): Schablone „□(x + □)² + □“, Soll 1, 4, −1. T:funktionen.ganzrational#64/#66: Hinweis sichtbar -> bleiben.
  5. Live-id 30971 (Einheit 86, sonder.graphentheorie, Repo T:sonder.graphentheorie#163): alte Fassung mit Vornamen sperren, Repo-Fassung einfügen.
     KEIN NAME IM REPO: Erkennung der alten über Kennnummer und md5 des alten Fragetexts (ALT_30971, aus Commit 2434d843^ berechnet, nicht der Text).
  6. Grafik T:messen.kreisberechnung#201 und die elf Geschwister #208, #214–#217, #219–#224 (gleiche Vorlage): Bild zeigt einen ganzen Kreis statt
     des Viertelkreises. Reine Datenberichtigung der Grafik: statt „kreise“ ein Viertelbogen aus 18 Strecken über unbeschriftete Hilfspunkte („_1“ …,
     lernFigur zeichnet Punkte mit „_“ ohne Punkt und Namen). Text, Lösung, Tipp, Weg unverändert.
"""
import copy
import hashlib
import json
import math
import re
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
WURZEL = HIER.parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
import inhalt_pruefen as IP  # noqa: E402
import regelbezug_sql as R  # noqa: E402
import aufgaben_technik as AT  # noqa: E402

STAND = '2026-12-01'
KN_MAX = 4000
TYP_STUFE = {1: ('direkt', 'erkennen'), 2: ('mehrschritt', 'einkleidung', 'umkehr', 'darstellung'),
             3: ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung', 'knobel')}
ALT_30971 = {'md5_fragetext': '16dfbaf9062ce47f98747caae92723e9', 'quelle': 'git show 2434d843^:inhalte/themen/sonder.graphentheorie.json, aufgaben[163].f.text',
             'nur_feld_f_anders': True}
EINHEIT = {'messen.koerper_darstellung': 28, 'messen.koerper_berechnung': 52, 'messen.volumen': 95, 'gleichungen.formeln': None, 'groessen.indirekt': 7,
           'messen.prisma_zylinder': 94, 'funktionen.quadratisch': 19, 'sonder.graphentheorie': 86, 'messen.kreisberechnung': 29}


def lesen(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))


def thema(th):
    return lesen(WURZEL / f'inhalte/themen/{th}.json')['aufgaben']


def md5(t):
    return hashlib.md5(t.encode('utf-8')).hexdigest()


def fb(antwort, beschreibung, **mehr):
    d = {'antwort': antwort, 'fehlbild': None, 'regel_des_fehlbilds': None, 'beschreibung': beschreibung}
    d.update(mehr)
    return d


def fb_optionen(a, texte):
    """Auswahl: je falsche Option ein Fehlbild (Index, Optionstext, Beschreibung)."""
    return [fb(a['a'][i], t, index=i) for i, t in texte.items()]


# --------------------------------------------------------------------------------------------------------------------- 1. nur sperren (Würfelnetze)
SPERREN = [('BB7-S1', 47, 16543), ('BB7-S2', 51, 16650), ('BB7-S3', 52, 25855), ('BB7-S4', 55, 16598), ('BB7-S5', 74, 25873), ('BB7-S6', 58, 16656)]
LIVE_NETZ = {'uebung': (28, 23), 'korrektur_ohne_bb5': (4, 3), 'korrektur_mit_bb5': (3, 2)}   # Projektleiter / BB5-07 (16584)

# --------------------------------------------------------------------------------------------------------------------- 2. Volumen-Verschiebung
VERSCHIEBEN = [
    dict(bb='BB7-V1', kennung_alt='R14-V087', datei='inhalte/mathe-profi/rollend-14/messen.koerper_berechnung.json', l_neu='rueckwaerts',
         text_neu='Ein Quader ist 9 cm lang und 6 cm breit. Sein Volumen ist 270 cm³. Für ein Kantenmodell biegt man aus Draht alle 12 Kanten des Quaders. '
                  'Wie viele Zentimeter Draht braucht man?',
         warum='Höhe aus dem Volumen ist die Regel der Volumen-Etappe „Fehlende Kante und Füllhöhe“ (Höhe = Volumen : Grundfläche); das Kantenmodell '
               '(12 Kanten, je 4 gleich) kommt aus messen.koerper_berechnung/quader (Klasse 5, früher). Stufe 3 (Anwenden) bleibt: Volumen rückwärts plus '
               'Kantensumme; in rueckwaerts gibt es Stufe-3-Übungen. Vorrat uebung wie vorher.'),
    dict(bb='BB7-V2', kennung_alt='K6-V185', datei='inhalte/mathe-profi/rollend-6/messen.koerper_berechnung.json', l_neu='quader',
         warum='V = a · b · c ist die Regel der Volumen-Etappe „Volumen von Quader und Würfel“; die Kanten aus den Netz-Rechtecken ablesen ist eine Brücke '
               '(Stufe 2, darstellung) zu den Netzen. Vorrat uebung wie vorher.'),
]

# --------------------------------------------------------------------------------------------------------------------- 3.–6. Paare
ZAHNRAD = 'Bei Zahnrädern, die ineinandergreifen, ist Zähnezahl mal Umdrehungen für beide Räder gleich.'
PAARE = [
    # 3. Formel in den Aufgabentext
    dict(bb='BB7-01', thema='gleichungen.formeln', idx=155, punkt=3,
         f={'text': 'Ein Metallwürfel mit 2 cm Kantenlänge wiegt 62,4 g. Die Dichte ist Masse geteilt durch Volumen: ρ = m : V. Welche Dichte hat das Metall?'},
         fb=[fb(31.2, 'durch die Kantenlänge statt durch das Volumen geteilt', c='62.4 / 2'), fb(15.6, 'durch die Fläche einer Seite (2 · 2) geteilt', c='62.4 / 4'),
             fb(0.128, 'Volumen durch Masse gerechnet (V : m)', c='8 / 62.4'), fb(499.2, 'Masse mal Volumen gerechnet', c='62.4 * 8')]),
    dict(bb='BB7-02', thema='groessen.indirekt', idx=268, punkt=3,
         f={'text': 'Zahnrad A hat 40 Zähne und dreht sich 30-mal pro Minute. Es greift in Zahnrad B mit 24 Zähnen. ' + ZAHNRAD + ' Wie oft dreht sich B pro Minute?'},
         h='Rechne zuerst aus, wie viele Zähne von A in einer Minute vorbeilaufen.',
         fb=[fb(18, 'wie direkt proportional gerechnet (30 · 24 : 40)', c='30 * 24 / 40'), fb(1200, 'nur die Zähne pro Minute berechnet', c='40 * 30'),
             fb(46, 'Zahlen addiert und abgezogen', c='40 + 30 - 24')]),
    dict(bb='BB7-03', thema='groessen.indirekt', idx=284, punkt=3,
         f={'text': 'Zahnrad A (36 Zähne) treibt Zahnrad B (24 Zähne), B treibt C (12 Zähne). ' + ZAHNRAD + ' A dreht sich 10-mal pro Minute. '
                    'Wie oft dreht sich C pro Minute?'},
         fb=[fb(15, 'nur bis Rad B gerechnet', c='36 * 10 / 24'), fb(360, 'nur die Zähne pro Minute berechnet', c='36 * 10'),
             fb(10, 'gedacht, alle Räder drehen gleich schnell', c='10')]),
    dict(bb='BB7-04', thema='groessen.indirekt', idx=261, punkt=3,
         f={'text': 'Kind A (35 kg) sitzt auf einer Wippe 1,6 m vom Drehpunkt entfernt. Kind B sitzt auf der anderen Seite 1,4 m vom Drehpunkt. Die Wippe ist '
                    'im Gleichgewicht, wenn Gewicht mal Abstand auf beiden Seiten gleich ist. Wie schwer muss B sein?'},
         h='Rechne zuerst Gewicht mal Abstand für Kind A aus.',
         fb=[fb(30.625, 'wie direkt proportional gerechnet (35 · 1,4 : 1,6)', c='35 * 1.4 / 1.6'), fb(56, 'nur Gewicht mal Abstand von A berechnet', c='35 * 1.6'),
             fb(35, 'gleich schwer wie A angenommen', c='35')]),
    dict(bb='BB7-05', thema='gleichungen.formeln', idx=5, punkt=3,
         f={'text': 'An einem Widerstand R = 3 Ω (Ohm) liegt die Spannung U = 9 V (Volt). Es gilt U = R · I, dabei ist I die Stromstärke in A (Ampere). '
                    'Jemand rechnet I = R : U = 0,33 A. Welche Probe zeigt den Fehler?'},
         a=['9 · 0,33 ergibt etwa 3, also passt es', '3 · 0,33 ergibt etwa 1, nicht 9', '9 : 3 = 3 ist größer, also passt es', '0,33 A ist zu klein für eine Stromstärke'],
         fb_opt={0: 'falsche Probe (U · I statt R · I) und falscher Schluss', 2: 'Größenvergleich statt Probe („also passt es“)', 3: 'Bauchgefühl statt Probe'}),
    dict(bb='BB7-06', thema='gleichungen.formeln', idx=15, punkt=3,
         f={'text': 'An einem Widerstand R = 6 Ω (Ohm) liegt die Spannung U = 24 V (Volt). Es gilt U = R · I, dabei ist I die Stromstärke in A (Ampere). '
                    'Jemand rechnet I = R : U = 0,25 A. Welche Probe zeigt den Fehler?'},
         a=['6 · 0,25 ergibt 1,5, nicht 24', '24 : 6 = 4 ist größer, also passt es', '24 · 0,25 ergibt 6, also passt es', '0,25 A ist zu klein für eine Stromstärke'],
         fb_opt={1: 'Größenvergleich statt Probe („also passt es“)', 2: 'falsche Probe (U · I statt R · I) und falscher Schluss', 3: 'Bauchgefühl statt Probe'}),
    dict(bb='BB7-07', thema='gleichungen.formeln', idx=27, punkt=3,
         f={'text': 'An einem Widerstand R = 10 Ω (Ohm) liegt die Spannung U = 200 V (Volt). Es gilt U = R · I, dabei ist I die Stromstärke in A (Ampere). '
                    'Jemand rechnet I = R : U = 0,05 A. Welche Probe zeigt den Fehler?'},
         a=['200 · 0,05 ergibt 10, also passt es', '200 : 10 = 20 ist größer, also passt es', '0,05 A ist zu klein für eine Stromstärke', 'R · I = 10 · 0,05 = 0,5, nicht 200'],
         fb_opt={0: 'falsche Probe (U · I statt R · I) und falscher Schluss', 1: 'Größenvergleich statt Probe („also passt es“)', 2: 'Bauchgefühl statt Probe'}),
    dict(bb='BB7-08', thema='gleichungen.formeln', idx=23, punkt=3,
         f={'text': 'Ein Stoff hat die Dichte ρ = 2,5 g/cm³, ein Stück davon wiegt m = 10 g. Es gilt ρ = m : V, dabei ist V das Volumen in cm³. '
                    'Jemand rechnet V = ρ : m = 0,25 cm³. Welche Probe zeigt den Fehler?'},
         a=['0,25 ist kleiner als 1', '2,5 · 0,25 = 0,625, nicht 10', '2,5 · 10 = 25, also passt es', '10 : 2,5 = 4, also passt es'],
         fb_opt={0: 'Bauchgefühl statt Probe', 2: 'falsche Probe (ρ · m statt ρ · V) und falscher Schluss', 3: 'Größenvergleich statt Probe („also passt es“)'}),
    dict(bb='BB7-09', thema='messen.prisma_zylinder', idx=18, punkt=3,
         f={'text': 'Ein gerades Prisma hat als Grundfläche ein Dreieck mit der Grundseite g und der Höhe h_D (D wie Dreieck). Die Körperhöhe des Prismas '
                    'ist h. Welche Formel gilt für das Volumen?'},
         h='Das Volumen eines Prismas ist Grundfläche mal Körperhöhe.',
         fb_opt={0: 'Grundseite statt Grundfläche genommen', 2: 'beim Dreieck das „: 2“ vergessen', 3: 'Längen addiert statt multipliziert'}),
    # 4. Scheitelform
    dict(bb='BB7-10', thema='funktionen.quadratisch', idx=19, punkt=4, live=13228,
         f={'text': 'Normalparabel, Scheitel S(−4 | −1), nach oben geöffnet. Gib die Gleichung in Scheitelform an.', 'schablone': '(x + □)² + □',
            'hinweis': 'Achte auf die Vorzeichen in der Schablone.'},
         o={'werte': [4, -1]}, c=['4', '-1'],
         w='Normalparabel mit Scheitel S(−4 | −1): y = (x + 4)² − 1, denn x + 4 = x − (−4). In die Kästchen: 4 und −1.',
         fb=[fb(-4, 'die x-Koordinate des Scheitels ohne Vorzeichenwechsel eingesetzt', luecke=1), fb(1, 'das Vorzeichen der y-Koordinate vertauscht', luecke=2)]),
    # 5. Vornamen-Altfassung live 30971
    dict(bb='BB7-11', thema='sonder.graphentheorie', idx=163, punkt=5, live=30971, alt_hash=ALT_30971,
         fb_opt={0: 'Eulerweg und Eulerkreis verwechselt', 1: 'Regel für den Eulerkreis nicht beachtet', 3: 'erfundene Bedingung'}),
]
KREIS = [201, 208, 214, 215, 216, 217, 219, 220, 221, 222, 223, 224]
N_BOGEN = 18


def viertelbogen(grafik, r):
    """Grafik ohne „kreise“, mit Viertelbogen von A (r|0) nach B (0|r) aus N_BOGEN Strecken über Hilfspunkte _1 … _17."""
    g = copy.deepcopy(grafik)
    assert g['kreise'] == [{'m': 'M', 'r': r}] and g['punkte'] == {'M': [0, 0], 'A': [r, 0], 'B': [0, r]}, g
    del g['kreise']
    namen = ['A'] + [f'_{i}' for i in range(1, N_BOGEN)] + ['B']
    for i in range(1, N_BOGEN):
        w = math.pi / 2 * i / N_BOGEN
        g['punkte'][f'_{i}'] = [round(r * math.cos(w), 3), round(r * math.sin(w), 3)]
    g['linien'] = g['linien'] + [[namen[i], namen[i + 1]] for i in range(N_BOGEN)]
    return g


def kreis_paare():
    a = thema('messen.kreisberechnung')
    out = []
    for n, i in enumerate(KREIS, 12):
        x = a[i]
        r = x['f']['grafik']['kreise'][0]['r']
        assert x['f']['text'].startswith(f'Ein Viertelkreis hat r = {r} cm.'), i
        soll = x['o']['wert']
        werte = [(round(math.pi * r * r / 4, 1), 'nur den Viertelkreis berechnet', f'R(PI * {r} ** 2 / 4)'),
                 (r * r / 2, 'nur das Dreieck berechnet', f'{r} * {r} / 2'),
                 (round(math.pi * r * r - r * r / 2, 1), 'den ganzen Kreis statt des Viertelkreises genommen (wie im alten Bild)', f'R(PI * {r} ** 2 - {r} ** 2 / 2)')]
        out.append(dict(bb=f'BB7-{n:02d}', thema='messen.kreisberechnung', idx=i, punkt=6, f={**x['f'], 'grafik': viertelbogen(x['f']['grafik'], r)},
                        fb=[fb(w, t, c_pi=c) for w, t, c in werte]))
    return out


def neu_aufgabe(p):
    """Neue Fassung: Vorgänger mit den geänderten Feldern."""
    alt = thema(p['thema'])[p['idx']]
    a = copy.deepcopy(alt)
    if 'satz' in p:
        vor, satz = p['satz']
        assert alt['f']['text'].startswith(vor + ' '), p['bb']
        a['f'] = {**alt['f'], 'text': f"{vor} {satz} {alt['f']['text'][len(vor) + 1:]}"}
    if p.get('f'): a['f'] = p['f']
    for k in ('h', 'o', 'c', 'w', 'a'):
        if k in p: a[k] = p[k]
    if p['bb'] == 'BB7-11':
        a = copy.deepcopy(alt)       # die Repo-Fassung (ohne Namen) IST die neue
    if 'fb_opt' in p: p['fb'] = fb_optionen(a, p['fb_opt'])
    return alt, a


def verschieben_daten():
    out = []
    for v in VERSCHIEBEN:
        e = next(x for x in lesen(WURZEL / v['datei'])['aufgaben'] if x.get('kennung') == v['kennung_alt'])
        a = copy.deepcopy(e['aufgabe'])
        a['l'] = a['t'] = v['l_neu']
        if v.get('text_neu'): a['f'] = {**a['f'], 'text': v['text_neu']}
        out.append({**v, 'eintrag': e, 'alt': e['aufgabe'], 'neu': a})
    return out


def ev_pi(c, pi):
    return eval(c, {'__builtins__': {}}, {'PI': pi, 'R': lambda x, n=1: round(x + 0.0, n)})


def pruefen():
    fehler = []
    F = fehler.append
    bestand = {}
    for p in (WURZEL / 'inhalte').rglob('*.json'):
        if HIER in p.parents: continue
        bestand[p] = p.read_text(encoding='utf-8')
    alles = '\n'.join(bestand.values())
    # 1. Würfelnetze
    a = thema('messen.koerper_darstellung')
    for k, i, live in SPERREN:
        x = a[i]
        if x['l'] != 'netz' or x['p'] != ('korrektur' if i == 58 else 'uebung'): F(f'{k}: #{i} ist nicht netz/{x["p"]}')
        if 'Würfel' not in x['f']['text'] and 'würfel' not in x['f']['text']: F(f'{k}: #{i} ist keine Würfelnetz-Aufgabe')
    # 2. Verschieben
    for v in verschieben_daten():
        n = v['neu']
        if v['l_neu'] not in [e['lernziel'] for e in lesen(WURZEL / 'inhalte/themen/messen.volumen.json')['inhalt']['etappen']]: F(f'{v["bb"]}: Etappe fehlt')
        if abs(IP.rechne(n['c']) - IP.rechne(str(n['o']['wert']))) > 1e-9: F(f'{v["bb"]}: Nachrechnung')
        IP.pruefe_antwort(v['bb'], n, F, lambda m: None)
        fbs, weg = R.fehlbilder(v['eintrag'], n)
        if weg or len(fbs) != len(v['eintrag']['fehlbilder']): F(f'{v["bb"]}: Fehlbilder {dict(weg)}')
    # 3.–6.
    for p in PAARE + kreis_paare():
        alt, n = neu_aufgabe(p)
        k = p['bb']
        if n == alt and k != 'BB7-11': F(f'{k}: keine Änderung')
        if (n['l'], n.get('t'), n['p'], n['s'], n['y'], n.get('g')) != (alt['l'], alt.get('t'), alt['p'], alt['s'], alt['y'], alt.get('g')): F(f'{k}: Rahmen geändert')
        if n.get('g') and n['g'] not in TYP_STUFE[n['s']]: F(f'{k}: Typ {n["g"]} passt nicht zu Stufe {n["s"]}')
        if n['p'] in ('test', 'korrektur', 'sicherung') and n.get('h') != alt.get('h'): F(f'{k}: neuer Tipp in {n["p"]}')
        IP.pruefe_antwort(k, n, F, lambda m: None)
        if n['f'].get('schablone') and AT.ist_term_vorlage(n['f']['schablone']): F(f'{k}: Schablone wäre ein freies Termfeld')
        if n['y'] == 'zahl' and 'c' in n:
            T = n['o'].get('toleranz') or 0
            if abs(IP.rechne(n['c']) - IP.rechne(str(n['o']['wert']))) > max(T, 1e-9) + 1e-9: F(f'{k}: Nachrechnung {n["c"]}')
        fbs, weg = R.fehlbilder({'fehlbilder': p['fb']}, n)
        if weg or len(fbs) != len(p['fb']): F(f'{k}: Fehlbilder {dict(weg)}')
        for x in p['fb']:
            if n['y'] == 'zahl':
                T = n['o'].get('toleranz') or 0
                if abs(x['antwort'] - n['o']['wert']) <= T + 1e-9: F(f'{k}: Fehlbild {x["antwort"]} in der Toleranz')
                if 'c' in x and abs(IP.rechne(x['c']) - IP.rechne(str(x['antwort']))) > 0.051: F(f'{k}: Fehlbild-Rechnung {x["c"]}')
                if 'c_pi' in x and abs(ev_pi(x['c_pi'], math.pi) - x['antwort']) > 0.051: F(f'{k}: Fehlbild-Rechnung {x["c_pi"]}')
        if k == 'BB7-11':
            if md5(n['f']['text']) == ALT_30971['md5_fragetext']: F('BB7-11: Repo-Fassung gleich der alten')
            continue
        if p['punkt'] == 6:
            g = n['f']['grafik']; r = alt['f']['grafik']['kreise'][0]['r']
            for nm, (x_, y_) in g['punkte'].items():
                if nm.startswith('_') and abs(math.hypot(x_, y_) - r) > 0.01: F(f'{k}: Bogenpunkt {nm} nicht auf dem Kreis')
            if 'kreise' in g or len([l for l in g['linien'] if any(str(x).startswith('_') for x in l[:2])]) != N_BOGEN: F(f'{k}: Bogen unvollständig')
            if {kk: vv for kk, vv in n['f'].items() if kk != 'grafik'} != {kk: vv for kk, vv in alt['f'].items() if kk != 'grafik'}: F(f'{k}: mehr als die Grafik geändert')
            if any(n.get(kk) != alt.get(kk) for kk in ('o', 'h', 'w', 'c', 'a')): F(f'{k}: mehr als die Grafik geändert')
            continue
        if json.dumps(n['f'], ensure_ascii=False) in alles: F(f'{k}: neue Frage steht schon im Bestand')
        if p['punkt'] != 4 and n['f']['text'] in alles: F(f'{k}: neuer Text steht schon im Bestand')
        if alles.count(json.dumps(alt['f']['text'], ensure_ascii=False)) < 1: F(f'{k}: alter Text nicht im Bestand')
    return fehler


def q(s):
    return 'null' if s is None else "'" + str(s).replace("'", "''") + "'"


def zeile(bb, e, pool, l, y, mt, aa, o, h, w, kn=None):
    lo = str(o['index']) if 'index' in o else (json.dumps(o['wert']) if 'wert' in o else None)
    ma = md5(json.dumps(aa, ensure_ascii=False)) if aa is not None else None
    return (f"('{bb}', {kn if kn else 'null'}::bigint, {e if e is not None else 'null'}::bigint, {q(pool)}, {q(l)}, {q(y)}, '{mt}', {q(ma)}, {q(lo)}, "
            f"'{md5(h or '')}', '{md5(w or '')}')")


def abfrage_alt(nr, gesamt, zeilen):
    return f"""-- Bestands-Berichtigung 7: Vorgänger lesen, Abfrage {nr} von {gesamt} (nur SELECT). Je Vorgänger eine Zeile: treffer (erwartet 1), kennnummer,
-- kn_gleich (= vom Projektleiter genannte id, sonst null), einheit, freigegeben (true), tipp_gleich/weg_gleich (md5, true), fehlbilder (Zahl), vorrat,
-- in_aufgabe_vtest (false), platz. Suche über Einheit (null = alle), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten), Lösung.
-- BB7-11 (live 30971): md5 des ALTEN Fragetexts (die Altfassung steht nicht im Repo).
with p(bb, kn, e, pool, l, y, mt, ma, lo, mh, mw) as (values
{',\n'.join(zeilen)}
), t as (
  select p.bb, x.id, x.einheit_id, x.freigegeben, x.reihenfolge, md5(coalesce(x.tipp, '')) = p.mh as tipp_gleich, md5(coalesce(x.loesungsweg, '')) = p.mw as weg_gleich,
         (select count(*) from schule.aufgabe_fehlbild f where f.aufgabe_id = x.id) as fbs,
         exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = x.id or k.ersetzt_test = x.id) as in_vtest
    from p join schule.aufgabe x on (p.e is null or x.einheit_id = p.e) and x.pool = p.pool and x.variante_gruppe = p.l and x.antworttyp = p.y
     and md5(x.frage->>'text') = p.mt and (case when p.ma is null then x.antworten is null else md5(x.antworten::text) = p.ma end)
     and (p.lo is null or coalesce(x.loesung->>'index', x.loesung->>'wert', x.loesung->>'werte') = p.lo)
)
select p.bb, count(t.id) as treffer, min(t.id) as kennnummer, case when p.kn is null then null else min(t.id) = p.kn end as kn_gleich,
       min(t.einheit_id) as einheit, bool_and(t.freigegeben) as freigegeben, bool_and(t.tipp_gleich) as tipp_gleich, bool_and(t.weg_gleich) as weg_gleich,
       max(t.fbs) as fehlbilder, min(p.pool) as vorrat, bool_or(t.in_vtest) as in_aufgabe_vtest, min(t.reihenfolge) as platz
  from p left join t on t.bb = p.bb group by p.bb, p.kn order by p.bb collate "C";
"""


def vorrat_abfrage():
    return """-- Bestands-Berichtigung 7: Vorrat und Plätze lesen (nur SELECT). Teil 1: freigegebene Aufgaben und Lernkarten-Regeln je betroffener Etappe/Vorrat
-- (Würfelnetze 28/netz; Verschiebung 52/quader und 95/quader, 95/rueckwaerts; Kreis 29/zusammengesetzt). Teil 2: je betroffener Einheit Status,
-- höchster Platz unter 90 000 und belegte Plätze ab 90 000 (Anzahl, höchster) – für die Platzvergabe; Einheit von gleichungen.formeln.
select 'vorrat' as art, e.e::text as einheit, e.l as lernkarte, pl.pool,
       (select count(*) from schule.aufgabe x where x.einheit_id = e.e and x.variante_gruppe = e.l and x.pool = pl.pool and x.freigegeben)::text as frei,
       (select count(*) from schule.aufgabe x where x.einheit_id = e.e and x.variante_gruppe = e.l and x.pool = pl.pool and x.freigegeben and x.stufe = 3)::text as frei_s3,
       concat_ws(';', schule.karte_ziel(e.e, e.l)::text, schule.karte_typen_noetig(e.e, e.l)::text, schule.karte_schwer_noetig(e.e, e.l)::text,
                 schule.karte_anwenden_noetig(e.e, e.l)::text) as karte
  from (values (28::bigint, 'netz'), (52, 'quader'), (95, 'quader'), (95, 'rueckwaerts'), (29, 'zusammengesetzt')) e(e, l),
       (values ('uebung'), ('korrektur'), ('sicherung'), ('test'), ('bonus')) pl(pool)
union all
select 'einheit', x.id::text, th.schluessel, x.status,
       (select max(a.reihenfolge) from schule.aufgabe a where a.einheit_id = x.id and a.reihenfolge < 90000)::text,
       (select count(*) from schule.aufgabe a where a.einheit_id = x.id and a.reihenfolge >= 90000)::text,
       (select max(a.reihenfolge) from schule.aufgabe a where a.einheit_id = x.id)::text
  from schule.einheit x join schule.thema th on th.id = x.thema_id
 where x.id in (7, 19, 28, 29, 52, 86, 94, 95) or (th.schluessel = 'gleichungen.formeln' and x.status <> 'ersetzt')
 order by 1, 2, 3, 4;
"""


def abfragen():
    zs = []
    a = thema('messen.koerper_darstellung')
    for k, i, live in SPERREN:
        x = a[i]; zs.append(zeile(k, 28, x['p'], x['l'], x['y'], md5(x['f']['text']), x.get('a'), x['o'], x.get('h'), x.get('w'), live))
    for v in verschieben_daten():
        x = v['alt']; zs.append(zeile(v['bb'], 52, x['p'], x['l'], x['y'], md5(x['f']['text']), x.get('a'), x['o'], x.get('h'), x.get('w')))
    for p in PAARE + kreis_paare():
        alt, _ = neu_aufgabe(p)
        mt = p['alt_hash']['md5_fragetext'] if p.get('alt_hash') else md5(alt['f']['text'])
        zs.append(zeile(p['bb'], EINHEIT[p['thema']], alt['p'], alt['l'], alt['y'], mt, alt.get('a'), alt['o'], alt.get('h'), alt.get('w'), p.get('live')))
    zs.sort()
    stuecke, cur = [], []
    for z in zs:
        if cur and len(abfrage_alt(1, 9, cur + [z]).encode('utf-8')) > KN_MAX:
            stuecke.append(cur); cur = []
        cur.append(z)
    stuecke.append(cur)
    n = len(stuecke) + 1
    out = [(f'{i:02d}.sql', abfrage_alt(i, n, s)) for i, s in enumerate(stuecke, 1)] + [(f'{n:02d}.sql', vorrat_abfrage())]
    for name, t in out:
        assert len(t.encode('utf-8')) <= KN_MAX, (name, len(t.encode('utf-8')))
        rumpf = re.sub(r"'[^']*'", "''", t.split('\n', 4)[-1])
        assert not re.search(r'\b(insert|update|delete|drop|truncate|alter|create|grant|do|set_config)\b', rumpf, re.I) and rumpf.count(';') == 1, name
    return out


def vorschlag():
    a = thema('messen.koerper_darstellung')
    sp = [{'kennung': k, 'art': 'nur_sperren', 'punkt': 1, 'thema': 'messen.koerper_darstellung', 'lernkarte': 'netz', 'pool': a[i]['p'],
           'grund': 'Würfelnetz-Aufgabe: die Etappe „Netze von Prismen“ lehrt Würfelnetz-Regeln nicht (Entscheidung des Nutzers: nur sperren)',
           'ersetzt': {'datei': 'inhalte/themen/messen.koerper_darstellung.json', 'index_in_datei': i, 'alte_frage_json': a[i]['f'], 'alte_loesung': a[i]['o'],
                       'soll_alt': {'tipp': a[i].get('h'), 'loesungsweg': a[i].get('w')},
                       'live': {'id': live, 'einheit_id': 28, 'stufe': a[i]['s'], 'pool': a[i]['p'], 'antworttyp': a[i]['y'], 'teilfaehigkeit': a[i]['t']}},
           'vorrat': {'vorrat': a[i]['p'], 'live_vorher_nachher': LIVE_NETZ['korrektur_ohne_bb5'] if a[i]['p'] == 'korrektur' else LIVE_NETZ['uebung'],
                      'mit_bb5_eingespielt': LIVE_NETZ['korrektur_mit_bb5'] if a[i]['p'] == 'korrektur' else None,
                      'mindest': 2 if a[i]['p'] == 'korrektur' else 6}} for k, i, live in SPERREN]
    vv = [{'kennung': v['bb'], 'art': 'verschieben', 'punkt': 2, 'thema_alt': 'messen.koerper_berechnung', 'lernkarte_alt': 'quader', 'einheit_alt': 52,
           'thema_neu': 'messen.volumen', 'lernkarte_neu': v['l_neu'], 'einheit_neu': 95, 'pool': 'uebung', 'stufe': v['neu']['s'], 'warum': v['warum'],
           'ersetzt': {'kennung': v['kennung_alt'], 'datei': v['datei'], 'alte_frage_json': v['alt']['f']}, 'regel': v['eintrag'].get('regel'),
           'form': v['eintrag'].get('form'), 'zaehlt': v['eintrag'].get('zaehlt'), 'fehlbilder': v['eintrag']['fehlbilder'], 'aufgabe': v['neu']}
          for v in verschieben_daten()]
    pp = []
    for p in PAARE + kreis_paare():
        alt, n = neu_aufgabe(p)
        pp.append({'kennung': p['bb'], 'art': 'berichtigt', 'punkt': p['punkt'], 'thema': p['thema'], 'lernkarte': alt['l'], 'pool_alt': alt['p'], 'pool_neu': n['p'],
                   'stufe': n['s'], 'antwortform': n['y'], 'geaendert': sorted(k for k in set(alt) | set(n) if alt.get(k) != n.get(k)) or ['(nur live: Altfassung)'],
                   'ersetzt': {'kennung': None, 'datei': f'inhalte/themen/{p["thema"]}.json', 'index_in_datei': p['idx'], 'einheit_id': EINHEIT[p['thema']],
                               'alter_fragetext': None if p.get('alt_hash') else alt['f']['text'], 'alte_frage_json': None if p.get('alt_hash') else alt['f'],
                               'alt_hash': p.get('alt_hash'), 'alte_antworten': alt.get('a'), 'alte_loesung': alt['o'],
                               'soll_alt': {'tipp': alt.get('h'), 'loesungsweg': alt.get('w')},
                               'live': {'id': p.get('live'), 'stufe': alt['s'], 'pool': alt['p'], 'antworttyp': alt['y'], 'teilfaehigkeit': alt.get('t')}},
                   'fehlbilder': p['fb'], 'aufgabe': n})
    return {'stand': STAND, 'paket': 'bestand-berichtigung-7', 'hinweis': 'Stufe 1 – VORSCHLAG, nichts eingespielt. Kennnummern: Lese-Abfragen kennnummern_lesen/.',
            'nicht_geaendert': {'T:funktionen.ganzrational#64': 'Hinweis „(auch negativ)“ ist sichtbar (Lückenfelder zeigen f.hinweis) – bleibt',
                                'T:funktionen.ganzrational#66': 'Hinweis „Nullstellen aufsteigend“ ist sichtbar; die Kästchen fragen die Nullstellen – bleibt',
                                'T:messen.kreisberechnung#233': 'vier ganze Kreise statt vier Viertelkreise (Ecken des Quadrats): nicht dieselbe Vorlage, nur gemeldet'},
            'nur_sperren': sp, 'verschieben': vv, 'aufgaben': pp}


def blind(vs, ordner):
    ordner = Path(ordner); ordner.mkdir(parents=True, exist_ok=True)
    auf, soll, erk = [], {}, {}
    eintraege = [(v['kennung'], v['thema'], v['lernkarte'], v['aufgabe']) for v in vs['aufgaben'] if v['punkt'] in (3, 4)]
    eintraege += [(v['kennung'], v['thema_neu'], v['lernkarte_neu'], v['aufgabe']) for v in vs['verschieben']]
    nur = sys.argv[sys.argv.index('--nur') + 1].split(',') if '--nur' in sys.argv else None
    for k, th, l, a in eintraege:
        if nur and k not in nur: continue
        d = lesen(WURZEL / f'inhalte/themen/{th}.json')
        auf.append({'kennung': k, 'thema': th, 'klasse': d.get('klasse'), 'etappe': l, 'vorrat': a['p'], 'stufe': a['s'], 'antwortform': a['y'],
                    'fragetext': a['f']['text'], 'schablone': a['f'].get('schablone'), 'hinweis': a['f'].get('hinweis'), 'optionen': a.get('a'), 'tipp': a.get('h')})
        soll[k] = {'loesung': a['o'], 'weg': a.get('w')}
        erk.setdefault(th, {'etappen': [{kk: e.get(kk) for kk in ('lernziel', 'titel', 'regel', 'woerter')} for e in d['inhalt']['etappen']]})
    hinweis = ('Blindlösung BB7 (ohne Lösung): (1) lösen, (2) mit der Karte der Etappe und früheren Etappen/Themen lösbar? Steht jede Formel, die nicht auf '
               'der Karte steht, im Text? (3) zweite Lesart, unbekannte Wörter, verrät der Tipp eine Option? (4) BB7-V1/-V2: passt die Aufgabe in die neue '
               'Etappe (messen.volumen)? (5) BB7-10: Schablone mit Kästchen – was trägst du ein?')
    (ordner / 'blind.json').write_text(json.dumps({'hinweis': hinweis, 'aufgaben': auf, 'erklaerungen': erk}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    (ordner / 'soll.json').write_text(json.dumps({'hinweis': 'NICHT an den Leser geben.', 'soll': soll}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'{len(auf)} Aufgaben -> {ordner}/blind.json, soll.json')


def main():
    fehler = pruefen()
    if fehler:
        print('\n'.join(fehler)); sys.exit(1)
    vs = vorschlag()
    dateien = [(HIER / 'vorschlag.json', json.dumps(vs, ensure_ascii=False, indent=1) + '\n')] + [(HIER / 'kennnummern_lesen' / n, t) for n, t in abfragen()]
    if '--pruefen' in sys.argv:
        alt = [p.name for p, t in dateien if not p.exists() or p.read_text(encoding='utf-8') != t]
        if alt: print('nicht auf dem Stand:', ', '.join(alt)); sys.exit(1)
    else:
        for p, t in dateien:
            p.parent.mkdir(exist_ok=True); p.write_text(t, encoding='utf-8')
    if '--blind' in sys.argv: blind(vs, sys.argv[sys.argv.index('--blind') + 1])
    for p, t in dateien: print(f'{p.relative_to(WURZEL)}  {len(t.encode("utf-8"))} B  md5 {md5(t)}')
    print(f'BB7: {len(vs["nur_sperren"])} nur sperren, {len(vs["verschieben"])} verschieben, {len(vs["aufgaben"])} Paare geprüft: OK')


if __name__ == '__main__':
    main()
