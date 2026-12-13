# Feinarbeit 8, Teil B: buch_auffaelligkeiten.json/.md ergänzen (neue Gruppe E, AUF-B05 erledigt). python3 -I
import json,shutil,os
OUT='/home/claude/latein/bestand'
R12='streitfaelle_runde8_band1_2.md'; R3='streitfaelle_runde8_band3.md'
for f in ('buch_auffaelligkeiten.json','buch_auffaelligkeiten.md'):
    q=f'{OUT}/alt_v5/{f}'; assert not os.path.exists(q); shutil.copyfile(f'{OUT}/{f}',q)
data=json.load(open(OUT+'/buch_auffaelligkeiten.json',encoding='utf-8'))
def render(data,groups):
    o=[f"# Auffälligkeiten des Buchs (Adeamus! Ausgabe C, Band 1–3) – Stand {data['stand_kurz']}\n",data['lesehinweis']+'\n',data['zaehlung_text']]
    for titel,art in groups:
        L=[x for x in data['eintraege'] if x['art'] in art]
        o.append(f'\n## {titel}\n')
        for x in L:
            o.append(f"### {x['id']} – {x['titel']}\n")
            o.append('| Band | Seite | Stelle | Kennung | gedruckt / Datei | am Druck geprüft | Beleg |\n|---|---|---|---|---|---|---|')
            for t in x['stellen']:
                g={True:'ja',False:'nein',None:'nur Helferlesung'}[t['am_druck_geprueft']] if not t.get('geprueft_text') else t['geprueft_text']
                o.append(f"| {t['band']} | {t['seite'] if t['seite'] else '–'} | {t['stelle']} | {t['kennung']} | {t['gedruckt']} | {g} | {t['beleg_runde']} |")
            o.append(f"\n- unsere Führung: {x['unsere_fuehrung']}\n- Vermutung: {x['vermutung']}\n- Sicherheit am Druck: {x['sicherheit_am_druck']}\n- sprachlich üblich: {x['sprachlich_ueblich']}\n- empfehlung_fuer_app: (leer, entscheidet der Projektleiter)"+(f"\n- Notiz: {x['notiz']}" if x['notiz'] else '')+(f"\n- Status: {x['status']}" if x.get('status') else '')+'\n')
    return '\n'.join(o)
G_ALT=[('A. Vermutete Druckfehler',['vermuteter_druckfehler']),('B. Dasselbe Wort, in den Bänden verschieden gedruckt',['bandabweichung']),('C. Darstellung in unseren Dateien',['darstellung_unserer_datei']),('D. Gleiche Schreibung, verschiedene Wörter (kein Befund)',['verschiedene_woerter'])]
# Probe: alte Darstellung reproduzieren
alt=dict(data); alt['stand_kurz']='11.12.2026'
alt['zaehlung_text']=f"Zählung: {data['zaehlung']['vermutete_druckfehler']} vermutete Druckfehler, {data['zaehlung']['bandabweichungen']} Stellen mit bandabweichender Schreibung, {data['zaehlung']['darstellung_unserer_dateien']} Darstellungsfragen unserer Dateien, {data['zaehlung']['verschiedene_woerter_kein_befund']} Gruppen verschiedener Wörter (kein Befund); zusammen {data['zaehlung']['gesamt']} Einträge. Maschinenlesbar: buch_auffaelligkeiten.json.\n"
probe=render(alt,G_ALT); orig=open(OUT+'/buch_auffaelligkeiten.md',encoding='utf-8').read()
assert probe==orig, 'Rendering weicht vom bestehenden MD ab'
print('Probe-Rendering identisch mit bestehender MD')
def s(band,seite,stelle,kennung,gedruckt,geprueft,beleg,gtext=None):
    d=dict(band=band,seite=seite,stelle=stelle,kennung=kennung,gedruckt=gedruckt,am_druck_geprueft=geprueft,beleg_runde=beleg)
    if gtext: d['geprueft_text']=gtext
    return d
