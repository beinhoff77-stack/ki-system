import json
D=json.load(open('/home/claude/latein/plan/lehrplan_anforderungen.json'))
R=D['anforderungen']; K=D['kultur']
def esc(s): return str(s).replace('|','/')
UT={'gedeckt':'gedeckt','teilweise':'teilweise','fehlt':'fehlt im Buch','luecke':'Lücke (Buch endet vorher)','nicht_im_bestand':'im Bestand nicht belegt','abgleich_wortschatz':'siehe Tab. 3','abgleich_kultur':'siehe Tab. 4','nicht_gefunden':'nicht gefunden','nicht_grammatik':'-'}
o=[]
w=o.append
w('# Lehrplan-Abgleich Latein L2 Bayern (Jgst 6-10) gegen Adeamus! Ausgabe C (Band 1-3)\n')
w('Stand: 11.12.2026. Erstellt vom Recherche-Helfer. Skripte: /home/claude/skripte/lehrplan/ (suche.py, bauen.py, md.py, md2.py). Maschinenlesbar: /home/claude/latein/plan/lehrplan_anforderungen.json.\n')
w('## 0. Lesestatus (ehrlich)\n')
w('- [ABGERUFEN] heißt: die Seite wurde per WebFetch geladen; das Abrufwerkzeug lieferte eine **Zusammenfassung** (kein Volltext-Wortlaut). Die Jgst-8-Zusammenfassung kam auf Englisch zurück (vom Werkzeug übersetzt), Jgst 8, 9 und 10 trugen den Vermerk "stored copy" mit Abrufdatum 24.10.2026, 17.09.2026 bzw. 25.09.2026 (also nicht tagesaktuell).')
w('- Gelesen (je Seite eine Zusammenfassung): Latein 6, 7, 8 (2. Fremdsprache) und Latein 9, 10 (1./2. Fremdsprache). Der Versuch, `.../9/latein/2-fremdsprache` und `.../10/latein/2-fremdsprache` zu laden, lieferte nur die LehrplanPLUS-Startseite; es gibt für 9/10 offenbar **keinen eigenen L2-Plan**, die Suchtreffer führen "Latein 9 (1./2. Fremdsprache)" und "Latein 10 (1./2. Fremdsprache)". Das ist **kein L1-Plan** und keine Verwechslung: der Plan gilt für L1 und L2 gemeinsam.')
w('- Nicht gelesen: Fachprofil Latein (nur Suchtreffer), ISB-Grundwissenskataloge, ISB "Materialien Lehrplan", ISB-Kontaktbriefe (nur Suchtreffer). Das KM-PDF "Grundkenntnisse Latein" war für das Abrufwerkzeug nicht lesbar (Binärdaten).')
w('- Verlagsseiten: Cornelsen-Produktseiten Band 1 und Band 3 [ABGERUFEN]; Band 2 und Folgebände nur über Suchtreffer.\n')
w('## 1. Lehrplananforderungen je Jahrgangsstufe (Tabelle)\n')
w('Quellenkürzel siehe Quellenliste. Je Zeile eine prüfbare Sache; sinngemäß wiedergegeben. Jgst 0 = jgst-übergreifend.\n')
w('| Jgst | Bereich | Anforderung (sinngemäß) | Quelle |'); w('|---|---|---|---|')
for r in R: w(f"| {r['jgst'] or '-'} | {esc(r['bereich'])} | {esc(r['anforderung'])} | {r['quelle']} |")
w('')
w('**Fakten:** Vokabelzahlen im Plan: Jgst 6 ca. 450, Jgst 7 ca. 900 ("insgesamt", Stand Ende Jgst 7), Jgst 8 ca. 1300 [Q1-Q3]. Jgst 9 und 10 nennen keine Zahl [Q4, Q5]. Die Wortschatzzahlen sind kumulativ formuliert ("insgesamt"; bei Jgst 7 ausdrücklich ohne Aufschlüsselung je Jahrgang). Stilmittel/Metrik stehen auf den Seiten Jgst 6-8 nicht; ab Jgst 9 (Stilmittel, Metrik/Prosodie, elegisches Distichon bei Martial) und Jgst 10 (Cicero/Plinius Stilmittel; Catull/Ovid Verse) [Q4, Q5]. Leistungsnachweise stehen auf den gelesenen Seiten nicht [NICHT GEFUNDEN].\n')
w('**Einschätzung des Helfers:** Die Jgst-6-8-Zeilen sind verlässlich gegliedert (Formenlehre/Satzlehre als Aufzählungen); die Wiedergabe ist eine Zusammenfassung des Abrufmodells. Bei kritischen Einzelpunkten (z. B. quisque, Adversativsätze, Perfektpräsentien) lohnt ein Gegencheck auf der Lehrplanseite selbst.\n')
w('## 2. Abgleich Grammatik (Formenlehre und Satzlehre) gegen lernziele.json\n')
w('Methode: Schlagwortsuche in titel, regel und text aller 205 Grammatikschritte (suche.py), danach die Treffer gelesen und den Anforderungen zugeordnet. Band 1 = Jgst 6, Band 2 = Jgst 7, Band 3 = Jgst 8 (Zuordnung Band 1 = 6. Klasse und Band 3 = 8. Klasse laut Cornelsen; Band 2 = 7. Klasse ist Schluss aus der Reihenfolge, siehe Abschnitt 3).\n')
w('| Anforderung | Jgst Lehrplan | Adeamus: G-Kennung(en) | Lektion(en) | Band | Urteil |'); w('|---|---|---|---|---|---|')
for r in R:
    if r['bereich'] in ('Formenlehre','Satzlehre','Formen-/Satzlehre'):
        ids=', '.join(i.replace('G-B','B').replace('-G','/G') for i in r['adeamus_ids']) or '-'
        lek=', '.join(str(x) for x in r['adeamus_lektionen']) or '-'
        bd=', '.join(str(x) for x in r['adeamus_baender']) or '-'
        u=UT[r['urteil']]
        if r['zeitlage'] and r['zeitlage']!='zeitgleich' and r['urteil']=='gedeckt': u+=' ('+r['zeitlage']+')'
        if r['hinweis']: u+='; '+esc(r['hinweis'])
        w(f"| {esc(r['anforderung'])} | {r['jgst']} | {ids} | {lek} | {bd} | {u} |")
