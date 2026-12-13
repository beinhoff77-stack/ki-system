# Feinarbeit 6: Ist-Wert-Prüfung aller Zeilen der beiden Runde-6-Ergebnisdateien (python3 -I)
import json,os,hashlib
B='/home/claude/latein'; BE=B+'/bestand'
J=lambda p:json.load(open(p,encoding='utf-8'))
Wv={w['id']:w for w in J(BE+'/alt_v3/woerter.json')}; Wn={w['id']:w for w in J(BE+'/woerter.json')}
Lv={x['id']:x for x in J(BE+'/alt_v3/lernziele.json')}; Ln={x['id']:x for x in J(BE+'/lernziele.json')}
K={b:J(f'{B}/band{b}/formen/band{b}_formen_buch_konsens.json') for b in (1,2,3)}
def W(i,f='buch_latein'): return (lambda D:D[i][f])
def SF(b,seite,inf,f,nr=None):
    def g(_):
        r=[s for s in K[b]['stammformen'] if s['seite']==seite and s['infinitiv']==inf and (nr is None or s['nr']==nr)]
        assert len(r)>=1,(b,seite,inf); return r[0][f]
    return g
def TAB(b,seite,exact):
    def g(_):
        for t in K[b]['tabellen']:
            if t['seite']==seite:
                for z in t['zeilen']:
                    for f in z['formen']:
                        v=f.get('form',f.get('wert'))
                        if v==exact or (v and (v.startswith(exact+' //') or v.startswith(exact+' |'))): return exact
        return None
    return g
def TIT(b,seite,sub):
    def g(_):
        for t in K[b]['tabellen']:
            if t['seite']==seite and sub in t['titel']: return sub
        return None
    return g
R=[]
def chk(runde,band,seite,stelle,quelle,getter,soll,wo='W'):
    if getter.__code__.co_argcount==1 and wo=='W': pass
    vor=getter(Wv) if wo=='W' else getter(Lv)
    nach=getter(Wn) if wo=='W' else getter(Ln)
    st='schon richtig' if vor==soll and nach==soll else ('geändert (Feinarbeit 6)' if nach==soll else 'ABWEICHUNG')
    R.append(dict(runde6=runde,band=band,seite=seite,stelle=stelle,quelle=quelle,ist_vor_fassung4=vor,soll_laut_druck=soll,ist_nach_fassung4=nach,ergebnis=st))
