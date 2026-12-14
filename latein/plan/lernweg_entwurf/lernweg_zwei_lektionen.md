# Lernweg-Entwurf: zwei aufbauende Lektionen plus Transfer (Probelauf mit beiden Kindern)

Stand 13.12.2026, Rolle didaktiker. Nichts committet, nichts in bestand/ geändert. Skript: `/home/claude/skripte/lernweg/uebersicht.py` (liest nur lernziele.json, Lektionen 1 bis 17, zum Nachprüfen der Kennungen).

**Kennzeichnung:** **[Fakt]** = steht in Bestand oder Eingangsdateien (Quelle genannt). **[Ableitung]** = von mir aus Fakten geschlossen oder gerechnet. **[Einschätzung]** = mein Urteil, zu erproben. **[Annahme-G]** = Annahme zur Regel für „gekonnt“ (entwirft ein anderer Helfer). **[Annahme-W]** = Annahme zum Wiederholungsmodus (ebenso). Alle Minutenangaben sind Inhaltsumfang je Sitzung, keine festen Tagesvorgaben (der Nutzer: Kind lernt so viel es will [Fakt, Memory 9.12.]).

**Übernommene Vorgaben [Fakt]:** Freie Übersetzungen bewertet nur GPT-6 Luna (Denken „low“, Antwort nur aus fester Liste „richtig / falsch / Fehlerart“); der Hinweistext für das Kind kommt aus dem festen Katalog. Das Verfahren „erst Variantenliste, dann Modell“ ist in allen Eingangsdateien ignoriert (betrifft konzept.md Station 7, entscheidungen.md E4/E5, empfehlung.md Punkt 3, katalog.md A12). Ablauf je Grammatikschritt: Stationen 0 bis 8 laut konzept.md.

---

## 1. Wahl der Lektionen

**Wahl [Ableitung aus Fakten unten]:**
- **Lektion A = Band 1, L3** („Verb: 1. und 2. Person“, „Akkusativ a-/o-Deklination“, „Akkusativ als Objekt“).
- **Lektion B = Band 1, L5** („Nominativ und Akkusativ konsonantische Deklination“, „Verb esse“). In B gehören `G-B1-L05-G1F` und `G-B1-L05-G2F` zum Ausschnitt; `G-B1-L05-G2S` (esse als Voll-/Hilfsverb) nicht (Begründung unter 4).
- **Transferlektion = Band 1, L6.** Es werden nur sechs neue L6-Wörter und kein L6-Grammatikschritt (Dativ, posse) gebraucht; die Transferaufgabe wendet A und B auf ungesehene Wörter an (Abschnitt 3).

| Kriterium | Beleg | Art |
|---|---|---|
| Früh genug für Klasse 6 | Akkusativ erscheint in L3 (4 % des Kurses), kons. Deklination in L5 (7 %). Alle drei Lektionen liegen im ersten Viertel von Band 1. | Fakt (vergleich.md, Tabelle) |
| Echter Aufbau B auf A | `G-B1-L05-G1F` hat als einziger Schritt des Ausschnitts feste Vorgänger im Feld `verweist_auf`: `G-B1-L01-G2F`, `G-B1-L03-G2F`. `G-B1-L05-G2F` (esse) braucht die Personalendungen aus `G-B1-L03-G1F` (Freitext „G1 F der L3“). Und: Station 7 von B setzt das Objektverständnis aus `G-B1-L03-G2S` voraus. | Fakt (Feld `voraussetzungen`) + Ableitung (Zuordnung zu Kennungen) |
| Gewicht der Schritte | `G-B1-L03-G2F` ist Engpass-Schritt Nr. 3 (149 abhängige Schritte), `G-B1-L05-G1F` Nr. 4 (142), `G-B1-L05-G2F` hat 15 direkte Abhängige. | Fakt (analyse_aufwand.md C.2) |
| Schritt mit freiem Übersetzen | `Z-B1-L03-G2S-2` (übersetzen, „Wortstellung ans Deutsche anpassen“) ist in zuordnung.json „K teilweise“ (Form A09, freie Formulierung nur mit Modell) und im Buch nur durch freie Übersetzungsübungen geübt (steht in `ziele_nur_k_uebungen_im_buch`). Ebenso `Z-B1-L05-G2S-3`, das aber nicht im Ausschnitt liegt. | Fakt (zuordnung.json) |
| Fehlerkatalog vorhanden | Nur für `G-B1-L03-G2S` (Katalog Nr. 13: erstes Nomen als Subjekt gewählt) und die Kasus-Fallen `KF-001` effugere und `KF-002` fugere (Deutsch legt Dativ nahe, Latein Akkusativ). | Fakt (gpt_ideenrunde 1742; analyse_verwechslung.json D) |
| Bereits Vorarbeit | `muster_akkusativ.md` ist für `G-B1-L05-G1F` ausgearbeitet (Runde 1 etwa 22 Minuten). | Fakt |
| Lernlast | Lektionssumme der Verwechslungsanalyse: L3 = 4, L5 = 8, L6 = 12 (je höher, desto mehr Verwechselbares). L3 und L5 sind also moderat. | Fakt (analyse_verwechslung.json E) |

