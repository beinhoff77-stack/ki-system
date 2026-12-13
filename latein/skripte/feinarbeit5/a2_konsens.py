# Aufgabe A: Entscheidungen der Runden 1-4 in die Konsens-Dateien (maßgebliche Fassung je Band) eintragen;
# Konsens Band 2/3 um Stammformen (aus A, mit A/B-Vergleich) ergänzen; Prüfdateien in fuer_gpt neu erzeugen.
import json,re,copy,collections
B='/home/claude/latein'
def J(p): return json.load(open(B+'/'+p,encoding='utf-8'))
def dump(o,p): open(B+'/'+p,'w',encoding='utf-8').write(json.dumps(o,ensure_ascii=False,indent=1))
P=[]  # Protokoll: (datei,kennung,feld,alt,neu,beleg)
def log(datei,kenn,feld,alt,neu,beleg): P.append(dict(datei=datei,kennung=kenn,feld=feld,alt=alt,neu=neu,beleg=beleg))
KF={1:'band1/formen/band1_formen_buch_konsens.json',2:'band2/formen/band2_formen_buch_konsens.json',3:'band3/formen/band3_formen_buch_konsens.json'}
AF={2:'band2/formen/band2_formentabellen_buch_A.json',3:'band3/formen/band3_formentabellen_buch_A.json'}
BF={2:'band2/formen/band2_stammformen_B.json',3:'band3/formen/band3_stammformen_B.json'}
STAT=dict(beide_gleich='Abschrift A und B gleich',strittig='A und B verschieden, noch nicht am Buch entschieden',entschieden='A und B verschieden oder strittig; Streitfall-Runde hat am Buch entschieden; der Wert in form/wert/Feldern ist der entschiedene Wert, Beleg im Feld entscheidung',nur_in_A='nur in Abschrift A vorhanden',bezeichnung_kein_inhalt='Bezeichnungsspalte, nicht verglichen')
# ================= Band 1 =================
k1=J(KF[1]); d1=KF[1]
# Runde 2 Nr.6: Spaltenüberschrift S.247 mit Breve
n=0
t=k1['tabellen'][15]; assert t['seite']==247
for i,s in enumerate(t['spalten']):
    if s=='kons. Konj. (ī)': t['spalten'][i]='kons. Konj. (ĭ)'; n+=1
    for z in t['zeilen']:
        for c in z['formen']:
            if c.get('spalte')=='kons. Konj. (ī)': c['spalte']='kons. Konj. (ĭ)'; n+=1
assert n==22,n
log(d1,'Tabelle 9.1 S.247 (tabellen[15]) Spaltenkopf 5','spalten[4] und 21 Zellen .spalte','kons. Konj. (ī)','kons. Konj. (ĭ)','Runde 2 Nr.6 (sicher): Spaltenüberschrift S.247 „kons. Konj. (ĭ)“ mit Breve (kein Makron); 22 Stellen (1 Kopf + 21 Zellbezüge)')
# Runde 2 Nr.1a-c: strittige Zellen entschieden (Wert unverändert)
t=k1['tabellen'][18]; assert t['seite']==249 and 'īre' in t['titel']
for zi,(feld,nr) in {0:('īsse','1c'),2:('īstī','1a'),5:('īstis','1b')}.items():
    c=t['zeilen'][zi]['formen'][1]; assert c['wert']==feld and c['status']=='strittig' and c['b']==feld
    c['status']='entschieden'; c['entscheidung']=f'Runde 2 Nr.{nr} (sicher): „{feld}“ mit Makron auf dem ersten i (B1 S.249); Abschrift A „{c["a"]}“ weicht ab'
    log(d1,f'Tabelle 9.2.3 īre S.249, {t["zeilen"][zi]["bezeichnung"]}','formen[1].status/entscheidung',f'wert {feld}, status strittig (a={c["a"]}, b={c["b"]})',f'wert {feld} (unverändert), status entschieden',f'Runde 2 Nr.{nr}')
