# Abweichungen der Rohabschriften (A/B, v3) von den Entscheidungen der Runden 1-3 (Wortschatz); nur Information, nichts wird geändert
import json,re
B='/home/claude/latein'
def J(p): return json.load(open(B+'/'+p,encoding='utf-8'))
def ws(s): return re.sub(r'\s+',' ',s or '').strip()
FILES={1:[('B','band1/pruefung/band1_wortschatz_L01-12_B.json'),('B','band1/pruefung/band1_wortschatz_L13-24_B.json'),('v3','band1/wortschatz/band1_wortschatz_v3.json')],
 2:[('A','band2/wortschatz/band2_wortschatz_L26-37_A.json'),('B','band2/wortschatz/band2_wortschatz_L26-37_B.json'),('A','band2/wortschatz/band2_wortschatz_L38-50_A.json'),('B','band2/wortschatz/band2_wortschatz_L38-50_B.json')],
 3:[('A','band3/wortschatz/band3_wortschatz_L51-58_A.json'),('B','band3/wortschatz/band3_wortschatz_L51-58_B.json'),('A','band3/wortschatz/band3_wortschatz_L59-68_A.json'),('B','band3/wortschatz/band3_wortschatz_L59-68_B.json')]}
SPEC=[ # runde,nr,band,lek,pattern,feld,erwartet
(1,'1',1,13,r'^ūnus, -a, -um','latein','ūnus, -a, -um; Gen. ūnīus, Dat. ūnī'),(1,'2',1,13,r'^urbs, urbis','latein','urbs, urbis f; Gen. Pl. urbium'),(1,'3',1,14,r'^tam \(','latein','tam (bei Adj.)'),
(1,'5',1,15,r'^mōns, montis','latein','mōns, montis m; Gen. Pl. montium'),(1,'6',1,16,r'^[iī]gnis','latein','īgnis, īgnis m'),(1,'7',1,17,r'^iubēre','latein','iubēre, iubeō, iūssī (m. Akk.)'),
(1,'8',1,18,r'^agere','deutsch','tun; handeln, verhandeln; treiben'),(1,'9',1,18,r'^inter','latein','intereā'),(1,'10',1,19,r'^nūllus, -a','latein','nūllus, -a, -um; Gen. nūllīus, Dat. nūllī'),
(1,'11',1,21,r'^ars, artis','latein','ars, artis f; Gen. Pl. artium'),(1,'12',1,23,r'^[iī]nfēlix','latein','īnfēlix; Gen. īnfēlīcis'),(1,'13',1,5,r'^f[iī]lius','latein','fīlius m'),
(1,'14',1,9,r'^vestis','latein','vestis, vestis f; Gen. Pl. vestium'),(1,'15',1,3,r'^quaes','latein','quaesō/quaesumus'),(1,'15',1,3,r'^quaes','deutsch','(ich) bitte / wir bitten'),
(1,'16',1,7,r'^intellegere','latein','intellegere, intéllegō'),(1,'16',1,16,r'^intellegere','latein','intellegere, intéllegō, intellēxī'),
(1,'17',3,51,r'^inīquus','latein','inīquus, -a, -um inīque ferre'),(1,'18',3,54,r'^efferre','deutsch','hinaustragen, hinausbringen; beerdigen stolz auf den Sieg/hochmütig wegen des Siegs'),
(1,'19',3,57,r'^continēre','deutsch','zusammenhalten; festhalten, im Zaum halten; enthalten'),
(2,'8',3,59,r'^pr[iī]nceps','latein','prīnceps, prīncipis m'),(2,'9',3,59,r'^proficīscī','latein','proficīscī, proficīscor, profectus sum'),(2,'9',3,59,r'^proficīscī','deutsch','aufbrechen; marschieren; reisen'),
(2,'10',3,60,r'^cōnfīdere','latein','cōnfīdere, cōnfīdō, cōnfīsus sum (m. Dat.) Deō cōnfīsus'),(2,'11',3,67,r'^īnscrībere','latein','īnscrībere, īnscrībō, īnscrīpsī, īnscrīptum'),(2,'12',3,68,r'^īnferior','latein','īnferior, īnferius'),
(3,'3',2,28,r'^par[eĕě]re','latein','parĕre, pariō, peperī')]
out=[]
for runde,nr,band,lek,pat,feld,erw in SPEC:
    for tag,f in FILES[band]:
        d=J(f)
        for l in d['lektionen']:
            if l.get('nr',l.get('lektion'))!=lek: continue
            for w in (l.get('woerter') or l.get('wortschatz')):
                if re.search(pat,ws(w['latein'])):
                    ist=ws(w[feld]).replace('\\n',' ')
                    # Wendungen B3 durch " // " getrennt? (nur in Prüfdateien) -> normieren
                    if ist!=erw: out.append(dict(runde=runde,nr=nr,datei=f,abschrift=tag,feld=feld,ist=ist,erwartet=erw))
json.dump(out,open('/home/claude/skripte/feinarbeit5/abschriften_abweichungen.json','w'),ensure_ascii=False,indent=1)
for o in out: print(o['runde'],o['nr'],o['datei'].split('/')[-1],o['feld'],'|',o['ist'][:90],'| erw:',o['erwartet'][:60])
print(len(out))