**Alternative (1): AcI-Strecke, `G-B1-L17-G1S` (AcI Gleichzeitigkeit) + `G-B1-L18-G1S` (Vorzeitigkeit), Transfer in einer späteren Lektion.** Vorteile [Fakt]: `Z-B1-L17-G1S-2` verlangt eine Konstruktionsübersetzung, muster_aci.md liegt vor, Satzlehre mit größtem Gewicht auf freier Übersetzung. Gründe dagegen [Ableitung]: (a) 25 % des Kurses statt 4 bis 7 %, (b) die Vorgänger-Kette ist lang (Infinitiv, Akkusativ, Perfekt aus L13 bis L15, dass-Satz), also 10 bis 15 Schritte Voraussetzung statt 5, (c) ein Fehler im Probelauf wäre nicht mehr eindeutig dem Ablauf oder dem fehlenden Vorwissen zuzuordnen. [Einschätzung] Als zweiter Probelauf nach dem Ausschnitt L3/L5/L6 geeignet.

**Zwei Risiken der Wahl, beide als Entscheidung in Abschnitt 5:** (1) Die Kinder haben noch kein Latein [Fakt, Memory: Latein beginnt in Klasse 6]; L1 und L2 fehlen als Vorlauf. (2) L4 liegt zwischen A und B und wird übersprungen.

---

## 2. Lernweg je Lektion

**Stationen** (konzept.md, Kurzform): 0 Voraussetzung prüfen, 1 Begegnen, 2 Regel in einem Satz, 3 Ausgearbeitetes Beispiel, 4 Erkennen, 5 Unterscheiden, 6 Bilden, 7 Im Satz übersetzen, 8 Später gemischt wiederholen. Formen: A-Nummern aus katalog.md. **Prüfung:** „ohne“ = App vergleicht selbst (S oder S+); „Modell“ = nur die als solche markierte freie Übersetzung. Jede Runde enthält höchstens zwei neue Dinge [Fakt, konzept.md, Setzung].

**Zeitgerüst je Runde [Ableitung aus muster_akkusativ.md]:** Station 0 = 1, 1 = 2, 2 = 1, 3 = 3, 4 = 4, 5 = 3, 6 = 4, 7 = 4 Minuten, zusammen 22 Minuten für eine volle Runde. Eine Folgerunde, die Station 0 bis 3 verkürzt, setze ich auf 12 bis 15 Minuten [Einschätzung]. Ein Wortschatz-Päckchen (8 Wörter, Karteikarte A19 plus je 1 Abfrage A11/A01) setze ich auf 6 Minuten [Einschätzung].

**Neue Wörter je Sitzung:** höchstens 8 [Annahme, nicht belegt: forschung.md Abschnitt 8 nennt für Grammatik keine feste Zahl, für Wörter keine]. Päckchen sind nach Verwendung im Satz geordnet, nicht nach Buchreihenfolge (Entscheidung 5). Vorherige Päckchen kommen in der Folgesitzung als Abfrage (3 bis 4 Minuten), Abstände 1 Tag, 1 Woche, 3 Wochen [Fakt, Lernregel Auswendiglernen, Regel 3; für Wörter; Formen ab Tag 2 gemischt].

### Lektion A: Band 1, L3 (5 Sitzungen, etwa 125 Minuten) [Ableitung]

Wortschatz-Ziel **`Z-B1-L03-W`**: 22 Lernwörter + 1 Wendung = 23 Einträge [Fakt, woerter.json], in drei Päckchen [Ableitung, Aufteilung nach Satzbedarf]:

| Päckchen | Inhalt (Buchform aus woerter.json) | Zahl |
|---|---|---|
| A-P1 | ego, tū, amāre, laudāre, monēre, tacēre, rogāre, respondēre | 8 |
| A-P2 | docēre, cūrāre, spectāre, nārrāre, fābula f, puella f, verbum n, bene | 8 |
| A-P3 | tandem, quis?, autem (nachgestellt), semper, enim (nachgestellt), quaesō/quaesumus, Wendung „amīcōs fābulam docēre“ | 6 + 1 Wendung |

Prüfung der Wörter: A19, A11 (Buchbedeutungen), A01, A03; im Satz A09: **ohne Modell** [Fakt, zuordnung.json: K nein].

| Sitzung | Schritt (Runde) | Ziele | Formen je Station (Ziel-Hauptform kursiv) | Prüfung | Min. | Neue Wörter |
|---|---|---|---|---|---|---|
| A1 | `G-B1-L03-G1F` Runde 1: Sg. -ō / -s, a-Besonderheit (voc-ō) | `Z-B1-L03-G1F-1` bilden (*A07*, A05, A03) | 0: A01/A05 aus `G-B1-L01-G3Fa`; 1, 2: A01; 3: A05; 4: A06; 5: A03; 6: *A07*; 7: A01/A05 | ohne | 6 + 20 = 26 | 8 (A-P1) |
| A2 | `G-B1-L03-G1F` Runde 2: Pl. -mus / -tis, dann mit ego/tū | `Z-B1-L03-G1F-1`; `Z-B1-L03-G1F-2` übersetzen (*A11*, A01, A03, A10) | wie A1, Station 7: A11 „ich/du/wir/ihr + Verb“ | ohne | 3 (Abfrage P1) + 12 + 6 = 21 | 8 (A-P2) |
| A3 | `G-B1-L03-G2F` Runde 1: Akk. Sg. (-am, -um) | `Z-B1-L03-G2F-1` bilden (*A07*, A05, A03) | 0 aus `G-B1-L01-G2F`/`-G4F` (A01); 4: A06; 5: -um Nom./Akk. bei verbum; 6: *A07* | ohne | 4 + 22 = 26 | 0 |
| A4 | `G-B1-L03-G2F` Runde 2: Pl. (-ās, -ōs, -a), mehrdeutige Endungen | `Z-B1-L03-G2F-1`; `Z-B1-L03-G2F-2` erkennen (*A06*, A03, A01) | 4: A06 im Satz; 5: A03 „-a: Nom. oder Akk.?“ | ohne | 3 + 15 + 6 = 24 | 7 (A-P3) |
| A5 | `G-B1-L03-G2S` Runde 1: Akkusativobjekt, Wortstellung | `Z-B1-L03-G2S-1` erkennen (*A08*, A01, A02); `Z-B1-L03-G2S-2` übersetzen (*A09*, A10, A01, A17) | 4: A08 „Markiere das Objekt“; 5: A01 Subjekt/Objekt-Paare; 6: A09; 7: A01, A09, **2 freie Sätze (A12)**, 1 Zweisatz-Text mit Auswahl | ohne, **außer die 2 freien Sätze: Modell** | 4 + 22 = 26 | 0 |

[Ableitung] Zahl der Modellanfragen in A: 2 pro Kind.

**Reihenfolge-Anmerkung [Ableitung]:** G1F steht vor G2F wie im Buch. Für den Aufbau auf B wäre G2F zuerst nicht schlechter; ich bleibe bei der Buchreihenfolge, weil `G-B1-L03-G2S` direkt auf G2F folgen muss und G1F nur für Wörter-Päckchen A-P1 gebraucht wird.

### Lektion B: Band 1, L5 (4 Sitzungen, etwa 105 Minuten) [Ableitung]

Wortschatz-Ziel **`Z-B1-L05-W`**: 23 Lernwörter + 1 Wendung = 24 [Fakt]:

| Päckchen | Inhalt | Zahl |
|---|---|---|
| B-P1 | mercātor, senātor, gladiātor, fūr, clāmor, amor, dolor, vidēre | 8 |
| B-P2 | theātrum, lūdus, fīlius, līberī, turba, vīta, bestia, porta | 8 |
| B-P3 | esse, adesse, abesse, retinēre, incipere, effugere (m. Akk.), claudere, Wendung „nōn iam“ | 7 + 1 Wendung |

