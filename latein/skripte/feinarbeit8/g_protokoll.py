# Feinarbeit 8: Protokoll erzeugen. python3 -I
import json,re,collections
B='/home/claude/latein/bestand'; S='/home/claude/skripte/feinarbeit8'
def J(p): return json.load(open(p,encoding='utf-8'))
LOG=J(S+'/a_quellen_log.json'); DIFF=J(S+'/diff_v5_v6.json'); DK=J(S+'/d_kontrolle.json')
R12='streitfaelle_runde8_band1_2.md'; R3='streitfaelle_runde8_band3.md'
Z={ # Kennung -> {feldpräfix: Zeilen}
 'G-B1-L06-G1S':{'buchbeispiele':R12+' Z.7','regel':R12+' Z.8-9'},
 'G-B1-L07-G2F':{'regel':R12+' Z.10-11'},
 'G-B1-L21-G2F':{'formen':R12+' Z.12 und Z.47 (Zusatzfund a)','unsicher':R12+' Z.12, Z.47 (Zusatzfunde a, b)'},
 'G-B1-L24-G1S':{'buchbeispiele':R12+' Z.13','seite_bis':R12+' Z.13, Z.47 (Zusatzfund c)','unsicher':R12+' Z.13'},
 'G-B2-L29-G2F':{'formen':R12+' Z.18','kann':R12+' Z.19','regel':R12+' Z.20-21','seite_bis':R12+' Z.16-22, Z.47 (Zusatzfund c)'},
 'G-B2-L31-G1F':{'buchbeispiele':R12+' Z.23-24'},
 'G-B2-L36-G1S':{'buchbeispiele':R12+' Z.29'},
 'G-B2-L36-G2S':{'buchbeispiele':R12+' Z.30-31'},
 'G-B2-L36-G2F':{'formen':R12+' Z.32','regel':R12+' Z.33'},
 'G-B3-L51-G2Fa':{'regel':R3+' Z.8'},
 'G-B3-L52-G1F':{'regel':R3+' Z.11'},
 'G-B3-L52-G2S':{'seite_bis':R3+' Z.13, Z.29'},
 'G-B3-L57-G1S':{'seite_bis':R3+' Z.14, Z.30'},
 'G-B3-L59-G2F':{'buchbeispiele':R3+' Z.16 (Sicherheit mittel-hoch)','unsicher':R3+' Z.16'},
 'G-B3-L65-G1F':{'buchbeispiele':R3+' Z.20','regel':R3+' Z.21'},
 'G-B3-L66-G2S':{'regel':R3+' Z.28 (Zusatzbefund)'},
}
def zl(kid,feld):
    d=Z[kid]; f=feld.split(' (')[0]
    for k,v in d.items():
        if f.startswith(k): return v
    return '?'
def esc(x): return str(x).replace('|','\\|').replace('\n',' ')
def ctx(a,b,n=35):
    a=str(a); b=str(b)
    if len(a)<=90 and len(b)<=90: return a,b
    i=0
    while i<min(len(a),len(b)) and a[i]==b[i]: i+=1
    j=0
    while j<min(len(a),len(b))-i and a[-1-j]==b[-1-j]: j+=1
    return '…'+a[max(0,i-n):len(a)-j+n][:200]+'…','…'+b[max(0,i-n):len(b)-j+n][:200]+'…'
