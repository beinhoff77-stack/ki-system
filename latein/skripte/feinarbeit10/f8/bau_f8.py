# -*- coding: utf-8 -*-
"""Fassung 8: Liest alt_v7/lernziele.json, schreibt bestand/lernziele.json (nur die erlaubten Felder).
Aufruf: python3 -I bau_f8.py [--probe]"""
import json, re, sys, copy
sys.path.insert(0, '/home/claude/skripte/feinarbeit10/f8')
from mass import abstand, klasse
import texte_f8a as A
import texte_f8b as Bm
import texte_f8c as C
B = '/home/claude/latein/bestand/'
probe = '--probe' in sys.argv
LOG = '/home/claude/skripte/feinarbeit10/f8/bau_log.json'

lz = json.load(open(B + 'alt_v7/lernziele.json', encoding='utf-8'))
vor = {x['id']: x for x in json.load(open(B + 'feinarbeit10_vorschlaege/regeltexte_b2_neu.json', encoding='utf-8'))}
teil = {x['id']: x for x in json.load(open(B + 'feinarbeit10_vorschlaege/regelkarten_teilung.json', encoding='utf-8'))}
S = {x['id']: x for x in lz if x['typ'] == 'schritt'}
fehler = []

# ---------- Gesamttexte ----------
neu = {}        # id -> neuer Regeltext
basis = {}      # id -> Text vor Eingriff
tupel = {}      # id -> angewendete Ersetzungen
for i, v in vor.items():
    assert v['regel_alt'] == S[i]['regel'], i
    t = v['regel_neu']; basis[i] = t
    for a, b in A.ER.get(i, []):
        if t.count(a) != 1: fehler.append((i, a[:60], t.count(a)))
        else: t = t.replace(a, b)
    neu[i] = t; tupel[i] = A.ER.get(i, [])
for i, lst in Bm.EB.items():
    t = S[i]['regel']; basis[i] = t
    for a, b in lst:
        if t.count(a) != 1: fehler.append((i, a[:60], t.count(a)))
        else: t = t.replace(a, b)
    neu[i] = t; tupel[i] = lst
unbekannt = [i for i in list(A.ER) + list(Bm.EB) if i not in S]
if fehler or unbekannt:
    print('ERSETZ-FEHLER', fehler, unbekannt); sys.exit(1)
# ersetzen ausser Spiel: Bezeichnung (ī) / Hatschek
for i, t in neu.items():
    if 'ě' in t: print('HATSCHEK noch in', i)
    if '(ī)' in t or 'mit ī' in t: print('(ī)-Bezeichnung noch in', i)

# ---------- Teilkarten ----------
def wende(t, lst):
    angewendet = []
    for a, b in lst:
        if t.count(a) == 1:
            t = t.replace(a, b); angewendet.append(a)
    return t, angewendet

def op_an(t, op):
    k = op[0]
    if k == 'R':
        assert t.count(op[1]) == 1, (op[1], t[:80]); return t.replace(op[1], op[2])
    if k == 'DEL':
        assert t.count(op[1]) == 1, (op[1], t[:80]); return t.replace(op[1], '')
    if k == 'APPEND': return t + op[1]
    if k == 'PREPEND': return op[1] + t
    if k == 'KEEP_BEFORE':
        assert t.count(op[1]) == 1, (op[1], t[:80]); return t.split(op[1])[0]
    if k == 'KEEP_FROM':
        assert t.count(op[1]) == 1, (op[1], t[:80]); return (op[1] + t.split(op[1])[1]).lstrip()
    if k == 'PART':
        parts = t.split('\n'); assert len(parts) >= 2, t[:60]; return parts[op[1]]
    raise ValueError(k)

