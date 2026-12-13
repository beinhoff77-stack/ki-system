# -*- coding: utf-8 -*-
"""Redaktionelle Eingriffe Fassung 7 an den Regeltexten (Basis: regel_neu aus feinarbeit9_vorschlaege).
ERSETZ[id] = Liste (alt_teil, neu_teil): Teilstring in regel_neu wird ersetzt (muss genau einmal vorkommen).
VOLL[id]   = kompletter Neutext (eigenstaendig neu strukturiert).
QUELLE[id] = woher der Eingriff stammt."""

ERSETZ = {}
VOLL = {}
QUELLE = {}

# ---------------- Fachkorrekturen 1766 / 1758 / 1768 (Teilersetzungen) ----------------
ERSETZ['G-B1-L01-G3Fa'] = [(
 "Bei sedēre heißen die Formen sede-t und sede-nt; der Stammvokal ē steht in den Tabellen verkürzt als sede-.",
 "Bei sedēre ist das ē des Stammes vor -t und -nt kurz: sedet, sedent (in den Tabellen als sede-t und sede-nt).")]
QUELLE['G-B1-L01-G3Fa'] = '1766: Kürzung kein Tabellenphänomen'

ERSETZ['G-B1-L01-G4F'] = [(
 "Zum Vergleich sind die Singularformen in der Tabelle grau gesetzt.",
 "Vergleiche den Singular mit dem Plural, etwa dominus und dominī.")]
QUELLE['G-B1-L01-G4F'] = '1766: graue Tabelle fehlt'

ERSETZ['G-B1-L02-G2F'] = [(
 "Geschafft!: Jetzt kennst du zwei Modi (Aussageweisen; Singular: Modus). Der Indikativ ist die Wirklichkeitsform: Servī properant. – „Die Sklaven eilen.“ Der Imperativ ist die Befehlsform: Properāte! – „Beeilt euch!“.",
 "Geschafft!: Jetzt kennst du zwei Modi (Singular: Modus): den Indikativ (Wirklichkeitsform) und den Imperativ (Befehlsform). Indikativ: Servī properant. – „Die Sklaven eilen.“ Imperativ: Properāte! – „Beeilt euch!“.")]
QUELLE['G-B1-L02-G2F'] = '1758/1768: „Aussageweisen“ weniger schulüblich'

ERSETZ['G-B1-L04-G2F'] = [(
 "im Plural hängt -ite an (col-i-te!, cupi-te!).",
 "im Plural kommt -ite an den Stamm (col-i-te!); bei cupĕre, cupiō bildest du den Plural mit cupi- + -te (cupi-te!).")]
QUELLE['G-B1-L04-G2F'] = '1766: widersprüchliche Vokallänge (Vorlage); Formen unverändert, Erklärsatz ohne Längenbehauptung'

ERSETZ['G-B1-L05-G1F'] = [(
 "Nur der Nom. Sg. hat keine eigene Endung; alle weiteren Kasus besitzen eine: mercātōr-em „den/einen Händler“.",
 "Der Nom. Sg. hat keine eigene Endung; die übrigen Kasus haben eine (bei Neutra ist der Akkusativ allerdings gleich dem Nominativ). Bei mercātor erkennst du den Akkusativ Singular an -em: mercātōr-em „den/einen Händler“.")]
QUELLE['G-B1-L05-G1F'] = '1766: Neutra ausnehmen'

ERSETZ['G-B1-L05-G2S'] = [(
 "das Prädikatsnomen dagegen kann bei esse nie fehlen.",
 "Nur wenn esse als Bindewort dient, brauchst du eine Ergänzung wie amīcus in Mārcus amīcus est.")]
QUELLE['G-B1-L05-G2S'] = '1766: Schlusssatz widerspricht Vollverb'

ERSETZ['G-B1-L07-G1F'] = [(
 "steht im Gen. Sg. ein doppeltes ī: fīli-us, Gen. fīli-ī.",
 "endet der Gen. Sg. auf -ī: fīli-us, Gen. fīli-ī. In fīli-ī steht das kurze i des Basisteils direkt vor dem langen ī der Endung.")]
QUELLE['G-B1-L07-G1F'] = '1766: kein zweifaches langes ī (Vorlage „Doppel-ī“); Formen unverändert'

