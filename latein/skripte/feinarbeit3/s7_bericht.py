import json,math,re
from collections import Counter,defaultdict
D='/home/claude/skripte/feinarbeit3/'
B='/home/claude/latein/bestand/'
um={x['id']:x for x in json.load(open(D+'eingang/uebungen.json'))}
lz={x['id']:x for x in json.load(open(D+'eingang/lernziele.json'))}
zv=json.load(open(D+'eingang/uebung_ziel_zuordnung.json'))['zuordnungen']
vz={x['uebung_id']:x for x in zv}
mz={x['uebung_id']:x for x in json.load(open(D+'meine_zuordnung.json'))['zuordnungen']}
rows=json.load(open(D+'vergleich_roh.json'))
ein=json.load(open(D+'einordnung.json'));EI=ein['einordnung'];FRAG=set(ein['fraglich'])
alle=json.load(open(D+'alle_pruefung.json'))
blind={x['uebung']['id']:x for x in json.load(open(D+'blind.json'))}
def wil(k,n,z=1.96):
    if n==0:return (0,0)
    p=k/n;d=1+z*z/n;c=p+z*z/(2*n);a=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))
    return (max(0,(c-a)/d),min(1,(c+a)/d))
def pct(a,b):return '%.0f %%'%(100*a/b) if b else '-'
def ci(k,n):
    lo,hi=wil(k,n);return '%.0f %% (%.0f-%.0f %%)'%(100*k/n,100*lo,100*hi)
KAT=['identisch','ueberlappend','disjunkt','einer ohne Ziel']
# Population
pop=Counter((um[x['uebung_id']]['band'],x['sicherheit']) for x in zv)
samp=Counter((r['band'],r['sicherheit']) for r in rows)
def gew(f):
    # gewichtete Schätzung über Schichten Band x Sicherheit
    tot=sum(pop.values());s=0
    for k,N in pop.items():
        rr=[r for r in rows if (r['band'],r['sicherheit'])==k]
        s+=N*sum(1 for r in rr if f(r))/len(rr)
    return s/tot
