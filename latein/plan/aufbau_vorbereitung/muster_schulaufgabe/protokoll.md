# Protokoll – Muster-Schulaufgabe Klasse 6, Stoff bis Lektion 10

Stand 13.12.2026. Alle Dateien liegen in /home/claude/ergebnisse/muster_schulaufgabe/. Maßgebliche Dateien (bestand/, plan/) wurden nur gelesen.

## 1. Vorgehen
1. Gelesen: bayern_vorgaben.md, bayern_amtlich.md, lj1.md, niveau_je_lektion.md; ausgewertet: lemmata.json (Lektion der ersten Einführung je Lemma), lernziele.json (Grammatikschritte L1 bis L10), einfuehrungen.json (Sachthemen), lesetexte.json (Personen).
2. Befund zum Stoff: Bis Lektion 10 gibt es **keine Adjektive** (Einführung L11), kein Perfekt, keinen AcI, keinen Plural-Genitiv-Schwerpunkt. Der Text enthält deshalb nur Substantive, Verben, Pronomen, Adverbien, Präpositionen, Konjunktionen.
3. Teil A und Teil B selbst verfasst, ohne Abschrift. Einschränkung: lesetexte.json enthält nur Zusammenfassungen, keinen Volltext; ein Wortlautvergleich mit den Buchtexten war deshalb nicht möglich. Die Motive liegen nah am Buch (L5 Theater, L6 Diebstahl auf dem Forum, L9 Verbrecherjagd), die Handlung und alle Sätze sind eigen formuliert; die Prüferin/der Prüfer sollte gegen den Buchtext gegenlesen.
4. Skript bau/pruefe.py (`python3 -I`): Wortform -> Lemma -> Lektion (Tabelle unten), Wortzählung, 2. Durchgang der Formenprüfung. Skript bau/schreibe.py erzeugt nachweis.json.

## 2. Zahlen (Skript)
| Größe | Teil A | Teil B |
|---|---|---|
| Wörter | 60 | 27 |
| Sätze | 8 (Wörter je Satz: 9, 6, 4, 9, 10, 8, 6, 8) | 4 |
| längster Satz | 10 Wörter | 11 |
| Mittel Wörter je Satz | 7.5 | - |
| verschiedene Lemmata | 32 | - |
| höchste Lektion im Text | 10 | 10 |
| Vokabelangaben | 1 (mox) | 0 |
| Eigennamen (Tokens) | 9 (Marcus, Quintus; beide Personen der Lektionen 1 bis 10) | 0 |
| nicht nachweisbare Wörter | 0 (außer der Angabe mox) | 0 |

Neue Lemmata nach Einführungslektion (Teil A): L1: 5, L2: 4, L3: 4, L4: 2, L5: 5, L6: 2, L7: 2, L8: 1, L9: 6, L10: 1.
Wortzählung: jedes lateinische Wort ein Wort (et, nam, sed mitgezählt; Satzzeichen nicht; Eigennamen mitgezählt). Alle Wörter von Teil B sind ebenfalls bis L10 nachgewiesen (nachweis.json, wortnachweis_teil_b).

## 3. Grammatikprüfung (zwei Durchgänge)
- 1. Durchgang: von Hand, Satzanalyse je Satz (nachweis.json, satzanalysen: Satzart, Subjekt, Prädikat, Objekte, Adverbiale, Stolpersteine, Lernziel der Lektion).
- 2. Durchgang: maschinell (Form = Stamm + Endung, Subjekt-Prädikat-Zahl, Rektion Präposition/Verb). Ergebnis am Ende: 0 Auffälligkeiten. **Der 2. Durchgang hat einen Fehler des 1. Durchgangs gefunden** (Längezeichen Infinitiv spectā-re: erst „specta-re“ notiert), behoben.
- Grenze: Der 2. Durchgang prüft nur die Regeln, die ich ihm vorgegeben habe; er ersetzt keine unabhängige Prüfung (dafür geht der Entwurf an den zweiten Prüfer).
- Grammatik im Text, jeweils mit Einführungslektion: Präsens 3. Sg./Pl. (L1/L2), 1. Sg. (L3), Imperativ (L2), Vokativ (L2), Akkusativobjekt (L3), Dativobjekt (L6), Genitiv als Attribut (L7), Ablativ des Mittels in der Wendung honōre afficere (L8), cum und in + Abl., per + Akk. (L9), Personalpronomen ego/tū und is (L10), cupere + Infinitiv (L4), Negation nōn iam (L5).
- Nicht im Text: Adjektive (erst L11), Perfekt, Imperfekt, AcI (jeweils später), Nominativ/Akkusativ Plural nur in Teil B (servī, servīs), Genitiv Plural nicht.