ERSETZ['G-B1-L09-G2S'] = [
 ("Merke: „in den Tempel (hinein)“ nennt eine Richtung (Wohin?) und steht mit Akkusativ; „im Tempel“ nennt einen Ort (Wo?) und steht mit Ablativ.",
  "Merke: in templum – „in den Tempel (hinein)“ nennt eine Richtung (Wohin?) und hat im Lateinischen den Akkusativ; in templō – „im Tempel“ nennt einen Ort (Wo?) und hat den Ablativ."),
 ("Auch im Deutschen unterscheiden Kasus zwischen Richtung (Akkusativ) und Ort (Dativ).",
  "Bei den deutschen Wechselpräpositionen steht auf die Frage „Wohin?“ der Akkusativ, auf „Wo?“ der Dativ."),
 ("verlangen (siehe Tabelle).", "verlangen.")]
QUELLE['G-B1-L09-G2S'] = '1757/1758/1768: Wechselpräpositionen begrenzen, Sprachvergleich, Tabellenverweis gelöscht'

ERSETZ['G-B1-L10-G2F'] = [(
 "Es wird nach der Tabelle dekliniert.",
 "is, ea, id verändern ihre Form je nach Fall, Zahl und Geschlecht.")]
QUELLE['G-B1-L10-G2F'] = '1766: Tabellenverweis (Formen stehen als Tabelle in formen)'

ERSETZ['G-B1-L12-G2F'] = [(
 "Die Pluralformen des Relativpronomens zeigt die Tabelle.",
 "Im Nominativ Plural heißen die Formen quī, quae, quae, im Akkusativ quōs, quās, quae.")]
QUELLE['G-B1-L12-G2F'] = '1766: Tabelle fehlt'

ERSETZ['G-B1-L16-G1S'] = [(
 "Auf Deutsch gibst du es stets mit dem Präteritum wieder.",
 "Im Erzähltext passt im Deutschen meist das Präteritum.")]
QUELLE['G-B1-L16-G1S'] = '1766: „stets“ zu absolut'

ERSETZ['G-B1-L19-G2F'] = [(
 "Nur ūnus („ein“), duo („zwei“) und trēs („drei“) werden dekliniert, alle anderen haben bloß eine Form.",
 "Von den Grundzahlen bis 100 beugst du ūnus („ein“), duo („zwei“) und trēs („drei“); die übrigen haben nur eine Form. Auch Hunderter ab 200 werden gebeugt.")]
QUELLE['G-B1-L19-G2F'] = '1766: Hunderter'

ERSETZ['G-B1-L20-G2F'] = [(
 "Nominativ fehlt, Genitiv ist selten.",
 "Dieses Reflexivpronomen hat keine Nominativformen; der Genitiv kommt nur selten vor.")]
QUELLE['G-B1-L20-G2F'] = '1758: präziser und verständlicher'

ERSETZ['G-B1-L22-G1S'] = [(
 "Im Beispielsatz steht das Plusquamperfekt incenderant im Nebensatz und das Perfekt fūgit im Hauptsatz.",
 "Beispiel: Aenēās ex urbe Trōiā, quam Graecī anteā incenderant, fūgit. – „Aeneas floh aus der Stadt Troja, die die Griechen vorher in Brand gesetzt hatten.“ Das Plusquamperfekt incenderant („hatten in Brand gesetzt“) steht im Nebensatz, das Perfekt fūgit („floh“) im Hauptsatz; incenderant geschah vor fūgit.")]
QUELLE['G-B1-L22-G1S'] = '1758/1768: Beispielsatz einblenden (Buchbeispiel aus buchbeispiele des Schritts), beide Formen übersetzt'

ERSETZ['G-B1-L23-G1F'] = [
 ("und von capere („fangen“, kons. Konj. mit ī): capiam, capiēs, capiet, capiēmus, capiētis, capient.",
  "und von capere („fangen“, kons. Konj. mit ī): capiam, capiēs, capiet, capiēmus, capiētis, capient. capere bildet das Futur mit kurzem i im Stamm, etwa capiam."),
 ("(Kasten unten, S.233)", "(S.233)")]
QUELLE['G-B1-L23-G1F'] = '1766: wie L04, „Kasten unten“ entfernt; Formen unverändert'

