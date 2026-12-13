import json
L=json.load(open('/home/claude/latein/bestand/lemmata.json'))['lemmata']
E={e['lemma_id']:e for e in json.load(open('/home/claude/latein/plan/englisch_v2.json'))['lemmata']}
W={e['lemma_id']:e for e in json.load(open('/home/claude/latein/plan/wichtigkeit_woerter_v2.json'))['lemmata']}
out=[]
for i,l in enumerate(L):
    d='; '.join(b['deutsch'] for b in l['bedeutungen_gesamt'])[:70]
    e=E[l['lemma_id']].get('englisch_v2') or ''
    out.append(f"{i}|{l['lemma_id']}|{l['grundform']}|{l['wortart'][:4]}|{l['erste_einfuehrung']['band']}.{l['erste_einfuehrung']['lektion']}|{d}|{e}|S{W[l['lemma_id']].get('stufe_v2_mit_komposita')}")
open('/home/claude/latein/plan/ab_zwischen/dump.txt','w').write('\n'.join(out))
print(len(set(l['lemma_id'] for l in L)))
