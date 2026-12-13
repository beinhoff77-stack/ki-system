# Baut /home/claude/ergebnisse/feinarbeit11/zusatzziele.json und .md (nur Ausgabe, aendert keine maßgeblichen Dateien)
import json

G = []  # Zielvorschlaege

def add(**k): G.append(k)

add(nr=1, kuerzel="FW", bezeichnung="Fremd- und Lehnwörter auf das lateinische Wort zurückführen",
 kann="Das Kind kann ein deutsches oder englisches Fremd- oder Lehnwort auf das zugrunde liegende, schon gelernte lateinische Wort zurückführen und die Bedeutung des Fremdworts daraus erklären.",
 stufe=["erkennen", "anwenden"],
 quelle="Vorschlag Nr. 1 in uebung_ziel_nachbesserung_protokoll.md, Abschnitt 8 (f)",
 fakt=[
  "Lehrplan: LP-99 (Jgst 6: Lehn-/Fremdwörter, v. a. Englisch, Verwandtschaft zu romanischen Sprachen erkennen) und LP-102 (Jgst 7: Bezüge zu Lehn-/Fremdwörtern, Englisch, Romanisch). Abgleich-Urteil für beide: nicht_im_bestand (0 Treffer in lernziele.json).",
  "Schulaufgaben-Befund (ISB-Jahrgangsstufentest Jgst 6, 2023-2025, L1): Typ Wortfamilie/Fremdwörter 7 von 60 Aufgaben; 2025 Aufg. 14 Wortbildung/Fremdwort (2 BE, Eintragen); Kultur-Bereich III nennt Fremdwörter als Themenfeld (bayern_amtlich.md, lj1.md).",
  "Buch behandelt das Thema bereits in Übungen: 26 Übungen (Band 1: 8, Band 2: 9, Band 3: 9), davon 9 ohne Ziel (ziel_fehlt_im_bestand). Früheste: U-B1-L07-01; weitere u. a. U-B1-L10-01, U-B1-L18-02, U-B1-L25-09, U-B1-Z87-03, U-B2-L36-02, U-B2-L46-01, U-B3-L52-01, U-B3-Z64-68-02.",
  "Buch-Einführungen im Wortschatzteil: E-B2-L27-W (res publica/publicus, Fremdwort-Bezug), E-B3-L61-W2 (Fremdwort Experte), E-B3-L63-W (Präsens, Patient, Edikt).",
  "Das Thema ist also im Buch vorhanden, aber als Ziel-Ebene unbesetzt. Kein Grammatikschritt und kein Kann-Ziel nennt Fremd-/Lehnwörter.",
  "Lemmata mit Brückenwort (analyse_bruecken_v2.json, mindestens eine nicht gestrichene Brücke): 646 von 1272 (Band 1: 245 von 452; Band 2: 242 von 457; Band 3: 159 von 363); davon deutsche Brücke 487, englische Brücke 534; bis einschließlich L10: 129. Klasse A (selbsterklärend ab Kl. 6): 389; A+B: 578; falsche Freunde (Klasse E): 26."],
 einschaetzung=[
  "Höchste Prüfungsnähe der sechs Vorschläge: Fremdwörter sind im amtlichen Test ein fester Aufgabentyp. (Einschätzung; der ISB-Test ist ein L1-Test, die L2-Schulaufgabe ist nur über Schulseiten belegt.)",
  "Die Brücken-Einstufungen sind laut meta.status 'FACHURTEIL des Zweitprüfers, ohne Quelle, ungeprüft'; vor Aufgabenbau stichprobenartig gegenlesen.",
  "Sinnvoll in zwei Schwierigkeitsstufen: Stufe 1 nur Klasse-A-Brücken (Kl. 6), Stufe 2 Klasse B/C und Ableitungen aus dem PPP (U-B2-Z26-30-12, U-B2-Z31-35-09, U-B2-Z36-39-02, U-B2-Z43-44-01)."],
 ab="Klasse 6, ab Lektion 7 (erste Buch-Übung U-B1-L07-01; das Protokoll nannte L10). Band-Staffelung wie im Protokoll: Band 1 ab L7/L10, Band 2 ab L26, Band 3 ab L51.",
 andocken=["Wortschatz-Ziele Z-B1-L07-W bis Z-B3-L68-W (Lemmata-Ebene)", "Lemmata mit Brückenwort aus analyse_bruecken_v2.json (646; Kernmenge Klasse A: 389)", "PPP-Fremdwörter: G-B2-L30-G1F, Z-B2-L30-G1F-2 (unregelmäßige PPP aus Stammformen)", "Übungen ohne Ziel: U-B1-L25-09, U-B1-Z87-03, U-B2-Z26-30-11, U-B3-Z51-54-08, U-B3-Z51-54-15, U-B3-Z55-58-07, U-B3-Z64-68-02"],
 formate=[
  "Zuordnen: vier bis sechs Fremdwörter links, die zugehörigen lateinischen Lemmata (aus den bisher gelernten) rechts; je ein überzähliges Lemma als Ablenker.",
  "Ankreuzen: zu einem Fremdwort mit angezeigtem lateinischem Ursprungswort die richtige Bedeutung aus drei Angaben wählen; als Ablenker bei Klasse-E-Wörtern (falsche Freunde) die irreführende Bedeutung.",
  "Lücke: deutscher Satz mit einer Lücke; aus einer Wortliste das Fremdwort wählen, dessen lateinisches Ursprungswort als Hinweis dasteht."],
 aufwand="mittel", empfehlung="aufnehmen", prioritaet=1,
 begruendung="Prüfungsrelevanz belegt (ISB-Test, Lehrplan LP-99/LP-102), Buch übt es schon (26 Übungen, 9 ohne Ziel), Daten liegen vor (Brücken v2). Aufwand liegt im Gegenlesen der Brücken und im Bau geeigneter Ablenker.",
 kennung=["ZZ-B1-L07-FW-1", "ZZ-B2-L26-FW-1", "ZZ-B3-L51-FW-1"],
 kennung_hinweis="Eine Kennung je Band (Staffelung), analog Z-B<Band>-L<LL>-<Schritt>-<n>; ZZ = Zusatz, nicht aus dem Buch.")

