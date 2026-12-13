import json,collections
B='/home/claude/latein'
raw=json.load(open('/home/claude/skripte/feinarbeit1/abweichungen_roh.json',encoding='utf-8'))
H=['Nr','Band','Seite','Stelle (Lektion.Position bzw. Tabelle/Nr.)','in unserer Datei (Ist-Wert, Datei)','laut ChatGPT-Textebene','Art','was am Druckbild zu prüfen ist','früher entschieden']
W3='band3/wortschatz/band3_wortschatz_v1.json (Quelle von woerter.json; A- und B-Lesung gleich)'
R=[
['3','S.117 (L55)','55.10 = W-B3-L55-13 (Wortschatz)',f'fidūcia, -ae f – {W3}','fīdūcia (1611)','Längenzeichen','Länge des ersten i in fid-/fīd- (Strich oder Punkt)','nein'],
['3','S.122 (L59)','59.17 = W-B3-L59-18 (Wortschatz)',f'ignōminia, -ae f – {W3}','īgnōminia (1611)','Längenzeichen','erstes i mit Strich? (vgl. īgnōscere B3 S.200, Runde 3 Nr.4)','nein (Runde 3 Nr.4 betrifft nur īgnōscere, Stammformen)'],
['3','S.132 (L68)','68.19 = W-B3-L68-19 (Wortschatz)',f'cōnsentīre, cōnsentiō, cōnsēnsī, cōnsēnsum – {W3}','cōnsēntiō (1611; nur Präsensform betroffen)','Längenzeichen','e in -sent- im Präsens (Strich?); Infinitiv cōnsentīre und Perfekt cōnsēnsī mit prüfen','nein'],
['3','S.114 (L53)','53.14 = W-B3-L53-18 (Wortschatz)',f'ambō, ambae, ambō (Dekl. wie duō) – {W3}; eine schließende Klammer','Textebene führt bei der Deklinationsangabe eine zweite schließende Klammer (1606), Druckbild laut ChatGPT offen','Klammer','Endet die Angabe mit einer oder zwei schließenden Klammern?','nein (Klammerfälle Runde 4 b betreffen dum, S.185)'],
['3','S.114 (L53)','53.2 = W-B3-L53-02 (Wortschatz)','complūrēs, complūra (Pl.);\\nGen. complūrium – band3_wortschatz_v1.json (A- und B-Lesung gleich)','Leerzeichen vor dem Semikolon in der Textebene (1606)','Leerzeichen/Typografie','vermutlich nur Reader-Textebene; am Druckbild prüfen, ob ein Leerzeichen vor ";" steht','nein'],
['3','S.114 (L53)','53.15 = W-B3-L53-19 (Wortschatz)','trāns (m. Akk.) / über … hinüber; jenseits (typografische Ellipse „…“) – band3/wortschatz/band3_wortschatz_v1.json; A-Lesung mit „…“, B-Lesung (band3_wortschatz_L51-58_B.json) mit drei Einzelpunkten „...“','drei Einzelpunkte statt Ellipse (1606)','Typografie','Ellipse oder drei Punkte (nur Darstellung)','nein'],
['3','S.126 (L63)','63.11 = W-B3-L63-12 (Wortschatz)','EINE Zeile cūrāre/dare/suscipere/trādere; band3_wortschatz_v1.json (A-Lesung): „trādere (zusammengefasst durch geschweifte Klammer: (m. Gerundivum im Akk.))“; B-Lesung (band3_wortschatz_L59-68_B.json): „trādere (m. Gerundivum im Akk.)“','Textabweichung nur durch den redaktionellen Hinweis auf die Klammer (1611)','Klammer (Beschreibung statt Buchtext)','kein Befund; nur klären, ob die Beschreibung der geschweiften Klammer im Eintrag stehen bleiben soll','nein'],
['1','S.176 (L23)','23.5 = W-B1-L23-05 (Wortschatz)','īnfēlix; Gen. īnfēlīcis – band1/wortschatz/band1_wortschatz_v4.json','īnfēlīx (1607); im vergrößerten Seitenbild sah das zweite i in der Grundform kurz aus','Längenzeichen','Grundform: zweites i (vor x) Punkt oder Strich?','ja, Runde 1 Nr.12: Grundform kurz (ziemlich sicher), īnfēlīcis lang; Datei stimmt damit (ABER Runde 1 gilt für „Allgemeine Ausgabe“ Band 1, nicht für Ausgabe C)'],
['1','S.166 (L15)','15.19 = W-B1-L15-19 (Kasten-Stammform)','cōnspicere, cōnspiciō, cōnspēxī – band1_wortschatz_v4.json','cōnspēxī (1607): Datei und Textebene stimmen überein','Übereinstimmung (kein Befund)','nur im Zusammenhang mit der bandübergreifenden Zeile (cōnspēxī/cōnspexī) relevant','Runde 1 Nr.4: in der Allgemeinen Ausgabe fehlt die Perfektform; Ausgabe C offen'],
['3','S.156 (L60 G2 F)','L60 G2 F, buchbeispiele_kurz[0]','„Chrīstiānī Deum incrēdibilī quōdam religiōne colunt.“ – band3/grammatik/band3_grammatik_L60-68_A.json; die Kasustabelle derselben Karte hat Abl. f „quādam“','quādam (1612; fachlich passt quādam zu religiōne, f)','Wortform','Steht im gedruckten Beispiel quōdam oder quādam? (vermutlich Druckfehler oder Lesefehler)','nein'],
['3','S.163 (L64 G1 F)','L64 G1 F, Tabelle Präsens 3. Sg.','fī-t – band3_grammatik_L60-68_A.json, formen','fi-t (1612)','Längenzeichen','Strich auf i in fī-t? (Anhang S.197 hat laut Runde 4 fi-t ohne Strich)','teilweise, Runde 4 c: Anhang S.197 fi-t OHNE Strich (sicher). Grammatikteil S.163 bisher nicht gesondert belegt'],
['2','S.266 (Anhang, Nr.95)','Stammformen Nr.95','band2_formentabellen_buch_A.json: visere, vīsō, vīsī; band2_stammformen_B.json: vīsere','vīsere (1609)','Längenzeichen','erstes i in visere','ja, Runde 3 Nr.2: vīsere (sicher) – Entscheidung noch nicht in der A-Datei'],
['3','S.200 (Anhang, Nr.37)','Stammformen īgnōscere','band3_formentabellen_buch_A.json: ignōscere, ignōscō, ignōvī; band3_stammformen_B.json: īgnōscere, īgnōscō, īgnōvī','īgnōscere, īgnōscō, īgnōvī (1609)','Längenzeichen','erstes i (īgn-)','ja, Runde 3 Nr.4: īgnōscere (sicher) – Entscheidung noch nicht in der A-Datei'],
['3','S.204 (Anhang, Nr.113)','Stammformen praecipere','band3_formentabellen_buch_A.json: praecēpī; band3_stammformen_B.json: praecēpi (unsicher: „wie gedruckt“)','praecēpi (1609); mögliche Korrektur praecēpi → praecēpī','Längenzeichen / vermutlicher Druckfehler','Schluss-i mit oder ohne Strich','ja, Runde 3 Nr.5: gedruckt OHNE Makron (vermutlich Druckfehler im Buch) – A-Datei hat praecēpī'],
['3','S.206 (Anhang, Nr.164)','Stammformen ōdisse','band3_formentabellen_buch_A.json: ōdisse, –, ōdī; band3_stammformen_B.json: ōdisse, –, odī','odī (1609); Infinitiv in beiden ōdisse; mögliche Korrektur odī → ōdī','Längenzeichen','o in odī (Strich?) und Schluss-ī','ja, Runde 3 Nr.6: odī mit KURZEM o (sicher) – A-Datei hat ōdī'],
['2','S.263 (Anhang, Nr.50)','Stammformen fingere','band2_formentabellen_buch_A.json: fīnxī; band2_stammformen_B.json: finxī','fīnxī (1609): Datei (A) und Textebene stimmen überein','Übereinstimmung (kein Befund)','–','ja, Runde 3 Nr.1: fīnxī (sicher); B-Datei weicht ab'],
['1/2/3','B1 S.252 Nr.55; B2 S.266 Nr.98; B3 S.204','Stammformen cōnspicere (Perfekt)','B1: cōnspēxī (band1_formen_buch_konsens.json, B-Datei gleich); B2: cōnspexī (A und B); B3: cōnspexī (A und B); außerdem Wortschatz W-B1-L15-19 cōnspēxī und W-B2-L30-12 cōnspēxī (band2_wortschatz_v1.json)','1614: B1 cōnspēxī, B2/B3 cōnspexī (Dateibefund, keine Druckseite gelesen)','Längenzeichen (bandübergreifend; auch innerhalb Band 2: Wortschatz L30 ē, Anhang e)','ē in -spēxī in allen drei Anhängen und im Wortschatz B2 L30','nein'],
['1/2/3','B1 S.253 Nr.62; B2 S.267 Nr.110; B3 S.206 Nr.161','Stammformen placēre (mihī placet / mihī placuit)','B1: mihī placet, mihī placuit (konsens und B); B2: mihi (A und B); B3: mihi (A und B)','1614: B1 mihī, B2/B3 mihi (Dateibefund)','Längenzeichen (bandübergreifend)','ī in mihī in den drei Anhängen (vgl. Runde 5 Nr.4a: im Grammatikteil B1 S.201 mihī mit Strich, sicher)','nein (nur Pronomen-Tabelle B1 S.201, Runde 5 Nr.4a)'],
['2/3','B2 S.263; B3 S.200','Stammformen īgnōscere, B2 gegen B3','B2: īgnōscere, īgnōscō, īgnōvī (A und B); B3: ignōscere (A) / īgnōscere (B); Wortschatz W-B2-L27-22 īgnōscere','1614: B2 īgnōscere, B3 ignōscere (Dateibefund)','Längenzeichen (bandübergreifend)','erstes i in B2 S.263 und B3 S.200 getrennt ansehen','ja, Runde 3 Nr.4 (B3 S.200 īgnōscere, sicher); B2 S.263 nicht gesondert belegt'],
['2','S.156 (L28, Wortschatz)','28.8 = W-B2-L28-09 (Wortschatz)','parĕre, pariō, peperī (e mit Breve; unsicher-Vermerk „Breve über e im Druck sichtbar“) – band2_wortschatz_v1.json','parěre (U+011B, Caron) in der Textebene (1609); im Seitenbild markiertes e; ob Breve gedruckt, offen','Zeichen (Breve oder Caron/Haček)','Form des Zeichens über e: Bogen (Breve) oder Haken (Caron)','ja, Runde 3 Nr.3: BREVE über dem e (sicher); Caron ist nur Reader-Kodierung. Hinweis: parere ohne Zeichen in Anhang B2 S.266 Nr.99 und B3 S.204 Nr.111'],
['2/3','B2 S.251; B3 S.187','Anhang „Einleitende Wörter“, Gruppenüberschrift ne/nē','B2: nach Änderung vom 11.12. „– ne“ (vorher nē in band2_formentabellen_buch_A.json und band2_formen_buch_konsens.json; B-Datei ne); B3: ne (band3_formen_buch_konsens.json und A)','ne ohne Macron in beiden Bänden; „nē … quidem“ im selben Block mit Macron (1613)','Längenzeichen (Überschrift)','B3 S.187: Überschrift ne mit oder ohne Strich; mögliche gemeinsame Überschrift für mehrere Verwendungen','ja für B2, Runde 5 Nr.14: ne OHNE Strich (sicher); B3 S.187 offen'],
['2/3','B2 S.253; B3 S.189','Deutsche Verben, Perfekt 1. Sg., starkes Verb Passiv','band2_formentabellen_buch_A.json (Zeile „Perf. 1. Sg. (ich)“): ich wurde gerufen; band3_formentabellen_buch_A.json („Perf. – ich“): ich wurde gerufen; daneben schwaches Verb Passiv „ich bin gehört worden“','ich wurde gerufen in beiden Bänden (1610); Reader = Datei','Wortlaut / vermutlicher Druckfehler (Präteritum statt Perfekt Passiv?)','Wortlaut in beiden Bänden; ChatGPT: Druckfehler nicht sicher','nein'],
['2/3','B2 S.266 Nr.95; B3 S.203 Nr.105','Stammformen visere, B2 gegen B3','B2 A: visere; B2 B: vīsere; B3 (A und B): vīsere; Wortschatz W-B2-L50-07 vīsere','1614: B2 visere, B3 vīsere (Dateibefund)','Längenzeichen (bandübergreifend)','erstes i an B2 S.266 Nr.95','ja, Runde 3 Nr.2: B2 S.266 Nr.95 vīsere (sicher)'],
['1','S.189 (L4)','L4 G2 F (Regel/Tabelle)','colĕre, cupĕre, cupĕ-re mit Breve – band1_grammatik_L01-12_neu.json','colĕre, cupĕre tragen in der Textebene das kurze ĕ (1608)','Übereinstimmung (kein Befund)','–','ja, Runde 5 Nr.2 (ziemlich sicher)'],
['1','S.211 (L14)','L14 Kennungen','G1 F, G2 S, G2 F – band1_grammatik_L13-24_neu.json','G1 F, G2 S, G2 F (1608, Seitenbild)','Übereinstimmung (kein Befund)','–','ja, Runde 5 Nr.5'],
['3','S.163, 164, 170','L64 G1 S, L64 G2 S, L67 Geschafft','Regeln zu fit, Korrelativa und zwölf Funktionszuordnungen – band3_grammatik_L60-68_A.json','stimmen mit der Textebene überein (1612)','Übereinstimmung (kein Befund)','–','nein'],
]
OUTMD=[]; P=OUTMD.append
P('# Streitfälle Runde 6 (offen) – Befunde der ChatGPT-Textebene, nicht eingearbeitet\n')
P('Stand 11.12.2026. Quelle: /home/claude/ergebnisse/gpt/1606.txt bis 1614.txt (1604 = Voraussetzungen, in band2_grammatik_GPT.json eingetragen; 1605 = Lektüre-Analyse Band 1 L6, kein Streitfall, hier nicht aufgeführt). ChatGPT hat in der **Textebene des E-Book-Readers** gelesen, das ist NICHT das Druckbild. Nichts davon wurde in die Dateien übernommen. „Ist-Wert“ = tatsächlich in den Quelldateien nachgesehen (Dateinamen relativ zu /home/claude/latein/).\n')
P('Hinweis zu den Positionen: „55.10“ = Lektion.Position in der Wortschatzdatei (Feld pos); die Kennung im Bestand zählt Wendungszeilen mit und weicht deshalb ab (55.10 = W-B3-L55-13).\n')
P('## Tabelle 1: Befunde von ChatGPT (1606–1614)\n')
P('| '+' | '.join(H)+' |'); P('|'+'---|'*len(H))
for i,r in enumerate(R,1): P('| '+' | '.join([str(i)]+[x.replace('|','/') for x in r])+' |')
nrows1=len(R)
P('\n## Tabelle 2: gleiche Wörter, abweichende Längenzeichen (Skriptsuche)\n')
P('Verfahren (Skript /home/claude/skripte/feinarbeit1/b_abweichungen.py): Aus woerter.json (lernwort und kasten_stammform; Wendungen und Wortangaben ausgeschlossen) und aus den Stammformen-Listen aller drei Bände (A-Dateien bzw. Konsens, dazu B-Lesungen) wurden Formen nach Rolle (Infinitiv, Präsens, Perfekt, PPP, Lemma) gesammelt und nach Entfernen von Längenzeichen/Breven/Akzenten verglichen; gelistet sind Gruppen mit mindestens zwei verschiedenen Schreibungen derselben Form. Gleiche Buchstabenfolge heißt nicht gleiches Wort (Spalte „Einschätzung“). A = erste Lesung (in Bestand/Zählung benutzt), B = zweite Lesung derselben Buchseite; Unterschiede A gegen B an derselben Seitenstelle sind Leseabweichungen, keine Buchabweichungen.\n')
H2=['Nr','Wort (Rolle)','Schreibung 1 mit Fundstellen','Schreibung 2 mit Fundstellen','Einschätzung','früher entschieden']
P('| '+' | '.join(H2)+' |'); P('|'+'---|'*len(H2))
PRIOR={'intellegere':'ja, Runde 1 Nr.16 / Runde 2 Nr.2: Akut (intéllegō) gedruckt in B1','tangere':'ja, Runde 2 Nr.5: tétigī mit Akut gedruckt (B1 S.252)','neglegere':'ja, Runde 2 Nr.3: néglegō mit Akut (B1 S.251)','fingere':'ja, Runde 2 Nr.4 (B1) und Runde 3 Nr.1 (B2): fīnxī','ignoscere':'ja, Runde 3 Nr.4 (B3 S.200)','parere':'ja, Runde 3 Nr.3 (Breve B2 S.156); B2 S.266 Nr.99/B3 S.204 Nr.111 ohne Zeichen','visere':'ja, Runde 3 Nr.2','praecipere':'ja, Runde 3 Nr.5','odisse':'ja, Runde 3 Nr.6','conspicere':'nein (Runde 1 Nr.4: B1 L15 in Allgemeiner Ausgabe ohne Perfektform)','sinere':'nein','ardere':'nein','ire':'nein','placere':'nein','hic':'nein','occidere':'nein','liber':'nein','latus':'nein','causa':'nein'}
HOMO={'hic':'wahrscheinlich zwei verschiedene Wörter: hīc (Adv. „hier“) gegen hic (Pron. „dieser“); Lemma-Vergleich ohne Befund','occidere':'zwei verschiedene Verben (occīdere „töten“ gegen occidere „untergehen“, Akut = Betonungszeichen); kein Befund','liber':'zwei verschiedene Wörter (liber „Buch“ gegen līber „frei“); kein Befund','latus':'zwei verschiedene Wörter (lātus „breit“ gegen latus „Seite“); kein Befund','causa':'verschiedene Formen (Nom. causa gegen causā „wegen“); kein Befund'}
def refs(L):
    out=[]
    for o in L:
        r=o['ref']; 
        if r.startswith('W-'): out.append(r)
        else: out.append(r.replace(' Nr.-',''))
    return '; '.join(out)
