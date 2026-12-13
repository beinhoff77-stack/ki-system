# -*- coding: utf-8 -*-
"""Fassung 9, Teil 1a: Buchverweise. Liest alt_v8/lernziele.json, schreibt bestand/lernziele.json.  python3 -I bau_f9.py"""
import json, re, sys, copy
sys.path.insert(0, '/home/claude/skripte/feinarbeit11/f9')
from mass import abstand, klasse
B = '/home/claude/latein/bestand/'; G = '/home/claude/ergebnisse/gpt/'
LOG = '/home/claude/skripte/feinarbeit11/f9/bau_log.json'
lz = json.load(open(B + 'alt_v8/lernziele.json', encoding='utf-8'))
V = json.load(open(B + 'feinarbeit11_vorschlaege/verweise_ersatz.json', encoding='utf-8'))
Z = [e for e in V if e['art'] not in ('falsch_treffer', 'formen_verweis_bleibt')]
rows = []
for f in ('1795', '1796'):
    for l in open(G + f + '.txt', encoding='utf-8').read().split('\n'):
        if re.match(r'^G-B\d-L', l):
            rows.append([x.strip() for x in l.split(' | ', 3)])
assert len(rows) == len(Z) == 62
out = copy.deepcopy(lz); S = {x['id']: x for x in out if x['typ'] == 'schritt'}
log = {'ersetzt': [], 'teilkarten_zusatz': [], 'fehler': []}
verw = {}; geaendert = set()
# am_druck_pruefen (Latein-Form soll nach ChatGPT geaendert werden -> nicht aendern)
AMD = {'G-B3-L57-G2F': 'ChatGPT 1796: „nisī“ im Regeltext unverändert als Abschrift belassen; übliche Schulform „nisi“ (ohne Längenzeichen) am Druck prüfen. Stelle: „Nach sī, nē, nisī und num kann ali- entfallen.“',
       'G-B1-L21-G2F': 'Formulierung „im Buch ohne Längenzeichen gedruckt“ ist ersetzt (ChatGPT 1795: „Ohne Längenzeichen sind eo, is und ii mehrdeutig …“); am Druck prüfen, ob eo, is, ii wirklich ohne Längenzeichen stehen und īs (2. Sg. von īre) gedruckt ist.'}
for e, r in zip(Z, rows):
    assert e['id'] == r[0], (e['id'], r[0])
    neu = e['satz_neu'] if r[2] == 'ok' else r[3]
    if r[2] == 'ok': assert r[3] == e['satz_neu'], e['id']
    x = S[e['id']]
    if e['ort'] == 'regel':
        if x['regel'].count(e['satz_alt']) != 1: log['fehler'].append((e['id'], 'regel', x['regel'].count(e['satz_alt']))); continue
        x['regel'] = x['regel'].replace(e['satz_alt'], neu)
    else:
        n = int(e['ort'].split('#')[1]); k = [k for k in x['teilkarten'] if k['nr'] == n][0]
        if k['text'].count(e['satz_alt']) != 1: log['fehler'].append((e['id'], e['ort'], k['text'].count(e['satz_alt']))); continue
        k['text'] = k['text'].replace(e['satz_alt'], neu)
    geaendert.add(e['id'])
    log['ersetzt'].append({'id': e['id'], 'ort': e['ort'], 'chatgpt': r[2], 'art': e['art']})
    for v in e['verweist_auf']: verw.setdefault(e['id'], [])
    for v in e['verweist_auf']:
        if v not in verw[e['id']]: verw[e['id']].append(v)
# Teilkarten: satz_alt der Regel-Ersetzung auch in Teilkarten des Schritts ersetzen, falls dort vorhanden
for e, r in zip(Z, rows):
    x = S[e['id']]
    if e['ort'] != 'regel' or 'teilkarten' not in x: continue
    neu = e['satz_neu'] if r[2] == 'ok' else r[3]
    for k in x['teilkarten']:
        if e['satz_alt'] in k['text']:
            k['text'] = k['text'].replace(e['satz_alt'], neu); log['teilkarten_zusatz'].append((e['id'], k['nr']))
if log['fehler']: print('FEHLER', log['fehler']); sys.exit(1)
geaendert_regel = {e['id'] for e in Z if e['ort'] == 'regel'}
for i in sorted(geaendert):
    x = S[i]
    if i in geaendert_regel:
        x['regel_stand'] = 'F9 eigen, ChatGPT geprüft'
        ref = x['regel_alt']
        w = abstand(ref, x['regel']); x['regel_abstand'] = klasse(w); x['regel_abstand_wert'] = w
    if i in verw: x['verweist_auf'] = verw[i]
    if i in AMD:
        off = list(x.get('regel_offen') or [])
        if 'am_druck_pruefen' not in off: off.append('am_druck_pruefen')
        x['regel_offen'] = off
        hin = dict(x.get('regel_offen_hinweis') or {})
        hin['am_druck_pruefen'] = (hin['am_druck_pruefen'] + ' | ' if hin.get('am_druck_pruefen') else '') + AMD[i]
        x['regel_offen_hinweis'] = hin
    if 'teilkarten' in x and any(e['id'] == i for e in Z):
        pass
# Teilkarten-Stand
for i in {e['id'] for e in Z if e['ort'] != 'regel' or S[e['id']].get('teilkarten')}:
    if 'teilkarten' in S[i]: S[i]['teilkarten_stand'] = 'F9, ChatGPT geprüft'
json.dump(out, open(B + 'lernziele.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
log['schritte_geaendert'] = sorted(geaendert); log['schritte_regel'] = sorted(geaendert_regel)
json.dump(log, open(LOG, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Eintraege ersetzt:', len(log['ersetzt']), 'Schritte:', len(geaendert), 'davon Regel:', len(geaendert_regel), 'Teilkarten zusaetzlich:', log['teilkarten_zusatz'])
