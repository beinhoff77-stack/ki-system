import json
R='/home/claude/ergebnisse/feinarbeit9/'
D=json.load(open('/home/claude/latein/bestand/lemmata.json'))
LID={a['lemma_id'] for a in D['lemmata']}
samp=json.load(open(R+'_wend_stichprobe.json'))
ohne=json.load(open(R+'_wend_ohne_viele.json'))
heur=json.load(open(R+'_wend_heur_alle.json'))
NOTE_Q='eigene Fachkenntnis (Lewis & Short, Wiktionary-Gebrauch, Schulwörterbuch-Praxis); online nicht nachgeprüft (Wörterbuch-Hosts gesperrt)'

# ---- 2a Homonym-Paare
paare=[
('ubi',['L-ubi-1','L-ubi-2'],'zusammenlegen','mittel','Ein Wort: ubī ist Interrogativ- und Relativadverb ("wo?", "wo, als, sobald") und Subjunktion ("sobald"). Wörterbücher führen einen Eintrag ubi (adv. und conj.). Die Trennung beruht nur auf dem Kriterium "gleiche Wortart"; Bedeutungen sind verwandt (Ort -> Zeit).'),
('hic',['L-hic-1','L-hic-2'],'Trennung richtig','mittel','hīc (Adverb, "hier", lange Silbe) und hic, haec, hoc (Demonstrativpronomen) werden in Wörterbüchern als eigene Einträge geführt; historisch Lokativ des Pronomens, aber heute eigene Lernwörter mit anderer Flexion. Für Schüler Trennung sinnvoll.'),
('parere',['L-parere-1','L-parere-2'],'Trennung richtig','hoch','pārēre (2. Konj., gehorchen) und parere/pariō (3. Konj., gebären) sind verschiedene Wörter mit verschiedenen Stammformen.'),
('post',['L-post-1','L-post-2'],'zusammenlegen','mittel','Ein Wort mit zwei Verwendungen (Präposition m. Akk. und Adverb, "danach, später"); Wörterbücher: post, adv. und praep. Gleiche Herkunft, gleiche Form; nur die Funktion unterscheidet sich. Wortart-Kriterium trennt hier ein Wort künstlich.'),
('cum',['L-cum-1','L-cum-2'],'Trennung richtig','hoch','Präposition cum (m. Abl., "mit") und Subjunktion cum (früher quom) sind verschiedene Wörter (verschiedene Herkunft). Zusammenfassung der drei Subjunktions-Zeilen unter cum-2 ist richtig.'),
('ut',['L-ut-1','L-ut-2'],'zusammenlegen','mittel','ut ist ein Wort: Adverb/Subjunktion "wie" (m. Ind.) und "dass, damit, sodass" (m. Konj.) werden in Wörterbüchern unter einem Eintrag geführt. Inkonsequent zu cum-2, wo modusabhängige Bedeutungen in einem Lemma stehen. Als Lernkarte sind zwei Einträge vertretbar.'),
('quo',['L-quo-1','L-quo-2'],'zusammenlegen (vertretbar getrennt)','niedrig','quō = Ablativ des Relativ-/Interrogativpronomens: "wohin?" und "damit umso (m. Komparativ)" sind Verwendungen desselben Wortes; Wörterbücher führen quo adv. und conj. in einem Eintrag. Wegen sehr verschiedener Funktion für Schüler getrennt noch vertretbar.'),
('causa',['L-causa-1','L-causa-2'],'zusammenlegen (als Verwendung)','mittel','causā ist der erstarrte Ablativ von causa; ein Wort, nur grammatikalisiert (Postposition m. Gen., "wegen"). Besser als Unterpunkt von causa-1 oder als Wendung; als eigene Lernkarte vertretbar.'),
('ne',['L-ne-1','L-ne-2'],'Trennung richtig','hoch','-ne (enklitische Fragepartikel) und nē (Verneinung/Subjunktion) sind verschiedene Wörter; Schreibung "ne" ist nur ohne Bindestrich/Längenzeichen gleich.'),
('occidere',['L-occidere-1','L-occidere-2'],'Trennung richtig','hoch','occīdere (ob+caedere, töten, PPP occīsum) und occidere (ob+cadere, untergehen, kein PPP) sind verschiedene Verben; nur die Perfektform occidī ist gleich.'),
('liber',['L-liber-1','L-liber-2'],'Trennung richtig','hoch','liber, librī (Buch) und līber, -a, -um (frei) sind verschiedene Wörter.'),
('latus',['L-latus-1','L-latus-2'],'Trennung richtig','hoch','lātus (breit, Adjektiv) und latus, lateris n (Seite) sind verschiedene Wörter; zugleich ist lātus PPP von ferre (anderes, eigenes Thema, nicht Lemma).'),
]
for p in paare:
    assert all(i in LID for i in p[1])