## 4. Vergleich mit lj1.md
| Merkmal | Muster lj1.md | dieser Entwurf |
|---|---|---|
| Wörter Übersetzung | amtlich ca. 60 (Schulseiten); lj1: 45 bis 83, Mittel ca. 70; Pontes 62 | 60 |
| Sätze | ca. 6 bis 20 (3414: 6; Pontes ca. 8) | 8 |
| längster Satz | ca. 5 bis 17 (3414: 14; Pontes ca. 12; catlux 17) | 10 (unteres Mittelfeld) |
| Angaben | 0 bis 7, Mittel ca. 4 | 1 (weniger, siehe Zweifel) |
| deutsche Überschrift + Einleitung + Wortzahl | ja (amtliche Musterschulaufgabe L1) | ja |
| Teil B | 12 BE (WGG Selb), Sprache höchstens 1/3 | 12 BE, Sprache 4 BE (1/3), Text 4, Kultur 4 |
| Formate Teil B | ISB: ca. 75 % Ankreuzen/Zuordnen/Unterstreichen, ca. 20 % Lücke | 6 von 7 Aufgaben Ankreuzen/Zuordnen/Markieren, 1 Kurzantwort, keine Lücke |
| Latein schreiben | höchstens 1 bis 3 Aufgaben, nur Einzelformen | 0 Aufgaben |
| Aufgabenzahl | ISB-Test: 20 Aufgaben je 45 BE | 7 Aufgaben (8 Teilnummern 2a bis 6c) je 12 BE |
Zum Vergleich mit dem Buch: Der Hauptlesetext L10 hat laut niveau_je_lektion 184 Wörter, 22 Sätze, 8,4 Wörter je Satz, längster Satz 17; L8/L9: 9 bzw. 12. Der Entwurf (7,5 Wörter je Satz, längster Satz 10) liegt im Bereich von L8/L9 und unter L10.

## 5. Selbstkontrolle: eigene Zweifel
**Latein**
1. *is* in Satz 3 ist auf den Dieb bezogen; ein Kind könnte *Quīntus* als Bezug lesen. Lösung lässt „er/dieser/der Dieb“ zu. Zweifelsfall für den Prüfer.
2. *pecūniam senātōris abdit* heißt wörtlich „versteckt das Geld des Senators“; dass es Diebstahl ist, ergibt sich nur aus Satz 2 und der Überschrift. Wortschatz für „stehlen“ gibt es bis L10 nicht.
3. *vocā* (Satz 4) im Sinn „ruf den Senator (herbei)“ ist lateinisch richtig, aber gesprochen unscharf. Das Wort *monēre* (warnen) wurde bewusst vermieden, da das Buch nur „ermahnen, erinnern“ angibt.
4. *spectāre cupit* ohne Objekt (Satz 5) und *audit* ohne Objekt: klassisch möglich, im Buch nicht eigens geübt.
5. *honōre afficit* (L8-Wendung) in Satz 8 ist der schwerste Punkt; ein Kind, das die Wendung nicht gelernt hat, scheitert hier. Keine Angabe gegeben, weil die Wendung im Stoff liegt.
6. Satz 1: *fābulam spectant* mit *in theātrō*: „Theaterstück ansehen“ ist die passende Lesart; „Geschichte“ ist Buchbedeutung und wird als zulässig geführt, passt aber schlechter.
7. Teil B Satz 3: *servīs* ist Dativ oder Ablativ Plural (gleiche Form). Aufgabe 3 verlangt „Dativobjekt“; die Entscheidung folgt aus *dare*. Für Anfänger anspruchsvoll, aber lösbar.
8. *Bene agitis* („ihr spielt gut“): *agere* wird im Buch mit „fābulam agere“ gelehrt; hier steht es absolut, bleibt aber verständlich.
9. *petunt* in Satz 4: *petere* hat im Buch mehrere Bedeutungen (u. a. „angreifen“); mit *lībertātem* ist „streben nach“ gemeint.
10. Längezeichen: nach dem Bestand gesetzt (Lemma-Grundformen); die Formen selbst (z. B. *senātōre*, *honōre*, *lībertātem*) sind regelmäßig gebildet, aber nicht einzeln gegen den gedruckten Text geprüft.