ERSETZ['G-B1-L24-G1S'] = [
 ("Steht das Subjekt lateinisch noch vor dem Nebensatz, gehört es auf Deutsch in den Nebensatz hinein: „Weil Aeneas ein neues Troja gründen wollte, kam er nach Italien.“",
  "Im Aeneas-Beispiel („Weil Aeneas ein neues Troja gründen wollte, kam er nach Italien.“) kannst du den Namen in den deutschen Nebensatz ziehen."),
 ("Die Subjunktion dum – „während“ (nur in dieser Bedeutung!) und postquam – „nachdem“ haben im Lateinischen immer dasselbe Tempus wie der Satz, den sie einleiten (absoluter Tempusgebrauch), und sie bestimmen das Zeitverhältnis zur übergeordneten Handlung: dum + Präsens = Gleichzeitigkeit; postquam + Perfekt = Vorzeitigkeit (S.235).",
  "Bei dum im Sinn von „während“ (nur in dieser Bedeutung!) steht hier das Präsens für Gleichzeitigkeit, bei postquam – „nachdem“ das Perfekt für Vorzeitigkeit (absoluter Tempusgebrauch, S.235). Das gilt auch dann, wenn der Hauptsatz in der Vergangenheit steht.")]
QUELLE['G-B1-L24-G1S'] = '1766: Subjunktion hat kein Tempus, Subjektregel zu weit (Teilung in drei Karten bleibt offen)'

ERSETZ['G-B1-L24-G2S'] = [(
 "Beides liegt in der Zukunft, doch Amulius muss erst von den Söhnen Rhea Silvias gehört haben (Futur II: audīverit), ehe er handeln kann (Futur I: aget).",
 "Beispiel: Quid Amūlius aget, sī dē fīliīs Rhēae Silviae audīverit? – „Was wird Amulius tun, wenn er von den Söhnen Rhea Silvias gehört hat?“ Beides liegt in der Zukunft: Erst wird Amulius davon gehört haben (audīverit), dann wird er handeln (aget).")]
QUELLE['G-B1-L24-G2S'] = '1758/1768: Beleg mit Übersetzung ergänzt (Buchbeispiel des Schritts), Einstiegssatz nach 1768'

ERSETZ['G-B3-L51-G2Fa'] = [(
 "Mit einem Adverb beschreibt man, auf welche Art und Weise oder unter welchen Umständen etwas geschieht (hier: „ungerecht, grausam“).",
 "Ein Adverb sagt dir zum Beispiel, wie jemand handelt oder unter welchen Umständen etwas geschieht.")]
QUELLE['G-B3-L51-G2Fa'] = '1758/1768: Klammer ohne Einstiegsbeispiel entfernt'

ERSETZ['G-B3-L53-GS-F'] = [
 ("S: Eine Entsprechung", "S (Satzlehre): Eine Entsprechung"),
 ("Als PC lässt es sich mit einem Relativsatz übersetzen",
  "Als Participium coniunctum (PC) – ein Partizip, das sich auf ein Satzglied bezieht und es näher beschreibt – lässt es sich mit einem Relativsatz übersetzen"),
 ("F (Bildung des PFA):", "F (Formenlehre, Bildung des PFA):")]
QUELLE['G-B3-L53-GS-F'] = '1758/1768: PC ausgeschrieben, S/F aufgelöst'

ERSETZ['G-B3-L54-G1F'] = [(
 "Er kommt ausschließlich im AcI vor.",
 "Hier lernst du den Infinitiv Futur im AcI kennen.")]
QUELLE['G-B3-L54-G1F'] = '1766: auch NcI'

ERSETZ['G-B3-L54-G3S'] = [(
 "Manchmal steht in einem lateinischen Nebensatz für die Nachzeitigkeit das PFA mit esse im Konjunktiv.",
 "Entscheide zuerst, ob die Handlung im Nebensatz später stattfindet. Dafür kann das PFA mit einer Form von esse im Konjunktiv stehen.")]
QUELLE['G-B3-L54-G3S'] = '1768: Kontextkorrektur (Zeitfolge daneben anzeigen: App)'

ERSETZ['G-B3-L55-G2S'] = [(
 "Im Lateinischen bleibt der Kasus des Verbs erhalten",
 "Bei ars bene dicendī beschreibt bene das Sprechen; du übersetzt „die Kunst, gut zu reden“. Im Lateinischen bleibt der Kasus des Verbs erhalten")]
QUELLE['G-B3-L55-G2S'] = '1766: a/b ohne Beispiel'

ERSETZ['G-B3-L58-G1F'] = [(
 "Deponentien haben im Lateinischen ausschließlich passive Formen, sind aber aktiv zu verstehen (pollice-or – „ich verspreche“, arbitr-or – „ich glaube“). Im Deutschen darfst du sie deshalb nie als Passiv wiedergeben.",
 "Die finiten Formen der Deponentien sehen passiv aus, haben aber aktive Bedeutung (pollice-or – „ich verspreche“, arbitr-or – „ich glaube“). Im Deutschen darfst du sie deshalb nie als Passiv wiedergeben."),
 ("(dēpōnere – „ablegen“).", "(dēpōnere – „ablegen“). Bei den Partizipien lernst du später auch aktive Formen kennen.")]
