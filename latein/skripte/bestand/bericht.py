import json, unicodedata, collections, os
B='/home/claude/latein'; OUT=B+'/bestand'
def J(p): return json.load(open(p,encoding='utf-8'))
def norm(s):
    s=unicodedata.normalize('NFD',s); return ''.join(c for c in s if not unicodedata.combining(c)).lower().strip()
W=J(OUT+'/woerter.json'); L=J(OUT+'/lernziele.json'); U=J(OUT+'/uebungen.json'); K=J(OUT+'/lektionen.json')
chk=json.load(open('/tmp/chk.json'))
o=[]; P=o.append
P('# BERICHT Bestand Adeamus (Band 1-3)\n')
P('Erzeugt mit /home/claude/skripte/bestand/bauen.py, uebersicht.py, bericht.py. Eingaben nur gelesen.\n')
P('## 1. Summen\n')
P('| | Band 1 | Band 2 | Band 3 | gesamt |\n|---|---|---|---|---|')
bd=K['baende']
rows=[('Lektionen','lektionen'),('Wörter/Einträge gesamt','woerter_gesamt'),('davon lernwort','lernwoerter'),('davon wendung','wendungen'),('davon kasten_stammform','kastenzeilen'),('davon wortangabe_lektuere','wortangaben_lektuere'),('Grammatikschritte','grammatikschritte'),('Kann-Aussagen','lernziele_kann'),('Wortschatz-Ziele','wortschatz_ziele'),('Übungen in Lektionen','uebungen_lektionen'),('Übungen in Zwischenabschnitten','uebungen_zwischenabschnitte'),('Übungen gesamt','uebungen_gesamt'),('Zwischenabschnitte mit Übungen','zwischenabschnitte'),('Einführungsabschnitte (W/G-Kennungen)','einfuehrungsabschnitte'),('Formentabellen (nur gezählt)','formentabellen'),('Stammformenzeilen (nur gezählt)','stammformenzeilen')]
for t,k in rows:
    v=[bd[b][k] for b in '123']; P(f'| {t} | {v[0]} | {v[1]} | {v[2]} | {sum(v)} |')
nl=[sum(1 for z in L if z['band']==b) for b in (1,2,3)]
P(f'| Einträge in lernziele.json (Schritte+Kann+Wortschatz) | {nl[0]} | {nl[1]} | {nl[2]} | {sum(nl)} |')
P('\nBand 1: Wendungen und Kastenzeilen sind in der Quelle nicht markiert, daher stehen alle 610 Zeilen L1-24 als "lernwort" (Wendungen = 0, Kasten = 0 ist ein Artefakt, keine Tatsache).\n')
P('### Prüfung gegen Eingaben (nach Neuladen)\n')
for n,a,b in chk: P(f'- {n}: Eingabe {a if a is not None else "-"} / Bestand {b} {"OK" if a is None or a==b else "ABWEICHUNG"}')
# Auffälligkeiten
P('\n## 2. Auffälligkeiten\n')
steps=[z for z in L if z['typ']=='schritt']
P('### Doppelte Kennungen (Suffix a/b vergeben)\n')
for z in steps:
    if z['doppelte_kennung']: P(f"- {z['id']} (Band {z['band']} L{z['lektion']}, gedruckt \"{z['schritt']}\", {z['titel']})")
P('\n### Lektionen ohne Grammatikschritt\n')
for x in K['lektionen']:
    if x['anzahl_grammatikschritte']==0: P(f"- Band {x['band']} Lektion {x['lektion']}")
P('\n### Schritte ohne Kann-Aussage\n')
n=0
for z in steps:
    if z['anzahl_kann']==0: P(f"- {z['id']}"); n+=1
if not n: P('- keine')
P('\n### Übungen ohne Schritt-Kandidat (Lektionsübungen / Zwischenabschnitte)\n')
for b in (1,2,3):
    a=[u for u in U if u['band']==b and 'lektion' in u]; z=[u for u in U if u['band']==b and 'abschnitt' in u]
    P(f"- Band {b}: Lektionsübungen {sum(1 for u in a if not u['schritt_kandidaten'])} von {len(a)} ohne Kandidat; Zwischenabschnitt-Übungen {len(z)} von {len(z)} ohne Kandidat (nie zugeordnet, da keine einzelne Lektion)")
