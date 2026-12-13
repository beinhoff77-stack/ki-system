import json,collections
B='/home/claude/latein/bestand/'
U={u['id']:u for u in json.load(open(B+'uebungen.json'))}
Z=json.load(open(B+'lernziele.json'));Zid={z['id']:z for z in Z}
D=json.load(open(B+'uebung_ziel_zuordnung.json'))['zuordnungen']
# Konsistenz
ids=[d['uebung_id'] for d in D]
soll={i for i,u in U.items() if u['art'] in('lektionsuebung','zwischen_uebung')}
assert set(ids)==soll and len(ids)==len(set(ids)),'Abdeckung'
for d in D:
    assert all(z in Zid for z in d['ziele_zugeordnet'])
    if d['sicherheit']=='niedrig': assert not d['ziele_zugeordnet'],d
    if d['sicherheit']!='niedrig': assert d['ziele_zugeordnet'],d
ziele=[z for z in Z if z['typ']!='schritt']
own=collections.defaultdict(set)   # Ziel -> Übungen der eigenen Lektion
anyu=collections.defaultdict(set)
zw=collections.defaultdict(set)
for d in D:
    u=U[d['uebung_id']]
    for z in d['ziele_zugeordnet']:
        anyu[z].add(d['uebung_id'])
        if u['art']=='lektionsuebung' and Zid[z]['lektion']==u['lektion'] and Zid[z]['band']==u['band']: own[z].add(d['uebung_id'])
        if u['art']=='zwischen_uebung': zw[z].add(d['uebung_id'])
out=['# Bericht Übung-Ziel-Zuordnung','',f'Einträge: {len(D)} (Lektionsübungen 569, Zwischenübungen 210)','']
out+=['## 1. Zahlen je Band nach Sicherheit und Quelle','','| Band | hoch | mittel | niedrig | randkennung | fachlich | gesamt |','|---|---|---|---|---|---|---|']
for b in (1,2,3):
    ds=[d for d in D if U[d['uebung_id']]['band']==b]
    c=collections.Counter(d['sicherheit'] for d in ds);q=collections.Counter(d['quelle_zuordnung'] for d in ds)
    out.append(f"| {b} | {c['hoch']} | {c['mittel']} | {c['niedrig']} | {q['randkennung']} | {q['fachlich']} | {len(ds)} |")
out+=['','## 2. Fähigkeiten je Band','']
fa=sorted({d['faehigkeit'] for d in D})
out.append('| Fähigkeit | Band 1 | Band 2 | Band 3 |');out.append('|---|---|---|---|')
for f in fa:
    out.append(f"| {f} | "+' | '.join(str(sum(1 for d in D if d['faehigkeit']==f and U[d['uebung_id']]['band']==b)) for b in (1,2,3))+' |')
out+=['','## 3. Je Lektion: Ziele ohne Übung in der eigenen Lektion und Übungen ohne Zuordnung','',
 'Spalte "ohne eigene Übung": Ziele der Lektion, die keine Lektionsübung der Lektion übt. Davon sind mit * die Ziele gekennzeichnet, die auch keine Zwischen-/Wiederholungsübung und keine Übung einer anderen Lektion übt ("gar nicht geübt").','']
summ=collections.Counter();gesamt=0;gar=0;allgar=[]
for b in (1,2,3):
    out.append(f'### Band {b}')
    for lek in sorted({z['lektion'] for z in Z if z['band']==b}):
        zl=[z for z in ziele if z['band']==b and z['lektion']==lek]
        miss=[z for z in zl if not own[z['id']]]
        txt=[]
        for z in miss:
            nogar=not anyu[z['id']]
            gesamt+=1
            if nogar: gar+=1;allgar.append(z['id'])
            txt.append(z['id'].replace(f'Z-B{b}-L{lek:02d}-','')+('*' if nogar else ''))
        ou=[d['uebung_id'][5:] for d in D if U[d['uebung_id']]['art']=='lektionsuebung' and U[d['uebung_id']]['band']==b and U[d['uebung_id']]['lektion']==lek and not d['ziele_zugeordnet']]
        out.append(f"- L{lek}: Ziele {len(zl)}, ohne eigene Übung {len(miss)}: {', '.join(txt) or '-'}; Übungen ohne Zuordnung ({len(ou)}): {', '.join(ou) or '-'}")
    zo=[d['uebung_id'][5:] for d in D if U[d['uebung_id']]['art']=='zwischen_uebung' and U[d['uebung_id']]['band']==b and not d['ziele_zugeordnet']]
    out.append(f"- Zwischenübungen ohne Zuordnung Band {b}: {len(zo)}: {', '.join(zo)}");out.append('')
out+=['## 4. Summe',f'Ziele ohne Übung in der eigenen Lektion: {gesamt} von {len(ziele)}; davon gar nicht geübt (auch nicht anderswo): {gar}','']
open(B+'uebung_ziel_zuordnung_bericht.md','w').write('\n'.join(out))
print(gesamt,gar,len(ziele));print('\n'.join(out[:30]))
import pickle;json.dump(allgar,open('/tmp/allgar.json','w'))
