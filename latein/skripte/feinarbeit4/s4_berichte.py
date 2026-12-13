import json, re, sys, collections, shutil
exec(open('/home/claude/skripte/feinarbeit4/s2_bauen.py').read().split("new={}")[0])
V2=json.load(open('/home/claude/skripte/feinarbeit4/arbeit/zuordnung_v2.json'))
new={z['uebung_id']:z for z in V2['zuordnungen']}
log=json.load(open('/home/claude/skripte/feinarbeit4/arbeit/log.json'))
M=json.load(open('/home/claude/skripte/feinarbeit4/arbeit/metrik.json'))
BEST='/home/claude/latein/bestand/'
short=lambda g: g.replace('Z-','',1)
def sid(i): return i.replace('U-B%d-'%U[i]['band'],'')
def covered(Z):
    s=set()
    for i,e in Z.items():
        s|=set(e['ziele_zugeordnet'])
        wb=e.get('wortschatz_bereich')
        if wb:
            for l in range(wb[0],wb[1]+1): s.add('Z-B%d-L%02d-W'%(U[i]['band'],l))
    return s
cov=covered(new); cov1=covered(old)

# ---------------- BERICHT Fassung 2 ----------------
L=[]
L.append('# Bericht Übung-Ziel-Zuordnung (Fassung 2, Nachbesserung 11.12.)\n')
nl=sum(1 for i in new if U[i]['art']=='lektionsuebung'); nz=779-nl
L.append('Einträge: 779 (Lektionsübungen %d, Zwischenübungen %d). Fassung 1 liegt unverändert in `alt_v1/uebung_ziel_zuordnung_fassung1.json` (Bericht: `alt_v1/uebung_ziel_zuordnung_bericht_fassung1.md`). Änderungsprotokoll: `uebung_ziel_nachbesserung_protokoll.md`.\n'%(nl,nz))
L.append('Neu in Fassung 2: bis zu 5 Ziele je Übung; Ziele früherer Bände/Lektionen erlaubt, spätere Lektionen nie; Sicherheit `niedrig` entfällt, stattdessen `nicht_zugeordnet` mit Feld `grund_ohne_ziel`; Feld `wortschatz_bereich` [von, bis] (Wortschatz-Ziele aller Lektionen von..bis im Band der Übung); Feld `stand` (`fassung1` / `nachbesserung_11_12`).\n')
L.append('## 1. Zahlen je Band nach Sicherheit und Quelle\n')
L.append('| Band | hoch | mittel | nicht_zugeordnet | randkennung | fachlich | gesamt |\n|---|---|---|---|---|---|---|')
for b in (1,2,3):
    es=[e for i,e in new.items() if U[i]['band']==b]
    c=collections.Counter(e['sicherheit'] for e in es); q=collections.Counter(e['quelle_zuordnung'] for e in es)
    L.append('| %d | %d | %d | %d | %d | %d | %d |'%(b,c['hoch'],c['mittel'],c['nicht_zugeordnet'],q['randkennung'],q['fachlich'],len(es)))
L.append('\n## 2. Fähigkeiten je Band\n')
fs=sorted(set(e['faehigkeit'] for e in new.values()))
L.append('| Fähigkeit | Band 1 | Band 2 | Band 3 |\n|---|---|---|---|')
for f in fs:
    L.append('| %s | %s |'%(f,' | '.join(str(sum(1 for i,e in new.items() if U[i]['band']==b and e['faehigkeit']==f)) for b in (1,2,3))))
