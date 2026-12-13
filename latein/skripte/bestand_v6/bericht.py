import json, unicodedata, collections, os, re
B='/home/claude/latein'; OUT=os.environ.get('BESTAND_OUT',B+'/bestand'); WORK='/home/claude/skripte/bestand_v6'
def J(p): return json.load(open(p,encoding='utf-8'))
def norm(s):
    s=unicodedata.normalize('NFD',s); return ''.join(c for c in s if not unicodedata.combining(c)).lower().strip()
W=J(OUT+'/woerter.json'); L=J(OUT+'/lernziele.json'); U=J(OUT+'/uebungen.json'); K=J(OUT+'/lektionen.json'); EF=J(OUT+'/einfuehrungen.json'); SG=J(WORK+'/stichwort_gruppen_neu_gerechnet.json')
W0=J(OUT+'/alt_v0/woerter.json'); L0=J(OUT+'/alt_v0/lernziele.json'); U0=J(OUT+'/alt_v0/uebungen.json'); K0=J(OUT+'/alt_v0/lektionen.json')
chk=J(WORK+'/zwischen_chk.json'); ZB=J(WORK+'/zwischen_bauen.json')
steps=[z for z in L if z['typ']=='schritt']; kann=[z for z in L if z['typ']=='kann']
steps0=[z for z in L0 if z['typ']=='schritt']; kann0=[z for z in L0 if z['typ']=='kann']
EE=[x for x in EF if x['typ']=='einfuehrung']; ES=[x for x in EF if x['typ']=='einstieg']
o=[]; P=o.append
bd=K['baende']
P('# BERICHT Bestand Adeamus (Band 1-3), Fassung 6 (12.12.2026)\n')
P('Erzeugt mit /home/claude/skripte/bestand_v6/bauen.py, uebersicht.py, bericht.py (Fassung 6, Feinarbeit 8; Fassung 5 liegt gesichert in bestand/alt_v5/, Fassung 4 in bestand/alt_v4/, Fassung 3 in bestand/alt_v3/, Fassung 2 in bestand/alt_v2/) und /home/claude/skripte/feinarbeit8/diff_v5_v6.py, /home/claude/skripte/feinarbeit7/diff_v4_v5.py, /home/claude/skripte/feinarbeit6/diff_v3_v4.py, /home/claude/skripte/feinarbeit5/diff_v2_v3.py und /home/claude/skripte/feinarbeit1/diff_v1_v2.py (python3 -I). Eingaben nur gelesen (Quelldateien mit Endung .vor_feinarbeit = Stand vor der Feinarbeit 1). Fassung 0 liegt unverändert in /home/claude/latein/bestand/alt_v0/, Fassung 1 in /home/claude/latein/bestand/alt_v1/. stichwort_gruppen.json und uebung_ziel_zuordnung* im Bestand wurden von diesem Bau weder gelesen noch geschrieben (Gruppen werden zur Prüfung in skripte/bestand_v6/stichwort_gruppen_neu_gerechnet.json neu gerechnet).\n')
P('## 1. Summen\n')
P('| | Band 1 | Band 2 | Band 3 | gesamt |\n|---|---|---|---|---|')
def row(t,vals): P(f'| {t} | '+' | '.join(str(v) for v in vals)+f' | {sum(vals)} |')
for t,k in [('Lektionen','lektionen'),('Wörter/Einträge gesamt','woerter_gesamt'),('davon lernwort','lernwoerter'),('davon wendung','wendungen'),('davon kasten_stammform','kastenzeilen'),('davon wortangabe_lektuere','wortangaben_lektuere'),('Grammatikschritte','grammatikschritte'),('Kann-Aussagen','lernziele_kann'),('davon quelle helfer','kann_helfer'),('davon quelle chatgpt','kann_chatgpt'),('Wortschatz-Ziele','wortschatz_ziele'),('Übungen in Lektionen (lektionsuebung)','uebungslektion' if False else 'uebungen_lektionsuebung'),('Übungen zwischen_uebung','uebungen_zwischen_uebung'),('Aufgaben sach_oder_textaufgabe','uebungen_sach_oder_textaufgabe'),('Übungen/Aufgaben gesamt','uebungen_gesamt'),('Zwischenabschnitte mit Aufgaben','zwischenabschnitte'),('Einführungen (E-…, je W/G-Abschnitt)','einfuehrungen'),('Einstiege (S-…, je Lektion)','einstiege'),('Formentabellen Anhang (nur gezählt)','formentabellen'),('Stammformenzeilen (nur gezählt)','stammformenzeilen')]:
    row(t,[bd[b][k] for b in '123'])
nl=[sum(1 for z in L if z['band']==b) for b in (1,2,3)]
row('Einträge in lernziele.json (Schritte+Kann+Wortschatz)',nl)
row('Formentabellen an den Schritten (Feld formen)',[sum(len(s['formen']) for s in steps if s['band']==b) for b in (1,2,3)])
P('\n**Grammatikschritte nach art_des_schritts**\n')
P('| | Band 1 | Band 2 | Band 3 | gesamt |\n|---|---|---|---|---|')
for a in ('formenlehre','satzlehre','wiederholung','uebersicht',''):
    row(a or '(leer)',[sum(1 for s in steps if s['band']==b and s['art_des_schritts']==a) for b in (1,2,3)])
