import json, re, collections, sys
sys.path.insert(0, '/home/claude/skripte/kernwortschatz')
BASE = '/home/claude/skripte/kernwortschatz/'
# Wiederverwendung der Funktionen/Daten aus abgleich_dcc (läuft beim Import)
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import abgleich_dcc as A
norm, ours, idx, dcc = A.norm, A.ours, A.idx, A.dcc
by_id = {o['lemma_id']: o for o in ours}

def inf_keys(tok):
    return {norm(tok)}

# ---- Listen einlesen ----
def parse_simple(tokens):
    out = []
    for t in tokens:
        t = t.strip()
        if not t: continue
        keys = set()
        for part in re.split(r'/', t):
            part = part.strip().lstrip('-')
            if part: keys.add(norm(part))
        out.append({'head': t, 'keys': keys})
    return out

rlp = []
for line in open(BASE + 'rlp500.txt', encoding='utf8'):
    n, h = line.strip().split(' ', 1)
    e = parse_simple([h])[0]; e['rank'] = int(n); rlp.append(e)
kt = open(BASE + 'kws900.txt', encoding='utf8').read().split()
kt2 = []
i = 0
while i < len(kt):
    if kt[i] == 'rēs' and i + 1 < len(kt) and kt[i + 1] == 'publica':
        kt2.append('rēs publica'); i += 2
    else:
        kt2.append(kt[i]); i += 1
kws = parse_simple(kt2)
ocr = parse_simple(open(BASE + 'ocr_as.txt', encoding='utf8').read().strip().split('|'))
for e in kws:
    if ' ' in e['head']: e['keys'] = {norm(e['head'].split()[0])}
# OCR: Verben stehen in 1. Sg. ohne Längen: für Abgleich mit Infinitiv-Schlüsseln der DCC/unser Seite ergänze Ableitungen
def ocr_inf(k):
    out = {k}
    if k.endswith('o'):
        s = k[:-1]
        out |= {s + 'are', s + 'ere', s + 'ire', s + 'ere'}
        if s.endswith('i'): out |= {s[:-1] + 'ere', s[:-1] + 'ire'}
    if k.endswith('or'):
        s = k[:-2]; out |= {s + 'ari', s + 'eri', s + 'i', s + 'iri'}
    return out
for e in ocr:
    ks = set()
    for k in e['keys']: ks |= ocr_inf(k)
    e['keys_ext'] = ks
    e['keys_core'] = set(e['keys'])
# für Abgleich gegen unsere Lemmata/DCC: OCR Eintrag passt, wenn core-Schlüssel (1.Sg./Nomen) in Zielschlüsseln ODER abgeleiteter Infinitiv

def match_keys_ocr(e, tgt):
    return bool(e['keys_core'] & tgt) or bool(e['keys_ext'] & tgt)

# ---- DCC-Lücken gegen andere Listen prüfen ----
def present(entry_keys, lst, ocr_mode=False):
    hits = []
    for e in lst:
        if ocr_mode:
            if match_keys_ocr(e, entry_keys): hits.append(e['head'])
        else:
            if e['keys'] & entry_keys: hits.append(e['head'])
    return hits

for d in dcc:
    ks = set(d['keys'])
    d['in_rlp'] = [h['rank'] for h in rlp if h['keys'] & ks]
    d['in_kws'] = [h['head'] for h in kws if h['keys'] & ks]
    d['in_ocr'] = [h['head'] for h in ocr if match_keys_ocr(h, ks)]

# Anzahl Listen je DCC-Eintrag (DCC selbst = 1)
for d in dcc:
    d['n_listen'] = 1 + bool(d['in_rlp']) + bool(d['in_kws']) + bool(d['in_ocr'])

# ---- Wörter aus anderen Listen, die nicht in DCC stehen, aber bei uns fehlen ----
dcc_keys = set()
for d in dcc: dcc_keys |= d['keys']
def ours_has(keys, ocr_mode=False):
    for k in keys:
        if k in idx: return True
    return False
def ours_has_ocr(e):
    return any(k in idx for k in e['keys_core'] | e['keys_ext'])

extra = {}   # key -> dict
def addextra(lname, h, keys, rank=None, found_ours=False):
    key = sorted(keys)[0]
    ex = extra.setdefault(key, {'keys': set(), 'heads': {}, 'listen': set()})
    ex['keys'] |= keys; ex['heads'][lname] = h; ex['listen'].add(lname)
    if rank: ex['rank_rlp'] = rank
for h in rlp:
    if not (h['keys'] & dcc_keys) and not ours_has(h['keys']): addextra('RLP-500', h['head'], h['keys'], h['rank'])
for h in kws:
    if not (h['keys'] & dcc_keys) and not ours_has(h['keys']): addextra('KWS-900', h['head'], h['keys'])
for h in ocr:
    ks = h['keys_core'] | h['keys_ext']
    if not (ks & dcc_keys) and not ours_has_ocr(h): addextra('OCR-AS', h['head'], h['keys_core'])
# Cluster zusammenführen über gemeinsame Schlüssel
cl = []
for k, ex in extra.items():
    for c in cl:
        if c['keys'] & ex['keys']:
            c['keys'] |= ex['keys']; c['heads'].update(ex['heads']); c['listen'] |= ex['listen']
            if 'rank_rlp' in ex: c['rank_rlp'] = ex['rank_rlp']
            break
    else:
        cl.append({'keys': set(ex['keys']), 'heads': dict(ex['heads']), 'listen': set(ex['listen']), **({'rank_rlp': ex['rank_rlp']} if 'rank_rlp' in ex else {})})
