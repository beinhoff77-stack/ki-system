# -*- coding: utf-8 -*-
"""Kopie von /home/claude/skripte/gewichtung_gr/graph.py (Voraussetzungsgraph aus lernziele.json; Begriffstabelle von Hand). Unveraendert bis auf den Ausgabepfad -> graph_aufwand.json"""
import json, re, sys, collections
BASE='/home/claude/latein/bestand/lernziele.json'
d=json.load(open(BASE,encoding='utf-8'))
steps=[x for x in d if x['typ']=='schritt']
ids=[s['id'] for s in steps]
pos={i:k for k,i in enumerate(ids)}
def parts(i):
    p=i.split('-'); return int(p[2][1:]), '-'.join(p[3:])
lessonof={i:parts(i)[0] for i in ids}
sufof={i:parts(i)[1] for i in ids}
def find(l,prefix):
    return [i for i in ids if lessonof[i]==l and sufof[i].upper().startswith(prefix.upper())]

# Begriffs-Tabelle (Kleinbuchstaben-Regex -> [(Lektion, Praefix)]); nur wenn keine explizite Stellenangabe aufgeloest wurde
C=[
 (r'konjunktiv perfekt|konj\. perfekt', [(45,'G2F')]),
 (r'konjunktiv plusquamperfekt', [(36,'G2F')]),
 (r'konjunktiv präsens', [(45,'G1F')]),
 (r'konjunktiv imperfekt', [(36,'G1F')]),
 (r'konjunktiv ii', []),
 (r'irrealis der gegenwart', [(36,'G1S')]),
 (r'konjunktiv im nebensatz', [(38,'G1S'),(39,'G1S')]),
 (r'konjunktiv im hauptsatz', [(56,'G1S'),(56,'G2S'),(57,'G1S')]),
 (r'einendige adjektive', [(31,'G2F'),(19,'G1F')]),
 (r'infinitive? präsens/perfekt|infinitive? präsens und perfekt', [(1,'G1F'),(18,'G1F')]),
 (r'infinitiv perfekt', [(18,'G1F')]),
 (r'infinitiv präsens', [(1,'G1F')]),
 (r'perfektstamm|perfektarten|perfektstammbildungen|v-/u-perfekt', [(13,'G1F'),(13,'G2F'),(15,'G1F'),(15,'G2F')]),
 (r'perfekt passiv|passiv perfektstamm', [(30,'G2F')]),
 (r'präsens passiv', [(27,'G1F')]),
 (r'bausteinprinzip', [(1,'G1F')]),
 (r'kasus und numerus', [(1,'G2F'),(1,'G4F')]),
 (r'^genus', [(1,'G2F')]),
 (r'subjekt, objekt, prädikat|subjekt, prädikat|subjekt und prädikat|subjekt, objekt|subjekt.?objekt', [(1,'G3S'),(3,'G2S')]),
 (r'akkusativ-objekt', [(3,'G2S')]),
 (r'prädikatsnomen', [(5,'G2S')]),
 (r'apposition', [(2,'G+S')]),
 (r'attribut', [(11,'G1S')]),
 (r'kng|kongruenz', [(11,'G1F'),(11,'G1S')]),
 (r'a-/o-deklination|a-, o-|a-/o-dekl|o-deklination', [(1,'G2F'),(1,'G4F'),(3,'G2F')]),
 (r'adjektive der kons', [(19,'G1F')]),
 (r'kons(onantische)?\.? ?deklination|deklinationen|\bt1\b', [(5,'G1F'),(7,'G2F')]),
 (r'^t2 ', [(11,'G1F'),(19,'G1F')]),
 (r'konjugationsklassen|konjugationsklasse|a-/e-/i-konjugation|a-/e-konjugation|sonderkonjugationen', [(1,'G1F'),(2,'G3F'),(4,'G1F'),(5,'G2F')]),
 (r'personalendungen|präsens aktiv', [(3,'G1F')]),
 (r'imperativ', [(2,'G2F')]),
 (r'imperfekt', [(16,'G1F')]),
 (r'futur i\b', [(23,'G1F'),(23,'G2F')]),
 (r'futur ii', [(24,'G2F')]),
 (r'plusquamperfekt', [(22,'G1F')]),
 (r'perfekt\b', [(13,'G1F'),(13,'G2F'),(15,'G1F'),(15,'G2F')]),
 (r'stammformen', [(15,'G2F')]),
 (r'\besse\b', [(5,'G2F')]),
 (r'ppp|partizip perfekt passiv', [(30,'G1F')]),
 (r'ppa', [(33,'G1F')]),
 (r'pfa', [(53,'GS-F')]),
 (r'\bpc\b|participium', [(32,'G1S'),(32,'G2S')]),
 (r'abl\. abs|ablativus absolutus', [(43,'GS')]),
 (r'\baci\b', [(17,'G1S')]),
 (r'passiv', [(27,'G1F')]),
 (r'relativsatz|relativsätze', [(12,'G1S')]),
 (r'relativpronomen|\bt3\.4', [(12,'G1F'),(12,'G2F')]),
 (r'interrogativpronomen|\bt3\.5', [(47,'G1F')]),
 (r'adverbialsatz|adverbialsätze|subjunktion', [(24,'G1S')]),
 (r'indirekter fragesatz|indirekte fragesätze', [(47,'G2S')]),
 (r'zeitenfolge|consecutio', [(45,'G2Sb')]),
 (r'gerundium', [(55,'G1F')]),
 (r'gerundivum', [(62,'GF')]),
 (r'dativ', [(6,'G1F'),(6,'G1S')]),
 (r'genitiv', [(7,'G1F'),(7,'G1S')]),
 (r'ablativ', [(8,'G1F'),(8,'G1S')]),
 (r'akkusativ', [(3,'G2F'),(3,'G2S')]),
 (r'hic, haec|ille, illa|ille', [(28,'G1F'),(28,'G2F')]),
 (r'is, ea, id|personalpronomina der 3', [(10,'G2F')]),
 (r'zahlen 1|numeralia', [(19,'G2F')]),
 (r'steigerung|komparation|komparativ', [(51,'G1F')]),
 (r'deponentien', [(58,'G1F'),(59,'G1F')]),
 (r'partizipien', [(30,'G1F'),(33,'G1F')]),
 (r'hortativ|optativ', [(56,'G1S'),(57,'G1S')]),
 (r'verneinter imperativ|nōlī', [(14,'G2S')]),
 (r'infinitiv', [(1,'G1F')]),
]
OVR={  # Sonderfaelle
 'G1/G2/G3 der L1 (a-/e-Konjugation)': [(1,'G1F'),(1,'G3F')],
 'L1-L8 (Deklinationen a-/o-)': [(1,'G2F'),(1,'G4F'),(3,'G2F'),(5,'G1F')],
 'L1-L8 (a-/o-Deklination, Kasus)': [(1,'G2F'),(1,'G4F'),(3,'G2F'),(6,'G1F'),(7,'G1F'),(8,'G1F')],
 'L1-L2 (a-/e-/i-Konjugation)': [(1,'G1F'),(2,'G3F')],
 'L5 G2 F (esse, posse)': [(5,'G2F'),(6,'G2F')],
 'L1 Ü6 (Artikel), L1 Ü2a (Genus) – Verweise':[],
 'L8 (Ablativ)':[(8,'G1F')],
 'Personalpronomina der 3. Person':[(10,'G2F')],
 'Ablativ des Mittels, des Grundes, der Trennung':[(8,'G1S'),(8,'G2S')],
 'Kasus und Numerus':[(1,'G2F'),(1,'G4F')],
 'Genus':[(1,'G2F')],
 'Perfekt, Plusquamperfekt':[(13,'G1F'),(22,'G1F')],
 'a-/o-Deklination der Adjektive':[(11,'G1F'),(11,'G2F')],
 'a-/o-Deklination':[(1,'G2F'),(1,'G4F'),(3,'G2F')],
 'L13, L15 (Perfektstämme)':[(13,'G1F'),(13,'G2F'),(15,'G1F'),(15,'G2F')],
 'Irrealis der Gegenwart':[(36,'G1S')],
 'ut-Sätze mit Konjunktiv':[(38,'G1S')],
 'Zeitverhältnis (Gleichzeitigkeit/Vorzeitigkeit)':[(18,'G1S'),(17,'G1S')],
 'Sinnrichtungen temporal, kausal, konzessiv, modal':[(24,'G1S')],
 'Städtenamen ohne Präposition':[(9,'G1S')],
}
TOK=re.compile(r'(?<![A-Za-zÜü])L(\d{1,2})(?![\d])|(?<![A-Za-z0-9+])(G\+|G\d|GS|GF|WH\d?|G)(?![A-Za-z0-9])\s*(F/S|F|S)?(?![A-Za-zä])')
def explicit(txt,curl):
    out=[]; lesson=curl; seen_L=False; found_token=False
    for m in TOK.finditer(txt):
        if m.group(1):
            lesson=int(m.group(1)); seen_L=True; continue
        g=m.group(2); t=m.group(3) or ''
        if g=='G' and t=='' : continue
        found_token=True
        pref=g+('' if g in('GS','GF') else '')
        tl=[t] if t!='F/S' else ['F','S']
        if g=='G' and t: pref='G'; 
        for tt in (tl if t else ['']):
            p=(g+tt) if g not in ('G',) else ('G'+tt)
            if g=='G' and tt: p='G'+tt   # 'G S' -> 'GS'
            r=find(lesson,p)
            out+=r
    return out, found_token
