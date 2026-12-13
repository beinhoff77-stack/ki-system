# -*- coding: utf-8 -*-
"""Fassung 8: Pruefungen. Schreibt pruefung.json (Rohergebnisse fuer das Protokoll)."""
import json, re, hashlib, collections, sys
sys.path.insert(0, '/home/claude/skripte/feinarbeit10/f8')
from mass import abstand, klasse
B = '/home/claude/latein/bestand/'
OUT = '/home/claude/skripte/feinarbeit10/f8/pruefung.json'
R = {}
def lade(p): return json.load(open(p, encoding='utf-8'))
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
L7, L8 = lade(B + 'alt_v7/lernziele.json'), lade(B + 'lernziele.json')
log = lade('/home/claude/skripte/feinarbeit10/f8/bau_log.json')
# ---- 1 Summen, Kennungen, Byte-Gleichheit ----
def summ(lz):
    c = collections.Counter(x['typ'] for x in lz)
    return {'eintraege': len(lz), 'schritt': c['schritt'], 'kann': c['kann'], 'wortschatz': c['wortschatz']}
R['summen_f7'], R['summen_f8'] = summ(L7), summ(L8)
R['summen_ok'] = R['summen_f7'] == R['summen_f8'] and R['summen_f8'] == {'eintraege': 768, 'schritt': 205, 'kann': 496, 'wortschatz': 67}
R['kennungen_gleich_und_reihenfolge'] = [x.get('id') for x in L7] == [x.get('id') for x in L8]
R['bytegleich'] = {f: sha(B + f) == sha(B + 'alt_v7/' + f) for f in ('lemmata.json', 'woerter.json')}
R['sha256_anfang'] = {f: sha(B + f)[:16] for f in ('lernziele.json', 'lemmata.json', 'woerter.json')}
R['sha256_f7_lernziele'] = sha(B + 'alt_v7/lernziele.json')[:16]
# ---- 2 Feld-Diff ----
OK = {'regel', 'regel_alt', 'regel_alt_f7', 'regel_stand', 'regel_abstand', 'regel_abstand_wert', 'regel_offen', 'regel_offen_hinweis', 'teilkarten', 'teilkarten_stand', 'teilkarten_hinweis'}
cnt = collections.Counter(); ent = 0; verst = []; geaend_ids = []
for a, b in zip(L7, L8):
    f = sorted(k for k in set(a) | set(b) if a.get(k, '<fehlt>') != b.get(k, '<fehlt>'))
    if f:
        ent += 1; geaend_ids.append(a['id'])
        for k in f: cnt[k] += 1
        if a['typ'] != 'schritt' or not set(f) <= OK: verst.append((a['id'], f))
R['diff'] = {'geaenderte_eintraege': ent, 'je_feld': dict(cnt), 'verstoesse': verst}
R['diff_ids_gleich_bau'] = sorted(geaend_ids) == sorted(log['regeln'].keys())
S7 = {x['id']: x for x in L7 if x['typ'] == 'schritt'}
S8 = {x['id']: x for x in L8 if x['typ'] == 'schritt'}
# ---- 3 Laengenzeichen ----
LANG = 'āēīōūȳĀĒĪŌŪăĕĭŏŭěĚ'
def pieces(s): return re.findall(r'\w+', s)
def lat(w): return any(c in LANG for c in w)
dev = {}
for i in geaend_ids:
    neuset = set(p.lower() for p in pieces(S8[i]['regel']))
    refs = [S8[i]['regel_alt']] + ([S8[i]['regel_alt_f7']] if 'regel_alt_f7' in S8[i] else [])
    miss = set()
    for r in refs:
        for p in set(pieces(r)):
            if lat(p) and p.lower() not in neuset: miss.add(p)
    if miss: dev[i] = sorted(miss)
ERLAUBT = {'G-B2-L38-G1S': ['orāvērunt'], }
def erlaubt(i, p):
    if i == 'G-B2-L38-G1S' and p.lower() == 'orāvērunt': return 'ōrāvērunt freigegeben (1782)'
    if 'ě' in p.lower(): return 'ě (Hatschek) -> ĕ'
    if p == 'ī' and i in ('G-B1-L04-G2F','G-B1-L23-G1F','G-B2-L36-G1F','G-B2-L48-WH2F'): return 'Bezeichnung „(ī)“ durch „mit kurzem i“ ersetzt (deutsche Bezeichnung)'
    return ''
R['laengen_abweichungen'] = {i: [(p, erlaubt(i, p)) for p in m] for i, m in dev.items()}
R['laengen_unerlaubt'] = {i: [p for p in m if not erlaubt(i, p)] for i, m in dev.items() if [p for p in m if not erlaubt(i, p)]}
R['kein_hatschek_im_neuen_regeltext'] = [i for i in geaend_ids if 'ě' in S8[i]['regel']]
R['bezeichnung_ī_im_neuen_regeltext'] = [i for i in geaend_ids if re.search(r'\(ī\)|kons\. Konj[^ ]* mit ī|mit ī\b', S8[i]['regel'])]
# Hatschek in anderen Feldern (Bestand), nur melden
fund = []
for x in L8:
    if x['typ'] != 'schritt': continue
    for fld in ('regel', 'regel_alt', 'regel_alt_f7', 'formen', 'buchbeispiele', 'text'):
        v = x.get(fld)
        s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False) if v else ''
        if 'ě' in s: fund.append((x['id'], fld, x['band']))
