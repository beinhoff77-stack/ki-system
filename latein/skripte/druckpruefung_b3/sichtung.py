import json
OUT='/home/claude/latein/bestand/feinarbeit12_vorschlaege/'
d=json.load(open(OUT+'buchpunkte_gesamt.json'))
P={p['nr']:p for p in d['punkte'] if p['W'] in 'BC'}
G={}
def s(nrs,g,t):
    for n in (nrs if isinstance(nrs,(list,tuple)) else [nrs]): G[n]=(g,t)
# Gruppe 2: erledigt
for n,t in {2:'block2 Nr.2: gleich (Anhang S.253)',4:'block2 Nr.4: gleich',6:'block2 Nr.6: gleich',7:'block2 Nr.7: gleich',8:'block2 Nr.8: Anhang weicht ab (nur mihī placet), Wortschatz gleich',9:'block2 Nr.9: gleich',
 64:'block2 Nr.64: gleich',65:'block2 Nr.65: gleich',67:'block2 Nr.67: gleich',68:'block2 Nr.68: gleich',69:'block2 Nr.69: gleich',71:'block2 Nr.71: gleich',
 128:'block2 Nr.128: gleich',129:'block2 Nr.129: gleich',131:'block2 Nr.131: gleich (kein Perfekt/PPP im Buch)',134:'block2 Nr.134: gleich',136:'block2 Nr.136: gleich'}.items(): s(n,2,t)
