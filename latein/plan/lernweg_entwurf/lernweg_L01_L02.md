# Lernweg-Entwurf L1 + L2 mit Transferaufgabe in L3 (Probelauf am echten Anfang)

Stand 13.12.2026, Rolle didaktiker. VORSCHLAG, ungeprüft. Nichts committet, nichts in `bestand/` geändert, der alte Entwurf (`lernweg_zwei_lektionen.md`) ist unverändert. Rechenskripte in `/home/claude/skripte/lernweg/` (neu: `uebersicht_L1_3.py`, `woerter_L1_3.py`, `sitzungsplan.py`, `plan_tabelle.py`, `satzbedarf.py`, `satz_hand.py`, `modellanfragen.py`, `gesamt.py`; Ausgaben in `out/`). Alle laufen mit `python3 -I` und lesen nur `lernziele.json`, `woerter.json`, `uebung_ziel_zuordnung.json`, `uebungen.json` (Kopfdaten), `wichtigkeit_woerter_v2.json`, `analyse_verwechslung.json` (nur Zählungen); keine Rohabschriften aus band1 bis band3.

**Kennzeichnung:** **[Fakt]** steht in Bestand oder Eingangsdateien (Quelle genannt). **[Ableitung]** von mir aus Fakten geschlossen oder gerechnet. **[Annahme]** Rechenannahme, die ich offenlege. **[Einschätzung]** mein Urteil, im Probelauf zu erproben. **[Setzung]** eine Zahl oder Regel aus dem Entwurf `gekonnt_und_wiederholung.md`, ungeprüft. Lateinische Formen stammen zeichengenau aus dem Bestand (`woerter.json`, `lernziele.json`); eigenes Latein gibt es hier nicht, Platzhalter sind als „eigen, ungeprüft“ markiert.

**Übernommen aus dem alten Entwurf [Fakt]:** Ablauf je Grammatikschritt in den Stationen 0 bis 8 (konzept.md), höchstens zwei neue Dinge je Runde, Aufgabenformen A01 bis A19 (katalog.md), „Tipp vor Lösung“, Wortschatz in Päckchen (nach Verwendung im Satz geordnet, Entscheidung 5). Das Verfahren „erst Variantenliste, dann Modell“ ist verworfen und kommt hier nicht vor. **Neu entschieden (Projektleiter) [Fakt]:** Start bei L1, Ausschnitt L1 + L2, Transferaufgabe in L3; „muss freies Übersetzen enthalten“ entfällt, freie Übersetzung nur wo in L1 bis L3 wirklich nötig.

---

## 1. Ausschnitt und Kernzahlen

| Größe | Wert | Art |
|---|---|---|
| Lektionen | L1, L2 vollständig; L3 nur als Transferaufgabe mit 8 L3-Wörtern, kein L3-Grammatikschritt | Fakt (Entscheidung) |
| Grammatikschritte | 10 (L1: G1F, G2F, G3Fa, G3S, G3Fb, G4F; L2: G1F, G2F, G+S, G3F); davon 8 Formenlehre, 2 Satzlehre | Fakt (lernziele.json) |
| Kann-Ziele im Bestand | 23 (L1 15, L2 8): 10 erkennen, 7 bilden, 6 übersetzen, dazu 1 Wortschatz-Ziel je Lektion zusätzlich (`Z-B1-L01-W`, `Z-B1-L02-W`) | Fakt, Art je Ziel gezählt (die Rechnung 9/7/6 ist Ableitung) |
| Vorschritt-Ziele (Einstieg bei null) | 6, neu, in Abschnitt 2 | Ableitung / eigen |
| Wörter | L1 27 Einträge, L2 25 (darunter 2 Wendungen) = 52, dazu 8 Transferwörter aus L3 = **60 Einträge** (49 Lemmata in L1/L2; „est“ und „sunt“ sind zwei Einträge, ein Lemma) | Fakt (woerter.json) + Ableitung |
| Kern-Wörter (Stufe 1) in L1/L2 | 22 von 49 Lemmata (L1 15, L2 7); Rand (Stufe 3): 4 | Fakt (wichtigkeit_woerter_v2.json, `stufe_v2`) |
| Gegenstände mit Wiederholungs-Leiter | 60 Wörter + 29 Ziele (23 + 6) + 2 Satz-Gegenstände = **91** | Ableitung |
| Runden (Grammatik) | 13 (Formenlehre 8, Satzlehre 5 mit Sätzen; Rechnung ceil(Ziele/2) je Schritt) | Ableitung |
| **Sitzungen** | **17**: 2 Einstieg, 13 Runden, 1 Transfer-Wörter, 1 Transferaufgabe (plus 2 Mischrunden im Wiederholungsblock) | Ableitung |
| Zeit bis zum Transfer | bei 5 Lerntagen je Woche und 1 Sitzung je Lerntag Kalendertag 23; bei jedem Tag 17; bei 2 Sitzungen je Lerntag Tag 11 (Abschnitt 4) | Ableitung, Annahme |
| Eigene lateinische Sätze nötig | etwa **190 bis 290** (Abschnitt 5) | Einschätzung |
| Automatisch aus Wortschatz + erzeugten Formen | etwa 1.030 Grundaufgaben möglich, etwa 620 gebraucht | Ableitung |
| Modell-Anfragen L1 bis L3 | 0 in L1/L2; Empfehlung 2 freie Sätze im Transfer: etwa 5 je Kind, 9 bis 10 insgesamt (Abschnitt 6) | Ableitung |

Alle Zeiten sind Inhaltsumfang je Sitzung, keine Tagesvorgabe: das Kind lernt so viel es will [Fakt, Memory]. Der Plan teilt in **Sitzungen** (Wiederholungsblock zuerst, dann höchstens eine Runde Neues), nicht in Minuten.

---

## 2. Einstieg bei null: Vorschritte vor L1

**Zweck [Ableitung]:** L1 setzt beim Kind Deutsch-Grundwissen voraus, das der Bestand nur als Verweis kennt (`voraussetzungen` von `G-B1-L01-G1F`: „L1 Üb (Verweis)“; `G-B1-L01-G2F`: „L1 Ü6 (Artikel), L1 Ü2a (Genus) – Verweise“ [Fakt]). Das Kind hat kein Latein (Klasse-6-Start) und lernt ohne Lehrer; deshalb stehen vor R1 zwei Vorschritt-Sitzungen. **Adaptiv [Einschätzung]:** Jede Sitzung beginnt mit einem Eingangscheck von 6 bis 8 Aufgaben (A01, A06, A08); ein Vorschritt wird nur gelehrt, wenn sein Teil nicht bestanden ist (konzept.md, Station 3 „Kurztest überspringt“, [Fakt]). Aussprache (V-1) und Längenzeichen (V-2) werden immer gemacht, weil sie ohne Lateinvorwissen nicht prüfbar sind.

Nur Liste, kein Text. Jeder Vorschritt wird ein Ziel mit Wiederholungs-Leiter (V-1 bis V-6, in der Simulation 6 Gegenstände).

