import json, collections
d='/home/claude/latein/band2/grammatik/'
g=json.load(open(d+'band2_grammatik_GPT.json'))['eintraege']
h=json.load(open(d+'band2_grammatik_L26-37_A.json'))['eintraege']+json.load(open(d+'band2_grammatik_L38-50_A.json'))['eintraege']

# Bewertungen je G-Eintrag: (gewicht, nur_G, nur_H, verdacht, grenzfaelle, kann_G_extra, kann_H_extra, hinweis)
B={}
def b(L,s,gew='',nG=(),nH=(),v=(),gf=(),kG=(),kH=(),hw=''):
    B[(L,s)]=dict(gewicht=gew,nur_in_G=list(nG),nur_in_H=list(nH),verdacht=list(v),grenzfaelle=list(gf),kann_extra_G=list(kG),kann_extra_H=list(kH),hinweis=hw)

b(26,'G1 F','gering',nH=["Konkrete Mehrdeutigkeiten: rēs (Nom. Sg./Nom. Pl./Akk. Pl.), reī (Gen./Dat. Sg.), rēbus (Dat./Abl. Pl.); G sagt nur allgemein 'mehrdeutige Kasusformen'","Bedeutung/Beispiel diēs, diēī m. 'Tag'; Auflösung über 'Textzusammenhang' (G: 'Satzfunktion')"])
b(26,'G2 F','deutlich',nH=["Nom. Sg. auf -us kommt auch in o-Dekl. (dominus) und kons. Dekl. (corpus, corporis) vor, daher Genitiv mitlernen (G: nur allgemein 'genügt allein nicht')","Mehrdeutigkeit der Endung -ūs (Gen. Sg./Nom. Pl./Akk. Pl.)","Lerntipp Endungen der kons. Dekl. nach Genus: m -(o)r/-ōris, -ōs/-ōdis; f -ās/-ātis, -ō/-ōnis, -x/-cis; n -men/-minis, -us/-oris","manus = 'Hand; Schar'"],kG=["uebersetzen: Mehrdeutige Kasus im Satz auflösen (bei H nur im Randhinweis, nicht als Kann)"])
b(27,'G1 S','gering',nG=["Sache als Ursache oder Mittel steht im Ablativ ohne Präposition (H/Buch: 'Sachen u. Ä. ohne Präposition'; laut H-Notiz nennt das Buch den Ablativ nicht ausdrücklich, 'Ursache/Mittel' steht in H nicht)"],gf=["Zuschnitt: G fasst Buchseite 188 (Passiv) und 189 (Angabe des Urhebers) in einem Eintrag zusammen; H hat zwei Einträge (G1 S S.188, G1 S S.189)"],hw="H-Eintrag G1 S S.189 'Angabe des Urhebers' hat in G keinen eigenen Eintrag; Inhalt steht hier. G verweist selbst: 'Die Urheberangabe folgt auf S. 189'.",kH=["Genus Verbi benennen; Aktiv/Passiv unterscheiden (S.188)"])
b(27,'G1 F','gering',nH=["Konkrete Passivendungen -(o)r/-r, -ris, -tur, -mur, -minī, -ntur (Lerntipp: immer gleich); G sagt nur 'passive Personalendung'","Deutsch: werden + Partizip II; Inf.: 'gerufen (zu) werden'"],hw="G schreibt 'Die Bildung setzt sich auf S. 189 fort'. Laut H steht auf S. 189 nur der Block G1 S 'Angabe des Urhebers', keine Formenbildung. Seitenverweis in G am Buch prüfen.")
b(27,'G2 F',hw="H nennt zusätzlich Tempuszeichen konkret (-b-/-bi-/-bu-, 2. Sg. -be-; -a-/-ē-), Lerntipps 'Gespenster-/Kamel-Futur', deutsche Entsprechungen und Betonung (agēris). Inhaltlich deckt G das gleiche ab, nur allgemeiner.",v=["[G] Formulierung 'wo die Silbenform es erhält' (e-Signal mit langem ē) ist unverständlich; fachlich nicht prüfbar, vermutlich Verweis auf die Betonung (H: 'da ē lang ist, wird es betont')"])
b(28,'G1 F','gering',nH=["haec konkret: Nom. Sg. f, Nom. Pl. n, Akk. Pl. n (G: nur 'haec ist mehrdeutig')"],hw="Lerntipp 'Plural wie a-/o-Dekl.' steht in H bei hic, in G bei ille (gleiche Aussage, andere Stelle).")
b(28,'G2 F',hw="Aussage 'Plural nach a-/o-Dekl.' bei G unter ille, bei H unter hic; sonst gleich.")
b(28,'G2 S',hw="Beide: hic nah/Folgendes, ille fern/bekannt, hic = letztgenannt, ille = erstgenannt. G formuliert enger 'bei einem Kontrast', H allgemein 'beim Wiederaufnehmen'.")
b(28,'G+ S',hw="Gleiche Verben (fallī, movērī, vertī; terrērī = selbst erschrecken).")
b(29,'G1 S','gering',nH=["Lerntipp: Tritt zu einem Eigennamen ein Substantiv mit Amt oder Altersangabe, ist es oft ein Prädikativum","Adjektiv als Prädikativum bestimmt Zustand der handelnden Person UND Handlung; als Attribut nur die Person/Sache"])
b(29,'G2 F','deutlich',nH=["Konkrete Bausteine: Kardinalia -decim (11–17), -gintā (20–97, außer vīgintī), -centum (100–199), -centī/-gentī, -ae, -a (200–999); Ordinalia -decimus, -cēsimus/-gēsimus, -centēsimus/-gentēsimus","Beispiele und Regeln für mille/mīlia (duo mīlia; cum duōbus mīlibus); G gibt nur das Prinzip ('Buch erklärt weitere Bausteine')"],v=["[H] 'cum duōbus mīlibus mīlitibus' – bei mīlia ist der Genitiv der Sache (mīlitum) zu erwarten; vermutlich Abschreibfehler oder Buchwortlaut prüfen","[H] Zwischenüberschrift '11–19', Text 'Zahlen 11 bis 17' – interne Unstimmigkeit"],gf=["mille/mīlia: G 'Mīlle bleibt allein unverändert, mīlia wird bei mehreren Tausend flektiert' vs. H 'mille wird nur bei den Zahlen ab 2000 dekliniert' – gleiche Sache, H ungenauer formuliert"],kH=["mille/mīlia richtig deklinieren (nicht als Kann bei G)"])
b(30,'G1 F','gering',nH=["Kons. Konjugation sowie einige Verben der a-/e-/i-Konj. bilden das PPP uneinheitlich (prōmittere → prōmissus); G: 'bei unregelmäßiger Bildung'","Stammformen-Schema Inf., 1. Sg. Präs., 1. Sg. Perf., PPP"])
b(30,'G2 F',hw="Gleich; H ergänzt deutsche Entsprechungen (sein + Partizip II + worden usw.).")
b(31,'G1 F','gering',nH=["Infinitiv Perfekt Passiv = PPP + Infinitiv Präsens von esse (G: 'esse')","Randhinweis: Inf. Präs. → Gleichzeitigkeit, Inf. Perf. → Vorzeitigkeit"])
b(31,'G1 S','gering',nG=["Persönlicher Urheber kann auch hier mit ā/ab + Ablativ erscheinen (fehlt in H-Regel)"],kG=["bilden: mehrdeutigen aktiven AcI passiv umformen (H nur erkennen/übersetzen)"])
b(31,'G2 F',hw="Gleich.")
b(32,'G1 S','deutlich',nH=["Tempusregel für die Übersetzung: lat. Prädikat Präsens → PPP im Perfekt, lat. Vergangenheit → Plusquamperfekt","Lerntipp: PPP + Form von esse = Tempusbildung, PPP ohne esse = PC","Relativsatz-Umformung: Relativpronomen hinter Bezugswort, Partizip wird Prädikat"],kH=["PPP als PC (ohne esse) vom Passiv-Tempus unterscheiden"],hw="H-Notiz: Inhaltsverzeichnis des Buchs nennt hier 'PPA' statt 'PPP' (Druckfehler im Buch?).")
b(32,'G2 S','deutlich',nH=["PC ohne direktes Bezugswort übernimmt allein Subjekt- oder Objektfunktion (G: nur 'aus Kontext erschlossen')","Konkrete Subjunktionen: temporal 'nachdem/als', kausal 'weil'","PC-Bonbon: 7-Schritte-Übersetzungsverfahren (Geschafft S.204)","Randhinweis: PC als Attribut → Relativsatz; PC als Adverbiale → Adverbialsatz"],kH=["PC-Bonbon-Verfahren anwenden; PC ohne direktes Bezugswort erkennen"])
b(33,'G1 F','deutlich',nH=["PPA entspricht dem deutschen Partizip I; Lerntipp: -nt- = Signal lat. PPA","Endungen wie ingēns-Typ: Gen. Sg. -is, Gen. Pl. -ium, Nom./Akk. Pl. n -ia; Ausnahme Abl. Sg. -e (G nennt nur 'einendiges konsonantisches Adjektivmuster' + -e)","Konkrete Sonderformen: iēns/euntis, volēns/volentis, nōlēns/nōlentis","Bindevokal -e- konkret: audi-ē-ns, ag-ē-ns, capi-ē-ns"],v=["[G] 'einendiges konsonantisches Adjektivmuster' ist unscharf: In L31 beschreibt G dieses Muster mit Gen. Pl. -um und Nom./Akk. Pl. n -a (dīves-Typ), das PPA hat laut H aber -ium/-ia (ingēns-Typ). Nicht falsch, aber irreführend."],kH=["PPA aller Konjugationen inkl. Sonderkonjugationen (iēns, volēns, nōlēns) bilden"],gf=["G: Flexion 'folgt überwiegend dem einendigen konsonantischen Muster mit -e im Abl. Sg.' vs. H: 'gleiche Endungen wie ingēns (-ī, -ia, -ium), Ausnahme Abl. Sg. -e' – vereinbar, aber unterschiedlich präzise"])
b(33,'G1 S',hw="Gleich.")
b(33,'G2 S','gering',nH=["Kausale Sinnrichtung konkret 'weil'","Lerntipp: PPA 'während', PPP 'nachdem'"])
b(34,'G1 S','gering',nG=["PPP und PPA behalten ihr jeweiliges Zeitverhältnis (bei H nur als Randhinweis in G2 S: vocāns aktiv/gleichzeitig ↔ vocātus passiv/vorzeitig)"],nH=["Übersetzungen konkret: konzessiv 'obwohl', modal 'indem/dadurch dass'","temporale und kausale Sinnrichtung sind aus L32/L33 bekannt"])
b(34,'G2 S','gering',nH=["Beiordnung: PC als Hauptsatz, Bezugswort wird Subjekt, 'und' + Adverb (z. B. 'dadurch')","Präpositionalausdruck: Partizip wird Substantiv, zugehörige Objekte als Attribut","Empfindungsablativ + PPP: verkürzter Präpositionalausdruck, Partizip wird NICHT übersetzt (G: nur 'genügt die kürzere Wendung')"],kH=["Empfindungsablativ + PPP verkürzt übersetzen"])
b(35,'WH F','deutlich',nH=["a- und i-Konj. bilden in der Regel das v-Perfekt, e-Konj. das u-Perfekt, kons. Konj. uneinheitlich","Bausteinübersicht mit konkreten Tempuszeichen (-bā-, -ēbā-, -b-/-bi-/-bu-, -a-/-ē-, -era-, -er(i)-) und Perfektendungen -ī, -istī, -it, -imus, -istis, -ērunt","Personalendungen aktiv/passiv für alle Konjugationen gleich"])
b(35,'G S','gering',nH=["Beispielsubstantive odium, amor, metus, spēs","Lerntipp: Subjektsgenitive sind in der Regel nur Lebewesen","Objektsgenitiv wird mit zu/für/nach/auf/vor übersetzt (G: nur 'Präpositionalgruppe')"])
b(36,'G1 S','gering',nH=["Starke Verben: Konjunktiv II ohne 'würde' (ich riefe, er sähe)"])
b(36,'G1 F','gering',nH=["Passivendungen konkret; Aktivendungen -m, -s, -t, -mus, -tis, -nt","Sonderkonjugationen konkret: essem, possem, vellem, nōllem, māllem, īrem","Lerntipp: Konj. Imperf. = Inf. Präs. Akt. + Personalendung (bei G als 'Bauvorlage' gleichwertig)"],v=["[H] 'in der kons. Konjugation (ī) wird das -i- des Stamms zu -e-' steht neben 'in der kons. Konjugation wird vor -re der Bindevokal -e- eingefügt': unklare Doppelung (gemeint wohl capere → caperem); inhaltlich nicht falsch"])
b(36,'G2 S','gering',nH=["Konj. Imperfekt und Konj. Plusquamperfekt können kombiniert werden (gemischter Irrealis)"],kH=["Kombinierte Irrealis-Sätze erkennen und wiedergeben"])
b(36,'G2 F','gering',nH=["Konkrete Perfektarten (v-, u-, s-, Reduplikations-, Dehnungs-Perfekt, ohne Veränderung) mit Beispielen","Sonderkonjugationen: fuissem, potuissem, voluissem, nōluissem, māluissem, īssem","Geschafft (S.214): drei Modi Indikativ, Imperativ, Konjunktiv"],kH=["Modi Indikativ, Imperativ, Konjunktiv unterscheiden"])
b(37,'G1 S','gering',nG=["Cum mit Indikativ (Modus ausdrücklich); ubi/ut 'häufig mit primum'"],nH=["Regel: im lateinischen Adverbialsatz steht in der Regel das Perfekt; bei Vergangenheit im Hauptsatz wird es mit Plusquamperfekt übersetzt (G: 'kann nötig sein')"],gf=["G: Plusquamperfekt 'kann nötig sein' vs. H: Perfekt 'wird' mit Plusquamperfekt übersetzt – Modalität unterschiedlich"],v=["[H] 'Im Lateinischen steht in der Regel im Adverbialsatz das Perfekt' ist als Allgemeinregel zu weit (H-eigenes Beispiel 'cum formam mutāverō' = Futur II); vermutlich Buchwortlaut zum Beispielsatz – am Buch prüfen"])
b(37,'G2 S','gering',nH=["Faktisches quod nach: bene/male ēvenit, bene/male facere, bonum/malum est (G: nur 'gut/schlecht trifft', 'wertende Wendungen')","quod als Relativpronomen Nom./Akk. Sg. n = 'das' (Abgrenzung)"])
b(38,'G1 S','gering',nH=["Wunsch-/Aufforderungssätze im Deutschen oft mit 'sollen' oder zu-Infinitiv","Konsekutives ut: Hinweiswörter adeō, tantus im übergeordneten Satz","ut/nē bedeuten mit Konjunktiv 'dass/damit', 'dass nicht/damit nicht'"])
b(38,'G2 S','gering',nH=["Beispiele: timēre, perīculum est, cavēre; impedīre, prohibēre, resistere","Randhinweis: nē ist hier ohne Verneinung zu übersetzen (G: 'typischerweise dass')"])
b(39,'G1 S',gf=["G: 'Im Deutschen steht meist der Indikativ' vs. H: 'wird mit dem Indikativ übersetzt' – G vorsichtiger"],hw="Sonst gleich (vier Sinnrichtungen, tamen als Signal).")
b(39,'G2 S',hw="Gleich; H gibt die deutschen Entsprechungen (Geschafft-Kästchen) vollständig.")
b(40,'G1 S',hw="Gleich; H mit Beispielen (hīs ipsīs verbīs usw.).")
b(40,'G1 F','gering',nH=["Nom. Sg. m lautet ipse (nicht ipsus)"],gf=["G: 'folgt weitgehend ille' vs. H: 'genauso dekliniert wie ille … nur Nom./Akk. Sg. n ipsum' – G weniger streng"],kG=["übersetzen: Bezug und Hervorhebung wiedergeben (bei H nicht als Kann)"])
b(40,'G2 S','gering',nH=["Verbliste: facere/reddere 'machen zu', vocāre/dīcere 'nennen/bezeichnen als', putāre/dūcere/habēre 'halten für', sē praestāre 'sich erweisen'","Bekannte Verben werden mit doppeltem Akk. anders übersetzt"])
b(41,'G1 F',hw="Gleich; H nennt zusätzlich 'trotzdem' als Wiedergabe bei Gegensatz (G: 'aber auch').")
b(41,'G2 S','gering',nH=["Richtung/Ort bei Ländernamen auch mit Präposition in (in Graeciam venīre, in Graeciā esse)","Ausgangspunkt auch mit ā/ab oder ē/ex","Lerntipp: Lokativ (nur a-/o-Dekl.) entspricht dem Gen. Sg.","Bedeutungen: domum 'nach Hause', domī 'zu Hause', domō 'von zu Hause weg'"])
b(42,'G1 S',hw="Gleich; H nennt Frage 'Wofür?'.")
b(42,'G2 S',hw="Gleich; H nennt Frage 'Wozu?', Wendungen (crīminī dare, auxiliō venīre) und Doppeldativ-Beispiel (G: 'Daneben kann ein eigener Dativ den Begünstigten nennen').")
b(42,'G3 S','gering',nH=["Der Dativ dieser Verben ist ein Dativ des Vorteils","Intransitive Verben können ein Dativobjekt haben (Ariadna Thēseō adest); Beispielverben prōspicere, cōnsulere, temperāre"])
b(43,'WH F',hw="Gleich.")
b(43,'WH S','gering',nH=["Vier Sinnrichtungen temporal/kausal/konzessiv/modal; beim temporalen PC PPA gleichzeitig, PPP vorzeitig","Beiordnung = Hauptsatz mit 'und' + Adverb; Präpositionalausdruck = Substantivierung mit Präposition","Vorgehen in vier Schritten (a)–(d)"],kH=["Sinnrichtung temporal/kausal/konzessiv/modal erkennen"])
b(43,'G S','deutlich',nH=["Abl. abs. kann niemals wörtlich oder als Relativsatz übersetzt werden (Randhinweis)","Sinnrichtungen temporal, kausal, konzessiv, modal","Lerntipp: Partizip + Nomen im Ablativ = Abl. abs.","Abl. abs. mit PPP oft im Deutschen aktiv übersetzbar"],kH=["Abl. abs. nie wörtlich oder als Relativsatz übersetzen"])
b(44,'G1 S',hw="Gleich.")
b(44,'G2 S','gering',nH=["Wendungen: duce, rēge, auctōre, vīvā, invītō (Tabelle)"],kH=["Wendungen des nominalen Abl. abs. kennen"])
b(45,'G1 S',hw="Gleich.")
b(45,'G1 F','gering',nH=["Moduszeichen -ā- (a-Konj. -ē-) mit Lerntipp","Konj. Präs./Fut. I nur in der 1. Sg. der i-/kons. Konj. gleich (audiam), übrige Formen am Moduszeichen unterscheidbar (G: 'bei einigen Formen')","Sonderkonjugationen: esse, posse (pos-sim), velle, nōlle, mālle, īre"])
b(45,'G2 S',hw="Inhalt der Zeitenfolge (G: 'Übersicht S. 233') steht in H im eigenen Eintrag 'G2 S (Zeitenfolge)' S.233; aussagegleich.")
b(45,'G2 F','gering',nH=["Alle Perfektarten (v-, u-, s-, Redupl.-, Dehnungsperfekt, ohne Veränderung) bilden das Konj. Perf. gleich; Sonderkonjugationen ebenso","Geschafft (S.233): Verbform vollständig bestimmen nach Person, Numerus, Modus, Tempus, Genus Verbi"],kH=["Verbform vollständig bestimmen (Person, Numerus, Modus, Tempus, Genus Verbi)"],hw="Konj. Perf. Akt. = Fut. II Akt.: G 'außerhalb der 1. Sg. fallen zusammen', H 'nur in der 1. Sg. verschieden' – aussagegleich.")
b(46,'G1 F',hw="Gleich. H-Notiz: Gen. Sg. 'istīus' am Buch prüfen (Längenzeichen).")
b(46,'G2 S','gering',nG=["Im Deutschen kann statt des Genitivs eine andere Ergänzung stehen, etwa mit 'nach'"],nH=["Beispieladjektive cōnscius, cupidus, īgnārus, memor; Lerntipp: auch im Deutschen Adjektive mit Genitiv (eingedenk, bewusst)"])
b(47,'G1 S',hw="Gleich.")
b(47,'G1 F','gering',nH=["Substantivisches Interrogativpronomen 'kommt nur im Singular vor' (G: nur 'hier im Singular behandelt')","quod dreifach: Subjunktion 'weil/dass', Relativpronomen 'das', adj. Interrogativpronomen 'welches?'"],gf=["G: 'werden hier im Singular behandelt' vs. H: 'kommen nur im Singular vor' – Aussagestärke unterschiedlich"],v=["[H] 'Die Formen kommen nur im Singular vor' ist sachlich so nicht haltbar, wenn es um quis/quid allgemein geht (Plural wird mit Formen von quī, quae gebildet); vermutlich Buchwortlaut zur Tabelle – am Buch prüfen"])
b(47,'G2 S','gering',nH=["Konkrete Einleitungen: Interrogativadverb ubī, cūr; Fragepartikel num, -ne = 'ob'; utrum … an, -ne … an, … an = 'ob … oder'","Deutsch: Indikativ oder Konjunktiv"])
b(48,'WH1 S','gering',nH=["Zuordnung konkret: cum (als/nachdem, da/weil, obwohl, während); ut (dass, damit/um zu, (so)dass, Verneinung ut nōn); nē (dass nicht, damit nicht; nach Fürchten/Hindern 'dass'); indirekte Fragen (quis, num/-ne, utrum … an, ubī/cūr)"])
b(48,'WH2 F','gering',nH=["Signaltabelle: Präs. Ind. kein Signal, Konj. Präs. -ā-, Imperf. -ēbā-, Konj. Imperf. -rē, Fut. I -a- (1. Sg.)/-ē-","Kurzes ĕ (agěris, Präs.) vs. langes ē (agēris, Fut. I)","Stammformen capere, capiō, cēpī, captum"],kH=["kurzes ĕ (Präs.) von langem ē (Fut. I) unterscheiden"])
b(49,'G1 F','deutlich',nH=["Weitere Formen: Inf. Präs. ferre/ferrī, Imperativ fer!/ferte!, PPA ferēns/ferentis, Inf. Perf. tulisse, Inf. Perf. Pass. lātum esse","Nur Formen mit r, s, t nach dem Stamm ohne Bindevokal (fers, fert, fertis, ferris, fertur; ferre-)","Komposita afferre, auferre, cōnferre, īnferre, referre"],v=["[G] 'vor r, s oder t kann der Bindevokal entfallen' – fachlich ist der Wegfall hier zwingend (fers, fert, fertis), nicht fakultativ; 'kann' ist unscharf"],gf=["G: 'kann der Bindevokal entfallen' vs. H: 'Nur die Formen, bei denen auf den Stamm ein r, s oder t folgt, werden ohne Bindevokal gebildet'"],kH=["Komposita von ferre erkennen"])
b(49,'G2 F',hw="Gleich.")
b(50,'WH1 F',hw="Gleich; H mit Beispielen zur Endigkeit (ingēns, mortālis, celer).")
b(50,'WH2 F',hw="Gleich.")
b(50,'WH2 S',hw="Gleich.")