treffer=[
('L-esse','kein Homonym','hoch','est/sunt (Formeinträge) und esse/sum gehören zum selben Verb; Zusammenfassung richtig.'),
('L-curare','falsch zusammengefasst (Bedeutungen)','mittel','W-B3-L63-12 "cūrāre/dare/suscipere/trādere (m. Gerundiv) = lassen/geben/auf sich nehmen/übergeben" ist eine Sammelzeile aus vier Verben. Dem Lemma cūrāre sollte nur "lassen" (cūrāre + Gerundiv) zugeschrieben werden; "geben", "auf sich nehmen", "übergeben" gehören zu dare, suscipere, trādere und stehen derzeit als Bedeutungen von cūrāre. Kein Homonym, aber Bedeutungsfehler im Lemma.'),
('L-prodesse','kein Homonym','hoch','Zusatz "aber: prōdes (-d- nur vor Formen mit e)" ist Formhinweis, kein anderes Wort.'),
('L-praebere','kein Homonym','hoch','sē praebēre = reflexive Verwendung desselben Verbs.'),
('L-sol','kein Homonym','hoch','sōl oriēns ist Wendungs-Kasten zum selben Wort.'),
('L-cum-2','kein Homonym','hoch','Subjunktion mit modusabhängiger Bedeutung, ein Wort.'),
('L-interesse','kein Homonym (optional Untergruppe)','mittel','interesse (dazwischen sein) und unpersönliches interest (es liegt daran, m. Gen.) sind dasselbe Verb; Bedeutung weicht stark ab, eigene Untergruppe "unpersönlich" möglich.'),
('L-ferre','kein Homonym','hoch','fertur/feruntur (m. NcI) = Passiv von ferre, Sonderbedeutung "man sagt".'),
('L-aliquis','kein Homonym','hoch','aliquis (subst.) und aliquī (adj.) = ein Pronomen mit zwei Gebrauchsweisen.'),
]
extra_scan="Skript homonym_scan2.py: Gleiche (akzentfreie) Schreibung der Grundform bei getrennten Lemmata kommt nur in den 12 bekannten Paaren vor; keine weitere Lemma-ID mit Suffix -1/-2. Skript homonym_scan.py (Zeilen eines Lemmas mit abweichender Wortart, Genus, Stammform, Infinitiv oder ohne gemeinsame Bedeutungswörter): 9 Treffer, nur 1 echter Befund (curare). Grenze: Gleichklang einer Verbform mit einem Substantiv anderer Lemmata (z. B. Verbform = anderes Lemma) wird so nicht erfasst."
# ---- 2b Wendungen Stichprobe
E={ # wort_id: (urteil, kernwort_soll_zusatz, sicherheit, begruendung)
'W-B2-L37-24':('ergaenzen',['L-evenire'],'hoch','"bene ēvenit, quod": das Verb ist ēvenīre (lemma vorhanden, dessen Wendungsliste enthält die Zeile nicht); quod bleibt als Konjunktion richtig.'),
'W-B2-L36-19':('ergaenzen',['L-ducere'],'hoch','"uxōrem dūcere = heiraten": die Redewendungs-Bedeutung hängt an dūcere; bisher nur uxor zugeordnet, ducere hat die Wendung nicht.'),
'W-B3-L51-11':('ergaenzen',['L-cupido'],'mittel','"cupīdine inductus": cupīdine ist Form von cupīdō (Lemma vorhanden, ohne Wendung); inducere bleibt richtig.'),
'W-B3-L64-10':('pruefen',['L-ut-2'],'niedrig','"factum est, ut": fieri als Zuordnung vertretbar (Passiv von facere), die Konstruktion mit ut-2 fehlt; Hinweis, kein Fehler.'),
'W-B3-L67-15':('ergaenzen',['L-neque-nec'],'niedrig','"neque quisquam": Kernwort ist die Verbindung neque + quisquam; neque fehlt als Kernwort.'),
'W-B3-L67-16':('ergaenzen',['L-neque-nec'],'niedrig','"neque quicquam": wie W-B3-L67-15.'),
'W-B3-L62-05':('ergaenzen',['L-dare'],'niedrig','"operam dare": opera ist richtig, die Wendung ist zugleich eine Konstruktion von dare.'),
'W-B1-L10-04':('ergaenzen',['L-afficere'],'hoch','"poenā/poenīs afficere = bestrafen": die Wendung gehört zu afficere (Wendungsliste von afficere enthält nur W-B1-L08-14..17); poena bleibt zweites Kernwort.'),
'W-B2-L47-19':('ergaenzen',['L-afficere','L-honor'],'mittel','"honōribus afficiunt": Kernwort ultrō passt zur Beispielfunktion, die Form afficiunt (Lemma afficere) und honōribus (honor) fehlen.'),
'W-B3-L67-26':('ergaenzen',['L-latus-2'],'mittel','"In latere meō haeret": latere = Form von latus, lateris (latus-2, ohne Wendung); haerere bleibt.'),
'W-B1-L12-24':('pruefen',['L-is'],'niedrig','"ēiusmodī arma": ēiusmodī = ēius + modī; modus als Kernwort richtig, is optional.'),
'W-B3-L67-19':('ergaenzen',['L-oportet'],'mittel','"Oportet lēgem brevem esse, quō ...": Kernwort quo-2 passt zum Anschluss; oportet (Lemma vorhanden) fehlt.'),
}
sample_out=[]
for r in samp:
    ids=r['kernwort']; assert all(i in LID for i in ids)
    e=E.get(r['wort_id'])
    sample_out.append({'wort_id':r['wort_id'],'latein':r['latein'].replace('\n',' / '),'deutsch':r['deutsch'].replace('\n',' / '),
     'kernwort_ist':ids,'kernwort_in_wendung_enthalten':'ja' ,'urteil':e[0] if e else 'ok','vorschlag_zusatz':e[1] if e else [],
     'sicherheit':e[2] if e else 'hoch','begruendung':e[3] if e else 'Alle zugeordneten Kernwörter sind als Form in der Wendung enthalten, wichtigstes Kernwort vorhanden.'})
