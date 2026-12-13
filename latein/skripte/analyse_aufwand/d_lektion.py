# -*- coding: utf-8 -*-
"""Teil D: Last je Lektion. Liest out_a.json, out_c.json; schreibt out_d.json"""
import sys, csv; sys.path.insert(0,'/home/claude/skripte/analyse_aufwand')
from common import *
A=json.load(open(OUT+'out_a.json'))
LZ=jl('bestand/lernziele.json')
steps=[x for x in LZ if x['typ']=='schritt']; kann=[x for x in LZ if x['typ']=='kann']
NIV={int(r['Lektion']):r for r in csv.DictReader(open(B+'bestand/niveau_je_lektion.csv',encoding='utf-8'),delimiter=';')}
# Formen-Zellen
COL0_FORM={'Formen','Form','Lateinisch','Latein','Infinitiv','Verb','Partizip','Adjektiv','Stamm','Präsensstamm','Perfektstamm','u-Perfekt','Basisteil (Wortstock)','a-Deklination','Deklination'}
SKIP_COL={'','deutsch','bedeutung','funktion','sinnrichtung','beispiel','übersetzung'}
def zellen(tab):
    if tab['titel'].lower().startswith('beispiel'): return 0
    sp=tab['spalten']; n=0
    for row in tab['zeilen']:
        for j,c in enumerate(row):
            if not c.strip() or c.strip().startswith('(Bedeutung)'): continue
            h=sp[j].strip() if j<len(sp) else ''
            if j==0 and h not in COL0_FORM: continue
            if j>0 and h.lower() in SKIP_COL: continue
            n+=1
    return n
stp={}
for s in steps:
    stp[s['id']]={'art':s['art_des_schritts'],'zellen':sum(zellen(t) for t in s['formen']),'lek':s['lektion']}
lek=range(1,69)
rows=[]
for k in lek:
    ws=[x for x in A if x['lektion']==k]
    st=[v for v in stp.values() if v['lek']==k]
    f=[v for v in st if v['art']=='formenlehre']; sa=[v for v in st if v['art']=='satzlehre']
    n=NIV[k]
    def num(x):
        try: return float(x.replace(',','.'))
        except: return None
    row={'lektion':k,'band':band_of(k),
      'neue_woerter':len(ws),'lernlast_ersteinfuehrung':sum(x['merkeinheiten'] for x in ws),
      'lernlast_zeitlich':sum(x['last_nach_lektion'].get(str(k),0) for x in A),
      'schritte_alle':len(st),'schritte_formenlehre':len(f),'schritte_satzlehre':len(sa),'schritte_uebersicht_wiederholung':len(st)-len(f)-len(sa),
      'formen_zellen':sum(v['zellen'] for v in f),'formen_zellen_alle_schritte':sum(v['zellen'] for v in st),
      'kann_bilden':sum(1 for z in kann if z['lektion']==k and z['art']=='bilden'),
      'kann_gesamt':sum(1 for z in kann if z['lektion']==k),
      'woerter_haupttext':num(n['Wörter Haupttext']),'saetze':num(n['Sätze']),'woerter_je_satz':num(n['Wörter je Satz']),'laengster_satz':num(n['längster Satz']),
      'titel':n['Titel Haupttext']}
    row['lernlast_mittel_je_wort']=round(row['lernlast_ersteinfuehrung']/row['neue_woerter'],2) if row['neue_woerter'] else None
    rows.append(row)
# Lastwert: z-Werte gleich gewichtet
TEIL=[('lernlast_zeitlich','Lernlast Wortschatz (Merkeinheiten, zeitlich verteilt)'),('formen_zellen','neue Formen-Zellen (Formenlehre)'),('schritte_satzlehre','neue Satzlehre-Schritte'),
      ('kann_bilden','neue Kann-Ziele "bilden"'),('woerter_je_satz','Wörter je Satz (Haupttext)'),('laengster_satz','längster Satz (Wörter)')]