REF='Referenzstelle aus dem als geprüft geführten Material (Wortschatz/Anhang); in Runde 8 nicht eigens am Druck gelesen'
RG='nein (Referenzmaterial, nicht eigens gelesen)'
ART='uneinheitliche_schreibung_grammatik_gegen_wortschatz_anhang'
def e(id,titel,stellen,fuehrung,vermutung,sicher,ueblich='unbekannt',notiz=''):
    return dict(id=id,titel=titel,art=ART,stellen=stellen,unsere_fuehrung=fuehrung,vermutung=vermutung,sicherheit_am_druck=sicher,empfehlung_fuer_app='',sprachlich_ueblich=ueblich,notiz=notiz)
N=[]
N.append(e('AUF-E01','Genus Verbi: Grammatikteil ohne Strich auf ī, Anhang verbī mit Strich',
 [s(2,188,'Grammatik L27 G1 S, Punkt 2 (fett)','G-B2-L27-G1S (kann[0].text, regel)','Genus Verbi (ohne Strich)',True,R12+' Nr.8-9 (zwei Lesungen, hoch)'),
  s(2,233,'Geschafft-Kasten L45','G-B2-L45-Geschafft (kann[0].text, regel)','Genus Verbi: Aktiv, Passiv (ohne Strich)',True,R12+' Nr.32-33 (zwei Lesungen, hoch)'),
  s(1,240,'Anhang 1 Substantive, o-Dekl., Gen. Sg.','band1_formen_buch_konsens.json S.240','verbī',None,REF,RG)],
 'Datei wie Grammatikteil gedruckt (Verbi)','Fachbegriff im Grammatikteil ohne Längenzeichen; der Anhang markiert die Form (Gen. Sg. verbī). Vermutung: Fachbegriffe werden im Grammatikteil nicht mit Längenzeichen gesetzt.','sicher (Grammatikstellen); Anhang-Beleg nicht eigens gelesen','Genus verbī (Gen. Sg. von verbum, ī lang)'))
N.append(e('AUF-E02','Participium coniunctum: Grammatikteil ohne Strich auf ū, Wortschatz coniūnctum',
 [s(2,202,'Grammatik L32 G1 S, Überschrift und Fließtext','G-B2-L32-G1S (titel, regel, kann[0].text)','Participium coniunctum (ohne Strich)',True,R12+' Nr.19-21 (zwei Lesungen, hoch)'),
  s(2,203,'Grammatik L32 G2 S, Überschrift','G-B2-L32-G2S (titel)','Participium coniunctum (PC): Adverbiale (ohne Strich)',True,R12+' Nr.22 (zwei Lesungen, hoch)'),
  s(2,227,'Grammatik L43 WH S','G-B2-L43-WHS (regel)','Participium coniunctum (PC) (ohne Strich)',True,R12+' Nr.30 (zwei Lesungen, hoch)'),
  s(2,230,'Grammatik L44 Geschafft','G-B2-L44-Geschafft (regel)','Participium coniunctum (PC) (ohne Strich)',True,R12+' Nr.31 (zwei Lesungen, hoch)'),
  s(2,168,'Wortschatz L38, coniungere','W-B2-L38-28','coniungere, coniungō, coniūnxī, coniūnctum',None,'Referenzstelle (Wortschatz); der Prüfer von Runde 8 hat sie nicht nachgesehen ("ob das Buch dort so druckt, wurde nicht nachgesehen")',RG)],
 'Datei wie gedruckt (Grammatik coniunctum, Wortschatz coniūnctum)','Das PPP im Wortschatz trägt ū, der Fachbegriff in der Grammatik nicht; ob der Wortschatz-Druck selbst so lautet, ist offen (Restliste).','sicher (Grammatikstellen, 6 Zeilen); Wortschatz nicht nachgesehen','coniūnctum (ū lang, PPP von coniungere)'))
