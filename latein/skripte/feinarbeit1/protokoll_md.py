import json,os,glob,hashlib
B='/home/claude/latein'
J=lambda p:json.load(open(p,encoding='utf-8'))
LOG=J('/home/claude/skripte/feinarbeit1/protokoll_log.json')
D=J('/home/claude/skripte/feinarbeit1/diff_v1_v2.json')
def cut(x,n=230):
    s=str(x).replace('\n',' ').replace('|','/')
    return s if len(s)<=n else s[:n]+f' … [{len(s)} Zeichen]'
o=[]; P=o.append
P('# Protokoll Feinarbeit 1 (11.12.2026)\n')
P('Grundsatz: nur ändern, was belegt ist; Kopien vor jeder Änderung (Quelldateien: Endung `.vor_feinarbeit` neben der Datei; Bestand: `latein/bestand/alt_v1/`). Skripte: `/home/claude/skripte/feinarbeit1/` (lib.py, a_korrekturen.py, c_regeltext_l13.py, b_abweichungen.py, b_formen_tokens.py, b_runde6_md.py, diff_v1_v2.py, protokoll_md.py) und `/home/claude/skripte/bestand_v2/` (bauen.py, uebersicht.py, bericht.py). Alle Pfade relativ zu /home/claude/latein, wenn nicht anders angegeben.\n')
P('## 0. Gesicherte Kopien\n')
P('- Quelldateien (`*.vor_feinarbeit`): '+', '.join(sorted(os.path.relpath(f,B)[:-len('.vor_feinarbeit')] for f in glob.glob(B+'/band*/*/*.vor_feinarbeit'))))
P('- Bestand Fassung 1: `bestand/alt_v1/` (woerter, lernziele, uebungen, lektionen, einfuehrungen, BERICHT.md, korrekturen_offen.md, zwischen_bauen.json, zwischen_chk.json). Nicht verschoben, nicht geändert: `bestand/stichwort_gruppen.json`, `bestand/uebung_ziel_zuordnung.json`, `bestand/uebung_ziel_zuordnung_bericht.md` (md5 vor und nach dem Bau identisch, Prüfung mit md5sum -c: OK).\n')
P('## A. Korrekturliste (bestand/korrekturen_offen.md, Quelle band1/pruefung/streitfaelle_runde5.md)\n')
P('Je Zeile der Liste: Ist-Zustand vor der Änderung, Maßnahme, Stand. Die Tabelle korrekturen_offen.md trägt jetzt eine Spalte „Stand 11.12.2026“.\n')
P('| Liste | Ist-Zustand vorher | Maßnahme | Stand |\n|---|---|---|---|')
rows=[
('Band 1 L1 G3 F S.182','sede-t, sede-nt ohne Zeichen; Eintrag hat seite „181-182“ (Datei band1_grammatik_L01-12_neu.json)','keine; Seitenangabe nicht geändert, weil die Spalte „Folge“ nur „prüfen“ verlangt und der Eintrag zwei Seiten umfasst (Randhinweise vermutlich S.181)','nur bestätigt'),
('Band 1 L4 S.188/189','colĕre, cupĕre, cupĕ-re, -ĕ- bereits mit Breve in formen und regel (L4 G1 F, G2 F); Vermerke „klein gedruckt“','keine (Spalte „Folge“ bereits erfüllt)','nur bestätigt'),
('Band 1 L8 G+ F S.199','Tabelle formen: Dat. Sg. corpor-ī bereits mit Strich (nur unsicher-Vermerk sprach noch von corpor-i)','Vermerk (unsicher) ergänzt, Tabelle unverändert','nur bestätigt (+ Vermerk)'),
('Band 1 L10 G1 F S.201','mihī, nōbīs, vōbīs mit Strich; tibi ohne','keine','nur bestätigt'),
('Band 1 L10 G2 F S.201','Nom. Pl. m „eī (ii)“, Dat./Abl. Pl. „eīs (iīs)“','„eī (ii)“ → „eī (iī)“; Vermerk ergänzt','eingearbeitet'),
('Band 1 L14 S.211','Einträge G1 F, G2 S, G2 F vorhanden','keine','nur bestätigt'),
('Band 1 L21 S.226 īre','G1 F: i-t, ī-s, ī-mus, Imperfekt, Imperativ wie Runde 5; G2 F: Perfekt 2. P. „īstī“ / „īstis“, Inf. Perf. īsse','G2 F: „īstī/īstis“ → „istī/istis“; Vermerk im Eintrag; Anhang S.249 (band1/formen/band1_formen_buch_konsens.json, Tabelle 9.2.3 īre) unverändert (īstī/īstis), dort neues Feld hinweis mit dem Vermerk','eingearbeitet'),
('Band 2 L46 G1 F S.234','istīus, Dat. istī in der Tabelle; unsicher-Vermerk gesetzt','Vermerk gelöscht (Feld leer), Tabelle unverändert','eingearbeitet'),
('Band 2 L36 G2 F S.214','„vocātus, -a, -um essēs“ in der Tabelle','keine','nur bestätigt'),
('Band 2 L29 G2 F S.197','Regel enthält „cum duōbus mīlibus mīlitibus“, Überschrift „11–19“, Text „11 bis 17“ wie gedruckt (Regel schreibt außerdem „mille“ ohne Längenzeichen, Runde 5 zitiert „mīlle“ – nicht geändert, nicht in der Liste)','Vermerk „so gedruckt, vermutlicher Druckfehler“ im Feld unsicher; Regeltext unverändert','eingearbeitet (nur Vermerk)'),
('Band 2 L37 G1 S S.215','buchbeispiele_kurz[0] und [1] enthielten „förmam“ (Trema); Vermerk sprach von „vermutlich fōrmam“','„förmam“ → „fōrmam“ (2 Stellen), Vermerk ergänzt. ACHTUNG: Spalte „Folge“ der Liste sagt „Datei stimmt“, das stimmte nicht; geändert wegen des Belegs Runde 5 Nr.10 (Makron, nicht zwei Punkte, sicher)','eingearbeitet'),
('Band 2 L45 S.233','Eintrag „G2 S (Zeitenfolge)“ vorhanden','keine','nur bestätigt'),
('Band 2 L50 S.240','Kennungen WH1 F, WH2 F, WH2 S vorhanden; Regel Punkt 4 stand als „Die meisten“ (berichtigt), Vermerk behauptete „in der Regel übernommen“','Regel „4. Die meisten“ → „4. Di meisten“ (wie gedruckt); Vermerk: „so gedruckt, vermutlicher Druckfehler“','eingearbeitet'),
('Band 2 L48 S.137 / L50 S.145','band2/aufgaben/band2_einstieg_wg.json, L48: wortschatz_grammatik = W, „WH2 (so gedruckt/schwer lesbar)“ (Konjunktiv im Nebensatz), „WH3 (so gedruckt/schwer lesbar)“ (Konsonantische Konjugation); Bestand: E-B2-L48-W, -WH2, -WH3. L50: W, WH1, WH2 (schon richtig).','L48: die zweite Kennung WH2 → WH1, die dritte WH3 → WH2 (Inhalte bleiben bei ihren Abschnitten: Konjunktiv-Wiederholung = WH1, Konsonantische Konjugation = WH2); Klartext „(am Buch bestätigt, Runde 5; vorher … gelesen)“ in den Kennungen; Feld unklar ergänzt. Im Bestand folgt daraus: E-B2-L48-WH3 entfällt, E-B2-L48-WH1 neu, die ID E-B2-L48-WH2 bezeichnet jetzt den Abschnitt „Konsonantische Konjugation“ (vorher „Konjunktiv im Nebensatz“). L50: nichts umzubenennen (Kennungen waren schon WH1/WH2), nur unklar-Vermerk','L48 eingearbeitet, L50 nur bestätigt'),
('Band 2 Anhang S.251','Gruppenüberschrift „– nē“ in band2/formen/band2_formentabellen_buch_A.json und band2_formen_buch_konsens.json (B-Datei hatte „ne“)','Titel „– nē“ → „– ne“ in beiden Dateien; hinweis ergänzt (vermutlicher Druckfehler; „nē … quidem“ trägt Strich). B-Datei unverändert','eingearbeitet'),
('Band 2 L27 G1 F S.188','mone-or, mone-ntur ohne; monē-ris, monē-tur, monē-mur, monē-minī mit Strich','keine','nur bestätigt'),
]
for r in rows: P('| '+' | '.join(x.replace('|','/') for x in r)+' |')
P('\n### A-Änderungen im Einzelnen (Datei | Stelle | Feld | alt | neu | Beleg)\n')
P('| Nr | Aufgabe | Datei | Stelle | Feld | alt | neu | Beleg |\n|---|---|---|---|---|---|---|---|')
for i,x in enumerate(LOG,1):
    if x['alt'].startswith('nur bestätigt'): continue
    P(f"| {i} | {x['aufgabe']} | {x['datei']} | {cut(x['stelle'],90)} | {x['feld']} | {cut(x['alt'],260)} | {cut(x['neu'],260)} | {cut(x['beleg'],200)} |")