s(32,2,'Vermerk nennt selbst S.182 (G3 S) vor S.183 (G4 F); Abhängigkeit im Lernweg ist Fachentscheidung')
s(34,2,'Vermerk: am Buch nachgeprüft, Längenzeichen bestätigt')
s(38,2,'Vermerk: Runde 5, corpor-ī mit Längenzeichen, sicher')
s(40,2,'block2 Nr.14: tibi/tibi ohne Längenzeichen im Druck (B1 S.241, B2 S.244)')
s(41,2,'Vermerk: Runde 5, eī (iī), eīs (iīs), sicher')
s(45,2,'Vermerk: gedruckt ist G2')
s(50,2,'Vermerk: Runde 7, māgnus bestätigt, sicher')
s(60,2,'Vermerk: Beispiele schon wörtlich gelesen und notiert')
s(61,2,'Vermerk: Runde 8, cōnspēxit am Druck bestätigt; Dīdōnem-Länge ist Fachfrage (Dīdō mit ī) für den Prüfer')
s(73,2,'Vermerk: per Zoom bestätigt')
s(74,2,'buch_auffaelligkeiten AUF-A13: Gruppenüberschrift druckt "ne" ohne Strich, am Druck sicher')
s(75,2,'buch_auffaelligkeiten AUF-A01: Druck "ich wurde gerufen" in B2 S.253 und B3 S.189, sicher; Fehlerdeutung ist Fachfrage')
s(79,2,'f9 Z5 und block2 Nr.8: unpersönliche Ausdrücke ohne PPP, áccidit mit Akut')
s(96,2,'Vermerk: Druck nennt den Ablativ nicht ausdrücklich (gelesen)')
s(97,2,'Vermerk: wie gedruckt gelesen (hoc/illud, haec/illa)')
s(98,2,'Vermerk: Kennung "G+ S" gedruckt')
s(99,2,'Vermerk: Beispielzeile occidere … ohne Längenzeichen gedruckt')
s(102,2,'Vermerk: Druck nennt PPP (nicht PPA); AUF-A12')
s(105,2,'Vermerk: stimmt mit Buch überein')
s(108,2,'Vermerk: Kennung "G S" gedruckt')
s(110,2,'Vermerk: wie gedruckt')
s(121,2,'Vermerk: wie gedruckt (durch wen/was?)')
s(122,2,'Vermerk: wie gedruckt')
s(123,2,'AUF-A05: "Di meisten" gedruckt, sicher')
s(138,2,'AUF-A13/C02: Überschrift "ne" ohne Strich gedruckt')
s(139,2,'AUF-A01: B3 S.189 "ich wurde gerufen" gedruckt, sicher')
s(140,2,'AUF-A06: "enstehen" gedruckt, sicher')
s(146,2,'AUF-B07: intéllegō/néglegō mit Akut in B1 S.251, B2 S.263, B3 S.201 (sicher)')
s(147,2,'f9 Z3/Z4: Akut bei cécidī/óccidō/óccidī; tétigī AUF-B06')
s(153,2,'AUF-A02: Anhang praecēpi, Wortschatz praecēpī, beides gedruckt (sicher)')
s(154,2,'AUF-A09: "olumna" gedruckt, sicher')
s(155,2,'AUF-A10: "lucundi" gedruckt, sicher')
s(157,2,'Vermerk in woerter.json: gehört im Druck zu W-B3-L66-21 (Runde 6)')
s(162,2,'Vermerk: Runde 7, Kennungen und Seite 141 bestätigt')
s(164,2,'Vermerk: wie gedruckt gelesen')
s(165,2,'AUF-A08: "August sagt" gedruckt, sicher')
s(170,2,'Vermerk: wie gedruckt')
s(174,2,'Vermerk: Runde 8, cōnfīrmāvit mit ī gelesen')
s(186,2,'Vermerk: gedruckt quis-quis, quis-quis, quid-quid')
s(187,2,'Vermerk: wie gedruckt')
# Gruppe 1: MUSS ans Buch
s(11,1,'Formentabelle quisnam/ambō/quisque/quisquis/quisquam im Buch? Formen-Erzeugung')
s(20,1,'licet: Formen/Perfekt im Anhang B1 (unpersönliche Ausdrücke) und Wortschatz L8 offen; Formen-Erzeugung')
s(23,1,'intellegere/intéllegō: nur B1 L7 S.157 und B2 L32 S.161 am Druck ungeprüft (übrige Stellen sicher, AUF-B07)')
s(24,1,'tangere: nur Wortschatz B2 L38 tetigī ungeprüft (B1 und Anhänge sicher tétigī, AUF-B06)')
s(25,1,'fingere fīnxī: Anhang B1/B2 geklärt (feinarbeit5); Wortschatz B1 L16 und B2 L37 offen')
s(26,1,'sinere sīvī: Wortschatz B1 L21 und B2 L36 am Druck ungeprüft (Anhang sicher, AUF-B08)')
s(27,1,'nūllō modō: Makron im Wortschatz B1 L22 am Druck? (Zuordnung der Wendungen schon in lemmata.json)')
s(29,1,'L25-Wortangabe: stehen nūbēs, cinis, avunculus, liber im Buch? Wortkarten-Herkunft')
s(35,1,'colĕre: Breve oder Makron im Bausteinkasten B1 S.188; Formen-Erzeugung')
s(42,1,'magister/ager-Tabelle B1 S.205: Längenzeichen nicht in jedem Fall sicher')
s(43,1,'Regelkarte: Dopplung "Videō ea." Wortlaut im Druck (Feinarbeit 11 nicht geklärt)')
s(47,1,'Regelkarte: Wortlaut der zwei Präteritum-Sätze B1 S.215 (Feinarbeit 11 nicht geklärt)')
s(56,1,'īre Präsens 3. Sg. i-t: Länge in der Tabelle B1 S.226 nicht sicher')
s(72,1,'Fachbegriff "NG-Kongruenz" oder KNG im Anhang B2 S.242 für Regelkarten')
s(76,1,'iubēre: iūssī (Länge auf u) und iussum im Anhang B2 S.261; Stammformen')
s(82,1,'parĕre B2 L28: Breve gegen Caron nur "ziemlich sicher"; parere B2 L37 S.167 ungeprüft')
for n in (84,86,89,90): s(n,1,'Unterstreichung (Merkstelle) im Wortschatz am Druck nur einmal gelesen; niedrige Priorität')
s(87,1,'īre PPP ītum im Wortschatz B2 L35 S.164 ungeprüft (Anhang itum, AUF-B09)')
s(88,1,'B2 L35 S.164: Länge des zweiten i in iī/abiī/adiī usw. (acht Zeilen)')
s(92,1,'reperīre/répperī B2 L42 S.173: Akut und Längenzeichen sehr klein')
s(142,1,'Anhang B3 S.199 Nr.31: cómperī/répperī mit Akut bestätigen')
s(149,1,'Fachbegriff "Kons. Konjugation (ĭ)" mit Breve im Anhang B3 S.204 (B1/B2 drucken (ī))')
s(158,1,'Regelkarte: Überschrift B3 S.136 "dritte Deklination" oder "konsonantisch"')
s(171,1,'Tabellen T3.4/T3.5 (Relativ-, Interrogativpronomen) Seite und Längen; Formen-Erzeugung')
s(176,1,'Regelkarte: Buch-Übersetzung von quīdam B3 S.155 weicht von buchbeispiele ab')
# Gruppe 4 unklar
for n,t in {107:'Vermerk beschreibt nur Layout (Bausteinübersicht); keine konkrete Frage',120:'Kennung "S" oder "G2 S": Vermerk "ggf. gegenprüfen" ohne klare Frage',163:'Klammern-Zuordnung: Frage nicht formuliert',167:'"nur verkürzt wiedergegeben": keine konkrete Frage',169:'"genaue Anordnung nur grob": keine konkrete Frage'}.items(): s(n,4,t)
# Gruppe 3: Rest
t3={21:'nihil ist unveränderlich: Fachfrage, Lateinprüfer ohne Buch',28:'Zuordnung bereits entschieden (feinarbeit5: iūrāre war falsch, korrigiert)',30:'reine Seitenzahl/Symbol',31:'reine Seitenaufteilung',33:'Seitenende',36:'Seitenende',37:'Seitenende',39:'Zuordnung der Präpositionstabelle: Fachfrage',
 44:'Buch-Tabelle übernehmen: Abschreiben nicht zulässig (Regel 6), Autor formuliert eigen',46:'Zuordnung/Überschrift: eigene Entscheidung',48:'regelmäßige Form pot-erant, Prüfer',49:'Kennungszuordnung eigene Entscheidung',51:'Zuordnung Geschafft-Kasten',52:'-ia im Nom. Pl. n ist regelmäßig, Prüfer',53:'Längen duōrum/quārtus usw. regelmäßig, Prüfer',54:'Seite/Zuordnung',55:'Seite/Zuordnung',
 57:'zusätzliches Beispiel, max. 3: eigene Entscheidung',58:'ēgeram/mīseram regelmäßig, Prüfer; Tabelle nicht abschreiben',59:'Zuordnung Geschafft-Kasten',62:'regelmäßige Futur-II-Formen, Prüfer',63:'Trennstriche normalisiert: eigene Entscheidung',
 77:'Gruppenzuordnung aus Reihenfolge erschlossen: Fachfrage/Layout',78:'Gruppenzuordnung erschlossen',80:'reine Seitenzahl',83:'Unterzeile "vī superāre": Entscheidung "ein Eintrag" getroffen, eigene Entscheidung',85:'Form des Anführungszeichens, unwichtig',91:'AcI/Acl: Fachbegriff, Prüfer',93:'AcI/Acl: Fachbegriff, Prüfer',
 94:'Vermerk ohne Frage (Beispielsätze deutsch)',95:'Seitenzahl',100:'Seitenverteilung',101:'Vermerk ohne Frage',103:'voca-nt- kurz, vocā-ns lang: regelmäßig, Prüfer',104:'Nummerierung',106:'Seitenzuordnung',109:'essēs regelmäßig, Prüfer',111:'Zuordnung Geschafft-Kästen',112:'Zuordnung Geschafft-Kasten',113:'Herkunft eines Satzes, eigene Entscheidung',114:'Voraussetzung im Lernweg: eigene Entscheidung',115:'īdem/idem regelmäßig, Prüfer',116:'Nummerierung',117:'Vermerk ohne Frage',118:'Kommasetzung im Druck: unwichtig',119:'mone-a-t kurz regelmäßig, Prüfer',124:'Absatzzählung',
 137:'ūsque: Länge ist Fachfrage (ūsque ad), Prüfer',141:'docuī: regelmäßig, Prüfer',143:'Gruppenzuordnung aus Reihenfolge',144:'cōnsuēvī/cōnsuētum regelmäßig, Prüfer',145:'conquīrō/conquīsīvī regelmäßig, Prüfer',148:'Zuordnung eingerückter Zeilen',150:'Zuordnung eingerückter Zeile',151:'Gruppenzuordnung',152:'cōnfīdere: ī lang, Prüfer',156:'Interpunktion im Druck, unwichtig',
 159:'Tabellenzeile selbst gebildet: Fachentscheidung',160:'Kennung/Fachfrage',161:'Spaltenüberschrift leer, Tabelle nicht abschreiben',166:'Zeitfolge-Tabelle anzeigen: Abschreiben nicht zulässig',168:'Beispiel verkürzt, eigene Entscheidung',172:'pollicēor/pollicentur regelmäßig, Prüfer',173:'Vermerk ohne Frage',175:'Auswahl wiedergegeben, eigene Entscheidung',177:'quīdam regelmäßig, Prüfer',178:'Beispiele übernehmen: Abschreiben nicht zulässig',179:'Seite/Zuordnung',180:'Übersetzung sinngemäß, eigene Entscheidung',181:'Seitenverteilung',182:'Vermerk ohne Frage',183:'Zuordnung Geschafft-Kasten',184:'fīēbam usw. regelmäßig, Prüfer',185:'Verweis Ü6',188:'Verweise',189:'neglēxeritis regelmäßig, Prüfer',190:'Zwischenüberschriften ohne Kennung'}
