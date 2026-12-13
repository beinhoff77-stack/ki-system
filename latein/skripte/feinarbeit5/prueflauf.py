# Prüfung aller Entscheidungen der Streitfall-Runden 1-4 gegen den Ist-Stand. Aufruf: python3 -I prueflauf.py vorher|nachher
import json,re,sys,unicodedata
B='/home/claude/latein'
PH=sys.argv[1]
def J(p): return json.load(open(B+'/'+p,encoding='utf-8'))
def ws(s): return re.sub(r'\s+',' ',s or '').strip()
def strip(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c))
W={w['id']:w for w in J('bestand/woerter.json')}
SRC={1:J('band1/wortschatz/band1_wortschatz_v4.json'),2:J('band2/wortschatz/band2_wortschatz_v1.json'),3:J('band3/wortschatz/band3_wortschatz_v1.json')}
def wsrc(band,lek,pat,feld='latein'):
    """Quellzeilen (Wortschatz) einer Lektion, deren latein (whitespace-normiert) pat enthält"""
    out=[]
    for l in SRC[band]['lektionen']:
        if l['nr']!=lek: continue
        for w in l.get('woerter') or l.get('wortschatz'):
            if re.search(pat,ws(w['latein'])): out.append(ws(w[feld]))
    return out
def wbest(band,lek,pat,feld='buch_latein'):
    return [ws(w[feld]) for w in W.values() if w['band']==band and w['lektion']==lek and re.search(pat,ws(w['buch_latein']))]
def wblock(band,lek,pat):
    return [ws(w.get('buch_deutsch_block','')) or ws(w['buch_deutsch']) for w in W.values() if w['band']==band and w['lektion']==lek and re.search(pat,ws(w['buch_latein']))]
# Anhang: maßgebliche Fassung
KF={1:'band1/formen/band1_formen_buch_konsens.json',2:'band2/formen/band2_formen_buch_konsens.json',3:'band3/formen/band3_formen_buch_konsens.json'}
AF={2:'band2/formen/band2_formentabellen_buch_A.json',3:'band3/formen/band3_formentabellen_buch_A.json'}
BF={1:'band1/formen/band1_formentabellen_buch_B.json',2:'band2/formen/band2_stammformen_B.json',3:'band3/formen/band3_stammformen_B.json'}
K={b:J(KF[b]+('.vor_feinarbeit5' if PH=='vorher' else '')) for b in KF}; A={b:J(AF[b]) for b in AF}; BB={b:J(BF[b]) for b in BF}
def sfrows(src,band,seite,inf_pat):
    if src=='K': rows=K[band].get('stammformen')
    elif src=='A': rows=A[band]['stammformen'] if band in A else None
    else: rows=BB[band]['stammformen']
    if rows is None: return None
    return [r for r in rows if r['seite']==seite and re.search(inf_pat,strip(r['infinitiv']))]
def massg(band):  # Quelle der maßgeblichen Stammformen
    if band==1: return 'K'
    return 'A' if PH=='vorher' else 'K'
def sf(band,seite,pat,felder=('infinitiv','praesens','perfekt','ppp'),src=None,nr=None):
    s=src or massg(band); rows=sfrows(s,band,seite,pat)
    if rows is None: return ['(nicht vorhanden)']
    if nr is not None: rows=[r for r in rows if r.get('nr')==nr]
    return [', '.join(r.get(f,'') for f in felder if r.get(f,'')!='') for r in rows]
def tab_cells(band,src,seite,titelpat,zeilenpat,spalte=None):
    d=K[band] if src=='K' else (A[band] if src=='A' else None)
    out=[]
    for t in d['tabellen']:
        if t['seite']!=seite or not re.search(titelpat,t['titel']): continue
        for z in t['zeilen']:
            if not re.search(zeilenpat,z['bezeichnung']): continue
            cells=z['formen']
            for i,c in enumerate(cells):
                if spalte is not None and i not in spalte: continue
                if isinstance(c,dict):
                    v=c.get('wert',c.get('form'))
                    if v is None: v='(offen; A=%s | B=%s)'%(c.get('A',c.get('a')),c.get('B',c.get('b')))
                    if c.get('status')=='strittig': v+=' [strittig]'
                    out.append(v)
                else: out.append(c)
    return out
