# -*- coding: utf-8 -*-
"""Teil B: Stammformen, Verb-Lerngruppen. Liest out_a.json, schreibt out_b.json"""
import sys; sys.path.insert(0,'/home/claude/skripte/analyse_aufwand')
from common import *
from stamm import *
A=json.load(open(OUT+'out_a.json'))
V=[x for x in A if x['details']['verb']]
def vstr(v):
    parts=[v['inf']]+[p for p in (v['praes'],v['perf'],v['ppp']) if p]
    return ', '.join(parts)
KONJ_NAME={'a':'a-Konjugation','e':'e-Konjugation','i':'i-Konjugation','kons':'konsonantische Konjugation','kons_i':'kons. Konjugation (ĭ-Stamm, -iō)',
 'sonder_esse':'Sonderverb esse-Familie','sonder_ire':'Sonderverb īre-Familie','sonder_ferre':'Sonderverb ferre-Familie','sonder_velle':'Sonderverb velle/nōlle/mālle',
 'sonder_fieri':'Sonderverb fierī','sonder_perfektpraesens':'Perfektpraesens (meminisse, ōdisse)','unpers':'unpersoenlich','defekt':'defektiv'}
rows=[]
for x in V:
    v=x['details']['verb']; k=v['konj']
    pkt=x['aufschluesselung']['stammformen']
    posten=x['details']['stammform_posten']
    angen=any(p.get('angenommen') for p in posten)
    dep='dep' in v['flags']; semi='semidep' in v['flags']
    if k.startswith('sonder') or k in('unpers','defekt'): reg='sonder'
    elif dep or semi: reg='regelmaessig' if pkt==0 else 'unregelmaessig'
    else: reg='regelmaessig' if pkt==0 else 'unregelmaessig'
    beleg='angenommen' if (angen) else 'im_buch_belegt'
    rows.append(dict(id=x['lemma_id'],gf=x['grundform'],konj=k,dep=dep,semidep=semi,reg=reg,beleg=beleg,pkt=pkt,stufe=x['stufe_v2'],lek=x['lektion'],
                     perfart=v['perfart_skript'],perfart_buch=v['perfart_buch'],v=v,str=vstr(v),posten=posten))
# 1) Zaehlung je Konjugation
zaehl={}
for r in rows:
    key=r['konj']+('_dep' if r['dep'] else '')+('_semi' if r['semidep'] else '')
    z=zaehl.setdefault(key,{'anzahl':0,'regelmaessig':0,'regelmaessig_belegt':0,'regelmaessig_angenommen':0,'unregelmaessig':0,'sonder':0,'stammform_punkte':0})
    z['anzahl']+=1; z['stammform_punkte']+=r['pkt']
    if r['reg']=='regelmaessig':
        z['regelmaessig']+=1; z['regelmaessig_angenommen' if r['beleg']=='angenommen' else 'regelmaessig_belegt']+=1
    elif r['reg']=='unregelmaessig': z['unregelmaessig']+=1
    else: z['sonder']+=1
# 2) Perfektarten (Skript, Oberflaeche) ueber alle Verben mit Perfekt im Buch
pa=collections.Counter(r['perfart'] for r in rows if r['perfart'])
pa_konj=collections.defaultdict(collections.Counter)
for r in rows:
    if r['perfart']: pa_konj[r['perfart']][r['konj']+('_dep' if r['dep'] else '')]+=1
# Vergleich mit Buchgruppe
abw=[]
for r in rows:
    if r['perfart_buch'] and r['perfart'] and r['perfart_buch']!=r['perfart'] and r['perfart_buch'] not in ('Deponens','Semideponens','Sonderkonjugation','Perfektpraesens') :
        abw.append({'verb':r['str'],'skript':r['perfart'],'buch':r['perfart_buch'],'buch_gruppe':r['v']['buch_gruppe']})
# 3) Reihen
def stamm_cut(v): return perf_stem_cut(v['praes'])
def reihe(r):
    v=r['v']; k=r['konj']; pf=r['perfart']
    if k in('unpers','defekt'): return 'X Sonderfall: '+KONJ_NAME[k]
    if k.startswith('sonder'): return 'S '+KONJ_NAME[k]
    if r['dep'] or r['semidep']:
        return 'D Deponens/Semideponens '+('a' if k=='a' else 'e/i' if k in('e','i') else 'kons.')
    if pf is None:
        return 'M Muster ohne Buchangabe ('+k+')'
    if k in('a','i') and pf=='v-Perfekt' or (k=='e' and pf=='u-Perfekt'): return f'M Muster {k}-Konjugation ({"u" if k=="e" else "v"}-Perfekt, regelmaessig)'
    if pf=='s-Perfekt':
        p=nm(v['perf'])
        suf='xī' if p.endswith('xi') else 'psī' if p.endswith('psi') else 'ssī' if p.endswith('ssi') else 'nsī' if p.endswith('nsi') else 'sī'
        return f'P1 s-Perfekt auf -{suf}'
    if pf=='Dehnungsperfekt':
        base=acc(v['perf'])[:-1]
        lang=[c for c in base if c in 'āēīōū']
        key='Perfektstamm mit '+(lang[-1] if lang else 'Kurzvokal (Ablaut)')
        return f'P2 Dehnungsperfekt {key}'
    if pf=='Perfekt ohne Veraenderung':
        return 'P3 Perfekt ohne Veraenderung (-uere: '+('ja' if nm(v['inf']).endswith('uere') else 'nein')+')'
    if pf=='Reduplikationsperfekt':
        ni=nm(v['inf']); 
        fam='dare-/-dere (dedī, -didī)' if nm(v['perf']).endswith(('dedi','didi')) else 'stāre/sistere (stetī, -stitī)' if nm(v['perf']).endswith(('steti','stiti')) else 'andere Reduplikation'
        return 'P4 Reduplikationsperfekt: '+fam
    if pf=='u-Perfekt': return f'P5 u-Perfekt der {"a" if k=="a" else "e" if k=="e" else "i" if k=="i" else "kons."}-Konjugation'+(' (Ausreisser zum Muster)' if k in('a','i') else '')
    if pf=='v-Perfekt': return f'P6 v-Perfekt der {"kons." if k.startswith("kons") else k}-Konjugation'+(' (Ausreisser zum Muster)' if k=='e' else '')
    return 'X '+str(pf)