# Heuristik-Auffaellige (Stichprobe zeigt: alle 6 der Stichprobe sind Formtreffer, nur Schreibung)
heur_ausserhalb=[
 {'wort_id':'W-B2-L38-08','latein':'spem dēpōnere = die Hoffnung aufgeben','kernwort_ist':['L-spes'],'urteil':'ergaenzen','vorschlag_zusatz':['L-deponere'],'sicherheit':'hoch','begruendung':'Das Verb dēpōnere trägt die Wendungsbedeutung "aufgeben"; Lemma deponere hat keine Wendung.'},
 {'wort_id':'W-B3-L56-16','latein':'vellem/nōllem','kernwort_ist':['L-utinam'],'urteil':'ergaenzen','vorschlag_zusatz':['L-velle','L-nolle'],'sicherheit':'hoch','begruendung':'vellem/nōllem sind Formen von velle/nōlle; Kernwort utinam nur als Funktionsbezug (Wunsch). velle/nolle haben keine Wendung.'},
 {'wort_id':'W-B3-L56-17','latein':'velim/nōlim','kernwort_ist':['L-utinam'],'urteil':'ergaenzen','vorschlag_zusatz':['L-velle','L-nolle'],'sicherheit':'hoch','begruendung':'wie W-B3-L56-16.'},
 {'wort_id':'W-B3-L66-22','latein':'(im Relativsatz im Konj.)','kernwort_ist':['L-quippe'],'urteil':'kein_lateinischer_text','vorschlag_zusatz':[],'sicherheit':'hoch','begruendung':'Eintrag hat keinen lateinischen Text und keine deutsche Bedeutung, nur einen Grammatikhinweis zu quippe quī; sollte als Anmerkung zu W-B3-L66-21 geführt werden, nicht als Wendung.'},
]
ohne_vorschlag={
'W-B1-L22-18':(['L-nullus','L-modus'],'hoch','nūllō modō = Abl. von nullus + modus; beide Kernwörter.'),
'W-B1-L22-21':(['L-tempus','L-is'],'mittel','ex eō tempore: Kernwort tempus; is (eō) mit; ē/ex nur als Funktionswort, optional.'),
'W-B2-L27-11':(['L-res','L-publicus'],'hoch','rēs pūblica = feste Verbindung; beide Kernwörter. Alternative: als eigenes Lemma/Mehrwortausdruck führen (mittel).'),
'W-B2-L29-25':(['L-negare','L-auxilium'],'hoch','Beispielsatz zu negāre (+ Dat. + Akk.) "verweigern"; auxilium zweites Kernwort; ubi-2 war falsch.'),
'W-B2-L34-32':(['L-homo','L-plebs'],'hoch','homō dē plēbe; dē optional.'),
'W-B2-L36-29':(['L-dies','L-nox'],'hoch','diēs noctēsque, beide Kernwörter.'),
'W-B2-L36-30':(['L-sub','L-mons'],'hoch','sub monte = Bedeutung "am Fuß des Berges"; beide Kernwörter.'),
'W-B2-L49-26':(['L-terra','L-mare'],'hoch','terrā marīque, beide Kernwörter.'),
'W-B2-L50-18':(['L-summus','L-templum'],'hoch','in summō templō; summus trägt die Bedeutung "oben/am höchsten".'),
'W-B3-L57-29':(['L-vel','L-etiam'],'hoch','vel etiam, beide Kernwörter.'),
}
ohne_out=[]
for r in ohne:
    ids,s,b=ohne_vorschlag[r['wort_id']]; assert all(i in LID for i in ids)
    ohne_out.append({'wort_id':r['wort_id'],'latein':r['latein'],'deutsch':r['deutsch'],'kernwort_ist':[],'kernwort_soll':ids,'sicherheit':s,'begruendung':b,'hinweis':'Bestand führt sie als zuordnung=unklar (Kandidaten genannt)'})
