import sys,json,random,os
sys.path.insert(0,'/home/claude/skripte/analyse_bruecken')
from aufbau import *
from collections import Counter,defaultdict
SUF=[
("-tor/-sor (Täter, 'der … tut')",[100,101,102,118,150,538,604],"Handelnder: mercātor, senātor, victor"),
("-or (Abstraktum aus Verb/Adjektiv)",[104,109,110,138,176,203,633,639,798],"Zustand/Gefühl: amor, dolor, timor"),
("-tiō/-siō (Handlung, Ergebnis)",[270,721,864,900,931,1017,1162,1228],"entspricht dt. -tion: ōrātiō, nātiō, āctiō"),
("-tās (Eigenschaft)",[213,330,452,612,789,848,853,901,1048,1189,1205,1233,1269],"entspricht dt. -tät: lībertās, cīvitās, celeritās"),
("-tūdō/-tūs (Abstraktum)",[520,866,1261,1007,494,582,1069],"māgnitūdō, servitūs, virtūs"),
("-ia (Abstraktum)",[241,307,375,592,597,611,628,948,994,1052,1090,1091,1109,1116,1128,1132,1161,1207,1215,1218,1219,1237],"gloria, victōria, iūstitia"),
("-ium (Abstraktum/Sache)",[5,25,137,149,158,161,208,274,393,450,495,517,530,540,561,614,746,768,782,827,930,939,946,978,989,990,998,1000,1122,1152,1155],"gaudium, studium, imperium"),
("-bilis (möglich, fähig)",[381,501,795],"incrēdibilis, terribilis, nōbilis"),
("-ilis (fähig, tauglich)",[534,1008,1009,1157],"ūtilis, facilis, similis"),
("-ālis/-āris (zugehörig)",[378,796,1256],"mortālis, familiāris, singulāris"),
("-ānus (aus, zu)",[70,820,1106],"Rōmānus, hūmānus"),
("-ātus (versehen mit)",[282,663,1170],"armātus, īrātus, scelerātus"),
("-ēns (Partizip-Adjektiv)",[376,613,914,917,922,1004,1164],"potēns, sapiēns, praesēns"),
("-culum/-crum (Mittel, Ort)",[228,266,368,878,1029,1255],"perīculum, vinculum, mīrāculum"),
("-ius/-ārius (zugehörig zu)",[875,1042,976],"rēgius, patrius, necessārius"),
("-scere/-scī (Inchoativ: beginnen zu, werden)",[1012,1198,687,675,1187,1249,1234,1080],"crēscere, quiēscere, īrāscī"),
("-tāre/-sāre (Intensiv-/Wiederholungsverb)",[1129,1221,707,716,899,36,539,953,1210],"captāre (zu capere), iactāre (zu iacere)"),
("Verb aus Nomen (-āre/-īre)",[55,909,740,553,609,1226,166,549,59,14,474,510,954,952,933,370,601,28,571,918,445,357,1220,1013,606,867],"laudāre (laus), nōmināre (nōmen), fīnīre (fīnis)"),
("in- (Verneinung, 'un-')",NEG,"incrēdibilis, īnfēlix, inīquus, indīgnus"),
]
# Präfixe aus PRE_ASSIGN
pre_words=defaultdict(list)
for m,a in PRE_ASSIGN.items():
    code,v,x=a[0]; pre_words[code].append((m,v,x))
suf_of=defaultdict(list)
for name,ids,no in SUF:
    for i in ids: suf_of[i].append(name)
BAU=[]
def lek_num(i): return L[i]['erste_einfuehrung']['lektion']
for code in ORDER:
    ws=sorted(pre_words.get(code,[]))
    if not ws: continue
    ids=[m for m,v,x in ws]
    vars_=sorted(set(v for m,v,x in ws))
    BAU.append({'name':code,'art':'Vorsilbe','bedeutung':BED[code],'ids':ids,'varianten':vars_,'hinweis':''})
for name,ids,no in SUF:
    BAU.append({'name':name,'art':'Nachsilbe/Ableitung','bedeutung':no,'ids':sorted(ids),'varianten':[],'hinweis':''})
LAUT={'ad-':{'af':'afferre, afficere','ac':'accipere, accēdere, accūsāre','ap':'appetere, apparēre','at':'attingere','al':'alloquī'},
'con-':{'col':'colligere, collocāre','com':'committere, compōnere, commovēre','cor':'corripere','co':'cōgere, cōgnōscere'},
'in- (hinein)':{'im':'impōnere, impellere, impetus'},
'ob-':{'oc':'occurrere, occupāre, occidere','of':'offerre, officium','op':'opprimere, oppūgnāre, opportūnus','o':'omittere'},
'ex-':{'ef':'efferre, efficere','e':'ēvenīre, ēripere, ēdere, ēicere'},
'sub-':{'suc':'succurrere','sus':'suscipere, sustinēre'},
'dis-':{'dif':'differre, difficilis','di':'dīmittere, dīligere'},
'ab-':{'au':'auferre','a':'āmittere, āvertere'},
'trāns-':{'tra':'trādere'},'prō-':{'prod':'prōdesse, prōdīre','por':'porrigere'},'re-':{'red':'redīre, reddere'}}
for b in BAU:
    b['n']=len(b['ids'])
    ordered=sorted(b['ids'])
    b['beispiele']=[L[i]['grundform'] for i in ordered[:5]]
    b['lehrbar_ab_lektion']=lek_num(ordered[2]) if len(ordered)>=3 else None
    if b['art']=='Vorsilbe':
        b['lautangleichung']={v:LAUT.get(b['name'],{}).get(v,'') for v in b['varianten'] if v not in ('ad','ab','con','in','ex','sub','dis','ob','per','prae','pro','re','de','inter','super','trans','circum','contra','se')}
