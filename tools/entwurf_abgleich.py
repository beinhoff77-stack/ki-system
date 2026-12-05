#!/usr/bin/env python3
"""Lese-Abgleich: Entwurfs-Fluege gegen freigegebene Themen (nur lesend).
Aufruf: python3 -I tools/entwurf_abgleich.py inhalte  -> schreibt Rohdaten nach inhalte/plan/entwurf-fluege-abgleich-roh.json
"""
import json, glob, os, re, sys, math, collections

ROOT = sys.argv[1] if len(sys.argv) > 1 else 'inhalte'
ENTWURF = ("gleichungen.reinquadratisch groessen.verhaeltnisse funktionen.transformation funktionen.folgen "
           "abbildungen.vektoren finanzen.zinseszins funktionen.umkehr funktionen.scharen stochastik.bedingt "
           "mengen.grundbegriffe").split()

def norm(t):
    t = re.sub(r'\s+', ' ', str(t).lower()).strip()
    return t

def masked(t):
    t = norm(t)
    t = re.sub(r'\d+([.,]\d+)?', '#', t)
    return t

def toks(t):
    return [w for w in re.findall(r'[a-zäöüß#]{3,}', masked(t))]

def frage(a):
    f = a.get('f')
    if isinstance(f, dict):
        return f.get('text', '') or ''
    return str(f or '')

themen = {}
for p in sorted(glob.glob(os.path.join(ROOT, 'themen', '*.json'))):
    d = json.load(open(p, encoding='utf-8'))
    themen[d['thema_schluessel']] = d

frei = [k for k in themen if k not in ENTWURF and themen[k]['aufgaben']]

# Index freigegebene Aufgaben
exact = collections.defaultdict(list)    # normierte Frage -> [(thema, etappe)]
mask = collections.defaultdict(list)     # Zahlen maskiert
etappe_docs = {}                          # (thema, lernziel) -> Tokenliste
etappe_meta = {}
for k in frei:
    d = themen[k]
    tit = {e['lernziel']: e for e in d['inhalt']['etappen']}
    by = collections.defaultdict(list)
    for a in d['aufgaben']:
        q = frage(a)
        exact[norm(q)].append((k, a['l']))
        mask[masked(q)].append((k, a['l']))
        by[a['l']].append(q)
    for t, qs in by.items():
        e = tit.get(t, {})
        doc = toks(' '.join(qs)) + toks(e.get('titel', '')) * 3 + toks(e.get('regel', '')) * 2
        etappe_docs[(k, t)] = doc
        etappe_meta[(k, t)] = {'titel': e.get('titel', ''), 'n': len(qs)}

df = collections.Counter()
for doc in etappe_docs.values():
    df.update(set(doc))
N = len(etappe_docs)
def vec(doc):
    c = collections.Counter(doc)
    return {w: (1 + math.log(n)) * math.log(N / (1 + df.get(w, 0)) + 1) for w, n in c.items()}
def cos(a, b):
    s = sum(a[w] * b.get(w, 0) for w in a)
    na = math.sqrt(sum(x * x for x in a.values())); nb = math.sqrt(sum(x * x for x in b.values()))
    return s / (na * nb) if na and nb else 0
vecs = {k: vec(v) for k, v in etappe_docs.items()}

# Schluesselvergleich (Etappen-Schluessel = lernziel) in freigegebenen Themen
key_idx = collections.defaultdict(set)
for (k, t) in etappe_docs: key_idx[t].add(k)
for k in frei:
    for e in themen[k]['inhalt']['etappen']: key_idx[e['lernziel']].add(k)

out = {'frei_themen': len(frei), 'etappen': []}
for s in ENTWURF:
    d = themen[s]
    ets = {e['lernziel']: e for e in d['inhalt']['etappen']}
    by = collections.defaultdict(list)
    for a in d['aufgaben']: by[a['l']].append(a)
    for l, e in ets.items():
        qs = [frage(a) for a in by[l]]
        ex = collections.Counter(); mk = collections.Counter(); exs = {}
        for q in qs:
            for hit in exact.get(norm(q), []): ex[hit] += 1; exs[hit] = q
            for hit in mask.get(masked(q), []): mk[hit] += 1
        v = vec(toks(' '.join(qs)) + toks(e['titel']) * 3 + toks(e.get('regel', '')) * 2)
        sims = sorted(((cos(v, vv), kk) for kk, vv in vecs.items()), reverse=True)[:6]
        out['etappen'].append({
            'thema': s, 'etappe': l, 'titel': e['titel'], 'n_aufgaben': len(qs),
            'n_verschiedene_fragen': len(set(norm(q) for q in qs)),
            'schluessel_in_frei': sorted(key_idx.get(l, [])),
            'exakt_gleiche_fragen': [{'thema': k[0], 'etappe': k[1], 'n': n, 'beispiel': exs[k][:140]} for k, n in ex.most_common()],
            'zahlenmaskiert_gleich': [{'thema': k[0], 'etappe': k[1], 'n': n} for k, n in mk.most_common(8)],
            'aehnlich_top6': [{'thema': kk[0], 'etappe': kk[1], 'titel': etappe_meta[kk]['titel'], 'cos': round(c, 3)} for c, kk in sims],
        })
json.dump(out, open(os.path.join(ROOT, 'plan', 'entwurf-fluege-abgleich-roh.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('freigegebene Themen mit Aufgaben:', len(frei), '| Entwurfs-Etappen:', len(out['etappen']))
print('mit Schluessel in frei:', sum(1 for x in out['etappen'] if x['schluessel_in_frei']))
print('mit wortgleichen Fragen:', sum(1 for x in out['etappen'] if x['exakt_gleiche_fragen']))
print('mit zahlenmaskiert gleichen:', sum(1 for x in out['etappen'] if x['zahlenmaskiert_gleich']))