P('\n**Übungen mit Kandidaten (nur lektionsuebung)**\n')
P('| | Band 1 | Band 2 | Band 3 | gesamt |\n|---|---|---|---|---|')
row('Lektionsübungen',[bd[b]['uebungen_lektionsuebung'] for b in '123'])
row('mit mind. 1 Ziel-Kandidat',[bd[b]['lektionsuebungen_mit_ziel_kandidat'] for b in '123'])
row('mit mind. 1 Schritt-Kandidat',[bd[b]['lektionsuebungen_mit_schritt_kandidat'] for b in '123'])
P('| Anteil mit Ziel-Kandidat | '+' | '.join(f"{100*bd[b]['lektionsuebungen_mit_ziel_kandidat']/bd[b]['uebungen_lektionsuebung']:.1f} %" for b in '123')+f" | {100*sum(bd[b]['lektionsuebungen_mit_ziel_kandidat'] for b in '123')/sum(bd[b]['uebungen_lektionsuebung'] for b in '123'):.1f} % |")
P('| Anteil mit Schritt-Kandidat | '+' | '.join(f"{100*bd[b]['lektionsuebungen_mit_schritt_kandidat']/bd[b]['uebungen_lektionsuebung']:.1f} %" for b in '123')+f" | {100*sum(bd[b]['lektionsuebungen_mit_schritt_kandidat'] for b in '123')/sum(bd[b]['uebungen_lektionsuebung'] for b in '123'):.1f} % |")
P(f'\nStichwort-Gruppen (stichwort_gruppen.json): {len(SG)} Gruppen.\n')
P('### Prüfung gegen Eingaben (nach Neuladen der geschriebenen Dateien)\n')
for n,a,b in chk: P(f'- {n}: Eingabe/erwartet {a} / Bestand {b} {"OK" if a==b else "ABWEICHUNG"}')

# ===== 2a. Änderungen gegenüber Fassung 1
import os
DF=WORK+'/../feinarbeit1/diff_v1_v2.json'
if os.path.exists(DF):
    D=json.load(open(DF,encoding='utf-8'))
    P('\n## 1a. Änderungen gegenüber Fassung 1 (Feinarbeit 1, 11.12.2026)\n')
    P('Feld-für-Feld-Vergleich Fassung 1 (alt_v1) gegen Fassung 2 (Skript diff_v1_v2.py; vollständige Liste im Protokoll feinarbeit1_protokoll.md):\n')
    for fn,v in D['je_datei'].items(): P(f"- {fn}: {v['geaenderte_felder']} geänderte Felder, {v['neue_felder']} neue Felder, {v['entfallene_felder']} entfallene Felder, {v['neue_eintraege']} neue Einträge, {v['entfallene_eintraege']} entfallene Einträge")
    P(f"- Kennungen (W-, G-, Z-, U-, E-, S-) verschwunden: {', '.join(D['kennungen_verschwunden']) or 'keine'}; neu: {', '.join(D['kennungen_neu']) or 'keine'}")
DF3='/home/claude/skripte/feinarbeit5/diff_v2_v3.json'
if os.path.exists(DF3):
    D3=json.load(open(DF3,encoding='utf-8'))
    P('\n## 1b. Änderungen gegenüber Fassung 2 (Feinarbeit 5, 10.12.2026)\n')
    P('Feld-für-Feld-Vergleich Fassung 2 (bestand/alt_v2) gegen Fassung 3 (Skript diff_v2_v3.py; Einzelliste im Protokoll feinarbeit5_protokoll.md). Neue Felder in woerter.json: lemma_id (lernwort/kasten_stammform), kernwort_lemma_ids (Wendungen), entspricht_lemma_id (Wortangaben), gehoert_zu_positionell (alter Wert), gehoert_zu_weitere, gehoert_zu_sicherheit.\n')
    for fn,v in D3['je_datei'].items(): P(f"- {fn}: {v['geaenderte_felder']} geänderte Felder, {v['neue_felder']} neue Felder, {v['entfallene_felder']} entfallene Felder, {v['neue_eintraege']} neue Einträge, {v['entfallene_eintraege']} entfallene Einträge")
    P(f"- Kennungen verschwunden: {', '.join(D3['kennungen_verschwunden']) or 'keine'}; neu: {', '.join(D3['kennungen_neu']) or 'keine'}")
