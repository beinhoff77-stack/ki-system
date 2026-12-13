import json
P='G-B1-'
FA={
'trennung_falsch':'Wort an falscher Stelle in Stamm/Basisteil und Endung zerlegt (oder gar nicht).',
'klasse_falsch':'Konjugations- oder Deklinationsklasse falsch zugeordnet bzw. nach dem Muster der falschen Klasse gebildet.',
'stammvokal_falsch':'Stammvokal (-ā-, -ē-, -ī-) ausgelassen oder durch einen anderen ersetzt.',
'numerus_verwechselt':'Singular statt Plural oder umgekehrt (Form oder Übersetzung).',
'person_verwechselt':'Endung oder Pronomen einer anderen Person.',
'kasus_verwechselt':'Form oder Funktion eines anderen Kasus (z. B. Nominativ statt Akkusativ).',
'endung_klasse_verwechselt':'Endung einer anderen Deklination/eines anderen Genus gewählt (-ae/-ī/-a/-am/-um).',
'modus_verwechselt':'Infinitiv, Indikativ und Imperativ verwechselt.',
'ausnahme_uebersehen':'Sonderregel nicht angewendet (Bindevokal, Wegfall von -ā-, Vokativ auf -e, Kürze, unregelmäßiges esse).',
'ausnahme_zu_weit':'Sonderregel auf Formen ausgedehnt, für die sie nicht gilt.',
'subjekt_falsch':'Falsches Wort als Subjekt bestimmt (z. B. erstes Wort, angesprochene Person, Akkusativwort).',
'praedikat_falsch':'Falsches Wort als Prädikat bestimmt.',
'kongruenz_fehlt':'Subjekt und Prädikat nicht in gleichem Numerus verbunden.',
'rolle_vertauscht':'Wer-tut-was vertauscht (Objekt als Subjekt übersetzt oder umgekehrt).',
'wortfolge_woertlich':'Lateinische Wortfolge ins Deutsche übernommen.',
'pronomen_fehlt_oder_falsch':'Personalpronomen nicht ergänzt oder falsch gewählt.',
'artikel_genus_falsch':'Artikel oder Genus nicht nach der lateinischen Endung gewählt.',
'mehrdeutigkeit_nicht_geprueft':'Mehrdeutige Endung ohne Prüfung des Zusammenhangs bestimmt.',
'beifuegung_falsch':'Apposition/Attribut falsch zugeordnet oder als eigenes Satzglied behandelt.',
'anrede_nicht_erkannt':'Vokativ nicht als Anrede erkannt.',
'befehl_nicht_erkannt':'Imperativ nicht als Befehl, sondern als Aussage übersetzt.',
'wort_verwechselt':'Falsche Wortbedeutung gewählt (Wortschatz).',
'aufzaehlung_uebersehen':'Aufzählung ohne Bindewort nicht als mehrere Glieder erkannt.',
}
# Rückverweis: ('v', G-Kennung) | ('s',) gleicher Schritt | ('d', 'V-6') Deutsch-Vorwissen
def E(z,fa,erk,rm,rv,lat=(),eigen=()):
    return dict(ziel=P+z[:-2] if False else None,_z=z,fehlerart=fa,erkennung=erk,rueckmeldung=rm,_rv=rv,latein_bestand=list(lat),latein_eigen=list(eigen))
L=[]
def z(zid,*es):
    for e in es: e['_z']=zid; L.append(e)
V=lambda x:('v',P+x)
S=('s',)
def D(x):return ('d',x)

z('Z-B1-L01-G1F-1',
 E(0,'trennung_falsch','Trennstrich gesetzt, aber nicht unmittelbar vor -re (Endung = anderes Stück als -re).','Die Endung -re steht am Wortende; alles davor ist der Stamm.',S,['clāmā-re']),
 E(0,'stammvokal_falsch','Gewählter Stamm endet auf einen Konsonanten (Stammvokal fehlt), z. B. nur der Teil vor ā/ē.','Der Stamm endet auf einen Vokal (-ā- oder -ē-); dieser Vokal gehört zum Stamm, nicht zur Endung.',D('V-6'),['clāmā-re','sedē-re']))
