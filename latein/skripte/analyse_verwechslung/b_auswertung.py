import sys, json, collections; sys.path.insert(0,'/home/claude/skripte/analyse_verwechslung')
from lib import *
import klassen
R=json.load(open('/home/claude/skripte/analyse_verwechslung/b_lesarten_roh.json'))
L=klassen.L; S=stufen()
cl={x['lemma_id']:klassen.klasse(x) for x in L}
W=collections.defaultdict(set)
for x in L:
    k=cl[x['lemma_id']]; w=x['wortart']
    if k is None: continue
    if w=='substantiv': W[k].add(x['lemma_id'])
    elif w=='adjektiv': W['ADJ:'+k].add(x['lemma_id'])
    elif w.startswith('verb'): W['V:'+k].add(x['lemma_id'])
ADJ_AO=W['ADJ:a/o-Adj.']; ADJ_K=W['ADJ:kons. Adj.']
DEP={'a-Konj.':'Dep. a-Konj.','e-Konj.':'Dep. e-Konj.','i-Konj.':'Dep. i-Konj.','kons. Konj.':'Dep. kons. Konj.','kons. Konj. (i)':'Dep. kons. Konj.'}
VERBS_ALL=set().union(*[W['V:'+k] for k in ('a-Konj.','e-Konj.','i-Konj.','kons. Konj.','kons. Konj. (i)')])
def wordset(klasse,label):
    if klasse=='a-Dekl.': return W['a-Dekl.']|ADJ_AO
    if klasse=='o-Dekl. (m.)': return W['o-Dekl. (m.)']|ADJ_AO
    if klasse=='o-Dekl. (n.)': return W['o-Dekl. (n.)']|ADJ_AO
    if klasse in('e-Dekl.','u-Dekl.','kons. Dekl. (m./f.)','kons. Dekl. (n.)'): return set(W[klasse])
    if klasse.startswith('kons. Adj.'): return set(ADJ_K)
    if klasse.startswith('Komparativ'): return ADJ_AO|ADJ_K
    if klasse=='Adverb': return set(ADJ_AO)
    if klasse.startswith('kons. Nom. -'):
        suf=klasse.split('-')[1].split()[0]
        pool_=W['kons. Dekl. (n.)'] if '(n.)' in klasse else W['kons. Dekl. (m./f.)']
        by={x['lemma_id']:x for x in L}
        return {l for l in pool_ if strip(by[l]['grundform']).endswith(strip(suf))}
    if klasse=='Perfektstamm (alle Konj.)': return set(VERBS_ALL)
    if klasse in('Gerundium','Gerundivum'): return set(VERBS_ALL)
    if klasse in DEP:
        s=set(W['V:'+klasse])
        if 'Pass.' in label: s|=W['V:'+DEP[klasse]]
        return s
    raise KeyError(klasse)
lek_of={x['lemma_id']:x['erste_einfuehrung']['lektion'] for x in L}
byend=collections.defaultdict(list)
for r in R: byend[r['endung_roh']].append(r)
out=[]
for e,rs in byend.items():
    labels=collections.OrderedDict()
    for r in rs:
        labels.setdefault(r['lesart'],[]).append(r)
    ws=set(); 
    for r in rs: ws|=wordset(r['klasse'],r['lesart'])
    # Zeitstrahl: erstes Auftreten je Lesart
    first={lab:min(r['ab_lektion'] for r in v) for lab,v in labels.items()}
    steps=[]
    for lab,l in sorted(first.items(),key=lambda t:(t[1],t[0])):
        steps.append((l,lab))
    zs=[]; kum=0
    for l in sorted(set(l for l,_ in steps)):
        neu=[lab for ll,lab in steps if ll==l]; kum+=len(neu)
        wset=set()
        for lab,v in labels.items():
            for r in v:
                if r['ab_lektion']<=l: wset|=wordset(r['klasse'],r['lesart'])
        wset={w for w in wset if lek_of[w]<=l}
        zs.append({'lektion':l,'neue_lesarten':neu,'lesarten_kumuliert':kum,'woerter_bekannt_betroffen':len(wset)})
    formen=collections.OrderedDict()
    for r in rs: formen.setdefault(r['endung'],set()).add(r['lesart'])
    out.append({'endung':e,'schreibweisen_mit_laengenzeichen':sorted(formen),
      'lesarten':[{'lesart':lab,'ab_lektion':first[lab],'klassen':sorted(set(r['klasse'] for r in v)),'schreibweisen':sorted(set(r['endung'] for r in v))} for lab,v in sorted(labels.items(),key=lambda t:(first[t[0]],t[0]))],
      'n_lesarten':len(labels),'n_lesarten_klassenspezifisch':len(set((r['klasse'],r['lesart']) for r in rs)),
      'n_woerter':len(ws),'woerter_ids':sorted(ws),'produkt':len(labels)*len(ws),'zeitstrahl':zs,
      'gruppen':sorted(set(r['gruppe'] for r in rs)),'n_klassen':len(set(r['klasse'] for r in rs))})
out.sort(key=lambda d:-d['produkt'])
json.dump(out,open('/home/claude/skripte/analyse_verwechslung/ausgabe_B.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    for i,d in enumerate(out[:40],1):
        print(i,d['endung'],d['schreibweisen_mit_laengenzeichen'],'Les',d['n_lesarten'],'/',d['n_lesarten_klassenspezifisch'],'W',d['n_woerter'],'P',d['produkt'],'Kl',d['n_klassen'],'ab L',d['zeitstrahl'][0]['lektion'])
    print(len(out))