out=[]
P=out.append
P('# Zweitprüfung der Übung-Ziel-Zuordnung (Stichprobe n=120)\n')
P('Stand: 2026-12-10. Prüfer: unabhängiger Zweitprüfer im Blindverfahren. Geprüft wurde `uebung_ziel_zuordnung.json` (Stand 2026-12-09, 779 Übungen). Es wurde keine bestehende Datei verändert.\n')
P('## Kurzfazit in Zahlen\n')
n=len(rows);c=Counter(r['kat'] for r in rows)
vf=[i for i,v in EI.items() if v['kategorie']=='vorhandene Zuordnung falsch']
P(f"- Stichprobe 120 Übungen (je Band 40; hoch 48, mittel 36, niedrig 36; 79 Lektionsübungen, 41 Zwischenübungen).")
P(f"- Zielmengen **identisch**: {c['identisch']} von 120 = {pct(c['identisch'],n)} (davon {sum(1 for r in rows if r['kat']=='identisch' and not r['vorh_ziele'])} mal beide ohne Ziel, {sum(1 for r in rows if r['kat']=='identisch' and r['vorh_ziele'])} mal identische nicht leere Mengen).")
P(f"- **Überlappend** (Schnittmenge nicht leer, aber verschieden): {c['ueberlappend']} = {pct(c['ueberlappend'],n)}. **Disjunkt**: {c['disjunkt']} = {pct(c['disjunkt'],n)}. **Einer von beiden ohne Ziel**: {c['einer ohne Ziel']} = {pct(c['einer ohne Ziel'],n)}.")
P(f"- Fähigkeit gleich: {sum(r['fah_gleich'] for r in rows)} von 120 = {pct(sum(r['fah_gleich'] for r in rows),n)}.")
P(f"- Nach meiner Einordnung der 59 Abweichungen ist die **vorhandene Zuordnung in {len(vf)} von 120 Fällen wirklich falsch** ({ci(len(vf),n)}), meine eigene in 4 von 120 (3 %); 39 Abweichungen sind beides vertretbar, 8 wegen zu dünner Beschreibung nicht entscheidbar, 4 betreffen ein im Bestand fehlendes Ziel.")
P(f"- Gewichtet auf alle 779 Übungen (Schichten Band x Sicherheit): identisch {100*gew(lambda r:r['kat']=='identisch'):.0f} %, identisch oder überlappend {100*gew(lambda r:r['kat'] in ('identisch','ueberlappend')):.0f} %, disjunkt {100*gew(lambda r:r['kat']=='disjunkt'):.0f} %, einer ohne Ziel {100*gew(lambda r:r['kat']=='einer ohne Ziel'):.0f} %.")
P('- Wichtigster Befund zur Stufe: In der gesamten Datei hat **jede der 113 Übungen mit Sicherheit „niedrig“ null Ziele**, und jede mit „hoch“ oder „mittel“ mindestens eines. „niedrig“ ist also kein Vertrauensmaß, sondern bedeutet „kein Ziel zugeordnet“.\n')
P('## 1. Verfahren\n')
P('1. Kopien von `uebungen.json`, `lernziele.json`, `uebung_ziel_zuordnung.json` nach `/home/claude/skripte/feinarbeit3/eingang/` (Arbeit nur mit den Kopien).')
P('2. Geschichtete Stichprobe per Skript `s1_stichprobe.py` mit `random.seed(1112)`: je Band 16 hoch, 12 mittel, 12 niedrig (aus den nach Kennung sortierten Listen, `random.sample`). Keine Schicht war zu klein, kein Auffüllen nötig. Beide Übungsarten sind vertreten (Lektionsübungen 79, Zwischenübungen 41; je Band 13-14 Zwischenübungen). Die 107 Sach-/Textaufgaben der Datei `uebungen.json` sind in der Zuordnung nicht enthalten und waren nicht ziehbar.')
P('3. `blind.json`: nur die Übungsbeschreibung (Kennung, Band, Lektion bzw. Abschnitt, Seite, Nr., Tätigkeit, Thema, Lösungsart, Art, Symbole) plus Liste der in Frage kommenden Ziele (Kennung, Art, Titel, Text). **Bewusst weggelassen**: die Felder `schritt_kandidaten` und `ziel_kandidaten` der Übungsdatei, weil sie die Randkennung bereits in Ziele auflösen. Das Symbol (z. B. „G2“) blieb als Beschreibung erhalten.')
P('4. Obergrenze der Kandidaten: Lektionsübung = alle Ziele des Bandes bis zur eigenen Lektion. Zwischenübung = alle Ziele des Bandes bis zur höchsten im Abschnittstitel genannten Lektion; bei Teilbereichen („Lektionen 6-7: Üb. 1-4; 8-9: Üb. 5-7; 6-10: Üb. 8-16“) nach der Übungsnummer eingegrenzt; „Was weißt du über Italien?“ = bis L24. Kandidaten stammen nur aus demselben Band (Vorgabe). Folge: Wiederholungswörter aus früheren Bänden (z. B. animus, nondum, tum) haben in dieser Stichprobe kein Wortschatzziel.')
P('5. Eigene Zuordnung (`meine_zuordnung.json`) von Hand, jede Beschreibung und die Zieltexte gelesen (Zieltexte komplett je Band durchgesehen; zur Lektionszugehörigkeit einzelner Wörter zusätzlich `woerter.json` nachgeschlagen, nicht die vorhandene Zuordnung). Gespeichert **vor** dem Vergleich. Alle von mir gewählten Ziele liegen im erlaubten Kandidatenkreis (per Skript geprüft).')
P('6. Vergleich per Skript (`s4_vergleich.py`), Einzelfallprüfung aller 59 Abweichungen von Hand (`s6_einordnung.py`), Skriptprüfungen über alle 779 (`s5_alle.py`).')
P('7. Grenzen: Ich war Zweitprüfer, aber nicht Wahrheit. Bei „beides vertretbar“ sind beide Seiten fachlich verteidigbar; die Einordnung ist mein Urteil auf Basis der Beschreibung, nicht des Buchs. Eine Randkennung habe ich als stärkeres Indiz gewertet als das Thema.\n')

