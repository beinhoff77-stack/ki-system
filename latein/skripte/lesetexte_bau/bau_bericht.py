import json,collections
B='/home/claude/latein/bestand/'
d=json.load(open(B+'lesetexte.json')); pr=json.load(open('pruefung_ergebnis.json')); nv=json.load(open('niveau_ergebnis.json'))
kuerz=json.load(open('kuerzungen_protokoll.json'))
texts=[t for l in d['lektionen'] for t in l['lesetexte']]+[t for z in d['zwischenabschnitte'] for t in z['lesetexte']]
rows=[]
for t in texts:
    for v in t['vorgriffe_geprueft']: rows.append((t['id'],t['titel'],v))
# Vorgriffe-Tabelle
V=['# Vorgriffe geprüft gegen lernziele.json und lemmata.json\n','Stand 11.12.2026. Gemeldet von den sechs Helfern in `vorgriffe` (118 Meldungen). „Eingeführt in“ nennt Grammatikschritt-Kennungen (`G-…`) aus `lernziele.json` bzw. das Lemma mit `erste_einfuehrung` aus `lemmata.json`. Urteile sind meine Zuordnung nach Titel/Regeltext der Schritte; Fußnotentexte stehen nicht im Bestand, deshalb ist Fußnotenstütze nicht prüfbar.\n',
 'Urteile: echter Vorgriff | schon eingeführt – Helfer irrt | Wort schon Lernwort, Grammatikschritt später (formal Vorgriff auf die Grammatik) | als Fußnote oder Wortangabe gestützt? unbekannt | nicht prüfbar\n',
 '| Text-Kennung | gemeldeter Vorgriff | laut Bestand eingeführt in | Urteil | Begründung |','|---|---|---|---|---|']
for tid,ti,v in rows:
    V.append(f"| {tid} | {v['vorgriff'].replace('|','/')} | {v['laut_bestand_eingefuehrt_in']} | {v['urteil']} | {v['begruendung']} |")
open(B+'vorgriffe_pruefung.md','w',encoding='utf-8').write('\n'.join(V)+'\n')
c=collections.Counter(v['urteil'] for _,_,v in rows)
echte=[(tid,v['vorgriff'][:70]) for tid,_,v in rows if v['urteil']=='echter Vorgriff']
# unsicher
uns=[]
for l in d['lektionen']:
    hid=[t['id'] for t in l['lesetexte']]
    uns.append((f"B{l['band']} L{l['lektion']:02d} ({', '.join(hid)})",l['unsicher']))
leer=lambda s: (not s) or s.strip().lower() in ('','keine','nichts','-','nein') or s.strip().lower().startswith(('nichts unsicher','alles sicher','keine '))
R=['# Bericht Lesetexte (Band 1–3) – Zusammenführung und Prüfung\n','Stand 11.12.2026. Fakten und Meinung sind getrennt; Meinung ist ausdrücklich gekennzeichnet.\n']
R.append('## 1. Dateien\n')
for x in ['`lesetexte.json` (68 Lektionen, %d Zwischenabschnitte, %d Lesetexte)'%(len(d['zwischenabschnitte']),len(texts)),'`niveau_je_lektion.md` / `.csv`','`vorgriffe_pruefung.md` (Tabelle der 118 Vorgriffe)','`/home/claude/latein/band1/aufgaben/band1_buchanalyse_GPT.json` und `/home/claude/latein/band1/pruefung/lesetexte_helfer_gegen_GPT.md` (Band 1, L6–L25)','Kopien der sechs Helferdateien als `lesetexte_<Name>.json` in `latein/band1|2|3/aufgaben/`','Skripte: `/home/claude/skripte/lesetexte_bau/`']: R.append('- '+x)
R.append('\n## 2. Prüfzahlen (Fakten)\n')
ab=pr['abweichungen_lesetextseite']; ld=pr['lektionsabweichungen']
R.append(f"- Lektionen: Band 1 {pr['anzahl_lektionen']['1']}, Band 2 {pr['anzahl_lektionen']['2']}, Band 3 {pr['anzahl_lektionen']['3']} = 68; fehlende Lektionen: {len(pr['fehlende_lektionen'])}.")
R.append(f"- Jede Lektion hat genau einen Hauptlesetext auf S+3: Abweichungen {len(ld)+len(ab)} ({'; '.join(ld+ab) if ld+ab else 'keine'}). Band 1 L25 liegt ebenfalls auf S+3 = 147; eine Abweichung ist in den Daten nicht zu finden (L25 hat laut Bestand nur keine Wortschatz-/Grammatikseiten, die Helfer lasen S. 144–147).")
R.append(f"- Lesestück der Einstiegsseite (Rolle einstieg): vorhanden in {68-len(pr['lektionen_ohne_einstiegstext'])} Lektionen; fehlt in {len(pr['lektionen_ohne_einstiegstext'])} (Band 2 L38–L50: der Helfer erfasste dort nur den Haupttext, ob ein Einstiegsstück existiert, ist offen).")
nz=sum(1 for z in d['zwischenabschnitte'] if z['lesetexte'])
R.append(f"- Zwischenabschnitte: {len(d['zwischenabschnitte'])} (Band 1: {sum(1 for z in d['zwischenabschnitte'] if z['band']==1)}, Band 2: {sum(1 for z in d['zwischenabschnitte'] if z['band']==2)}, Band 3: {sum(1 for z in d['zwischenabschnitte'] if z['band']==3)}), davon mit Zusatzlesetext: {nz}.")
for b in '123':
    s=pr['seitenluecken'][b]
    R.append(f"- Seitenlücken Band {b} (S. {s['von']}–{s['bis']}, erste bis letzte Lektionsseite): {s['luecken'] if s['luecken'] else 'keine'}; Zwischenabschnitte außerhalb dieses Bereichs: S. {s['zw_seiten_ausserhalb_lektionsbereich'][0]}–{s['zw_seiten_ausserhalb_lektionsbereich'][-1]} (Band-Anfang/-Ende); Seiten von zwei Abschnitten doppelt belegt: {len(s['doppelt_von_zw'])}; Abschnittsseiten auf Lektionsseiten: {len(s['zw_auf_lektionsseiten'])}.")
