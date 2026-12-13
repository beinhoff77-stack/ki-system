# -*- coding: utf-8 -*-
"""Fassung 8, Teil A: Teilersetzungen der 80 Regeltexte (Basis = regel_neu aus feinarbeit10_vorschlaege).
ER[id] = [(alt, neu), ...]; jede Stelle muss genau einmal vorkommen.
QUELLE[id] = Kurznachweis (ChatGPT-Datei: Kern des Eingriffs); HINWEIS[id] = Erlaeuterung zu Abweichungen."""
ER = {}
QUELLE = {}
HINWEIS = {}

ER['G-B1-L13-G1F'] = [
 ('Lateinisch setzt du an den Perfektstamm eigene Endungen:',
  'Im Indikativ Perfekt Aktiv setzt du an den Perfektstamm eigene Endungen:'),
 ('Zur Betonung: In vocāvimus, audīvimus, monuimus ist die Endsilbe kurz; in vocāvērunt, audīvērunt, monuērunt ist das lange ē in -ērunt betont.',
  'In vocāvimus, audīvimus und monuimus ist das i von -imus kurz. Betone die drittletzte Silbe (cā, dī, nu). In vocāvērunt, audīvērunt und monuērunt betonst du das lange ē.'),
]
QUELLE['G-B1-L13-G1F'] = '1780: Endsilbe verwechselt, Betonung präzisiert'
HINWEIS['G-B1-L13-G1F'] = 'ChatGPT-Satz "Im Indikativ Perfekt Aktiv lernst du diese sechs Endungen." in den vorhandenen Endungssatz eingearbeitet (Satzanfang); Betonungssätze wörtlich nach 1780.'

ER['G-B1-L13-G2F'] = [
 ('Es gibt das v-Perfekt (cupīv-ī „ich habe gewünscht“) und das u-Perfekt (colu-ī „ich habe verehrt“).',
  'Zwei Beispiele sind das v-Perfekt (cupīv-ī „ich habe gewünscht“) und das u-Perfekt (colu-ī „ich habe verehrt“).'),
 ('Du findest sie im Wortschatz, zum Beispiel colere, colō, coluī = bebauen, pflegen; verehren. Daraus liest du ab: colere, colō, coluī gehört zur konsonantischen Konjugation, der Perfektstamm ist colu-.',
  'Die Stammformen findest du im Wortschatz, zum Beispiel colere, colō, coluī = bebauen, pflegen; verehren. Daraus liest du ab: Das Verb gehört zur konsonantischen Konjugation, der Perfektstamm ist colu-.'),
]
QUELLE['G-B1-L13-G2F'] = '1780: keine abschließende Zweierliste; 1785: Stammformen, colere-Reihe nur einmal'

ER['G-B2-L26-G1F'] = [
 ('Eine Ausnahme ist diēs, diēī, „der Tag“, das männlich ist.',
  'Im Genitiv Singular steht -eī (reī) oder -ēī (diēī). diēs, „der Tag“, ist meistens männlich.'),
]
QUELLE['G-B2-L26-G1F'] = '1780: Quantitätswechsel und Ausnahme'

ER['G-B2-L26-G2F'] = [
 ('In der u-Deklination endet der Nominativ Singular auf -us, der Genitiv Singular auf langes -ūs (vultus, vultūs). Meistens sind diese Wörter männlich. Weiblich sind zwei Ausnahmen: manus, -ūs „die Hand; die Schar“ und domus, -ūs „das Haus“.',
  'Viele Wörter der u-Deklination enden im Nominativ Singular auf -us und im Genitiv Singular auf langes -ūs (vultus, vultūs). Meistens sind diese Wörter männlich. Zwei weibliche Beispiele sind manus, -ūs „die Hand; die Schar“ und domus, -ūs „das Haus“.'),
 ('Zur konsonantischen Deklination merkst du dir Endungen nach Geschlecht.',
  'Zur konsonantischen Deklination merkst du dir Endungen nach Geschlecht. Diese Endungen geben oft einen Hinweis auf das Geschlecht.'),
]
QUELLE['G-B2-L26-G2F'] = '1780: Neutra und weitere Feminina möglich; Merkteil mit Hinweissatz'

ER['G-B2-L27-G1F'] = [
 ('Der Infinitiv Präsens Passiv entspricht im Deutschen „gerufen (zu) werden“, „ermahnt (zu) werden“.',
  'Für den deutschen Infinitiv Passiv verbindest du das Partizip II mit „werden“, etwa „gerufen (zu) werden“, „ermahnt (zu) werden“; im Lateinischen ist das der Infinitiv Präsens Passiv.'),
]
QUELLE['G-B2-L27-G1F'] = '1780: deutsche Bauform wieder ausdrücklich nennen'