def tabelle(titel,key,keys=None):
    g=defaultdict(list)
    for r in rows:g[key(r)].append(r)
    P(f'### {titel}\n')
    P('| Gruppe | n | identisch | überlappend | disjunkt | einer ohne Ziel | identisch+überl. | Fähigkeit gleich |')
    P('|---|---|---|---|---|---|---|---|')
    for k in (keys or sorted(g,key=str)):
        rr=g[k];m=len(rr);cc=Counter(r['kat'] for r in rr)
        P(f"| {k} | {m} | {cc['identisch']} ({pct(cc['identisch'],m)}) | {cc['ueberlappend']} | {cc['disjunkt']} | {cc['einer ohne Ziel']} | {pct(cc['identisch']+cc['ueberlappend'],m)} | {pct(sum(r['fah_gleich'] for r in rr),m)} |")
    P('')
P('## 2. Ergebnisse des Vergleichs (Schritt 3)\n')
tabelle('Gesamt',lambda r:'alle 120')
tabelle('Je Band',lambda r:f"Band {r['band']}")
tabelle('Je Sicherheitsstufe der vorhandenen Zuordnung',lambda r:r['sicherheit'],['hoch','mittel','niedrig'])
tabelle('Je Band und Stufe',lambda r:f"B{r['band']} {r['sicherheit']}",[f'B{b} {s}' for b in (1,2,3) for s in ('hoch','mittel','niedrig')])
tabelle('Je Quelle der vorhandenen Zuordnung',lambda r:r['quelle'])
P('Hinweis: „randkennung“ kommt nur bei Stufe hoch vor (alle 208 Randkennung-Zuordnungen sind „hoch“); in der Stichprobe 17 Fälle. „fachlich“ umfasst alle übrigen.\n')
tabelle('Je Übungsart (Lektionsübung / Zwischenübung)',lambda r:r['art'])
tabelle('Je vorhandener Fähigkeit',lambda r:r['vorh_fah'])
P('Bei den Stufen „niedrig“ zählt „identisch“ fast nur beide leer: 25 der 36 sind „beide ohne Ziel“. Aussagekräftiger ist die Zeile „einer ohne Ziel“.\n')
# Lektionsebene
def lek(zs): return {(lz[g]['band'],lz[g]['lektion']) for g in zs}
def sch(zs): return {lz[g].get('schritt_id',g) for g in zs}
both=[r for r in rows if r['vorh_ziele'] and r['meine_ziele']]
le=sum(1 for r in both if lek(r['vorh_ziele'])==lek(r['meine_ziele']))
ls=sum(1 for r in both if lek(r['vorh_ziele'])&lek(r['meine_ziele']))
se=sum(1 for r in both if sch(r['vorh_ziele'])==sch(r['meine_ziele']))
ss=sum(1 for r in both if sch(r['vorh_ziele'])&sch(r['meine_ziele']))
P('### Für die App relevanter: Vergleich auf Lektions- und Schrittebene\n')
P(f'Bei den {len(both)} Übungen, in denen beide Seiten mindestens ein Ziel nennen:\n')
P(f'- gleiche Lektionsmenge: {le} ({pct(le,len(both))}); Lektionen überlappen mindestens in einer Lektion: {ls} ({pct(ls,len(both))}).')
P(f'- gleiche Grammatikschritt-Menge: {se} ({pct(se,len(both))}); Schritte überlappen: {ss} ({pct(ss,len(both))}).')
vg=sum(len(r['vorh_ziele']) for r in rows);vb=sum(len(set(r['vorh_ziele'])&set(r['meine_ziele'])) for r in rows);mg=sum(len(r['meine_ziele']) for r in rows)
P(f'- Auf Zielebene: von {vg} vorhandenen Zuordnungen findet sich {vb} ({pct(vb,vg)}) auch bei mir; von meinen {mg} Zuordnungen findet sich {vb} ({pct(vb,mg)}) in der vorhandenen. Ich vergebe mehr Ziele je Übung ({mg/120:.2f} gegen {vg/120:.2f}).\n')
P('## 3. Einordnung der 59 Abweichungen (Schritt 4)\n')
ce=Counter(v['kategorie'] for v in EI.values())
P('Zusammenfassung: '+', '.join(f'{k}: {v}' for k,v in ce.most_common())+'.\n')
P('| Stufe | n | vorhandene falsch | meine falsch | beides vertretbar | zu dünn | Ziel fehlt | identisch |')
P('|---|---|---|---|---|---|---|---|')
for s in ('hoch','mittel','niedrig'):
    rr=[r for r in rows if r['sicherheit']==s];cc=Counter(EI[r['id']]['kategorie'] if r['id'] in EI else 'identisch' for r in rr)
    P(f"| {s} | {len(rr)} | {cc['vorhandene Zuordnung falsch']} | {cc['meine falsch']} | {cc['beides vertretbar']} | {cc['Übungsbeschreibung zu dünn']} | {cc['Ziel fehlt im Bestand']} | {cc['identisch']} |")