add(nr=2, kuerzel="WA", bezeichnung="Wortarten bestimmen und unterscheiden",
 kann="Das Kind kann die Wortart eines lateinischen Wortes bestimmen (Substantiv, Verb, Adjektiv, Adverb, Pronomen, Präposition, Konjunktion/Subjunktion) und bei mehrdeutigen Wörtern nach der Funktion im Satz unterscheiden.",
 stufe=["erkennen"],
 quelle="Vorschlag Nr. 2 in uebung_ziel_nachbesserung_protokoll.md, Abschnitt 8 (f)",
 fakt=[
  "Lehrplan: LP-0 (Jgst 6: Grammatische Grundbegriffe, ausdrücklich 'Wortarten'; im Abgleich als gedeckt gewertet, gedeckt über Formenschritte) und LP-96 (Jgst 6: Vokabular nach Wortarten, Wort-/Sachfeldern, Wortfamilien ordnen; Urteil nicht_im_bestand).",
  "Kein Kann-Ziel hat 'Wortart' im Text (Suche in allen 496 Kann-Zielen: 0 Treffer).",
  "Buch-Übungen: 6 (U-B1-L07-02, U-B2-L37-05, U-B2-L37-06, U-B2-Z26-30-04, U-B3-L67-01, U-B3-Z51-54-09); 3 davon ohne Ziel.",
  "Schulaufgaben-Befund: in den 60 ausgewerteten ISB-Aufgaben gibt es keinen eigenen Typ 'Wortart'; verwandt sind Formen bestimmen (10), Kongruenz/Pronomen (5), Syntax/Satzglieder (6).",
  "Daten: lemmata.json trägt für alle 1272 Lemmata das Feld wortart (verb 457, substantiv 407, adjektiv 173, adverb 107, pronomen 28, praeposition 24, subjunktion 20, konjunktion 14, partikel 14, weitere 18)."],
 einschaetzung=[
  "Wortart ist Voraussetzung für Formenbestimmen und Satzanalyse; als eigenes Ziel nur als kleine Absicherung sinnvoll, nicht als Prüfungsschwerpunkt.",
  "Mehrdeutige Wörter (Buch: quod als Subjunktion oder Relativpronomen, U-B2-L37-05; Homonyme L-ubi-1/L-ubi-2) sind der Mehrwert gegenüber dem Formenwissen."],
 ab="Klasse 6, ab Lektion 7 (U-B1-L07-02), Auffrischung Klasse 7 ab L26 (U-B2-Z26-30-04).",
 andocken=["Lemmata-Feld wortart (alle 1272)", "G-B1-L01-G1F, G-B1-L01-G2F (Verb/Substantiv als Wortart eingeführt)", "G-B2-L37-G2S (quod: Wortart und Sinnrichtung)", "Homonyme: L-ubi-1/L-ubi-2 und die weiteren 11 Homonym-Gruppen (lemmata.json, homonym_entscheidungen)"],
 formate=[
  "Ankreuzen: ein im Satz markiertes Wort (Satz aus einem Buch-Lesetext) – Wortart aus vier Angaben wählen.",
  "Zuordnen: zwölf Wörter der letzten Lektionen auf die Spalten der Wortarten ziehen (Lemmata-Feld wortart liefert die Lösung).",
  "Ankreuzen (Reihenaufgabe wie im Buch): aus einer Wortreihe das Wort wählen, das nicht zur Wortart der anderen passt."],
 aufwand="klein", empfehlung="aufnehmen", prioritaet=6,
 begruendung="Daten vollständig vorhanden, kaum Redaktionsarbeit, Lehrplanzeile LP-96 sonst unbesetzt. Geringe Prüfungsnähe, daher nachrangig.",
 kennung=["ZZ-B1-L07-WA-1", "ZZ-B2-L26-WA-2"],
 kennung_hinweis="WA-1 Grundlegung Klasse 6, WA-2 Wiederholung/mehrdeutige Wörter Klasse 7.")

add(nr=3, kuerzel="SR", bezeichnung="Sinnrichtungen erkennen und benennen (Adverb, Präposition, Konjunktion)",
 kann="Das Kind kann Adverbien, Präpositionen und Konjunktionen nach ihrer Sinnrichtung (Zeit, Ort, Grund, Art und Weise) einordnen und benennen.",
 stufe=["erkennen"],
 quelle="Vorschlag Nr. 3 in uebung_ziel_nachbesserung_protokoll.md, Abschnitt 8 (f): 'Adverbien, Konjunktionen, Präpositionen den Sinnrichtungen Zeit, Ort, Grund, Art und Weise zuordnen'",
 fakt=[
  "Das Buch deckt Sinnrichtungen bei Nebensätzen und Satzwertigem schon mit Kann-Zielen ab: Z-B1-L24-G1S-1, Z-B2-L32-G2S-1, Z-B2-L33-G2S-1, Z-B2-L34-G1S-1, Z-B2-L34-GESCHAFFT-1, Z-B2-L37-GESCHAFFT-1, Z-B2-L38-G1S-1, Z-B2-L39-G1S-2, Z-B2-L43-WHS-1, Z-B2-L43-GS-2, Z-B2-L44-G1S-2, Z-B2-L48-WH1S-1 (12 Ziele). Dazu 16 Übungen mit 'Sinnrichtung' in Thema/Tätigkeit (15 mit Grammatik-Ziel).",
  "Lücke ist eng: nur U-B1-Z87-12 (b) (Wörter den Sinnrichtungen Zeit, Ort, Grund, Art und Weise zuordnen) hat kein Ziel; die zugehörigen Schritte (Adverbien) stehen in Band 1 vor L24.",
  "Lehrplan: LP-33 (Jgst 6: Adverbialsätze temporal, kausal, konditional, konzessiv; gedeckt), LP-59, LP-83 (adversativ; gedeckt). Eine Lehrplanzeile zu Adverb/Präposition nach Sinnrichtung gibt es nicht.",
  "Schulaufgaben-Befund: ISB 2025 Aufg. 5 'Sprachbetrachtung (Sinnrichtung)', Ankreuzen, 2 BE (Typzuordnung durch das Abrufwerkzeug)."],
 einschaetzung=[
  "Kein neues Ziel für Nebensätze, Partizipialkonstruktionen und Abl. abs.: die bestehenden 12 Ziele reichen. Der Prüfungstyp (Sinnrichtung ankreuzen) ist damit bedient, wenn die Aufgabenformate über diese Ziele laufen.",
  "Ein kleines Zusatzziel nur für Adverb/Präposition/Konjunktion nach Zeit, Ort, Grund, Art und Weise schließt die letzte Lücke und gibt dem Fachbegriff 'Sinnrichtung' einen frühen Platz (Klasse 6)."],
 ab="Klasse 6, ab Lektion 15 (Block Üben und Vertiefen L11-15, U-B1-Z87-12); Querverweis auf die 12 bestehenden Ziele ab Lektion 24.",
 andocken=["Lemmata Wortart adverb (107), praeposition (24), konjunktion (14), subjunktion (20)", "G-B1-L24-G1S, G-B2-L37-GESCHAFFT (Übersicht der vier Sinnrichtungen)", "Übung U-B1-Z87-12"],
 formate=[
  "Zuordnen: Adverbien und Präpositionen aus bereits gelernten Wörtern in vier Spalten (Zeit, Ort, Grund, Art und Weise) ziehen.",
  "Ankreuzen: zu einem Nebensatz aus dem Buch-Lesetext die Sinnrichtung wählen (temporal, kausal, konzessiv, konditional); Lösung aus den bestehenden Zielen.",
  "Lücke: deutsche Übersetzung mit Lücke; passende Subjunktion/Adverb nach vorgegebener Sinnrichtung aus Wortliste wählen."],
 aufwand="klein", empfehlung="aufnehmen (nur enger Zuschnitt)", prioritaet=7,
 begruendung="Das Thema ist durch 12 Ziele schon belegt; neu nur der enge Zuschnitt Adverb/Präposition. Formate für die vorhandenen Ziele zusätzlich bauen, Zusatzziel nur klein halten.",
 kennung=["ZZ-B1-L15-SR-1"], kennung_hinweis="Lektion 15 = Ende des Blocks L11-15; die Ziel-Regel des Protokolls lässt nur Ziele aus gleicher oder früherer Lektion zu.")