cl.sort(key=lambda c: (-len(c['listen']), c.get('rank_rlp', 9999)))

# ---- Abdeckung: Zuordnung unsere Lemmata <-> Listen ----
matched_ids_dcc = {d['treffer'] for d in dcc if d['treffer']}
def band_of(d):
    return by_id[d['treffer']]['band'] if d['treffer'] else None

def cov_table(rows_with_band, ns):
    res = {}
    for n in ns:
        sub = [r for r in rows_with_band if r[0] <= n]
        tot = len(sub)
        res[n] = {'eintraege_gelesen': tot,
                  'band1': sum(1 for r in sub if r[1] is not None and r[1] <= 1),
                  'band2': sum(1 for r in sub if r[1] is not None and r[1] <= 2),
                  'band3': sum(1 for r in sub if r[1] is not None and r[1] <= 3)}
    return res
dcc_rows = [(d['rank'], band_of(d)) for d in dcc]
cov_dcc = cov_table(dcc_rows, [100, 200, 300, 500, 1000])
def best_band(keys, ocr=False):
    c = []
    for k in keys:
        for o in idx.get(k, []): c.append(o['band'])
    return min(c) if c else None
rlp_rows = [(h['rank'], best_band(h['keys'])) for h in rlp]
cov_rlp = cov_table(rlp_rows, [100, 300, 500])
kws_rows = [(1, best_band(h['keys'])) for h in kws]
cov_kws = cov_table(kws_rows, [1])
ocr_rows = [(1, best_band(h['keys_core'] | h['keys_ext'])) for h in ocr]
cov_ocr = cov_table(ocr_rows, [1])

# nicht gefundene RLP-/KWS-/OCR-Wörter
miss_rlp = [(h['rank'], h['head']) for h in rlp if best_band(h['keys']) is None]
miss_kws = [h['head'] for h in kws if best_band(h['keys']) is None]
miss_ocr = [h['head'] for h in ocr if best_band(h['keys_core'] | h['keys_ext']) is None]

# ---- 3c: Adeamus-Lemmata in keiner Liste ----
in_dcc = set(matched_ids_dcc)
in_other = set()
for h in rlp:
    for k in h['keys']:
        for o in idx.get(k, []): in_other.add(o['lemma_id'])
for h in kws:
    for k in h['keys']:
        for o in idx.get(k, []): in_other.add(o['lemma_id'])
for h in ocr:
    for k in h['keys_core'] | h['keys_ext']:
        for o in idx.get(k, []): in_other.add(o['lemma_id'])
# Alias: parentes etc.
no_list = [o for o in ours if o['lemma_id'] not in in_dcc and o['lemma_id'] not in in_other]
no_dcc = [o for o in ours if o['lemma_id'] not in in_dcc]
cnt_no_list = collections.Counter(o['band'] for o in no_list)
cnt_no_dcc = collections.Counter(o['band'] for o in no_dcc)
cnt_all = collections.Counter(o['band'] for o in ours)

# ---- 3d ----
late = [d for d in dcc if d['rank'] <= 200 and d['treffer'] and band_of(d) == 3]
late_b2 = [d for d in dcc if d['rank'] <= 200 and d['treffer'] and band_of(d) == 2]
late_all = [(d['rank'], d['headword'].split()[0], by_id[d['treffer']]['band'], by_id[d['treffer']]['lektion']) for d in dcc if d['rank'] <= 300 and d['treffer'] and band_of(d) >= 2]

res = dict(cov_dcc=cov_dcc, cov_rlp=cov_rlp, cov_kws=cov_kws, cov_ocr=cov_ocr,
           n_dcc=len(dcc), n_rlp=len(rlp), n_kws=len(kws), n_ocr=len(ocr),
           miss_rlp=miss_rlp, miss_kws=miss_kws, miss_ocr=miss_ocr,
           cnt_no_list=dict(cnt_no_list), cnt_no_dcc=dict(cnt_no_dcc), cnt_all=dict(cnt_all),
           late=[(d['rank'], d['headword'].split()[0], d['treffer'], by_id[d['treffer']]['lektion']) for d in late],
           late_b2=[(d['rank'], d['headword'].split()[0], d['treffer']) for d in late_b2],
           late_all=late_all)
print(json.dumps({k: v for k, v in res.items() if k in ('cov_dcc','cov_rlp','cov_kws','cov_ocr','n_dcc','n_rlp','n_kws','n_ocr','cnt_no_list','cnt_no_dcc','cnt_all')}, ensure_ascii=False, indent=1))
print('miss_rlp', len(miss_rlp), miss_rlp[:80])
print('miss_kws', len(miss_kws), miss_kws[:80])
print('miss_ocr', len(miss_ocr), miss_ocr[:80])
print('late(<=200,band3)', res['late'])
print('extra clusters', len(cl), [(sorted(c['heads'].items()), len(c['listen'])) for c in cl[:25]])
import pickle
pickle.dump(dict(dcc=dcc, rlp=rlp, kws=kws, ocr=ocr, cl=cl, res=res, no_list=[o['lemma_id'] for o in no_list], no_dcc=[o['lemma_id'] for o in no_dcc], in_other=list(in_other)), open(BASE + 'zwischen.pkl', 'wb'))