L.append('\n## 3. Je Lektion: Ziele ohne Übung in der eigenen Lektion und Übungen ohne Zuordnung\n')
L.append('Spalte "ohne eigene Übung": Ziele der Lektion, die keine Lektionsübung der Lektion übt. Davon sind mit * die Ziele gekennzeichnet, die auch keine Zwischen-/Wiederholungsübung (auch nicht über `wortschatz_bereich`) und keine Übung einer anderen Lektion übt ("gar nicht geübt"). "Übungen ohne Zuordnung": Übungen ohne Ziel und ohne Wortschatz-Bereich (Grund in `grund_ohne_ziel`).\n')
tot_ohne=0; tot_gar=0
def ohnez(e): return not e['ziele_zugeordnet'] and not e.get('wortschatz_bereich')
for b in (1,2,3):
    L.append('### Band %d'%b)
    lekts=sorted(set(g['lektion'] for g in GOALS.values() if g['band']==b)|set(u['lektion'] for u in U.values() if u['band']==b and u['art']=='lektionsuebung'))
    for l in lekts:
        gs=[g for g in GOALS if GOALS[g]['band']==b and GOALS[g]['lektion']==l]
        own=set()
        for i,e in new.items():
            if U[i]['art']=='lektionsuebung' and U[i]['band']==b and U[i]['lektion']==l: own|=set(e['ziele_zugeordnet'])
        miss=[g for g in gs if g not in own]
        tot_ohne+=len(miss); tot_gar+=sum(1 for g in miss if g not in cov)
        ml=', '.join(short(g).replace('B%d-L%02d-'%(b,l),'')+('*' if g not in cov else '') for g in miss) or '-'
        ou=[sid(i) for i in order if U[i]['band']==b and U[i]['art']=='lektionsuebung' and U[i]['lektion']==l and ohnez(new[i])]
        L.append('- L%d: Ziele %d, ohne eigene Übung %d: %s; Übungen ohne Zuordnung (%d): %s'%(l,len(gs),len(miss),ml,len(ou),', '.join(ou) or '-'))
    zw=[sid(i) for i in order if U[i]['band']==b and U[i]['art']=='zwischen_uebung' and ohnez(new[i])]
    L.append('- Zwischenübungen ohne Zuordnung Band %d: %d: %s\n'%(b,len(zw),', '.join(zw) or '-'))
L.append('## 4. Summe\nZiele ohne Übung in der eigenen Lektion: %d von 563; davon gar nicht geübt (auch nicht anderswo): %d\n'%(tot_ohne,tot_gar))
assert tot_gar==len(M['un2']),(tot_gar,len(M['un2']))

D=M['D']
L.append('## 5. Fassung 2 gegenüber Fassung 1 (Zahlen aus `s3_pruefen.py`)\n')
L.append('### 5.1 Prüfungen\n')
for n,ok,info in M['checks']: L.append('- %s: %s'%('bestanden' if ok else 'FEHLER',n))
L.append('\n### 5.2 Diff\n')
L.append('- Geänderte Einträge: %d von 779 (unverändert %d, Stand `fassung1`).'%(D['geaendert'],779-D['geaendert']))
L.append('- Ziel-Verknüpfungen (ziele_zugeordnet): %d -> %d; hinzugefügt %d, entfernt %d (Wortschatz-Bereiche nicht mitgezählt).'%(D['verkn_alt'],D['verkn_neu'],D['hinzu'],D['weg']))
L.append('- Einträge mit `wortschatz_bereich`: %d.'%D['bereich'])
cats=collections.Counter()
for x in log: cats[(x['cat'],x['mode'])]+=1
L.append('- Einträge je Art der Änderung: '+'; '.join('%s/%s: %d'%(k[0],k[1],v) for k,v in sorted(cats.items())))
L.append('\n### 5.3 Ziele ohne jede Übung (von 563)\n')
L.append('- Vorher %d, nachher %d (Wortschatz-Bereiche zählen als geübt).'%(len(M['un1']),len(M['un2'])))
L.append('- Restliste nachher (%d): %s'%(len(M['un2']),', '.join(short(g) for g in M['un2'])))
L.append('\n### 5.4 Übungen ohne Ziel (nach Grund)\n')
L.append('| Grund | vorher | nachher |\n|---|---|---|')
gr=['kultur_oder_sachwissen','methode','freies_schreiben_sprechen','beschreibung_zu_duenn','ziel_fehlt_im_bestand','sonstiges']
L.append('| (Sicherheit "niedrig" = kein Ziel) | %d | 0 |'%sum(M['ohne1'].values()))
for g in gr: L.append('| %s | 0 | %d |'%(g,M['ohne2'].get(g,0)))
L.append('| Summe | %d | %d |'%(sum(M['ohne1'].values()),sum(M['ohne2'].values())))
L.append('\n### 5.5 Verteilung der Zahl der Ziele je Übung\n')
L.append('| Ziele | vorher | nachher |\n|---|---|---|')
for k in range(0,6): L.append('| %d | %s | %s |'%(k,M['dist1'].get(str(k),0),M['dist2'].get(str(k),0)))
L.append('\nNach Sicherheit (Fassung 2): '+', '.join('%s %d'%(k,v) for k,v in sorted(collections.Counter(e['sicherheit'] for e in new.values()).items(),reverse=True))+'. Davon mit Wortschatz-Bereich ohne Einzelziel (in Zeile "0" mitgezählt): %d.'%sum(1 for e in new.values() if e.get('wortschatz_bereich') and not e['ziele_zugeordnet']))
open(BEST+'uebung_ziel_zuordnung_bericht.md','w').write('\n'.join(L)+'\n')
shutil.copy('/home/claude/skripte/feinarbeit4/arbeit/zuordnung_v2.json',BEST+'uebung_ziel_zuordnung.json')