z('Z-B1-L01-G1F-2',
 E(0,'stammvokal_falsch','Eingabe = Stamm ohne Auslautvokal + -re.','Zwischen dem Konsonanten und -re fehlt der Stammvokal (-ā- bzw. -ē-).',S,['clāmā-re','sedē-re']),
 E(0,'modus_verwechselt','Eingabe endet auf -t (Endung der 3. Person) statt auf -re.','-t ist die Endung der 3. Person; der Infinitiv endet auf -re.',D('V-6'),['clāma-t','clāmā-re']),
 E(0,'klasse_falsch','Stammvokal der anderen Gruppe verwendet (ā statt ē oder umgekehrt) bei richtigem -re.','Der Stammvokal gehört zum Verb: sedēre hat -ē-, clāmāre hat -ā-.',S,['sedē-re','clāmā-re']))
z('Z-B1-L01-G1F-3',
 E(0,'klasse_falsch','Bei Stamm auf -ē- wurde a-Konjugation gewählt (oder umgekehrt).','Der Auslautvokal des Stammes entscheidet: -ā- ist a-Konjugation, -ē- ist e-Konjugation.',S,['clāmā-re','sedē-re']),
 E(0,'trennung_falsch','Konjugation nach dem letzten Buchstaben des ganzen Wortes (-e) gewählt, nicht nach dem Stammauslaut.','Maßgeblich ist der letzte Buchstabe des Stammes vor -re, nicht der letzte Buchstabe des Wortes.',S,['clāmā-re','sedē-re']))
z('Z-B1-L01-G2F-1',
 E(0,'trennung_falsch','Trennstrich nicht vor der Endung (-a, -us, -um) gesetzt.','Der Basisteil ist kürzer als das Wort; die Endung steht am Ende.',S,['domin-a','domin-us']),
 E(0,'trennung_falsch','Ganzes Wort als Basisteil markiert, keine Endung.','Die Endung (-a, -us, -um) gehört nicht zum Basisteil; sie trägt Kasus, Numerus und oft das Genus.',D('V-6'),['domin-us','negōti-um']))
z('Z-B1-L01-G2F-2',
 E(0,'endung_klasse_verwechselt','Genus f gewählt bei Endung -us (oder m bei -a).','-a zeigt hier Femininum der a-Deklination, -us Maskulinum der o-Deklination.',S,['domin-a','domin-us']),
 E(0,'artikel_genus_falsch','Genus nach dem deutschen Wort statt nach der lateinischen Endung gewählt (negōtium: f statt n).','Das Genus folgt der lateinischen Endung (-um: Neutrum), nicht dem deutschen Wort.',D('V-6'),['negōti-um']))
z('Z-B1-L01-G2F-3',
 E(0,'artikel_genus_falsch','Artikel passt nicht zum Genus der Endung (z. B. „die“ bei domin-us).','Zu -us gehört „der/ein“, zu -a „die/eine“, zu -um „das/ein“.',S,['domin-us','domin-a']),
 E(0,'wort_verwechselt','Weibliche und männliche Bedeutung vertauscht (Herr/Herrin).','domin-a bedeutet „die/eine Herrin“, domin-us „der/ein Herr“.',S,['domin-a','domin-us']))
z('Z-B1-L01-G3Fa-1',
 E(0,'numerus_verwechselt','-t eingegeben, wo Plural verlangt ist (oder -nt bei Singular).','-t steht für den Singular, -nt für den Plural.',S,['clāma-t','clāma-nt']),
 E(0,'modus_verwechselt','Eingabe endet auf -re (Infinitiv) statt auf -t/-nt.','-re bildet den Infinitiv; die 3. Person endet auf -t oder -nt.',V('L01-G1F'),['clāmā-re','clāma-t','clāma-nt']),
 E(0,'ausnahme_uebersehen','Stammvokal von sedēre vor -t/-nt lang geschrieben (nur bei Längenzeichen-Prüfung).','Vor -t und -nt ist das -e- von sedēre kurz.',S,['sede-t','sede-nt']))