**Niveau**
11. Teil A hat **keinen Plural** und nur Präsens; Teil A deckt die Grammatik bis L10 also nicht breit ab (kein Nom./Akk. Plural, kein Genitiv Plural, keine Zahlen). Plural ist nur in Teil B (Aufgabe 3 und Textform).
12. Nur 1 Angabe (lj1: Mittel ca. 4). Weitere Angaben würden nur durch Wörter jenseits von L10 nötig, das wollte ich vermeiden.
13. Wortwiederholungen: *senātor* 6 Mal, *fūr* 5 Mal, *Quīntus* 5 Mal. Das macht den Text leichter, der Wortschatz-Umfang ist mit 32 Lemmata moderat.
14. Die Satzlänge (längster Satz 10) ist niedriger als der L10-Lesetext (17); echte Klassenarbeiten sind eher an Lektionstexten ausgerichtet. Eine Entscheidung des Auftraggebers: eher L8/L9-Niveau (Entwurf) oder L10 (längere Sätze).
15. Zeit: 45 Minuten für 60 Wörter + 12 BE wurde nicht erprobt (Annahme: A 30, B 15 Minuten).

**Sachwissen**
16. Aussagen in Teil B Aufgabe 6 und 7: Masken im Theater, Kolosseum = Amphitheater, keine staatlichen Schulen, libertus = Freigelassener sind Standardwissen und stehen so im Bestand (einfuehrungen.json: L3, L5, L8, L10). Unsicherer Punkt: „häufig Masken“. Meines Wissens spielten Mimen ohne Masken und die Maskenpraxis in der frühen Zeit ist nicht sicher; das Wort „häufig“ soll das abfangen, bleibt aber vom Prüfer zu prüfen. Fällt die Aussage durch, ersetzen durch „Das Kolosseum war ein Amphitheater.“ (sicher).
17. Schulaussage (Aufgabe 6c) ist vereinfacht („keine staatlichen Schulen“); der Bestand sagt dasselbe.
18. Teil B ist **kein im Unterricht übersetzter Lektionstext**. In der Schule wäre es ein übersetzter Lektionstext; in der App ein Text, den das Kind vorher in der App gelesen hat. Die Kopfzeile im Kindertext sagt das so.

**Bewertung (nicht amtlich)**
19. Fehlerarten, ganze/halbe Fehler, Wiederholungsfehler, Fehlersprung 2,5, Notenschlüssel B, x,5-Regel: alle Vorschlag. Amtlich nur die Zweiteilung, 3:1 und der zweite Text; Schulseiten für 60 Wörter, 12 BE, Sprung 2,5 bis 4,5.
20. Notenschlüssel B: Note 4 ab 5 BE (41,7 %) liegt am unteren Rand der Spanne bei Prien und unter der Selb-Rechnung (10,5 BE für Note 1); mit ganzen BE nicht exakt vergleichbar.
21. Aufgabe 7 (Kurzantwort): Auswertung per Wortliste; Antworten wie „Sklave a. D.“ muss ein Mensch entscheiden.

