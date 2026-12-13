import json,re,os,sys,statistics as st
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from gpt_lesen import lies
G='/home/claude/ergebnisse/gpt/'
B='/home/claude/latein/bestand/'
files=['1605','1617','1618','1619','1621','1622','1623','1625','1626','1627','1629','1630','1631','1632']
sam={'quelle':'ChatGPT (drittes Modell), las die Textebene des Readers (Cornelsen-E-Book Band 1), Wortzahlen und Satzzahlen geschätzt. Objekte unverändert aus den Dateien /home/claude/ergebnisse/gpt/<Nachricht>.txt übernommen.',
 'stand':'11.12.2026','nachrichten_nummer':'Dateiname = Nachrichtennummer der Unterhaltung; "vorspann" ist der Begleittext vor den JSON-Objekten der Nachricht.','eintraege':[]}
gl={}   # lektion -> (nachricht, obj)
gza=[]
for n in files:
    vor,obj=lies(G+n+'.txt')
    objs=[y for x in obj for y in (x if isinstance(x,list) else [x])]
    sam['eintraege'].append({'nachricht':int(n),'datei':n+'.txt','vorspann':vor,'objekte':objs})
    for y in objs:
        if y.get('lektion'): gl[y['lektion']]=(n,y)
        else: gza.append((n,y))
os.makedirs('/home/claude/latein/band1/aufgaben',exist_ok=True)
json.dump(sam,open('/home/claude/latein/band1/aufgaben/band1_buchanalyse_GPT.json','w'),ensure_ascii=False,indent=1)
d=json.load(open(B+'lesetexte.json'))
H={l['lektion']:l for l in d['lektionen'] if l['band']==1}
zahlw={'keine':0,'null':0,'eine':1,'ein':1,'zwei':2,'drei':3,'vier':4,'fünf':5,'sechs':6,'sieben':7}
def gfn(s):
    s=s.strip()
    if re.search(r'\bKeine nummerierten',s): return 0
    m=re.match(r'^(\d+) nummerierte',s)
    if m: return int(m.group(1))
    m=re.match(r'^(\w+) nummerierte',s,re.I)
    if m and m.group(1).lower() in zahlw: return zahlw[m.group(1).lower()]
    return None
def titelnorm(t): return re.sub(r'\s*\(.*?\)\s*$','',t).strip()
rows=[];fnok=[]
for k in range(6,26):
    n,g=gl[k]
    gt=[t for t in g['lesetexte'] if t['seite']==H[k]['startseite_laut_bestand']+3][0]
    ht=[t for t in H[k]['lesetexte'] if t['rolle']=='haupt'][0]
    rows.append({'L':k,'msg':n,'titel_gleich':'ja' if gt['titel']==ht['titel'] else ('ja (ohne Klammerzusatz)' if titelnorm(ht['titel'])==titelnorm(gt['titel']) else 'nein'),
      'w_h':ht['woerter_latein'],'w_g':gt['woerter_latein_ca'],'s_h':ht['saetze'],'s_g':gt['saetze_ca'],'l_h':ht['laengster_satz_woerter'],'l_g':gt['laengster_satz_woerter_ca'],
      'f_h':ht['hilfen']['fussnoten_anzahl'],'f_g':gfn(gt['hilfen']),'sw_h':ht['schwierigkeit_1_5'],'sw_g':gt['schwierigkeit_1_5'],'gfn_text':gt['hilfen']})