# ---------------- PROTOKOLL ----------------
P=[]
P.append('# Protokoll Nachbesserung Übung-Ziel-Zuordnung (Fassung 1 -> 2), Stand 11.12.\n')
P.append('Arbeitsgrundlage: Kopien der Bestandsdateien in `skripte/feinarbeit4/eingang/`. Skripte: `s1_entscheidungen.py` (alle Entscheidungen), `s2_bauen.py`, `s3_pruefen.py`, `s4_berichte.py`. Geändert im Bestand: `uebung_ziel_zuordnung.json`, `uebung_ziel_zuordnung_bericht.md` (Kopien der Fassung 1 in `alt_v1/` mit `_fassung1`).\n')
P.append('Schreibweise: Ziele ohne Präfix `Z-`; `[hoch/mittel]` = Sicherheit des Eintrags; `+W-Bereich Lx-y` = Feld `wortschatz_bereich`. "alt" und "neu" beziehen sich auf `ziele_zugeordnet`. Bei Ergänzungen (ADD) bleibt die Sicherheit des Eintrags; ist die Ergänzung unsicherer, steht `sicherheit_ergaenzung` im Eintrag. Neue Zuordnungen auf Randkennungs-Übungen behalten `quelle_zuordnung` = `randkennung`; die Ergänzungen stehen in `ergaenzte_ziele`.\n')
P.append('Regeln dieser Nachbesserung: Wortschatz-Ziele nur bei genannten Wörtern (Lektion aus `lemmata.json`, erste Einführung) oder bei Wortschatz-Wiederholung im Lektionsbereich des Abschnitts (dann `wortschatz_bereich`, Sicherheit mittel). Obergrenze der Lektion bei Zwischenübungen: höchste Lektion des Teilabschnitts nach Übungsnummer.\n')
def sect(title,items,note=None):
    P.append('## '+title+'\n')
    if note: P.append(note+'\n')
    P.append('| uebung_id | alt | neu | Grund |\n|---|---|---|---|')
    for x in items: P.append('| %s | %s | %s | %s |'%(x['id'],x['alt'],x['neu'],x['grund'].replace('|','/')))
    P.append('')
