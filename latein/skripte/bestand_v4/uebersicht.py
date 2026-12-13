import os
import json, re, unicodedata, collections, os
B='/home/claude/latein'; OUT=os.environ.get('BESTAND_OUT',B+'/bestand'); WORK='/home/claude/skripte/bestand_v4'
def J(p): return json.load(open(p,encoding='utf-8'))
def dump(o,n): json.dump(o,open(f'{OUT}/{n}','w',encoding='utf-8'),ensure_ascii=False,indent=1)
def norm(s):
    s=unicodedata.normalize('NFD',s); return ''.join(c for c in s if not unicodedata.combining(c)).lower().strip()
W=J(OUT+'/woerter.json'); L=J(OUT+'/lernziele.json'); U=J(OUT+'/uebungen.json'); EF=J(OUT+'/einfuehrungen.json'); SG=J(WORK+'/stichwort_gruppen_neu_gerechnet.json')
E={b:J(f'{B}/band{b}/aufgaben/band{b}_einstieg_wg.json') for b in (1,2,3)}
F1=J(B+'/band1/formen/band1_formen_buch_konsens.json'); F2=J(B+'/band2/formen/band2_formen_buch_konsens.json'); F3=J(B+'/band3/formen/band3_formen_buch_konsens.json')
FORM={1:(len(F1['tabellen']),len(F1['stammformen']),'band1/formen/band1_formen_buch_konsens.json'),2:(len(F2['tabellen']),len(F2['stammformen']),'band2/formen/band2_formen_buch_konsens.json'),3:(len(F3['tabellen']),len(F3['stammformen']),'band3/formen/band3_formen_buch_konsens.json')}
ZB=J(WORK+'/zwischen_bauen.json'); textauf=ZB['textauf']; lese=ZB['lese']
lek=[]
for b in (1,2,3):
    for e in E[b]['lektionen']:
        n=e['nr']
        ws=[w for w in W if w['band']==b and w['lektion']==n]
        c=collections.Counter(w['art'] for w in ws)
        st=[s for s in L if s['typ']=='schritt' and s['band']==b and s['lektion']==n]
        kz=[s for s in L if s['typ']=='kann' and s['band']==b and s['lektion']==n]
        ue=[u for u in U if u['band']==b and u.get('lektion')==n]
        ef=[x for x in EF if x['band']==b and x['lektion']==n and x['typ']=='einfuehrung']
        sw=[w['seite'] for w in ws if w.get('seite') is not None]
        d=dict(band=b,lektion=n,startseite=e['seite_einstieg'],seite_wortschatz_grammatik=e['seite_wg'],
          seite_wortschatzliste=(sorted(set(sw))[0] if sw and n!=25 or (sw and b!=1) else None),
          lernwoerter=c['lernwort'],wendungen=c['wendung'],kastenzeilen=c['kasten_stammform'],wortangaben_lektuere=c['wortangabe_lektuere'],
          grammatikschritte=[s['id'] for s in st],anzahl_grammatikschritte=len(st),lernziele=len(kz)+(1 if any(x['id']==f'Z-B{b}-L{n:02d}-W' for x in L) else 0),
          lernziele_kann=len(kz),uebungen=len(ue),uebungen_mit_ziel_kandidat=sum(1 for u in ue if u['ziel_kandidaten']),
          textaufgaben_unnummeriert=textauf.get(f'{b}|{n}',None),
          einfuehrungsabschnitte=len(ef),einfuehrung_kennungen=[x['kennung'] for x in ef],einfuehrung_ids=[x['id'] for x in ef],einstiegsseite_vorhanden=bool(e.get('einstieg')))
        if b==1 and str(n) in lese:
            d['lesetext']=dict(seite=lese[str(n)]['seite'],titel=lese[str(n)]['titel'],textaufgaben=len(lese[str(n)]['textaufgaben']),wortangaben_anzahl=lese[str(n)]['wortangaben_anzahl'])
        if b==1 and n==25: d['seiten_wortangaben']=sorted(set(sw))
        lek.append(d)
