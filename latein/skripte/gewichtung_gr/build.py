# -*- coding: utf-8 -*-
import json, re, sys, collections
sys.path.insert(0,'/home/claude/skripte/gewichtung_gr')
exec(open('/home/claude/skripte/gewichtung_gr/graph.py',encoding='utf-8').read().split("res={}")[0])
from familien import F
G=json.load(open('/home/claude/skripte/gewichtung_gr/graph.json',encoding='utf-8'))
K=G['knoten']
byid={s['id']:s for s in steps}
kann=[x for x in d if x['typ']=='kann']
# Familie je Schritt
fam_of={}
for k,(name,lst,*_) in enumerate(F):
    for l,p in lst:
        for i in find(l,p): fam_of.setdefault(i,k)
# --- H-Overrides (Einschaetzung des Helfers; Grund wird im Feld angegeben)
HO={
 'G-B1-L02-G+S':('mittel','Apposition: haeufig bei Namen/Titeln, aber unauffaellig'),
 'G-B2-L26-G1F':('mittel','e-Deklination: wenige, dafuer sehr haeufige Woerter (res, dies, fides)'),
 'G-B2-L26-G2F':('mittel','u-Deklination: wenige, dafuer haeufige Woerter (manus, exercitus, impetus)'),
 'G-B2-L26-GESCHAFFT':('mittel','Uebersicht 5 Deklinationen'),
 'G-B2-L49-G2F':('niedrig','Sonderformen dic, duc, fac, fer: nur im Imperativ'),
 'G-B2-L37-G2S':('mittel','quod-Saetze: haeufig, aber wenige Konstruktionen'),
 'G-B2-L40-G1S':('mittel','ipse: haeufig, aber seltener als hic/ille/is'),
 'G-B2-L40-G1F':('mittel','ipse: Formen'),
 'G-B2-L41-G1F':('mittel','idem: mittlere Haeufigkeit'),
 'G-B2-L46-G1F':('niedrig','iste: selten ausserhalb Cicero-Reden'),
 'G-B2-L28-G+S':('mittel','reflexive Passiv-Uebersetzung: Uebersetzungshilfe'),
 'G-B1-L17-G2S':('mittel','Dativus possessivus (mihi est): mittlere Haeufigkeit'),
 'G-B2-L35-GS':('niedrig','Gen. subiectivus/obiectivus: selten, Uebersetzungsproblem'),
 'G-B2-L46-G2S':('niedrig','Adjektive mit Genitiv: selten'),
 'G-B1-L21-G3S':('mittel','Genitivus possessivus'),
 'G-B3-L61-G2S':('mittel','Genitivus partitivus: in Cicero haeufig'),
 'G-B3-L61-G1S':('niedrig','Gen./Abl. qualitatis: selten'),
 'G-B3-L61-WHS':('mittel','Wiederholung Genitiv/Ablativ'),
 'G-B3-L66-G1F':('niedrig','quisquis/quicumque: selten'),
 'G-B3-L66-G2S':('mittel','Konjunktiv im Relativsatz'),
 'G-B3-L68-G1S':('mittel','Relativsatz ohne Bezugswort'),
 'G-B3-L68-G2S':('mittel','verschraenkte Relativsaetze: in Cicero/Caesar anzutreffen, selten'),
 'G-B3-L60-G1F':('niedrig','Semideponentien: wenige Verben (audere, gaudere, fieri...)'),
 'G-B3-L59-G2F':('mittel','Partizipien der Deponentien: haeufig in Texten (secutus, usus)'),
 'G-B3-L54-G1S':('mittel','AcI Nachzeitigkeit: seltener als Gleich-/Vorzeitigkeit'),
 'G-B3-L54-G1F':('niedrig','Infinitiv Futur: Formen selten'),
 'G-B3-L54-G2F':('niedrig','PFA mit esse: selten'),
 'G-B2-L31-G1F':('mittel','Inf. Perfekt Passiv: Formen mittel'),
 'G-B2-L31-G1S':('mittel','Inf. Passiv im AcI: mittel'),
 'G-B2-L31-GESCHAFFT':('mittel','Uebersicht Infinitive'),
 'G-B2-L45-G2F':('mittel','Konjunktiv Perfekt: Formen'),
 'G-B2-L45-G2Sa':('mittel','Konjunktiv Perfekt: Verwendung'),
 'G-B3-L57-G1S':('mittel','Hortativ/Iussiv/Prohibitiv: in Reden und Dichtung haeufig'),
 'G-B3-L52-G2S':('niedrig','Ablativ des Vergleichs: selten'),
 'G-B3-L52-G1F':('mittel','unregelmaessige Komparation: wenige, haeufige Formen (melior, maior, plus)'),
 'G-B1-L19-G2F':('niedrig','Zahlwoerter 1-12'),
 'G-B2-L29-G2F':('niedrig','Zahlwoerter 11-2000'),
 'G-B2-L29-G1S':('mittel','Praedikativum: mittlere Haeufigkeit, aber Uebersetzungsfalle'),
 'G-B3-L63-G1S':('mittel','Gerundivum mit esse'),
 'G-B3-L63-G2S':('mittel','Gerundivum Zweck'),
 'G-B3-L63-GESCHAFFT':('mittel','Uebersicht Dativfunktionen'),
 'G-B1-L22-G3S':('mittel','Ablativus temporis'),
 'G-B1-L08-G+F':('mittel','Neutra der kons. Deklination (nomen, tempus, corpus)'),
 'G-B1-L07-G2F':('mittel','Basisteil kons. Deklination: Bildungsregel'),
 'G-B1-L11-G+F':('mittel','Substantivierung'),
 'G-B1-L12-G+S':('mittel','substantiviertes Neutrum Plural'),
 'G-B1-L14-G2S':('mittel','nolite/noli + Inf.: Prohibitiv der Umgangssprache'),
 'G-B1-L18-G2S':('niedrig','Akkusativ der Ausdehnung'),
 'G-B1-L20-G3S':('mittel','Reflexivitaet im AcI: Teilregel des AcI, seltener als der AcI selbst'),
 'G-B2-L27-G1Sb':('mittel','Urheberangabe ab+Abl.: bei Passiv haeufig, aber eigene Teilregel'),
 'G-B2-L27-G2F':('mittel','Imperfekt/Futur Passiv: Formen seltener als Praesens/Perfekt Passiv'),
 'G-B2-L33-G1S':('mittel','PPA als PC: seltener als PPP-PC (Praesenspartizip nom. 9 Belege Caesar BG, Byrne) [ABGERUFEN, Zusammenfassung]'),
 'G-B2-L33-G2S':('mittel','PPA als PC: Adverbiale'),
 'G-B2-L34-G1S':('mittel','weitere Sinnrichtungen des PC: Teilregel'),
 'G-B2-L34-G2S':('mittel','Uebersetzungsmoeglichkeiten PC: Uebersetzungstechnik'),
 'G-B2-L38-G2S':('niedrig','ne nach Furchtverben: etwa 1/100 so haeufig wie indirekte Rede nach Byrne [ABGERUFEN, Zusammenfassung]'),
 'G-B2-L39-G2S':('mittel','cum als Praeposition/Subjunktion: Unterscheidungsregel'),
 'G-B2-L44-G1S':('mittel','Abl. abs.: Uebersetzungstechnik'),
 'G-B2-L44-G2S':('mittel','nominaler Abl. abs. (Cicerone consule): seltener als mit Partizip'),
 'G-B2-L47-G2S':('mittel','indirekte Fragesaetze: in Cicero/Caesar regelmaessig, seltener als ut/cum-Saetze'),
 'G-B3-L54-G3S':('niedrig','Konjunktiv Nachzeitigkeit (-urus sim/essem): selten'),
 'G-B2-L31-G2F':('niedrig','dives, pauper, vetus: wenige Einzelwoerter'),
 'G-B2-L45-G1S':('mittel','Konjunktiv Praesens: Verwendung'),
 'G-B2-L37-G1S':('mittel','cum temporale mit Indikativ'),
}
FIXH=lambda s: {'hoch':2,'mittel':1,'niedrig':0}[s]
# --- Lektionstexte
lt=json.load(open('/home/claude/latein/bestand/lesetexte.json',encoding='utf-8'))
start={}
for L in lt['lektionen']:
    try: start[(L['band'],L['lektion'])]=int(str(L['seiten']).split('-')[0])
    except: pass
