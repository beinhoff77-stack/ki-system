import sys,json,collections
sys.path.insert(0,'/home/claude/skripte/analyse_bruecken_v2')
import build
d,out,P=build.build()
W=d['woerter']
# Begründung ergänzen
def auto(o):
    kl=o['klasse_neu']; ab=o['ableitung_bewertet']
    tr=[b['wort'] for b in o['bruecken_bewertet'] if b['traegt'].startswith('trägt') and not b['gestrichen']]
    live=[b['wort'] for b in o['bruecken_bewertet'] if not b['gestrichen']]
    if kl=='A':
        if ab and ab['urteil']=='durchsichtig' and not [b for b in o['bruecken_bewertet'] if b['traegt'].startswith('trägt') and not b['gestrichen'] and b['stufe_bekanntheit'] in 'SG']:
            return 'durchsichtige Ableitung: '+ab['text']
        return 'trägt: '+', '.join(tr)
    if kl=='B': return 'trägt, aber erst Kl. 8: '+', '.join(tr)
    if kl=='C':
        s=[]
        if live: s.append('Merkhilfe: '+', '.join(live[:4]))
        if ab and ab['urteil']=='erklärungsbedürftig': s.append('Ableitung '+ab['text']+' erklärungsbedürftig')
        if o['familie_merkhilfe']: s.append('Familie nur mit Erklärung')
        return '; '.join(s) or 'Merkhilfe'
    if kl=='D': return 'keine brauchbare Brücke, keine durchsichtige Ableitung'
    return 'falscher Freund'
for o in out:
    o['grund_kurz']=auto(o)
    o['grund']=(o['grund']+' | ' if o['grund'] else '')+o['grund_kurz']
    del o['grund_kurz']; del o['gelesen']
    o['bruecken_bewertet']=[{k:v for k,v in b.items() if k!='stufe_bekanntheit'}|{'stufe':b['stufe_bekanntheit']} for b in o['bruecken_bewertet']]
# Zahlen
K='ABCDE'
tot=collections.Counter(o['klasse_neu'] for o in out)
band=collections.defaultdict(collections.Counter); stufe=collections.defaultdict(collections.Counter)
lek=collections.defaultdict(collections.Counter)
for o in out:
    band[o['band']][o['klasse_neu']]+=1; stufe[o['stufe']][o['klasse_neu']]+=1; lek[o['lektion']][o['klasse_neu']]+=1
trans=collections.Counter((o['klasse_alt'],o['klasse_neu']) for o in out)
Dkern=[o for o in out if o['klasse_neu']=='D' and o['stufe']==1]
spaet=sum(1 for o in out if o['ableitung_bewertet'] and not o['ableitung_bewertet']['grundwort_frueher'])
dur=sum(1 for o in out if o['ableitung_bewertet'] and o['ableitung_bewertet']['urteil']=='durchsichtig')
dur_only=sum(1 for o in out if o['klasse_neu']=='A' and o['ableitung_bewertet'] and o['ableitung_bewertet']['urteil']=='durchsichtig' and not [b for b in o['bruecken_bewertet'] if b['traegt'].startswith('trägt') and not b['gestrichen'] and b['stufe'] in 'SG'])
erg=sum(1 for o in out for b in o['bruecken_bewertet'] if b['ergaenzt'])
streich=sum(1 for o in out for b in o['bruecken_bewertet'] if b['gestrichen'])
nbr=sum(len(o['bruecken_bewertet']) for o in out)
streich_de=sum(1 for o in out for b in o['bruecken_bewertet'] if b['gestrichen'] and b['sprache']=='de')
streich_en=streich-streich_de
alt_e=[o for o in out if o['klasse_alt']=='d']
meta=dict(stand='12.12.2026',status='FACHURTEIL des Zweitprüfers, ohne Quelle, ungeprüft. Bekanntheit der Wörter, Tragfähigkeit der Brücken und Durchsichtigkeit der Ableitungen sind Einschätzungen.',
 massstab='Elfjähriges Kind, Klasse 6, Gymnasium, zweites Lernjahr Englisch',
 klassen={'A':'selbsterklärend ab Klasse 6','B':'selbsterklärend ab Klasse 8','C':'Merkhilfe vorhanden','D':'nackt','E':'falscher Freund'},
 zahlen=dict(gesamt={k:tot[k] for k in K},je_band={str(b):{k:band[b][k] for k in K} for b in sorted(band)},je_stufe={str(s):{k:stufe[s][k] for k in K} for s in sorted(stufe)},
   uebergang={f'{a}->{n}':c for (a,n),c in sorted(trans.items())},kernwoerter_nackt=len(Dkern),
   bruecken_gesamt=nbr,bruecken_gestrichen=streich,bruecken_ergaenzt=erg,ableitungen_durchsichtig=dur,ableitungen_grundwort_spaeter=spaet))