add(nr=4, kuerzel="DUM", bezeichnung="dum mit Konjunktiv",
 kann="Das Kind kann erkennen, dass dum mit Konjunktiv eine andere Bedeutung hat als dum mit Indikativ Präsens, und es sinngemäß übersetzen.",
 stufe=["erkennen", "uebersetzen"],
 quelle="Vorschlag Nr. 4 in uebung_ziel_nachbesserung_protokoll.md, Abschnitt 8 (f) ('dum mit Konjunktiv (Proviso)'), Anlass: Übung U-B3-Z64-68-13 in uebung_ziel_stichprobe.md Zeile 56",
 fakt=[
  "Buch-Behandlung: dum als Lemma L-dum (B1 L24, W-B1-L24-04, Bedeutungen '(solange) bis; solange; (m. Ind. Präs.) während'); in Z-B1-L24-G1S-2 (dum, postquam übersetzen); in der Übersicht G-B2-L37-GESCHAFFT; Übungen U-B1-Z140-08, U-B1-Z140-09, U-B2-L37-04 (alle mit Ziel).",
  "dum mit Konjunktiv kommt als Übungsthema genau einmal vor: U-B3-Z64-68-13 (3 Punkte, Niveau-Aufgabe), im Bestand nur mit Zielen für die Verbform (Z-B3-L65-G1F-1/-2). Keiner der 205 Grammatikschritte beschreibt dum mit Konjunktiv (Suche nach 'dum' in titel/regel/text: nur L24-G1S und L37-GESCHAFFT, beide ohne Konjunktiv).",
  "Lehrplan: keine eigene Zeile; verwandt LP-57 und LP-59 (Konjunktiv im Nebensatz nach Subjunktionen; Subjunktionen mit Indikativ und Konjunktiv, genannt cum und ut). Beide im Abgleich gedeckt.",
  "Schulaufgaben-Befund: kein Beleg in ISB-Test oder den übrigen Auswertungen."],
 einschaetzung=[
  "Die Bezeichnung 'Proviso' stammt aus dem Protokoll des Helfers; was das Buch zu dum mit Konjunktiv lehrt, ist im Bestand nicht belegt (Buchtext zu der Übung liegt nicht vor).",
  "Ein einzelnes Vorkommen in einer Niveau-Übung der Klasse 8 trägt kein eigenes Ziel. Grammatisch gehört es als Nebenfall zu den Zielen von LP-59."],
 ab="Klasse 8, frühestens Lektion 68 (Block Üben und Vertiefen L64-68, Übung U-B3-Z64-68-13).",
 andocken=["L-dum", "Z-B1-L24-G1S-2", "G-B2-L37-GESCHAFFT", "Z-B3-L65-G1F-1, Z-B3-L65-G1F-2 (nur für die Verbform in der Übung)"],
 formate=[
  "Ankreuzen: bei einem dum-Satz aus dem Buch die passende deutsche Wiedergabe unter drei Angaben wählen.",
  "Zuordnen: Sätze mit dum der Bedeutungsgruppe (während / solange / bis / wenn nur) zuordnen – nur mit Sätzen aus dem Buch.",
  "Lücke: deutsche Übersetzung mit Lücke für die Subjunktion ergänzen."],
 aufwand="klein", empfehlung="nicht aufnehmen", prioritaet=11,
 begruendung="Nur eine Übung, keine Lehrplan- und keine Prüfungsstütze, Buchtext fehlt im Bestand. Übung U-B3-Z64-68-13 ohne Ziel lassen oder als Hinweis an Z-B2-L37-GESCHAFFT-1 hängen.",
 kennung=[], kennung_hinweis="Falls später doch gewünscht: ZZ-B3-L68-DUM-1.")

add(nr=5, kuerzel="RB", bezeichnung="Relativsatz ohne Bezugswort",
 kann="Das Kind kann einen Relativsatz ohne Bezugswort (auch vorangestellt) erkennen und mit 'derjenige, der / wer' bzw. 'das, was / was' übersetzen.",
 stufe=["erkennen", "uebersetzen"],
 quelle="Vorschlag Nr. 5 in uebung_ziel_nachbesserung_protokoll.md, Abschnitt 8 (f) ('schon in L54', Übung U-B3-L54-08, Zeichen H)",
 fakt=[
  "Das Buch führt das Thema ein: G-B3-L68-G1S (S. 171), Einführung E-B3-L68-G1, Kann-Ziele Z-B3-L68-G1S-1 (erkennen) und Z-B3-L68-G1S-2 (uebersetzen), Übung U-B3-L68-03 (Sprichwörter mit vorangestelltem Relativsatz).",
  "U-B3-L54-08 (Hinweis H, Lektion 54) greift das Thema 14 Lektionen vor G-B3-L68-G1S auf; die Übung hat kein Ziel, weil Z-B3-L68-G1S-1/-2 später liegen und nicht zugelassen sind.",
  "Lehrplan: keine eigene Zeile; im Abgleich als Zusatz/Vertiefung gelistet (G-B3-L68-G1S unter den nicht zugeordneten Schritten). Verwandt: LP-31 (Relativsatz), LP-67 (quisquis, quicumque), LP-81, LP-82 (Jgst 8).",
  "Schulaufgaben-Befund: kein Beleg."],
 einschaetzung=[
  "Das vorgeschlagene Ziel gibt es schon (L68). Offen ist nur die Vorgriff-Übung in L54.",
  "Ein zusätzliches Ziel in L54 würde das Thema doppeln."],
 ab="Klasse 8, Lektion 68 (Ziel besteht); Vorgriff in Lektion 54.",
 andocken=["G-B3-L68-G1S", "Z-B3-L68-G1S-1", "Z-B3-L68-G1S-2", "U-B3-L54-08", "G-B1-L12-G1S (Relativsatz Grundlage)"],
 formate=[
  "Ankreuzen: in einem Satz aus dem Buch den Relativsatz ohne Bezugswort unter drei markierten Teilsätzen finden.",
  "Zuordnen: lateinische Relativsätze zu den deutschen Einleitungen (derjenige, der / wer / das, was / was) – nur Buchsätze.",
  "Lücke: deutsche Übersetzung mit Lücke für die Einleitung des Relativsatzes."],
 aufwand="klein", empfehlung="nicht aufnehmen", prioritaet=10,
 begruendung="Ziele bestehen (Z-B3-L68-G1S-1/-2). Nur U-B3-L54-08 als Vorgriff vermerken oder bei der Übungszuordnung eine Ausnahme zulassen; kein neues Ziel.",
 kennung=[], kennung_hinweis="Falls ein Vorgriffsziel erwünscht: ZZ-B3-L54-RB-1.")

