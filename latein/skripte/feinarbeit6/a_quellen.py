# Feinarbeit 6, Schritt A/B: Quelldateien ändern (Sicherungen .vor_feinarbeit6 liegen bereits daneben). python3 -I
import json,os,copy
B='/home/claude/latein'
def J(p): return json.load(open(p,encoding='utf-8'))
def dump(o,p): open(p,'w',encoding='utf-8').write(json.dumps(o,ensure_ascii=False,indent=1))
LOG=[]
def log(datei,stelle,feld,alt,neu,beleg): LOG.append(dict(datei=datei,stelle=stelle,feld=feld,alt=alt,neu=neu,beleg=beleg))
R6='Runde 6 Band 3 (band3/pruefung/streitfaelle_runde6_band3.md)'
# ---------- Wortschatz Band 3 (Quelle von woerter.json)
fn=B+'/band3/wortschatz/band3_wortschatz_v1.json'; d=J(fn); F='band3/wortschatz/band3_wortschatz_v1.json'
def find(lek,pos):
    l=[x for x in d['lektionen'] if x['nr']==lek][0]; w=[x for x in l['woerter'] if x['pos']==pos]; assert len(w)==1; return w[0]
def setf(lek,pos,feld,alt,neu,wid,beleg):
    w=find(lek,pos); assert w[feld]==alt,(lek,pos,w[feld]); w[feld]=neu
    log(F,f'{wid} ({lek}.{pos})',feld,alt,neu,beleg)
    d['korrekturen'].append(dict(lektion=lek,pos=pos,feld=feld,alt=alt,neu=neu,beleg=beleg))
setf(55,10,'latein','fidūcia, -ae f','fīdūcia, -ae f','W-B3-L55-13',R6+', Zeile T1-1 (S.117, sicher)')
setf(59,17,'latein','ignōminia, -ae f','īgnōminia, -ae f','W-B3-L59-18',R6+', Zeile T2-2 (S.122, sicher)')
setf(68,19,'latein','cōnsentīre, cōnsentiō, cōnsēnsī, cōnsēnsum','cōnsentīre, cōnsēntiō, cōnsēnsī, cōnsēnsum','W-B3-L68-19',R6+', Zeile T1-3 (S.132, sicher); nur Präsensform')
# B: Zuordnung der deutschen Zeilen zu den eingerückten Wendungen (Buchtext latein/deutsch bleibt unverändert)
ZU=[ (52,12,'W-B3-L52-18/-19',['das Kleid steht mir','Für einen Senator schickt es sich, die Toga zu tragen.'],[False,False],['T4-1','T4-2']),
     (54,12,'W-B3-L54-13',['stolz auf den Sieg/hochmütig wegen des Siegs'],[False],['T4-3']),
     (57,21,'W-B3-L57-26',['die untergehende Sonne, der Sonnenuntergang; der Westen'],[False],['T4-4']),
     (58,11,'W-B3-L58-15/-16',['ich halte mich in Italien auf/befinde mich in Italien','ich beschäftige mich mit den Künsten'],[False,False],['T4-5','T4-6']),
     (58,21,'W-B3-L58-27/-28',['Ich verwende Mühe auf die Götterverehrung.','Ich verbringe Zeit bei der Götterverehrung.'],[False,False],['T4-7','T4-8']),
     (66,18,'W-B3-L66-21/-22',['der/die/das ja',''],[False,True],['T4-9','T4-10'])]
for lek,pos,wid,zu,fort,tn in ZU:
    w=find(lek,pos); assert 'deutsch_zuordnung' not in w
    w['deutsch_zuordnung']=zu; w['deutsch_zuordnung_fortsetzung']=fort; w['deutsch_zuordnung_beleg']=[f'Runde 6 Band 3, Zeile {t}' for t in tn]
    log(F,f'{wid} ({lek}.{pos})','deutsch_zuordnung (neues Feld)',None,zu,R6+', Zeilen '+', '.join(tn))
    d['korrekturen'].append(dict(lektion=lek,pos=pos,feld='deutsch_zuordnung',alt=None,neu=zu,beleg=R6+', Zeilen '+', '.join(tn)))
d['stand']=d['stand']+' | 11.12.2026 Feinarbeit 6: 3 Längenzeichen am Druckbild (Runde 6) und Zuordnung deutscher Zeilen zu Wendungen (Feld deutsch_zuordnung)'
dump(d,fn)
# ---------- Grammatik Band 3 L60-68
fn=B+'/band3/grammatik/band3_grammatik_L60-68_A.json'; g=J(fn); F='band3/grammatik/band3_grammatik_L60-68_A.json'
e=[x for x in g['eintraege'] if x['lektion']==60 and x['schritt'].startswith('G2 F')]; assert len(e)==1; e=e[0]
b0=e['buchbeispiele_kurz'][0]; alt=b0['lat']; assert alt=='Chrīstiānī Deum incrēdibilī quōdam religiōne colunt.'
b0['lat']='Chrīstiānī Deum incrēdibilī quādam religiōne colunt.'
log(F,'L60 G2 F (Z/G-B3-L60-G2F), buchbeispiele_kurz[0].lat','lat',alt,b0['lat'],R6+', Zeile T1-10 (S.156, sicher)')
e=[x for x in g['eintraege'] if x['lektion']==64 and x['schritt'].startswith('G1 F')]; assert len(e)==1; e=e[0]
hit=[]
for fi,f in enumerate(e['formen']):
    for zi,z in enumerate(f['zeilen']):
        for ci,c in enumerate(z):
            if c=='fī-t': hit.append((fi,zi,ci))
assert len(hit)==1,hit
fi,zi,ci=hit[0]; assert e['formen'][fi]['titel']=='Indikativ Präsens' and e['formen'][fi]['zeilen'][zi][0]=='3. P.'
e['formen'][fi]['zeilen'][zi][ci]='fi-t'
log(F,f'L64 G1 F (G-B3-L64-G1F), formen[{fi}] "Indikativ Präsens", Zeile 3. P., Sg.','formen-Zelle','fī-t','fi-t',R6+', Zeile T1-11 (S.163, sicher); deckt sich mit Anhang S.197 (Runde 4 c)')
dump(g,fn)
json.dump(LOG,open('/home/claude/skripte/feinarbeit6/a_quellen_log.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(LOG),'Änderungen an Quelldateien')