s1=[x for x in log if x['cat']=='c' and x['mode']=='set']
s2=[x for x in log if x['cat']=='c' and x['mode']=='none']
s3=[x for x in log if x['cat']=='c' and x['mode']=='add']
s4=[x for x in log if x['cat']=='d']
s5=[x for x in log if x['cat']=='e']
P.append('## 0. Zahlen\n')
P.append('Geänderte Einträge: %d (c: neu zugeordnet %d, bleibt ohne Ziel mit Grund %d, Zwischenübung ergänzt %d; d: Ergänzungen %d; e: Korrekturen %d). Verknüpfungen: +%d / -%d. Siehe Bericht Abschnitt 5.\n'%(D['geaendert'],len(s1),len(s2),len(s3),len(s4),len(s5),D['hinzu'],D['weg']))
sect('1. c) Übungen ohne Ziel (Fassung 1: "niedrig") - jetzt mit Ziel(en)',s1)
sect('2. b)/c) Übungen ohne Ziel - bleiben ohne Ziel, jetzt `nicht_zugeordnet` mit `grund_ohne_ziel`',[dict(x,neu='nicht_zugeordnet, grund_ohne_ziel=%s'%x['grund_ohne'],alt=x['alt']) for x in s2])
sect('3. c) Zwischenübungen mit Ziel - ergänzt',s3)
sect('4. d) Ergänzungen für Ziele ohne Übung (Gruppen A, B, E und Geschafft-Ziele)',s4)
sect('5. e) Korrekturen (falsche Zuordnungen, zweifelhafte Zusatzziele)',s5,'Die vier Fälle "vorhandene Zuordnung falsch" der Stichprobe stehen hier: U-B1-Z61-13, U-B2-Z40-42-01, U-B3-L68-06, U-B3-Z55-58-09. Zweifelhafte Zusatzziele, denen ich zustimme: U-B1-L08-05, U-B1-L05-11, U-B3-Z64-68-07 (entfernt) und U-B1-L03-07 (ergänzt). U-B3-Z51-54-13 (Ausweichziel ersetzt) gehört zu f).')
# d) Status der 67
P.append('## 6. d) Status der 67 Ziele ohne Übung aus der Stichprobe\n')
P.append('Ergänzt (%d): '%len([g for g in M['un1'] if g in cov]))
fr=collections.defaultdict(list)
for i,e in new.items():
    if e.get('ergaenzte_ziele'):
        for g in e['ergaenzte_ziele']:
            if g in M['un1']: fr[g].append(sid(i))