sym=collections.Counter()
for u in U:
    if 'lektion' in u and u['band']>1 and not u['schritt_kandidaten']:
        sym['mit Symbol W/WH/W1.. ohne passenden Schritt' if any(t in ('W','W1','W2','W3') for t in u['symbole'].replace(',',' ').replace(';',' ').replace('/',' ').split()) else ('leer oder "-"' if u['symbole'] in ('','-') else 'nur Z/(L)/H/Zauberstab o. ä.')]+=1
P(f"- Band 2+3 Lektionsübungen ohne Kandidat nach Grund: {dict(sym)}")
# Stichwort dopplungen
P('\n### Wörter mit gleichem Stichwort in mehreren Lektionen (für Zusammenführung)\n')
P('Schlüssel = Stichwort ohne Längenzeichen/Groß-Klein; ohne art=wendung. Format: Stichwort | Band-Lektion (Art-Kürzel: l=lernwort, k=kasten, w=wortangabe). Band-1-Zeilen enthalten unmarkierte Wendungen.\n')
g=collections.defaultdict(list)
for w in W:
    if w['art']=='wendung' or not w['stichwort']: continue
    g[norm(w['stichwort'])].append(w)
multi=[];same=[]
for k,v in sorted(g.items()):
    lk=sorted({(w['band'],w['lektion']) for w in v})
    if len(lk)>1: multi.append((k,v,lk))
    elif len(v)>1: same.append((k,v))
for k,v,lk in multi:
    sp=sorted({w['stichwort'] for w in v})
    P(f"- {' / '.join(sp)} | "+', '.join(f"B{w['band']}-L{w['lektion']}({ {'lernwort':'l','kasten_stammform':'k','wortangabe_lektuere':'w'}[w['art']]})" for w in sorted(v,key=lambda w:(w['band'],w['lektion']))))
P(f"\nSumme: {len(multi)} Stichworte in mehreren Lektionen. Davon über mehrere Bände: {sum(1 for _,v,_ in multi if len({w['band'] for w in v})>1)}.")
P(f"\nStichwort mehrfach innerhalb derselben Lektion (z. B. Lernwort und Kasten): {len(same)}\n")
for k,v in same: P(f"- {v[0]['stichwort']} | B{v[0]['band']}-L{v[0]['lektion']}: "+', '.join(f"{w['id']}({w['art']})" for w in v))
P('\n### Leere Pflichtfelder\n')
for name,data,fields in (('woerter',W,['buch_latein','buch_deutsch','stichwort']),('lernziele(kann)',[z for z in L if z['typ']=='kann'],['text','art','titel','seite']),('lernziele(schritt)',steps,['titel','seite','regel']),('uebungen',U,['taetigkeit','seite','nr'])):
    for f in fields:
        e=[x['id'] for x in data if x.get(f) in ('',None)]
        P(f"- {name}.{f}: {len(e)} leer"+(' ('+', '.join(e[:15])+(' ...' if len(e)>15 else '')+')' if e else ''))
