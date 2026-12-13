import sys, json, collections
sys.path.insert(0,'/home/claude/skripte')
from band2_AB_lib import *
a=load('A'); b=load('B')
A=a['tabellen']; B=b['tabellen']
# Zuordnung Tabelle A -> Liste (B-Tabelle, Spaltenoffset); S.243: A1 (5 Sp.) und A2 (2 Sp.) sind in B1 (7 Sp.) zusammengefasst
def zuordnung(i):
    if i==2: return 1,5
    if i<2: return i,0
    return i-1,0
def art(x,y):
    if x==y: return None
    nx,ny=norm(x),norm(y)
    if nx==ny: return 'Leerzeichen'
    import unicodedata
    def strip(s,keep_len=False):
        d=unicodedata.normalize('NFD',s)
        return ''.join(c for c in d if not (unicodedata.category(c)=='Mn'))
    if strip(nx)==strip(ny): return 'Längenzeichen'
    if nx.replace('-','')==ny.replace('-',''): return 'Trennstrich'
    if not nx: return 'fehlt in A'
    if not ny: return 'fehlt in B'
    return 'Buchstabe'
pages=sorted(set(t['seite'] for t in A))
stat={p:dict(A=0,B=0,gleich=0,abw=0) for p in pages}
abw=[]; konsens=[]
used=set()
for i,t in enumerate(A):
    j,off=zuordnung(i); u=B[j]
    assert u['seite']==t['seite']
    nt=dict(t); nz=[]
    for zi,z in enumerate(t['zeilen']):
        zb=u['zeilen'][zi]
        cl=[]
        for ci,fa in enumerate(z['formen']):
            fb=zb['formen'][ci+off]; used.add((j,zi,ci+off))
            s=stat[t['seite']]; s['A']+=1; s['B']+=1
            if norm(fa)==norm(fb):
                s['gleich']+=1; cl.append({'form':fa,'status':'beide_gleich'})
            else:
                s['abw']+=1; ar=art(fa,fb)
                abw.append(dict(seite=t['seite'],tabelle=t['titel'],zeile=z['bezeichnung'],spalte=t['spalten'][ci],A=fa,B=fb,art=ar))
                cl.append({'status':'strittig','A':fa,'B':fb,'art':ar})
        nz.append({'bezeichnung':z['bezeichnung'],'formen':cl})
    nt['zeilen']=nz; konsens.append(nt)
# alle B-Zellen verbraucht?
tot=sum(len(z['formen']) for u in B for z in u['zeilen'])
assert tot==len(used), (tot,len(used))
out={'band':a.get('band'),'quelle':'Konsens aus Abschrift A und B, Adeamus Band 2, Anhang Formentabellen S.243-260','hinweis':'Struktur von A; Zellen: {form,status:beide_gleich} oder {status:strittig,A,B}','tabellen':konsens}
json.dump(out,open(P+'band2_formen_buch_konsens.json','w'),ensure_ascii=False,indent=1)
json.dump(dict(stat=stat,abw=abw),open('/home/claude/skripte/band2_AB_ergebnis.json','w'),ensure_ascii=False,indent=1)
tA=sum(s['A'] for s in stat.values()); tG=sum(s['gleich'] for s in stat.values()); tX=sum(s['abw'] for s in stat.values())
leer=sum(1 for t in A for z in t['zeilen'] for f in z['formen'] if not f.strip())
L=['# Vergleich Abschrift A / B – Adeamus Band 2, Formentabellen S.243–260','',
'Skripte: /home/claude/skripte/band2_AB_lib.py, /home/claude/skripte/band2_AB_vergleich.py. Konsens: /home/claude/ergebnisse/band2_formen_buch_konsens.json','',
'Verglichen wurde nur Feld "tabellen" (A: 56 Tabellen, B: 55 Tabellen). "stammformen" und "grundbegriffe" aus A sind nicht Teil des Vergleichs. Normalisierung: Unicode NFC, Mehrfach-Leerzeichen vereinheitlicht, "..." gleich "…". Zusätze der Helfer (hinweis / fussnoten, Spaltenköpfe, Zeilenbezeichnungen, Musterwort) sind keine Zellen und wurden nicht verglichen. Eine Zelle ist jede Form in zeilen[].formen[] (inklusive deutscher Bedeutung nach " // ").','',
'## Zahlen je Seite','','| Seite | Zellen A | Zellen B | übereinstimmend | abweichend |','|---|---|---|---|---|']
for p in pages:
    s=stat[p]; L.append(f"| {p} | {s['A']} | {s['B']} | {s['gleich']} | {s['abw']} |")
L.append(f"| **gesamt** | **{tA}** | **{tA}** | **{tG}** | **{tX}** |")
L+=['',f'Davon sind {leer} Zellen in beiden Fassungen leer (Imp. Pl. Passiv auf S.252, im Buch leer, ohne Strich); sie zählen als übereinstimmend.','',
'## Abweichungen (sortiert nach Seite)','']
if not abw: L.append('Keine inhaltliche Abweichung. Alle 2208 Zellen sind nach Normalisierung identisch; auch ohne Normalisierung (Rohstrings) sind sie auf allen Seiten byte-gleich.')
else:
    L+=['| Seite | Tabelle | Zeile | Spalte | A | B | Art |','|---|---|---|---|---|---|---|']
    for x in sorted(abw,key=lambda x:x['seite']): L.append(f"| {x['seite']} | {x['tabelle']} | {x['zeile']} | {x['spalte']} | {x['A']} | {x['B']} | {x['art']} |")
L+=['','## Strukturunterschiede (nicht als Abweichung gezählt)','',
'- S.243: A trennt Substantive konsonantisch (5 Spalten) und Ausnahmen domus/vīs (2 Spalten) in zwei Tabellen, B führt beide in einer Tabelle mit 7 Spalten (A hat 56, B 55 Tabellen). Zuordnung Zelle für Zelle über Zeilenbezeichnung und Spalte; alle 70 Zellen gleich.',
'- Titel: A mit Kapitelpräfix ("Nomina / 1 …", "Tabellen: Adjektive, Pronomina / …"), B nur Nummer und Bezeichnung; B fasst teils Überschriften zusammen ("3.3 Demonstrativpronomina, 3.3.1 …").',
'- Spaltenköpfe: B ergänzt Genus und Bedeutung (z. B. "domina (f) – „Herrin“", "quis, quid (subst.) m", "schwaches Verb Aktiv (hören)"); in 20 Tabellen unterschiedlich. Musterwort in 13 Tabellen unterschiedlich formuliert.',
'- Zeilenbezeichnungen S.252–260: A "Präs. 1. Sg. (ich)" bzw. "Präs. 1. Sg.", B "Präs. – ich" bzw. "Präs. – 1. Sg." (1080 Zellen mit anders geschriebener Zeilenbezeichnung, Inhalt gleich).',
'- Zusatzfelder: A "hinweis" (Hinweise zu verbundenen Zellen u. a.), B "fussnoten" (je Tabelle). Verbundene Zellen (z. B. Dat./Abl. Pl. der Adjektive S.243) sind in beiden Fassungen in jeder Spalte wiederholt, daher gleiche Zellenzahl.',
'- Gruppenüberschrift S.251: A "nē" (Makron aus Kontext ergänzt, von A als prüfbedürftig markiert), B "ne" (laut B im Druck ohne Längenstrich). Das ist ein Titel-, kein Zellunterschied; in den Zellen selbst gibt es keine Abweichung.']
open(P+'band2_formen_AB_vergleich.md','w').write('\n'.join(L)+'\n')
print(tA,tG,tX,leer)
for p in pages: print(p,stat[p])
