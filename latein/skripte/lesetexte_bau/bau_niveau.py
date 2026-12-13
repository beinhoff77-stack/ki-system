import json,csv,statistics as st,re
B='/home/claude/latein/bestand/'
d=json.load(open(B+'lesetexte.json'))
Z=[x for x in json.load(open(B+'lernziele.json')) if x['typ']=='schritt']
LM=json.load(open(B+'lemmata.json'))
neu_lem={(r['band'],r['lektion']):r['neue_lemmata'] for r in LM['zahlen']['kumuliert_je_lektion']}
# Kontrolle über erste_einfuehrung
ctrl={}
for l in LM['lemmata']:
    e=l['erste_einfuehrung']; ctrl[(e['band'],e['lektion'])]=ctrl.get((e['band'],e['lektion']),0)+1
LK={(r['band'],r['lektion']):r for r in json.load(open(B+'lektionen.json'))['lektionen']}
schr={};schr_ohne={}
for x in Z:
    k=(x['band'],x['lektion']); schr[k]=schr.get(k,0)+1
    if not re.search(r'-(WH|GESCHAFFT)',x['id']): schr_ohne[k]=schr_ohne.get(k,0)+1
rows=[]
for l in d['lektionen']:
    k=(l['band'],l['lektion'])
    h=[t for t in l['lesetexte'] if t['rolle']=='haupt'][0]
    e=[t for t in l['lesetexte'] if t['rolle']=='einstieg']
    wps=round(h['woerter_latein']/h['saetze'],1) if h['woerter_latein'] and h['saetze'] else None
    rows.append({'Band':k[0],'Lektion':k[1],'Titel Haupttext':h['titel'],'Textsorte':h['textsorte'],'Wörter Haupttext':h['woerter_latein'],
        'Wörter Status':h['woerter_latein_status'],'Sätze':h['saetze'],'Wörter je Satz':wps,'längster Satz':h['laengster_satz_woerter'],'Fußnoten':h['hilfen']['fussnoten_anzahl'],
        'Wörter Einstiegsstück':(e[0]['woerter_latein'] if e else None),'Neue Grammatikschritte':schr.get(k,0),'davon ohne Wiederholung/Geschafft':schr_ohne.get(k,0),
        'Neue Lemmata':neu_lem.get(k),'Schwierigkeit 1-5':h['schwierigkeit_1_5'],'Quelle':h['quelle_datei'].replace('.json','')})