P('')
P('Vollständige Liste (V = vorhandene Zuordnung, M = meine; Zielkennungen ohne Präfix „Z-B*-“; * = in V ein Ziel, das ich für überzogen halte, z. B. Bildungsziel bei reiner Erkennungsaufgabe):\n')
P('| # | Übung | Stufe/Quelle | Aufgabe | V | M | Einordnung und Begründung |')
P('|---|---|---|---|---|---|---|')
dev=[r for r in rows if r['id'] in EI]
sh=lambda zs:', '.join(z.split('-',2)[2] for z in zs) or '(kein Ziel)'
for n_,r in enumerate(dev,1):
    e=um[r['id']];t=e['taetigkeit'].replace('|','/')[:95]
    star=' *' if r['id'] in FRAG else ''
    P(f"| {n_} | {r['id']} | {r['sicherheit']}/{r['quelle']} | {t} | {sh(r['vorh_ziele'])}{star} | {sh(r['meine_ziele'])} | **{EI[r['id']]['kategorie']}**: {EI[r['id']]['begruendung']} |")
P('')
P('### Häufigste Fehlermuster (aus den Abweichungen)\n')
mus=[
'1. **Wenig Differenzierung der Zielzahl**: 463 von 779 Übungen (59 %) haben genau zwei Ziele, nur 53 drei. Die Zuordnung folgt offenbar dem Schema „ein Erkennen/Bilden-Ziel plus ein Übersetzen-Ziel“. Dadurch fehlt oft ein sachlich passendes drittes Ziel (Beispiele: U-B3-L60-04 Stammformen, U-B1-L24-04 Sinnrichtung).',
'2. **Teilmenge statt Schnittmenge**: In 42 von 120 Fällen überlappen die Mengen nur. In den meisten ist V enger als ich, nicht falsch; V trifft das Hauptziel. Ich vergebe im Mittel mehr Ziele (%.2f gegen %.2f je Übung).' % (sum(len(r['meine_ziele']) for r in rows)/120, sum(len(r['vorh_ziele']) for r in rows)/120),
'3. **Gestreckte Zusatzziele**: In 7 Stichprobenfällen (U-B1-L03-07, U-B1-L12-05, U-B1-L08-05, U-B1-L02-07, U-B1-L05-11, U-B2-Z26-30-12, U-B3-Z64-68-07) nennt V ein Zusatzziel, das die Übung nach Beschreibung kaum trainiert (Bildungsziel bei Erkennensübung, Funktionsziel bei reiner Bildeübung).',
'4. **Wortschatz-Ziele bei Zwischenübungen leer oder falsch**: In vier Fällen (U-B1-Z61-13 licet falsche Lektion, U-B2-Z40-42-01, U-B3-Z55-58-09 leer obwohl Lernwörter, U-B3-L68-06 L68-W unbegründet) ist die Wortschatz-Zuordnung schwach. Ursache: Die Zwischenübung nennt keine Lektion, das Wort muss erst nachgeschlagen werden.',
'5. **Wiederholungsstoff früherer Bände** (U-B2-Z26-30-10 animus, U-B2-Z36-39-01 nondum/tum/magis, U-B3-Z51-54-13 Konjunktivformen): im Bestand kein Ziel im selben Band, V und ich lassen leer oder weichen aus. Das ist ein Lücke im Zielkatalog, kein Zuordnungsfehler.',
'6. **Randkennung gut, Thema manchmal im Widerspruch**: Die Randkennung-Zuordnung ist formal konsistent (siehe 4.2). In U-B2-L38-04 widerspricht sie dem Thema; meine eigenen drei „falsch“ bei „hoch“ stammen aus dem Ignorieren der Randkennung, nicht aus Fehlern in V.',
]
for m in mus:P(m)
P('')
P('### Schätzung des Anteils wirklich falscher Zuordnungen je Sicherheitsstufe\n')
P('Definitionen: **eng** = nach meiner Einordnung „vorhandene Zuordnung falsch“. **weit** = eng plus Fälle, in denen V ein von mir als überzogen markiertes Zusatzziel enthält (7 Fälle, siehe `*`). Intervall = 95-%-Wilson-Intervall bei einfacher Zufallsstichprobe innerhalb der Stufe (für 0 von 48 zusätzlich exakte Obergrenze 7,4 %).\n')
P('| Stufe | n | eng | weit |')
P('|---|---|---|---|')
for s in ('hoch','mittel','niedrig'):
    rr=[r for r in rows if r['sicherheit']==s];k1=sum(1 for r in rr if r['id'] in EI and EI[r['id']]['kategorie']=='vorhandene Zuordnung falsch');k2=k1+sum(1 for r in rr if r['id'] in FRAG)
    P(f"| {s} | {len(rr)} | {k1} von {len(rr)}: {ci(k1,len(rr))} | {k2} von {len(rr)}: {ci(k2,len(rr))} |")
