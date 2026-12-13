import sys, json, collections
sys.path.insert(0,'/home/claude/skripte/gpt_auswertung')
from auswerten_basis import *
import ea_liste
R,G,W=ea_liste.bauen()
KL=ea_liste.KL
# Quoten: (Band,Lektion,Schritt): (fehlende Formwerte, fehlende Kurzbelege, Ursache, Nachpruefung, Annahme)
Q=[(1,9,'G2 S',8,0,'N/K','optional','Annahme: 8 der 14 offenen Formwerte des Blocks hier (Kombizellen mit Ellipse)'),
(1,10,'G1 F',4,0,'K','nein','Gloss in Klammern'),
(1,12,'G1 F',5,0,'K','nein','Gloss in Klammern'),
(1,12,'G2 F',8,0,'K','nein','Gloss in Klammern; filius siehe d'),
(1,13,'G2 F',24,0,'U','nein (Seiten 209-210 neu abgleichen)','Seitenüberhang S.210'),
(1,15,'G2 F',6,0,'U','nein (212-213 neu abgleichen)','Seitenüberhang S.213'),
(1,17,'G1 S',4,3,'G/U','nein','Pfeilgrafik und S.217'),
(1,18,'G1 S',5,2,'U','nein (218-219 neu abgleichen)','Kasten S.219'),
(1,19,'G1 F',61,0,'U','nein (220-221 neu abgleichen)','Plural-Tabellen S.221'),
(1,19,'G2 F',3,0,'Z','ja','ūnius = d'),
(1,20,'G1 F',6,0,'K','nein','Gloss in Klammern'),
(1,20,'G2 F',3,0,'K','nein','Gloss in Klammern'),
(1,23,'G1 F',19,1,'U','nein (231-233 neu abgleichen)','Seitenüberhang S.232/233'),
(1,24,'G1 S',15,2,'U','nein (234-235 neu abgleichen)','Seitenüberhang S.235'),
(1,24,'G2 S',8,0,'N','nein','Trennstriche im Buch, bei uns normalisiert'),
(1,4,'G2 F',16,0,'K/N','optional','Annahme: 16 offene Formwerte des Blocks 1691 gehören hierher (nicht eindeutig zugeordnet)'),
(3,57,'G1 S',20,0,'U','nein (S.149-150 neu abgleichen)','Geschafft!-Tabelle S.150'),
(3,59,'G2 F',5,1,'U','nein (S.153-154 neu abgleichen)','PPP-Kasten S.154'),
(3,62,'G F',6,0,'G','nein','Pfeilschema'),
(3,62,'G S',4,0,'E','optional','Ellipsen'),
(3,64,'G1 F',5,0,'E','optional','Ellipsen'),
(3,64,'G2 S',10,1,'E','optional','Ellipsen, R1'),
(3,66,'G1 F',2,0,'R','nein','redaktionelle Glosse'),
(3,66,'G2 S',10,0,'E/Z','ja (Dīgnus)','Ellipsen; Dignus = d'),
(3,61,'G1 S',1,2,'K','nein','Varianten mit / zusammengezogen')]
rows=[]
for b,l,s,fm,kb,ur,nach,ann in Q:
    st=gram_get(G,b,l,s)
    nf=len(formwerte(st)); nk=len(st.get('buchbeispiele_kurz',[]))
    tot=nf+nk; miss=fm+kb
    q=100*(tot-miss)/tot if tot else 100
    rows.append(dict(g_kennung=st['_gid'],band=b,lektion=l,seite=st['seite'],formwerte=nf,kurzbelege=nk,fehlend_formwerte=fm,fehlend_kurzbelege=kb,quote_prozent=round(q),ursache=ur,nachpruefung=nach,annahme=ann))
rows.sort(key=lambda r:r['quote_prozent'])
unter=[r for r in rows if r['quote_prozent']<80]
cnt=collections.Counter(r['klasse'] for r in R)
# Punkt 8
L=json.load(open('/home/claude/latein/bestand/lesetexte.json'))
ids=set()
for l in L['lektionen']:
    for t in l.get('lesetexte',[]): ids.add(t['id'])
