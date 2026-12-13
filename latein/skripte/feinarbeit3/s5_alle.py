import json,re
from collections import Counter,defaultdict
D='/home/claude/skripte/feinarbeit3/'
exec(open(D+'s1_stichprobe.py').read().split('# Italien')[0])
def ob(e):
    if e['art']!='lektionsuebung' and 'Italien' in e['abschnitt']: return 24
    return obergrenze(e)
zm_={x['id']:x for x in l}
res={}
# a) spätere Lektionen / anderes Band
spaet=[];anderband=[];unbek=[]
for x in z:
    e=um[x['uebung_id']];o=ob(e)
    for g in x['ziele_zugeordnet']:
        if g not in zm_: unbek.append((e['id'],g));continue
        gz=zm_[g]
        if gz['band']!=e['band']: anderband.append((e['id'],g))
        elif gz['lektion']>o: spaet.append((e['id'],g,o,gz['lektion']))
print('spaet',len(spaet),spaet[:20]);print('anderband',len(anderband),anderband[:20]);print('unbekannt',unbek)
# b) Randkennung
rk=[x for x in z if x['quelle_zuordnung']=='randkennung']
bad=[]
for x in rk:
    e=um[x['uebung_id']];k=set(e['ziel_kandidaten'])
    f=[g for g in x['ziele_zugeordnet'] if g not in k]
    if f: bad.append((e['id'],e['symbole_roh'],e['schritt_kandidaten'],x['ziele_zugeordnet'],f))
print('randkennung',len(rk),'abweichend',len(bad))
for b in bad: print(b)
# Übungen mit Kandidaten, aber quelle fachlich
fk=[x for x in z if x['quelle_zuordnung']=='fachlich' and um[x['uebung_id']]['ziel_kandidaten']]
print('fachlich trotz Kandidaten',len(fk))
nok=[x for x in fk if not set(x['ziele_zugeordnet'])&set(um[x['uebung_id']]['ziel_kandidaten'])]
print('davon ohne Schnittmenge mit Kandidaten',len(nok))
for x in nok[:40]:
    e=um[x['uebung_id']];print(' ',e['id'],e['symbole_roh'],[c[5:] for c in e['ziel_kandidaten']][:6],'->',[c[5:] for c in x['ziele_zugeordnet']])
# c) Verteilung
c=Counter(len(x['ziele_zugeordnet']) for x in z);print('Verteilung',sorted(c.items()))
print(Counter((x['sicherheit'],len(x['ziele_zugeordnet'])) for x in z))
json.dump({'spaet':spaet,'anderband':anderband,'rk_bad':bad,'fachlich_ohne_schnitt':[x['uebung_id'] for x in nok],'verteilung':sorted(c.items())},open(D+'alle_pruefung.json','w'),ensure_ascii=False,indent=1)
