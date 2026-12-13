import sys, json, collections; sys.path.insert(0,'/home/claude/skripte/analyse_verwechslung')
from lib import *
G3=lade('band3/formen/band3_formen_buch_konsens.json'); T=G3['tabellen']
L={x['lemma_id']:x for x in lemmata()}
def cell(f):
    if f.get('status')=='strittig': return None
    return f.get('form')
def clean(c):
    if not c or c.strip() in('–','-'): return None
    c=c.split(' (')[0].replace('-','').strip()
    c=c.split('/')[0]
    return c.replace('?','').replace('ā quō','quō').strip()
# (Tabelle, Spaltenindex ab, Pronomen, lemma_id, Lektion der Formeneinfuehrung, Genera)
SPEC=[(9,0,'hic, haec, hoc','L-hic-2',28),(9,3,'ille, illa, illud','L-ille',28),(9,6,'iste, ista, istud','L-iste',46),
 (10,0,'is, ea, id','L-is',10),(10,3,'īdem, eadem, idem','L-idem',41),(10,6,'ipse, ipsa, ipsum','L-ipse',40),
 (11,0,'quī, quae, quod','L-qui',12),(13,0,'aliquis (subst.)','L-aliquis',57),(13,3,'aliquī (adj.)','L-aliquis',57),(14,0,'quīdam, quaedam, quoddam','L-quidam',60),
 (15,3,'nūllus, -a, -um','L-nullus',19),(17,0,'ūnus, -a, -um','L-unus',19),(17,3,'duo, duae, duo','L-duo',19),(17,6,'trēs, trēs, tria','L-tres',19)]
rows=[]
for tidx,c0,name,lid,lek in SPEC:
    t=T[tidx]
    cols=3 if tidx in(9,10,13,17,11) else 3
    cm={}
    for z in t['zeilen']:
        lab=z['bezeichnung']; kn=lab.split()[0]+' '+('Sg.' if 'Sg' in lab else ('Pl.' if 'Pl' in lab else 'Sg.'))
        if tidx==17: kn=lab.split()[0]+' (Zahlwort)'
        for g,ci in enumerate(range(c0,c0+3)):
            if ci>=len(z['formen']): continue
            f=clean(cell(z['formen'][ci]))
            if not f: continue
            cm.setdefault(f,set()).add((kn,'mfn'[g]))
    for f,s in cm.items():
        labels=sorted(set(k for k,_ in s))
        if len(labels)>=2:
            rows.append({'form':f,'form_ohne_laengenzeichen':strip(f),'pronomen':name,'lemma_id':lid,'ab_lektion':lek,
              'lesarten':[{'lesart':k,'genera':''.join(sorted(g for kk,g in s if kk==k))} for k in labels],'n_lesarten':len(labels)})
rows.sort(key=lambda r:(-r['n_lesarten'],r['ab_lektion'],r['form']))
json.dump(rows,open('/home/claude/skripte/analyse_verwechslung/ausgabe_B2.json','w'),ensure_ascii=False,indent=1)
print(len(rows))
for r in rows[:50]: print(r['form'],r['pronomen'],'L%d'%r['ab_lektion'],[(l['lesart'],l['genera']) for l in r['lesarten']])