texts=[]
for L in lt['lektionen']:
    for t in L['lesetexte']:
        texts.append((L['lektion'],t))
for a in lt['zwischenabschnitte']:
    for t in a['lesetexte']:
        cand=[(sp,k[1]) for k,sp in start.items() if k[0]==t['band'] and sp<=(t.get('seite') or a['seite_von'])]
        les=max(cand)[1] if cand else None
        texts.append((les,t))
def lines(t):
    out=[]
    for k in ('grammatik_im_text','neu_in_diesem_text'):
        v=t.get(k)
        if isinstance(v,list): out+=[str(x).lower() for x in v]
    return out
tl=[(l,lines(t),t['id']) for l,t in texts]
def fam_match(k,lns):
    tr,tn=F[k][2],F[k][3]
    for x in lns:
        if re.search(tr,x) and not (tn and re.search(tn,x)): return True
    return False
fam_texts={}
for k in range(len(F)):
    fam_texts[k]={tid:(l,fam_match(k,lns)) for l,lns,tid in tl}
# --- Uebungen je Schritt
uz=json.load(open('/home/claude/latein/bestand/uebung_ziel_zuordnung.json',encoding='utf-8'))
z2s={x['id']:x['schritt_id'] for x in kann}
ueb=collections.defaultdict(set); ueb_hoch=collections.defaultdict(set)
for z in uz['zuordnungen']:
    zs=list(z.get('ziele_zugeordnet',[]))+list(z.get('ergaenzte_ziele',[]))
    for x in zs:
        sid=z2s.get(x)
        if sid:
            ueb[sid].add(z['uebung_id'])
            if z['sicherheit']=='hoch': ueb_hoch[sid].add(z['uebung_id'])