DF4='/home/claude/skripte/feinarbeit6/diff_v3_v4.json'
if os.path.exists(DF4):
    D4=json.load(open(DF4,encoding='utf-8'))
    P('\n## 1c. Änderungen gegenüber Fassung 3 (Feinarbeit 6, 11.12.2026)\n')
    P('Feld-für-Feld-Vergleich Fassung 3 (bestand/alt_v3) gegen Fassung 4 (Skript diff_v3_v4.py; Einzelliste und Belege im Protokoll feinarbeit6_protokoll.md). Inhalt: 3 Längenzeichen im Wortschatz Band 3 (fīdūcia, īgnōminia, cōnsēntiō) und 2 Grammatikstellen Band 3 (quādam L60 G2 F, fi-t L64 G1 F) nach Runde 6 am Druckbild; 9 deutsche Bedeutungen von Wendungen in Band 3 (Zuordnung am Druckbild), dazu die zugehörigen Hinweise in bemerkung_bestand. Neue Felder gibt es nicht. Geschützte Bestandsdateien (lesetexte.json, niveau_je_lektion.*, vorgriffe_pruefung.md, lesetexte_bericht.md, uebung_ziel_*, stichwort_gruppen.json) wurden nicht angefasst; lemmata.json nur an 17 protokollierten Einzelfeldern.\n')
    for fn,v in D4['je_datei'].items(): P(f"- {fn}: {v['geaenderte_felder']} geänderte Felder, {v['neue_felder']} neue Felder, {v['entfallene_felder']} entfallene Felder, {v['neue_eintraege']} neue Einträge, {v['entfallene_eintraege']} entfallene Einträge")
    P(f"- Kennungen verschwunden: {', '.join(D4['kennungen_verschwunden']) or 'keine'}; neu: {', '.join(D4['kennungen_neu']) or 'keine'}")
DF5='/home/claude/skripte/feinarbeit7/diff_v4_v5.json'
if os.path.exists(DF5):
    D5=json.load(open(DF5,encoding='utf-8'))
    P('\n## 1d. Änderungen gegenüber Fassung 4 (Feinarbeit 7, 12.12.2026)\n')
    P('Feld-für-Feld-Vergleich Fassung 4 (bestand/alt_v4) gegen Fassung 5 (Skript diff_v4_v5.py; Einzelliste mit Belegen im Protokoll feinarbeit7_protokoll.md). Inhalt: Streitfall-Runde 7 am Druckbild (streitfaelle_runde7.md), nur Grammatik-Quelldateien und davon abgeleitete Felder in lernziele.json: Längenzeichen (fīlius, videō, māgnus, ūnīus, īgnōrat/īgnōrāvit, cōnfīdere/cōnfīdō, revertī, suppliciō, Dīgnus/dīgnī), Seite L53 PFA 140 -> 141, neues Zusatzfeld seite_bis (L51 G1 F Superlativtabelle, S.136-137) an dem Schritt und seinen 3 Kann-Zielen, Vermerke (unsicher) bei L17 G2 S, L53, L66 G2 S. Ferner Ergänzungen in lesetexte.json (T-B1-L12-H, -L13-H, -L14-H, -L16-H; nicht von bauen.py erzeugt, vorher in alt_v4 gesichert). Wörter, Übungen, Einführungen, Lektionen: byte-gleich zu Fassung 4.\n')
    for fn,v in D5['je_datei'].items(): P(f"- {fn}: {v['geaenderte_felder']} geänderte Felder, {v['neue_felder']} neue Felder, {v['entfallene_felder']} entfallene Felder, {v['neue_eintraege']} neue Einträge, {v['entfallene_eintraege']} entfallene Einträge")
    P(f"- Kennungen verschwunden: {', '.join(D5['kennungen_verschwunden']) or 'keine'}; neu: {', '.join(D5['kennungen_neu']) or 'keine'}")
DF6='/home/claude/skripte/feinarbeit8/diff_v5_v6.json'
if os.path.exists(DF6):
    D6=json.load(open(DF6,encoding='utf-8'))
    P('\n## 1e. Änderungen gegenüber Fassung 5 (Feinarbeit 8, 12.12.2026)\n')
    P('Feld-für-Feld-Vergleich Fassung 5 (bestand/alt_v5) gegen Fassung 6 (Skript diff_v5_v6.py; Einzelliste mit Belegen im Protokoll feinarbeit8_protokoll.md). Inhalt: Streitfall-Runde 8 am Druckbild (streitfaelle_runde8_band1_2.md, streitfaelle_runde8_band3.md; je Stelle zwei Lesungen), nur Grammatik-Quelldateien und davon abgeleitete Felder in lernziele.json: Längenzeichen (nārrat/nārrāre, sīgnum/sīgnī, īstī/īstis, cōnspēxit, mīlle, Italiā, nisī, mīs-isse-m, rūrsus, māgnopere, cōnfīrmāvit, meminī, adeo), Zusatzfeld seite_bis (L24 G1 S, L29 G2 F, L52 G2 S, L57 G1 S) mit den zugehörigen Kann-Zielen, Vermerke (unsicher) bei L21 G2 F, L24 G1 S, L59 G2 F. Wörter, Übungen, Einführungen, Lektionen, Lesetexte, Lemmata: byte-gleich zu Fassung 5.\n')
    for fn,v in D6['je_datei'].items(): P(f"- {fn}: {v['geaenderte_felder']} geänderte Felder, {v['neue_felder']} neue Felder, {v['entfallene_felder']} entfallene Felder, {v['neue_eintraege']} neue Einträge, {v['entfallene_eintraege']} entfallene Einträge")
    P(f"- Kennungen verschwunden: {', '.join(D6['kennungen_verschwunden']) or 'keine'}; neu: {', '.join(D6['kennungen_neu']) or 'keine'}")
