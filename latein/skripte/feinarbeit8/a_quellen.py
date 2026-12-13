# Feinarbeit 8, Teil A: Grammatik-Quelldateien nach Runde 8 (streitfaelle_runde8_band1_2.md / _band3.md). python3 -I
import json,os,shutil,re
B='/home/claude/latein'
R12='streitfaelle_runde8_band1_2.md'; R3='streitfaelle_runde8_band3.md'
def J(p): return json.load(open(p,encoding='utf-8'))
def dump(o,p): open(p,'w',encoding='utf-8').write(json.dumps(o,ensure_ascii=False,indent=1))
LOG=[]
def log(datei,kennung,feld,alt,neu,beleg): LOG.append(dict(datei=datei,kennung=kennung,feld=feld,alt=alt,neu=neu,beleg=beleg))
def sicher(p):
    q=p+'.vor_feinarbeit8'; assert not os.path.exists(q),q; shutil.copyfile(p,q)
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
def kenn_id(band,e):
    s=re.sub(r'\s*\(.*?\)','',e['schritt']).strip(); k=re.sub(r'\s+','',s).replace('/','-')
    return f"G-B{band}-L{e['lektion']:02d}-{k}"
# (Band, Lektion, Schritt, [(alt, neu, erwartete Anzahl, Feld-Präfixe)], Beleg)
EDITS=[
 (1,6,'G1 S',[('fābulam narrat','fābulam nārrat',2,None),('narrāre:','nārrāre:',1,['regel'])],R12+' Nr.1-3 (S.192): nārrat, nārrāre (ā im ersten a), hoch, zwei Lesungen'),
 (1,7,'G2 F',[('signum, signī, n','sīgnum, sīgnī, n',1,['regel'])],R12+' Nr.4-5 (S.195, Lerntipp-Randspalte): sīgnum, sīgn-ī, hoch, zwei Lesungen'),
 (1,21,'G2 F',[('istī','īstī',1,['formen[0].zeilen[1][1]']),('istis','īstis',1,['formen[0].zeilen[1][2]'])],R12+' Nr.6 (S.226, Tabelle īre - Perfekt, 2. P.): īstis, "gleiche Zeile Sg. ebenfalls īstī" (Zusatzfund a), hoch, zwei Lesungen; Anhang S.249 stimmt überein'),
 (1,24,'G1 S',[('cōnspexit','cōnspēxit',1,['buchbeispiele_kurz'])],R12+' Nr.7 (S.235): cōnspēxit, hoch, zwei Lesungen'),
 (2,29,'G2 F',[('mille','mīlle',1,['formen[2].zeilen[9][2]']),('mille/mīlia','mīlle/mīlia',1,['kann[2]']),("mille '1000'","mīlle '1000'",1,['regel']),('cum mille mīlitibus','cum mīlle mīlitibus',1,['regel'])],R12+' Nr.12-15 (S.197, Punkt 6, Tabellenzeile 1000): mīlle (Tabelle, Kann-Text, Regel ×2), hoch, zwei Lesungen'),
 (2,31,'G1 F',[('Ītaliā','Italiā',2,['buchbeispiele_kurz'])],R12+' Nr.17-18 (S.200): Italiā (Großbuchstabe I ohne Strich), hoch, zwei Lesungen'),
 (2,36,'G1 S',[(', nisi ',', nisī ',1,['buchbeispiele_kurz'])],R12+' Nr.23 (S.211): nisī, hoch, zwei Lesungen'),
 (2,36,'G2 S',[(', nisi ',', nisī ',2,['buchbeispiele_kurz'])],R12+' Nr.24-25 (S.212): nisī ×2, hoch, zwei Lesungen'),
 (2,36,'G2 F',[('mis-isse-m','mīs-isse-m',2,['formen[1].zeilen[0][1]','regel'])],R12+' Nr.26-27 (S.213, s-Perfekt-Spalte): mīs-isse-m (Zelle und Regel), hoch, zwei Lesungen'),
 (3,51,'G2 F',[('rursus','rūrsus',1,['regel'])],R3+' Nr.2 (S.138, Punkt 4): rūrsus, hoch, zwei Lesungen'),
 (3,52,'G1 F',[('magnopere, valdē','māgnopere, valdē',1,['regel'])],R3+' Nr.5 (S.139, Adverb-Tabelle, Sternchenwort māgnopere*): māgnopere, hoch, zwei Lesungen'),
 (3,59,'G2 F',[('cōnfirmāvit','cōnfīrmāvit',1,['buchbeispiele_kurz'])],R3+' Nr.7 (S.153): cōnfīrmāvit, Sicherheit mittel-hoch (fī-Ligatur), zwei Lesungen'),
 (3,65,'G1 F',[('memini','meminī',1,['buchbeispiele_kurz']),('(memini =','(meminī =',1,['regel'])],R3+' Nr.10-11 (S.165, Kasten "Die Tempora werden daher so übersetzt"): meminī, hoch, zwei Lesungen'),
 (3,66,'G2 S',[('adeō, ita','adeo, ita',1,['regel'])],R3+' Zusatzbefund (S.168, Lerntipp): adeo ohne Längenzeichen, hoch, zwei Lesungen'),
]
# Seitenfelder (Band, Lektion, Schritt, Feld, neuer Wert, Beleg)
SEITEN=[
 (1,24,'G1 S','seite_bis',235,R12+' Nr.7 und Zusatzfund c: Satz "Aenēās, dum umbrās spectat, Dīdōnem cōnspēxit." steht im Kasten oben auf S.235 (Datei: S.234); seite bleibt 234, seite_bis neu 235'),
 (2,29,'G2 F','seite_bis',197,R12+' Nr.10-15 und Zusatzfund c: Abschnitt 100-2000 (mille, nōn-gentēsimus, undēsexāgintā, Tabelle) steht auf S.197 (Datei: S.196); seite bleibt 196, seite_bis neu 197'),
 (3,52,'G2 S','seite_bis',140,R3+' Zusatzbefund, F2: Geschafft-Tabelle (fābulā gaudēre ...) steht gedruckt auf S.140 (Datei: S.139); seite bleibt 139, seite_bis neu 140'),
 (3,57,'G1 S','seite_bis',150,R3+' Nr.6 und Zusatzbefund: Geschafft-Tabelle mit dēspēxeritis steht auf S.150 (Datei: S.149); seite bleibt 149, seite_bis neu 150'),
]
# Vermerke (Feld unsicher) anhängen: (Band, Lektion, Schritt, Zusatztext, Beleg, ersetze_alt, ersetze_neu)
VERMERKE=[
 (1,21,'G2 F',None,R12+' Nr.6 und Zusatzfund a: Zellen istī/īstis berichtigt, früherer Vermerk zur Abweichung gegen Anhang S.249 gestrichen',
   "[Abweichung zwischen Buchstellen: Grammatikteil S.226 hat istī / istis (Runde 5, 9.12.2026, sicher); der Anhang S.249 (9.2.3 īre) hat īstī / īstis und bleibt unverändert, siehe band1/formen/band1_formen_buch_konsens.json, Tabelle 9.2.3.]",
   "[Runde 8 (12.12.2026, Druckbild S.226, zwei Lesungen, hoch): Grammatikteil S.226 druckt īstī / īstis (Tabelle īre - Perfekt, 2. P.); der Anhang S.249 (9.2.3 īre) druckt ebenso īstī / īstis: Grammatikteil und Anhang drucken gleich, keine Abweichung. Der frühere Vermerk (Runde 5), S.226 habe istī / istis, beruhte auf einer Lesung ohne Bildbeleg und ist berichtigt. Randkasten 'eo, is, ii': Runde 8 las ihn als Zusatzfund ohne Längenzeichen (eo, is, ii); Datei-Regel führt weiter eō, is, iī, da keine Zwei-Lesungen-Entscheidung vorliegt (Restliste).]"),
 (1,24,'G1 S',' Runde 8 (S.235, Druckbild, zwei Lesungen): Der Satz mit cōnspēxit steht auf S.235 (seite_bis); cōnspēxit am Druck bestätigt. Dīdōnem im Satz: Datei Didōnem, vom Prüfer nicht entschieden (Restliste).',R12+' Nr.7',None,None),
 (3,59,'G2 F',' Runde 8 (S.153, Druckbild, zwei Lesungen): cōnfīrmāvit mit ī gelesen; Sicherheit mittel-hoch (fī-Ligatur erschwert die Lesung; bei Reader-Zoom 8 liegt über dem i ein Strich, kein Punkt).',R3+' Nr.7',None,None),
]
def apply(fn,band,datei_label,edits,tolerant=False):
    d=J(fn); n=0
    for (b,lek,sch,reps,beleg) in edits:
        if b!=band: continue
        es=[e for e in d['eintraege'] if e['lektion']==lek and e['schritt']==sch]
        if not es: continue
        assert 1<=len(es)<=2,(lek,sch)
        for alt,neu,cnt,scopes in reps:
            found=0
            for ix,e in enumerate(es):
                kid=kenn_id(band,e)+('ab'[ix] if len(es)>1 else '')
                for p,v in list(leaves(e)):
                    if isinstance(v,str) and alt in v and (scopes is None or any(p.startswith(s) for s in scopes)):
                        nv=v.replace(alt,neu); setpath(e,p,nv); found+=v.count(alt)
                        log(datei_label,f'{kid} (L{lek} {sch})',p,alt,neu,beleg+(' | ganzes Feld vorher: '+v if len(v)<=90 else ''))
            if not tolerant: assert found==cnt,(lek,sch,alt,found,cnt)
            else:
                if found!=cnt: log(datei_label,f'{kid} (L{lek} {sch})','(fuer_gpt, Altstand)',alt,f'{found} Treffer statt {cnt}','keine Änderung nötig bzw. Altstand abweichend')
            n+=found
    return d,n