P8=[(76,38,77),(80,39,61),(92,40,80),(96,41,77),(100,42,79),(110,43,62),(114,44,73),(124,45,66),(128,46,80),(132,47,73),(136,48,75),(140,49,61),(144,50,65)]
p8=[dict(seite=s,lektion=l,id=f'T-B2-L{l}-E',vorhanden=(f'T-B2-L{l}-E' in ids),gpt_woerter=w) for s,l,w in P8]
assert not any(x['vorhanden'] for x in p8)
d=[r for r in R if r['klasse']=='d']
def esc(x): return str(x).replace('|','\\|').replace('\n',' ')
o=[]
o.append('# ChatGPT-Prüfung 1637-1710 (Textebene des Readers) - Auswertung\n')
o.append('Stand 11.12. Erzeugt durch skripte/gpt_auswertung/auswerten.py. Keine bestehende Datei geändert. Quelle: ergebnisse/gpt/1637.txt bis 1710.txt (72 Nachrichten; 1639 und 1700 fehlen). Wichtig: ChatGPT hat die TEXTEBENE des Readers gelesen, nicht das Druckbild. Das Druckbild schlägt die Textebene.\n')
o.append('## 1. Bilanz je Auftragspunkt\n')
o.append('Methode von ChatGPT: Vorkommen der Zeichenfolge auf der genannten Seite (nicht Zellposition, nicht Zusatzzeilen). Die Angaben "N Formwerte" in den Schrittmeldungen sind die NICHT gefundenen Werte. "Formwerte" = Zellen der formen-Tabellen mit mindestens 2 Buchstaben (rekonstruiert, stimmt in vier Blöcken exakt); "Beispiele" = buchbeispiele_kurz (stimmt in sechs Blöcken exakt).\n')
o.append('| Punkt | Gegenstand | Geprüft (Umfang) | Methode | Dadurch gesichert | Ausdrücklich NICHT gesichert |\n|---|---|---|---|---|---|')
B=[('1','Band 1 Wortschatz L1-25','619 Zeilen (125/139/156/118/81 je Block)','Zeile gegen Textebene, Umbrüche manuell','Latein und Deutsch je Zeile vorhanden; 8 Umbruchfälle manuell bestätigt','Zeilen, die im Druck fehlen, aber bei uns auch fehlen; Zusätze; Längenzeichen (Textebene kann abweichen, z. B. īnfēlix)'),
('2','Band 1 Stammformen','109 Zeilen (18/32/31/28), 66 nummeriert','Zeilenreihenfolge und Werte','Zeilenzahl je Seite stimmt mit unserer Datei','Zeilen ohne Nummer (Komposita) nur seitenweise'),
('3','Band 2 und 3 Stammformen','232 und 335 Zeilen','wie 2','Zahl, Reihenfolge und Werte; Ausnahme B2 S.261 Nr.8 (Nummer nicht gefunden)','Zusatzzeilen im Reader, die bei uns fehlen'),
('4','Formentabellen','alle genannten Tabellenseiten (B1 S.239-248, B2 S.244-260, B3 S.180-197); Zellzahl je Seite = unsere Zellen ohne Strich','nur Seitenvorkommen von Zellwerten','Jeder Wert kommt irgendwo auf der Seite vor','Zellposition, fehlende Druckzeilen, falsch zugeordnete gleichlautende Zellen; 166 Strichzellen; B2 S.243 (188 Zellen) und B3 S.176-179 (629 Zellen) nicht im Auftrag'),
('5','Band 1 Grammatik L1-24','78 Schritte (G-IDs per lektionen.json); Block-Summen unten','Formwerte und Kurzbelege seitenweise','Erlaubt Seitenbefund; viele Nichtfunde erklärt (Abschnitt 4)','Alle Satzlehre-Schemata (Grafik); Grundbegriffe S.238-239; Schritte mit Seitenüberhang'),
('6','Band 3 Grammatik L51-68','50 Schritte','wie 5','wie 5','Grundbegriffe S.174-175 ("0 Dateischritte")'),
('7','Vier Inhaltsfragen Band 1','4 Fragen (L12, L13, L14, L16)','Leseeinschätzung','Antworten liegen vor (Abschnitt 7)','Textebene, kein Seitenbild'),
('8','B2 L38-50 Einstiegsseiten','13 Seiten','Wortzählung','Existenz eines lat. Stücks je Seite','Inhalt; Texte nicht gelesen (Abschnitt 6)')]
for b in B: o.append('| '+' | '.join(b)+' |')
o.append('\nStand 1710 nach ChatGPT: Punkte 1 bis 6 "teilweise", 7 und 8 "erledigt".\n')
o.append('Wörtlich aus 1710: "Technische Prüfgrenze: Die Textebene gibt mehrere Seiten als linearisierten Text mit getrennten Spaltensegmenten aus. Damit lässt sich der Seitenbefund reproduzieren, eine vollständige Kontrolle auf fehlende Druckzeilen und falsch zugeordnete gleichlautende Zellen aber nicht verlässlich bestätigen. Vergrößerte Druckbilder wurden für die Meldungen zu 1636 nicht als geprüft gewertet."\n')
o.append('Blockzahlen (gefunden/gesamt): 1691+1707 B1 L1-5: Formwerte 159/175, Kurzbelege 36/41. 1696 L6-8: 196/196, 13/14. 1698 L9-11: 232/263, 26/27. 1701 L12-15: 103/170, 17/26. 1703 L16-20: 205/287, 12/24. 1705 L21-24: 145/192, 14/21. 1697 B3 L56-59: 89/114, 16/17. 1699 L60-62: 116/122, 13/17. 1702 L62-68: 71/98, 17/21. 1706 Mehrseitenschritte: L62 G F 6/12 und 2/2; L68 G2 S Kurzbelege 2/3. 1693 (B3 L51-56, 17 Schritte): keine Zählung.\n')
o.append('## 2. Klassen (Anzahl Einzelabweichungen)\n')
o.append('| Klasse | Bedeutung | Anzahl |\n|---|---|---|')
for k in 'abcde': o.append(f'| {k} | {KL[k]} | {cnt[k]} |')
o.append(f'| | gesamt | {len(R)} |\n')
o.append('Hinweis: Mehrere Befunde sind in einer Zeile gebündelt (z. B. Formwerte eines Schritts). Sammelposten ohne Auflistung stehen in Abschnitt 4.\n')
o.append('## 3. Einzelabweichungen (vollständig)\n')
o.append('| ID | Pkt | Nachr. | Band | Seite | Stelle | G-Kennung | Ist in unserer Datei | Reader/ChatGPT | Kl. | Einordnung | Beleg | Nachprüfung |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|')
for r in R:
    o.append('| '+' | '.join(esc(r[k]) for k in ['id','punkt','nachricht','band','seite','stelle','g','ist','reader','klasse','einordnung','beleg','nachpruefung'])+' |')