# Zuordnung
used=set(); pairs=[]
for e in g:
    c=[i for i,x in enumerate(h) if x['lektion']==e['lektion'] and x['schritt']==e['schritt']]
    if len(c)>1: c=[i for i in c if h[i]['seite']==e['seite']] or c
    assert len(c)==1
    i=c[0]; used.add(i); x=h[i]
    bw=B[(e['lektion'],e['schritt'])]
    ge={k['art'] for k in e['kann']}; he={k['art'] for k in x['kann']}
    kg=[f"{k['art']}: {k['text']}" for k in e['kann'] if k['art'] not in he]
    kh=[f"{k['art']}: {k['text']}" for k in x['kann'] if k['art'] not in ge]
    wid=[]
    if wid: ein='widerspruch'
    elif bw['nur_in_G'] or bw['nur_in_H']: ein='ergaenzungen'
    else: ein='ohne_unterschied'
    pairs.append(dict(lektion=e['lektion'],schritt_G=e['schritt'],schritt_H=x['schritt'],seite_G=e['seite'],seite_H=x['seite'],
        titel_G=e['titel'],titel_H=x['titel'],einstufung=ein,gewicht_ergaenzung=bw['gewicht'] if ein=='ergaenzungen' else '',
        widersprueche=wid,nur_in_G=bw['nur_in_G'],nur_in_H=bw['nur_in_H'],verdacht=bw['verdacht'],grenzfaelle=bw['grenzfaelle'],
        kann_nur_in_G=kg+bw['kann_extra_G'],kann_nur_in_H=kh+bw['kann_extra_H'],hinweis=bw['hinweis']))
