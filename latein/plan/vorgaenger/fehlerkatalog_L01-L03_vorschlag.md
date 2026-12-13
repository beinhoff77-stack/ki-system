# Fehlerkatalog Lektion 1-3 (Vorschlag, 13.12.2026)

Fakt: Kann-Ziele, Formen und Sätze stammen aus `bestand/lernziele.json` (Schritte L1-L3); jede Zeichenfolge in "Latein (Bestand)" wurde per Skript im Bestand gefunden (Bindestriche ignoriert). Alles andere (Fehlerarten, Erkennung, Rückmeldung, Rückverweis) ist **Ableitung/Vorschlag**. "eigen, ungeprüft" = Fehlform oder Satz, den ich aus Bestandsformen verändert habe; vor Einsatz von ChatGPT zu prüfen. Rückverweis `vorgaenger` = Kennung aus `vorgaenger_L01-L12_vorschlag.json`; `vorwissen_deutsch` = Vorschritt V-n des Lernwegs (keine G-Kennung); `gleicher_schritt` = Regel des Schritts erneut zeigen.

## Feste Fehlerarten (23)

| Name | Bedeutung | Einträge |
|---|---|---|
| trennung_falsch | Wort an falscher Stelle in Stamm/Basisteil und Endung zerlegt (oder gar nicht). | 4 |
| klasse_falsch | Konjugations- oder Deklinationsklasse falsch zugeordnet bzw. nach dem Muster der falschen Klasse gebildet. | 3 |
| stammvokal_falsch | Stammvokal (-ā-, -ē-, -ī-) ausgelassen oder durch einen anderen ersetzt. | 2 |
| numerus_verwechselt | Singular statt Plural oder umgekehrt (Form oder Übersetzung). | 16 |
| person_verwechselt | Endung oder Pronomen einer anderen Person. | 2 |
| kasus_verwechselt | Form oder Funktion eines anderen Kasus (z. B. Nominativ statt Akkusativ). | 2 |
| endung_klasse_verwechselt | Endung einer anderen Deklination/eines anderen Genus gewählt (-ae/-ī/-a/-am/-um). | 4 |
| modus_verwechselt | Infinitiv, Indikativ und Imperativ verwechselt. | 5 |
| ausnahme_uebersehen | Sonderregel nicht angewendet (Bindevokal, Wegfall von -ā-, Vokativ auf -e, Kürze, unregelmäßiges esse). | 5 |
| ausnahme_zu_weit | Sonderregel auf Formen ausgedehnt, für die sie nicht gilt. | 2 |
| subjekt_falsch | Falsches Wort als Subjekt bestimmt (z. B. erstes Wort, angesprochene Person, Akkusativwort). | 3 |
| praedikat_falsch | Falsches Wort als Prädikat bestimmt. | 1 |
| kongruenz_fehlt | Subjekt und Prädikat nicht in gleichem Numerus verbunden. | 2 |
| rolle_vertauscht | Wer-tut-was vertauscht (Objekt als Subjekt übersetzt oder umgekehrt). | 1 |
| wortfolge_woertlich | Lateinische Wortfolge ins Deutsche übernommen. | 2 |
| pronomen_fehlt_oder_falsch | Personalpronomen nicht ergänzt oder falsch gewählt. | 2 |
| artikel_genus_falsch | Artikel oder Genus nicht nach der lateinischen Endung gewählt. | 3 |
| mehrdeutigkeit_nicht_geprueft | Mehrdeutige Endung ohne Prüfung des Zusammenhangs bestimmt. | 1 |
| beifuegung_falsch | Apposition/Attribut falsch zugeordnet oder als eigenes Satzglied behandelt. | 1 |
| anrede_nicht_erkannt | Vokativ nicht als Anrede erkannt. | 1 |
| befehl_nicht_erkannt | Imperativ nicht als Befehl, sondern als Aussage übersetzt. | 1 |
| wort_verwechselt | Falsche Wortbedeutung gewählt (Wortschatz). | 1 |
| aufzaehlung_uebersehen | Aufzählung ohne Bindewort nicht als mehrere Glieder erkannt. | 1 |

