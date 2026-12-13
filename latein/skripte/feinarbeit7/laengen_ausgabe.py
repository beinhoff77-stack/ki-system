# Teil B Ausgabe: streitfaelle_runde8_offen.md/.json. python3 -I
import sys; sys.path.insert(0,'/home/claude/skripte/feinarbeit7')
from laengen_bericht import *
import datetime
R,st,G,recs,hits=lauf(); rows=gruppieren(hits); S,forms,unp=statistik(recs)
# Recall-Test an Altstand
R0,st0,G0,recs0,hits0=lauf('.vor_feinarbeit7'); rows0=gruppieren(hits0)
KNOWN=[('G-B1-L12-G2F','filius',3),('G-B1-L15-G2F','vidēō',1),('G-B1-L17-G2S','magnus',1),('G-B1-L19-G2F','ūnius',3),('G-B3-L54-G3S','ignōrat',1),('G-B3-L54-G3S','ignōrāvit',1),
       ('G-B3-L60-G1F','cōnfidere',2),('G-B3-L60-G1F','cōnfidō',1),('G-B3-L60-G1F','reverti',1),('G-B3-L60-G2F','supplicīō',1),('G-B3-L66-G2S','dignus',2)]
recall=[]; tot=0; fnd=0; fnd_f=0
for gid,w,n in KNOWN:
    rs=[r for r in rows0 if r['gid']==gid and r['wortform_ohne_trennstriche']==w]
    k=sum(r['anzahl_vorkommen'] for r in rs); tot+=n; fnd+=min(k,n)
    ef=collections.Counter(r['einschaetzung'] for r in rs)
    fnd_f+=sum(1 for r in rs if r['einschaetzung']==F)
    recall.append(dict(gid=gid,wortform=w,erwartet_stellen=n,gefunden_zeilen=len(rs),einschaetzung=dict(ef),klassen=sorted({c for r in rs for c in r['klassen']})))
# Zählungen
def cnt(rs,flt): return sum(1 for r in rs if flt(r))
tabelle={}
for b in (1,2,3):
    for kl in (1,2,3):
        for e in (F,M,E,X):
            tabelle[(b,kl,e)]=cnt(rows,lambda r:r['band']==b and kl in r['klassen'] and r['einschaetzung']==e)
fm=[r for r in rows if r['einschaetzung'] in (F,M)]
seiten_fm=sorted({(r['band'],r['seite_num']) for r in fm}); seiten_alle=sorted({(r['band'],r['seite_num']) for r in rows})
gesamt_seiten=sorted({(m['band'],m['seite_num']) for m,f,t,l in G})
def vgl(r,n=2): return '; '.join(f"{v['form']} ({v['quelle'][:70]})" for v in r['vergleich'][:n]) or '(Mustervergleich, siehe Hinweis)'
lat_total=sum(S[b]['latein_gesamt'] for b in (1,2,3)); unp_total=sum(S[b]['unprüfbar'] for b in (1,2,3))
formen_all=set().union(*[forms[b]['latein_gesamt'] for b in (1,2,3)]); unp_all=set().union(*[forms[b]['unprüfbar'] for b in (1,2,3)])
refinfo=dict(distinkte_formen_exakt=len(R.exact),distinkte_formen_normalisiert=len(R.norm),quellen=dict(st))
js=dict(stand='12.12.2026',zweck='Längenzeichen-Abgleich Grammatik gegen geprüften Wortschatz und Anhänge; nichts eingearbeitet',
        referenz=refinfo,pruefumfang={str(b):{k:v for k,v in S[b].items()} for b in (1,2,3)},
        pruefumfang_distinkt={str(b):{k:len(v) for k,v in forms[b].items()} for b in (1,2,3)},
        gesamt=dict(latein_vorkommen=lat_total,latein_distinkt=len(formen_all),unpruefbar_vorkommen=unp_total,unpruefbar_distinkt=len(unp_all)),
        verdacht_tabelle=[dict(band=b,klasse=kl,einschaetzung=e,zeilen=v) for (b,kl,e),v in sorted(tabelle.items()) if v],
        seiten=dict(grammatikseiten_gesamt=len(gesamt_seiten),mit_verdacht_fehler_oder_moeglich=len(seiten_fm),mit_irgendeiner_markierung=len(seiten_alle),liste_fehler_oder_moeglich=[dict(band=b,seite=s) for b,s in seiten_fm]),
        recall_test_altstand=dict(stellen_erwartet=tot,stellen_gefunden=fnd,davon_sehr_wahrscheinlich_fehler_zeilen=fnd_f,details=recall),
        unpruefbar_haeufigste={str(b):unp[b].most_common(60) for b in (1,2,3)},
        verdachtsfaelle=rows)