def ulesson(u): return int(u.split('-')[2][1:])
kart=collections.defaultdict(collections.Counter)
for x in kann: kart[x['schritt_id']][x['art']]+=1
# --- Lehrplan
lp=json.load(open('/home/claude/plan/lehrplan_anforderungen.json'.replace('/home/claude/plan','/home/claude/latein/plan'),encoding='utf-8'))
lp_j=collections.defaultdict(set); lp_bilden=collections.defaultdict(bool)
for a in lp['anforderungen']:
    for i in a['adeamus_ids']:
        if a['jgst']>0: lp_j[i].add(a['jgst'])
        if re.search(r'\bbilden\b',a['anforderung'].lower()): lp_bilden[i]=True
OB={ # 9/10 ausdruecklich (oratio obliqua: AcI + Konjunktiv im Nebensatz/Zeitenfolge)
 'G-B1-L17-G1S','G-B1-L18-G1S','G-B3-L54-G1S','G-B1-L20-G3S','G-B2-L31-G1S',
 'G-B2-L38-G1S','G-B2-L38-G2S','G-B2-L39-G1S','G-B2-L45-G1S','G-B2-L45-G2Sa','G-B2-L45-G2Sb','G-B2-L47-G2S','G-B3-L54-G3S',
 'G-B2-L36-G1F','G-B2-L36-G2F','G-B2-L45-G1F','G-B2-L45-G2F'}
