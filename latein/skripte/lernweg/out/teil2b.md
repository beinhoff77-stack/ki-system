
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