nurH=[dict(lektion=h[i]['lektion'],schritt=h[i]['schritt'],seite=h[i]['seite'],titel=h[i]['titel']) for i in range(len(h)) if i not in used]
json.dump(dict(erlaeuterung="G = ChatGPT-Fassung (64 Einträge), H = Helfer-Fassung (77 Einträge). einstufung: ohne_unterschied / ergaenzungen / widerspruch. gewicht_ergaenzung: gering = Details/Beispiele/konkrete Formen zu einer in der anderen Fassung nur allgemein genannten Aussage; deutlich = eigenständiger Regelpunkt fehlt in der anderen Fassung. grenzfaelle = unterschiedliche Aussagestärke ohne logischen Widerspruch.",
  paare=pairs,schritte_nur_in_G=[],schritte_nur_in_H=nurH),open('/home/claude/ergebnisse/band2_grammatik_G_gegen_H.json','w'),ensure_ascii=False,indent=1)

# Markdown
cnt=collections.Counter(p['einstufung'] for p in pairs)
gew=collections.Counter(p['gewicht_ergaenzung'] for p in pairs if p['einstufung']=='ergaenzungen')
o=[]
w=o.append
w("# Band 2 Grammatik: ChatGPT-Fassung (G) gegen Helfer-Fassung (H)\n")
w("Nur Textvergleich der beiden JSON-Dateien; nicht am Buch geprüft. 'Verdacht' = wirkt nach Lateinwissen sachlich auffällig, keine Entscheidung wer recht hat.\n")
w("## 1. Zuordnung der Einträge\n")
w(f"- G: {len(g)} Einträge, H: {len(h)} Einträge. Zugeordnet über Lektion + Schritt-Kennung (kein Fall mit doppelter Kennung in G): **{len(pairs)} Paare**.")
w("- Abweichende Kennung: **keine** (alle 64 Kennungen stimmen überein). Abweichende Seite: **keine** (alle 64 Seitenzahlen stimmen überein).")
w("- Schritte nur in G: **keine**.")
w(f"- Schritte nur in H: **{len(nurH)}** (11 Geschafft-Kästchen, 2 weitere Zuschnitte), siehe Tabelle.\n")
w("| Lektion | Kennung in H | Seite | Titel in H | Anmerkung |\n|---|---|---|---|---|")
anm={ (27,'G1 S',189):"Eigener Block 'Angabe des Urhebers'; in G in den Eintrag 27 G1 S (S.188) eingearbeitet",
      (45,'G2 S (Zeitenfolge)',233):"Inhalt in G in 45 G2 S (S.232) enthalten; H-Notiz: Kennung im Buch ggf. nur 'S'/G2 S, am Buch prüfen",
      (32,'Geschafft',204):"PC-Bonbon: in H zusätzlich in 32 G2 S eingearbeitet; in G nicht erfasst",
      (36,'Geschafft',214):"" }
