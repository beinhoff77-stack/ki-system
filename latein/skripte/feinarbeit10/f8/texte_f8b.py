# -*- coding: utf-8 -*-
"""Fassung 8, Teil B: Teilersetzungen in Band-1/3-Regeltexten (Basis = Fassung-7-Text `regel`), aus 1785/1786.
Ersetzt Buchverweise, loest Abkuerzungen auf, korrigiert Sachfehler. Jede Stelle genau einmal."""
EB = {}
QB = {}
HB = {}

EB['G-B1-L01-G2F'] = [
 ('Unter „Nomen“ fasst man alle Wortarten zusammen, die dekliniert werden können, also Substantive, Adjektive und Pronomina.',
  'Substantive sind eine Gruppe der deklinierbaren Wörter. Dazu gehören auch Adjektive und Pronomen.'),
 ('In der a-Deklination endet der Nom. Sg. auf -a (domin-a)',
  'In der a-Deklination endet der Nominativ Singular auf -a (domin-a)'),
 ('In der o-Deklination endet er auf -us oder -um', 'In der o-Deklination endet er häufig auf -us oder -um'),
 ('heißen (L1 Ü6).', 'heißen. Übersetze domina mit und ohne bestimmten Artikel.'),
 ('„die Aufgabe“ dagegen weiblich (L1 Ü2a). Zum Bild: dominus und domina.',
  '„die Aufgabe“ dagegen weiblich. Vergleiche das Geschlecht von negōtium und die Aufgabe. Vergleiche dominus und domina.'),
]
QB['G-B1-L01-G2F'] = '1785: #1 Nomen/Substantiv, #3 Nom. Sg. ausgeschrieben und "häufig", #4 Übungsverweise durch Aufgabensätze'

EB['G-B1-L04-G2F'] = [
 ('Abweichungen gegenüber den übrigen kons. Verben zeigen sich nur in der 1. Person Singular',
  'Im Präsens Indikativ Aktiv zeigen sich Abweichungen gegenüber den übrigen kons. Verben nur in der 1. Person Singular'),
 ('lernst du es stets mit Infinitiv und 1. P. Sg. (L4 Üb9): monēre, moneō → e-Konj.; colĕre, colō → kons. Konj.; cupĕre, cupiō → kons. Konj. (ī); audīre, audiō → i-Konj.',
  'lernst du es stets mit Infinitiv und 1. P. Sg.: monēre, moneō → e-Konj.; colĕre, colō → kons. Konj.; cupĕre, cupiō → konsonantische Konjugation mit kurzem i; audīre, audiō → i-Konj. Ordne die Paare aus Infinitiv und erster Person Singular zu.'),
 ('Streich beim Infinitiv der kons. Konjugation (auch mit ī) die Endung -re',
  'Streich beim Infinitiv der kons. Konjugation (auch mit kurzem i) die Endung -re'),
 ('konsonantische mit ī: cupĕre.', 'konsonantische mit kurzem i: cupĕre.'),
]
QB['G-B1-L04-G2F'] = '1785: Vergleich auf Präsens Indikativ Aktiv begrenzt; Üb9-Verweis durch Aufgabensatz; (ī)-Etiketten durch "mit kurzem i" ersetzt'

EB['G-B1-L05-G2S'] = [
 ('Meist ist esse ein Hilfsverb, das allein kein Prädikat ergibt.',
  'Meist ist esse ein Bindewort (Kopula), das allein kein Prädikat ergibt.'),
 ('Faustregel: Steht esse mit einem Prädikatsnomen, ist es Hilfsverb („sein“);',
  'Faustregel für diese Beispiele: Steht esse mit einem Prädikatsnomen, ist es Bindewort („sein“);'),
 ('Merke: Ein Attribut lässt sich streichen (L2 G+ S), denn es erweitert nur ein Satzglied; Nur wenn esse',
  'Merke: Ein Attribut lässt sich streichen, denn es erweitert nur ein Satzglied. Streiche amīcus in beiden Beispielen und vergleiche den Sinn. Nur wenn esse'),
]
QB['G-B1-L05-G2S'] = '1785: esse als Bindewort (Kopula); Faustregel nur auf Beispiele bezogen; L2-Verweis durch Aufgabensatz'

