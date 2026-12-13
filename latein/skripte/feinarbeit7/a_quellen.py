# Feinarbeit 7, Teil A, Schritt 1: Grammatik-Quelldateien nach Runde 7 (streitfaelle_runde7.md) ändern. python3 -I
import json,os,shutil,re
B='/home/claude/latein'
def J(p): return json.load(open(p,encoding='utf-8'))
def dump(o,p): open(p,'w',encoding='utf-8').write(json.dumps(o,ensure_ascii=False,indent=1))
LOG=[]
R7='streitfaelle_runde7.md'
def log(datei,kennung,pfad,alt,neu,beleg): LOG.append(dict(datei=datei,kennung=kennung,feld=pfad,alt=alt,neu=neu,beleg=beleg))
def sicher(p):
    q=p+'.vor_feinarbeit7'
    assert not os.path.exists(q),q
    shutil.copyfile(p,q)
def leaves(o,path=''):
    if isinstance(o,dict):
        for k,v in o.items(): yield from leaves(v,f'{path}.{k}' if path else k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from leaves(v,f'{path}[{i}]')
    else: yield path,o
def setpath(o,path,val):
    toks=re.findall(r'([^.\[\]]+)|\[(\d+)\]',path); cur=o
    for k,(a,b) in enumerate(toks):
        key=a if a else int(b)
        if k==len(toks)-1: cur[key]=val
        else: cur=cur[key]
def getpath(o,path):
    cur=o
    for a,b in re.findall(r'([^.\[\]]+)|\[(\d+)\]',path): cur=cur[a if a else int(b)]
    return cur
def kenn_id(band,e):
    s=re.sub(r'\s*\(.*?\)','',e['schritt']).strip(); k=re.sub(r'\s+','',s).replace('/','-')
    return f"G-B{band}-L{e['lektion']:02d}-{k}"
# (Band, Lektion, Schritt, [(alt, neu, erwartete Anzahl, Feld-Präfixe)], Beleg)
EDITS=[
 (1,12,'G2 F',[('filius Cicerōnis','fīlius Cicerōnis',3,None)],'EA-034, S.207: "fīlius Cicerōnis" ×2 Anläufe, sicher'),
 (1,15,'G2 F',[('vidēō → vīdī','videō → vīdī',1,['buchbeispiele_kurz'])],'EA-024/W4, S.212: "vide-ō → vīd-ī", e ohne Makron, sicher'),
 (1,17,'G2 S',[('Prōmētheō magnus animus est.','Prōmētheō māgnus animus est.',1,['buchbeispiele_kurz'])],'EA-023, S.217: "Prōmētheō māgnus animus est.", sicher'),
 (1,19,'G2 F',[('ūnius','ūnīus',3,['formen'])],'EA-013, S.222: ūnīus ×3 (Gen. m/f/n), sicher'),
 (3,54,'G3 S',[('Ovidius ignōrat,','Ovidius īgnōrat,',1,None),('Ovidius ignōrāvit,','Ovidius īgnōrāvit,',1,None)],'EA-036, S.144: īgnōrat, īgnōrāvit (Vokal vor gn lang), sicher'),
 (3,60,'G1 F',[('cōnfidere, cōnfidō','cōnfīdere, cōnfīdō',1,['formen']),('cōnfidere und revertī','cōnfīdere und revertī',1,['kann']),('reverti =','revertī =',1,['regel'])],'EA-041/W2/W3, S.155: cōnfīdere, cōnfīdō; revertī, sicher'),
 (3,60,'G2 F',[('nē supplicīō afficiantur','nē suppliciō afficiantur',1,None)],'EA-046, S.156: suppliciō (i kurz, ō lang), sicher'),
 (3,66,'G2 S',[('Dignus est, quī','Dīgnus est, quī',2,None),('Senecae dignī sunt','Senecae dīgnī sunt',1,['unsicher'])],'EA-054/W1, S.168: Dīgnus est, quī; Dīgnī sunt (Kasten), sicher'),
]
def apply(fn,band,datei_label,edits,seite_aenderungen=True,nur_edits=False):
    d=J(fn); n=0
    for (b,lek,sch,reps,beleg) in edits:
        if b!=band: continue
        es=[e for e in d['eintraege'] if e['lektion']==lek and e['schritt']==sch]; assert len(es)==1,(lek,sch)
        e=es[0]; kid=kenn_id(band,e)
        for alt,neu,cnt,scopes in reps:
            found=0
            for p,v in list(leaves(e)):
                if isinstance(v,str) and alt in v and (scopes is None or any(p.startswith(s) for s in scopes)):
                    nv=v.replace(alt,neu); setpath(e,p,nv); found+=v.count(alt)
                    log(datei_label,f'{kid} (L{lek} {sch})',p,alt if len(v)>80 or True else v,neu,beleg+(' | ganzes Feld vorher: '+v if len(v)<=80 else ''))
            assert found==cnt,(lek,sch,alt,found,cnt); n+=found
    return d,n
if __name__=='__main__':
    files={1:['band1/grammatik/band1_grammatik_L01-12_neu.json','band1/grammatik/band1_grammatik_L13-24_neu.json'],3:['band3/grammatik/band3_grammatik_L51-59_A.json','band3/grammatik/band3_grammatik_L60-68_A.json']}
    total=0
    for band,fl in files.items():
        for f in fl:
            p=f'{B}/{f}'; d0=J(p); lekset={e['lektion'] for e in d0['eintraege']}
            my=[x for x in EDITS if x[0]==band and x[1] in lekset]
            extra=(band==3 and f.endswith('L51-59_A.json'))
            if not my and not extra: continue
            sicher(p); d,n=apply(p,band,f,my); total+=n
            if extra:
                e=[x for x in d['eintraege'] if x['lektion']==53 and x['schritt']=='G S/F']; assert len(e)==1; e=e[0]; kid=kenn_id(3,e)
                assert e['seite']==140
                e['seite']=141; log(f,f'{kid} (L53 G S/F)','seite',140,141,'EA-057, S.141 (S.140 ist Lektion 52, Ablativ des Vergleichs); PFA-Abschnitt steht auf S.141, sicher'); total+=1
                alt=e['unsicher']
                e['unsicher']=alt+' Runde 7 (Druckbild S.141, zwei Anläufe): Kennungen im Druck "G S" (Partizip Futur Aktiv) und "G F" (Bildung des PFA), ohne Ziffer; hier weiter ein Eintrag "G S/F" (Kennung G-B3-L53-GS-F unverändert). Seite war 140, richtig 141.'
                log(f,f'{kid} (L53 G S/F)','unsicher (Bemerkung)',alt,e['unsicher'],'EA-057: Abweichung der gedruckten Kennung festgehalten, Kennung selbst nicht geändert'); total+=1
                s=[x for x in d['eintraege'] if x['lektion']==51 and x['schritt']=='G1 F']; assert len(s)==1; s=s[0]; kid=kenn_id(3,s)
                assert s['seite']==136 and 'seite_bis' not in s
                s['seite_bis']=137; log(f,f'{kid} (L51 G1 F, Superlativtabelle)','seite_bis (neues Feld)',None,137,'Opt. Zeile Runde 7: Tabelle läuft über S.136 (Sg. Nom–Dat) auf S.137; seite bleibt 136 (Zahl, Schema), Zusatzfeld seite_bis'); total+=1
            if band==1 and f.endswith('L13-24_neu.json'):
                e=[x for x in d['eintraege'] if x['lektion']==17 and x['schritt']=='G2 S'][0]; alt=e['unsicher']
                e['unsicher']=alt+' Runde 7 (S.217, Druckbild, zwei Anläufe): māgnus bestätigt, Längenzeichen sicher.'
                log(f,'G-B1-L17-G2S (L17 G2 S)','unsicher (Bemerkung)',alt,e['unsicher'],'EA-023: Vermerk "nicht sicher" überholt'); total+=1
            dump(d,p)
    # fuer_gpt: band3 = Kopie der Quellen (waren byte-gleich), band1 = eingefrorener Altstand: dieselben Runde-7-Ersetzungen
    for f in ('band3_grammatik_L51-59_A.json','band3_grammatik_L60-68_A.json'):
        a=f'{B}/fuer_gpt/{f}'; src=f'{B}/band3/grammatik/{f}'
        sicher(a); shutil.copyfile(src,a)
    for f in ('band1_grammatik_L01-12_neu.json','band1_grammatik_L13-24_neu.json'):
        p=f'{B}/fuer_gpt/{f}'; d0=J(p); lekset={e['lektion'] for e in d0['eintraege']}
        my=[x for x in EDITS if x[0]==1 and x[1] in lekset]
        sicher(p); n0=len(LOG); d,n=apply(p,1,'fuer_gpt/'+f,my); dump(d,p)
    json.dump(LOG,open('/home/claude/skripte/feinarbeit7/a_quellen_log.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(total,'Änderungen in Quelldateien;',len(LOG),'Logzeilen inkl. fuer_gpt-Kopien')