add(nr=6, kuerzel="RW", bezeichnung="Redewendungen und Sentenzen wörtlich und übertragen erklären",
 kann="Das Kind kann eine lateinische Wendung oder einen Sinnspruch wörtlich übersetzen, die übertragene Bedeutung erklären und eine deutsche oder englische Entsprechung nennen.",
 stufe=["uebersetzen", "anwenden"],
 quelle="Vorschlag Nr. 6 in uebung_ziel_nachbesserung_protokoll.md, Abschnitt 8 (f) ('niedrige Priorität'); Lehrplanzeile LP-97",
 fakt=[
  "Lehrplan: LP-97 (Jgst 6: Wendungen wörtlich und übertragen erläutern und übersetzen; Abgleich: abgleich_wortschatz, 293 Wendungen im Bestand), LP-106 (Jgst 10: Wendungen erläutern), LP-124 (Jgst 9: wörtliche/übertragene Bedeutung im Wörterbuch).",
  "Buch: 23 Übungen mit Redewendung/Sprichwort/Sentenz/Zitat im Thema oder Auftrag (Band 1: 6, Band 2: 10, Band 3: 7), 11 davon ohne Ziel; Beispiele U-B1-Z87-15 (nicht wörtlich übersetzbare Formulierungen, englische Parallelen), U-B2-L26-12, U-B2-L36-09, U-B2-Z26-30-19, U-B3-Z51-54-04, U-B3-L68-03.",
  "293 Wendungen sind nicht lemmatisiert (lemmata.json, nicht_lemmatisiert); 240 davon sind einem Lemma zugeordnet (gehoert_zu), 53 fachlich zugeordnet.",
  "Schulaufgaben-Befund: kein eigener Typ in den 60 ausgewerteten ISB-Aufgaben; Lehrplan-Kulturzeile 'Rezeption: Produktnamen, geflügelte Worte, lateinische Ausdrücke' (LPK-18, Jgst 6) ist im Abgleich nicht_geprüft."],
 einschaetzung=[
  "Zwei Teile mit verschiedenem Gewicht: (a) Wendungen aus dem Wortschatz, durch LP-97 gedeckt und mit Daten (293 Wendungen); (b) Sentenzen und Sprichwörter, die im Buch als Zusatz in Übungen stehen und nicht zum Pflichtwortschatz gehören.",
  "Automatische Auswertung von (b) ist schwierig, weil die übertragene Bedeutung frei formuliert wird; nur Auswahlformate taugen."],
 ab="(a) Klasse 6, ab Lektion 15 (U-B1-Z87-15); (b) Klasse 7 und 8 (U-B2-L26-12 bis U-B3-L68-03).",
 andocken=["woerter.json / lemmata.json: Wendungen (293) mit gehoert_zu", "Übungen U-B1-Z87-15, U-B1-Z87-11 (nur Wortschatz-Bereich), U-B2-L26-12, U-B2-L36-09, U-B2-Z26-30-19, U-B3-Z51-54-04", "Wortschatz-Ziele Z-B1-L11-W bis Z-B1-L15-W"],
 formate=[
  "Zuordnen: lateinische Wendungen aus dem Wortschatz ↔ übertragene deutsche Bedeutung.",
  "Ankreuzen: zu einer Wendung die wörtliche Übersetzung und die übertragene Bedeutung aus je drei Angaben wählen.",
  "Lücke: deutsche Redewendung mit Lücke, das passende Wort aus der Wortliste einsetzen (Entsprechung der lateinischen Wendung)."],
 aufwand="mittel", empfehlung="teilweise aufnehmen: (a) jetzt, (b) später", prioritaet=8,
 begruendung="(a) ist lehrplanbelegt und datengestützt; (b) hat nur Buchübungen als Beleg und lässt sich schlecht automatisch prüfen.",
 kennung=["ZZ-B1-L15-RW-1 (Wendungen)", "ZZ-B2-L50-RW-2 (Sentenzen, nur falls (b) aufgenommen wird)"],
 kennung_hinweis="Zusatz, nicht aus dem Buch.")

add(nr=7, kuerzel="WB", bezeichnung="Wortbildung: Wörter in Bestandteile zerlegen und unbekannte Wörter erschließen",
 kann="Das Kind kann zusammengesetzte und abgeleitete lateinische Wörter in Präfix, Wortstamm und Endbaustein zerlegen und die Bedeutung eines unbekannten Wortes daraus erschließen.",
 stufe=["erkennen", "bilden", "anwenden"],
 quelle="Lehrplan-Lücke 'Wortbildung' aus lehrplan_abgleich.md (Abschnitt 2, Fakten: 0 Treffer für Wortbildung); Lehrplanzeilen LP-98, LP-102",
 fakt=[
  "Lehrplan: LP-98 (Jgst 6: Wörter nach einfachen Wortbildungsregeln analysieren, unbekannte erschließen; nicht_im_bestand), LP-102 (Jgst 7: weitere Wortbildungsregeln; nicht_im_bestand), LP-96 (Wortfamilien ordnen).",
  "Buch: 34 Übungen mit Wortbildung, Präfix, Wortfamilie oder Komposita (Band 1: 7, Band 2: 15, Band 3: 12); 13 davon mit Grammatik-Ziel, 21 nur mit Wortschatz-Ziel. Beispiele U-B1-L10-01, U-B2-L37-01, U-B2-L48-07, U-B2-Z36-39-11, U-B3-L51-02, U-B3-L61-02.",
  "Zwei Übungen verweisen auf 'Regeln S.134' (U-B3-L51-02, U-B3-L61-02); der Regeltext steht nicht im Bestand (kein Grammatikschritt).",
  "Kompositum-Einführungen im Wortschatzteil: E-B1-L05-W-Gb, E-B1-L21-W-G1, E-B2-L49-W-G1, E-B3-L51-W, E-B3-L53-W, E-B3-L67-W. Grammatikschritte mit Randhinweis zu Vorsilben: G-B1-L05-G2F, G-B1-L13-G2F, G-B2-L49-G1F.",
  "Ableitungsdaten (analyse_bruecken_v2.json): 441 Lemmata mit Ableitung bewertet: durchsichtig 212 (Band 1: 27, Band 2: 79, Band 3: 106), erklärungsbedürftig 142, Grundwort kommt später 76, undurchsichtig 11.",
  "Schulaufgaben-Befund: ISB 2025 Aufg. 14 Wortbildung/Fremdwort (2 BE); Typ Wortfamilie/Fremdwörter 7 von 60 Aufgaben; ISB-Aufgabenbeispiele Jgst 5/6: 3 von 15 zu Wortschatz/Wortbildung."],
 einschaetzung=[
  "Lücke nur auf der Ziel-Ebene, nicht im Buch. Eng verwandt mit Nr. 1 (Fremdwort) und zusammen aufbaubar: Wortbildung liefert die Bausteine, Fremdwort die Anwendung.",
  "Die Einstufung 'durchsichtig' verlangt laut v2-Maßstab, dass das Grundwort früher kommt; 76 Lemmata sind deshalb erst nach dem Grundwort verwendbar."],
 ab="Klasse 6, ab Lektion 10 (U-B1-L10-01, Verben zu Substantiven); Ausbau Klasse 7 ab Lektion 37 (U-B2-L37-01, Komposita); Klasse 8 ab Lektion 51 (U-B3-L51-02).",
 andocken=["Lemmata mit ableitung_bewertet (441; durchsichtig 212)", "G-B1-L05-G2F, G-B1-L13-G2F, G-B2-L49-G1F (Kompositum/Vorsilbe)", "Wortschatz-Ziele ab Z-B1-L10-W", "13 Übungen mit Grammatik-Ziel, 21 mit nur Wortschatz-Ziel (siehe uebungen_je_thema in der JSON)"],
 formate=[
  "Zuordnen: Präfixe (aus den Buch-Regeln, z. B. mit den in analyse_bruecken_v2.json genannten Bedeutungen) ↔ ihre Grundbedeutung.",
  "Ankreuzen: zu einem Kompositum aus bekanntem Präfix und bekanntem Grundverb die richtige Bedeutung aus drei Angaben wählen.",
  "Lücke: Tabelle Grundwort + Baustein = Wort; ein Teil fehlt, aus Liste wählen."],
 aufwand="mittel", empfehlung="aufnehmen", prioritaet=2,
 begruendung="Zwei Lehrplanzeilen unbesetzt, 34 Buchübungen vorhanden, Ableitungsdaten liegen fertig. Aufwand: Präfix-Bausteine im Buch gegenlesen (S.134 fehlt im Bestand).",
 kennung=["ZZ-B1-L10-WB-1", "ZZ-B2-L37-WB-2"], kennung_hinweis="WB-1 einfache Regeln (Klasse 6), WB-2 weitere Regeln (Klasse 7); Zusatz, nicht aus dem Buch.")