k1=len(vf);k2=k1+len(FRAG)
P(f"| alle (ungewichtet) | 120 | {k1}: {ci(k1,120)} | {k2}: {ci(k2,120)} |")
ew=gew(lambda r:r['id'] in EI and EI[r['id']]['kategorie']=='vorhandene Zuordnung falsch');ww=gew(lambda r:(r['id'] in EI and EI[r['id']]['kategorie']=='vorhandene Zuordnung falsch') or r['id'] in FRAG)
P(f'| alle 779 (gewichtet) | 779 | {100*ew:.1f} % | {100*ww:.1f} % |')
P('')
P('Ehrliche Unsicherheit: Bei n=36 bis 48 je Stufe sind die Intervalle breit (rund 4 bis 25 Prozentpunkte). Die Einordnung stammt von einem einzigen Prüfer; mein eigener Fehleranteil liegt bei 4 von 120 (3 %), die Unsicherheit der Bewertung „beides vertretbar“ (39 Fälle) ist darin nicht enthalten. Die Fehlerrate ist eher Untergrenze für „perfekt“, aber Obergrenze für „unbrauchbar“, weil die meisten Abweichungen Mengenunterschiede mit gemeinsamem Hauptziel sind.\n')
# Schritt 5
P('## 4. Skriptprüfungen über alle 779 Zuordnungen (Schritt 5)\n')
P('### 4.1 Ziele aus späteren Lektionen als die Übung\n')
P(f"Ergebnis: **{len(alle['spaet'])} Fälle** (für Zwischenübungen gilt die höchste im Abschnittstitel genannte Lektion; bei Teilbereichen die Obergrenze nach Übungsnummer). Ziele aus einem **anderen Band** (nicht erlaubt nach Vorgabe, aber fachlich sinnvoll):\n")
for a,g in alle['anderband']:
    P(f"- {a} -> {g}: {lz[g]['text'][:100]} (Wiederholungsstoff Band 1 in Band-2-Übung; Zuordnung inhaltlich passend, nur nach Bandregel unzulässig)")