# ===== 2. Änderungen
P('\n## 2. Änderungen gegenüber Fassung 0\n')
P('### Neue Quellen und Zahlen\n')
for b in (1,2,3):
    a0=collections.Counter(w['art'] for w in W0 if w['band']==b); a1=collections.Counter(w['art'] for w in W if w['band']==b)
    P(f"- Wörter Band {b}: "+', '.join(f"{k} {a0.get(k,0)} -> {a1.get(k,0)}" for k in ('lernwort','wendung','kasten_stammform','wortangabe_lektuere')))
P(f"- Grammatikschritte: Band 1 {sum(1 for s in steps0 if s['band']==1)} -> {sum(1 for s in steps if s['band']==1)}, Band 2 {sum(1 for s in steps0 if s['band']==2)} -> {sum(1 for s in steps if s['band']==2)} (Basis jetzt Helferfassung, 13 Schritte nur in Helferfassung: 11 'Geschafft' + L27 'Angabe des Urhebers' + L45 'Zeitenfolge'), Band 3 {sum(1 for s in steps0 if s['band']==3)} -> {sum(1 for s in steps if s['band']==3)}")
P(f"- Kann-Aussagen: Band 1 {sum(1 for z in kann0 if z['band']==1)} -> {sum(1 for z in kann if z['band']==1)}, Band 2 {sum(1 for z in kann0 if z['band']==2)} -> {sum(1 for z in kann if z['band']==2)} (davon {sum(1 for z in kann if z['band']==2 and z['quelle']=='helfer')} helfer + {sum(1 for z in kann if z['band']==2 and z['quelle']=='chatgpt')} chatgpt), Band 3 {sum(1 for z in kann0 if z['band']==3)} -> {sum(1 for z in kann if z['band']==3)}")
P("- Band 1 Wortschatz: Quelle band1_wortschatz_v4.json. Neu belegt: art (lernwort/wendung/kasten_stammform/wortangabe_lektuere), gehoert_zu (aus gehoert_zu_pos), buch_zusatz (Spalte 'zusatz'), markierung, randverweis (nur Band 1, neues Feld), seite (Seite der Wortschatzliste je Lektion; Lektion 25: Seite der Wortangabe im Lesetext 144/146/147 laut Auftrag).")
P("- Band 1 Übungen: Quelle band1_uebungen_v2.json; thema, loesungsart, symbole sind jetzt gefüllt; dadurch erstmals Kandidaten in Band 1. Seite = uebungsseite der Quelle. Die Lesetext-Aufgaben je Lektion (Band 1) stehen nicht als Übungen, sondern als Zahl und Titel in lektionen.json (Feld lesetext), wie die unnummerierten Textaufgaben in Band 2/3.")
P("- Übungen: neues Feld art (lektionsuebung / zwischen_uebung / sach_oder_textaufgabe). Band 1 Zwischenabschnitte: 'Übungen (Üben und Vertiefen)' (5) und die Wiederholungsdoppelseite am Bandende 'Üben und Vertiefen' (1) = zwischen_uebung; Grundwissen, Zusatz, Methoden, Zusatzlesetext und die drei Einstiegs-Doppelseiten = sach_oder_textaufgabe. Band 2/3: alle Zwischenabschnitte sind Üben-und-Vertiefen-Seiten = zwischen_uebung. Zusätzliches Feld abschnitt_art.")
P("- Übungen: symbole (Text) enthält jetzt nur lernbezogene Symbole (W, W1.., G1.., G, WH..), kommagetrennt; Z, H, (L), Zauberstab, Niveau-Punkte, Flagge, Entenbild, Fragezeichen-Grafik, Rätselsymbol, Smiley und die römischen I/II/III (Band 1 L25) stehen in der Liste zusatzsymbole; der Originaltext in symbole_roh. Neu: ziel_kandidaten (nur für lektionsuebung). W/W1/W2/W3: schritt_kandidaten leer, ziel_kandidaten = Wortschatz-Ziel der Lektion; G/WH: ziel_kandidaten = alle Kann-IDs der Kandidaten-Schritte.")
P("- lernziele.json: neue Felder an Schritten: regel (wie bisher), formen, buchbeispiele, art_des_schritts, teil (F/S, zusätzlich), voraussetzungen_freitext, anzahl_kann_helfer/-chatgpt; Band 2 zusätzlich regel_zweitfassung und quelle_zweitfassung (64 Schritte). Feld 'quelle' (Dateiname in Fassung 0) heißt jetzt quelle_datei; 'quelle' an Kann-Einträgen ist helfer oder chatgpt.")
P("- Schritt-IDs 'Geschafft' lauten jetzt …-GESCHAFFT (a/b bei zwei je Lektion; Band 2: L38 a/b), auch in Band 3 (2 Schritte, vorher '…-Geschafft'); Klammerzusätze der Kennung werden für die ID weggelassen ('G2 S (Zeitenfolge)' -> G2S, bei Doppelung a/b).")
ch=[(s['id'],s['id_fassung0']) for s in steps if 'id_fassung0' in s]
P("- Geänderte Schritt-IDs gegenüber Fassung 0 (Feld id_fassung0 am Schritt): "+'; '.join(f'{a} (vorher {b})' for a,b in ch)+". Kann-IDs dieser Schritte ändern sich entsprechend (Z-…).")
P(f"- Neue Dateien: einfuehrungen.json ({len(EE)} Einführungen + {len(ES)} Einstiege), stichwort_gruppen.json ({len(SG)} Gruppen).")
P(f"- Wörter Band 2/3 sind Eintrag für Eintrag unverändert (Prüfung oben). IDs der Wörter Band 1 unverändert (gleiche Reihenfolge wie v3, Prüfung v3=v4 im Bericht der Quelle).")
P("- Nicht mehr aktuell aus Fassung 0 (erledigt): 'Band 1 Wendungen/Kasten = 0 ist Artefakt', 'Band 1 Übungen ohne thema/loesungsart/symbole', 'Band 2 formen_anzahl überall 0', 'Band 1 seite leer'.")