ER['G-B2-L27-G2F'] = [
 ('Imperfekt Passiv: Im Deutschen heißt das Präteritum Passiv „ich wurde ermahnt“.',
  'Imperfekt Passiv: Im Deutschen steht dafür das Präteritum von „werden“ mit dem Partizip II: „ich wurde ermahnt“.'),
 ('Futur I Passiv: Deutsch „ich werde ermahnt werden“.',
  'Futur I Passiv: Im Deutschen steht dafür das Präsens von „werden“ mit dem Partizip II und „werden“: „ich werde ermahnt werden“.'),
 ('So unterscheidest du agěris (Präsens, kurzes e) von agēris (Futur I, langes ē).',
  'Vergleiche agĕris (Präsens) und agēris (Futur I). Vor -ntur wird der lange Vokal kurz, etwa in monē-ba-ntur und agentur.'),
]
QUELLE['G-B2-L27-G2F'] = '1780: ě ist ein Hatschek, Vergleich und Kürzung vor -ntur; deutsche Bauform (1780/1788)'
HINWEIS['G-B2-L27-G2F'] = 'Der ChatGPT-Satz zur deutschen Bauform ist in 1780 sprachlich verstümmelt; Wortlaut nach 1788 ("Präteritum von werden + Partizip II" bzw. "Präsens von werden + Partizip II + werden") gefasst.'

ER['G-B2-L27-GESCHAFFT'] = [
 ('Zwischen den beiden Genera unterscheiden sich die Formen meist nur in den Personalendungen.',
  'Aktiv und Passiv unterscheiden sich hier meist nur durch die Personalendungen.'),
]
QUELLE['G-B2-L27-GESCHAFFT'] = '1780: Genera missverständlich'

ER['G-B2-L29-G1S'] = [
 ('Mīles salvus ē pūgnā redit – „unversehrt“.',
  'Mīles salvus ē pūgnā redit heißt: „Der Soldat kehrt unversehrt aus dem Kampf zurück.“'),
 ('Bei prīmus und ūnus als Prädikativum ergänzt du im Deutschen „als“.',
  'Bei prīmus und ūnus passt oft „als Erster“ oder „als Einziger“.'),
]
QUELLE['G-B2-L29-G1S'] = '1780: kein Übersetzungszwang; vollständige Soldatenübersetzung'

ER['G-B2-L29-G2F'] = [
 ('Zahlen mit Endziffer 8 und 9 bildest du durch Abziehen vom nächsten Zehner:',
  'Bei Endziffer 8 oder 9 ziehst du oft vom nächsten Zehner ab:'),
 ('20 bis 99: Bis 97 enden die Zehner außer vīgintī „20“ auf -gintā (Grundzahlen)',
  '20 bis 99: vīgintī „20“ ist eine Ausnahme. Die Zehner von 30 bis 90 enden auf -gintā (Grundzahlen)'),
 ('duo mīlia trecentī undēsexāgintā mīlitēs „2359 Soldaten“.',
  'duo mīlia trecentī undēsexāgintā mīlitēs „2359 Soldaten“. Bei 2359 folgt noch eine kleinere Zahl, daher steht am Ende mīlitēs.'),
]
QUELLE['G-B2-L29-G2F'] = '1781: Zehner/Endziffer; Erklärsatz zu 2359 (Genitiv-Satz mit mīlitum nicht übernommen, Buchform mīlitibus bleibt)'
HINWEIS['G-B2-L29-G2F'] = 'Buchform "cum duōbus mīlibus mīlitibus" unverändert (Auftrag); ChatGPT-Vorschlag "mīlitum" und Kühner-Verweis nicht übernommen; am Druck prüfen (Endung -um/-ibus; 900: nōn-gentēsimus gegen nongentēsimus).'

ER['G-B2-L30-G1F'] = [
 ('Bei vielen Verben hängst du -tus, -ta, -tum an den Präsensstamm:',
  'Als Faustregel hängst du bei vielen Verben -tus, -ta, -tum an den Präsensstamm:'),
 ('In der e-Konjugation wird das ē des Stammes zu i: monēre',
  'Bei Verben wie monēre wird ē zu i: monēre'),
 ('Dann lernst du das PPP als letzte Stammform mit; es wird im Neutrum angegeben.',
  'Weicht die Bildung von der Faustregel ab, findest du das PPP im Wortschatz als letzte Stammform im Neutrum.'),
]
QUELLE['G-B2-L30-G1F'] = '1781: Faustregel und Wortschatzhinweis'