add(nr=8, kuerzel="AB", bezeichnung="Aussprache und Betonung (Betonungsregel anwenden)",
 kann="Das Kind kann bei einem lateinischen Wort mit Längenzeichen die betonte Silbe bestimmen und die Betonungsregel (vorletzte oder drittletzte Silbe, je nach Länge) begründen.",
 stufe=["erkennen", "anwenden"],
 quelle="Lehrplan-Lücke 'Aussprache/Betonung' aus lehrplan_abgleich.md; Lehrplanzeile LP-95",
 fakt=[
  "Lehrplan: LP-95 (Jgst 6: Vokabeln quantitätsgerecht und korrekt betont aussprechen; Abgleich: nicht_im_bestand, Hinweis: nur Randhinweise in Formen-Schritten).",
  "Teil-Deckung im Bestand: Kann-Ziel Z-B1-L04-G2F-3 (erkennen, 'Betonung der Infinitive'); Betonungsregeln in den Regeltexten G-B1-L04-G2F (vorletzte bzw. drittletzte Silbe), G-B1-L13-G1F (Betonungskasten S. 208, Perfektformen, 'am_druck_pruefen' offen), G-B2-L27-G2F (langes ē betont, Randhinweis).",
  "Wortschatz: 959 von 1272 Lemmata tragen Längenzeichen im Buchlatein; 9 Lemmata tragen das Akzentzeichen des Buchs (intellegere, iter, tangere, neglegere, occidere, comperire, cadere, reperire, accidere).",
  "Übungen: keine eigene Aussprache-Übung (Schlagwortsuche Aussprache/Betonung/Quantität: nur Fehltreffer); nahe: U-B1-L03-09 (vorlesen), U-B2-L31-09 (Vers laut lesen).",
  "Schulaufgaben-Befund: in den 60 ausgewerteten ISB-Aufgaben kein Aussprache-Typ. Die ChatGPT-Ideenrunde (gpt_ideenrunde_1740-1745.md, Zeile 13 'Rhythmus und Aussprache') stuft Aussprachearbeit als Aufwand groß ein und merkt 'Keine Bewertung nach Akzent' an."],
 einschaetzung=[
  "Die Betonungsregel lässt sich schriftlich prüfen (betonte Silbe anklicken); die eigentliche Aussprache nicht automatisch.",
  "Silbenlänge hängt auch von Positionslänge (Konsonantenhäufung) ab, die das Buch nicht markiert; eine saubere Automatik braucht eine Silbenregel und Prüfung der 959 Längenangaben (Buch: teilweise unsicher gelesen, siehe 'unsicher' in G-B1-L13-G1F)."],
 ab="Klasse 6, ab Lektion 4 (Betonungsregel im Buch); Wiederholung bei Verbformen ab L13 und L27.",
 andocken=["Z-B1-L04-G2F-3", "G-B1-L04-G2F, G-B1-L13-G1F, G-B2-L27-G2F", "Lemmata mit Längenzeichen (959)", "9 Lemmata mit Akzentzeichen"],
 formate=[
  "Ankreuzen: Wort in Silben gezeigt – betonte Silbe wählen.",
  "Zuordnen: Wörter mit Längenzeichen den Gruppen 'vorletzte Silbe betont' und 'drittletzte Silbe betont' zuordnen.",
  "Lücke: Betonungsregel als Lückensatz (vorletzte/drittletzte, lang/kurz) ergänzen."],
 aufwand="mittel", empfehlung="später", prioritaet=9,
 begruendung="Lehrplanzeile vorhanden, Buch hat die Regel, aber Prüfungs- und Übungsbeleg fehlen, und die Daten (Längenzeichen, Silbentrennung) brauchen eigene Prüfung. Zuerst Z-B1-L04-G2F-3 mit Formaten bedienen.",
 kennung=["ZZ-B1-L04-AB-1"], kennung_hinweis="Zusatz; würde Z-B1-L04-G2F-3 erweitern, nicht ersetzen.")