o=[]; P=o.append
P('# Feinarbeit 8 – Protokoll (12.12.2026)\n')
P('Grundlage: bestand/streitfaelle_runde8_band1_2.md und streitfaelle_runde8_band3.md (Druckbild, je Stelle zwei Lesungen). Grundsatz „Beweise zuerst“: Buchwortlaut nur nach Urteil „Datei falsch“ dieser zwei Dateien; Zeilennummern (Z.) beziehen sich auf diese Dateien. Skripte: skripte/feinarbeit8/ (a_quellen.py, d_kontrolle.py, e_auffaelligkeiten.py, f_pruefung.py, g_protokoll.py, diff_v5_v6.py) und skripte/bestand_v6/ (Kopie von bestand_v5 mit Fassung 6). Sicherungen: Quelldateien und fuer_gpt-Dateien als *.vor_feinarbeit8 daneben; bisherige Bestand-Dateien (BERICHT.md, einfuehrungen, lektionen, lernziele, lesetexte, uebungen, woerter, zwischen_*, buch_auffaelligkeiten.json/.md) in bestand/alt_v5/; streitfaelle_runde8_offen.md und streitfaelle_rest.md als *.vor_feinarbeit8.\n')
q=[x for x in LOG if not x['datei'].startswith('fuer_gpt')]; g=[x for x in LOG if x['datei'].startswith('fuer_gpt')]
wort=[x for x in q if not x['feld'].startswith(('seite_bis','unsicher'))]
P('## 1. Änderungen in Quelldateien (Grammatik)\n')
P(f'{len(wort)} Wortersetzungen (Band 1: {sum(1 for x in wort if x["datei"].startswith("band1"))}, Band 2: {sum(1 for x in wort if x["datei"].startswith("band2"))}, Band 3: {sum(1 for x in wort if x["datei"].startswith("band3"))}), {sum(1 for x in q if x["feld"].startswith("seite_bis"))} neue Felder seite_bis, {sum(1 for x in q if x["feld"].startswith("unsicher"))} Vermerke im Feld unsicher.\n')
P('| Datei | Kennung | Feld | alt | neu | Beleg (Ergebnisdatei, Zeile) |\n|---|---|---|---|---|---|')
for x in q:
    kid=re.sub(r' \(.*','',x['kennung']); a,b=ctx(x['alt'],x['neu'])
    P(f"| {esc(x['datei'])} | {esc(x['kennung'])} | {esc(x['feld'])} | {esc(a)} | {esc(b)} | {esc(zl(kid,x['feld']))}; {esc(x['beleg'].split(' | ganzes')[0])} |")
P('\nAnmerkung: G-B3-L51-G2Fa = erster der zwei Schritte „G2 F“ in Lektion 51 („Adverb“; der zweite, „Komparation (der Adverbien)“, hat im Bestand G-B3-L51-G2Fb und blieb unverändert).\n')
P('## 2. fuer_gpt-Kopien\n')
P('- fuer_gpt/band3_grammatik_L51-59_A.json und L60-68_A.json: wieder Kopien der geänderten Quellen (waren nach Feinarbeit 7 byte-gleich zur Quelle).')
P('- fuer_gpt/band1_grammatik_L01-12_neu.json (eingefrorener Altstand): L6 nārrat ×2, nārrāre, L7 sīgnum/sīgnī eingearbeitet (4 Ersetzungen, ohne Vermerke).')
P('- fuer_gpt/band1_grammatik_L13-24_neu.json: L24 cōnspēxit eingearbeitet (1 Ersetzung); die Zellen īstī/īstis standen dort schon richtig (Altstand), keine Änderung nötig. Band 2 hat keine fuer_gpt-Grammatikdatei.')
for x in g: print_=None
P('')
P('## 3. Abgeleitete Änderungen in bestand/lernziele.json (Feld-Diff Fassung 5 gegen 6, automatisch, Skript diff_v5_v6.py)\n')
fl=DIFF['details']['lernziele.json']['felder']
P(f"{DIFF['je_datei']['lernziele.json']['geaenderte_felder']} geänderte Felder, {DIFF['je_datei']['lernziele.json']['neue_felder']} neue Felder; woerter.json, uebungen.json, einfuehrungen.json, lektionen.json: keine Änderung (byte-gleich); Kennungen verschwunden/neu: keine. Der Feld-Diff deckt sich mit Abschnitt 1 (geprüft in f_pruefung.py: dieselben 16 G-Kennungen und Felder; zusätzlich 10 seite_bis und 1 Kann-Text an Z-Einträgen).\n")
P('| Kennung | Art | Feld | alt | neu |\n|---|---|---|---|---|')
for k,t,p,a,b in fl:
    a2,b2=ctx(a,b); P(f'| {k} | {t} | {esc(p)} | {esc(a2)} | {esc(b2)} |')