ER['G-B2-L31-G1F'] = [
 ('Auf Deutsch lautet der Infinitiv Perfekt Passiv „gerufen worden (zu) sein“, „getan worden (zu) sein“.',
  'Auf Deutsch verbindest du das Partizip II mit „worden (zu) sein“, etwa „gerufen worden (zu) sein“, „getan worden (zu) sein“; das ist der Infinitiv Perfekt Passiv.'),
]
QUELLE['G-B2-L31-G1F'] = '1781: deutsche Bauform ergänzen'

ER['G-B2-L31-G2F'] = [
 ('Merke für alle Deklinationen: Akkusativ Singular männlich und weiblich endet auf -m;',
  'Merke für die hier geübten regelmäßigen Substantive: Der Akkusativ Singular im Maskulinum und Femininum endet meist auf -m;'),
]
QUELLE['G-B2-L31-G2F'] = '1781: keine ausnahmslose -m-Regel'

ER['G-B2-L32-G1S'] = [
 ('Deshalb gibst du die Vorzeitigkeit im Deutschen meist wieder:',
  'Das Partizip Perfekt Passiv im PC beschreibt hier ein früheres Geschehen. Bei der Übersetzung mit Relativsatz gibst du die Vorzeitigkeit im Deutschen meist so wieder:'),
 ('Merke: PPP mit einer Form von esse = Zeitenbildung im Passiv; PPP ohne esse = PC.',
  'Prüfe zuerst, ob das PPP mit esse das Prädikat bildet. Ist es mit einem Satzglied des übrigen Satzes verbunden, kann es ein PC sein.'),
]
QUELLE['G-B2-L32-G1S'] = '1781: PPP ohne esse nicht immer PC; Zeitregel auf Relativsatz bezogen; 1786: statt "Deshalb"'

ER['G-B2-L32-G2S'] = [
 ('eine passende Subjunktion (hier „nachdem“)',
  'eine passende Subjunktion (bei zeitlicher Vorzeitigkeit etwa „nachdem“)'),
 ('Ein PC kann auch ohne Bezugswort im Satz stehen (siehe Philosophus rogātus adulēscentēs docuit). Das Bezugswort ergänzt du aus dem Zusammenhang; das PC allein ist dann Subjekt oder Objekt.',
  'In Philosophus rogātus adulēscentēs docuit bezieht sich rogātus auf Philosophus. Fehlt ein ausdrückliches Bezugswort, erschließe es aus dem Zusammenhang. Ein substantiviertes Partizip kann selbst Subjekt oder Objekt sein.'),
 ('Das PC-Bonbon hilft beim Übersetzen: 1. Partizip finden (hinteres Ende). 2. Bezugswort suchen (vorderes Ende, KNG-Kongruenz beachten). 3. Angaben dazwischen einklammern (Mitte). 4. Bezugswort und Partizip ohne die Mitte als Satz übersetzen. 5. Die Mitte ergänzen (Urheber „von den Athenern“). 6. Den Rest des Satzes erschließen. 7. Übersetzungsart wählen und das PC einfügen (hier Adverbialsatz, kausal).',
  'Übe die Übersetzung jetzt am Beispiel mit Carneades.'),
]
QUELLE['G-B2-L32-G2S'] = '1781: Philosophus ist Bezugswort; sieben Schritte durch Übungssatz ersetzt; 1786: "hier nachdem"'

ER['G-B2-L32-GESCHAFFT'] = [
 ('Prüfe die KNG-Kongruenz.', 'Prüfe die KNG-Kongruenz (Fall, Zahl und Geschlecht).'),
]
QUELLE['G-B2-L32-GESCHAFFT'] = '1781 (Urteil ok, Hinweis): KNG als Fall, Zahl und Geschlecht erklären; sieben Schritte nur hier'

ER['G-B2-L33-G1F'] = [
 ('An den Präsensstamm kommt das Signal -nt-, dann folgen',
  'Im Nominativ Singular erkennst du das PPA an -ns, in den meisten übrigen Formen an -nt-. An den Präsensstamm kommt dieses Signal, dann folgen'),
 ('Eine Ausnahme ist der Ablativ Singular auf -e (voca-nt-e).',
  'Als Partizip hat es im Ablativ Singular normalerweise -e (voca-nt-e).'),
]
QUELLE['G-B2-L33-G1F'] = '1781: -ns fehlt in der Grundregel'

ER['G-B2-L33-G2S'] = [
 ('Merke: PPA → „während“, PPP → „nachdem“.',
  'Merke: Bei zeitlicher Übersetzung passt zum PPA oft „während“, zum PPP „nachdem“.'),
]
QUELLE['G-B2-L33-G2S'] = '1781: Merksatz auf Zeit beschränken'