for n in nurH:
    a=anm.get((n['lektion'],n['schritt'],n['seite']),"Übersicht/Zusammenfassung ('Geschafft!'), in G nicht erfasst" if n['schritt']=='Geschafft' else "")
    w(f"| {n['lektion']} | {n['schritt']} | {n['seite']} | {n['titel']} | {a} |")
w("\nHinweis: Weitere Geschafft-Inhalte stecken in H bereits in Einträgen (36 G2 F: Modi; 39 G2 S: cum-Übersicht; 45 G1/G2 F). In G fehlen sie.\n")
w("**Titel:** Nur eine sachliche Abweichung im Zuschnitt: G 27 G1 S 'Funktion des Passivs und Urheber' (S.188) vereint zwei H-Einträge ('Verb: Passiv' S.188 und 'Angabe des Urhebers' S.189). Alle anderen Titel sind sinngemäß gleich (H meist ausführlicher, z. B. mit Zusatz 'Verb:', 'Pronomen:').")
w("**Seitenverweise innerhalb von G zum Prüfen:** G 27 G1 F sagt 'Bildung setzt sich auf S. 189 fort', laut H steht auf S.189 nur der Urheber-Block. G 45 G1 F nennt 'Sonderformen auf S. 232', H führt die Sonderkonjugationen im Block S.231 (Punkt 5) ohne Seitenangabe.\n")
w("## 2. Inhaltsvergleich der Regel-Texte je Paar\n")
w("Legende: **o** = ohne inhaltlichen Unterschied, **E** = mit Ergänzungen (gering/deutlich), **W** = Widerspruch. Spalten 'nur G' / 'nur H' = fachliche Punkte, die in der anderen Fassung fehlen. Es wurde kein Widerspruch im strengen Sinn gefunden; Fälle mit unterschiedlicher Aussagestärke stehen als 'Grenzfall'.\n")
cur=None
for p in pairs:
    if p['lektion']!=cur:
        cur=p['lektion']; w(f"\n### Lektion {cur}\n"); w("| Schritt (Seite) | Wertung | nur in G | nur in H | Grenzfall / Verdacht / Hinweis |\n|---|---|---|---|---|")
    ws={'ohne_unterschied':'o','ergaenzungen':'E '+p['gewicht_ergaenzung'],'widerspruch':'W'}[p['einstufung']]
    ex=[]
    ex+=["Grenzfall: "+x for x in p['grenzfaelle']]
    ex+=["**Verdacht** "+x for x in p['verdacht']]
    if p['hinweis']: ex.append(p['hinweis'])
    f=lambda L:'<br>'.join('- '+x for x in L) if L else ''
    w(f"| {p['schritt_G']} ({p['seite_G']}) | {ws} | {f(p['nur_in_G'])} | {f(p['nur_in_H'])} | {'<br>'.join(ex)} |")
