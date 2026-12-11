# Wichtigkeit der Grammatikschritte: drei Stufen für Lerngewichte (Adeamus! Ausgabe C, Band 1-3)

Stand: 12.12.2026. Erstellt vom Recherche-Helfer. Skripte: `/home/claude/skripte/gewichtung_gr/` (graph.py, familien.py, build.py, md.py). Maschinenlesbar: `/home/claude/latein/plan/wichtigkeit_grammatik.json` (205 Schritte). Bestandsdateien wurden nur gelesen.

Kennzeichnung: **[ABGERUFEN]** = per WebFetch geladen, und zwar jeweils als *Zusammenfassung des Abrufwerkzeugs*, nicht als Volltext, sofern nicht anders vermerkt; **[SNIPPET]** = nur Suchtreffer-Auszug; **[NICHT GEFUNDEN]**. **Fakt** = aus Quelle oder Bestandsdatei belegt; **Einschätzung des Helfers** = eigenes Fachwissen ohne Quelle.

## 0. Kurzfassung

- **Recherche:** Es gibt **keine** frei zugängliche, belastbare Auszählung der Häufigkeit von Grammatikphänomenen in heutigen Schulautoren (Caesar, Nepos, Cicero usw.) nach Art des Bamberger Wortschatzes. Die einzige echte Zählung ist über 100 Jahre alt und amerikanisch (Byrne 1909/1918: Caesar, Cicero, Vergil). Das Bamberger Lehrwerk LATEIN (Kammerer/Utz) beruft sich auf eine "groß angelegte statistische Untersuchung" zur Grammatik, nennt aber **keine Zahlen** (Abschnitt 1).
- **Eigene Daten:** Aus dem Bestand lässt sich die *Voraussetzungs-Rolle* gut ermitteln (Voraussetzungsgraph), die *Häufigkeit* nur grob (Buchtexte nennen nur auffällige Phänomene). Deshalb sind Häufigkeit und Rolle als **zwei getrennte Spalten** ausgewiesen; die Häufigkeit ist überwiegend **Einschätzung des Helfers** mit Belegen, wo vorhanden.
- **Regel:** Stufe 1, wenn Häufigkeit hoch ODER Voraussetzungsrolle hoch; Stufe 3, wenn beides niedrig; sonst Stufe 2.
- **Ergebnis über 205 Schritte:** Stufe 1: 82, Stufe 2: 89, Stufe 3: 34 (in den 205 sind 26 Übersichts-/Wiederholungsschritte enthalten, deren Stufe nur geerbt ist; ohne sie bleiben 179 Neustoff-Schritte).

## 1. Recherche: veröffentlichte Zählungen und fachdidaktische Aussagen

### 1.1 Quellen mit Aussagen zu Grammatikhäufigkeit (Fakten)