ER['G-B2-L34-G1S'] = [
 ('„Indem/Dadurch dass die Römer die Große Mutter holen, wollten sie Hannibal besiegen.“',
  '„Indem/Dadurch dass die Römer die Große Mutter holen ließen, wollten sie Hannibal besiegen.“'),
]
QUELLE['G-B2-L34-G1S'] = '1781: Zeitsprung beseitigen'

ER['G-B2-L34-G2S'] = [
 ('Beispiel: „Die Römer holen die große Mutter und wollen (dadurch) Hannibal besiegen.“',
  'Beispiel: Rōmānī Māgnam Mātrem arcessentēs Hannibalem vincere voluērunt – „Die Römer holen die große Mutter und wollen (dadurch) Hannibal besiegen.“'),
 ('Beiordnung: Du machst das PC zu einem eigenen Hauptsatz;',
  'Beiordnung: Bei der Beiordnung bildest du zwei Hauptsätze. Du machst das PC zu einem eigenen Hauptsatz;'),
 ('Beispiele siehe Formen.',
  'Ein Beispiel ist timōre impulsus – wörtlich „von Furcht angetrieben“, kürzer „aus Furcht“. Weitere Beispiele stehen unter Formen.'),
]
QUELLE['G-B2-L34-G2S'] = '1786: lateinischen Ausgangssatz anzeigen (Buchbeispiel des Schritts); timōre impulsus (aus Formen des Schritts)'

ER['G-B2-L34-GESCHAFFT'] = [
 ('Ein PC als Adverbiale hat vier Sinnrichtungen: temporal, kausal, konzessiv, modal.',
  'Du kennst jetzt vier Sinnrichtungen des adverbialen PC: temporal, kausal, konzessiv, modal.'),
 ('Insgesamt hat das PC fünf Übersetzungsmöglichkeiten:',
  'Du kennst jetzt fünf Wege, ein PC zu übersetzen:'),
]
QUELLE['G-B2-L34-GESCHAFFT'] = '1781: keine erschöpfende Liste'

ER['G-B2-L35-WHF'] = [
 ('Zeiten aus dem Präsensstamm: Zwischen Stamm und Endung steht das Tempuszeichen; weil die Konjugationen verschiedene Zeichen haben, musst du die Konjugation kennen.',
  'Zeiten aus dem Präsensstamm: Im Imperfekt und Futur I kommt zwischen Präsensstamm und Endung ein Tempuszeichen. Im Präsens fehlt es. Weil die Konjugationen verschiedene Zeichen haben, musst du die Konjugation kennen.'),
]
QUELLE['G-B2-L35-WHF'] = '1781: Präsens ohne eigenes Tempuszeichen'

ER['G-B2-L35-GS'] = [
 ('(Frage: Wen hassen die Plebejer? Die Senatoren)',
  '(Frage: Gegen wen richtet sich der Hass? Gegen die Senatoren)'),
 ('Tipp: Ein Subjektsgenitiv ist in der Regel ein Lebewesen, denn nur Lebewesen empfinden.',
  'Tipp: Bei Gefühlswörtern nennt der Subjektsgenitiv meist den Träger des Gefühls.'),
]
QUELLE['G-B2-L35-GS'] = '1782: die Plebejer stehen nicht in odium patrum'

ER['G-B2-L36-G1S'] = [
 ('Im Deutschen übersetzt du ihn oft mit „würde“ („ich würde fragen, er würde loben, sie würden sagen“). Bei starken Verben (zum Beispiel rufen, sehen, kommen, sprechen) nimmst du in der Regel den Konjunktiv II („ich riefe, er sähe, wir kämen, sie sprächen“).',
  'Im Deutschen übersetzt du ihn mit dem Konjunktiv II. Beim Irrealis der Gegenwart kannst du den Konjunktiv II direkt bilden (ich riefe) oder „würde“ mit dem Infinitiv verwenden (ich würde rufen). Mit „würde“ lauten Beispiele: „ich würde fragen, er würde loben, sie würden sagen“. Bei starken Verben (zum Beispiel rufen, sehen, kommen, sprechen) nimmst du in der Regel die direkte Form („ich riefe, er sähe, wir kämen, sie sprächen“).'),
 ('Merke: Konjunktiv Imperfekt → „würde“ oder Konjunktiv II.',
  'Merke: Konjunktiv Imperfekt → Konjunktiv II (direkt oder mit „würde“).'),
]
QUELLE['G-B2-L36-G1S'] = '1782: würde ist ebenfalls Konjunktiv II'

