# Von mir gepflegte Tabelle (eigen, ungeprueft). Felder je Eintrag:
# (praesens ('' = aus Bestand), perfekt, ppp ('' = keins), ppp_hinweis, klasse, regelmaessig, sicherheit, grund/hinweis, zweifel_am_bestand)
INTR = ("intransitiv: Wörterbücher geben -ātum, das PPP wird kaum gebraucht (nur unpersönlich)")
A_INTR = {"properare","laborare","cenare","cessare","desperare","ambulare","festinare","errare","volare",
          "habitare","appropinquare","vacare","supplicare","dubitare","pugnare","navigare","imperare"}
KA="a-Konjugation"; KE="e-Konjugation"; KI="i-Konjugation"; KK="konsonantische Konjugation"
KG="konsonantische Konjugation mit i-Erweiterung"
SOHNE="Perfekt mit Präsensbedeutung"
# Manuelle Eintraege (alles ausser regelmaessige -are / -ire / e-Muster)
M = {
"gaudere": ("gaudeō","gāvīsus sum","","Semideponens: Perfekt mit sum, kein eigenes PPP",KE,"nein","sicher","",""),
"poscere": ("","popōscī","","kein PPP",KK,"nein","sicher","",""),
"effugere": ("","effūgī","","kein PPP (Part. Fut. effugitūrus selten)",KG,"nein","wahrscheinlich","Komposit von fugere; Part. Fut. selten.",""),
"fugere": ("","fūgī","","kein PPP; Schulbücher nennen oft das Part. Fut. fugitūrus",KG,"nein","wahrscheinlich","PPP fugitum nur selten belegt, Schulbücher unterschiedlich.",""),
"adesse": ("","affuī","","kein PPP; Part. Fut. affutūrus",KK+" (esse-Kompositum)","nein","sicher","",""),
"abesse": ("","āfuī","","kein PPP; Part. Fut. āfutūrus",KK+" (esse-Kompositum)","nein","sicher","",""),
"posse": ("","potuī","","kein PPP",KK+" (unregelmäßig)","nein","sicher","",""),
"resistere": ("","restitī","","kein PPP",KK,"nein","sicher","",""),
"stare": ("","stetī","","kein PPP gebräuchlich (Part. Fut. statūrus; manche Listen: statum)",KA+" (unregelmäßig)","nein","wahrscheinlich","Schulbücher nennen entweder statum oder nur das Part. Fut.",""),
"prodesse": ("","prōfuī","","kein PPP; Part. Fut. prōfutūrus",KK+" (esse-Kompositum)","nein","sicher","",""),
"bibere": ("","bibī","bibitum","",KK,"nein","wahrscheinlich","PPP bibitum in Schulbüchern uneinheitlich (teils nur 'bibī' ohne PPP).",""),
"pergere": ("","perrēxī","perrēctum","",KK,"nein","wahrscheinlich","PPP perrēctum belegt, in Schulbüchern oft weggelassen.",""),
"velle": ("","voluī","","kein PPP",KK+" (unregelmäßig)","nein","sicher","",""),
"nolle": ("","nōluī","","kein PPP",KK+" (unregelmäßig)","nein","sicher","",""),
"malle": ("","māluī","","kein PPP",KK+" (unregelmäßig)","nein","sicher","",""),
"parcere": ("","pepercī","","kein PPP; Part. Fut. parsūrus",KK,"nein","wahrscheinlich","Perfekt auch parsī belegt; Bestand pepercī wird übernommen.",""),
"consistere": ("","cōnstitī","","kein PPP",KK,"nein","sicher","",""),
"vivere": ("","vīxī","vīctum","PPP nur unpersönlich/selten; Part. Fut. vīctūrus",KK,"nein","wahrscheinlich","PPP vīctum selten, Schulbücher oft ohne PPP.",""),
"tenere": ("","tenuī","tentum","",KE,"nein","sicher","",""),
"instare": ("","īnstitī","","kein PPP",KA+" (unregelmäßig)","nein","sicher","",""),
"ruere": ("","ruī","rutum","PPP selten; Part. Fut. ruitūrus",KK,"nein","unsicher","PPP rutum/ruitum schwankt in Wörterbüchern; Schulbücher meist ohne PPP.",""),
"ardere": ("","ārsī","","kein PPP; Part. Fut. ārsūrus",KE,"nein","wahrscheinlich","Länge des a in ārsī schwankt (Positionslänge).","Bestand schreibt ārsī (Lemma) und arsī (Anhang/Kasten); das a ist von Natur kurz (ardeō), vor rs nur Positionslänge: Schreibung uneinheitlich."),
"fallere": ("","fefellī","falsum","",KK,"nein","sicher","",""),
"ignoscere": ("","īgnōvī","īgnōtum","",KK,"nein","wahrscheinlich","PPP īgnōtum selten (meist unpersönlich).",""),
"praeesse": ("","praefuī","","kein PPP; Part. Fut. praefutūrus",KK+" (esse-Kompositum)","nein","sicher","",""),
"discere": ("","didicī","","kein PPP",KK,"nein","sicher","",""),
"occidere-2": ("","óccidī","","kein PPP im Bestand; Wörterbuch: occāsum, Part. Fut. occāsūrus",KK,"nein","wahrscheinlich","Bestand setzt '–'; Akzentzeichen statt Längen im Bestand.","Bestand schreibt Akzent (óccidō, óccidī) statt Längenzeichen; Perfekt von occidere (untergehen) ist occidī, a und i kurz, also keine Länge zu setzen."),
"metuere": ("","metuī","","kein PPP",KK,"nein","sicher","",""),
"praestare": ("","praestitī","","kein PPP (Bestand '–'); Wörterbuch: praestitum",KA+" (unregelmäßig)","nein","wahrscheinlich","Wörterbuch kennt praestitum, Bestand führt '–'.",""),
"solere": ("","solitus sum","","Semideponens: Perfekt mit sum, kein eigenes PPP",KE,"nein","sicher","",""),
"quiescere": ("","quiēvī","","kein PPP (Bestand '–'); Wörterbuch: quiētum",KK,"nein","wahrscheinlich","Bestand setzt '–'; Wörterbuch kennt quiētum.",""),
"crescere": ("","crēvī","","kein PPP (Bestand '–'); Wörterbuch: crētum selten",KK,"nein","wahrscheinlich","Bestand setzt '–'; crētum selten.",""),
"cadere": ("","cécidī","","kein PPP; Part. Fut. cāsūrus",KK,"nein","wahrscheinlich","Bestand schreibt Akzent statt Länge.","Bestand cécidī mit Akut; richtig wäre cecidī (beide e kurz), Akzent ist kein Längenzeichen."),
"remanere": ("","remānsī","","kein PPP (Bestand '–'); Part. Fut. remānsūrus",KE,"nein","wahrscheinlich","Komposit von manēre, PPP remānsum selten.",""),
"cernere": ("cernō","crēvī","crētum","",KK,"nein","unsicher","Bestand führt kein Perfekt ('–'); cernere (unterscheiden) hat crēvī, crētum, in Schulbüchern aber oft nur als Kompositum (dēcernere) genannt.",""),
"interesse": ("","interfuī","","kein PPP; Part. Fut. interfutūrus",KK+" (esse-Kompositum)","nein","sicher","",""),
"manere": ("","mānsī","mānsum","PPP selten (Bestand '–')",KE,"nein","wahrscheinlich","Bestand setzt '–'; mānsum selten.",""),
"accidere": ("","áccidit","","kein PPP; nur 3. Person (unpersönlich)",KK+" (unpersönlich)","nein","wahrscheinlich","Bestand gibt nur 3. Sg. an (áccidit, áccidit); Akzent statt Längenzeichen.","Bestand schreibt Akzent (áccidit); lange Silbe gibt es nicht, accidit hat kurzes i in beiden Formen. Praesens und Perfekt sind formgleich (accidit)."),
"restare": ("","restitī","","kein PPP",KA+" (unregelmäßig)","nein","sicher","",""),
"deesse": ("","dēfuī","","kein PPP; Part. Fut. dēfutūrus",KK+" (esse-Kompositum)","nein","sicher","",""),
"visere": ("","vīsī","","kein PPP (Bestand '–'); Wörterbuch: vīsum",KK,"nein","wahrscheinlich","Bestand setzt '–'.",""),
"superesse": ("","superfuī","","kein PPP; Part. Fut. superfutūrus",KK+" (esse-Kompositum)","nein","sicher","",""),
"convalescere": ("","convaluī","","kein PPP",KK,"nein","sicher","",""),
"dolere": ("","doluī","","kein PPP; Part. Fut. dolitūrus",KE,"nein","sicher","",""),
"vereri": ("","veritus sum","","Deponens: PPP im Perfekt enthalten",KE+" (Deponens)","nein","sicher","",""),
"intueri": ("","intuitus sum","","Deponens: PPP im Perfekt enthalten",KE+" (Deponens)","nein","sicher","",""),
"polliceri": ("","pollicitus sum","","Deponens: PPP im Perfekt enthalten",KE+" (Deponens)","nein","sicher","",""),
"fateri": ("","fassus sum","","Deponens: PPP im Perfekt enthalten",KE+" (Deponens)","nein","sicher","",""),
"loqui": ("","locūtus sum","","Deponens: PPP im Perfekt enthalten",KK+" (Deponens)","nein","sicher","",""),
"reri": ("","ratus sum","","Deponens: PPP im Perfekt enthalten",KE+" (Deponens)","nein","sicher","",""),
"proficisci": ("","profectus sum","","Deponens: PPP im Perfekt enthalten",KK+" (Deponens)","nein","sicher","",""),
"queri": ("","questus sum","","Deponens: PPP im Perfekt enthalten",KK+" (Deponens)","nein","sicher","",""),
"oriri": ("","ortus sum","","Deponens: PPP im Perfekt enthalten; Part. Fut. oritūrus",KG+" (Deponens, Infinitiv -īrī)","nein","wahrscheinlich","Mischform: Infinitiv orīrī wie i-Konjugation, Präsens orior wie konsonantisch (orerīs/orīris).",""),
"uti": ("","ūsus sum","","Deponens: PPP im Perfekt enthalten",KK+" (Deponens)","nein","sicher","",""),
"consequi": ("","cōnsecūtus sum","","Deponens: PPP im Perfekt enthalten",KK+" (Deponens)","nein","sicher","",""),
"mori": ("","mortuus sum","","Deponens: PPP im Perfekt enthalten; Part. Fut. moritūrus",KG+" (Deponens)","nein","sicher","",""),
"confiteri": ("","cōnfessus sum","","Deponens: PPP im Perfekt enthalten",KE+" (Deponens)","nein","sicher","",""),
"audere": ("","ausus sum","","Semideponens: Perfekt mit sum, kein eigenes PPP",KE,"nein","sicher","",""),
"confidere": ("","cōnfīsus sum","","Semideponens: Perfekt mit sum, kein eigenes PPP",KK,"nein","sicher","",""),
"reverti": ("","revertī","","Perfekt aktiv (revertī); PPP reversum/reversus (aktiver Sinn); Bestand führt kein PPP",KK+" (Deponens im Präsens, Perfekt aktiv)","nein","wahrscheinlich","Revertī wird im Perfekt aktiv gebildet (Semideponens im Präsensstamm); PPP in Schulbüchern uneinheitlich.",""),
"videri": ("","vīsus sum","","Deponens-ähnlich (Passiv von vidēre): PPP im Perfekt enthalten",KE+" (Passiv/Deponens)","nein","sicher","",""),
"sequi": ("","secūtus sum","","Deponens: PPP im Perfekt enthalten",KK+" (Deponens)","nein","sicher","",""),
"tueri": ("","tuitus sum","","Deponens: PPP im Perfekt enthalten (selten tūtus sum)",KE+" (Deponens)","nein","unsicher","Bestand führt kein Perfekt ('–'); tuitus sum ist selten, Schulbücher geben es oft nicht an.",""),
"pati": ("","passus sum","","Deponens: PPP im Perfekt enthalten",KG+" (Deponens)","nein","sicher","",""),
"fieri": ("","factus sum","","Semideponens: Perfekt mit sum, kein eigenes PPP",KK+" (unregelmäßig, Passiv zu facere)","nein","sicher","",""),
"irasci": ("","īrātus sum","","Deponens: PPP im Perfekt enthalten",KK+" (Deponens)","nein","sicher","",""),
"sapere": ("","sapīvī","","kein PPP",KG,"nein","wahrscheinlich","Perfekt sapīvī neben sapiī/sapuī; Bestand sapīvī wird übernommen.",""),
"meminisse": ("meminī","meminī","","kein PPP; Perfektpräsens (kein Präsens, Imperativ mementō)",KK+" (Perfektpräsens)","nein","sicher","",""),
"odisse": ("ōdī","ōdī","","kein PPP; Perfektpräsens (kein Präsens); Part. Fut. ōsūrus",KK+" (Perfektpräsens)","nein","sicher","","Bestand: Lemma ōdī (mit Länge), Anhang/Kasten odī (ohne Länge); ō ist lang, also ōdī."),
"adipisci": ("","adeptus sum","","Deponens: PPP im Perfekt enthalten",KK+" (Deponens)","nein","sicher","",""),
"frui": ("","frūctus sum","","Deponens: PPP im Perfekt enthalten; Part. Fut. fruitūrus",KK+" (Deponens)","nein","unsicher","Perfekt schwankt zwischen frūctus sum und fruitus sum.",""),
"insequi": ("","īnsecūtus sum","","Deponens: PPP im Perfekt enthalten",KK+" (Deponens)","nein","sicher","",""),
"nasci": ("","nātus sum","","Deponens: PPP im Perfekt enthalten; Part. Fut. nātūrus",KK+" (Deponens)","nein","sicher","",""),
"alloqui": ("","allocūtus sum","","Deponens: PPP im Perfekt enthalten",KK+" (Deponens)","nein","sicher","",""),
"venerari": ("","venerātus sum","","Deponens: PPP im Perfekt enthalten",KA+" (Deponens)","ja","sicher","",""),
"contemplari": ("","contemplātus sum","","Deponens: PPP im Perfekt enthalten",KA+" (Deponens)","ja","sicher","",""),
"philosophari": ("","philosophātus sum","","Deponens: PPP im Perfekt enthalten",KA+" (Deponens)","ja","sicher","",""),
}
# regelmaessige Deponentien -ari: -atus sum
DEP_A = {"arbitrari":"arbitrātus sum","precari":"precātus sum","versari":"versātus sum","opinari":"opīnātus sum",
 "conari":"cōnātus sum","mirari":"mīrātus sum","minari":"minātus sum","hortari":"hortātus sum","morari":"morātus sum",
 "admirari":"admīrātus sum"}
DEP_A_Zeug = {}
# i-Konjugation regelmaessig
I_REG = {"dormire","scire","nescire","servire","custodire","impedire","punire","finire"}
I_SONDER = {"saevire": ("","saevīvī","","kein PPP (saevītum nur unpersönlich); Perfekt auch saeviī",KI,"nein","unsicher","Perfekt schwankt zwischen saevīvī und saeviī, PPP praktisch nicht gebräuchlich.","")}
# e-Konjugation regelmaessig: -ui, -itum
E_ITUM = {"debere","tacere","habere","exercere","placere","terrere","prohibere","praebere","perterrere",
          "coercere","deterrere","merere","apparere"}
E_KEIN = {"timere","studere","carere","iacere","valere","arcere","splendere"}
M["experiri"] = ("","expertus sum","","Deponens: PPP im Perfekt enthalten",KI+" (Deponens)","nein","sicher","","")
FUT = {"carere":"Part. Fut. caritūrus","iacere":"Part. Fut. iacitūrus","valere":"Part. Fut. valitūrus"}