VT=(20,5) # Schwellen Voraussetzungsrolle: hoch >=20, mittel >=5
def vrole(t): return 'hoch' if t>=VT[0] else ('mittel' if t>=VT[1] else 'niedrig')
rows={}
for s in steps:
    i=s['id']; k=fam_of[i]; fam=F[k]
    H,why=HO.get(i,(fam[4],fam[5]))
    beleg=('[ABGERUFEN' in why) if i not in HO else False
    T=K[i]['transitiv_neustoff']; Td=K[i]['direkt_neustoff']
    V=vrole(T)
    later=[(tid,m) for tid,(l,m) in fam_texts[k].items() if l is not None and l>s['lektion']]
    ntl=len(later); nm=sum(1 for _,m in later if m)
    nall=sum(1 for tid,(l,m) in fam_texts[k].items() if m)
    ueb_s=ueb.get(i,set()); ueb_sp=[u for u in ueb_s if ulesson(u)>s['lektion']]
    uebung=s['art_des_schritts'] in ('uebersicht','wiederholung')
    rows[i]=dict(g_id=i,band=s['band'],lektion=s['lektion'],schritt=s['schritt'],titel=s['titel'],art_des_schritts=s['art_des_schritts'],
      tragfaehigkeit=T,tragfaehigkeit_direkt=Td,tragfaehigkeit_alle_schritte=K[i]['transitiv_alle'],
      uebungen=len(ueb_s),uebungen_hoch_sicher=len(ueb_hoch.get(i,())),uebungen_spaetere_lektionen=len(ueb_sp),
      textvorkommen=nm,textvorkommen_spaetere_texte_gesamt=ntl,textvorkommen_anteil=round(nm/ntl,2) if ntl else None,textvorkommen_alle_texte=nall,
      textfamilie=fam[0],lehrplan_klasse=(min(lp_j[i]) if lp_j.get(i) else None),lehrplan_klassen=sorted(lp_j.get(i,())),
      lehrplan_verlangt_bilden=bool(lp_bilden.get(i)),lehrplan_9_10='ausdruecklich (oratio obliqua: AcI/Konjunktiv im Nebensatz)' if i in OB else 'nur pauschal (Grammatik wiederholen und vertiefen)',
      haeufigkeit=H,haeufigkeit_familie=fam[4],haeufigkeit_grund=why,haeufigkeit_beleg=beleg,voraussetzungsrolle=V,kann_arten=dict(kart.get(i,{})))
# --- Stufenregel
def stufe_regel(H,V):
    if H=='hoch' or V=='hoch': return 1
    if H=='niedrig' and V=='niedrig': return 3
    return 2
for i,r in rows.items():
    if r['art_des_schritts'] in ('uebersicht','wiederholung'): continue
    r['stufe']=stufe_regel(r['haeufigkeit'],r['voraussetzungsrolle'])
    r['kern']=(r['haeufigkeit']=='hoch' and r['voraussetzungsrolle']=='hoch')
# Uebersichts-/Wiederholungsschritte erben: wichtigste (kleinste) Stufe ihrer Voraussetzungen im Bestand (nur Neustoff, gleiche Lektion oder frueher), sonst Familie
for i,r in rows.items():
    if 'stufe' in r: continue
    pre=[p for p in K[i]['voraussetzt'] if 'stufe' in rows[p] and rows[p]['art_des_schritts'] not in ('uebersicht','wiederholung')]
    base=stufe_regel(r['haeufigkeit'],r['voraussetzungsrolle'])
    # Bezug eng: Bezugsschritte der gleichen Familie, sonst alle aufgeloesten
    fam_pre=[p for p in pre if fam_of[p]==fam_of[i]] or pre
    if fam_pre:
        cnt=collections.Counter(rows[p]['stufe'] for p in fam_pre)
        top=max(cnt.values()); m=min(x for x,c in cnt.items() if c==top)
        r['stufe']=m; r['kern']=False
        r['_erbt']='Uebersichtsschritt: Stufe %d = haeufigste Stufe seiner %d Bezugsschritte (Gleichstand: die kleinere); eigene Regel haette %d ergeben'%(m,len(fam_pre),base)
    else: r['stufe']=base; r['kern']=False; r['_erbt']='Uebersichtsschritt ohne aufgeloeste Bezugsschritte: eigene Regel'