def tmassg(band): return 'K'
R=[]
def rec(runde,nr,stelle,erw,ist,datei,massg_=True,note=''):
    ist=[ws(x) if isinstance(x,str) else x for x in ist]
    R.append(dict(runde=runde,nr=nr,stelle=stelle,erwartet=erw,ist=ist,datei=datei,massgeblich=massg_,ok=(len(ist)>0 and all(x==erw for x in ist)) if not note.startswith('kein Beschluss') else None,note=note))
# ---- Runde 1: Band-1-Wortschatz (v4 -> woerter.json)
def r1(nr,stelle,lek,pat,erw,feld='latein',band=1):
    rec(1,nr,stelle,erw,wsrc(band,lek,pat,feld),f'band{band}_wortschatz_'+('v4' if band==1 else 'v1')+'.json')
    rec(1,nr,stelle,erw,wbest(band,lek,pat,'buch_latein' if feld=='latein' else 'buch_deutsch'),'bestand/woerter.json',False)
r1('1','B1 L13 S.164 ūnus',13,r'^ūnus, -a, -um','ūnus, -a, -um; Gen. ūnīus, Dat. ūnī')
r1('2','B1 L13 S.164 urbs',13,r'^urbs, urbis','urbs, urbis f; Gen. Pl. urbium')
r1('3','B1 L14 S.165 tam',14,r'^tam \(bei','tam (bei Adj.)')
rec(1,'4','B1 L15 S.166 cōnspicere','(kein Beschluss für Ausgabe C)',wsrc(1,15,r'^cōnspicere'),'band1_wortschatz_v4.json',True,'kein Beschluss: Befund gilt nur für Allgemeine Ausgabe (Form fehlt dort); Ausgabe C offen (Runde 6 Nr.9, 17)')
r1('5','B1 L15 S.166 mōns',15,r'^mōns, montis','mōns, montis m; Gen. Pl. montium')
r1('6','B1 L16 S.168 īgnis',16,r'^īgnis','īgnis, īgnis m')
r1('7','B1 L17 S.169 iubēre',17,r'^iubēre','iubēre, iubeō, iūssī (m. Akk.)')
rec(1,'8','B1 L18 S.170 agere (Deutsch)','tun; handeln, verhandeln; treiben',[ws(w['deutsch']) for l in SRC[1]['lektionen'] if l['nr']==18 for w in l['woerter'] if ws(w['latein']).startswith('agere')],'band1_wortschatz_v4.json')
rec(1,'8','B1 L18 S.170 agere (Deutsch)','tun; handeln, verhandeln; treiben',[ws(w['buch_deutsch']) for w in W.values() if w['band']==1 and w['lektion']==18 and ws(w['buch_latein']).startswith('agere')],'bestand/woerter.json',False)
r1('9','B1 L18 S.170 intereā',18,r'^intereā','intereā')
r1('10','B1 L19 S.171 nūllus',19,r'^nūllus','nūllus, -a, -um; Gen. nūllīus, Dat. nūllī')
r1('11','B1 L21 S.173 ars',21,r'^ars, artis','ars, artis f; Gen. Pl. artium')
r1('12','B1 L23 S.176 īnfēlix',23,r'^īnfēlix','īnfēlix; Gen. īnfēlīcis')
r1('13','B1 L5 S.154 fīlius',5,r'^fīlius','fīlius m')
r1('14','B1 L9 S.159 vestis',9,r'^vestis','vestis, vestis f; Gen. Pl. vestium')
r1('15','B1 L3 S.152 quaesō (Latein)',3,r'^quaesō','quaesō/quaesumus')
r1('15','B1 L3 S.152 quaesō (Deutsch)',3,r'^quaesō','(ich) bitte / wir bitten','deutsch')
r1('16','B1 L7 S.157 intellegere',7,r'^intellegere','intellegere, intéllegō')
r1('16','B1 L16 S.168 intellegere',16,r'^intellegere','intellegere, intéllegō, intellēxī')
rec(1,'17','B3 L51 S.112 inīquus, inīque ferre','inīquus, -a, -um inīque ferre',wsrc(3,51,r'^inīquus'),'band3_wortschatz_v1.json')
rec(1,'17','B3 L51 S.112 inīquus','inīquus, -a, -um',wbest(3,51,r'^inīquus'),'bestand/woerter.json',False)
rec(1,'17','B3 L51 S.112 inīque ferre','inīque ferre',wbest(3,51,r'^inīque ferre'),'bestand/woerter.json',False)
rec(1,'18','B3 L54 S.115 victōriā ēlātus (Deutsch)','stolz auf den Sieg/hochmütig wegen des Siegs',[re.sub(r'^.*\n?','',ws(''))] if False else [ws(w['deutsch']).split('beerdigen ',1)[-1] for l in SRC[3]['lektionen'] if l['nr']==54 for w in l['woerter'] if ws(w['latein']).startswith('efferre')],'band3_wortschatz_v1.json')
rec(1,'18','B3 L54 S.115 victōriā ēlātus (Deutsch)','stolz auf den Sieg/hochmütig wegen des Siegs',wblock(3,54,r'^victōriā ēlātus'),'bestand/woerter.json (buch_deutsch_block)',False)
r1('19','B3 L57 S.119 continēre (Deutsch)',57,r'^continēre','zusammenhalten; festhalten, im Zaum halten; enthalten','deutsch',band=3)
# ---- Runde 2
def cell_ist(band,seite,titelpat,zeilenpat,spaltenpat):
    out=[]
    d=K[band] if tmassg(band)=='K' else A[band]
    for t in d['tabellen']:
        if t['seite']!=seite or not re.search(titelpat,t['titel']): continue
        for z in t['zeilen']:
            if not re.search(zeilenpat,z['bezeichnung']): continue
            for c in z['formen']:
                if isinstance(c,dict) and re.search(spaltenpat,c.get('spalte','')):
                    v=c.get('wert'); 
                    if c['status']=='strittig': v+=' [strittig]'
                    out.append(v)
    return out
