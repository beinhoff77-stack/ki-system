import sys, json, collections; sys.path.insert(0,'/home/claude/skripte/analyse_verwechslung')
J=json.load(open('/home/claude/latein/plan/analyse_verwechslung.json'))
A=J['A_woerter']; B=J['B_endungen']['endungen']; B2=J['B_endungen']['pronomen_ganzformen']; C=J['C_formgleiche_wortformen']; D=J['D_kasus_fallen']; E=J['E_pro_lektion']
Cmap={g['id']:g for g in C['alle_gruppen']}; topC=[Cmap[i] for i in C['top_nach_lemmamenge']]
o=[]
w=o.append
def esc(s): return str(s).replace('|','/').replace('\n',' ')
w('# Analyse Verwechslungsgefahr (Latein-App)\n')
w('Stand: 12.12.2026, Fassung 1, ungeprüft. Maschinenlesbar: `/home/claude/latein/plan/analyse_verwechslung.json`. Skripte: `/home/claude/skripte/analyse_verwechslung/`.\n')
w('**Lesehinweis.** In jedem Abschnitt gilt: **Fakten** = per Skript aus `lemmata.json`, `woerter.json`, `lernziele.json` und den Band-3-Formentabellen berechnet. **Einschätzung** = mein Fachurteil (handgeschriebene Tipps, Gefahrenbeschreibungen, Prioritäten, Kasus-Hinweise) und steht in eigenen Kästen bzw. Spalten.\n')
w('Wichtige Grenzen: (1) Die Wichtigkeitsstufen (S1 Kern, S2 wichtig, S3 Rand) stammen aus `wichtigkeit_woerter_v2.json`, einem *Vorschlag Fassung 2, ungeprüft*. (2) Längenzeichen werden beim Vergleich ignoriert, sofern nicht anders vermerkt (so sieht es ein Kind beim Hören/Tippen ohne Makron). (3) „ab Lektion“ = Lektion, in der das zweite Wort bzw. die zweite Lesart erstmals verfügbar ist (Wortschatz laut `erste_einfuehrung`, Kasus/Tempus laut `lernziele.json`). (4) Formen in C sind nur regelmäßig gebildete Formen; Sonderfälle (deus, domus, bos, dare-Komposita, iter, os, senex, sol) sind ausgenommen.\n')

n_h=collections.Counter(p['prioritaet'] for p in A['paare'])
arten=collections.Counter(a['art'] for p in A['paare'] for a in p['arten'])
w('## 1. Zahlen\n')
w('| Liste | Anzahl | Bemerkung |\n|---|---|---|')
w(f"| A Wortpaare (VW) | {len(A['paare'])} | Einschätzung Priorität: hoch {n_h['hoch']}, mittel {n_h['mittel']}, niedrig {n_h['niedrig']}; {len(A['gestrichen'])} Kandidaten nach Durchsicht gestrichen |")
w(f"| A Bedeutungsgruppen (VG) | {len(A['gruppen_bedeutung'])} | Typ 4, ähnliche deutsche Bedeutung |")
w(f"| A Komposita-Familien (VF) | {len(A['familien_komposita'])} | Typ 5, gleiche Stammform + verschiedene Präfixe |")
w(f"| B Endungen (ME) | {len(B)} | ohne Längenzeichen zusammengefasst; {sum(1 for e in B if e['n_lesarten']>=3)} mit mindestens 3 Lesarten |")
w(f"| B Pronomen-Ganzformen (MP) | {len(B2)} | davon {sum(1 for e in B2 if e['regelhaft'])} nur regelhafte Neutrum-/Dat.-Abl.-Pl.-Gleichheit |")
w(f"| C formgleiche Wortformen (FG) | {len(C['alle_gruppen'])} Formgruppen | {len(topC)} verschiedene Wortpaare/-gruppen; {sum(1 for g in C['alle_gruppen'] if g['streng_gleich'])} Formgruppen auch mit Längenzeichen identisch |")
w(f"| D Kasus-Fallen (KF) | {len(D)} | {sum(1 for r in D if r['wortart'].startswith('prae'))} Präpositionen, Rest Verben/Adjektive |")
w('')
w('Typen der Wortpaare (ein Paar kann mehrere Typen haben): '+'; '.join(f'{k} {v}' for k,v in arten.most_common())+'.\n')

