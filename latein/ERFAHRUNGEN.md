# Erfahrungen

- Von Helfern geschriebenes Latein hat Fehler (3 in 30 Sätzen). Eigenes Latein geht nie ungeprüft in die App.
- Helfer-„Korrekturen“ am Bestand können falsch sein: Drei vorgeschlagene Längen-Korrekturen waren laut Druck Betonungszeichen. Buchform geht vor, bis der Druck etwas anderes zeigt.
- Tests gegen dieselben Tabellen, aus denen die Regeln stammen, beweisen wenig. Unabhängige Quelle nennen.
- Große Werkzeug-Ausgaben (Werkstatt-Wunsch 183 hat über 600.000 Zeichen) nie in den Kontext lesen, sondern per Skript filtern.
- Stichwort-Einstufungen von Helfern sind grob; vor teuren Läufen sichten lassen.
- Der Nutzer wird ungeduldig, wenn der Projektleiter wartet, obwohl unabhängige Arbeit offen ist, und wenn er lange Texte lesen soll.
- 1848 · Korrektes Latein garantiert keine faire Eingabeprüfung. Auch ganze Sätze und plausible Eingabevarianten testen. Kurze Bedienprobe und Nachweis dauerhaften Lernens unterscheiden.

## Parallelversuch · 14.12.2026 · ac61871
Zwei Helfer bearbeiteten getrennte Eingabetests. Eine Zwischenfrage wurde vor Eingang der Ergebnisse beantwortet. Keine Messung einer garantierten Antwortzeit und kein Nachweis für unbeaufsichtigten Nachtbetrieb.
- Q1 · In der Simulation erkannten Zielwort oder vollständiger Mustersatz 18/18 statt 6/18 richtige Antworten. Beide Verfahren lehnten 18/18 falsche ab. Keine bloße Teilwortsuche.
- Q2 · 6/11 plausible Eingaben erkannt. Zwei Auswahltasten vermeiden unklare Mengenangaben.
- Q3 · Randzeichen tolerieren ergab 6/6 statt 2/6 positive Treffer, fünf Negativfälle abgelehnt.
Helferangaben aus Logiktests im Speicher, keine Browserprüfung oder Änderung der Probe. Keine Hochrechnung auf Kinderantworten.

## 15.12.2026 · E1–3 · e466e0a · 1932/1939
- Der Abstand zur Wortkarte allein täuscht. Eine Auswahlhilfe oder eine Lösung direkt vor dem Abruf kann das Wort erneut zeigen. Nach jeder Änderung auch die tatsächliche Schrittfolge und beide Hilfswege testen. Der Test R4R6 findet z. B. et als Ersatzoption bei nōn. Zwei freie Zwischenschritte sind eine interne Pilotprobe, kein Beleg für dauerndes Behalten.
- Eine neue Szene kann die Anwendung verbessern. Bei dēbēre wiederholte die erste Aufgabe die Münze der Karte. Die geänderte Aufgabe fragt nach späterer Bezahlung beim Bäcker. Die Blindlösung traf die Bedeutung. Für den Transfer im Satz bleibt ein frisches Beispiel nötig.
- Geschätzte Abrufdauer und tatsächliche Korrekturzeit getrennt nachhalten. Im synthetischen Test mit 106 Sekunden passen nach 35 Sekunden Antwort und 40 Sekunden Korrektur keine weiteren 35 Sekunden mehr. Erst nach der Rückmeldung neu planen.

## 15.12.2026 · E1–3 · c43a028 · 1931 R5
- Die Lösung kann in einem falschen Auswahlfeld oder in einer zerlegten Form stehen. Der Test erkannte ōtia als Ablenkung und domin | ī als Beispiel. Deshalb prüft R5.test.cjs alle früheren Schritte auf die gesuchte Pluralform und die beiden letzten Schritte vor Übersetzungen auf Teilhinweise. Die beiden Abstände sind eine Pilotprobe.
- Eine mitgelieferte Bedeutung ist sinnvoll, wenn das Kind eine Wortart bei fremden Wörtern erkennen soll. Sie belegt keinen selbstständigen Wortabruf. Bei der freien Pluralbildung entfällt dagegen die lateinische Vorgabe, damit auch die Wahl der Endung geprüft wird.
- Eine Übereinstimmung mit dem erzeugten Formenbestand ist ein Konsistenztest. Die unabhängige fachliche Abnahme bleibt offen. Die Bestandsprüfung lässt sich im Repo mit `node latein/skripte/nachweis123/R5.test.cjs --bestand` wiederholen.

