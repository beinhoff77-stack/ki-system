# Zusammenfuehrung: Gruppen, Lektionen, Vergleich mit Grammatikeinfuehrung (nur Lesen, Zaehlen, Sortieren).
import json, collections
rows = json.load(open('/tmp/einordnung_rows.json', encoding='utf-8'))

ORDER = ['-āre', '-īre', '-ēre', '-ere (kurz bzw. ohne Laengenzeichen)',
         'Deponens -ārī', 'Deponens -ērī/-erī', 'Deponens -ī (kurz/lang)', 'Deponens -īrī',
         'sonstige/unregelmaessig']
# Grammatik-Einfuehrung (Fundstellen aus bestand/lernziele.json, Stichwortsuche)
PERF = {'default': ((1, 13), 'G-B1-L13-G1F, S. 208'),
        'dep': ((3, 58), 'G-B3-L58-G2F, S. 152')}
PPP = {'default': ((2, 30), 'G-B2-L30-G1F, S. 198'),
       'dep': ((3, 59), 'G-B3-L59-G2F, S. 153')}

def key(r):
    b, l = r['einfuehrung'].split(' ')
    return (int(b[1:]), int(l[1:]))

def zaehl(lst):
    return {'nur PPP fehlt': sum(1 for r in lst if r['fehlt'] == 'nur PPP fehlt'),
            'beides fehlt': sum(1 for r in lst if r['fehlt'] == 'Perfekt und PPP fehlen'),
            'gesamt': len(lst)}

out = collections.OrderedDict()
for g in ORDER:
    R = [r for r in rows if r['gruppe'] == g]
    if not R:
        continue
    dep = g.startswith('Deponens')
    pf = PERF['dep' if dep else 'default']
    pp = PPP['dep' if dep else 'default']
    vor_perf = [r for r in R if key(r) < pf[0]]
    vor_ppp = [r for r in R if key(r) < pp[0]]
    out[g] = dict(
        zahl=zaehl(R),
        einfuehrung_verb=collections.Counter(r['einfuehrung'] for r in R).most_common(),
        perfekt_einfuehrung=('B%d L%02d' % pf[0]) + ' (' + pf[1] + ')',
        ppp_einfuehrung=('B%d L%02d' % pp[0]) + ' (' + pp[1] + ')',
        vor_perfekt=zaehl(vor_perf),
        vor_ppp=zaehl(vor_ppp),
        liste=[dict(kennung=r['kennung'], nennform=r['nennform'], fehlt=r['fehlt'],
                    einfuehrung=r['einfuehrung'], klasse=r['klasse']) for r in
               sorted(R, key=lambda r: r['nennform'].lower())],
    )
json.dump(out, open('/tmp/zusammen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for g, v in out.items():
    print('%-40s %s | vorPerf=%s | vorPPP=%s | Perf=%s | PPP=%s' % (
        g, v['zahl'], v['vor_perfekt']['gesamt'], v['vor_ppp']['gesamt'],
        v['perfekt_einfuehrung'], v['ppp_einfuehrung']))
print('SUMME', sum(v['zahl']['gesamt'] for v in out.values()))
print('vor Perfekt gesamt', sum(v['vor_perfekt']['gesamt'] for v in out.values()),
      ' vor PPP gesamt', sum(v['vor_ppp']['gesamt'] for v in out.values()))
