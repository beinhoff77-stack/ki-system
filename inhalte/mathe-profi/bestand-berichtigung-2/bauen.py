#!/usr/bin/env python3
"""Bestands-Berichtigung 2: baut vorschlag.json für fünf berichtigte Aufgaben (nur LESEND; keine Quelldatei wird geändert).

Aufruf:  python3 -I inhalte/mathe-profi/bestand-berichtigung-2/bauen.py            -> schreibt vorschlag.json, prüft alles, meldet OK
         python3 -I inhalte/mathe-profi/bestand-berichtigung-2/bauen.py --pruefen  -> prüft nur (vorschlag.json muss dem Neuaufbau gleichen)

Quellen der neuen Texte (vom mathe-profi vorgeschlagen, hier nur übernommen und geprüft):
  BB2-1..3  inhalte/mathe-profi/berichtigung-einkleidung/berichtigung.json (terme.bruchterme / multiplizieren: Zug, Drucker, Becken)
  BB2-4     inhalte/mathe-profi/berichtigung-einkleidung/darstellung.json   (zahlen.rechengesetze / schriftlich, S3-V013 „Malgitter“, ohne Grafik)
  BB2-5     inhalte/mathe-profi/pruefung-aufgabentexte-welle1.md, Abschnitt 5 (geometrie.winkel / um_punkt, R5-V123 „Kreisdiagramm“ -> Torte/Stücke)
Alte Aufgaben: BB2-1..3 aus inhalte/themen/terme.bruchterme.json (Index 273/275/278), BB2-4 aus rollend-11, BB2-5 aus rollend-12.
Geprüft wird: Nachrechnung mit Brüchen (Lösung = alter Wert), tools/inhalt_pruefen.pruefe_antwort, Fehlbilder ≠ Lösung und paarweise verschieden,
Typ g passt zur Stufe, alter Text genau einmal im Bestand, neuer Text nirgends, R1/R2 (inhalte/mathe-profi/pruefen-aufgabentexte.py) auf den neuen Texten,
keine verbotenen Wörter („Malgitter“, „Kreisdiagramm“, „Sektor“, „Spalte“) in Text, Tabelle, Hinweis, Lösungsweg, Fehlbild-Texten.
"""
import copy
import importlib.util
import json
import sys
from fractions import Fraction
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent.parent
HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(WURZEL / 'tools'))
import inhalt_pruefen as IP  # noqa: E402

STAND = '2026-11-29'
TYP_STUFE = {1: ('direkt', 'erkennen'), 2: ('mehrschritt', 'einkleidung', 'umkehr', 'darstellung'),
             3: ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung')}
EK = WURZEL / 'inhalte/mathe-profi/berichtigung-einkleidung'
# Kennnummern und Werte, die der Projektleiter an der echten Datenbank gelesen hat (zusätzliche Gegenprobe im Paket; BB2-5: unbekannt, ob live)
LIVE = {'BB2-1': {'id': 36862, 'einheit_id': 34, 'stufe': 2, 'pool': 'uebung', 'antworttyp': 'zahl'},
        'BB2-2': {'id': 36867, 'einheit_id': 34, 'stufe': 3, 'pool': 'uebung', 'antworttyp': 'zahl'},
        'BB2-3': {'id': 36851, 'einheit_id': 34, 'stufe': 3, 'pool': 'uebung', 'antworttyp': 'zahl'},
        'BB2-4': {'id': 48605, 'einheit_id': 44, 'stufe': 3, 'pool': 'uebung', 'antworttyp': 'zahl', 'teilfaehigkeit': 'verfahren'},
        'BB2-5': {'einheit_id': 49, 'stufe': 2, 'pool': 'uebung', 'antworttyp': 'zahl'}}
VERBOTEN = ('malgitter', 'kreisdiagramm', 'sektor', 'spalte')


def lesen(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))


def fb(antwort, beschreibung, c=None):
    d = {'antwort': antwort, 'fehlbild': None, 'regel_des_fehlbilds': None, 'beschreibung': beschreibung}
    if c is not None: d['c'] = c
    return d


# Fehlbilder der drei Bruchterm-Aufgaben (die Themen-Aufgaben hatten keine); je mit Rechenausdruck c, nachgerechnet unten
FB_BRUCH = {
    'BB2-1': [fb(90, 'nur die 90 km genommen, die doppelte Fahrzeit vergessen', '90'),
              fb(45, 'durch 2 geteilt statt mit 2x malgenommen', '90 / 2')],
    'BB2-2': [fb(300, 'mit 5 malgenommen, das Teilen durch 2 vergessen', '60 * 5'),
              fb(24, 'durch 5x/2 geteilt statt malgenommen', '60 / (5 / 2)')],
    'BB2-3': [fb(200, 'nur einen der beiden Abschnitte gerechnet', '300 * 2 / 3'),
              fb(800, 'mit 2x malgenommen, das Teilen durch 3 vergessen', '300 * 2 + 50 * 4'),
              fb(500, 'die ganzen 300 Liter genommen statt zwei Drittel davon', '300 + 50 * 4')],
}


