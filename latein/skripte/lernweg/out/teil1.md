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