bands={}
for b in (1,2,3):
    ls=[x for x in lek if x['band']==b]
    zw=[u for u in U if u['band']==b and 'abschnitt' in u]
    la=[u for u in U if u['band']==b and u['art']=='lektionsuebung']
    bands[str(b)]=dict(lektionen=len(ls),lernwoerter=sum(x['lernwoerter'] for x in ls),wendungen=sum(x['wendungen'] for x in ls),kastenzeilen=sum(x['kastenzeilen'] for x in ls),
      wortangaben_lektuere=sum(x['wortangaben_lektuere'] for x in ls),woerter_gesamt=sum(1 for w in W if w['band']==b),
      grammatikschritte=sum(x['anzahl_grammatikschritte'] for x in ls),lernziele_kann=sum(x['lernziele_kann'] for x in ls),
      kann_helfer=sum(1 for z in L if z['typ']=='kann' and z['band']==b and z['quelle']=='helfer'),kann_chatgpt=sum(1 for z in L if z['typ']=='kann' and z['band']==b and z['quelle']=='chatgpt'),
      wortschatz_ziele=sum(1 for z in L if z['typ']=='wortschatz' and z['band']==b),
      uebungen_lektionen=sum(x['uebungen'] for x in ls),uebungen_zwischenabschnitte=len(zw),uebungen_gesamt=sum(1 for u in U if u['band']==b),
      uebungen_lektionsuebung=len(la),uebungen_zwischen_uebung=sum(1 for u in U if u['band']==b and u['art']=='zwischen_uebung'),uebungen_sach_oder_textaufgabe=sum(1 for u in U if u['band']==b and u['art']=='sach_oder_textaufgabe'),
      lektionsuebungen_mit_ziel_kandidat=sum(1 for u in la if u['ziel_kandidaten']),lektionsuebungen_mit_schritt_kandidat=sum(1 for u in la if u['schritt_kandidaten']),
      zwischenabschnitte=len({u['abschnitt'] for u in zw}),einfuehrungen=sum(1 for x in EF if x['band']==b and x['typ']=='einfuehrung'),einstiege=sum(1 for x in EF if x['band']==b and x['typ']=='einstieg'),
      formentabellen=FORM[b][0],stammformenzeilen=FORM[b][1],formen_quelle=FORM[b][2])
dump(dict(lektionen=lek,baende=bands),'lektionen.json')

# ===== Neuladen + Prüfung gegen die Eingaben (aus den geschriebenen Dateien, unabhängig neu gerechnet)
W2=J(OUT+'/woerter.json'); L2=J(OUT+'/lernziele.json'); U2=J(OUT+'/uebungen.json'); K=J(OUT+'/lektionen.json'); EF2=J(OUT+'/einfuehrungen.json'); SG2=J(WORK+'/stichwort_gruppen_neu_gerechnet.json')
chk=[]
def C(n,a,b): chk.append((n,a,b))
v4=J(B+'/band1/wortschatz/band1_wortschatz_v4.json')
C('B1 Wortzeilen (v4)',sum(len(l['woerter']) for l in v4['lektionen']),sum(1 for w in W2 if w['band']==1))
for art in ('lernwort','wendung','kasten_stammform','wortangabe_lektuere'):
    C(f'B1 Wörter art={art} (v4)',sum(1 for l in v4['lektionen'] for w in l['woerter'] if w['art']==art),sum(1 for w in W2 if w['band']==1 and w['art']==art))
C('B1 L25 Wörter mit Seite',9,sum(1 for w in W2 if w['band']==1 and w['lektion']==25 and w.get('seite') in (144,146,147)))
for b in (2,3):
    v=J(f'{B}/band{b}/wortschatz/band{b}_wortschatz_v1.json')
    C(f'B{b} Wortzeilen (Eingabe) = Zeilen mit pos',sum(len(l['woerter']) for l in v['lektionen']),len({(w['lektion'],w['pos_im_buch']) for w in W2 if w['band']==b}))
