# Schreibt stammformen_einordnung.json aus den Zwischenergebnissen (nur Zaehlen/Sortieren; neue Datei).
import json, collections
zus = json.load(open('/tmp/zusammen.json', encoding='utf-8'))
rows = json.load(open('/tmp/einordnung_rows.json', encoding='utf-8'))
gp = json.load(open('/tmp/gegenprobe_rows.json', encoding='utf-8'))

ohne_laenge_ere = [r['nennform'] for r in rows if r['gruppe'].startswith('-ere') and not any(c in 'āēīōū' for c in r['nennform'])]
REGEL_HYP = ['-āre', '-īre']
x_hyp = sum(zus[g]['zahl']['gesamt'] for g in REGEL_HYP)
y_nicht = sum(v['zahl']['gesamt'] for g, v in zus.items() if g not in REGEL_HYP)
nicht_liste = [dict(kennung=it['kennung'], nennform=it['nennform'], lektion=it['einfuehrung'], fehlt=it['fehlt'], gruppe=g)
               for g, v in zus.items() if g not in REGEL_HYP for it in v['liste']]
assert len(nicht_liste) == y_nicht and x_hyp + y_nicht == 219

def cnt(klasse, fn):
    c = collections.Counter()
    for x in gp:
        if x['klasse'] == klasse:
            k = fn(x)
            if k: c[k] += 1
    return dict(c)

import unicodedata
def ol(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn').lower()
def perf_are(x):
    if not x['perfekt']: return None
    p = ol(x['perfekt'])
    return '-avi (-āvī)' if p.endswith('avi') else 'anders'
def ppp_are(x):
    if not x['ppp']: return None
    p = ol(x['ppp'])
    return '-atum (-ātum)' if p.endswith('atum') else ('-itum (-ītum)' if p.endswith('itum') else 'anders')
def perf_ire(x):
    if not x['perfekt']: return None
    p = ol(x['perfekt'])
    return '-ivi (-īvī)' if p.endswith('ivi') else ('-ii (-iī)' if p.endswith('ii') else 'anders')
def ppp_ire(x):
    if not x['ppp']: return None
    p = ol(x['ppp'])
    return '-itum (-ītum)' if p.endswith('itum') else 'anders'

out = dict(
    stand='2026-12-13',
    quellen=['plan/formen_erzeugung/stammformen_luecke.json (einzelfaelle, status != geschlossen)',
             'bestand/lemmata.json (erste_einfuehrung, stammformen_voll)',
             'bestand/lernziele.json (typ schritt, Stichwort Perfekt / Partizip Perfekt Passiv / Deponentien)'],
    gesamt=219,
    zahl_je_gruppe={g: {'nur_PPP_fehlt': v['zahl']['nur PPP fehlt'], 'beides_fehlt': v['zahl']['beides fehlt'], 'gesamt': v['zahl']['gesamt']} for g, v in zus.items()},
    grammatik_einfuehrung={g: dict(perfekt=v['perfekt_einfuehrung'], ppp=v['ppp_einfuehrung'],
                                   vor_perfekt=v['vor_perfekt']['gesamt'], vor_ppp=v['vor_ppp']['gesamt'])
                           for g, v in zus.items()},
    vor_perfekt_gesamt=sum(v['vor_perfekt']['gesamt'] for v in zus.values()),
    vor_ppp_gesamt=sum(v['vor_ppp']['gesamt'] for v in zus.values()),
    gegenprobe=dict(
        are_perfekt=cnt('-āre', perf_are), are_ppp=cnt('-āre', ppp_are),
        ire_perfekt=cnt('-īre', perf_ire), ire_ppp=cnt('-īre', ppp_ire),
        ausnahmen_are=[dict(kennung=x['kennung'], nennform=x['nennform'], perfekt=x['perfekt'], ppp=x['ppp']) for x in gp if x['klasse'] == '-āre' and (x['perfekt'] or x['ppp'])],
        ausnahmen_ire=[dict(kennung=x['kennung'], nennform=x['nennform'], perfekt=x['perfekt'], ppp=x['ppp']) for x in gp if x['klasse'] == '-īre' and (x['perfekt'] or x['ppp'])],
    ),
    regel_einstufung=dict(
        hypothese_vertretbar_gruppen=REGEL_HYP, x_hypothese=x_hyp,
        nicht_per_regel_y=y_nicht,
        hinweis='x ist nur Ableitung aus der Vermutung; die Gegenprobe bestaetigt das Muster im Bestand kaum.'),
    ohne_laengenzeichen_ere=ohne_laenge_ere,
    liste_nicht_per_regel=nicht_liste,
)
json.dump(out, open('/home/claude/latein/plan/formen_erzeugung/stammformen_einordnung.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps({k: out[k] for k in ['zahl_je_gruppe','vor_perfekt_gesamt','vor_ppp_gesamt','gegenprobe','regel_einstufung']}, ensure_ascii=False, indent=1))
print('ohne Laenge ere:', len(ohne_laenge_ere), ohne_laenge_ere)
