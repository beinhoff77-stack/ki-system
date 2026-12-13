import json, re, sys, collections
sys.path.insert(0,'/home/claude/skripte/feinarbeit4')
exec(open('/home/claude/skripte/feinarbeit4/s2_bauen.py').read().split("new={}")[0])   # U, GOALS, bound, old, order
V2=json.load(open('/home/claude/skripte/feinarbeit4/arbeit/zuordnung_v2.json'))
new={z['uebung_id']:z for z in V2['zuordnungen']}
res=[]
def chk(name,ok,info=''): res.append((name,ok,info)); print(('OK   ' if ok else 'FEHLER'),name,info)
chk('779 Einträge',len(new)==779 and len(V2['zuordnungen'])==779)
chk('alle ids aus Fassung 1',set(new)==set(old))
bad=[(i,g) for i,e in new.items() for g in e['ziele_zugeordnet'] if g not in GOALS]
chk('alle Ziel-IDs in lernziele.json',not bad,str(bad[:5]))
late=[]
for i,e in new.items():
    bd=bound(i)
    for g in e['ziele_zugeordnet']:
        if lesson_of(g)>bd: late.append((i,g,bd))
    wb=e.get('wortschatz_bereich')
    if wb and (U[i]['band'],wb[1])>bd: late.append((i,'wb',wb,bd))
chk('kein Ziel aus späterer Lektion',not late,str(late[:5]))
miss=[(i,g) for i,e in old.items() if e['quelle_zuordnung']=='randkennung' for g in e['ziele_zugeordnet'] if g not in new[i]['ziele_zugeordnet']]
chk('Randkennungs-Ziele erhalten',not miss,str(miss[:5]))
chk('max. 5 Ziele je Übung',max(len(e['ziele_zugeordnet']) for e in new.values())<=5)
chk('keine Dubletten',all(len(set(e['ziele_zugeordnet']))==len(e['ziele_zugeordnet']) for e in new.values()))
chk('sicherheit-Werte',set(e['sicherheit'] for e in new.values())<={'hoch','mittel','nicht_zugeordnet'})
GR={'kultur_oder_sachwissen','methode','freies_schreiben_sprechen','beschreibung_zu_duenn','ziel_fehlt_im_bestand','sonstiges'}
chk('grund_ohne_ziel gültig und nur bei nicht_zugeordnet',all((e['sicherheit']=='nicht_zugeordnet')==('grund_ohne_ziel' in e) and e.get('grund_ohne_ziel','sonstiges') in GR for e in new.values()))
chk('stand-Feld überall',all(e.get('stand') in ('fassung1','nachbesserung_11_12') for e in new.values()))
chk('unveränderte Einträge identisch zu Fassung 1',all({k:v for k,v in new[i].items() if k!='stand'}==old[i] for i in new if new[i]['stand']=='fassung1'))
# wortschatz_bereich nur mit W im Band
# Diff
changed=[i for i in order if new[i]['stand']!='fassung1']
oldlinks={(i,g) for i,e in old.items() for g in e['ziele_zugeordnet']}
newlinks={(i,g) for i,e in new.items() for g in e['ziele_zugeordnet']}
D={'geaendert':len(changed),'verkn_alt':len(oldlinks),'verkn_neu':len(newlinks),'hinzu':len(newlinks-oldlinks),'weg':len(oldlinks-newlinks),
   'bereich':sum(1 for e in new.values() if e.get('wortschatz_bereich'))}
print(D)
def covered(Z):
    s=set()
    for i,e in Z.items():
        s|=set(e['ziele_zugeordnet'])
        wb=e.get('wortschatz_bereich')
        if wb:
            for l in range(wb[0],wb[1]+1): s.add('Z-B%d-L%02d-W'%(U[i]['band'],l))
    return s
allg=[g for g in GOALS]
c1=covered(old); c2=covered(new)
un1=[g for g in allg if g not in c1]; un2=[g for g in allg if g not in c2]
print('Ziele gesamt',len(allg),'ungeübt vorher',len(un1),'nachher',len(un2))
print('nachher ungeübt:',[g.replace('Z-','') for g in un2])
def key(i): return i
def ohne(Z):
    c=collections.Counter()
    for i,e in Z.items():
        if not e['ziele_zugeordnet'] and not e.get('wortschatz_bereich'):
            c[e.get('grund_ohne_ziel','(niedrig/kein Ziel)')]+=1
    return c
print('ohne Ziel vorher',sum(ohne(old).values()),dict(ohne(old)))
print('ohne Ziel nachher',sum(ohne(new).values()),dict(ohne(new)))
dist=lambda Z: collections.Counter(len(e['ziele_zugeordnet']) for e in Z.values())
print('Verteilung vorher',sorted(dist(old).items()),'nachher',sorted(dist(new).items()))
print(collections.Counter(e['sicherheit'] for e in new.values()))
json.dump(dict(D=D,un1=un1,un2=un2,ohne1=ohne(old),ohne2=ohne(new),dist1=dist(old),dist2=dist(new),checks=res),open('/home/claude/skripte/feinarbeit4/arbeit/metrik.json','w'),ensure_ascii=False,indent=1,default=dict)