## 6. Wortnachweis Teil A (Auszug aus nachweis.json)
| Satz | Form | Lemma | Lektion | Bestimmung |
|---|---|---|---|---|
| 1 | Mārcus | (Eigenname) | - | Nom. Sg. m, Subjekt |
| 1 | et | et | 1 | Konjunktion |
| 1 | Quīntus | (Eigenname) | - | Nom. Sg. m, Subjekt |
| 1 | cum | cum | 9 | Praep. + Abl. |
| 1 | senātōre | senātor | 5 | Abl. Sg. m (kons. Dekl.) |
| 1 | in | in | 9 | Praep. + Abl. (wo?) |
| 1 | theātrō | theātrum | 5 | Abl. Sg. n (o-Dekl.) |
| 1 | fābulam | fābula | 3 | Akk. Sg. f (a-Dekl.) |
| 1 | spectant | spectāre | 3 | 3. Pl. Präs. Akt. (a-Konj.) |
| 2 | Subitō | subitō | 2 | Adverb |
| 2 | Quīntus | (Eigenname) | - | Nom. Sg. m, Subjekt |
| 2 | in | in | 9 | Praep. + Abl. (wo?) |
| 2 | turbā | turba | 5 | Abl. Sg. f (a-Dekl.) |
| 2 | fūrem | fūr | 5 | Akk. Sg. m (kons. Dekl.) |
| 2 | videt | vidēre | 5 | 3. Sg. Präs. Akt. (e-Konj.) |
| 3 | Is | is | 10 | Nom. Sg. m (Pronomen is, ea, id), als Personalpronomen 'er' |
| 3 | pecūniam | pecūnia | 9 | Akk. Sg. f (a-Dekl.) |
| 3 | senātōris | senātor | 5 | Gen. Sg. m (kons. Dekl.) |
| 3 | abdit | abdere | 9 | 3. Sg. Präs. Akt. (kons. Konj.) |
| 4 | Quīntus | (Eigenname) | - | Nom. Sg. m, Subjekt |
| 4 | clāmat | clāmāre | 1 | 3. Sg. Präs. Akt. (a-Konj.) |
| 4 | Mārce | (Eigenname) | - | Vok. Sg. m (-us -> -e) |
| 4 | ego | ego | 3 | Personalpronomen 1. Sg. Nom. |
| 4 | fūrem | fūr | 5 | Akk. Sg. m |
| 4 | comprehendō | comprehendere | 7 | 1. Sg. Präs. Akt. (kons. Konj.) |
| 4 | tū | tū | 3 | Personalpronomen 2. Sg. Nom. |
| 4 | senātōrem | senātor | 5 | Akk. Sg. m |
| 4 | vocā | vocāre | 2 | Imperativ Sg. (a-Konj.) |
| 5 | Mārcus | (Eigenname) | - | Nom. Sg. m, Subjekt |
| 5 | senātōrem | senātor | 5 | Akk. Sg. m |
| 5 | vocat | vocāre | 2 | 3. Sg. Präs. Akt. (a-Konj.) |
| 5 | sed | sed | 1 | Konjunktion |
| 5 | senātor | senātor | 5 | Nom. Sg. m, Subjekt |
| 5 | nōn | nōn | 1 | Negation |
| 5 | audit | audīre | 2 | 3. Sg. Präs. Akt. (i-Konj.) |
| 5 | nam | nam | 1 | Konjunktion |
| 5 | spectāre | spectāre | 3 | Infinitiv Präs. Akt. |
| 5 | cupit | cupere | 4 | 3. Sg. Präs. Akt. (kons. Konj. mit i-Erw.) |
| 6 | Mox | mox | - | Adverb (Angabe) |
| 6 | Quīntus | (Eigenname) | - | Nom. Sg. m, Subjekt |
| 6 | per | per | 9 | Praep. + Akk. |
| 6 | turbam | turba | 5 | Akk. Sg. f |
| 6 | currit | currere | 9 | 3. Sg. Präs. Akt. (kons. Konj.) |
| 6 | et | et | 1 | Konjunktion |
| 6 | fūrem | fūr | 5 | Akk. Sg. m |
| 6 | comprehendit | comprehendere | 7 | 3. Sg. Präs. Akt. |
| 7 | Fūr | fūr | 5 | Nom. Sg. m, Subjekt |
| 7 | nōn | nōn | 1 | Negation |
| 7 | iam | iam | 2 | Adverb |
| 7 | resistit | resistere | 6 | 3. Sg. Präs. Akt. (kons. Konj.) |
| 7 | et | et | 1 | Konjunktion |
| 7 | timet | timēre | 4 | 3. Sg. Präs. Akt. (e-Konj.) |
| 8 | Quīntus | (Eigenname) | - | Nom. Sg. m, Subjekt |
| 8 | pecūniam | pecūnia | 9 | Akk. Sg. f |
| 8 | senātōrī | senātor | 5 | Dat. Sg. m (kons. Dekl.) |
| 8 | dat | dare | 6 | 3. Sg. Präs. Akt. |
| 8 | senātor | senātor | 5 | Nom. Sg. m, Subjekt |
| 8 | Quīntum | (Eigenname) | - | Akk. Sg. m |
| 8 | honōre | honor | 7 | Abl. Sg. m (kons. Dekl.) |
| 8 | afficit | afficere | 8 | 3. Sg. Präs. Akt. (kons. Konj. mit i-Erw.) |

Eigennamen: Marcus und Quintus (Lesetexte L1 bis L10, lesetexte.json, Feld personen). Vokabelangabe: mox (nicht im Bestand bis L10).