EB['G-B1-L15-G2F'] = [
 ('Dehnungsperfekt (S.212): Hier wird der Stammvokal gedehnt, also lang gesprochen: videō → vīdī „ich habe gesehen“ (vidē- → vīd-).',
  'Dehnungsperfekt: Hier wird der Stammvokal gedehnt, also lang gesprochen: videō → vīdī „ich habe gesehen“ (vidē- → vīd-). Vergleiche die Vokallänge in videō und vīdī.'),
 ('„machen, tun, ausführen“ (L15 Ü8).', '„machen, tun, ausführen“. Nenne die drei Stammformen von facere.'),
 ('Perfekt ohne Stammveränderung (S.213): Der Präsensstamm',
  'Perfekt ohne Stammveränderung: Vergleiche Präsens und Perfekt von comprehendere. Der Präsensstamm'),
 ('Jetzt kennst du alle sechs Möglichkeiten, das Perfekt zu bilden (Tabelle).',
  'Jetzt kennst du alle sechs Möglichkeiten, das Perfekt zu bilden: v-Perfekt, u-Perfekt, s-Perfekt, Reduplikationsperfekt, Dehnungsperfekt und Perfekt ohne Stammwechsel.'),
]
QB['G-B1-L15-G2F'] = '1785: S.212/S.213/Ü8 durch Aufgabensätze; "(Tabelle)" durch Aufzählung der sechs Perfektarten (Beispiele je Art: Tabelle, nicht erfunden)'

EB['G-B1-L17-G1S'] = [
 (' (Grafik mit Kopf und Herz: intellegere, scīre, vidēre, dīcere, audīre, gaudēre).',
  '. Kopf und Herz helfen dir, die Verben zu ordnen: intellegere, scīre, vidēre, dīcere, audīre, gaudēre.'),
 ('Meistens kann man ihn im Deutschen nicht wörtlich nachbilden',
  'Meistens kann man den AcI im Deutschen nicht wörtlich nachbilden'),
 ('Auch ein Pronomen kann Subjekt des AcI sein (L17 Ü5b).',
  'Auch ein Pronomen kann im AcI angeben, wer handelt.'),
 ('Nur der AcI lässt sich zu einem deutschen dass-Satz umformen, der Infinitiv mit Objekt nicht (L17 Ü6a).',
  'Wer handelt? hominēs verzweifeln, deōs werden verehrt.'),
 ('Zeitverhältnis im AcI, Gleichzeitigkeit (S.217): Mit dem Infinitiv',
  'Zeitverhältnis im AcI, Gleichzeitigkeit: Wann passiert beides? Mit dem Infinitiv'),
 ('Der Infinitiv Präsens drückt stets Gleichzeitigkeit aus', 'Der Infinitiv Präsens drückt hier Gleichzeitigkeit aus'),
 ('das zeitgleich zum übergeordneten Tempus ist (L17 Ü5a): Ist',
  'das zeitgleich zum übergeordneten Tempus ist. Vergleiche „ich sehe“ und „ich sah“: Ist'),
]
QB['G-B1-L17-G1S'] = '1785: Grafik, "ihn", Ü5b/Ü6a/Ü5a und S.217 durch Sätze ersetzt, "stets" zu "hier"'
HB['G-B1-L17-G1S'] = '"Merkhilfe: ... Gefühlsverben“ (Grafik ...)." : der Punkt vor "Kopf und Herz" ersetzt die Klammer; der ChatGPT-Satz "L17 Ü6a und Nur-Regel -> Wer handelt? ..." ersetzt den Nur-Satz wörtlich.'

