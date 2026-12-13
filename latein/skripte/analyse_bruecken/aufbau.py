import sys,re,json
sys.path.insert(0,'/home/claude/skripte/analyse_bruecken')
from lib import *
from familien_patch import FAM
from bausteine import *
ZW='/home/claude/latein/plan/ab_zwischen/'
N=len(L)
# ---- Brücken einlesen
DE_ROH={'Konfidenz','Lapislazuli','voluptuös','Aperitif','Läsion','vulnerabel','Konspekt','Kalamität','Okular','Monokel','Veneration','Reverenz','Konzil','Arbiter','Arbitrage','indigniert','Postulat','postulieren','Hortativ','Hostilität','Plebs','Patrizier','Laudatio','Orator','Libretto','Ferrum (Fe)','Humerus (Oberarmknochen)','sanguinisch','Insomnie','Somnambule','Intranet','intravenös','Okzident','Pönale','Opinion Leader','Edikt','Bovine','Desiderat','Spatium','Vitium (Herzfehler)','Proximität','Kustos','Konsil','Konskription','Sakristei','Zensus','Pein','Adept','Aszendent','Inferno','Adjutant','Injurie','Fluktuation','Libero','Konfirmation','Konjunktiv','Reliquie','Orakel','Magnat','Impetus','Sanatorium','Kondition','Tutor','Dekret','Resolution','Solvenz','Konverter','Judikatur','Judiz','Judikative','Okkasion','Dignität','Kaptiv','Appell','Appellieren','Obduktion','Opportunist','Perpetuum mobile','Quantum','Epistel','Transfer','Beate (Vorname)','Aurum (Au)','Aquila (Sternbild)','Fossil','mundan','Horti-','Zelle','Aktion'}
EN_HOCH={'conscription','contend','atrocious','atrocity','venom','ignite','deter','ample','erect','oppress','volatile','adverse','adversary','molest','pious','lesion','conspicuous','contempt','merit','celestial','aquiline','edict','concede','concession','decree','mundane','deficient','revere','reverence','arbitrary','arbitrate','quota','eloquent','venerate','menace','menacing','retain','inevitable','recitation','dispose','disposal','pertain','adhere','adhesive','vex','vexed','tedious','sapient','sane','sanitary','vulgar','condolence','sustain','sustainable','deliberate','impulse','perpetual','vice','vicious','magnify','magnificent','celerity','indignant','prey','predator','conspicuous','proper','property','terrestrial','seat','dictate'}
BR={}
for f in ['b01','b02','b03','b04','b05','b06','b07','b08','b09']:
    for line in open(ZW+f+'.txt',encoding='utf-8'):
        line=line.rstrip('\n')
        if not line.strip(): continue
        p=line.split('|')
        i=int(p[0])
        if len(p)>1 and p[1]=='x': BR.pop(i,None); continue
        p+=['']*(5-len(p))
        st=p[1].strip()
        de=[x.strip() for x in p[2].split(',') if x.strip()]
        en=[]
        for x in p[3].split(';'):
            x=x.strip()
            if not x: continue
            if '=' in x:
                a,b=x.split('=',1); en.append({'wort':a.strip(),'deutsch':b.strip()})
            else: en.append({'wort':x,'deutsch':''})
        de=[x for x in de if x not in DE_ROH]
        en=[x for x in en if x['wort'].lower() not in EN_HOCH]
        if st=='m' and not de and not en: st=''
        if st=='s' and not de and not en: st=''
        BR[i]={'staerke':st,'de':de,'en':en,'warn':p[4].strip()}
VERW={77:'hinweis',503:'verwechslung',543:'verwechslung',576:'verwechslung',1023:'verwechslung',113:'verwechslung',1020:'verwechslung',461:'verwechslung',1217:'hinweis',453:'verwechslung',35:'verwechslung'}
# ---- Familientyp
MUSTER=('Korrelative','Ortsadverbien','Demonstrativa','Possessiva','Adverbien auf')
FUNK=('tam (so)','sī (wenn)','et (und)','nōn (nicht)','nam (denn)','ut','itaque','quam (als','quidem','numquam','inde (von','intrā','necesse','quis (Frage','ante (vor)','post (nach)')
def ftyp(n):
    if n.startswith(MUSTER): return 'muster'
    if n.startswith(FUNK): return 'funktionswort'
    return 'wortfamilie'
FA=[]
for n,ids,no in FAM:
    ids=sorted(set(ids))
    FA.append({'name':n,'typ':ftyp(n),'ids':ids,'notiz':no})
fam_of={i:[] for i in range(N)}
for k,f in enumerate(FA):
    for i in f['ids']: fam_of[i].append(k)
# ---- Präfix-Bausteine in Familien
PRE_ASSIGN={}   # idx -> list of (code, variante, basis_idx)
for k,f in enumerate(FA):
    if f['typ']!='wortfamilie': continue
    for m in f['ids']:
        if not L[m]['wortart'].startswith('verb'): continue
        for code,v,rest in prefix_proposals(G[m]):
            cands=[x for x in f['ids'] if x!=m and L[x]['wortart'].startswith('verb') and match(rest,G[x])]
            if cands:
                ex=[x for x in cands if skel(stem(rest))==skel(stem(G[x]))]
                x=min(ex,key=lambda t:(len(G[t]),t)) if ex else min(cands)
                PRE_ASSIGN.setdefault(m,[]).append((code,v,x))
                break
MAN={362:('con-','con',195),240:('con-','co',719),419:('prae-','praeter',414),543:('ob-','oc',None),
 610:('ad-','ad',1221),739:('con-','con',1221),815:('sub-','sub',1221),868:('ob-','ob',1221),951:('ex-','e',1221),
 1011:('ad-','a',61),877:('con-','con',61),1122:('prae-','prae',16),487:('in- (hinein)','in',16),741:('in- (hinein)','in',144),
 1172:('ad-','ad',443),1251:('dis-','di',443),1155:('con-','con',100),1033:('con-','col',121),569:('prae-','prae',278),137:('prae-','prae',80),
 1132:('contra-','contra',443),1207:('in- (hinein)','in',95),
 1246:None}
for m,v in MAN.items():
    if v is None: continue
    PRE_ASSIGN[m]=[v]
for m in (610,739,815,868,951): pass
NEG=[381,438,910,949,871,775,912,770,836,745,1215,1090]
if __name__=='__main__':
    print(len(PRE_ASSIGN))
