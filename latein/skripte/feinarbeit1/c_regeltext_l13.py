import sys; sys.path.insert(0,'/home/claude/skripte/feinarbeit1')
from lib import *
p=B+'/band1/grammatik/band1_grammatik_L13-24_neu.json'; backup(p); d=load(p)
def find(l,s): 
    c=[e for e in d['eintraege'] if e['lektion']==l and e['schritt']==s]; assert len(c)==1; return c[0]
R=lambda e,x:e['regel']
BEL='Beleg: Formen im selben Eintrag (formen, buchbeispiele_kurz) bzw. Wortschatz/Anhang (woerter.json W-B1-L13-15..23, Stammformen S.251-253)'
# ---- G1 F
e=find(13,'G1 F'); assert 'fuer' in e['regel'] and 'regel_alt' not in e
alt=e['regel']; e['regel_alt']=alt
e['regel']=("Das Perfekt ist im Lateinischen wie im Deutschen eine Vergangenheitsform. Im Deutschen entsteht es aus einer Form von „haben“ oder „sein“ und dem Partizip II (ich habe gerufen, ich bin gelaufen). "
 "Das Lateinische bildet das Perfekt auf einem eigenen Stamm, dem Perfektstamm (z. B. vocāv- zu vocāre), und hängt besondere Perfektendungen an: Sg. -ī, -istī, -it; Pl. -imus, -istis, -ērunt (vocāv-ī = „ich habe gerufen“). "
 "Aufbau: Perfektstamm + Personalendung. Die Endungen sind für alle Verben gleich; der Perfektstamm wird aber auf verschiedene Weise gebildet. "
 "Beim v-Perfekt endet der Stamm auf -v- (Präsensstamm vocā- → vocāv-; audī- → audīv-), beim u-Perfekt auf -u- (monē- → monu-). "
 "Meist haben die a- und i-Konjugation das v-Perfekt und die e-Konjugation das u-Perfekt; nur bei Abweichungen stehen die Perfektformen im Wortschatz. "
 "Lerntipp: Die Perfektendungen sind immer dieselben. Lerntipp: a-/i-Konj. → v-Perfekt; e-Konj. → u-Perfekt. "
 "Kasten „Beachte die Betonung“: vocāvimus, audīvimus, monuimus, vocāvērunt, audīvērunt, monuērunt (im Buch mit Akzenten markiert; in -ērunt trägt das lange ē den Akzent).")
log('C',rel:=p.replace(B+'/',''),'L13 G1 F S.208','regel',alt,e['regel'],'Aufgabe C: Umlaute/Längenzeichen wiederhergestellt, in eigenen Worten neu gefasst; '+BEL)
for t in e['formen']:
    if t['titel'].startswith('Praesensstamm'):
        a=t['titel']; t['titel']=a.replace('Praesensstamm','Präsensstamm'); log('C',rel,'L13 G1 F formen[2].titel','titel',a,t['titel'],'Umlaut (deutscher Text)')
# ---- G1 S
e=find(13,'G1 S'); alt=e['regel']; e['regel_alt']=alt
e['regel']=("Das Erzähltempus ist die Zeitform, in der erzählende Texte stehen. Im Lateinischen ist das Perfekt das Erzähltempus, im Deutschen das Präteritum. "
 "Steht das lateinische Perfekt als Erzähltempus, wird es deshalb in der Regel mit dem deutschen Präteritum übersetzt (Verweis L13 Ü5b). "
 "Randhinweis: lat. Erzählung → Perfekt; dt. Erzählung → Präteritum. "
 "Außerdem steht das Perfekt für Handlungen, die in der Vergangenheit abgeschlossen sind, aber bis in die Gegenwart hineinreichen; dann wird es mit dem deutschen Perfekt übersetzt.")