ER['G-B2-L36-G1F'] = [
 ('in der konsonantischen Konjugation (ī) wird das -i- des Stammes zu -e-.',
  'bei der konsonantischen Konjugation mit kurzem i steht im Infinitiv vor -re ein e, etwa in capere.'),
 ('Merkhilfe: audīre-m, esse-m – der Konjunktiv Imperfekt ist der Infinitiv Präsens Aktiv plus Personalendung.',
  'Merkhilfe: Für die hier geübten Verben (audīre-m, esse-m) ist der Konjunktiv Imperfekt der Infinitiv Präsens Aktiv plus Personalendung.'),
 ('passiv „ich würde gerufen (werden)“',
  'passiv „ich würde gerufen werden“'),
]
QUELLE['G-B2-L36-G1F'] = '1782: kurzes i, Merkhilfe nur für geübte Verben, Passivform'

ER['G-B2-L36-G2S'] = [
 ('Merke: Konjunktiv Plusquamperfekt → „hätte“ oder „wäre“.',
  'Merke: Beim Irrealis der Vergangenheit übersetzt du mit „hätte“ oder „wäre“ und dem Partizip II.'),
]
QUELLE['G-B2-L36-G2S'] = '1782: Kontext einschränken'

ER['G-B2-L37-G1S'] = [
 ('Bei „sobald“ steht der Indikativ Perfekt (etwa cōnspēxit). Steht der übergeordnete Satz in der Vergangenheit, übersetzt du dieses Perfekt im Deutschen mit dem Plusquamperfekt („gesehen hatte“).',
  'Bei einem einmaligen Ereignis in der Vergangenheit steht nach cum (prīmum), ubī (prīmum) oder ut (prīmum) im Sinn von „sobald“ oft der Indikativ Perfekt. Ist das Ereignis vor einer vergangenen Handlung geschehen, passt im Deutschen oft das Plusquamperfekt, etwa cōnspēxit – „er hatte gesehen“.'),
 ('cum (prīmum), ubī (prīmum), ut (prīmum) + Indikativ Perfekt = „sobald“.',
  'cum (prīmum), ubī (prīmum), ut (prīmum) + Indikativ Perfekt heißt oft „sobald“.'),
]
QUELLE['G-B2-L37-G1S'] = '1782: Eingrenzung richtig, Häufigkeit (oft) wiederherstellen; keine Satzergänzung als Buchbeleg'

ER['G-B2-L37-GESCHAFFT'] = [
 ('Es gibt vier Sinnrichtungen für Adverbialsätze;',
  'Bisher kennst du vier Sinnrichtungen von Adverbialsätzen;'),
]
QUELLE['G-B2-L37-GESCHAFFT'] = '1782: spätere weitere Arten'

ER['G-B2-L38-G1S'] = [
 ('Verneint steht dafür nē, etwa in ... nē ... parceret.',
  'In einem verneinten Aufforderungssatz bedeutet nē ... parceret etwa „dass er ... nicht schonen solle“.'),
 ('Final (Absicht, Zweck): „damit, um ... zu“, verneint „damit nicht, um nicht ... zu“.',
  'Final (Absicht, Zweck): „damit, um ... zu“; verneint steht nē: „damit nicht, um nicht ... zu“.'),
]
QUELLE['G-B2-L38-G1S'] = '1782: ōrāvērunt freigegeben (durch buchbeispiele gedeckt), adeō behalten, Satzrest ersetzt; 1786: nē im Finalsatz ausdrücklich nennen'
HINWEIS['G-B2-L38-G1S'] = 'ōrāvērunt mit Längenzeichen im ersten o (von ChatGPT 1782 freigegeben, gedeckt durch buchbeispiele[0]); Satz zu nē ... parceret ist ein Fragment, bis der Druck vorliegt.'

ER['G-B2-L38-GESCHAFFTa'] = [
 ('Wird es mit dem Indikativ verbunden, ist es eine Subjunktion für die Zeit: ut (prīmum) = „sobald“.',
  'Als zeitliche Subjunktion mit Indikativ kann ut (prīmum) „sobald“ heißen.'),
]
QUELLE['G-B2-L38-GESCHAFFTa'] = '1782: ut mit Indikativ nicht auf temporal verengen'

ER['G-B2-L38-G2S'] = [
 ('In zwei Fällen heißt nē aber einfach „dass“, ohne Verneinung: nach Ausdrücken des Fürchtens und Achtgebens (timēre, perīculum est, cavēre) und nach Ausdrücken des Hinderns und Abhaltens (impedīre, prohibēre, resistere).',
  'In zwei Fällen übersetzt du nē oft mit „dass“: nach Ausdrücken des Fürchtens und Achtgebens (timēre, perīculum est, cavēre) und nach Ausdrücken des Hinderns und Abhaltens (impedīre, prohibēre, resistere). Bei timēre oder impedīre passt oft „dass“. Bei cavē nē kannst du auch „pass auf, dass ... nicht“ sagen.'),
]
QUELLE['G-B2-L38-G2S'] = '1782: cavēre übersetzungsabhängig'

