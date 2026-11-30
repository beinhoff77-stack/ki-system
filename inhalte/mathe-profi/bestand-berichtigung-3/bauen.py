#!/usr/bin/env python3
"""Bestands-Berichtigung 3, Teil 1: baut vorschlag.json (60 Paare) und prüft alles (nur LESEND; keine Quelldatei wird geändert).

Aufruf:  python3 -I inhalte/mathe-profi/bestand-berichtigung-3/bauen.py            -> schreibt vorschlag.json, prüft alles, meldet OK
         python3 -I inhalte/mathe-profi/bestand-berichtigung-3/bauen.py --pruefen  -> prüft nur (vorschlag.json muss dem Neuaufbau gleichen)
         python3 -I inhalte/mathe-profi/bestand-berichtigung-3/bauen.py --woerter  -> listet je Paar die Wörter des neuen Textes, die weder im
                                                                                  alten Text noch in der Erklärung des Themas stehen (Lesehilfe)

Daten: inhalt.py (neue Texte, Hinweise, Lösungswege, Optionen, Fehlbilder, Nachrechnung). Kennnummern der Vorgänger: kennnummern.json
(zunächst alle null; der Projektleiter liest sie mit kennnummern_lesen.sql an der echten Datenbank und trägt sie ein; sie landen in
ersetzt.live.id und werden vom Paket als Gegenprobe verlangt).
Geprüft wird: Lösung, Stufe, Typ, Antworttyp, Vorrat, Lernkarte gleich dem Vorgänger; Nachrechnung mit Brüchen (tools/inhalt_pruefen.rechne) für jede
Zeile in r und jedes Fehlbild; Fehlbilder ≠ Lösung, paarweise verschieden, Optionstext = Index; tools/inhalt_pruefen.pruefe_antwort; Typ passt zur Stufe;
alter Fragetext genau einmal im Bestand (inhalte/**/*.json ohne diesen Ordner), neue Frage (Text bzw. Text + Optionen) nirgends;
inhalte/mathe-profi/pruefen-aufgabentexte.py (R1, R2 und Hinweis H) ohne Treffer; die Wörter aus „weg“ stehen nirgends mehr.
"""
import copy
import importlib.util
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent.parent
HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(WURZEL / 'tools'))
import inhalt_pruefen as IP  # noqa: E402
import regelbezug_sql as R  # noqa: E402

STAND = '2026-11-29'
TYP_STUFE = {1: ('direkt', 'erkennen'), 2: ('mehrschritt', 'einkleidung', 'umkehr', 'darstellung'),
             3: ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung')}


def lesen(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))


def modul(name, pfad):
    spec = importlib.util.spec_from_file_location(name, pfad)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def fb(antwort, beschreibung, **mehr):
    d = {'antwort': antwort, 'fehlbild': None, 'regel_des_fehlbilds': None, 'beschreibung': beschreibung}
    d.update(mehr)
    return d


def ersetze1(s, alt, neu, wo):
    assert s.count(alt) == 1, (wo, alt, s.count(alt))
    return s.replace(alt, neu)