| Nr. | Vorschritt | Was das Kind danach kann | Aufgabenform (Prüfung) | Sitzung | Satz nötig? |
|---|---|---|---|---|---|
| V-1 | Aussprache: Buchstaben, Silben, Doppellaute (Vorlesen mit Hörbeispiel) | lateinische Wörter richtig lautieren und Silben trennen | A19-Variante „Hörbeispiel, nachsprechen, selbst einschätzen“ (ohne Messung), A03 Laut ↔ Schreibung, A01 „Wie viele Silben?“ | V1 | Leseproben: 3 bis 5 kurze Wörter/Wortgruppen aus dem Wortschatz, kein eigener Satz nötig |
| V-2 | Längenzeichen (Makron) lesen, Betonung nach Silbenzahl und Länge | ein Wort mit Längenzeichen lesen und die betonte Silbe antippen; verstehen, dass das Zeichen im Buch steht und die Aussprache zeigt (Schreiben des Zeichens wird nicht geprüft, katalog.md Abschn. 2) | A08 betonte Silbe antippen, A01 lang/kurz | V1 | nein (Wortschatzwörter) |
| V-3 | Kein Artikel im Lateinischen | begründen können, warum „servus“ als „der/ein Diener“ übersetzt werden darf und wo der Artikel herkommt | A01 Auswahl „Welche Übersetzung ist möglich?“ (mehrere richtig, A02), A11 | V1 | 3 deutsche Beispiele mit lateinischem Wort aus dem Wortschatz |
| V-4 | Wortarten auf Deutsch (Nomen, Verb, Pronomen, Adverb, Konjunktion) | Wörter in einem deutschen Satz den Wortarten zuordnen | A03 Zuordnen, A08 Wörter markieren | V2 | deutsche Sätze, kein Latein |
| V-5 | Satzglieder auf Deutsch: Subjekt und Prädikat (Fragen „Wer tut etwas?“, „Was geschieht?“), Anrede und Beifügung als Vorbereitung auf Vokativ und Apposition | im deutschen Satz Subjekt und Prädikat markieren; Anrede erkennen | A08 markieren, A01 Fragenprobe | V2 | deutsche Sätze |
| V-6 | Grundbegriffe: Genus (m/f/n), Numerus (Singular/Plural), Person (1. bis 3.), Infinitiv gegen gebeugte Form, „Fall“ (Nominativ als Wer-Fall) | die Begriffe an deutschen Wörtern und Wortformen bestimmen | A06 Form bestimmen auf Deutsch, A03, A05 Lückentext | V2 | deutsche Sätze |

**Hinweis Ablauf [Einschätzung]:** Das Lesen eines Vokabeleintrags (Grundform, „m/f/n“, Hinweis in Klammern) gehört in die erste Wortschatzkarte (Päckchen P1), nicht in einen eigenen Vorschritt. Die Wortart-Begriffe werden in R1 und R3 über Station 0 erneut abgefragt (Engpassregel, konzept.md).

---

## 3. Lernweg je Lektion

### 3.1 Ablauf je Runde (übernommen, mit Anpassung für Anfänger)

Stationen laut konzept.md [Fakt]: 0 Voraussetzung prüfen (2 bis 4 Kurzfragen, Material, das das Kind kennt), 1 Begegnen, 2 Regel in einem Satz, 3 Ausgearbeitetes Beispiel, 4 Erkennen, 5 Unterscheiden, 6 Bilden, 7 Im Satz übersetzen, 8 später gemischt wiederholen. Sitzungsaufbau [Annahme aus gekonnt_und_wiederholung.md, Setzung]: **Wiederholungsblock zuerst** (fällige Gegenstände, Reparatur zuerst), danach höchstens **eine Runde** (höchstens zwei neue Ziele) plus höchstens ein Wortschatz-Päckchen (bis 8 Wörter, Annahme ohne Beleg, Entscheidung 5 für die Ordnung nach Satzverwendung).

Anpassung für den Anfang [Einschätzung]: In R1 bis R5 gibt es kaum lateinische Sätze, weil die Wörter noch fehlen und Objekte fehlen (Akkusativ ist L3). Die Stationen 4 bis 6 laufen deshalb in Formenrunden **an Wortformen** (Basisteil/Endung trennen, bilden, bestimmen), Sätze erscheinen in Station 1 und 7 kurz, in Satzrunden voll. Die Sätze der Stoffgrenze von L1/L2 sind **ohne Akkusativobjekt**: nur Subjekt + Prädikat (3. Person, est/sunt), Anrede (Vokativ), Befehl (Imperativ), Apposition, Adverbien und Partikeln.

### 3.2 Zuordnung der Kann-Ziele zu Prüfart [Ableitung aus Ziel-Text in lernziele.json]

„Form“ = Aufgabe entsteht allein aus Wortschatz + erzeugten Formen (Abschnitt 5). „Satz“ = braucht eigene lateinische Sätze. Alle Ziele werden ohne Modell geprüft (A09/A10/A11/A17 bei „übersetzen“).

| Ziel | Art | Text (Bestand) | Prüfart |
|---|---|---|---|
| Z-B1-L01-G1F-1 | erkennen | Stamm und Endung eines Verbs unterscheiden | Form |
| Z-B1-L01-G1F-2 | bilden | Infinitiv aus Stamm + -re bilden | Form |
| Z-B1-L01-G1F-3 | erkennen | a- und e-Konjugation am Stammauslaut erkennen | Form |
| Z-B1-L01-G2F-1 | erkennen | Basisteil und Endung eines Substantivs trennen | Form |
| Z-B1-L01-G2F-2 | erkennen | Nom. Sg. der a-/o-Deklination und Genus an der Endung erkennen | Form |
| Z-B1-L01-G2F-3 | übersetzen | Nom. Sg. mit passendem Artikel übersetzen | Form (A11, A01) |
| Z-B1-L01-G3Fa-1 | bilden | 3. P. Sg. und Pl. aus Stamm + -t/-nt bilden | Form |
| Z-B1-L01-G3Fa-2 | übersetzen | 3.-Person-Formen mit passendem Personalpronomen übersetzen | Form (braucht deutsche Formen, Lücke 8) |
| Z-B1-L01-G3S-1 | erkennen | Subjekt und Prädikat bestimmen | **Satz** |
| Z-B1-L01-G3S-2 | erkennen | Kongruenz in Numerus prüfen | **Satz** |
| Z-B1-L01-G3S-3 | übersetzen | Satz nur aus Prädikat mit ergänztem Personalpronomen übersetzen | **Satz** (A09) |
| Z-B1-L01-G3Fb-1 | bilden | est/sunt | **Satz** (A05 Lücke; nur 2 Formen, ohne Satzrahmen keine Aufgabenvielfalt) |
| Z-B1-L01-G3Fb-2 | übersetzen | est/sunt | **Satz** |
| Z-B1-L01-G4F-1 | bilden | Nom. Pl. der a-/o-Deklination | Form |
| Z-B1-L01-G4F-2 | erkennen | Nom. Pl. an -ae/-ī/-a | Form (Genus entscheidet -a Sg./Pl.) |
| Z-B1-L02-G1F-1 | erkennen | Vokativ als Anredekasus | **Satz** (Anrede im Satz) |
| Z-B1-L02-G1F-2 | bilden | Vok. Sg. auf -e bzw. -ī (bei -ius) | Form (Lücke 3: kein Wort auf -ius in L1/L2) |
| Z-B1-L02-G2F-1 | bilden | Imp. Sg. und Pl. der a-/e-Konjugation | Form |
| Z-B1-L02-G2F-2 | übersetzen | Imperativ als Befehl | Form (deutsche Imperative, Lücke 8) |
| Z-B1-L02-G+S-1 | erkennen | Apposition und Bezugswort | **Satz** |
| Z-B1-L02-G+S-2 | übersetzen | Apposition vor das Bezugswort stellen | **Satz** (A09) |
| Z-B1-L02-G3F-1 | bilden | 3. P. Sg./Pl., Infinitiv, Imperativ der i-Konjugation | Form |
| Z-B1-L02-G3F-2 | erkennen | Bindevokal -u- in der 3. P. Pl. | Form |

Ergebnis [Ableitung]: **15 Form-Ziele, 8 Satz-Ziele**. Die 6 Übersetzungs-Ziele in L1/L2 (G2F-3, G3Fa-2, G3S-3, G3Fb-2, L2-G2F-2, L2-G+S-2) sind alle durch geschlossene Aufgaben prüfbar: die Antwort ist ein Satz mit höchstens 3 Wörtern oder eine Wortgruppe, die A09 (Bausteine mit Störbausteinen), A11 (geschlossene Lösungsmenge) oder A17 abdecken. **Freie Übersetzung (A12) ist in L1 und L2 nirgends nötig** [Einschätzung mit Begründung]; sie bringt dort nur Modellrisiko (Luna lehnte im Test 8 von 120 richtigen Antworten ab [Fakt, modelltest_ergebnis.md über gekonnt-Entwurf]).

### 3.3 Lektion 1 (9 Sitzungen)

Nach den Vorschritten. Spalte „Päckchen“ nennt die Wörter aus `woerter.json` (Buchform).