for nr,zl,erw in ((r'1a',r'Präs\. / Perf\. 2\. Sg\.','īstī'),(r'1b',r'Präs\. / Perf\. 2\. Pl\.','īstis'),(r'1c',r'Inf\. Präs\.','īsse')):
    rec(2,nr,f'B1 S.249 īre, {zl.replace(chr(92),"")}',erw,cell_ist(1,249,r'īre',zl,r'Perfektstamm'),KF[1])
rec(2,'2','B1 S.251 Nr.28 intellegere (Präsens)','intéllegō',[r['praesens'] for r in sfrows('K',1,251,r'^intellegere')],KF[1])
rec(2,'3','B1 S.251 Nr.28 neglegere (Präsens)','néglegō',[r['praesens'] for r in sfrows('K',1,251,r'^neglegere')],KF[1])
rec(2,'4','B1 S.251 Nr.30 fingere (Perfekt)','fīnxī',[r['perfekt'] for r in sfrows('K',1,251,r'^fingere')],KF[1])
rec(2,'5','B1 S.252 Nr.40 tangere (Perfekt)','tétigī',[r['perfekt'] for r in sfrows('K',1,252,r'^tangere')],KF[1])
rec(2,'6','B1 S.252 Zwischenüberschrift (Kons. Konjugation (ĭ))','Kons. Konjugation (ĭ)',sorted({re.search(r'Kons\. Konjugation \(.\)',r['gruppe']).group() for r in K[1]['stammformen'] if r['seite']==252 and 'Konjugation (' in r['gruppe']}),KF[1])
sp=sorted({c['spalte'] for t in K[1]['tabellen'] if t['seite']==247 for z in t['zeilen'] for c in z['formen'] if 'spalte' in c and 'kons. Konj. (' in c['spalte']})
rec(2,'6','B1 S.247 Spaltenüberschrift (kons. Konj. (ĭ))','kons. Konj. (ĭ)',sp,KF[1])
t247=[t for t in K[1]['tabellen'] if t['seite']==247][0]
def c247(zpat,spat):
    return [c['wert'] for z in t247['zeilen'] if re.search(zpat,z['bezeichnung']) for c in z['formen'] if re.search(spat,c.get('spalte',''))]
