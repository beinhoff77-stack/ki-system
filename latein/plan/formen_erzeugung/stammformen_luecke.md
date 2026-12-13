# Stammformen-Lücke: Abgleich mit vorhandenen Buchanhängen und Kastendaten (13.12.2026)

Skripte: /home/claude/skripte/stammformen_luecke/schliesse.py und bericht.py (python3 -I, nur lesend). Ausgabe: stammformen_luecke.json. Bestand und band1-3 nicht geändert.

## 1. Datenquellen (Fakt)
- **Stammformenzeilen (Anhang):** band1/formen/band1_formen_buch_konsens.json (109 Zeilen; Felder Infinitiv, Präsens, Perfekt, **ohne PPP-Feld**), band2/formen/band2_stammformen_B.json (232; mit PPP), band3/formen/band3_stammformen_B.json (335; mit PPP). Zeilen „Unpersönliche Ausdrücke“ (23) sind eigene Einträge und nicht zugeordnet.
- **kasten_stammform (160):** liegen nicht in den Banddateien, sondern in bestand/woerter.json (Band 1: 63, Band 2: 97). Feld buch_latein mit Nennform, Präsens, Perfekt, teils PPP; alle 160 Lemma-IDs stimmen mit der Nennform überein.
- **Wortschatzzeilen:** lernwort-Zeilen in bestand/woerter.json mit gleicher Nennform.
- Zuordnung: Nennform/Infinitiv; Pass 1 zeichengenau, Pass 2 ohne Längenzeichen und Akzent (nur wenn Pass 1 nichts trifft): Pass 1 trifft 118 Verben, Pass 2 trifft 1 Verb (pārēre, Lemma L-parere-1).

## 2. Verben: 252 mit unvollständigen Stammformen (Fakt)
| Klasse im Bestand | Verben | davon geschlossen | offen |
|---|---|---|---|
| nur Infinitiv | 30 | 4 | 26 |
| nur Präsensstamm | 110 | 1 | 109 |
| Perfekt ohne PPP | 70 | 1 | 69 |
| Klasse nicht ableitbar | 31 | 16 | 15 |
| īre und Komposita | 11 | 11 | 0 |
| **Summe** | **252** | **33** | **219** |

**Geschlossen (Perfekt und PPP aus Anhang oder Kasten): 33 von 252.** Offen: 219 (davon 84 nur PPP fehlend, 135 Perfekt und PPP fehlend). Keine der 84 PPP-Lücken hat ein Perfekt allein aus Band 1 (dort fehlt das PPP-Feld). Unter den 33 Geschlossenen ist 1 Fall, der nur ohne Längenzeichen trifft (Pass 2).
Zusatz (nicht in der 252-Zählung): Für die 30 Verben „nur Infinitiv“ liefern Anhang oder Kasten bei 4 von 30 einen Präsensbeleg.

## 3. Widersprüche und Zweifel
- **Wortschatzzeile gegen Anhang/Kasten:** 7 Abweichungen, alle nur in Länge oder Akzent (z. B. tétigī/tetigī, fīnxī/finxī, sīvī/sivi, ārsī/arsī, praecēpī/praecēpi). Inhaltliche Abweichungen: 0.
- Lemma-eigene Angabe gegen Anhang: 1 Fall (L-ardere, ārsī gegen arsī, Länge).
- Innerhalb Anhang/Kasten nur Längenunterschied: 2 Verben (L-ire itum/ītum; L-sinere sivi/sīvī).
- Wortschatzzeile nicht sauber zerlegbar (Doppelpunkt, z. B. prōdesse „aber: …“): 2, nicht verglichen.
- 23 Anhangzeilen „Unpersönliche Ausdrücke“ mit gleichem Infinitiv (z. B. interesse, ēvenīre, ferre) wurden bewusst nicht dem persönlichen Verb zugeordnet; sonst entstünden falsche Widersprüche (interfuit gegen interfuī).
- Pass 2 (ohne Längenzeichen) trägt nur L-parere-1 (Nennform pārēre, Anhang parēre); als Zweifel markiert.
- Ableitung: Dass Band-1-Perfekte ohne PPP stehen, ist Fakt des Buches (kein PPP-Feld), nicht Lücke des Skripts.