| Sitzung | Schritt, Runde | Neue Ziele | Päckchen (neue Wörter) | Stationen mit Besonderheit | Satz |
|---|---|---|---|---|---|
| R1 | `G-B1-L01-G1F` Runde 1 | Z-1 erkennen, Z-2 bilden | **P1 (8):** properāre, labōrāre, clāmāre, sedēre, gaudēre, dēbēre, nōn, et | 0: V-4/V-6 (Wortart Verb, Infinitiv); 3: Tabellen-Puzzle Stamm + -re; 4: A08 Wortform trennen; 6: A07 Infinitiv tippen | Form |
| R2 | G1F Runde 2 | Z-3 erkennen (a-/e-Konj.) | 0 | 5: A03 Stammauslaut -ā-/-ē- gegenüberstellen; 8: Abfrage P1 | Form |
| R3 | `G-B1-L01-G2F` Runde 1 | Z-1 erkennen, Z-2 erkennen | **P2 (8):** servus, serva, domina, dominus, amīcus, amīca, familia, negōtium | 0: V-6 (Genus); 3: Puzzle Basisteil + Endung; 4: A06 Genus an der Endung (-us/-a/-um) | Form |
| R4 | G2F Runde 2 | Z-3 übersetzen (Artikel) | 0 | 6/7: A11 „der/die/das + Wort“, A01; Station 1: V-3 (kein Artikel) wiederholen | Form |
| R5 | `G-B1-L01-G3Fa` | Z-1 bilden (-t/-nt), Z-2 übersetzen (mit Pronomen) | **P3 (8):** ōtium, ubī?, hīc, ibi, nam, etiam, nunc, sed | 0: G1F-3; 6: A07 3. Sg./Pl. tippen; 7: A11 „er/sie/es ruft“, „sie rufen“ | Form |
| R6 | `G-B1-L01-G3S` Runde 1 | Z-1 erkennen (Subjekt/Prädikat), Z-2 erkennen (Kongruenz) | 0 | 1: Beispielsätze mit hervorgehobenem Prädikat (-t/-nt zeigt ein oder mehrere Subjekte, Bestand: einfuehrungen E-B1-L01-G3); 4: A08; 5: Minimalpaare Sg./Pl. | **Satz** |
| R7 | G3S Runde 2 | Z-3 übersetzen (nur Prädikat + Pronomen) + Satz-Gegenstand „Übersetzen im Satz G3S“ | 0 | 6: A09 deutsche Bausteine mit Störbaustein falscher Numerus; 7: A17 Übersetzung korrigieren | **Satz** |
| R8 | `G-B1-L01-G3Fb` | Z-1 bilden, Z-2 übersetzen (est/sunt) | **P4 (3):** est, sunt, cūr? | 6: A05 Lücke est/sunt im Satz; 7: A09 | **Satz** |
| R9 | `G-B1-L01-G4F` | Z-1 bilden, Z-2 erkennen (Nom. Pl. -ae/-ī/-a) | 0 | 4: A06 Numerus an der Endung; 5: A03 -a Sg. (aqua?) gegen -a Pl. (neutrum): Genus entscheidet; 6: A07 | Form |

Zum Wortschatz-Päckchen: Abfrage der vorherigen Päckchen in der Folgesitzung (Wiederholungsblock), Abstände Leiter 1/3/7/14/28/56/112 Tage [Setzung]. Buchbedeutungen aus `woerter.json` (A19, A11, A01) [Fakt]; Zusatzwiedergaben erst nach dem Probelauf (Knopf „war doch richtig“).

**Verwechslungsrisiken in L1 [Fakt, analyse_verwechslung.json E]:** 4 neue verwechselbare Wortpaare (keines hoch), 1 mehrdeutige Endung; L2: 0 Paare, 4 mehrdeutige Endungen. Das ist niedrig; Station 5 ist in L1/L2 meist ein Formenpaar (Sg./Pl., Nom./Vok., 3. Person/Imperativ).

### 3.4 Lektion 2 (4 Sitzungen)

| Sitzung | Schritt | Neue Ziele | Päckchen | Stationen mit Besonderheit | Satz |
|---|---|---|---|---|---|
| R10 | `G-B1-L02-G1F` (Vokativ) | Z-1 erkennen (Anrede), Z-2 bilden (-e / -ī) | **Q1 (8):** lectus, cibus, vīnum, aqua, salvē!, salvēte!, vocāre, quid? | 4: A08 Anrede im Satz markieren; 5: Nom. gegen Vok. bei -us (nur 5 Wörter auf -us in L1/L2: servus, dominus, amīcus, lectus, cibus); 6: A07 | Satz (Z-1), Form (Z-2) |
| R11 | `G-B1-L02-G2F` (Imperativ) | Z-1 bilden, Z-2 übersetzen (Befehl) | **Q2 (8):** imperāre, pārēre, cessāre, salūtāre, cēnāre, rīdēre, tum, iam | 5: 3. Sg. gegen Imp. Sg. (Stamm +/- -t); 6: A07; 7: A11 „Befehl“ | Form |
| R12 | `G-B1-L02-G+S` (Apposition) | Z-1 erkennen, Z-2 übersetzen + Satz-Gegenstand „Übersetzen im Satz G+S“ | **Q4 (1):** Wendung „nōn dēbēre“ (frühestens, wenn dēbēre mindestens einen Beleg hat) | 0: V-5 (Beifügung), Vok. gegen Nom.; 3: ausgearbeitet 3 Sätze; 6: A09 Apposition voranstellen | **Satz** |
| R13 | `G-B1-L02-G3F` (i-Konj.) | Z-1 bilden, Z-2 erkennen (Bindevokal -u-) | **Q3 (8):** venīre, audīre, dormīre, aperīre, dēspērāre, intrāre, subitō, num? | 5: -ēre gegen -īre (sedēre/dormīre); 6: A07 | Form |

[Ableitung] 4 Päckchen in L1 + 4 in L2 = 8 Päckchen, 52 Einträge. Die Mischrunden (Station 8, je 6 Aufgaben) liegen am Tag 18 (nach R9 und R12) und Tag 22 (nach R13) im Wiederholungsblock, jeweils frühestens 3 Tage nach den Zielen [Setzung].

### 3.5 Transferaufgabe in L3 (2 Sitzungen)

**Ziel [Ableitung]:** Das Kind wendet die Ziele aus L1/L2 auf **ungesehene Wörter in neuem Satzzusammenhang** an, ohne Station 0 bis 3 und ohne Hilfe vor dem ersten Versuch (Hilfe erst nach dem ersten Versuch, Tipp vor Lösung [Fakt]). Kennung (Platzhalter): `TA-B1-L01L02-T01`.

**Transferwörter (aus L3, ohne Akkusativ und ohne L3-Grammatik verwendbar) [Ableitung aus woerter.json]:** puella f, fābula f, verbum n, tacēre, respondēre, laudāre, nārrāre, bene. Auswahl: a-Dekl. f, neutrum (Nom. Sg. = Akk., Nom. Pl. -a: prüft Genus-Regel), vier Verben der a- und e-Konjugation (Infinitiv, 3. Person, Imperativ), ein Adverb. Ausgeschlossen: alles mit Akkusativ-Objekt (docēre, rogāre, monēre, spectāre, cūrāre, amāre), ego/tū (1./2. Person ist L3-Stoff), kons. Konjugation. laudāre und nārrāre kommen nur absolut oder als Infinitiv/Imperativ vor.

| Teil | Inhalt | Form | Prüfung |
|---|---|---|---|
| T0 (eigene Sitzung) | Päckchen mit den 8 Wörtern; Wiederholungsblock wie sonst | A19, A11, A01 | ohne Modell |
| T1 | Erkennen: 4 neue Sätze, „Markiere Subjekt und Prädikat“ (darunter einer mit Neutrum Plural, einer mit Vokativ) | A08 | ohne |
| T2 | Entscheiden: 2 Sätze aus deutschen Bausteinen setzen, Störbaustein falscher Numerus | A09 | ohne |
| T3 | Formen: 6 Aufgaben aus erzeugten Formen (Infinitiv, 3. Pers., Imperativ, Nom. Pl., Vokativ der 8 Wörter) | A07, A06 | ohne |
| T4 | **Freie Übersetzung: 2 Sätze** (siehe Entscheidung 1) | A12 | Modell, nur richtig/falsch + Fehlerart aus fester Liste |
| T5 | Rückblick: Welche Aufgabe war am schwersten, Selbsteinschätzung | A01 | ohne |