z('Z-B1-L01-G3Fa-2',
 E(0,'pronomen_fehlt_oder_falsch','Übersetzung ohne Pronomen („ruft“).','Im Deutschen muss ein Pronomen stehen: clāma-t heißt „er/sie/es ruft“.',S,['clāma-t']),
 E(0,'numerus_verwechselt','„er/sie/es“ für -nt oder „sie“ (Plural) für -t.','-nt bedeutet „sie rufen“ (Plural), -t „er/sie/es ruft“ (Singular).',S,['clāma-nt','clāma-t']))
z('Z-B1-L01-G3S-1',
 E(0,'subjekt_falsch','Nur ein Name markiert, obwohl der Satz zwei Wörter im Nominativ mit et enthält.','Das Subjekt umfasst alle Glieder im Nominativ; hier gehören beide Namen dazu.',V('L01-G2F'),['Mārcus et Quīntus clāmant.']),
 E(0,'praedikat_falsch','Subjekt (Name) als Prädikat markiert oder Verb nicht gewählt.','Das Prädikat ist die konjugierte Verbform, hier das Wort mit der Endung -t oder -nt.',V('L01-G3Fa'),['Mārcus clāmat.']))
z('Z-B1-L01-G3S-2',
 E(0,'kongruenz_fehlt','Satz mit Subjekt im Plural und Prädikat im Singular als richtig bewertet.','Subjekt und Prädikat müssen im Numerus übereinstimmen: zwei Subjekte verlangen -nt.',V('L01-G3Fa'),['Mārcus et Quīntus clāmant.'],['Mārcus et Quīntus clāmat. (Fehlsatz aus Bestandssatz durch Endungswechsel, ungeprüft)']),
 E(0,'numerus_verwechselt','Zwei Namen mit et als Singular-Subjekt gezählt.','Zwei Namen mit et ergeben zwei Personen, das Prädikat steht im Plural.',S,['Mārcus et Quīntus clāmant.']))
z('Z-B1-L01-G3S-3',
 E(0,'pronomen_fehlt_oder_falsch','Deutscher Satz ohne Subjekt („Arbeitet.“).','Ein deutscher Satz braucht ein Subjekt; die Endung -t verlangt „er“, „sie“ oder „es“.',V('L01-G3Fa'),['Labōrat.','Tirō properat. Labōrat.']),
 E(0,'numerus_verwechselt','Plural-Pronomen („sie arbeiten“) für eine Form auf -t.','-t steht für eine Person, deshalb „er/sie/es“.',V('L01-G3Fa'),['Labōrat.']))
z('Z-B1-L01-G3Fb-1',
 E(0,'numerus_verwechselt','est mit „sie sind“ übersetzt.','est ist die 3. Person Singular: „er/sie/es ist“.',S,['est','sunt']),
 E(0,'ausnahme_uebersehen','Auswahl der nach dem Muster von clāma-t gebildeten Form statt est.','esse ist unregelmäßig: die 3. Person Singular heißt est.',V('L01-G3Fa'),['est','clāma-t'],['Fehlform „es-t“ als Auswahlantwort (eigen, ungeprüft)']))
z('Z-B1-L01-G3Fb-2',
 E(0,'numerus_verwechselt','sunt mit „er/sie/es ist“ übersetzt.','sunt ist die 3. Person Plural: „sie sind“.',S,['sunt','est']),
 E(0,'kongruenz_fehlt','sunt mit Subjekt im Singular verbunden (oder est mit Plural-Subjekt).','Bei einem Subjekt im Plural steht sunt, bei einem im Singular est.',V('L01-G3Fa'),['sunt','est']))
z('Z-B1-L01-G4F-1',
 E(0,'endung_klasse_verwechselt','-ae eingegeben bei einem Wort der o-Deklination auf -us.','Wörter auf -us haben im Nominativ Plural -ī; -ae gehört zur a-Deklination.',V('L01-G2F'),['domin-ī','domin-ae']),
 E(0,'numerus_verwechselt','Singularform eingegeben, wo der Plural verlangt ist.','Gefragt ist der Plural; domin-us ist der Singular.',V('L01-G2F'),['domin-us','domin-ī']))