## 4. Substantive ohne Genitiv (11)
| Ergebnis | Anzahl | Lemmata |
|---|---|---|
| geschlossen | 1 | ōrātor |
| nur Beispielsatz | 1 | amor |
| Pluraletantum | 1 | līberī |
| Buch-Lücke | 1 | vīs |
| offen, Hinweis | 1 | honor |
| offen | 6 | mercātor, senātor, gladiātor, fūr, clāmor, dolor |

Belege zu den Sonderfällen stehen in der JSON (Feld beleg). Die Sichtung der Fundstellen ist eine Ableitung durch die arbeitsbiene, kein Befund des Skripts.

## 5. Verbangaben mit Sonderzeichen (49 nach abdeckung_gesamt.py)
- Die 49 sind eine Überschneidung, keine eigene Klasse: 24 davon gehören zu den 252, 25 zu den 205 vollständig lesbaren Verben.
- Was „unlesbar“ meint: nicht unlesbar, sondern vom Muster her markiert. Drei typische Muster: (a) Rektionshinweis in Klammern, z. B. „(m. Akk.)“: 28; (b) Zeilenumbruch mitten in der Stammformenreihe, z. B. „indūxī,⏎inductum“: 19; (c) Klammer im Formteil, z. B. „al(i)tum“, „(haesūrus)“: 2.
- Von den 24 in den 252 sind 1 durch Anhang oder Kasten vollständig belegt, 23 bleiben offen.

## 6. Anhang: offene Liste (Lemma-Kennung, Nennform, Lücke)
Verben (219):