# Zielstufe
for i,r in rows.items():
    form=(r['art_des_schritts']=='formenlehre')
    st=r['stufe']
    if st==1: z='aktiv bilden können' if form else 'sicher erkennen und übersetzen'
    elif st==2: z='sicher erkennen und übersetzen'
    else: z='nur erkennen'
    why=''
    if r['lehrplan_verlangt_bilden']:
        if z=='nur erkennen': z='sicher erkennen und übersetzen'; why='Lehrplan Bayern nennt "bilden" fuer diesen Schritt; Stufe 3 allein haette "nur erkennen" ergeben'
        elif z=='sicher erkennen und übersetzen' and form: z='aktiv bilden können'; why='Lehrplan nennt "bilden" (Formenlehre)'
    r['zielstufe_vorschlag']=z; r['_zielgrund']=why
# unsicher + grund
THR=VT
for i,r in rows.items():
    u=[]
    if r['art_des_schritts'] in ('uebersicht','wiederholung'): u.append('Uebersichts-/Wiederholungsschritt: Stufe geerbt, kein eigener Lernstoff')
    if not r['haeufigkeit_beleg']: u.append('Haeufigkeit ist Einschaetzung des Helfers (kein Zahlenbeleg fuer diesen Schritt)')
    a,b=r['tragfaehigkeit'],THR
    if abs(a-VT[0])<=2 or abs(a-VT[1])<=1: u.append('Tragfaehigkeit %d liegt nahe an einer Schwelle (%d/%d)'%(a,VT[1],VT[0]))
    if r['textvorkommen_anteil'] is not None and r['textvorkommen_spaetere_texte_gesamt']>=10:
        if r['haeufigkeit']=='hoch' and r['textvorkommen_anteil']<0.10: u.append('Gegenprobe Text: nur %d %% der spaeteren Buchtexte nennen das Phaenomen, Einschaetzung "hoch" ist dadurch nicht gestuetzt'%round(100*r['textvorkommen_anteil']))
        if r['haeufigkeit']=='niedrig' and r['textvorkommen_anteil']>=0.30: u.append('Gegenprobe Text: %d %% der spaeteren Buchtexte nennen das Phaenomen, Einschaetzung "niedrig" ist dadurch nicht gestuetzt'%round(100*r['textvorkommen_anteil']))
    nstw=[x for x in K if i in K[x]['voraussetzt'] and K[x]['voraussetzt'][i]=='explizit']
    ndir=[x for x in K if i in K[x]['voraussetzt']]
    if ndir and not nstw: u.append('Tragfaehigkeit beruht nur auf Stichwort-Zuordnung freier Voraussetzungstexte (keine explizite Stellenangabe)')
    r['unsicher']='; '.join(u)
    g=[]
    g.append('Haeufigkeit %s'%r['haeufigkeit'])
    g.append('Voraussetzungsrolle %s (%d spaetere Neustoff-Schritte direkt/indirekt, davon direkt %d)'%(r['voraussetzungsrolle'],r['tragfaehigkeit'],r['tragfaehigkeit_direkt']))
    if '_erbt' in r: g.append(r['_erbt'])
    else:
        rr='Regel: '+('H=hoch' if r['haeufigkeit']=='hoch' else '')+(' ODER ' if r['haeufigkeit']=='hoch' and r['voraussetzungsrolle']=='hoch' else '')+('V=hoch' if r['voraussetzungsrolle']=='hoch' else '')
        if r['stufe']==1: g.append('Stufe 1 weil '+' und '.join([x for x in ['Haeufigkeit hoch' if r['haeufigkeit']=='hoch' else '','Voraussetzungsrolle hoch' if r['voraussetzungsrolle']=='hoch' else ''] if x]))
        elif r['stufe']==3: g.append('Stufe 3 weil Haeufigkeit niedrig und Voraussetzungsrolle niedrig')
        else: g.append('Stufe 2 (weder Haeufigkeit noch Rolle hoch, aber nicht beides niedrig)')
    g.append(r['haeufigkeit_grund'])
    r['grund']='; '.join(g)
out=[]
for s in steps:
    r=rows[s['id']]
    for k in ('_erbt',):
        r.pop(k,None)
    zg=r.pop('_zielgrund')
    if zg: r['zielstufe_grund']=zg
    out.append(r)