cols=list(rows[0].keys())
with open(B+'niveau_je_lektion.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=cols,delimiter=';');w.writeheader()
    for r in rows: w.writerow({c:('' if r[c] is None else r[c]) for c in cols})
# Konsistenzprüfungen
abw=[]
for r in rows:
    k=(r['Band'],r['Lektion'])
    if r['Neue Lemmata']!=ctrl.get(k,0): abw.append(f"Lemmata B{k[0]} L{k[1]}: Tabelle {r['Neue Lemmata']} / erste_einfuehrung {ctrl.get(k,0)}")
    if r['Neue Grammatikschritte']!=LK[k]['anzahl_grammatikschritte']: abw.append(f"Schritte B{k[0]} L{k[1]}: lernziele {r['Neue Grammatikschritte']} / lektionen.json {LK[k]['anzahl_grammatikschritte']}")
def stat(vals):
    v=[x for x in vals if x is not None]
    return (round(st.mean(v),1),min(v),max(v)) if v else (None,None,None)
num=['Wörter Haupttext','Sätze','Wörter je Satz','längster Satz','Fußnoten','Wörter Einstiegsstück','Neue Grammatikschritte','Neue Lemmata','Schwierigkeit 1-5']
agg={}
for b in (1,2,3):
    agg[b]={c:stat([r[c] for r in rows if r['Band']==b]) for c in num}
# Sprünge
SCHW={'Wörter je Satz':2.0,'längster Satz':5,'Fußnoten':4,'Neue Grammatikschritte':2}
sp={1:[],2:[],3:[]}
for i in range(1,len(rows)):
    a,b=rows[i-1],rows[i]
    if a['Band']!=b['Band']: continue
    for c,s in SCHW.items():
        if a[c] is None or b[c] is None: continue
        dl=round(b[c]-a[c],1)
        if abs(dl)>=s: sp[b['Band']].append((b['Lektion'],c,a[c],b[c],dl))
def fmt(x): return '–' if x is None else str(x)
L=[]
L.append('# Niveau je Lektion – Adeamus! Ausgabe C, Band 1–3 (68 Lektionen)\n')
L.append('Stand 11.12.2026. Quelle der Textmaße: sechs Helfer-Auswertungen (`/home/claude/latein/bestand/lesetexte.json`), Grammatikschritte aus `lernziele.json`, neue Lemmata aus `lemmata.json` (Tabelle `kumuliert_je_lektion`).\n')
L.append('**Hinweis: Die Schwierigkeitsnoten stammen von sechs verschiedenen Helfern und sind zwischen den Bereichen nicht geeicht.** Sie sind Meinung, die übrigen Spalten Zählwerte.\n')
L.append('Spaltenerklärung: Wörter/Sätze/längster Satz/Fußnoten beziehen sich auf den Hauptlesetext (S+3). Wörter je Satz = Wörter ÷ Sätze (eigene Rechnung, eine Dezimale). „Neue Grammatikschritte“ = alle Einträge vom Typ `schritt` in `lernziele.json` für die Lektion (enthält Wiederholungs- und „Geschafft!“-Einträge); die Spalte „davon ohne Wiederholung/Geschafft“ lässt diese weg. „–“ = kein Wert (Einstiegsstück fehlt bzw. nicht erfasst). Wortzahlen sind bis auf die unten genannten Ausnahmen gezählt (Spalte „Status“).\n')
exc=[ (r['Band'],r['Lektion']) for r in rows if r['Wörter Status']!='gezaehlt']
L.append('Haupttexte mit geschätzter Wortzahl: '+(', '.join(f'B{b} L{l}' for b,l in exc) if exc else 'keine')+'. Satzzahlen und längster Satz sind laut Helfern teils Zählung, teils Schätzung (nicht je Wert gekennzeichnet).\n')
for b in (1,2,3):
    L.append(f'\n## Band {b}\n')
    L.append('| L | Titel Haupttext | Textsorte | Wörter | Sätze | W/Satz | längster Satz | Fußn. | Wörter Einstieg | Schritte (ohne WH/G!) | neue Lemmata | Schw. |')
    L.append('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for r in rows:
        if r['Band']==b:
            L.append(f"| {r['Lektion']} | {r['Titel Haupttext']} | {r['Textsorte']} | {fmt(r['Wörter Haupttext'])} | {fmt(r['Sätze'])} | {fmt(r['Wörter je Satz'])} | {fmt(r['längster Satz'])} | {fmt(r['Fußnoten'])} | {fmt(r['Wörter Einstiegsstück'])} | {r['Neue Grammatikschritte']} ({r['davon ohne Wiederholung/Geschafft']}) | {fmt(r['Neue Lemmata'])} | {fmt(r['Schwierigkeit 1-5'])} |")
    L.append(f'\n**Band {b}: Mittelwert / Min / Max**\n')
    L.append('| Kennzahl | Mittelwert | Min | Max |\n|---|---|---|---|')
    for c in num: L.append(f"| {c} | {fmt(agg[b][c][0])} | {fmt(agg[b][c][1])} | {fmt(agg[b][c][2])} |")
    L.append(f'\n**Band {b}: Sprünge zwischen aufeinanderfolgenden Lektionen** (nur Zahlen; Schwellen: Wörter je Satz ±{SCHW["Wörter je Satz"]}, längster Satz ±{SCHW["längster Satz"]}, Fußnoten ±{SCHW["Fußnoten"]}, Grammatikschritte ±{SCHW["Neue Grammatikschritte"]})\n')
    if not sp[b]: L.append('- keine')
    for l,c,x,y,dl in sp[b]: L.append(f"- L{l-1}→L{l}: {c} {x} → {y} ({'+' if dl>0 else ''}{dl})")
L.append('\n## Hinweise zur Prüfung der Zahlen\n')
L.append('- Abgleich neue Lemmata (Tabelle `kumuliert_je_lektion`) gegen Zählung über `erste_einfuehrung`: '+('keine Abweichung' if not [a for a in abw if a.startswith('Lemmata')] else '; '.join(a for a in abw if a.startswith('Lemmata'))))
L.append('- Abgleich Grammatikschritte `lernziele.json` gegen `anzahl_grammatikschritte` in `lektionen.json`: '+('keine Abweichung' if not [a for a in abw if a.startswith('Schritte')] else '; '.join(a for a in abw if a.startswith('Schritte'))))
L.append('- Band 1 L25 hat laut Bestand keine Grammatikschritte (Wiederholungs-/Abschlusslektion); Wert 0 ist dort kein Fehlwert.')
open(B+'niveau_je_lektion.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
json.dump({'agg':{str(b):agg[b] for b in agg},'spruenge':{str(b):sp[b] for b in sp},'abw':abw},open('/home/claude/skripte/lesetexte_bau/niveau_ergebnis.json','w'),ensure_ascii=False,indent=1)
print(abw); 
for b in agg: print(b,agg[b])
for b in sp: print(b,len(sp[b]),sp[b])