# ===== 3. Auffälligkeiten
P('\n## 3. Auffälligkeiten\n')
P('### Doppelte Kennungen (Suffix a/b vergeben)\n')
for z in steps:
    if z['doppelte_kennung']: P(f"- {z['id']} (Band {z['band']} L{z['lektion']}, gedruckt \"{z['schritt']}\", S. {z['seite']}, {z['titel']})")
P('\n### Lektionen ohne Grammatikschritt\n')
for x in K['lektionen']:
    if x['anzahl_grammatikschritte']==0: P(f"- Band {x['band']} Lektion {x['lektion']}")
P('\n### Schritte ohne Kann-Aussage\n')
n=0
for z in steps:
    if z['anzahl_kann']==0: P(f"- {z['id']}"); n+=1
if not n: P('- keine')
P('\n### Schritte ohne eindeutige art_des_schritts\n')
for s in steps:
    if s['art_des_schritts']=='': P(f"- {s['id']} (gedruckt \"{s['schritt']}\": S/F in einem Schritt, nicht entschieden)")
P('\n### Einführungsabschnitte ohne Schritt-Kandidat\n')
P(f"- W-/WH-Abschnitte ohne Schritt: {sum(1 for x in EE if not x['schritt_kandidaten'] and 'G' not in x['kennung'].replace('WH',''))} (reine Wortschatz-Einführungen W, W1, W2; erwartet, da es keine W-Schritte gibt)")
for x in EE:
    if not x['schritt_kandidaten'] and ('G' in x['kennung'].replace('WH','') or x['kennung'].startswith('WH')): P(f"- {x['id']} (Kennung \"{x['kennung_roh']}\"): kein Schritt dieser Lektion mit dieser Kennung")
P('\n### Übungen ohne Kandidat\n')
for b in (1,2,3):
    a=[u for u in U if u['band']==b and u['art']=='lektionsuebung']; z=[u for u in U if u['band']==b and u['art']!='lektionsuebung']
    P(f"- Band {b}: Lektionsübungen ohne Schritt-Kandidat {sum(1 for u in a if not u['schritt_kandidaten'])} von {len(a)}, ohne Ziel-Kandidat {sum(1 for u in a if not u['ziel_kandidaten'])} von {len(a)}; Zwischenabschnitt-/Sachaufgaben {len(z)} von {len(z)} ohne Kandidat (nie zugeordnet, da keine einzelne Lektion)")
def grund(u):
    lern=[t for t in u['symbole'].split(', ') if t]
    if not lern: return 'ohne lernbezogenes Symbol: Symbolfeld leer oder "-"' if u['symbole_roh'] in ('','-') else 'ohne lernbezogenes Symbol: nur Zusatzsymbole (Z/H/(L)/Zauberstab/...)'
    return 'G-/WH-Symbol, aber kein Schritt mit dieser Kennung in der Lektion'
c=collections.Counter()
for u in U:
    if u['art']=='lektionsuebung' and not u['ziel_kandidaten']: c[(u['band'],grund(u))]+=1
for (b,g),n in sorted(c.items()): P(f"- Band {b}, ohne Ziel-Kandidat nach Grund: {g}: {n}")
for u in U:
    if u['art']=='lektionsuebung' and u['symbole'] and not u['ziel_kandidaten']: P(f"  - {u['id']} (Symbol {u['symbole']}, Thema: {u['thema']}) – Lektion hat keinen passenden Schritt")