seen=set(); n=0
for x in raw:
    k=(x['key'],tuple(sorted(x['varianten'])))
    if x['role']=='perf' and x['key']=='placere': continue   # gleiche Form wie Präsens-Zeile
    if k in seen: continue
    seen.add(k); n+=1
    v=list(x['varianten'].items())
    # gruppiere zu zwei Spalten: häufigste Schreibung zuerst
    v.sort(key=lambda t:-len(t[1]))
    s1=f"{v[0][0]}: {refs(v[0][1])}"; s2='; '.join(f"{f}: {refs(L)}" for f,L in v[1:])
    allref=[o['ref'] for _,L in v for o in L]
    ab=any(('_B.json' in r or 'stammformen_B' in r or 'tabellen_buch_B' in r) for r in allref)
    ein=HOMO.get(x['key'],'')
    if not ein:
        # prüfe, ob Abweichung nur zwischen A und B derselben Stelle besteht
        pos=collections.defaultdict(set)
        for f,L in v:
            for o in L: 
                if o['ref'].startswith('W-'): pos[('W',o['ref'])].add(f)
                else:
                    base=o['ref'].split(' S.')[1]; pos[(o['ref'][:2],base)].add(f)
        multi=[p for p,s in pos.items() if len(s)>1]
        ein='Abweichung zwischen A- und B-Lesung derselben Seitenstelle (Leseabweichung)' if (len(v)==2 and all(len(L)>=1 for _,L in v) and any(('B.json' in o['ref'] or 'stammformen_B' in o['ref']) for _,L in v for o in L) and len({o['ref'].split(' S.')[1] if not o['ref'].startswith('W-') else o['ref'] for o in v[-1][1]})==1 and not v[-1][1][0]['ref'].startswith('W-') and any(o['ref'].split(' ')[0].replace('_B.json','').replace('stammformen','').startswith(v[-1][1][0]['ref'][:5]) for _,L in v[:1] for o in L)) else 'bandübergreifend bzw. Wortschatz gegen Anhang abweichend; am Druckbild prüfen'
    P(f"| {n} | {x['key']} ({x['role']}) | {s1} | {s2} | {ein} | {PRIOR.get(x['key'],'nein')} |")