# Runde 2 Nr.2-5: strittige Stammformenzeilen entschieden (Wert unverändert)
RB1={('intellegere','praesens'):('2','intéllegō'),('neglegere','praesens'):('3','néglegō'),('fingere','perfekt'):('4','fīnxī'),('tangere','perfekt'):('5','tétigī')}
m=0
for r in k1['stammformen']:
    if r.get('status')=='strittig':
        feld=list(r['a'])[0]; nr,w=RB1[(r['infinitiv'],feld)]
        assert r[feld]==w and r['b'][feld]==w
        r['status']='entschieden'; r['entscheidung']=f'Runde 2 Nr.{nr} (sicher): {w}; Abschrift A „{r["a"][feld]}“ ohne Zeichen weicht ab'
        log(d1,f'S.{r["seite"]} Nr.{r["nr"] or "(eingerückt)"} {r["infinitiv"]}',f'status/entscheidung ({feld})',f'{feld} {w}, status strittig (a={r["a"][feld]})',f'{feld} {w} (unverändert), status entschieden',f'Runde 2 Nr.{nr}'); m+=1
assert m==4
k1['status_erklaerung']=STAT
k1['fassung']='Fassung 2 mit Feinarbeit 5 (10.12.2026): Entscheidungen der Streitfall-Runden 1-4 nachgetragen; maßgebliche Fassung Band 1'
dump(k1,KF[1])
# ================= Band 2 / 3: Konsens um Stammformen ergänzen =================
DEC={
 (2,266,'95'):dict(nr='3.2',felder=dict(infinitiv='vīsere'),text='Runde 3 Nr.2 (sicher): „vīsere, vīsō, vīsī, –“, erstes i lang (Makron); Abschrift A „visere“ weicht ab'),
 (2,263,'50'):dict(nr='3.1',felder=dict(perfekt='fīnxī'),text='Runde 3 Nr.1 (sicher): „fingere, fingō, fīnxī, fictum“, i im Perfekt lang (wie exstīnxī Nr.49); Abschrift B „finxī“ weicht ab'),
 (3,200,'ignōscere'):dict(nr='3.4',felder=dict(infinitiv='īgnōscere',praesens='īgnōscō',perfekt='īgnōvī'),text='Runde 3 Nr.4 (sicher): „īgnōscere, īgnōscō, īgnōvī, –“, erstes i lang; Abschrift A ohne Makron weicht ab'),
 (3,204,'praecipere'):dict(nr='3.5',felder=dict(perfekt='praecēpi'),text='Runde 3 Nr.5 (sicher): Schluss-i im Druck OHNE Makron (praecēpi), vermutlicher Druckfehler im Buch (recēpī, accēpī, coepī in Nachbarzeilen mit Makron); wie gedruckt geführt, nicht verbessert',hinweis='Perfekt im Druck praecēpi (kurzes Schluss-i), vermutlicher Druckfehler; wie gedruckt geführt (Runde 3 Nr.5)'),
 (3,206,'164'):dict(nr='3.6',felder=dict(perfekt='odī'),text='Runde 3 Nr.6 (sicher): Perfektfeld im Druck „odī“ mit KURZEM o (kein Makron), Schluss-ī lang; Infinitiv ōdisse mit ō; vermutlicher Druckfehler im Buch; wie gedruckt geführt; Abschrift A „ōdī“ weicht ab',hinweis='Perfekt im Druck odī (kurzes o), vermutlicher Druckfehler; wie gedruckt geführt (Runde 3 Nr.6)'),
}
FIELDS=('infinitiv','praesens','perfekt','ppp','deutsch')
def baue(band):
    a=J(AF[band]); b=J(BF[band]); k=J(KF[band]); d=KF[band]
    assert len(a['stammformen'])==len(b['stammformen'])
    rows=[]; used=set()
    for ra,rb in zip(a['stammformen'],b['stammformen']):
        assert (ra['seite'],ra['nr'])==(rb['seite'],rb['nr'])
        ein=bool(ra.get('eingerueckt') or ra.get('kompositum_eingerueckt')); assert ein==bool(rb.get('eingerueckt'))
        r=collections.OrderedDict()
        for f in ('seite','gruppe','nr','infinitiv','praesens','perfekt','ppp','deutsch'):
            if f in ra: r[f]=ra[f]
        r['eingerueckt']=ein
        if ra.get('hinweis'): r['hinweis_A']=ra['hinweis']
        da={f:ra.get(f,'') for f in FIELDS if ra.get(f,'')!=rb.get(f,'')}
        db={f:rb.get(f,'') for f in da}
        r['status']='beide_gleich' if not da else 'strittig'
        if da: r['a']=da; r['b']=db
        key=(band,ra['seite'],ra['nr'] if ra['nr'] else ra['infinitiv'])
        if key in DEC:
            dd=DEC[key]; used.add(key)
            alt={f:r[f] for f in dd['felder']}
            for f,v in dd['felder'].items(): r[f]=v
            r['status']='entschieden'; r['entscheidung']=dd['text']
            if 'hinweis' in dd: r['hinweis']=dd['hinweis']
            if not da: r['a']={f:ra.get(f,'') for f in dd['felder']}; r['b']={f:rb.get(f,'') for f in dd['felder']}
            neu={f:r[f] for f in dd['felder']}
            log(d,f'Stammformen S.{ra["seite"]} Nr.{ra["nr"] or "(eingerückt)"} {ra["infinitiv"]}','; '.join(dd['felder']),'; '.join(f'{f}={alt[f]}' for f in alt)+' (Abschrift A, bisher maßgeblich)','; '.join(f'{f}={neu[f]}' for f in neu),'Runde '+dd['nr'].replace('3.','3 Nr.'))
        rows.append(r)
    assert used==set(x for x in DEC if x[0]==band),(used,)
    # ergänzende Abschnitte aus A (nicht verglichen)
    k['stammformen']=rows
    for key in ('grundbegriffe','hinweise','unsicher','erfasste_seiten'):
        if key in a: k[key+'_A']=a[key]
    k['status_erklaerung']=STAT
    k['fassung']='Fassung 2 mit Feinarbeit 5 (10.12.2026): maßgebliche Fassung Band %d (Tabellen und Stammformen); Entscheidungen der Streitfall-Runden 1-4 nachgetragen'%band
    k['hinweis']=k['hinweis']+' Stammformen (neu in Feinarbeit 5): Zeilen aus A mit Zeile-für-Zeile-Vergleich gegen stammformen_B; status beide_gleich / strittig (Feld a = A, b = B nur für abweichende Felder) / entschieden. Abschnitte *_A (grundbegriffe, hinweise, unsicher, erfasste_seiten) sind unverändert aus A übernommen, nicht verglichen.'
    log(d,'(ganze Datei)','stammformen, status_erklaerung, fassung, *_A','(Abschnitt fehlte; Stammformen nur in Abschrift A und stammformen_B)',f'{len(rows)} Zeilen neu aufgebaut aus A+B ({sum(1 for r in rows if r["status"]=="beide_gleich")} beide_gleich, {sum(1 for r in rows if r["status"]=="strittig")} strittig, {sum(1 for r in rows if r["status"]=="entschieden")} entschieden)','Aufbau: Konsens-Datei wird für Band 2/3 aus A erzeugt; A und B bleiben unverändert')
    return k,rows