zwei_drei=[
 {'wort_id':'W-B2-L40-17','latein':'vocāre/dīcere (m. dopp. Akk.)','kernwort_ist':['L-vocare','L-dicere'],'urteil':'ok','begruendung':'Sammelzeile aus zwei Verben, beide enthalten; Konstruktion doppelter Akkusativ.','sicherheit':'hoch'},
 {'wort_id':'W-B2-L40-18','latein':'putāre/dūcere/habēre (m. dopp. Akk.)','kernwort_ist':['L-putare','L-ducere','L-habere'],'urteil':'ok','begruendung':'drei Verben, alle enthalten; Bedeutung "halten für" gilt für jedes Verb in dieser Konstruktion.','sicherheit':'hoch'},
 {'wort_id':'W-B2-L40-19','latein':'facere/reddere (m. dopp. Akk.)','kernwort_ist':['L-facere','L-reddere'],'urteil':'ok','begruendung':'zwei Verben, beide enthalten.','sicherheit':'hoch'},
]
nok=sum(1 for s in sample_out if s['urteil']=='ok'); ng=len(sample_out)-nok
meta={'stand':'12.12.2026','status':'VORSCHLAG, nichts geändert','quelle_urteile':NOTE_Q,
 'skripte':'/home/claude/skripte/feinarbeit9/ (homonym_scan.py, homonym_scan2.py, wendungen_scan.py, build_teil2.py)',
 'zahlen':{'homonym_paare':12,'trennung_richtig':sum(p[2]=='Trennung richtig' for p in paare),'zusammenlegen_empfohlen':sum(p[2].startswith('zusammenlegen') for p in paare),
 'skript_treffer_uebersehene_homonyme':9,'davon_echter_befund':1,'wendungen_gesamt':293,'wendungen_ohne_kernwort':10,'wendungen_mit_mehr_als_3':0,'wendungen_mit_2_oder_3':3,
 'stichprobe_80_ok':nok,'stichprobe_80_befunde':ng,'stichprobe_80_fehlendes_kernwort':sum(s['urteil']=='ergaenzen' for s in sample_out),'stichprobe_80_falsch_zugeordnet':0,
 'weitere_befunde_ausserhalb_stichprobe':len(heur_ausserhalb)},
 'seed':1212}
J={'meta':meta,'homonym_paare':[{'basis':p[0],'lemma_ids':p[1],'urteil':p[2],'sicherheit':p[3],'begruendung':p[4]} for p in paare],
 'uebersehene_homonyme_skript':{'beschreibung':extra_scan,'treffer':[{'lemma_id':t[0],'urteil':t[1],'sicherheit':t[2],'begruendung':t[3]} for t in treffer]},
 'wendungen_stichprobe_80':sample_out,'wendungen_ohne_kernwort':ohne_out,'wendungen_mit_mehr_als_3_kernwoertern':[],'wendungen_mit_2_oder_3_kernwoertern':zwei_drei,
 'weitere_befunde_per_formpruefung_alle_wendungen':heur_ausserhalb,
 'hinweis_formpruefung':'wendungen_scan.py prüft für alle 280 Wendungen mit Kernwort, ob ein Wort der Wendung zum Stamm des Lemmas passt: 21 Treffer ohne Passung, davon 4 echte Befunde (s. oben), der Rest Formunterschiede (suī/suus, iūre/ius, dī/deus, domō/domus, mōre/mos, ūsuī/usus, ut āiunt/aio, ēlātus/efferre, fit/fieri, ēiusmodī/modus, lūce/lux, dīcunt/dicere ...), alle richtig zugeordnet.'}
