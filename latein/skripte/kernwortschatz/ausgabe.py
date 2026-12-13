import sys; sys.path.insert(0, "/home/claude/skripte/kernwortschatz")
import json, re, pickle, unicodedata, collections, io, contextlib
BASE='/home/claude/skripte/kernwortschatz/'
P=pickle.load(open(BASE+'zwischen.pkl','rb'))
miss=pickle.load(open(BASE+'miss.pkl','rb'))
with contextlib.redirect_stdout(io.StringIO()):
    import abgleich_dcc as A
ours, idx, by_id = A.ours, A.idx, {o['lemma_id']:o for o in A.ours}
dcc, rlp, kws, ocr, cl, res = P['dcc'], P['rlp'], P['kws'], P['ocr'], P['cl'], P['res']
L=json.load(open('/home/claude/latein/bestand/lemmata.json',encoding='utf8'))['lemmata']
lid={l['lemma_id']:l for l in L}
QUELLE_DCC='DCC Latin Core Vocabulary, https://dcc.dickinson.edu/latin-core-list1 (CC BY-SA 3.0 laut https://dcc.dickinson.edu/node/3573)'

# --- Zuordnung DCC-Zeile -> unsere Lemmata (Englisch) ---
eng = {}   # lemma_id -> dict
for d in sorted(dcc, key=lambda x:x['rank']):
    if not d['treffer']: continue
    draws=set(t.strip(',;.').lower() for t in d['headword'].split())
    targets={d['treffer']}
    for c in d.get('alle_kandidaten', []):
        if draws & by_id[c]['raw'] and A.pos_ok(d['pos'], by_id[c]['wortart']): targets.add(c)
    unsicher = bool(d.get('treffer_mehrdeutig') or d.get('treffer_pos_abweichend') or d.get('alias'))
    for t in targets:
        if t in eng:
            eng[t]['weitere_dcc_raenge'].append(d['rank']); continue
        eng[t]={'rang':d['rank'],'eng':d['eng'],'head':d['headword'],'unsicher':unsicher or len(targets)>1,'weitere_dcc_raenge':[]}

def lists_for(o):
    r = {'dcc_rang': eng.get(o['lemma_id'],{}).get('rang')}
    r['rlp500_rang'] = next((h['rank'] for h in rlp if h['keys'] & o['keys']), None)
    r['kws900'] = any(h['keys'] & o['keys'] for h in kws)
    r['ocr_as'] = any((h['keys_core'] | h['keys_ext']) & o['keys'] for h in ocr)
    return r
out_l=[]
n_eng=0; n_eng_unsicher=0; n_ocr_only=0
for o in ours:
    li=lists_for(o)
    e=eng.get(o['lemma_id'])
    rec={'lemma_id':o['lemma_id'],'grundform':o['grundform'],'wortart':o['wortart'],'erste_einfuehrung':{'band':o['band'],'lektion':o['lektion']},
         'in_listen':{'DCC-1000':li['dcc_rang'],'RLP-500':li['rlp500_rang'],'KWS-900':li['kws900'],'OCR-AS':li['ocr_as']},
         'anzahl_listen':(li['dcc_rang'] is not None)+(li['rlp500_rang'] is not None)+bool(li['kws900'])+bool(li['ocr_as']),
         'englisch_vorschlag':None,'quelle':None}
    if e:
        n_eng+=1
        rec['englisch_vorschlag']=e['eng']; rec['quelle']=QUELLE_DCC+'; Zeile "'+e['head']+'", Rang '+str(e['rang'])
        rec['englisch_status']='VORSCHLAG, ungeprüft'+(' – Zuordnung unsicher (Homonym/Plural/Alias/Wortart abweichend/mehrere Lemmata je DCC-Zeile)' if e['unsicher'] else '')
        if e['weitere_dcc_raenge']: rec['weitere_dcc_raenge']=e['weitere_dcc_raenge']
        if e['unsicher']: n_eng_unsicher+=1
    elif li['ocr_as']:
        n_ocr_only+=1
        rec['hinweis']='kein DCC-Treffer; steht aber in OCR-AS-Liste (englische Bedeutung dort vorhanden, (c) OCR 2015, nicht übernommen)'
    out_l.append(rec)