json.dump(js,open(OUTD+'/streitfaelle_runde8_offen.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
# ---------------- Markdown ----------------
o=[]; P=o.append
P('# Streitfälle Runde 8 (offen) – Längenzeichen-Abgleich der Grammatik gegen den geprüften Wortschatz (Teil B)\n')
P('Stand 12.12.2026. Skripte: /home/claude/skripte/feinarbeit7/laengen_lib.py, laengen_pruefen.py, laengen_bericht.py, handurteile.py, laengen_ausgabe.py (python3 -I). Maschinenlesbar: streitfaelle_runde8_offen.json (alle Verdachtsfälle, Prüfumfang, Recall-Test).\n')
P('**Nichts davon ist eingearbeitet.** Alle Einträge sind Hinweise für die Prüfung am Druckbild; die Grammatikdateien stehen nach Teil A (Runde 7). Einschätzung = Urteil nach Handsortierung der Trefferliste, kein Beleg.\n')
P('## 1. Zahlen\n')
P(f"**Referenzmaterial (geprüft):** woerter.json ({st['woerter']} Einträge), lemmata.json ({st['lemmata']} Lemmata, Grundform und Stammformen), Anhang band1/2/3_formen_buch_konsens.json ({st['zellen']} Tabellenzellen, {st['stamm']} Stammformen-Felder); zusammen {len(R.exact)} verschiedene Wortformen mit Zeichen ({len(R.norm)} ohne Zeichen). Zellen mit Status nur_in_A/strittig sind als schwächer gekennzeichnet, aber mitgezählt.\n")
P('**Prüfumfang Grammatik** (sechs Dateien, Felder formen, buchbeispiele_kurz[].lat, regel, titel, kann[].text; Vorkommen = einzelne Wortformen im Text, Fragmente wie "-ēbā-" und Wörter unter 3 Buchstaben ausgenommen):\n')
P('| | Band 1 | Band 2 | Band 3 | gesamt |\n|---|---|---|---|---|')
def rowp(t,key,dist=False):
    v=[(len(forms[b][key]) if dist else S[b][key]) for b in (1,2,3)]
    P(f"| {t} | "+' | '.join(str(x) for x in v)+f" | {sum(v) if not dist else len(set().union(*[forms[b][key] for b in (1,2,3)]))} |")
rowp('Lateinische Wortformen geprüft (Vorkommen)','latein_gesamt')
rowp('davon exakt mit denselben Zeichen belegt','exakt belegt')
rowp('davon Stamm (≥4 Buchstaben) belegt, Endung anders','Stamm belegt')
rowp('davon Klasse 1: gleiche Buchstaben, andere Zeichen','gleiche Buchstaben, andere Zeichen (Klasse 1)')
rowp('davon Klasse 2: Stamm gleich, andere Zeichen im Stamm','Stamm, andere Zeichen (Klasse 2)')
rowp('davon unprüfbar (kein geprüftes Gegenstück)','unprüfbar')
rowp('Verschiedene lateinische Wortformen (distinkt)','latein_gesamt',True)
rowp('davon unprüfbar (distinkt)','unprüfbar',True)
P('| nicht ausgewertet: Fließtext ohne Zeichen und ohne Treffer (überwiegend Deutsch) | '+' | '.join(str(S[b]['Fließtext ohne Zeichen/ohne Treffer (nicht auswertbar)']) for b in (1,2,3))+f" | {sum(S[b]['Fließtext ohne Zeichen/ohne Treffer (nicht auswertbar)'] for b in (1,2,3))} |")
P('| nicht ausgewertet: Wörter unter 3 Buchstaben | '+' | '.join(str(S[b]['zu_kurz (<3 Buchstaben, nicht geprüft)']) for b in (1,2,3))+f" | {sum(S[b]['zu_kurz (<3 Buchstaben, nicht geprüft)'] for b in (1,2,3))} |")
P(f"\nHinweis: Die Unprüfbaren sind überwiegend Eigennamen (Mārcus, Rūfus, Aenēās, Menelāus, Cicerō …), Fachwörter und Formen, die im Anhang nicht als Tabellenzelle stehen (z. B. Gen. Sg. von Namen). Häufigste: siehe Abschnitt 6.\n")
P('**Verdachtsfälle** (eine Zeile = Wortform an einer Fundstelle; eine Stelle kann mehreren Klassen angehören und steht dann in beiden Spalten):\n')
P('| Band | Klasse | sehr wahrscheinlich Fehler | möglich | wahrscheinlich echte Formvariante | ausgeschlossen (deutsch/Fachwort) |\n|---|---|---|---|---|---|')
for b in (1,2,3):
    for kl,nm in ((1,'1 gleiche Buchstaben'),(2,'2 Stamm'),(3,'3 Muster')):
        P(f"| {b} | {nm} | "+' | '.join(str(tabelle[(b,kl,e)]) for e in (F,M,E,X))+' |')
tot_rows={e:sum(1 for r in rows if r['einschaetzung']==e) for e in (F,M,E,X)}
P(f"| alle | Zeilen ohne Doppelzählung | {tot_rows[F]} | {tot_rows[M]} | {tot_rows[E]} | {tot_rows[X]} |")
P(f"\nBetroffene Buchseiten (Grammatikseiten insgesamt in den sechs Dateien: {len(gesamt_seiten)}): **{len(seiten_fm)} Seiten** mit Zeilen der Einschätzung \"sehr wahrscheinlich Fehler\" oder \"möglich\" ({', '.join(f'B{b} S.{s}' for b,s in seiten_fm)}); {len(seiten_alle)} Seiten mit irgendeiner Markierung (einschließlich der erklärbaren).\n")
P('## 2. Verfahren (Kurzfassung) und Güte\n')
for t in ['1. Normalisierung: Kleinschreibung, Trennstriche weg (vocāv-ī -> vocāvī), Längenzeichen/Breve entfernt für den Buchstabenvergleich.',
 '2. Klasse 1: Buchstabenfolge ohne Zeichen kommt im geprüften Material vor, die Wortform mit genau diesen Zeichen aber nicht. Nur wo die Form exakt belegt ist, gilt sie als geprüft (deshalb ist Nominativ -a gegen Ablativ -ā kein Treffer, wenn beide im Material stehen).',
 '3. Klasse 2: die Wortform beginnt mit mindestens 4 Buchstaben einer geprüften Form (Referenz höchstens 3 Buchstaben länger als der gemeinsame Anfang), die Zeichen im gemeinsamen Teil unterscheiden sich und keine Referenzform passt exakt. Maschinell als erklärbar markiert (wahrscheinlich echte Formvariante): Kürzung vor auslautendem -t/-m/-r und vor -nt/-nd/-ns, Kürzung vor Vokal, Auslautkürzung der Referenz (Nom. ōrātor gegen ōrātōrem), Unterschied nur im letzten gemeinsamen Vokal (Endung wechselt, Perfektstämme mit angehängter Endung).',
 '4. Klasse 3 (Muster): (a) Vokal vor gn ohne Längenzeichen – alle 32 geprüften Formen mit Vokal+gn tragen es; (b) langer Vokal vor Vokal, wenn diese Folge im geprüften Material nicht vorkommt; (c) Endungen/Bildungssilben aus den Anhangstabellen (Fragmente wie -ēbā-, -rīs- ergaben nur Scheintreffer – Breve ĕ, Perfektstamm rīs-, Buchstaben a-/o- –, deshalb nicht aufgeführt; Endungen mit Trennstrich innerhalb von Zellen: kein Treffer).',
 '5. Sprache: Fließtext in Erklärtexten ist größtenteils Deutsch. Wörter ohne Längenzeichen im Fließtext werden nur auf Klasse 1 geprüft (Klasse 2 nur für drei von Hand bestätigte Latein-Formen: cupite, misissem, narrat); Wörter in deutschen Anführungszeichen, mit Umlaut oder im deutschen Wortschatz des Projekts sind ausgenommen.',
 '6. Handsortierung: alle Klasse-1-Treffer, alle nicht erklärbaren Klasse-2-Treffer und alle Klasse-3-Treffer wurden einzeln gelesen (handurteile.py hält die Begründung je Wortform).']: P('- '+t)
P(f"\n**Gütetest am Altstand:** das Skript wurde auf den Stand vor Runde 7 (Dateien *.vor_feinarbeit7) angewendet. Die 17 in Runde 7 am Druckbild bestätigten Fehlerstellen in den geprüften Feldern (filius ×3, vidēō, magnus, ūnius ×3, ignōrat, ignōrāvit, cōnfidere ×2, cōnfidō, reverti, supplicīō, dignus ×2): **{fnd} von {tot} gefunden**; davon {fnd_f} Zeilen mit Einschätzung \"sehr wahrscheinlich Fehler\", der Rest \"möglich\" (Fließtext ohne Zeichen). Nicht geprüfte Feldart: dignī im Vermerk (unsicher). Falsch-Positiv-Rate lässt sich nicht beziffern, bis das Druckbild die Liste bestätigt; Erwartung: ein Teil der \"möglich\"-Zeilen sind Eigenarten des Buchs (z. B. Fachbegriffe ohne Zeichen).\n")
P('## 3. Zu prüfen am Buch: sehr wahrscheinlich Fehler und möglich (nach Band und Seite)\n')
P('Spalten: Wortform = so in der Grammatikdatei; Vergleich = geprüfte Form mit Quelle (Kennung/Datei); Kl. = Klasse; Hinweis = Begründung der Einschätzung, gegebenenfalls andere Schreibweisen derselben Buchstabenfolge in der Grammatik selbst.\n')
for b in (1,2,3):
    P(f'### Band {b}\n')
    P('| Seite | Lekt. | G-Kennung | Feld | Wortform | Vergleichsform (Quelle) | Kl. | Einschätzung | Hinweis |\n|---|---|---|---|---|---|---|---|---|')
    for r in rows:
        if r['band']!=b or r['einschaetzung'] not in (F,M): continue
        intern=''
        gi={k:c for k,c in r['grammatik_intern'].items()}
        if len(gi)>1: intern=' Grammatik intern: '+', '.join(f'{k} ×{c}' for k,c in sorted(gi.items(),key=lambda x:-x[1]))+'.'
        P(f"| {r['seite']} | {r['lektion']} | {r['gid']} | {r['feld']} | {r['wortform']}{' ×'+str(r['anzahl_vorkommen']) if r['anzahl_vorkommen']>1 else ''} | {vgl(r)} | {','.join(map(str,r['klassen']))} | {r['einschaetzung']} | {r['begruendung']}{intern} |")
    P('')
P('## 4. Als erklärbar markiert: wahrscheinlich echte Formvariante (zur Kenntnis, nach Band, Seite, Kennung)\n')
P('Je Zeile alle betroffenen Wortformen einer Kennung; Begründung nach Regel bzw. Handurteil in der JSON-Datei (Feld begruendung).\n')
for b in (1,2,3):
    P(f'### Band {b}\n'); P('| Seite | G-Kennung | Wortformen (Anzahl Stellen) | Beispiel Vergleichsform |\n|---|---|---|---|')
    g=collections.OrderedDict()
    for r in rows:
        if r['band']==b and r['einschaetzung']==E: g.setdefault((r['seite_num'],r['seite'],r['gid']),[]).append(r)
    for (sn,s,gid),rs in sorted(g.items(),key=lambda x:(x[0][0],x[0][2])):
        ws=collections.Counter(); 
        for r in rs: ws[r['wortform']]+=r['anzahl_vorkommen']
        P(f"| {s} | {gid} | "+', '.join(f"{w} ({n})" if n>1 else w for w,n in ws.items())+f" | {rs[0]['vergleich'][0]['form'] if rs[0]['vergleich'] else ''} |")
    P('')
P('## 5. Ausgeschlossen (deutsche Wörter oder Fachwörter, die zufällig wie Latein aussehen)\n')
ex=collections.Counter((r['wortform'],r['begruendung']) for r in rows if r['einschaetzung']==X)
for (w,bg),n in ex.items(): P(f'- {w} (×{n}): {bg}')
P('\n## 6. Unprüfbar: häufigste lateinische Wortformen ohne geprüftes Gegenstück\n')
for b in (1,2,3):
    P(f"- Band {b}: "+', '.join(f"{w} ({n})" for w,n in unp[b].most_common(40)))
P('\n## 7. Grenzen\n')
for t in ['Das geprüfte Material enthält selbst Uneinheitlichkeiten (z. B. cōnspexī und cōnspēxī, mīlle, inīque, italiā ohne Ī); bei solchen Fällen steht \"möglich\" und der Hinweis, dass die Vergleichsform selbst fraglich sein kann.',
 'Formen, die im Wortschatz nur als Endungsangabe stehen (dominus, -ī m), sind nicht rekonstruiert; ihre Fallformen sind nur dort prüfbar, wo der Anhang sie als Zelle führt.',
 'Fälschlich ergänzte oder fehlende Zeichen in Wortformen ohne jedes Gegenstück (Eigennamen, seltene Wörter, die nur in der Grammatik vorkommen) bleiben unentdeckt; die Liste der Unprüfbaren zeigt, wo.',
 'Die Felder voraussetzungen, unsicher, regel_alt wurden bewusst nicht geprüft (nicht verlangt).']: P('- '+t)
open(OUTD+'/streitfaelle_runde8_offen.md','w',encoding='utf-8').write('\n'.join(o)+'\n')
print(len(o),'Zeilen; Recall',fnd,tot,fnd_f,len(seiten_fm),len(seiten_alle),len(gesamt_seiten),lat_total,len(formen_all),unp_total,len(unp_all),tot_rows)