ist7=[]
ist7+=c247(r'Präs\. / Perf\. 3\. Sg\.',r'^a-Konj\.')+c247(r'Präs\. / Perf\. 3\. Pl\.',r'^a-Konj\.')+c247(r'Präs\. / Perf\. 3\. Sg\.',r'^e-Konj\.')+c247(r'Präs\. / Perf\. 3\. Pl\.',r'^e-Konj\.')+c247(r'Präs\. / Perf\. 3\. Sg\.',r'^i-Konj\.')
ist7+=c247(r'Präs\. / Perf\. 2\. Sg\.',r'^a-Konj\.')+c247(r'Präs\. / Perf\. 1\. Pl\.',r'^a-Konj\.')+c247(r'Präs\. / Perf\. 2\. Pl\.',r'^a-Konj\.')+c247(r'Präs\. / Perf\. 2\. Sg\.',r'^e-Konj\.')+c247(r'Präs\. / Perf\. 2\. Sg\.',r'^i-Konj\.')
rec(2,'7','B1 S.247 Präsens-Formen (voca-t, voca-nt, mone-t, mone-nt, audi-t | vocā-s, vocā-mus, vocā-tis, monē-s, audī-s)','voca-t, voca-nt, mone-t, mone-nt, audi-t, vocā-s, vocā-mus, vocā-tis, monē-s, audī-s',[', '.join(ist7)],KF[1])
rec(2,'7','B1 S.247 3. Pl. i-Konj.','audi-u-nt',c247(r'Präs\. / Perf\. 3\. Pl\.',r'^i-Konj\.'),KF[1])
rec(2,'8','B3 L59 S.122 prīnceps','prīnceps, prīncipis m',wsrc(3,59,r'^prīnceps'),'band3_wortschatz_v1.json')
rec(2,'9','B3 L59 S.122 proficīscī (Latein)','proficīscī, proficīscor, profectus sum',wsrc(3,59,r'^proficīscī'),'band3_wortschatz_v1.json')
rec(2,'9','B3 L59 S.122 proficīscī (Deutsch)','aufbrechen; marschieren; reisen',wsrc(3,59,r'^proficīscī','deutsch'),'band3_wortschatz_v1.json')
rec(2,'10','B3 L60 S.123 cōnfīdere','cōnfīdere, cōnfīdō, cōnfīsus sum (m. Dat.)',[x.split(' Deō')[0] for x in wsrc(3,60,r'^cōnfīdere')],'band3_wortschatz_v1.json')
rec(2,'10','B3 L60 S.123 Deō cōnfīsus','Deō cōnfīsus',[x for x in ['Deō cōnfīsus' if 'Deō cōnfīsus' in x else '?' for x in wsrc(3,60,r'^cōnfīdere')]],'band3_wortschatz_v1.json')
rec(2,'11','B3 L67 S.131 īnscrībere','īnscrībere, īnscrībō, īnscrīpsī, īnscrīptum',wsrc(3,67,r'^īnscrībere'),'band3_wortschatz_v1.json')
rec(2,'12','B3 L68 S.132 īnferior','īnferior, īnferius',wsrc(3,68,r'^īnferior'),'band3_wortschatz_v1.json')
# ---- Runde 3
rec(3,'1','B2 S.263 Nr.50 fingere (Perfekt)','fīnxī',[r['perfekt'] for r in sfrows(massg(2),2,263,r'^fingere')],'maßgeblich Band 2')
rec(3,'1','B2 S.263 Nr.49 exstinguere (Perfekt)','exstīnxī',[r['perfekt'] for r in sfrows(massg(2),2,263,r'^exstinguere')],'maßgeblich Band 2')
rec(3,'2','B2 S.266 Nr.95 visere','vīsere, vīsō, vīsī, –',sf(2,266,r'^visere|^vīsere',felder=('infinitiv','praesens','perfekt','ppp')),'maßgeblich Band 2')
rec(3,'3','B2 L28 S.156 parĕre','parĕre, pariō, peperī',wsrc(2,28,r'^par[eĕ]re'),'band2_wortschatz_v1.json')
rec(3,'4','B3 S.200 īgnōscere','īgnōscere, īgnōscō, īgnōvī, –',sf(3,200,r'^ignoscere'),'maßgeblich Band 3')
rec(3,'5','B3 S.204 Nr.113 praecipere','praecipere, praecipiō, praecēpi, praeceptum',sf(3,204,r'^praecipere'),'maßgeblich Band 3')
rec(3,'6','B3 S.206 Nr.164 ōdisse','ōdisse, –, odī',sf(3,206,r'^odisse',felder=('infinitiv','praesens','perfekt')),'maßgeblich Band 3')
rec(3,'7','B3 S.198 docēre (Nr.12)','12 docēre, doceō, docuī, doctum',[ (r.get('nr') or '')+' '+', '.join(r[f] for f in ('infinitiv','praesens','perfekt','ppp')) for r in sfrows(massg(3),3,198,r'^docere')],'maßgeblich Band 3')
rec(3,'8','B3 S.206 Nr.150 cōnfīdere','cōnfīdere (m. Abl.), cōnfīdō, cōnfīsus sum',sf(3,206,r'^confidere',felder=('infinitiv','praesens','perfekt')),'maßgeblich Band 3')
rec(3,'Zusatz','B2 S.266 Nr.99 parere (ohne Zeichen auf e)','parere, pariō, peperī, partum',sf(2,266,r'^parere'),'maßgeblich Band 2')
rec(3,'Zusatz','B3 S.204 Nr.111 parere (ohne Zeichen auf e)','parere, pariō, peperī, partum',sf(3,204,r'^parere'),'maßgeblich Band 3')
# ---- Runde 4 (Band 3 Tabellen)
rec(4,'a','B3 S.177 ācer, Dat. Sg. (m, f, n und dīves)','ācr-ī, ācr-ī, ācr-ī',[', '.join(tab_cells(3,tmassg(3),177,r'kons\. Dekl\. \(Fortsetzung\)|Positiv',r'^Dat\. Sg\.',spalte=(0,1,2)))],'maßgeblich Band 3')
def dum_ist():
    out=[]
    for t in K[3]['tabellen']:
        if t['seite']==185 and re.search(r'8\.1 Subjunktionen mit Indikativ',t['titel']):
            for z in t['zeilen']:
                c0=z['formen'][0]; v0=c0.get('form',c0.get('wert')) if isinstance(c0,dict) else c0
                if v0=='dum (m. Ind. Präs.)':
                    c=z['formen'][1]
                    if isinstance(c,dict):
                        v=c.get('form',c.get('wert'))
                        out.append(v if v is not None else '(offen; A=%s | B=%s)'%(c.get('A'),c.get('B')))
                    else: out.append(c)
    return out
