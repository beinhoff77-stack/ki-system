import json,glob,re,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from vorgriffe_urteile import U
B='/home/claude/latein/bestand/'
H='/home/claude/ergebnisse/lesetexte/'
LK={(r['band'],r['lektion']):r for r in json.load(open(B+'lektionen.json'))['lektionen']}
files=sorted(glob.glob(H+'*.json'))
def erste_seite(s):
    return int(re.findall(r'\d+',str(s))[0])
def seiten_bereich(s):
    n=[int(x) for x in re.findall(r'\d+',str(s))]
    return n[0],n[-1]
STAT_NA='nicht_angegeben'
def norm_text(t,rolle,tid,band,lektion,abschn,qf):
    hi=t['hilfen']; einl=hi.get('einleitung_deutsch')
    h={'fussnoten_anzahl':hi.get('fussnoten_anzahl'),'fussnoten_status':STAT_NA,'art':hi.get('art'),'einleitung_deutsch':None}
    if isinstance(einl,bool): h['einleitung_deutsch']=einl
    else:
        h['einleitung_deutsch']=str(einl).strip().lower().startswith('ja')
        h['einleitung_deutsch_original']=einl
    z=t['zeilen']
    return {'id':tid,'rolle':rolle,'band':band,'lektion':lektion,'abschnitt_id':abschn,
        'titel':t['titel'],'seite':t['seite'],'textsorte':t['textsorte'],'inhalt':t['inhalt'],'personen':t['personen'],'ort_zeit':t['ort_zeit'],
        'zeilen':(z if z else None),'zeilen_status':(STAT_NA if z else 'nicht_erfasst'),
        'woerter_latein':t['woerter_latein'] or None,'woerter_latein_status':t['woerter_gezaehlt_oder_geschaetzt'],
        'saetze':t['saetze'] or None,'saetze_status':STAT_NA,
        'laengster_satz_woerter':t['laengster_satz_woerter'] or None,'laengster_satz_status':STAT_NA,
        'grammatik_im_text':t['grammatik_im_text'],'neu_in_diesem_text':t['neu_in_diesem_text'],
        'vorgriffe':t['vorgriffe'],'vorgriffe_geprueft':[],'belegstellen_kurz':t['belegstellen_kurz'],
        'hilfen':h,'schwierigkeit_1_5':t['schwierigkeit_1_5'],'begruendung':t['begruendung'],'quelle_datei':qf}
lektionen=[];zw=[];niveau=[];abw=[]
for f in files:
    qf=os.path.basename(f); d=json.load(open(f))
    niveau.append({'quelle_datei':qf,'bereich':d['bereich'],**d['niveau_einschaetzung']})
    for l in d['lektionen']:
        b,n=l['band'],l['lektion']; r=LK[(b,n)]; S=r['startseite']
        texts=[];ids=[]
        for t in l['lesetexte']:
            if t['seite']==S+3: rolle,k='haupt','H'
            elif t['seite']==S: rolle,k='einstieg','E'
            else: rolle,k='zusatz','S%d'%t['seite']; abw.append(f'B{b} L{n}: Lesetext auf S.{t["seite"]} weder S ({S}) noch S+3 ({S+3})')
            tid=f'T-B{b}-L{n:02d}-{k}' if k in 'HE' else f'T-B{b}-S{t["seite"]}'
            ids.append(tid); texts.append(norm_text(t,rolle,tid,b,n,None,qf))
        lektionen.append({'band':b,'lektion':n,'seiten':l['seiten'],'startseite_laut_bestand':S,'aufbau':l['aufbau'],'lesetext_ids':ids,'lesetexte':texts,
            'sachinfo':l['sachinfo'],'aufgaben_zum_text':l['aufgaben_zum_text'],'fortsetzungsgeschichte':l['fortsetzungsgeschichte'],
            'was_ein_kind_nach_der_lektion_kann':l['was_ein_kind_nach_der_lektion_kann'],'gelesene_seiten':l['gelesene_seiten'],'unsicher':l['unsicher'],'quelle_datei':qf})
    for z in d['zwischenabschnitte']:
        von,bis=seiten_bereich(z['seiten']); aid=f'A-B{z["band"]}-S{von}'
        lt=[];ids=[]
        if z.get('lesetext'):
            t=z['lesetext']; tid=f'T-B{z["band"]}-S{t["seite"]}'; ids.append(tid)
            lt.append(norm_text(t,'zusatz',tid,z['band'],None,aid,qf))
        zw.append({'abschnitt_id':aid,'band':z['band'],'abschnitt':z['abschnitt'],'seiten':z['seiten'],'seite_von':von,'seite_bis':bis,'art':z['art'],
            'inhalt':z['inhalt'],'kernpunkte':z['kernpunkte'],'lesetext_ids':ids,'lesetexte':lt,'quelle_datei':qf})
