import json,collections
d=json.load(open('/home/claude/latein/plan/analyse_bruecken.json'))
W=d['woerter'];F=d['familien'];B=d['bausteine']
ZW='/home/claude/latein/plan/ab_zwischen/'
S=json.load(open(ZW+'stichprobe_idx.json'))
K={'a':'fast geschenkt','b':'gestützt','c':'nackt','d':'falscher Freund'}
o=[]
P=o.append
cl=lambda w:w['erschliessbarkeit']['klasse']
P('# Analyse Brücken, Wortfamilien, Bausteine (Vorschlag, ungeprüft)\n')
P('Stand 12.12.2026. 1272 Lemmata. Lektionen global 1-68 (Band 1 = 1-25, Band 2 = 26-50, Band 3 = 51-68).\n')
P('**Quellenlage:** Zahlen, Zuordnungen zu Band/Lektion/Stufe und alle Listen sind aus den Projektdateien gezählt (Fakten). Deutsche Fremdwörter, englische Wörter, Wortfamilien, Bausteine, Klassen a-d und Warnungen sind **Einschätzung des Helfers ohne Quelle** und nicht von einer Lehrkraft geprüft.\n')
P('Klassen: a = fast geschenkt (starke Brücke, oder Baustein auf früher gelerntes Wort), b = gestützt (mittlere Brücke oder Familienmitglied), c = nackt (nichts), d = falscher Freund (Warnung hat Vorrang).\n')
P('## 1. Fakten: Zahlen\n')
def tab(keyf,keys,title):
    P(f'### {title}\n');P('| '+title.split(" ")[-1]+' | a | b | c | d | gesamt | nackt % |');P('|---|---|---|---|---|---|---|')
    for k in keys:
        ws=[w for w in W if keyf(w)==k];c=collections.Counter(cl(w) for w in ws);n=len(ws)
        P(f"| {k} | {c['a']} | {c['b']} | {c['c']} | {c['d']} | {n} | {100*c['c']/n:.0f} |")
    P('')
c=collections.Counter(cl(w) for w in W)
P('| Klasse | Anzahl | Anteil |');P('|---|---|---|')
for k in 'abcd':P(f'| {k} {K[k]} | {c[k]} | {100*c[k]/len(W):.1f} % |')
P('')
tab(lambda w:w['band'],[1,2,3],'Pro Band')
tab(lambda w:w['stufe'],[1,2,3],'Pro Stufe')
P('### Pro Lektion (nackt-Anteil, absteigend)\n');P('| Lektion | Band | Wörter | nackt | nackt % |');P('|---|---|---|---|---|')
rows=[]
for l in range(1,69):
    ws=[w for w in W if w['lektion']==l]
    if ws: rows.append((100*sum(cl(w)=='c' for w in ws)/len(ws),l,ws[0]['band'],len(ws),sum(cl(w)=='c' for w in ws)))
for p,l,b,n,k in sorted(rows,reverse=True):P(f'| {l} | {b} | {n} | {k} | {p:.0f} |')
P('\nHinweis: Lektionen mit sehr wenigen Wörtern (unter 8) sind statistisch wenig aussagekräftig.\n')
nk=[w for w in W if cl(w)=='c' and w['stufe']==1]
P(f'### Nackte Stufe-1-Wörter (vollständig, {len(nk)})\n')
for w in nk:P(f"- L{w['lektion']} {w['grundform']} = {w['deutsch'].replace(chr(10),' ')}")
P('')
P('## 2. Die 40 größten Wortfamilien (nur Wortfamilien im engen Sinn)\n')
wf=sorted([f for f in F if f['typ']=='wortfamilie'],key=lambda f:-len(f['mitglieder']))
P(f'Insgesamt {len(F)} Gruppen, davon {len(wf)} Wortfamilien, Rest Muster/Funktionswörter.\n')
for f in wf[:40]:
    P(f"**{f['name']}** ({len(f['mitglieder'])}) Anker {f['anker']}: "+'; '.join(f"{m['grundform']} (L{m['lektion']}"+(f", {m['erschliessung']}" if m['erschliessung'] and m['erschliessung']!='Ankerwort' else '')+')' for m in f['mitglieder'])+'\n')
P('## 3. Bausteine\n')
P('| Baustein | Bedeutung | Anzahl | Beispiele | lehrbar ab Lektion (mind. 3 Wörter) | Lautangleichung im Bestand |');P('|---|---|---|---|---|---|')
for b in sorted(B,key=lambda b:-b['n']):
    P(f"| {b['name']} | {b['bedeutung']} | {b['n']} | {', '.join(b['beispiele'])} | {b['lehrbar_ab_lektion'] or 'nicht (unter 3)'} | {b.get('lautangleichung') or ''} |")