e=[w['id'] for w in W if w['art']=='lernwort' and w['band']>1 and not w.get('seite')]
P('\n### Leere Felder, die im Bestand strukturell leer bleiben\n')
b1=[w for w in W if w['band']==1]
P(f"- woerter.seite: Band 1 leer (Quelle hat keine Seite je Zeile/Lektion; nur Gesamt-Seitenbereich S. 150-177). Band 2/3: seite = Seite der Wortschatzliste der Lektion, nicht der Zeile.")
P(f"- woerter.buch_zusatz: Band 1 leer (Quelle ohne dritte Spalte); in Band 2/3 nur an Stichwortzeilen, nie an Wendungen aus Zeilenumbruch.")
P(f"- uebungen.thema/loesungsart/symbole: für alle {sum(1 for u in U if u['band']==1 and 'lektion' in u)} Lektionsübungen Band 1 leer (Quelle band1_uebungen_zaehlung.json hat nur nr+taetigkeit); daher 0 Schritt-Kandidaten in Band 1 Lektionen.")
P(f"- lernziele.formen_anzahl: Band 2 überall 0 ({sum(1 for s in steps if s['band']==2)} Schritte), da band2_grammatik_GPT.json ohne Formentabellen geliefert wurde (Hinweis in quelle). Band 2 Formentabellen liegen nur gesammelt im Anhang ({K['baende']['2']['formentabellen']} Tabellen).")
P(f"- lernziele.voraussetzungen: leer bei {sum(1 for s in steps if not s['voraussetzungen'])} von {len(steps)} Schritten.")
P(f"- Wortschatz-Ziel Lektion 25 Band 1: nicht angelegt (nur Wortangaben, keine Lernwörter).")
P('- stichwort leer (7): Zeile beginnt mit Klammer, mechanische Regel liefert nichts, bleibt leer (z. B. "(in) memoriā tenēre", "(utrum) ... an ...?"); Liste siehe Pflichtfelder.')
P('\n### Unterschiede der Feldformen zwischen den Bänden\n')
for t in ['- Wortschatz Band 1: lektionen[].nummer / .wortschatz[{latein,deutsch,deutsch_herkunft?}]; Band 2/3: lektionen[].nr/.seite/.anzahl/.woerter[{pos,latein,deutsch,zusatz,markierung,unsicher}] (Band 3 zusätzlich seitenhinweise).',
 '- Wendungen: Band 1 eigene, unmarkierte Zeilen. Band 2 "\\n" (zeilengleich latein/deutsch), teils als eigene Tabellenzeile (Markierung "eigene Tabellenzeile"). Band 3 eingerückte Zeilen ("  ..."), in der Zelle auch Umbrüche innerhalb von Lemma und Übersetzung; Zeilenzahl latein/deutsch daher oft ungleich.',
 '- Kästen: Band 2 Markierung beginnt mit "Kasten"; Band 3 hat keine Kasten-Markierung (nur "umrahmter Kasten" gaudēre/audēre, Markierung beginnt mit "Randmarke"/"im selben Kasten"), daher in Band 3 keine kasten_stammform; Stammformen stehen dort in den Wortschatzzeilen selbst.',
 '- Markierung: Band 2 "Randverweis S.nn", Band 3 "Marginale S.nn"/"Randmarke S.nn".',
 '- Grammatik Seite: Band 1 L1-12 als String ("180"), sonst Zahl; Band 3 L60-68 2 Einträge als String. Im Bestand: reine Ziffern zu Zahl umgewandelt, sonst unverändert.',
 '- Grammatik voraussetzungen: Band 2 ein String (Freitext), Band 1/3 Liste von Freitexten (teils mit Verweisen wie "L13 G1 F"); im Bestand überall Liste von Freitexten, nicht in Schritt-IDs aufgelöst.',
 '- Grammatik Band 2: je Schritt genau 3 Kann-Aussagen (erkennen/bilden/uebersetzen), formen leer, buchbeispiele_kurz leer; Quelle ChatGPT-Fassung. Band 1/3: 1-3 Aussagen, mit Formen.',
 '- Kennungen der Schritte: Band 1 G1..G4, G+; Band 2 zusätzlich WH, WH1, WH2, G S; Band 3 zusätzlich "G S/F", WH, "Geschafft", "G F" ("/" wurde zu "-", ergibt z. B. GS-F).',
 '- Übungen: Band 1 Lektionen nur nr+taetigkeit; Band 1 Zwischenabschnitte stehen in band1_einstieg_wg.json (zwischenabschnitte, seiten als String z. B. "35-36"); Band 2/3 in band{N}_uebungen.json (zwischen_uebungen, seite Zahl). Band 2/3 zusätzlich unnummerierte textaufgaben (nicht als Übung übernommen; Anzahl je Lektion in lektionen.json).',
 '- Übungs-Seite: B1 "seite" = Übungsseite (Startseite+2), B2/B3 "uebungsseite".',
 '- symbole: Band 2 Trenner ",", Band 3 ";" und "/" ("W/G1"), leere Symbole Band 2 "-", Band 3 "".']: P(t)