## 15.12.2026 · E1–3 · 93f35f5 · 1931 R10
- Zweimal „Weiß ich noch nicht“ oder zweimal richtige Auswahlhilfe ergaben in ece373e denselben Mehraufwand wie zwei falsche Antworten. R10.test.cjs prüft diese Fälle getrennt. Wer keine freie Antwort geliefert hat, hat damit noch keinen zweiten Fehler gemacht.
- Eine unmittelbar nach der Lösung richtig beantwortete Wortfrage entfernte die Aufgabe aus der gezielten Übung. Der neue Test lässt vier Wortseiten aus, beantwortet die direkten Nachproben richtig und fordert weiterhin vier offene Wortseiten in einer getrennten Runde. Das ist kein Beleg für Behalten an späteren Tagen.
- Der erste Blindversuch ließ bei zwei Stämmen den langen Vokal weg. Die Regelkarte vorlegen, ohne den Lösungsschlüssel zu zeigen, und gezielt nach dem Stamm fragen. Beide Stämme wurden im getrennten Nachtest gebildet.

## 15.12.2026 · E1–3 · b054b32 · 1931 R11
- Bei drei Aufgaben reichte es, zwei Teile in die einzig sinnvolle Reihenfolge zu bringen. Freie Eingabe allein löst das Problem nur teilweise. Zwei Regelkarten zeigten die fertige Antwort direkt vor der Aufgabe. Jetzt erklären andere Beispiele die Regel. R11.test.cjs prüft die früheren Schritte auf dominae und clāmant, auch bei getrennter Schreibweise.
- Die Grundform sedēre muss das Kind schon von der Wortkarte kennen. Diese Übung zeigt die Anwendung der Regel mit einem bekannten Wort. Ob das Kind die Regel übertragen und einen Satz übersetzen kann, braucht eigene Belege.
- Kartenpositionen aus der gespielten Reihenfolge ermitteln. Der Index im Wörterverzeichnis sagt nichts über den ersten Einsatz aus. R4R6.test.cjs gibt Karte, Anwendung und beide Abrufe aus.

## 15.12.2026 · E1–3 · 05f8038 · 1934 Genus und Artikelwahl
- Beim Blindlösen erschien zweimal „Masculinum“. Der Unterschied in der Schreibweise sagt nichts über die Zuordnung aus. Die App nimmt beide Schreibweisen an und zeigt als Muster „Maskulinum“. E2.test.cjs prüft auch, dass der falsche deutsche Artikel offen bleibt.
- Eine Lücke hinter „jetzt schon“ gab die Begründung fast vor. Bei der neuen Aufgabe muss das Kind die Übersetzung und den Grund zusammen eingeben, bevor die Auflösung kommt. Das prüft die Zuordnung mit einem geübten Sprachmuster. Ob eine eigene Erklärung in ganzen Sätzen gelingt, bleibt offen.
- Zwei weitere Regelziele verändern die Sofortnachprobe. Bei vollständigem Auslassen in E2 passen im Pilotbudget fünf Regelaufgaben und zehn Wortseiten in 295 Sekunden. Vier Wortseiten bleiben offen. Die Browsererwartung wurde angepasst. Der Browserlauf steht aus.

## 15.12.2026 · E1–3 · bdc79f5 · 1934 G3S
- Eine richtige Übersetzung kann die Sprecherangabe auch hinter die Rede stellen. Die Aufgabe verlangt jetzt ausdrücklich die Reihenfolge mit dem Sprecher am Anfang. In der Erarbeitung zeigt die Karte das fehlende Verb. Im freien Versuch muss das Kind es selbst ergänzen.
- Die Blindlösung verwendete für properant „eilen“. Der Test akzeptiert auch „beeilen sich“. Bei der wörtlichen Rede prüft er zusätzlich einfache Anführungszeichen, fehlendes „sagt“, getauschte Rollen und eine hinzugefügte Verneinung. Offene Eingaben gehen weiterhin zur Auswahlhilfe.
- Nach vollständigem Auslassen ergeben sich in E3 weiterhin 15 Nachproben. Die Zusammensetzung hat sich von 3 Regeln und 12 Wortseiten auf 5 und 10 geändert. Ein Test allein auf die Gesamtzahl übersieht die beiden offenen Richtungen. E3.test.cjs prüft die Aufteilung und das Pilotbudget getrennt.