P(f"- Übungen mit Symbol G/WH und Schritt-Kandidaten in Fassung 1: {sum(1 for u in U if u['schritt_kandidaten'])}; davon mit mehr als 1 Schritt-Kandidat: {sum(1 for u in U if len(u['schritt_kandidaten'])>1)} (G1 F und G1 S usw.)")
P(f"- Symbolfelder, die nicht vollständig zerlegt werden konnten: {len(ZB['sym_ungeklaert'])}")
P("- Band 1 Lektion 25: Symbole der Quelle sind römisch I, II, III statt W/G (Quelle: unklar-Vermerk); stehen in zusatzsymbole, keine Kandidaten.")
P('\n### Stichwort-Gruppen\n')
nw=[g for g in SG if sum(1 for m in g['woerter'] if m['art']!='wendung')>1]
P(f"- {len(SG)} Gruppen (alle Arten; Normalisierung ohne Längenzeichen/Akzente, klein). Davon {len(nw)} mit mindestens zwei Nicht-Wendungs-Einträgen (Vergleichszahl Fassung 0: 125 mehrlektionig + 1 innerhalb einer Lektion, Wendungen damals ausgeschlossen), {sum(1 for g in SG if g['enthaelt_wendung'])} Gruppen enthalten eine Wendung (Feld enthaelt_wendung).")
P(f"- über mehrere Bände: {sum(1 for g in SG if len(g['baende'])>1)}; nur eine Lektion: {sum(1 for g in SG if len(g['lektionen'])==1)}; mit 3 oder mehr Einträgen: {sum(1 for g in SG if g['anzahl']>=3)}")
P("- Gleiche Schreibweise heißt nicht gleiches Wort (Homonyme/Funktionswörter: cum, ut, quī, quam, post, sōl, liber/līber, latus/lātus, occidere/occīdere, parere/pārēre ...). Es wurde nichts zusammengeführt; Entscheidung je Gruppe offen.")
P('\n### Leere Pflichtfelder\n')
for name,data,fields in (('woerter',W,['buch_latein','buch_deutsch','stichwort']),('lernziele(kann)',kann,['text','art','titel','seite','quelle']),('lernziele(schritt)',steps,['titel','seite','regel','art_des_schritts']),('uebungen',U,['taetigkeit','seite','nr','thema','loesungsart']),('einfuehrungen(einfuehrung)',EE,['eingefuehrt','methode','erkenntnis','seite'])):
    for f in fields:
        e=[x['id'] for x in data if x.get(f) in ('',None)]
        P(f"- {name}.{f}: {len(e)} leer"+(' ('+', '.join(e[:12])+(' ...' if len(e)>12 else '')+')' if e else ''))
