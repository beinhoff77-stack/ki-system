import json,re,collections,sys
P='/home/claude/latein/bestand/lesetexte.json'
d=json.load(open(P))
GERMAN_FIELDS={'inhalt','begruendung','fortsetzungsgeschichte','aufbau','kernpunkte','aufgaben_zum_text','was_ein_kind_nach_der_lektion_kann','unsicher','ort_zeit','art','textsorte','themen','kernfakten'}
def walk(o,path=()):
    if isinstance(o,dict):
        for k,v in o.items(): yield from walk(v,path+(k,))
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from walk(v,path+(i,))
    elif isinstance(o,str): yield path,o
strs=list(walk(d))
tok=lambda s:re.findall(r"[A-Za-zÄÖÜäöüßāēīōūĀĒĪŌŪăĕĭŏŭ]+",s)
# Deutsches Vokabular: aus Feldern ohne Latein + Hilfsliste
deu=collections.Counter()
for p,s in strs:
    if p and isinstance(p[-1],str) and p[-1] in GERMAN_FIELDS or (len(p)>1 and p[-2] in GERMAN_FIELDS): 
        for t in tok(s): deu[t.lower()]+=1
# Latein-Verdacht: Token ohne deutsches Vorkommen und mit lateinischer Endung
LAT=re.compile(r'(us|um|am|em|is|os|as|es|ae|ur|nt|mus|tis|tur|bat|bant|it|unt|re|ri|o|a|i|e|u)$')
def latein(t):
    t=t.lower()
    return deu[t]<2 and len(t)>1 and LAT.search(t) is not None
funde=[]
for p,s in strs:
    if 'titel' in p or p[-1]=='abschnitt' or p[-1]=='quelle_datei' : continue
    ts=tok(s); run=0;best=0
    for t in ts:
        if latein(t): run+=1; best=max(best,run)
        else: run=0
    if best>8: funde.append((p,best,s))
print(len(strs),'Strings;',len(funde),'Funde >8 lateinische Wörter am Stück')
for p,b,s in funde: print(b,'/'.join(map(str,p)),'|',s[:200])
json.dump([(list(map(str,p)),b,s) for p,b,s in funde],open('/home/claude/skripte/lesetexte_bau/latein_funde.json','w'),ensure_ascii=False,indent=1)
# belegstellen Längen
mx=[(len(tok(b)),b) for l in d['lektionen'] for t in l['lesetexte'] for b in t['belegstellen_kurz']]+[(len(tok(b)),b) for z in d['zwischenabschnitte'] for t in z['lesetexte'] for b in t['belegstellen_kurz']]
print('Belegstellen',len(mx),'max Wörter',max(mx))
print('>8:',[m for m in mx if m[0]>8])