ER['G-B2-L38-GESCHAFFTb'] = [
 ('nē – quidem bedeutet „nicht – einmal“.',
  'nē ... quidem bedeutet „nicht einmal ...“.'),
 ('Folgt es auf Ausdrücke des Fürchtens, Achtgebens, Hinderns oder Abhaltens, übersetzt du es mit „dass“.',
  'Bei Fürchten oder Hindern passt oft „dass“. Übersetze cavē nē je nach Sinn mit „hüte dich davor“ oder „pass auf, dass ... nicht“.'),
]
QUELLE['G-B2-L38-GESCHAFFTb'] = '1782: wie G2S; nē ... quidem'

ER['G-B2-L39-G1S'] = [
 ('Steht cum mit dem Konjunktiv, hat der Satz andere Sinnrichtungen. Der lateinische Konjunktiv wird im Deutschen mit dem Indikativ übersetzt (lateinischer Konjunktiv → deutscher Indikativ).',
  'Mit Konjunktiv kann cum auch einen Grund, eine Einschränkung oder einen Gegensatz angeben; eine zeitliche Bedeutung bleibt möglich. In diesen Beispielen übersetzt du mit dem deutschen Indikativ.'),
]
QUELLE['G-B2-L39-G1S'] = '1782: zeitliche Bedeutung bleibt möglich'

ER['G-B2-L39-G2S'] = [
 ('Ob Kasus oder Modus folgt, verrät dir die Konstruktion.',
  'Prüfe, ob cum zu einer Wortgruppe im Ablativ gehört oder einen Nebensatz mit eigenem Prädikat einleitet.'),
]
QUELLE['G-B2-L39-G2S'] = '1782: nicht am nächsten Wort festmachen'

ER['G-B2-L41-G2S'] = [
 ('Merke: Der Lokativ (nur a- und o-Deklination) sieht aus wie der Genitiv Singular, zum Beispiel Corinthī „in Korinth“.',
  'Merke: Bei diesen Städtenamen der a- und o-Deklination im Singular sieht der Lokativ aus wie der Genitiv Singular, zum Beispiel Corinthī „in Korinth“.'),
]
QUELLE['G-B2-L41-G2S'] = '1783: Pauschalregel einschränken (domī)'
HINWEIS['G-B2-L41-G2S'] = 'ChatGPT-Anweisung "Nur streichen, schon domī sprengt die Pauschalregel" so gelesen: nur die Pauschalfassung des Merksatzes ersetzen, nichts weiter streichen.'

ER['G-B2-L42-G1S'] = [
 ('Er beantwortet die Frage „Wofür?“, und du übersetzt ihn in der Regel mit „für“.',
  'Du fragst: Für wen oder zu wessen Vorteil geschieht etwas? Bei einem Nachteil fragst du: Zu wessen Schaden? Übersetzen kannst du ihn in der Regel mit „für“.'),
]
QUELLE['G-B2-L42-G1S'] = '1783: Frage für wen / zu wessen Vorteil'

ER['G-B2-L42-G3S'] = [
 ('Der Dativ bei diesen Verben ist ein Dativ des Vorteils.',
  'Bei prōvidēre mit Dativ erfährst du, für wen jemand sorgt.'),
 ('Außerdem: Verben mit Akkusativobjekt heißen transitiv, Verben, die kein Akkusativobjekt haben können, intransitiv.',
  'Außerdem: Ein Verb ist transitiv gebraucht, wenn es ein Akkusativobjekt regiert; sonst ist es intransitiv gebraucht.'),
 ('(intransitiv)', '(In diesem Beispiel steht dēspērābat ohne Objekt)'),
]
QUELLE['G-B2-L42-G3S'] = '1783: Verbgebrauch und Objekt trennen'

ER['G-B2-L43-WHF'] = [
 ('Bei a-, e- und i-Konjugation hängst du -tus, -ta, -tum an den Präsensstamm, und in der e-Konjugation wird das ē des Stammes zu i.',
  'Bei vielen regelmäßigen Verben der a-, e- und i-Konjugation hängst du -tus, -ta, -tum an den Präsensstamm. Bei monēre wird ē zu i.'),
]
QUELLE['G-B2-L43-WHF'] = '1783: wie L30'

