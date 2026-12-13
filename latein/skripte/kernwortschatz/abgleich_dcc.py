import json, re, unicodedata, sys, collections

BASE = '/home/claude/skripte/kernwortschatz/'
LEM = '/home/claude/latein/bestand/lemmata.json'


def norm(s):
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = s.lower().replace('j', 'i').replace('v', 'u')
    s = re.sub(r'[^a-z]', '', s)
    return s


def inf_candidates(first, toks):
    """Infinitive-Kandidaten aus DCC-Verbeintrag (1. Sg. + Folgetokens)."""
    out = set()
    s1 = first[:-1] if first.endswith(('ō', 'o')) else first
    stems = {s1}
    if s1.endswith(('e', 'i', 'ē')):
        stems.add(s1[:-1])
    for t in toks:
        t = t.strip(',;')
        if not t:
            continue
        if t.startswith('-'):
            core = t[1:]
            if core in ('āre', 'ēre', 'īre', 'ere', 'ārī', 'ērī', 'īrī', 'ī'):
                for st in stems:
                    out.add(st + core)
                continue
            for end in ('re', 'rī', 'ī'):
                if core.endswith(end):
                    c = core[:-len(end)]
                    break
            else:
                c = core
            for st in stems:
                # längster Überlapp
                for k in range(len(c), -1, -1):
                    if st.endswith(c[:k]) or k == 0:
                        out.add(st[:len(st) - k] + core)
                        break
        elif t.endswith(('re', 'rī')) and len(t) > 3:
            out.add(t)
    return out


def ours_1sg(inf, angabe):
    keys = set()
    parts = [p.strip() for p in re.split(r'[,;]', angabe)]
    if len(parts) > 1 and parts[1] and not parts[1].startswith('-') and ' ' not in parts[1]:
        keys.add(parts[1])
    b = inf
    if inf.endswith('āre'):
        keys.add(b[:-3] + 'ō')
    elif inf.endswith('ēre'):
        keys.add(b[:-3] + 'eō')
    elif inf.endswith('īre'):
        keys.add(b[:-3] + 'iō')
    elif inf.endswith('ere'):
        keys.add(b[:-3] + 'ō'); keys.add(b[:-3] + 'iō')
    elif inf.endswith('ārī'):
        keys.add(b[:-3] + 'or')
    elif inf.endswith('ērī'):
        keys.add(b[:-3] + 'eor')
    elif inf.endswith('ī'):
        keys.add(b[:-1] + 'or'); keys.add(b[:-1] + 'ior')
    return keys


def pos_ok(dpos, wa):
    m = {'Noun': ('substantiv', 'mehrwortausdruck'),
         'Verb': ('verb',),
         'Adjective': ('adjektiv', 'numerale', 'pronomen'),
         'Adverb': ('adverb', 'partikel', 'konjunktion', 'subjunktion', 'adverb/praeposition', 'praeposition'),
         'Preposition': ('praeposition', 'adverb/praeposition', 'adverb'),
         'Conjunction': ('konjunktion', 'subjunktion', 'partikel', 'adverb'),
         'Pronoun': ('pronomen', 'adjektiv')}
    return any(wa.startswith(x) for x in m.get(dpos, ()))


# ---------- unsere Lemmata ----------
L = json.load(open(LEM, encoding='utf8'))['lemmata']
ours = []
for l in L:
    keys = set()
    g = l['grundform']
    ang = l['stammformen_voll']['angabe']
    if l['wortart'].startswith('verb'):
        keys.add(norm(g))
        for k in ours_1sg(g, ang):
            keys.add(norm(k))
        for p in re.split(r'[,;]', ang)[:2]:
            p = p.strip()
            if p and ' ' not in p and not p.startswith('-'):
                keys.add(norm(p))
        for a in l['auftreten']:
            first_line = a['buch_latein'].split('\n')[0]
            for p in re.split(r'[,;]', first_line)[:2]:
                p = p.strip().split(' ')[0]
                if p and not p.startswith('-'):
                    keys.add(norm(p))
    else:
        for part in re.split(r'[/,]', g):
            part = part.strip()
            for w in part.split(' '):
                pass
            keys.add(norm(part.split(' ')[0]))
        if '/' in g:
            for part in g.split('/'):
                keys.add(norm(part.split(' ')[0]))
        keys.add(norm(ang.split(',')[0].split(' ')[0]))
        for a in l['auftreten']:
            h = re.split(r'[,;\n]', a['buch_latein'])[0].strip().split(' ')[0]
            keys.add(norm(h))
        # Pronomen/Mehrwort: alle ersten Wörter durch Komma getrennt
        if l['wortart'] in ('pronomen', 'mehrwortausdruck'):
            for part in re.split(r'[,]', ang):
                keys.add(norm(part.strip().split(' ')[0]))
    # Plural-/Nebenformen als Varianten (nur Zusatzschlüssel)
    for k in list(keys):
        if k.endswith('i') and l['wortart'] in ('adjektiv','pronomen'):
            keys.add(k[:-1]+'us')
        if k.endswith('a') and '(Pl.)' in ang:
            keys.add(k[:-1]+'um')
        if k.endswith('ae') and '(Pl.)' in ang:
            keys.add(k[:-2]+'a')
        if k.endswith('es') and '(Pl.)' in ang:
            keys.add(k[:-2]+'is')
    if '/' in g and l['wortart'].startswith('verb'):
        for part in g.split('/'):
            keys.add(norm(part))
    for a in l['auftreten']:
        if '/' in a['buch_latein'].split('\n')[0] and l['wortart'].startswith('verb'):
            for part in re.split(r'[/\s]+', a['buch_latein'].split('\n')[0]):
                keys.add(norm(part))
    keys.discard('')
    raw=set(x.strip(',;').lower() for x in re.split(r'[/\s]+', g))
    ours.append({'raw': raw, 'lemma_id': l['lemma_id'], 'grundform': g, 'wortart': l['wortart'],
                 'band': l['erste_einfuehrung']['band'], 'lektion': l['erste_einfuehrung']['lektion'],
                 'keys': keys, 'deutsch': [b['deutsch'] for b in l['bedeutungen_gesamt']]})