| Kennung | Nennform | Lücke |
|---|---|---|
| L-abesse | abesse | PPP |
| L-adesse | adesse | PPP |
| L-adipisci | adipīscī | PPP |
| L-admirari | admīrārī | PPP |
| L-alloqui | alloquī | PPP |
| L-arbitrari | arbitrārī | PPP |
| L-audere | audēre | PPP |
| L-bibere | bibere | PPP |
| L-cadere | cadere | PPP |
| L-contemplari | contemplārī | PPP |
| L-convalescere | convalēscere | PPP |
| L-crescere | crēscere | PPP |
| L-confiteri | cōnfitērī | PPP |
| L-confidere | cōnfīdere | PPP |
| L-consequi | cōnsequī | PPP |
| L-consistere | cōnsistere | PPP |
| L-conari | cōnārī | PPP |
| L-discere | discere | PPP |
| L-deesse | dēesse | PPP |
| L-effugere | effugere | PPP |
| L-experiri | experīrī | PPP |
| L-fallere | fallere | PPP |
| L-fateri | fatērī | PPP |
| L-fieri | fierī | PPP |
| L-frui | fruī | PPP |
| L-fugere | fugere | PPP |
| L-gaudere | gaudēre | PPP |
| L-hortari | hortārī | PPP |
| L-interesse | interesse | PPP |
| L-intueri | intuērī | PPP |
| L-loqui | loquī | PPP |
| L-manere | manēre | PPP |
| L-meminisse | meminisse | PPP |
| L-metuere | metuere | PPP |
| L-minari | minārī | PPP |
| L-morari | morārī | PPP |
| L-mori | morī | PPP |
| L-malle | mālle | PPP |
| L-mirari | mīrārī | PPP |
| L-nasci | nāscī | PPP |
| L-nolle | nōlle | PPP |
| L-occidere-2 | occidere | PPP |
| L-opinari | opīnārī | PPP |
| L-oriri | orīrī | PPP |
| L-parcere | parcere | PPP |
| L-pati | patī | PPP |
| L-pergere | pergere | PPP |
| L-philosophari | philosophārī | PPP |
| L-polliceri | pollicērī | PPP |
| L-posse | posse | PPP |
| L-praeesse | praeesse | PPP |
| L-praestare | praestāre | PPP |
| L-precari | precārī | PPP |
| L-proficisci | proficīscī | PPP |
| L-prodesse | prōdesse | PPP |
| L-poscere | pōscere | PPP |
| L-queri | querī | PPP |
| L-quiescere | quiēscere | PPP |
| L-remanere | remanēre | PPP |
| L-resistere | resistere | PPP |
| L-restare | restāre | PPP |
| L-reverti | revertī | PPP |
| L-ruere | ruere | PPP |
| L-reri | rērī | PPP |
| L-sapere | sapere | PPP |
| L-sequi | sequī | PPP |
| L-solere | solēre | PPP |
| L-stare | stāre | PPP |
| L-superesse | superesse | PPP |
| L-tenere | tenēre | PPP |
| L-velle | velle | PPP |
| L-venerari | venerārī | PPP |
| L-versari | versārī | PPP |
| L-vereri | verērī | PPP |
| L-videri | vidērī | PPP |
| L-visere | vīsere | PPP |
| L-vivere | vīvere | PPP |
| L-ardere | ārdēre | PPP |
| L-ignoscere | īgnōscere | PPP |
| L-insequi | īnsequī | PPP |
| L-instare | īnstāre | PPP |
| L-irasci | īrāscī | PPP |
| L-odisse | ōdisse | PPP |
| L-uti | ūtī | PPP |
| L-accidere | accidere | Perfekt + PPP |
| L-accusare | accūsāre | Perfekt + PPP |
| L-aedificare | aedificāre | Perfekt + PPP |
| L-aestimare | aestimāre | Perfekt + PPP |
| L-ambulare | ambulāre | Perfekt + PPP |
| L-amare | amāre | Perfekt + PPP |
| L-appellare | appellāre | Perfekt + PPP |
| L-appropinquare | appropinquāre | Perfekt + PPP |
| L-apparere | appārēre | Perfekt + PPP |
| L-arcere | arcēre | Perfekt + PPP |
| L-cantare | cantāre | Perfekt + PPP |
| L-captare | captāre | Perfekt + PPP |
| L-carere | carēre | Perfekt + PPP |
| L-cernere | cernere | Perfekt + PPP |
| L-cessare | cessāre | Perfekt + PPP |
| L-clamare | clāmāre | Perfekt + PPP |
| L-collocare | collocāre | Perfekt + PPP |
| L-conciliare | conciliāre | Perfekt + PPP |
| L-convocare | convocāre | Perfekt + PPP |
| L-coercere | coërcēre | Perfekt + PPP |
| L-creare | creāre | Perfekt + PPP |
| L-custodire | custōdīre | Perfekt + PPP |
| L-cenare | cēnāre | Perfekt + PPP |
| L-cogitare | cōgitāre | Perfekt + PPP |
| L-confirmare | cōnfīrmāre | Perfekt + PPP |
| L-conservare | cōnservāre | Perfekt + PPP |
| L-curare | cūrāre | Perfekt + PPP |
| L-damnare | damnāre | Perfekt + PPP |
| L-disputare | disputāre | Perfekt + PPP |
| L-dolere | dolēre | Perfekt + PPP |
| L-dormire | dormīre | Perfekt + PPP |
| L-dubitare | dubitāre | Perfekt + PPP |
| L-debere | dēbēre | Perfekt + PPP |
| L-delectare | dēlectāre | Perfekt + PPP |
| L-deliberare | dēlīberāre | Perfekt + PPP |
| L-demonstrare | dēmōnstrāre | Perfekt + PPP |
| L-desperare | dēspērāre | Perfekt + PPP |
| L-destinare | dēstināre | Perfekt + PPP |
| L-desiderare | dēsīderāre | Perfekt + PPP |
| L-deterrere | dēterrēre | Perfekt + PPP |
| L-donare | dōnāre | Perfekt + PPP |
| L-errare | errāre | Perfekt + PPP |
| L-excitare | excitāre | Perfekt + PPP |
| L-exercere | exercēre | Perfekt + PPP |
| L-explicare | explicāre | Perfekt + PPP |
| L-expugnare | expūgnāre | Perfekt + PPP |
| L-exspectare | exspectāre | Perfekt + PPP |
| L-existimare | exīstimāre | Perfekt + PPP |
| L-festinare | festīnāre | Perfekt + PPP |
| L-finire | fīnīre | Perfekt + PPP |
| L-formare | fōrmāre | Perfekt + PPP |
| L-gubernare | gubernāre | Perfekt + PPP |
| L-habitare | habitāre | Perfekt + PPP |
| L-habere | habēre | Perfekt + PPP |
| L-iactare | iactāre | Perfekt + PPP |
| L-iacere | iacēre | Perfekt + PPP |
| L-impedire | impedīre | Perfekt + PPP |
| L-imperare | imperāre | Perfekt + PPP |
| L-impetrare | impetrāre | Perfekt + PPP |
| L-incitare | incitāre | Perfekt + PPP |
| L-indicare | indicāre | Perfekt + PPP |
| L-interrogare | interrogāre | Perfekt + PPP |
| L-intrare | intrāre | Perfekt + PPP |
| L-iudicare | iūdicāre | Perfekt + PPP |
| L-iurare | iūrāre | Perfekt + PPP |
| L-laborare | labōrāre | Perfekt + PPP |
| L-laudare | laudāre | Perfekt + PPP |
| L-liberare | līberāre | Perfekt + PPP |
| L-mandare | mandāre | Perfekt + PPP |
| L-memorare | memorāre | Perfekt + PPP |
| L-merere | merēre | Perfekt + PPP |
| L-monstrare | mōnstrāre | Perfekt + PPP |
| L-mutare | mūtāre | Perfekt + PPP |
| L-necare | necāre | Perfekt + PPP |
| L-negare | negāre | Perfekt + PPP |
| L-nescire | nescīre | Perfekt + PPP |
| L-narrare | nārrāre | Perfekt + PPP |
| L-navigare | nāvigāre | Perfekt + PPP |
| L-nominare | nōmināre | Perfekt + PPP |
| L-nuntiare | nūntiāre | Perfekt + PPP |
| L-obsecrare | obsecrāre | Perfekt + PPP |
| L-occupare | occupāre | Perfekt + PPP |
| L-oppugnare | oppūgnāre | Perfekt + PPP |
| L-optare | optāre | Perfekt + PPP |
| L-parare | parāre | Perfekt + PPP |
| L-perterrere | perterrēre | Perfekt + PPP |
| L-perturbare | perturbāre | Perfekt + PPP |
| L-placere | placēre | Perfekt + PPP |
| L-portare | portāre | Perfekt + PPP |
| L-praebere | praebēre | Perfekt + PPP |
| L-praedicare | praedicāre | Perfekt + PPP |
| L-probare | probāre | Perfekt + PPP |
| L-prohibere | prohibēre | Perfekt + PPP |
| L-properare | properāre | Perfekt + PPP |
| L-privare | prīvāre | Perfekt + PPP |
| L-putare | putāre | Perfekt + PPP |
| L-postulare | pōstulāre | Perfekt + PPP |
| L-pugnare | pūgnāre | Perfekt + PPP |
| L-punire | pūnīre | Perfekt + PPP |
| L-recitare | recitāre | Perfekt + PPP |
| L-recreare | recreāre | Perfekt + PPP |
| L-recusare | recūsāre | Perfekt + PPP |
| L-rogare | rogāre | Perfekt + PPP |
| L-saevire | saevīre | Perfekt + PPP |
| L-salutare | salūtāre | Perfekt + PPP |
| L-scire | scīre | Perfekt + PPP |
| L-servare | servāre | Perfekt + PPP |
| L-servire | servīre | Perfekt + PPP |
| L-sollicitare | sollicitāre | Perfekt + PPP |
| L-spectare | spectāre | Perfekt + PPP |
| L-splendere | splendēre | Perfekt + PPP |
| L-spoliare | spoliāre | Perfekt + PPP |
| L-sperare | spērāre | Perfekt + PPP |
| L-studere | studēre | Perfekt + PPP |
| L-superare | superāre | Perfekt + PPP |
| L-supplicare | supplicāre | Perfekt + PPP |
| L-sanare | sānāre | Perfekt + PPP |
| L-tacere | tacēre | Perfekt + PPP |
| L-temperare | temperāre | Perfekt + PPP |
| L-temptare | temptāre | Perfekt + PPP |
| L-terrere | terrēre | Perfekt + PPP |
| L-timere | timēre | Perfekt + PPP |
| L-turbare | turbāre | Perfekt + PPP |
| L-tueri | tuērī | Perfekt + PPP |
| L-vacare | vacāre | Perfekt + PPP |
| L-valere | valēre | Perfekt + PPP |
| L-vexare | vexāre | Perfekt + PPP |
| L-vindicare | vindicāre | Perfekt + PPP |
| L-violare | violāre | Perfekt + PPP |
| L-volare | volāre | Perfekt + PPP |
| L-vastare | vāstāre | Perfekt + PPP |
| L-vitare | vītāre | Perfekt + PPP |
| L-ignorare | īgnōrāre | Perfekt + PPP |
| L-ornare | ōrnāre | Perfekt + PPP |
| L-orare | ōrāre | Perfekt + PPP |

Substantive ohne Genitiv, offen oder mit Hinweis: L-mercator (mercātor), L-senator (senātor), L-gladiator (gladiātor), L-fur (fūr), L-clamor (clāmor), L-dolor (dolor), L-honor (honor)