add(nr=9, kuerzel="IN", bezeichnung="Römische Zahlzeichen, Inschriften und Abkürzungen lesen",
 kann="Das Kind kann römische Zahlzeichen lesen und schreiben, eine einfache Inschrift mit Nominativ (wer) und Dativ (wem) auswerten und gängige Abkürzungen auflösen.",
 stufe=["erkennen", "anwenden"],
 quelle="Lehrplan-Lücke 'Inschriften' aus lehrplan_abgleich.md; Lehrplanzeilen LP-100, LP-102, LP-115",
 fakt=[
  "Lehrplan: LP-100 (Jgst 6: Römische Zahlzeichen, lateinische Inschriften und Abkürzungen erkennen; Abgleich: teilweise, 'Zahlzeichen in G-B1-L19-G2F und G-B2-L29-G2F; Inschriften/Abkürzungen: 0 Treffer'), LP-102 (Jgst 7: Inschriften und Abkürzungen deuten), LP-115 (Jgst 10: lokalhistorische Texte/Inschriften).",
  "Zahlwörter sind durch Kann-Ziele Z-B1-L19-G2F-1 bis -3 und Z-B2-L29-G2F-1 bis -3 belegt; das Wort 'Zahlzeichen' steht in keinem Kann-Ziel.",
  "Buch: 10 Übungen mit Inschrift/Abkürzung/Graffiti/Zahlzeichen (Band 1: 5, Band 2: 4, Band 3: 1), 5 davon ohne Ziel: U-B1-Z61-16 (Graffiti-Inschrift), U-B1-Z87-16, U-B1-Z87-17 (Triumphbogen, Nominativ/Dativ), U-B2-Z45-50-09 (Abkürzungen IMP und F.), U-B3-L62-08 (Konstantinsbogen); Zahlen: U-B1-L19-07, U-B1-Z119-07, U-B2-L29-07, U-B2-Z26-30-09.",
  "Schulaufgaben-Befund: kein eigener Typ in den 60 ausgewerteten ISB-Aufgaben; Inschriften können unter Kultur (Bereich III) oder Textarbeit fallen (Einschätzung)."],
 einschaetzung=[
  "Dreiteilig: Zahlzeichen (komplett automatisch erzeugbar, braucht kein Latein), Inschriften lesen (nur an Buch-Inschriften, Bildrechte und Wortlaut prüfen), Abkürzungen (Auswahl aus dem Buch).",
  "Quellenbasis für Inschriften und Abkürzungen ist dünn (zusammen 5 Übungen); Erfinden eigener Inschriften wäre ein Latein-Neubau und ist hier nicht vorgesehen."],
 ab="Klasse 6: Zahlzeichen ab Lektion 19; Inschrift lesen ab Lektion 15 (U-B1-Z87-17); Klasse 7: Abkürzungen ab Lektion 50 (U-B2-Z45-50-09).",
 andocken=["G-B1-L19-G2F, Z-B1-L19-G2F-1 bis -3", "G-B2-L29-G2F, Z-B2-L29-G2F-1 bis -3", "Übungen U-B1-Z87-17, U-B2-Z45-50-09, U-B3-L62-08, U-B1-Z61-16", "Lemma-Lernstoff Kasus: Nominativ/Dativ aus G-B1-L02, G-B1-L06"],
 formate=[
  "Lücke: arabische Zahl ↔ römisches Zahlzeichen (beide Richtungen), automatisch erzeugt und ausgewertet.",
  "Ankreuzen: zu einer Buch-Inschrift 'Wer hat gestiftet?' / 'Wem gewidmet?' aus drei Angaben wählen.",
  "Zuordnen: Abkürzungen aus dem Buch ↔ aufgelöste Formen (Liste aus U-B2-Z45-50-09 und den Buchlösungen)."],
 aufwand="klein für Zahlzeichen, mittel für Inschriften und Abkürzungen", empfehlung="teilweise aufnehmen: Zahlzeichen jetzt, Inschriften/Abkürzungen später", prioritaet=5,
 begruendung="Zahlzeichen sind eine Lehrplanzeile (LP-100), völlig automatisierbar und andocken an bestehende Ziele. Inschriften brauchen Buchwortlaut und Bildrechte; später.",
 kennung=["ZZ-B1-L19-IN-1 (Zahlzeichen)", "ZZ-B1-L15-IN-2 (Inschrift lesen)", "ZZ-B2-L50-IN-3 (Abkürzungen)"],
 kennung_hinweis="Nur IN-1 jetzt; IN-2 und IN-3 bei 'später'. Zusatz, nicht aus dem Buch.")

add(nr=10, kuerzel="KU", bezeichnung="Sachwissen und kultureller Kontext",
 kann="Das Kind kann zentrale Sachfakten einer Lektion (Bauwerke, Götter und Mythen, Personen, Ereignisse, Alltag, Gesellschaft) wiedergeben und zuordnen.",
 stufe=["erkennen", "anwenden"],
 quelle="Schulaufgaben-Befund (bayern_amtlich.md, lj1.md, bayern_vorgaben.md); Lehrplan-Kulturthemen lehrplan_abgleich.md Abschnitt 4",
 fakt=[
  "Der Befund stützt das Ziel: ISB-Jahrgangsstufentest Jgst 6, 2023-2025: Bereich III 'Kultureller Kontext' = 10 von 45 BE (22 %) in jedem Test; Aufgabentyp Sachwissen/Kultur 8 von 60 Aufgaben; Themen u. a. Bauwerke, Götter, Fremdwörter, Gladiatoren, Herkules, Frühzeit Roms.",
  "ISB-Kontaktbrief Latein 2025: im Test 2024 war 'Kultureller Kontext' der schwächste Bereich (Schnitt bayernweit Gesamtnote 3,4).",
  "Schulaufgabe L2 (nur Schulseiten, nicht amtlich): Aufgabenteil Jgst 6 = Sprache (höchstens 1/3 der BE), Textarbeit, kultureller Kontext (LTG Prien); Teil B mit 12 BE.",
  "Lehrplan: LP-93 (Kulturwortschatz), Texte LP-107 bis LP-109; 46 Kulturthemen in lehrplan_anforderungen.json (kultur): gedeckt 24, teilweise 13, fehlt 5, Lücke 2, später 1, nicht geprüft 1.",
  "Buch/Bestand: jede der 68 Lektionen hat Sachinformation (lesetexte.json, Feld sachinfo, 69 Einträge mit kernfakten); Zwischenabschnitte Grundwissen 15, Zusatztext 25. Aber kein Kann-Ziel misst Sachwissen (Ziel-Arten nur erkennen/uebersetzen/bilden). Übungen mit Fähigkeit kultur_sachwissen: 19, davon 17 ohne Ziel (grund kultur_oder_sachwissen); dazu 107 Aufgaben vom Typ sach_oder_textaufgabe (alle Band 1), die in der Zuordnung gar nicht vorkommen."],
 einschaetzung=[
  "Nach Gewicht (22 % der BE im Test) ist das die größte Lücke der Ziel-Ebene. Aber: Das Gewicht stammt aus dem L1-Test Jgst 6; für L2 und für Klasse 7 und 8 ist der Anteil nur über Schulseiten angedeutet.",
  "Inhalte müssen aus den Sachinfo-Kernfakten gebaut werden; die Kernfakten sind Auswertungen der Helfer, nicht der Buchwortlaut. Vor Aufgabenbau am Buch prüfen.",
  "Klassenstufen-Zeitversatz beachten: laut Abgleich steht manches Jgst-6-Thema erst in Band 2 (frühe Republik) und Jgst-7-Themen teils erst in Band 3."],
 ab="Klasse 6, ab Lektion 1; je Lektion ein Ziel (Sachinfo der Lektion). Start mit Band 1 (Jgst 6: Forum, Kolosseum, Circus, Pompeji, Götter und Gründungsmythos).",
 andocken=["lesetexte.json: lektionen[].sachinfo (68 Lektionen, kernfakten)", "Lehrplan-Kulturthemen: kultur-Liste (46), Status je Thema im Abgleich", "Übungen ohne Ziel mit Kulturbezug: 17", "Zwischenabschnitte Grundwissen (15) und Zusatztext (25)"],
 formate=[
  "Zuordnen: Bauwerk, Gottheit oder Person ↔ kurze Beschreibung aus den Kernfakten.",
  "Ankreuzen: zu einer Aussage über Alltag oder Geschichte der Lektion die richtige von drei Möglichkeiten; oder 'zwei richtige von fünf' wie im ISB-Test (Mehrfachkreuz-Regel vorab festlegen).",
  "Lücke: kurzer deutscher Sachtext aus den Kernfakten mit drei Lücken und Wortliste."],
 aufwand="groß", empfehlung="aufnehmen (gestaffelt, Band 1 zuerst)", prioritaet=3,
 begruendung="Größter belegter Prüfungsanteil ohne Ziel; Datenquelle vorhanden (68 Sachinfos). Aufwand groß, weil je Lektion Items entstehen und am Buch geprüft werden müssen; deshalb in Bändern ausbauen.",
 kennung=["ZZ-B<Band>-L<LL>-KU-1 (je Lektion, 68 Ziele; Beispiel ZZ-B1-L06-KU-1)"],
 kennung_hinweis="Muster wie Z-B1-L01-W (ein Ziel je Lektion). Zusatz, nicht aus dem Buch. Neue Ziel-Art nötig (Entscheidung Projektleiter).")