N.append(e('AUF-E03','nōn-gentēsimus (Grammatik, Punkt 5) gegen nongentēsimus (Tabelle und Anhang)',
 [s(2,197,'Grammatik L29 G2 F, Punkt 5 (Beispiel "der 900.")','G-B2-L29-G2F (regel)','nōn-gentēsimus (ō und ē mit Strich)',True,R12+' Nr.16 (zwei Lesungen, hoch; Datei war S.196)'),
  s(2,197,'Grammatik L29 G2 F, Tabelle 100–2000, darunter','G-B2-L29-G2F (formen[2])','nongentī / nongentēsimus (ohne Strich)',True,R12+' Nr.16 (Bemerkung: Tabelle darunter ohne Strich)'),
  s(2,247,'Anhang 4.2 Numeralia 1–2000, DCCCC','band2_formen_buch_konsens.json S.247','nongentēsimus',None,REF,RG)],
 'Datei wie gedruckt (Regel nōn-gentēsimus, Tabelle nongentēsimus)','Innerhalb derselben Grammatikseite zwei Schreibungen; Anhang wie die Tabelle.','sicher (Grammatikseite); Anhang nicht eigens gelesen'))
N.append(e('AUF-E04','cōnspēxit/cōnspēxisset (Grammatikteil) gegen cōnspexī (Anhang)',
 [s(1,235,'Grammatik L24 G1 S, Kasten oben: "Dīdōnem cōnspēxit."','G-B1-L24-G1S (buchbeispiele_kurz[1].lat)','cōnspēxit (ē und ō mit Strich)',True,R12+' Nr.7 (zwei Lesungen, hoch); Datei war cōnspexit und S.234, geändert in Feinarbeit 8'),
  s(2,215,'Grammatik L37 G1 S, Beispielsatz und Erklärtext Punkt 2','G-B2-L37-G1S (regel)','cōnspēxit (ē mit Strich), zweimal',True,R12+' Nr.28 (zwei Lesungen, hoch)'),
  s(2,219,'Grammatik L39 G1 S, Beispielsatz','G-B2-L39-G1S (buchbeispiele_kurz[0].lat)','cōnspēxisset (ē mit Strich)',True,R12+' Nr.29 (zwei Lesungen, hoch)'),
  s(2,266,'Anhang Stammformen Nr.98','band2_formen_buch_konsens.json, Stammformen S.266','cōnspexī (e ohne Strich)',True,'Runde 6 Band 1/2, T2-4 (sicher); siehe AUF-B01'),
  s(3,204,'Anhang Stammformen cōnspicere','band3_formen_buch_konsens.json, Stammformen S.204','cōnspexī (ebenso dēspexī, perspexī, prōspexī, respexī)',True,'Runde 6 Band 3, T1-9/17 (sicher); siehe AUF-B01'),
  s(1,166,'Wortschatz L15, Kasten','W-B1-L15-19','cōnspicere, cōnspiciō, cōnspēxī',True,'Runde 6 Band 1/2, T1-9 (sicher); siehe AUF-B01')],
 'Datei wie gedruckt (Grammatik cōnspēxit/cōnspēxisset, Anhang cōnspexī)','Grammatikteil (Band 1 und 2) und Wortschatz Band 1 drucken ē, der Anhang (Band 2 und 3) e. Verwandt mit AUF-B01.','sicher'))
N.append(e('AUF-E05','māximus, māximē (Grammatik Band 3) gegen maximus/maximē (Anhang, Wortschatz)',
 [s(3,139,'Grammatik L52 G1 F, Tabelle Superlativ und Adverbien','G-B3-L52-G1F (formen[0].zeilen[2][4] māximus; formen[1].zeilen[2][4] māximē)','māximus (ā), māximē (ā, ē)',True,R3+' Nr.3-4 (zwei Lesungen, hoch)'),
  s(3,177,'Anhang 2.4 Unregelmäßige Komparation','band3_formen_buch_konsens.json S.177','maximus (ohne ā)',None,REF,RG),
  s(2,160,'Wortschatz L31, māximē','W-B2-L31-24','maximē (ohne ā)',None,REF,RG)],
 'Datei wie Grammatikteil gedruckt (māximus, māximē)','Grammatikteil setzt ā als Lernhilfe, Anhang und Wortschatz nicht. Vermutung, nicht bewiesen.','sicher (Grammatikstellen)'))