log('C',rel,'L13 G1 S S.209','regel',alt,e['regel'],'Aufgabe C: Umlaute/ß wiederhergestellt, in eigenen Worten neu gefasst (kein lateinischer Fließtext-Beleg nötig)')
assert e['voraussetzungen'][1]=='Verweis L13 Ue5b'
a=e['voraussetzungen'][1]; e['voraussetzungen'][1]='Verweis L13 Ü5b'; log('C',rel,'L13 G1 S voraussetzungen[1]','voraussetzungen',a,e['voraussetzungen'][1],'Umschrift Ue = Ü (wie im Regeltext: Verweis L13 Ü5b)')
for i,(x,y) in enumerate((('gruesste','grüßte'),('gehoert','gehört'))):
    a=e['buchbeispiele_kurz'][i]['de']; assert x in a; e['buchbeispiele_kurz'][i]['de']=a.replace(x,y); log('C',rel,f'L13 G1 S buchbeispiele_kurz[{i}].de','de',a,e['buchbeispiele_kurz'][i]['de'],'Umlaut/ß (deutscher Text)')
a=e['kann'][0]['text']; e['kann'][0]['text']='Perfekt als Erzähltempus mit Präteritum, als Tempus mit Gegenwartsbezug mit Perfekt übersetzen'
log('C',rel,'L13 G1 S kann[0].text','text',a,e['kann'][0]['text'],'Umlaute (art-Schlüssel "uebersetzen" bleibt unverändert, technischer Wert)')
# ---- G2 F
e=find(13,'G2 F'); alt=e['regel']; e['regel_alt']=alt
e['regel']=("Teil „Konsonantische Konjugation“ (S.209): Die Verben der kons. Konjugation bilden den Perfektstamm auf unterschiedliche Weise, z. B. v-Perfekt: cupīv-ī „ich habe gewünscht“; u-Perfekt: colu-ī „ich habe verehrt“. "
 "Welchen Perfektstamm ein Verb hat, erfährt man aus den Stammformen (Infinitiv, 1. P. Sg. Präsens, 1. P. Sg. Perfekt); sie stehen im Wortschatz und in der Stammformentabelle (Verweis T9.3). Beispiel: colere, colō, coluī = bebauen, pflegen; verehren. "
 "Lerntipp: Aus den Stammformen liest man Konjugation und Perfektstamm ab: colere, colō, coluī → kons. Konj., Perfektstamm colu-; cupere, cupiō, cupīvī → kons. Konj. mit i-Erweiterung, Perfektstamm cupīv-. "
 "Teil „esse und posse“ (S.210): Esse und posse bilden den Perfektstamm unregelmäßig, und zwar auf -u-: esse → fu-, posse → potu-. Daran treten die Personalendungen des Perfekts. "
 "Auch die Komposita von esse (Verweis L5 G2 F) haben den Perfektstamm fu-; das Präfix kann sich dabei verändern, daher müssen auch hier die Stammformen gelernt werden: abesse, absum, āfuī = fort sein, weg sein; fehlen; adesse, adsum, affuī = da sein; helfen; prōdesse, prōsum, prōfuī = nützen.")
log('C',rel,'L13 G2 F S.209-210','regel',alt,e['regel'],'Aufgabe C: Umlaute/ß wiederhergestellt, Längenzeichen nur wo belegt (cupīvī, coluī, coluī, āfuī, affuī, prōdesse/prōsum/prōfuī; '+BEL+'), in eigenen Worten neu gefasst; Verweise T9.3 und L5 G2 F beibehalten')
ua=e['unsicher']; e['unsicher']="Langzeichen in Fließtext der Seite 209/210 teils klein gedruckt. [11.12.: Regeltext neu formuliert, Umlaute/ß wiederhergestellt, Längenzeichen nur nach Beleg; früherer Wortlaut in regel_alt. Hinweis: colere im Buch (L4) mit Breve gedruckt (colĕre), hier wie im Eintrag buchbeispiele_kurz ohne Zeichen.]"
log('C',rel,'L13 G2 F','unsicher',ua,e['unsicher'],'alter Vermerk beschrieb den Zustand ohne Längenzeichen/mit ae/ue; ersetzt')
save(d,p)
print('ok')