P('')
P('## 4. Falsche Freunde und Verwechslungen\n')
P('### Falsche Freunde (Klasse d, Einschätzung des Helfers)\n')
for w in W:
    if w['brücken']['warnung_art']=='falscher_freund':P(f"- L{w['lektion']} {w['grundform']} ({w['deutsch'].replace(chr(10),' ')}): {w['brücken']['warnung']}")
P('\n### Lateininterne Verwechslungen/Hinweise (nicht Klasse d)\n')
for w in W:
    if w['brücken']['warnung_art'] in ('verwechslung','hinweis'):P(f"- L{w['lektion']} {w['grundform']}: {w['brücken']['warnung']}")
P('\n### Scheinverwandte (im Material gleich aussehend, aber NICHT verwandt, nicht als Familie geführt)\n')
P('iacēre (liegen) / -icere (werfen); parēre / parĕre; līber (frei) / liber (Buch); servāre / servus; sōl / sōlus; aestus / aestimāre; ascendere / incendere; discēdere / discere; dēlēre / dēlectāre; equus / aequus; festīnāre / īnfēstus; hortus / hortārī; īnfēstus / īnferī; iter / iterum; lectus / legere; medius / medicus; mōns / mōnstrāre; nūmen / numerus; occultus / cultus; praesēns / sēnsus; sine / sinere; spernere / spērāre; tenebrae / tenēre; verērī / vērus; vestis / vester; vinculum / vincere; vīnum / dīvīnus; vītāre / vīta; volvere / velle; exilium / auxilium; fortis / fortūna; appellāre / pellere; arcessere / arcēre; ingēns / gēns; immēnsus / mēns; immānis / manus; invītus / invidia; dīves / dīversus; mare / amāre; minuere / minārī; ferē, ferus / ferre; hostis / hospes. (mūrus/mūnus: mūnus ist nicht im Bestand.)\n')
P('## 5. Stichprobe (60 Wörter, random.seed(1214))\n')
V={31:'Fehler: Baustein "Verb aus Nomen" falsch zugeordnet (vocāre ist Basisverb), korrigiert',487:'Fehler: Klasse a überzogen (in-+sedēre ist für Kinder nicht erschließbar), jetzt b',1233:'Fehler: Brücke zu dünn, jetzt nur b über Familie',1032:'Fehler: Lapislazuli kennt kaum ein Kind, Brücke entfernt, jetzt c',47:'Fehler: Aperitif kennt kaum ein Kind, Brücke entfernt, jetzt c',1079:'Fehler: Ratio/rational zu schwach, Brücke entfernt',1026:'zweifelhaft: Klasse a nur über dē-+terrēre, ohne eigene Brücke, unverändert a (Entscheidung offen)'}
for i in S:
    w=W[i];P(f"- {w['grundform']} L{w['lektion']} Klasse {cl(w)}: {', '.join(w['brücken']['deutsche_fremdwoerter']+[e['wort'] for e in w['brücken']['englische_woerter']]) or '-'}"+(f" -- {V[i]}" if i in V else ''))
P('\nFehlerquote vorher (Brücken vor Bereinigung): 6 klare Fehler + 1 zweifelhafter von 60 = 10 % (bis 12 %). Beurteilung durch den Helfer selbst, also nicht unabhängig; wegen der unsicheren Einschätzung ist die Quote eher eine Untergrenze. Danach wurden diese Fälle sowie alle zu seltenen Fremdwörter und zu hohen englischen Wörter per Liste entfernt (Klasse a sank von 556 auf 486, nackt stieg von 177 auf 238).')
open('/home/claude/latein/plan/analyse_bruecken.md','w').write('\n'.join(o)+'\n')
# Report numbers
for b in (1,2,3):
    ws=[w for w in W if w['band']==b];cc=collections.Counter(cl(w) for w in ws);print('band',b,dict(cc))
print([ (f['name'],len(f['mitglieder'])) for f in wf[:10]])
print([(b['name'],b['n']) for b in sorted(B,key=lambda b:-b['n'])[:6]])
print(len(nk),[w['grundform'] for w in nk[:20]])
print([(l,b,n,round(p)) for p,l,b,n,k in sorted([r for r in rows if r[3]>=8],reverse=True)[:5]])