lektionen.sort(key=lambda x:(x['band'],x['lektion'])); zw.sort(key=lambda x:(x['band'],x['seite_von']))
# Vorgriffe prüfen
alle=[t for l in lektionen for t in l['lesetexte']]+[t for z in zw for t in z['lesetexte']]
used=[0]*len(U); n_v=0; fehl=[]
for t in alle:
    key=(f"ZA {t['band']}/{t['seite']}" if t['abschnitt_id'] else f"{t['band']}/{t['lektion']}/{t['seite']}")
    for v in t['vorgriffe']:
        n_v+=1
        cand=[i for i,u in enumerate(U) if u[0]==key and v.startswith(u[1]) and not used[i]]
        if len(cand)!=1: fehl.append((key,v,cand)); 
        if not cand: continue
        i=cand[0]; used[i]=1; u=U[i]
        t['vorgriffe_geprueft'].append({'vorgriff':v,'urteil':u[2],'laut_bestand_eingefuehrt_in':u[3],'begruendung':u[4]})
print('Vorgriffe',n_v,'Fehlzuordnung',fehl,'ungenutzte Urteile',[U[i][:2] for i,x in enumerate(used) if not x])
# Prüfungen
pr={}
pr['abweichungen_lesetextseite']=abw
fehl=[]
for l in lektionen:
    S=l['startseite_laut_bestand']; h=[t for t in l['lesetexte'] if t['rolle']=='haupt']
    if len(h)!=1: fehl.append(f"B{l['band']} L{l['lektion']}: {len(h)} Hauptlesetexte")
    elif h[0]['seite']!=S+3: fehl.append(f"B{l['band']} L{l['lektion']}: Haupttext S.{h[0]['seite']} statt {S+3}")
    if l['seiten'].replace('–','-')!=f'{S}-{S+3}': fehl.append(f"B{l['band']} L{l['lektion']}: seiten '{l['seiten']}' statt {S}-{S+3}")
    if sum(1 for t in l['lesetexte'] if t['rolle']=='einstieg')>1: fehl.append(f"B{l['band']} L{l['lektion']}: mehrere Einstiegstexte")
pr['lektionsabweichungen']=fehl
pr['anzahl_lektionen']={b:sum(1 for l in lektionen if l['band']==b) for b in (1,2,3)}
pr['lektionen_ohne_einstiegstext']=[(l['band'],l['lektion']) for l in lektionen if not any(t['rolle']=='einstieg' for t in l['lesetexte'])]
# Lektionen laut Bestand fehlend?
pr['fehlende_lektionen']=[k for k in LK if k not in {(l['band'],l['lektion']) for l in lektionen}]
# Lücken
luecken={}
for b in (1,2,3):
    ls=[r for k,r in LK.items() if k[0]==b]
    lo=min(r['startseite'] for r in ls); hi=max(r['startseite'] for r in ls)+3
    cov=set()
    for r in ls: cov|=set(range(r['startseite'],r['startseite']+4))
    zcov={}
    for z in zw:
        if z['band']==b:
            for p in range(z['seite_von'],z['seite_bis']+1): zcov.setdefault(p,[]).append(z['abschnitt_id'])
    luecken[b]={'von':lo,'bis':hi,'luecken':[p for p in range(lo,hi+1) if p not in cov and p not in zcov],
        'zw_seiten_ausserhalb_lektionsbereich':sorted(p for p in zcov if p<lo or p>hi),
        'doppelt_von_zw':{p:a for p,a in zcov.items() if len(a)>1},
        'zw_auf_lektionsseiten':sorted(p for p in zcov if p in cov)}