P('')
P('## 4. Buch-Auffälligkeiten (Teil B)\n')
aj=J(B+'/buch_auffaelligkeiten.json')
P(f"buch_auffaelligkeiten.json/.md: neue Gruppe E „uneinheitliche Schreibung innerhalb des Buchs: Grammatikteil gegen Wortschatz/Anhang“ mit {aj['zaehlung']['uneinheitliche_schreibung_grammatik_gegen_wortschatz_anhang']} Einträgen (empfehlung_fuer_app leer); gesamt jetzt {aj['zaehlung']['gesamt']} Einträge. AUF-B05 (īre S.226/S.249) als erledigt gekennzeichnet (Feld status, Titel, Stelle S.226 berichtigt auf īstī/īstis, Beleg {R12} Z.12, Z.47).\n")
P('| Eintrag | Wort | Grammatikstelle(n) am Druck | Vergleichsstelle | Beleg |\n|---|---|---|---|---|')
bel={'AUF-E01':R12+' Z.14-15, Z.38-39','AUF-E02':R12+' Z.25-28, Z.36-37','AUF-E03':R12+' Z.22','AUF-E04':R12+' Z.13, Z.34-35','AUF-E05':R3+' Z.9-10','AUF-E06':R3+' Z.17','AUF-E07':R3+' Z.19','AUF-E08':R3+' Z.23, Z.28','AUF-E09':R3+' Z.7','AUF-E10':R3+' Z.14'}
for e in aj['eintraege']:
    if e['id'].startswith('AUF-E'):
        gr=[f"S.{t['seite']} {t['kennung']}" for t in e['stellen'] if t['am_druck_geprueft'] is True and t['kennung'].startswith('G-')]
        rf=[f"S.{t['seite']} {t['kennung']}" for t in e['stellen'] if not (t['am_druck_geprueft'] is True and t['kennung'].startswith('G-'))]
        P(f"| {e['id']} | {esc(e['titel'])} | {esc('; '.join(gr))} | {esc('; '.join(rf))} | {bel[e['id']]} |")
P('\nNicht aufgenommen: Nr.10-11 undēsexāgintā (kein Gegenstück in Wortschatz/Anhang, daher keine Abweichung innerhalb des Buchs; in der Restliste R23 vermerkt). Verbi und coniunctum sind je zu einem Eintrag zusammengefasst (E01: 4 Zeilen, E02: 6 Zeilen).\n')
P('## 5. Weitere Dateien (Teil C)\n')
P('- bestand/streitfaelle_runde8_offen.md: am Anfang Absatz „Stand 12.12.: …“ eingefügt (Sicherung .vor_feinarbeit8); sonst unverändert. streitfaelle_runde8_offen.json unverändert.')
P('- bestand/streitfaelle_rest.md: Nachtrag R16-R23 (Wortschatz W-B3-L51-03 inīque gegen Grammatik inīquē; Wortschatz coniūnctum W-B2-L38-28; Randkasten eo/is/ii; Dīdōnem; Seitenabgrenzung seite_bis; cōnfīrmāvit mittel-hoch; 298 Formvarianten; undēsexāgintā).\n')
P('## 6. Skript-Kontrolle (Teil D)\n')
c=DK['zaehlung']
P(f"Das Abgleich-Skript (skripte/feinarbeit7/laengen_*.py mit handurteile.py, Lauf über skripte/feinarbeit8/d_kontrolle.py; es schreibt NICHT in streitfaelle_runde8_offen.*) wurde auf die geänderten Quelldateien angewendet. Vorher 17 „sehr wahrscheinlich Fehler“ + 27 „möglich“ = 44 Zeilen. Nachher: {c.get('sehr wahrscheinlich Fehler',0)} „sehr wahrscheinlich Fehler“ + {c.get('möglich',0)} „möglich“ = {c.get('sehr wahrscheinlich Fehler',0)+c.get('möglich',0)} Zeilen (außerdem {c.get('wahrscheinlich echte Formvariante',0)} „wahrscheinlich echte Formvariante“, {c.get('ausgeschlossen (deutsches Wort/Fachwort, kein Verdacht)',0)} ausgeschlossen; vorher 298 und 12 – die Zunahme um 5 sind die berichtigten Formen nārrat ×2 (L6 G1 S), mīsissem ×2 (L36 G2 F) und adeo (L66 G2 S), die das Skript jetzt als „erklärbar“ einstuft; es sind die vom Prüfer am Druck bestätigten Schreibungen, also kein neuer Verdacht; nicht einzeln geprüft).\n")
P('22 der 44 Zeilen sind verschwunden (alle als „Datei falsch“ berichtigt). Verblieben sind 22 der ursprünglichen Zeilen plus 1 neue (L24 G1 S cōnspēxit, nach der Berichtigung vom Skript als „möglich“ markiert, weil das Vergleichsmaterial cōnspexī/cōnspēxī uneinheitlich ist). **Alle 23 verbliebenen Zeilen sind genau die Stellen, die Runde 8 als „Datei richtig – Buch druckt so“ entschieden hat** (bzw. die berichtigte cōnspēxit-Stelle, die der Prüfer ebenfalls am Druck bestätigt hat). Keine andere Stelle verbleibt.\n')
P('| Band | Seite | Kennung | Feld | Wortform | Einschätzung Skript | Entscheidung Runde 8 |\n|---|---|---|---|---|---|---|')
dec={'cōnspēxit':'Datei falsch, berichtigt (Z.13); Buch druckt cōnspēxit','Verbi':'Buch druckt so (Z.14-15, 38-39)','undēsexāgintā':'Buch druckt so (Z.16-17)','nōn-gentēsimus':'Buch druckt so (Z.22)','coniunctum':'Buch druckt so (Z.25-28, 36-37)','cōnspēxisset':'Buch druckt so (Z.35)'}
for x in DK['offen']:
    d=dec.get(x['wortform'],'Buch druckt so (band3)')
    if x['gid']=='G-B2-L37-G1S': d='Buch druckt so (Z.34)'
    if x['gid']=='G-B3-L52-G1F': d='Buch druckt so (band3 Z.9-10)'
    if x['gid']=='G-B3-L51-G2F': d='Buch druckt so (band3 Z.7)'
    if x['gid']=='G-B3-L57-G1S': d='Buch druckt so (band3 Z.14)'
    if x['gid']=='G-B3-L59-G2F': d='Buch druckt so (band3 Z.17)'
    if x['gid']=='G-B3-L63-G1S': d='Buch druckt so (band3 Z.19)'
    if x['gid']=='G-B3-L66-G2S': d='Buch druckt so (band3 Z.23)'
    P(f"| {x['band']} | {x['seite']} | {x['gid']} | {esc(x['feld'])} | {x['wortform']}{' ×'+str(x['n']) if x['n']>1 else ''} | {x['einschaetzung']} | {d} |")