P(f"- einfuehrungen(einstieg).thema leer: {sum(1 for x in ES if not x['thema'])}")
P('\n### Leere Felder, die im Bestand strukturell leer bleiben\n')
P(f"- woerter.seite: Band 1 = Seite der Wortschatzliste der Lektion (nicht der Zeile); Lektion 25 = Seite der Wortangabe im Lesetext. Band 2/3 = Seite der Wortschatzliste der Lektion, nicht der Zeile. Band-1-Lektion 25 hat keine Wortschatzliste (seite_wortschatzliste in lektionen.json = null).")
P(f"- woerter.buch_zusatz: Band 1 jetzt aus v4 gefüllt ({sum(1 for w in W if w['band']==1 and w['buch_zusatz'])} Zeilen); Band 2/3 nur an Stichwortzeilen, nie an Wendungen aus Zeilenumbruch.")
P(f"- woerter.randverweis: nur Band 1 vorhanden ({sum(1 for w in W if w['band']==1 and w.get('randverweis'))} Zeilen); Band 2/3 haben den Randverweis nur im Text von markierung (z. B. 'Randverweis S.nn'), nicht als eigenes Feld, nicht nachgezogen.")
P(f"- lernziele.voraussetzungen: leer bei {sum(1 for s in steps if not s['voraussetzungen'])} von {len(steps)} Schritten. voraussetzungen_freitext ist derzeit identisch mit voraussetzungen (beides unaufgelöste Freitext-Listen); Auflösung in Schritt-IDs ist nicht erfolgt.")
P(f"- Wortschatz-Ziel Lektion 25 Band 1: nicht angelegt (nur Wortangaben, keine Lernwörter).")
P(f"- Band 2: Die ChatGPT-Voraussetzungen (Text) stehen ab Fassung 2 im neuen Feld voraussetzungen_zweitfassung ({sum(1 for s in steps if 'voraussetzungen_zweitfassung' in s)} von {sum(1 for s in steps if s['band']==2)} Schritten); das Feld voraussetzungen (Freitext-Liste der Helferfassung) bleibt unverändert. Die abweichenden Titel der ChatGPT-Fassung sind nicht übernommen; ebenso regel_zweitfassung und die ergänzten Kann-Aussagen wie in Fassung 1.")
P(f"- stichwort leer ({sum(1 for w in W if not w['stichwort'])}): "+', '.join(w['id'] for w in W if not w['stichwort'])+" (bewusst leer: reiner Zusatz im Relativsatz; die übrigen Klammerfälle wurden in Fassung 3 korrigiert).")
P('\n### Weitere Auffälligkeiten der Eingaben\n')
w4=[w for w in W if w['band']==1 and w['art']=='wendung' and not w['gehoert_zu'] and not w.get('gehoert_zu_positionell')]
P(f"- Band 1 L22: {len(w4)} Wendungen ohne zugehöriges Stichwort (gehoert_zu leer, Quelle null): "+', '.join(w['id'] for w in w4)+" (nūllo modō, meī -ōrum, et … et …, ex eō tempore, dē vītā dēcēdere, in mentem venīre).")
P("- Band 1 v4: 'lacrimās tenēre' (L23) steht in der Quelle B unter iūrāre und ist dort zugeordnet; 'nūllo modō' (L22) ohne Makron in v3 (Hinweis aus dem Quellbericht, nicht geändert).")
P(f"- Unsicher-Vermerke der Helferfassung Band 2: {sum(1 for s in steps if s['band']==2 and s['unsicher'])} von {sum(1 for s in steps if s['band']==2)} Schritten; Band 1: {sum(1 for s in steps if s['band']==1 and s['unsicher'])}, Band 3: {sum(1 for s in steps if s['band']==3 and s['unsicher'])}. Wörter mit unsicher: {sum(1 for w in W if w['unsicher'])}.")
P("- Band 2 Schritte, die in der Prüfdatei G gegen H als 'nur in H' stehen (kein regel_zweitfassung): "+', '.join(s['id'] for s in steps if s['band']==2 and 'regel_zweitfassung' not in s)+".")
P("- Band 2: Kann-Aussagen von ChatGPT wurden nur bei fehlender art übernommen. Hat die Helferfassung die art bereits (auch mit anderer Aussage), bleibt nur ihre Fassung; die Unterschiede stehen in band2_grammatik_G_gegen_H.json (kann_nur_in_G/-H), nicht im Bestand.")
P("- Die Prüfdatei kennt 58 'kann_nur_in_G'-Texte, übernommen sind 55 nach der art-Regel des Auftrags. Die Zahlen sind nicht deckungsgleich, weil die Prüfdatei nach Aussage, der Auftrag nach art zählt; die 3 Differenzfälle wurden nicht einzeln nachgeprüft.")
P("- Band 2: Doppelter H-Eintrag je (Lektion, Kennung): L27 'G1 S' (Passiv / Angabe des Urhebers) und L38 'Geschafft' (ut / nē); Zuordnung zu ChatGPT über Lektion + Kennung + Titel + Seite der Prüfdatei.")
P("- Band 3 L53: 'G S/F' (ein Schritt für Satz- und Formenlehre): art_des_schritts leer, teil leer.")
P("- einfuehrungen: Kennungen mit Zusätzen werden für ID/kennung bereinigt (Klammertext), Original in kennung_roh; Band 1 L5 'W/G' kommt zweimal vor (Suffix a/b); Band 2 L48: seit Fassung 2 WH1 und WH2 (vorher WH2 und WH3 gelesen, Runde 5 am Buch bestätigt), beide mit Schritt-Kandidat.")
P('\n### Unterschiede der Feldformen zwischen den Bänden (Eingaben)\n')
for t in ['- Wortschatz Band 1 (v4): lektionen[].nr/.seite/.woerter[{pos,latein,deutsch,zusatz,art,gehoert_zu_pos,randverweis,markierung,deutsch_herkunft?}], wie Band 2/3 (die dort zusätzlich unsicher haben); Band 3 zusätzlich seitenhinweise.',
 '- Wendungen: Band 1 jetzt mit art und gehoert_zu_pos. Band 2 "\\n" (zeilengleich latein/deutsch), teils als eigene Tabellenzeile. Band 3 eingerückte Zeilen, in der Zelle auch Umbrüche innerhalb von Lemma und Übersetzung; Zeilenzahl latein/deutsch daher oft ungleich.',
 '- Kästen: Band 1 und 2 haben kasten_stammform (Band 1 laut v4); Band 3 hat keine Kasten-Markierung, daher dort keine kasten_stammform; Stammformen stehen in den Wortschatzzeilen selbst.',
 '- Markierung: Band 1 v4 "Gruppe beginnt mit Seitenverweis S.nn"/"Randverweis S.nn", Band 2 "Randverweis S.nn", Band 3 "Marginale S.nn"/"Randmarke S.nn".',
 '- Grammatik Seite: teils String ("180") statt Zahl; im Bestand reine Ziffern zu Zahl.',
 '- Grammatik voraussetzungen: Band 2 Helferfassung und Band 1/3 Listen von Freitexten (teils mit Verweisen wie "L13 G1 F"); ChatGPT-Fassung ein String.',
 '- Kennungen der Schritte: Band 1 G1..G4, G+; Band 2 zusätzlich WH, WH1, WH2, G S, Geschafft, "G2 S (Zeitenfolge)"; Band 3 zusätzlich "G S/F", WH, Geschafft, "G F" ("/" wurde zu "-", ergibt z. B. GS-F).',
 '- Übungen: Band 1 Lektionen aus band1_uebungen_v2.json (seite = uebungsseite); Band 1 Zwischenabschnitte stehen in band1_einstieg_wg.json (seiten als String z. B. "35-36"); Band 2/3 in band{N}_uebungen.json (zwischen_uebungen, seite Zahl). Band 2/3 zusätzlich unnummerierte textaufgaben (nicht als Übung übernommen; Anzahl je Lektion in lektionen.json).',
 '- symbole: Band 1 ", "-getrennt, Band 2 ", " und Leerzeichen ("W1 G1"), leere Symbole Band 2 "-", Band 3 ";" und "/" ("W/G1"), Zusätze wie "bei b", "(nur Teilaufgabe b)"; Band 3 Zwischenabschnitte enthalten Punktangaben im Symbolfeld.']: P(t)