pr['seitenluecken']=luecken
# Dubletten
dub=[];seen={}
for z in zw:
    k=(z['band'],z['abschnitt'].strip().lower())
    if k in seen: dub.append(f"Titel doppelt: B{z['band']} '{z['abschnitt']}' in {seen[k]['abschnitt_id']} (S.{seen[k]['seiten']}, {seen[k]['quelle_datei']}) und {z['abschnitt_id']} (S.{z['seiten']}, {z['quelle_datei']})")
    seen[k]=z
ids=[z['abschnitt_id'] for z in zw]; dub+= [f'Abschnittskennung doppelt: {i}' for i in set(ids) if ids.count(i)>1]
tid=[t['id'] for t in alle]; dub+=[f'Text-Kennung doppelt: {i}' for i in set(tid) if tid.count(i)>1]
tt={}
for t in alle:
    tt.setdefault((t['band'],t['titel'].strip().lower()),[]).append(t['id'])
for k,v in tt.items():
    if len(v)>1: dub.append(f'Lesetext-Titel doppelt: B{k[0]} "{k[1]}": {v}')
pr['dubletten']=dub
# Nahtstellen: letzte Lektion/erster Abschnitt je Datei
pr['nahtstellen']=[]
byf={}
for l in lektionen: byf.setdefault(l['quelle_datei'],[]).append(('L',l['band'],l['lektion'],l['startseite_laut_bestand']))
for z in zw: byf.setdefault(z['quelle_datei'],[]).append(('Z',z['band'],z['seite_von'],z['seite_bis']))
for fn,v in byf.items():
    ll=[x for x in v if x[0]=='L']; zz=[x for x in v if x[0]=='Z']
    pr['nahtstellen'].append({'datei':fn,'lektionen':f'{ll[0][2]}-{ll[-1][2]}','lektionsseiten':f'{ll[0][3]}-{ll[-1][3]+3}','zw_seiten':f'{min(x[2] for x in zz)}-{max(x[3] for x in zz)}'})
json.dump(pr,open(os.path.dirname(os.path.abspath(__file__))+'/pruefung_ergebnis.json','w'),ensure_ascii=False,indent=1)
out={'stand':'11.12.2026','hinweise':{
 'kennungen':'Hauptlesetext T-B<Band>-L<LL>-H, Lesestück der Einstiegsseite T-B<Band>-L<LL>-E, Zusatzlesetext in Zwischenabschnitten T-B<Band>-S<Seite>; Abschnitte A-B<Band>-S<erste Seite>.',
 'status_felder':'woerter_latein_status stammt vom Helfer (gezaehlt/geschaetzt). Für zeilen, saetze, laengster_satz_woerter und fussnoten_anzahl gab der Helfer keine eigene Angabe: Status = nicht_angegeben. Wo der Helfer 0 eintrug und 0 nicht plausibel ist (zeilen in Band 3 L51-59), steht null.',
 'inhalt':'Texte der Helfer nur umsortiert, nicht umgeschrieben. Titel und Belegstellen (je höchstens 8 Wörter) sind die einzigen lateinischen Passagen.',
 'einleitung_deutsch':'Bei Freitext-Antworten (Band 3 L51-59) steht True/False plus einleitung_deutsch_original.',
 'schwierigkeit':'Schwierigkeitsnoten stammen von sechs verschiedenen Helfern und sind zwischen den Bereichen nicht geeicht.',
 'vorgriffe_geprueft':'Urteile: '+' | '.join(sorted({u[2] for u in U}))},
 'lektionen':lektionen,'zwischenabschnitte':zw,'niveau_einschaetzung_helfer':niveau}
json.dump(out,open('/home/claude/latein/bestand/lesetexte.json','w'),ensure_ascii=False,indent=1)
print(json.dumps(pr,ensure_ascii=False,indent=1))
