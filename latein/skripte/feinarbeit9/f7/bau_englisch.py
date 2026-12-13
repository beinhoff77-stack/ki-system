# -*- coding: utf-8 -*-
"""Fassung 7, Teil B: plan/englisch_v3.json (englisch_v2.json bleibt unveraendert)."""
import json,re,copy,collections
P='/home/claude/latein/plan/'
V='/home/claude/latein/bestand/feinarbeit9_vorschlaege/'
G='/home/claude/ergebnisse/gpt/'
v2=json.load(open(P+'englisch_v2.json'))
ent=json.load(open(V+'englisch_entscheidungen.json'))
E={x['lemma_id']:x for x in ent['eintraege']}
LM={x['lemma_id']:x for x in v2['lemmata']}
nicht_umgesetzt=[]; konflikte=[]
# --- 1769: 101 Einzelurteile
g1769={}
quelle_ls={}
for line in open(G+'1769.txt',encoding='utf-8'):
    p=line.rstrip('\n').split(' | ')
    if line.startswith('L-') and len(p)==4: g1769[p[0]]=(p[1],p[2],p[3])
assert set(g1769)==set(E)
# --- 1771-1774: 212 Vorschlaege
g1774={}
for n in (1771,1772,1773,1774):
    for line in open(G+f'{n}.txt',encoding='utf-8'):
        if line.startswith('L-'):
            p=line.rstrip('\n').split(' | ')
            assert len(p)==5,(n,line)
            vor=p[4]; hin=None
            m=re.match(r'^(.*?)\s*\[(.*)\]$',vor)
            if m: vor,hin=m.group(1),m.group(2)
            assert p[0] not in g1774
            g1774[p[0]]=(vor,hin,p[3],n)
# --- 1760 (nur Konfliktprotokoll)
g1760={'L-terra':'land; earth','L-lumen':'light; eyesight, eye','L-auctoritas':'prestige/standing; influence','L-aequus':'equal; fair, just',
 'L-praemium':'reward, wages; price/prize','L-discedere':'to part, go apart; go away, depart','L-noscere':'to get to know, recognize; (perf.) know',
 'L-prohibere':'to keep away, hinder, prevent','L-temptare':'to try/attempt; attack; touch/test','L-afferre':'to bring, carry to; report'}
for k,t in g1760.items():
    if k not in g1774: nicht_umgesetzt.append(('1760',k,'nicht in 1771-1774'))
    elif g1774[k][0]!=t: konflikte.append((k,t,g1774[k][0]))
# --- 1770: Bruecken
br={}
for line in open(G+'1770.txt',encoding='utf-8'):
    if line.startswith('L-'):
        m=re.match(r'^(L-[\w-]+) (.*)$',line.rstrip('\n'))
        br[m.group(1)]=m.group(2)
FALSCHE_FREUNDE={'L-occurrere','L-sollicitare','L-convincere','L-rapere','L-alter','L-conficere','L-cogere','L-familiaris','L-infestus','L-ambulare','L-princeps','L-deducere','L-angustiae','L-simulacrum'}
bridge={}
for k,rest in br.items():
    assert k in LM,k
    if rest.startswith('– '):
        bridge[k]={'bruecke_en':None,'bruecke_warnung':None,'bruecke_entfernt':{'vorher':E[k]['bruecke_en'],'grund':rest[2:]}}
    else:
        m=re.match(r'^(.*?)\s*\((.*)\)$',rest)
        if m: bridge[k]={'bruecke_en':m.group(1),'bruecke_warnung':m.group(2)}
        else: bridge[k]={'bruecke_en':rest,'bruecke_warnung':None}
assert len(bridge)==83
# --- Hinweise aus 1769 ("Grenzen")
HIN1769={'L-supplicare':'1769: Bitten und kultischer Gebrauch belegt; die spezielle Dankbedeutung stammt aus dem Buch; „public“ aus 1759 gestrichen',
 'L-familiaris':'1769: breitere Buchlesart „Verwandter“ kontextabhängig behandeln',
 'L-ne-2':'1769: nach „hindern“ ist die englische Konstruktion wichtiger als isoliertes „that“',
 'L-praeterire':'1769: „pass“ vermeidet die Lesart „sterben“'}
