# -*- coding: utf-8 -*-
"""Teil C: Engpaesse der Grammatik. Liest graph_aufwand.json; schreibt out_c.json"""
import sys; sys.path.insert(0,'/home/claude/skripte/analyse_aufwand')
from common import *
G=json.load(open(OUT+'graph_aufwand.json'))
LZ=jl('bestand/lernziele.json')
steps=[x for x in LZ if x['typ']=='schritt']; ids=[s['id'] for s in steps]; by={s['id']:s for s in steps}
pos={i:k for k,i in enumerate(ids)}
W={x['g_id']:x for x in jl('plan/wichtigkeit_grammatik_v2.json')['schritte']}
neu=lambda i: by[i]['art_des_schritts'] in('formenlehre','satzlehre')
# Kanten (nur auf frueher stehende Schritte -> DAG)
pre={i:[] for i in ids}; verworfen=[]
for i,kn in G['knoten'].items():
    for p,art in kn['voraussetzt'].items():
        if pos[p]<pos[i]: pre[i].append((p,art))
        else: verworfen.append((i,p))
suc=collections.defaultdict(list)
for i,ps in pre.items():
    for p,_ in ps: suc[p].append(i)
# Tiefe (laengste Kette bis hierher) und Vorgaenger
dp={}; back={}
for i in ids:   # ids in Buchreihenfolge = topologisch
    best=0; b=None
    for p,_ in pre[i]:
        if dp[p]>best: best=dp[p]; b=p
    dp[i]=best+1; back[i]=b
# laengste Folgekette ab hier (vorwaerts)
fw={}
for i in reversed(ids):
    fw[i]=1+max([fw[s] for s in suc[i]],default=0)
def desc(i):
    seen=set(); st=[i]
    while st:
        x=st.pop()
        for y in suc.get(x,()):
            if y not in seen: seen.add(y); st.append(y)
    return seen
def anc(i):
    seen=set(); st=[i]
    while st:
        x=st.pop()
        for y,_ in pre[x]:
            if y not in seen: seen.add(y); st.append(y)
    return seen
# Uebungen je Schritt
UE=uebungen_mit_lektion(); zs=schritt_von_ziel()
ue_je_schritt=collections.defaultdict(lambda: collections.defaultdict(set))
for u in UE:
    z=u['zuordnung']
    if not z: continue
    stp=set()
    for zid in z['ziele_zugeordnet']:
        k=zs.get(zid)
        if k and k['typ']=='kann': stp.add(k['schritt_id'])
    for sid in stp:
        e=ue_je_schritt[sid]; e['alle'].add(u['id'])
        if u['lek'] is not None:
            if u['lek']>by[sid]['lektion']: 
                e['spaeter'].add(u['id'])
                if z['sicherheit']=='hoch': e['spaeter_hoch'].add(u['id'])
            elif u['lek']==by[sid]['lektion']: e['gleich'].add(u['id'])
            else: e['frueher'].add(u['id'])
metr={}
for i in ids:
    d=desc(i); a=anc(i); e=ue_je_schritt.get(i,{})
    w=W.get(i,{})
    metr[i]={'id':i,'band':by[i]['band'],'lektion':by[i]['lektion'],'titel':by[i]['titel'],'art':by[i]['art_des_schritts'],
      'stufe_v2':w.get('stufe_v2'),'zielstufe_v2':w.get('zielstufe_v2'),'tragfaehigkeit_datei':w.get('tragfaehigkeit'),'textvorkommen':w.get('textvorkommen'),
      'direkt_abhaengige':len(suc.get(i,[])),'direkt_abhaengige_neustoff':sum(1 for s in suc.get(i,[]) if neu(s)),
      'abhaengige_gesamt':len(d),'abhaengige_neustoff':sum(1 for s in d if neu(s)),
      'voraussetzungen_direkt':len(pre[i]),'voraussetzungen_gesamt':len(a),'kette_bis_hier':dp[i],'laengste_folgekette':fw[i],
      'uebungen_gesamt':len(e.get('alle',())) if e else 0,'uebungen_gleiche_lektion':len(e.get('gleich',())) if e else 0,
      'uebungen_spaeter':len(e.get('spaeter',())) if e else 0,'uebungen_spaeter_hoch':len(e.get('spaeter_hoch',())) if e else 0}
