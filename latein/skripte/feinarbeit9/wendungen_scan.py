import json,re,unicodedata,random,sys
B='/home/claude/latein/bestand/'
D=json.load(open(B+'lemmata.json')); L={a['lemma_id']:a for a in D['lemmata']}
N=D['nicht_lemmatisiert']
W=[x for x in N if x['art']=='wendung']
def strip(s):
    s=unicodedata.normalize('NFD',s); return ''.join(c for c in s if unicodedata.category(c)!='Mn').lower()
def toks(s): return re.findall(r"[a-zA-Zāēīōūȳăĕĭŏŭ]+",strip(s))
def stems(lid):
    a=L[lid]; out=set()
    for t in a['auftreten']:
        for f in re.split(r'[,/ ]',re.sub(r'\(.*?\)','',strip(t['buch_latein']))):
            f=f.strip('-')
            if len(f)>=2: out.add(f)
    out.add(strip(a['grundform']))
    return out
def hit(lid,wt):
    st=stems(lid); wset=toks(wt)
    for w in wset:
        for s in st:
            k=min(len(s),len(w),4) if min(len(s),len(w))>=3 else min(len(s),len(w))
            if k>=2 and w[:k]==s[:k]: return True
    return False
def rec(w):
    ids=w['kernwort_lemma_ids']
    return {'wort_id':w['wort_id'],'latein':w['buch_latein'],'deutsch':w['buch_deutsch'],'kernwort':ids,
      'zuordnung':w['zuordnung'],'heur':{i:hit(i,w['buch_latein']) for i in ids}}
random.seed(1212)
samp=random.sample(sorted(W,key=lambda x:x['wort_id']),80)
json.dump([rec(w) for w in samp],open('/home/claude/ergebnisse/feinarbeit9/_wend_stichprobe.json','w'),ensure_ascii=False,indent=1)
json.dump([rec(w) for w in W if len(w['kernwort_lemma_ids'])==0 or len(w['kernwort_lemma_ids'])>3],open('/home/claude/ergebnisse/feinarbeit9/_wend_ohne_viele.json','w'),ensure_ascii=False,indent=1)
# Gesamtzahlen
import collections
print(len(W),collections.Counter(len(w['kernwort_lemma_ids']) for w in W))
print('unklar-Liste',len(D['unklar']))
print(collections.Counter(w['zuordnung'] for w in W))
# Heuristik ueber ALLE Wendungen
alle=[rec(w) for w in W if w['kernwort_lemma_ids']]
bad=[r for r in alle if not all(r['heur'].values())]
json.dump(bad,open('/home/claude/ergebnisse/feinarbeit9/_wend_heur_alle.json','w'),ensure_ascii=False,indent=1)
sid={w['wort_id'] for w in samp}
print('Heuristik-Auffaellige gesamt',len(bad),'ausserhalb Stichprobe',sum(1 for r in bad if r['wort_id'] not in sid))
for r in bad:
    if r['wort_id'] not in sid: print(r['wort_id'],'|',r['latein'].replace('\n','/'),'=',r['deutsch'][:35].replace('\n','/'),'|',[i for i in r['kernwort'] if not r['heur'][i]],'/',r['kernwort'])