z('Z-B1-L01-G4F-2',
 E(0,'numerus_verwechselt','-a bei negōti-a als Singular der a-Deklination gelesen.','Bei Neutra der o-Deklination ist -a der Plural: negōti-a „die Aufgaben“; domin-a ist dagegen Singular.',S,['negōti-a','domin-a']),
 E(0,'endung_klasse_verwechselt','Endungen den Deklinationen falsch zugeordnet (z. B. -ī für die a-Deklination).','-ae gehört zur a-Deklination, -ī zur o-Deklination (m), -a zur o-Deklination (n).',V('L01-G2F'),['domin-ae','domin-ī','negōti-a']))
z('Z-B1-L02-G1F-1',
 E(0,'anrede_nicht_erkannt','Angesprochener Name als Subjekt markiert.','Eine angesprochene Person steht im Vokativ; sie ist nicht Subjekt des Satzes.',V('L01-G2F'),['Salvē, Terentia.']),
 E(0,'subjekt_falsch','Phila als Subjekt von est gewählt statt aqua.','Phila wird angesprochen (Komma, Anrede); das Subjekt von est ist aqua.',V('L01-G2F'),['Ubī est aqua, Phila?']))
z('Z-B1-L02-G1F-2',
 E(0,'ausnahme_uebersehen','Nominativ domin-us unverändert als Vokativ eingegeben.','Der Vokativ der Wörter auf -us endet auf -e: domin-e.',V('L01-G2F'),['domin-us','domin-e']),
 E(0,'ausnahme_zu_weit','Vokativ auf -e auch bei einem Wort auf -ius gebildet.','Bei Wörtern auf -ius lautet der Vokativ -ī: Tull-ī, nicht -e. (Datenlücke: Kein -ius-Wort in L1/L2.)',S,['Tulli-us','Tull-ī']))
z('Z-B1-L02-G2F-1',
 E(0,'numerus_verwechselt','Imperativ Plural ohne -te (oder Singular mit -te) eingegeben.','Der Singular ist der bloße Stamm, der Plural bekommt -te.',V('L01-G1F'),['cēnā!','cēnā-te!']),
 E(0,'modus_verwechselt','Infinitiv (Stamm + -re) statt Imperativ eingegeben.','Der Imperativ Singular hat keine Endung; -re gehört nur zum Infinitiv.',V('L01-G1F'),['cēnā-re','cēnā!']),
 E(0,'modus_verwechselt','3. Person Plural auf -nt als Imperativ Plural gewählt.','Der Imperativ Plural endet auf -te; -nt ist die 3. Person Plural.',V('L01-G1F'),['cēnā-te!','clāma-nt']))
z('Z-B1-L02-G2F-2',
 E(0,'befehl_nicht_erkannt','Imperativ als Aussage übersetzt („er isst“).','Der bloße Stamm mit Ausrufezeichen ist ein Befehl: cēnā! heißt „iss!“.',S,['cēnā!']),
 E(0,'numerus_verwechselt','Imperativ auf -te mit Singular („iss!“) übersetzt.','Die Endung -te zeigt mehrere Angesprochene: cēnā-te! heißt „esst!“.',S,['cēnā-te!']))
z('Z-B1-L02-G+S-1',
 E(0,'beifuegung_falsch','serva als Bezugswort und Phila als Apposition gewählt.','Bezugswort ist der Name Phila; serva ergänzt ihn und könnte entfallen.',V('L01-G3S'),['Phila serva labōrat.']),
 E(0,'numerus_verwechselt','Phila serva als zwei Personen übersetzt („arbeiten“).','serva ist eine Angabe zu Phila, keine zweite Person; labōrat steht im Singular.',V('L01-G3S'),['Phila serva labōrat.']))