nrows2=n
P('\n## Tabelle 3: Formen-Tabellen, Tokenvergleich über die Bände (Skript b_formen_tokens.py)\n')
P('Alle Zellen der Formen-Tabellen (band1_formen_buch_konsens.json, band2_formentabellen_buch_A.json, band3_formentabellen_buch_A.json) wurden in Wörter zerlegt und nach Entfernen der Längenzeichen über die Bände verglichen. Von 50 Treffern sind 47 Paradigma-Formen (z. B. hoc/hōc, illa/illā, Bausteine mit Bindestrich wie fī-t) oder Umlaut/Großschreibung und kein Befund. Auffällig bleiben:\n')
P('| Nr | Wort | Schreibung 1 | Schreibung 2 | Einschätzung | früher entschieden |\n|---|---|---|---|---|---|')
P('| 1 | mihī/mihi (Dat. Sg., Personalpronomen) | mihī: band1_formen_buch_konsens.json S.241, Tabelle 3.1 Personalpronomina | mihi: band2_formentabellen_buch_A.json S.244; band3_formentabellen_buch_A.json S.178 | bandübergreifend abweichend; gehört zu Zeile 18 der Tabelle 1 (Stammformen placēre) | Runde 5 Nr.4a nur für B1 L10 G1 F S.201 (mihī, sicher) |')
P('| 2 | ūndecim (Zahlen, Nr.11) | ūndecim: band1_formen_buch_konsens.json S.243, Tabelle 4.2 | undecim: band2_formentabellen_buch_A.json S.247; band3_formentabellen_buch_A.json S.182 | bandübergreifend abweichend (ū gegen u) | nein |')
P('| 3 | ūndecimus, -a, -um | ūndecimus: band1_formen_buch_konsens.json S.243 | undecimus: band2 S.247; band3 S.182 | wie Zeile 2 | nein |')
nrows3=3
P(f'\n(Zeilen: Tabelle 1 = {nrows1}, Tabelle 2 = {nrows2}, Tabelle 3 = {nrows3}; zusammen {nrows1+nrows2+nrows3}.)')
open(B+'/bestand/streitfaelle_runde6_offen.md','w',encoding='utf-8').write('\n'.join(OUTMD)+'\n')
print(nrows1,nrows2,nrows3)