**Warum hier und nur hier freie Übersetzung [Einschätzung]:** Der Transfer soll zeigen, ob das Kind ohne Antwortvorgaben überträgt. Bei A09/A11 sieht es die deutschen Bausteine und kann Rückschlüsse ziehen. Zwei freie Sätze reichen für ein Signal; mehr erhöht Modellrisiko und Wartezeit ohne Gewinn. Wenn der Projektleiter kein Modell im Probelauf will, entfällt T4 und der Transfer läuft rein geschlossen (Entscheidung 1).

**Bestehen [Annahme, Setzung]:** T1 mindestens 3 von 4, T3 mindestens 5 von 6, T4 beide Sätze ohne Fehler im geübten Punkt. Bei Nichtbestehen keine Sperre, sondern Fehlerdiagnose und Rückverweis auf die Quell-Schritte (konzept.md). **Fehlerliste für das Modell (fest):** Rollen vertauscht, Numerus falsch, Person falsch, Vokabel falsch, Wort ausgelassen, sonstiger Fehler. Hinweistexte kommen aus dem Katalog, nicht vom Modell [Fakt].

**Die Transfersätze sind noch nicht geschrieben** (Abschnitt 5, Zeile Transfer). Strukturplatzhalter [eigen, ungeprüft]: „[Subjekt Nom.] [Adverb] [Prädikat 3. Sg./Pl.]“ und „[Imperativ]!“.

---

## 4. Wiederholung, „gekonnt“ und Tag-für-Tag-Plan

### 4.1 Regeln aus `gekonnt_und_wiederholung.md` (übernommen, alle Zahlen [Setzung])

| Baustein | Regel | Anpassung für L1/L2 |
|---|---|---|
| Leiter | 1, 3, 7, 14, 28, 56, 112 Tage; richtig: eine Stufe hoch; falsch: zwei Stufen runter (mindestens s0); mit Hilfe: Stufe bleibt, morgen wieder | Rand-Wörter (Stufe 3) enden bei 56 Tagen: in L1/L2 4 Lemmata |
| Beleg | richtiger Erstversuch ohne Hilfe; je Gegenstand und Tag höchstens 3 Belege, Fehler zählen immer; Tageswechsel 4 Uhr | unverändert |
| Wort „gekonnt“ | 3 Belege im Abstand 1 / 3 / 7 Tage (frühestens Tag 11 nach dem Erstlernen), mindestens 2 getippt (A11), höchstens 1 Auswahl; Kern-Wörter mindestens 1 Beleg im Satz; A19 liefert nie einen Beleg | Satzbeleg für die 22 Kern-Wörter aus kurzen Sätzen der Stoffgrenze (Abschnitt 5, Zeile „Kern-Wörter im Satz“) |
| Ziel „gekonnt“ | 6 Belege an mindestens 3 Tagen, Spanne mindestens 6 Tage, mindestens 3 Items, die das Kind vorher nie sah; in den letzten 8 Versuchen höchstens 1 Fehler und die letzten 2 richtig; bilden: 4 von 6 getippt (A07); erkennen: 2 von 6 im ganzen Satz | Für Form-Ziele „im ganzen Satz“ nur dort, wo die Form im Satz mehrdeutig ist (Vokativ, Nom. Pl. -a); sonst Wortform mit Genus/Lemma als Kontext |
| Satz-Gegenstand „gekonnt“ | im Entwurf: mindestens 4 verschiedene Sätze, **davon 2 frei (Modell)** | **Für L1/L2 geändert (Entscheidung 1):** 4 verschiedene Sätze aus A09/A10/A17 über mindestens 3 Tage; freie Sätze zählen nur, wenn vorhanden. Sonst kann „gekonnt“ ohne Modell nie erreicht werden |
| Schritt „gekonnt“ | abgeleitet: Stationen 1 bis 7 bestanden, alle Ziele gekonnt, bei Satzlehre der Satz-Gegenstand, dazu Mischrunde mit 5 von 6 richtig, mindestens 3 Tage danach | 2 Mischrunden im Plan (Tag 18, Tag 22) |
| Anzeige zweistufig | **„sitzt heute“**: in dieser Sitzung einmal richtig (nur Sitzungsebene); **„gekonnt“**: Regel oben, bleibt nach späterem Fehler bestehen, dann „gekonnt, wackelt“; Cockpit zusätzlich „gekonnt und sicher“ (nicht wackelnd, nichts überfällig) | Kind sieht beide Stufen getrennt, Eltern zusätzlich die dritte Zahl |
| Reihenfolge | **Wiederholungsblock zuerst** (Reparatur 8 je Tag, dann fällig nach Dringlichkeit, dann Neues). Wörter in Päckchen zu 8 bis 10, Formen und Ziele gemischt ab Tag 2, Sätze zuletzt | unverändert |
| Menge | Zielwert 20 bis 25 Aufgaben, Deckel 40 Aufgaben oder 12 Minuten; Neu-Drossel bei mehr als 35 offenen (nur 1 Runde Neues), bei mehr als 75 Aufholtag | als Obergrenzen, nicht als Pflicht |
| Pausen | G 0 bis 2 normal; 3 bis 6 ohne Strafe; 7 bis 14 Wiedereinstieg; über 14 Kurzcheck; Mini-Tag mit 8 Aufgaben | unverändert |
| **Bündelung** | eine Aufgabe hat einen Hauptgegenstand und höchstens 3 Mitläufer (Mitläufer rücken eine Stufe vor, bekommen keinen Beleg) | **Bauvorgabe an die Aufgabenautoren**, Details unten |

**Bündelung als Bauvorgabe (für Autor, Skript und Prüfer) [Setzung, Ableitung]:**
1. Jede Satzaufgabe nennt in ihren Metadaten Hauptgegenstand und bis zu 3 Mitläufer (Wort, Ziel, Satz-Gegenstand). Ein Satz wie Subjekt + Adverb + Prädikat bucht damit zwei bis vier Gegenstände.
2. Form-Aufgaben aus der Formen-Erzeugung buchen als Hauptgegenstand das Ziel, als Mitläufer das Lemma (ein Wort wird bei jeder Formaufgabe mitgeprüft).
3. Jedes der 22 Kern-Wörter muss in mindestens einem Satz mit Beleg-Aufgabe vorkommen; der Abdeckungsplan wird per Skript geprüft (Wort ↔ Satz-ID).
4. Ohne Bündelung steigt die Last auf das Doppelte (Tabelle 4.3, Spalte „fällig gesamt“ gegen „Aufgaben bei Bündelung 2“). In L1/L2 ist die Bündelung schwächer als später, weil es nur kurze Sätze und wenige Wörter pro Satz gibt [Einschätzung]; die Tabelle rechnet trotzdem mit Faktor 2.

### 4.2 Annahmen der Rechnung (Skript `sitzungsplan.py`, Monte-Carlo, 2.000 Läufe, Zufallskern 7) [Annahme]

- 1 Sitzung je Lerntag; Lerntage Montag bis Freitag, Wochenende frei (Variante in 4.4). Reihenfolge der Sitzungen wie in Abschnitt 3.
- Neue Gegenstände am Sitzungstag (kein Beleg am Erstlerntag). Erste Fälligkeit 1 Tag später; Leiter 1/3/7/14/28/56/112; was an einem freien Tag fällig wird, kommt am nächsten Lerntag dran.
- Jede fällige Wiederholung wird am Lerntag bearbeitet; Fehlerquote 15 % [Annahme aus gekonnt-Entwurf]; richtig: eine Stufe hoch, falsch: zwei runter.
- „gekonnt“ in der Tabelle = mindestens 3 richtige Wiederholungen (Vereinfachung: die Zusatzbedingungen aus 4.1 gelten als erfüllt).
- Gegenstände: 60 Wörter, 29 Ziele (23 + 6 Vorschritt-Ziele), 2 Satz-Gegenstände = 91. Die Mischrunden (+6 Aufgaben) stehen nicht in den Zahlen, sondern als Zusatz in der Spalte „Neue Sitzung“. Streuung der Termine entfällt (bei Abständen bis 7 Tage wirkungslos).
- „Aufgaben bei Bündelung 2“ = fällige Gegenstände ÷ 2 [Setzung aus gekonnt-Entwurf]. Sekunden je Aufgabe sind nicht angenommen (es gibt keine festen Tagesminuten).

