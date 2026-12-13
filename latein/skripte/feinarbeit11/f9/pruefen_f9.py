# -*- coding: utf-8 -*-
import json, re, hashlib, collections, sys
sys.path.insert(0, '/home/claude/skripte/feinarbeit11/f9')
from mass import abstand, klasse
B = '/home/claude/latein/bestand/'
OUT = '/home/claude/skripte/feinarbeit11/f9/pruefung.json'
R = {}
def lade(p): return json.load(open(p, encoding='utf-8'))
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
L8, L9 = lade(B + 'alt_v8/lernziele.json'), lade(B + 'lernziele.json')
log = lade('/home/claude/skripte/feinarbeit11/f9/bau_log.json')
def summ(lz):
    c = collections.Counter(x['typ'] for x in lz)
    return {'eintraege': len(lz), 'schritt': c['schritt'], 'kann': c['kann'], 'wortschatz': c['wortschatz']}
R['summen_f8'], R['summen_f9'] = summ(L8), summ(L9)
R['summen_ok'] = R['summen_f8'] == R['summen_f9'] == {'eintraege': 768, 'schritt': 205, 'kann': 496, 'wortschatz': 67}
R['kennungen_gleich_und_reihenfolge'] = [x.get('id') for x in L8] == [x.get('id') for x in L9]
R['bytegleich'] = {f: sha(B + f) == sha(B + 'alt_v8/' + f) for f in ('lemmata.json', 'woerter.json')}
R['sha256_anfang'] = {'lernziele_f9': sha(B + 'lernziele.json')[:16], 'lernziele_f8': sha(B + 'alt_v8/lernziele.json')[:16], 'lemmata': sha(B + 'lemmata.json')[:16], 'woerter': sha(B + 'woerter.json')[:16]}
OK = {'regel', 'regel_stand', 'regel_abstand', 'regel_abstand_wert', 'regel_offen', 'regel_offen_hinweis', 'teilkarten', 'teilkarten_stand', 'verweist_auf'}
cnt = collections.Counter(); ent = 0; verst = []; ids = []
for a, b in zip(L8, L9):
    f = sorted(k for k in set(a) | set(b) if a.get(k, '<fehlt>') != b.get(k, '<fehlt>'))
    if f:
        ent += 1; ids.append(a['id'])
        for k in f: cnt[k] += 1
        if a['typ'] != 'schritt' or not set(f) <= OK: verst.append((a['id'], f))
R['diff'] = {'geaenderte_eintraege': ent, 'je_feld': dict(cnt), 'verstoesse': verst}
R['diff_ids_gleich_bau'] = sorted(ids) == log['schritte_geaendert']
S8 = {x['id']: x for x in L8 if x['typ'] == 'schritt'}; S9 = {x['id']: x for x in L9 if x['typ'] == 'schritt'}
LANG = 'āēīōūȳĀĒĪŌŪăĕĭŏŭěĚ'
def pieces(s): return re.findall(r'\w+', s)
def lat(w): return any(c in LANG for c in w)
# Laengenzeichen: Wortstuecke aus altem Regeltext (F8) und regel_alt, die im neuen fehlen
dev = {}
for i in ids:
    new = set(p.lower() for p in pieces(S9[i]['regel']))
    refs = [S8[i]['regel'], S9[i].get('regel_alt', '')] + ([S9[i]['regel_alt_f7']] if 'regel_alt_f7' in S9[i] else [])
    miss = sorted({p for r in refs for p in set(pieces(r)) if lat(p) and p.lower() not in new})
    if miss: dev[i] = miss
R['laengen_fehlen_im_neuen_text'] = dev
# neue lateinische Formen mit Laengenzeichen im neuen Text, die weder im alten Text noch in formen/buchbeispiele/regel_alt/text stehen
neu_formen = {}
for i in ids:
    quelle = ' '.join([S8[i]['regel'], S9[i].get('regel_alt', ''), S9[i].get('regel_alt_f7', ''), json.dumps(S9[i].get('formen', ''), ensure_ascii=False), json.dumps(S9[i].get('buchbeispiele', ''), ensure_ascii=False), S9[i].get('text', '') or ''])
    qs = set(p.lower() for p in pieces(quelle))
    m = sorted({p for p in pieces(S9[i]['regel']) if lat(p) and p.lower() not in qs})
    if m: neu_formen[i] = m
R['neue_formen_mit_laengenzeichen'] = neu_formen
R['hatschek_neu'] = [i for i in ids if 'ě' in S9[i]['regel']]
# Abstand
dist = collections.Counter(); nah = []; fehl = []
for i, x in S9.items():
    ref = x.get('regel_alt')
    if ref is not None:
        w = abstand(ref, x['regel'])
        if w != x['regel_abstand_wert'] or klasse(w) != x['regel_abstand']: fehl.append((i, w, x['regel_abstand_wert']))
    dist[x['regel_abstand']] += 1
    if x['regel_abstand_wert'] >= 55: nah.append((i, x['regel_abstand_wert']))
