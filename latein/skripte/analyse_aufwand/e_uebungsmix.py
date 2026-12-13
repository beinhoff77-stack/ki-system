# -*- coding: utf-8 -*-
"""Teil E: Uebungsmix und Luecken. Schreibt out_e.json"""
import sys; sys.path.insert(0,'/home/claude/skripte/analyse_aufwand')
from common import *
UE=uebungen_mit_lektion(); LZ=jl('bestand/lernziele.json'); zs={x['id']:x for x in LZ}
W={x['g_id']:x for x in jl('plan/wichtigkeit_grammatik_v2.json')['schritte']}
GRP={'form_bilden':'bilden','form_erkennen':'erkennen','uebersetzen_lat_de':'uebersetzen lat->dt','uebersetzen_de_lat':'uebersetzen dt->lat',
     'wortschatz_abrufen':'Wortschatz','wortbildung':'Wortschatz','satz_analysieren':'Satzanalyse'}
def grp(u):
    z=u['zuordnung']
    if not z: return 'ohne Zuordnung (Sach-/Textaufgabe)'
    return GRP.get(z['faehigkeit'],'Text/Sach/Sonstiges')
GL=['bilden','erkennen','uebersetzen lat->dt','uebersetzen dt->lat','Wortschatz','Satzanalyse','Text/Sach/Sonstiges','ohne Zuordnung (Sach-/Textaufgabe)']
fz=collections.Counter(); je_lek={k:collections.Counter() for k in range(0,69)}
for u in UE:
    g=grp(u); fz[g]+=1; je_lek[u['lek'] if u['lek'] is not None else 0][g]+=1
fein=collections.Counter((u['zuordnung'] or {}).get('faehigkeit','(keine)') for u in UE)
lek_rows=[]
for k in range(0,69):
    c=je_lek[k]; n=sum(c.values())
    lek_rows.append({'lektion':k,'band':band_of(k) if k else 1,'gesamt':n,**{g:c.get(g,0) for g in GL}})
band_rows={}
for b,(a,z) in {1:(1,25),2:(26,50),3:(51,68)}.items():
    c=collections.Counter()
    for k in range(a,z+1): c.update(je_lek[k])
    if b==1: c.update(je_lek[0])
    band_rows[b]={'gesamt':sum(c.values()),**{g:c.get(g,0) for g in GL}}
# Ziel -> Uebungen
ziel_ue=collections.defaultdict(list)
for u in UE:
    z=u['zuordnung']
    if z:
        for zid in z['ziele_zugeordnet']: ziel_ue[zid].append(u)
def ist_bilden(u):
    z=u['zuordnung']; 
    return bool(z) and (z['faehigkeit']=='form_bilden' or 'bilden' in u['loesungsart'].lower())
def ist_uebers(u):
    z=u['zuordnung']
    return bool(z) and (z['faehigkeit'] in('uebersetzen_lat_de','uebersetzen_de_lat') or 'übersetzen' in u['loesungsart'].lower())
def luecken(art,test):
    keine=[];ohne=[]
    for z in LZ:
        if z['typ']!='kann' or z['art']!=art: continue
        us=ziel_ue.get(z['id'],[])
        rec={'ziel':z['id'],'schritt':z['schritt_id'],'lektion':z['lektion'],'text':z['text'],'uebungen':len(us)}
        if not us: keine.append(rec)
        elif not any(test(u) for u in us): ohne.append(rec)
    return keine,ohne
bk,bo=luecken('bilden',ist_bilden)
# weite Fassung: nur 'form_bilden' (Fähigkeit)
def nur_fb(u): return bool(u['zuordnung']) and u['zuordnung']['faehigkeit']=='form_bilden'
bk2,bo2=luecken('bilden',nur_fb)
tk,to=luecken('uebersetzen',ist_uebers)
def je_schritt(lst):
    d=collections.defaultdict(list)
    for r in lst: d[r['schritt']].append(r)
    out=[]
    for s,rs in d.items():
        w=W.get(s,{})
        out.append({'schritt':s,'lektion':rs[0]['lektion'],'titel':zs[s]['titel'],'stufe_v2':w.get('stufe_v2'),'zielstufe_v2':w.get('zielstufe_v2'),'tragfaehigkeit':w.get('tragfaehigkeit'),'ziele':[r['text'] for r in rs],'ziel_ids':[r['ziel'] for r in rs]})
    return sorted(out,key=lambda x:(x['lektion'],x['schritt']))
tot_b=sum(1 for z in LZ if z['typ']=='kann' and z['art']=='bilden'); tot_u=sum(1 for z in LZ if z['typ']=='kann' and z['art']=='uebersetzen')
def anteil_aktiv(lst):
    xs=je_schritt(lst); return sum(1 for x in xs if x['zielstufe_v2']=='aktiv bilden')
out={'faehigkeit_fein':dict(fein),'gruppen_gesamt':{g:fz.get(g,0) for g in GL},'uebungen_gesamt':len(UE),'je_lektion':lek_rows,'je_band':band_rows,
     'bilden':{'ziele_gesamt':tot_b,'ohne_jede_uebung':len(bk),'mit_uebung_aber_ohne_bilde_uebung':len(bo),'zusammen':len(bk)+len(bo),
               'streng_nur_faehigkeit_form_bilden':{'ohne_jede':len(bk2),'ohne_bilde':len(bo2),'zusammen':len(bk2)+len(bo2)},
               'schritte_betroffen':len(je_schritt(bk+bo)),'schritte_betroffen_zielstufe_aktiv_bilden':anteil_aktiv(bk+bo),
               'liste_ohne_jede':je_schritt(bk),'liste_ohne_bilde':je_schritt(bo)},
     'uebersetzen':{'ziele_gesamt':tot_u,'ohne_jede_uebung':len(tk),'mit_uebung_aber_ohne_uebersetzung':len(to),'zusammen':len(tk)+len(to),
                    'schritte_betroffen':len(je_schritt(tk+to)),'liste_ohne_jede':je_schritt(tk),'liste_ohne_uebersetzung':je_schritt(to)},
     'zuordnung_unsicher':{'mittel':sum(1 for u in UE if u['zuordnung'] and u['zuordnung']['sicherheit']=='mittel'),'nicht_zugeordnet':sum(1 for u in UE if u['zuordnung'] and u['zuordnung']['sicherheit']=='nicht_zugeordnet')}}
sj(out,OUT+'out_e.json')
print(out['gruppen_gesamt'],out['je_band'])
print({k:v for k,v in out['bilden'].items() if not k.startswith('liste')})
print({k:v for k,v in out['uebersetzen'].items() if not k.startswith('liste')})
print(out['zuordnung_unsicher'],fein)
