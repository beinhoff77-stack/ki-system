import json,glob,sys
D='/home/claude/skripte/druckpruefung_b2/daten/'
O='/home/claude/latein/bestand/feinarbeit12_vorschlaege/druckpruefung_block2_ergebnis'
E=[]
for f in sorted([f for f in glob.glob(D+"b[0-9].json")]): E+=json.load(open(f))
N={n['nr']:n['zusatz'] for n in json.load(open(D+'nachtrag.json'))}
for e in E:
    if e['nr'] in N and e['band']==1: e['nachtrag']=N[e['nr']]
json.dump({'stand':'2026-12-14','rolle':'buchleser','aufgabe':'Druckprüfung Block 2 (A-Punkte + Stammformen)','anzahl_bearbeitet':len(E),'eintraege':E},open(O+'.json','w'),ensure_ascii=False,indent=1)
L=['# Druckprüfung Block 2 – Ergebnis (Buchleser)','',f'Stand 14.12.2026 · bearbeitet bisher: {len(E)} von 40 Punkten (23 A-Punkte, 30 Stammformen-Verben, 13 Überschneidungen)','',
'Lesart: Makron (ā) und Akut (á) getrennt notiert; Akzente im Buch sind Betonungszeichen. Druck zeichengenau; Beleg höchstens 8 Wörter.','']
for b in (1,2,3):
    es=[e for e in E if e['band']==b]
    if not es: continue
    L.append(f'## Punkte aus Band-{b}-Arbeitsliste (Band der Liste, tatsächliche Seiten je Eintrag)');L.append('')
    for e in es:
        L+= [f"### Nr. {e['nr']} – {e['kennung']}",f"- Stelle: {e['seite']}",f"- Bestand/Vorschlag: {e['bestand']}",f"- Druck: {e['druck']}",f"- Urteil: **{e['urteil']}**",f"- Sicherheit: {e['sicherheit']}"]+([f"- {e['nachtrag']}"] if e.get('nachtrag') else [])+['']
open(O+'.md','w').write('\n'.join(L))
print(len(E))