### 4.3 Tag-für-Tag-Plan, erste 3 Wochen (Tag 1 bis 21) plus Tage 22 bis 28

Spalten: neue Gegenstände je Art (nur Neues der Sitzung), fällige Wiederholungen (Mittel der 2.000 Läufe; 90 %-Wert = Tag, an dem 1 von 10 Läufen darüber liegt), Aufgaben bei Bündelung 2, Zahl der als „gekonnt“ erreichten Gegenstände (von 91). „Satz“ = Satz-Gegenstände (Übersetzen im Satz).

| Tag | Wo | Neue Sitzung | neu: Wörter | neu: Ziele | neu: Satz-Geg. | fällig: Wörter | fällig: Ziele + Satz | fällig gesamt (Mittel / 90 %) | Aufgaben bei Bündelung 2 | gekonnt (Gegenstände) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Mo | V1 | 0 | 3 | 0 | 0.0 | 0.0 | 0.0 / 0 | 0.0 | 0 |
| 2 | Di | V2 | 0 | 3 | 0 | 0.0 | 3.0 | 3.0 / 3 | 1.5 | 0 |
| 3 | Mi | R1 | 8 | 2 | 0 | 0.0 | 3.5 | 3.5 / 4 | 1.7 | 0 |
| 4 | Do | R2 | 0 | 1 | 0 | 8.0 | 2.5 | 10.5 / 11 | 5.3 | 0 |
| 5 | Fr | R3 | 8 | 2 | 0 | 1.2 | 3.9 | 5.1 / 7 | 2.6 | 0 |
| 6 | Sa | frei | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | So | frei | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | Mo | R4 | 0 | 1 | 0 | 16.0 | 8.8 | 24.8 / 26 | 12.4 | 0 |
| 9 | Di | R5 | 8 | 2 | 0 | 2.4 | 2.3 | 4.7 / 7 | 2.4 | 0 |
| 10 | Mi | R6 | 0 | 2 | 0 | 8.4 | 2.4 | 10.7 / 12 | 5.4 | 0 |
| 11 | Do | R7 | 0 | 1 | 1 | 8.2 | 4.5 | 12.7 / 15 | 6.3 | 0 |
| 12 | Fr | R8 | 3 | 2 | 0 | 3.2 | 6.9 | 10.1 / 13 | 5.1 | 4 |
| 13 | Sa | frei | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| 14 | So | frei | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| 15 | Mo | R9 | 0 | 2 | 0 | 19.3 | 14.7 | 34.0 / 36 | 17.0 | 16 |
| 16 | Di | R10 | 8 | 2 | 0 | 2.9 | 4.2 | 7.1 / 10 | 3.6 | 17 |
| 17 | Mi | R11 | 8 | 2 | 0 | 8.4 | 2.6 | 11.1 / 12 | 5.5 | 18 |
| 18 | Do | R12 + Mischrunde 1 (6) | 1 | 2 | 1 | 18.1 | 6.8 | 24.9 / 28 | 12.5 | 24 |
| 19 | Fr | R13 | 8 | 2 | 0 | 7.9 | 9.4 | 17.3 / 21 | 8.6 | 29 |
| 20 | Sa | frei | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 29 |
| 21 | So | frei | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 29 |
| 22 | Mo | T0 + Mischrunde 2 (6) | 8 | 0 | 0 | 35.2 | 16.4 | 51.7 / 55 | 25.8 | 40 |
| 23 | Di | T1 | 0 | 0 | 0 | 13.2 | 2.5 | 15.8 / 19 | 7.9 | 42 |
| 24 | Mi | (nur Wiederholung) | 0 | 0 | 0 | 2.1 | 0.4 | 2.4 / 4 | 1.2 | 42 |
| 25 | Do | (nur Wiederholung) | 0 | 0 | 0 | 10.6 | 5.1 | 15.7 / 19 | 7.9 | 46 |
| 26 | Fr | (nur Wiederholung) | 0 | 0 | 0 | 14.9 | 7.8 | 22.6 / 27 | 11.3 | 51 |
| 27 | Sa | frei | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 51 |
| 28 | So | frei | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 51 |

**Lesehilfe [Ableitung aus der Tabelle]:**
- **Neues je Lerntag:** 0 bis 10 Gegenstände (Spitzen mit Päckchen: R1, R3, R5, R10, R11, R13 je 10, R12 4, T0 8). Insgesamt 91 neue Gegenstände in 17 Sitzungen.
- **Fällig:** Median 11 Gegenstände je Lerntag, das sind etwa 6 Aufgaben bei Bündelung 2. An den Spitzentagen sind etwa 55 bis 70 % der Fälligen Wörter.
- **Montagsspitzen:** Tag 8 (25), Tag 15 (34), Tag 22 (52). Sie entstehen, weil Samstag und Sonntag fällige Gegenstände auf Montag schieben. Tag 22 liegt über dem Deckel von 40, bei Bündelung 2 mit 26 Aufgaben knapp über dem Zielwert 20 bis 25: der Rest bleibt fällig (Deckel greift). Gegenmittel [Einschätzung, nicht gerechnet]: am Freitag Fälligkeiten des Wochenendes vorziehen (frühestens 1 Tag) oder freiwillige Mini-Runde am Wochenende.
- **„gekonnt“:** nach 3 Wochen (Tag 21) erst 29 von 91 Gegenständen, nach 4 Wochen (Tag 28) 51. Das frühestmögliche „gekonnt“ (Tag 11 nach Erstlernen) wird durch Wochenenden und Fehler hinausgeschoben; das Kind sieht deshalb von Anfang an „sitzt heute“ (Entscheidung 3 des gekonnt-Entwurfs).
- Nach dem Transfer (Tage 24 bis 26, nur Wiederholung) liegen die Fälligen zwischen 2 und 23; der Höchstwert in 28 Tagen ist 52 (Tag 22).

### 4.4 Empfindlichkeit (Skript `sitzungsplan.py`, 1.000 Läufe je Variante)

| Variante | letzte Sitzung (Kalendertag) | Spitze fällig (Mittel, Tag) | Spitze 90 %-Wert | Median fällig je Lerntag | Lerntage über 35 Aufgaben (Bündelung 2) |
|---|---|---|---|---|---|
| A Basis: 5 Lerntage/Woche, 1 Sitzung/Lerntag | 23 | 52 (Tag 22) | 55 | 11 | 0 |
| B 7 Lerntage/Woche, 1 Sitzung/Tag | 17 | 30 (Tag 16) | 33 | 13 | 0 |
| C 5 Lerntage/Woche, 2 Sitzungen/Lerntag | 11 | 67 (Tag 15) | 71 | 15 | 0 |
| D wie A, aber Reisepause 10 Tage ab Tag 12 | 28 | 42 (Tag 22) | 42 | 8 | 0 |

Folge [Ableitung]: Wer täglich lernt (B), erreicht den Transfer an Tag 17 mit geringer Spitze (30 Fällige). Wer zwei Sitzungen je Lerntag macht (C), ist an Tag 11 fertig, aber mit Spitze 67 Fälligen (Bündelung 2: 34 Aufgaben); das liegt nahe an der Neu-Drossel (35 offen). Eine Reisepause von 10 Tagen (D) verschiebt nichts Verlorenes, senkt den Median, aber die Rückkehr (Tag 22) bringt 42 Fällige auf einmal; Wiedereinstieg nach Pausenregel 7 bis 14 Tage (Tag 1 nur Wiederholung).

---

## 5. Satzbedarf neu gerechnet (Formen-Erzeugung durch anderen Helfer vorausgesetzt)

Grundlage [Annahme]: Der parallele Helfer erzeugt alle gebeugten Formen der Wörter aus L1 bis L3 per Skript. Für den Ausschnitt zähle ich nur die Formen, die der Stoff von L1/L2 braucht: Verben **Infinitiv, 3. Sg., 3. Pl., Imperativ Sg./Pl.**, Nomen **Nom. Sg., Nom. Pl., Vok. Sg.**; esse nur est/sunt. Kein Akkusativ, keine 1./2. Person (L3-Stoff).

