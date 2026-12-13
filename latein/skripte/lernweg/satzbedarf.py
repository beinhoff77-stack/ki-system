# Satzbedarf L1+L2+Transfer: automatisch (Wortschatz + erzeugte Formen) vs. eigene Saetze. python3 -I
import json,collections,math
B='/home/claude/latein/bestand/'
w=json.load(open(B+'woerter.json'))
W=[x for x in w if x['band']==1 and x['lektion']<=2 and x['art'] in('lernwort','wendung')]
TRANSFER=['verbum','fābula f','puella f','tacēre','respondēre','laudāre','nārrāre','bene']
T=[x for x in w if x['band']==1 and x['lektion']==3 and x['art']=='lernwort' and x['buch_latein'].split(' ')[0] in [t.split(' ')[0] for t in TRANSFER]]
print('Eintraege L1',sum(1 for x in W if x['lektion']==1),'L2',sum(1 for x in W if x['lektion']==2),'Transfer',len(T),[x['buch_latein'] for x in T])
lem=set(x['lemma_id'] for x in W if x.get('lemma_id'))
print('Lemmata L1+L2',len(lem),'Wendungen',sum(1 for x in W if x['art']=='wendung'))
def klass(x):
    g=x['buch_latein'].split(' ')[0].split('/')[0]
    if x['wortart_grob']=='verb':
        if g in('est','sunt'): return 'esse'
        if g.endswith('īre'): return 'i'
        if g.endswith('āre') or g.endswith('ēre'): return 'ae'
        return 'sonst_verb'
    if x['wortart_grob']=='substantiv': return 'n_us' if (x['genus']=='m') else ('n_a' if x['genus']=='f' else 'n_um')
    return 'sonst'
cnt=collections.Counter(); 
for grp,name in ((W,'L1+L2'),(T,'Transfer')):
    c=collections.Counter(klass(x) for x in grp if x['art']=='lernwort'); print(name,dict(c)); cnt.update(c)
verb_n=cnt['ae']+cnt['i']; noun_n=cnt['n_us']+cnt['n_a']+cnt['n_um']
form_verb=verb_n*5+2   # Inf,3Sg,3Pl,ImpSg,ImpPl; esse: est,sunt
form_noun=noun_n*3     # NomSg,NomPl,VokSg
formen=form_verb+form_noun
voc_eigen=cnt['n_us']  # Vokativ -e (maskulin auf -us)
print('Verben',verb_n,'Nomen',noun_n,'Formen Verb',form_verb,'Nomen',form_noun,'gesamt',formen,'Vokativ auf -e',voc_eigen)
eintr=len(W)+len(T)
auto={}
auto['A07 Form bilden (Lemma + Zielbestimmung)']=formen
auto['A06 Form bestimmen (antippen)']=formen
auto['A01 richtige Form waehlen (Stoerantworten aus Paradigma)']=formen
auto['A01 Form -> Grundform/Bedeutung']=formen
auto['A03 Zuordnen-Sets (je 5 Formen)']=math.ceil(formen/5)
auto['Station 5 Formenpaare (Verb 3 Paare, Nomen 1 + Vokativ)']=verb_n*3+noun_n+voc_eigen
auto['A19 Karteikarte (Wort)']=eintr
auto['A11 Latein->Deutsch tippen']=eintr
auto['A01 Bedeutung waehlen (Stoer aus Wortliste)']=eintr
auto['A03 Wortpaar-Sets (je 6 Woerter)']=math.ceil(eintr/6)
auto['Genus/Artikel waehlen (Nomen)']=noun_n
auto['Stamm/Endung trennen (A08/A03 auf Wortform)']=verb_n+noun_n
tot=sum(auto.values())
for k,v in auto.items(): print('%5d  %s'%(v,k))
print('SUMME moeglich',tot)
# Bedarf automatisch (L1+L2+Transfer): Annahmen siehe Dokument
formen_runden=8; satz_runden=5
bed=dict(
 st0=13*3, st4=formen_runden*8, st5=formen_runden*5, st6=formen_runden*5+ 2*5,   # R10 und R6.. teils Form-Items
 wdh_ziel=(15+6)*6, woerter=eintr*5)
print('Bedarf auto',bed,sum(bed.values()))