k2,r2=baue(2); k3,r3=baue(3)
# ----- Band 3 Tabellen (Runde 4)
T=k3['tabellen']
def setcell(t,zi,ci,wert,text,rundeNr,stelle):
    c=T[t]['zeilen'][zi]['formen'][ci]; assert c['status']=='strittig'
    alt=f'A={c["A"]} | B={c["B"]} (strittig, ohne Wert)'
    neu=collections.OrderedDict(form=wert,status='entschieden',A=c['A'],B=c['B'],art=c['art'],entscheidung=text)
    T[t]['zeilen'][zi]['formen'][ci]=neu
    log(KF[3],stelle,f'tabellen[{t}].zeilen[{zi}].formen[{ci}]',alt,f'form={wert}, status entschieden',rundeNr)
assert T[3]['seite']==177 and T[3]['zeilen'][2]['bezeichnung']=='Dat. Sg.'
setcell(3,2,0,'ācr-ī','Runde 4 a (sicher): Dat. Sg. = „ācr-ī“ (NICHT „ācr-is“); Zelle über m/f/n verbunden','Runde 4 a','S.177 kons. Dekl. ācer, Dat. Sg. (m)')
setcell(3,2,1,'ācr-ī','Runde 4 a (sicher): Dat. Sg. = „ācr-ī“ (NICHT „ācr-is“); Zelle über m/f/n verbunden','Runde 4 a','S.177 kons. Dekl. ācer, Dat. Sg. (f)')
assert T[24]['seite']==185 and T[24]['zeilen'][1]['formen'][0]['form']=='dum (m. Ind. Präs.)'
setcell(24,1,1,'während (Übs. gleichzeitig zur übergeordneten Handlung)','Runde 4 b (sicher): Zeile „dum (m. Ind. Präs.)“ endet MIT schließender Klammer','Runde 4 b','S.185 8.1 Subjunktionen mit Indikativ, temporal, dum (m. Ind. Präs.)')
assert T[37]['seite']==197 and T[37]['zeilen'][3]['bezeichnung'].endswith('3. Sg.')
setcell(37,3,0,'fi-t','Runde 4 c (sicher): 3. Sg. „fi-t“ ohne Längenstrich (kurzes i); fī-ō, fī-s mit Strich','Runde 4 c','S.197 fierī Präsens 3. Sg.')
assert 'enstehen' in T[37]['titel']
dump(k2,KF[2]); dump(k3,KF[3])
# ================= Prüfdateien fuer_gpt neu erzeugen =================
def gen(band,rows):
    out=[f"Adeamus Band {band}, Stammformenliste im Anhang. Format: Seite | Nr | Infinitiv | 1. Sg. Präsens | Perfekt | PPP | Deutsch (eingerückt = Kompositum ohne eigene Nummer).",""]
    for r in rows:
        inf=('    ' if r.get('eingerueckt') else '')+r['infinitiv']
        out.append(f"S.{r['seite']} | {r['nr']:>3} | {inf} | {r['praesens']} | {r['perfekt']} | {r.get('ppp','')} | {r['deutsch']}")
    ent=[r for r in rows if r.get('status')=='entschieden']
    if ent:
        out+=["","Am Buch entschiedene Stellen (Streitfall-Runden 1-4); bitte nicht angleichen, nur melden, wenn das Buch anders aussieht:"]
        for r in ent: out.append(f"S.{r['seite']} Nr.{r['nr'] or '-'} {r['infinitiv']}: {r['entscheidung']}")
    return '\n'.join(out)+'\n'