w('## 2. Teil A: Verwechselbare Wörter\n')
w('### 2.1 Die 30 wichtigsten Wortpaare\n')
w('Fakten: Wörter, Typ, Lektion des zweiten Wortes, Stufen. Einschätzung: Score (Skript-Heuristik: Typ + Stufe + Nähe der Einführung) und Tipp (handgeschrieben, soweit `tipp_quelle` = hand).\n')
w('| ID | Wörter | Typ | ab L | Stufen | Score | Tipp (Einschätzung) |\n|---|---|---|---|---|---|---|')
top=sorted(A['paare'],key=lambda p:(-p['score'],p['ab_lektion']))[:30]
for p in top:
    ws=' / '.join(f"{x['grundform']} ({esc(x['deutsch'])[:28]})" for x in p['woerter'])
    w(f"| {p['id']} | {ws} | {', '.join(a['art'].split('_',1)[1] for a in p['arten'])} | {p['ab_lektion']} | {'/'.join(map(str,p['stufen']))} | {p['score']} | {esc(p['tipp'])} |")
w('')
w('### 2.2 Bedeutungsgruppen (Typ 4)\n')
w('| ID | Gruppe | Mitglieder | ab L (2. Wort) | Gefahr / Unterscheidung (Einschätzung) |\n|---|---|---|---|---|')
for g in sorted(A['gruppen_bedeutung'],key=lambda g:(-g['anzahl_stufe1'],g['ab_lektion_zweites_wort'] or 0)):
    w(f"| {g['id']} | {esc(g['name'])} | {', '.join(m['grundform'] for m in g['mitglieder'])} | {g['ab_lektion_zweites_wort']} | {esc(g['gefahr'])} {esc(g['unterscheidung'])} |")
w('')
w('### 2.3 Komposita-Familien (Typ 5)\n')
w('| ID | Familie | Mitglieder | ab L (2. Wort) |\n|---|---|---|---|')
for g in A['familien_komposita']:
    w(f"| {g['id']} | {esc(g['name'])} | {', '.join(m['grundform'] for m in g['mitglieder'])} | {g['ab_lektion_zweites_wort']} |")
w('')
w('### 2.4 Gestrichene Kandidaten\n')
rg=collections.Counter(esc(x.get('grund',x.get('begruendung','')))[:70] for x in A['gestrichen'])
w(f"{len(A['gestrichen'])} automatisch gefundene Kandidaten habe ich nach Durchsicht gestrichen (Gründe mit Häufigkeit, vollständige Liste im JSON unter `A_woerter.gestrichen`):\n")
for k,v in rg.most_common(8): w(f'- {v}x: {k}')
w('')

w('## 3. Teil B: Mehrdeutige Endungen\n')
w('Fakten: Lesarten je Endung (Funktionsbezeichnung ohne Rücksicht auf Deklinations-/Konjugationsklasse gezählt), Zeitstrahl nach `lernziele.json`, betroffene Wörter = Lemmata, die diese Endung in irgendeiner regelmäßigen Form tragen und bis zu dieser Lektion bekannt sind (Gesamtzahl). Rangfolge = Lesarten × betroffene Wörter, Endungen ohne Längenzeichen. Verbalendungen (-et, -ent, -ētur …) kommen je Person mehrfach vor und erscheinen deshalb als Familie weit oben: Einschätzung dazu in Abschnitt 8.\n')
w('| Rang | ID | Endung | Lesarten | Wörter | Produkt | Zeitstrahl (Lektion: neue Lesarten) |\n|---|---|---|---|---|---|---|')
for e in B[:25]:
    zs='; '.join(f"L{z['lektion']}: {', '.join(z['neue_lesarten'])}" for z in e['zeitstrahl'])
    w(f"| {e['rang']} | {e['id']} | -{'/'.join(e['schreibweisen_mit_laengenzeichen'])} | {e['n_lesarten']} | {e['n_woerter']} | {e['produkt']} | {esc(zs)} |")
w('')
w('Beispiel Zeitstrahl-Satz (aus den Daten): ab Lektion 6 hat -ī drei Lesarten (Nom. Pl., Imp. Sg. der i-Konjugation, Dat. Sg. der konsonantischen Deklination), ab Lektion 7 vier (Gen. Sg.), ab 8 fünf (Abl. Sg.).\n')
w('### 3.2 Pronomen-Ganzformen mit mehreren Lesarten\n')
w(f"{len(B2)} Ganzformen. Nicht-regelhafte (also wirklich irritierende) Beispiele: "+'; '.join(f"{e['form']} ({e['pronomen']}, ab L{e['ab_lektion']}: {', '.join(l['lesart']+' '+l['genera'] for l in e['lesarten'])})" for e in B2 if not e['regelhaft'])[:1800]+'.\n')