w("\n## 3. Kann-Aussagen\n")
w("**Systematisch:** G gibt bei jedem Eintrag die drei Arten erkennen/bilden/übersetzen an. H lässt vor allem bei Satzlehre-Schritten (S) die Art 'bilden' weg, mehrfach auch 'übersetzen' bei Formenlehre-Schritten. Gezählt: G hat mindestens eine Art, die H fehlt, bei "+str(sum(1 for p in pairs if any(k.split(':')[0] in ('bilden','uebersetzen','erkennen') for k in p['kann_nur_in_G'])))+" von 64 Paaren; H hat nie eine Art, die G fehlt.\n")
w("**Konkrete Fähigkeiten nur in G** (Auswahl, Rest siehe JSON `kann_nur_in_G`):")
for p in pairs:
    if p['kann_nur_in_G'] and any(k.startswith('bilden') for k in p['kann_nur_in_G']) and p['lektion'] in (27,31,36,37,40,44,28):
        w(f"- L{p['lektion']} {p['schritt_G']}: "+'; '.join(p['kann_nur_in_G']))
w("\n**Konkrete Fähigkeiten nur in H:**")
for p in pairs:
    ex=[k for k in p['kann_nur_in_H']]
    if ex: w(f"- L{p['lektion']} {p['schritt_G']}: "+'; '.join(ex))
