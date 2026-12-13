# Änderungen Fassung 2 der Versuchssätze (saetze_v2.json)

Stand 13.12.2026. Grundlage: `saetze.json` (unverändert) + ChatGPT 1803 (Stufe 1), 1804 (Stufe 2), 1805 (Stufe 3), 1806 (Abschluss, Positivliste/Prüfer). Skript: /home/claude/skripte/feinarbeit11/f9/saetze_v2.py (`python3 -I`). `vergleich.py` und `nur_latein.json` sind nicht geändert; `vorlage`, `sperrliste`, `varianten_zahl` und `aufwand` sind unverändert (die Vorlagen wurden nicht um die neuen Lösungen erweitert). Nicht committet.

Neue Felder je Satz: `zusatz_richtig` (Liste ganzer, von ChatGPT genannter richtiger Übersetzungen, die in Bausteinen/Mustern fehlen), `chatgpt_hinweise` (Liste), `aenderung_v2` (Liste der Änderungen an bestehenden Feldern).

## 1. Zwingende Änderungen am Latein

| Satz | alt | neu | Stellen | Grund |
|---|---|---|---|---|
| S2-10 | Sī ad oppidum vēnerīs, … | Sī ad oppidum vēneris, amīcōs meōs in forō inveniēs. | Latein, Analyse, Wortnachweis, Zweifel | Futur II mit kurzem i wie fueris (F8 L24); vēnerīs ist die Schulmarkierung des Konjunktiv Perfekt (1804) |
| S3-05 | Iuvenēs lēgendō librōs … | Iuvenēs legendō librōs antīquōs multa dē vītā māiōrum discere possunt. | Latein, Analyse, Wortnachweis, Zweifel (lēgendīs → legendīs) | Präsensstamm leg-, nicht Perfektstamm lēg- (1805) |
| S3-08 | … mīlitēs mūrōs custōdīre iussit. | … custōdīre iūssit. | Latein, Analyse, Wortnachweis | Bestand schreibt iūssī (W-B1-L17-12 „iubēre, iubeō, iūssī (m. Akk.)“; W-B2-L34-04 „iūssī, iussum“), also Perfekt mit Längenzeichen. **Hinweis:** ChatGPT nennt W-B1-L17-18; diese Kennung ist iuvenis, nicht iubēre. Keine Druckkorrektur behauptet (1805). |

Die Wortstellung von S3-05 ist nicht geändert: ChatGPT zitiert den Satz mit „librōs antīquōs legendō“ (umgestellt), zwingend verlangt ist aber nur legendō. Siehe Abschnitt 4.

## 2. Änderungen an Analysen und Musterlösungen

| Satz | Änderung |
|---|---|
| S1-03 | Musterlösung: „da“ gestrichen (jetzt „Warum ist der Senator nicht auf dem Forum?“) |
| S1-03 | Analyse: Hilfe-Lesart ergänzt |
| S2-10 | Zweifel neu gefasst |
| S3-01 | Analyse: „Nebenzeitigkeit nach Perfekt“ → „Nebentempus nach historischem Perfekt, angestrebtes Ziel“ |
| S3-01 | Musterlösung: „in die Stadt“ → „zur Stadt“ |
| S3-04 | Analyse: Semideponens korrigiert |
| S3-04 | Musterlösung: „geschrieben stehe“ → „geschrieben worden war“ (Vorzeitigkeit; ChatGPT-Leitlösung) |
| S3-05 | Analyse: Präsensstamm leg-, māiōrum (L30) ergänzt |
| S3-06 | Musterlösung in zwei Sätze geteilt |

## 3. Zusätzliche richtige Übersetzungen (`zusatz_richtig`)

Je Satz die von ChatGPT als in Bausteinen/Mustern fehlend genannten richtigen Wiedergaben (ganze Sätze), dazu Hinweise.