R.append(f"- Dubletten an den Nahtstellen der sechs Helferbereiche: {len(pr['dubletten'])} ({'; '.join(pr['dubletten']) if pr['dubletten'] else 'keine doppelten Abschnitte, Titel oder Kennungen'}). Nahtstellen: L12/L13 (S. 71/72), L25/Band 2, L37/L38 (S. 75/76), L59/L60 (S. 61/62) ohne Zwischenabschnitt dazwischen.")
R.append('- Auffälligkeiten der Rohdaten: Band 2 L26–37 schreibt Titel mit ae/ue/oe statt Umlauten (z. B. „Freiheit fuer Rom!“), Band 2 L38–50 mit Umlauten; Band 3 L51–59 trägt zeilen = 0 (als null übernommen) und Freitext in `einleitung_deutsch` (als True/False plus Original); Band 3 L60–68 L64 hat gelesene Seiten 84–89 (S. 84–85 Zwischenabschnitt).')
R.append(f"- Wortzahl-Status: gezählt {sum(1 for t in texts if t['woerter_latein_status']=='gezaehlt')}, geschätzt {sum(1 for t in texts if t['woerter_latein_status']=='geschaetzt')} ({', '.join(t['id'] for t in texts if t['woerter_latein_status']=='geschaetzt')}).")
R.append('\n## 3. Kernaussagen zum Niveau (Fakten, aus `niveau_je_lektion.md`)\n')
a=nv['agg']
for b in '123':
    g=a[b]; R.append(f"- Band {b}: Wörter Haupttext Mittel {g['Wörter Haupttext'][0]} (Min {g['Wörter Haupttext'][1]}, Max {g['Wörter Haupttext'][2]}); Wörter je Satz Mittel {g['Wörter je Satz'][0]} ({g['Wörter je Satz'][1]}–{g['Wörter je Satz'][2]}); längster Satz Mittel {g['längster Satz'][0]} ({g['längster Satz'][1]}–{g['längster Satz'][2]}); Fußnoten Mittel {g['Fußnoten'][0]} ({g['Fußnoten'][1]}–{g['Fußnoten'][2]}); Schritte je Lektion Mittel {g['Neue Grammatikschritte'][0]}; neue Lemmata Mittel {g['Neue Lemmata'][0]}; Schwierigkeit Mittel {g['Schwierigkeit 1-5'][0]}.")