**Stoffgrenze [Ableitung]:** incipere, effugere, claudere sind kons. Konjugation (Stoff von L4, übersprungen). Sie werden im Ausschnitt nur als Lernform (Infinitiv + 1. Sg. wie im Buch) per Karteikarte gelernt, aber **in keinem Satz** gebraucht. effugere trägt die Kasus-Falle `KF-001`; sie bleibt für den Ausbau.

| Sitzung | Schritt (Runde) | Ziele | Formen je Station | Prüfung | Min. | Neue Wörter |
|---|---|---|---|---|---|---|
| B1 | `G-B1-L05-G1F` Runde 1: Akk. Sg. -em (mercātōrem) | `Z-B1-L05-G1F-1` bilden (*A07*, A05, A03) | wie muster_akkusativ.md, Station 0 mit `G-B1-L03-G2F` + `G-B1-L03-G2S`; 7: A01, A05 (Lückenübersetzung A11), **1 freier Satz (A12)**, Zweisatz-Text mit Auswahl | ohne, **außer 1 freier Satz: Modell** | 6 + 22 = 28 | 8 (B-P1) |
| B2 | `G-B1-L05-G1F` Runde 2: -ēs als Nom. oder Akk. Pl. | `Z-B1-L05-G1F-2` erkennen (*A06*, A03, A01) | 4: A06 im Satz, 5: A03 Nom./Akk.-Pärchen, 7: A01 | ohne | 3 + 12 + 6 = 21 | 8 (B-P2) |
| B3 | `G-B1-L05-G2F` Runde 1: Präsens esse | `Z-B1-L05-G2F-1` bilden (*A07*, A05, A03) | 0 aus `G-B1-L01-G3Fb` und `G-B1-L03-G1F`; 3: Tabellen-Puzzle (konzept.md Variante a); 6: *A07*; 7: A01 | ohne | 4 + 20 + 6 = 30 | 8 (B-P3) |
| B4 | `G-B1-L05-G2F` Runde 2: Imperativ es/este, Kompositum (ab-esse) | `Z-B1-L05-G2F-2` erkennen (*A06*, A03, A01); `Z-B1-L05-G2F-3` übersetzen (*A11*, A01, A03, A10) | 4: A06 „Präfix + Simplex“; 7: A11 „abesse“ | ohne | 3 + 15 + 8 (Station 8: gemischte Wiederholung A und B, A01, A06, A09) = 26 | 0 |

[Ableitung] Modellanfragen in B: 1 pro Kind. **Soll** `G-B1-L05-G1F` Runde 2 einen zweiten freien Satz erhalten? [Einschätzung] nein; Station 7 mit A09 reicht, um Modellkosten und Wartezeit gering zu halten.

### Zusammenstellung der Lektionen A und B [Ableitung]

| | A (L3) | B (L5) | Transfer (L6) | Summe |
|---|---|---|---|---|
| Sitzungen | 5 | 4 | 1 | 10 |
| Lernzeit (Minuten) | 123 | 105 | 21 | etwa 250 (rund 4 Stunden je Kind) |
| Neue Einträge | 23 | 24 | 6 | 53 |
| Kann-Ziele | 6 (`G1F-1,-2`, `G2F-1,-2`, `G2S-1,-2`) | 5 (`G1F-1,-2`, `G2F-1,-2,-3`) | 0 neue (prüft 6 bekannte) | 11 |
| Runden | 5 | 4 | 1 | 10 |
| Modellanfragen je Kind | 2 | 1 | 4 | 7, mit 2 Wiederholungen 9 |

Kosten [Ableitung]: 0,022 $ je 240 Anfragen (Fakt, modelltest_ergebnis.md) entspricht etwa 0,0001 $ je Anfrage, also unter 0,001 $ für 9 Anfragen.
Zeitrahmen [Einschätzung]: bei 3 bis 5 Sitzungen je Woche etwa 2 bis 3 Wochen, davon die Wiederholungsabstände (1 Tag, 1 Woche, 3 Wochen) nicht eingerechnet.

### Wiederholung (Station 8) und „gekonnt“, nur als Annahmen