neustoff=[i for i in ids if neu(i)]
top20=sorted(neustoff,key=lambda i:(-metr[i]['abhaengige_neustoff'],-metr[i]['direkt_abhaengige_neustoff'],pos[i]))[:20]
top20_direkt=sorted(neustoff,key=lambda i:(-metr[i]['direkt_abhaengige_neustoff'],-metr[i]['abhaengige_neustoff'],pos[i]))[:20]
# Abgleich mit tragfaehigkeit der Datei
diff=[(i,metr[i]['abhaengige_neustoff'],metr[i]['tragfaehigkeit_datei']) for i in neustoff if metr[i]['tragfaehigkeit_datei'] is not None and metr[i]['abhaengige_neustoff']!=metr[i]['tragfaehigkeit_datei']]
# Ketten
def chain(i):
    c=[]; x=i
    while x: c.append(x); x=back[x]
    return list(reversed(c))
ZIELE=['G-B2-L43-GS','G-B2-L38-G1S','G-B2-L39-G1S','G-B2-L47-G2S','G-B3-L65-G2S','G-B3-L63-G1S','G-B3-L58-G2F']
ketten=[]
for t in ZIELE:
    c=chain(t); a=anc(t)
    ketten.append({'ziel':t,'titel':by[t]['titel'],'laenge':len(c),'voraussetzungen_gesamt':len(a),
                   'kette':[{'id':x,'lektion':by[x]['lektion'],'titel':by[x]['titel'],'stufe_v2':metr[x]['stufe_v2']} for x in c]})
# laengste Ketten insgesamt
laengste=sorted(ids,key=lambda i:-dp[i])[:10]
laengste_out=[{'ziel':i,'titel':by[i]['titel'],'laenge':dp[i],'lektion':by[i]['lektion']} for i in laengste]
# Vergessensgefahr
def risk(i):
    m=metr[i]
    return m['art'] in('formenlehre','satzlehre')
gef=[]
for i in neustoff:
    m=metr[i]
    if m['abhaengige_neustoff']>=3 or m['stufe_v2']==1:
        if m['uebungen_spaeter']<=1: gef.append(m)
gef.sort(key=lambda m:(m['uebungen_spaeter'],-m['abhaengige_neustoff'],-(m['textvorkommen'] or 0)))
sp_verteil=collections.Counter(min(metr[i]['uebungen_spaeter'],5) for i in neustoff)
aufl={'angaben_gesamt':sum(len(s['voraussetzungen']) for s in steps),'kanten':sum(len(v['voraussetzt']) for v in G['knoten'].values()),
      'explizit':sum(1 for v in G['knoten'].values() for a in v['voraussetzt'].values() if a=='explizit'),
      'stichwort':sum(1 for v in G['knoten'].values() for a in v['voraussetzt'].values() if a=='stichwort'),
      'nicht_aufloesbar':G['unaufgeloest'],'verweise_auf_uebungen_tabellen':G['verweise'],'nach_vorn_oder_selbst_verworfen':G['rueckwaerts'],
      'kanten_im_dag_verworfen_wegen_reihenfolge':verworfen,'schritte_ohne_voraussetzung':sum(1 for i in ids if not pre[i]),'schritte_ohne_abhaengige':sum(1 for i in ids if not suc.get(i))}
out={'aufloesung':aufl,'metriken':metr,'top20_abhaengige':top20,'top20_direkt':top20_direkt,'ketten':ketten,'laengste_ketten':laengste_out,
     'vergessensgefahr':gef,'uebungen_spaeter_verteilung_neustoff':dict(sp_verteil),'abweichung_tragfaehigkeit_datei':diff,'neustoff_anzahl':len(neustoff)}
sj(out,OUT+'out_c.json')
print(aufl['angaben_gesamt'],aufl['kanten'],len(diff),len(gef),sp_verteil)
for i in top20: m=metr[i]; print(i,m['abhaengige_neustoff'],m['direkt_abhaengige_neustoff'],m['laengste_folgekette'],m['stufe_v2'],m['titel'][:50])
for k in ketten: print(k['ziel'],k['laenge'],k['voraussetzungen_gesamt'])
print(laengste_out[:3])
