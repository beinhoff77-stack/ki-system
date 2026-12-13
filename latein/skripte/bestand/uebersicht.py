import json, re, unicodedata, collections, os
B='/home/claude/latein'; OUT=B+'/bestand'
def J(p): return json.load(open(p,encoding='utf-8'))
def dump(o,n): json.dump(o,open(f'{OUT}/{n}','w',encoding='utf-8'),ensure_ascii=False,indent=1)
def norm(s):
    s=unicodedata.normalize('NFD',s); return ''.join(c for c in s if not unicodedata.combining(c)).lower().strip()
W=J(OUT+'/woerter.json'); L=J(OUT+'/lernziele.json'); U=J(OUT+'/uebungen.json')
E={b:J(f'{B}/band{b}/aufgaben/band{b}_einstieg_wg.json') for b in (1,2,3)}
F1=J(B+'/band1/formen/band1_formen_buch_konsens.json'); F2=J(B+'/band2/formen/band2_formentabellen_buch_A.json'); F3=J(B+'/band3/formen/band3_formentabellen_buch_A.json')
FORM={1:(len(F1['tabellen']),len(F1['stammformen']),'band1/formen/band1_formen_buch_konsens.json'),2:(len(F2['tabellen']),len(F2['stammformen']),'band2/formen/band2_formentabellen_buch_A.json'),3:(len(F3['tabellen']),len(F3['stammformen']),'band3/formen/band3_formentabellen_buch_A.json')}
textauf=json.load(open('/tmp/textauf.json'))
lek=[]; 
for b in (1,2,3):
    for e in E[b]['lektionen']:
        n=e['nr']
        ws=[w for w in W if w['band']==b and w['lektion']==n]
        c=collections.Counter(w['art'] for w in ws)
        st=[s for s in L if s['typ']=='schritt' and s['band']==b and s['lektion']==n]
        kz=[s for s in L if s['typ']=='kann' and s['band']==b and s['lektion']==n]
        ue=[u for u in U if u['band']==b and u.get('lektion')==n]
        lek.append(dict(band=b,lektion=n,startseite=e['seite_einstieg'],seite_wortschatz_grammatik=e['seite_wg'],
          seite_wortschatzliste=(ws[0].get('seite') if ws else None),
          lernwoerter=c['lernwort'],wendungen=c['wendung'],kastenzeilen=c['kasten_stammform'],wortangaben_lektuere=c['wortangabe_lektuere'],
          grammatikschritte=[s['id'] for s in st],anzahl_grammatikschritte=len(st),lernziele=len(kz)+(1 if any(x['id']==f'Z-B{b}-L{n:02d}-W' for x in L) else 0),
          lernziele_kann=len(kz),uebungen=len(ue),textaufgaben_unnummeriert=textauf.get(f'{b}|{n}',None),
          einfuehrungsabschnitte=len(e.get('wortschatz_grammatik',[])),einfuehrung_kennungen=[x['kennung'] for x in e.get('wortschatz_grammatik',[])],einstiegsseite_vorhanden=bool(e.get('einstieg'))))
bands={}
for b in (1,2,3):
    ls=[x for x in lek if x['band']==b]
    zw=[u for u in U if u['band']==b and 'abschnitt' in u]
    bands[str(b)]=dict(lektionen=len(ls),lernwoerter=sum(x['lernwoerter'] for x in ls),wendungen=sum(x['wendungen'] for x in ls),kastenzeilen=sum(x['kastenzeilen'] for x in ls),
      wortangaben_lektuere=sum(x['wortangaben_lektuere'] for x in ls),woerter_gesamt=sum(1 for w in W if w['band']==b),
      grammatikschritte=sum(x['anzahl_grammatikschritte'] for x in ls),lernziele_kann=sum(x['lernziele_kann'] for x in ls),
      wortschatz_ziele=sum(1 for z in L if z['typ']=='wortschatz' and z['band']==b),
      uebungen_lektionen=sum(x['uebungen'] for x in ls),uebungen_zwischenabschnitte=len(zw),uebungen_gesamt=sum(1 for u in U if u['band']==b),
      zwischenabschnitte=len({u['abschnitt'] for u in zw}),einfuehrungsabschnitte=sum(x['einfuehrungsabschnitte'] for x in ls),
      formentabellen=FORM[b][0],stammformenzeilen=FORM[b][1],formen_quelle=FORM[b][2])
dump(dict(lektionen=lek,baende=bands),'lektionen.json')

# ===== reload + checks
W2=J(OUT+'/woerter.json'); L2=J(OUT+'/lernziele.json'); U2=J(OUT+'/uebungen.json'); K=J(OUT+'/lektionen.json')
assert len(W2)==len(W) and len(L2)==len(L) and len(U2)==len(U)
chk=[]
v1=J(B+'/band1/wortschatz/band1_wortschatz_v3.json'); chk.append(('B1 Vokabelzeilen',sum(len(l['wortschatz']) for l in v1['lektionen']),sum(1 for w in W2 if w['band']==1)))
for b in (2,3):
    v=J(f'{B}/band{b}/wortschatz/band{b}_wortschatz_v1.json')
    chk.append((f'B{b} Vokabelzeilen (Eingabe) = Zeilen mit pos',sum(len(l['woerter']) for l in v['lektionen']),len({(w['lektion'],w['pos_im_buch']) for w in W2 if w['band']==b})))
    chk.append((f'B{b} Wörter = Zeilen + Wendungen aus Zeilen',None,sum(1 for w in W2 if w['band']==b)))
g=0
for f in ['band1/grammatik/band1_grammatik_L01-12_neu.json','band1/grammatik/band1_grammatik_L13-24_neu.json','band2/grammatik/band2_grammatik_GPT.json','band3/grammatik/band3_grammatik_L51-59_A.json','band3/grammatik/band3_grammatik_L60-68_A.json']:
    d=J(f'{B}/{f}'); chk.append((f'Schritte {os.path.basename(f)}',len(d['eintraege']),sum(1 for s in L2 if s['typ']=='schritt' and s['quelle']==os.path.basename(f))))
    chk.append((f'Kann {os.path.basename(f)}',sum(len(e['kann']) for e in d['eintraege']),sum(1 for s in L2 if s['typ']=='kann' and s['quelle']==os.path.basename(f))))
chk.append(('B1 Übungen Lektionen',227,sum(1 for u in U2 if u['band']==1 and 'lektion' in u)))
chk.append(('B1 Übungen Zwischenabschnitte',sum(len(a['uebungen']) for a in E[1]['zwischenabschnitte']),sum(1 for u in U2 if u['band']==1 and 'abschnitt' in u)))
chk.append(('B2 Übungen gesamt (Eingabe summe)',278,sum(1 for u in U2 if u['band']==2)))
chk.append(('B3 Übungen gesamt (Eingabe summe)',195,sum(1 for u in U2 if u['band']==3)))
chk.append(('B1 Summe Lektionen-Übungen aus lektionen.json',227,sum(x['uebungen'] for x in K['lektionen'] if x['band']==1)))
ok=all(a==b for _,a,b in chk if a is not None)
print(ok); [print(c) for c in chk]
json.dump(chk,open('/tmp/chk.json','w'))