EB['G-B1-L19-G1F'] = [
 ('omnēs deī – „alle Götter“ (L19 Ü3, 4).', 'omnēs deī – „alle Götter“. Bestimme Fall, Zahl und Geschlecht von omnēs deī.'),
 ('(z. B. ōrātor, ōrātōr-is m; L8 G1 F).', '(z. B. ōrātor, ōrātōr-is m). Vergleiche ōrātor und ōrātōris.'),
 ('haben drei Endungen (L11 G1 F, G2 F).', 'haben drei Endungen. Vergleiche bonus, bona, bonum.'),
 ('Zur Übung (S.221): Zwei Adjektive können im Lateinischen mit et verbunden sein (multa et ingentia scelera); im Deutschen entfällt das „und“ oft: „viele gewaltige Verbrechen“.',
  'Zwei Adjektive können im Lateinischen mit et verbunden sein (multa et ingentia scelera); im Deutschen entfällt das „und“ oft: „viele gewaltige Verbrechen“. Übersetze multa et ingentia scelera.'),
 ('Geschafft!: Mit der Übersichtstabelle kennst du nun Adjektive aus der a-/o- und der kons. Deklination.',
  'Geschafft!: Du kennst nun Adjektive aus der a-/o- und der kons. Deklination. Ordne die Lernformen der passenden Deklination zu.'),
]
QB['G-B1-L19-G1F'] = '1785: Ü3/4, L8, L11, S.221 und Übersichtstabelle durch Aufgabensätze ersetzt'

EB['G-B1-L20-G1S'] = [
 ('soll es einen Gegensatz ausdrücken oder die Zugehörigkeit hervorheben (vgl. L10 G1 F): Cōpiae tuae',
  'soll es oft einen Gegensatz ausdrücken oder die Zugehörigkeit hervorheben. Vergleiche tuae und meae: Cōpiae tuae'),
 ('Das Lateinische drückt das präziser aus (S.224): Weist', 'Das Lateinische drückt das präziser aus. Wessen Truppen sind gemeint? Weist'),
 ('(eius, eōrum/eārum) (siehe L10 G2 S; L20 Ü3).',
  '(eius, eōrum/eārum): eius heißt „sein“ oder „ihr“, eōrum und eārum heißen „ihr“ (mehrere Besitzer). Entscheide zwischen suus und eius.'),
]
QB['G-B1-L20-G1S'] = '1785: L10, S.224, L20 Ü3 durch Sätze ersetzt; Zweck mit "oft" abgeschwächt'

EB['G-B1-L22-G1F'] = [
 ('Das Verfahren gilt für alle Perfektarten (siehe Tabelle) und genauso für die Sonderkonjugationen.',
  'Das Verfahren gilt für alle Perfektarten (Beispiel: vocāv-eram, „ich hatte gerufen“) und genauso für die Sonderkonjugationen.'),
 ('Weitere Formen (S.229). velle:', 'Weitere Formen: Lies die Formen nach Person und Zahl. velle:'),
]
QB['G-B1-L22-G1F'] = '1785: "siehe Tabelle" und S.229 durch Sätze ersetzt'

EB['G-B1-L23-G1F'] = [
 ('Lateinisch gibt es zwei Verfahren. (1) i- und kons. Konjugation, das „Kamel-Futur“:',
  'Lateinisch gilt für die i- und konsonantische Konjugation, das „Kamel-Futur“:'),
 ('kons. Konj. mit ī)', 'konsonantische Konjugation mit kurzem i)'),
 ('(2) Sonderkonjugationen (S.231/232): Bei esse lauten', 'Bei den Sonderkonjugationen lauten bei esse'),
 ('also gilt pot-erō = pot- + Futur I von esse.', 'also gilt pot-erō = pot- + Futur I von esse. Vergleiche erō und poterō.'),
 ('folgt der a- und e-Konjugation (S.233) mit -b-/-bi-/-bu-:', 'folgt der a- und e-Konjugation mit -b-/-bi-/-bu-. Bei īre erkennst du das b-Futur:'),
]
QB['G-B1-L23-G1F'] = '1785: zwei Verfahren/(1)/(2) entfernt; S.231/232 und S.233 durch Sätze ersetzt; capere mit kurzem i'