QUELLE['G-B3-L58-G1F'] = '1766: Konflikt mit L59'

ERSETZ['G-B3-L59-G2F'] = [(
 "Das PPP des Deponens ist immer aktiv zu übersetzen, ansonsten entsprechen die Möglichkeiten den regulären Verben.",
 "Das Partizip Perfekt eines Deponens übersetzt du hier aktiv; achte dabei auf das Zeitverhältnis. Ansonsten entsprechen die Möglichkeiten den regulären Verben.")]
QUELLE['G-B3-L59-G2F'] = '1766: „immer“'

# ---------------- Volltexte (Korrektur und/oder neu strukturiert) ----------------
VOLL['G-B1-L12-G1S'] = ("Ein Relativsatz ist ein Nebensatz, der ein Nomen genauer beschreibt, meist als Attribut. Eingeleitet wird er vom Relativpronomen; vor diesem kann auch eine Präposition stehen. "
 "Das Nomen, auf das sich der Relativsatz bezieht, heißt Bezugswort. In Numerus und Genus richtet sich das Relativpronomen nach dem Bezugswort (NG-Kongruenz): Satz a: Rūfus (Sg. m) → quī (Sg. m); Satz b: Scintilla (Sg. f) → cuius (Sg. f). "
 "Der Kasus hängt dagegen davon ab, welche Aufgabe das Pronomen im Relativsatz erfüllt: In Satz a ist quī Subjekt und steht darum im Nominativ, in Satz b ist cuius ein Genitivattribut zu parentēs und steht im Genitiv. "
 "Tipp: Wie in jedem Satz fragst du auch im Relativsatz nach den Satzgliedern.")
QUELLE['G-B1-L12-G1S'] = '1766 („beginnt immer“) + nah-Neustrukturierung'

VOLL['G-B1-L14-G2F'] = ("Die drei Verben velle, nōlle und mālle haben im Perfekt dasselbe Muster, das u-Perfekt (Stamm + -u- + Perfektendungen): voluī („ich habe gewollt“), nōluī („ich habe nicht gewollt“), māluī („ich habe lieber gewollt“).")
QUELLE['G-B1-L14-G2F'] = '1758/1768: Layoutnotiz „Absatzzählung“ gestrichen + nah-Neustrukturierung'

VOLL['G-B1-L16-G2F'] = ("Die Verben velle, nōlle und mālle bilden das Imperfekt mit dem Zeichen -ēbā- und den Imperfektendungen: volēbam („ich wollte“), volēbās, volēbat, volēbāmus, volēbātis, volēbant; nōlēbam („ich wollte nicht“), nōlēbās, nōlēbat, nōlēbāmus, nōlēbātis, nōlēbant; mālēbam („ich wollte lieber“), mālēbās, mālēbat, mālēbāmus, mālēbātis, mālēbant. "
 "Bei esse kommen an era- die gewohnten Imperfektendungen. Für das Imperfekt von posse (pot-esse) stellst du pot- vor die Imperfektform von esse, etwa pot-eram.")
QUELLE['G-B1-L16-G2F'] = '1766: Gleichung verwechselt Infinitiv und Tempus + nah-Neustrukturierung'

VOLL['G-B1-L20-G2S'] = ("Bezieht sich ein Pronomen auf das Subjekt seines Satzes zurück, steht das reflexive Personalpronomen. Fehlt dieser Rückbezug (nicht-reflexiv), nimmst du die passende Form von is, ea, id (L10 G2 S; S.225). "
 "Merke dir diese Gruppe gemeinsam („Spiegelpronomina“): suus, sua, suum; sibi, sē, sēcum. sē, sibi und suus verweisen in diesen Beispielen auf das Subjekt.")
QUELLE['G-B1-L20-G2S'] = '1766: kein allgemeiner s-Test + nah-Neustrukturierung'

VOLL['G-B3-L58-G2F'] = ("Deponentien bilden die Tempora des Perfektstamms wie das Passiv, nämlich mit dem Partizip Perfekt und einer Form von esse. Verbinde pollicitus, -a, -um mit einer passenden Form von esse, etwa pollicitus sum – „ich habe versprochen“:\n"
 "– Ind. Perf.: pollicitus sum\n– Ind. Plqupf.: pollicitus eram\n– Fut. II: pollicitus erō\n– Konj. Perf.: pollicitus sim\n– Konj. Plqupf.: pollicitus essem")