| Satz | zusatz_richtig | Hinweis (Quelle) |
|---|---|---|
| S1-01 | „Die Herrin gibt dem Sklaven etwas Wein.“ / „Die Herrin reicht dem Sklaven Wein.“ | 1803: Muster richtig; unbestimmte Menge („etwas Wein“) und „reicht“ fehlten. |
| S1-02 | „Die Eltern loben ihre Kinder mit Freude.“ | 1803: Muster richtig. ChatGPT nennt außerdem „Ihre Kinder loben die Eltern gerne.“ nur als Beispiel für die deutsche Kasusgleichheit (Nominativ = Akkusativ): nicht als zusätzliche richtige Lösung übernommen (die Rollen wären vertauscht, in der Vorlage ausdrücklich ausgeschlossen); Kontext nicht als verlässlichen Rollentest verwenden. |
| S1-03 | „Warum ist der Senator nicht auf dem Forum?“ / „Wieso fehlt der Senator auf dem Marktplatz?“ | 1803: Muster „auf dem Forum da“ unnötig doppelt: Musterlösung ohne „da“. Hilfe-Lesart von adesse ohne erkennbaren Empfänger nicht als Standard werten. 1806: „ohne da akzeptieren“ ist damit durch zusatz_richtig gedeckt; „Marktplatz“ ist eine Wiedergabe von forum, die die Vorlage bisher nicht führt. |
| S1-04 | „Die Sklaven beeilen sich, mit ihrem Herrn zum Forum zu kommen.“ / „Die Diener eilen zusammen mit dem Herrn zum Forum.“ | 1803: Muster richtig. |
| S1-05 | „Der Dieb läuft durch die Tür ins Geschäft.“ | 1803: beide Richtungsangaben richtig; porta und taberna im Bestand passend. |
| S1-06 | „Auf dem Forum zu schlafen ist dem Sklaven nicht erlaubt.“ / „Der Sklave hat keine Erlaubnis, auf dem Forum zu schlafen.“ | 1803: „Möglichkeit“ als Buchbedeutung von licet vorhanden, „Erlaubnis“ naheliegender. |
| S1-07 | „Komm zu mir, mein Freund, und öffne die Tür!“ | 1803: Vokativ und beide Imperative richtig. |
| S1-08 | „Der Sohn des Senators sitzt gemeinsam mit seinen Freunden im Theater.“ | 1803: amīcīs isoliert auch feminin möglich (so schon aufgenommen). |
| S1-09 | „Wir hören dich, doch ihr schweigt.“ / „Wir hören dich, aber ihr sagt nichts.“ | 1803: Personenwechsel richtig. |
| S1-10 | „Noch sehen wir sie in der Gasse nicht.“ / „Bis jetzt sehen wir sie im Dorf nicht.“ | 1803: eam Akk. Sg. f., nōndum korrekt; ohne Kontext muss keine bestimmte Person ergänzt werden. Stufe 1 gesamt: bereits bei vier Wörtern entstehen Lücken; als Positivliste brauchbar, bei Nichttreffer keine automatische Fehlermeldung. |
| S2-01 | „Viele Bürger hören sich auf dem Forum gern die Rede des Konsuls an.“ | 1804: korrekt, audītur kongruiert mit ōrātiō. |
| S2-02 | „Der Bote rief, dass die Feinde den Stadttoren bereits näherkommen.“ / „Der Bote rief, die Feinde rückten schon an die Stadttore heran.“ | 1804: appropinquāre mit ad + Akk. möglich, auch portīs urbis als Dativ. Zusammenschreibung („näherkommen“) zusätzlich prüfen. ChatGPTs Fassung „… seien schon auf dem Weg zu den Stadttoren und kämen ihnen näher“ wäre unnötig erweitert und ist nicht aufgenommen. |
| S2-03 | „Der Lehrer denkt, dass die Jungen die Geschichte vom Krieg nicht begriffen haben.“ | 1804: intellēxisse vorzeitig. Nicht jede Buchbedeutung passt: „die Geschichte erkannt“ nicht generell freigeben (Vorlage prüfen, nicht geändert). |
| S2-04 | „Nachdem sein Herr ihn gerufen hatte, lief der Sklave sofort zum Forum.“ | 1804: aktive Auflösung im Nebensatz fehlte. Annahme: eine sinngleiche aktive Umformung zählt, außer die Aufgabenstellung verlangt Passiv. S2-04/05/07 brauchen Alternativen für den Satzbau. |
| S2-05 | „Die Mutter beobachtete ihren Sohn lange, während er im Bett schlief.“ | 1804: PPA gleichzeitig zu spectābat; Muster richtig. |
| S2-06 | „Die Feinde überwältigten die Stadt, doch die Bürger verloren nicht die Hoffnung.“ | 1804: oppressa est und dēspērāvērunt korrekt; Aktivform zählt (Annahme siehe S2-04). |
| S2-07 | „Der Anführer dachte, dass so wenige Soldaten diese Stadt nicht verteidigen könnten.“ | 1804: nōn verneint die Möglichkeit, nicht primär die Personengruppe; „nicht von wenigen“ nicht pauschal mit „von wenigen nicht“ gleichsetzen. Die Wiedergabe enthält „so“, das im Latein nicht steht; von ChatGPT so genannt, unverändert übernommen. |
| S2-08 | „Nachdem der Bote vom Sieg berichtet hatte, liefen die Bürger voller Freude zum Tempel.“ | 1804: postquam + Perfekt, laetī kongruent. |
| S2-09 | „Heute sollst du die Bücher lesen, die dein Vater dir geschenkt hat.“ / „Du musst heute die Bücher lesen, die dir dein Vater schenkte.“ | 1804: quōs Akk. Pl.; dēbēre als Verpflichtung. 1806: der Relativsatz muss auch im Nachfeld akzeptiert werden (einziger verschachtelter Baustein, Regressionstest vorsehen). |
| S2-10 | „Wenn du bei der Stadt angekommen bist, wirst du meine Freunde auf dem Forum finden.“ | 1804: Latein geändert zu vēneris (Futur II mit kurzem i wie fueris in F8 L24; vēnerīs ist die übliche Schulmarkierung des Konjunktiv Perfekt; historische Quantitätsschwankungen sind kein Lernziel). ad bezeichnet zunächst das Ziel, nicht zwingend den Eintritt: die Musterlösung „in die Stadt gekommen“ bleibt sinngemäß möglich. |
| S3-01 | „Nach dem Sieg über die Feinde kehrte der Feldherr mit seinen Soldaten zur Stadt zurück, um den Senat um eine Belohnung zu bitten.“ | 1805: Analyse „Nebenzeitigkeit“ ersetzt durch „Nebentempus nach historischem Perfekt, angestrebtes Ziel“; Muster „zur Stadt“ genauer als „in die Stadt“. |
| S3-02 | „Während der Konsul auf dem Forum eine Rede hielt, war plötzlich lautes Geschrei zu hören.“ | 1805: cum narrativum, audītus est kongruent; Muster verständlich, die Zusatzfassung ist natürlicher. |
| S3-03 | „Wäre der Bote nicht so spät an den Stadttoren angekommen, hätten die Bürger ihre Heimat retten können.“ | 1805: Irrealis im Muster bewahrt. „nicht zu spät“ nicht automatisch für nōn tam sērō werten. 1806: „zu den Stadttoren angekommen“ wird durch freie Kombination erzeugbar, richtig sind „an den Stadttoren angekommen“ oder „zu den Stadttoren gekommen“; Ort und Verb koppeln (Vorlage nicht geändert). |
| S3-04 | „Der Lehrer fragte die Jungen, was in dem kleinen Buch stand, aber keiner traute sich zu antworten.“ | 1805: audēre IST Semideponens, audēbat ist aktives Imperfekt (Analyse korrigiert). „geschrieben stehe“ als Zustand möglich, zeigt Vorzeitigkeit nicht sicher; Leitlösung „… was in das Büchlein geschrieben worden war …“ (Musterlösung entsprechend, mit „in dem“, siehe aenderungen_v2.md). |
| S3-05 | „Indem die jungen Männer alte Bücher lesen, können sie viel über das Leben ihrer Vorfahren lernen.“ | 1805: zwingend lēgendō → legendō (Präsensstamm leg-, nicht Perfektstamm lēg-); instrumentaler Ablativ des Gerundiums darf librōs antīquōs als Akkusativobjekt haben; Gerundivum librīs antīquīs legendīs möglich, aber erst L62; māiōrum gemäß L30. Vgl. Bennett New Latin Grammar §338–339 und F8 L55 G2 S (Quellen von ChatGPT genannt). |
| S3-06 | „Ich wünschte, mein Sohn wäre jetzt hier zu Hause! Ich vermisse ihn nämlich ständig.“ | 1805: Muster besser in zwei Sätzen (Musterlösung geteilt); utinam + Impf., domī Lokativ korrekt. Die Zusatzfassung enthält „hier“, das nicht im Latein steht; von ChatGPT so genannt. |
| S3-07 | „Ein gewisser alter Mann, der schon viele Jahre im Dorf lebte, klagte, sein Sohn habe ihn verlassen.“ | 1805: Zeitdauer Akk., querēbātur Deponens, sē verweist auf senex. 1806: Aktivlösung mit Sohn als Handelndem akzeptieren, vertauschte Rollen zurückweisen. |
| S3-08 | „Der Konsul befürchtete, die Feinde könnten die Stadt vor Tagesanbruch erobern. Deshalb gab er den Soldaten den Befehl, die Mauern zu bewachen.“ | 1805: iussit → iūssit nach Bestand (iūssī in W-B1-L17-12; ChatGPT nennt W-B1-L17-18, das ist iuvenis). nē hier positiv; 1806: ein zusätzliches „nicht“ muss auffallen. |
| S3-09 | „Der Heerführer wusste, dass die Feinde bald beim Lager eintreffen würden. Darum wollte er sich nicht ausruhen.“ | 1805: ventūrōs bezieht sich auf hostēs; ad castra nicht zwingend „ins Lager“. 1806: DUX/ER wie vorgesehen koppeln, bei „Anführerin … er“ prüfen. |
| S3-10 | „Während sich die Königin für die Gefangenen einsetzte, beschloss der König trotz seines Zorns, sie freizulassen.“ | 1805: ōrāre prō aliquō belegt (Lewis & Short s. v. oro, Quelle von ChatGPT); Muster „für die Gefangenen bat“ wenig natürlich (Musterlösung unverändert gelassen); auch „Fürbitte“ möglich; Beten und Kausalität nur bei passender Kontextlesart, nicht erzwingen. |