EB['G-B1-L24-G1S'] = [
 ('Merke: Im Deutschen siehst du einen Nebensatz daran, dass sein Prädikat ganz am Ende steht; beim Hauptsatz ist das nicht so.',
  'Merke: Im eingeleiteten deutschen Nebensatz steht die gebeugte Verbform meist am Ende.'),
 ('(absoluter Tempusgebrauch, S.235). Das gilt auch dann, wenn der Hauptsatz in der Vergangenheit steht.',
  '(absoluter Tempusgebrauch). Das lateinische Tempus bleibt hier auch bei einem Hauptsatz in der Vergangenheit gleich.'),
 ('nach dem Tempus des übergeordneten Satzes (L24 Ü3).', 'nach dem Tempus des übergeordneten Satzes. Wähle das passende deutsche Tempus.'),
 ('hast du schon beim AcI geübt (L18 G1 S Geschafft!).',
  'hast du schon beim AcI geübt. Vergleiche Gleichzeitigkeit und Vorzeitigkeit im Akkusativ mit Infinitiv.'),
 ('(Subjunktion, T7).', '(Subjunktion, etwa quia oder sī).'),
 ('Wichtig: Ein Nebensatz wird mit Relativpronomen oder Subjunktion eingeleitet und steht nie allein.',
  'Wichtig: Diese beiden Nebensatzarten werden mit Relativpronomen oder Subjunktion eingeleitet und stehen nie allein.'),
]
QB['G-B1-L24-G1S'] = '1785: Nebensatz-Merksatz, S.235, Ü3, L18-Verweis, T7 ersetzt; Schluss auf die zwei Arten eingeschränkt'

EB['G-B1-L24-G2S'] = [
 ('Das Futur II tritt fast stets neben einem Futur I auf und markiert', 'Das Futur II steht oft neben dem Futur I und markiert'),
 ('(Tabelle: Präsensstamm – Präs., Imperf., Fut. I, Inf. Präs.; Perfektstamm – Perf., Plqupf., Fut. II, Inf. Perf.).',
  '(Übersicht: Präsensstamm – Präsens, Imperfekt, Futur I, Infinitiv Präsens; Perfektstamm – Perfekt, Plusquamperfekt, Futur II, Infinitiv Perfekt).'),
]
QB['G-B1-L24-G2S'] = '1785: "fast stets" abgeschwächt; Tabellenverweis und Kürzel ausgeschrieben'

EB['G-B3-L51-G1F'] = [
 ('KOMPARATIV: Man setzt', 'Komparativ: Man setzt'),
 ('Beachte den Ablativ Singular: Adjektive der kons. Deklination haben im Positiv -ī, im Komparativ aber (wie alle Adjektive) -e.',
  'Viele Adjektive der konsonantischen Deklination haben im Positiv im Ablativ Singular -ī. Im Komparativ steht dort -e.'),
 ('SUPERLATIV: Hier wird -issim- an den Basisteil gehängt, und man dekliniert wie bei a- und o-Deklination',
  'Superlativ: Meist hängst du -issim- an den Basisteil und deklinierst wie bei der a- und o-Deklination'),
]
QB['G-B3-L51-G1F'] = '1786: Sachfehler "wie alle Adjektive" korrigiert; "Meist hängst du -issim- an"; Versalien'
HB['G-B3-L51-G1F'] = 'ChatGPT schreibt "Adjektive der dritten Deklination"; im Text steht durchgehend "konsonantische Deklination", deshalb diese Bezeichnung beibehalten.'