QUELLE['G-B3-L58-G2F'] = '1758/1768: als fünf Zeilen gesetzt, Satz aus 1768'

VOLL['G-B3-L61-WHS'] = ("Wiederholung: Genitiv und Ablativ erfüllen im Satz mehrere Aufgaben.\n"
 "Genitiv:\n"
 "– Subjektsgenitiv: Der Kaiser sorgt – cūra imperātōris, „die Sorge des Kaisers“\n"
 "– Objektsgenitiv: Man sorgt sich um den Kaiser – cūra imperātōris, „die Sorge um den Kaiser“\n"
 "– Genitiv der Zugehörigkeit: officium imperātōris, „die Aufgabe des Kaisers“; Imperātōris est cīvibus cōnsulere, „es ist die Aufgabe des Kaisers, für die Bürger zu sorgen“\n"
 "Ablativ:\n"
 "– ohne Präposition stehen: Mittel, Grund, Vergleich und Zeit\n"
 "– Trennung: entweder mit ā, ab, dē, ē, ex, sine oder ohne Präposition\n"
 "– Ausgangspunkt: entweder mit ā, ab, ē, ex oder ohne Präposition\n"
 "– Ort: entweder mit in oder ohne Präposition")
QUELLE['G-B3-L61-WHS'] = '1758/1768: nach Kasus gegliedert, Liste statt Fließsatz (Beispiele zu den Ablativen fehlen in der Vorlage)'

VOLL['G-B3-L63-GESCHAFFT'] = ("Der Dativ hat vier Funktionen:\n"
 "– Besitzer: „Ich habe viele Bücher“ heißt Mihī multī librī sunt.\n"
 "– Vorteil: „Lasst uns alte Bücher für uns sammeln!“ heißt Librōs antīquōs nōbīs colligāmus!\n"
 "– Zweck: cūrae esse bedeutet „sich kümmern um“, cordī esse „am Herzen liegen“, odiō esse „hassen“.\n"
 "– Urheber: Nōbīs librī legendī sunt kann man „Die Bücher müssen von uns gelesen werden“ oder „Wir müssen die Bücher lesen“ übersetzen.")
QUELLE['G-B3-L63-GESCHAFFT'] = '1758/1768: „für uns sammeln“, vier Einträge als Liste'

VOLL['G-B3-L65-G1F'] = ("Perfektpräsentien sind Verben, die nur Formen des Perfektstamms haben, aber wie ein Präsens übersetzt werden: meminisse = sich erinnern, ōdisse = hassen. "
 "Bei meminī und ōdī hat die Perfektform Gegenwartsbedeutung; die übrigen Zeiten des Perfektstamms verschieben sich entsprechend: Perfekt → Präsens (meminī = ich erinnere mich), Plusquamperfekt → Imperfekt (memineram = ich erinnerte mich), Futur II → Futur I (meminerō = ich werde mich erinnern). "
 "Der Grund: Bei manchen Verben meint der Präsensstamm den Beginn eines Vorgangs und der Perfektstamm sein Ergebnis; darum braucht das Deutsche oft andere Wörter. "
 "Randkasten: Die Stammformen (Inf. Perf. meminisse, 1. P. Sg. Perf. meminī) bestehen nur aus Formen des Perfektstamms.")
QUELLE['G-B3-L65-G1F'] = '1766: Perfektstamm ≠ Perfekt + nah-Neustrukturierung'

VOLL['G-B3-L67-GESCHAFFT'] = ("Welche Aufgaben hat der Konjunktiv im Hauptsatz? Nach Tempus geordnet:\n"
 "– Konj. Plqupf.: Optativ (unerfüllbar, Vergangenheit), Irrealis (Vergangenheit)\n"
 "– Konj. Perf.: Prohibitiv, Potentialis\n"
 "– Konj. Imperf.: Optativ (unerfüllbar, Gegenwart), Deliberativ (Vergangenheit), Irrealis (Gegenwart)\n"
 "– Konj. Präs.: Optativ (erfüllbar, Gegenwart), Jussiv, Hortativ, Potentialis, Deliberativ (Gegenwart)")
QUELLE['G-B3-L67-GESCHAFFT'] = '1758/1768: Liste statt Absatz + nah-Neustrukturierung'