for n,t in t3.items(): s(n,3,t)
missing=[n for n in P if n not in G]
assert not missing, missing
extra=[('X1',1,'f9 Nr.3: monuimus (B1 S.208) Längenzeichen auf u? höchster Zoom','B1',208),
('X2',1,'f9 Nr.8: agĕris, Zeichen über e: Breve oder Hatschek (B2 S.191, S.237)','B2',191),
('X3',1,'f9 Nr.10: mīlle (B2 S.197) Makron auf i? höchster Zoom','B2',197),
('X4',1,'block2 Nr.18: dāte/dāmus B1 S.41, Makron oder Breve auf a','B1',41),
('X5',1,'block2 Nr.5: Makron auf bibī in B1 S.252 (Anhang)','B1',252),
('X6',1,'block2 Nr.10: Makron auf ruī in B1 S.252 (Anhang)','B1',252),
('X7',1,'block2 Nr.127: apparere im Lektionswortschatz L56 (B3 S.118)','B3',118),
('X8',1,'block2 Nr.135: saevīre im Vokabelverzeichnis B3','B3',None),
('X9',1,'block2 Nr.130: splendēre, dritter Suchtreffer B3','B3',None),
('X10',1,'f9 Z1: ārdēre/ārsī im Lektionswortschatz L22 (B1 S.175)','B1',175)]
rows=[]
for n in sorted(P):
    p=P[n]; g,t=G[n]
    rows.append({'nr':n,'kennung':p['kennung'],'band':p['band'],'lektion':p['lektion'],'W':p['W'],'gruppe':g,'kurzgrund':t})