w0={w['id']:w for w in J(OUT+'/alt_v0/woerter.json')}
F3F=('gehoert_zu','gehoert_zu_positionell','gehoert_zu_weitere','gehoert_zu_sicherheit','stichwort','formangaben','wortart_grob','lemma_id','kernwort_lemma_ids','entspricht_lemma_id')
F4IDS={'W-B3-L55-13','W-B3-L59-18','W-B3-L68-19','W-B3-L52-18','W-B3-L52-19','W-B3-L54-13','W-B3-L57-26','W-B3-L58-15','W-B3-L58-16','W-B3-L58-27','W-B3-L58-28','W-B3-L66-21','W-B3-L66-22'}  # Fassung 4 (Feinarbeit 6): 13 Einträge mit protokollierter Änderung
F4F=('buch_latein','buch_deutsch','bemerkung_bestand')
def ohne3(w): return {k:v for k,v in w.items() if k not in F3F and not (w['id'] in F4IDS and k in F4F)}
def ohne3_0(w): return {k:v for k,v in w.items() if k not in F3F}
C('B2/B3 Wörter unverändert gegenüber Fassung 0 (ohne die Felder, die Fassung 3 ändert/ergänzt: '+', '.join(F3F)+'; ohne buch_latein/buch_deutsch/bemerkung_bestand der 13 Einträge von Fassung 4)',sum(1 for w in w0.values() if w['band']>1),sum(1 for w in W2 if w['band']>1 and w['id'] in w0 and ohne3(w0[w['id']])==ohne3(w)))
C('B1 Wort-IDs und buch_latein/buch_deutsch gleich Fassung 0',sum(1 for w in w0.values() if w['band']==1),sum(1 for w in W2 if w['band']==1 and w['id'] in w0 and w0[w['id']]['buch_latein']==w['buch_latein'] and w0[w['id']]['buch_deutsch']==w['buch_deutsch']))
steps2=[s for s in L2 if s['typ']=='schritt']; kann2=[s for s in L2 if s['typ']=='kann']
for b,fs in ((1,['band1_grammatik_L01-12_neu.json','band1_grammatik_L13-24_neu.json']),(2,['band2_grammatik_L26-37_A.json','band2_grammatik_L38-50_A.json']),(3,['band3_grammatik_L51-59_A.json','band3_grammatik_L60-68_A.json'])):
    ds=[J(f'{B}/band{b}/grammatik/{f}') for f in fs]
    C(f'Schritte Band {b}',sum(len(d['eintraege']) for d in ds),sum(1 for s in steps2 if s['band']==b))
    C(f'Kann (Helfer/Hauptquelle) Band {b}',sum(len(e['kann']) for d in ds for e in d['eintraege']),sum(1 for z in kann2 if z['band']==b and z['quelle']=='helfer'))
    C(f'Formentabellen an Schritten Band {b}',sum(len(e.get('formen') or []) for d in ds for e in d['eintraege']),sum(len(s['formen']) for s in steps2 if s['band']==b))
    C(f'Buchbeispiele an Schritten Band {b}',sum(len(e.get('buchbeispiele_kurz') or []) for d in ds for e in d['eintraege']),sum(len(s['buchbeispiele']) for s in steps2 if s['band']==b))
    C(f'Regeltexte unverändert Band {b}',sum(1 for d in ds for e in d['eintraege']),sum(1 for s in steps2 if s['band']==b and s['regel'] in {e['regel'] for d in ds for e in d['eintraege']}))
# Band 2: ChatGPT-Ergänzung unabhängig nachgerechnet (Zuordnung + art fehlt)
H=[e for f in ('band2_grammatik_L26-37_A.json','band2_grammatik_L38-50_A.json') for e in J(f'{B}/band2/grammatik/{f}')['eintraege']]
G={(e['lektion'],e['schritt']):e for e in J(B+'/band2/grammatik/band2_grammatik_GPT.json')['eintraege']}
pr=J(B+'/band2/pruefung/band2_grammatik_G_gegen_H.json')['paare']; exp=0
for p in pr:
    h=[e for e in H if e['lektion']==p['lektion'] and e['schritt']==p['schritt_H'] and e['titel']==p['titel_H']]; assert len(h)==1
    ha={k['art'] for k in h[0]['kann']}; exp+=sum(1 for k in G[(p['lektion'],p['schritt_G'])]['kann'] if k['art'] not in ha)