### 5.1 Aufgaben, die allein aus Wortschatz + erzeugten Formen entstehen

Grundlage der Zählung (Skript `satzbedarf.py`) [Ableitung aus woerter.json]: 60 Wort-Einträge (52 aus L1/L2 + 8 Transferwörter); **23 Verben** (19 a-/e-Konjugation, 4 i-Konjugation) und **16 Nomen** (7 a-Dekl. f, 5 Maskulina auf -us, 4 Neutra auf -um; davon 3 Transfer) und die zwei esse-Einträge est/sunt. Gebeugte Formen: 23 × 5 + 2 + 16 × 3 = **165**.

| Aufgabe (Aufgabenform) | Zahl möglich |
|---|---|
| Form bilden: Lemma + Zielbestimmung, tippen (A07) | 165 |
| Form bestimmen, antippen (A06) | 165 |
| richtige Form wählen mit Störantworten aus dem Paradigma (A01) | 165 |
| Form → Grundform/Bedeutung wählen (A01) | 165 |
| Zuordnen-Sets Form ↔ Bestimmung, je 5 Formen (A03) | 33 |
| Formenpaare für Station 5 (Verb: 3 Paare, Nomen: 1 Paar + Nom./Vok. bei -us) | 90 |
| Wort: Karteikarte (A19), Latein → Deutsch tippen (A11), Bedeutung wählen (A01) | je 60 = 180 |
| Wort: Zuordnen-Sets (A03), je 6 Wörter | 10 |
| Genus/Artikel wählen (Nomen) | 16 |
| Stamm/Endung trennen (A08/A03 an der Wortform) | 39 |
| **Summe Grundaufgaben** | **etwa 1.030** |

Das sind Grundaufgaben; jede Variation der Störantworten ergibt weitere Aufgaben (nicht mitgezählt). Obere Grenze: Imperativ nicht bei allen Verben sinnvoll (z. B. dēbēre), Vokativ nicht bei allen Nomen; mit Sinnfilter etwa 15 % weniger [Einschätzung]. Voraussetzungen für diese Zahlen: vollständige Formentabellen (Datenlücke 1) und je Aufgabenform Vorlage und Prüfskript.

**Gebraucht werden etwa 620** [Ableitung, Annahmen: Station 0 mit 3 Fragen in 13 Runden = 39; Station 4 mit 8 Items, Station 5 mit 5, Station 6 mit 5 in den 8 Formenrunden = 64 + 40 + 50 (davon 10 aus Satzrunden); Wiederholung der 21 Form-Ziele inkl. Vorschritte mit je 6 neuen Items bis zur Stufe s3 = 126; Wörter 60 × 5 (2 Päckchen-Abfragen + 3 Belege) = 300]. Möglich/gebraucht = etwa 1,7: Menge reicht, ein Item zählt aber nur einmal als Beleg, die Reserve ist also nicht groß. Je Aufgabenform fehlt noch die Vorlage und ein Prüfskript (Stoffgrenze, Eindeutigkeit der Lösung).

### 5.2 Eigene lateinische Sätze, die jemand schreiben und prüfen lassen muss

Wichtig [Ableitung]: Eine Aufgabe bleibt „Form“, solange die Antwort allein aus Wortschatz + Formen folgt. Sobald ein ganzer lateinischer Satz erscheint (Kontext, Kongruenz, Rolle, Anrede), muss der Satz geschrieben und über die Prüfkette (Autor → Skript → blindes Lösen → ChatGPT) gehen. Die Erzeugung ersetzt damit die Sätze in den **Formenrunden** (8 Runden) weitgehend, nicht in den **Satzrunden** (5 Runden: R6, R7, R8, R10, R12).

| Aufgabenform / Station | nötig (von bis) | Begründung |
|---|---|---|
| St1 Begegnen: Beispielsätze mit Übersetzung (Satzrunden 3, Formenrunden 0 bis 2) | 15 bis 31 | Primat der Funktion (konzept.md): Formen sollen mit Bedeutung begegnen; die Buchbeispiele sind Wortformen („clāma-t“) und keine Sätze [Fakt, lernziele.json buchbeispiele] |
| St3 Ausgearbeitetes Beispiel (nur Satzlehre-Runden R6, R7, R12; je 3) | 9 bis 15 | Weg Auslöser → Rolle → Übersetzung braucht ganze Sätze; Formenlehre rechnet das Paradigma vor (aus der Erzeugung) |
| St4 Erkennen im Satz (A06, A08): 8 je Satzrunde, R10: 4 | 36 bis 44 | Subjekt/Prädikat, Kongruenz, Anrede, Apposition sind nur im Satz erkennbar; Obergrenze: 1 Satz je Formenrunde als Kontext |
| St5 Unterscheiden: Minimalpaare im Satz (4 bis 5 je Satzrunde) | 20 bis 25 | Sg./Pl. und Nom./Vok. im Satz gegeneinander; Paare dürfen Minimalpaare aus demselben Satz sein |
| St6 Bilden im Satz (A09 Bausteine, A05 Lücke est/sunt, A18) | 15 bis 21 | Bausteine brauchen einen lateinischen Ausgangssatz und eine geprüfte Musterübersetzung |
| St7 Im Satz übersetzen (A09/A10/A11/A17): Satzrunde 4, Formenrunde 2 bis 3 | 36 bis 44 | Transferstelle jeder Runde; die kurzen Sätze sind in L1/L2 eng begrenzt (Stoffgrenze) |
| Wiederholung: neue Items bis s3 für 8 Satz-Ziele (je 2 bis 3) und 2 Satz-Gegenstände (3 bis 4) | 22 bis 32 | Ein Item zählt nur einmal als Beleg; Belege 4 bis 6 brauchen neue Sätze |
| Mischrunden (2 × 6) | 0 bis 12 | untere Grenze: aus vorhandenen Sätzen neu gemischt |
| Kern-Wörter im Satz abdecken | 0 bis 15 | nur falls die obigen Sätze nicht alle 22 Kern-Wörter enthalten |
| Einstieg V1 bis V3: Leseproben, Beispiele ohne Artikel | 3 bis 8 | Aussprache an Wortgruppen; Beispiele für Wegfall des Artikels |
| Transfer T1 bis T4 (4 + 2 + 2) samt Parallelfassung für die Wiederholung | 16 | Sätze müssen neu und mit Transferwörtern gebaut sein; Parallelfassung für Leiter s2 |
| **Summe** | **172 bis 263** | |
| Reserve 10 % (Fehlerdiagnose-Gegenfragen, gesperrte Sätze) | **189 bis 289** | |

**Prüfaufwand [Ableitung]:** Bei Paketen zu 20 bis 40 Aufgaben (LIESMICH 14.12., Punkt 5) sind das etwa **5 bis 15 ChatGPT-Pakete** für L1/L2 + Transfer. ChatGPT-Urteile gelten als knappstes Gut.

**Stoffgrenze begrenzt die Auswahl [Einschätzung, von Hand gezählt, nicht per Skript geprüft]:** Ohne Akkusativ bleiben nur Verben ohne Objekt (properāre, labōrāre, clāmāre, sedēre, gaudēre, cessāre, rīdēre, dormīre, venīre, cēnāre, dēspērāre; dazu tacēre, respondēre aus L3) und belebte Nomen (servus, serva, domina, dominus, amīcus, amīca, familia; dazu puella). Das ergibt rund 8 × 13 = 104 sinnvolle Subjekt-Prädikat-Paarungen, mal Singular/Plural etwa 200, dazu Sätze mit est/sunt, Adverbien und Apposition. Der Bedarf von 190 bis 290 schöpft den Vorrat fast aus; viele Sätze werden sich ähneln. Das ist ein Risiko für „3 verschiedene Items“ und für die Abdeckung der Kern-Wörter (Datenlücke 2).

### 5.3 Hochrechnung auf 68 Lektionen (Spanne) [Einschätzung, Skript `satz_hand.py`]