- **[Annahme-W]** Jedes Ziel kommt nach 1 Tag, nach 1 Woche und nach 3 Wochen mit neu zusammengesetzten Aufgaben (neue Störantworten, neue Sätze) wieder; Mischung nur zwischen ähnlichen Zielen (Akk. a/o gegen Akk. kons.; Nom. gegen Akk. Pl.). Die 1-7-21-Abstände stammen aus der Lernregel Auswendiglernen (Fakt, Regel 3), nicht aus dem Latein-Konzept.
- **[Annahme-G]** Schwellen je Station wie im konzept.md (7 von 8, 5 von 6, 4 von 5, 2 von 3; Setzungen, mit den Kindern zu erproben). Ein Ziel gilt im Ausschnitt als „gekonnt“, wenn Station 4 bis 7 bestanden sind und die Wiederholung nach 1 Tag und nach 1 Woche ohne Fehler im geübten Punkt war. Eine Station darf höchstens zwei Rückschleifen haben, danach „morgen weiter“ und Markierung „wackelt“ (konzept.md).
- Alles Weitere (wann eine Karte aussortiert wird, Cockpit-Anzeige) übernimmt der andere Helfer.

---

## 3. Transferaufgabe (Lektion L6)

**Kennung (Platzhalter) `TA-B1-L06-01`**, [Ableitung]. **Ziel:** Das Kind wendet `Z-B1-L03-G2F-1`/`-2`, `Z-B1-L03-G2S-1`/`-2`, `Z-B1-L05-G1F-1`/`-2` und `Z-B1-L03-G1F-2` auf **ungesehene Wörter in neuem Satzzusammenhang** an, ohne Station 0 bis 3 und ohne Hilfe vor dem ersten Versuch.

**Warum L6:** Die sechs neuen L6-Wörter passen genau auf die Fähigkeiten aus A und B [Ableitung aus woerter.json]:

| Neues L6-Wort | Was es prüft |
|---|---|
| ōrātor m | Akk. -ōrem wie mercātōrem: Übertragung des Musters (Nähe zu B) |
| forum n | Neutrum: Nom. gleich Akk., der Satz entscheidet (`Z-B1-L03-G2F-2`) |
| flamma f | a-Dekl. Akk. -am (Rückgriff auf A) |
| locus m | o-Dekl. Akk. -um (Rückgriff auf A) |
| exspectāre | a-Konjugation, mit Akk. (kein Dativ nötig) |
| explicāre | a-Konjugation, mit Akk. (kein Dativ nötig) |

Ausgeschlossen [Ableitung]: alle L6-Wörter, die Dativ, Ablativ oder kons. Konjugation brauchen (dare, appropinquāre, occurrere, fugere, relinquere, agere, mittere, resistere, posse).

**Ablauf (eine Sitzung, etwa 21 Minuten) [Ableitung/Einschätzung]:**

| Teil | Inhalt | Form | Prüfung | Min. |
|---|---|---|---|---|
| T0 | Päckchen T-P1 mit den 6 Wörtern (`Z-B1-L06-W`, Teilmenge): Karteikarte, 1 Abfrage je Wort | A19, A11 | ohne | 6 |
| T1 | Erkennen ohne Hilfe: 4 Sätze, „Markiere Subjekt und Objekt“; darunter 1 Satz mit forum (Nom./Akk. nur aus dem Kontext), 1 mit ōrātōrem, 1 mit umgestellter Wortstellung (Objekt vorn, wie Katalog Nr. 13) | A08 | ohne | 4 |
| T2 | Entscheiden: 2 Sätze aus deutschen Bausteinen setzen | A09 | ohne | 3 |
| T3 | **Freie Übersetzung**: Mini-Text aus 4 Sätzen (je 5 bis 7 Wörter, [Einschätzung]), satzweise in Eingabefeldern; ein Satz mit Personalendung 1./2. Person, einer mit Neutrum, einer mit -or-Substantiv im Akk., einer mit umgestellter Wortstellung | A13 (je Satz A12) | **Modell** (Luna, nur richtig/falsch + Fehlerart aus fester Liste) | 6 |
| T4 | Rückblick: „Welcher Satz war am schwersten?“, Selbsteinschätzung | A01 | ohne | 2 |