import statistics
stat={}
for k,_ in TEIL:
    vals=[r[k] for r in rows if r[k] is not None]
    stat[k]=(statistics.mean(vals),statistics.pstdev(vals))
for r in rows:
    zs=[]
    for k,_ in TEIL:
        m,sd=stat[k]; v=r[k]
        z=(v-m)/sd if (v is not None and sd) else 0.0
        r['z_'+k]=round(z,2); zs.append(z)
    r['lastwert']=round(sum(zs)/len(zs),3)
    r['lastwert_ohne_textmasse']=round(sum(zs[:4])/4,3)
srt=sorted(rows,key=lambda r:-r['lastwert'])
q=sorted(r['lastwert'] for r in rows)
p75=q[int(0.75*len(q))]
for r in rows: r['schwer']=r['lastwert']>=p75
paare=[(rows[i]['lektion'],rows[i+1]['lektion']) for i in range(len(rows)-1) if rows[i]['schwer'] and rows[i+1]['schwer']]
# Laeufe schwerer Lektionen
laeufe=[];cur=[]
for r in rows:
    if r['schwer']: cur.append(r['lektion'])
    else:
        if len(cur)>=2: laeufe.append(cur)
        cur=[]
if len(cur)>=2: laeufe.append(cur)
# Korrelationen der Teilgroessen
def corr(a,b):
    xs=[(r[a],r[b]) for r in rows if r[a] is not None and r[b] is not None]
    mx=statistics.mean(x for x,_ in xs); my=statistics.mean(y for _,y in xs)
    sx=sum((x-mx)**2 for x,_ in xs)**.5; sy=sum((y-my)**2 for _,y in xs)**.5
    return round(sum((x-mx)*(y-my) for x,y in xs)/(sx*sy),2) if sx and sy else None
cor={f'{a}~{b}':corr(a,b) for i,(a,_) in enumerate(TEIL) for (b,_) in TEIL[i+1:]}
band={}
for b in (1,2,3):
    rr=[r for r in rows if r['band']==b]
    band[b]={'lektionen':len(rr),'neue_woerter':sum(r['neue_woerter'] for r in rr),'lernlast_zeitlich':sum(r['lernlast_zeitlich'] for r in rr),
             'lernlast_mittel_je_lektion':round(statistics.mean(r['lernlast_zeitlich'] for r in rr),1),'formen_zellen':sum(r['formen_zellen'] for r in rr),
             'schritte_neu':sum(r['schritte_formenlehre']+r['schritte_satzlehre'] for r in rr),'kann_bilden':sum(r['kann_bilden'] for r in rr),'lastwert_mittel':round(statistics.mean(r['lastwert'] for r in rr),2)}
srt2=sorted(rows,key=lambda r:-r['lastwert_ohne_textmasse'])
out={'schwerste10_ohne_textmasse':[r['lektion'] for r in srt2[:10]],'lektionen':rows,'teilgroessen':[{'feld':k,'name':n,'mittel':round(stat[k][0],2),'sd':round(stat[k][1],2)} for k,n in TEIL],'schwerste10':[r['lektion'] for r in srt[:10]],'leichteste10':[r['lektion'] for r in srt[::-1][:10]],
     'schwelle_schwer_p75':p75,'schwere_paare':paare,'schwere_laeufe':laeufe,'korrelationen':cor,'je_band':band,
     'summen':{'lernlast_ersteinfuehrung':sum(r['lernlast_ersteinfuehrung'] for r in rows),'lernlast_zeitlich':sum(r['lernlast_zeitlich'] for r in rows)}}
sj(out,OUT+'out_d.json')
print(out['summen'],p75,out['schwerste10'],out['leichteste10'],paare,laeufe)
for r in rows[:68]: print(r['lektion'],r['neue_woerter'],r['lernlast_ersteinfuehrung'],r['lernlast_zeitlich'],r['schritte_formenlehre'],r['schritte_satzlehre'],r['formen_zellen'],r['kann_bilden'],r['woerter_je_satz'],r['laengster_satz'],r['lastwert'])