# Einstieg L6
e_h=[t for t in H[6]['lesetexte'] if t['rolle']=='einstieg'][0]; e_g=[t for t in gl[6][1]['lesetexte'] if t['seite']==38][0]
dw=[abs(r['w_h']-r['w_g']) for r in rows]; ds=[abs(r['s_h']-r['s_g']) for r in rows]; dl=[abs(r['l_h']-r['l_g']) for r in rows]
sgn=[r['w_h']-r['w_g'] for r in rows]
L=[]
L.append('# Lesetexte: Helfer gegen ChatGPT (Band 1, L6–L25)\n')
L.append('Stand 11.12.2026. Verglichen werden die Hauptlesetexte (S+3) der Lektionen 6–20 aus `lesetexte.json` (Helfer, im Reader gezählt bzw. gelesen) mit den Auswertungen von ChatGPT (Textebene des Readers; Wort-, Satzzahlen und längster Satz dort ausdrücklich geschätzt). ChatGPT-Objekte unverändert in `/home/claude/latein/band1/aufgaben/band1_buchanalyse_GPT.json` (Quelle je Eintrag: Nachrichtennummer).\n')
L.append('Fakten und Meinung sind getrennt: Abschnitte 1–3 sind Zahlenvergleich (Fakten), Abschnitt 4 und 5 sind meine Lesart der Texte (Beurteilung durch Lesen beider Fassungen, am Buch nicht geprüft).\n')
L.append('## 1. Kennzahlen (Fakten)\n')
L.append(f'- Verglichene Hauptlesetexte: {len(rows)} (L6–L25). Zusätzlich L6 Einstiegsstück S. 38: Wörter Helfer {e_h["woerter_latein"]} / ChatGPT {e_g["woerter_latein_ca"]}.')
L.append(f'- Wortzahl: mittlere absolute Differenz {st.mean(dw):.1f} Wörter, maximale {max(dw)} (L{rows[dw.index(max(dw))]["L"]}); identisch in {sum(1 for x in dw if x==0)} von {len(rows)} Texten; Differenz ≤ 4 in {sum(1 for x in dw if x<=4)} Texten. Mittlere vorzeichenbehaftete Differenz (Helfer − ChatGPT): {st.mean(sgn):+.1f} (Helfer zählt im Mittel mehr).')
L.append(f'- Sätze: mittlere absolute Differenz {st.mean(ds):.1f}, maximale {max(ds)} (L{rows[ds.index(max(ds))]["L"]}); identisch in {sum(1 for x in ds if x==0)} Texten. Satzgrenzen sind bei beiden Auslegungssache (Redeeinleitungen, Zitate), daher kein Fehlerbeleg.')
L.append(f'- Längster Satz: mittlere absolute Differenz {st.mean(dl):.1f}, maximale {max(dl)} (L{rows[dl.index(max(dl))]["L"]}); identisch in {sum(1 for x in dl if x==0)} Texten.')
fe=[r for r in rows if r['f_g'] is not None]
L.append(f'- Fußnoten: ChatGPT gibt die Zahl nur im Freitext an; daraus gelesen für {len(fe)} von {len(rows)} Texten, davon gleich dem Helfer: {sum(1 for r in fe if r["f_h"]==r["f_g"])}.')
L.append(f'- Schwierigkeit 1–5: identisch in {sum(1 for r in rows if r["sw_h"]==r["sw_g"])} von {len(rows)}; Abweichung um 1: {sum(1 for r in rows if abs(r["sw_h"]-r["sw_g"])==1)}; größer: {sum(1 for r in rows if abs(r["sw_h"]-r["sw_g"])>1)}. Mittel Helfer {st.mean(r["sw_h"] for r in rows):.1f}, ChatGPT {st.mean(r["sw_g"] for r in rows):.1f}. Beide Seiten sind nicht geeicht (Meinung).')
L.append(f'- Titel: gleich in {sum(1 for r in rows if r["titel_gleich"]=="ja")} von {len(rows)} Hauptlesetexten; beim Einstiegsstück L6 unterscheidet sich nur der Klammerzusatz des Helfers.')
L.append('\n## 2. Vergleichstabelle je Lektion (Fakten)\n')
L.append('| L | Nachr. | Titel gleich | Wörter H | Wörter G | Diff | Sätze H | Sätze G | längster H | längster G | Fußn. H | Fußn. G | Schw. H | Schw. G |')
L.append('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
for r in rows:
    L.append(f"| {r['L']} | {r['msg']} | {r['titel_gleich']} | {r['w_h']} | {r['w_g']} | {r['w_h']-r['w_g']:+d} | {r['s_h']} | {r['s_g']} | {r['l_h']} | {r['l_g']} | {r['f_h']} | {'–' if r['f_g'] is None else r['f_g']} | {r['sw_h']} | {r['sw_g']} |")
L.append('\nH = Helfer, G = ChatGPT; Diff = Helfer − ChatGPT. Fußnoten G aus dem Freitext von `hilfen` (z. B. „3 nummerierte Hilfen“).\n')
L.append('## 3. Zwischenabschnitte, die ChatGPT ebenfalls erfasst hat (S. 58–63, 84–91, 116–149)\n')
L.append('- Beide Auswertungen decken dieselben Seiten ab. ChatGPT gibt für die Zusatztexte S. 63 und S. 89 keine Wort-/Satzzahlen an (Helfer: 162 und 172 Wörter).')
L.append('- Einordnung der Abschnittsart weicht ab: S. 59 (Helfer: Üben/Vertiefen „Triumph!“, ChatGPT: Grundwissen „Triumphzug“), S. 85 (Helfer: Zusatztext, ChatGPT: Grundwissen „Die Hafenstadt Ostia“), S. 61–62 (Helfer: Üben und Vertiefen, ChatGPT: Grundwissen bzw. Ergänzung). Das ist Klassifikation, kein Inhaltswiderspruch.')
L.append('- ChatGPT nennt die Vestalin in S. 63 Fabia; der Helfer auch. S. 62 erfasst ChatGPT als eigenen Abschnitt, der Helfer als Teil von S. 61–62.')
L.append('- S. 116–149 (Nachricht 1631, 13 Abschnitte gegen 14 beim Helfer): Seitengrenzen gleich, außer dass ChatGPT S. 137–138 als einen Abschnitt fasst (Helfer: zwei, „Die Anfänge der Republik“ und „Die Republik – ein Erfolgsmodell?“). Abschnittsart: ChatGPT ordnet fast alle Sachseiten als Grundwissen ein, auch Üben und Vertiefen (S. 119–120, 140), S. 117 (Helfer: Zusatztext) und S. 148–149 (Helfer: Sonstiges); Titel teils frei (S. 136, 122–123). Klassifikation, kein Inhaltswiderspruch.')
L.append('- Nachricht 1632 (Niveaueinschätzung Band 1) enthält nur Fließtext, keine JSON-Objekte. Ihre Wortzahlen L21–25 (189, 193, 172, 194, 185) und die größte Satzspanne (15 in L23, 32 in L24, 22 in L25) entsprechen den ChatGPT-Werten der Lektionsobjekte; die Helferwerte sind 189, 192, 171, 193, 182 Wörter und längster Satz 15, 14, 10, 13, 12.')
L.append('\n## 4. Inhaltlicher Abgleich je Lektion (Beurteilung nach Lesen beider Fassungen)\n')
L.append('Beide Fassungen wurden Lektion für Lektion in den Feldern `inhalt`, `personen`, `grammatik_im_text`, `neu_in_diesem_text` gelesen. Reine Formulierungs- und Detailtiefenunterschiede (z. B. Helfer nennt Zahlen von Formen, ChatGPT „mehrfach“) sind nicht aufgeführt.\n')
L.append('**Echte Widersprüche bzw. nur einseitig belegte Angaben (am Buch zu prüfen):**\n')
L.append('1. L14 (S. 79): Wer Pomponias Standpunkt darlegt. Helfer: Pomponia lehnt selbst ab und erklärt, sie fühle sich als Gast; Tullius erklärt, er habe den Sklaven das Essen anbefohlen. ChatGPT: „Terentia erklärt Pomponias Sicht“. Die Sprecherrolle ist in den Fassungen verschieden.')
L.append('2. L12 (S. 71): ChatGPT nennt die Nachbarin „Fannia“ (in `personen` und `inhalt`); der Helfer führt sie namenlos („Mulier (Nachbarin)“). Entweder trägt der Text den Namen und der Helfer hat ihn ausgelassen, oder ChatGPT hat ihn ergänzt.')
L.append('3. L13 (S. 75): Ciceros Reaktion. Helfer: lobt die Hilfe für Rom, kann Cratinus mangels Beweisen nicht überführen. ChatGPT: „tadelt das Risiko“ und lobt den Beitrag. Das Tadeln steht nur bei ChatGPT.')
L.append('4. L16 (S. 95): ChatGPT: „Jupiter lässt ihn dafür fesseln“ und Epimetheus öffnet das Gefäß; Helfer: Jupiter ruft Prometheus zur Rede, lässt sich von Vulcanus helfen, das Gefäß „wird geöffnet“ (ohne Täter). Fesselung bzw. Täter nur bei einer Seite.')
L.append('\n**Lücken ohne Widerspruch (Angabe nur bei einer Seite, jeweils nicht falsch):**\n')
L.append('- L6 `grammatik_im_text`: Helfer 14 Dativformen, ChatGPT „rund 17“. Zahlen widersprechen sich, beide sind Zählungen/Schätzungen.')
L.append('- L20 `neu_in_diesem_text`: Helfer nennt nur Reflexivpronomen (se, sibi) und Reflexivität im AcI; ChatGPT nennt Possessivpronomen und suus. Laut Bestand führt L20 beides ein (Possessivpronomen G1F/G1S, Reflexivpronomen G2F/G2S, Reflexivität im AcI G3S); jede Fassung ist unvollständig.')
L.append('- L7, L8, L9, L11, L15: Der Helfer führt zusätzliche Figuren und Wendungen (z. B. Praetor, „Gladiatoren“, Männer der Taverne, Terentia, Apollo), ChatGPT fasst knapper; keine Gegenaussage.')
L.append('- L8 `grammatik_im_text`: ChatGPT nennt Genitive für Beziehungen, der Helfer listet in der Aufzählung keine Genitive. L9: Helfer nennt Reflexivpronomen se (2) und Konjunktionen (ca. 8), ChatGPT nicht.')
L.append('- L21–L25: Handlung, Personen und neue Phänomene stimmen in beiden Fassungen überein (L21 īre-Perfekt/Genitiv bei esse, L22 Plusquamperfekt/relativer Anschluss/Ablativ der Zeit, L23 Futur I/Fragepartikeln, L24 Futur II/Nebensätze, L25 keine neuen Phänomene). Bei L23 nennt nur der Helfer die Fragepartikeln konkret (nonne 3, num 1, -ne 2); ChatGPT „Entscheidungsfragen“. Kein Widerspruch gefunden.')
L.append('\n**Übereinstimmung in den übrigen Lektionen (L7, L8, L9, L10, L11, L15, L17, L18, L19, L20) bei Handlung und Personenkern; neue Phänomene (Genitiv, Ablativ, Präpositionen, Pronomen, Adjektive, Relativsatz, Perfekt, Imperfekt, AcI, Zahlwörter) stimmen mit dem Bestand überein.**\n')
L.append('## 5. Stellen, die am Buch nachgesehen werden sollten\n')
L.append('1. L10 S. 57: Wortzahl Helfer 184, ChatGPT 168 (Diff 16, größte Abweichung); Sätze 22/24, längster Satz 17/12. Nachzählen.')
L.append('2. L14 S. 79: Rolle Terentia/Pomponia (siehe 4.1); L12 S. 71: Name „Fannia“ (4.2); L13 S. 75: Tadel Ciceros (4.3); L16 S. 95: Fesselung/Täter Gefäß (4.4).')
L.append('3. Längster Satz, größte Abweichungen: L24 S. 135 (Helfer 13, ChatGPT 32; ChatGPT in 1632: Satzspanne nach Interpunktion), L25 S. 147 (12/22), L21 S. 115 (15/19), L22 S. 127 (14/19), L19 S. 107 (Helfer 9, ChatGPT 20), L16 S. 95 (11/20), L15 S. 83 (11/18), L13 S. 75 (13/17), L10 S. 57 (17/12), L8 S. 49 (9/13). Wortzahl L7 S. 45: 185/177 (Diff 8), L8 S. 49: 179/175.')
L.append('4. Satzzahlen: L24 S. 135 (30/20), L16 S. 95 (Helfer 38, ChatGPT 22), L8 S. 49 (41/31), L7 S. 45 (37/30), L13 S. 75 (36/30), L14 S. 79 (40/31), L15 S. 83 (38/31), L19 S. 107 (24/18): bei fast gleicher Wortzahl liegen die Satzzahlen weit auseinander; die Zählweisen für Satzgrenzen (Doppelpunkt, Semikolon, Redeeinleitung) scheinen verschieden. Am Buch nach einer festen Regel neu zählen.')
L.append('5. L6 S. 41 (Sätze 44/41, längster 10/11) und L6 grammatik Dativformen 14/17.')
L.append('6. Schwierigkeit: größte Einzelabweichungen siehe Tabelle; Eichung nötig, Noten sind Meinung.')
open('/home/claude/latein/band1/pruefung/lesetexte_helfer_gegen_GPT.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
print('\n'.join(L[:20]))
for r in rows: print(r['L'],r['titel_gleich'],r['w_h'],r['w_g'],r['s_h'],r['s_g'],r['l_h'],r['l_g'],r['f_h'],r['f_g'],r['sw_h'],r['sw_g'])