R['abstand_verteilung'] = dict(dist); R['abstand_nah_ab_55'] = nah; R['abstand_fehler'] = fehl
vgl = {i: (S8[i]['regel_abstand_wert'], S9[i]['regel_abstand_wert']) for i in ids if 'regel_abstand_wert' in S9[i]}
R['abstand_geaenderte_hoechst'] = max(v[1] for v in vgl.values()); R['abstand_vergleich_f8_f9'] = vgl
# Teilkarten
formfehl = {}; ueber = []; ges = 0
for i, x in S9.items():
    if 'teilkarten' not in x: continue
    ks = x['teilkarten']; ges += len(ks)
    tset = set(p.lower() for p in pieces(' '.join(k['text'] for k in ks)))
    miss = sorted({p for p in pieces(x['regel']) if lat(p) and p.lower() not in tset})
    if miss: formfehl[i] = miss
    for k in ks:
        n = len(k['text'].split())
        if n > 90: ueber.append((i, k['nr'], n))
R['teilkarten_anzahl'] = ges; R['teilkarten_formen_fehlend'] = formfehl; R['teilkarten_ueber_90'] = ueber
R['teilkarten_wortzahl_geaendert'] = {i: [[len(k['text'].split()) for k in S8[i]['teilkarten']], [len(k['text'].split()) for k in S9[i]['teilkarten']]] for i in ids if 'teilkarten' in S9[i] and S8[i]['teilkarten'] != S9[i]['teilkarten']}
# Restverweise
PAT = [('S.<Zahl>', r'\bS\.\s?\d+'), ('Seite <Zahl>', r'\bSeite\s\d+'), ('Ü<Zahl>', r'\bÜ\s?\d+[a-z]?'), ('Üb', r'\bÜb\b|\bÜb\d'), ('T<Zahl>', r'\bT\d+(\.\d+)*'), ('Kasten', r'Kasten'),
       ('Tabelle', r'Tabelle'), ('L<Zahl> G', r'\bL\d+\s?G'), ('siehe G<Zahl>', r'siehe G\d'), ('Grafik/Bild', r'Grafik|\bBild\b|Zum Bild'), ('Rubrik', r'Rubrik'), ('Randhinweis/-merksatz', r'Randhinweis|Randmerksatz|Randmerkteil'), ('im Buch', r'im Buch'), ('Verweis', r'\bVerweis\b'),
       ('Formen-Verweis', r'[uU]nter „?Formen|[sS]iehe (auch )?Formen|(steht|stehen) unter Formen|In den Formen|Die Formen (zeigen|ordnen|stellen)')]
rest = collections.defaultdict(list); tkrest = collections.defaultdict(list)
for i, x in S9.items():
    for nm, p in PAT:
        for m in re.finditer(p, x['regel']):
            rest[i].append((nm, x['regel'][max(0, m.start() - 30):m.end() + 30].replace('\n', ' ')))
    for k in x.get('teilkarten', []):
        for nm, p in PAT:
            for m in re.finditer(p, k['text']):
                tkrest[i + '#' + str(k['nr'])].append((nm, k['text'][max(0, m.start() - 30):m.end() + 30].replace('\n', ' ')))
FAL = {('G-B1-L23-G1F', 'Grafik/Bild')}
R['restverweise_zaehlung'] = dict(collections.Counter(nm for v in rest.values() for nm, _ in v))
R['restverweise_ohne_formen'] = {i: [t for t in v if t[0] != 'Formen-Verweis' and (i, t[0]) not in FAL] for i, v in rest.items() if any(t[0] != 'Formen-Verweis' and (i, t[0]) not in FAL for t in v)}
R['restverweise_teilkarten_ohne_formen'] = {i: [t for t in v if t[0] != 'Formen-Verweis' and (i.split('#')[0], t[0]) not in FAL] for i, v in tkrest.items() if any(t[0] != 'Formen-Verweis' and (i.split('#')[0], t[0]) not in FAL for t in v)}
# Restverweise nur in den 52 geaenderten Schritten (Muster der F10/F11-Suche, ohne Formen)
R['restverweise_in_geaenderten'] = {i: v for i, v in R['restverweise_ohne_formen'].items() if i in ids}
# verweist_auf: nur existierende Kennungen
alle = {x['id'] for x in L9}
R['verweist_auf_unbekannt'] = [(i, v) for i, x in S9.items() for v in x.get('verweist_auf', []) if v not in alle]
R['verweist_auf_anzahl'] = sum(1 for x in S9.values() if 'verweist_auf' in x)
json.dump(R, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in R.items() if k not in ('abstand_vergleich_f8_f9',)}, ensure_ascii=False, indent=1))