# ---------------- nur Neustrukturierung (nah-Texte ohne fachliche Korrektur) ----------------
VOLL['G-B1-L07-G1S'] = ("Der Genitiv ist im Satz ein Attribut: Er hängt an einem Substantiv, erklärt es genauer und nennt häufig den Besitzer. "
 "Beispiel: Amīcī (Subjekt) audiunt (Prädikat) clāmōrem (Objekt im Akkusativ) Rōmānōrum (Attribut im Genitiv).")
VOLL['G-B1-L07-G2F'] = ("Viele Substantive der kons. Deklination sehen im Nom. Sg. anders aus als der Basisteil, an den die Endungen treten. Deshalb gehört der Genitiv zur Lernform: adulēscēns – adulēscent-is, senex – sen-is. "
 "Manche dieser Substantive bekommen im Gen. Pl. außerdem ein -i-: adulēscēns (Nom. Sg.), adulēscentium (Gen. Pl.). Der Wortschatz nennt das ausdrücklich: adulēscēns, adulēscentis m; Gen. Pl.: adulēscentium – der Jugendliche, der junge Mann. "
 "Zur Unterscheidung der Deklinationen: senex, sen-is, m gehört zur kons. Deklination, sīgnum, sīgnī, n zur o-Deklination. "
 "Lerne Substantive darum immer als Dreiergruppe aus Nom. Sg., Gen. Sg. und Genus; so siehst du sofort, zu welcher Deklination sie zählen und wo die Endung anschließt.")
VOLL['G-B1-L08-G+F'] = ("Auch bei den Neutra der kons. Deklination gilt die Neutrumregel: Nom. und Akk. haben jeweils dieselbe Form, und im Plural enden beide Fälle auf -a.")
VOLL['G-B1-L14-G2S'] = ("Von velle und mālle gibt es keinen Imperativ, wohl aber von nōlle: nōlī (Singular), nōlīte (Plural). Mit einem Infinitiv verbunden verneint er den Befehl, es entsteht ein Verbot (L14 Ü5).")
VOLL['G-B1-L15-G1F'] = ("Zusätzlich zum v- und u-Perfekt (L13 G1 F, G2 F) gibt es vier weitere Arten der Perfektbildung; die Personalendungen bleiben immer dieselben. "
 "Das Reduplikationsperfekt verdoppelt die erste Silbe des Stammes: curr- wird zu cucurr- (cucurrī „ich bin gelaufen“). Dabei ändert sich manchmal auch der Stammvokal: parcō → pepercī „ich habe geschont“. "
 "Beim s-Perfekt endet der Stamm auf -s-: rīdē- → rīs- (rīsī „ich habe gelacht“). Für den Stammauslaut gelten zwei Regeln: -d- und -t- fallen vor -s- aus (rīdē- → rīs-), und -c- oder -g- verschmelzen mit dem s zu x, das wie „ks“ klingt: dīc- → dīx-. "
 "Selten verändert sich der Stamm noch auf andere Weise, etwa sūmō → sūmpsī „ich habe genommen“.")
VOLL['G-B1-L15-G2F'] = ("Dehnungsperfekt (S.212): Hier wird der Stammvokal gedehnt, also lang gesprochen: videō → vīdī „ich habe gesehen“ (vidē- → vīd-). Manchmal ändert sich außerdem der Vokal: faciō → fēcī „ich habe gemacht“. "
 "Wichtig: Wenn das Perfekt unregelmäßig ist, lernst du die Stammformen mit (Inf., 1. P. Sg. Präs., 1. P. Sg. Perf.): facere, faciō, fēcī – „machen, tun, ausführen“ (L15 Ü8). "
 "Perfekt ohne Stammveränderung (S.213): Der Präsensstamm bleibt im Perfekt unverändert: comprehend- → comprehend- (comprehendī „ich habe ergriffen“). Darum sehen die 3. P. Sg. und die 1. P. Pl. in beiden Tempora gleich aus, und der Zusammenhang entscheidet: comprehendit heißt „er ergreift“ oder „er hat ergriffen“, comprehendimus „wir ergreifen“ oder „wir haben ergriffen“. "
 "Geschafft!: Jetzt kennst du alle sechs Möglichkeiten, das Perfekt zu bilden (Tabelle). Meist haben a- und i-Konjugation ein v-Perfekt, die e-Konjugation ein u-Perfekt; bei der kons. Konjugation gibt es keine einheitliche Regel. Bei unregelmäßigen Verben lernst du die Stammformen mit, z. B. dīcere, dīcō, dīxī – „sagen, sprechen, reden“.")