for b,k in ((1,k1),(2,k2),(3,k3)):
    open(f'{B}/fuer_gpt/band{b}_stammformen_pruefdatei.txt','w',encoding='utf-8').write(gen(b,k['stammformen']))
    dump(k,f'fuer_gpt/band{b}_formentabellen_pruefdatei.json')
log('fuer_gpt/band{1,2,3}_formentabellen_pruefdatei.json','(ganze Datei)','Inhalt','Band 1: Kopie von band1_formen_buch_konsens.json (Stand vor Feinarbeit 1); Band 2/3: Kopie der Abschrift A','Kopie der jeweiligen Konsens-Datei (neuer Stand)','Aufbau: Prüfdatei = maßgebliche Fassung (Konsens)')
log('fuer_gpt/band{1,2,3}_stammformen_pruefdatei.txt','(ganze Datei)','Inhalt','aus Stammformen von Konsens (B1) bzw. A (B2/B3) erzeugt','aus Stammformen der Konsens-Datei erzeugt (gleiches Zeilenformat), am Ende Liste der am Buch entschiedenen Stellen','Aufbau: Prüfdatei = maßgebliche Fassung (Konsens)')
json.dump(P,open('/home/claude/skripte/feinarbeit5/a2_protokoll.json','w'),ensure_ascii=False,indent=1)
print(len(P),'Protokollzeilen')
print('B1',collections.Counter(r['status'] for r in k1['stammformen']),'B2',collections.Counter(r['status'] for r in r2),'B3',collections.Counter(r['status'] for r in r3))