w("\n## 4. Zusammenfassung\n")
w(f"- Paare gesamt: **{len(pairs)}**")
w(f"- ohne inhaltlichen Unterschied: **{cnt['ohne_unterschied']}**")
w(f"- mit Ergänzungen: **{cnt['ergaenzungen']}** (davon deutlich: {gew['deutlich']}, gering: {gew['gering']}); Ergänzungen stehen fast ausschließlich in H (H ist detaillierter), nur in G: 27 G1 S, 31 G1 S, 34 G1 S, 37 G1 S, 46 G2 S (jeweils gering)")
w(f"- mit Widerspruch: **{cnt['widerspruch']}**\n")
w("**Widersprüche:** keine.\n")
w("**Grenzfälle (unterschiedliche Aussagestärke, kein logischer Widerspruch):**")
for p in pairs:
    for x in p['grenzfaelle']: w(f"- L{p['lektion']} {p['schritt_G']}: {x}")
w("\n**Verdachtsfälle nach Lektion:**")
for p in pairs:
    for x in p['verdacht']: w(f"- L{p['lektion']} {p['schritt_G']}: {x}")
w("\n**Weitere Prüfpunkte aus den H-Notizen (Feld 'unsicher'):** L32 Inhaltsverzeichnis nennt 'PPA' statt 'PPP'; L45 Kennung der Zeitenfolge; L46 Gen. Sg. istīus; L50 Kennungen im Inhaltsverzeichnis; L27/L35 Längenzeichen.")
open('/home/claude/ergebnisse/band2_grammatik_G_gegen_H.md','w').write('\n'.join(o)+'\n')
print(cnt,gew,len(nurH))