EB['G-B3-L53-WHS'] = [
 ('Zur Passivbildung (Punkt 2): Aus dem PPP entstehen im Passiv sechs Formen, nämlich Inf. Perf. sowie Ind. Perf., Plqupf. und Fut. II und die Konjunktive Perf. und Plqupf. Zu den Übersetzungsmöglichkeiten von PC und Abl. abs. (Punkt 3): Das Zeitverhältnis musst du beachten. PPA drückt Gleichzeitigkeit aus und ist aktiv; PPP ist vorzeitig und passiv; PFA ist nachzeitig und aktiv.',
  'Passivformen mit dem Partizip Perfekt Passiv (PPP): Aus dem PPP entstehen im Passiv sechs Formen, nämlich Infinitiv Perfekt sowie Indikativ Perfekt, Plusquamperfekt und Futur II und die Konjunktive Perfekt und Plusquamperfekt. Zeitverhältnisse der Partizipien: Das Partizip Präsens Aktiv (PPA) drückt Gleichzeitigkeit aus und ist aktiv; das PPP ist vorzeitig und passiv; das Partizip Futur Aktiv (PFA) beschreibt etwas, das erst danach geschieht (nachzeitig, aktiv).'),
 ('Als Attribut (nur beim PC) kannst du', 'Als Attribut (nur beim verbundenen Partizip, PC) kannst du'),
 ('Als Adverbiale (PC und Abl. abs.) gibt es die Sinnrichtungen temporal, kausal, konzessiv und modal, nur beim PFA zusätzlich final.',
  'Als Adverbiale (PC und Ablativus absolutus, Abl. abs.) gibt es die Sinnrichtungen temporal, kausal, konzessiv und modal. Beim verbundenen Partizip (PC) kann das Partizip Futur Aktiv auch eine Absicht ausdrücken (final).'),
 ('und nur beim PFA im PC mit „um ... zu“ plus Infinitiv, etwa „um zu rufen“.',
  'und für eine Absicht beim PC mit dem Partizip Futur Aktiv mit „um ... zu“ plus Infinitiv, etwa „um zu rufen“.'),
]
QB['G-B3-L53-WHS'] = '1786: Punkt-2/Punkt-3-Verweise ersetzt, PFA/PC/Abl. abs. ausgeschrieben, Absichtssätze nach ChatGPT'
HB['G-B3-L53-WHS'] = '"PC und Ablativus absolutus auch einzeln erläutern" (1786) nicht umgesetzt: wäre neuer Inhalt.'

EB['G-B3-L68-G2S'] = [
 ('Mit einem AcI: Das Relativpronomen steht als Subjekt des AcI im Akkusativ (Legite philosophōs antīquōs, quōs dē nātūrā hūmānā bene cōgitāvisse scīmus).',
  'Mit einem Akkusativ mit Infinitiv (AcI): Das Relativpronomen steht als Subjekt des AcI im Akkusativ (Legite philosophōs antīquōs, quōs dē nātūrā hūmānā bene cōgitāvisse scīmus – „Lest die alten Philosophen, von denen wir wissen, dass sie gut über die menschliche Natur nachgedacht haben.“). Hier ist quōs das Subjekt des AcI.'),
 ('Mit einem Abl. abs.: Das Relativpronomen gehört zum Abl. abs. (quibus lēctīs).',
  'Mit einem Ablativus absolutus (Abl. abs.): Das Relativpronomen gehört zum Abl. abs. (quibus lēctīs, bezogen auf die gelesenen Texte).'),
 ('(quibus nēmō melius dē nātūrā hūmānā cōgitāvit);',
  '(quibus nēmō melius dē nātūrā hūmānā cōgitāvit; Bezug: die alten Philosophen);'),
]
QB['G-B3-L68-G2S'] = '1786: AcI ausgeschrieben, Beispielübersetzung, quibus lēctīs und Vergleichsbezug ergänzt'