json.dump(J,open(R+'lemma_gegenlesung.json','w'),ensure_ascii=False,indent=1)
# ---- Markdown
L=[]
L.append('# Lemma-Gegenlesung (Feinarbeit 9)\n\nStand 12.12.2026. Nur Vorschläge; `lemmata.json` und alle maßgeblichen Dateien unverändert. Urteile: eigene Fachkenntnis (Lewis & Short, Wiktionary-Praxis), online nicht nachgeprüft. Skripte: `/home/claude/skripte/feinarbeit9/`. Stichprobe seed 1212.\n')
L.append('## 1. Zahlen\n')
for k,v in meta['zahlen'].items(): L.append(f'- {k}: {v}')
L.append('\n## 2. Die 12 Homonym-Paare\n\n| Basis | Kennungen | Urteil | Sicherheit | Begründung |\n|---|---|---|---|---|')
for p in paare: L.append(f'| {p[0]} | {", ".join(p[1])} | {p[2]} | {p[3]} | {p[4]} |')
L.append('\nKonsistenzhinweis: Das Kriterium "gleiche Wortart" trennt post, ut, quo, ubi und causa künstlich; cum (Präposition/Subjunktion) wird zu Recht getrennt, weil dort zwei verschiedene Wörter vorliegen. Empfehlung: Kriterium "gleiches Wort" statt "gleiche Wortart" (Wörterbuchpraxis).\n')
L.append('## 3. Mögliche übersehene Homonyme (Skript)\n\n'+extra_scan+'\n\n| Lemma | Urteil | Sicherheit | Begründung |\n|---|---|---|---|')
for t in treffer: L.append(f'| {t[0]} | {t[1]} | {t[2]} | {t[3]} |')
L.append('\n## 4. Wendungen: Stichprobe 80 (seed 1212)\n\nBefunde (die übrigen '+str(nok)+' sind in Ordnung; vollständige Liste in der JSON):\n\n| Wort-ID | Latein | Kernwort jetzt | Vorschlag Zusatz | Sicherheit | Begründung |\n|---|---|---|---|---|---|')
for s in sample_out:
    if s['urteil']!='ok': L.append(f"| {s['wort_id']} | {s['latein']} | {', '.join(s['kernwort_ist'])} | {', '.join(s['vorschlag_zusatz'])} ({s['urteil']}) | {s['sicherheit']} | {s['begruendung']} |")
L.append('\nKein zugeordnetes Kernwort in der Stichprobe war falsch (nicht in der Wendung enthalten); Fehlerart ausschließlich "weiteres wichtiges Kernwort fehlt".\n')
L.append('## 5. Weitere Befunde aus der Formprüfung aller Wendungen\n\n| Wort-ID | Latein | Kernwort jetzt | Vorschlag Zusatz | Sicherheit | Begründung |\n|---|---|---|---|---|---|')
for s in heur_ausserhalb: L.append(f"| {s['wort_id']} | {s['latein']} | {', '.join(s['kernwort_ist'])} | {', '.join(s['vorschlag_zusatz'])} ({s['urteil']}) | {s['sicherheit']} | {s['begruendung']} |")
L.append('\n## 6. Wendungen ohne Kernwort (10)\n\n| Wort-ID | Latein | Vorschlag Kernwörter | Sicherheit | Begründung |\n|---|---|---|---|---|')
for o in ohne_out: L.append(f"| {o['wort_id']} | {o['latein']} | {', '.join(o['kernwort_soll'])} | {o['sicherheit']} | {o['begruendung']} |")
L.append('\n## 7. Wendungen mit mehr als 3 Kernwörtern\n\nKeine (Maximum 3). Mit 2 oder 3 Kernwörtern: 3 Sammelzeilen (doppelter Akkusativ), alle in Ordnung:\n')
for z in zwei_drei: L.append(f"- {z['wort_id']} {z['latein']}: {', '.join(z['kernwort_ist'])} - {z['begruendung']}")
open(R+'lemma_gegenlesung.md','w').write('\n'.join(L)+'\n')
print(meta['zahlen'])