# --- fehlende Kernwörter ---
def stufe(n): return 'klar (>=3 Listen)' if n>=3 else ('empfohlen (2 Listen)' if n==2 else 'Randfall (nur DCC)')
manual = {91:'bei uns nur prīmum/prīmō (Adv.) und Wendungen prīmā nocte/lūce; kein Lernwort prīmus',
 99:'bei uns stattdessen summus, suprēmus, superior, superī',
 183:'nicht im Bestand',
 221:'bei uns nur Wendung duōbus annīs post (B3 L53); kein Lernwort duo',
 312:'bei uns als Stammform coepī unter incipere (B1 L22), kein eigenes Lemma',
 204:'bei uns parvus, aber nicht parum',
 788:'bei uns relinquere, aber nicht reliquus',
 823:'bei uns nur als Stammform/PPP von regere (rēctum), kein Lernwort rēctus',
 779:'bei uns nur als Lektüre-Wortangabe (B1 L25, cinis, -eris), nicht lemmatisiert'}
fehl=[]
for d in miss:
    fehl.append({'dcc_rang':d['rank'],'wort':d['headword'],'wortart_dcc':d['pos'],'englisch_dcc':d['eng'],
      'in_listen':{'DCC-1000':d['rank'],'RLP-500':(d['in_rlp'][0] if d['in_rlp'] else None),'KWS-900':bool(d['in_kws']),'OCR-AS':bool(d['in_ocr'])},
      'anzahl_listen':d['n_listen'],'einstufung':stufe(d['n_listen']),
      'hinweis_bei_uns':manual.get(d['rank'], d.get('hinweis','') or 'nichts Verwandtes gefunden'),
      'handpruefung_rang_bis_150': (d['rank']<=150) or None})
extra=[]
for c in cl:
    extra.append({'woerter_je_liste':c['heads'],'anzahl_listen':len(c['listen']),'einstufung':stufe(len(c['listen'])),'rlp_rang':c.get('rank_rlp')})
extra.sort(key=lambda x:(-x['anzahl_listen'], x['rlp_rang'] or 9999))