ER['G-B2-L43-WHS'] = [
 ('Das PPA und das PPP können als PC ein Adverbiale sein.',
  'Das Partizip Präsens Aktiv (PPA) und das Partizip Perfekt Passiv (PPP) können als verbundenes Partizip (Participium coniunctum, PC) die Umstände einer Handlung erklären.'),
 ('(1) Bestimme Partizip und Bezugswort (KNG).',
  '(1) Bestimme Partizip und Bezugswort und prüfe Fall, Zahl und Geschlecht (KNG).'),
]
QUELLE['G-B2-L43-WHS'] = '1783: Abkürzungen beim Wiedereinstieg auflösen'

ER['G-B2-L43-GS'] = [
 ('(Abl. abs., „losgelöster“ Ablativ) besteht aus einem Substantiv oder Pronomen und einem Partizip (PPP oder PPA), beide im Ablativ: Iocastā amante – „Obwohl Iokaste liebt“.',
  '(Abl. abs., „losgelöster“ Ablativ) besteht in der Form mit Partizip aus einem Substantiv oder Pronomen und einem Partizip (PPP oder PPA), beide im Ablativ: Iocastā amante Oedipūs abdūcitur – „Obwohl Iokaste liebt, wird Ödipus weggebracht.“'),
 ('Er gibt wie das adverbiale PC die Umstände der Haupthandlung an und ist daher ein Adverbiale. Unterschied: Beim PC ist das Bezugswort Satzglied (meist Subjekt oder Objekt); beim Abl. abs. gehört es nicht zum Satz, ist also „losgelöst“.',
  'Der Ablativus absolutus gibt wie das adverbiale PC die Umstände der Haupthandlung an und ist daher ein Adverbiale. Unterschied: Beim PC ist das Bezugswort Satzglied (meist Subjekt oder Objekt). Beim Abl. abs. mit Partizip stehen Bezugswort und Partizip im Ablativ; prüfe, ob das Bezugswort im übrigen Satz eine eigene Aufgabe hat. Dann liegt kein losgelöster Ablativ vor.'),
 ('Du übersetzt ihn wie ein adverbiales PC mit einem Adverbialsatz. Weil er Adverbiale ist, passen wörtliche Übersetzung und Relativsatz nicht.',
  'Du übersetzt den Ablativus absolutus wie ein adverbiales verbundenes Partizip (PC); die ganze Gruppe gibst du hier am besten als Adverbialsatz wieder.'),
 ('„Nachdem der König den Plan gefasst hatte, ...“ (wörtlich: „Nachdem vom König der Plan gefasst worden war ...“)',
  '„Nachdem der König den Plan gefasst hatte, wurde Ödipus weggebracht.“ (wörtlich: „Nachdem vom König der Plan gefasst worden war, wurde Ödipus weggebracht.“)'),
]
QUELLE['G-B2-L43-GS'] = '1783: auch nominal möglich; Pauschalverbot gestrichen; Vollsätze (Buchbeispiele des Schritts); 1786: Satzgliedtest, PC ausformuliert'

ER['G-B2-L44-G2S'] = [
 ('Dazu denkst du dir ein Partizip von esse, das es im Lateinischen nicht gibt.',
  'Denke dir beim Übersetzen eine passende Form von „sein“ dazu. Im Lateinischen steht hier kein Partizip.'),
]
QUELLE['G-B2-L44-G2S'] = '1783: esse hat ein Futurpartizip'

ER['G-B2-L45-G1S'] = [
 ('Meist übersetzt du den Konjunktiv Präsens mit dem Indikativ. Er kommt in der Regel in Nebensätzen vor; dort sagt er, dass sein Geschehen zur gleichen Zeit abläuft wie das des übergeordneten Satzes (Gleichzeitigkeit).',
  'Hier lernst du den Konjunktiv Präsens in Nebensätzen kennen. In unseren Beispielen zeigt er Gleichzeitigkeit an. Im Deutschen passt dann meist der Indikativ.'),
]
QUELLE['G-B2-L45-G1S'] = '1783: Hauptsatzgebrauch möglich'

ER['G-B2-L45-G1F'] = [
 ('Merke: -ā- (in der a-Konjugation -ē-) ist das Signal für den Konjunktiv Präsens.',
  'Merke: -ā- (in der a-Konjugation -ē-) ist das Signal für den Konjunktiv Präsens. Vor -m, -t und -nt wird der lange Vokal kurz, etwa in moneat.'),
 ('Achtung: audiam und audiās kannst du mit audiēs vergleichen:',
  'Achtung: Vergleiche audiam (beide Formen) mit audiās und audiēs:'),
]
QUELLE['G-B2-L45-G1F'] = '1783: Kürzung erklären'