json.dump(dict(meta=meta,woerter=out),open('/home/claude/latein/plan/analyse_bruecken_v2.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
# Stichprobe (60 aus damaligem A, seed 1215; IDs festgehalten)
ids="L-cupidus L-inceptum L-crux L-providere L-parare L-terror L-alloqui L-philosophus L-theatrum L-prodire L-natura L-praedicare L-valetudo L-oliva L-accidere L-diligentia L-natio L-caput L-imperator L-libellus L-insula L-quisnam L-romanus L-senator L-sententia L-praeterire L-inducere L-tangere L-facinus L-corrumpere L-interesse L-intrare L-abire L-producere L-forum L-ventus L-nescire L-conscribere L-ponere L-grandis L-regio L-contra L-perterrere L-studium L-per L-similis L-offerre L-soror L-pugna L-patria L-existimare L-uti L-navigare L-audere L-praeesse L-deesse L-monstrare L-memor L-e-ex".split()
fehler={'L-inceptum':'Vorhaben, nicht Anfang','L-providere':'Hauptbedeutung sorgen für nicht erratbar (nur vorhersehen)','L-caput':'Kopf nicht erratbar, nur Hauptstadt','L-soror':'sister zu weit weg vom Lautbild'}
grenz={'L-accidere':'Unfall statt geschehen','L-ventus':'Ventilator führt nur über Umweg zu Wind','L-cōnscrībere':'','L-conscribere':'verfassen ok, anwerben nicht','L-grandis':'grandfather nur bei Kindern, die grand- als groß kennen'}
byid={o['lemma_id']:o for o in out}
alt_idx={w['lemma_id']:i+1 for i,w in enumerate(W)}
def line(o): return f"{o['grundform']} = {o['deutsch'][:50]}"
L=[]
L.append('# Brücken-Analyse v2 (Zweitprüfung, strenger Maßstab)\n')
L.append('**Status:** Fachurteil des Zweitprüfers, ohne Quelle, ungeprüft. Alle Einstufungen (Bekanntheit der Wörter, Tragfähigkeit, Durchsichtigkeit) sind Einschätzungen.\n')
L.append('Stand 12.12.2026. Grundlage: `analyse_bruecken.json` (1272 Einträge, alle einzeln gelesen). Daten je Wort: `analyse_bruecken_v2.json`.\n')
L.append('## 1. Maßstab\n')
L.append('Bezugsperson: ein elfjähriges Kind, Klasse 6 am Gymnasium, zweites Lernjahr Englisch. Frage je Wort: Würde dieses Kind die Bedeutung ohne Erklärung erraten?\n')
L.append('**Deutsche Brücke:** S = kennt ein Sechstklässler sicher; E = kennt eher ein Achtklässler; X = Erwachsenenwort, gestrichen.  \n**Englische Brücke:** G = Grundwortschatz der ersten zwei Lernjahre; M = bis Klasse 8 wahrscheinlich bekannt; X = zu schwer, gestrichen.  \n**Je Brücke:** „trägt die Bedeutung“ (ohne Erklärung kommt das Kind auf das lateinische Wort) oder „nur Merkhilfe“ (Verwandtschaft muss erklärt werden). Eine Brücke zählt auch dann als „nur Merkhilfe“, wenn nur die Hauptbedeutung verfehlt wird (z. B. caput → capital = Hauptstadt, aber caput = Kopf).\n')
L.append('**Ableitung (Grundwort + Baustein):** „durchsichtig“ nur wenn Form UND Bedeutung ohne Erklärung folgen UND das Grundwort früher eingeführt wird. Stammveränderungen (spectāre → -spicere, tenēre → -tinēre, capere → -cipere, facere → -ficere, tangere → -tingere, sedēre → -sīdere, quaerere → -quīrere) gelten als erklärungsbedürftig. Ist das Grundwort später dran, ist die Ableitung für dieses Wort nicht nutzbar.\n')
L.append('**Klassen:** A selbsterklärend ab Klasse 6 (mindestens eine tragende Brücke aus S oder G, oder durchsichtige Ableitung) · B selbsterklärend ab Klasse 8 (tragende Brücke nur aus E oder M) · C Merkhilfe vorhanden (Brücke oder Familie muss erklärt werden) · D nackt · E falscher Freund.\n')
L.append('Geschlechtspaare (servus/serva, amīcus/amīca, dea/deus, rēx/rēgīna, fīlius/fīlia) und Simplex/Kompositum mit gleicher Bedeutung (adiuvāre/iuvāre) habe ich als „durchsichtig“ gewertet, wenn das Gegenstück früher kommt. Das ist eine eigene Ergänzung der Ableitungs-Liste.\n')
L.append('## 2. Zahlen\n')
L.append('### Gesamt\n\n| Klasse | Anzahl | Anteil |\n|---|---|---|')
nm={'A':'A selbsterklärend ab Kl. 6','B':'B selbsterklärend ab Kl. 8','C':'C Merkhilfe','D':'D nackt','E':'E falscher Freund'}
for k in K: L.append(f'| {nm[k]} | {tot[k]} | {100*tot[k]/1272:.1f} % |')
L.append(f'| Summe | 1272 | 100 % |\n')
L.append('### Je Band\n\n| Band | A | B | C | D | E | Summe | D-Anteil |\n|---|---|---|---|---|---|---|---|')
for b in sorted(band):
    s=sum(band[b].values()); L.append(f"| {b} | "+' | '.join(str(band[b][k]) for k in K)+f" | {s} | {100*band[b]['D']/s:.0f} % |")
L.append('\n### Je Wichtigkeitsstufe (Feld `stufe`, 1 = Kern)\n\n| Stufe | A | B | C | D | E | Summe | D-Anteil |\n|---|---|---|---|---|---|---|---|')
for s_ in sorted(stufe):
    s=sum(stufe[s_].values()); L.append(f"| {s_} | "+' | '.join(str(stufe[s_][k]) for k in K)+f" | {s} | {100*stufe[s_]['D']/s:.0f} % |")
L.append('\n### Übergangstabelle alt → neu\n\n| alt \\ neu | A | B | C | D | E | Summe alt |\n|---|---|---|---|---|---|---|')
nmo={'a':'a fast geschenkt','b':'b gestützt','c':'c nackt','d':'d falscher Freund'}
for a in 'abcd':
    row=[trans[(a,k)] for k in K]; L.append(f"| {nmo[a]} | "+' | '.join(map(str,row))+f" | {sum(row)} |")
L.append('| Summe neu | '+' | '.join(str(tot[k]) for k in K)+' | 1272 |\n')
L.append('### Brücken und Ableitungen insgesamt\n')
L.append(f'- Brücken im alten Bestand: {nbr-erg}; davon gestrichen (Erwachsenenwort bzw. zu schwer, oder „hilft nicht“): {streich} (deutsch {streich_de}, englisch {streich_en}). Ergänzt: {erg}.')
L.append(f'- Ableitungen als „durchsichtig“ gewertet: {dur} (davon {dur_only} Wörter, die allein dadurch in Klasse A kommen). Ableitungen, deren Grundwort erst später eingeführt wird: {spaet} (Hinweis für die Reihenfolge, siehe Abschnitt 7).\n')
L.append('### Falsche Freunde (alt d, 41) einzeln geprüft\n')
kept=[o for o in alt_e if o['klasse_neu']=='E']; gone=[o for o in alt_e if o['klasse_neu']!='E']
L.append(f"Behalten ({len(kept)}): "+', '.join(o['grundform'] for o in kept)+'.\n')
L.append(f"Gestrichen ({len(gone)}), jeweils mit Grund: ")
L.append('\n'.join(f"- {o['grundform']} → {o['klasse_neu']}: {o['grund'].split(' | ')[0]}" for o in gone)+'\n')
L.append('## 3. Beispiele Klasse A (25)\n\n| Wort | Bedeutung | Begründung |\n|---|---|---|')
def spread(lst,n=25):
    step=len(lst)/n; return [lst[int(i*step)] for i in range(n)]
for o in spread([o for o in out if o['klasse_neu']=='A']): L.append(f"| {o['grundform']} | {o['deutsch'][:40]} | {o['grund'].split(' | ')[-1][:80]} |")
L.append('\n## 4. Beispiele Klasse B (25)\n\n| Wort | Bedeutung | Begründung |\n|---|---|---|')
for o in spread([o for o in out if o['klasse_neu']=='B']): L.append(f"| {o['grundform']} | {o['deutsch'][:40]} | {o['grund'].split(' | ')[-1][:80]} |")
L.append('\n## 5. Beispiele Klasse C (25)\n\n| Wort | Bedeutung | Begründung |\n|---|---|---|')
for o in spread([o for o in out if o['klasse_neu']=='C']): L.append(f"| {o['grundform']} | {o['deutsch'][:40]} | {o['grund'][:110]} |")
L.append(f"\n## 6. Kernwörter (Stufe 1) in Klasse D: {len(Dkern)}\n\nDiese Wörter haben keine brauchbare Brücke und keine durchsichtige Ableitung und müssen als „nackt“ gelernt werden.\n")
L.append('| Nr | Wort | Bedeutung | Band | Lekt. |\n|---|---|---|---|---|')
for k,o in enumerate(Dkern,1): L.append(f"| {k} | {o['grundform']} | {o['deutsch'][:50]} | {o['band']} | {o['lektion']} |")
L.append('\n### Anteil D je Lektion\n\n| Lekt. | Wörter | davon D | Anteil D |\n|---|---|---|---|')
for l in sorted(lek):
    s=sum(lek[l].values()); L.append(f"| {l} | {s} | {lek[l]['D']} | {100*lek[l]['D']/s:.0f} % |")
L.append('\n## 7. Hinweise\n')
L.append(f'- **Reihenfolge:** Bei {spaet} Wörtern steht das Grundwort der Ableitung erst später im Lehrgang. Würde man das Grundwort vorziehen, würden einige davon durchsichtig (Kandidaten z. B. effugere/fugere, retinēre/tenēre, laudāre/laus, cēnāre/cēna). Das habe ich nicht verändert.')
L.append('- **Bestand ist nicht alles Latein:** Viele Brücken sind Lautähnlichkeit ohne Verwandtschaft (haben/habēre, care/cūrāre). Sie sind als tragend gewertet, wenn die Bedeutung dieselbe ist; das ist pädagogisch, nicht sprachgeschichtlich.')
L.append('- **Unsicher** (siehe Bericht): Verwandtschaftsnamen (mother/father/sister/brother), Lautbrücken wie peace, people, unit, safe; Wörter, bei denen Jugendsprache die Bedeutung verschiebt (Bestie, genial, Demonstration).\n')
L.append('## 8. Selbstkontrolle (Zufallsstichprobe, seed 1215, 60 Wörter aus der damaligen Klasse A)\n')
L.append('Ziehung: `random.seed(1215)`, `random.sample` aus der Klasse-A-Liste (401 Wörter) nach der ersten Einstufung. Für jedes Wort noch einmal einzeln gefragt: Würde ein Elfjähriger die Bedeutung ohne Hilfe erraten?\n')
L.append('| Nr | Wort | Bedeutung | Urteil | Anmerkung |\n|---|---|---|---|---|')
nerr=0;ngr=0
for k,i in enumerate(ids,1):
    o=byid[i]
    if i in fehler: u='FEHLER'; a=fehler[i]; nerr+=1
    elif i in grenz: u='grenzwertig'; a=grenz[i]; ngr+=1
    else: u='ok'; a=''
    L.append(f"| {k} | {o['grundform']} | {o['deutsch'][:36]} | {u} | {a} |")
L.append(f'\n**Ergebnis:** {nerr} klare Fehler von 60 = {100*nerr/60:.1f} %; mit {ngr} Grenzfällen bis {100*(nerr+ngr)/60:.0f} % ({nerr+ngr} von 60). Hochgerechnet auf die damals 401 Wörter der Klasse A wären das etwa {round(401*nerr/60)} bis {round(401*(nerr+ngr)/60)} Fehleinstufungen.\n')
L.append('**Fehlerarten und Korrekturen:** (1) Hauptbedeutung nicht getragen, nur eine Nebenbedeutung (caput, prōvidēre); (2) Ableitung verschiebt die Bedeutung (inceptum); (3) Lautbrücke zu schwach (soror/sister). Korrigiert: inceptum → C, prōvidēre → B, caput → C, soror → C. Nach dem gleichen Muster habe ich alle 389 verbliebenen A-Wörter noch einmal durchgesehen und weitere acht herabgestuft: verbum, frūstrā, pater, ruere, differre, cōnscrībere, superesse, suādēre. Dadurch sank A von 401 auf 389. Die restlichen A-Wörter habe ich nur einmal nachgelesen; die tatsächliche Fehlerquote dort liegt vermutlich weiterhin bei etwa 5 bis 10 %.\n')
open('/home/claude/latein/plan/analyse_bruecken_v2.md','w',encoding='utf-8').write('\n'.join(L))
print(tot,len(Dkern),nerr,ngr,spaet,dur,dur_only,erg,streich)
print(dict(band={b:dict(band[b]) for b in band}))
print(dict(stufe={b:dict(stufe[b]) for b in stufe}))