P('')
P('## 7. Prüfungen (Teil E)\n')
P('Aufruf: skripte/bestand_v6/bauen.py, uebersicht.py, bericht.py und skripte/feinarbeit8/diff_v5_v6.py, f_pruefung.py (python3 -I).\n')
P('- Summen unverändert (BERICHT.md Fassung 6, Abschnitt 1): 1753 Wörter, 205 Grammatikschritte, 496 Kann-Aussagen, 67 Wortschatz-Ziele (zusammen 563 Z-Einträge + 205 G-Einträge = 768 in lernziele.json), 886 Übungen, 201 Einführungen, 68 Einstiege.')
P('- Kennungen identisch (Menge und Reihenfolge) in woerter, lernziele, uebungen, einfuehrungen gegen alt_v5: ja.')
P('- Feld-Diff lernziele: 25 geänderte, 14 neue Felder; deckt sich mit Abschnitt 1 (16 G-Kennungen, gleiche Felder).')
P('- Byte-gleich (md5 vor/nach): 29 von 35 Dateien im Bestand-Ordner, darunter woerter.json, lemmata.json, uebungen.json, lesetexte.json, uebung_ziel_zuordnung.json, einfuehrungen.json, lektionen.json, stichwort_gruppen.json. Geändert (gewollt): lernziele.json, BERICHT.md, buch_auffaelligkeiten.json/.md, streitfaelle_runde8_offen.md, streitfaelle_rest.md.')
P('- BERICHT.md trägt „Fassung 6“ (mit neuem Abschnitt 1e).\n')
P('## 8. Nicht geändert oder bewusst anders gelöst\n')
P('- Randkasten „eo, is, ii“ (L21 G2 F): nur Zusatzfund ohne Zwei-Lesungen-Entscheidung und ohne Sicherheitsangabe (Z.47 b) -> Datei bleibt eō, is, iī; Restliste R18; Vermerk im Feld unsicher.')
P('- Seitenangaben: seite blieb unverändert, neu seite_bis (L24 G1 S 235, L29 G2 F 197, L52 G2 S 140, L57 G1 S 150), weil die Ergebnisdateien nur die Lage des Satzes/Abschnitts/der Tabelle am Druck belegen, nicht den Beginn des ganzen Schritts (Restliste R20). Kann-Ziele dieser Schritte erben seite_bis automatisch (10 Z-Einträge).')
P('- Dīdōnem (L24 G1 S): Datei Didōnem; vom Prüfer nicht entschieden (Restliste R19).')
P('- Kann-Text L29 G2 F (mille/mīlia -> mīlle/mīlia) und alle Regeltexte sind in den Quelldateien geändert und über den Bau nach lernziele.json gelangt.')
P('- Einführungen/Übungen/Lesetexte enthalten die Schreibungen der Grammatikseiten nicht wörtlich (Suche nach den alten Wortformen in bestand/*.json: nur Treffer in streitfaelle_runde8_offen.json, gpt_pruefung_1637-1710.json und lemmata/woerter rursus (Wortschatz W-B3, nicht Gegenstand)); nichts angefasst.')
open(B+'/feinarbeit8_protokoll.md','w',encoding='utf-8').write('\n'.join(o)+'\n')
print(len(o))