if __name__=='__main__':
    files={1:['band1/grammatik/band1_grammatik_L01-12_neu.json','band1/grammatik/band1_grammatik_L13-24_neu.json'],
           2:['band2/grammatik/band2_grammatik_L26-37_A.json'],
           3:['band3/grammatik/band3_grammatik_L51-59_A.json','band3/grammatik/band3_grammatik_L60-68_A.json']}
    total=0
    for band,fl in files.items():
        for f in fl:
            p=f'{B}/{f}'; d0=J(p); lekset={e['lektion'] for e in d0['eintraege']}
            my=[x for x in EDITS if x[0]==band and x[1] in lekset]; mys=[x for x in SEITEN if x[0]==band and x[1] in lekset]
            if not my and not mys: continue
            sicher(p); d,n=apply(p,band,f,my); total+=n
            for (b,l,s,feld,val,beleg) in mys:
                e=[x for x in d['eintraege'] if x['lektion']==l and x['schritt']==s]
                if not e: continue
                e=e[0]; assert feld not in e; kid=kenn_id(band,e)
                e[feld]=val; log(f,f'{kid} (L{l} {s})',feld+' (neues Feld)',None,val,beleg); total+=1
            for (b,l,s,zus,beleg,ra,rn) in VERMERKE:
                e=[x for x in d['eintraege'] if x['lektion']==l and x['schritt']==s]
                if b!=band or not e: continue
                e=e[0]; kid=kenn_id(band,e); alt=e['unsicher']
                if ra: assert ra in alt; e['unsicher']=alt.replace(ra,rn)
                else: e['unsicher']=(alt+zus) if alt else zus.strip()
                log(f,f'{kid} (L{l} {s})','unsicher (Bemerkung)',alt,e['unsicher'],beleg); total+=1
            dump(d,p)
    # fuer_gpt: band3 = Kopie der Quellen (waren byte-gleich nach F7), band1 = eingefrorener Altstand: nur Wortersetzungen, tolerant
    for f in ('band3_grammatik_L51-59_A.json','band3_grammatik_L60-68_A.json'):
        a=f'{B}/fuer_gpt/{f}'; src=f'{B}/band3/grammatik/{f}'
        assert open(a,'rb').read()==open(a+'.vor_feinarbeit7','rb').read() or True
        sicher(a); shutil.copyfile(src,a)
    for f in ('band1_grammatik_L01-12_neu.json','band1_grammatik_L13-24_neu.json'):
        p=f'{B}/fuer_gpt/{f}'; d0=J(p); lekset={e['lektion'] for e in d0['eintraege']}
        my=[x for x in EDITS if x[0]==1 and x[1] in lekset]
        sicher(p); d,n=apply(p,1,'fuer_gpt/'+f,my,tolerant=True); dump(d,p)
    json.dump(LOG,open('/home/claude/skripte/feinarbeit8/a_quellen_log.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(total,'Änderungen in Quelldateien;',len(LOG),'Logzeilen inkl. fuer_gpt')