out=copy.deepcopy(v2)
zaehl=collections.Counter()
for x in out['lemmata']:
    k=x['lemma_id']
    stand='v2 unveraendert'; neu=x['englisch_v2']; quelle=None
    if k in E:
        urteil,txt,ls=g1769[k]
        x['streitfall_f9']={'urteil_chatgpt':urteil,'quelle_ls':ls}
        if urteil=='ändern':
            neu=txt; stand='F9 ChatGPT'
        else:
            neu=E[k]['entscheidung_en']
            if neu!=txt: nicht_umgesetzt.append(('1769',k,'ok-Text weicht ab: '+txt))
            stand='v2 unveraendert' if neu==x['englisch_v2'] else 'F9 Helfer'
        if k in HIN1769: x['hinweis_f9']=HIN1769[k]
    elif k in g1774:
        vor,hin,bisher,n=g1774[k]
        assert bisher==x['englisch_v2']
        neu=vor; stand='F9 ChatGPT'
        if hin: x['hinweis_f9']=hin
        x['quelle_f9']='GPT-%d'%n
    x['englisch_v3']=neu
    x['stand']=stand
    b=bridge.get(k)
    x['bruecke_en']=b['bruecke_en'] if b else None
    if b and b.get('bruecke_warnung'): x['bruecke_warnung']=b['bruecke_warnung']
    if b and b.get('bruecke_entfernt'): x['bruecke_entfernt']=b['bruecke_entfernt']
    if k in FALSCHE_FREUNDE: x['falscher_freund']=True
    zaehl[stand]+=1
    if not neu or not neu.strip(): nicht_umgesetzt.append(('Pruefung',k,'ohne englische Angabe'))
m=out['meta']
m['v2_stand']=m.get('stand'); m['v2_status']=m.get('status')
m['stand']='13.12.2026'
m['status']='VORSCHLAG Fassung 3 (F7): v2 + Feinarbeit 9 (Helfer) + Zweitprüfung ChatGPT 1759-1777'
m['hinweis']='Englisch ist Lernhilfe, kein Lösungsschlüssel.'
m['feld_englisch_v3']='englisch_v3 = gültige Fassung; englisch_v2 bleibt zur Nachvollziehbarkeit stehen'
m['stand_bedeutung']={'v2 unveraendert':'Text unverändert gegenüber englisch_v2 (bei den 101 Streitfällen: Helfer-Entscheidung gleich v2)',
 'F9 Helfer':'Streitfall: Entscheidung der Feinarbeit 9 (Helfer), von ChatGPT 1769 als „ok“ bestätigt, weicht von v2 ab',
 'F9 ChatGPT':'Text von ChatGPT (1769: 17 Änderungen an Streitfällen; 1771-1774: 212 Buchabgleich-Vorschläge)'}
m['zahlen_f7']={'stand':dict(zaehl),'lemmata':len(out['lemmata']),'bruecken_positivliste':sum(1 for x in out['lemmata'] if x['bruecke_en']),
 'bruecken_weggelassen':sum(1 for x in out['lemmata'] if x.get('bruecke_entfernt')),'falsche_freunde_markiert':sum(1 for x in out['lemmata'] if x.get('falscher_freund')),
 'bruecken_mit_warnung':sum(1 for x in out['lemmata'] if x.get('bruecke_warnung'))}
json.dump(out,open(P+'englisch_v3.json','w'),ensure_ascii=False,indent=1)
json.dump({'nicht_umgesetzt':nicht_umgesetzt,'konflikte_1760_vs_1771':konflikte,'zahlen':m['zahlen_f7'],'ids_212':sorted(g1774),'ids_101':sorted(E),'ids_bruecke':sorted(bridge)},open('/home/claude/skripte/feinarbeit9/f7/englisch_protokoll.json','w'),ensure_ascii=False,indent=1)
print(m['zahlen_f7']); print('nicht umgesetzt',nicht_umgesetzt); print('konflikte',len(konflikte))