P('\nBestätigungen ohne Änderung (aus dem Skriptprotokoll):\n')
for x in LOG:
    if x['alt'].startswith('nur bestätigt'): P(f"- {x['datei']} | {x['stelle']}: {x['alt'].replace('nur bestätigt: ','')}")
P('\n## B1. Voraussetzungen Band 2 L36–50 (ergebnisse/gpt/1604.txt)\n')
P('Zeilen in 1604: 39 (Tabelle Lektion | Schritt | Voraussetzungen). Datei: band2/grammatik/band2_grammatik_GPT.json, Feld voraussetzungen (Text, wie bei L26–35). Vorher: alle 39 Einträge L36–50 hatten voraussetzungen = „“. Eingetragen: 39 von 39. Es fehlt keine Zeile, kein Schlüssel (Lektion, Schritt) passte nicht, keiner wurde überschrieben. Außer voraussetzungen wurde nichts geändert (39 Feldänderungen, Gegenprobe per Vergleich mit .vor_feinarbeit). Eingetragen wurden: '+', '.join(f"{l} {s}" for l,s,_ in J('/home/claude/skripte/feinarbeit1/b1_zeilen.json'))+'.')
P('Hinweis (Vermutung, nicht geprüft): ChatGPT schreibt selbst, die Voraussetzungen seien „didaktisch abgeleitet“ und nicht am Buch geprüft; 46 G1 F nennt „Deklination von ille“ als Voraussetzung für iste (plausibel, aber Ableitung).\n')
P('## B2. Übrige Befunde 1606–1614\n')
P('Nicht eingearbeitet, sondern in `bestand/streitfaelle_runde6_offen.md` (Tabelle 1: 26 Zeilen Befunde und Übereinstimmungen, Tabelle 2: 24 Zeilen Skriptsuche „gleiche Wörter, abweichende Längenzeichen“, Tabelle 3: 3 Zeilen Formen-Tabellen; zusammen 53). 1605 (Lektüre-Analyse Band 1 L6) ist kein Streitfall und steht nicht in der Tabelle. Die Spalte „früher entschieden“ nennt Runde und Ergebnis (Runden 1–5). Wichtig: Band 1 wurde in Runde 1, 2 und 5 an der „Allgemeinen Ausgabe“ (DEMO) gelesen, nicht an Ausgabe C.\n')
P('## C. Regeltext Band 1 Lektion 13 (und Suche in allen sechs Grammatikdateien)\n')
P('Skriptergebnis (alle Strings aller Einträge der sechs Dateien, Suche nach ae/oe/ue/ss/sz in Wörtern, danach von Hand gesichtet, Latein ausgeschieden): Umschrift-Fälle nur in band1/grammatik/band1_grammatik_L13-24_neu.json, Lektion 13: G1 F (regel, formen[2].titel), G1 S (regel, voraussetzungen[1] „Ue5b“, buchbeispiele_kurz[0].de und [1].de, kann[0].text), G2 F (regel, Vermerk). Keine in den anderen fünf Dateien. Falschtreffer: „fuer“ in L24 G2 F (= lateinisch fuer-ō/-int, durch das Makron zerlegt), lateinische Wörter (quae, haec, esse, poena …) und die technischen kann-art-Schlüssel „uebersetzen“ (in 166 Kann-Einträgen; Schlüsselwert, nicht deutscher Text, nicht geändert). Nach der Änderung: 0 Restfälle (Prüfskript).')
P('Längenzeichen: In den neu gefassten Regeltexten stehen Latein-Formen nur mit Zeichen, wenn dieselbe Form im selben Eintrag (formen/buchbeispiele_kurz) oder im Wortschatz/Anhang belegt ist: vocāre, vocāv-, vocā-, audī-, audīv-, monē-, monu-, -ī/-istī/-it/-imus/-istis/-ērunt, vocāvimus, audīvimus, monuimus, vocāvērunt, audīvērunt, monuērunt (formen L13 G1 F); fu-, potu- (formen G2 F); coluī, colō, cupiō, cupīvī (bsp bzw. W-B1-L13-15/-18); āfuī, affuī, prōdesse, prōsum, prōfuī (W-B1-L13-21..23, Stammformen S.253); cupīv-ī/colu-ī/cupīv-/colu- sind die belegten Formen cupīvī/coluī mit Bindestrich. Ohne Zeichen blieben (so im Buchbeispiel/Wortschatz): colere, cupere, esse, posse, abesse, adesse, absum, adsum. Es blieb keine Form übrig, für die „Längenzeichen im Regeltext nicht am Buch belegt“ zu vermerken wäre; deshalb wurde dieser Vermerk nirgends gesetzt.')
P('Neufassung: Regeltexte von L13 G1 F, G1 S, G2 F (3 Stück) in eigenen Worten; Inhalt, Randhinweise, Lerntipps und Verweise (T9.3, L5 G2 F, L13 Ü5b) erhalten; keine neuen Behauptungen; alter Text im neuen Feld regel_alt (auch im Bestand, lernziele.json). Alter und neuer Wortlaut stehen vollständig in der folgenden Tabelle.\n')
P('| Datei | Stelle | Feld | alt | neu | Beleg |\n|---|---|---|---|---|---|')
for x in LOG:
    if x['aufgabe']=='C': P(f"| {x['datei']} | {x['stelle']} | {x['feld']} | {cut(x['alt'],4000)} | {cut(x['neu'],4000)} | {cut(x['beleg'],300)} |")