R.append('- Die Wortzahl des Haupttexts steigt nur in Band 1 (L1 96 Wörter auf rund 175–193 ab L6); danach liegt sie in Band 2 und 3 konstant bei 171–196. Die Satzlänge (Wörter je Satz) wächst von Band zu Band (5,5 / 7,1 / 10,6), die Zahl der Sätze sinkt (33 / 28 / 18).')
R.append('- Größte Sprünge je Band (Zahlen, Auswahl): Band 1 L9→L10 Wörter je Satz 5,4→8,4 und längster Satz 12→17; L20→L21 Fußnoten 0→7. Band 2 L42→L43 Wörter je Satz 6,2→10,8, L43→L44 zurück auf 4,6, L49→L50 4,2→9,5 und längster Satz 12→25; L26→L27 längster Satz 36→16. Band 3 L61→L62 Wörter je Satz 8,9→16,5 und längster Satz 16→37, L62→L63 zurück auf 9,5; L67→L68 8,3→14,6. Vollständige Liste in `niveau_je_lektion.md`.')
R.append('- Meinung: Die Sprünge von Lektion zu Lektion sind groß und wechseln in beide Richtungen; die Texte folgen nicht einer glatten Kurve. Schwierigkeitsnoten sind zwischen den sechs Helfern nicht geeicht.')
R.append('\n## 4. Vorgriffe (Fakten)\n')
R.append(f"- {len(rows)} Meldungen geprüft. Echter Vorgriff: {c['echter Vorgriff']}; schon eingeführt – Helfer irrt: {c['schon eingeführt – Helfer irrt']}; Wort schon Lernwort, Grammatikschritt später: {c['Wort schon Lernwort, Grammatikschritt später (formal Vorgriff auf die Grammatik)']}; als Fußnote/Wortangabe gestützt? unbekannt: {c['als Fußnote oder Wortangabe gestützt? unbekannt']}; nicht prüfbar: {c['nicht prüfbar']}.")
R.append('- Echte Vorgriffe: '+'; '.join(f'{i}: {v}' for i,v in echte)+'.')
R.append('- Voraussetzung: Fußnoteninhalte stehen nicht im Bestand; die Urteile bei Fußnotenstütze bleiben offen. Meinung: Die Helfer haben den Bestand nicht gekannt; die meisten gemeldeten „Vorgriffe“ in Band 2/3 sind frühere Stoffe.')
R.append('\n## 5. Vergleich mit ChatGPT, Band 1 L6–L25 (Fakten, Kurzform)\n')
R.append('Siehe `latein/band1/pruefung/lesetexte_helfer_gegen_GPT.md`. Wortzahl: mittlere absolute Differenz 2,6, maximal 16 (L10); Sätze mittlere Differenz 5,7, maximal 16 (L16); längster Satz mittlere Differenz 5,0, maximal 19 (L24); Fußnotenzahl in allen 20 Texten gleich; Schwierigkeit gleich in 13 von 20, sonst um 1 (ChatGPT höher). Inhaltlich keine harten Widersprüche; vier einseitig belegte Angaben zum Nachsehen (L12 Name Fannia, L13 Ciceros Tadel, L14 Terentia/Pomponia, L16 Fesselung/Täter Gefäß).')
R.append('\n## 6. „Unsicher“-Vermerke der Helfer (je Lektion, wörtlich aus den Helferdateien; Zwischenabschnitte haben kein solches Feld)\n')
for k,s in uns:
    if not leer(s): R.append(f'- {k}: {s}')
R.append('\nLektionen mit leerem oder „keine“-Vermerk: '+', '.join(k.split(' (')[0] for k,s in uns if leer(s))+'.')
R.append('\n## 7. Aufräumen (Protokoll)\n')
R.append(f'- Prüfung von `lesetexte.json` auf Latein: Skript `pruefung_latein.py` (Heuristik: Wörter ohne deutsches Vorkommen mit lateinischer Endung). {len(kuerz)} Felder enthielten mehr als 8 lateinische Wörter am Stück (alle `grammatik_im_text`, Formenlisten wie „Perfekt ca. 14 (venerunt, …)“); sie wurden auf höchstens 8 Wörter gekürzt (Protokoll `/home/claude/skripte/lesetexte_bau/kuerzungen_protokoll.json`). Belegstellen: 181, längste 8 Wörter. Nach der Kürzung 0 Funde. Die Rohdateien der Helfer (Kopien in `aufgaben/`) enthalten die ungekürzten Formenlisten, sonst keinen Fließtext.')
R.append('- Gelöscht (36 Dateien mit lateinischem Fließtext der Lesetexte):')
for l in open('/tmp/geloescht.txt').read().split(): R.append(f'  - /home/claude/{l}')
R.append('- Behalten (kein Fließtext; nur Formenlisten, Belegfragmente bis 5 Wörter, Zählsummen, Skripte, Helfer-JSON): work_lt1a (alle), work_lt1b (alle, inkl. zaehlung_*.txt), work_lt2a (alle), work_lt2b/bau.py, daten.py, notizen.md, zaehl.py, work_lt3a/bau.py, notizen.txt, work_lt3b (alle). Meinung: daten.py, notizen.md und bau.py in lt2b/lt3a enthalten Formenlisten und Kurzzitate; falls auch diese weg sollen, bitte Anweisung.')
R.append('\n## 8. Offen\n')
R.append('- Band 2 L38–50: Einstiegslesestück nicht erfasst (ob vorhanden, am Buch prüfen).')
R.append('- Zählweise Sätze/längster Satz uneinheitlich zwischen Helfern und ChatGPT; Nachzählung nach fester Regel nötig (siehe Vergleichsdatei, Abschnitt 5).')
R.append('- Fußnoteninhalte nicht im Bestand; Vorgriffe mit Fußnotenstütze bleiben unentschieden.')
R.append('- Rolle des Zusatztexts S. 80 (Band 3, „Beispielsatz zur Einrückmethode“, 21 Wörter) ist als zusatz geführt, ist aber Methodenbeispiel.')
open(B+'lesetexte_bericht.md','w',encoding='utf-8').write('\n'.join(R)+'\n')
print('\n'.join(R))