P('\n### Nicht mechanisch ableitbar / Entscheidungen\n')
nz=[w for w in W if any('nicht eindeutig' in x for x in w['bemerkung_bestand'])]
uz=[w for w in W if w['art']=='wendung' and any('Unterzeile' in x for x in w['bemerkung_bestand'])]
P(f"- Band 3: {len({w['gehoert_zu'] for w in nz})} Stichwortzeilen mit Wendungen, bei denen lateinische und deutsche eingerückte Zeilenzahl verschieden ist: buch_deutsch der Wendungen leer, deutscher Block in 'buch_deutsch_block' der ersten Wendung, bemerkung_bestand gesetzt: "+', '.join(sorted({w['gehoert_zu'] for w in nz})))
P(f"- Wendungen als eigene Tabellenzeile (Band 2: {sum(1 for w in W if w['band']==2 and w['art']=='wendung' and w['pos_im_buch'] and w['markierung'])}, Band 3: {sum(1 for w in W if w['band']==3 and w['art']=='wendung' and w['markierung'])}) werden nach Markierung/Einrückung erkannt und per gehoert_zu an die vorangehende Stichwortzeile gehängt; z. B. W-B2-L29-26 'superāre (m. Abl.)\\nvī superāre' bleibt ein Eintrag, Zuordnung unsicher.")
P("- Band 3: Wendung 'quippe quī, quae, quod' + '(im Relativsatz im Konj.)' (L66) als zwei Wendungen getrennt, zweite ist Zusatz zur ersten (Zeilenzahl ungleich).")
P("- Band 3 Stichwort-Zeilen mit mehreren Umbruchzeilen: buch_latein/buch_deutsch behalten die harten Umbrüche (\\n); Stichwort wird aus der zusammengesetzten Zeile gebildet. Eingerückte Wendungen sind ohne führende Leerzeichen gespeichert.")
P("- stichwort: Schnitt am ersten Komma, Klammer oder Semikolon (Semikolon ergänzt, da z. B. 'vehemēns;'); ein am Ende stehendes Genuszeichen (f/m/n/m/f) wird vom Stichwort abgetrennt und in genus gesetzt. Bei Wendungen/Sätzen ist stichwort die ganze Phrase.")
P("- wortart_grob: nur Verb wenn Komma und Stammformen folgen und Stichwort auf -re/-rī/-sse/-lle endet (Längenzeichen ignoriert); Genus hat Vorrang (substantiv). Verben ohne Stammformen (z. B. Band 1 L1 'properāre'), Deponentien auf -ī ('ūtī', 'loquī'), Adjektive, Adverbien u. a. = 'sonst'. Zahlen: "+', '.join(f"B{b}: verb {sum(1 for w in W if w['band']==b and w['wortart_grob']=='verb')}, substantiv {sum(1 for w in W if w['band']==b and w['wortart_grob']=='substantiv')}, sonst {sum(1 for w in W if w['band']==b and w['wortart_grob']=='sonst')}" for b in (1,2,3)))
P(f"- Band 1 Lernwörter mit Wortart 'sonst' sind überwiegend Verben ohne Stammformen (kein mechanisches Merkmal für Verb); Zahl: {sum(1 for w in W if w['band']==1 and w['wortart_grob']=='sonst' and norm(w['stichwort']).endswith(('re','ri','sse','lle')))} Zeilen enden auf -re/-rī/-sse/-lle ohne Stammformen.")
P(f"- ergaenzt_nicht_im_buch: {sum(1 for w in W if w['ergaenzt_nicht_im_buch'])} Einträge (Band 1 Lektion 25, Herkunft 'ergänzt, steht nicht im Buch'); Text in 'deutsch_herkunft'.")
P("- Schritt-Kandidaten: nur exakte Übereinstimmung eines Symbol-Tokens mit der Kennung (erstes Wort von 'schritt', z. B. G1, G2, WH, WH1, G). 'W', 'W1', 'W2', 'W3' haben keinen Schritt (es gibt keine W-Schritte, nur WH) und bleiben ohne Kandidat; 'G' passt nur auf Schritte mit Kennung 'G'. Beim gleichen G1 in F und S werden beide Schritte genannt.")
P("- Zwischenabschnitt-Übungen: ID Band 2/3 mit Lektionsbereich aus dem Titel (Z26-30, erste Zahl-Zahl-Gruppe); Band 1 mit erster Seite des Abschnitts (U-B1-Z35-05), weil mehrere Abschnitte denselben Lektionsbereich teilen. Schritt-Kandidaten leer.")
P("- Lernziel-Felder: 'art' und 'text' gehören nur Kann-Einträgen; Schritt-Einträge (typ=schritt) tragen 'regel'. Kann-Einträge übernehmen titel/seite/voraussetzungen/formen_anzahl vom Schritt.")
P("- Lernziele-Zahl in lektionen.json = Kann-Aussagen + 1 Wortschatz-Ziel (falls vorhanden); 'lernziele_kann' zählt nur Kann.")
P("- startseite = seite_einstieg aus den einstieg_wg-Dateien (Lektionsstart). Nicht geprüft gegen Inhaltsverzeichnis.")
P("- Nur gezählt, nicht umgebaut: Formentabellen/Stammformen; Band 1 aus formen_buch_konsens, Band 2/3 aus formentabellen_buch_A. Band 2 hat zusätzlich 'grundbegriffe' (38) nicht gezählt.")
# unsicher input
P(f"- Übernommene 'unsicher'-Vermerke der Quelle: Wörter {sum(1 for w in W if w['unsicher'])}, Grammatikschritte {sum(1 for s in steps if s['unsicher'])}.")
open(OUT+'/BERICHT.md','w',encoding='utf-8').write('\n'.join(o)+'\n')