w('## 4. Teil C: Formgleiche Wortformen verschiedener Wörter\n')
w('Fakten: Formen aus regelmäßiger Bildung; Vergleich ohne Längenzeichen („streng“ = auch mit Längenzeichen identisch). Pro Wortpaar steht eine Beispielform (die übrigen Formen der Paarung siehe JSON, Feld `n_formen_im_lemmapaar`). Sortierung nach Score (Stufen, strenge Gleichheit, Wortart-Wechsel, frühe Lektion).\n')
w('| ID | Form | streng | ab L | Lesarten je Wort | weitere Formen |\n|---|---|---|---|---|---|')
for g in topC[:30]:
    ls=' <br> '.join(f"{x['grundform']} (S{x['stufe']}): "+', '.join(r['lesart'] for r in x['lesarten'])[:90] for x in g['lesarten'])
    w(f"| {g['id']} | {'/'.join(g['formen_mit_laengenzeichen'])} | {'ja' if g['streng_gleich'] else 'nur ohne Makron'} | {g['ab_lektion']} | {esc(ls)} | {g['n_formen_im_lemmapaar']-1} |")
w('')
w('Genannte Beispiele der Auftraggeber: līberī (FG-%s), dūcis (dūcere / dux), legī (legere Inf. Pass. und Perf. / lēx Dat.), amor (amāre Pass. 1. Sg. / amor), regēs (regere Fut. / rēx Pl.), vīs (velle / vīs) sind alle erfasst (JSON, Suche nach `form_ohne_laengenzeichen`).\n'%next(g['id'] for g in C['alle_gruppen'] if g['form_ohne_laengenzeichen']=='liberi'))

w('## 5. Teil D: Kasus-Fallen\n')
w('Fakten: Angaben „(m. Dat./Abl./Akk./Gen.)“ aus `woerter.json` und den Bedeutungsangaben; Lektion = erste Fundstelle der Kasusangabe. Nicht aufgenommen: „(m. Konj.)“, „(m. Ind.)“, „(m. Inf.)“, AcI, NcI, Komparativ, Gerundivum. Einschätzung: Spalte „Deutsch legt anderen Kasus nahe“ (stark = deutsches Verb/Adjektiv regiert anderen Kasus bzw. Präposition, leicht = nur Präposition/Stil weicht ab, leer = deckungsgleich).\n')
for kas in ['Akk.','Abl.','Dat.','Gen.']:
    rs=[r for r in D if r['kasus'][0]==kas]
    w(f'### 5.{["Akk.","Abl.","Dat.","Gen."].index(kas)+1} Erster Kasus {kas} ({len(rs)})\n')
    w('| ID | Wort | Art | ab L | Kasus | Deutsch | Falle | Hinweis (Einschätzung) |\n|---|---|---|---|---|---|---|---|')
    for r in rs:
        w(f"| {r['id']} | {r['grundform']} | {r['wortart'][:4]} | {r['ab_lektion_regel']} | {'/'.join(r['kasus'])} | {esc(r['deutsch'])[:60]} | {r['deutsch_legt_anderen_kasus_nahe'] or '-'} | {esc(r['hinweis'])} |")
    w('')
rs=[r for r in D if r['kasus'][0]=='dopp. Akk.']
for r in rs: w(f"Sonderfall: {r['id']} {r['grundform']} (ab L{r['ab_lektion_regel']}): {r['hinweis']}\n")

w('## 6. Teil E: Auswertung pro Lektion\n')
w('Fakten (Skript-Zählung). Spalten: P = neue verwechselbare Wortpaare (davon Priorität hoch, Einschätzung), G = neue Bedeutungsgruppen/Familien (nur Info), L = neue Lesarten mehrdeutiger Endungen (ab der zweiten Lesart je Endung), F = neue formgleiche Wortpaare aus C, K = neue Kasus-Regeln; Summe = P + L + F + K.\n')
w('| Lektion | P | davon hoch | G | L | F | K | Summe |\n|---|---|---|---|---|---|---|---|')
for v in E:
    if v['summe'] or v['neue_woerter_gruppen_familien']:
        w(f"| {v['lektion']} | {v['neue_verwechselbare_woerter_paare']} | {v['davon_hoch']} | {v['neue_woerter_gruppen_familien']} | {v['neue_lesarten_mehrdeutiger_endungen']} | {v['neue_formgleiche_wortformen_gruppen']} | {v['neue_kasus_regeln']} | {v['summe']} |")
w('')
rk=sorted(E,key=lambda v:-v['summe'])
w('Stärkste Konzentration nach Summe: '+', '.join(f"L{v['lektion']} ({v['summe']})" for v in rk[:6])+'.\n')
open('/home/claude/latein/plan/analyse_verwechslung.md','w').write('\n'.join(o)+'\n')
for v in rk[:6]: print(v)
print(A['gestrichen'][0].keys())