Grundlage: alle 205 Schritte laufen in Runden (ceil(Ziele/2)): 304 Runden (Formenlehre 136, Satzlehre 132, Wiederholung/Überblick 36) [Ableitung aus lernziele.json]; im Bestand sind es 67 Lektionen mit Schritten, 68 mit der Zählung des gekonnt-Entwurfs. Je Runde aus L1/L2: Formenrunde 5 bis 8 Sätze, Satzrunde 24 bis 33, Wiederholungs-/Überblicksrunde 6 bis 12. Dazu Textproben alle 4 Lektionen (17 × 8 bis 12 Sätze).

| | Spanne |
|---|---|
| Eigene lateinische Sätze, 68 Lektionen | **etwa 4.200 bis 6.100** (63 bis 91 je Lektion); mit Satz-Schablonen (Entscheidung 2) für Station 4/5 deutlich weniger Einzelprüfung |
| ChatGPT-Pakete (20 bis 40 Sätze) | etwa 105 bis 300 |
| Aufgaben automatisch **gebraucht** (Wörter 1.272 Lemmata + 293 Wendungen × 5; Form-Ziele 50 bis 70 % von 496 × etwa 15 Aufgaben) | **etwa 11.700 bis 13.200** |
| Aufgaben automatisch **möglich** (Wörter × 3; Formen je Lemma 2,9 im Ausschnitt bis 8 in späteren Bänden × 4 Aufgabenarten) | etwa 19.000 bis 45.000 |

Zweifel: Die Anteile stammen aus L1/L2, einem untypisch kleinen Anfang. Spätere Lektionen haben längere Sätze und Texte (mehr Aufwand je Satz), aber mehr Wörter je Satz (stärkere Bündelung). Die alte Schätzung 5.000 bis 8.000 Aufgaben insgesamt (konzept.md, E) lag unter meinem Bedarf an automatischen Aufgaben allein; sie bleibt unvereinbar mit dieser Rechnung und sollte ersetzt werden.

---

## 6. Modell-Anfragen neu gerechnet (ohne Variantenliste, mit Zwischenspeicher)

**Annahmen [Annahme]:** Nur freie Übersetzungen (A12/A13) gehen an das Modell (Luna, Fakt). Jede Anfrage trägt Satz-Kennung + normalisierte Antwort; **dieselbe Antwort auf denselben Satz wird gespeichert und nicht erneut angefragt** (gilt für dasselbe Kind und für das zweite Kind; Treffer beim zweiten Kind 10 bis 30 %, geschätzt). Fehlerquote der ersten freien Sätze im Transfer 40 %, in Wiederholungen 15 %; nach einem Fehler ein Zweitversuch (eine weitere Anfrage). Kosten je Anfrage etwa 0,0001 $ [Fakt, alter Entwurf].

### 6.1 L1 bis L3 (Skript `modellanfragen.py`)

| Variante | freie Sätze je Kind | Anfragen je Kind | beide Kinder (mit Zwischenspeicher) |
|---|---|---|---|
| A: ohne Modell, alles geschlossen | 0 | 0 | 0 |
| **B (Empfehlung): 2 Sätze im Transfer + 1 neuer Satz nach 7 Tagen + 1 nach 28 Tagen** | 4 | **etwa 5** | **etwa 9 bis 10** |
| C: Transfer 4 + 4 Satzlehre-Ziele je 1 + 2 Wiederholungen | 10 | etwa 14 | 23 bis 26 |
| D: alle 6 „übersetzen“-Ziele je 2 + Transfer 4 + 4 Wiederholungen | 20 | etwa 27 | 46 bis 51 |

L1/L2 selbst brauchen **keine** Modell-Anfrage (Abschnitt 3.2). Ob die Fehlerart des Modells stimmt, ist nicht ausgewertet [Fakt, modelltest_ergebnis.md]; im Probelauf Fehlerart von Hand gegenprüfen [Einschätzung]. Bei 4 freien Sätzen und 6,7 % Fehlablehnung (8 von 120 im Test) ist im Mittel 0,3 Satz je Kind zu Unrecht abgelehnt; die Taste „war doch richtig“ ist daher Pflicht.

### 6.2 Spanne für den Gesamtstoff (68 Wochen, 340 Lerntage je Kind) [Annahme]

| Szenario | freie Sätze je Kind | Anfragen je Kind (Fehlerquote 20 bis 40 %) | je Lerntag |
|---|---|---|---|
| A sparsam: Textprobe alle 4 Lektionen (17 × 4 Sätze) + 1 Wiederholungssatz je Probesatz | 136 | 163 bis 190 | 0,5 bis 0,6 |
| B mittel: 60 Konstruktions-Schritte × 2 freie Sätze + 17 Textproben × 8 | 256 | 307 bis 358 | 0,9 bis 1,1 |
| C hoch (alte Regel 1.6: je Satzlehre-Schritt 5 + Textproben 140) | 600 | 720 bis 840 | 2,1 bis 2,5 |

Folgerung: **etwa 0,5 bis 2,5 Anfragen je Kind und Lerntag**, Mitte etwa 1; die alte Annahme „3 bis 4“ entfällt. Der Zwischenspeicher senkt die Summe beider Kinder um etwa 5 bis 15 % (zweites Kind, 10 bis 30 % Treffer). An Tagen mit Textprobe 4 bis 8 Sätze auf einmal [Einschätzung]; Offline-Sätze werden gespeichert und nachbewertet (E5). Kosten: auch das hohe Szenario bleibt unter 0,10 $ je Kind und Jahr [Ableitung]; Qualität (Fehlablehnung) und Wartezeit bestimmen die Zahl, nicht der Preis. Hängt an Entscheidung 1.

---

## 7. Hinweise der Kinder aus der Mathe-App und wo sie den Ablauf ändern

Quelle: Rückmeldungen der Kinder zur Mathe-App, wie vom Projektleiter mitgeteilt [Fakt, nicht selbst geprüft]. Im Text „der Ältere“ und „die Jüngere“; die Einstellungen gelten je Kind (Profil), nicht fest für ein Alter.

| Hinweis | Änderung im Ablauf | Aufwand |
|---|---|---|
| **Der Ältere will Begründungen hinter den Regeln** | Station 2 wird zweistufig: Regel in einem Satz (wie bisher) plus aufklappbare Karte „Warum so?“ (2 bis 3 Sätze: woher die Regel kommt, was sie im Deutschen/Englischen entspricht, welche Verwechslung sie verhindert). Beim Älteren standardmäßig offen, bei der Jüngeren zugeklappt. In Station 3 eine Warum-Frage als Auswahl (A01/A02: „Welche Begründung passt?“), **nicht** als freie Erklärung (A14 ist K und verlangt Modell). Nach einem Fehler die Begründung statt nur das Merkmal zeigen. In den Vorschritten besonders V-3 (warum kein Artikel nötig ist) und V-2 (warum Längenzeichen). | je Runde und Vorschritt eine Begründungskarte: etwa 13 + 6 = 19 Texte (Autor, Prüfung ChatGPT); Datenlücke 5 |
| **Die Jüngere will Rückmeldung, die beim Fehler bleibt, und wenig Lob** | Richtig: Haken und eine sachliche Zeile, kein Konfetti, keine Lobfloskeln, Fortschritt als Zahl (Belege, „sitzt heute“, „gekonnt“). Falsch: die Aufgabe und die fehlerhafte Stelle bleiben sichtbar, das Merkmal wird benannt, zweiter Versuch ohne Wegklicken (Tipp vor Lösung, Pflicht), danach Lösung mit Begründung und neue Aufgabe zum gleichen Punkt. Kein „weiter“ ohne den zweiten Versuch. Mischrunde und Sicherheit der Wiederholung bleiben unverändert. | Hinweistext je Fehlerart: etwa 2 bis 3 je Schritt, also 20 bis 30 für 10 Schritte [Einschätzung]; der Fehlerkatalog deckt nur einen Teil (Datenlücke 4) |
| Beide: Selbsteinschätzung nie Beleg | unverändert (gekonnt-Entwurf 3.1) | keiner |

Wirkung auf Rechnungen: Das Verbleiben beim Fehler verlängert eine Sitzung ohne Mehrbedarf an Sätzen; die Begründungskarten ändern die Satz- und Modellzahlen nicht. Beleg für „bei Fehlern erklären“: erklärende Rückmeldung 0,49 gegen „richtig/falsch“ 0,05 [Fakt, forschung.md Q20, über den gekonnt-Entwurf]; für „wenig Lob“ habe ich keinen Beleg, es ist Wunsch des Kindes [Einschätzung].