quellen=[
 {'kurz':'DCC-1000','name':'Dickinson College Commentaries, Latin Core Vocabulary','url':'https://dcc.dickinson.edu/latin-core-list1','umfang_gelesen':f'{len(dcc)} Zeilen (Rang 1-997; Rang 12 nicht auffindbar, Rang 280 doppelt: quisquam und vērō)','status':'[ABGERUFEN]','entstehung':'Häufigkeitsränge aus LASLA Dictionnaire fréquentiel (ca. 794.662 Wortformen, 13.077 Lemmata); Diederich 1939 als Lemma-Leitfaden; Definitionen nach Lodge 1922 und OLD (https://dcc.dickinson.edu/node/3573)','rechte':'CC BY-SA 3.0 laut https://dcc.dickinson.edu/node/3573; Bitte um Mitteilung der Nutzung','bedeutungen':'Englisch ja, Deutsch nein'},
 {'kurz':'RLP-500','name':'Die häufigsten 500 lateinischen Wörter (Bildungsserver Rheinland-Pfalz, Kim Barkowski 2018)','url':'https://bildung.rlp.de/fileadmin/user_upload/gymnasium.bildung.rlp.de/Downloads/Latein/Latein_haeufigste_500_2018-11-19.pdf','umfang_gelesen':'500 von 500 Stichwörtern (nur Lemma, keine Bedeutungen übernommen)','status':'[ABGERUFEN] (PDF per WebFetch gelesen, nichts gespeichert)','entstehung':'Häufigkeit nach Delatte et al. 1981 (LASLA) laut Fußnote, also gleiche Häufigkeitsbasis wie DCC','rechte':'"© 2018 Kim Barkowski" laut Seite; keine Lizenz erkennbar','bedeutungen':'Deutsch ja (nicht übernommen), Englisch nein'},
 {'kurz':'KWS-900','name':'Kieler Wortschatz (900er-Liste), Jesper/Kunz/Horstmann','url':'https://fachportal.lernnetz.de/files/Inhalte%20der%20Unterrichtsf%C3%A4cher/Latein/Grundlagendokumente/KWS%20900.pdf','umfang_gelesen':'900 von 900 Einträgen (nur Lemma), alphabetisch','status':'[ABGERUFEN] (PDF per WebFetch)','entstehung':'Auswahlgrundlage im Dokument nicht angegeben [NICHT GEFUNDEN]','rechte':'"© Jesper / Kunz / Horstmann" laut Dokument; keine Lizenz erkennbar','bedeutungen':'Deutsch ja (nicht übernommen)'},
 {'kurz':'OCR-AS','name':'OCR AS Level Latin H043/01 Defined Vocabulary List (2015), gehostet bei Cambridge Classics','url':'https://www.classics.cam.ac.uk/files/media/as_latin-defined-vocabulary-list.pdf','umfang_gelesen':f'{len(ocr)} verschiedene Stichwörter erfasst (Dokument nennt laut Cambridge-Seite 799 Wörter; Zählweise bei Phrasen/Homographen abweichend)','status':'[ABGERUFEN] (PDF per WebFetch), Stichwörter erfasst, englische Bedeutungen nicht übernommen','entstehung':'Prüfungs-Pflichtwortschatz des englischen Examens (kuratiert, keine Frequenzliste)','rechte':'"© OCR 2015" laut Dokument','bedeutungen':'Englisch ja (nicht übernommen)'},
]
nicht_nutzbar=[
 {'quelle':'Grundwortschatz Latein Baden-Württemberg (Landesbildungsserver, latein-bw.de)','status':'[SNIPPET] – WebFetch für schule-bw.de gesperrt (SITE_BLOCKED); Kapitel liegen als HTML/Word/PDF-Download vor','was_belegt':'thematisch geordnet, Kapitel von 12 bis 53 Wörtern (z. B. 6.1 Bewegung 53 Wörter), mit deutschen Bedeutungen; eine Seite des Portals trägt laut Suchtreffer "CC BY 4.0" (Schaubilder-Seite, nicht sicher für die Wortlisten)','gesamtumfang':'[NICHT GEFUNDEN]'},
 {'quelle':'CALLIDUS, HU Berlin','status':'[SNIPPET], Seite hinter Bot-Prüfung','was_belegt':'Basiswortschatz 1248 Wörter für 83 % Textabdeckung aus 7154 Lemmata (Suchtreffer); Liste nicht gelesen'},
 {'quelle':'Diederich 1939, 300 häufigste Wörter','status':'nur per Download/Scan (https://users.drew.edu/jmuccigr/latin/diederich: zwei PDF-Scans) – nicht heruntergeladen'},
 {'quelle':'Perseus Atlas Lemma List Latin','url':'https://atlas.perseus.tufts.edu/lemmas/?lang=lat','status':'[ABGERUFEN] nur Seite 1 von 13.759 (20 Zeilen mit Vorkommenszahlen, enthält Satzzeichen); keine Lizenz auf der Seite; Korpus nicht benannt; keine Bedeutungen; Blättern nicht nutzbar -> nicht ausgewertet'},
 {'quelle':'Wiktionary Frequency lists / Latein','status':'[NICHT GEFUNDEN] – keine Latein-Lemma-Häufigkeitsliste gefunden'},
 {'quelle':'Freund/Schröttel/Thier, 1000 häufigste Wörter (Query-Corpus), Heidelberg Forum Classicum','status':'[SNIPPET] – Liste nicht gefunden'},
 {'quelle':'Bamberger Wortschatz / adeo (C.C.Buchner)','status':'[SNIPPET] Nur belegt: ein Schülerzitat im Forum-Classicum-Artikel (journals.ub.uni-heidelberg.de/index.php/fc/article/view/37914/31580) nennt für das Wörterbuch "Grundwortschatz Adeo", dass die 500 häufigsten Wörter blau markiert seien. Umfang und Aufbau darüber hinaus [NICHT GEFUNDEN]; keine Liste übernommen.'},
]

# --- Abdeckung ---
def pct(a,b): return f'{100*a/b:.1f} %'
def cov_rows(cov, label, keys):
    lines=[]
    for n in keys:
        c=cov[n] if n in cov else cov[str(n)]
        t=c['eintraege_gelesen']
        lines.append(f"| {label} Rang ≤ {n} | {t} | {c['band1']} ({pct(c['band1'],t)}) | {c['band2']} ({pct(c['band2'],t)}) | {c['band3']} ({pct(c['band3'],t)}) |")
    return lines