**Regeln [Annahme-G]:** bestanden, wenn T1 mindestens 3 von 4 und T3 mindestens 3 von 4 Sätzen ohne Fehler im geübten Punkt (Setzung wie Station 7, konzept.md). Hilfe erst nach dem ersten Versuch (Tipp vor Lösung, Fakt: Lernregel Regel 4). Bei Nichtbestehen keine Sperre, sondern Fehlerdiagnose (konzept.md): Merkmal zeigen, zweiter Versuch; Rückverweis auf die Quell-Schritte `G-B1-L03-G2F`, `G-B1-L05-G1F`.

**Fehlerliste für das Modell (feste Liste, [Ableitung] aus Katalog und konzept.md):** Rollen vertauscht (Subjekt/Objekt); Kasus der Endung falsch; Person/Numerus falsch; Vokabel falsch; Wort ausgelassen; sonstiger Fehler. Der Hinweistext je Fehlerart kommt aus dem Katalog, nicht vom Modell.

**Platzhalter-Beispiel [eigen, ungeprüft, nur Struktur]:** T3 Satz 4 hat die Form [Objekt Akk.] [Subjekt Nom.] [Prädikat 3. Sg.]; als geprüfte Vorlage dient das Buchbeispiel „Scintilla amīcum vocat.“ (`G-B1-L03-G2S`, Zeichen genau aus lernziele.json), das aber für die Transferaufgabe selbst zu bekannt ist. Die Transfersätze selbst sind noch nicht geschrieben (Abschnitt 4).

**Was die Aufgabe misst und was nicht [Einschätzung]:** Sie misst Übertragung auf neue Wörter in derselben Konstruktion (nahe Transfer). Sie misst nicht Übertragung auf neue Konstruktionen; dafür wäre ein Satz mit Dativ oder Präposition nötig, der aber den Stoff L6 selbst voraussetzt. Der Wert des Probelaufs: erste echte Kinderantworten für Modell und Fehlerkatalog (entscheidungen.md Versuch 9).

**Zahl freier Sätze im Ausschnitt [Ableitung]:** A5 2, B1 1, T3 4, dazu bis zu 2 in Wiederholungen = 7 bis 9 verschiedene Sätze, also 14 bis 18 Kinderantworten beider Kinder. Der Wunsch aus entscheidungen.md (10 bis 15 Sätze) wird knapp erreicht; mit 2 weiteren freien Sätzen in A4 und B2 ergäben sich 11.

---

## 4. Was für den Bau fehlt

**4.1 Vorgänger-Kennungen [Fakt + Ableitung].** Im Feld `verweist_auf` haben nur 1 von 5 Ausschnitt-Schritten feste Nummern (konzept.md: 12 von 205 insgesamt). Aus dem Freitext leite ich ab (nicht im Bestand, zu prüfen):

| Schritt | Vorgänger (abgeleitet) | im Feld |
|---|---|---|
| `G-B1-L03-G1F` | `G-B1-L01-G3Fa`, `G-B1-L02-G3F` | nein |
| `G-B1-L03-G2F` | `G-B1-L01-G2F`, `G-B1-L01-G4F` | nein |
| `G-B1-L03-G2S` | `G-B1-L03-G2F`, `G-B1-L01-G3S` | nein |
| `G-B1-L05-G1F` | `G-B1-L01-G2F`, `G-B1-L03-G2F` (Fakt), dazu `G-B1-L03-G2S` (Ableitung, wegen Station 4 und 7) | ja, 2 von 3 |
| `G-B1-L05-G2F` | `G-B1-L01-G3Fb`, `G-B1-L03-G1F` | nein |

Die Vorgänger **außerhalb des Ausschnitts** (`G-B1-L01-G1F`, `-G2F`, `-G4F`, `-G3Fa`, `-G3Fb`, `-G3S`, `G-B1-L02-G3F`: 7 Schritte; dazu L1-/L2-Wörter, 52 Einträge) haben im Ausschnitt weder Aufgaben noch Rückschritt-Ziel. Station 0 würde sie nur als Fragen prüfen können; der vorgesehene Rückschritt „zurück zu Station 4 des Vorgängers“ (konzept.md) hat dort kein Ziel (zu klären in Entscheidung 1).