FIXMAP=[('Zeitverhaeltnisse','Zeitverhältnisse'),('alltaeglich','alltäglich'),('aufgeloeste','aufgelöste'),('gehoeren','gehören'),('haette','hätte'),('spaetere','spätere'),('spaeteren','späteren'),('Spaeter','Später'),('spaeter','später'),('Aufgeloest','Aufgelöst'),('aufgeloest','aufgelöst'),('woerter','wörter'),('erwaehnt','erwähnt'),('frueh','früh'),('einzufuehren','einzuführen'),('Uebung','Übung'),('Ueber','Über'),('zaehl','zähl'),('fuehr','führ'),('Gruende','Gründe'),('Beleg','Beleg'),('Einschaetzung','Einschätzung'),('Haeufig','Häufig'),('haeufig','häufig'),('Tragfaehigkeit','Tragfähigkeit'),('tragfaehigkeit','tragfähigkeit'),('ausserhalb','außerhalb'),('Woerter','Wörter'),('Uebersetz','Übersetz'),('Uebersicht','Übersicht'),('Uebersichts','Übersichts'),('Praesens','Präsens'),('Praeposition','Präposition'),('Praedikat','Prädikat'),('Saetze','Sätze'),('saetze','sätze'),('Phaenomen','Phänomen'),('Reflexivitaet','Reflexivität'),('verschraenkte','verschränkte'),('Erzaehl','Erzähl'),('ausdruecklich','ausdrücklich'),('dafuer','dafür'),('fuer','für'),('ueber','über'),('Staedte','Städte'),('unauffaellig','unauffällig'),('Begruendung','Begründung'),('moeglich','möglich'),('Moeglich','Möglich'),('ausdruecke','ausdrücke'),('maessig','mäßig'),('praesentien','präsentien'),('Praesenspartizip','Präsenspartizip'),('praesens','präsens'),('Praedikativ','Prädikativ'),('Gegenueber','Gegenüber'),('Falle','Falle'),('Haelfte','Hälfte'),('Ersatz der 3.','Ersatz der 3.'),('Uebungs','Übungs'),('Zusatz','Zusatz'),('muessen','müssen'),('koennen','können'),('Stuetz','Stütz'),('gestuetzt','gestützt'),('Praenomen','Pränomen'),('fruehe','frühe'),('Fruehe','Frühe')]
def fixs(x):
    if isinstance(x,str):
        for a,b in FIXMAP: x=x.replace(a,b)
        return x
    if isinstance(x,dict): return {k:fixs(v) for k,v in x.items()}
    if isinstance(x,list): return [fixs(v) for v in x]
    return x
out=[{k:(fixs(v) if k in ('haeufigkeit_grund','grund','unsicher','zielstufe_grund','textfamilie','lehrplan_9_10') else v) for k,v in r.items()} for r in out]
meta={'stand':'2026-12-11','erzeugt_von':'Recherche-Helfer, Skripte /home/claude/skripte/gewichtung_gr/','regel':{'voraussetzungsrolle_schwellen':{'hoch':'>=%d'%VT[0],'mittel':'>=%d'%VT[1],'niedrig':'<%d'%VT[1]},'stufe':'1 wenn Haeufigkeit hoch ODER Voraussetzungsrolle hoch; 3 wenn beides niedrig; sonst 2; Uebersichtsschritte erben die kleinste Stufe ihrer Bezugsschritte'},
 'graph':{'voraussetzungsangaben':sum(len(s['voraussetzungen']) for s in steps),'unaufgeloest':G['unaufgeloest'],'verweise_ignoriert':G['verweise']}}
json.dump({'meta':meta,'schritte':out},open('/home/claude/latein/plan/wichtigkeit_grammatik.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(out))
c=collections.Counter(r['stufe'] for r in out); print(c)
print(collections.Counter((r['band'],r['stufe']) for r in out))
print(collections.Counter((r['haeufigkeit'],r['voraussetzungsrolle']) for r in out))
print(collections.Counter(r['zielstufe_vorschlag'] for r in out))
print(len(texts),sum(1 for l,t in texts if l is None))