add(nr=11, kuerzel="TV", bezeichnung="Textverständnis und Textarbeit am Lesetext",
 kann="Das Kind kann zu einem bekannten Lehrbuchtext Inhaltsfragen beantworten, Ereignisse ordnen, Personen und Handlungen zuordnen und Aussagen mit Textstellen belegen.",
 stufe=["erkennen", "anwenden"],
 quelle="Schulaufgaben-Befund (bayern_amtlich.md, lj1.md, bayern_vorgaben.md); Lehrplanzeilen LP-107 bis LP-109, LP-121 bis LP-123",
 fakt=[
  "Der Befund stützt das Ziel: häufigster Aufgabentyp im ISB-Test Jgst 6 (2023-2025): Textverständnis 13 von 60 Aufgaben (22 %); 2025 Aufg. 1 bis 3 (7 BE) Ankreuzen/Reihenfolge eintragen; Bereich I 'Text' 20 von 45 BE; Test ohne Übersetzung, Text 99-103 Wörter.",
  "Schulaufgabe L2 (Schulseiten): Teil B beruht auf einem bekannten, im Unterricht übersetzten Text ohne deutsche Übersetzung; Aufgabenteil überwiegend Textarbeit und kultureller Kontext (LTG Prien); KMS-Ausschnitt 2017 nennt Mindestanteil für Textarbeit, Wortlaut abgeschnitten (bayern_amtlich.md 2a).",
  "Lehrplan: LP-107 bis LP-109 (Lehrbuchtexte; Jgst 6 auch 'zu Sachverhalten Stellung nehmen'), LP-121 bis LP-123 (Methodik, teilweise: Erschließungsfragen, Textstrukturen mit Kriterien).",
  "Bestand: alle 68 Lektionen haben Aufgaben zum Text (Vor-/Nach-dem-Lesen) und 136 Lesetexte (Hauptlesetext und Einstieg); Übungen mit Fähigkeit textverstaendnis: 21, davon 14 ohne Ziel; das Nachbesserungsprotokoll nennt 14 Textverständnis-Übungen als 'sonstiges' und hält fest, dass die Entscheidung über eine Ziel-Art 'Textverständnis' beim Projektleiter liegt. Methodenseite A-B2-S62 'Zwischen den Zeilen lesen' (L31-35).",
  "Der Bestand enthält zu den Lesetexten Zusammenfassungen (inhalt, personen, ort_zeit), aber keinen lateinischen Wortlaut (lesetexte.json, hinweise: Titel und Belegstellen sind die einzigen lateinischen Passagen)."],
 einschaetzung=[
  "Zusammen mit Sachwissen die Hauptmasse des Aufgabenteils; ohne Ziel bleibt dieser Teil der Schulaufgabe im Ziel-System unsichtbar.",
  "Belegen mit Textstellen braucht den lateinischen Wortlaut. Der liegt im Projektdokument 'EE1 Wortlaute zum Durchlesen' vor (nur als Name in der Projektliste gesehen, hier nicht lesbar), nicht im Bestand. Bis zur Klärung nur Format Ankreuzen/Zuordnen auf Basis der Zusammenfassungen.",
  "Belegstellen-Aufgaben nur als Auswahlformat (Textstelle wählen), nicht als freies Abschreiben."],
 ab="Klasse 6, ab Lektion 1 (Hauptlesetexte T-B1-L01-H ff.); gesteigert mit Textlänge in Klasse 7 und 8.",
 andocken=["lesetexte.json: 68 Hauptlesetexte T-B<Band>-L<LL>-H, 68 Einstiegsstücke T-B<Band>-L<LL>-E", "Zwischenabschnitt A-B2-S62 (Methode)", "14 Textverständnis-Übungen ohne Ziel (uebung_ziel_zuordnung.json)", "107 sach_oder_textaufgabe (Band 1), derzeit außerhalb der Zuordnung"],
 formate=[
  "Ankreuzen: zum Lesetext der Lektion eine Inhaltsaussage aus drei Möglichkeiten wählen (nach ISB-Muster, mehrere Kreuze = 0 Punkte).",
  "Zuordnen: Personen des Textes ↔ ihre Handlung, oder Ereignisse in die richtige Reihenfolge bringen (nach ISB 2025 Aufg. 2).",
  "Lücke: deutsche Inhaltsangabe mit Lücken (Personen, Orte, Handlung) aus dem Text ergänzen; Belegstelle als Auswahl aus markierten Textabschnitten."],
 aufwand="groß", empfehlung="aufnehmen (zuerst Pilot an wenigen Lektionen)", prioritaet=4,
 begruendung="Häufigster Prüfungstyp, bisher ohne Ziel-Art. Voraussetzung: Klärung Wortlaut-Quelle und Ziel-Art 'anwenden'/'Textverständnis'. Pilot mit 5 bis 8 Lektionen, dann ausweiten.",
 kennung=["ZZ-B<Band>-L<LL>-TV-1 (je Lektion mit Hauptlesetext, 68 Ziele; Beispiel ZZ-B1-L06-TV-1)"],
 kennung_hinweis="Zusatz, nicht aus dem Buch. Neue Ziel-Art nötig (Entscheidung Projektleiter).")

