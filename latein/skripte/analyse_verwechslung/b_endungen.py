import sys, json, collections; sys.path.insert(0,'/home/claude/skripte/analyse_verwechslung')
from lib import *
import klassen
G3=lade('band3/formen/band3_formen_buch_konsens.json')
T=G3['tabellen']
def cell(f):
    if f.get('status')=='strittig': return None
    return f.get('form')
def raw(c): return c.replace('-','').replace('!','').strip() if c else None
R=[]  # Lesarten
def add(ending,label,klasse,lek,wartgruppe,quelle,hand=False):
    if not ending: return
    R.append({'endung':ending,'endung_roh':strip(ending),'lesart':label,'klasse':klasse,'ab_lektion':lek,'gruppe':wartgruppe,'quelle':quelle,'handergaenzt':hand})
# ---------- Nomen ----------
CASE_L_AO={'Nom.':1,'Akk.':3,'Dat.':6,'Gen.':7,'Abl.':8}
CASE_L_KONS={'Nom.':5,'Akk.':5,'Dat.':6,'Gen.':7,'Abl.':8}
def nomen_tab(tidx, colmap, adjl=None):
    t=T[tidx]
    for z in t['zeilen']:
        lab=z['bezeichnung']; kas=lab.split()[0]
        for ci,(klasse,ci_lek) in colmap.items():
            if ci>=len(z['formen']): continue
            c=cell(z['formen'][ci])
            if not c or '–'==c.strip(): continue
            if '-' in c: end=c.split('-')[-1]
            elif klasse=='e-Dekl.': end=c[1:]
            else: continue
            base=ci_lek(kas)
            add(end,lab,klasse,max(base,adjl or 0),'Nomen','Band 3 Tab. %d'%tidx)
AO=lambda k:CASE_L_AO[k]; KO=lambda k:max(CASE_L_KONS[k],5); NEU=lambda k:max(CASE_L_KONS[k],8)
nomen_tab(0,{0:('a-Dekl.',AO),1:('o-Dekl. (m.)',AO),2:('o-Dekl. (n.)',AO),3:('o-Dekl. (m.)',AO),4:('e-Dekl.',lambda k:26),5:('u-Dekl.',lambda k:26)})
nomen_tab(1,{0:('kons. Dekl. (m./f.)',KO),1:('kons. Dekl. (n.)',NEU),2:('kons. Dekl. (m./f.)',KO),3:('kons. Dekl. (m./f.)',KO),4:('kons. Dekl. (n.)',NEU)})
nomen_tab(2,{0:('o-Dekl. (m.)',AO),1:('a-Dekl.',AO),2:('o-Dekl. (n.)',AO),3:('o-Dekl. (m.)',AO),4:('a-Dekl.',AO),5:('o-Dekl. (n.)',AO)},adjl=11)
nomen_tab(3,{0:('kons. Adj.',KO),1:('kons. Adj.',KO),2:('kons. Adj. (n.)',KO),3:('kons. Adj. (dīves)',KO),4:('kons. Adj. (dīves)',KO),5:('kons. Adj. (dīves)',KO)},adjl=19)
nomen_tab(4,{0:('Komparativ',KO),2:('Komparativ (n.)',KO)},adjl=51)
# Vokativ (Hand): im Buch L2
add('a','Vok. Sg.','a-Dekl.',2,'Nomen','Hand (Lernziel G-B1-L02-G1F)',True)
add('e','Vok. Sg.','o-Dekl. (m.)',2,'Nomen','Hand (Lernziel G-B1-L02-G1F)',True)
# Nominativ-Singular-Ausgaenge der kons. Dekl. (im Buch ohne Bindestrich gedruckt)
for e,lab,kl,l in [('is','Nom. Sg.','kons. Nom. -is',5),('ō','Nom. Sg.','kons. Nom. -ō',5),('or','Nom. Sg.','kons. Nom. -or',5),('ās','Nom. Sg.','kons. Nom. -ās',5),('us','Nom. Sg.','kons. Nom. -us (n.)',8),('e','Nom. Sg.','kons. Nom. -e (n.)',8),('e','Akk. Sg.','kons. Nom. -e (n.)',8)]:
    add(e,lab,kl,l,'Nomen','Hand (Tab. 1, Nom./Akk. ohne Bindestrich)',True)