R['hatschek_fundstellen'] = fund
# ---- 4 Abstand ----
dist = collections.Counter(); nah = []; fehl = []
for i, x in S8.items():
    if 'regel_abstand' not in x: fehl.append(i); continue
    ref = x.get('regel_alt')
    if ref is not None:
        w = abstand(ref, x['regel'])
        if w != x['regel_abstand_wert'] or klasse(w) != x['regel_abstand']: fehl.append((i, 'wert'))
    dist[x['regel_abstand']] += 1
    if x['regel_abstand_wert'] >= 55: nah.append((i, x['regel_abstand_wert']))
R['abstand_verteilung'] = dict(dist); R['abstand_nah_ab_55'] = nah; R['abstand_fehler'] = fehl
neu_w = [S8[i]['regel_abstand_wert'] for i in geaend_ids]
R['abstand_94_hoechst'] = max(neu_w); R['abstand_94_mittel'] = round(sum(neu_w) / len(neu_w), 1)
R['abstand_nicht_geaendert_hoechst'] = max(S8[i]['regel_abstand_wert'] for i in S8 if i not in geaend_ids and 'regel_abstand_wert' in S8[i])
# ---- 5 Teilkarten ----
tk = {}; ueber = []; formfehl = {}; kein_zu_lang = []
for i, x in S8.items():
    if 'teilkarten' not in x: continue
    ks = x['teilkarten']
    alle = ' '.join(k['text'] for k in ks)
    tset = set(p.lower() for p in pieces(alle))
    miss = sorted(set(p for p in pieces(x['regel']) if lat(p) and p.lower() not in tset))
    if miss: formfehl[i] = miss
    for k in ks:
        n = len(k['text'].split())
        if n > 90: ueber.append((i, k['nr'], n))
    if 'zu_lang_teilen' in x['regel_offen']: kein_zu_lang.append(i)
    tk[i] = {'karten': len(ks), 'woerter': [len(k['text'].split()) for k in ks], 'gesamt_regel': len(x['regel'].split())}
R['teilkarten_schritte'] = len(tk); R['teilkarten_anzahl'] = sum(v['karten'] for v in tk.values())
R['teilkarten_formen_fehlend'] = formfehl; R['teilkarten_ueber_90'] = ueber
R['teilkarten_zu_lang_noch_offen'] = kein_zu_lang
R['teilkarten_darstellung_tabelle'] = sum(1 for x in S8.values() for k in x.get('teilkarten', []) if k.get('darstellung') == 'tabelle')
R['teilkarten_details'] = tk
R['zu_lang_teilen_rest'] = [i for i, x in S8.items() if 'zu_lang_teilen' in x.get('regel_offen', [])]
# ---- 6 Restverweise ----
PAT = [('S.<Zahl>', r'\bS\.\s?\d+'), ('Ü<Zahl>', r'\bÜ\s?\d+[a-z]?'), ('Üb', r'\bÜb\b|\bÜb\d'), ('T<Zahl>', r'\bT\d+(\.\d+)*'), ('Kasten', r'Kasten'),
       ('(Tabelle)', r'\(Tabelle'), ('siehe Tabelle', r'[sS]iehe Tabelle'), ('Tabelle', r'Tabelle'), ('L<Zahl> G', r'\bL\d+\s?G'), ('Grafik/Bild', r'Grafik|\bBild\b|Zum Bild'),
       ('siehe/unter Formen', r'unter Formen|siehe Formen|Siehe Formen|Siehe auch Formen|siehe auch Formen|steht unter Formen|stehen unter Formen'), ('Randhinweis/-merksatz', r'Randhinweis|Randmerksatz')]
rest = collections.defaultdict(list)
for i, x in S8.items():
    for nm, p in PAT:
        for m in re.finditer(p, x['regel']):
            a = max(0, m.start() - 30); b = min(len(x['regel']), m.end() + 30)
            rest[i].append((nm, x['regel'][a:b].replace('\n', ' ')))
tkrest = collections.defaultdict(list)
for i, x in S8.items():
    for k in x.get('teilkarten', []):
        for nm, p in PAT:
            if nm in ('siehe/unter Formen', 'Randhinweis/-merksatz'): continue
            for m in re.finditer(p, k['text']):
                tkrest[i + '#' + str(k['nr'])].append((nm, k['text'][max(0, m.start() - 30):m.end() + 30].replace('\n', ' ')))
R['restverweise_regel'] = {i: v for i, v in rest.items()}
R['restverweise_teilkarten'] = {i: v for i, v in tkrest.items()}
cnts = collections.Counter(nm for v in rest.values() for nm, _ in v)
R['restverweise_zaehlung'] = dict(cnts)
R['restverweise_schritte_ohne_formen'] = sorted(i for i, v in rest.items() if any(nm not in ('siehe/unter Formen', 'Randhinweis/-merksatz') for nm, _ in v))
json.dump(R, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps({k: R[k] for k in ('summen_ok', 'kennungen_gleich_und_reihenfolge', 'bytegleich', 'diff', 'diff_ids_gleich_bau', 'laengen_abweichungen', 'laengen_unerlaubt', 'kein_hatschek_im_neuen_regeltext', 'bezeichnung_ī_im_neuen_regeltext', 'hatschek_fundstellen', 'abstand_verteilung', 'abstand_nah_ab_55', 'abstand_fehler', 'abstand_94_hoechst', 'abstand_94_mittel', 'teilkarten_schritte', 'teilkarten_anzahl', 'teilkarten_formen_fehlend', 'teilkarten_ueber_90', 'teilkarten_zu_lang_noch_offen', 'zu_lang_teilen_rest', 'restverweise_zaehlung')}, ensure_ascii=False, indent=1))