def themen_quelle():
    d = lesen(WURZEL / 'inhalte/themen/terme.bruchterme.json')
    return 'inhalte/themen/terme.bruchterme.json', d


def roll(datei, kennung):
    d = lesen(WURZEL / datei)
    return next(e for e in d['aufgaben'] if e['kennung'] == kennung)


def bauen():
    out = []
    # ---- BB2-1..3: Bruchterme (Themen-Aufgaben ohne Kennung)
    datei, d = themen_quelle()
    ber = lesen(EK / 'berichtigung.json')['berichtigungen']
    for n, b in enumerate(ber, 1):
        k = f'BB2-{n}'
        idx = b['stelle_im_bestand']
        alt = d['aufgaben'][idx]
        assert alt['f']['text'] == b['alter_text'] and alt['l'] == b['lernkarte'] and alt['s'] == b['stufe'] and alt['g'] == b['art'], k
        neu = copy.deepcopy(alt)
        neu['f']['text'], neu['h'], neu['w'] = b['neuer_text'], b['neuer_hinweis'], b['neuer_weg']
        assert 'f' in {f for f in neu if neu.get(f) != alt.get(f)} <= {'f', 'h', 'w'} and set(b['unveraendert']) <= {f for f in alt if alt[f] == neu[f]}, k
        out.append({'kennung': k, 'teil': 'einkleidung',
                    'ersetzt': {'kennung': None, 'datei': datei, 'index_in_datei': idx, 'thema': d['thema_schluessel'], 'einheit_id': 34,
                                'lernkarte': alt['l'], 'pool': alt['p'], 'stufe': alt['s'], 'alter_fragetext': alt['f']['text'],
                                'alte_frage_json': alt['f'], 'alte_antworten': alt.get('a'), 'live': LIVE[k], 'pflicht': True},
                    'grund': b['mangel'] + ' (Regel R1, inhalte/plan/aufgabentexte-regeln.md)',
                    'thema': d['thema_schluessel'], 'lernkarte': alt['l'], 'stufe': alt['s'], 'typ': None, 'form': None, 'antwortform': alt['y'],
                    'regel': None, 'regel_name': None, 'zaehlt': 'ja', 'fehlbilder': FB_BRUCH[k], 'aufgabe': neu})
    # ---- BB2-4: S3-V013 Malgitter -> ohne Grafik
    ds = lesen(EK / 'darstellung.json')['berichtigung']
    datei = ds['herkunft']
    e = roll(datei, ds['kennung'])
    alt = e['aufgabe']
    assert alt['f']['text'] == ds['alter_text'] and e['lernkarte'] == ds['lernkarte'] == alt['l'] and alt['t'] == 'verfahren' and alt['s'] == ds['stufe']
    assert alt['o']['wert'] == ds['loesung'] and alt['g'] == ds['art'] and ds['grafik_neu'] is None
    neu = copy.deepcopy(alt)
    neu['f'] = {'text': ds['neuer_text']}                      # keine Grafik mehr
    neu['h'], neu['w'] = ds['neuer_hinweis'], ds['neuer_weg']
    assert {f for f in neu if neu.get(f) != alt.get(f)} == {'f', 'h', 'w'}
    out.append({'kennung': 'BB2-4', 'teil': 'darstellung',
                'ersetzt': {'kennung': ds['kennung'], 'datei': datei, 'index_in_datei': None, 'thema': e['thema'], 'einheit_id': 44,
                            'lernkarte': alt['l'], 'pool': alt['p'], 'stufe': alt['s'], 'alter_fragetext': alt['f']['text'],
                            'alte_frage_json': alt['f'], 'alte_antworten': alt.get('a'), 'live': LIVE['BB2-4'], 'pflicht': True},
                'grund': ' '.join(ds['mangel']) + ' (Regel R2)',
                'thema': e['thema'], 'lernkarte': e['lernkarte'], 'stufe': e['stufe'], 'typ': e['typ'], 'form': e['form'], 'antwortform': e['antwortform'],
                'regel': e['regel'], 'regel_name': e['regel_name'], 'zaehlt': e['zaehlt'],
                'fehlbilder': [fb(f['antwort'], f['beschreibung']) for f in ds['neue_fehlbilder']], 'aufgabe': neu})
    # ---- BB2-5: R5-V123 Kreisdiagramm -> Torte/Stücke (Text aus pruefung-aufgabentexte-welle1.md, Abschnitt 5)
    datei = 'inhalte/mathe-profi/rollend-12/geometrie.winkel.json'
    e = roll(datei, 'R5-V123')
    alt = e['aufgabe']
    md = (WURZEL / 'inhalte/mathe-profi/pruefung-aufgabentexte-welle1.md').read_text(encoding='utf-8').split('## 5.')[1]
    t_alt = 'Ein Kreisdiagramm zeigt, welches Obst eine Klasse am liebsten mag. Die Tabelle nennt die Winkel von drei Sektoren. Der übrige Teil des Kreises heißt „Sonstiges“. Wie groß ist der Winkel des Sektors „Sonstiges“?'
    t_neu = ('Eine Klasse hat abgestimmt, welches Obst sie am liebsten mag. Jede Antwort bekommt ein Stück einer runden Torte. Die Stücke stoßen in der Mitte '
             'zusammen und füllen die Torte lückenlos. Die Tabelle nennt die Winkel von drei Stücken an der Spitze in der Mitte. Das übrige Stück heißt „Sonstiges“. '
             'Wie groß ist der Winkel des Stücks „Sonstiges“?')
    h_neu = 'Alle Stücke zusammen füllen den Vollwinkel, also 360°. Wie viel Grad sind schon vergeben?'
    w_neu = 'Die drei genannten Stücke sind zusammen 120° + 90° + 45° = 255° groß. Der Rest bis 360° ist 360° − 255° = 105°.'
    for t in (t_alt, t_neu, h_neu, w_neu, '„Winkel in der Mitte“'): assert t in md, t[:40]
    assert alt['f']['text'] == t_alt and alt['f']['grafik']['kopf'] == ['Obst', 'Winkel im Kreisdiagramm']
    neu = copy.deepcopy(alt)
    neu['f']['text'], neu['f']['grafik']['kopf'][1], neu['h'], neu['w'] = t_neu, 'Winkel in der Mitte', h_neu, w_neu
    assert {f for f in neu if neu.get(f) != alt.get(f)} == {'f', 'h', 'w'} and neu['f']['grafik']['zeilen'] == alt['f']['grafik']['zeilen']
    # Fehlbilder: Werte unverändert (255/150/195), im Beschreibungstext „Sektor“ -> „Stück“ wie in Hinweis und Lösungsweg
    fbs = [fb(f['antwort'], f['beschreibung'].replace('den Sektor der', 'das Stück der')) for f in e['fehlbilder']]
    assert [f['antwort'] for f in fbs] == [255, 150, 195]
    out.append({'kennung': 'BB2-5', 'teil': 'darstellung',
                'ersetzt': {'kennung': 'R5-V123', 'datei': datei, 'index_in_datei': None, 'thema': e['thema'], 'einheit_id': 49,
                            'lernkarte': alt['l'], 'pool': alt['p'], 'stufe': alt['s'], 'alter_fragetext': alt['f']['text'],
                            'alte_frage_json': alt['f'], 'alte_antworten': alt.get('a'), 'live': LIVE['BB2-5'], 'pflicht': False},
                'grund': 'Der Text nennt ein „Kreisdiagramm“ und „Sektoren“; beides führt die Erklärung der Lernkarte nicht ein (sie kennt die runde Torte, Stücke, '
                         '„in der Mitte zusammenstoßen“, Vollwinkel, lückenlos). Der Kopf der beiliegenden Tabelle sagt ebenfalls „Winkel im Kreisdiagramm“. (Regel R2) '
                         'Ob die Aufgabe live ist, ist nicht bekannt: fehlt sie, überspringt das Paket dieses Paar und meldet es.',
                'thema': e['thema'], 'lernkarte': e['lernkarte'], 'stufe': e['stufe'], 'typ': e['typ'], 'form': e['form'], 'antwortform': e['antwortform'],
                'regel': e['regel'], 'regel_name': e['regel_name'], 'zaehlt': e['zaehlt'], 'fehlbilder': fbs, 'aufgabe': neu})
    return {'stand': STAND, 'paket': 'bestand-berichtigung-2',
            'hinweis': 'VORSCHLÄGE, nichts eingespielt, keine Quelldatei geändert. Format wie bestand-berichtigung-1/vorschlag.json; zusätzlich ersetzt.live '
                       '(Werte, die der Projektleiter an der echten Datenbank gelesen hat: zusätzliche Gegenprobe) und ersetzt.pflicht (false = fehlt die alte '
                       'Aufgabe ganz, wird das Paar übersprungen und gemeldet). Die Kennungen BB2-* sind Platzhalter; die endgültigen stehen in abbildung.json.',
            'anzahl': len(out), 'aufgaben': out}