idx = collections.defaultdict(list)
for o in ours:
    for k in o['keys']:
        idx[k].append(o)

# ---------- DCC ----------
dcc = []
for line in open(BASE + 'dcc_roh.tsv', encoding='utf8'):
    p = line.rstrip('\n').split('|')
    if len(p) < 4 or not p[3].strip():
        continue
    head, pos, eng, rank = p[0], p[1], p[2], int(p[3])
    h = head.replace(':', '').strip()
    keys = set()
    # mehrere Stichwörter
    segs = re.split(r';|\sor\s|,\s(?=[a-zāēīōūăĕĭŏŭ]+(?:\s|$))|/', h)
    first_seg = True
    for seg in re.split(r';| or |/', h):
        seg = seg.strip()
        toks = seg.split()
        if not toks:
            continue
        if pos == 'Verb':
            first = toks[0].strip(',')
            keys.add(norm(first))
            for c in inf_candidates(first, toks[1:]):
                keys.add(norm(c))
            for t in toks[1:]:
                t = t.strip(',')
                if t.endswith(('re', 'rī')) and not t.startswith('-') and len(t) > 3:
                    keys.add(norm(t))
            # inquam, inquis...
            for t in toks:
                if ',' in seg and pos == 'Verb':
                    pass
        else:
            keys.add(norm(toks[0].strip(',')))
            if ',' in seg:
                for part in seg.split(','):
                    pt = part.strip().split(' ')
                    if pt and pt[0] and not pt[0].startswith('-') and not pt[0].startswith('('):
                        keys.add(norm(pt[0]))
            if pos in ('Pronoun',) and len(toks) > 1:
                pass
    # Sonderfälle
    if head.startswith('ā ab abs'):
        keys |= {'a', 'ab', 'abs'}
    if head.startswith('ex, ē'):
        keys |= {'ex', 'e'}
    if head.startswith('sum esse'):
        keys |= {'esse', 'sum'}
    if head.startswith('fore'):
        keys |= {'fore', 'esse'}
    if head.startswith('quisquam'):
        keys |= {'quisquam'}
    if head.startswith('ne (enclitic)'):
        keys |= {'ne'}
    if head.startswith('sui sibi'):
        keys |= {'se','sui','sese'}
    if head.startswith('vīs f.'):
        keys |= {'uis'}
    keys -= {'', 'f', 'm', 'n', 'pl', 'indecl', 'ntis'}
    keys = {k for k in keys if len(k) > 1 or k in ('a','e')}
    dcc.append({'headword': head, 'pos': pos, 'eng': eng, 'rank': rank, 'keys': keys})
dcc.sort(key=lambda d: d['rank'])

ALIAS = {'parēns': 'L-parentes', 'castrum': 'L-castra', 'īnferus': 'L-inferi', 'aedēs': 'L-aedis'}
matched = {}
dcc_by_ours = collections.defaultdict(list)
for d in dcc:
    cands = {}
    for k in d['keys']:
        for o in idx.get(k, []):
            cands[o['lemma_id']] = o
    cl = list(cands.values())
    al = ALIAS.get(d['headword'].split()[0])
    if al and not any(o['lemma_id']==al for o in cl):
        o = [x for x in ours if x['lemma_id']==al]
        if o:
            cl = o
            d['alias'] = True
    if not cl:
        d['treffer'] = None
        continue
    good = [o for o in cl if pos_ok(d['pos'], o['wortart'])]
    pool = good if good else cl
    draws = set(t.strip(',;.').lower() for t in d['headword'].split())
    best = min(pool, key=lambda o: (0 if (draws & o['raw']) else 1, o['band'], o['lektion']))
    d['treffer'] = best['lemma_id']
    d['treffer_pos_abweichend'] = not good
    d['treffer_mehrdeutig'] = len(cl) > 1
    d['alle_kandidaten'] = [o['lemma_id'] for o in cl]
    dcc_by_ours[best['lemma_id']].append(d['rank'])

# Ausgabe
res = {'dcc': [{k: (sorted(v) if isinstance(v, set) else v) for k, v in d.items()} for d in dcc]}
json.dump(res, open(BASE + 'dcc_abgleich_zwischen.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
miss = [d for d in dcc if d['treffer'] is None]
print('DCC Eintraege', len(dcc), 'ohne Treffer', len(miss))
print('mit POS-Abweichung', sum(1 for d in dcc if d.get('treffer_pos_abweichend')))
print('mehrdeutig', sum(1 for d in dcc if d.get('treffer_mehrdeutig')))
for d in miss[:200]:
    print(d['rank'], d['headword'], '|', d['pos'], '|', d['eng'][:40], '|', sorted(d['keys'])[:4])