rec(4,'b','B3 S.185 dum (m. Ind. Präs.), Bedeutung','während (Übs. gleichzeitig zur übergeordneten Handlung)',dum_ist(),'maßgeblich Band 3')
rec(4,'c','B3 S.197 fierī, Präs. 1. Sg.|2. Sg.|3. Sg.','fī-ō, fī-s, fi-t',[', '.join(tab_cells(3,tmassg(3),197,r'fierī',r'^Präs\. \| Perf\. – [123]\. Sg\.',spalte=(0,)))],'maßgeblich Band 3')
rec(4,'d','B3 S.197 Überschrift fierī','11.3.5 fierī – „gemacht werden, werden; enstehen, geschehen“',[t['titel'] for t in (K[3] if tmassg(3)=='K' else A[3])['tabellen'] if t['seite']==197],'maßgeblich Band 3')
json.dump(R,open(f'/home/claude/skripte/feinarbeit5/pruefung_{PH}.json','w'),ensure_ascii=False,indent=1)
for r in R: print(('OK   ' if r['ok'] else ('--   ' if r['ok'] is None else 'FEHLT')),r['runde'],r['nr'],r['stelle'][:50],'|',r['ist'] if not r['ok'] else '')
print(sum(1 for r in R if r['ok']),sum(1 for r in R if r['ok'] is False),len(R))