w('')
w('Hinweis zur Kennung: "B1/L01-G1F" steht für G-B1-L01-G1F.\n')
w('### Grammatikschritte des Buchs, die der Lehrplan (laut gelesenen Seiten) nicht eigens verlangt')
w('Von den 205 Schritten sind 173 den Anforderungen zugeordnet, 32 nicht. Davon sind inhaltlich Zusatz oder Vertiefung (nicht bloße Wiederholungs-/Übersichtsschritte):')
w('- G-B1-L11-G+F und G-B1-L12-G+S: Substantivierung von Adjektiv und Neutrum Plural (L11, L12)')
w('- G-B2-L28-G+S: reflexive Übersetzung des Passivs (L28)')
w('- G-B2-L37-G2S: quod kausal/faktisch (L37)')
w('- G-B2-L41-G2S: Ortsangaben inkl. Lokativ (L41)')
w('- G-B2-L42-G3S: Verben mit Dativ und Akkusativ (L42)')
w('- G-B2-L46-G2S: Adjektive mit Genitiv (L46)')
w('- G-B3-L55-G2S: erweitertes Gerundium (L55)')
w('- G-B3-L68-G1S: Relativsatz ohne Bezugswort (L68)')
w('- G-B2-L27-G1Sb (Urheber beim Passiv, ā/ab + Abl.) ist Bestandteil des Passivs, im Lehrplan nicht gesondert aufgeführt.')
w('Rein wiederholende oder übersichtsartige Schritte (WH-/GESCHAFFT-Schritte, Verwendung von Plusquamperfekt/Futur) sind nicht aufgezählt.\n')
w('**Fakten:** Von 88 Grammatik-Anforderungen der Jgst 6-8 sind 85 als gedeckt gewertet (davon 1 früher im Buch als im Plan: adversative Adverbialsätze) und 3 als teilweise (Satzbau-Vergleich Jgst 6, quisque Jgst 8, systematische Satzgefüge-Analyse Jgst 8). Weitere 5 Zeilen (Jgst 9/10: historisches Präsens, Konjunktiv und AcI in oratio obliqua, komplexe Syntax, lektüretypische Laut-/Formen-/Satzlehre) fehlen im Buch. Zählung aus lehrplan_anforderungen.json (Skript md2.py). In keinem der 205 Schritte kommen vor: quisque, historisches Präsens, oratio obliqua, Wortbildung, Lehn-/Fremdwörter (0 Treffer in titel/regel/text; die Kann-Ziele und Wortschatzziele wurden bei Wortbildung/Fremdwort/Wortfamilie ebenfalls ohne Treffer durchsucht).\n')
w('**Einschätzung des Helfers:** Die Reihenfolge von Adeamus C passt ungewöhnlich genau zum Plan: Band 1 deckt den ganzen Jgst-6-Formen- und Syntaxkatalog, Band 2 den von Jgst 7, Band 3 den von Jgst 8. Echte Grammatiklücke bis Ende Jgst 8 ist nur quisque (und die nicht in Schritten erfassten Lernbereiche Wortbildung, Aussprache/Betonung, Inschriften/Abkürzungen, Lehn-/Fremdwörter). Zeitversatz: adversatives cum steht schon in L39 (Jgst-7-Band, Plan: Jgst 8). Offen: ob i-Stamm-Besonderheiten der 3. Deklination (Abl. -ī, Neutra auf -e/-al) im Buch in Formentabellen stehen; lernziele.json enthält dazu keinen eigenen Schritt.\n')
w('## 3. Abgleich Wortschatz (nur Zahlen)\n')
w('| Stand | Lemmata kumuliert (lemmata.json) | Lehrplan (Zahl) | Differenz | Band/Jgst laut Verlag |'); w('|---|---|---|---|---|')
w('| Ende Band 1 (L25) | 452 | Jgst 6: ca. 450 | +2 | Band 1 = 6. Klasse [Cornelsen, ABGERUFEN] |')
w('| Ende Band 2 (L50) | 909 | Jgst 7: ca. 900 | +9 | Band 2: keine Klassenangabe abgerufen; nach Reihenfolge 7. Klasse |')
w('| Ende Band 3 (L68) | 1272 | Jgst 8: ca. 1300 | -28 | Band 3 = 8. Klasse [Cornelsen, ABGERUFEN] |')
w('')
w('Zusätzlich im Bestand: 293 Wendungen (nicht lemmatisiert), 9 Wortangaben zur Lektüre, 160 Stammform-Kastenzeilen (gehören zu bereits gezählten Lemmata). Neue Lemmata je Band: 452 / 457 / 363 (lemmata.json, Feld zahlen).\n')
w('**Fakten:** Zahlen aus lemmata.json (lemmata_neu_je_band und kumuliert_je_lektion; Lektion 25 bringt 0 neue Lemmata). Der Verlag nennt auf den Produktseiten Band 1 = 6. Klasse und Band 3 = 8. Klasse (Arbeitsheft und Schülerbuch) und gibt dort keine Wortzahlen an [Q10]. Band 3 hat laut Seite fünf Sequenzen mit Plateaulektionen; Arbeitsheft-Download "Ergänzende Lektionen 59-61/64-68" [SNIPPET].\n')
w('**Einschätzung des Helfers:** Die Zahlen decken sich auffallend mit dem Plan (450/900/1300). Zählweise nicht identisch belegt: der Plan spricht von "Grundwortschatz", der Bestand zählt Lernwort-Lemmata (Homonyme getrennt). Dass Band 3 bei 1272 statt 1300 endet, liegt im Rahmen von "ca.". Ob die Wörter inhaltlich dem Grundwortschatz entsprechen, ist hier nicht geprüft.\n')
w('## 4. Abgleich Kultur/Sachwissen (Lehrplan gegen Feld sachinfo der Lesetext-Auswertungen)\n')
w('Methode: alle 69 Sachinfo-Einträge (Titel, Themen) gelesen und per Schlagwortsuche in sachinfo und lesetexte der 68 Lektionen geprüft (Skript im Verlauf, Ergebnis hier).\n')
w('| Jgst | Lehrplanthema | Urteil | Beleg im Buch |'); w('|---|---|---|---|')
for k in K: w(f"| {k['jgst']} | {esc(k['thema'])} | {esc(k['status'])} | {esc(k['beleg'])} |")
w('')
w('**Fakten:** Jede Lektion hat laut den Auswertungen eine Sachinformation (69 Einträge). Themenfolge: Band 1 Alltag, Stadt Rom, Mythos, Gründung Roms, Vesuv; Band 2 Republik bis Augustus und Mythen; Band 3 Kaiserzeit, Heiligtümer, Philosophie, Nachleben.\n')
w('**Einschätzung des Helfers:** Thematisch ist der Lehrplan weitgehend abgedeckt, auch inhaltlich in der Jgst-Reihenfolge. Zeitversatz: Frühe Republik (Ständekämpfe, Volkstribun) steht im Buch in Band 2, im Plan in Jgst 6. Lücken: Recht/iustitia als Thema, Kalender, Ostia, Konstantinsbogen, Volksversammlung, cursus honorum, Horaz, Reformation/Vatikan, interpretatio Romana, Weltwunder als Gesamtthema, Römer und Germanen. Rezeption (Produktnamen, geflügelte Worte) wurde nicht geprüft.\n')
w('## 5. Jgst 9 und 10 (Lektürephase)\n')
w('### 5.1 Was der Plan verlangt [ABGERUFEN, Q4/Q5]\n')
w('| Jgst | Block | Autoren/Werke | Sprache/Methodik |'); w('|---|---|---|---|')
w('| 9 | 1.1 Übergangslektüre (Beginn Jgst 9) | Phaedrus, Hygin Fabulae, Gellius, Gesta Romanorum, Historia Apollonii, Vespucci, Vulgata | Stilmittel benennen/belegen; Textgliederung; historisches Präsens, Konjunktiv und AcI in oratio obliqua; Wörterbuch |')
w('| 9 | 1.2 Macht und Politik | Nepos De viris illustribus; Caesar De bello Gallico; Velleius/Sueton über Caesar | Biografie und Commentarius; Caesars Selbstdarstellung als Propaganda; Wertbegriffe |')
w('| 9 | 1.3 Spott mit spitzer Feder | Martial, Epigramme | Metrik/Prosodie, elegisches Distichon; Verse vortragen; Übersetzungsvergleich |')
w('| 10 | 1.1 Rede und Brief | Cicero Prozessreden; Plinius d. J. Briefe; ggf. spätere Briefe | rhetorische Stilmittel; Redevortrag; Gattungselemente |')
w('| 10 | 1.2 Liebe und Leidenschaft | Catull Carmina; Ovid Ars amatoria | elegisches Distichon (ggf. weitere Versmaße) selbständig analysieren; Vortrag; griechische Vorbilder |')
w('| 10 | 1.3 Rom und Europa | nachantik, Auswahl: Einhard Vita Karoli, Legenda aurea, Piccolomini (Euryalus et Lucretia), Carmina Burana, lokalhistorische Texte/Inschriften | Kontinuität und Wandel |')
w('| 9/10 | Sprache | keine Wortzahl; lektürebegleitender Wortschatz + Kulturwortschatz | Schulwörterbuch und Grammatik selbständig; komplexe Sätze/Satzperioden analysieren; Wiederholung/Vertiefung der Grammatik |')
w('')
w('Gliederungs-Hinweis: Bei Jgst 9 ordnet die Abrufzusammenfassung Nepos/Caesar dem Block 1.2 zu, ein Suchtreffer zeigte sie unmittelbar unter "1.1 Übergangslektüre"; die genaue Blockzuordnung ist nicht eindeutig geklärt.\n')
w('### 5.2 Endet Adeamus C mit Band 3?\n')
w('- Cornelsen führt unter Ausgabe C (Bayern, L2) Band 1, 2, 3 (Schülerbuch, Arbeitsheft, Schulaufgabentrainer, Unterrichtsmanager, E-Book) und ein "Vokabeltaschenbuch Band 1-3" [ABGERUFEN Band 1 und 3; SNIPPET Rest]. Ein Band 4 wurde nicht gefunden [NICHT GEFUNDEN].')
w('- Für die Lektürephase ab Jgst 9 führt der Verlag (Oldenbourg/Cornelsen) die Reihe **Legamus!** (Bayern): Band 1 = 9. Jgst, Band 2 = 10. Jgst; "Legamus! Plus" laut Händlertext für den gesamten Lektüreunterricht ab Jgst 9; Schulen nennen "Legamus! Plus 1" im Grundwissen Jgst 9 [SNIPPET: jpc, eBay, momox, Dalberg-Gymnasium]. Eine ausdrückliche Verlagsaussage "Adeamus C wird mit Legamus fortgesetzt" wurde nicht gefunden [NICHT GEFUNDEN]; die Fortsetzung ist eine Schlussfolgerung (Legamus laut Händlertext "im Anschluss an jedes Lehrwerk einsetzbar" [SNIPPET]).')
w('- Andere gängige bayerische Lektüren: Buchner "Lesebuch Latein Ausgabe A" (Inhalt: Übergangslektüre Historia Apollonii/Hygin, Caesar, Cicero-Prozessreden, Plinius, Catull, Ovid, Martial, Rom und Europa) und "Mittelstufe 1" mit Zulassungsnummer Bayern [SNIPPET: ccbuchner.de, Buchner PDF, eBay].')
w('')
w('### 5.3 Lücke nach Lektion 68 bis Ende Jgst 10')
w('Nicht im Bestand (Suche nach Metrik/Hexameter/Distichon/Stilmittel: 0 Treffer): alle Originalautoren (Übergangslektüre, Nepos, Caesar, Martial, Cicero, Plinius, Catull, Ovid, nachantike Texte), Metrik und Prosodie, rhetorische Stilmittel, oratio obliqua, historisches Präsens, Wörterbucharbeit, Satzperioden, Lektürewortschatz.\n')
w('### 5.4 Frei zugängliche lateinische Originaltexte (nur beschrieben, nichts bewertet)\n')
w('| Quelle | Was (laut Seite/Treffer) | Rechtehinweis der Seite | Status |'); w('|---|---|---|---|')
w('| Project Gutenberg #218 | Caesar, De bello Gallico I-IV (Latein) | "Public domain in the USA" | [SNIPPET] |')
w('| Project Gutenberg #18837 | Caesar, Commentarii de Bello Gallico V-VIII (Latein) | "Public domain in the USA" (Seitenhinweis: Rechtslage außerhalb der USA selbst prüfen) | [SNIPPET] |')
w('| Perseus Digital Library (perseus.tufts.edu; Scaife ATLAS) | u. a. Caesar Gallic War, Catull Carmina, Cicero In Catilinam, Ovid Ars amatoria (Teubner 1907), Nepos-Viten (Hannibal u. a.) | Texte unter Creative Commons Attribution-ShareAlike 3.0 US (laut Perseus-Hinweis und GitHub-Repo) | [SNIPPET] |')
w('| The Latin Library (thelatinlibrary.com) | Autorenliste enthält Caesar, Nepos, Phaedrus, Martial, Cicero, Plinius (beide), Catull, Ovid, Gellius, Einhard, "Biblia Sacra"; Hyginus genannt, aber nicht in der verlinkten Übersicht; Piccolomini und Carmina Burana nicht vorhanden | Startseite enthält keine ausdrückliche Urheberrechts- oder Lizenzangabe; verweist auf "Credits" und "About These Texts" (nicht gelesen) | [ABGERUFEN] |')
w('| Lateinische Wikisource | Hinweis auf Wikibooks-Seite: lateinischer Text von De bello Gallico dort zu finden | Seite selbst nicht ladbar; Rechtehinweis nicht geprüft | [SNIPPET]/[NICHT GEFUNDEN] |')
w('Nicht geprüft: Historia Apollonii, Gesta Romanorum, Vespucci, Velleius, Sueton, Plinius-Briefe, Cicero-Prozessreden auf Gutenberg/Wikisource, Carmina Burana (andere Quellen).\n')
w('### 5.5 Gängige Lektüre-Wortschätze (nur Beschreibung)\n')
w('- **Bamberger Wortschatz** (Clement Utz, Projekt mit C.C. Buchner): auf Schullektüre abgestimmt; **Fundamentum** (Grundwortschatz) + autorenspezifische **Augmenta**; Auswahl nach Häufigkeit und Verbreitung über mehrere Autoren; 1248 Lemmata decken ca. 83 % der Textwörter des Lektürecorpus; Frequenzwert 16 als Kriterium [SNIPPET: LMU-Skripte nach Utz 2000].')
w('- **adeo** (Utz, Das lateinische Basisvokabular, Buchner 2008; "adeo.NORM - neu" 2023, Utz/Kammerer, 160 S.): Wörter nach Wortfamilien/etymologisch angeordnet (S. 29-137), nach Gruppen geordnet; 500 häufigste Wörter blau (ca. 70 % der Textmenge), weitere 470 Wörter schwarz, 280 grau [SNIPPET: Buchner-PDF, Heidelberg-Rezension; Summe 1250 aus den Teilzahlen]. Umfang und Auswahl der neuen Ausgabe richten sich laut Rezension nach dem Projekt Bamberger Wortschatz.')
w('- **Additum** zum Bamberger Wortschatz: ergänzt das Fundamentum in der Lektürephase um text-/autorspezifische Wörter, zusätzliche Zahl im Treffer abgeschnitten ("693") [SNIPPET, LMU-Folie; Zahl nicht gesichert].')
w('- Ein Vergleich Adeamus-Lemmata gegen adeo wurde nicht durchgeführt (adeo-Wortliste nicht zugänglich).\n')
w('**Fakten:** siehe oben. **Einschätzung des Helfers:** Nach Lektion 68 fehlt die ganze Lektürephase; der Plan ist ab Jgst 9 nicht mehr ein Grammatik- sondern ein Autoren- und Methodenplan. Wörterbucharbeit und Metrik sind die zwei Bereiche mit der größten methodischen Neuheit (nichts im Bestand). Ein Wortschatzziel ab Jgst 9 ist im Plan nicht beziffert; praktikabel wäre, an einer genannten Lektürewortkunde (adeo, Bamberger Additum) zu messen. Das ist eine Annahme, keine Planvorgabe.\n')
w('## 6. Kleines Latinum / Latinum in Bayern (Einordnung, bei L2 ab Jgst 6)\n')
w('- Kleines Latinum (gesicherte Kenntnisse): Jahresfortgangszeugnis **Jgst 9** mit mindestens "ausreichend" in Latein; sonst Feststellungsprüfung (schriftlich ca. 120 Wörter in 120 min mit Wörterbuch, mündlich ca. 50 Wörter, Gewichtung 2:1; Textniveau etwa Caesar/Nepos) [ABGERUFEN: BayMBl. 2022 Nr. 474].')
w('- Latinum: Jahreszeugnis **Jgst 10** (laut Abruf-Zusammenfassung "10 oder 11") mindestens "ausreichend"; Ergänzungsprüfung möglich (ca. 110 Wörter, 90 min, anspruchsvollere Cicero-Stellen) [ABGERUFEN: BayMBl. 2022 Nr. 474; älterer Treffer KWMBl 2013: Jgst 10 [SNIPPET]].')
w('- Das Zeugnis trägt dann den Vermerk "Dieses Zeugnis schließt das Kleine Latinum ... ein" [SNIPPET: BayMBl. 2023 Nr. 235].')
w('- Einordnung: Für das Kleine Latinum ist der Stoff bis Ende Jgst 9 (inkl. Übergangslektüre, Nepos/Caesar) maßgeblich, für das Latinum bis Ende Jgst 10.\n')
w('## Quellenliste\n')
Q=[('Q1','Latein 6 (2. Fremdsprache)',D['quellen']['6'],'ABGERUFEN (Zusammenfassung)'),
('Q2','Latein 7 (2. Fremdsprache)',D['quellen']['7'],'ABGERUFEN (Zusammenfassung)'),
('Q3','Latein 8 (2. Fremdsprache)',D['quellen']['8'],'ABGERUFEN (Zusammenfassung, englisch, stored copy 24.10.2026)'),
('Q4','Latein 9 (1./2. Fremdsprache)',D['quellen']['9'],'ABGERUFEN (Zusammenfassung, stored copy 17.09.2026)'),
('Q5','Latein 10 (1./2. Fremdsprache)',D['quellen']['10'],'ABGERUFEN (Zusammenfassung, stored copy 25.09.2026)'),
('Q6','Fachprofil Latein','https://www.lehrplanplus.bayern.de/fachprofil/gymnasium/latein','SNIPPET (nennt Caesar, Cicero, Ovid, Vergil; Gattungen)'),
('Q7','Latinum-Regelung BayMBl. 2022 Nr. 474','https://www.verkuendung-bayern.de/baymbl/2022-474/','ABGERUFEN (Zusammenfassung)'),
('Q8','Zeugnismuster Kleines Latinum BayMBl. 2023 Nr. 235','https://www.verkuendung-bayern.de/baymbl/2023-235/','SNIPPET'),
('Q9','KMS Grundkenntnisse Latein','https://www.km.bayern.de/download/4-23-12/grundkenntnisse_latein.pdf','SNIPPET (Abruf: nicht lesbar)'),
('Q10a','Cornelsen Adeamus C Band 1','https://www.cornelsen.de/produkte/adeamus-texte-uebungen-begleitgrammatik-band-1-9783637019218','ABGERUFEN'),
('Q10b','Cornelsen Adeamus C Band 3','https://www.cornelsen.de/produkte/adeamus-texte-uebungen-begleitgrammatik-band-3-9783637019256','ABGERUFEN'),
('Q10c','Cornelsen Arbeitsheft Band 3 (8. Klasse)','https://www.cornelsen.de/produkte/adeamus-arbeitsheft-band-3-9783637019300','SNIPPET'),
('Q10d','Vokabeltaschenbuch Band 1-3 (Thalia)','https://www.thalia.de/shop/home/artikeldetails/A1063389810','SNIPPET'),
('Q11a','Legamus! Band 2, 10. Jgst Bayern (jpc)','https://www.jpc.de/jpcng/books/detail/-/art/volker-berchtold-legamus-band-2-10-jahrgangsstufe-bayern-schuelerbuch/hnum/10857120','SNIPPET'),
('Q11b','Legamus! Arbeitsheft Band 1, 9. Jgst (eBay)','https://www.ebay.de/p/26054112413','SNIPPET'),
('Q11c','Grundwissen Latein 9 Dalberg-Gymnasium','https://www.dalberg-gymnasium.de/wp-content/uploads/2023/03/Grundwissen-Latein-9-1.pdf','SNIPPET'),
('Q11d','Buchner Lesebuch Latein Ausgabe A','https://www.ccbuchner.de/_files_media/mediathek/downloads/19299.pdf','SNIPPET'),
('Q12a','LMU-Skript Bamberger Wortschatz (Zoller)','https://www.fachdidaktik.klassphil.uni-muenchen.de/studium_lehre/lehrverans/sommer_12/einf_fachdid_lat_m/zoller.pdf','SNIPPET'),
('Q12b','LMU-Skript (Zollner) Mutter Latein und unsere Schüler','https://www.fachdidaktik.klassphil.uni-muenchen.de/studium_lehre/lehrverans/sommer_11/einf_fachdid_lat/zollner.pdf','SNIPPET'),
('Q12c','Buchner adeo.NORM Info','https://www.ccbuchner.de/_files_media/mediathek/downloads/25247.pdf','SNIPPET'),
('Q12d','Rezension adeo.NORM neu (Heidelberg, Forum Classicum)','https://journals.ub.uni-heidelberg.de/index.php/fc/article/view/108800/104385','SNIPPET'),
('Q13a','Project Gutenberg #218','https://www.gutenberg.org/ebooks/218','SNIPPET'),
('Q13b','Project Gutenberg #18837','https://gutenberg.org/ebooks/18837','SNIPPET'),
('Q13c','Perseus (Copyrights & Warranty)','https://www.perseus.tufts.edu/hopper/help/copyright.jsp','SNIPPET'),
('Q13d','Perseus GitHub canonical','https://github.com/PerseusDL/canonical','SNIPPET'),
('Q13e','The Latin Library','https://www.thelatinlibrary.com/','ABGERUFEN'),
('Q13f','Wikibooks De bello Gallico (Hinweis auf Wikisource)','https://de.wikibooks.org/wiki/De_bello_gallico','SNIPPET')]
w('| Kürzel | Titel | URL | Status |'); w('|---|---|---|---|')
for q in Q: w(f'| {q[0]} | {q[1]} | {q[2]} | {q[3]} |')
w('')
w('Bestandsdateien: /home/claude/latein/bestand/lernziele.json, lemmata.json, lektionen.json; /home/claude/ergebnisse/lesetexte/*.json (Feld sachinfo).')
open('/home/claude/latein/plan/lehrplan_abgleich.md','w').write('\n'.join(o))
# Zaehlung
from collections import Counter
g=[r for r in R if r['bereich'] in ('Formenlehre','Satzlehre','Formen-/Satzlehre')]
print(len(g),Counter((r['jgst'],r['urteil'],r['zeitlage']) for r in g))