z('Z-B1-L02-G+S-2',
 E(0,'wortfolge_woertlich','Bausteine in lateinischer Reihenfolge („Tiro Sklave“) gelegt oder nicht in einer erlaubten Folge.','Auf Deutsch steht die Apposition meist vor dem Namen („der Sklave Tiro“) oder mit Kommas dahinter („Tiro, der Sklave“).',V('L01-G3S'),['Tirō servus']),
 E(0,'artikel_genus_falsch','Falscher Artikel bei der Apposition („die Sklave Tiro“).','servus ist maskulin: „der Sklave“.',V('L01-G3S'),['Tirō servus']))
z('Z-B1-L02-G3F-1',
 E(0,'klasse_falsch','3. Person der i-Konjugation mit -e- statt -i- gebildet.','audīre gehört zur i-Konjugation: der Stamm endet auf -i-, die 3. Person heißt audi-t.',V('L01-G3Fa'),['audi-t','audī-re']),
 E(0,'modus_verwechselt','Infinitiv audī-re als Imperativ Singular eingegeben.','Der Imperativ Singular ist der Infinitiv ohne -re: audī!',V('L02-G2F'),['audī-re','audī!'],['Schreibung „audī!“ aus dem Regeltext des Bestands (Zeichenfolge dort ohne Strich)']),
 E(0,'numerus_verwechselt','Imperativ Singular und Plural vertauscht.','Der Plural endet auf -te: audī-te! „hört!“.',V('L02-G2F'),['audī-te!','audī!']))
z('Z-B1-L02-G3F-2',
 E(0,'ausnahme_uebersehen','3. Person Plural ohne Bindevokal (audi-nt statt audi-u-nt).','In der 3. Person Plural schiebt sich -u- zwischen Stamm und -nt: audi-u-nt.',V('L01-G3Fa'),['audi-u-nt'],['Fehlform „audi-nt“ (eigen, ungeprüft)']),
 E(0,'ausnahme_zu_weit','Bindevokal auch in der 3. Person Singular gesetzt.','Der Bindevokal -u- steht nur im Plural: audi-t, aber audi-u-nt.',S,['audi-t','audi-u-nt'],['Fehlform „audi-u-t“ (eigen, ungeprüft)']))
z('Z-B1-L03-G1F-1',
 E(0,'person_verwechselt','Endung -s bei 1. Person oder -ō bei 2. Person gewählt.','-ō ist die 1. Person Singular, -s die 2. Person Singular.',V('L01-G3Fa'),['voc-ō','vocā-s']),
 E(0,'ausnahme_uebersehen','1. Person Singular der a-Konjugation mit erhaltenem -ā- (vocā-ō statt voc-ō).','Vor -ō fällt das -ā- weg: voc-ō.',V('L01-G3Fa'),['voc-ō','vocā-s'],['Fehlform „vocā-ō“ ist im Regeltext nur als Herleitung genannt']),
 E(0,'numerus_verwechselt','-s statt -tis oder -mus statt -ō gewählt.','Im Plural steht -mus (wir) und -tis (ihr), im Singular -ō und -s.',V('L01-G3Fa'),['monē-mus','monē-tis','monē-s']))
z('Z-B1-L03-G1F-2',
 E(0,'numerus_verwechselt','monē-tis mit „du ermahnst“ übersetzt.','-tis ist die 2. Person Plural: „ihr ermahnt“.',V('L01-G3Fa'),['monē-tis','monē-s']),
 E(0,'person_verwechselt','monē-tis mit „wir“ (oder monē-mus mit „ihr“) übersetzt.','-mus heißt „wir“, -tis heißt „ihr“.',V('L01-G3Fa'),['monē-mus','monē-tis']))
z('Z-B1-L03-G2F-1',
 E(0,'kasus_verwechselt','Eingegebene Form ist Nominativ statt Akkusativ.','Gefragt ist der Akkusativ; domin-a ist Nominativ, die Akkusativform heißt domin-am.',V('L01-G2F'),['domin-a','domin-am']),
 E(0,'endung_klasse_verwechselt','Endung einer anderen Deklination im Akkusativ (-am bei domin-us statt -um).','Zur o-Deklination gehört im Akkusativ Singular -um, zur a-Deklination -am.',V('L01-G2F'),['domin-um','domin-am']),
 E(0,'numerus_verwechselt','Akkusativ Singular statt Plural eingegeben (domin-am statt domin-ās).','Im Akkusativ Plural heißt die a-Deklination -ās, die o-Deklination (m) -ōs.',V('L01-G4F'),['domin-ās','domin-ōs','domin-am']))