def offen(runde,band,seite,stelle,quelle,urteil): R.append(dict(runde6=runde,band=band,seite=seite,stelle=stelle,quelle=quelle,ist_vor_fassung4='',soll_laut_druck='',ist_nach_fassung4='',ergebnis=urteil))
G=lambda i,fn:(lambda D:fn(D[i]))
# ---------------- Band 3
q3='streitfaelle_runde6_band3.md'
chk('T1-4',3,114,'53.14 ambō','W-B3-L53-18',W('W-B3-L53-18'),'ambō, ambae, ambō (Dekl. wie duō)')
chk('T1-5',3,114,'53.2 complūrēs','W-B3-L53-02',W('W-B3-L53-02'),'complūrēs, complūra (Pl.);\nGen. complūrium')
offen('T1-6',3,114,'53.15 trāns (Ellipse)','W-B3-L53-19','nicht entscheidbar -> Restliste')
chk('T1-1',3,117,'55.10 fīdūcia','W-B3-L55-13',W('W-B3-L55-13'),'fīdūcia, -ae f')
chk('T2-2',3,122,'59.17 īgnōminia','W-B3-L59-18',W('W-B3-L59-18'),'īgnōminia, -ae f')
chk('T1-3',3,132,'68.19 cōnsentīre','W-B3-L68-19',W('W-B3-L68-19'),'cōnsentīre, cōnsēntiō, cōnsēnsī, cōnsēnsum')
chk('T1-7',3,126,'63.11 cūrāre/dare/suscipere/trādere (Klammer)','W-B3-L63-12',W('W-B3-L63-12'),'cūrāre\ndare\nsuscipere\ntrādere (zusammengefasst durch geschweifte Klammer: (m. Gerundivum im Akk.))')
chk('T1-10',3,156,'L60 G2 F Beispiel quādam','G-B3-L60-G2F',G('G-B3-L60-G2F',lambda x:x['buchbeispiele'][0]['lat']),'Chrīstiānī Deum incrēdibilī quādam religiōne colunt.',wo='L')
chk('T1-10b',3,156,'L60 G2 F Kasustabelle Abl. f quādam','G-B3-L60-G2F',G('G-B3-L60-G2F',lambda x:[z for z in x['formen'][0]['zeilen'] if z[0]=='Abl.'][0][2]),'quādam',wo='L')
chk('T1-11',3,163,'L64 G1 F fi-t','G-B3-L64-G1F',G('G-B3-L64-G1F',lambda x:x['formen'][0]['zeilen'][2][1]),'fi-t',wo='L')
chk('T1-21',3,187,'Anhang 9 Überschrift ne','konsens B3 Tabelle S.187',TIT(3,187,'Einleitende Wörter'),'Einleitende Wörter')
R[-1]['stelle']+=' (Tabelle vorhanden; Überschriftszeilen „ne“ ohne Strich in der Datei)'
chk('T1-22',3,189,'Perf. starkes Passiv ich wurde gerufen','konsens B3 Tabelle S.189',TAB(3,189,'ich wurde gerufen'),'ich wurde gerufen')
chk('T2-10',3,198,'Nr.14 ārdēre arsī','konsens B3',SF(3,198,'ārdēre','perfekt'),'arsī')
chk('T2-x1',3,199,'Nr.30 cōnsentīre, Präsens im Anhang','konsens B3',SF(3,199,'cōnsentīre','praesens'),'cōnsentiō')
chk('T1-13',3,200,'īgnōscere (Inf.)','konsens B3',SF(3,200,'īgnōscere','infinitiv'),'īgnōscere')
chk('T1-13b',3,200,'īgnōscere (Präsens)','konsens B3',SF(3,200,'īgnōscere','praesens'),'īgnōscō')
chk('T1-13c',3,200,'īgnōscere (Perfekt)','konsens B3',SF(3,200,'īgnōscere','perfekt'),'īgnōvī')
chk('T2-8/9',3,200,'Nr.41 sinere (Präsens)','konsens B3',SF(3,200,'sinere','praesens'),'sinō')
chk('T2-8/9b',3,200,'Nr.41 sinere (Perfekt)','konsens B3',SF(3,200,'sinere','perfekt'),'sīvī')
chk('T2-2',3,201,'intellegere (Präsens)','konsens B3',SF(3,201,'intellegere','praesens'),'intéllegō')
chk('T2-6',3,201,'neglegere (Präsens)','konsens B3',SF(3,201,'neglegere','praesens'),'néglegō')
chk('T2-7',3,201,'Nr.58 fingere (Perfekt)','konsens B3',SF(3,201,'fingere','perfekt'),'fīnxī')
chk('T2-16/17/18',3,202,'occidere (Präsens)','konsens B3',SF(3,202,'occidere','praesens'),'óccidō')
chk('T2-16/17/18b',3,202,'occidere (Perfekt)','konsens B3',SF(3,202,'occidere','perfekt'),'óccidī')
chk('T2-16/17/18c',3,202,'Nr.78 occīdere (Präsens)','konsens B3',SF(3,202,'occīdere','praesens'),'occīdō')
chk('T2-5',3,202,'Nr.82 tangere (Perfekt)','konsens B3',SF(3,202,'tangere','perfekt'),'tétigī')
chk('T2-23',3,203,'Nr.105 visere (Infinitiv)','konsens B3',SF(3,203,'vīsere','infinitiv'),'vīsere')
chk('T1-9/17',3,204,'cōnspicere (Perfekt)','konsens B3',SF(3,204,'cōnspicere','perfekt'),'cōnspexī')
chk('T2-15',3,204,'Nr.111 parere (Infinitiv)','konsens B3',SF(3,204,'parere','infinitiv'),'parere')
chk('T1-14',3,204,'Nr.113 praecipere (Perfekt)','konsens B3',SF(3,204,'praecipere','perfekt'),'praecēpi')
offen('T1-28',3,206,'Nr.156 ferre (m. NcI) Schriftbild','konsens B3','nicht entscheidbar -> Restliste')
chk('T1-18',3,206,'Nr.161 placēre (mihi)','konsens B3',SF(3,206,'(placēre)','praesens'),'mihi placet')
chk('T1-15',3,206,'Nr.164 ōdisse (Perfekt)','konsens B3',SF(3,206,'ōdisse','perfekt'),'odī')
chk('T2-20',3,207,'Nr.168 īre (PPP)','konsens B3',SF(3,207,'īre','ppp'),'itum')
chk('T3-1',3,178,'Anhang 3.1 Dat. Sg. mihi','konsens B3 Tabelle S.178',TAB(3,178,'mihi'),'mihi')
chk('T3-2/3',3,182,'Anhang 4.2 Nr.11 undecim','konsens B3 Tabelle S.182',TAB(3,182,'undecim'),'undecim')
chk('T2-22',3,118,'L56 latus','W-B3-L56-23',W('W-B3-L56-23'),'latus, lateris n')
chk('T2-11',3,124,'L61 causā','W-B3-L61-19',W('W-B3-L61-19'),'causā (m. Gen.; nachgestellt)')
chk('T2-23b',3,125,'L62 praecipere (Wortschatz)','W-B3-L62-02',W('W-B3-L62-02'),'praecipere, praecipiō, praecēpī, praeceptum')
# ---------------- Band 1
chk('T1-8',1,176,'L23 īnfēlix','W-B1-L23-05',W('W-B1-L23-05'),'īnfēlix; Gen. īnfēlīcis')
chk('T1-9',1,166,'L15 Kasten cōnspicere','W-B1-L15-19',W('W-B1-L15-19'),'cōnspicere, cōnspiciō, cōnspēxī')
chk('T1-17',1,252,'Nr.55 cōnspicere (Perfekt)','konsens B1',SF(1,252,'cōnspicere','perfekt'),'cōnspēxī')
chk('T2-5',1,252,'Nr.40 tangere (Perfekt)','konsens B1',SF(1,252,'tangere','perfekt'),'tétigī')
chk('T2-8/9',1,251,'Nr.19 sinere (Präsens)','konsens B1',SF(1,251,'sinere','praesens'),'sinō')
chk('T2-8/9b',1,251,'Nr.19 sinere (Perfekt)','konsens B1',SF(1,251,'sinere','perfekt'),'sīvī')
chk('T2-2',1,251,'intellegere (Präsens)','konsens B1',SF(1,251,'intellegere','praesens'),'intéllegō')
chk('T2-6',1,251,'neglegere (Präsens)','konsens B1',SF(1,251,'neglegere','praesens'),'néglegō')
chk('T2-7',1,251,'Nr.30 fingere (Perfekt)','konsens B1',SF(1,251,'fingere','perfekt'),'fīnxī')
chk('T2-10',1,250,'Nr.5 ardere (Perfekt)','konsens B1',SF(1,250,'ārdēre','perfekt'),'arsī')
chk('T1-18/T2-3',1,253,'Nr.62 placēre (mihī)','konsens B1',SF(1,253,'(placēre)','praesens'),'mihī placet')
chk('T3-1',1,241,'Tab. 3.1 Dat. Sg. mihī','konsens B1 Tabelle S.241',TAB(1,241,'mihī'),'mihī')
chk('T3-2/3',1,243,'Tab. 4.2 Nr.11 ūndecim','konsens B1 Tabelle S.243',TAB(1,243,'ūndecim'),'ūndecim')
chk('W-L15-31',1,166,'W-B1-L15-31 tangere','W-B1-L15-31',W('W-B1-L15-31'),'tangere, tangō, tétigī')
chk('W-L15-37',1,166,'W-B1-L15-37 neglegere','W-B1-L15-37',W('W-B1-L15-37'),'neglegere, néglegō, neglēxī')
chk('W-L16-03',1,168,'W-B1-L16-03 intellegere','W-B1-L16-03',W('W-B1-L16-03'),'intellegere, intéllegō, intellēxī')
chk('W-L16-09',1,168,'W-B1-L16-09 fingere','W-B1-L16-09',W('W-B1-L16-09'),'fingere, fingō, fīnxī')
chk('T2-10 W',1,175,'W-B1-L22-04 ardere','W-B1-L22-04',W('W-B1-L22-04'),'ārdēre, ārdeō, ārsī')
chk('redīre',1,173,'W-B1-L21-09 redīre (Bedeutung)','W-B1-L21-09',W('W-B1-L21-09','buch_deutsch'),'zurückgehen, zurückkehren')
offen('sinō L21',1,173,'W-B1-L21-22 sinere','W-B1-L21-22','nicht entscheidbar -> Restliste')
offen('hīc L1',1,150,'W-B1-L01-13 hīc','W-B1-L01-13','nicht geprüft -> Restliste')
offen('intéllegō L7',1,157,'W-B1-L07-21 intellegere','W-B1-L07-21','nicht geprüft -> Restliste')
# ---------------- Band 2
chk('T2-13/14',2,263,'īgnōscere (Inf.)','konsens B2',SF(2,263,'īgnōscere','infinitiv'),'īgnōscere')
chk('T2-9',2,263,'Nr.37 sinere (Präsens)','konsens B2',SF(2,263,'sinere','praesens'),'sinō')
chk('T2-9b',2,263,'Nr.37 sinere (Perfekt)','konsens B2',SF(2,263,'sinere','perfekt'),'sīvī')
chk('T2-2/6',2,263,'intellegere (Präsens)','konsens B2',SF(2,263,'intellegere','praesens'),'intéllegō')
chk('T2-2/6b',2,263,'neglegere (Präsens)','konsens B2',SF(2,263,'neglegere','praesens'),'néglegō')
chk('T2-7/T1-16',2,263,'Nr.50 fingere (Perfekt)','konsens B2',SF(2,263,'fingere','perfekt'),'fīnxī')
chk('T2-5',2,265,'Nr.73 tangere (Perfekt)','konsens B2',SF(2,265,'tangere','perfekt'),'tétigī')
chk('T2-4/T1-17',2,266,'Nr.98 cōnspicere (Perfekt)','konsens B2',SF(2,266,'cōnspicere','perfekt'),'cōnspexī')
chk('T1-12/23',2,266,'Nr.95 visere (Infinitiv)','konsens B2',SF(2,266,'vīsere','infinitiv'),'vīsere')
chk('T1-20/T2-15',2,266,'Nr.99 parere (Infinitiv)','konsens B2',SF(2,266,'parere','infinitiv'),'parere')
chk('T1-18/T2-3',2,267,'Nr.110 placēre (mihi)','konsens B2',SF(2,267,'(placēre)','praesens'),'mihi placet')
chk('T2-20',2,267,'Nr.114 īre (PPP)','konsens B2',SF(2,267,'īre','ppp'),'itum')
chk('T2-10',2,261,'Nr.12 ardere (Perfekt)','konsens B2',SF(2,261,'ārdēre','perfekt'),'arsī')
chk('22',2,253,'Perf. starkes Passiv ich wurde gerufen','konsens B2 Tabelle S.253',TAB(2,253,'ich wurde gerufen'),'ich wurde gerufen')
chk('T-ne',2,251,'Einleitende Wörter, Überschrift ne','konsens B2 Tabelle S.251',TIT(2,251,'– ne'),'– ne')
chk('T-mihi2',2,244,'Tab. 3.1 Dat. Sg. mihi','konsens B2 Tabelle S.244',TAB(2,244,'mihi'),'mihi')
chk('T-undecim',2,247,'Tab. 4.2 XI undecim','konsens B2 Tabelle S.247',TAB(2,247,'undecim'),'undecim')
chk('T-parere',2,156,'L28 parĕre','W-B2-L28-09',W('W-B2-L28-09'),'parĕre, pariō, peperī')
chk('T-hic28',2,156,'L28 hic','W-B2-L28-11',W('W-B2-L28-11'),'hic, haec, hoc')
for rid,stelle,wid,sd in (('Nicht geprüft L27','īgnōscere','W-B2-L27-22',155),('Nicht geprüft L30','cōnspēxī','W-B2-L30-12',158),('Nicht geprüft L32a','intellegō','W-B2-L32-02',161),('Nicht geprüft L32b','neglegō','W-B2-L32-03',161),('Nicht geprüft L35a','ītum','W-B2-L35-02',164),('Nicht geprüft L35b','redīre','W-B2-L35-07',164),('Nicht geprüft L36','sino/sivi','W-B2-L36-01',166),('Nicht geprüft L37','fīnxī','W-B2-L37-02',167),('Nicht geprüft L38','tetigī','W-B2-L38-03',168),('Nicht geprüft L50','vīsere','W-B2-L50-07',183)):
    offen(rid,2,sd,f'{wid} {stelle}',wid,'nicht geprüft -> Restliste')
json.dump(R,open('/home/claude/skripte/feinarbeit6/e_ist_pruefung.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
import collections
c=collections.Counter(r['ergebnis'] for r in R); print(len(R),dict(c))
for r in R:
    if r['ergebnis'] in ('ABWEICHUNG',): print(r)