res={}
edges=collections.defaultdict(dict)   # step -> {prereq: art}
unres=[]; verw=[]; rueck=[]
for s in steps:
    i=s['id']; cl=lessonof[i]
    for txt in s['voraussetzungen']:
        tgt=[]; art=None
        if txt in OVR:
            for l,p in OVR[txt]: tgt+=find(l,p)
            art='stichwort'
        else:
            tgt,ft=explicit(txt,cl)
            if tgt: art='explizit'
            else:
                low=txt.lower(); hits=[]
                if low.startswith('konjunktiv') and not re.match(r'konjunktiv im (neben|haupt)',low):
                    for rx,(l,p) in [(r'präsens',(45,'G1F')),(r'imperfekt',(36,'G1F')),(r'(?<![a-z])perfekt',(45,'G2F')),(r'plusquamperfekt',(36,'G2F'))]:
                        if re.search(rx,low): hits+=find(l,p)
                    low=''
                for rx,lst in C:
                    for m in list(re.finditer(rx,low)):
                        for l,p in lst: hits+=find(l,p)
                        low=low[:m.start()]+' '*(m.end()-m.start())+low[m.end():]
                tgt=hits; art='stichwort' if tgt else None
        tgt=[t for t in dict.fromkeys(tgt)]
        # Rueckwaerts/Selbstbezug entfernen
        ok=[t for t in tgt if t!=i and (lessonof[t]<cl or (lessonof[t]==cl))]
        bad=[t for t in tgt if t not in ok]
        if bad: rueck.append((i,txt,bad))
        if ok:
            for t in ok:
                if t not in edges[i] or art=='explizit': edges[i][t]=art
        else:
            if re.search(r'verweis|\bÜ\d|\bÜb\b|\bT\d',txt) and not tgt: verw.append((i,txt))
            else: unres.append((i,txt))