P.append('; '.join('%s <- %s'%(short(g),', '.join(v)) for g,v in sorted(fr.items()))+'\n')
GR={ # Begründung für Ablassen
'Z-B1-L01-G3S-1':'Gruppe A: U-B1-L01-03 nennt Subjekt/Prädikat bestimmen nicht (Sprechblasen übersetzen und zuordnen).',
'Z-B1-L05-G2S-3':'Gruppe A: U-B1-L05-06 ("Formen von esse bilden und übersetzen") nennt "es gibt" nicht.',
'Z-B1-L02-G+S-1':'Gruppe D: Zusatzstoff, keine Übungsbeschreibung der L2 nennt Apposition.',
'Z-B1-L02-G+S-2':'Gruppe D: wie G+S-1.',
'Z-B1-L08-G+F-1':'Gruppe D: Zusatzstoff Neutra, keine Beschreibung der L8 nennt sie.',
'Z-B1-L08-G+F-2':'Gruppe D: wie G+F-1.',
'Z-B1-L04-G2F-3':'Gruppe C: Betonung der Infinitive, in keiner Beschreibung genannt (Lautlehre).',
'Z-B1-L12-G2F-3':'Gruppe C: drei Arten des Attributs, in keiner Beschreibung genannt.',
'Z-B1-L05-G2S-1':'Gruppe E: keine Beschreibung der L5 nennt Prädikatsnomen/Apposition.',
'Z-B1-L08-G1S-2':'Gruppe E: keine Beschreibung nennt Satzglieder/Satzgliedteile.',
'Z-B1-L10-G1F-3':'Gruppe B: U-B1-L10-03 nennt nur "Personalpronomina heraussuchen", mēcum-Bildung wird nicht genannt.',
'Z-B2-L33-G1S-3':'Gruppe B: U-B2-L33-04 nennt nur Partizipien/Bezugswörter nennen und übersetzen; Relativsatz bilden wird nicht verlangt (Übersetzen mit Relativsatz ist G1S-2).',
'Z-B2-L37-G2S-3':'Gruppe B: U-B2-L37-04 nennt Subjunktionen ersetzen/ordnen, kein quod-Satz-Bilden.',
'Z-B2-L38-G2S-3':'Gruppe E: U-B2-L38-05 nennt final ut/ne, nicht nē nach Verben des Fürchtens.',
'Z-B2-L40-G2S-3':'Gruppe E: U-B2-L40-05 nennt Bestimmen/Übersetzen, kein Passiv umformen.',
'Z-B2-L44-G2S-3':'Gruppe B: U-B2-L44-05 betrifft das Lateinische (Partizipien durch nominale Ausdrücke ersetzen), die deutsche Formulierung wird nicht genannt.',
'Z-B2-L45-G1F-3':'Gruppe E: keine Beschreibung nennt mehrdeutige Formen.',
'Z-B2-L45-G2Sa-3':'Gruppe B: U-B2-L45-05 wählt unpassende Form (Erkennen), kein Nebensatztempus wählen.',
'Z-B2-L45-G2F-3':'Gruppe B: wie G2Sa-3, Beschreibung nennt Erschließen aus dem Zusammenhang nicht.',
'Z-B2-L48-WH1S-3':'Gruppe E: keine Beschreibung nennt Nebensatzanschluss wählen.',
'Z-B2-L50-WH2F-2':'Gruppe B: U-B2-L50-03/-04 bilden Adjektiv-Formen bzw. ordnen Substantive; Kasusform aus dem Stamm bilden wird nicht genannt.',
'Z-B2-L50-WH2F-3':'Gruppe E: keine Beschreibung nennt die Aufgabe des Kasus im Satz.',
'Z-B3-L54-G1F-2':'Gruppe B: U-B3-L54-03 wählt den Infinitiv aus (Erkennen); Bilden wird nicht genannt.',
'Z-B3-L57-G2F-2':'Gruppe E: keine Beschreibung nennt sī quid.',
'Z-B3-L59-G2F-2':'Gruppe E: keine Beschreibung nennt die drei Partizipien eines Deponens nennen.',
'Z-B2-L32-GESCHAFFT-1':'Gruppe C: Zusammenfassung (PC-Bonbon); keine Beschreibung der L32 nennt das Verfahren.',
'Z-B2-L34-GESCHAFFT-1':'Gruppe C: Zusammenfassung, durch G1S/G2S der L34 mitgeübt.',
'Z-B2-L37-GESCHAFFT-2':'Gruppe C: Zusammenfassung, durch die übrigen Übungen der L37 mitgeübt.',
'Z-B2-L44-GESCHAFFT-2':'Gruppe C: Zusammenfassung, durch die übrigen Übungen der L44 mitgeübt.',
'Z-B3-L63-GESCHAFFT-1':'Gruppe C: Zusammenfassung (vier Dativfunktionen), keine Beschreibung der L63 nennt sie.',
'Z-B3-L67-GESCHAFFT-1':'Gruppe C: Zusammenfassung der Konjunktiv-Funktionen, durch G1S/G2S der L67 mitgeübt.',
}
P.append('\nAbgelassen (%d), jeweils mit Begründung:\n'%len(M['un2']))
for g in M['un2']:
    assert g in GR,g
    P.append('- %s: %s'%(short(g),GR[g]))
