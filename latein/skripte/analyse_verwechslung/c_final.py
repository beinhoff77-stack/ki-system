import sys, json, collections; sys.path.insert(0,'/home/claude/skripte/analyse_verwechslung')
from lib import *
L={x['lemma_id']:x for x in lemmata()}; S=stufen()
forms=json.load(open("c_formen_alle.json"))
by=collections.defaultdict(list)
_vl=L['L-vis']['erste_einfuehrung']['lektion']
for fm,lab in [('vīs','Nom. Sg.'),('vim','Akk. Sg.'),('vī','Abl. Sg.'),('vīrēs','Nom. Pl.'),('vīrēs','Akk. Pl.'),('vīrium','Gen. Pl.'),('vīribus','Dat. Pl.'),('vīribus','Abl. Pl.')]:
    forms.append({'form':fm,'form_roh':strip(fm),'lemma_id':'L-vis','lesart':lab,'ab_lektion':_vl,'form_art':'Substantiv'})
for f in forms: by[f['form_roh']].append(f)
def st(l): return S[l]['stufe_v2'] if l in S else 3
W={1:3,2:1.5,3:0}
def fam(l): return strip(L[l]['grundform'].split('/')[0].split(',')[0].split()[0])
out=[]
for roh,fs in by.items():
    lem=sorted(set(f['lemma_id'] for f in fs))
    if len({fam(l) for l in lem})<2: continue
    # readings per lemma
    per=collections.defaultdict(lambda: collections.OrderedDict())
    for f in fs:
        per[f['lemma_id']].setdefault(f['lesart'],f['ab_lektion'])
    ppp_only=all(('PPP' in k or 'Part' in k) for l in per for k in per[l]) 
    ppp_any=any(('PPP' in k) for l in per for k in per[l])
    # earliest availability per lemma (min over readings); ab = second smallest
    ea=sorted(min(per[l].values()) for l in per)
    ab=ea[1]
    wa={L[l]['wortart'] for l in lem}
    nread=sum(len(v) for v in per.values())
    strict=len({f['form'] for f in fs})==1
    pppl=any(all('PPP' in k for k in per[l]) for l in per)
    sc=-(3 if pppl else 0)+sum(W[st(l)] for l in lem[:3])+(4 if strict else 0)+(2 if len(wa)>1 else 0)-(3 if ppp_only else 0)+(60-ab)/30+(1 if nread>=3 else 0)
    out.append({'form_ohne_laengenzeichen':roh,'formen_mit_laengenzeichen':sorted({f['form'] for f in fs}),
      'streng_gleich':strict,'ab_lektion':ab,'nur_ppp':ppp_only,'enthaelt_ppp':ppp_any,'ppp_beteiligt':pppl,'score':round(sc,2),
      'wortarten':sorted(wa),
      'lesarten':[{'lemma_id':l,'grundform':L[l]['grundform'],'wortart':L[l]['wortart'],'stufe':st(l),'ab_lektion_wort':L[l]['erste_einfuehrung']['lektion'],
                   'lesarten':[{'lesart':k,'ab_lektion':v} for k,v in per[l].items()]} for l in lem]})
ls=collections.defaultdict(list)
for g in out: ls[tuple(x['lemma_id'] for x in g['lesarten'])].append(g)
for g in out: g['n_formen_im_lemmapaar']=len(ls[tuple(x['lemma_id'] for x in g['lesarten'])])
out.sort(key=lambda g:-g['score'])
for i,g in enumerate(out,1): g['id']='FG-%03d'%i
json.dump(out,open('ausgabe_C.json','w'),ensure_ascii=False,indent=1)
print(len(out), sum(g['streng_gleich'] for g in out), sum(g['nur_ppp'] for g in out))
def d(g): return ' | '.join(f"{x['grundform']}[S{x['stufe']}]:"+','.join(r['lesart'] for r in x['lesarten'])[:70] for x in g['lesarten'][:4])
for g in out[:70]: print(g['id'],g['score'],g['formen_mit_laengenzeichen'],g['ab_lektion'],'PPP' if g['nur_ppp'] else '',d(g)[:230])
print('--user examples')
for w in ['liberi','ducis','legi','amor','reges','vis','eo','fugis','vici','ferri','mori','cenam','legis','mala','pares','rei','pedes','noli']:
    for g in out:
        if g['form_ohne_laengenzeichen']==w: print(g['id'],w,g['formen_mit_laengenzeichen'],d(g)[:250]); break
    else: print('--',w,'nicht')
