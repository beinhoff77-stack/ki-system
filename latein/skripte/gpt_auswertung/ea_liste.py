# Einzelabweichungen aus ChatGPT 1637-1710 mit Einordnung a-e. Ist-Werte werden aus unseren Dateien geholt.
import sys
sys.path.insert(0,'/home/claude/skripte/gpt_auswertung')
from auswerten_basis import *

KL={'a':'inzwischen berichtigt','b':'am Druckbild schon entschieden','c':'nur Darstellung',
    'd':'neuer echter Verdacht - am Druckbild prüfen','e':'sachlicher Hinweis ohne Dateiänderung'}

def bauen():
    G=lade_grammatik(); W,_=ws_v4()
    R=[]
    def gid(b,l,s): return gram_get(G,b,l,s)['_gid']
    def gs(b,l,s): return gram_get(G,b,l,s)['seite']
    def add(**k):
        k.setdefault('feld',''); k.setdefault('beleg',''); k.setdefault('nachpruefung','nein'); k.setdefault('sicherheit','belegt')
        k['id']='EA-%03d'%(len(R)+1)
        R.append(k)
    # ---------------- Punkt 1 Wortschatz Band 1
    for (l,p,s) in [(3,6,152),(4,7,153),(4,8,153),(4,15,153),(4,16,153),(4,17,153),(5,16,154)]:
        add(punkt=1,nachricht='1637',band=1,seite=str(s),stelle=f'Wortschatz {l}.{p}',g='W-B1',feld='Latein/Deutsch/Zusatz',
            ist=ws_str(W,l,p),reader='Treffer wegen Zeilenumbruch nur manuell zu bestätigen; Latein und Deutsch passen',art='Umbruch',
            klasse='c',einordnung='Kein Befund. Eintrag ist im Druck mehrzeilig (Zusatzspalte mit Fremdwort/Merkhilfe bzw. eingerückte Wendung); ChatGPT hat manuell bestätigt.',
            beleg='v4-Eintrag, Feld zusatz/markierung')
    add(punkt=1,nachricht='1638, 1642',band=1,seite='160',stelle='Wortschatz 10.25',g='W-B1-L10',feld='Latein',ist=ws_str(W,10,25),
        reader='kombinierte Zeichenfolge in der Textebene nicht bestätigt; 1642: prōdesse, prōsum, prōdes und Anmerkung stehen in getrennten Segmenten',art='Segmentierung',
        klasse='c',einordnung='Im Druck steht die Zeile dreizeilig umbrochen (Vermerk markierung: "Latein-Spalte dreizeilig umbrochen", "aber:" grau). ChatGPT bestätigt in 1642 alle Bestandteile einzeln. Keine Änderung.',
        beleg='band1_wortschatz_v4.json L10 pos 25; technische_pruefung.md Z.128')
    add(punkt=1,nachricht='1642',band=1,seite='176',stelle='Wortschatz 23.5',g='W-B1-L23',feld='Latein',ist=ws_str(W,23,5),reader='īnfēlīx (zusätzliches Macron)',art='Längenzeichen',
        klasse='b',einordnung='Am Druckbild entschieden: i vor x in der Grundform KURZ (Punkt), Gen. īnfēlīcis lang. Datei richtig; Textebene weicht ab. Druckbild schlägt Textebene.',
        beleg='streitfaelle_runde1.md Nr.12 (ziemlich sicher); streitfaelle_runde6_band1_2.md T1-8 (sicher, zwei Anläufe)')
    add(punkt=1,nachricht='1642',band=1,seite='144-147',stelle='Wortschatz 25.3 (Wortangabe Lektüre L25)',g='W-B1-L25',feld='Deutsch',ist=ws_str(W,25,3)+' [deutsch_herkunft: ergänzt, steht nicht im Buch]',
        reader='deutscher Kontext nennt Onkel; Zusatz "(mütterlicherseits)" nicht bestätigt',art='Zusatz',
        klasse='e',einordnung='Stimmt mit unserem eigenen Vermerk überein: im Buch steht an dieser Stelle nur die lateinische Form (avunculus), die deutsche Bedeutung ist von uns ergänzt (gilt für alle vier Wortangaben nūbēs, cinis, avunculus, liber). "Mutterbruder" ist sachlich richtig für avunculus. Keine Dateiänderung nötig; falls die App nur Buchtext zeigen soll: Zusatz weglassen (Entscheidung Projektleiter).',
        beleg='band1_wortschatz_v4.json L25 pos 3 (deutsch_herkunft); BERICHT.md Z.280')
    add(punkt=1,nachricht='1642',band=1,seite='175/176',stelle='Seitenlage L22, L23, L24',g='W-B1',feld='Seite',
        ist='v4: L22 S.175 (23 Zeilen), L23 S.176 (17), L24 S.176 (9), L25 ohne eigene Seite (9)',reader='L22 auf S.175, L23 und L24 gemeinsam auf S.176',art='Seitenlage',
        klasse='e',einordnung='Deckt sich mit unserer Datei (Zeilenzahlen 23/23/17/9/9 stimmen ebenfalls).',beleg='band1_wortschatz_v4.json')
    add(punkt=1,nachricht='1642',band=1,seite='174, 178',stelle='Nicht-Wortschatzseiten',g='',feld='',ist='keine Lernzeilen in der Datei für S.174, S.178',
        reader='S.174 enthält Übungsaufträge, S.178 erläutert den Grammatikaufbau',art='Hinweis',klasse='e',einordnung='Keine Lernzeilen; nichts zu tun.',beleg='-')
    # ---------------- Punkt 3
    add(punkt=3,nachricht='1644, 1710',band=2,seite='261',stelle='Stammformen Nr.8 monēre',g='B2-Stammformen',feld='Nummer',
        ist='S.261 | 8 | monēre | moneō | monuī | monitum | (er)mahnen, erinnern  (band2_stammformen_pruefdatei.txt)',
        reader='in der Textebene fehlt die Nummer 8; monēre mit Formen und Bedeutung steht in richtiger Reihenfolge',art='Nummer',
        klasse='d',einordnung='Reihenfolge und Inhalt bestätigt; nur die Zahl "8" ist in der Textebene nicht zu finden. Vermutlich Reader-Artefakt (Nummer in eigener Spalte), aber nicht am Druckbild geprüft; in Runde 1-6 kam S.261 nur mit Nr.12 (ardēre) vor.',
        beleg='kein früherer Befund zu Nr.8',nachpruefung='ja (niedrig)',sicherheit='Vermutung: Reader-Artefakt')
    add(punkt=3,nachricht='1645',band=3,seite='200',stelle='Stammformen Nr.37 īgnōscere',g='B3-Stammformen',feld='Form',
        ist='īgnōscere, īgnōscō, īgnōvī, – (band3_stammformen_pruefdatei.txt, Fassung 4)',reader='"Die aktuelle Datei enthält bereits īgnōscere"',art='Hinweis',
        klasse='a',einordnung='Am 11.12. nach Druckbild berichtigt (A-Lesung ignōscere war falsch). ChatGPT hat die neue Fassung gelesen.',beleg='streitfaelle_runde3.md Nr.4; streitfaelle_runde6_band3.md T1-13')
    add(punkt=3,nachricht='1645',band=3,seite='206',stelle='Stammformen Nr.156 ferre, "(m. NcI)"',g='B3-Stammformen',feld='Abkürzung',
        ist='(m. NcI) mit großem I',reader='"enthält bereits ... NcI"',art='Schreibung I/l',klasse='b',
        einordnung='Am Druckbild nicht entscheidbar (Tendenz: kleines l, "Ncl"); Entscheidung: als NcI führen, inhaltlich NcI gemeint. ChatGPTs Textebene bestätigt NcI, das ist aber kein Druckbefund. Unverändert.',
        beleg='streitfaelle_runde6_band3.md T1-28 (unsicher); streitfaelle_rest.md R2')
    # ---------------- Punkt 4
    add(punkt=4,nachricht='1652',band=1,seite='246',stelle='Tabelle 8 Deutsche Verben, Zeile "Spalten links:"',g='band1_formen_buch_konsens.json',feld='wert',
        ist='"starkes Verb ; Spalten rechts:" (Status nur_in_A)',reader='kombinierte Zeichenfolge nicht vorhanden (85 von 86 Werten gefunden)',art='Metadaten',
        klasse='c',einordnung='Die Zeile "Spalten links:" mit dem Zusatz "Spalten rechts:" ist ein Strukturvermerk der Abschreibung, keine Buchzelle. ChatGPT selbst: "kein belegter Formenfehler".',beleg='band1_formen_buch_konsens.json S.246')
    add(punkt=4,nachricht='1656, 1692',band=2,seite='244',stelle='Tabellen 3.1/3.2 Personal-/Possessivpronomina (36 Zellen)',g='band2_formen_buch_konsens.json',feld='form',
        ist='36 Felder der Form "Latein // Deutsch", z. B. "ego // ich", "tū // du", "mihi // mir"',reader='Trenner // nicht in der Textebene; 36 kombinierte Felder nicht als Ganzes auffindbar',art='kombinierte Felder',
        klasse='c',einordnung='Nachprüfung 1692: alle 72 Teilwerte kommen auf S.244 vor; // ist Konvention unserer Datei. Damit alle 96 Zellen seitenbezogen belegt.',beleg='1692')
    n243=188; n176=188+150+126+165
    add(punkt=4,nachricht='1636 (Auftrag), 1710',band='2 und 3',seite='B2 S.243; B3 S.176-179',stelle='Formentabellen außerhalb des Auftragsumfangs',g='band2/3_formen_buch_konsens.json',feld='Zellen',
        ist=f'B2 S.243: 4 Tabellen, {n243} nichtleere Zellen (ohne Strich); B3 S.176-179: 13 Tabellen, {n176} Zellen. Zusammen {n243+n176} Zellen',
        reader='nicht geprüft (Auftrag nannte B2 S.244-260 und B3 S.180-197)',art='Lücke im Auftrag',klasse='e',
        einordnung='Kein Fehler ChatGPTs: die Seiten standen nicht im Auftrag 1636. Sie sind damit gegen die Textebene ungeprüft (Nomina-Deklinationen, Adjektive, Pronomina). Nacharbeit: Auftrag für B2 S.243 und B3 S.176-179 nachschieben.',
        beleg='eigene Zählung (zellen_zaehlen.py)',nachpruefung='Auftrag nachschieben')
    add(punkt=4,nachricht='1710',band='1, 2, 3',seite='Anhang-Tabellen',stelle='Strich-Zellen "–"',g='',feld='Zellen',
        ist='In den geprüften Seiten stehen 166 Zellen mit nur "–" (B1 23, B2 62, B3 81) und 121 leere Felder (B1 100, B2 2, B3 19)',
        reader='"Striche in Leerfeldern" offen; Zellzählung von ChatGPT enthält nur nichtleere Zellen ohne Strich',art='Prüfgrenze',klasse='e',
        einordnung='Die 166 Strich-Zellen sind nicht gegen die Textebene geprüft (ob an der Stelle im Druck wirklich ein Strich steht). Aus Zählung rekonstruiert: ChatGPTs Zahl je Seite = unsere Zahl der Zellen ohne Strich (45 Seiten stimmen alle überein).',beleg='eigene Zählung')
    # ---------------- Punkt 5/6 Grammatik, Band 1
    def G1(l,s): return gid(1,l,s)
    # 1691
    add(punkt=5,nachricht='1691, 1707',band=1,seite='182',stelle='L1 G3 S Subjekt und Prädikat',g=G1(1,'G3 S'),feld='buchbeispiele_kurz',
        ist='; '.join(x['lat'] for x in gram_get(G,1,1,'G3 S')['buchbeispiele_kurz']),reader='drei Dateifelder (u.a. "Mārcus clāmat.") nicht als zusammenhängende Zeichenfolge gefunden',art='Kurzbeleg',
        klasse='c',einordnung='Satzlehre-Schritt; Beispiele stehen im Buch in Satzschema/Randhinweisen. Kein Hinweis auf Wortlautfehler (Beispiele im Regeltext identisch). Nicht belegt, daher Vermutung.',beleg='Muster: Satzlehre-Schritte (S) verfehlen Kurzbelege häufiger (siehe Auswertung)',sicherheit='Vermutung',nachpruefung='optional')
    add(punkt=5,nachricht='1691, 1707',band=1,seite='185',stelle='L2 G+ S Apposition',g=G1(2,'G+ S'),feld='buchbeispiele_kurz',
        ist='; '.join(x['lat'] for x in gram_get(G,1,2,'G+ S')['buchbeispiele_kurz']),reader='zwei Felder nicht als zusammenhängende Zeichenfolge gefunden',art='Kurzbeleg',
        klasse='c',einordnung='Beispiel "Tirō servus" ist ein Ausschnitt (kein Satz); "Phila serva labōrat." steht im Buch als Schema (Bezugswort - Apposition - Prädikat, so im Regeltext vermerkt). Vermutung: Schema-Darstellung.',beleg='band1_grammatik_L01-12_neu.json Regeltext "Schema: Phila (Bezugswort) serva (Apposition) labōrat"',sicherheit='Vermutung',nachpruefung='optional')
    add(punkt=5,nachricht='1691, 1707',band=1,seite='188-189',stelle='L4 G2 F Verb: kons. Konjugation mit i-Erweiterung',g=G1(4,'G2 F'),feld='formen (Lernformen)',
        ist='Tabelle Lernformen: "colĕre, colō" | "cupĕre, cupiō" | "monēre, moneō" | "audīre, audiō" (Inf. und 1. Sg. in EINER Zelle); Breve auf ĕ; Bausteine cupi-, -u-, -nt',
        reader='u.a. colĕre, colō: Wortfolge so nicht gefunden (insgesamt 16 Formwerte der Blockmeldung offen)',art='Formen',
        klasse='b',einordnung='Das Breve ist am Druckbild entschieden (colěre/cupěre mit Breve, ziemlich sicher) und steht so in der Datei; ChatGPT hatte es in 1608 in der Textebene gesehen. Dass die Zelle "colĕre, colō" nicht als Ganzes gefunden wird, liegt an unserer Kombizelle (Inf. + 1. Sg.) und der Bausteinschreibung. Die 16 Formwerte sind in der Meldung keiner Stelle sicher zugeordnet (Annahme: dieser Schritt).',
        beleg='streitfaelle_runde5.md Nr.2; korrekturen_offen.md; streitfaelle_runde6_offen.md Nr.24',sicherheit='belegt (Breve), Rest Vermutung')
    # 1693 (Band 3)
    add(punkt=6,nachricht='1693',band=3,seite=str(gs(3,53,'G S/F')),stelle='L53 G S/F Partizip Futur Aktiv',g=gid(3,53,'G S/F'),feld='formen/buchbeispiele_kurz',
        ist='Tabelle "Bildung des PFA" (5 Zeilen, z. B. "vocāre -> vocāt-ūrus, -ūra, -ūrum") und Beispiel "Britannī oppida dēfēnsūrī cōpiās colligunt."; Seitenangabe der Datei: 140; Inhaltsverzeichnis (band3_inhalt.json) nennt für L53 die Grammatikseite 141',
        reader='Formschema für PFA und Britannī ... colligunt nicht auf S.140 auffindbar; "Seitenzuordnung prüfen"',art='Seite',
        klasse='d',einordnung='Echter Verdacht auf falsche Seitenzuordnung: L53 ist die einzige der 18 Lektionen von Band 3 (L51-68), deren erste Grammatikseite in der Datei (140) vom Inhaltsverzeichnis (141) abweicht. Der WH-Teil der Datei steht auf S.141/142. Am Druckbild: auf welcher Seite stehen das PFA-Schema und der Beispielsatz (S.140 oder S.141)?',
        beleg='Skriptvergleich Grammatikseite Datei/Inhaltsverzeichnis (siehe MD Abschnitt 5.3)',nachpruefung='ja')
    add(punkt=6,nachricht='1693',band=3,seite=str(gs(3,54,'G3 S')),stelle='L54 G3 S Konjunktiv im Nebensatz: Nachzeitigkeit',g=gid(3,54,'G3 S'),feld='buchbeispiele_kurz',
        ist='Ovidius ignōrat, num Rōmam reditūrus sit. | Ovidius ignōrāvit, num Rōmam reditūrus esset.  (erstes i ohne Längenzeichen)',reader='"Ovidius ignōrat bzw. ignōrāvit, num Rōmam reditūrus sit bzw. esset" nicht als exakte Zeichenfolgen auffindbar',art='Beispiele',
        klasse='d',einordnung='Beide Sätze enthalten ignōr-; im Buch wird das Verb sonst mit Längenzeichen vor gn geschrieben (Wortschatz Band 1 L4: īgnōrāre, nōn īgnōrāre; Band 2 īgnōtus, dīgnus; Band 3 īgnōminia, īgnōscere). Vermutlich fehlt das Makron im ersten i: īgnōrat / īgnōrāvit. Beide Beispiele sind nicht gefunden, die übrigen Wörter der Sätze sind unauffällig.',
        beleg='Wortschatz-Konvention īgn-; streitfaelle_runde1.md Nr.6 (īgnis)',nachpruefung='ja',sicherheit='Vermutung (starkes Indiz)')
    add(punkt=6,nachricht='1693',band=3,seite='136',stelle='L51 G1 F Komparation, Superlativtabellen',g=gid(3,51,'G1 F'),feld='formen',
        ist='Superlativ Sg./Pl.: long-issim-us, long-issim-a, long-issim-am, long-issim-ā ... (Bindestriche als Bausteingrenzen)',reader='u.a. long-issim-am und long-issim-ā in dieser Segmentierung nicht auffindbar; "Trennstriche prüfen"',art='Formen',
        klasse='c',einordnung='Komparativtabellen (long-ior, long-iōr-em ...) mit gleicher Schreibweise wurden gefunden, nur Superlativformen nicht; die Bausteintrennung im Superlativ (long-issim- oder longissim-) ist die einzige Unbekannte. Kein Längenzeichenverdacht. Optional am Druckbild: Trennstrichsetzung der Superlativtabelle.',
        beleg='band3_grammatik_L51-59_A.json L51 G1 F',sicherheit='Vermutung',nachpruefung='optional')
    # 1696
    add(punkt=5,nachricht='1696',band=1,seite='192-193',stelle='L6 G1 S Dativ als Objekt',g=G1(6,'G1 S'),feld='buchbeispiele_kurz',
        ist='Sevērus amīcīs fābulam narrat.',reader='als absolute Zeichenfolge nicht gefunden; "Wortlaut/Layout noch abgleichen"',art='Kurzbeleg',
        klasse='c',einordnung='Satz steht im Regeltext mit denselben Längenzeichen; Satzlehre-Schritt (Schema), Stufe der Textebene unklar. Kein innerer Widerspruch (Wortschatz hat keine Gegenform). Vermutung Layout.',beleg='-',sicherheit='Vermutung',nachpruefung='optional')
    # 1697 (Band 3)
    add(punkt=6,nachricht='1697',band=3,seite='149 (Tabelle steht auf S.150)',stelle='L57 G1 S Aufforderungen, Geschafft!-Übersicht',g=gid(3,57,'G1 S'),feld='formen',
        ist='Tabelle "Funktionen des Konjunktivs im Hauptsatz" 20 Formwerte, z. B. "Optativ (erfüllbar, Ggw.)"; unsicher-Vermerk: "Die Geschafft!-Übersicht steht auf S.150 oben"',reader='u.a. "Optativ (erfüllbar, Ggw.)" nicht wörtlich auffindbar (gesamt 25 Formwerte im Block offen)',art='Tabellenwerte',
        klasse='c',einordnung='Erklärt durch unsere Seitenangabe: die Übersicht steht laut eigenem Vermerk auf S.150, die Datei führt den Schritt unter S.149; ChatGPT hat S.149 durchsucht. Außerdem sind die Zeilenbezeichnungen (Optativ ... Ggw./Verg., Irrealis) teilweise von uns formuliert. Alle 20 Zellen + 5 aus L59 = 25 offen.',beleg='band3_grammatik_L51-59_A.json L57 G1 S unsicher',nachpruefung='nein (Abgleich mit S.150 wiederholen)')
    add(punkt=6,nachricht='1697',band=3,seite='153 (Kasten auf S.154)',stelle='L59 G2 F Partizipien der Deponentien',g=gid(3,59,'G2 F'),feld='formen/buchbeispiele_kurz',
        ist='Tabelle "PPP mit Gleichzeitigkeit" (arbitrātus, -a, -um | ratus ... | veritus ... | ūsus ...) und Beispiel "Claudius praedam ingentem pollicēns animōs mīlitum cōnfirmāvit."; Vermerk: "Der Kasten zu PPP-Gleichzeitigkeit steht auf S.154"',reader='u.a. arbitrātus, -a, -um und der Claudius-Satz auf S.153 nicht in dieser Zeichenfolge auffindbar; "Seitenfortsetzung prüfen"',art='Formen/Beleg',
        klasse='c',einordnung='Erklärt durch Seitenüberhang: Kasten steht laut eigenem Vermerk auf S.154, Datei nennt nur S.153. Abgleich mit S.153-154 wiederholen.',beleg='band3_grammatik_L51-59_A.json L59 G2 F unsicher',nachpruefung='nein (Abgleich mit S.153-154 wiederholen)')
    # 1698
    add(punkt=5,nachricht='1698',band=1,seite='200',stelle='L9 G2 S in/sub + Geschafft!: Präpositionen',g=G1(9,'G2 S'),feld='formen',
        ist='14 von 22 Formwerten: u.a. "in lūd-um", "in lūd-ō", "sub port-am"; Geschafft!-Zellen der Form "ad – \'zu (... hin); bei, an\'"',reader='in lūd-um / in lūd-ō nicht als zusammenhängende Zeichenfolge gefunden',art='Formwerte',
        klasse='c',einordnung='Teils Kombizellen (Lemma + Bedeutung in einer Zelle, mit Ellipse "..."); unser Vermerk: "Zeilenzuordnung der Präpositionstabelle (Geschafft!) in Spalten übernommen" = Struktur ist von uns. Beispielzeilen mit Bindestrich in lūd-um sind sonst in B1 L6-8 durchgehend gefunden worden, daher kein reines Bindestrichproblem.',beleg='unsicher-Vermerk L9 G2 S',sicherheit='plausibel')
    add(punkt=5,nachricht='1698',band=1,seite='201',stelle='L10 G1 F Personalpronomina 1./2. Person',g=G1(10,'G1 F'),feld='formen',
        ist='16 von 20 Zellen sind "Latein (Deutsch)": ego (ich), nōs (wir), tū (du), mihī (mir) ...',reader='ego (ich) / nōs (wir) nicht als zusammenhängende Zeichenfolge gefunden',art='Formwerte',
        klasse='c',einordnung='Deutsche Glossen stehen im Druck vermutlich als eigene Zeile/Segment; unsere Zelle fasst "Latein (Deutsch)" zusammen. tibi (ohne Längenzeichen) und mihī sind am Druckbild entschieden (Runde 5 Nr.4a, 1708: tibi stimmt).',beleg='streitfaelle_runde5.md Nr.4a; 1708',sicherheit='plausibel')
    add(punkt=5,nachricht='1698, 1708',band=1,seite='201',stelle='L10 G2 F is, ea, id Plural, Nom. m',g=G1(10,'G2 F'),feld='formen',
        ist='eī (iī)   [Fassung 4; vorher in fuer_gpt: eī (ii)]',reader='eī (ii) in der Datei; im Reader eī (iī)',art='Längenzeichen in Klammerform',
        klasse='a',einordnung='Berichtigt am 11.12. (Fassung 4) nach Runde 5 Nr.4b (Druckbild: Haken auf dem zweiten ī sichtbar, sicher). ChatGPT hat die alte Prüfdatei gelesen.',beleg='streitfaelle_runde5.md Nr.4b; korrekturen_offen.md; feinarbeit1_protokoll.md Z.38')
    add(punkt=5,nachricht='1708',band=1,seite='201',stelle='L10 G1 F Dativ 2. Person',g=G1(10,'G1 F'),feld='formen',ist='tibi (ohne Längenzeichen)',reader='tibi (Übereinstimmung in der Textebene)',art='Bestätigung',
        klasse='b',einordnung='Kein Befund. Druckbild Runde 5 Nr.4a: tibi ohne Strich, mihī mit Strich - Textebene bestätigt.',beleg='streitfaelle_runde5.md Nr.4a')
    add(punkt=5,nachricht='1698',band=1,seite='204',stelle='L11 G1 S Funktionen des Adjektivs',g=G1(11,'G1 S'),feld='buchbeispiele_kurz',ist='Dominus et domina bonī sunt.',reader='nicht als zusammenhängende Zeichenfolge gefunden',art='Kurzbeleg',
        klasse='c',einordnung='Satz steht identisch im Regeltext; Wörter (bonī, domina) ohne Konflikt zu Wortschatz/Anhang. Satzlehre-Schritt; Vermutung Layout.',beleg='-',sicherheit='Vermutung',nachpruefung='optional')
    # 1699 (B3 L60-62)
    add(punkt=6,nachricht='1699',band=3,seite='155',stelle='L60 G1 F Semideponentien',g=gid(3,60,'G1 F'),feld='formen',
        ist='Tabellenzelle "cōnfidere, cōnfidō" (beide i OHNE Längenzeichen); Nachbarzelle "cōnfīsus sum"',reader='cōnfidere, cōnfidō nicht als zusammenhängende Zeichenfolge gefunden (der einzige offene Formwert dieses Schritts)',art='Formen',
        klasse='d',einordnung='Am Druckbild ist cōnfīdere/cōnfīdō MIT langem ī gedruckt: Wortschatz L60 S.123 (cōnfīdere, cōnfīdō, cōnfīsus sum) und Anhang Band 3 S.206 Nr.150 (alle drei i lang). Unsere Tabellenzelle hat kurzes i. Wahrscheinlich Lesefehler in der Grammatikdatei; am Druckbild S.155 lesen.',
        beleg='streitfaelle_runde2.md Nr.10; streitfaelle_runde3.md Nr.8',nachpruefung='ja',sicherheit='Vermutung (starkes Indiz)')
    add(punkt=6,nachricht='1699, 1709',band=3,seite='156',stelle='L60 G2 F Beispiel 1 "quōdam"',g=gid(3,60,'G2 F'),feld='buchbeispiele_kurz[0]',
        ist='Chrīstiānī Deum incrēdibilī quādam religiōne colunt.   [Fassung 4; vorher quōdam]',reader='quōdam bei religiōne in der Datei; im Reader quādam (femininer Ablativ)',art='Wortform',
        klasse='a',einordnung='Am 11.12. nach Druckbild berichtigt (Runde 6 Band 3 T1-10, sicher: im Druck fett quādam, kein Druckfehler).',beleg='streitfaelle_runde6_band3.md T1-10; feinarbeit6_protokoll.md Z.131')
    add(punkt=6,nachricht='1699',band=3,seite='156',stelle='L60 G2 F Beispiel 3',g=gid(3,60,'G2 F'),feld='buchbeispiele_kurz[2]',
        ist='Quīdam timent, nē supplicīō afficiantur.  (Wortschatz Band 3: supplicium, -ī n, ohne Längenzeichen auf dem i)',reader='nicht als zusammenhängende Zeichenfolge gefunden',art='Beispiel',
        klasse='d',einordnung='Der Satz steht als dritter Kastensatz; Runde 6 sah ihn am Druckbild nur als "Quīdam". Wortschatz führt supplicium mit kurzem i, unser Satz hat supplicīō mit langem ī - wahrscheinlich versetztes oder falsches Längenzeichen. Am Druckbild S.156 den dritten Kastensatz buchstabengenau lesen.',
        beleg='streitfaelle_runde6_band3.md T1-10 (Bemerkung); band3_wortschatz_v1.json supplicium',nachpruefung='ja',sicherheit='Vermutung')
    add(punkt=6,nachricht='1699',band=3,seite='157',stelle='L61 G1 S Genitiv und Ablativ der Eigenschaft',g=gid(3,61,'G1 S'),feld='formen/buchbeispiele_kurz',
        ist='Bsp: "vir māgnae virtūtis (Gen.)/māgnā virtūte (Abl.)" und "Imperātor māgnae virtūtis/māgnā virtūte est."; Zelle "virtūte"',reader='nicht als zusammenhängende Zeichenfolge gefunden (1 Formwert, 2 Beispiele)',art='Formen/Beispiele',
        klasse='c',einordnung='Die Beispiele sind von uns mit "/" aus zwei Varianten zusammengezogen (Gen./Abl.); im Druck stehen die Varianten getrennt. Darstellung.',beleg='-',sicherheit='plausibel')
    add(punkt=6,nachricht='1699',band=3,seite='160',stelle='L62 G S Verwendung des Gerundivums',g=gid(3,62,'G S'),feld='formen',
        ist='Spalte Übersetzung: "„um ... zu“ + Inf." | "„(um) ... zu“ + Inf." | "„zu“ + Inf." | ...',reader='4 Formwerte nicht gefunden: „um ... zu“ + Inf. / „(um) ... zu“ + Inf.',art='Formwerte',
        klasse='c',einordnung='Zellen mit Auslassungspunkten und Anführungszeichen (Zeichenform "..." gegen Ellipse "…", wie bei trāns S.114 am Druckbild nicht entscheidbar); Rest der Tabelle gefunden. Darstellung.',beleg='streitfaelle_rest.md R1 (Ellipse nicht entscheidbar)',sicherheit='plausibel')
    # 1701
    add(punkt=5,nachricht='1701',band=1,seite='206',stelle='L12 G1 F Relativpronomen Singular',g=G1(12,'G1 F'),feld='formen',
        ist='15 von 20 Zellen "Latein (Deutsch)": quī (der), quae (die), cuius (dessen) ...',reader='quī (der) / quae (die) nicht als zusammenhängende Zeichenfolge gefunden',art='Formwerte',
        klasse='c',einordnung='Wie L10 G1 F: Glossen in Klammern. Darstellung.',beleg='-',sicherheit='plausibel')
    add(punkt=5,nachricht='1701',band=1,seite='207',stelle='L12 G2 F Relativpronomen Plural',g=G1(12,'G2 F'),feld='formen',
        ist='18 von 26 Zellen "Latein (Deutsch)": quī (die), quae (die) ...; Geschafft!-Zeilen',reader='quī (die) / quae (die) / filius Cicerōnis nicht gefunden',art='Formwerte',
        klasse='c',einordnung='Glossen in Klammern (wie G1 F). Das Beispiel "filius Cicerōnis" siehe nächste Zeile.',beleg='-',sicherheit='plausibel')
    add(punkt=5,nachricht='1701',band=1,seite='207',stelle='L12 G2 F Geschafft! Genitiv-Beispiel und Kurzbeleg',g=G1(12,'G2 F'),feld='formen + buchbeispiele_kurz[0]',
        ist='filius Cicerōnis (3 Stellen: Tabellenzelle, Kurzbeleg, Regeltext; erstes i OHNE Längenzeichen)',reader='"filius Cicerōnis" nicht als zusammenhängende Zeichenfolge gefunden',art='Kurzbeleg',
        klasse='d',einordnung='Am Druckbild ist fīlius mit langem ī gedruckt (Wortschatz L5 S.154, Runde 1 Nr.13, sicher). Unsere Grammatikdatei schreibt filius ohne Zeichen. Wahrscheinlich Lesefehler; am Druckbild S.207 (Kasten "Arten des Attributs", Zeile Genitiv) lesen.',
        beleg='streitfaelle_runde1.md Nr.13',nachpruefung='ja',sicherheit='Vermutung (starkes Indiz)')
    add(punkt=5,nachricht='1701',band=1,seite='208',stelle='L13 G1 F v-/u-Perfekt',g=G1(13,'G1 F'),feld='buchbeispiele_kurz',ist='vocāvī | vocāvistī (Tabellenzellen: vocāv-ī, vocāv-istī)',reader='vocāvī / vocāvistī nicht als zusammenhängende Zeichenfolge gefunden',art='Kurzbeleg',
        klasse='c',einordnung='Unsere Kurzbelege sind die bindestrichfreien Formen der Tabellenzellen (vocāv-ī). Normalisierung/Kürzung durch uns.',beleg='-',sicherheit='belegt (Tabellenzelle trägt Bindestrich)')
    add(punkt=5,nachricht='1701',band=1,seite='209 (esse/posse-Tabellen auf S.210)',stelle='L13 G2 F esse/posse Perfekt',g=G1(13,'G2 F'),feld='formen',
        ist='24 Zellen: fu-ī, fu-istī ..., pot-u-ī ... und deutsche Bedeutungen (ich bin gewesen ...); Regeltext: "Teil esse und posse (S.210)"',reader='24 Formwerte nicht gefunden (fu-ī / ich bin gewesen)',art='Formwerte',
        klasse='c',einordnung='Erklärt durch Seitenüberhang: alle 24 Formwerte des Schritts stehen laut eigenem Regeltext auf S.210; die Datei nennt nur S.209 (24 von 24 offen = Zahl der Zellen beider Tabellen). Abgleich mit S.209-210 wiederholen.',beleg='band1_grammatik_L13-24_neu.json L13 G2 F regel',nachpruefung='nein (Abgleich mit S.209-210 wiederholen)')
    add(punkt=5,nachricht='1701',band=1,seite='212',stelle='L15 G1 F Reduplikationsperfekt',g=G1(15,'G1 F'),feld='buchbeispiele_kurz',ist='; '.join(x['lat'] for x in gram_get(G,1,15,'G1 F')['buchbeispiele_kurz']),reader='cucurrī / rīsī nicht als zusammenhängende Zeichenfolge gefunden',art='Kurzbeleg',
        klasse='c',einordnung='Kurzbelege sind bindestrichfreie Formen der Tabellenzellen (cucurr-ī, rīs-ī). Normalisierung.',beleg='Geschafft!-Tabelle L15 G2 F (cucurr-ī, rīs-ī)',sicherheit='belegt')
    add(punkt=5,nachricht='1701',band=1,seite='212 (Teil auf S.213)',stelle='L15 G2 F Dehnungsperfekt; Perfekt ohne Veränderung',g=G1(15,'G2 F'),feld='formen',
        ist='10 von 16 Zellen: comprehend- | comprehend- (Perfekt ohne Veränderung, laut Vermerk auf S.213), vocāv-ī, monu-ī ... (Geschafft!)',reader='comprehend- / comprehend- nicht gefunden',art='Formwerte',
        klasse='c',einordnung='Teil des Schritts steht auf S.213 (Regeltext/unsicher-Vermerk: "Überschrift des Teils auf S.213"); Datei nennt S.212. Abgleich mit S.212-213 wiederholen.',beleg='band1_grammatik_L13-24_neu.json L15 G2 F',nachpruefung='nein (Abgleich mit S.212-213 wiederholen)')
    add(punkt=5,nachricht='1701',band=1,seite='212',stelle='L15 G2 F Kurzbeleg "vidēō → vīdī"',g=G1(15,'G2 F'),feld='buchbeispiele_kurz[0]',
        ist='vidēō → vīdī   (Regeltext desselben Eintrags: videō → vīdī; Tabelle: vidē- → vīd-)',reader='vidēō → vīdī / faciō → fēcī nicht gefunden',art='Kurzbeleg',
        klasse='d',einordnung='Innerer Widerspruch in unserer Datei: Kurzbeleg schreibt vidēō (ē und ō lang), Regeltext schreibt videō. Lateinisch richtig ist videō (kurzes e). Vermutlich Mischung aus Stamm vidē- und Endung -ō. Am Druckbild S.212 lesen, ob im Kasten "videō → vīdī" steht.',
        beleg='Eigenprüfung (intern_konsistenz.py): Bsp vs. Regel desselben Eintrags',nachpruefung='ja',sicherheit='Vermutung (starkes Indiz)')
    # 1702 (B3 L64-68)
    add(punkt=6,nachricht='1702, 1709',band=3,seite='163',stelle='L64 G1 F Tabelle Perfektstamm; 3. Sg. Präsens',g=gid(3,64,'G1 F'),feld='formen',
        ist='5 Zellen "factus, -a, -um sum, ..." (Ind. Perf., Plqupf., Fut. II, Konj. Perf./Plqupf.) bzw. "factus, -a, -um eram, ..."; 3. P. Sg. Präsens "fi-t"',reader='1702: factus, -a, -um sum, ... / ... eram, ... nicht gefunden',art='Formwerte (Ellipse)',
        klasse='c',einordnung='Zellen mit Auslassungspunkten "..." (siehe L62 G S, trāns-Ellipse). Darstellung.',beleg='streitfaelle_rest.md R1',sicherheit='plausibel')
    add(punkt=6,nachricht='1709',band=3,seite='163',stelle='L64 G1 F 3. P. Sg. Präsens fīerī',g=gid(3,64,'G1 F'),feld='formen',ist='fi-t (i kurz, ohne Strich)   [Fassung 4; vorher fī-t]',reader='Datei fī-t, Reader fi-t (Macron in der Textebene fehlt; Druckbild ausstehend)',art='Längenzeichen',
        klasse='a',einordnung='Am Druckbild entschieden (Runde 6 Band 3 T1-11: fi-t mit i-Punkt, alle anderen Zellen mit Strich; deckt sich mit Anhang S.197) und am 11.12. in der Datei berichtigt. ChatGPT hat die vorherige Fassung gelesen.',beleg='streitfaelle_runde6_band3.md T1-11; streitfaelle_runde4.md c)')
    add(punkt=6,nachricht='1702',band=3,seite='163',stelle='L64 G1 S Verwendung des unpersönlichen fit',g=gid(3,64,'G1 S'),feld='buchbeispiele_kurz',ist='Fit, ut Hērāclītus cum līberīs rīdeat.',reader='nicht als zusammenhängende Zeichenfolge gefunden',art='Kurzbeleg',
        klasse='c',einordnung='Satzlehre-Schritt, Satz ohne Konflikt zu Wortschatz/Anhang (Hērāclītus nur hier). Vermutung Layout.',beleg='1612: Regeln zu fit stimmen mit Textebene überein',sicherheit='Vermutung',nachpruefung='optional')
    add(punkt=6,nachricht='1702',band=3,seite='164',stelle='L64 G2 S Korrelativa',g=gid(3,64,'G2 S'),feld='formen/buchbeispiele_kurz',
        ist='Tabelle: "tantus, -a, -um ... quantus, -a, -um" | "so groß ... wie (groß)" | ... (10 Zellen, alle mit "..."); Kurzbeleg "Tantus sum, quantus tū (es)."',reader='alle 10 Formwerte und der Beleg nicht gefunden',art='Formwerte',
        klasse='c',einordnung='Alle zehn Zellen enthalten Auslassungspunkte "..."; Zeichenform (Punkte oder Ellipse) am Druckbild nicht entscheidbar (R1). Darstellung, Vermutung.',beleg='streitfaelle_rest.md R1',sicherheit='plausibel',nachpruefung='optional')
    add(punkt=6,nachricht='1702',band=3,seite='165',stelle='L65 G2 S NcI',g=gid(3,65,'G2 S'),feld='buchbeispiele_kurz',ist='Sōcratēs sapiēns esse vidētur. | Sōcratēs sapiēns esse trāditur.',reader='beide nicht als zusammenhängende Zeichenfolge gefunden',art='Kurzbeleg',
        klasse='c',einordnung='Satzlehre-Schritt; Wörter ohne Konflikt zu Wortschatz. Vermutung Layout (Schema NcI).',beleg='-',sicherheit='Vermutung',nachpruefung='optional')
    add(punkt=6,nachricht='1702',band=3,seite='167',stelle='L66 G1 F quisquis, quidquid und quīcumque',g=gid(3,66,'G1 F'),feld='formen',
        ist='"quis-quis, quis-quis, quid-quid (Form: quis, quid verdoppelt)" | "quī-cumque, quae-cumque, quod-cumque (Relativpronomen + -cumque)"',reader='2 Formwerte nicht gefunden',art='Formwerte',
        klasse='c',einordnung='Zelle enthält unsere erläuternde Klammer ("Form: quis, quid verdoppelt") hinter der gedruckten Zeile; unser Vermerk: gedruckt ist "quis-quis, quis-quis, quid-quid". Redaktionelle Zusätze.',beleg='band3_grammatik_L60-68_A.json L66 G1 F unsicher',sicherheit='belegt')
    add(punkt=6,nachricht='1702',band=3,seite='168',stelle='L66 G2 S Konsekutiver Relativsatz',g=gid(3,66,'G2 S'),feld='formen',
        ist='10 Zellen "Sunt, quī ..." | "Es gibt Leute, die ..." usw. (alle mit "...")',reader='alle 10 Formwerte nicht gefunden',art='Formwerte',
        klasse='c',einordnung='Alle zehn Zellen enthalten Auslassungspunkte "..." (siehe L64 G2 S). Darstellung.',beleg='streitfaelle_rest.md R1',sicherheit='plausibel',nachpruefung='optional')
    add(punkt=6,nachricht='1702',band=3,seite='168',stelle='L66 G2 S Zelle "Dignus est, quī ..."',g=gid(3,66,'G2 S'),feld='formen',
        ist='Dignus est, quī ...  (D ohne Längenzeichen); Wortschatz Band 2: dīgnus, -a, -um; Band 3: indīgnus',reader='(in den 10 offenen Formwerten enthalten)',art='Längenzeichen',
        klasse='d',einordnung='Im Buch wird der Vokal vor gn lang geschrieben (dīgnus, indīgnus, īgnis, māgnus). Unsere Zelle hat Dignus ohne Zeichen; dieselbe Zelle enthält zusätzlich "...". Wahrscheinlich Dīgnus; am Druckbild S.168 lesen.',
        beleg='band2_wortschatz_v1.json dīgnus; band3_wortschatz_v1.json indīgnus',nachpruefung='ja (niedrig)',sicherheit='Vermutung')
    # 1703
    add(punkt=5,nachricht='1703',band=1,seite='215',stelle='L16 G1 S Imperfekt und Perfekt',g=G1(16,'G1 S'),feld='buchbeispiele_kurz',ist='Hominēs diū timēbant. | Hominēs diū timēbant, tum Prōmētheus eīs dōnum dedit.',reader='zweiter Satz nicht als zusammenhängende Zeichenfolge gefunden',art='Kurzbeleg',
        klasse='c',einordnung='Erster Satz gefunden, zweiter nicht (Zusatz tum ... dedit). Satzlehre-Schritt; keine Gegenform in Wortschatz. Vermutung Layout/Hervorhebung.',beleg='-',sicherheit='Vermutung',nachpruefung='optional')
    add(punkt=5,nachricht='1703',band=1,seite='216 (Schemata grafisch; Teil auf S.217)',stelle='L17 G1 S AcI: Gleichzeitigkeit',g=G1(17,'G1 S'),feld='formen/buchbeispiele_kurz',
        ist='4 Zellen (Präsens, Präsens, Vergangenheitstempus, Präteritum) und 3 Beispiele (Videō Sisyphum labōrāre. ...); unsicher-Vermerk: "Im Buch sind Satzschemata grafisch (Pfeile) dargestellt"',reader='alle 4 Formwerte und alle 3 Beispiele nicht gefunden',art='Formwerte/Beispiele',
        klasse='c',einordnung='Erklärt durch Grafik: die Schemata sind im Druck Pfeilgrafiken (eigener Vermerk), nicht als Text im Reader; dazu kommt Seitenüberhang auf S.217. Kein Wortlautverdacht.',beleg='band1_grammatik_L13-24_neu.json L17 G1 S unsicher',nachpruefung='nein')
    add(punkt=5,nachricht='1703',band=1,seite='217',stelle='L17 G2 S Dativ des Besitzers',g=G1(17,'G2 S'),feld='buchbeispiele_kurz',
        ist='Prōmētheō magnus animus est.  (unsicher-Vermerk desselben Eintrags: "Beispiel im Buch: Promētheō māgnus animus est.")',reader='nicht als zusammenhängende Zeichenfolge gefunden',art='Kurzbeleg',
        klasse='d',einordnung='Innerer Widerspruch: Beispiel schreibt magnus ohne, Vermerk māgnus mit Längenzeichen; Wortschatz und alle anderen Grammatikbeispiele schreiben māgnus (L11 S.162, L12 S.206). Auch das Makron auf Prōmētheō ist uneinheitlich (Vermerk: Promētheō). Am Druckbild S.217 den Beispielsatz buchstabengenau lesen.',
        beleg='Eigenprüfung intern_konsistenz.py; band1_wortschatz_v4.json 11.1 māgnus',nachpruefung='ja',sicherheit='Vermutung (starkes Indiz)')
    add(punkt=5,nachricht='1703',band=1,seite='218',stelle='L18 G1 F Infinitiv Perfekt',g=G1(18,'G1 F'),feld='buchbeispiele_kurz',ist='vocāvisse | vēnisse (Tabelle: vocāv- | -isse)',reader='vocāvisse / vēnisse nicht gefunden',art='Kurzbeleg',
        klasse='c',einordnung='Kurzbelege sind aus Stamm (vocāv-) und Endung (-isse) zusammengesetzt, im Druck zerlegt dargestellt. Normalisierung.',beleg='band1_grammatik_L13-24_neu.json L18 G1 F formen',sicherheit='belegt')
    add(punkt=5,nachricht='1703',band=1,seite='218 (Kasten auf S.219)',stelle='L18 G1 S Vorzeitigkeit im AcI',g=G1(18,'G1 S'),feld='formen/buchbeispiele_kurz',
        ist='Geschafft!-Tabelle (Inf. Präs. → gleichzeitig; Inf. Perf. → vorzeitig ...) und 2 Beispiele; unsicher-Vermerk: "Der Kasten Geschafft! steht auf S.219"',reader='5 Formwerte und 2 Beispiele nicht gefunden',art='Formwerte',
        klasse='c',einordnung='Erklärt durch Seitenüberhang: Kasten steht auf S.219, Datei nennt S.218; die Zellen "Inf. Präs. → gleichzeitig" sind außerdem von uns formuliert. Abgleich mit S.218-219 wiederholen.',beleg='band1_grammatik_L13-24_neu.json L18 G1 S unsicher',nachpruefung='nein (Abgleich mit S.218-219 wiederholen)')
    add(punkt=5,nachricht='1703',band=1,seite='220 (Plural auf S.221)',stelle='L19 G1 F Adjektive kons. Deklination',g=G1(19,'G1 F'),feld='formen',
        ist='150 Zellen in 7 Tabellen (Sg./Pl. je einendig, zweiendig, dreiendig + Geschafft!), Bindestriche: mortāl-is, celer-ia ...; Regeltext verweist auf S.221',reader='61 Formwerte nicht gefunden (mortāl-is / mortāl-is)',art='Formwerte',
        klasse='c',einordnung='61 offene Werte entsprechen den 60 Zellen der drei Pluraltabellen (+1): die Plural-Tabellen stehen laut Regeltext auf S.221, Datei nennt S.220. Die Singulartabellen (mit gleichen Bindestrichen) wurden gefunden, also kein Bindestrichproblem.',beleg='band1_grammatik_L13-24_neu.json L19 G1 F regel/unsicher',nachpruefung='nein (Abgleich mit S.220-221 wiederholen)')
    add(punkt=5,nachricht='1703',band=1,seite='222',stelle='L19 G2 F Numeralia, Deklination von ūnus, duo, trēs',g=G1(19,'G2 F'),feld='formen',
        ist='Tabellenzeile Gen.: ūnius | ūnius | ūnius (ohne Längenzeichen); Anhang S.243 (konsens): ūnīus; Wortschatz/Runde 1 Nr.1: ūnīus',reader='3 Formwerte nicht gefunden (ūnius / ūnius)',art='Formwerte',
        klasse='d',einordnung='Genau drei Zellen offen = die drei ūnius-Zellen. Am Druckbild ist Gen. ūnīus mit langem ī gedruckt (Band 1 S.164, Runde 1 Nr.1), im Anhang S.243 ūnīus (von ChatGPT bestätigt). Unsere Grammatiktabelle hat ūnius. Wahrscheinlich Lesefehler; am Druckbild S.222 lesen.',
        beleg='streitfaelle_runde1.md Nr.1; band1_formen_buch_konsens.json (ūnīus)',nachpruefung='ja',sicherheit='Vermutung (starkes Indiz)')
    add(punkt=5,nachricht='1703',band=1,seite='223',stelle='L20 G1 F Possessivpronomen',g=G1(20,'G1 F'),feld='formen',ist='6 Zellen "Latein (Deutsch)": meus, mea, meum (mein) | noster, nostra, nostrum (unser) ...',reader='6 Formwerte nicht gefunden',art='Formwerte',
        klasse='c',einordnung='Latein plus Klammerglosse in einer Zelle (wie L10/L12). Darstellung.',beleg='-',sicherheit='plausibel')
    add(punkt=5,nachricht='1703',band=1,seite='223 (Absätze auf S.224)',stelle='L20 G1 S Possessivpronomen mit Reflexivität',g=G1(20,'G1 S'),feld='buchbeispiele_kurz',ist='Menelāus cōpiās suās vocat. | Menelāus cōpiās eius vocat.',reader='beide nicht gefunden',art='Kurzbeleg',
        klasse='c',einordnung='Erklärt durch Seitenüberhang: laut unsicher-Vermerk stehen die Absätze 7 und 8 auf S.224 ("Seitenzahl daher auch 224"), Datei nennt S.223. Abgleich mit S.223-224 wiederholen.',beleg='band1_grammatik_L13-24_neu.json L20 G1 S unsicher',nachpruefung='nein (Abgleich mit S.223-224 wiederholen)')
    add(punkt=5,nachricht='1703',band=1,seite='224',stelle='L20 G2 F Reflexives Personalpronomen',g=G1(20,'G2 F'),feld='formen',ist='6 Zellen: sibi (sich), sē (sich) ...',reader='3 Formwerte nicht gefunden',art='Formwerte',
        klasse='c',einordnung='Latein plus Klammerglosse. Darstellung.',beleg='-',sicherheit='plausibel')
    add(punkt=5,nachricht='1703',band=1,seite='224 (Absatz auf S.225)',stelle='L20 G2 S Verwendung des reflexiven Personalpronomens',g=G1(20,'G2 S'),feld='buchbeispiele_kurz',ist='Paris eam libenter spectat.',reader='nicht gefunden',art='Kurzbeleg',
        klasse='c',einordnung='Erklärt durch Seitenüberhang: laut unsicher-Vermerk steht Absatz 4 auf S.225, Datei nennt S.224. Abgleich mit S.224-225 wiederholen.',beleg='band1_grammatik_L13-24_neu.json L20 G2 S unsicher',nachpruefung='nein (Abgleich mit S.224-225 wiederholen)')
    # 1705
    add(punkt=5,nachricht='1705',band=1,seite='228 (Teil auf S.229)',stelle='L22 G1 F Plusquamperfekt',g=G1(22,'G1 F'),feld='buchbeispiele_kurz',ist='vocāveram | ieram',reader='nicht gefunden (Prüfstelle, kein bestätigter Druckfehler)',art='Kurzbeleg',
        klasse='c',einordnung='Kurzbelege sind zusammengesetzte Formen aus segmentierter Tabelle (vocāv-era-m; Vermerk: "ēg-era-m", "mīs-era-m"). Normalisierung.',beleg='band1_grammatik_L13-24_neu.json L22 G1 F',sicherheit='belegt')
    add(punkt=5,nachricht='1705',band=1,seite='231 (Teile auf S.232 und S.233)',stelle='L23 G1 F Futur I',g=G1(23,'G1 F'),feld='formen/buchbeispiele_kurz',
        ist='45 Formwerte in 7 Tabellen (audī-, esse, posse, velle/nōlle/mālle, īre ...); unsicher-Vermerk: velle/nōlle/mālle auf S.232 oben, īre auf S.233 oben',reader='19 Formwerte (u.a. pot-erō / ich werde können) und 1 Beispiel (audiam) nicht gefunden',art='Formwerte',
        klasse='c',einordnung='Erklärt durch Seitenüberhang: ein Teil der Tabellen steht laut eigenem Vermerk auf S.232/233, Datei nennt S.231. 19 offene Werte = 12 (esse oder posse) + 6 (velle/nōlle/mālle) + 1 (īre). Abgleich mit S.231-233 wiederholen.',beleg='band1_grammatik_L13-24_neu.json L23 G1 F unsicher/regel',nachpruefung='nein (Abgleich mit S.231-233 wiederholen)')
    add(punkt=5,nachricht='1705, 1708',band=1,seite='232',stelle='L23 G2 F Futur I (a-/e-Konjugation)',g=G1(23,'G2 F'),feld='formen',ist='vocā-b-ō, vocā-bi-mus ... (Bausteine durch Bindestriche getrennt); Kurzbeleg vocābō',reader='1708: im Reader liegen Stamm, Futursignal und Endungen unterschiedlich segmentiert vor; "aus der reinen Treffermeldung folgt kein Formenfehler"',art='Segmentierung',
        klasse='c',einordnung='ChatGPT selbst: kein Formenfehler. Darstellung (Segmentierung der Textebene).',beleg='1708')
    add(punkt=5,nachricht='1705',band=1,seite='234 (Teil auf S.235)',stelle='L24 G1 S Adverbialsätze',g=G1(24,'G1 S'),feld='formen/buchbeispiele_kurz',
        ist='20 Formwerte in 2 Tabellen (Übersetzung bei dum/postquam; Sinnrichtungen), 3 Beispiele (Aenēās, dum umbrās spectat ...); Regeltext verweist auf S.235; Seitenprüfliste: 234-235',reader='15 Formwerte und 2 Beispiele nicht gefunden',art='Formwerte',
        klasse='c',einordnung='Seitenüberhang: der Schritt reicht laut Seitenliste (band1_kann_seiten_geprueft.csv: 234-235) und Regeltext auf S.235, die Datei nennt nur S.234. Abgleich mit S.234-235 wiederholen.',beleg='band1_kann_seiten_geprueft.csv B1-L24-G1',nachpruefung='nein (Abgleich mit S.234-235 wiederholen)')
    add(punkt=5,nachricht='1705',band=1,seite='236',stelle='L24 G2 F Futur II',g=G1(24,'G2 F'),feld='buchbeispiele_kurz',ist='vocāverō (Tabellenzelle: vocāv-er-ō)',reader='nicht gefunden',art='Kurzbeleg',
        klasse='c',einordnung='Kurzbeleg ist bindestrichfreie Form der segmentierten Tabellenzelle. Normalisierung.',beleg='band1_grammatik_L13-24_neu.json L24 G2 F',sicherheit='belegt')
    add(punkt=5,nachricht='1705',band=1,seite='237',stelle='L24 G2 S Geschafft!: alle Tempora',g=G1(24,'G2 S'),feld='formen',ist='24 Zellen, z. B. "vocō", "vocāvī" (ohne Trennstriche)',reader='8 Formwerte (vocō / vocāvī) nicht gefunden',art='Formwerte',
        klasse='c',einordnung='Eigener Vermerk: "In der Geschafft-Tabelle sind die Formen im Buch als voc-ō, vocā-ba-m, vocā-b-ō, vocā-re mit Trennstrichen gedruckt; hier ohne Trennstriche normalisiert." Damit ist die Abweichung durch uns bedingt.',beleg='band1_grammatik_L13-24_neu.json L24 G2 S unsicher',nachpruefung='nein')
    # 1706
    add(punkt=6,nachricht='1706',band=3,seite='159-160',stelle='L62 G F Gerundivum, Bildung',g=gid(3,62,'G F'),feld='formen',ist='Tabelle "Stamm | Gerundivum": vocāre | voca-nd-us, -a, -um; monēre | mone-nd-us ... (12 Zellen)',reader='6 von 12 Formwerten (u.a. vocāre, monēre) nicht gefunden',art='Formwerte',
        klasse='c',einordnung='Eigener Vermerk: "Die Beschriftungen im Pfeilschema wurden aus der Grafik gelesen"; die Stammspalte (Infinitive) steht im Druck als Pfeilschema. Darstellung.',beleg='band3_grammatik_L60-68_A.json L62 G F unsicher',sicherheit='plausibel')
    add(punkt=6,nachricht='1706',band=3,seite='171-173',stelle='L68 G2 S Verschränkte Relativsätze',g=gid(3,68,'G2 S'),feld='buchbeispiele_kurz',
        ist='Vōbīs dō librōs philosophōrum, quibus lēctīs melius cōgitābitis dē nātūrā hūmānā.',reader='in dieser Zeichenfolge nicht auffindbar; "Wortlaut prüfen" (2 von 3 Kurzbelegen gefunden)',art='Kurzbeleg',
        klasse='c',einordnung='Langer Satz über Seitengrenze möglich (Schritt S.171-173); kein innerer Widerspruch und keine Gegenform in Wortschatz. Ursache ungeklärt, Wortlaut nicht ausgeschlossen.',beleg='-',sicherheit='ungeklärt',nachpruefung='optional')
    # Grundbegriffe
    add(punkt=6,nachricht='1704',band=3,seite='174-175',stelle='Grundbegriffe (22 Einträge)',g='band3_grammatik_L60-68_A.json grundbegriffe_s174_175',feld='Einträge',ist='22 Grundbegriff-Einträge S.174-175',reader='"0 Dateischritte mit Textebene" (S.174-179: nichts verglichen)',art='nicht geprüft',
        klasse='e',einordnung='Die Grundbegriffe-Seiten sind keine Grammatikschritte und wurden von ChatGPT nicht verglichen; S.176-179 sind Anhang-Tabellen (siehe EA zu Punkt 4).',beleg='1704',nachpruefung='Auftrag nachschieben')
    add(punkt=5,nachricht='1710',band=1,seite='238-239',stelle='Grundbegriffe (21 Einträge)',g='band1_grammatik_L13-24_neu.json grundbegriffe_s238_239',feld='Einträge',ist='21 Grundbegriff-Einträge S.238-239',reader='nicht Teil des Auftrags (Auftrag S.180-237)',art='nicht geprüft',
        klasse='e',einordnung='Außerhalb des Auftrags 1636.',beleg='-',nachpruefung='Auftrag nachschieben')
    add(punkt=5,nachricht='1691',band=1,seite='181-183',stelle='L1 G3 Kennungswiederholung',g='G-B1-L01-G3Fa/G3S/G3Fb',feld='Kennung',ist='drei Einträge: G3 F (S.181-182), G3 S (S.182), G3 F esse (S.183)',reader='"L1 G3 steht sowohl beim Präsensabschnitt S.181-182 als auch auf S.183"',art='Kennung',
        klasse='e',einordnung='Deckt sich mit unserer Gliederung (G3Fa, G3S, G3Fb); keine Änderung.',beleg='lektionen.json')
    # ---------------- Punkt 7
    P7=[('L12','71',1,'e','Fannia','L12 H: personen "Mulier (Nachbarin)"; inhalt nennt "eine Nachbarin" ohne Namen; L12 E (S.68) nennt Annia und Fannia als Nachbarinnen.',
         'Die Frau heißt im deutschen Vorspann Fannia.',
         'Nicht widersprüchlich, nur lückenhaft. Vorschlag: personen "Mulier (Nachbarin, laut Vorspann Fannia)"; im inhalt "eine Nachbarin" durch "die Nachbarin Fannia" ersetzen. Passt zu L12 E (dort ist Fannia die zweite Nachbarin).'),
        ('L13','75',2,'e','Cicero tadelt','L13 H: inhalt "Er lobt ihre Hilfe für Rom, kann Cratinus aber mangels Beweisen noch nicht überführen".',
         'Cicero tadelt die Kinder, weil sie sich in Gefahr gebracht haben, und lobt sie danach für ihre Hilfe für Rom.',
         'Unsere Fassung ist nicht falsch, aber unvollständig. Vorschlag: Satz ändern in "Er tadelt zuerst, dass sie sich in Gefahr gebracht haben, lobt dann aber ihre Hilfe für Rom, kann Cratinus mangels Beweisen aber noch nicht überführen". Textebene nennt beide Reaktionen, deckt sich mit der ChatGPT-Fassung aus 1622.'),
        ('L14','79',3,'d','Wer erklärt wessen Sicht','L14 H: inhalt "Pomponia ... lehnt es ab, mit den Gästen zu essen, und erklärt, sie fühle sich als Gast, nicht als Hausherrin. Tullius erklärt, er habe den Sklaven das Essen anbefohlen".',
         'Terentia erklärt Pomponias Sicht, indem sie sagt, dass eine Hausherrin sich im eigenen Haus wie eine Hausherrin fühlen möchte.',
         'Widerspruch in der Sprecherrolle (Pomponia selbst oder Terentia für sie). Inhaltlich passen beide: Pomponia fühlt sich nicht als Hausherrin. Vorschlag nur, wenn das Druckbild ChatGPT bestätigt: "Pomponia lehnt es ab, mit den Gästen zu essen; Terentia erklärt ihre Sicht: Eine Hausherrin möchte sich im eigenen Haus auch wie eine Hausherrin fühlen." Bis dahin Satz offen lassen. Terentia steht bereits in personen.'),
        ('L16','95',4,'e','Fesseln und Gefäß','L16 H: inhalt "Jupiter ruft ihn zur Rede und lässt sich vom Sohn Vulcanus helfen ... Epimetheus durchschaut die List nicht, das Gefäß wird geöffnet".',
         'Jupiter befiehlt Vulkan, Prometheus zu fesseln, und Epimetheus öffnet Pandoras Gefäß.',
         'Unsere Fassung ist vage, nicht widersprüchlich. Vorschlag: "Jupiter ruft ihn zur Rede und befiehlt Vulcanus, Prometheus zu fesseln" und "Epimetheus durchschaut die List nicht und öffnet das Gefäß". Vulcanus und Epimetheus stehen schon in personen.')]
    for (lek,seite,q,kl,thema,unsere,gpt,vorschlag) in P7:
        add(punkt=7,nachricht='1694',band=1,seite=seite,stelle=f'{lek} Einzelfrage {q}: {thema}',g=f'T-B1-L{lek[1:]}-H',feld='inhalt/personen',ist=unsere,reader=gpt,art='Inhaltsfrage',
            klasse=kl,einordnung=vorschlag,beleg='lesetexte_helfer_gegen_GPT.md Abschnitt 4 Nr.'+{1:'2',2:'3',3:'1',4:'4'}[q],
            nachpruefung='ja (Inhaltslesung)' if kl=='d' else 'optional',sicherheit='Textebene gegen Helfer (Seitenbild)')
    add(punkt=8,nachricht='1695',band=2,seite='76, 80, 92, 96, 100, 110, 114, 124, 128, 132, 136, 140, 144',stelle='B2 L38-50 Einstiegsstücke',g='T-B2-L38-E ... T-B2-L50-E',feld='Lesetexte',
        ist='lesetexte.json hat für L38-50 nur T-B2-Lxx-H; die Einstiegs-Kästen sind nur im Feld aufbau erwähnt (z. B. L38: "kurzem lat. Dialog-Kasten Monsterliebe")',reader='alle 13 Seiten enthalten ein kurzes lateinisches Lesestück (Wortzahlen 61-80)',art='fehlende Datensätze',
        klasse='e',einordnung='Bestätigt, dass die Einstiegsstücke existieren; die Datensätze fehlen. Nacharbeit "am Buch auswerten" (siehe MD Abschnitt 6). ChatGPT-Wortzahlen sind Näherungswerte aus Wortsegmenten.',beleg='1695; eigene Prüfung lesetexte.json',nachpruefung='am Buch auswerten')
    return R,G,W