def rechne(c):
    return eval(c, {'__builtins__': {}}, {}) if '/' not in c else eval(c.replace('/', '*Fraction(1)/'), {'__builtins__': {}, 'Fraction': Fraction}, {})


def pruefen(vs):
    fehler = []
    F = fehler.append
    spec = importlib.util.spec_from_file_location('pat', WURZEL / 'inhalte/mathe-profi/pruefen-aufgabentexte.py')
    PA = importlib.util.module_from_spec(spec); spec.loader.exec_module(PA)
    texte_bestand = []
    for f in sorted((WURZEL / 'inhalte').rglob('*.json')):
        if 'bestand-berichtigung-2' in str(f) or 'berichtigung-einkleidung' in str(f): continue
        texte_bestand.append(f.read_text(encoding='utf-8'))
    alles = '\n'.join(texte_bestand)
    for v in vs['aufgaben']:
        k, a = v['kennung'], v['aufgabe']
        IP.pruefe_antwort(k, a, F, lambda m: None)
        if a['g'] not in TYP_STUFE[a['s']]: F(f'{k}: Typ {a["g"]} passt nicht zur Stufe {a["s"]}')
        # Nachrechnen mit Brüchen: c ergibt die Lösung; die Lösung ist die alte
        if Fraction(rechne(a['c'])) != Fraction(a['o']['wert']): F(f'{k}: c = {a["c"]} ergibt nicht {a["o"]["wert"]}')
        werte = set()
        for f in v['fehlbilder']:
            if f['antwort'] == a['o']['wert']: F(f'{k}: Fehlbild gleich Lösung')
            if f['antwort'] in werte: F(f'{k}: Fehlbild doppelt')
            werte.add(f['antwort'])
            if 'c' in f and Fraction(rechne(f['c'])) != Fraction(f['antwort']): F(f'{k}: Fehlbild-Rechnung {f["c"]} ≠ {f["antwort"]}')
        # alter Text genau einmal im Bestand (inhalte/, ohne die Berichtigungsordner), neuer gar nicht
        alt_t = json.dumps(v['ersetzt']['alter_fragetext'], ensure_ascii=False)
        neu_t = json.dumps(a['f']['text'], ensure_ascii=False)
        if alles.count(alt_t) != 1: F(f'{k}: alter Text {alles.count(alt_t)}× im Bestand (erwartet 1)')
        if alles.count(neu_t) != 0: F(f'{k}: neuer Text steht schon im Bestand')
        for regel, m in PA.pruefe(v):
            F(f'{k}: {regel} {m}')
        sicht = json.dumps([a['f'], a['h'], a['w'], [f['beschreibung'] for f in v['fehlbilder']]], ensure_ascii=False).lower()
        for w in VERBOTEN:
            if w in sicht: F(f'{k}: Wort „{w}“ steht noch in Text/Tabelle/Hinweis/Lösungsweg/Fehlbild')
    # Teil-Nachrechnungen in den neuen Lösungswegen (die genannten Zwischenergebnisse)
    F_ = Fraction
    assert F_(90) * 2 == 180 and F_(60) * F_(5, 2) == 150 and F_(300) * F_(2, 3) == 200 and 4 * 50 == 200 and 200 + 200 == 400
    assert 46 * 30 == 1380 and 40 * 30 == 1200 and 6 * 30 == 180 and 1380 - 1200 == 180 and 1200 + 180 == 1380 and 6 * 8 == 48
    assert 120 + 90 + 45 == 255 and 360 - 255 == 105 and 360 - 120 - 90 == 150 and 360 - 120 - 45 == 195
    return fehler


def main():
    vs = bauen()
    fehler = pruefen(vs)
    if fehler:
        print('\n'.join(fehler)); sys.exit(1)
    text = json.dumps(vs, ensure_ascii=False, indent=1) + '\n'
    ziel = HIER / 'vorschlag.json'
    if '--pruefen' in sys.argv:
        if not ziel.exists() or ziel.read_text(encoding='utf-8') != text: print('vorschlag.json nicht auf dem Stand'); sys.exit(1)
    else:
        ziel.write_text(text, encoding='utf-8')
    print(f'{len(vs["aufgaben"])} Vorschläge geprüft (Nachrechnung, Fehlbilder, Typ/Stufe, R1/R2, verbotene Wörter, alter Text 1× / neuer 0× im Bestand)')
    print('OK')


if __name__ == '__main__':
    main()