def bauen():
    P = modul('bb3_inhalt', HIER / 'inhalt.py').PAARE
    kn = lesen(HIER / 'kennnummern.json')['kennnummern']
    plan = lesen(WURZEL / 'inhalte/plan/rollend-einheiten.json')['einheiten']
    rep = R.repo_eintraege()
    datei_von = {}
    for p in sorted((WURZEL / 'inhalte/mathe-profi').glob('rollend-*/*.json')):
        for e in lesen(p)['aufgaben']: datei_von[e['kennung']] = str(p.relative_to(WURZEL))
    assert len(P) == len({json.dumps(x['q']) for x in P}), 'Vorgänger doppelt'
    out = []
    for n, x in enumerate(P, 1):
        k = f'BB3-{n:02d}'
        if x['q'][0] == 'th':
            _, thema, idx = x['q']
            datei = f'inhalte/themen/{thema}.json'
            alt = lesen(WURZEL / datei)['aufgaben'][idx]
            neu = copy.deepcopy(alt)
            neu['f']['text'] = x['text']
            neu['f'].update(x.get('fx') or {})
            for feld in ('h', 'w', 'a'):
                if feld in x: neu[feld] = x[feld]
            y = alt['y']
            fbs = []
            for t in x['fb']:
                if y == 'zahl': fbs.append(fb(t[0], t[1], c=t[2]))
                elif y == 'auswahl': fbs.append(fb(neu['a'][t[0]], t[1], index=t[0]))
                elif y == 'luecken': fbs.append(fb(t[1], t[2], luecke=t[0], c=t[3]))
                else: raise SystemExit(f'{k}: Antworttyp {y}')
            ers = {'kennung': None, 'datei': datei, 'index_in_datei': idx}
            e = None
        else:
            kennung = x['q'][1]
            e = rep[kennung]
            thema, datei = e['thema'], datei_von[kennung]
            alt = e['aufgabe']
            neu = copy.deepcopy(alt)
            fbs = copy.deepcopy(e['fehlbilder'])
            for feld, a_, b_ in x['ers']:
                if feld == 'text': neu['f']['text'] = ersetze1(neu['f']['text'], a_, b_, k)
                elif feld in ('h', 'w'): neu[feld] = ersetze1(neu[feld], a_, b_, k)
                elif feld.startswith('a'):
                    i = int(feld[1:])
                    neu['a'][i] = ersetze1(neu['a'][i], a_, b_, k)
                    for f in fbs:
                        if f.get('index') == i: f['antwort'] = ersetze1(f['antwort'], a_, b_, k)
                elif feld == 'fb':
                    treffer = [f for f in fbs if a_ in f['beschreibung']]
                    assert len(treffer) == 1, (k, a_)
                    treffer[0]['beschreibung'] = treffer[0]['beschreibung'].replace(a_, b_)
                else: raise SystemExit(f'{k}: Feld {feld}')
            ers = {'kennung': kennung, 'datei': datei, 'index_in_datei': None}
        geaendert = {f for f in set(alt) | set(neu) if alt.get(f) != neu.get(f)}
        assert geaendert and geaendert <= {'f', 'h', 'w', 'a'}, (k, geaendert)
        assert alt['f'] != neu['f'] or alt.get('a') != neu.get('a'), k
        live = {'id': kn.get(k), 'einheit_id': plan[thema]['id'], 'stufe': alt['s'], 'pool': alt['p'], 'antworttyp': alt['y']}
        if alt.get('t') is not None: live['teilfaehigkeit'] = alt['t']
        assert live['id'] is None or isinstance(live['id'], int), (k, 'Kennnummer muss eine ganze Zahl oder null sein')
        ers.update(thema=thema, einheit_id=plan[thema]['id'], lernkarte=alt['l'], pool=alt['p'], stufe=alt['s'], alter_fragetext=alt['f']['text'],
                   alte_frage_json=alt['f'], alte_antworten=alt.get('a'), live=live)
        v = {'kennung': k, 'gruppe': x['gruppe'], 'ersetzt': ers, 'grund': x['grund'], 'aenderung': x['aenderung'],
             'thema': thema, 'lernkarte': alt['l'], 'stufe': alt['s'], 'antwortform': alt['y'],
             'typ': e['typ'] if e else None, 'form': e.get('form') if e else None, 'regel': e.get('regel') if e else None,
             'regel_name': e.get('regel_name') if e else None, 'zaehlt': e['zaehlt'] if e else 'ja',
             'fehlbilder': fbs, 'nachrechnung': [list(t) for t in x['r']], 'weg': list(x['weg']), 'aufgabe': neu}
        out.append(v)
    return {'stand': STAND, 'paket': 'bestand-berichtigung-3',
            'hinweis': 'VORSCHLÄGE, nichts eingespielt, keine Quelldatei geändert. Format wie bestand-berichtigung-2/vorschlag.json; ersetzt.live = Gegenprobe '
                       '(Einheit, Stufe, Vorrat, Antworttyp, ggf. Teilfähigkeit aus dem Bestand; id = Kennnummer, vom Projektleiter mit kennnummern_lesen.sql an der '
                       'echten Datenbank gelesen und in kennnummern.json eingetragen, bis dahin null). Die Kennungen BB3-* sind Platzhalter; die endgültigen stehen in '
                       'abbildung.json. Teil 1 von Bestands-Berichtigung 3 (Teil 2: README.md).',
            'anzahl': len(out), 'aufgaben': out}


def wert(x):
    return IP.rechne(x) if isinstance(x, str) else Fraction(str(x))


