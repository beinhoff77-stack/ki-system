import sys, json, collections; sys.path.insert(0,'/home/claude/skripte/analyse_verwechslung')
from a_score import *
from a_tipps import TIPPS, k as kk
import a_gruppen
def band_of(l): return 1 if l<=24 else (2 if l<=50 else 3)
# --- handausgewaehlte Zusatzpaare (Kurzwoerter, Klassiker aus dem Auftrag) ---
EXTRA=[('vir','vis'),('vir','via'),('vis','vita'),('via','vita'),('nos','vos'),('mons','mos'),('mors','mos'),('res','rex'),('lex','rex'),
 ('lex','lux'),('dux','lux'),('per','pro'),('hic-1','huc'),('hic-1','sic'),('ira','ire'),('ita','vita'),('hora','mora'),('ius','pius'),
 ('spes','pes'),('quaerere','queri'),('servare','servire'),('iacere','tacere'),('iacere','facere'),('parare','parere-1'),('parare','parere-2'),
 ('vincere','vivere'),('videre','vincere'),('non','nam'),('tam','tum'),('ibi','ubi-1'),('nunc','tunc')]
for a,b in EXTRA:
    A,B='L-'+a,'L-'+b
    if A in idx and B in idx:
        kx=tuple(sorted((A,B)))
        if kx not in pool: add(A,B,'T2_abstand1','handausgewaehlt')
# --- Sichtung: Streichungen ---
STREICH={}
def streiche(a,b,grund): STREICH[tuple(sorted(('L-'+a,'L-'+b)))]=grund
for a,b in [('manus','romanus'),('canis','panis'),('abesse','alere'),('alere','malle'),('dare','sedere'),('dare','ferre'),('tendere','venire'),('ire','sinere'),('ire','iuvare'),
            ('edere','exire'),('adire','edere'),('credere','redire'),('edere','redire'),('adire','adiuvare'),('addere','adire'),('auferre','offerre'),('afferre','inferre'),
            ('deferre','delere'),('deferre','differre'),('concedere','considere'),('continere','convenire'),('contendere','convenire'),('tangere','tegere'),('tangere','trahere'),
            ('facere','tangere'),('agere','tangere'),('facere','fingere'),('dicere','fingere'),('facere','frangere'),('frangere','trahere'),('fingere','vincere'),
            ('censere','sentire'),('sedere','sentire'),('cedere','censere'),('tegere','tendere'),('tendere','vendere'),('mittere','ridere') if False else ('x','y')]:
    streiche(a,b,'Sachlich unwahrscheinlich: nur eine zufällige Ähnlichkeit einzelner Stammformen (Infinitive und Bedeutungsfeld klar verschieden).')
gestrichen=[]; pairs=[]
for kx,e in pool.items():
    a,b=kx; A,B=idx[a],idx[b]
    sa,sb=stufe(a),stufe(b)
    arten=list(e['arten'])
    sc=score(kx,e)
    if kx in STREICH:
        gestrichen.append((kx,STREICH[kx],arten,sc)); continue
    if (sa==3 or sb==3) and 'T1_laengenzeichen' not in arten and not any(x.startswith('T3_identisch') for x in arten) and sc<12:
        gestrichen.append((kx,'Randwort (Stufe 3) im Paar und nur lose Ähnlichkeit: für gezielte Unterscheidungsaufgaben nicht nötig; bei Bedarf in der Lektüre klären.',arten,sc)); continue
    pairs.append((kx,e,sc))
pairs.sort(key=lambda t:-t[2])
def info2(lid):
    x=idx[lid]; d=info(x); d['stufe']=stufe(lid); return d
ARTBEZ={'T1_laengenzeichen':'gleich geschrieben bis auf das Längenzeichen (Homonym)',
 'T2_abstand1':'Schreibweise unterscheidet sich um 1 Buchstaben','T2_abstand2':'Schreibweise unterscheidet sich um 2 Buchstaben (Wortfamilie/Vorsilbe)',
 'T3_stammform_perfekt':'fast gleiche Perfektform','T3_stammform_ppp':'fast gleiche PPP-Form',
 'T3_identisch_praesens':'identische Präsensform (1. Sg.)','T3_identisch_perfekt':'identische Perfektform','T3_identisch_ppp':'identische PPP-Form'}
def diff_text(p,q):
    i=0
    while i<min(len(p),len(q)) and p[i]==q[i]: i+=1
    j=0
    while j<min(len(p),len(q))-i and p[-1-j]==q[-1-j]: j+=1
    a=p[i:len(p)-j]; b=q[i:len(q)-j]
    return a,b,i,j
def auto_tipp(a,b,arten,det):
    A,B=idx[a],idx[b]
    ga,gb=A['grundform'],B['grundform']
    da,db=info(A)['deutsch'].split(';')[0],info(B)['deutsch'].split(';')[0]
    if 'T1_laengenzeichen' in arten:
        return f'Gleiche Buchstaben, nur Längenzeichen/Wortart verschieden: {ga} „{da}“ ≠ {gb} „{db}“; mit Beispielsatz und Kasus/Wortart üben.'
    if any(x.startswith('T3_identisch') for x in arten):
        return f'Identische Stammform bei zwei Verben ({ga} „{da}“ / {gb} „{db}“): Infinitiv und Satzsinn entscheiden.'
    p,q=strip(ga).split('/')[0],strip(gb).split('/')[0]
    a1,b1,i,j=diff_text(p,q)
    if i==0 and j>=3 and (a1 or b1):
        ort=f'Wortanfang: „{a1 or "–"}-“ ↔ „{b1 or "–"}-“'
    elif j==0 and i>=3:
        ort=f'Wortende: „-{a1 or "–"}“ ↔ „-{b1 or "–"}“'
    else:
        ort=f'abweichende Stelle: „{a1 or "–"}“ ↔ „{b1 or "–"}“'
    extra=''
    if wa(A)=='verb' and wa(B)=='verb':
        ea,eb=ga[-3:],gb[-3:]
        if ea!=eb and ea[-3:-2]!=eb[-3:-2] : extra=f' Die Konjugationsendung (-{ea[-4:] if False else ""}) ' if False else ''
    return f'Auf die {ort} achten: {ga} = „{da}“, {gb} = „{db}“; beide Bedeutungen an den unterscheidenden Buchstaben koppeln (Karte mit Beispielsatz).'