for r in rows: r['reihe']=reihe(r)
# Komposita: Simplex im Bestand, gleiches Perfektmuster (Perfekt endet wie das des Simplex); Ablaut im Kompositum (facere/-ficere) wird zurueckgefuehrt
ABL=[('ficere','facere'),('cipere','capere'),('tinere','tenere'),('ligere','legere'),('primere','premere'),('tingere','tangere'),('icere','iacere'),('spicere','specere'),('sidere','sedere'),('cludere','claudere'),('trahere','trahere')]
def abl(x):
    for a_,b_ in ABL:
        if x.endswith(a_): return x[:-len(a_)]+b_
    return x
sim=[r for r in rows if r['konj'] in('a','e','i','kons','kons_i') and r['v']['perf'] and not (r['dep'] or r['semidep'])]
bykey={nm(r['v']['inf']):r for r in sim if nm(r['v']['inf']) not in ('edere',)}
kompo={}
for r in sim:
    ni=abl(nm(r['v']['inf'])); npf=nm(acc(r['v']['perf']))
    best=None
    for sk,s_ in bykey.items():
        if s_ is r or len(sk)<4 or len(sk)>=len(ni)+0 and abl(nm(r['v']['inf']))==sk: continue
        if ni.endswith(sk) and len(ni)>len(sk) and npf.endswith(nm(acc(s_['v']['perf']))) and len(npf)>len(nm(acc(s_['v']['perf']))):
            if best is None or len(sk)<len(best[0]): best=(sk,s_)
    if best: kompo[r['id']]=best[1]['id']
# Sonderverb-Familien (Komposita folgen dem Grundverb): esse, ire, ferre
sonder_basis={'sonder_esse':'L-esse','sonder_ire':'L-ire','sonder_ferre':'L-ferre'}
for r in rows:
    b_=sonder_basis.get(r['konj'])
    if b_ and r['id']!=b_ and r['id']!='L-posse' and b_ in {x['id'] for x in rows}: kompo[r['id']]=b_
fam=collections.defaultdict(list)
for cid,sid in kompo.items(): fam[sid].append(cid)
rid={r['id']:r for r in rows}
komp_fam=[]
for sid,cs in sorted(fam.items(),key=lambda kv:-len(kv[1])):
    s=rid[sid]
    komp_fam.append({'basis':s['str'],'basis_id':sid,'basis_stufe':s['stufe'],'verben':[{'str':rid[c]['str'],'stufe':rid[c]['stufe'],'lektion':rid[c]['lek'],'stammform_punkte':rid[c]['pkt']} for c in sorted(cs,key=lambda c:rid[c]['lek'])],
                     'ersparte_punkte_max':sum(rid[c]['pkt'] for c in cs)})
ersp=sum(f['ersparte_punkte_max'] for f in komp_fam)
# Reihen-Tabelle
reihen=collections.defaultdict(list)
for r in rows: reihen[r['reihe']].append(r)
reihen_out=[]
for k in sorted(reihen):
    mem=sorted(reihen[k],key=lambda r:(r['lek'],r['gf']))
    st=collections.Counter(r['stufe'] for r in mem)
    reihen_out.append({'reihe':k,'anzahl':len(mem),'stufe1_kern':st[1],'stufe2':st[2],'stufe3_rand':st[3],
                       'stammform_punkte':sum(r['pkt'] for r in mem),
                       'verben':[{'str':r['str'],'stufe':r['stufe'],'lektion':r['lek'],'id':r['id'],'komposita_von':kompo.get(r['id'])} for r in mem]})
res={'verben_gesamt':len(rows),'zaehlung_je_konjugation':zaehl,'perfektarten':dict(pa),'perfektarten_je_konjugation':{k:dict(v) for k,v in pa_konj.items()},
     'abweichungen_skript_buch':abw,'reihen':reihen_out,'komposita_familien':komp_fam,'komposita_anzahl':len(kompo),'ersparte_punkte_max':ersp,
     'stammform_punkte_gesamt':sum(r['pkt'] for r in rows),
     'verben':[{'id':r['id'],'grundform':r['gf'],'konj':r['konj'],'deponens':r['dep'],'semideponens':r['semidep'],'regelmaessigkeit':r['reg'],'beleg':r['beleg'],'stammform_punkte':r['pkt'],'perfektart_skript':r['perfart'],'perfektart_buch':r['perfart_buch'],'reihe':r['reihe'],'komposita_von':kompo.get(r['id']),'stammformen':r['str']} for r in rows]}
sj(res,OUT+'out_b.json')
print(json.dumps(zaehl,ensure_ascii=False,indent=0)[:2500]); print(pa); print(len(abw),ersp,len(kompo))
for ro in reihen_out: print(ro['anzahl'],ro['stufe1_kern'],ro['reihe'])