N.append(e('AUF-E06','magnam (Grammatik Band 3, ohne ā) gegen māgnā/māgnus sonst',
 [s(3,153,'Grammatik L59 G2 F, Beispielsatz 3 "Mīlitēs Claudiō magnam praedam pollicitō libenter pāruērunt."','G-B3-L59-G2F (buchbeispiele_kurz[2].lat)','magnam (kein Zeichen)',True,R3+' Nr.8 (zwei Lesungen, hoch)'),
  s(1,162,'Wortschatz L11, Wendung māgnā vōce','W-B1-L11-06','māgnā (ā)',None,REF,RG)],
 'Datei wie gedruckt (magnam)','Im selben Grammatikteil steht māgnam sonst vier Mal mit ā; hier ohne. Vermutung: Auslassung im Druck.','sicher (Grammatikstelle)'))
N.append(e('AUF-E07','auctoris (Dativus auctoris, Grammatik Band 3, ohne ō) gegen auctōris (Wortschatz)',
 [s(3,161,'Grammatik L63 G1 S, "Dativ des Urhebers (Dativus auctoris)"','G-B3-L63-G1S (regel)','auctoris (kein Zeichen)',True,R3+' Nr.9 (zwei Lesungen, hoch)'),
  s(1,157,'Wortschatz L7, auctor, auctōris m','W-B1-L07-18','auctōris (ō)',None,REF,RG)],
 'Datei wie gedruckt (auctoris)','Fachbegriff im Grammatikteil ohne Zeichen; der Wortschatz markiert den Gen. Sg.','sicher (Grammatikstelle)','auctōris (ō lang)'))
N.append(e('AUF-E08','sic (Lerntipp Grammatik Band 3, ohne Zeichen) gegen sīc (Wortschatz)',
 [s(3,168,'Grammatik L66 G2 S, Lerntipp rechts "adeo, ita, sic, talis, tam, tantus"','G-B3-L66-G2S (regel)','adeo, ita, sic, … (alle ohne Zeichen)',True,R3+' Nr.12 und Zusatzbefund (zwei Lesungen, hoch); adeō in der Datei in Feinarbeit 8 zu adeo geändert'),
  s(1,169,'Wortschatz L17, sīc','W-B1-L17-14','sīc',None,REF,RG)],
 'Datei wie gedruckt (sic, adeo)','Lerntipp-Kasten setzt keine Längenzeichen; der Wortschatz markiert sīc.','sicher (Grammatikstelle)','sīc (ī lang)'))
N.append(e('AUF-E09','inīquē (Grammatik Band 3) gegen inīque (Wortschatz)',
 [s(3,138,'Grammatik L51 G2 F, Beispielsatz im Kasten "Rōmānī inīquē et crūdēliter ēgērunt."','G-B3-L51-G2Fa (buchbeispiele_kurz[0].lat)','inīquē (ī, ē)',True,R3+' Nr.1 (zwei Lesungen, hoch)'),
  s(3,112,'Wortschatz L51, Wendung inīque ferre','W-B3-L51-03','inīque ferre (e ohne Strich)',None,REF+'; der Prüfer nennt den Wortschatz-Eintrag den Ausreißer',RG)],
 'beide wie Datei; Wortschatz-Eintrag am Druck zu prüfen (Restliste)','Adverbien auf -ē tragen sonst den Strich; der Wortschatz weicht ab.','sicher (Grammatikstelle); Wortschatz offen','inīquē (Adverb auf -ē)'))
