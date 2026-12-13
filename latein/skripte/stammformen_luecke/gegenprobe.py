# Gegenprobe: Bildung von Perfekt und PPP bei -āre/-īre-Verben im Bestand (nur Lesen, Zaehlen).
import json, collections, unicodedata
BASE = '/home/claude/latein'
gap = json.load(open(BASE + '/plan/formen_erzeugung/stammformen_luecke.json', encoding='utf-8'))
lem = json.load(open(BASE + '/bestand/lemmata.json', encoding='utf-8'))['lemmata']
E = gap['verben']['einzelfaelle']

def ohne_laenge(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn').lower()

def muster_perf(p):
    if p is None: return None
    q = ohne_laenge(p)
    if q.endswith('avi'): return '-avi (-āvī)'
    if q.endswith('ivi'): return '-ivi (-īvī)'
    if q.endswith('ii'): return '-iī'
    if q.endswith('ui'): return '-uī'
    if q.endswith('si'): return '-sī'
    if q.endswith('i'): return '-ī'
    return 'anderes'

def muster_ppp(p):
    if p is None: return None
    q = ohne_laenge(p)
    if q.endswith('atum'): return '-ātum'
    if q.endswith('itum'): return '-ītum'
    if q.endswith('tum') or q.endswith('sum'): return '-tum/-sum (anders)'
    return 'anderes'

def stamm_aus_angabe(a):
    teile = [t.strip() for t in a.split(',')]
    return teile

def cls(n):
    if n.endswith('āre') or n.endswith('are'): return '-āre'
    if n.endswith('īre') or n.endswith('ire'): return '-īre'
    return None

rows = []
seen = set()
for e in E:
    c = cls(e['nennform'])
    if not c: continue
    p = e['perfekt_quellen'][0][1] if e['perfekt_quellen'] else None
    pp = e['ppp_quellen'][0][1] if e['ppp_quellen'] else None
    rows.append(dict(kennung=e['lemma_id'], nennform=e['nennform'], klasse=c, status=e['status'],
                     perfekt=p, ppp=pp, quelle='gap'))
    seen.add(e['lemma_id'])

# Vollstaendige Stammformen aus lemmata.json (Angabe mit vier Teilen)
for e in lem:
    if e.get('wortart') != 'verb' or e['lemma_id'] in seen: continue
    c = cls(e['grundform'])
    if not c: continue
    teile = stamm_aus_angabe(e['stammformen_voll']['angabe'])
    if len(teile) >= 4:
        rows.append(dict(kennung=e['lemma_id'], nennform=e['grundform'], klasse=c,
                         status='lemmata_' + e['stammformen_voll']['stufe'],
                         perfekt=teile[2], ppp=teile[3].split(' ')[0], quelle='lemmata'))
        seen.add(e['lemma_id'])

print('Verben -āre/-īre gesamt mit Bestandsangabe:', len(rows))
for k in ('-āre', '-īre'):
    R = [r for r in rows if r['klasse'] == k]
    mp = collections.Counter(muster_perf(r['perfekt']) for r in R if r['perfekt'])
    mq = collections.Counter(muster_ppp(r['ppp']) for r in R if r['ppp'])
    print(k, 'mit Perfekt im Bestand:', sum(1 for r in R if r['perfekt']), dict(mp))
    print(k, 'mit PPP im Bestand:', sum(1 for r in R if r['ppp']), dict(mq))
    print(k, 'mit Perfekt UND PPP:', sum(1 for r in R if r['perfekt'] and r['ppp']))
print()
print('Liste Perfekt+PPP (Stammformen im Bestand):')
for r in sorted(rows, key=lambda r: (r['klasse'], r['kennung'])):
    if r['perfekt'] or r['ppp']:
        print('  %-18s %-8s %-18s perf=%-14s ppp=%-14s %s %s' % (r['kennung'], r['klasse'], r['nennform'], r['perfekt'], r['ppp'], muster_perf(r['perfekt']), muster_ppp(r['ppp'])))
json.dump(rows, open('/tmp/gegenprobe_rows.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