P('\n## D. Neubau Bestand Fassung 2\n')
P('Skripte: /home/claude/skripte/bestand_v2/ (Kopie von bestand_v1). Änderungen gegenüber v1: (1) WORK-Pfad auf bestand_v2; (2) bauen.py schreibt stichwort_gruppen.json NICHT mehr in den Bestand, sondern nach skripte/bestand_v2/stichwort_gruppen_neu_gerechnet.json (die Datei im Bestand gehört einem anderen Helfer); uebersicht.py und bericht.py lesen diese Kopie; (3) lernziele.json: neues Feld voraussetzungen_zweitfassung an Band-2-Schritten mit ChatGPT-Partner (Text aus band2_grammatik_GPT.json, nur wenn nicht leer: 64 von 64; davon 39 neu aus 1604, 25 waren schon in der Datei und in Fassung 1 nicht übernommen; das Feld voraussetzungen bleibt unverändert); (4) lernziele.json: neues Feld regel_alt (3 Schritte); (5) bericht.py: Kopf „Fassung 2“, Abschnitt 1a „Änderungen gegenüber Fassung 1“, zwei veraltete Sätze (Voraussetzungen nicht übernommen; L48 WH3) angepasst. Umbenennung der E-Kennungen und Bemerkungsfelder (unsicher, unklar_lektion) laufen ohne Skriptänderung aus den Quelldateien durch.\n')
P('Reihenfolge: bauen.py → uebersicht.py → diff_v1_v2.py → bericht.py. Vor dem Bau wurde als Gegenprobe bestand_v1 in ein Temp-Verzeichnis gebaut; das Ergebnis war byte-gleich zu den vorhandenen Dateien Fassung 1 (woerter, lernziele, uebungen, lektionen, einfuehrungen, stichwort_gruppen, BERICHT.md): der Bau ist deterministisch, alle Unterschiede stammen aus den Quelländerungen.\n')
P('### (a) Summen (uebersicht.py: alle 48 Prüfpunkte OK)\n')
P('| Größe | Fassung 1 | Fassung 2 |\n|---|---|---|\n| Wörter | 1753 | 1753 |\n| Grammatikschritte | 205 | 205 |\n| Kann-Aussagen | 496 | 496 |\n| Wortschatz-Ziele | 67 | 67 |\n| Einträge lernziele.json | 768 | 768 |\n| Übungen | 886 | 886 |\n| Einführungen | 201 | 201 |\n| Einstiege | 68 | 68 |\n| Stichwort-Gruppen (neu gerechnet) | 132 | 132 |\n\nKeine Abweichung.\n')
P(f"### (b) Kennungen vorher/nachher\n\nVerglichen wurden alle IDs aus woerter, lernziele (G-, Z-), uebungen (U-), einfuehrungen (E-, S-). Verschwunden: {', '.join(D['kennungen_verschwunden']) or 'keine'}. Neu: {', '.join(D['kennungen_neu']) or 'keine'}. Das entspricht der Erwartung (nur die umbenannten E-Kennungen; E-B2-L48-WH2 bleibt als ID bestehen, trägt aber den Inhalt des früheren WH3).\n")
c=J('/home/claude/skripte/feinarbeit1/check_c.json')
P(f"### (c) uebung_ziel_zuordnung.json\n\n{c['zuordnungen']} Zuordnungen; fehlende Übungs-IDs: {c['fehlende_uebungen'] or 'keine'}; fehlende Ziel-IDs: {c['fehlende_ziele'] or 'keine'}. Alle benutzten U- und Z-Kennungen existieren weiter.\n")
P('### (d) Feld-für-Feld-Diff Fassung 1 → Fassung 2\n')
P('| Datei | geänderte Felder | neue Felder | entfallene Felder | neue Einträge | entfallene Einträge |\n|---|---|---|---|---|---|')
for fn,v in D['je_datei'].items(): P(f"| {fn} | {v['geaenderte_felder']} | {v['neue_felder']} | {v['entfallene_felder']} | {v['neue_eintraege']} | {v['entfallene_eintraege']} |")
P('\nAbgleich mit dem Protokoll: lernziele.json 24 geänderte Felder = A (L8 G+ F Vermerk 1, L10 G2 F 2, L21 G2 F 3, L29 G2 F 1, L37 G1 S 3, L46 G1 F 1, L50 WH1 F 2 = 13) + C (L13 G1 F 2, G1 S 7 inkl. Kann-Eintrag Z-B1-L13-G1S-1 mit 2 Feldern und voraussetzungen_freitext, G2 F 2 = 11); 67 neue Felder = 64 voraussetzungen_zweitfassung + 3 regel_alt. einfuehrungen.json 7 geänderte Felder = E-B2-L48-WH2 (5: eingefuehrt, erkenntnis, kennung_roh, methode, teilaufgaben, Inhalt des früheren WH3) + 2 unklar_lektion (S-B2-L48, S-B2-L50), dazu 1 neuer Eintrag (E-B2-L48-WH1, früherer WH2-Inhalt) und 1 entfallener (E-B2-L48-WH3). lektionen.json 4 Felder = einfuehrung_ids und einfuehrung_kennungen von L48 Band 2 (je 2). woerter.json und uebungen.json: 0 Änderungen. Unerwartete Änderungen: keine.\n')
P('Vollständige Liste der geänderten Felder (Eintrag | Pfad | alt → neu):\n')
for fn,v in D['details'].items():
    P(f'**{fn}**\n')
    if v['neue_eintraege']: P('- neue Einträge: '+', '.join(v['neue_eintraege']))
    if v['entfallene_eintraege']: P('- entfallene Einträge: '+', '.join(v['entfallene_eintraege']))
    for k,t,p,x,y in v['felder']:
        if t=='neu' and p.endswith('voraussetzungen_zweitfassung'): continue
        P(f"- {k} | {p} | {t}: {cut(x,160)} → {cut(y,160)}")
    n=sum(1 for k,t,p,x,y in v['felder'] if t=='neu' and p.endswith('voraussetzungen_zweitfassung'))
    if n: P(f"- ({n} Felder voraussetzungen_zweitfassung neu an Band-2-Schritten, Einträge G-B2-L26-… bis G-B2-L50-…; Inhalt = band2_grammatik_GPT.json)")
    P('')