o.append('\n### 3.1 Runde 7 am Druckbild (Klasse d)\n')
o.append('| ID | Band | Seite | Was lesen | Verdacht | Priorität |\n|---|---|---|---|---|---|')
PR={'ūnīus':'hoch','māgnus':'hoch','vidēō':'hoch','fīlius':'hoch','īgnōrat':'hoch','cōnfīdere':'hoch','Seitenzuordnung':'hoch','supplicīō':'mittel','Dīgnus':'mittel','Nr.8':'niedrig','Sprecherrolle':'mittel'}
for r in d:
    p='mittel'
    t=r['stelle']+r['ist']
    for k,v in [('ūnius','hoch'),('magnus','hoch'),('vidēō','hoch'),('filius','hoch'),('ignōr','hoch'),('cōnfidere','hoch'),('L53','hoch'),('supplic','mittel'),('Dignus','mittel'),('Nr.8','niedrig'),('Einzelfrage 3','mittel')]:
        if k in t: p=v;break
    o.append(f"| {r['id']} | {r['band']} | {r['seite']} | {esc(r['stelle'])} | {esc(r['einordnung'][:240])} | {p} |")
o.append('\n## 4. Sammelposten Grammatik (Punkte 5 und 6)\n')
o.append('### 4.1 Warum Werte in der Textebene fehlen können, ohne dass ein Fehler vorliegt\n')
o.append('Geprüft per Skript gegen unsere Dateien. Rangfolge der Ursachen:\n')
o.append('1. Seitenüberhang (U): unser Feld seite nennt nur die erste Seite, der Inhalt läuft laut eigenem regel- oder unsicher-Vermerk auf die nächste Seite weiter; ChatGPT durchsuchte nur die genannte Seite. Beispiele: B1 L13 G2 F (24 von 24 Werten = beide esse/posse-Tabellen auf S.210), L19 G1 F (61 offen = 60 Pluralzellen auf S.221), L23 G1 F (19 offen = 12+6+1 der Tabellen auf S.232/233); B3 L57 G1 S (20 Zellen S.150), L59 G2 F (S.154). Weitere: B1 L15 G2 F, L17 G1 S, L18 G1 S, L20 G1 S, L20 G2 S, L22 G1 F, L24 G1 S, L12 G+ S, L1 G4 F; B3 L52 G2 S.')
o.append('2. Kombizellen (K): Latein und deutsche Glosse in einer Zelle, "ego (ich)" (B1 L10 G1 F 16/20, L12 G1 F 15/20, L12 G2 F 18/26, L20 G1 F, L20 G2 F); Zellen mit "->" oder "-".')
o.append('3. Normalisierung (N): im Buch mit Trennstrichen gedruckt, bei uns ohne (B1 L24 G2 S laut Vermerk; Kurzbelege vocāvī, cucurrī, vocāveram, vocāverō aus Zellen wie vocāv-ī zusammengesetzt).')
o.append('4. Ellipsen (E): Zellen mit "..." (B3 L64 G2 S 10/10, L66 G2 S 10/10, L64 G1 F, L62 G S); verbunden mit der offenen Frage R1 (Ellipse nicht entscheidbar).')
o.append('5. Grafik (G): Satzschemata und Pfeilgrafiken stehen im Druck als Bild (B1 L17 G1 S, B3 L62 G F). Fast alle reinen Kurzbeleg-Fehlstellen liegen in S-Schritten (Satzlehre).')
o.append('6. Redaktionelles (R): unsere Erläuterungen in Zellen (B3 L66 G1 F "Form: quis, quid verdoppelt").')
o.append('7. Zusammenhang mit Trennstrichen: als allgemeine Ursache WIDERLEGT. B1 L6-8 (S.192-197) hat rund 130 Zellen mit Trennstrichen, 196 von 196 Formwerten wurden gefunden. Trennstriche wirken nur über die Kurzbelege (Normalisierung).')
o.append('8. Echte Fehler, die als Nichtfund auftauchen: nur wenige, alle Längenzeichen (Klasse d: ūnius, māgnus, vidēō, fīlius, īgnōrat, cōnfidere, supplicīō, Dīgnus).\n')
o.append('### 4.2 Schritte mit Fundquote unter 80 Prozent und Nachprüfbedarf am Druckbild\n')
o.append('Quote = (Formwerte + Kurzbelege - fehlende) / (Formwerte + Kurzbelege); Gesamtzahlen aus unserer Datei, fehlende Zahlen aus den Schrittmeldungen von ChatGPT (soweit eindeutig) bzw. Annahme (Spalte Annahme).\n')
o.append('| G-Kennung | Seite | Formwerte | Kurzbelege | fehlend (F/K) | Quote % | Ursache | Nachprüfung am Druckbild | Annahme |\n|---|---|---|---|---|---|---|---|---|')
for r in unter: o.append(f"| {r['g_kennung']} | {r['seite']} | {r['formwerte']} | {r['kurzbelege']} | {r['fehlend_formwerte']}/{r['fehlend_kurzbelege']} | {r['quote_prozent']} | {r['ursache']} | {r['nachpruefung']} | {esc(r['annahme'])} |")
o.append('\nUrsachen-Kürzel: U Seitenüberhang, N Normalisierung, E Ellipse, G Grafik, K Kombizelle, R redaktionell, Z echter Zeichenverdacht (siehe Klasse d).')
o.append('\nBewertung (Einschätzung): Die Schritte mit Ursache U brauchen keine Druckbildprüfung, sondern einen zweiten Textebenenabgleich über beide Seiten (Auftrag an ChatGPT mit seite-Feld erweitert um die Folgeseite). Schritte mit E bleiben offen, solange R1 offen ist. Druckbild nötig nur bei Z (Klasse d).\n')
o.append('Vorschlag (nicht umgesetzt): Feld seite der Grammatikdateien um die Folgeseite erweitern (z. B. "209-210"), damit künftige Abgleiche vollständig sind.\n')
o.append('### 4.3 Seitenabgleich Band 3\n')
o.append('Skriptvergleich Grammatikseite je Lektion (Datei) gegen band3_inhalt.json (grammatik_seite): nur L53 weicht ab (Datei S.140, Inhaltsverzeichnis S.141); siehe d-Liste.\n')
o.append('## 5. Punkt 7: Vergleich der vier Antworten\n')
o.append('| Lektion | Seite | unsere Fassung | ChatGPT | Urteil und Vorschlag |\n|---|---|---|---|---|')
for r in R:
    if r['punkt']==7: o.append(f"| {r['g'][5:11]} | {r['seite']} | {esc(r['ist'])} | {esc(r['reader'])} | {r['klasse']}: {esc(r['einordnung'])} |")