VOLL['G-B1-L18-G1S'] = ("Geschafft! (S.219): Du kennst nun zwei Infinitive (L18 Ü4). Der Infinitiv Präsens nennt ein Geschehen, das im selben Moment abläuft wie die übergeordnete Handlung: Gleichzeitigkeit (Infinitiv der Gleichzeitigkeit). "
 "Der Infinitiv Perfekt dagegen steht für ein Geschehen, das vorher stattfand: Vorzeitigkeit (Infinitiv der Vorzeitigkeit). Merke: Inf. Präs. → Gleichzeitigkeit; Inf. Perf. → Vorzeitigkeit. "
 "Für die Übersetzung gilt beim Infinitiv Perfekt: Er sagt immer, dass etwas der übergeordneten Handlung vorausging. Im deutschen dass-Satz setzt du deshalb ein Tempus ein, das früher liegt als das Tempus des übergeordneten Satzes: übergeordnetes Präsens → Perfekt; Vergangenheitstempus → Plusquamperfekt.")
VOLL['G-B1-L18-G2S'] = ("Wie lange etwas dauert, sagt der Akkusativ der zeitlichen Ausdehnung (Frage: „Wie lange?“). Im Deutschen hilft oft das nachgestellte „lang“: multās hōrās – „viele Stunden lang“.")
VOLL['G-B1-L21-G1F'] = ("Das Imperfekt von īre lautet ībam, ībās, ībat, ībāmus, ībātis, ībant; der Imperativ heißt im Singular ī!, im Plural īte!. Grundlage ist der Präsensstamm ī- („gehen“); folgt darauf ein Vokal, wird aus ī- meist e-.")
VOLL['G-B3-L57-G2F'] = ("ADJEKTIVISCH: Man setzt ali- vor die Formen des adjektivischen Interrogativpronomens (T3.4), die mit dem Relativpronomen quī übereinstimmen (ali- + -quī). Nur im Nom. Sg. f und im Nom. und Akk. Pl. n heißt es -qua statt -quae (ali-qua). "
 "Beispiel: ali-quī – „irgend-einer“; adjektivisches Indefinitpronomen = ali- + adjektivisches Interrogativpronomen bzw. Relativpronomen. "
 "SUBSTANTIVISCH: Hier steht ali- vor dem substantivischen Interrogativpronomen quis (ali- + -quis; T3.5); diese Formen gibt es nur im Singular. Beispiel: ali-quis – „irgend-wer“; substantivisches Indefinitpronomen = ali- + substantivisches Interrogativpronomen. "
 "Nach sī, nē, nisī und num kann ali- entfallen (L57 Ü7d). Merke: sī, nē, nisī, num → ali fällt aus.")
VOLL['G-B3-L60-G1F'] = ("Geschafft!: Es gibt nun drei Arten von Verben: reguläre Verben (monēre, moneō, monuī, monitum), Deponentien (verērī, vereor, veritus sum) und Semideponentien (solēre, soleō, solitus sum). "
 "Semideponentien sind „halbe“ Deponentien: Einen Teil ihrer Formen bilden sie aktiv, den anderen passiv. Meist sind die Tempora des Präsensstamms aktiv (gaudeō = ich freue mich) und die des Perfektstamms passiv, nämlich mit Partizip Perfekt und sum (gāvīsus sum = ich habe mich gefreut). "
 "Bei revertī ist es umgekehrt: Der Präsensstamm ist passiv, der Perfektstamm aktiv (revertī = ich bin zurückgekehrt). Für die Übersetzung spielt das keine Rolle: Alle Formen haben aktive Bedeutung.")
VOLL['G-B3-L61-G2S'] = ("Genitiv des geteilten Ganzen: Er steht, wenn nur ein Teil einer Gesamtmenge gemeint ist – die Menge ist pecūnia, der Teil paulum. "
 "Vier Fälle: nach einem Substantiv: cōpia pecūniae = eine Menge Geld; nach einem Adverb: satis pecūniae = genug Geld; nach einem Pronomen: aliquid pecūniae = etwas Geld, quis hominum = wer von den Menschen; nach einem Adjektiv: paulum pecūniae = wenig Geld.")