# Adverb auf -e (L51 G2F)
add('ē','Adverb zum Adjektiv (altus – altē)','Adverb',51,'Nomen','Hand (Lernziel G-B3-L51-G2Fa)',True)
# Gerundium/Gerundivum (L55 / L62)
for e,l,lab in [('ndī',55,'Gerundium Gen.'),('ndō',55,'Gerundium Dat./Abl.'),('ndum',55,'Gerundium Akk.')]:
    add(e,lab,'Gerundium',l,'Verb','Hand (Lernziel G-B3-L55-G1F)',True)
for e,l,lab in [('ndus',62,'Gerundivum Nom. Sg. m.'),('nda',62,'Gerundivum Nom. Sg. f./Nom.+Akk. Pl. n.'),('ndum',62,'Gerundivum Nom./Akk. Sg. n.'),('ndī',62,'Gerundivum Gen. Sg. m./n., Nom. Pl. m.'),('ndō',62,'Gerundivum Dat./Abl. Sg. m./n.')]:
    add(e,lab,'Gerundivum',l,'Verb','Hand (Lernziel G-B3-L62-GF)',True)
# ---------- Verben ----------
STEM={0:'voc',1:'mon',2:'aud',3:'ag',4:'cap'}
KCL={0:'a-Konj.',1:'e-Konj.',2:'i-Konj.',3:'kons. Konj.',4:'kons. Konj. (i)'}
def vlek(tense,pers,ci,passiv):
    if passiv:
        if tense.startswith('Konj. Imperf'): return 36
        if tense.startswith('Konj. Präs'): return 45
        return 27
    if tense=='Inf.': return {0:1,1:1,2:2,3:4,4:4}[ci]
    if tense=='Präs.':
        if ci>=3: return 4
        if pers in('3. Sg.','3. Pl.'): return 1 if ci<2 else 2
        return 3
    if tense=='Imp.': return 2 if ci<3 else 4
    return {'Imperf.':16,'Fut. I':23,'Konj. Imperf.':36,'Konj. Präs.':45}[tense]
def verb_tab(tidx,passiv):
    t=T[tidx]
    for z in t['zeilen']:
        lab=z['bezeichnung']
        if lab.startswith('PPA'): continue
        if ' – ' in lab: tense,pers=lab.split(' – ')
        else:
            parts=lab.split(' ',1); tense=parts[0]; pers=parts[1] if len(parts)>1 else ''
            if lab.startswith('Imp. '): tense,pers='Imp.',lab[5:]
        for ci in range(5):
            if ci>=len(z['formen']): continue
            c=cell(z['formen'][ci])
            if not c: continue
            form=raw(c); st=STEM[ci]
            if not strip(form).startswith(st): continue
            end=form[len(st):]
            lek=vlek(tense,pers,ci,passiv)
            label=f"{tense} {'Pass.' if passiv else 'Akt.'} {pers}".strip()
            if tense=='Inf.': label='Inf. Präs. '+('Pass.' if passiv else 'Akt.')
            add(end,label,KCL[ci],lek,'Verb','Band 3 Tab. %d'%tidx)
verb_tab(29,False); verb_tab(30,True)
# Perfektstamm Aktiv (Tab. 31, Spalte 0)
t=T[31]
PL={'Perf.':13,'Plqupf.':22,'Fut. II':24,'Konj. Perf.':45,'Konj. Plqupf.':36,'Inf.':18}
for z in t['zeilen']:
    lab=z['bezeichnung']
    if lab=='PPP': continue
    if ' – ' in lab: tense,pers=lab.split(' – ')
    else: tense,pers=lab,''
    c=cell(z['formen'][0])
    if not c: continue
    form=raw(c)
    if not form.startswith('vocāv'): continue
    end=form[len('vocāv'):]
    label=(f"{tense} Akt. {pers}".strip()) if tense!='Inf.' else 'Inf. Perf. Akt.'
    add(end,label,'Perfektstamm (alle Konj.)',PL[tense],'Verb','Band 3 Tab. 31')
json.dump(R,open('/home/claude/skripte/analyse_verwechslung/b_lesarten_roh.json','w'),ensure_ascii=False,indent=0)
print(len(R))