| Nr. | Quelle (URL) | Status | Was gezählt/gesagt, an welchen Texten | Kernaussagen mit Zahlen |
|---|---|---|---|---|
| Q1 | Byrne (Hg.), *The Syntax of High School Latin*, Univ. of Chicago Press 1909, rev. 1918. https://archive.org/download/syntaxhighscho00byrnrich/syntaxhighscho00byrnrich.pdf | [ABGERUFEN], Zusammenfassung zu rund 100.000 von 104.017 Zeichen; Herausgebername vom Abrufwerkzeug uneinheitlich wiedergegeben, deshalb nur "Byrne" | Kooperative Zählung von 50 US-Lehrkräften an Caesar *Bellum Gallicum*, Cicero (Cat. 1-4, Arch., Pomp.), Vergil *Aeneis* 1-6; 141 Konstruktionen in 49.361 Vorkommen (ohne Tempusfolge/gemischte Bedingungen 137 in 46.425) | Sehr ungleich verteilt: die obersten 10 % der Konstruktionen decken rund 70 %, die obersten 20 % rund 85 % der Vorkommen. Beispiele (Caesar / Cicero / Vergil): *possum*+Inf. 140/154/53; *cum*+Konj. Imperfekt 73/25/12, Plusquamperfekt 53/25/0; finales *ut* 36/20/14; Perfektpartizip (Nom.) 213/119/515; **Abl. abs. 384/58/126** (zusätzlich zu Partizipien im Nom.); Präsenspartizip (Nom.) 9/9/270; Gerundium im Genitiv 29/22/11, Gerundiv im Genitiv 17/10/0; Deponens-Perfektpartizip 88/7/119. Konjunktiv nach Furchtverben etwa hundertmal seltener als indirekte Rede. Das Buch ordnet Konstruktionen nach Belegzahl in Schuljahre (z. B. mindestens 50 Belege bei Caesar = erstes Jahr). |
| Q2 | Kammerer/Utz, "Zur Konzeption des Lehrwerks LATEIN" (Buchner). https://www.ccbuchner.de/_files_media/mediathek/downloads/27671.pdf | [ABGERUFEN], Zusammenfassung | Verlagstext. Grammatik und Wortschatz "nach statistischen Untersuchungen zur Repräsentanz der Sprachphänomene" in einem Textcorpus der bis zum Latinum üblichen Autoren | **Keine Zahlen, keine Angabe zu Autor/Jahr der Grammatikstatistik.** Genannt werden nur Folgerungen: Abl. abs., nd-Formen und teilweise Konjunktivfunktionen werden nicht auf Vorrat gelernt; Martial, Catull, Phädrus lassen sich breit ohne Abl. abs. und nd-Formen lesen; 3. Deklination, konsonantische Konjugation und AcI stehen früh (häufiges Wiederholen). Literaturhinweis: Utz, *Sprachunterricht Latein*, Teil 2, Bamberg 2024, S. 18-23 (nicht eingesehen). |
| Q3 | Libatique/Machado, "Lector Intende, Laetaberis", *New England Classical Journal* 48.1 (2021), S. 36-53. https://core.ac.uk/download/429342601.pdf | [ABGERUFEN], Zusammenfassung | Hyginus, *Fabulae* (18.191 geparste Wörter, 3.536 finite Verben) | 91,3 % der finiten Verben in der 3. Person (8 % 2., 0,65 % 1. Person); 25 % der Verben im Konjunktiv. Zitiert Mahoney 2004 (nicht Hyginus-spezifisch): Nominativ 23,9 %, Dativ 11,4 %, Passiv 32,7 % der Verben. Keine Zahlen zu Abl. abs., Partizipien, indirekter Rede. Leitkriterien "häufig, komplex, dem Englischen fremd". |
| Q4 | Textkit-Forenbeitrag (2020) zum Perseus Latin Dependency Treebank 2.1. https://www.textkit.com/t/case-frequency/17303 | [ABGERUFEN], Zusammenfassung; Nutzerberechnung, nicht geprüft | Gemischtes Korpus: Auszüge u. a. Caesar BG, Cicero Cat., Vulgata, Vergil, Ovid, Petron, Phaedrus, Sallust | Nomen (19.630 Tokens): Akk. 31,6 %, Abl. 25,8 %, Nom. 22,6 %, Gen. 13,6 %, Dat. 4,6 %, Vok. 1,2 %. Adjektive: Akk. 33,0 %, Nom. 31,6 %, Abl. 21,8 %. **Widerspruch zu Q3** (Dativ 4,6 % gegen 11,4 %): Ergebnisse hängen stark vom Korpus ab. |
| Q5 | Field, "An Automated Approach to Syntax-based Analysis of Classical Latin", *Digital Classics Online* 2,3 (2016). https://journals.ub.uni-heidelberg.de/index.php/dco/article/view/32315/28166 | [SNIPPET], Volltext wegen Zugriffsschutz nicht gelesen | Zählt Abl. abs. und *cum*-Sätze automatisch in annotierten Texten, Autorenvergleich (u. a. Caesar BG) | Zielt auf Stilunterschiede, nicht auf Schulgewichtung; keine Zahlen gelesen. |
| Q6 | Glei/Philipps, "Abschied vom Ablativus absolutus?", *Forum Classicum* 3/2018. https://journals.ub.uni-heidelberg.de/index.php/fc/article/view/59051/50728 ; dazu Müller-Lancé, *Absolute Konstruktionen* (1994), Corpusanalyse Kap. 4. https://madoc.bib.uni-mannheim.de/24651/2/M%C3%BCller-Lanc%C3%A9_1994_Absolute_Konstruktionen_ocr.pdf | [SNIPPET] (Abruf blockiert); Inhaltsverzeichnis von Müller-Lancé als Snippet | Corpusanalysen zum Abl. abs. (Texte laut Fußnoten u. a. Cicero, Caesar, Tacitus) | Zahlen **nicht gelesen** [NICHT GEFUNDEN]. Hinweis: Fachdidaktik debattiert den Begriff, nicht die Streichung des Stoffs. |
| Q7 | Kuhlmann (2022) in Sauer (Hg.), *Lateinische Grammatik unterrichten*. https://books.ub.uni-heidelberg.de/propylaeum/catalog/view/976/1658/97988 ; LMU-Referat nach Kuhlmann 2009. https://www.fachdidaktik.klassphil.uni-muenchen.de/studium_lehre/lehrverans/sommer_11/examensrepetitorium/referat_krautw_nebas.pdf | [SNIPPET] (Abruf blockiert) | Fachdidaktische Übersicht | Als Progressionsprinzipien genannt: Übersetzungsorientierung/Semantisierung **und** "statistisches Prinzip (konkrete Lektüre)"; neuere Lehrwerke beachten Texthäufigkeit (Beispiel: Perfekt vor Imperfekt). Keine Zahlen. |
| Q8 | Sauer, "Wortschatz, Grammatik und Lektüre neu ponderieren?", *Forum Classicum* 2/2019. https://journals.ub.uni-heidelberg.de/index.php/fc/article/view/64748/57602 | [SNIPPET] (Abruf blockiert) | Fachdidaktischer Aufsatz | Spannung zwischen Frequenz und Lernsystematik; Basisgrammatik "so früh wie möglich, aber so spät wie nötig" in die Lektüre. Keine Zahlen. |
| Q9 | Hutchinson, "The Correlation between the Difficulty of Latin Constructions and Their Frequency in High-School Latin", *Classical Journal* (März 1929), S. 412-420. https://static.perseus.tufts.edu/jstor/papertopics.php?d=3289616 | [SNIPPET], nur Titel und Themenindex, Volltext (JSTOR) nicht gelesen | Schwierigkeit gegen Häufigkeit in US-High-School-Latein | Titel zeigt, dass Häufigkeit und Schwierigkeit schon 1929 korreliert wurden; Ergebnis nicht gelesen. |

### 1.2 Zur Bamberger Wortschatzstatistik (nur Wortschatz, nicht Grammatik)