P('\n### Nicht mechanisch ableitbar / Entscheidungen\n')
nz=[w for w in W if any('nicht eindeutig' in x for x in w['bemerkung_bestand'])]
P(f"- Band 3: {len({w['gehoert_zu'] for w in nz})} Stichwortzeilen mit Wendungen, bei denen lateinische und deutsche eingerückte Zeilenzahl verschieden ist (Rohblock der deutschen Zeilen in 'buch_deutsch_block' der ersten Wendung). Seit Fassung 4 ist die Zuordnung am Druckbild geklärt (Runde 6) und in buch_deutsch eingetragen; leer bleibt nur W-B3-L66-22 (Zusatzzeile, keine eigene Bedeutung, 'gehört im Druck zur Zeile W-B3-L66-21'): "+', '.join(sorted({w['gehoert_zu'] for w in nz})))
P("- Wendungen als eigene Tabellenzeile (Band 2/3) werden nach Markierung/Einrückung erkannt und per gehoert_zu an die vorangehende Stichwortzeile gehängt; z. B. W-B2-L29-26 'superāre (m. Abl.)\\nvī superāre' bleibt ein Eintrag, Zuordnung unsicher.")
P("- Band 3: Wendung 'quippe quī, quae, quod' + '(im Relativsatz im Konj.)' (L66) als zwei Wendungen getrennt, zweite ist Zusatz zur ersten.")
P("- stichwort: Schnitt am ersten Komma, Klammer oder Semikolon; ein am Ende stehendes Genuszeichen wird abgetrennt und in genus gesetzt. Bei Wendungen ist stichwort die Phrase bis zum ersten Komma/Klammer. Wendungen sind in stichwort_gruppen.json enthalten und über art/enthaelt_wendung filterbar.")
P("- wortart_grob: nur Verb wenn Komma und Stammformen folgen und Stichwort auf -re/-rī/-sse/-lle endet; Genus hat Vorrang (substantiv); sonst 'sonst'. Zahlen: "+', '.join(f"B{b}: verb {sum(1 for w in W if w['band']==b and w['wortart_grob']=='verb')}, substantiv {sum(1 for w in W if w['band']==b and w['wortart_grob']=='substantiv')}, sonst {sum(1 for w in W if w['band']==b and w['wortart_grob']=='sonst')}" for b in (1,2,3)))
P(f"- ergaenzt_nicht_im_buch: {sum(1 for w in W if w['ergaenzt_nicht_im_buch'])} Einträge (Band 1 Lektion 25: nūbēs, cinis, avunculus, liber; Herkunft 'ergänzt, steht nicht im Buch'); Text in 'deutsch_herkunft'.")
P("- Schritt-Kandidaten: nur exakte Übereinstimmung eines lernbezogenen Symbol-Tokens (G1, G2, G3, G4, G, WH, WH1, WH2) mit der Kennung (erstes Wort von 'schritt'). 'G' passt nur auf Schritte mit Kennung 'G'. Beim gleichen G1 in F und S werden beide Schritte genannt.")
P("- Einführungen: schritt_kandidaten = Schritte derselben Lektion, deren gedruckter Schritt gleich dem Token der Abschnittskennung ist oder mit 'Token ' beginnt; bei zusammengesetzten Kennungen ('W1/G1') je Token ('W1' ohne Schritt, 'G1' -> G1 F, G1 S). IDs: '/' wird zu '-' (E-B2-L26-W1-G1).")
P("- art_des_schritts: WH… hat Vorrang vor F/S (WH F, WH S = wiederholung); Teil F/S steht zusätzlich im Feld teil.")
P("- Band 1/3 Kann-Aussagen tragen quelle=helfer (Annahme: die Dateien band1_grammatik_*_neu.json und band3_grammatik_*_A.json sind Helferfassungen; der Auftrag nennt es nur für Band 2).")
P("- Zwischenabschnitt-Übungen: ID Band 2/3 mit Lektionsbereich aus dem Titel (Z26-30, erste Zahl-Zahl-Gruppe); Band 1 mit erster Seite des Abschnitts (U-B1-Z35-05). Kandidaten leer.")
P("- Lernziel-Felder: 'art' und 'text' gehören nur Kann-Einträgen; Schritt-Einträge tragen 'regel'. Kann-Einträge übernehmen titel/seite/voraussetzungen/formen_anzahl/art_des_schritts vom Schritt.")
P("- Lernziele-Zahl in lektionen.json = Kann-Aussagen + 1 Wortschatz-Ziel (falls vorhanden); 'lernziele_kann' zählt nur Kann.")
P("- startseite = seite_einstieg aus den einstieg_wg-Dateien (Lektionsstart); Einführungen tragen seite_wg der Lektion (Seite des W/G-Abschnitts, nicht je Abschnitt geprüft). Nicht gegen Inhaltsverzeichnis geprüft.")
P("- Nur gezählt, nicht umgebaut: Formentabellen/Stammformen im Anhang (ab Fassung 3 für alle drei Bände aus band{N}_formen_buch_konsens.json, der maßgeblichen Fassung mit den entschiedenen Streitfällen). Die Formen an den Schritten (Feld formen) sind unverändert aus den Grammatik-Dateien. Band 2 hat zusätzlich 'grundbegriffe' (38) nicht gezählt.")
P("- Zwischenabschnitte Grundwissen/Zusatz/Methoden/Zusatzlesetext/Einstiegs-Doppelseiten: nur ihre Aufgaben (sach_oder_textaufgabe) sind aufgenommen, nicht ihre Kernpunkte.")
P(f"- Übernommene 'unsicher'-Vermerke der Quelle: Wörter {sum(1 for w in W if w['unsicher'])}, Grammatikschritte {sum(1 for s in steps if s['unsicher'])}.")
open(OUT+'/BERICHT.md','w',encoding='utf-8').write('\n'.join(o)+'\n')
print('ok',len(o))