## 15.12.2026 · E1–3 · d0638a8 · Mischtext
- In der neuen Reihenfolge erschien etiam schon in Schritt 35. Der alte Test nannte 36, obwohl das Wort dort gar nicht mehr vorkam. R4R6 kontrolliert für sed, nam und etiam jetzt auch das Vorkommen im Aufgabentext. Eine zusätzliche Auswahl unterscheidet „auch“ von „jetzt“.
- Eine unbekannte Eingabe kann eine andere richtige Formulierung sein. Die Hilfe erklärt nur den tatsächlich gewählten Unterschied. Zeitangabe, Pluralform des Nomens und Verbzahl können anschließend einzeln geübt werden. Die Antworten dort sind kein Tagesnachweis.
- Die ursprüngliche Variantenbildung ließ bei „sich anstrengen“ das abtrennbare „an“ weg. Mix.test.cjs verlangt die vollständige Form und weist die unvollständige ab. Weitere freie Formulierungen brauchen weiterhin eine unabhängige Bewertung.

## 15.12.2026 · E1–3 · 3208d9b · Fachsprache und Sprachvergleich
- „Tätigkeit in der Grundform“ führte im Blindversuch auch zu Deklination und Konjugation. „Deutsches Verb im Infinitiv“ machte klar, dass deklinieren und konjugieren gesucht sind.
- Der erste Wortvergleich ließ sich durch Nennen der Wortarten beantworten. Jetzt ergänzt das Kind die Gründe für den Unterschied. Eine unklare Lücke ergab „Anzahl“ statt „Endung“. Mit dem sichtbaren -nt war die Zuordnung beim erneuten Blindlösen eindeutig.
- Die sechste Regelgruppe in E2 ließ die alte Erwartung scheitern, alle Gruppen sofort zu wiederholen. R2 prüft jetzt, dass gespielte und offen gemeldete Regelgruppen gemeinsam genau die Ausgangsmenge ergeben. Der separate Test spielt die Nachproben der neuen Teilfragen einzeln durch.

## 2026-12-15 · Fälligkeit im Unterricht E1–3
- Die richtige Übersetzung zweier Sätze in E3 konnte im Test sieben fällige Bedeutungen aus E1 und E2 erledigen. „Aber“ war vorgegeben. Aus dem Satz folgt kein eigener Nachweis für Genus oder die Bildung einer Form. Sieben ist ein beobachteter Fall, keine Tagesquote.
- Beim Datumswechsel wurde eine noch laufende Vergleichsübung als neuer Abruf behandelt. Jetzt zählt die angefangene Frage einschließlich Rückmeldung zum Starttag. Erst danach wird der neue Tag geplant. Eine unbeantwortete Pause vom Vortag erzeugt keinen Versuch.
- „Rufen“ ergab blind auch vocāre. Für den Stamm steht jetzt die eindeutige Grundform da. Der Gruppenbuchstabe allein wurde als alphabetische Nummerierung verstanden. Die Frage verlangt nun den Namen mit dem Vokal. Geübte Formen sind keine neuen Transferbelege.

## 15.12.2026 · Teilfragen in der Sofortnachprobe · d731638
- Ein Sammelbegriff wie Fachsprache verdeckte weitere offene Aufgaben. Jetzt hat jede Nachprobe einen Bezug zur ursprünglichen Frage. Der Test gleicht alle 230 möglichen Paare innerhalb der drei Etappen bei null, einem und zwei Plätzen ab.
- Eine andere Aufgabe zum selben Thema kann das entscheidende Merkmal verlieren. Die Nachprobe zu „zu malen“ verlangte nur „springen“. Bei der Mehrzahl genügte zunächst ein einzelnes Wort. Die überprüften Fassungen verlangen nun „zu springen“ und die Reihenfolge von Einzahl und Mehrzahl.
- Im Abschreibtest standen die erst am Ende sichtbaren Nachproben im Datensatz der Ausgangsfrage. Sichtbare Hinweise und spätere Nachproben werden getrennt geprüft. Das Wort- und Formenprotokoll umfasst beide.
- Bei komplett ausgelassener E1 passen jetzt fünf Regelaufgaben und zehn Wortseiten ins geschätzte Pilotbudget. Zuvor waren es drei und fünfzehn. Deshalb die Verteilung und jeden offenen Rest prüfen, auch wenn die Zeitgrenze eingehalten ist.