N.append(e('AUF-E10','dēspēxeritis (Grammatik Band 3, ē) gegen dēspexī (Wortschatz, e)',
 [s(3,150,'Grammatik L57 G1 S, Geschafft-Tabelle, Prohibitiv-Zeile','G-B3-L57-G1S (formen[0].zeilen[8][1])','dēspēxeritis (ē, ē)',True,R3+' Nr.6 (zwei Lesungen, hoch; Datei S.149)'),
  s(2,180,'Wortschatz L47, dēspicere','W-B2-L47-21','dēspicere, dēspiciō, dēspexī, dēspectum (e ohne Strich)',None,REF,RG)],
 'Datei wie gedruckt (dēspēxeritis)','Gleiches Muster wie AUF-B01/E04: Grammatikteil mit ē, Wortschatz und Anhang mit e.','sicher (Grammatikstelle)'))
b05=[x for x in data['eintraege'] if x['id']=='AUF-B05'][0]
b05['titel']='īre: Perfekt 2. P. īstī/īstis – Grammatikteil S.226 und Anhang S.249 drucken gleich (erledigt)'
b05['stellen'][0].update(gedruckt='īstī / īstis (Strich über erstem ī, zweites i mit Punkt)',am_druck_geprueft=True,beleg_runde=R12+' Nr.6 und Zusatzfund a (zwei Lesungen, hoch); die frühere Lesung "istī / istis" (Runde 5 Nr.6) ist damit berichtigt')
b05['unsere_fuehrung']='beide wie gedruckt (īstī / īstis); Datei an S.226 in Feinarbeit 8 berichtigt, Vermerk (unsicher) an L21 G2 F angepasst'
b05['vermutung']='Früher als Abweichung geführt; mit Runde 8 erledigt: Grammatikteil und Anhang drucken gleich.'
b05['status']='erledigt (12.12.2026, Runde 8)'
data['eintraege']+=N
n_alt=data['zaehlung']['gesamt']
data['zaehlung']['uneinheitliche_schreibung_grammatik_gegen_wortschatz_anhang']=len(N)
data['zaehlung']['gesamt']=len(data['eintraege'])
data['zaehlung']['davon_erledigt']=1
data['stand']='12.12.2026 (Feinarbeit 8)'
data['quellen']=data['quellen']+['bestand/streitfaelle_runde8_band1_2.md','bestand/streitfaelle_runde8_band3.md']
data['lesehinweis']+=' Neu in Fassung 12.12.2026: Gruppe E „uneinheitliche Schreibung innerhalb des Buchs: Grammatikteil gegen Wortschatz/Anhang“ (am Druckbild in Runde 8 gelesen: die Grammatikstelle; die Vergleichsstelle in Wortschatz/Anhang stammt aus dem als geprüft geführten Material und ist mit „nein (Referenzmaterial, nicht eigens gelesen)“ gekennzeichnet). Das Feld status gibt es nur an erledigten Einträgen (AUF-B05).'
json.dump(data,open(OUT+'/buch_auffaelligkeiten.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
z=data['zaehlung']
data['stand_kurz']='12.12.2026'
data['zaehlung_text']=f"Zählung: {z['vermutete_druckfehler']} vermutete Druckfehler, {z['bandabweichungen']} Stellen mit bandabweichender Schreibung (davon 1 erledigt: AUF-B05), {z['darstellung_unserer_dateien']} Darstellungsfragen unserer Dateien, {z['verschiedene_woerter_kein_befund']} Gruppen verschiedener Wörter (kein Befund), {len(N)} Fälle uneinheitlicher Schreibung innerhalb des Buchs (Grammatikteil gegen Wortschatz/Anhang, Gruppe E); zusammen {z['gesamt']} Einträge. Maschinenlesbar: buch_auffaelligkeiten.json.\n"
G=G_ALT+[('E. Uneinheitliche Schreibung innerhalb des Buchs: Grammatikteil gegen Wortschatz/Anhang',[ART])]
open(OUT+'/buch_auffaelligkeiten.md','w',encoding='utf-8').write(render(data,G))
print(z)