o.append('\nNur Vorschläge; lesetexte.json wurde nicht verändert. Siehe auch band1/pruefung/lesetexte_helfer_gegen_GPT.md Abschnitt 4.\n')
o.append('## 6. Punkt 8: Nacharbeit "am Buch auswerten"\n')
o.append('Skriptprüfung: In lesetexte.json fehlen alle 13 Datensätze T-B2-L38-E bis T-B2-L50-E (nur -H vorhanden; Lektionsanfangsseiten 76 bis 144 stimmen). Aufbau-Texte erwähnen die Kästen, haben aber keine Datensätze.\n')
o.append('| Seite | Lektion | Soll-ID | in lesetexte.json | ChatGPT-Wortzahl (ca.) |\n|---|---|---|---|---|')
for x in p8: o.append(f"| {x['seite']} | {x['lektion']} | {x['id']} | nein | {x['gpt_woerter']} |")
o.append('\nArbeit: Stück je Seite am Buch lesen, Datensatz anlegen (Text, Übersetzungsabgleich, Personen). ChatGPT hat die Stücke nicht gelesen, nur gezählt.\n')
o.append('## 7. Offen\n')
o.append('- Runde 7 am Druckbild: Klasse-d-Liste (Abschnitt 3.1).\n- Zweiter Textebenenabgleich für Schritte mit Seitenüberhang (Abschnitt 4.2), mit erweiterter Seitenangabe.\n- Nachträglicher Auftrag: B2 S.243, B3 S.176-179, Grundbegriffe B1 S.238-239 und B3 S.174-175 sowie die 166 Strichzellen.\n- R1 (Ellipse) und R2 (NcI) bleiben offen.\n- B2 L38-50 Einstiegsstücke am Buch auswerten.\n')
open('/home/claude/latein/bestand/gpt_pruefung_1637-1710.md','w').write('\n'.join(o))
json.dump(dict(stand='11.12.',quelle='ergebnisse/gpt/1637.txt-1710.txt',hinweis='ChatGPT las die Textebene, nicht das Druckbild',klassen=KL,anzahl_je_klasse=dict(cnt),
  einzelabweichungen=R,runde7_klasse_d=[r['id'] for r in d],grammatik_schritte_quote=rows,grammatik_unter_80=[r['g_kennung'] for r in unter],punkt8_fehlende_einstiege=p8),
  open('/home/claude/latein/bestand/gpt_pruefung_1637-1710.json','w'),ensure_ascii=False,indent=1)
print(dict(cnt),len(unter),len(rows))
for r in rows: print(r['g_kennung'],r['quote_prozent'],r['formwerte'],r['kurzbelege'])