## 15.12.2026 · Genus und Artikel in der Tagesrunde · 0575f4c
- Eine allgemeine Aussage im Plural kann auch mit bestimmtem Artikel sinnvoll sein. Für den gewünschten knappen Ausdruck steht jetzt ausdrücklich „so kurz wie möglich“ im Auftrag. Vier unabhängige Antworten zum überarbeiteten Auftrag passten.
- Eine falsch übersetzte Verbform belegt keinen Artikelfehler. Bei einer nicht erkannten Übersetzung bleibt die Frage offen. Nur eine bestätigte falsche Artikelwahl führt zur Fehlerübung. Ein erfolgreicher Vergleich ersetzt den späteren Abruf nicht.
- Eine freie Übersetzung in E3 kann nach einer Auswahlhilfe später selbstständig nachgeholt werden. Das ermöglicht den Wechsel zur Satzaufgabe, der erste Versuch bleibt unverändert. Die längere Variante ersetzt eine fällige Aufgabe und braucht vor Beginn ausreichend Zeit.

## 15.12.2026 · Genusvergleich in E3 · ca0a54e
- Wer „die Freizeit“ sieht, kann das deutsche Genus am Artikel ablesen. Beim eigenständigen Vergleich werden nur die lateinische Form und die deutsche Bedeutung vorgegeben. Derselbe lateinische Wortausgang kann im Deutschen mit „das Geschäft“ oder „die Ruhe“ verbunden sein. Die Nachprobe wechselt das Antwortmuster.
- Ein richtiger Plural sagt nichts über diesen Vergleich aus. Getrennte Fehler in beiden Richtungen testen und die Wortseiten mitkontrollieren. Die Herkunft jeder Regel in der Tagesrunde ist jetzt auf Doppelbelegung geprüft.
- Bei Änderungen der Reihenfolge verschieben sich Wortabrufe und Übersetzungen. Deshalb sind die Schrittnummern im Projektstatus an die Fassung gebunden. E3 behält durch das Zusammenlegen zweier Übungen zum gleichen Satz die Pause an Stelle 26 und insgesamt 55 Schritte.

## 15.12.2026 · Artikelwahl im Satz begründen · 101e5d8
- Die Tätigkeitsbeschreibung zu Übung 6 verlangt die Wahl und ihre Begründung. Vor dem Nachtest brauchte nur eine von vier Satzaufgaben beides. Jetzt sind für jede hinterlegte Übersetzung alle drei Stichwörter gegeneinander getestet.
- Die Situation muss erkennen lassen, wer gemeint ist. Der lateinische Satz allein legt den deutschen Artikel nicht fest. Eine kurze Überschrift schränkt die Lesart ein. Unbekannte, möglicherweise richtige Formulierungen bleiben offen.
- Wer richtig übersetzt und den Grund auslässt oder verwechselt, bekommt eine gezielte Rückmeldung. Das zählt weder als voller Erfolg noch als Artikelfehler. Die Satzfrage bleibt an die Fälligkeit und den vorherigen freien Satzabruf gebunden. Ihre Verfügbarkeit im Test belegt noch keinen Transfer nach einem Neuladen.

## 15.12.2026 · Satzrollen und Wortzahl · 1e4f2f2
- Übung 8 verlangt, den Unterschied in der Wortzahl zu erklären. Ein richtig ergänzter Lückentext zeigt nur die Fachwörter. Erst schreiben lassen, dann den Vergleich aufklappen. Den eigenen Text nicht als automatisch geprüft ausweisen.
- Bei gleicher Wortwahl nur die Stellung ändern. Auf die Rollenbestimmung folgt eine Übersetzung mit Verb vor dem Subjekt. Die Nachprobe setzt diesen Wechsel in den anderen Satzteil.
- In E1 akzeptierte Bedeutungen wie „schuften“ auch in E3 in die passende deutsche Verbform setzen. Korrekte freie Lösungen dürfen nicht unnötig in die Auswahlhilfe führen. Die getesteten Varianten decken nicht alle freien Formulierungen ab.

## 16.12.2026 · Deutsch → Latein · 51003d3
- Eine Sammelsumme von 16 richtigen Antworten nach einer Nachprobe verdeckte im Test 8 von 8 Bedeutungen und 7 von 8 selbst gebildete Lernwörter im ersten Versuch. Beide Richtungen direkt aus dem ursprünglichen Ergebnis anzeigen.
- Eine plausible andere Vokabel wie ancilla ist keine verlässliche Fehlantwort auf eine Frage nach „Sklavin“. Bei der gezielten Abfrage einer Karte ausdrücklich das gelernte Wort verlangen. Eine nicht erkannte Eingabe bleibt ungeklärt.
- Die Abstände im Unterricht bleiben beim Filtern auf offene Aufgaben nicht erhalten. Die Lösung einer Wortgruppe kann die nächste Antwort bereits enthalten. Unpassende Wortfragen für später behalten, ohne Auffüllen. Die Prüfung gilt innerhalb der jeweiligen Runde.
- Eine Aufgabe mit zwei Lücken hinter Nunc prüft nur die Verbformen. In der überarbeiteten Übung schreiben die Lernenden das Zeitadverb selbst. Der erste freie Abruf der Bedeutung bleibt getrennt.

