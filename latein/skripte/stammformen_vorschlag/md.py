import json
from collections import Counter
P='/home/claude/latein/plan/formen_erzeugung/'
V=json.load(open(P+'stammformen_vorschlag_autor.json'))['eintraege']
def kl(v):
    k=v['konjugationsklasse']
    for a,b in [('esse-Kompositum','esse-Komposita/unregelmäßig'),('unregelmäßig','esse-Komposita/unregelmäßig'),('Perfektpräsens','esse-Komposita/unregelmäßig'),('unpersönlich','konsonantische Konjugation'),('Deponens','Deponentien')]:
        if a in k: return b if b!='Deponentien' else 'Deponens ('+k.split(' (')[0]+')'
    return k
c=Counter(kl(v) for v in V); s=Counter(v['sicherheit'] for v in V); r=Counter(v['regelmaessig_nach_muster'] for v in V)
L=['# Stammformen-Vorschlag des Autors (eigen, ungeprüft)','',
'Stand 13.12.2026. Rolle autor. Alle Formen aus eigenem Fachwissen (klassisches Schullatein), nicht am Buch geprüft. Bestandsteile (Nennform, vorhandenes Präsens/Perfekt) wurden unverändert übernommen (Skriptprüfung: `/home/claude/skripte/stammformen_vorschlag/pruefe.py`). Daten: `stammformen_vorschlag_autor.json` (219 Einträge, je Kennung genau einer).','',
'## Zahlen','','| Klasse | Anzahl |','|---|---|']
L+= [f'| {k} | {n} |' for k,n in sorted(c.items(),key=lambda t:-t[1])]
L+=['',f'Summe {sum(c.values())}. Regelmäßig nach Muster: ja {r["ja"]}, nein {r["nein"]} (Muster: -āvī/-ātum, -īvī/-ītum, -uī/-itum bei -ēre, -ātus sum bei -ārī).','',
f'Sicherheit: sicher {s["sicher"]}, wahrscheinlich {s["wahrscheinlich"]}, unsicher {s["unsicher"]}.','',
'Hinweis: Bei vielen intransitiven Verben (properāre, labōrāre u. a.) ist das PPP formal nach Muster angegeben, wird aber kaum gebraucht; diese stehen als „wahrscheinlich“. Wo der Bestand „–“ als PPP schreibt (z. B. manēre, quiēscere, crēscere), steht im Vorschlag „kein PPP“ mit dem Wörterbuchbefund im Hinweis.','','## Unsichere Einträge','']
for v in V:
    if v['sicherheit']=='unsicher':
        L.append(f"- {v['kennung']} ({v['infinitiv']}): {v['praesens']}, {v['perfekt']}, {v['ppp'] or 'kein PPP'}. {v['begruendung']}")
L+=['','## Zweifel am Bestand','']
for v in V:
    if v['zweifel_am_bestand']:
        L.append(f"- {v['kennung']} ({v['infinitiv']}): {v['zweifel_am_bestand']}")
open(P+'stammformen_vorschlag_autor.md','w').write('\n'.join(L)+'\n')
print('\n'.join(L))