P('')
P('### 4.2 Randkennung-Übungen: Ziele gehören zur Kennung?\n')
rk=[x for x in zv if x['quelle_zuordnung']=='randkennung']
P(f"Geprüft wurden alle {len(rk)} Übungen mit Quelle „randkennung“: Jedes zugeordnete Ziel steht in der Kandidatenliste `ziel_kandidaten` der Übung (aus Symbol und Lektion abgeleitet). **Abweichungen: {len(alle['rk_bad'])}.** Zusätzlich: Keine „fachlich“-Zuordnung hat überhaupt Kandidaten aus Randkennung (also kein Fall, in dem eine vorhandene Randkennung übergangen wurde). Zwölf fachliche Übungen tragen das Symbol „WH“ ohne Schritt-Auflösung; das ist ein Bestand der Übungsdatei, kein Zuordnungsfehler. Grenze dieser Prüfung: Sie vergleicht mit der Auflösung in `uebungen.json`; ob die Auflösung der Randkennung zum Buch stimmt (z. B. G3 in L20 = G3S), habe ich nur in zwei Stichprobenfällen inhaltlich nachvollzogen (U-B1-L20-06 stimmt, U-B2-L38-04 Randkennung G2 passt nicht gut zum Thema).\n")
P('### 4.3 Verteilung der Zahl der Ziele je Übung\n')
vt=dict(alle['verteilung'])
P('| Ziele | Übungen | Anteil |');P('|---|---|---|')
for k in range(4):P(f"| {k} | {vt[str(k)] if str(k) in vt else vt.get(k)} | {pct(vt.get(k,vt.get(str(k))),779)} |")
P('')
ca=Counter((um[x['uebung_id']]['art'],len(x['ziele_zugeordnet'])==0) for x in zv)
P(f"- Stufe „hoch“: 464 (1 Ziel: 92, 2 Ziele: 326, 3 Ziele: 46); „mittel“: 202 (1: 58, 2: 137, 3: 7); „niedrig“: 113 (alle 0). Es gibt **keine** Übung mit niedrig und Zielen, keine mit hoch/mittel und 0 Zielen.")
P(f"- Übungen ohne Ziel: Lektionsübungen {ca[('lektionsuebung',True)]} von 569 ({pct(ca[('lektionsuebung',True)],569)}), Zwischenübungen {ca[('zwischen_uebung',True)]} von 210 ({pct(ca[('zwischen_uebung',True)],210)}).")
P(f"- Quelle Randkennung: 66 mal 1 Ziel, 125 mal 2, 17 mal 3; fachlich: 113 mal 0, 84 mal 1, 338 mal 2, 36 mal 3. Doppelte Ziele innerhalb einer Übung: keine.\n")
# 4.4 ungeübte Ziele
P('### 4.4 Die 67 Ziele ohne jede Übung\n')
GR={}
A={'L01-G3S-1':'L01-03','L05-G2S-3':'L05-06'}
C=['L04-G2F-3','L12-G2F-3','L31-GESCHAFFT-1','L32-GESCHAFFT-1','L34-GESCHAFFT-1','L37-GESCHAFFT-2','L44-GESCHAFFT-2','L63-GESCHAFFT-1','L67-GESCHAFFT-1']
Dd=['L02-G+S-1','L02-G+S-2','L08-G+F-1','L08-G+F-2']
Ee=['L05-G2S-1','L08-G1S-2','L27-G1Sa-2','L38-G2S-3','L40-G2S-3','L45-G1S-3','L45-G1F-3','L48-WH1S-3','L50-WH2F-3','L57-G2F-2','L59-G2F-2','L62-GF-2']
Bb={'L01-G2F-1':'L01-02','L02-G3F-2':'L02-08','L08-G1S-1':'L08-06 / L08-07','L10-G1F-3':'L10-03','L18-G1F-1':'L18-03','L20-G2F-1':'L20-04','L28-G2F-3':'L28-05 / L28-06','L28-G+S-3':'L28-09','L29-G2F-1':'L29-06','L31-G1S-1':'L31-05','L33-G1S-3':'L33-04','L34-G1S-3':'L34-03','L34-G2S-3':'L34-05','L35-GS-3':'L35-05 / L35-07','L36-G1S-3':'L36-10 / L36-03','L36-G2F-3':'L36-07','L37-G2S-3':'L37-04','L39-G1S-4':'L39-03 / L39-04','L39-G2S-3':'L39-05 / L39-06','L40-G1S-1':'L40-03','L42-G1S-3':'L42-03','L43-WHS-3':'L43-02 / L43-04','L44-G1S-3':'L44-03','L44-G2S-3':'L44-05','L45-G2Sa-2':'L45-07','L45-G2Sa-3':'L45-05','L45-G2F-3':'L45-05','L45-G2Sb-1':'L45-05 / L45-07','L46-G2S-1':'L46-05','L46-G2S-3':'L46-05','L47-G1S-3':'L47-07','L47-G1F-2':'L47-02','L50-WH2F-2':'L50-03 / L50-04','L50-WH2S-1':'L50-04','L50-WH2S-3':'L50-04','L51-G1F-3':'L51-03','L54-G1F-2':'L54-03','L60-G2S-1':'L60-05','L60-G2F-2':'L60-05','L64-G1S-1':'L64-05 / L64-06'}
used={g for x in zv for g in x['ziele_zugeordnet']}
unused=[x for x in lz.values() if x['typ']!='schritt' and x['id'] not in used]
ids=[x['id'][5:] for x in unused]
allg=set(A)|set(C)|set(Dd)|set(Ee)|set(Bb)
assert set(ids)==allg,(set(ids)^allg)
bd={x['id'][5:]:x for x in unused}
def ub(v):
    import re
    return re.sub(r'L(\d\d)-(\d\d)',lambda m:'U-B%d-L%s-%s'%(1 if int(m.group(1))<=24 else 2 if int(m.group(1))<=50 else 3,m.group(1),m.group(2)),v)