bau_of=defaultdict(list)
for b in BAU:
    for i in b['ids']: bau_of[i].append(b['name'])
# ---- Erschließung
def frueher(x,m): return x<m
def baustein_text(m):
    if m in PRE_ASSIGN:
        code,v,x=PRE_ASSIGN[m][0]
        return code,x
    return None,None
EW={}
for m in range(N):
    famk=fam_of[m]
    wf=[k for k in famk if FA[k]['typ']=='wortfamilie']
    info={}
    if m in PRE_ASSIGN and PRE_ASSIGN[m][0][2] is not None:
        code,v,x=PRE_ASSIGN[m][0]
        info={'basis':L[x]['lemma_id'],'baustein':code,'text':f"{L[x]['grundform']} + {code} ({BED[code]})",'basis_frueher':frueher(x,m),'art':'vorsilbe'}
    elif m in suf_of and wf:
        k=wf[0]; others=[x for x in FA[k]['ids'] if x!=m]
        x=min(others)
        info={'basis':L[x]['lemma_id'],'baustein':suf_of[m][0],'text':f"{L[x]['grundform']} + {suf_of[m][0].split(' (')[0]}",'basis_frueher':frueher(x,m),'art':'nachsilbe'}
    EW[m]=info
# ---- Klassen
FF=set(); VW={}
for i,b in BR.items():
    if b['warn']:
        t=VERW.get(i,'falscher_freund')
        if t=='falscher_freund': FF.add(i)
        else: VW[i]=t
out=[]
cls={}
for m in range(N):
    b=BR.get(m,{'staerke':'','de':[],'en':[],'warn':''})
    st={'s':'stark','m':'mittel'}.get(b['staerke'],'keine')
    famk=fam_of[m]
    wfam=[k for k in famk if FA[k]['typ']=='wortfamilie']
    anyfam=any(FA[k]['typ'] in ('wortfamilie','muster') for k in famk)
    ew=EW[m]
    if m in FF: c='d'; grund='Warnung falscher Freund'
    elif st=='stark': c='a'; grund='starke Brücke'
    elif ew and ew.get('basis_frueher') and wfam and ew.get('art')=='vorsilbe' and L[m]['wortart'].startswith('verb'):
        c='a'; grund='Familie + Baustein (Basis früher eingeführt)'
    elif st=='mittel': c='b'; grund='mittlere Brücke'
    elif anyfam: c='b'; grund='Familie (Anker oder späteres Mitglied ohne klare Bausteinableitung)'
    else: c='c'; grund='keine Stütze'
    cls[m]=c
    anker=None
    if famk:
        k=famk[0]; anker=L[min(FA[k]['ids'])]['lemma_id']
    stufe=W[L[m]['lemma_id']]['stufe_v2_mit_komposita']
    out.append({'lemma_id':L[m]['lemma_id'],'grundform':L[m]['grundform'],'wortart':L[m]['wortart'],
     'band':L[m]['erste_einfuehrung']['band'],'lektion':lek_num(m),'stufe':stufe,
     'deutsch':'; '.join(x['deutsch'] for x in L[m]['bedeutungen_gesamt']).replace('\n',' '),
     'englisch_v2':E[L[m]['lemma_id']].get('englisch_v2'),
     'brücken':{'staerke':st,'deutsche_fremdwoerter':b['de'][:2],'englische_woerter':b['en'][:2],
        'warnung':b['warn'] or None,'warnung_art':('falscher_freund' if m in FF else VW.get(m)) if b['warn'] else None},
     'familie':[FA[k]['name'] for k in famk],
     'ist_ankerwort':bool(famk) and m==min(FA[famk[0]]['ids']),
     'ankerwort':anker,
     'erschliessung':ew or None,
     'bausteine':bau_of.get(m,[]),
     'erschliessbarkeit':{'klasse':c,'grund':grund}})
json.dump({'meta':{'stand':'12.12.2026','status':'VORSCHLAG, ungeprüft; Fremdwörter, englische Wörter, Wortbildung = Einschätzung des Helfers ohne Quelle','klassen':{'a':'fast geschenkt','b':'gestützt','c':'nackt','d':'Achtung falscher Freund'}},
  'woerter':out,
  'familien':[{'name':f['name'],'typ':f['typ'],'notiz':f['notiz'],'anker':L[min(f['ids'])]['lemma_id'],
     'mitglieder':[{'lemma_id':L[i]['lemma_id'],'grundform':L[i]['grundform'],'lektion':lek_num(i),'band':L[i]['erste_einfuehrung']['band'],
        'erschliessung':(EW[i] or {}).get('text') if i!=min(f['ids']) else 'Ankerwort'} for i in f['ids']]} for f in FA],
  'bausteine':[{k:v for k,v in b.items() if k!='ids'}|{'woerter':[L[i]['lemma_id'] for i in b['ids']]} for b in BAU]},
  open('/home/claude/latein/plan/analyse_bruecken.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    print(Counter(cls.values()), len(FA), len(BAU))
    print([ (b['name'],b['n'],b['lehrbar_ab_lektion']) for b in BAU])