**4.2 Fehlerkatalog [Fakt].** Von den 5 Ausschnitt-Schritten hat nur `G-B1-L03-G2S` einen Eintrag der „trennenden Aufgabe“ (Nr. 13). Es fehlen etwa 2 bis 3 Fehlerarten je Schritt für `G-B1-L03-G1F`, `G-B1-L03-G2F`, `G-B1-L05-G1F`, `G-B1-L05-G2F`, also etwa 8 bis 12 Einträge [Einschätzung]; als Entwurf bietet muster_akkusativ.md zwei Vermutungen für `G-B1-L05-G1F`, aber ohne Prüfung (Vermutung, nicht Katalog). Ohne Katalog fällt konzept.md auf den allgemeinen Fehlertyp zurück (Form, Satzbau, Zeit, Wortschatz).

**4.3 Eigene Sätze.** Keiner der 30 Versuchssätze (`saetze_v2.json`) liegt innerhalb der Stoffgrenze (Beispiele enthalten schon Dativ, Ablativ, Präpositionen, z. B. S1-01, S1-04; [Fakt, nur sichtgeprüft]) und das Buch liefert im Bestand je Schritt nur 1 bis 3 Beispielsätze (L3 G2S: 2, L5 G2S: 3, L5 G1F: nur eine Form; Fakt, lernziele.json). Bedarf [Einschätzung, ±50 %]:

| Teil | Rechnung | Sätze |
|---|---|---|
| Runden mit Satzaufgaben | 10 Runden, je etwa 18 Sätze (muster_akkusativ.md: Stationen 0, 1, 3, 4, 5, 6, 7 zusammen etwa 18 bis 20) | 180 |
| Station 8, neu verpackt | etwa ein Drittel zusätzlich | 60 |
| Transfer `TA-B1-L06-01` | T1 4 + T2 2 + T3 4 = 10, dazu eine Parallelfassung für die spätere Wiederholung = 20 | 20 |
| **Summe** | | **etwa 260, Spannweite 180 bis 300** |

Davon A09-Sätze (Bausteine mit Störbausteinen) etwa 30; bei 14 bis 23 Minuten Handarbeit je Satz [Fakt, bausteine.md; Annahme beim Erzeuger] sind das 7 bis 11 Stunden. Formenaufgaben (A07, A06) brauchen keine eigenen Sätze, wenn die Formentabellen vollständig sind (4.4). Jeder eigene Satz: Kennzeichen „eigen, ungeprüft“, dann Pipeline laut LIESMICH (Autor, Skript gegen Wortstoff bis L3/L5/L6 ohne L4, blindes Lösen, ChatGPT).

**4.4 Formen und Wörter [Fakt + Ableitung].**
- Bestand-Tabellen des Schritts `G-B1-L05-G1F`: nur 2 Zeilen (Nom./Akk. der kons. Deklination) und ein Beispiel (mercātōr-em). Für die sieben -or-Nomen (mercātor, senātor, gladiātor, fūr, clāmor, amor, dolor) und ōrātor fehlen 8 × 4 = **32 Formen** (Nom./Akk. Sg./Pl.), muster_akkusativ.md bestätigt: „stehen nicht in dessen Formentabelle“. Sie folgen der Regel, sind aber **eigen, ungeprüft** und müssen per Skript erzeugt und von ChatGPT freigegeben werden (Längenzeichen ōr/or in der Stammform, am Druck zu prüfen).
- Formen der a-/o-Nomen für G2F: aus den Tabellen des Schritts (a-/o-Deklination, 2 Zeilen je Gruppe) und lemmata.json; die Nomen aus L1 bis L3 (16 Substantive) brauchen eine Formenzeile je Lemma, die im Bestand nicht je Lemma, sondern als Paradigma steht [Ableitung, nicht je Lemma gezählt].
- Personalformen 1./2. Person für 10 regelmäßige Verben aus L3 (ohne quaesō/quaesumus; 10 × 4 = 40 Formen; Tabelle im Bestand nur für monēre, audīre, vocāre).
- esse-Formen: Tabelle im Schritt vorhanden (3 Zeilen), `Z-B1-L05-G2F-1` ist damit vollständig prüfbar [Fakt].
- Druckprüfliste F8/F9 enthält für L3, L5, L6 keine offenen Stellen (nur `G-B1-L04-G2F`) [Fakt].