ER['G-B2-L45-G2Sa'] = [
 ('Vor dem Geschehen des übergeordneten Satzes liegt das, was der Konjunktiv Perfekt im Nebensatz nennt (Vorzeitigkeit). Er steht in der Regel in Nebensätzen und wird meist mit dem Indikativ übersetzt.',
  'In den hier geübten Nebensätzen zeigt der Konjunktiv Perfekt, dass etwas vorher geschehen ist (Vorzeitigkeit). Meist übersetzt du mit dem Indikativ.'),
]
QUELLE['G-B2-L45-G2Sa'] = '1783: G2Sa behandelt Perfekt'

ER['G-B2-L45-G2F'] = [
 ('Vorsicht: vocāv-erim (Konjunktiv Perfekt) und vocāv-erō (Futur II) sind sich ähnlich; nur die erste Person Singular unterscheidet sich.',
  'Vorsicht: Ohne Längenzeichen unterscheidet sich im Aktiv nur die erste Person Singular eindeutig, etwa vocāv-erim (Konjunktiv Perfekt) und vocāv-erō (Futur II).'),
]
QUELLE['G-B2-L45-G2F'] = '1783: keine generelle Gleichheit der Quantitäten'

ER['G-B2-L45-G2Sb'] = [
 ('Der Konjunktiv im Nebensatz zeigt das Zeitverhältnis zum übergeordneten Satz.',
  'Für die hier geübte Zeitenfolge gilt als Grundregel: Der Konjunktiv im Nebensatz zeigt das Zeitverhältnis zum übergeordneten Satz.'),
]
QUELLE['G-B2-L45-G2Sb'] = '1783: Grundregel, Konflikt mit Irrealis'

ER['G-B2-L46-G1F'] = [
 ('Entweder zeigt es auf Nahes in der Umgebung des Sprechers („dieser (hier)“) oder auf eine Person oder Sache, die der Sprecher verachtet („dieser (Kerl) da!“).',
  'iste zeigt oft auf etwas bei deinem Gegenüber („dieser da“, „dieser bei dir“). Es kann auch abwertend klingen („dieser Kerl da!“).'),
]
QUELLE['G-B2-L46-G1F'] = '1783: hic und iste vermischt'

ER['G-B2-L47-G1F'] = [
 ('Beim substantivischen Gebrauch gibt es nur Singularformen.',
  'Für den substantivischen Gebrauch lernst du hier die Singularformen von quis und quid.'),
]
QUELLE['G-B2-L47-G1F'] = '1783: Pluralfragen nicht ausschließen'

ER['G-B2-L48-WH2F'] = [
 ('Verben der konsonantischen Konjugation und der konsonantischen Konjugation (ī) erkennst du in den Formen aus dem Präsensstamm an diesen Signalen.',
  'Verben der konsonantischen Konjugation mit und ohne kurzes i erkennst du in den Formen aus dem Präsensstamm an diesen Signalen.'),
 ('Imperfekt Konjunktiv: -rē.',
  'Imperfekt Konjunktiv: -rē bzw. -re- (die Vokallänge wechselt), etwa agerem und agerēs.'),
 ('Ähnlich: agěris (kurzes ĕ) ist Präsens, agēris (langes ē) ist Futur I.',
  'Vergleiche agĕris (Präsens, kurzes ĕ) und agēris (Futur I, langes ē).'),
]
QUELLE['G-B2-L48-WH2F'] = '1783: mit und ohne kurzes i; -re- mit wechselnder Vokallänge; ě durch ĕ ersetzt'

ER['G-B2-L49-G1F'] = [
 ('Ohne Bindevokal stehen nur Formen, bei denen ein r, s oder t auf den Stamm folgt: fer-s, fer-t, fer-tis, fer-ris, fer-tur und im Konjunktiv Imperfekt fer-re-.',
  'Bei fer-s, fer-t, fer-tis, fer-ris, fer-tur und im Konjunktiv Imperfekt fer-re- folgt r, s oder t direkt auf den Stamm; dort steht kein Bindevokal.'),
]
QUELLE['G-B2-L49-G1F'] = '1783: fer! widerspricht nur'

ER['G-B2-L50-WH1F'] = [
 ('Einige enden im Nominativ Singular männlich auf -er: bonus, bona, bonum; miser, misera, miserum; pulcher, pulchra, pulchrum.',
  'Neben bonus, bona, bonum gibt es Formen auf -er wie miser, misera, miserum und pulcher, pulchra, pulchrum.'),
]
QUELLE['G-B2-L50-WH1F'] = '1783: bonus kein -er-Beispiel'