def txt(k):
    x=bd[k];return f"{k} ({x['art']}): {x['text'][:110]}"
def exo(k):
    return [e['id'][2:] for e in um.values() if 'Z-'+k in e['ziel_kandidaten'] or 'Z-B'+('1' if k<'L26' else '2' if k<'L51' else '3')+'-'+k in e['ziel_kandidaten']]
P(f"Anzahl: {len(unused)} (Band 1: {sum(1 for x in unused if x['band']==1)}, Band 2: {sum(1 for x in unused if x['band']==2)}, Band 3: {sum(1 for x in unused if x['band']==3)}). Arten: erkennen {sum(1 for x in unused if x['art']=='erkennen')}, bilden {sum(1 for x in unused if x['art']=='bilden')}, uebersetzen {sum(1 for x in unused if x['art']=='uebersetzen')}; **kein einziges Wortschatzziel** ist ungeübt.\n")
P(f"Einschätzung auf Basis der Übungsbeschreibungen (nicht des Buchs). Hauptbefund: Nur {len(A)} der 67 sind durch die Obergrenze 3 verdrängt; für {len(Bb)} gibt es eine Übung der Lektion, deren Beschreibung das Ziel trägt, die aber nur andere Ziele bekam (meist 2 von 3 möglichen Plätzen belegt). Das Muster „zwei Ziele je Übung“ ist die eigentliche Ursache, nicht die Obergrenze.\n")
P(f'**Gruppe A: Obergrenze 3 Ziele hat es verdrängt ({len(A)})**\n')
for k,v in A.items():P(f"- {txt(k)} — passende Übung: {ub(v)} (hat bereits 3 Ziele; Passung nur mäßig: Beschreibung nennt es nicht ausdrücklich).")
P('')
P(f'**Gruppe B: Passende Übung vorhanden, aber nur andere Ziele zugeordnet, Platz war frei ({len(Bb)})**\n')
for k,v in Bb.items():P(f"- {txt(k)} — passende Übung: {ub(v)}")
P('')
P(f'**Gruppe C: Wird vermutlich nur im Lesetext/Lektionstext bzw. in der Geschafft!-Zusammenfassung geübt ({len(C)})**\n')
for k in C:P(f"- {txt(k)}"+(' — Geschafft!-Zusammenfassung, durch die übrigen Übungen der Lektion mitgeübt.' if 'GESCHAFFT' in k else ' — Lautlehre bzw. Grammatikbegriff, in keiner Übungsbeschreibung genannt.'))
P('')
P(f'**Gruppe D: Wirklich ungeübt ({len(Dd)})**\n')
for k in Dd:P(f"- {txt(k)} — Zusatzstoff (G+), keine Übung der Lektion beschreibt ihn.")
P('')
P(f'**Gruppe E: Unklar ({len(Ee)})**\n')
for k in Ee:
    P(f"- {txt(k)} — Übung der Lektion existiert (Randkennung/Thema nah), Beschreibung deckt das Ziel nicht eindeutig.")