## 16.12.2026 · E1–3 · Fällige Wiederholungen im Unterricht

- Eine freiwillig wiederholte Etappe konnte selbst beim Überspringen zehn fällige Ziele verschwinden lassen. Beide manuellen Übungswege jetzt von der Anrechnung im Unterricht ausschließen. Das erste Ergebnis bleibt unverändert.
- Nach dem Wechsel von 35 auf 50 Sekunden passte die neue Variante nicht mehr in 40 Sekunden Restzeit. Die schon begonnene Kurzfrage bleibt erhalten. Ein Platz im neu berechneten Plan ist kein zuverlässiger Test dafür, ob eine Aufgabe bereits gelöst wurde.
- Reguläre Eingaben nach Mitternacht am Abgabetag berücksichtigen. Sonst kann die gerade aufgelöste Antwort sofort als neuer Tageserfolg zählen. Eine Vergleichsaufgabe und schon gezeigtes Feedback gehören zum vorigen Versuch.
- Bei passender Fälligkeit lieferte die freie E3 neun unterschiedliche Wortbedeutungen. Bei „Wer sitzt?“ ist nur die Person selbst zu übersetzen. Die Zahl neun ist keine Vorgabe. Der Nachweis steht in unterricht/klasse6/Transfer123.md.

## 16.12.2026 · Abstand beim Wechsel in die nächste Übungsrunde

- Vor der Änderung kam bei 49 von 1.041 Aufgabenpaaren eine zurückgestellte Wortfrage direkt nach einem Lösungshinweis wieder. Bei nōn waren beide Richtungen allein aus der letzten Rückmeldung lösbar. Die zwei letzten bearbeiteten Aufgaben deshalb über den Rundenwechsel hinweg berücksichtigen. Reine Menüklicks schaffen keinen Abstand.
- Die Vorlage am Rundenbeginn genügt nicht. Während des Übens kann eine Hilfswahl eine weitere Antwort verraten. Auch eine nach der Pause erneut angezeigte Lösung muss geschützt bleiben, ohne einen weiteren Versuch zu zählen. Einen weggefallenen Platz im Rest erhalten.
- Die nächste Runde nur nach der zuletzt gespielten Auswahl zu sortieren kann bei einem Platz zwischen zwei Aufgaben pendeln. Nach Zahl der tatsächlichen Übungsversuche ordnen. Alle 80 Aufgaben kamen im Test auch unter engen Grenzen an die Reihe.
- Den Abschlussbericht selbst auf Lösungen prüfen. Bei offenen Wortfragen reichen Schritt und Richtung. Nachweise unter skripte/nachweis123/Abstand.test.cjs.

## 16.12.2026 · E1–3 · G4 i und unabhängige Prüfung

- Eine Aufgabe „Sedent dominae“ mit übersetztem Satz lässt das Subjekt abschreiben. Für den Schluss vom Verb auf den Numerus jetzt zwei Lücken in wechselnder Reihenfolge und eine deutsche Teilübersetzung. Den deutschen Satzteil in Schritt 43 bestimmen lassen, damit beim Wechsel der Aufgabe kein Lernziel entfällt.
- Gezeigte Ersatzantworten in beiden Sprachen abgleichen. Der lateinische Wortvergleich allein übersah „arbeiten“ vor der Übersetzung und „die Freundin“ in einer Auswahlhilfe. Die echte Auswahlfunktion auch im Test verwenden.
- Auch eine Regelkarte kann in einer Pause die Lösung einer Tagesfrage zeigen. Bei familia war trotz einer eingeblendeten Übersetzung ein Aufstieg möglich. Die Regelkarte zählt jetzt als Hinweis. Die richtige Antwort nach der Pause erhöht die Stufe nicht.
- Das Formenlernen aus einer deutschen Vorgabe und das Zurückbilden aus einem lateinischen Plural getrennt belegen. Beim Gesamtvergleich fiel außerdem ein Fachwort auf, das erst zwei Schritte nach seiner Verwendung in der Rückmeldung erklärt wurde.