cd=res['cov_dcc']
late=res['late']
late300=[x for x in res['late_all'] if x[2]==3]
miss_top150=[ (d['rank'],d['headword'].split()[0]) for d in dcc if d['treffer'] is None and d['rank']<=150]
# Beispiele 3c
no_list=[by_id[i] for i in P['no_list']]
import random
ex=[]
for b,k in ((1,14),(2,13),(3,13)):
    sub=[o for o in no_list if o['band']==b]
    step=max(1,len(sub)//k)
    ex+= [sub[i] for i in range(0,len(sub),step)][:k]
cnt_nl=res['cnt_no_list']; cnt_nd=res['cnt_no_dcc']; cnt_all=res['cnt_all']

md=[]
A_=md.append
A_('# Wortschatz-Abgleich: Adeamus! Ausgabe C (Band 1-3) gegen frei lesbare Kernwortlisten')
A_('Stand 11.12.2026. Helfer-Ergebnis, ungeprüft. Alle Zahlen stammen aus den Skripten in `/home/claude/skripte/kernwortschatz/` (`abgleich_dcc.py`, `abgleich2.py`, `abgleich3.py`, `ausgabe.py`). Unsere Daten: `/home/claude/latein/bestand/lemmata.json` (1272 Lemmata), nur gelesen.')
A_('')
A_('## 1. Quellenübersicht')
A_('Kennzeichnung: [ABGERUFEN] = Seite per WebFetch gelesen, [SNIPPET] = nur Suchtreffer-Text, [NICHT GEFUNDEN].')
A_('')
A_('| Kürzel | Quelle (URL) | Umfang gelesen | Entstehung | Rechtehinweis laut Seite | Bedeutungen |')
A_('|---|---|---|---|---|---|')
for q in quellen:
    A_(f"| {q['kurz']} | {q['name']}<br>{q['url']}<br>{q['status']} | {q['umfang_gelesen']} | {q['entstehung']} | {q['rechte']} | {q['bedeutungen']} |")
A_('')
A_('**Nicht oder nur teilweise nutzbar:**')
for n in nicht_nutzbar:
    A_(f"- {n['quelle']}: {n['status']}" + (f" – {n['was_belegt']}" if 'was_belegt' in n else '') + (f" Gesamtumfang {n['gesamtumfang']}." if 'gesamtumfang' in n else ''))
A_('')
A_('**Ehrliche Einschränkungen zum Lesen:**')
A_('- WebFetch liefert keinen Rohtext, sondern die Wiedergabe durch ein kleines Modell. Die DCC-Tabelle (ca. 553.000 Zeichen) habe ich in 6 Abschnitten gelesen und von Hand in `dcc_roh.tsv` übertragen; Tippfehler sind möglich. Die Randzeilen zwischen den Abschnitten habe ich nachgeholt (cōnsilium 217, fundō 523, multitūdō 733, terra 70, vīcīnus 940). Rang 12 habe ich nicht gefunden (auch gezielte Suche ohne Treffer).')
A_('- Für RLP-500, KWS-900 und OCR-AS verweigerte das Lesewerkzeug die vollständige Wiedergabe mit Bedeutungen (Urheberrechtsvermerk). Ich habe daher nur die Stichwörter (Lemma bzw. Rang+Lemma) übernommen und keine Bedeutungen. Das ist ein Abgleich von Wortlisten (Fakten), keine Übernahme der Listen in die App.')
A_('- **Unabhängigkeit:** DCC und RLP-500 beruhen beide auf LASLA-Häufigkeiten (RLP nennt Delatte 1981). Streng gerechnet sind das also zwei Quellen mit gleicher Häufigkeitsbasis. KWS-900 (Basis unbekannt) und OCR-AS (Prüfungsliste) sind eigenständige Zusammenstellungen. Die RLP-Liste endet bei Rang 500; ein Fehlen dort sagt für Wörter jenseits von etwa Rang 500 nichts.')
A_('')
A_('## 2. Abdeckung (Tabelle 3b)')
A_('Eine Kernliste-Zeile gilt als "bekannt", wenn ein Adeamus-Lemma mit gleichem Stichwort (ohne Längenzeichen, u/v, i/j gleich; Verben über Infinitiv und 1. Sg.) bis einschließlich dieses Bandes eingeführt wurde (kumuliert, `erste_einfuehrung`). Nenner = tatsächlich gelesene Zeilen.')
A_('')
A_('| Teilmenge | Zeilen | Ende Band 1 | Ende Band 2 | Ende Band 3 |')
A_('|---|---|---|---|---|')
for l in cov_rows(cd,'DCC',[100,200,300,500,1000]): A_(l)
for l in cov_rows(res['cov_rlp'],'RLP-500',[100,300,500]): A_(l)
for l in cov_rows(res['cov_kws'],'KWS-900 gesamt',[1]): A_(l)
for l in cov_rows(res['cov_ocr'],'OCR-AS gesamt',[1]): A_(l)
A_('')
A_('(DCC "Rang ≤ 100" hat 99 Zeilen, weil Rang 12 fehlt; "Rang ≤ 1000" = alle 997 gelesenen Zeilen.)')
A_(f"Nicht in Adeamus (alle drei Bände): DCC {len([d for d in dcc if d['treffer'] is None])} von {len(dcc)} Zeilen; RLP-500 {len(res['miss_rlp'])} von 500; KWS-900 {len(res['miss_kws'])} von 900; OCR-AS {len(res['miss_ocr'])} von {len(ocr)}.")
A_('')
A_('## 3. Kernwörter, die in Adeamus fehlen (Tabelle 3a)')
A_(f"Vollständige Liste mit allen Feldern in der JSON-Datei (`fehlende_kernwoerter`, {len(fehl)} DCC-Zeilen, sortiert nach Listenzahl, dann Rang). Einstufung: klar = in ≥ 3 der 4 Listen, empfohlen = in 2 Listen, Randfall = nur in DCC. Wegen des Grundsatzes »im Zweifel mehr Wörter« sind klar + empfohlen die Kandidaten.")
cnt=collections.Counter(f['einstufung'] for f in fehl)
A_(f"Verteilung: klar {cnt['klar (>=3 Listen)']}, empfohlen {cnt['empfohlen (2 Listen)']}, Randfall {cnt['Randfall (nur DCC)']}. Zusätzlich {len(extra)} Wörter, die nicht in DCC stehen, aber in RLP/KWS/OCR und bei uns fehlen (davon {sum(1 for e in extra if e['anzahl_listen']>=2)} in 2 Listen).")
A_('')
A_('| Listen | DCC-Rang | Wort | Wortart | Englisch (DCC) | RLP | KWS | OCR | Hinweis bei uns |')
A_('|---|---|---|---|---|---|---|---|---|')
for f in fehl[:60]:
    il=f['in_listen']
    A_(f"| {f['anzahl_listen']} | {f['dcc_rang']} | {f['wort'].split(',')[0][:34]} | {f['wortart_dcc'].split(':')[0]} | {f['englisch_dcc'][:40]} | {il['RLP-500'] or ''} | {'x' if il['KWS-900'] else ''} | {'x' if il['OCR-AS'] else ''} | {f['hinweis_bei_uns'][:90]} |")
A_('')
A_('**Von Hand geprüft: Rang 1-150.** Unter den ersten 150 DCC-Zeilen fehlen scheinbar nur ' + ', '.join(f'{w} ({r})' for r,w in miss_top150) + '. Beide sind echte Lücken (siehe Hinweis in der JSON; prīmus steht nur als Adverb prīmum/prīmō und in Wendungen). Alle übrigen 147 Treffer habe ich einzeln durchgesehen. Zuordnungen mit Besonderheiten: sum→esse, possum→posse, eō→īre, volō→velle, nec/neque und ac/atque je ein Lemma bei uns, sui→sē, multus→multī (Plural-Eintrag), deus (DCC-Zeile "deus; dea") trifft deus und dea, hic/hīc und cum/ut/nē/quō/ubī sind bei uns als Homonym-Paare getrennt geführt. Rang 12 ist in der gelesenen Tabelle nicht vorhanden, daher nicht prüfbar.')
A_('')
A_('Weitere scheinbare Fehltreffer, die durch Handprüfung zu echten Treffern wurden (Ableitung/Plural/Nebenform bei uns): parēns→parentēs, īnferus→īnferī, aedēs→aedis, castrum→castra, multus→multī, cūnctus→cūnctī, cēterus→cēterī, plērus→plērīque, inquam (Sammeleintrag inquam/inquīs/inquit).')
A_('')
A_('## 4. Adeamus-Wörter ohne Kernlisten-Treffer (Tabelle 3c)')
A_('Gemeint: Lemma steht in keiner der vier Listen (großzügig gezählt: jeder Schlüsseltreffer in RLP/KWS/OCR zählt).')
A_('')
A_('| | Band 1 | Band 2 | Band 3 | gesamt |')
A_('|---|---|---|---|---|')
A_(f"| Lemmata neu eingeführt | {cnt_all[1]} | {cnt_all[2]} | {cnt_all[3]} | {sum(cnt_all.values())} |")
A_(f"| nicht in DCC-1000 | {cnt_nd[1]} | {cnt_nd[2]} | {cnt_nd[3]} | {sum(cnt_nd.values())} |")
A_(f"| in keiner der 4 Listen | {cnt_nl[1]} | {cnt_nl[2]} | {cnt_nl[3]} | {sum(cnt_nl.values())} |")
A_('')
A_('40 Beispiele (gleichmäßig aus der Liste gezogen, 14/13/13 je Band): ' + '; '.join(f"{o['grundform']} (B{o['band']} L{o['lektion']}, {o['deutsch'][0][:25] if o['deutsch'] else ''})" for o in ex))
A_('')
A_('## 5. Reihenfolge: sehr häufige Wörter, die Adeamus erst spät bringt (Tabelle 3d)')
A_('Rang ≤ 200 und erst in Band 3 eingeführt (9 Wörter): ' + '; '.join(f"{w} (DCC {r}, B3 L{l})" for r,w,_,l in late) + '.')
A_('Bis Rang 200 sind es in Band 2 eingeführt: ' + str(len(res['late_b2'])) + ' Wörter (Rest Band 1 oder fehlend).')
A_('Rang 201-300 erst in Band 3: ' + '; '.join(f"{w} ({r})" for r,w,b,l in [x for x in late300 if x[0]>200]) + '.')
A_('')
A_('## 6. Englische Bedeutungen (Aufgabe 4)')
A_(f"- Die DCC-Liste liefert für **{n_eng} von 1272** Lemmata eine englische Bedeutung (davon {n_eng_unsicher} mit unsicherer Zuordnung: Homonym, Plural-/Nebenform, abweichende Wortart oder mehrere Lemmata je DCC-Zeile). Eingetragen als `englisch_vorschlag` + `quelle` in der JSON, Status »VORSCHLAG, ungeprüft«.")
A_(f"- Lizenz: CC BY-SA 3.0 laut DCC (node/3573). Für die App hieße das Namensnennung und Weitergabe unter gleicher Lizenz; das ist eine Rechtsfrage, die ich nicht bewerte.")
A_(f"- Für weitere {n_ocr_only} Lemmata gibt es keinen DCC-Treffer, aber einen OCR-AS-Eintrag (englisch dort vorhanden, aber © OCR 2015, nicht übernommen). Rest ohne englische Quelle in dieser Arbeit: {1272-n_eng} Lemmata.")
A_('- **Mögliche Quellen für den Rest (nur genannt, nicht massenhaft abgerufen):** Wiktionary (en.wiktionary.org), Lewis & Short und Elementary Lewis über Perseus bzw. Logeion (https://logeion.uchicago.edu). Rechtehinweise dieser Seiten habe ich nicht abgerufen; vor einer Nutzung auf den Zielseiten prüfen.')
A_('')
A_('## 7. Kurzfazit')
A_('**Fakten**')
c3=cd[300]; c5=cd[500]; c10=cd[1000]
A_(f"- Ende Band 3 kennt ein Kind von den DCC-Rängen ≤ 300 {pct(c3['band3'],c3['eintraege_gelesen'])}, ≤ 500 {pct(c5['band3'],c5['eintraege_gelesen'])}, gesamt (997 Zeilen) {pct(c10['band3'],c10['eintraege_gelesen'])}. Bei RLP-500: {pct(res['cov_rlp'][500]['band3'],500)}.")
A_(f"- {len([d for d in dcc if d['treffer'] is None])} DCC-Zeilen fehlen in Adeamus; {cnt['klar (>=3 Listen)']} davon stehen in ≥ 3 Listen, {cnt['empfohlen (2 Listen)']} in 2 Listen.")
A_(f"- Die größten Lücken bei häufigen Wörtern: prīmus (Rang 91), duo (221), silva (234), simul (274), pereō (268), mūnus (276), prior (526), interficiō (699). Von den Rängen ≤ 150 fehlen nur prīmus und superus.")
A_(f"- {sum(cnt_nl.values())} von 1272 Adeamus-Lemmata stehen in keiner der vier Listen.")
A_(f"- Neun Wörter mit Rang ≤ 200 führt Adeamus erst in Band 3 ein (u. a. aliquis, sequor, quīdam, patior, fīō).")
A_('**Einschätzung (meine, nicht belegt)**')
A_('- Als Kern für Klasse 6-8 reicht der Adeamus-Wortschatz gut: die Abdeckung der 500 häufigsten Wörter liegt am Ende von Band 3 bei etwa 94-95 %.')
A_(('- Für Lektüre in Klasse 9/10 ist er als alleinige Basis zu schmal: im Bereich Rang 501-997 fehlen laut Abgleich {} von {} Zeilen ({}). Dort liegen viele Prosa-Wörter (cohors, praetor, frūmentum, reliquus, comparō, sīcut, rūs, interficiō), die in Caesar/Cicero-Texten vorkommen. Ein Zusatzmodul mit den Wörtern aus ≥ 2 Listen (siehe JSON) wäre eine vertretbare Ergänzung.').format((997-500)-(cd[1000]['band3']-cd[500]['band3']),997-500,pct((997-500)-(cd[1000]['band3']-cd[500]['band3']),997-500)))
A_('- Vermutung: DCC enthält viele Dichter-Wörter, (nicht belegt; die Wörter wirken poetisch, z. B. aequor, aethēr, amnis, tellus, vātēs, arvum); diese Wörter würde ich bei einem Prosa-Lernweg nachrangig behandeln, auch wenn sie in DCC hoch stehen. Das ist ein fachliches Urteil und nicht aus den Listen ablesbar.')
A_('- Die Abdeckungsprozente sind Mindestwerte der Passung, kein Maß für Textverständnis; sie sagen nichts darüber, wie sicher ein Wort tatsächlich sitzt.')
A_('')
A_('## 8. Was nicht ging / offen')
A_('- BW-Grundwortschatz (WebFetch gesperrt), CALLIDUS (Bot-Prüfung), Diederich-300 (nur Scans), Perseus-Lemmaliste (nur Seite 1), Wiktionary (keine Latein-Frequenzliste), Bamberger Wortschatz (nur Schülerzitat im Snippet) wurden nicht ausgewertet.')
A_('- Rang 12 der DCC-Tabelle fehlt in meiner Übertragung; ein Doppelrang 280 (quisquam/vērō) kann ein Lesefehler oder ein Fehler der Quelle sein.')
A_('- Der Abgleich ist stichwortbasiert. Bedeutungsunterschiede bei Homonymen und Wortart-Abweichungen (17 DCC-Zeilen mit abweichender Wortart, 35 mehrdeutige Treffer) sind nur markiert, nicht jeweils im Buch geprüft. Die Lemma-Zuordnung in `lemmata.json` ist selbst eine Helferarbeit (laut ihrem Bericht nicht gegen das gedruckte Buch geprüft).')
open('/home/claude/latein/plan/wortschatz_abgleich_kernlisten.md','w',encoding='utf8').write('\n'.join(md)+'\n')

js={'stand':'11.12.2026','status':'VORSCHLAG, ungeprüft','quellen':quellen,'nicht_nutzbare_quellen':nicht_nutzbar,
    'abdeckung':{'dcc':res['cov_dcc'],'rlp500':res['cov_rlp'],'kws900':res['cov_kws'],'ocr_as':res['cov_ocr']},
    'fehlende_kernwoerter':fehl,'fehlend_nur_in_anderen_listen':extra,
    'adeamus_lemmata':out_l,
    'zahlen':{'lemmata':len(ours),'mit_englisch_vorschlag_dcc':n_eng,'davon_unsichere_zuordnung':n_eng_unsicher,'ohne_dcc_aber_ocr':n_ocr_only,'in_keiner_liste':sum(cnt_nl.values())}}
json.dump(js,open('/home/claude/latein/plan/wortschatz_abgleich_kernlisten.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(n_eng,n_eng_unsicher,n_ocr_only,len(fehl),len(extra),cnt,sum(1 for e in extra if e['anzahl_listen']>=2))