def pruefen(vs):
    fehler = []
    F = fehler.append
    PA = modul('pat', WURZEL / 'inhalte/mathe-profi/pruefen-aufgabentexte.py')
    texte = [f.read_text(encoding='utf-8') for f in sorted((WURZEL / 'inhalte').rglob('*.json')) if HIER not in f.parents]
    alles = '\n'.join(texte)
    for v in vs['aufgaben']:
        k, a, er = v['kennung'], v['aufgabe'], v['ersetzt']
        alt = (lesen(WURZEL / er['datei'])['aufgaben'][er['index_in_datei']] if er['kennung'] is None
               else R.repo_eintraege()[er['kennung']]['aufgabe'])
        for f in ('l', 't', 'p', 's', 'g', 'y', 'o'):
            if alt.get(f) != a.get(f): F(f'{k}: Feld {f} weicht vom Vorgänger ab')
        IP.pruefe_antwort(k, a, F, lambda m: None)
        if 'g' in a and a['g'] not in TYP_STUFE[a['s']]: F(f'{k}: Typ {a["g"]} passt nicht zur Stufe {a["s"]}')
        # Nachrechnung: jede Zeile in r; dazu Lösung über c (wo vorhanden)
        for ausdr, soll in v['nachrechnung']:
            if wert(ausdr) != wert(soll): F(f'{k}: Nachrechnung {ausdr} = {wert(ausdr)} ≠ {soll}')
        y, o = a['y'], a['o']
        schluessel = set()
        for f in v['fehlbilder']:
            if y == 'zahl':
                if Fraction(str(f['antwort'])) == Fraction(str(o['wert'])): F(f'{k}: Fehlbild gleich Lösung')
                key = ('z', Fraction(str(f['antwort'])))
            elif y == 'auswahl':
                if f['index'] == o['index']: F(f'{k}: Fehlbild ist die richtige Option')
                if a['a'][f['index']] != f['antwort']: F(f'{k}: Fehlbild-Text ≠ Option {f["index"]}')
                key = ('i', f['index'])
            else:
                if f['antwort'] == o['werte'][f['luecke'] - 1]: F(f'{k}: Fehlbild gleich Lösung der Lücke')
                key = ('l', f['luecke'], f['antwort'])
            if key in schluessel: F(f'{k}: Fehlbild doppelt')
            schluessel.add(key)
            if 'c' in f and not isinstance(f.get('c'), list) and y != 'auswahl' and wert(f['c']) != Fraction(str(f['antwort'])):
                F(f'{k}: Fehlbild-Rechnung {f["c"]} = {wert(f["c"])} ≠ {f["antwort"]}')
            if 'rechnung' in f and f['rechnung'] and not re.search(r'L\d', f['rechnung']) and wert(f['rechnung']) != Fraction(str(f['antwort'])):
                F(f'{k}: Fehlbild-Rechnung {f["rechnung"]} ≠ {f["antwort"]}')
        if not 2 <= len(v['fehlbilder']) <= 4: F(f'{k}: {len(v["fehlbilder"])} Fehlbilder (erwartet 2–3, bei Runden-Aufgaben wie der Vorgänger)')
        row = {f: a[f] for f in ('l', 't', 'p', 's', 'g', 'y', 'f', 'a', 'o', 'h', 'w') if a.get(f) is not None}
        gut, weg = R.fehlbilder(v, row)
        if weg or len(gut) != len(v['fehlbilder']): F(f'{k}: Fehlbilder nicht übernehmbar: {dict(weg)}')
        # alter Fragetext genau einmal im Bestand, neue Frage nirgends
        alt_t = json.dumps(er['alter_fragetext'], ensure_ascii=False)
        if alles.count(alt_t) != 1: F(f'{k}: alter Text {alles.count(alt_t)}× im Bestand (erwartet 1)')
        if a['f']['text'] != er['alter_fragetext']:
            if alles.count(json.dumps(a['f']['text'], ensure_ascii=False)): F(f'{k}: neuer Text steht schon im Bestand')
        elif alles.count(json.dumps(a['a'], ensure_ascii=False)): F(f'{k}: Text gleich und neue Optionen stehen schon im Bestand')
        for regel, m in PA.pruefe(v):
            F(f'{k}: {regel} {m}')
        sicht = json.dumps([a['f'], a.get('a'), a.get('h'), a.get('w'), [[f['antwort'], f['beschreibung']] for f in v['fehlbilder']]], ensure_ascii=False).lower()
        for w in v['weg']:
            if w.lower() in sicht: F(f'{k}: „{w}“ steht noch in Text/Optionen/Hinweis/Lösungsweg/Fehlbild')
        if not a.get('h') or not a.get('w'): F(f'{k}: Hinweis oder Lösungsweg fehlt')
    return fehler


def woerter(vs):
    for v in vs['aufgaben']:
        er, a = v['ersetzt'], v['aufgabe']
        inh = json.dumps(lesen(WURZEL / f'inhalte/themen/{v["thema"]}.json')['inhalt'], ensure_ascii=False).lower()
        alt = json.dumps([er['alte_frage_json'], er['alte_antworten']], ensure_ascii=False).lower()
        neu = ' '.join([a['f']['text'], ' '.join(a.get('a') or []), a.get('h', ''), a.get('w', '')])
        neu_w = sorted({w for w in re.findall(r'[A-Za-zÄÖÜäöüß]{4,}', neu) if w.lower() not in inh and w.lower() not in alt})
        print(f'{v["kennung"]} {v["thema"]}/{v["lernkarte"]}: {", ".join(neu_w)}')


def main():
    vs = bauen()
    if '--woerter' in sys.argv:
        woerter(vs); return
    fehler = pruefen(vs)
    if fehler:
        print('\n'.join(fehler)); sys.exit(1)
    text = json.dumps(vs, ensure_ascii=False, indent=1) + '\n'
    ziel = HIER / 'vorschlag.json'
    if '--pruefen' in sys.argv:
        if not ziel.exists() or ziel.read_text(encoding='utf-8') != text: print('vorschlag.json nicht auf dem Stand'); sys.exit(1)
    else:
        ziel.write_text(text, encoding='utf-8')
    g = {x: sum(1 for v in vs['aufgaben'] if v['gruppe'] == x) for x in 'ABC'}
    print(f'{len(vs["aufgaben"])} Vorschläge geprüft (A {g["A"]}, B {g["B"]}, C {g["C"]}; Nachrechnung, Fehlbilder, Typ/Stufe, R1/R2/H, Wörter, '
          f'alter Text 1× / neue Frage 0× im Bestand); Kennnummern eingetragen: {sum(1 for v in vs["aufgaben"] if v["ersetzt"]["live"]["id"] is not None)}')
    print('OK')


if __name__ == '__main__':
    main()
