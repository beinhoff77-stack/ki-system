# Hängt neue Zeilen an bestand/streitfaelle_runde6_offen.md an (B4, B5); Sicherung als .vor_feinarbeit5
import json,shutil,os,re
B='/home/claude/latein'
p=B+'/bestand/streitfaelle_runde6_offen.md'
if not os.path.exists(p+'.vor_feinarbeit5'): shutil.copy2(p,p+'.vor_feinarbeit5')
W={w['id']:w for w in json.load(open(B+'/bestand/alt_v2/woerter.json'))}
t=open(p+'.vor_feinarbeit5',encoding='utf-8').read().rstrip('\n')
rows=[]
gruppen={'W-B3-L52-18':'W-B3-L52-18','W-B3-L52-19':'W-B3-L52-18','W-B3-L54-13':'W-B3-L54-13','W-B3-L57-26':'W-B3-L57-26','W-B3-L58-15':'W-B3-L58-15','W-B3-L58-16':'W-B3-L58-15','W-B3-L58-27':'W-B3-L58-27','W-B3-L58-28':'W-B3-L58-27','W-B3-L66-21':'W-B3-L66-21','W-B3-L66-22':'W-B3-L66-21'}
for i,(wid,kopf) in enumerate(gruppen.items(),1):
    w=W[wid]; blk=w.get('buch_deutsch_block')
    ist=f"buch_latein „{w['buch_latein']}“; buch_deutsch leer"+(f"; deutscher Block steht hier in buch_deutsch_block: „{blk}“" if blk else f"; kein eigener deutscher Text (Block der Gruppe steht bei {kopf})")
    quelle='in band3_wortschatz_v1.json, den A-Lesungen und den B-Lesungen steht die deutsche Zeile NICHT leer; sie ist nur nicht eindeutig einer Wendung zugeordnet ('+w['bemerkung_bestand'][0].split(',')[0].replace('Wendungen: ','')+' Zeilen)'
    rows.append(f"| {i} | 3 | S.{w['seite']} (L{w['lektion']}) | {w['lektion']}.{w['pos_im_buch']} = {wid} (Wortschatz) | {ist} | {quelle} | Bedeutung/Zuordnung | am Buch prüfen: Bedeutung vorhanden? Welche deutsche Zeile gehört zu welcher lateinischen Wendung? | nein |")
rows[9]=rows[9].replace('Bedeutung/Zuordnung','Grammatikhinweis statt Wendung')
rows[9]=rows[9].replace('am Buch prüfen: Bedeutung vorhanden? Welche deutsche Zeile gehört zu welcher lateinischen Wendung?','am Buch prüfen: Ist „(im Relativsatz im Konj.)“ ein Zusatz zu quippe quī, quae, quod (so liest die B-Lesung: eine Zeile) oder eine eigene Zeile ohne Bedeutung?')
add=[]
add.append('\n## Tabelle 4 (neu, Feinarbeit 5, 10.12.2026): Wendungen mit leerem buch_deutsch in woerter.json\n')
add.append('Fakt: Der Auftrag nannte drei solche Wendungen; in woerter.json (Fassung 2) sind es zehn, alle in Band 3 (vgl. BERICHT.md Fassung 2, leere Pflichtfelder). In keiner Quelldatei (band3_wortschatz_v1.json, A- und B-Lesungen) ist die deutsche Zeile leer; unklar ist nur die Zuordnung der deutschen Zeilen zu den lateinischen Wendungen. In 5 Einträgen steht der deutsche Block in buch_deutsch_block, in 5 nichts. Nichts wurde ergänzt oder zugeordnet.\n')
add.append('| Nr | Band | Seite | Stelle (Lektion.Position) | in unserer Datei (Ist-Wert) | in den Quelldateien | Art | was am Buch zu prüfen ist | früher entschieden |\n|---|---|---|---|---|---|---|---|---|')
add+=rows
add.append('\n## Tabelle 5 (neu, Feinarbeit 5): Auffälligkeit aus lemmata.json, die in Tabelle 1–3 noch fehlte\n')
add.append('Verfahren: alle 8 Punkte unter „auffaelligkeiten“ in lemmata.json wurden gegen dieses Dokument geprüft (Suche nach den wort_ids); 7 stehen bereits (intellegere, tangere, neglegere, sinere ×2, parere ×2 in Tabelle 2), 1 fehlte:\n')
add.append('| Nr | Wort | Fundstellen | Befund (lemmata.json, art bedeutung_geaendert) | Einschätzung | früher entschieden |\n|---|---|---|---|---|---|')
add.append(f"| 1 | redīre (Bedeutung) | W-B1-L21-09: „{W['W-B1-L21-09']['buch_deutsch']}“; W-B2-L35-07: „{W['W-B2-L35-07']['buch_deutsch']}“ | Im zweiten Auftreten (B2 S.{W['W-B2-L35-07']['seite']}) fehlt „zurückkehren“ gegenüber dem ersten (B1) | am Buch prüfen: Steht die Bedeutung „zurückkehren“ in Band 2 nicht, oder ist die Zeile verkürzt gelesen? (W-B2-L35-07 Quelle band2_wortschatz_v1.json) | nein |")
open(p,'w',encoding='utf-8').write(t+'\n'+'\n'.join(add)+'\n')
print(len(add))