z('Z-B1-L03-G2F-2',
 E(0,'mehrdeutigkeit_nicht_geprueft','verb-um immer als Akkusativ (oder verb-a immer als Nominativ) bestimmt, ohne zweite Möglichkeit zu nennen.','verb-um kann Nominativ oder Akkusativ sein; erst der Satz entscheidet.',S,['verb-um','verb-a']),
 E(0,'numerus_verwechselt','verb-a als Singular wie domin-a gelesen.','verb-a ist Neutrum Plural (Nom. oder Akk.); domin-a ist Singular der a-Deklination.',V('L01-G4F'),['verb-a','domin-a']))
z('Z-B1-L03-G2S-1',
 E(0,'rolle_vertauscht','Übersetzung mit Akkusativwort als Subjekt („Der Freund ruft Scintilla.“).','amīcum endet auf -um und ist Akkusativ, also Objekt; das Subjekt ist Scintilla.',V('L03-G2F'),['Scintilla amīcum vocat.']),
 E(0,'subjekt_falsch','Erstes Wort als Subjekt gewählt, obwohl es Akkusativ ist.','Das Subjekt steht im Nominativ und nicht automatisch am Satzanfang.',V('L01-G3S'),[],['Amīcum Scintilla vocat. (eigen, ungeprüft; Satz aus Bestandssatz umgestellt)']),
 E(0,'aufzaehlung_uebersehen','Nur ein Glied der Aufzählung als Objekt gewählt.','Die Namen ohne Bindewort bilden eine Aufzählung; alle stehen im Akkusativ.',V('L03-G2F'),['Mārcus Rūfum, Quīntum, Scintillam audit.']))
z('Z-B1-L03-G2S-2',
 E(0,'wortfolge_woertlich','Verb am Satzende übernommen („Scintilla den Freund ruft“).','Im deutschen Hauptsatz steht das Prädikat an zweiter Stelle: „Scintilla ruft den Freund.“',V('L01-G3S'),['Scintilla amīcum vocat.']),
 E(0,'kasus_verwechselt','Deutsches Objekt im Nominativ („der Freund“) statt im Akkusativ („den Freund“).','Das Objekt steht im Deutschen im Akkusativ: „den Freund“.',V('L03-G2F'),['Scintilla amīcum vocat.']))

# --- Prüfung
lz=json.load(open('/home/claude/latein/bestand/lernziele.json'))
korpus=''
for x in lz:
    if x['typ']=='schritt' and x['band']==1 and x['lektion']<=3:
        korpus+=json.dumps({k:x.get(k) for k in ('regel','formen','buchbeispiele','regel_alt')},ensure_ascii=False)
norm=lambda s:s.replace('-','').replace('\\','')
kn=norm(korpus)
kann={x['id']:x for x in lz if x['typ']=='kann' and x['band']==1 and x['lektion']<=3}
vorg=json.load(open('/home/claude/latein/plan/vorgaenger/vorgaenger_L01-L12_vorschlag.json'))
vmap={e['id']:[v['id'] for v in e['vorgaenger']] for e in vorg['eintraege']}
err=[]
from collections import Counter,defaultdict
je=defaultdict(list)
for e in L:
    je[e['_z']].append(e)
    if e['fehlerart'] not in FA: err.append(('Fehlerart',e['fehlerart']))
    for l in e['latein_bestand']:
        if norm(l) not in kn: err.append(('nicht im Bestand',e['_z'],l))
    sch=kann[e['_z']]['schritt_id']
    rv=e['_rv']
    if rv[0]=='v' and rv[1] not in vmap[sch]: err.append(('Rueckverweis kein Vorgaenger',e['_z'],rv[1]))
    if rv[0]=='v' and rv[1]==sch: err.append(('selbst',e['_z']))
    if e['rueckmeldung'].count('.')>2 and len(e['rueckmeldung'])>230: err.append(('lang',e['_z']))