out_pairs=[]
for n,(kx,e,sc) in enumerate(pairs,1):
    a,b=kx
    if idx[a]['erste_einfuehrung'] and lek(idx[a])>lek(idx[b]) : pass
    ids=sorted(kx,key=lambda l:(lek(idx[l]),l))
    ab=max(lek(idx[l]) for l in ids)
    arten=list(e['arten'])
    det=[d for v in e['arten'].values() for d in v]
    hand=kx in TIPPS
    # Stammform-Lektion: ab wann die verglichene Form im Buch steht
    ab_form=None
    for art in arten:
        if art.startswith('T3'):
            nm=art.split('_')[-1]
            ls=[]
            for l in ids:
                sa=idx[l]['stammformen_voll'].get('stufen_ab') or {}
                f=sa.get({'perfekt':'perfekt','ppp':'ppp','praesens':'praesens'}[nm])
                if f: ls.append(f['lektion'])
            if len(ls)==2: ab_form=max(ls) if ab_form is None else max(ab_form,ls and max(ls))
    out_pairs.append({
      'id':f'VW-{n:03d}','woerter':[info2(l) for l in ids],
      'arten':[{'art':x,'bezeichnung':ARTBEZ[x]} for x in arten],
      'ab_lektion':ab,'ab_band':band_of(ab),'ab_lektion_stammform':ab_form,
      'stufen':[stufe(l) for l in ids],
      'tipp':TIPPS[kx] if hand else auto_tipp(a,b,arten,det),'tipp_quelle':'hand' if hand else 'auto',
      'score':sc,'prioritaet':'hoch' if sc>=14 else ('mittel' if sc>=10 else 'niedrig'),
      'gesichtet':'bestätigt'})
gest=[{'woerter':list(kx),'grund':g,'arten':ar,'score':sc} for kx,g,ar,sc in gestrichen]
# --- Gruppen (Typ 4)
import re as _re
def resolve(tok):
    if tok.startswith('#'):
        l='L-'+tok[1:]; return [l] if l in idx else []
    r=[]
    for x in L:
        vs=[strip(v).strip() for v in _re.split(r'[/]',x['grundform'])]
        if tok in vs: r.append(x['lemma_id'])
        elif ',' in x['grundform'] and tok in [strip(v).strip() for v in x['grundform'].split(',')]: r.append(x['lemma_id'])
    return r
miss=[]
def baue_gruppe(prefix,n,name,toks,extra):
    mem=[]
    for t in toks:
        r=resolve(t)
        if not r: miss.append((name,t))
        for l in r:
            if l not in mem: mem.append(l)
    mem.sort(key=lambda l:(lek(idx[l]),l))
    ls=[lek(idx[l]) for l in mem]
    d={'id':f'{prefix}-{n:02d}','name':name,'mitglieder':[info2(l) for l in mem],'anzahl':len(mem),
       'ab_lektion_zweites_wort':ls[1] if len(ls)>1 else None,'ab_lektion_drittes_wort':ls[2] if len(ls)>2 else None,
       'anzahl_stufe1':sum(1 for l in mem if stufe(l)==1)}
    d.update(extra); return d
gruppen=[]
for n,(name,wart,toks,gefahr,unt) in enumerate(a_gruppen.SEM,1):
    gruppen.append(baue_gruppe('VG',n,name,toks,{'wortart_gruppe':wart,'gefahr':gefahr,'unterscheidung':unt,'art':'T4_aehnliche_deutsche_bedeutung'}))
fam=[]
for n,(name,toks) in enumerate(a_gruppen.FAMILIEN,1):
    g=baue_gruppe('VF',n,name,toks,{'art':'T5_kompositumfamilie','gefahr':'Gleicher Wortkern, nur die Vorsilbe verschieden; dazu fast gleiche Stammformen (z. B. -mīsī, -dūxī, -tulī).','unterscheidung':'Vorsilbenbedeutung lernen (ab- weg, ad- hin, ex-/ē- heraus, in- hinein, re- zurück/wieder, dē- hinab/weg, per- hindurch, prae- vor, sub- unter, ob- entgegen, con- zusammen) und daraus die Bedeutung ableiten.'})
    fam.append(g)
json.dump({'paare':out_pairs,'gestrichen':gest,'gruppen':gruppen,'familien':fam,'fehlend':miss},open('/home/claude/skripte/analyse_verwechslung/ausgabe_A.json','w'),ensure_ascii=False,indent=1)
print(len(out_pairs),len(gest),len(gruppen),len(fam),'fehlend',miss)
print(collections.Counter(p['prioritaet'] for p in out_pairs), collections.Counter(p['tipp_quelle'] for p in out_pairs))