C('B2 Kann aus ChatGPT ergänzt (art fehlt in Helferfassung)',exp,sum(1 for z in kann2 if z['band']==2 and z['quelle']=='chatgpt'))
C('B2 Schritte mit regel_zweitfassung',64,sum(1 for s in steps2 if s['band']==2 and 'regel_zweitfassung' in s))
C('B2 Schritte Geschafft mit ID …-GESCHAFFT(a/b)',11,sum(1 for s in steps2 if s['band']==2 and s['schritt']=='Geschafft' and re.search(r'-GESCHAFFT[ab]?$',s['id'])))
C('Anzahl_kann = Kann-Einträge je Schritt',sum(s['anzahl_kann'] for s in steps2),len(kann2))
C('B1 Lektionsübungen',227,sum(1 for u in U2 if u['band']==1 and u['art']=='lektionsuebung'))
u1=J(B+'/band1/aufgaben/band1_uebungen_v2.json'); C('B1 Lektionsübungen Eingabe (summe)',u1['summe'],sum(len(l['uebungen']) for l in u1['lektionen']))
C('B1 Zwischenabschnitt-Aufgaben (zwischen_uebung + sach_oder_textaufgabe)',sum(len(a['uebungen']) for a in E[1]['zwischenabschnitte']),sum(1 for u in U2 if u['band']==1 and u['art']!='lektionsuebung'))
C('B2 Übungen gesamt',278,sum(1 for u in U2 if u['band']==2))
C('B3 Übungen gesamt',195,sum(1 for u in U2 if u['band']==3))
C('Summe Lektionsübungen aus lektionen.json (B1)',227,sum(x['uebungen'] for x in K['lektionen'] if x['band']==1))
for b in (1,2,3):
    C(f'Einführungen Band {b} (Abschnitte der Eingabe)',sum(len(l['wortschatz_grammatik']) for l in E[b]['lektionen']),sum(1 for x in EF2 if x['band']==b and x['typ']=='einfuehrung'))
    C(f'Einstiege Band {b}',len(E[b]['lektionen']),sum(1 for x in EF2 if x['band']==b and x['typ']=='einstieg'))
# Stichwort-Gruppen neu gerechnet
g=collections.defaultdict(list)
for w in W2:
    if w['stichwort']: g[norm(w['stichwort'])].append(w['id'])
exp={k:sorted(v) for k,v in g.items() if len(v)>1}
got={x['stichwort']:sorted(m['wort_id'] for m in x['woerter']) for x in SG2}
C('Stichwort-Gruppen (neu gerechnet)',len(exp),len(got)); C('Stichwort-Gruppen identisch in Mitgliedern',True,exp==got)
# Referenzen
wid={w['id'] for w in W2}; lid={z['id'] for z in L2}; sid={s['id'] for s in steps2}
C('IDs eindeutig (woerter/lernziele/uebungen/einfuehrungen)',True,all(len({x['id'] for x in d})==len(d) for d in (W2,L2,U2,EF2)))
C('gehoert_zu verweist auf vorhandene Wort-ID',0,sum(1 for w in W2 if w['gehoert_zu'] and w['gehoert_zu'] not in wid))
C('schritt_kandidaten/ziel_kandidaten verweisen auf vorhandene IDs',0,sum(1 for u in U2 for x in u['schritt_kandidaten'] if x not in sid)+sum(1 for u in U2 for x in u['ziel_kandidaten'] if x not in lid))
C('Einführungen schritt_kandidaten vorhanden',0,sum(1 for x in EF2 if x['typ']=='einfuehrung' for y in x['schritt_kandidaten'] if y not in sid))
C('Kann.schritt_id vorhanden',0,sum(1 for z in kann2 if z['schritt_id'] not in sid))
ok=all(a==b for _,a,b in chk)
print(ok); [print(('OK ' if a==b else 'ABWEICHUNG ')+str(c)+f': Eingabe/erwartet {a} / Bestand {b}') for c,a,b in chk]
json.dump(chk,open(WORK+'/zwischen_chk.json','w'),ensure_ascii=False)
