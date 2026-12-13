import json,random,re
D='/home/claude/skripte/feinarbeit3/'
u=json.load(open(D+'eingang/uebungen.json'));l=json.load(open(D+'eingang/lernziele.json'))
z=json.load(open(D+'eingang/uebung_ziel_zuordnung.json'))['zuordnungen']
zm={x['uebung_id']:x for x in z}
um={x['id']:x for x in u}
def obergrenze(e):
    if e['art']=='lektionsuebung': return e['lektion']
    a=e['abschnitt']
    if 'Italien' in a: return None
    # Teilbereiche "Lektionen a-b: Üb. x-y"
    best=None
    for m in re.finditer(r'(?:Lektionen\s*)?(\d+)-(\d+):\s*Üb\.\s*(\d+)-(\d+)',a):
        a1,b1,x,y=map(int,m.groups())
        if x<=e['nr']<=y:
            best=b1 if best is None else max(best,b1)
    if best: return best
    nums=[int(n) for n in re.findall(r'(\d+)',a.replace('Üb.','').split('(S.')[0])]
    if a.startswith('Übungen'):
        nums=[int(n) for n in re.findall(r'(\d+)',a.split('(')[0])]
    return max(nums)
# Italien: Seitenposition ansehen
for e in u:
    if e['art']=='zwischen_uebung' and 'Italien' in e['abschnitt']: print(e['id'],e['seite'],e['taetigkeit'])
random.seed(1112)
sample=[];notes=[]
for b in (1,2,3):
    pool={s:sorted([i for i,x in zm.items() if x['sicherheit']==s and um[i]['band']==b]) for s in ('hoch','mittel','niedrig')}
    pick=[]
    for s,n in (('hoch',16),('mittel',12),('niedrig',12)):
        if len(pool[s])<n: notes.append((b,s,len(pool[s])))
        pick+=random.sample(pool[s],min(n,len(pool[s])))
    sample+=pick
from collections import Counter
print(notes,len(sample))
print(Counter((um[i]['band'],um[i]['art']) for i in sample))
json.dump(sample,open(D+'sample_ids.json','w'))