## Einträge

| Ziel | Fehlerart | Erkennung | Rückmeldung | Rückverweis | Latein (Bestand) / eigen |
|---|---|---|---|---|---|
| L01-G1F-1 | trennung_falsch | Trennstrich gesetzt, aber nicht unmittelbar vor -re (Endung = anderes Stück als -re). | Die Endung -re steht am Wortende; alles davor ist der Stamm. | gleicher Schritt | clāmā-re |
| L01-G1F-1 | stammvokal_falsch | Gewählter Stamm endet auf einen Konsonanten (Stammvokal fehlt), z. B. nur der Teil vor ā/ē. | Der Stamm endet auf einen Vokal (-ā- oder -ē-); dieser Vokal gehört zum Stamm, nicht zur Endung. | V-6 (Deutsch) | clāmā-re, sedē-re |
| L01-G1F-2 | stammvokal_falsch | Eingabe = Stamm ohne Auslautvokal + -re. | Zwischen dem Konsonanten und -re fehlt der Stammvokal (-ā- bzw. -ē-). | gleicher Schritt | clāmā-re, sedē-re |
| L01-G1F-2 | modus_verwechselt | Eingabe endet auf -t (Endung der 3. Person) statt auf -re. | -t ist die Endung der 3. Person; der Infinitiv endet auf -re. | V-6 (Deutsch) | clāma-t, clāmā-re |
| L01-G1F-2 | klasse_falsch | Stammvokal der anderen Gruppe verwendet (ā statt ē oder umgekehrt) bei richtigem -re. | Der Stammvokal gehört zum Verb: sedēre hat -ē-, clāmāre hat -ā-. | gleicher Schritt | sedē-re, clāmā-re |
| L01-G1F-3 | klasse_falsch | Bei Stamm auf -ē- wurde a-Konjugation gewählt (oder umgekehrt). | Der Auslautvokal des Stammes entscheidet: -ā- ist a-Konjugation, -ē- ist e-Konjugation. | gleicher Schritt | clāmā-re, sedē-re |
| L01-G1F-3 | trennung_falsch | Konjugation nach dem letzten Buchstaben des ganzen Wortes (-e) gewählt, nicht nach dem Stammauslaut. | Maßgeblich ist der letzte Buchstabe des Stammes vor -re, nicht der letzte Buchstabe des Wortes. | gleicher Schritt | clāmā-re, sedē-re |
| L01-G2F-1 | trennung_falsch | Trennstrich nicht vor der Endung (-a, -us, -um) gesetzt. | Der Basisteil ist kürzer als das Wort; die Endung steht am Ende. | gleicher Schritt | domin-a, domin-us |
| L01-G2F-1 | trennung_falsch | Ganzes Wort als Basisteil markiert, keine Endung. | Die Endung (-a, -us, -um) gehört nicht zum Basisteil; sie trägt Kasus, Numerus und oft das Genus. | V-6 (Deutsch) | domin-us, negōti-um |
| L01-G2F-2 | endung_klasse_verwechselt | Genus f gewählt bei Endung -us (oder m bei -a). | -a zeigt hier Femininum der a-Deklination, -us Maskulinum der o-Deklination. | gleicher Schritt | domin-a, domin-us |
| L01-G2F-2 | artikel_genus_falsch | Genus nach dem deutschen Wort statt nach der lateinischen Endung gewählt (negōtium: f statt n). | Das Genus folgt der lateinischen Endung (-um: Neutrum), nicht dem deutschen Wort. | V-6 (Deutsch) | negōti-um |
| L01-G2F-3 | artikel_genus_falsch | Artikel passt nicht zum Genus der Endung (z. B. „die“ bei domin-us). | Zu -us gehört „der/ein“, zu -a „die/eine“, zu -um „das/ein“. | gleicher Schritt | domin-us, domin-a |
| L01-G2F-3 | wort_verwechselt | Weibliche und männliche Bedeutung vertauscht (Herr/Herrin). | domin-a bedeutet „die/eine Herrin“, domin-us „der/ein Herr“. | gleicher Schritt | domin-a, domin-us |
| L01-G3Fa-1 | numerus_verwechselt | -t eingegeben, wo Plural verlangt ist (oder -nt bei Singular). | -t steht für den Singular, -nt für den Plural. | gleicher Schritt | clāma-t, clāma-nt |
| L01-G3Fa-1 | modus_verwechselt | Eingabe endet auf -re (Infinitiv) statt auf -t/-nt. | -re bildet den Infinitiv; die 3. Person endet auf -t oder -nt. | L01-G1F (Vorgänger) | clāmā-re, clāma-t, clāma-nt |
| L01-G3Fa-1 | ausnahme_uebersehen | Stammvokal von sedēre vor -t/-nt lang geschrieben (nur bei Längenzeichen-Prüfung). | Vor -t und -nt ist das -e- von sedēre kurz. | gleicher Schritt | sede-t, sede-nt |
| L01-G3Fa-2 | pronomen_fehlt_oder_falsch | Übersetzung ohne Pronomen („ruft“). | Im Deutschen muss ein Pronomen stehen: clāma-t heißt „er/sie/es ruft“. | gleicher Schritt | clāma-t |
| L01-G3Fa-2 | numerus_verwechselt | „er/sie/es“ für -nt oder „sie“ (Plural) für -t. | -nt bedeutet „sie rufen“ (Plural), -t „er/sie/es ruft“ (Singular). | gleicher Schritt | clāma-nt, clāma-t |
| L01-G3S-1 | subjekt_falsch | Nur ein Name markiert, obwohl der Satz zwei Wörter im Nominativ mit et enthält. | Das Subjekt umfasst alle Glieder im Nominativ; hier gehören beide Namen dazu. | L01-G2F (Vorgänger) | Mārcus et Quīntus clāmant. |
| L01-G3S-1 | praedikat_falsch | Subjekt (Name) als Prädikat markiert oder Verb nicht gewählt. | Das Prädikat ist die konjugierte Verbform, hier das Wort mit der Endung -t oder -nt. | L01-G3Fa (Vorgänger) | Mārcus clāmat. |
| L01-G3S-2 | kongruenz_fehlt | Satz mit Subjekt im Plural und Prädikat im Singular als richtig bewertet. | Subjekt und Prädikat müssen im Numerus übereinstimmen: zwei Subjekte verlangen -nt. | L01-G3Fa (Vorgänger) | Mārcus et Quīntus clāmant. / EIGEN: Mārcus et Quīntus clāmat. (Fehlsatz aus Bestandssatz durch Endungswechsel, ungeprüft) |
| L01-G3S-2 | numerus_verwechselt | Zwei Namen mit et als Singular-Subjekt gezählt. | Zwei Namen mit et ergeben zwei Personen, das Prädikat steht im Plural. | gleicher Schritt | Mārcus et Quīntus clāmant. |
| L01-G3S-3 | pronomen_fehlt_oder_falsch | Deutscher Satz ohne Subjekt („Arbeitet.“). | Ein deutscher Satz braucht ein Subjekt; die Endung -t verlangt „er“, „sie“ oder „es“. | L01-G3Fa (Vorgänger) | Labōrat., Tirō properat. Labōrat. |
| L01-G3S-3 | numerus_verwechselt | Plural-Pronomen („sie arbeiten“) für eine Form auf -t. | -t steht für eine Person, deshalb „er/sie/es“. | L01-G3Fa (Vorgänger) | Labōrat. |
| L01-G3Fb-1 | numerus_verwechselt | est mit „sie sind“ übersetzt. | est ist die 3. Person Singular: „er/sie/es ist“. | gleicher Schritt | est, sunt |
| L01-G3Fb-1 | ausnahme_uebersehen | Auswahl der nach dem Muster von clāma-t gebildeten Form statt est. | esse ist unregelmäßig: die 3. Person Singular heißt est. | L01-G3Fa (Vorgänger) | est, clāma-t / EIGEN: Fehlform „es-t“ als Auswahlantwort (eigen, ungeprüft) |
| L01-G3Fb-2 | numerus_verwechselt | sunt mit „er/sie/es ist“ übersetzt. | sunt ist die 3. Person Plural: „sie sind“. | gleicher Schritt | sunt, est |
| L01-G3Fb-2 | kongruenz_fehlt | sunt mit Subjekt im Singular verbunden (oder est mit Plural-Subjekt). | Bei einem Subjekt im Plural steht sunt, bei einem im Singular est. | L01-G3Fa (Vorgänger) | sunt, est |
| L01-G4F-1 | endung_klasse_verwechselt | -ae eingegeben bei einem Wort der o-Deklination auf -us. | Wörter auf -us haben im Nominativ Plural -ī; -ae gehört zur a-Deklination. | L01-G2F (Vorgänger) | domin-ī, domin-ae |
| L01-G4F-1 | numerus_verwechselt | Singularform eingegeben, wo der Plural verlangt ist. | Gefragt ist der Plural; domin-us ist der Singular. | L01-G2F (Vorgänger) | domin-us, domin-ī |
| L01-G4F-2 | numerus_verwechselt | -a bei negōti-a als Singular der a-Deklination gelesen. | Bei Neutra der o-Deklination ist -a der Plural: negōti-a „die Aufgaben“; domin-a ist dagegen Singular. | gleicher Schritt | negōti-a, domin-a |
| L01-G4F-2 | endung_klasse_verwechselt | Endungen den Deklinationen falsch zugeordnet (z. B. -ī für die a-Deklination). | -ae gehört zur a-Deklination, -ī zur o-Deklination (m), -a zur o-Deklination (n). | L01-G2F (Vorgänger) | domin-ae, domin-ī, negōti-a |
| L02-G1F-1 | anrede_nicht_erkannt | Angesprochener Name als Subjekt markiert. | Eine angesprochene Person steht im Vokativ; sie ist nicht Subjekt des Satzes. | L01-G2F (Vorgänger) | Salvē, Terentia. |
| L02-G1F-1 | subjekt_falsch | Phila als Subjekt von est gewählt statt aqua. | Phila wird angesprochen (Komma, Anrede); das Subjekt von est ist aqua. | L01-G2F (Vorgänger) | Ubī est aqua, Phila? |
| L02-G1F-2 | ausnahme_uebersehen | Nominativ domin-us unverändert als Vokativ eingegeben. | Der Vokativ der Wörter auf -us endet auf -e: domin-e. | L01-G2F (Vorgänger) | domin-us, domin-e |
| L02-G1F-2 | ausnahme_zu_weit | Vokativ auf -e auch bei einem Wort auf -ius gebildet. | Bei Wörtern auf -ius lautet der Vokativ -ī: Tull-ī, nicht -e. (Datenlücke: Kein -ius-Wort in L1/L2.) | gleicher Schritt | Tulli-us, Tull-ī |
| L02-G2F-1 | numerus_verwechselt | Imperativ Plural ohne -te (oder Singular mit -te) eingegeben. | Der Singular ist der bloße Stamm, der Plural bekommt -te. | L01-G1F (Vorgänger) | cēnā!, cēnā-te! |
| L02-G2F-1 | modus_verwechselt | Infinitiv (Stamm + -re) statt Imperativ eingegeben. | Der Imperativ Singular hat keine Endung; -re gehört nur zum Infinitiv. | L01-G1F (Vorgänger) | cēnā-re, cēnā! |
| L02-G2F-1 | modus_verwechselt | 3. Person Plural auf -nt als Imperativ Plural gewählt. | Der Imperativ Plural endet auf -te; -nt ist die 3. Person Plural. | L01-G1F (Vorgänger) | cēnā-te!, clāma-nt |
| L02-G2F-2 | befehl_nicht_erkannt | Imperativ als Aussage übersetzt („er isst“). | Der bloße Stamm mit Ausrufezeichen ist ein Befehl: cēnā! heißt „iss!“. | gleicher Schritt | cēnā! |
| L02-G2F-2 | numerus_verwechselt | Imperativ auf -te mit Singular („iss!“) übersetzt. | Die Endung -te zeigt mehrere Angesprochene: cēnā-te! heißt „esst!“. | gleicher Schritt | cēnā-te! |
| L02-G+S-1 | beifuegung_falsch | serva als Bezugswort und Phila als Apposition gewählt. | Bezugswort ist der Name Phila; serva ergänzt ihn und könnte entfallen. | L01-G3S (Vorgänger) | Phila serva labōrat. |
| L02-G+S-1 | numerus_verwechselt | Phila serva als zwei Personen übersetzt („arbeiten“). | serva ist eine Angabe zu Phila, keine zweite Person; labōrat steht im Singular. | L01-G3S (Vorgänger) | Phila serva labōrat. |
| L02-G+S-2 | wortfolge_woertlich | Bausteine in lateinischer Reihenfolge („Tiro Sklave“) gelegt oder nicht in einer erlaubten Folge. | Auf Deutsch steht die Apposition meist vor dem Namen („der Sklave Tiro“) oder mit Kommas dahinter („Tiro, der Sklave“). | L01-G3S (Vorgänger) | Tirō servus |
| L02-G+S-2 | artikel_genus_falsch | Falscher Artikel bei der Apposition („die Sklave Tiro“). | servus ist maskulin: „der Sklave“. | L01-G3S (Vorgänger) | Tirō servus |
| L02-G3F-1 | klasse_falsch | 3. Person der i-Konjugation mit -e- statt -i- gebildet. | audīre gehört zur i-Konjugation: der Stamm endet auf -i-, die 3. Person heißt audi-t. | L01-G3Fa (Vorgänger) | audi-t, audī-re |
| L02-G3F-1 | modus_verwechselt | Infinitiv audī-re als Imperativ Singular eingegeben. | Der Imperativ Singular ist der Infinitiv ohne -re: audī! | L02-G2F (Vorgänger) | audī-re, audī! / EIGEN: Schreibung „audī!“ aus dem Regeltext des Bestands (Zeichenfolge dort ohne Strich) |
| L02-G3F-1 | numerus_verwechselt | Imperativ Singular und Plural vertauscht. | Der Plural endet auf -te: audī-te! „hört!“. | L02-G2F (Vorgänger) | audī-te!, audī! |
| L02-G3F-2 | ausnahme_uebersehen | 3. Person Plural ohne Bindevokal (audi-nt statt audi-u-nt). | In der 3. Person Plural schiebt sich -u- zwischen Stamm und -nt: audi-u-nt. | L01-G3Fa (Vorgänger) | audi-u-nt / EIGEN: Fehlform „audi-nt“ (eigen, ungeprüft) |
| L02-G3F-2 | ausnahme_zu_weit | Bindevokal auch in der 3. Person Singular gesetzt. | Der Bindevokal -u- steht nur im Plural: audi-t, aber audi-u-nt. | gleicher Schritt | audi-t, audi-u-nt / EIGEN: Fehlform „audi-u-t“ (eigen, ungeprüft) |
| L03-G1F-1 | person_verwechselt | Endung -s bei 1. Person oder -ō bei 2. Person gewählt. | -ō ist die 1. Person Singular, -s die 2. Person Singular. | L01-G3Fa (Vorgänger) | voc-ō, vocā-s |
| L03-G1F-1 | ausnahme_uebersehen | 1. Person Singular der a-Konjugation mit erhaltenem -ā- (vocā-ō statt voc-ō). | Vor -ō fällt das -ā- weg: voc-ō. | L01-G3Fa (Vorgänger) | voc-ō, vocā-s / EIGEN: Fehlform „vocā-ō“ ist im Regeltext nur als Herleitung genannt |
| L03-G1F-1 | numerus_verwechselt | -s statt -tis oder -mus statt -ō gewählt. | Im Plural steht -mus (wir) und -tis (ihr), im Singular -ō und -s. | L01-G3Fa (Vorgänger) | monē-mus, monē-tis, monē-s |
| L03-G1F-2 | numerus_verwechselt | monē-tis mit „du ermahnst“ übersetzt. | -tis ist die 2. Person Plural: „ihr ermahnt“. | L01-G3Fa (Vorgänger) | monē-tis, monē-s |
| L03-G1F-2 | person_verwechselt | monē-tis mit „wir“ (oder monē-mus mit „ihr“) übersetzt. | -mus heißt „wir“, -tis heißt „ihr“. | L01-G3Fa (Vorgänger) | monē-mus, monē-tis |
| L03-G2F-1 | kasus_verwechselt | Eingegebene Form ist Nominativ statt Akkusativ. | Gefragt ist der Akkusativ; domin-a ist Nominativ, die Akkusativform heißt domin-am. | L01-G2F (Vorgänger) | domin-a, domin-am |
| L03-G2F-1 | endung_klasse_verwechselt | Endung einer anderen Deklination im Akkusativ (-am bei domin-us statt -um). | Zur o-Deklination gehört im Akkusativ Singular -um, zur a-Deklination -am. | L01-G2F (Vorgänger) | domin-um, domin-am |
| L03-G2F-1 | numerus_verwechselt | Akkusativ Singular statt Plural eingegeben (domin-am statt domin-ās). | Im Akkusativ Plural heißt die a-Deklination -ās, die o-Deklination (m) -ōs. | L01-G4F (Vorgänger) | domin-ās, domin-ōs, domin-am |
| L03-G2F-2 | mehrdeutigkeit_nicht_geprueft | verb-um immer als Akkusativ (oder verb-a immer als Nominativ) bestimmt, ohne zweite Möglichkeit zu nennen. | verb-um kann Nominativ oder Akkusativ sein; erst der Satz entscheidet. | gleicher Schritt | verb-um, verb-a |
| L03-G2F-2 | numerus_verwechselt | verb-a als Singular wie domin-a gelesen. | verb-a ist Neutrum Plural (Nom. oder Akk.); domin-a ist Singular der a-Deklination. | L01-G4F (Vorgänger) | verb-a, domin-a |
| L03-G2S-1 | rolle_vertauscht | Übersetzung mit Akkusativwort als Subjekt („Der Freund ruft Scintilla.“). | amīcum endet auf -um und ist Akkusativ, also Objekt; das Subjekt ist Scintilla. | L03-G2F (Vorgänger) | Scintilla amīcum vocat. |
| L03-G2S-1 | subjekt_falsch | Erstes Wort als Subjekt gewählt, obwohl es Akkusativ ist. | Das Subjekt steht im Nominativ und nicht automatisch am Satzanfang. | L01-G3S (Vorgänger) |  / EIGEN: Amīcum Scintilla vocat. (eigen, ungeprüft; Satz aus Bestandssatz umgestellt) |
| L03-G2S-1 | aufzaehlung_uebersehen | Nur ein Glied der Aufzählung als Objekt gewählt. | Die Namen ohne Bindewort bilden eine Aufzählung; alle stehen im Akkusativ. | L03-G2F (Vorgänger) | Mārcus Rūfum, Quīntum, Scintillam audit. |
| L03-G2S-2 | wortfolge_woertlich | Verb am Satzende übernommen („Scintilla den Freund ruft“). | Im deutschen Hauptsatz steht das Prädikat an zweiter Stelle: „Scintilla ruft den Freund.“ | L01-G3S (Vorgänger) | Scintilla amīcum vocat. |
| L03-G2S-2 | kasus_verwechselt | Deutsches Objekt im Nominativ („der Freund“) statt im Akkusativ („den Freund“). | Das Objekt steht im Deutschen im Akkusativ: „den Freund“. | L03-G2F (Vorgänger) | Scintilla amīcum vocat. |