---

## 8. Was für den Bau fehlt (Datenlücken)

1. **Formen für den Ausschnitt.** 165 gebeugte Formen (23 Verben × 5, 16 Nomen × 3, est/sunt) kommen aus der parallelen Formen-Erzeugung; sie müssen vollständig, mit Längenzeichen und von ChatGPT freigegeben vorliegen. Vokativ- und Imperativformen stehen im Bestand nur als Regel und einzelne Beispiele [Fakt, lernziele.json], nicht je Lemma. Druckprüfliste F8/F9: keine Treffer für L01/L02 (Textsuche) [Fakt].
2. **Stoffgrenze-Skript und Wortmarken.** Es fehlen je Lemma Belebtheit und Verbvalenz (mit/ohne Objekt) sowie ein Skript „Lemma, Form, Konstruktion, Stoffgrenze je Lektion“ (LIESMICH 14.12., Punkt 3). Ohne diese Marken lassen sich weder die Sätze der Stoffgrenze (kein Akkusativ) noch die Abdeckung der 22 Kern-Wörter prüfen.
3. **Vokativ auf -ius.** `Z-B1-L02-G1F-2` nennt „-ī bei -ius“; in L1/L2 gibt es kein Wort auf -ius [Fakt, woerter.json]. Es fehlen Beispiele (Eigennamen oder Wörter aus späteren Lektionen). Ohne sie ist der Teil nicht prüfbar.
4. **Fehlerkatalog für die 10 Schritte.** Laut altem Entwurf gab es Einträge nur für Schritte aus L3 und die Kasus-Fallen; für L1/L2 habe ich nichts gefunden (nicht gezielt durchsucht, **Lücke unklar**). Gebraucht: etwa 20 bis 30 Hinweistexte (Abschnitt 7) und je Satz-Ziel eine isolierte Gegenfrage (8 Satz-Ziele).
5. **Begründungskarten „Warum so?“**: etwa 19 Texte (13 Runden + 6 Vorschritte), neu zu schreiben und prüfen zu lassen. Die Regeltexte selbst liegen vor (Feld `regel_stand`: „eigen, ChatGPT geprüft“, Fassungen F7 bis F9) [Fakt].
6. **Deutsche Wiedergaben für A11.** Im Bestand stehen nur die Buchbedeutungen im Infinitiv bzw. mit Artikel (`buch_deutsch`) [Fakt]. Für „er ruft“, „sie rufen“, „ruf!“, „ruft!“ fehlen die geschlossenen Lösungsmengen: 23 Verben × 4 deutsche Formen plus erlaubte Varianten. Für 60 Wörter auch erlaubte Zusatzwiedergaben (erst nach dem Probelauf).
7. **Vorschritt-Aufgaben V-1 bis V-6.** Keine Quelle im Bestand; etwa 40 bis 60 neue Aufgaben (deutsche Sätze, Wortarten, Aussprache) sind nötig [Einschätzung, 6 Ziele × 6 bis 10]. Für die Aussprache fehlen **Hörbeispiele** (Audio, Festlegung der Aussprache); im Bestand habe ich keine gefunden.
8. **Feste Vorgänger-Kennungen** innerhalb des Ausschnitts: `verweist_auf` ist leer, die Vorgänger stehen als Freitext in `voraussetzungen`. Ableitung aus dem Freitext (zu bestätigen): G1F(L1) ← V-4, V-6; G2F(L1) ← V-6; G3Fa(L1) ← G1F(L1); G3S(L1) ← G3Fa(L1), V-5; G3Fb(L1) ← ohne Eintrag (nur V-6); G4F(L1) ← G2F(L1); G1F(L2) ← G2F(L1) und G4F(L1); G2F(L2) ← G1F(L1); G+S(L2) ← G3S(L1); G3F(L2) ← G1F, G2F, G3Fa (L1). Station 0: etwa 39 Fragen.
9. **Transfer-Material.** 8 Sätze plus Parallelfassung (16), Musterübersetzung(en), Wortnachweis und Fehlerrubrik für die 2 freien Sätze (katalog.md A12) und die 8 Formaufgaben (aus der Erzeugung).
10. **Messwerte der Kinder.** Fehlerquote (15 % angenommen), Mediane der Antwortzeiten je Form, tatsächliche Zahl der Sitzungen je Woche: alle Plan- und Lastzahlen sind Annahmen bis zum Probelauf.
11. **Regelanpassung „gekonnt“:** der Satz-Gegenstand verlangt im gekonnt-Entwurf 2 freie Sätze (Modell). Für L1/L2 ist das zu ändern (siehe Entscheidung 1), sonst bleibt der Satz-Gegenstand unerreichbar, wenn kein Modell läuft.
12. **Handarbeitsmenge:** 189 bis 289 geprüfte Sätze (5 bis 15 ChatGPT-Pakete) vor dem Start der Satzrunden; die Formenrunden R1 bis R5, R9, R11, R13 und die Vorschritte brauchen kaum Sätze und können zuerst gebaut werden.

---

## 9. Offene Entscheidungen (höchstens 5) mit Empfehlung

1. **Freie Übersetzung im Probelauf: ja oder nein?** Nur der Transfer (L3) hat eine Stelle, an der sie etwas misst, was geschlossene Formen nicht messen (Übertragung ohne Antwortvorgaben). *Empfehlung:* 2 freie Sätze im Transfer (T4), sonst nichts; „gekonnt“ des Satz-Gegenstands in L1/L2 wird auf 4 geschlossene Sätze (A09/A10/A17) umgestellt. Folge: etwa 5 Anfragen je Kind, 9 bis 10 insgesamt, Kosten unter 0,001 $. Wenn kein Modell im Probelauf: T4 entfällt, keine weitere Änderung.
2. **Wer schreibt die rund 190 bis 290 Sätze, und dürfen Teile per Schablone entstehen?** Schablonen (ein geprüfter Satzrahmen, per Skript mit Wörtern mit Belebtheits- und Valenzmarke gefüllt) würden Station 4, 5 und die Wiederholung versorgen, ohne jeden Satz einzeln prüfen zu lassen; Station 1, 3 und der Transfer bleiben handgeschrieben. *Empfehlung:* Schablonen für Station 4/5 und Wiederholung, Handarbeit für Station 1/3/6/7 und Transfer; Autor schreibt zuerst die Satzrunden R6 bis R8 (Pakete zu 30), die Formenrunden laufen schon ohne Sätze. Das senkt die ChatGPT-Pakete in der Hochrechnung deutlich (nicht gerechnet).
3. **Eingangscheck und Einstieg: adaptiv oder fest?** *Empfehlung:* Check zu Beginn jeder Vorschritt-Sitzung (6 bis 8 Aufgaben), Vorschritt nur bei Nichtbestehen; Aussprache und Längenzeichen immer. Beide Kinder starten mit dem gleichen Material, die Reihenfolge ändert sich nicht.
4. **Takt des Probelaufs.** *Empfehlung:* 1 Sitzung je Lerntag, Lerntage nach Wunsch (Basis 5 je Woche); der Transfer liegt bei Kalendertag 23 (Variante täglich: Tag 17). Mehr als 2 Sitzungen am Tag nicht planen (Spitze 67 Fällige). Wochenende: Fälligkeiten freiwillig am Freitag vorziehen. Vor dem ersten Kind-Probelauf sollten mindestens die Sitzungen V1 bis R5 vollständig geprüft vorliegen (Abschnitt 8, Punkt 12).
5. **Profile je Kind (Begründungsebene, Rückmeldeart).** *Empfehlung:* Zwei Einstellungen je Kind: Begründungskarte „Warum so?“ offen/zu, Rückmeldung „sachlich, beim Fehler bleibend“ als Standard für beide, Lob/Fortschrittsanzeige schaltbar. Die Begründungskarten (etwa 19) erst für die Satzrunden und V-3 schreiben, den Rest nach dem ersten Probelauf, wenn die Kinder sie wirklich aufklappen (Klickdaten).