meta = {
 "stand": "13.12.2026",
 "status": "Vorschlag, keine maßgebliche Datei geändert. Skript: /home/claude/skripte/feinarbeit11/zusatzziele_bauen.py",
 "kennungen_lehrplan": "LP-<n> = 0-basierter Index in lehrplan_anforderungen.json -> anforderungen[n]; LPK-<n> = Index in kultur[n]. Die Datei selbst trägt keine Kennungen; die Zählung wurde für diese Auswertung festgelegt.",
 "kennungsmuster_bestand": "Z-B<Band>-L<LL>-<Schritt>-<n> (Kann-Ziel), Z-B<Band>-L<LL>-W (Wortschatz-Ziel). Zusatz-Muster dieses Vorschlags: ZZ-B<Band>-L<LL>-<Kürzel>-<n>; geprüft: kein vorhandener Eintrag in lernziele.json beginnt mit ZZ.",
 "ziel_art_neu": "Bestehende Arten: erkennen, uebersetzen, bilden. 'anwenden' ist neu (Vorschlag, noch nicht im Bestand).",
 "band_jgst": "Band 1 = Jgst 6, Band 3 = Jgst 8 (Verlag, abgerufen); Band 2 = Jgst 7 (Schluss aus der Reihenfolge).",
 "lesestatus_ehrlich": [
  "Nicht neu gelesen: Lehrplanseiten, ISB-Dokumente (Befunde stammen aus den vorhandenen Auswertungen; deren Lesestatus siehe dort, überwiegend Zusammenfassungen des Abrufwerkzeugs).",
  "Der ISB-Test ist ein L1-Test Jgst 6 und nicht die L2-Schulaufgabe der Kinder; Zahlen zum Anteil Text/Kultur gelten für den Test, nicht für Schulaufgaben der Klasse 7 und 8.",
  "Die Aufgabentyp-Zählung (60 Aufgaben) ist eine eigene Zuordnung des Auswertungshelfers (lj1.md), die Typzuordnung 2025 stammt vom Abrufwerkzeug.",
  "Buchlatein: nur über Bestandsdateien gesehen, Buch selbst nicht vorliegend. 'Regeln S.134' (Band 3) und der Betonungskasten S. 208 sind nicht im Wortlaut vorhanden.",
  "Die Treffer-Zählungen der Übungen sind Schlagwortsuchen in thema und taetigkeit (Skript); Fehltreffer und Auslassungen sind möglich. Die ID-Listen stehen in der JSON (uebungen_je_thema)."],
 "reihenfolge_empfehlung": [g["nr"] for g in sorted(G, key=lambda x: x["prioritaet"])]
}

# Uebungs-Listen je Thema aus dem Skriptlauf
try:
    uj = json.load(open('/tmp/uebungen_je_thema.json'))
except Exception:
    uj = {}
out = {"meta": meta, "ziele": G, "uebungen_je_thema": uj}
json.dump(out, open('/home/claude/ergebnisse/feinarbeit11/zusatzziele.json', 'w'), ensure_ascii=False, indent=1)

# Markdown
L = []
L.append("# Zusatzziele: Vorschläge für die Lernziel-Ebene (nicht aus dem Buch)\n")
L.append(f"Stand {meta['stand']}. Alle Einträge sind **Vorschläge**; maßgebliche Dateien (lernziele.json u. a.) wurden nicht geändert. Maschinenlesbar: zusatzziele.json. Skript: /home/claude/skripte/feinarbeit11/zusatzziele_bauen.py.\n")
L.append("## 0. Lesehilfe\n")
L.append("- **Fakt** = in Lehrplan-Abgleich, Buch-Bestand oder Schulaufgaben-Auswertung belegt, mit Kennung. **Einschätzung** = Urteil des Helfers.")
L.append("- **LP-n** = Zeile n (0-basiert) in `lehrplan_anforderungen.json` -> `anforderungen`; **LPK-n** = Zeile in `kultur`. Die Datei hat selbst keine Kennungen, die Zählung ist hier festgelegt.")
L.append("- **ZZ-...** = vorgeschlagene Kennung nach dem Muster `Z-B<Band>-L<LL>-<Schritt>-<n>`, mit ZZ als Zusatzmarke (nicht aus dem Buch).")
L.append("- Stufe: bestehende Arten erkennen / uebersetzen / bilden; **anwenden** ist als neue Art vorgeschlagen.")
L.append("- Band 1 = Jgst 6, Band 2 = Jgst 7 (Schluss aus Reihenfolge), Band 3 = Jgst 8.\n")
L.append("### Lesestatus\n")
for s in meta["lesestatus_ehrlich"]: L.append("- " + s)
L.append("")
L.append("## 1. Übersicht und Empfehlung\n")
L.append("| Nr | Ziel | Stufe | Aufwand | Empfehlung | Rang | Kennung (Vorschlag) |")
L.append("|---|---|---|---|---|---|---|")
for g in G:
    L.append(f"| {g['nr']} | {g['bezeichnung']} | {', '.join(g['stufe'])} | {g['aufwand']} | {g['empfehlung']} | {g['prioritaet']} | {'; '.join(g['kennung']) if g['kennung'] else '(keine)'} |")
L.append("")
L.append("Rang = Reihenfolge der Dringlichkeit (1 zuerst; 10 und 11 sind die nicht aufzunehmenden Ziele).\n")
L.append("**Hauptbefund (Fakt):** Fast alle Themen kommen im Buch schon als Übungen vor (Fremdwörter 26, Wortbildung 34, Sinnrichtung 16, Redewendung/Sentenz 23, Inschrift/Zahlzeichen 10, Wortart 6, dum 4), nur nicht als Ziel. Zwei Vorschläge sind bereits gedeckt (Nr. 3 durch 12 Kann-Ziele, Nr. 5 durch Z-B3-L68-G1S-1/-2). Wortschatz-Brücken: 646 von 1272 Lemmata haben ein Brückenwort.\n")
for i, g in enumerate(G):
    L.append(f"## {i+2}. Nr. {g['nr']}: {g['bezeichnung']}\n")
    L.append(f"**Das Kind kann:** {g['kann']}\n")
    L.append(f"- **Stufe:** {', '.join(g['stufe'])}")
    L.append(f"- **Herkunft des Vorschlags:** {g['quelle']}")
    L.append(f"- **Kennung (Vorschlag, Zusatz):** {'; '.join(g['kennung']) if g['kennung'] else '(keine, siehe Empfehlung)'}. {g['kennung_hinweis']}")
    L.append(f"- **Ab wann:** {g['ab']}")
    L.append("\n**Fakt (belegt):**")
    for s in g["fakt"]: L.append("- " + s)
    L.append("\n**Einschätzung:**")
    for s in g["einschaetzung"]: L.append("- " + s)
    L.append("\n**Andockstellen:**")
    for s in g["andocken"]: L.append("- " + s)
    L.append("\n**Aufgabenformate (automatisch auswertbar):**")
    for k, s in enumerate(g["formate"], 1): L.append(f"{k}. {s}")
    L.append(f"\n**Aufwand:** {g['aufwand']}. **Empfehlung:** {g['empfehlung']}. {g['begruendung']}\n")
L.append("## 13. Offene Punkte für den Projektleiter\n")
L.append("- Ziel-Art 'anwenden' und ein Ziel-Typ für Textverständnis/Sachwissen einführen? (nötig für Nr. 10 und 11; das Protokoll hatte die Entscheidung offen gelassen.)")
L.append("- Lateinischer Wortlaut der Lesetexte für Nr. 11: Projektdokument 'EE1 Wortlaute zum Durchlesen' als Quelle? (hier nicht lesbar.)")
L.append("- Brücken-Einstufungen (Nr. 1, 7) sind ungeprüftes Fachurteil des Zweitprüfers.")
L.append("- Nr. 4 und 5: Übungen U-B3-Z64-68-13 und U-B3-L54-08 bleiben ohne Ziel; Entscheidung, ob sie als Vorgriff/Niveau-Übung gekennzeichnet werden.")
L.append("- Amtlicher Wortlaut der Schulaufgaben-Richtlinien Jgst 6-8 (Textarbeit-Anteil) ist nicht gesehen; Anteile für Klasse 7 und 8 sind Annahme.")
open('/home/claude/ergebnisse/feinarbeit11/zusatzziele.md', 'w').write("\n".join(L) + "\n")
print("ok", len(G))