teilkarten = {}
tk_log = {}
for i, spec in C.TS.items():
    vk = {k['nr']: k for k in teil[i]['teilkarten']}
    lst = tupel[i]
    karten = []
    angew_ges = {a: 0 for a, b in lst}
    for n, sp in enumerate(spec, 1):
        t = vk[sp['src']]['text']
        t, ang = wende(t, lst)
        for a in ang: angew_ges[a] += 1
        for op in sp.get('ops', []): t = op_an(t, op)
        t = t.strip()
        k = {'nr': n, 'titel': sp['t'], 'text': t}
        if sp.get('d'): k['darstellung'] = sp['d']
        karten.append(k)
    teilkarten[i] = karten
    tk_log[i] = {'nicht_in_karten': [a[:70] for a, c in angew_ges.items() if c == 0],
                 'mehrfach': [a[:70] for a, c in angew_ges.items() if c > 1]}
# Gegenprobe: Neutext jeder Ersetzung steht in mindestens einer Karte (sonst melden)
for i, lst in tupel.items():
    if i not in teilkarten: continue
    alle = '\n'.join(k['text'] for k in teilkarten[i])
    fehlt = [b[:70] for a, b in lst if b not in alle]
    tk_log[i]['neutext_nicht_in_karten'] = fehlt

if probe:
    for i in sorted(tk_log):
        if any(tk_log[i].values()): print(i, tk_log[i])
    sys.exit(0)

# ---------- schreiben ----------
LANG = 'āēīōūȳĀĒĪŌŪăĕĭŏŭ'
out = copy.deepcopy(lz)
SN = {x['id']: x for x in out if x['typ'] == 'schritt'}
prot = {}
for i, t in neu.items():
    x = SN[i]; alt_f7 = x['regel']
    if 'regel_alt' in x:
        x['regel_alt_f7'] = alt_f7
        alt_ref = x['regel_alt']
    else:
        x['regel_alt'] = alt_f7
        alt_ref = alt_f7
    x['regel'] = t
    x['regel_stand'] = 'F8 eigen, ChatGPT geprüft'
    w = abstand(alt_ref, t)
    x['regel_abstand'] = klasse(w); x['regel_abstand_wert'] = w
    off = [o for o in (x.get('regel_offen') or []) if o != 'zu_lang_teilen']
    hin = dict(x.get('regel_offen_hinweis') or {})
    hin.pop('zu_lang_teilen', None)
    if i in C.AM_DRUCK:
        if 'am_druck_pruefen' not in off: off.append('am_druck_pruefen')
        hin['am_druck_pruefen'] = C.AM_DRUCK[i]
    if i in C.TABELLE:
        if 'braucht_tabelle_oder_beispiel' not in off: off.append('braucht_tabelle_oder_beispiel')
        hin['braucht_tabelle_oder_beispiel'] = C.TABELLE[i]
    if i in C.FRAGMENT:
        off.append('fragment'); hin['fragment'] = C.FRAGMENT[i]
    if i in A.HINWEIS and A.HINWEIS[i] and i not in C.AM_DRUCK:
        hin['hinweis_f8'] = A.HINWEIS[i]
    if i in Bm.HB: hin['hinweis_f8'] = Bm.HB[i]
    x['regel_offen'] = off
    if hin: x['regel_offen_hinweis'] = hin
    elif 'regel_offen_hinweis' in x: del x['regel_offen_hinweis']
    if i in teilkarten:
        x['teilkarten'] = teilkarten[i]
        x['teilkarten_stand'] = 'F8, ChatGPT geprüft'
        if i in C.TEIL_HINWEIS: x['teilkarten_hinweis'] = C.TEIL_HINWEIS[i]
    prot[i] = {'abstand_alt_ref': abstand(alt_ref, basis[i]), 'abstand': w, 'klasse': klasse(w),
               'quelle': A.QUELLE.get(i) or Bm.QB.get(i, ''), 'hinweis': A.HINWEIS.get(i) or Bm.HB.get(i, ''),
               'offen': off, 'woerter_neu': len(t.split()), 'woerter_basis': len(basis[i].split()),
               'teilkarten': len(teilkarten.get(i, [])), 'eingriff': 'ersetz' if tupel[i] else 'keiner'}
json.dump(out, open(B + 'lernziele.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({'regeln': prot, 'teilkarten_log': tk_log}, open('/home/claude/skripte/feinarbeit10/f8/bau_log.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('geschrieben:', len(prot), 'Schritte,', len(teilkarten), 'mit Teilkarten')