# Zyklen: nur Kanten innerhalb derselben Lektion, die zurueck zeigen (Dateireihenfolge) werden beibehalten, DFS faengt Zyklen ab
def desc(i,rev):
    seen=set(); stack=[i]
    while stack:
        x=stack.pop()
        for y in rev.get(x,()):
            if y not in seen and y!=i: seen.add(y); stack.append(y)
    return seen
rev=collections.defaultdict(set)
for a,dct in edges.items():
    for b in dct: rev[b].add(a)
neu=lambda s: s['art_des_schritts'] in ('formenlehre','satzlehre')
byid={s['id']:s for s in steps}
out={}
for i in ids:
    dd=desc(i,rev)
    out[i]={'direkt_alle':len(rev.get(i,())),
            'direkt_neustoff':sum(1 for x in rev.get(i,()) if neu(byid[x])),
            'transitiv_alle':len(dd),
            'transitiv_neustoff':sum(1 for x in dd if neu(byid[x])),
            'voraussetzt':{k:v for k,v in edges.get(i,{}).items()}}
json.dump({'knoten':out,'unaufgeloest':unres,'verweise':verw,'rueckwaerts':rueck},open('/home/claude/skripte/analyse_aufwand/graph_aufwand.json','w'),ensure_ascii=False,indent=1)
nstr=sum(len(s['voraussetzungen']) for s in steps)
print('Voraussetzungsangaben',nstr,'Kanten',sum(len(v) for v in edges.values()),'explizit',sum(1 for v in edges.values() for a in v.values() if a=='explizit'),'stichwort',sum(1 for v in edges.values() for a in v.values() if a=='stichwort'))
print('unaufgeloest',len(unres),'verweis',len(verw),'rueckwaerts',len(rueck))
for u in unres: print('UNRES',u[0],'|',u[1])