P.append('\n## 7. e) Zweifelhafte Zusatzziele, die ich nicht geändert habe\n')
P.append('- U-B1-L12-05 (L12-G2F-2): Randkennungs-Übung, Ziele der Randkennung bleiben.\n- U-B1-L02-07 (L02-G1F-1): Beschreibung ("Küchenstreit-Text übersetzen, Textveränderung bei anderem Subjekt, Lücke ergänzen") entscheidet weder für noch gegen Vokativ; unverändert.\n- U-B2-Z26-30-12 (L30-G1F-2): PPP zu Fremdwörtern nennen setzt PPP-Bildung aus Stammformen voraus (G1F-2 nennt unregelmäßige PPP aus Stammformen); plausibel, unverändert.\n- U-B1-L03-07 (L03-G2F-2): bleibt (mehrdeutige Endungen), aber L03-G2F-1 ergänzt (siehe Abschnitt 5).\n- Fälle "meine falsch" des Prüfers (U-B1-L13-06, U-B1-L20-06, U-B1-L01-07, U-B3-L56-05): nicht angefasst; U-B1-L01-07 bleibt ohne Ziel (Grund methode).\n')
P.append('\n## 8. f) vorschlag_neue_ziele (keine Ziele erfunden)\n')
zf=[i for i,e in new.items() if e.get('grund_ohne_ziel')=='ziel_fehlt_im_bestand']
P.append('Übungen mit `grund_ohne_ziel` = ziel_fehlt_im_bestand: '+', '.join(i for i in order if i in zf)+'.\n')
P.append('| Nr | Was geübt wird | Übungen | Lektion, in die das Ziel sachlich gehört |\n|---|---|---|---|')
P.append('| 1 | Fremd-/Lehnwörter auf lateinische Wörter (Wortstamm, Präfix, PPP) zurückführen und erklären | U-B1-L25-09, U-B1-Z87-03, U-B2-Z26-30-11, U-B2-Z36-39-02 (Teil), U-B2-Z36-39-12 (Teil a), U-B3-Z51-54-08, U-B3-Z51-54-15, U-B3-Z55-58-07, U-B3-Z64-68-02 | je Band ein Ziel: B1 ab L10 (erste Fremdwort-Übungen U-B1-L10-01, U-B1-L18-02), B2 ab L26, B3 ab L51 |')
P.append('| 2 | Wortarten bestimmen und unterscheiden | U-B2-Z26-30-04, U-B1-L07-02 (dort methode), vermutlich U-B3-Z51-54-09 (dort beschreibung_zu_duenn) | B1 L7, Wiederholung B2 L26-30 |')
P.append('| 3 | Adverbien, Konjunktionen, Präpositionen den Sinnrichtungen Zeit, Ort, Grund, Art und Weise zuordnen | U-B1-Z87-12 Teil (b) (hat nur Wortschatz-Bereich) | B1 L11-15 (L24-G1S-1 liegt später, nicht zugelassen) |')
P.append('| 4 | dum mit Konjunktiv (Proviso) | U-B3-Z64-68-13 Teil (hat nur L65-G1F-1/-2 für oderint) | B3 L65-67 |')
P.append('| 5 | Relativsatz ohne Bezugswort schon in L54 (Hinweis H) | U-B3-L54-08 | B3 L54 als Vorgriff; L68-G1S-1/-2 liegen nach L54 |')
P.append('| 6 | Redewendungen, die man nicht wörtlich übersetzen kann (Sprachvergleich) | U-B1-Z87-15 (sonstiges), U-B1-Z87-11 (nur Wortschatz-Bereich) | B1 L11-15, niedrige Priorität |')
P.append('\nMeta-Hinweis: Reine Textverständnis-Übungen (Inhalt erfassen, Personen zuordnen, wahr/falsch, Zitate auswerten) haben im Bestand keine Ziel-Art; sie stehen als `sonstiges` (%d Übungen). Ob eine Ziel-Art "Textverständnis" gewünscht ist, entscheidet der Projektleiter.\n'%sum(1 for e in new.values() if e.get('grund_ohne_ziel')=='sonstiges'))
P.append('## 9. Wo ich unsicher bin\n')
P.append('- Die Übungsbeschreibungen sind knapp (Buchtext nicht vorhanden). Alle %d neuen/ergänzten Einträge der Sicherheit mittel sind Lesarten der Beschreibung, keine Buchprüfung.'%sum(1 for e in new.values() if e['stand']=='nachbesserung_11_12' and e['sicherheit']=='mittel'))
P.append('- Die "bilden"-Ziele (-3/-4: deutsche Formulierung wählen/bilden) habe ich nur ergänzt, wenn die Beschreibung eine Formulierungs-, Ergänzungs- oder Auswahlaufgabe nennt; reines "Text übersetzen" reichte nicht.')
P.append('- Wortschatz-Bereiche (%d Einträge): die Übung wiederholt erkennbar den Wortschatz des Abschnitts, die einzelnen Wörter sind nicht bekannt.'%sum(1 for e in new.values() if e.get('wortschatz_bereich')))
P.append('- U-B2-Z36-39-13 und U-B2-Z36-39-04: Kasus-/Deklinationsteil nur grob durch L26-GESCHAFFT-1 gedeckt.')
P.append('- U-B2-L45-07 (L45-G2Sa-2, G2Sb-1) und U-B3-L51-10 (L51-G1F-3): Beschreibung knapp, vertretbar, nicht belegt.')
open(BEST+'uebung_ziel_nachbesserung_protokoll.md','w').write('\n'.join(P)+'\n')
print('geschrieben')