P('')
P(f'Kontext zu den 67: Von 563 Zielen (ohne Schritte) sind 496 (88 %) mindestens einmal zugeordnet. Für die App bedeutet das: Diese 67 Ziele können aus gelösten Aufgaben derzeit keinen Lernstand erhalten; bei {len(A)+len(Bb)} davon (Gruppen A und B) ließe sich das durch eine Ergänzung der Zuordnung beheben.\n')
P('## 5. Dateien\n')
P('- `/home/claude/latein/bestand/uebung_ziel_stichprobe.json`: Stichprobe mit beiden Zuordnungen, Einordnung und Kategorien.')
P('- Arbeitsdateien: `/home/claude/skripte/feinarbeit3/` (Skripte s1-s7, `blind.json`, `meine_zuordnung.json`, `vergleich_roh.json`, `einordnung.json`, `alle_pruefung.json`, Kopien in `eingang/`).')
open(B+'uebung_ziel_stichprobe.md','w').write('\n'.join(out))
# JSON
js=[]
for r in rows:
    i=r['id'];e=um[i]
    js.append({'uebung_id':i,'band':r['band'],'art':r['art'],'lektion_oder_abschnitt':e.get('lektion',e.get('abschnitt')),'taetigkeit':e['taetigkeit'],'thema':e['thema'],'symbole':e['symbole_roh'],
      'vorhanden':{'ziele':r['vorh_ziele'],'faehigkeit':r['vorh_fah'],'sicherheit':r['sicherheit'],'quelle':r['quelle'],'begruendung':r['vorh_begr']},
      'meine':{'ziele':r['meine_ziele'],'kein_ziel_passt':not r['meine_ziele'],'faehigkeit':r['meine_fah'],'sicherheit':r['meine_sich'],'begruendung':r['meine_begr']},
      'vergleich':{'zielmengen':r['kat'],'faehigkeit_gleich':r['fah_gleich'],'jaccard':round(r['jacc'],3)},
      'einordnung':EI.get(i,{'kategorie':'identisch','begruendung':''}),'vorhandenes_zusatzziel_fraglich':i in FRAG})
json.dump({'stand':'2026-12-10','seed':1112,'n':120,'stichprobe':js},open(B+'uebung_ziel_stichprobe.json','w'),ensure_ascii=False,indent=1)
print('ok',len(out))