VOLL['G-B3-L62-WHF'] = ("Beispiele: vocandī = des Rufens, agendī = des Handelns. Diese Formen gehören zum Gerundium. Es besteht aus dem Signal -nd- und den Endungen der o-Deklination (Neutrum), ist ein Verbalsubstantiv und wird im Deutschen wie ein substantivierter Infinitiv wiedergegeben.")
VOLL['G-B3-L62-GF'] = ("Gerundium und Gerundivum unterscheiden sich in der Konstruktion: Beim Gerundium bleibt das Objekt im Akkusativ (occāsiō pūgnam fīniendī). Beim Gerundivum steht das Objekt als Genitivattribut, und das Gerundivum gleicht sich ihm in KNG an (occāsiō pūgnae fīniendae). "
 "Das Gerundivum ist ein Verbaladjektiv mit dem Signal -nd- und den Endungen -us, -a, -um der a- und o-Deklination; es wird wie diese Adjektive dekliniert, steht stets in KNG-Kongruenz zu seinem Bezugswort (occāsiō pūgnae celeriter fīniendae) und meint dasselbe wie das Gerundium (Verbalsubstantiv). "
 "Randkasten: voca-nd-ī ↔ voca-nt-ēs – -nd- kennzeichnet Gerundium und Gerundivum, -nt- das Partizip Präsens Aktiv (PPA).")
for _i in ['G-B1-L07-G1S','G-B1-L07-G2F','G-B1-L08-G+F','G-B1-L14-G2S','G-B1-L15-G1F','G-B1-L15-G2F','G-B1-L18-G1S','G-B1-L18-G2S','G-B1-L21-G1F','G-B3-L57-G2F','G-B3-L60-G1F','G-B3-L61-G2S','G-B3-L62-WHF','G-B3-L62-GF']:
    QUELLE[_i] = '1768: Abstand „nah“, Erklärung eigenständig neu strukturiert'

# ---------------- regel_offen ----------------
ZU_LANG = ['G-B1-L24-G1S','G-B1-L19-G1F','G-B1-L17-G1S','G-B1-L01-G2F','G-B1-L23-G1F','G-B1-L04-G2F','G-B3-L68-G2S','G-B3-L53-WHS','G-B1-L20-G1S','G-B3-L51-G1F']
ZU_LANG_HINWEIS = {
 'G-B1-L24-G1S': '1766/1764: drei Karten (Satzbau, Zeiten, Sinnrichtungen); Futur II gehört zu G2F/G2S',
 'G-B1-L19-G1F': '1764: in zwei bis drei Teile',
 'G-B1-L17-G1S': '1764: in zwei bis drei Teile',
 'G-B1-L01-G2F': '1764: Übersicht plus einzelne Regeln',
 'G-B1-L23-G1F': '1764: Übersicht plus einzelne Regeln',
 'G-B1-L04-G2F': '1764: Übersicht plus einzelne Regeln',
 'G-B3-L68-G2S': '1758: kurze Teilkarten / Zwischenüberschriften',
 'G-B3-L53-WHS': '1758: kurze Teilkarten / Zwischenüberschriften',
 'G-B1-L20-G1S': '1758: kurze Teilkarten / Zwischenüberschriften',
 'G-B3-L51-G1F': '1764: in der Änderungsliste (178 Wörter); 1768: „ändern“ ohne konkreten Ersatz',
}
TABELLE_BEISPIEL = {
 'G-B3-L52-G1F': '1758/1768: Sternchenwörter (māgnopere, valdē, paulum) verweisen auf die Buchtabelle; eigene beschriftete Steigerungstabelle einbetten und die drei Adverbien ihren Grundformen zuordnen, sonst Sternchenhinweis entfernen',
 'G-B3-L54-G3S': '1768: Zeitfolge-Tabelle (Consecutio temporum) daneben anzeigen',
 'G-B3-L61-WHS': '1758: Beispiele zu den Ablativfunktionen fehlen; als aufklappbare Wiederholung mit je einem Beispiel zeigen',
}
AM_DRUCK = {
 'G-B1-L04-G2F': 'cupĕre/cupiō: Vokallänge in der Vorlage widersprüchlich (Bezeichnung „kons. Konj. (ī)“ vs. kurzes i, ChatGPT 1766); Formen unverändert',
 'G-B1-L23-G1F': 'capere/capiam: Bezeichnung „kons. Konj. mit ī“ vs. kurzes i im Stamm (ChatGPT 1766); Formen unverändert',
 'G-B1-L07-G1F': '„Doppel-ī“ bei fīli-ī: ChatGPT 1766 hält zweifaches langes ī für falsch (kurzes i + langes ī); Formen unverändert',
}