P('## E. Offene Punkte und Auffälligkeiten (Fakten getrennt von Vermutungen)\n')
P('Fakten:\n- Die Spalte „Folge“ in korrekturen_offen.md war an einer Stelle falsch (L37 G1 S „Datei stimmt“, Ist aber „förmam“); Beleg Runde 5 Nr.10, deshalb geändert.\n- Mehrere Entscheidungen früherer Runden stehen noch nicht in den A-Dateien der Stammformen (visere/vīsere B2 S.266, ignōscere B3 S.200, praecēpi, odī): siehe Tabelle 1 und 2 in streitfaelle_runde6_offen.md. Es wurde bewusst nichts geändert, weil die Aufgabe das ausschließt.\n- band1/formen/band1_formen_buch_konsens.json hat für Perfekt 2. Sg. īre weiter die Felder a „istī“ / b „īstī“ (status strittig); der Wert „īstī“ blieb.\n- fuer_gpt/ enthält Kopien der Grammatikdateien (Stand vor der Feinarbeit); nicht angefasst.\n- Datum: im Vermerk steht „11.12.“ wie in der Anweisung; der Systemtag war 10.12. UTC.\n\nVermutungen:\n- Die Spalte „früher entschieden“ für Band 1 gilt für die Allgemeine Ausgabe; ob Ausgabe C gleich druckt, ist nicht belegt.\n- „ich wurde gerufen“ (Perfekt Passiv, starkes Verb) in B2 S.253 und B3 S.189 ist vermutlich Druckfehler (Präteritum statt „ich bin gerufen worden“), aber nicht gesichert (ChatGPT ebenfalls unsicher).\n')
open(B+'/bestand/feinarbeit1_protokoll.md','w',encoding='utf-8').write('\n'.join(o)+'\n')
print(len(o))