for zid in kann:
    if not 2<=len(je[zid])<=3: err.append(('Zahl',zid,len(je[zid])))
for zid in je:
    if zid not in kann: err.append(('unbekanntes Ziel',zid))
print('Ziele',len(kann),'Eintraege',len(L),'Fehlerarten verwendet',len({e['fehlerart'] for e in L}),'definiert',len(FA))
print('Fehler:',err)
nutz=Counter(e['fehlerart'] for e in L)
out=[]
for e in L:
    sch=kann[e['_z']]['schritt_id']; rv=e['_rv']
    if rv[0]=='v': r={'art':'vorgaenger','schritt':rv[1]}
    elif rv[0]=='s': r={'art':'gleicher_schritt_regel_erneut','schritt':sch}
    else: r={'art':'vorwissen_deutsch','vorschritt':rv[1],'schritt':None}
    out.append({'ziel':e['_z'],'schritt':sch,'fehlerart':e['fehlerart'],'erkennung':e['erkennung'],'rueckmeldung':e['rueckmeldung'],'rueckverweis':r,'latein_bestand':e['latein_bestand'],'latein_eigen_ungeprueft':e['latein_eigen']})
json.dump({'stand':'13.12.2026','art':'Vorschlag','eintraege_zahl':len(out),'ziele_zahl':len(kann),'fehlerarten':[{'name':k,'definition':v,'verwendet':nutz.get(k,0)} for k,v in FA.items()],'eintraege':out},open('/home/claude/latein/plan/vorgaenger/fehlerkatalog_L01-L03_vorschlag.json','w'),ensure_ascii=False,indent=1)
m=['# Fehlerkatalog Lektion 1-3 (Vorschlag, 13.12.2026)\n',
'Fakt: Kann-Ziele, Formen und Sätze stammen aus `bestand/lernziele.json` (Schritte L1-L3); jede Zeichenfolge in "Latein (Bestand)" wurde per Skript im Bestand gefunden (Bindestriche ignoriert). Alles andere (Fehlerarten, Erkennung, Rückmeldung, Rückverweis) ist **Ableitung/Vorschlag**. "eigen, ungeprüft" = Fehlform oder Satz, den ich aus Bestandsformen verändert habe; vor Einsatz von ChatGPT zu prüfen. Rückverweis `vorgaenger` = Kennung aus `vorgaenger_L01-L12_vorschlag.json`; `vorwissen_deutsch` = Vorschritt V-n des Lernwegs (keine G-Kennung); `gleicher_schritt` = Regel des Schritts erneut zeigen.\n',
'## Feste Fehlerarten ('+str(len(FA))+')\n','| Name | Bedeutung | Einträge |','|---|---|---|']
for k,v in FA.items(): m.append(f'| {k} | {v} | {nutz.get(k,0)} |')
m+=['','## Einträge\n','| Ziel | Fehlerart | Erkennung | Rückmeldung | Rückverweis | Latein (Bestand) / eigen |','|---|---|---|---|---|---|']
for e in out:
    r=e['rueckverweis']; rs=r['schritt'][5:]+' (Vorgänger)' if r['art']=='vorgaenger' else ('gleicher Schritt' if r['art']=='gleicher_schritt_regel_erneut' else r['vorschritt']+' (Deutsch)')
    la=', '.join(e['latein_bestand'])+(' / EIGEN: '+'; '.join(e['latein_eigen_ungeprueft']) if e['latein_eigen_ungeprueft'] else '')
    m.append(f"| {e['ziel'][5:]} | {e['fehlerart']} | {e['erkennung']} | {e['rueckmeldung']} | {rs} | {la} |")
open('/home/claude/latein/plan/vorgaenger/fehlerkatalog_L01-L03_vorschlag.md','w').write('\n'.join(m)+'\n')