for k,g,t,b,sz in extra:
    rows.append({'nr':k,'kennung':'(zusätzlich)','band':int(b[1]),'lektion':None,'W':'-','gruppe':g,'kurzgrund':t,'seite':sz})
from collections import Counter
c=Counter(r['gruppe'] for r in rows)
c_bc=Counter(r['gruppe'] for r in rows if r['W']!='-')
json.dump({'stand':'2026-12-14','rolle':'buchleser','offene_BC':len(P),'zaehlung_je_gruppe_alle':c,'zaehlung_je_gruppe_nur_BC':c_bc,'zusatz_aufgenommen':len(extra),'punkte':rows},open(OUT+'buchpunkte_sichtung.json','w'),ensure_ascii=False,indent=1)
names={1:'(1) MUSS ans Buch',2:'(2) schon geklärt',3:'(3) braucht das Buch nicht',4:'(4) unklar formuliert'}
L=['# Sichtung der offenen B- und C-Punkte (Buchleser, 14.12.2026)','',
'Fakt: Aus buchpunkte_gesamt.json wurden die %d B/C-Punkte gesichtet (Skript /home/claude/skripte/druckpruefung_b3/sichtung.py), dazu %d zusätzlich verlangte Stellen (Kennung X1–X10). Quellen je Punkt gezielt nachgelesen: Vermerk-Feld in lernziele.json/woerter.json, die zwei Ergebnisdateien, bestand/buch_auffaelligkeiten.md (Runde 6, am Druck geprüft), feinarbeit5-Protokoll.'%(len(P),len(extra)),
'Einschätzung (nicht Fakt): Gruppe 3 beruht darauf, dass die Form regelmäßig ist und ein Lateinprüfer sie ohne Buch klärt, oder dass es reine Seiten-/Zuordnungsfragen sind.','',
'## Zählung','','| Gruppe | B/C-Punkte | zusätzlich | gesamt |','|---|---|---|---|']
for g in (1,2,3,4): L.append('| %s | %d | %d | %d |'%(names[g],c_bc[g],c[g]-c_bc[g],c[g]))
L+=['| Summe | %d | %d | %d |'%(len(P),len(extra),len(rows)),'']
for g in (1,2,3,4):
    L+=['## '+names[g],'','| Nr | Kennung | Band/Lekt. | W | Kurzgrund |','|---|---|---|---|---|']
    for r in rows:
        if r['gruppe']==g: L.append('| %s | %s | B%s%s | %s | %s |'%(r['nr'],r['kennung'][:60],r['band'],(' L%s'%r['lektion']) if r['lektion'] else '',r['W'],r['kurzgrund']))
    L.append('')
open(OUT+'buchpunkte_sichtung.md','w').write('\n'.join(L))
print(c,c_bc)