Utz, Forum Classicum 4/2003 (https://www.altphilologenverband.de/forumclassicum/pdf/FC2003-4.pdf, [SNIPPET]): Textcorpus von 140.182 Wortformen aus Schulautoren, 7.154 Lemmata; die 1.248 häufigsten decken 83 % ab. Das ist das Vorbild für den Gedanken des Auftraggebers, **aber nur für Vokabeln**. Das zugehörige "Query-Corpus" enthält laut Snippet auch morphosyntaktische Angaben je Wortform; eine veröffentlichte Grammatik-Auswertung daraus wurde **nicht gefunden**.

### 1.3 Gesucht, aber nichts Belastbares gefunden

- **Friedrich Maier** ("Latein auf dem Prüfstand", Forum Classicum 3/2002; Leserforum https://journals.ub.uni-heidelberg.de/index.php/fc/article/view/37809/31462, [SNIPPET]): fordert Wortschatzbegrenzung auf 900-1200 Wörter und Grammatikreduktion; **keine Grammatikzählung** gefunden.
- **Grammadux** (Buchner): nur Inhaltsverzeichnis als [SNIPPET] gefunden (https://www.lehmanns.ch/media/1110276/1); gliedert in F/S-Einheiten, **keine Häufigkeitsangaben** gesehen.
- **Paul Distler, *Teach the Latin, I Pray You*** (Loyola 1962; Bolchazy-Carducci 2000): nur Verlags-/Buchbeschreibung gefunden (https://books.google.com/books/about/Teach_the_Latin_I_Pray_You.html?id=de9staZgkxoC, [SNIPPET]); praktische Unterrichtstechniken, **keine Häufigkeitszählung** erkennbar. [NICHT GEFUNDEN]
- **LASLA / Dickinson College Commentaries:** Die DCC-Auswertung der von LASLA von Hand lemmatisierten Texte betrifft **Wortschatzabdeckung** (Caesar BG: 78 % Kernwortschatz, https://blogs.dickinson.edu/dcc/2016/01/12/how-far-will-core-vocabulary-get-you/, [SNIPPET]). Eine Grammatik-Auswertung der LASLA-Daten wurde nicht gefunden. **Einschätzung des Helfers:** Da LASLA morphologisch (Kasus, Tempus, Modus) annotiert, wären Formenzählungen dort möglich, Satzfunktionen (Abl. abs., AcI, Konjunktivfunktionen) aber nicht ohne Zusatzarbeit.
- **Statistische Zählungen zu Kasusfunktionen, Gerundium/Gerundivum, NcI, Deponentien, indirekter Rede in heutigen Schulautoren:** außer den Einzelwerten aus Byrne (Q1) [NICHT GEFUNDEN].

**Fazit zu Abschnitt 1 (Einschätzung des Helfers):** Belastbar ist nur die *Größenordnung*: Häufigkeit ist extrem schief verteilt (Q1: Spitze 10 % der Konstruktionen = rund 70 % der Vorkommen), und die Reihenfolge hängt vom Autor ab (Abl. abs. und Gerundium bei Caesar häufig, bei Martial/Catull/Phädrus nach Q2 verzichtbar). Eine exakte Prozentliste je Grammatikschritt für Caesar/Nepos/Cicero gibt es öffentlich nicht.

## 2. Eigene Daten: was der Bestand hergibt und wie belastbar es ist

### 2.1 Tragfähigkeit (Voraussetzungsgraph)

**Fakt (Verfahren):** Aus `lernziele.json` stammen 356 Voraussetzungsangaben der 205 Schritte. Sie sind **freier Text** ("L3 G2 F (Akkusativ)", "KNG-Kongruenz", "PPP"). `graph.py` löst sie in zwei Stufen zu Schritt-IDs auf: (1) *explizite* Stellenangaben (Lektion, G-Nummer, F/S), 183 Kanten; (2) *Stichwortzuordnung* über eine von Hand angelegte Begriffstabelle (z. B. "PPP" gleich L30 G1 F), 388 Kanten. Insgesamt 571 Kanten. Nicht auflösbar: 4 Angaben (B1-L13-G2F: "T9.3 Stammformentabelle"; B1-L15-G2F: "Stammformen"; B1-L24-G1S: "Subjunktionen (Verweis T7)"; B2-L27-G2F: "Tempuszeichen"); 12 reine Übungs-/Tabellenverweise ("Verweis L13 Ü5b", "T9.3") wurden ignoriert. Angaben, die nach vorn oder auf sich selbst zeigten, wurden verworfen.

**Kennzahl:** *Tragfähigkeit* = Zahl der späteren Neustoff-Schritte (Formenlehre/Satzlehre), die den Schritt direkt oder über Ketten voraussetzen; Übersichts-/Wiederholungsschritte ("Geschafft!", WH) zählen nicht als Abhängige. Zusätzlich im JSON: direkte Abhängige und Zahl über alle 205 Schritte.

**Belastbarkeit (ehrlich):** mittel bis gering. (a) Die Voraussetzungen sind die Angaben des Buchs bzw. der Helfer, keine logische Abhängigkeitsanalyse. (b) Stichwort-Auflösung ist Handarbeit des Helfers und kann einzelne Kanten falsch setzen. (c) Ketten blähen Werte auf: die Spitzenwerte (Nominativ/Akkusativ, Verb-3.-Person bis 150) sagen nur "alles baut darauf auf". Brauchbar ist die *Rangfolge* und die Unterscheidung null/wenig/viel, nicht die Einzelzahl.

Verteilung (Neustoff-Schritte, n=179): Median 1, 0 Abhängige bei 81 Schritten, mindestens 5 bei 66, mindestens 20 bei 38.

### 2.2 Übungen je Schritt

**Fakt:** `uebung_ziel_zuordnung.json` (Fassung 2, 779 Übungen) ordnet Übungen Kann-Zielen zu; je Schritt gezählt, wie viele verschiedene Übungen mindestens ein Ziel des Schritts trainieren (inkl. ergänzter Ziele). Das JSON enthält zusätzlich die Zahl der als "hoch sicher" zugeordneten und der Übungen in späteren Lektionen.

Medianzahl Übungen je Neustoff-Schritt nach vergebener Stufe: Stufe 1 = 5, Stufe 2 = 3, Stufe 3 = 3.

**Belastbarkeit:** Die Zahl zeigt, wie stark das *Buch* einen Schritt übt, nicht wie häufig er in Texten ist (Übungsdichte ist eine Entscheidung der Buchautoren). Sie geht deshalb **nicht in die Stufenregel ein**, sondern steht zur Gegenkontrolle im JSON. Zuordnung der Übungen zu Zielen ist teils nur "mittel" sicher (250 von 779).

### 2.3 Vorkommen in späteren Buchtexten

**Fakt:** `lesetexte.json` enthält 140 Texte (123 Lektionstexte plus 17 Zusatztexte in Zwischenabschnitten). Pro Text steht eine Liste "grammatik_im_text" (Phänomen, ungefähre Zahl) und "neu_in_diesem_text". Der Helfer ordnete 55 Phänomen-Familien (`familien.py`) per Schlagwort-Regeln den Schritten zu (jeder der 205 Schritte hat eine Familie). Gezählt: in wie vielen **späteren** Texten (Lektion größer als die des Schritts) die Familie genannt wird. 1 Zusatztext ließ sich keiner Lektion zuordnen und wurde ausgelassen (Zuordnung der übrigen Zusatztexte über die Seitenzahl).

Medianer Anteil späterer Texte mit Nennung, nach der Häufigkeitsstufe der Einschätzung: hoch = 23 %, mittel = 18 %, niedrig = 6 % (nur Schritte mit mindestens 10 späteren Texten).

**Belastbarkeit (ehrlich): gering.** (a) Die Helfer, die die Texte auswerteten, notierten bevorzugt *neue und auffällige* Phänomene; Selbstverständliches (Präpositionen, is/ea/id, hic/ille, Nominativ) steht kaum drin, obwohl es sehr häufig ist (Beispiel: is/ea/id in 2 von 117 späteren Texten, Präpositionen in 4 von 120). Der Wert unterschätzt Basisphänomene und taugt daher nur als **Gegenprobe nach oben** ("wird tatsächlich oft genannt"), nicht als Häufigkeitsmaß. (b) Schlagwortzuordnung ist grob: Familienregeln können Treffer verfehlen oder fremde Treffer zählen. (c) Die Buchtexte sind Lehrbuchtexte, keine Originaltexte; ihr Phänomenmix wird von der Lektionsprogression bestimmt. (d) Nur Phänomene mit eigenem Familien-Treffer; mehrere Schritte teilen sich eine Familie und damit denselben Wert.

### 2.4 Lehrplan

**Fakt:** `lehrplan_anforderungen.json` (Lehrplan Bayern, Latein 2. Fremdsprache; für Jgst 6-8 gelesen als Abruf-Zusammenfassung) verknüpft 173 der 205 Schritte mit mindestens einer Anforderung; kleinste verlangende Jahrgangsstufe: Jgst 6 = 72 Schritte, Jgst 7 = 58, Jgst 8 = 43, nicht genannt = 32.

**Jgst 9/10:** Der Plan nennt keine Einzelschritte; er verlangt pauschal, Grammatik zu "wiederholen und vertiefen", lektüretypische Besonderheiten herauszuarbeiten und komplexe Satzgefüge/Satzperioden zu analysieren. Ausdrücklich genannt sind nur **historisches Präsens** (kein Adeamus-Schritt), **Konjunktiv in der oratio obliqua** und **AcI in der oratio obliqua**. Dem Helfer-Abgleich zufolge fehlen diese drei im Buch. Als "ausdrücklich vorausgesetzt" wurden 17 Schritte markiert, die für oratio obliqua unmittelbar nötig sind (AcI-Schritte, Konjunktiv im Nebensatz/Zeitenfolge, Konjunktivformen). Alle übrigen: "nur pauschal". Das ist eine **Einschätzung des Helfers**, keine Lehrplanaussage.

## 3. Die Drei-Stufen-Regel

Zwei getrennte Beurteilungen je Schritt, danach eine einfache Verknüpfung.

| Spalte | Stufen | Wie bestimmt | Art |
|---|---|---|---|
| **Häufigkeit** (in Schulautoren) | hoch / mittel / niedrig | Phänomen-Familie (`familien.py`) mit einer Stufe samt Begründung; für 64 Einzelschritte eine eigene Stufe samt Begründung gesetzt (Rest: Wert der Familie). Hoch = praktisch in jedem Text, in vielen Sätzen. Mittel = in vielen Texten. Niedrig = nur gelegentlich. Belege (Byrne, Treebank-Zahlen) stehen im Begründungsfeld, wo vorhanden | **Einschätzung des Helfers**, teils durch Zahlen aus Q1/Q3/Q4 gestützt (Spalte `haeufigkeit_beleg`) |
| **Voraussetzungsrolle** | hoch / mittel / niedrig | Tragfähigkeit (Abschnitt 2.1): hoch = mindestens 20 spätere Neustoff-Schritte, mittel = 5-19, niedrig = 0-4 | **Berechnet**, Schwellen vom Helfer nach Augenmaß aus der Verteilung gesetzt |

**Stufe 1 "zentral":** Häufigkeit hoch **oder** Voraussetzungsrolle hoch.  
**Stufe 3 "selten/Rand":** Häufigkeit niedrig **und** Voraussetzungsrolle niedrig.  
**Stufe 2 "wichtig":** alles andere (u. a. mittel/mittel, mittel/niedrig, niedrig/mittel).  
**Übersichts-/Wiederholungsschritte** ("Geschafft!", WH): kein eigener Stoff; sie erhalten die häufigste Stufe ihrer Bezugsschritte und sind im JSON als geerbt gekennzeichnet (Feld `grund`).

Innerhalb von Stufe 1 trennt das Feld `kern` die Schritte, bei denen **beide** Spalten hoch sind (strenge Lesart von "zentral"), von denen, die nur durch eine Spalte in Stufe 1 kommen.

**Vorschlag Zielstufe für das Kind** (nur Vorschlag, im JSON `zielstufe_vorschlag`):

| Zielstufe | Wann |
|---|---|
| aktiv bilden können | Stufe 1 und Formenlehre; oder Stufe 2 Formenlehre, wo der Lehrplan ausdrücklich "bilden" verlangt |
| sicher erkennen und übersetzen | Stufe 1 Satzlehre; Stufe 2; Stufe 3, wo der Lehrplan "bilden" nennt |
| nur erkennen | Stufe 3 (sonst nicht vom Lehrplan als "bilden" verlangt) |

**Wichtig:** Stufe 3 heißt **nicht "weglassen"**: 30 der 34 Stufe-3-Schritte stehen im Lehrplan Jgst 6-8; sie müssen erkannt werden können, brauchen aber weniger Wiederholungsgewicht.

**Empfindlichkeit der Schwellen (Neustoff-Schritte, n=179):**

| Schwellen hoch/mittel | Stufe 1 | Stufe 2 | Stufe 3 |
|---|---|---|---|
| 15 / 3 | 69 | 78 | 32 |
| 20 / 5 (gewählt) | 65 | 81 | 33 |
| 25 / 8 | 64 | 81 | 34 |
| 30 / 10 | 64 | 80 | 35 |

Die Verteilung ist gegenüber den Schwellen stabil; entscheidender ist die Einschätzung der Häufigkeit (Abschnitt 4.5).

## 4. Anwendung auf alle 205 Schritte

### 4.1 Zahlen je Stufe und Band

| Band | Schritte | Stufe 1 | Stufe 2 | Stufe 3 | davon Übersichts-/WH-Schritte |
|---|---|---|---|---|---|
| 1 | 78 | 49 | 26 | 3 | 0 |
| 2 | 77 | 30 | 34 | 13 | 19 |
| 3 | 50 | 3 | 29 | 18 | 7 |
| **gesamt** | 205 | 82 | 89 | 34 | 26 |

Nur Neustoff-Schritte (ohne Übersichten): Stufe 1 = 65 (davon 33 "Kern", beide Spalten hoch), Stufe 2 = 81, Stufe 3 = 33 (von 179).

Kreuztabelle Häufigkeit (Zeilen) gegen Voraussetzungsrolle (Spalten), Neustoff-Schritte:

| Häufigkeit \ Rolle | hoch | mittel | niedrig |
|---|---|---|---|
| hoch | 33 | 14 | 13 |
| mittel | 5 | 11 | 67 |
| niedrig | 0 | 3 | 33 |

### 4.2 Verteilung je Lektion (Zahl der Schritte je Stufe)

| Band | Lektion | Schritte | S1 | S2 | S3 |
|---|---|---|---|---|---|
| 1 | 1 | 6 | 6 | 0 | 0 |
| 1 | 2 | 4 | 2 | 2 | 0 |
| 1 | 3 | 3 | 3 | 0 | 0 |
| 1 | 4 | 2 | 2 | 0 | 0 |
| 1 | 5 | 3 | 3 | 0 | 0 |
| 1 | 6 | 3 | 2 | 1 | 0 |
| 1 | 7 | 3 | 3 | 0 | 0 |
| 1 | 8 | 4 | 3 | 1 | 0 |
| 1 | 9 | 2 | 2 | 0 | 0 |
| 1 | 10 | 3 | 2 | 1 | 0 |
| 1 | 11 | 4 | 3 | 1 | 0 |
| 1 | 12 | 4 | 3 | 1 | 0 |
| 1 | 13 | 3 | 3 | 0 | 0 |
| 1 | 14 | 3 | 2 | 1 | 0 |
| 1 | 15 | 2 | 2 | 0 | 0 |
| 1 | 16 | 3 | 2 | 1 | 0 |
| 1 | 17 | 2 | 1 | 1 | 0 |
| 1 | 18 | 3 | 2 | 0 | 1 |
| 1 | 19 | 2 | 1 | 0 | 1 |
| 1 | 20 | 5 | 0 | 5 | 0 |
| 1 | 21 | 3 | 0 | 3 | 0 |
| 1 | 22 | 4 | 1 | 3 | 0 |
| 1 | 23 | 4 | 0 | 4 | 0 |
| 1 | 24 | 3 | 1 | 1 | 1 |
| 2 | 26 | 3 | 1 | 2 | 0 |
| 2 | 27 | 5 | 2 | 3 | 0 |
| 2 | 28 | 4 | 3 | 1 | 0 |
| 2 | 29 | 2 | 0 | 1 | 1 |
| 2 | 30 | 3 | 3 | 0 | 0 |
| 2 | 31 | 4 | 1 | 3 | 0 |
| 2 | 32 | 3 | 3 | 0 | 0 |
| 2 | 33 | 3 | 0 | 3 | 0 |
| 2 | 34 | 3 | 1 | 2 | 0 |
| 2 | 35 | 2 | 1 | 0 | 1 |
| 2 | 36 | 4 | 2 | 0 | 2 |
| 2 | 37 | 3 | 0 | 3 | 0 |
| 2 | 38 | 4 | 3 | 0 | 1 |
| 2 | 39 | 2 | 1 | 1 | 0 |
| 2 | 40 | 3 | 0 | 2 | 1 |
| 2 | 41 | 2 | 0 | 1 | 1 |
| 2 | 42 | 3 | 0 | 0 | 3 |
| 2 | 43 | 3 | 1 | 2 | 0 |
| 2 | 44 | 3 | 0 | 3 | 0 |
| 2 | 45 | 6 | 3 | 3 | 0 |
| 2 | 46 | 2 | 0 | 0 | 2 |
| 2 | 47 | 3 | 0 | 3 | 0 |
| 2 | 48 | 2 | 2 | 0 | 0 |
| 2 | 49 | 2 | 0 | 1 | 1 |
| 2 | 50 | 3 | 3 | 0 | 0 |
| 3 | 51 | 4 | 0 | 4 | 0 |
| 3 | 52 | 2 | 0 | 1 | 1 |
| 3 | 53 | 3 | 0 | 2 | 1 |
| 3 | 54 | 4 | 0 | 1 | 3 |
| 3 | 55 | 3 | 0 | 3 | 0 |
| 3 | 56 | 2 | 0 | 0 | 2 |
| 3 | 57 | 3 | 0 | 3 | 0 |
| 3 | 58 | 2 | 0 | 2 | 0 |
| 3 | 59 | 2 | 0 | 2 | 0 |
| 3 | 60 | 3 | 0 | 2 | 1 |
| 3 | 61 | 3 | 1 | 1 | 1 |
| 3 | 62 | 4 | 1 | 3 | 0 |
| 3 | 63 | 3 | 1 | 2 | 0 |
| 3 | 64 | 3 | 0 | 0 | 3 |
| 3 | 65 | 2 | 0 | 0 | 2 |
| 3 | 66 | 2 | 0 | 1 | 1 |
| 3 | 67 | 3 | 0 | 0 | 3 |
| 3 | 68 | 2 | 0 | 2 | 0 |

### 4.3 Die 25 Schritte mit der größten Diskrepanz zwischen Häufigkeit und Voraussetzungsrolle

Diskrepanz = Abstand zwischen Häufigkeitswert (hoch 2, mittel 1, niedrig 0) und Rollenwert (Tragfähigkeit/20, höchstens 2), nur Neustoff-Schritte; Gleichstand nach Tragfähigkeit. "häufig, trägt wenig" = viel im Text, aber wenig Späteres baut darauf; "selten, trägt viel" = Späteres baut darauf, aber selten in Texten.

| Nr | Schritt | Titel | Häufigkeit | Tragfähigkeit | Stufe | Art der Diskrepanz |
|---|---|---|---|---|---|---|
| 1 | B1-L04-G2F | Verb: Konsonantische Konjugation mit i-Erweiterung | hoch | 0 | 1 | häufig, trägt wenig |
| 2 | B1-L09-G2S | Präposition: in und sub | hoch | 0 | 1 | häufig, trägt wenig |
| 3 | B1-L16-G1S | Verwendung von Imperfekt und Perfekt | hoch | 0 | 1 | häufig, trägt wenig |
| 4 | B1-L22-G2S | Relativer Satzanschluss | hoch | 0 | 1 | häufig, trägt wenig |
| 5 | B2-L27-G1Sa | Verb: Passiv | hoch | 0 | 1 | häufig, trägt wenig |
| 6 | B2-L45-G2Sb | Zeitenfolge (Consecutio temporum) | hoch | 0 | 1 | häufig, trägt wenig |
| 7 | B2-L30-G2F | Verb: Perfekt, Plusquamperfekt, Futur II Passiv (Perfekt Passiv; Plusq | hoch | 1 | 1 | häufig, trägt wenig |
| 8 | B1-L09-G1S | Präpositionen mit Akkusativ und Ablativ | hoch | 2 | 1 | häufig, trägt wenig |
| 9 | B2-L28-G2S | Verwendung von hic, haec, hoc und ille, illa, illud | hoch | 2 | 1 | häufig, trägt wenig |
| 10 | B2-L28-G2F | Pronomen: Demonstrativpronomen ille, illa, illud | hoch | 3 | 1 | häufig, trägt wenig |
| 11 | B1-L10-G2S | Verwendung von is, ea, id | hoch | 4 | 1 | häufig, trägt wenig |
| 12 | B2-L28-G1F | Pronomen: Demonstrativpronomen hic, haec, hoc | hoch | 4 | 1 | häufig, trägt wenig |
| 13 | B2-L43-GS | Ablativus absolutus (Abl. abs.) | hoch | 4 | 1 | häufig, trägt wenig |
| 14 | B2-L36-G2F | Verb: Konjunktiv Plusquamperfekt (Aktiv; Sonderkonjugationen; Passiv) | hoch | 5 | 1 | häufig, trägt wenig |
| 15 | B2-L39-G1S | Konjunktiv im Nebensatz: Adverbialsätze mit cum | hoch | 5 | 1 | häufig, trägt wenig |
| 16 | B2-L38-G1S | Konjunktiv im Nebensatz: Nebensätze mit ut/nē | hoch | 6 | 1 | häufig, trägt wenig |
| 17 | B1-L10-G2F | Pronomen: Demonstrativpronomen is, ea, id | hoch | 7 | 1 | häufig, trägt wenig |
| 18 | B2-L36-G1F | Verb: Konjunktiv Imperfekt | hoch | 8 | 1 | häufig, trägt wenig |
| 19 | B2-L45-G1F | Verb: Bildung des Konjunktiv Präsens | hoch | 8 | 1 | häufig, trägt wenig |
| 20 | B1-L03-G2S | Akkusativ als Objekt | hoch | 12 | 1 | häufig, trägt wenig |
| 21 | B1-L12-G2F | Pronomen: Relativpronomen quī, quae, quae (Plural) | hoch | 12 | 1 | häufig, trägt wenig |
| 22 | B2-L32-G2S | Verwendung des PPP als Participium coniunctum (PC): Adverbiale (Sinnri | hoch | 12 | 1 | häufig, trägt wenig |
| 23 | B1-L12-G1F | Pronomen: Relativpronomen quī, quae, quod (Singular) | hoch | 13 | 1 | häufig, trägt wenig |
| 24 | B1-L19-G1F | Adjektiv (kons. Deklination): ein-, zwei- und dreiendig | hoch | 13 | 1 | häufig, trägt wenig |
| 25 | B2-L32-G1S | Verwendung des PPP als Participium coniunctum (PC): Attribut | hoch | 13 | 1 | häufig, trägt wenig |

**Artefakt der Daten (Fakt):** Formenlehre-Schritte tragen im Mittel 26.8 spätere Schritte (Median 6.5), Satzlehre-Schritte 6.6 (Median 0.0). Das Buch nennt als Voraussetzung meist den Formenschritt, selten die einzelne Verwendungsregel. Satzlehre-Schritte wirken deshalb "trägt wenig", auch wenn die Konstruktion lektürenah ist (z. B. Passiv, Zeitenfolge, Relativer Anschluss). Die Diskrepanz-Liste zeigt dadurch fast nur eine Richtung.

Umgekehrte Richtung ("selten oder mittel, trägt viel"; Häufigkeit nicht hoch, Tragfähigkeit mindestens 20):

| Schritt | Titel | Häufigkeit | Tragfähigkeit | Stufe |
|---|---|---|---|---|
| B1-L06-G1F | Substantiv: Dativ (a-/o-/kons. Deklination) | mittel | 91 | 1 |
| B1-L02-G+S | Substantiv: Die Apposition | mittel | 77 | 1 |
| B1-L14-G1F | Verb: Sonderkonjugation der Verben velle, nōlle und mālle (Präsens) | mittel | 30 | 1 |
| B1-L14-G2F | Verb: Sonderkonjugation der Verben velle, nōlle und mālle (Perfekt) | mittel | 30 | 1 |
| B1-L07-G2F | Substantiv: Der Basisteil in der kons. Deklination (Stamm) | mittel | 20 | 1 |

Lesehilfe: Bei "häufig, trägt wenig" ist die Stufe 1 aus der Häufigkeit begründet (z. B. Abl. abs., Konjunktiv im Nebensatz, Passiv, PC): am Ende der Ketten stehen oft genau die lektürenahen Konstruktionen. Bei "selten, trägt viel" rettet die Voraussetzungsrolle den Schritt vor Stufe 3 (z. B. Apposition als Begriffsbasis für spätere Attribut-/Adverbialschritte).

### 4.4 Vollständige Liste der Stufe-3-Schritte mit Begründung

Alle Schritte mit Häufigkeit niedrig **und** Voraussetzungsrolle niedrig. Spalten: Tragfähigkeit (spätere Abhängige), Lehrplan-Jgst (kleinste verlangende), Textanteil = Anteil späterer Buchtexte, die die Familie nennen (Gegenprobe, siehe 2.3), Zielstufe-Vorschlag. Ein Fachmensch kann je Zeile am Begründungsfeld widersprechen.

| Schritt | Titel | Tragf. | Lehrplan | Textanteil | Zielstufe | Begründung (Häufigkeit) |
|---|---|---|---|---|---|---|
| B1-L18-G2S | Akkusativ der zeitlichen Ausdehnung | 0 | 6 | 2 % | nur erkennen | Akkusativ der Ausdehnung |
| B1-L19-G2F | Numeralia 1–12 | 1 | 6 | 1 % | nur erkennen | Zahlwörter 1-12 |
| B1-L24-G2S | Verwendung des Futur II | 0 | nicht genannt | 13 % | nur erkennen | Futur II selten außerhalb von Rede/Konditionalsätzen (Einschätzung) |
| B2-L29-G2F | Numeralia 11–2000 | 0 | 7 | 0 % | nur erkennen | Zahlwörter 11-2000 |
| B2-L35-GS | Subjekts- und Objektsgenitiv (Genitivus subiectivus und obiectivus) | 0 | 7 | 5 % * | nur erkennen | Gen. subiectivus/obiectivus: selten, Übersetzungsproblem |
| B2-L36-G1S | Irrealis der Gegenwart | 1 | 7 | 30 % | nur erkennen | Konjunktiv im Hauptsatz selten im Vergleich zu Nebensatz-Konjunktiv (Einschätzung); Bamberger Konzept: Konjunktivfunktionen teils erst bei Bedarf [ABGERUFEN, Buchner] |
| B2-L36-G2S | Irrealis der Vergangenheit | 0 | 7 | 30 % | nur erkennen | Konjunktiv im Hauptsatz selten im Vergleich zu Nebensatz-Konjunktiv (Einschätzung); Bamberger Konzept: Konjunktivfunktionen teils erst bei Bedarf [ABGERUFEN, Buchner] |
| B2-L38-G2S | Konjunktiv im Nebensatz: Nebensätze mit nē nach Ausdrücken des Fürchtens un | 0 | 7 | 58 % * | nur erkennen | ne nach Furchtverben: etwa 1/100 so häufig wie indirekte Rede nach Byrne [ABGERUFEN, Zusammenfassung] |
| B2-L40-G2S | Doppelter Akkusativ und doppelter Nominativ | 0 | 7 | 4 % | nur erkennen | Einschätzung: Randkonstruktionen |
| B2-L41-G2S | Ortsangaben: Ablativ und Akkusativ | 0 | nicht genannt | 2 % | nur erkennen | Einschätzung |
| B2-L42-G1S | Dativ des Vorteils (Dativus commodi) | 2 | 7 | 2 % | nur erkennen | Einschätzung: Randkonstruktionen |
| B2-L42-G2S | Dativ des Zwecks (Dativus finalis) | 0 | 7 | 2 % | nur erkennen | Einschätzung: Randkonstruktionen |
| B2-L42-G3S | Verben mit Dativ und Akkusativ | 0 | nicht genannt | 2 % | nur erkennen | Einschätzung: Randkonstruktionen |
| B2-L46-G1F | Pronomen: Demonstrativpronomen iste, ista, istud | 0 | 7 | 2 % * | nur erkennen | iste: selten außerhalb Cicero-Reden |
| B2-L46-G2S | Adjektive mit Genitiv | 0 | nicht genannt | 4 % * | nur erkennen | Adjektive mit Genitiv: selten |
| B2-L49-G2F | Verb: Imperativ Singular von dīcere, dūcere, facere, ferre | 0 | 7 | 14 % * | nur erkennen | Sonderformen dic, duc, fac, fer: nur im Imperativ |
| B3-L52-G2S | Ablativ des Vergleichs (Ablativus comparationis) | 0 | 8 | 16 % * | nur erkennen | Ablativ des Vergleichs: selten |
| B3-L53-GS-F | Partizip Futur Aktiv (Partizip der Nachzeitigkeit) / Bildung des PFA | 4 | 8 | 6 % | nur erkennen | PFA selten; Infinitiv Futur/coniugatio periphrastica (Einschätzung) |
| B3-L54-G1F | Verb: Infinitiv Futur Aktiv | 0 | 8 | 50 % * | nur erkennen | Infinitiv Futur: Formen selten |
| B3-L54-G2F | Verb: PFA mit einer Form von esse | 0 | 8 | 0 % | nur erkennen | PFA mit esse: selten |
| B3-L54-G3S | Konjunktiv im Nebensatz: Nachzeitigkeit | 0 | 8 | 59 % * | nur erkennen | Konjunktiv Nachzeitigkeit (-urus sim/essem): selten |
| B3-L56-G1S | Konjunktiv im Hauptsatz: Unerfüllbarer Wunsch (Optativ) | 2 | 8 | 21 % | nur erkennen | Konjunktiv im Hauptsatz selten im Vergleich zu Nebensatz-Konjunktiv (Einschätzung); Bamberger Konzept: Konjunktivfunktionen teils erst bei Bedarf [ABGERUFEN, Buchner] |
| B3-L56-G2S | Konjunktiv im Hauptsatz: Erfüllbarer Wunsch (Optativ) | 0 | 8 | 21 % | nur erkennen | Konjunktiv im Hauptsatz selten im Vergleich zu Nebensatz-Konjunktiv (Einschätzung); Bamberger Konzept: Konjunktivfunktionen teils erst bei Bedarf [ABGERUFEN, Buchner] |
| B3-L60-G1F | Verb: Semideponentien | 0 | 8 | 58 % * | nur erkennen | Semideponentien: wenige Verben (audere, gaudere, fieri...) |
| B3-L61-G1S | Genitiv und Ablativ der Eigenschaft (Genitivus/Ablativus qualitatis) | 0 | 8 | 6 % * | nur erkennen | Gen./Abl. qualitatis: selten |
| B3-L64-G1F | Verb: Sonderkonjugation des Verbs fierī | 0 | 8 | 22 % | nur erkennen | Einschätzung |
| B3-L64-G1S | Verwendung des unpersönlichen fit | 0 | 8 | 22 % | nur erkennen | Einschätzung |
| B3-L64-G2S | Korrelativa | 0 | 8 | 11 % | nur erkennen | Einschätzung |
| B3-L65-G1F | Verb: Perfektpräsentien | 0 | 8 | 0 % | nur erkennen | Einschätzung |
| B3-L65-G2S | NcI (Nominativus cum Infinitivo) | 0 | 8 | 29 % | nur erkennen | NcI selten; Bamberger Konzept erwähnt ihn nicht unter den früh einzuführenden Phänomenen (Einschätzung) |
| B3-L66-G1F | Pronomen: Relativpronomina quisquis, quidquid und quīcumque, quaecumque, qu | 0 | 8 | 80 % * | nur erkennen | quisquis/quicumque: selten |
| B3-L67-G1S | Konjunktiv im Hauptsatz: Möglichkeit (Potentialis) | 0 | 8 | 33 % | nur erkennen | Konjunktiv im Hauptsatz selten im Vergleich zu Nebensatz-Konjunktiv (Einschätzung); Bamberger Konzept: Konjunktivfunktionen teils erst bei Bedarf [ABGERUFEN, Buchner] |
| B3-L67-G2S | Konjunktiv im Hauptsatz: Überlegung (Deliberativ) | 0 | 8 | 33 % | nur erkennen | Konjunktiv im Hauptsatz selten im Vergleich zu Nebensatz-Konjunktiv (Einschätzung); Bamberger Konzept: Konjunktivfunktionen teils erst bei Bedarf [ABGERUFEN, Buchner] |
| B3-L67-GESCHAFFT | Geschafft! – Funktionen des Konjunktivs im Hauptsatz (Übersichtsschritt, Stufe geerbt, kein eigener Stoff) | - | - | - | nur erkennen | siehe `grund` im JSON |

\* Textanteil gilt für die breitere Phänomen-Familie (z. B. alle ut/nē/cum-Nebensätze), nicht für den Einzelschritt, dessen Häufigkeit abweichend eingeschätzt wurde; er stützt die Einschätzung "niedrig" dort **nicht** und darf nicht als Beleg gegen die Einstufung gelesen werden.

### 4.5 Strittigste Einstufungen (Einschätzung des Helfers)

Stellen, an denen ein Fachmensch am ehesten widersprechen wird:

1. **Ablativus absolutus.** L43 G S: Stufe 1 (Zielstufe "sicher erkennen und übersetzen"), L44 G1 S/G2 S: Stufe 2. Häufig bei Caesar (Q1: 384 Belege BG), laut Bamberger Konzept (Q2) in Martial/Catull/Phädrus verzichtbar. Autorenabhängig; da Caesar/Nepos im Zielpfad stehen, wurde die Häufigkeit mit "hoch" angesetzt.
2. **Konjunktiv im Hauptsatz (Irrealis, Optativ, Potentialis, Deliberativ; L36 G1S/G2S, L56, L67), Stufe 3.** Q2 stützt "nicht auf Vorrat"; aber Irrealis und Hortativ treten bei Cicero und in Dichtung auf, und der Lehrplan Jgst 7/8 verlangt sie. Risiko: zu niedrig gewichtet.
3. **ne nach Furchtverben (L38 G2S), Stufe 3.** Q1: etwa hundertmal seltener als indirekte Rede; als einzelne Regel dennoch Lehrplanstoff.
4. **Gerundium/Gerundivum (L55, L62, L63), Stufe 2.** Bei Caesar (Q1: Gen. Gerundium 29, Gerundiv 17 Belege) und Cicero nicht selten, in Q2 aber "bei Bedarf". Stufe 2 ist ein Kompromiss.
5. **Deponentien (L58-L60), Stufe 2, Semideponentien Stufe 3.** Q1: Deponens-Perfektpartizip 88 Belege Caesar, aber nur 7 Cicero; autorenabhängig.
6. **Futur I/II, Plusquamperfekt (Stufe 2 bzw. 3).** Futur II ist selten (L24 G2 S Verwendung: Stufe 3), aber die Form L24 G2 F wird in der Voraussetzungsangabe zu L45 G2 F (Konjunktiv Perfekt) genannt; deshalb Stufe 2 für die Form (Tragfähigkeit 6).
7. **Zahlwörter (L19 G2F, L29 G2F), Stufe 3.** Bei Caesar (Truppenzahlen) tatsächlich häufig, aber meist als Zahl nachschlagbar; "nur erkennen" ist vertretbar, kann aber für die Caesar-Lektüre eine Nachbesserung nötig machen.
8. **Demonstrativpronomen hic/ille/is (L10, L28), Stufe 1 trotz Textanteil von 1-2 %.** Die Texte nennen sie kaum, sie sind aber sehr häufig (Einschätzung); hier widerspricht die Textgegenprobe der Einschätzung (siehe Feld `unsicher`).
9. **Apposition (L2 G+S), Stufe 1 nur über die Voraussetzungsrolle.** Die Rolle stammt aus einer Verweiskette (Apposition als Verweisziel für "Attribut"); fachlich ist die Apposition selbst nicht zentral.

Anzahl Schritte, bei denen die Textgegenprobe die Häufigkeitseinschätzung nicht stützt (Feld `unsicher`): 27 (hoch mit unter 10 % Textanteil: 21; niedrig mit mindestens 30 % Textanteil: 6).

### 4.6 Verteilung der Zielstufen-Vorschläge

| Stufe | aktiv bilden können | sicher erkennen und übersetzen | nur erkennen |
|---|---|---|---|
| 1 | 39 | 43 | 0 |
| 2 | 2 | 87 | 0 |
| 3 | 0 | 0 | 34 |

Der Vorschlag ist rein regelbasiert (Stufe, Formen- oder Satzlehre, Lehrplan-Verb "bilden"); er ersetzt keine fachliche Entscheidung.

### 4.7 Wo das JSON die ganze Tabelle enthält

`/home/claude/latein/plan/wichtigkeit_grammatik.json` enthält je Schritt: g_id, band, lektion, titel, tragfaehigkeit (und direkt/alle), uebungen (und hoch sicher, spätere Lektionen), textvorkommen (und Anteil, Gesamtzahl späterer Texte, alle Texte, Familie), lehrplan_klasse, lehrplan_9_10, haeufigkeit (mit Grund und Beleg-Flag), voraussetzungsrolle, stufe, kern, grund, zielstufe_vorschlag, unsicher.

## 5. Grenzen

### 5.1 Was sich mit den vorhandenen Daten nicht sagen lässt

- **Echte Häufigkeit in Originaltexten.** Der Bestand hat die Buchtexte nicht im Wortlaut, nur eine Auswertung, die vor allem Auffälliges nennt. Lehrbuchtexte sind außerdem lektionsgesteuert und nicht repräsentativ für Caesar, Nepos oder Cicero.
- **Häufigkeit pro Satz oder pro 1000 Wörter.** Es gibt nur "in n Texten genannt"; Zahlen im Text ("ca. 8") sind Schätzungen der Helfer, nicht addiert.
- **Autorenabhängigkeit.** Die Häufigkeitsspalte ist über alle Zielautoren gemittelt; einzelne Autoren (Martial, Catull, Phädrus gegen Caesar, Cicero) gewichten anders (Q2).
- **Echte Abhängigkeit.** Der Graph zeigt, was das Buch als Voraussetzung nennt, nicht, was zwingend logisch vorausgesetzt ist. Teile sind per Stichwort aufgelöst (388 von 571 Kanten).
- **Schwierigkeit für das Kind.** Häufigkeit sagt nichts über Lernaufwand; Q3 nennt Komplexität und Fremdheit als eigene Kriterien. Sie sind hier nicht erfasst.
- **Lehrplan Jgst 9/10.** Nur pauschale Aussagen; Nepos/Caesar-Lektüre nennt keine Grammatikschritte. Jgst 6-8 wurden als Abruf-Zusammenfassung gelesen.

### 5.2 Skizze einer echten Zählung an Caesar und Nepos (nicht durchgeführt)

1. Texte: *Bellum Gallicum* 1-7 und Nepos (Auswahl der Viten) aus frei verfügbaren, bereits annotierten Quellen: Perseus Latin Dependency Treebank/UD-Latin-Perseus (enthält nur Auszüge, u. a. BG 2), LASLA (Caesar BG, siehe 1.3), alternativ eigener Lauf mit einem Lemmatisierer/Parser auf den Perseus- oder Latin-Library-Texten.
2. Regeln: je Schritt eine Erkennungsregel auf Morphologie plus Dependenz (Abl. abs. = Abl. Partizip + Abl. Nomen ohne Satzbezug; AcI = Verb dicendi/sentiendi + Akk. + Inf.; cum-Konjunktiv; ut/ne-Satz; Gerundium/Gerundiv an -nd-; Deponens an Lemma-Flag).
3. Auswertung: Vorkommen je 1000 Wörter und Anteil der Kapitel/Sätze mit mindestens einem Treffer je Phänomen, getrennt nach Autor; Rang und kumulierte Abdeckung (wie Byrne, Q1).
4. Prüfung: Stichprobe von 100-200 Sätzen von Hand gegenprüfen (Präzision/Trefferquote je Regel), damit die automatischen Zahlen belegt sind.
5. Aufwand (Einschätzung des Helfers): bei vorhandener Annotation (LASLA/Treebank) etwa 2-4 Arbeitstage für Regeln und Stichprobe; ohne vollständige Annotation (eigener Parser für Caesar/Nepos) eher 1-2 Wochen, und die Satzfunktionen (Konjunktivfunktionen, Kasusfunktionen wie Dativus finalis) bleiben auch dann nur mit viel Handarbeit zählbar.