**4.5 Weitere Lücken [Ableitung].**
- Station-0-Fragen: je Schritt 3 Fragen, für 5 Schritte 15 Fragen, davon die zum L1/L2-Vorwissen (7 Vorgänger-Schritte) ohne Aufgabenvorrat.
- Wortnachweis (A10) und Wortschatz-Bild für die Päckchen: teilautomatisch aus lemmata.json; Merkhilfen (Lernregel Regel 5) für die 53 Einträge: etwa 10 bis 15 schwere Wörter brauchen ein Merkbild [Einschätzung, Anzahl nicht gezählt].
- `G-B1-L05-G2S` (esse als Voll-/Hilfsverb, Teilkarten 3) fehlt im Ausschnitt, weil sein Vorgänger `G-B1-L02-G+S` (Apposition) fehlt. Folge: `Z-B1-L05-G2S-3` (est/sunt, im Buch nur durch K-Übungen geübt) bleibt offen.
- Liste der erlaubten deutschen Wiedergaben (A11) für 53 Wörter: nur die Buchbedeutungen liegen vor (Fakt); Zusatzwiedergaben erst nach dem Probelauf (Knopf „war doch richtig“).
- Das Modell braucht je freiem Satz (9 Sätze): Musterlösung(en), Wortnachweis und Fehlerrubrik (katalog.md A12); bisher nicht vorhanden. Ob Fehlerart und Hinweis des Modells stimmen, ist nicht ausgewertet [Fakt, modelltest_ergebnis.md]; hier nur richtig/falsch verwenden und die Fehlerart im Probelauf von Hand gegenprüfen [Einschätzung].
- Offline: freie Sätze werden gespeichert und nachträglich bewertet (entscheidungen.md E5); für den Probelauf nicht nötig [Einschätzung].

---

## 5. Offene Entscheidungen für den Projektleiter (höchstens 5)

1. **Vorlauf L1 und L2?** Die Kinder haben kein Latein [Fakt]. L3 und L5 setzen sieben Schritte aus L1/L2 (4.1) und 52 Wörter voraus [Ableitung, 4.1]. **Empfehlung:** Ja, ein Kurz-Vorlauf („Block V“): nur die 7 Schritte mit Stationen 2, 4, 6 (Regel, Erkennen, Bilden; Formen automatisch), die 52 Wörter als Päckchen; etwa 3 Sitzungen, etwa 20 eigene Sätze. Er liefert zugleich die Rückschritt-Ziele für Station 0. Ohne Vorlauf kann der Probelauf die Station-0-Schleife nicht prüfen und Fehler in A lassen sich nicht von fehlendem Vorwissen trennen.
2. **L4 überspringen?** L5 enthält drei Verben der kons. Konjugation (incipere, effugere, claudere). **Empfehlung:** L4 bleibt außerhalb, die drei Verben nur als Karteikarte (nicht im Satz); dann hat der Ausschnitt eine klare Stoffgrenze (L1 bis L3 und L5 ohne kons. Verben) und wird kleiner (kein `G-B1-L04-G1F`, `G-B1-L04-G2F` mit offener Druckprüfung). Nachholen mit dem Ausbau.
3. **Wo darf das Modell eingesetzt werden?** **Empfehlung:** Nur an drei Stellen: `G-B1-L03-G2S` Station 7 (2 Sätze), `G-B1-L05-G1F` Runde 1 Station 7 (1 Satz) und Transfer T3 (4 Sätze); überall sonst A09 oder S-Formen. Das sind 7 Anfragen je Kind, 14 Kinderantworten insgesamt plus Wiederholungen; Kosten unter 0,001 $.
4. **Wer schreibt die rund 260 Sätze und wie wird geprüft?** **Empfehlung:** Autor-Helfer schreibt in drei Paketen (A: 100, B: 100, Transfer + Reserve: 60), je Paket Skript (Wortstoff, Konstruktion) → blindes Lösen → ChatGPT-Paket mit 20 bis 40 Aufgaben (LIESMICH Abschnitt 14.12.). Vorab die 32 Formen und 4.2 des Fehlerkatalogs prüfen lassen, damit die Sätze darauf bauen. Den Probelauf beginnen, sobald nur A fertig ist (A1 bis A5), nicht erst bei allem.
5. **Transfer vor oder nach den L6-Grammatikschritten?** **Empfehlung:** vor `G-B1-L06-G1F` (Dativ), damit die Aufgabe wirklich nur A und B prüft und die Kinder keine Dativformen kennen müssen. Danach darf der Probelauf in L6 weiterlaufen (Dativ, `Z-B1-L06-G1S-2`), der dann Einblick in einen zweiten Schritt mit freier Übersetzung gibt (Katalog Nr. 14 vorhanden).
