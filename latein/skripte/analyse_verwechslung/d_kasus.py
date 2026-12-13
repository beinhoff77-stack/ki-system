import sys, json, re, collections; sys.path.insert(0,'/home/claude/skripte/analyse_verwechslung')
from lib import *
L=lemmata(); S=stufen()
# Fakten: Fundstellen "(m. Kasus ...)" in Lernwort-Zeilen bzw. Bedeutungsangaben
fund={}
for x in L:
    c=collections.OrderedDict()
    for a in x['auftreten']:
        for m in re.findall(r'\(m\.[^)]*\)',a['buch_latein'].replace('\n',' ')):
            c.setdefault(m,(a['lektion'],'Lernwort-Zeile'))
    for b in x['bedeutungen_gesamt']:
        for m in re.findall(r'\(m\. (?:Dat|Abl|Akk|Gen)[^)]*\)',b['deutsch'].replace('\n',' ')):
            c.setdefault(m,(b['erste_nennung']['lektion'],'Bedeutungsangabe'))
    if c: fund[x['lemma_id']]=c
# Einschaetzung (handgeschrieben): Kasus je Lemma -> (Kasus-Liste, Stufe der Falle, Hinweis)
# stufe: 'stark' = Deutsch hat anderen Kasus bzw. keinen Kasus; 'leicht' = Deutsch nutzt Praeposition/Gen. altertuemlich; '' = deckungsgleich
K={
'L-gaudere':(['Abl.'],'stark','Deutsch: sich freuen ÜBER + Akk.; Latein: Ablativ der Ursache.'),
'L-effugere':(['Akk.'],'stark','Deutsch: jemandem entkommen (Dativ); Latein Akkusativ.'),
'L-fugere':(['Akk.'],'leicht','Deutsch: fliehen VOR + Dat.; Latein Akkusativ ohne Präposition.'),
'L-afficere':(['Abl.'],'','Deutsch: versehen MIT; Ablativ des Mittels passt zum „mit“.'),
'L-licet':(['Dat.'],'','Deutsch: (jemandem) erlaubt; Dativ passt. Dazu Infinitiv.'),
'L-parcere':(['Dat.'],'stark','Deutsch: jemanden schonen (Akkusativ); Latein Dativ.'),
'L-iubere':(['Akk.'],'stark','Deutsch: jemandem befehlen (Dativ); Latein Akkusativ (+ Inf./AcI).'),
'L-prohibere':(['Abl.'],'leicht','Deutsch: abhalten VON / hindern AN; Ablativ der Trennung (ā/ab fehlt!).'),
'L-praebere':(['dopp. Akk.'],'stark','Deutsch: jemandem etwas geben (Dativ); beim Sinn „sich erweisen als“ steht der doppelte Akkusativ.'),
'L-adiuvare':(['Akk.'],'stark','Deutsch: jemandem helfen (Dativ); Latein Akkusativ.'),
'L-iuvare':(['Akk.'],'stark','Deutsch: jemandem helfen (Dativ); Latein Akkusativ.'),
'L-praeterire':(['Akk.'],'','vorbeigehen an + Akk.; Akkusativ passt zu „übergehen“.'),
'L-transire':(['Akk.'],'','überqueren + Akk.; passt.'),
'L-obire':(['Akk.'],'','entgegengehen + Akk.; Deutsch Dativ „entgegen“, Akkusativ für Kinder ungewohnt.'),
'L-praeesse':(['Dat.'],'stark','Deutsch: etwas leiten (Akkusativ); Latein Dativ.'),
'L-spoliare':(['Abl.'],'stark','Deutsch: jemanden einer Sache berauben (Genitiv); Latein Ablativ der Trennung.'),
'L-temperare':(['Dat.','Akk.'],'stark','Zwei Kasus je nach Bedeutung: m. Dat. mäßigen/schonen, m. Akk. mischen/ordnen.'),
'L-complere':(['Abl.'],'','Deutsch: anfüllen MIT; passt (Ablativ des Mittels).'),
'L-praestare':(['Dat.','Abl.','Akk.'],'stark','Drei Konstruktionen: m. Dat. übertreffen (Deutsch Akkusativ), m. Abl. an etwas, m. Akk. erweisen.'),
'L-cavere':(['Akk.'],'leicht','Deutsch: sich hüten VOR + Dat.; Latein Akkusativ ohne Präposition.'),
'L-temptare':(['Akk.'],'','m. Akk. angreifen/betasten; m. Inf. versuchen.'),
'L-privare':(['Abl.'],'stark','Deutsch: jemanden einer Sache berauben (Genitiv); Latein Ablativ der Trennung.'),
'L-opus-est':(['Dat.','Abl.'],'stark','Person im Dativ, Sache im Ablativ („jemandem ist etwas nötig“); Deutsch macht die Person zum Subjekt (jemand braucht etwas).'),
'L-interesse':(['Dat.','Gen.'],'stark','Zwei Bedeutungen, zwei Kasus: m. Dat. dazwischen sein/teilnehmen; m. Gen. es ist wichtig für (Person im Genitiv).'),
'L-persuadere':(['Dat.'],'stark','Deutsch: jemanden überreden/überzeugen (Akkusativ); Latein Dativ.'),
'L-consulere':(['Dat.','Akk.'],'stark','Zwei Kasus je nach Bedeutung: m. Dat. sorgen für, m. Akk. um Rat fragen.'),
'L-prospicere':(['Dat.','Akk.'],'stark','Zwei Kasus je nach Bedeutung: m. Dat. sorgen für, m. Akk. vorhersehen.'),
'L-providere':(['Dat.','Akk.'],'stark','Zwei Kasus je nach Bedeutung: m. Dat. sorgen für, m. Akk. vorhersehen.'),
'L-superesse':(['Dat.'],'stark','Deutsch: jemanden überleben (Akkusativ); Latein Dativ.'),
'L-cupidus':(['Gen.'],'leicht','Deutsch: begierig NACH + Dat.; Latein Genitiv.'),
'L-memor':(['Gen.'],'','eingedenk einer Sache: Genitiv, Deutsch gehoben ähnlich.'),
'L-conscius':(['Gen.'],'leicht','Deutsch: sich einer Sache bewusst (Genitiv, gehoben) – im Alltagsdeutsch „über/von“.'),
'L-ignarus':(['Gen.'],'leicht','Deutsch: unwissend (über) etwas; Latein Genitiv.'),
'L-pudet':(['Akk.','Gen.'],'stark','Person im Akkusativ, Grund im Genitiv („es beschämt mich der Sache“); Deutsch macht die Person zum Subjekt (ich schäme mich).'),
'L-liber-2':(['Abl.'],'','frei VON; Ablativ der Trennung (ā/ab möglich).'),
'L-dignus':(['Abl.'],'stark','Deutsch: einer Sache würdig (Genitiv); Latein Ablativ.'),
'L-indignus':(['Abl.'],'stark','Deutsch: einer Sache unwürdig (Genitiv); Latein Ablativ.'),
'L-decet':(['Akk.'],'stark','Deutsch: es steht jemandem an (Dativ); Latein Akkusativ.'),
'L-plenus':(['Gen.'],'leicht','Deutsch: voll VON/MIT; Latein meist Genitiv.'),
'L-vacare':(['Abl.'],'','leer/frei sein von; Ablativ der Trennung.'),
'L-continere':(['Abl.'],'leicht','Ablativ steht bei „bestehen/beruhen“-Gebrauch; Deutsch hat Präposition.'),
'L-peritus':(['Gen.'],'leicht','Deutsch: erfahren IN + Dat.; Latein Genitiv.'),
'L-deficere':(['Akk.','Abl.'],'stark','m. Akk. fehlen (Deutsch: jemandem fehlt, Dativ), m. ā/ab + Abl. abfallen von.'),
'L-mirari':(['Akk.'],'leicht','Deutsch: sich wundern ÜBER; Latein Akkusativ.'),
'L-admirari':(['Akk.'],'leicht','Deutsch: sich wundern ÜBER; Latein Akkusativ.'),
'L-queri':(['Akk.'],'leicht','Deutsch: klagen ÜBER; Latein Akkusativ.'),
'L-uti':(['Abl.'],'stark','Deutsch: etwas benutzen/gebrauchen (Akkusativ); Latein Ablativ.'),
'L-consequi':(['Akk.'],'','verfolgen/erreichen + Akk.; passt.'),
'L-confidere':(['Dat.'],'stark','Deutsch: AUF jemanden vertrauen (Präposition + Akk.); Latein Dativ.'),
'L-supplicare':(['Dat.'],'stark','Deutsch: jemanden bitten (Akkusativ); Latein Dativ.'),
'L-sequi':(['Akk.'],'stark','Deutsch: jemandem folgen (Dativ); Latein Akkusativ.'),
'L-insequi':(['Akk.'],'stark','Deutsch: jemandem folgen/nachsetzen (Dativ); Latein Akkusativ.'),
'L-meminisse':(['Gen.','Akk.'],'leicht','Deutsch: sich erinnern AN + Akk.; Latein Genitiv oder Akkusativ.'),
'L-frui':(['Abl.'],'stark','Deutsch: etwas genießen (Akkusativ); Latein Ablativ.'),
# Praepositionen
'L-de':(['Abl.'],'','dē + Abl.; Deutsch „von/über“ (kein Hinweis auf Kasus).'),
'L-ad':(['Akk.'],'leicht','ad + Akk.; Deutsch „zu“ + Dat. – Latein Akkusativ.'),
'L-per':(['Akk.'],'','per + Akk.; „durch“ + Akk. passt.'),
'L-post-1':(['Akk.'],'leicht','post + Akk.; Deutsch „nach“ + Dat.'),
'L-e-ex':(['Abl.'],'','ē/ex + Abl.; Deutsch „aus“ + Dat.'),
'L-super':(['Akk.'],'','super + Akk. (hier „über“).'),
'L-cum-1':(['Abl.'],'leicht','cum + Abl.; Deutsch „mit“ + Dat. (passt zum Ablativ als „Mittel/Begleitung“). Achtung: cum ist auch Subjunktion (L-cum-2).'),
'L-sine':(['Abl.'],'stark','Deutsch: ohne + Akk.; Latein Ablativ.'),
'L-in':(['Akk.','Abl.'],'stark','in + Akk. = wohin?, in + Abl. = wo?; Deutsch „in“ unterscheidet ebenso (Akk./Dat.), aber „auf die Frage wohin/wo“ muss aktiv gewählt werden.'),
'L-sub':(['Akk.','Abl.'],'stark','sub + Akk. = wohin?, sub + Abl. = wo?'),
'L-a-ab':(['Abl.'],'','ā/ab + Abl.; „von“ + Dat.'),
'L-contra':(['Akk.'],'','contrā + Akk.; „gegen“ + Akk. passt.'),
'L-ante':(['Akk.'],'','ante + Akk.; „vor“ (örtlich/zeitlich).'),
'L-inter':(['Akk.'],'leicht','inter + Akk.; Deutsch „zwischen“ + Dat. (wo?).'),
'L-intra':(['Akk.'],'leicht','intrā + Akk.; Deutsch „innerhalb“ + Gen.'),
'L-pro':(['Abl.'],'stark','Deutsch: für + Akk.; Latein prō + Ablativ.'),
'L-praeter':(['Akk.'],'','praeter + Akk.; „außer“, „an … vorbei“.'),
'L-circum':(['Akk.'],'','circum + Akk.; „um … herum“.'),
'L-apud':(['Akk.'],'leicht','apud + Akk.; Deutsch „bei“ + Dat. (Wo?-Frage, trotzdem Akkusativ).'),
'L-propter':(['Akk.'],'leicht','propter + Akk.; Deutsch „wegen“ + Gen./Dat.'),
'L-trans':(['Akk.'],'','trāns + Akk.; „über … hinüber, jenseits“.'),
'L-ob':(['Akk.'],'leicht','ob + Akk.; Deutsch „wegen“ + Gen./Dat.'),
'L-usque-ad':(['Akk.'],'','ūsque ad + Akk.; „bis zu“.'),
'L-adversus':(['Akk.'],'','adversus + Akk.; „gegen“.'),
'L-causa-2':(['Gen.'],'stark','causā steht NACH dem Genitiv („um … willen“): Wort im Genitiv + causā.'),
}
rows=[]
for lid,c in fund.items():
    if lid not in K: continue    # Konj./Ind./Inf./AcI/NcI/Komparativ/Gerundivum: kein Kasus
    x=next(y for y in L if y['lemma_id']==lid)
    kas,fl,hint=K[lid]
    # Lektion der Kasusangabe: kleinste Lektion unter den (m. Kasus)-Fundstellen mit Kasuswort
    lek=min(v[0] for m,v in c.items() if re.search(r'Dat|Abl|Akk|Gen',m))
    cases=[m for m in c if re.search(r'Dat|Abl|Akk|Gen',m)]
    rows.append({'lemma_id':lid,'grundform':x['grundform'],'wortart':x['wortart'],'kasus':kas,
      'fundstellen':[{'angabe':m,'lektion':v[0],'quelle':v[1]} for m,v in c.items() if m in cases],
      'ab_lektion_regel':lek,'ab_lektion_wort':x['erste_einfuehrung']['lektion'],'stufe_v2':S[lid]['stufe_v2'] if lid in S else None,
      'deutsch':'; '.join(b['deutsch'] for b in x['bedeutungen_gesamt']).replace('\n',' '),
      'deutsch_legt_anderen_kasus_nahe':fl,'hinweis':hint})
rows.sort(key=lambda r:(r['ab_lektion_regel'],r['grundform']))
for i,r in enumerate(rows,1): r['id']='KF-%03d'%i
miss=[l for l in K if l not in fund]
print(len(rows),'fehlend in fund:',miss)
print(collections.Counter(r['deutsch_legt_anderen_kasus_nahe'] or 'deckungsgleich' for r in rows))
print(collections.Counter(k for r in rows for k in r['kasus']))
json.dump(rows,open('ausgabe_D.json','w'),ensure_ascii=False,indent=1)