Insgesamt 30 Sätze mit 38 Zusatzübersetzungen.

Kontrolle (nur zur Information, mit einer Kopie von vergleich.py und saetze_v2.json im Temp-Ordner, nichts im Bestand geändert): Alle 30 Musterlösungen (auch die geänderten S1-03, S3-01, S3-04, S3-06) werden vom bestehenden Programm weiter als `richtig` erkannt. Von den 38 Zusatzübersetzungen erkennt das bestehende Programm nur 1 (S1-03 „Warum ist der Senator nicht auf dem Forum?“) als richtig, 37 gelten noch als `falsch`: das ist die von ChatGPT beschriebene Lücke der Vorlagen. Die Vorlagen sind auftragsgemäß nicht erweitert; die Liste dient als Regressions- und Ergänzungsvorlage.

## 4. Nicht umgesetzt oder unklar (nicht geraten)

1. **Bausteine und Muster nicht erweitert** (keine Anweisung): 1806 verlangt u. a. S1-03 ohne „da“ (durch zusatz_richtig und neue Musterlösung abgedeckt, aber nicht in der Vorlage), S2-09 Relativsatz im Nachfeld, S3-03 Ort und Verb koppeln („zu den Stadttoren angekommen“ ist erzeugbar, aber falsch), S3-09 DUX/ER-Kopplung prüfen, S3-07 Aktivlösung, S2-03 „die Geschichte erkannt“ nicht generell freigeben. Das sind Änderungen an `vorlage`/`kopplung`; ich habe sie nicht vorgenommen. Die Hinweise stehen je Satz in `chatgpt_hinweise`.
2. **S3-05 Wortstellung:** ChatGPT schreibt „Iuvenēs librōs antīquōs legendō multa dē vītā māiōrum discere possunt.“ Ich habe nur legendō geändert und die bisherige Folge („legendō librōs antīquōs“) behalten; ob der Satz umgestellt werden soll, ist offen.
3. **S3-04 Musterlösung:** ChatGPTs Leitlösung lautet „… was in das Büchlein geschrieben worden war …“. Zu in libellō (Ablativ) passt „in dem Büchlein“; ich habe „in dem“ gesetzt und „in das“ als wahrscheinlichen Schreibfehler nicht übernommen. Falls „in das“ gewollt war, ist die Musterlösung zu ändern.
4. **S1-02:** ChatGPT nennt „Ihre Kinder loben die Eltern gerne.“ als Beispiel der deutschen Kasusgleichheit, nicht als richtige Lösung; ich habe nur „Die Eltern loben ihre Kinder mit Freude.“ in `zusatz_richtig` aufgenommen. Falls ChatGPT beide als richtig gemeint hat, widerspräche das der Vorlage (Objekt im Vorfeld ausdrücklich ausgeschlossen).
5. **S2-07 und S3-06:** Die Zusatzfassungen enthalten „so wenige“ bzw. „hier zu Hause“; beide Wörter stehen nicht im Latein. Ich habe sie wortgetreu übernommen.
6. **S3-10:** Muster „für die Gefangenen bat“ nennt ChatGPT „wenig natürlich“, verlangt aber keinen Ersatz; die Musterlösung ist unverändert, die natürlichere Fassung steht in `zusatz_richtig`.
7. **S3-06 Musterlösung** habe ich nach „Muster besser in zwei Sätzen“ selbst geteilt („Wäre mein Sohn doch jetzt zu Hause! Ich vermisse ihn nämlich immer.“); ChatGPTs Wortlaut steht in `zusatz_richtig`.
8. **S3-08/S3-09/S3-10 zweisätzige Zusatzfassungen** stehen als ein Eintrag in `zusatz_richtig`; ob ein Prüfer sie als einen Satz oder zwei Sätze liest, ist nicht festgelegt.
9. **nur_latein.json** (die Datei für den zweiten Helfer) enthält noch vēnerīs, lēgendō und iussit; sie wurde nicht geändert.
10. Alle von ChatGPT genannten Quellen (Allen/Greenough, Bennett, Lewis & Short, Logeion) habe ich nicht selbst geöffnet; „keine Druckkontrolle, kein Lauf des App-Prüfers“ gilt weiter (1803–1806). Die Positivlisten-Einschätzung aus 1806 (bis etwa 6–7 Wörter Positivliste sinnvoll, ab 8–10 Wörtern oder erstem frei auflösbaren PC/AcI mit Zeitbezug/Abl. abs./Gerundium getrennte Sinnprüfungen; Stufe 3 keine abschließende Vollsatzliste; 29 Musterlösungen direkt abbildbar, S2-09 erst bei Auflösung von REL) betrifft das Prüfverfahren, nicht die Sätze, und ist hier nur festgehalten.

## 5. Dateien

- `/home/claude/latein/plan/aufbau_vorbereitung/versuch_varianten/saetze_v2.json` (30 Sätze, gleiche Reihenfolge wie `saetze.json`)
- `/home/claude/latein/plan/aufbau_vorbereitung/versuch_varianten/aenderungen_v2.md` (diese Datei)
- Skript: /home/claude/skripte/feinarbeit11/f9/saetze_v2.py
