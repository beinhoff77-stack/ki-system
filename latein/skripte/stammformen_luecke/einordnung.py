# Einordnung der 219 offenen Verben (stammformen_luecke). Nur Lesen, Zaehlen, Sortieren.
import json, re, collections, sys

BASE = '/home/claude/latein'
GAP = BASE + '/plan/formen_erzeugung/stammformen_luecke.json'
LEMMATA = BASE + '/bestand/lemmata.json'
LERN = BASE + '/bestand/lernziele.json'

gap = json.load(open(GAP, encoding='utf-8'))
lem = {e['lemma_id']: e for e in json.load(open(LEMMATA, encoding='utf-8'))['lemmata']}
lern = json.load(open(LERN, encoding='utf-8'))

E_all = gap['verben']['einzelfaelle']
OPEN = [e for e in E_all if e['status'] != 'geschlossen']
assert len(OPEN) == 219, len(OPEN)

IRREG = ('esse', 'posse', 'velle', 'nōlle', 'mālle', 'ōdisse', 'meminisse',
         'adesse', 'abesse', 'prōdesse', 'praeesse', 'interesse', 'dēesse', 'superesse')

def gruppe(n):
    if n.endswith(IRREG) or n.endswith(('esse', 'osse', 'isse', 'elle', 'ālle', 'ōlle')):
        return 'sonstige/unregelmaessig'
    if n.endswith('ārī'):
        return 'Deponens -ārī'
    if n.endswith('ērī') or n.endswith('erī'):
        return 'Deponens -ērī/-erī'
    if n.endswith('īrī'):
        return 'Deponens -īrī'
    if n.endswith('ī'):
        return 'Deponens -ī (kurz/lang)'
    if n.endswith('āre'):
        return '-āre'
    if n.endswith('īre'):
        return '-īre'
    if n.endswith('ēre'):
        return '-ēre'
    if n.endswith('ere'):
        return '-ere (kurz bzw. ohne Laengenzeichen)'
    return 'sonstige/unregelmaessig'

def einfuehrung(lid):
    e = lem.get(lid)
    if not e:
        return None
    ef = e['erste_einfuehrung']
    return (ef['band'], ef['lektion'])

# Grammatikstufen aus lernziele.json (Stichwortsuche auf Schrittentitaeten)
def schritte(pattern):
    rx = re.compile(pattern, re.I)
    out = []
    for s in lern:
        if s.get('typ') != 'schritt':
            continue
        t = (s.get('titel') or '')
        if rx.search(t):
            out.append((s['id'], s['band'], s['lektion'], s.get('seite'), t))
    return sorted(out, key=lambda x: (x[1], x[2]))

PERF_SCHR = schritte(r'Perfekt')
PPP_SCHR = schritte(r'Partizip Perfekt Passiv|PPP')
PERF_START = (1, 13)     # Verb: v- und u-Perfekt (G-B1-L13-G1F)
PPP_START = (2, 30)      # Partizip Perfekt Passiv (G-B2-L30-G1F)
DEP_PPP_START = (3, 59)  # Partizipien der Deponentien (G-B3-L59-G2F)

def lektion_key(t):
    return t if t else None

rows = []
for e in OPEN:
    n = e['nennform']
    g = gruppe(n)
    kind = 'nur PPP fehlt' if e['status'] == 'offen_PPP' else 'Perfekt und PPP fehlen'
    ein = einfuehrung(e['lemma_id'])
    rows.append(dict(
        kennung=e['lemma_id'], nennform=n, gruppe=g, fehlt=kind,
        angabe_bestand=e['angabe_bestand'], klasse=e['klasse'],
        einfuehrung=('B%d L%02d' % ein) if ein else None,
        vor_perfekt=bool(ein and ein < PERF_START),
        vor_ppp=bool(ein and ein < PPP_START),
        perfekt_bestand=(e['perfekt_quellen'][0][1] if e['perfekt_quellen'] else None),
        ppp_bestand=(e['ppp_quellen'][0][1] if e['ppp_quellen'] else None),
    ))

# Sanity: Gruppen-Summen
print('OFFEN', len(rows), collections.Counter(r['fehlt'] for r in rows))
print()
print('Gruppen x Fehlt:')
G = collections.OrderedDict()
for r in rows:
    G.setdefault(r['gruppe'], collections.Counter())[r['fehlt']] += 1
for k, c in G.items():
    print('  %-42s nurPPP=%3d  beides=%3d  gesamt=%3d' % (k, c['nur PPP fehlt'], c['Perfekt und PPP fehlen'], sum(c.values())))
print()
print('Einfuehrung vor Perfekt (B1 L13):', sum(r['vor_perfekt'] for r in rows), ' vor PPP (B2 L30):', sum(r['vor_ppp'] for r in rows))
print('ohne Einfuehrung im lemmata:', sum(1 for r in rows if r['einfuehrung'] is None))
print('Einfuehrung-Verteilung:', collections.Counter(r['einfuehrung'] for r in rows).most_common(40))
print()
print('Schritte Perfekt:'); [print('  ', x) for x in PERF_SCHR]
print('Schritte PPP:'); [print('  ', x) for x in PPP_SCHR]
json.dump(rows, open('/tmp/einordnung_rows.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
