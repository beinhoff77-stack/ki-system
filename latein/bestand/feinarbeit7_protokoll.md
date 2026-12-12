# Feinarbeit 7, Teil A – Protokoll (12.12.2026)

Grundlage: bestand/streitfaelle_runde7.md (Druckbild, zwei Anläufe, alle "hoch"). Skripte: skripte/feinarbeit7/a_quellen.py, b_lesetexte.py, diff_v4_v5.py; Bau skripte/bestand_v5/. Sicherungen: Quelldateien und fuer_gpt-Dateien als *.vor_feinarbeit7 daneben; bisherige Bestand-Dateien in bestand/alt_v4/.

## 1. Änderungen in Quelldateien (Grammatik) und fuer_gpt-Kopien

| Datei | Kennung | Feld | alt | neu | Beleg |
|---|---|---|---|---|---|
| band1/grammatik/band1_grammatik_L01-12_neu.json | G-B1-L12-G2F (L12 G2 F) | regel | filius Cicerōnis | fīlius Cicerōnis | EA-034, S.207: "fīlius Cicerōnis" ×2 Anläufe, sicher |
| band1/grammatik/band1_grammatik_L01-12_neu.json | G-B1-L12-G2F (L12 G2 F) | formen[1].zeilen[0][1] | filius Cicerōnis | fīlius Cicerōnis | EA-034, S.207: "fīlius Cicerōnis" ×2 Anläufe, sicher \| ganzes Feld vorher: filius Cicerōnis – Ciceros Sohn/der Sohn des Cicero |
| band1/grammatik/band1_grammatik_L01-12_neu.json | G-B1-L12-G2F (L12 G2 F) | buchbeispiele_kurz[0].lat | filius Cicerōnis | fīlius Cicerōnis | EA-034, S.207: "fīlius Cicerōnis" ×2 Anläufe, sicher \| ganzes Feld vorher: filius Cicerōnis |
| band1/grammatik/band1_grammatik_L13-24_neu.json | G-B1-L15-G2F (L15 G2 F) | buchbeispiele_kurz[0].lat | vidēō → vīdī | videō → vīdī | EA-024/W4, S.212: "vide-ō → vīd-ī", e ohne Makron, sicher \| ganzes Feld vorher: vidēō → vīdī |
| band1/grammatik/band1_grammatik_L13-24_neu.json | G-B1-L17-G2S (L17 G2 S) | buchbeispiele_kurz[1].lat | Prōmētheō magnus animus est. | Prōmētheō māgnus animus est. | EA-023, S.217: "Prōmētheō māgnus animus est.", sicher \| ganzes Feld vorher: Prōmētheō magnus animus est. |
| band1/grammatik/band1_grammatik_L13-24_neu.json | G-B1-L19-G2F (L19 G2 F) | formen[0].zeilen[1][1] | ūnius | ūnīus | EA-013, S.222: ūnīus ×3 (Gen. m/f/n), sicher \| ganzes Feld vorher: ūnius |
| band1/grammatik/band1_grammatik_L13-24_neu.json | G-B1-L19-G2F (L19 G2 F) | formen[0].zeilen[1][2] | ūnius | ūnīus | EA-013, S.222: ūnīus ×3 (Gen. m/f/n), sicher \| ganzes Feld vorher: ūnius |
| band1/grammatik/band1_grammatik_L13-24_neu.json | G-B1-L19-G2F (L19 G2 F) | formen[0].zeilen[1][3] | ūnius | ūnīus | EA-013, S.222: ūnīus ×3 (Gen. m/f/n), sicher \| ganzes Feld vorher: ūnius |
| band1/grammatik/band1_grammatik_L13-24_neu.json | G-B1-L17-G2S (L17 G2 S) | unsicher (Bemerkung) | Beispiel im Buch: 'Promētheō māgnus animus est.'; Längenzeichen von 'magnus' in der Vorlage nicht sicher. | Beispiel im Buch: 'Promētheō māgnus animus est.'; Längenzeichen von 'magnus' in der Vorlage nicht sicher. Runde 7 (S.217, Druckbild, zwei Anläufe): māgnus bestätigt, Längenzeichen sicher. | EA-023: Vermerk "nicht sicher" überholt |
| band3/grammatik/band3_grammatik_L51-59_A.json | G-B3-L54-G3S (L54 G3 S) | buchbeispiele_kurz[0].lat | Ovidius ignōrat, | Ovidius īgnōrat, | EA-036, S.144: īgnōrat, īgnōrāvit (Vokal vor gn lang), sicher \| ganzes Feld vorher: Ovidius ignōrat, num Rōmam reditūrus sit. |
| band3/grammatik/band3_grammatik_L51-59_A.json | G-B3-L54-G3S (L54 G3 S) | buchbeispiele_kurz[1].lat | Ovidius ignōrāvit, | Ovidius īgnōrāvit, | EA-036, S.144: īgnōrat, īgnōrāvit (Vokal vor gn lang), sicher \| ganzes Feld vorher: Ovidius ignōrāvit, num Rōmam reditūrus esset. |
| band3/grammatik/band3_grammatik_L51-59_A.json | G-B3-L53-GS-F (L53 G S/F) | seite | 140 | 141 | EA-057, S.141 (S.140 ist Lektion 52, Ablativ des Vergleichs); PFA-Abschnitt steht auf S.141, sicher |
| band3/grammatik/band3_grammatik_L51-59_A.json | G-B3-L53-GS-F (L53 G S/F) | unsicher (Bemerkung) | Im Buch zwei Überschriften mit Kennung G (S) 'Partizip Futur Aktiv (Partizip der Nachzeitigkeit)' und G (F) 'Bildung des PFA'; hier in einem Eintrag 'G S/F' wie im Inhaltsverzeichnis. Das PPP bei vocā | Im Buch zwei Überschriften mit Kennung G (S) 'Partizip Futur Aktiv (Partizip der Nachzeitigkeit)' und G (F) 'Bildung des PFA'; hier in einem Eintrag 'G S/F' wie im Inhaltsverzeichnis. Das PPP bei vocāt-ūrus: im Buch ohne Längenzeichen bei fut-ūrus. Runde 7 (Druckbild S.141, zwei Anläufe): Kennungen  | EA-057: Abweichung der gedruckten Kennung festgehalten, Kennung selbst nicht geändert |
| band3/grammatik/band3_grammatik_L51-59_A.json | G-B3-L51-G1F (L51 G1 F, Superlativtabelle) | seite_bis (neues Feld) | None | 137 | Opt. Zeile Runde 7: Tabelle läuft über S.136 (Sg. Nom–Dat) auf S.137; seite bleibt 136 (Zahl, Schema), Zusatzfeld seite_bis |
| band3/grammatik/band3_grammatik_L60-68_A.json | G-B3-L60-G1F (L60 G1 F) | formen[0].zeilen[3][0] | cōnfidere, cōnfidō | cōnfīdere, cōnfīdō | EA-041/W2/W3, S.155: cōnfīdere, cōnfīdō; revertī, sicher \| ganzes Feld vorher: cōnfidere, cōnfidō |
| band3/grammatik/band3_grammatik_L60-68_A.json | G-B3-L60-G1F (L60 G1 F) | kann[1].text | cōnfidere und revertī | cōnfīdere und revertī | EA-041/W2/W3, S.155: cōnfīdere, cōnfīdō; revertī, sicher |
| band3/grammatik/band3_grammatik_L60-68_A.json | G-B3-L60-G1F (L60 G1 F) | regel | reverti = | revertī = | EA-041/W2/W3, S.155: cōnfīdere, cōnfīdō; revertī, sicher |
| band3/grammatik/band3_grammatik_L60-68_A.json | G-B3-L60-G2F (L60 G2 F) | buchbeispiele_kurz[2].lat | nē supplicīō afficiantur | nē suppliciō afficiantur | EA-046, S.156: suppliciō (i kurz, ō lang), sicher \| ganzes Feld vorher: Quīdam timent, nē supplicīō afficiantur. |
| band3/grammatik/band3_grammatik_L60-68_A.json | G-B3-L66-G2S (L66 G2 S) | regel | Dignus est, quī | Dīgnus est, quī | EA-054/W1, S.168: Dīgnus est, quī; Dīgnī sunt (Kasten), sicher |
| band3/grammatik/band3_grammatik_L60-68_A.json | G-B3-L66-G2S (L66 G2 S) | formen[0].zeilen[3][0] | Dignus est, quī | Dīgnus est, quī | EA-054/W1, S.168: Dīgnus est, quī; Dīgnī sunt (Kasten), sicher \| ganzes Feld vorher: Dignus est, quī ... |
| band3/grammatik/band3_grammatik_L60-68_A.json | G-B3-L66-G2S (L66 G2 S) | unsicher | Senecae dignī sunt | Senecae dīgnī sunt | EA-054/W1, S.168: Dīgnus est, quī; Dīgnī sunt (Kasten), sicher |
| fuer_gpt/band1_grammatik_L01-12_neu.json | G-B1-L12-G2F (L12 G2 F) | regel | filius Cicerōnis | fīlius Cicerōnis | EA-034, S.207: "fīlius Cicerōnis" ×2 Anläufe, sicher |
| fuer_gpt/band1_grammatik_L01-12_neu.json | G-B1-L12-G2F (L12 G2 F) | formen[1].zeilen[0][1] | filius Cicerōnis | fīlius Cicerōnis | EA-034, S.207: "fīlius Cicerōnis" ×2 Anläufe, sicher \| ganzes Feld vorher: filius Cicerōnis – Ciceros Sohn/der Sohn des Cicero |
| fuer_gpt/band1_grammatik_L01-12_neu.json | G-B1-L12-G2F (L12 G2 F) | buchbeispiele_kurz[0].lat | filius Cicerōnis | fīlius Cicerōnis | EA-034, S.207: "fīlius Cicerōnis" ×2 Anläufe, sicher \| ganzes Feld vorher: filius Cicerōnis |
| fuer_gpt/band1_grammatik_L13-24_neu.json | G-B1-L15-G2F (L15 G2 F) | buchbeispiele_kurz[0].lat | vidēō → vīdī | videō → vīdī | EA-024/W4, S.212: "vide-ō → vīd-ī", e ohne Makron, sicher \| ganzes Feld vorher: vidēō → vīdī |
| fuer_gpt/band1_grammatik_L13-24_neu.json | G-B1-L17-G2S (L17 G2 S) | buchbeispiele_kurz[1].lat | Prōmētheō magnus animus est. | Prōmētheō māgnus animus est. | EA-023, S.217: "Prōmētheō māgnus animus est.", sicher \| ganzes Feld vorher: Prōmētheō magnus animus est. |
| fuer_gpt/band1_grammatik_L13-24_neu.json | G-B1-L19-G2F (L19 G2 F) | formen[0].zeilen[1][1] | ūnius | ūnīus | EA-013, S.222: ūnīus ×3 (Gen. m/f/n), sicher \| ganzes Feld vorher: ūnius |
| fuer_gpt/band1_grammatik_L13-24_neu.json | G-B1-L19-G2F (L19 G2 F) | formen[0].zeilen[1][2] | ūnius | ūnīus | EA-013, S.222: ūnīus ×3 (Gen. m/f/n), sicher \| ganzes Feld vorher: ūnius |
| fuer_gpt/band1_grammatik_L13-24_neu.json | G-B1-L19-G2F (L19 G2 F) | formen[0].zeilen[1][3] | ūnius | ūnīus | EA-013, S.222: ūnīus ×3 (Gen. m/f/n), sicher \| ganzes Feld vorher: ūnius |

Hinweis fuer_gpt: band3-Dateien sind Kopien der geänderten Quellen (waren zuvor byte-gleich). band1-Dateien in fuer_gpt sind ein eingefrorener Altstand (= *.vor_feinarbeit der Quellen, vor Feinarbeit 1) und unterscheiden sich weiter von den Quellen; dort wurden nur die Runde-7-Ersetzungen eingearbeitet (8 Stellen, ohne Vermerke).

## 2. Änderungen in bestand/lesetexte.json

| Datei | Kennung | Feld | alt | neu | Beleg |
|---|---|---|---|---|---|
| bestand/lesetexte.json | T-B1-L14-H | inhalt | und erklärt, sie fühle sich als Gast, nicht als Hausherrin.  | und erklärt, sie fühle sich als Gast, nicht als Hausherrin. Die Stelle „Nōs mātrōnae domī dominae esse volumus, nōn hospitēs!“ spricht nicht Pomponia, sondern Terentia; sie redet damit für die Matronen.  | streitfaelle_runde7.md EA-079 (Druckbild S.79, hoch) |
| bestand/lesetexte.json | T-B1-L14-H | personen[3] | Terentia | Terentia (spricht für die Matronen, Z. 11-12) | streitfaelle_runde7.md EA-079 (Druckbild S.79, hoch) |
| bestand/lesetexte.json | T-B1-L12-H | inhalt | als eine Nachbarin sie anspricht | als die Nachbarin Fannia sie anspricht | gpt_pruefung_1637-1710.md Abschnitt 5 (Punkt 7) (Vorschlag e, Quelle: ChatGPT-Lesung des deutschen Vorspanns; passt zu L12 E; am Druckbild noch nicht eigens geprüft) |
| bestand/lesetexte.json | T-B1-L12-H | personen[2] | Mulier (Nachbarin) | Mulier (Nachbarin, laut Vorspann Fannia) | gpt_pruefung_1637-1710.md Abschnitt 5 (Punkt 7) (Vorschlag e) |
| bestand/lesetexte.json | T-B1-L13-H | inhalt | Er lobt ihre Hilfe für Rom, kann Cratinus aber mangels Beweisen noch nicht überführen, | Er tadelt zuerst, dass sie sich in Gefahr gebracht haben, lobt dann aber ihre Hilfe für Rom, kann Cratinus mangels Beweisen aber noch nicht überführen, | gpt_pruefung_1637-1710.md Abschnitt 5 (Punkt 7) (Vorschlag e; Textebene nennt beide Reaktionen) |
| bestand/lesetexte.json | T-B1-L16-H | inhalt | Jupiter ruft ihn zur Rede und lässt sich vom Sohn Vulcanus helfen. | Jupiter ruft ihn zur Rede und befiehlt dem Sohn Vulcanus, Prometheus zu fesseln. | gpt_pruefung_1637-1710.md Abschnitt 5 (Punkt 7) (Vorschlag e) |
| bestand/lesetexte.json | T-B1-L16-H | inhalt | Epimetheus durchschaut die List nicht, das Gefäß wird geöffnet. | Epimetheus durchschaut die List nicht und öffnet das Gefäß. | gpt_pruefung_1637-1710.md Abschnitt 5 (Punkt 7) (Vorschlag e) |

## 3. Abgeleitete Änderungen in bestand/lernziele.json (Feld-Diff Fassung 4 gegen 5, automatisch)

| Kennung | Art | Feld | alt | neu |
|---|---|---|---|---|
| G-B1-L12-G2F | geaendert | .buchbeispiele[0].lat | filius Cicerōnis | fīlius Cicerōnis |
| G-B1-L12-G2F | geaendert | .formen[1].zeilen[0][1] | filius Cicerōnis – Ciceros Sohn/der Sohn des Cicero | fīlius Cicerōnis – Ciceros Sohn/der Sohn des Cicero |
| G-B1-L12-G2F | geaendert | .regel | Das Relativpronomen im Plural (Tabelle). Randhinweis (!): quae ist mehrdeutig (L12 Ü7): Sg./Pl. f: Nom.; Pl. n: Nom./Akk | Das Relativpronomen im Plural (Tabelle). Randhinweis (!): quae ist mehrdeutig (L12 Ü7): Sg./Pl. f: Nom.; Pl. n: Nom./Akk. Kasten Geschafft!: Du kennst nun drei  |
| G-B1-L15-G2F | geaendert | .buchbeispiele[0].lat | vidēō → vīdī | videō → vīdī |
| G-B1-L17-G2S | geaendert | .buchbeispiele[1].lat | Prōmētheō magnus animus est. | Prōmētheō māgnus animus est. |
| G-B1-L17-G2S | geaendert | .unsicher | Beispiel im Buch: 'Promētheō māgnus animus est.'; Längenzeichen von 'magnus' in der Vorlage nicht sicher. | Beispiel im Buch: 'Promētheō māgnus animus est.'; Längenzeichen von 'magnus' in der Vorlage nicht sicher. Runde 7 (S.217, Druckbild, zwei Anläufe): māgnus bestä |
| G-B1-L19-G2F | geaendert | .formen[0].zeilen[1][1] | ūnius | ūnīus |
| G-B1-L19-G2F | geaendert | .formen[0].zeilen[1][2] | ūnius | ūnīus |
| G-B1-L19-G2F | geaendert | .formen[0].zeilen[1][3] | ūnius | ūnīus |
| G-B3-L51-G1F | neu | .seite_bis | None | 137 |
| G-B3-L53-GS-F | geaendert | .seite | 140 | 141 |
| G-B3-L53-GS-F | geaendert | .unsicher | Im Buch zwei Überschriften mit Kennung G (S) 'Partizip Futur Aktiv (Partizip der Nachzeitigkeit)' und G (F) 'Bildung des | Im Buch zwei Überschriften mit Kennung G (S) 'Partizip Futur Aktiv (Partizip der Nachzeitigkeit)' und G (F) 'Bildung des PFA'; hier in einem Eintrag 'G S/F' wie |
| G-B3-L54-G3S | geaendert | .buchbeispiele[0].lat | Ovidius ignōrat, num Rōmam reditūrus sit. | Ovidius īgnōrat, num Rōmam reditūrus sit. |
| G-B3-L54-G3S | geaendert | .buchbeispiele[1].lat | Ovidius ignōrāvit, num Rōmam reditūrus esset. | Ovidius īgnōrāvit, num Rōmam reditūrus esset. |
| G-B3-L60-G1F | geaendert | .formen[0].zeilen[3][0] | cōnfidere, cōnfidō | cōnfīdere, cōnfīdō |
| G-B3-L60-G1F | geaendert | .regel | Semideponentien sind 'halbe' Deponentien: Ein Teil ihrer Formen ist nur aktiv, der andere Teil nur passiv gebildet. Bei  | Semideponentien sind 'halbe' Deponentien: Ein Teil ihrer Formen ist nur aktiv, der andere Teil nur passiv gebildet. Bei den meisten Semideponentien stehen die T |
| G-B3-L60-G2F | geaendert | .buchbeispiele[2].lat | Quīdam timent, nē supplicīō afficiantur. | Quīdam timent, nē suppliciō afficiantur. |
| G-B3-L66-G2S | geaendert | .formen[0].zeilen[3][0] | Dignus est, quī ... | Dīgnus est, quī ... |
| G-B3-L66-G2S | geaendert | .regel | Relativsätze können im Lateinischen im Konjunktiv stehen und dann einen Nebensinn ausdrücken: kausal ('der ja/weil'), fi | Relativsätze können im Lateinischen im Konjunktiv stehen und dann einen Nebensinn ausdrücken: kausal ('der ja/weil'), final ('damit/sollen'), konsekutiv ('(so)d |
| G-B3-L66-G2S | geaendert | .unsicher | Beispiel 'Librī Senecae ita clārī sunt, quī adhūc legantur' wie gedruckt (quī); Beispiel 'Librī Senecae dignī sunt, quī  | Beispiel 'Librī Senecae ita clārī sunt, quī adhūc legantur' wie gedruckt (quī); Beispiel 'Librī Senecae dīgnī sunt, quī legantur' im Kasten am Seitenende. |
| Z-B3-L51-G1F-1 | neu | .seite_bis | None | 137 |
| Z-B3-L51-G1F-2 | neu | .seite_bis | None | 137 |
| Z-B3-L51-G1F-3 | neu | .seite_bis | None | 137 |
| Z-B3-L53-GS-F-1 | geaendert | .seite | 140 | 141 |
| Z-B3-L53-GS-F-2 | geaendert | .seite | 140 | 141 |
| Z-B3-L53-GS-F-3 | geaendert | .seite | 140 | 141 |
| Z-B3-L60-G1F-2 | geaendert | .text | Präsens-/Perfektformen der Semideponentien gaudēre, solēre, audēre, cōnfidere und revertī bilden | Präsens-/Perfektformen der Semideponentien gaudēre, solēre, audēre, cōnfīdere und revertī bilden |

woerter.json, uebungen.json, einfuehrungen.json, lektionen.json: keine Änderung (byte-gleich).

## 4. Nicht geändert, aber zu wissen
- band3/aufgaben/band3_einstieg_wg.json (Einstiegsdaten) enthält "audere, confidere, reverti" ohne Längenzeichen (Einführungsseite, nicht Grammatikseite; nicht Gegenstand von Runde 7).
- woerter.json W-B3-L60-13 trägt cōnfīdere (Wortschatz, dreifach geprüft) mit Vermerk "evtl. cōnfidere ohne Längenzeichen"; Runde 7 bestätigt cōnfīdere am Druckbild S.155 für die Grammatik. Vermerk nicht angefasst.
- EA-061 (Band 2 S.261 monēre) und die Superlativtabelle (Datei richtig, nur Seite) erforderten keine Wortänderung.
- lesetexte_bericht.md, niveau_je_lektion.*, vorgriffe_pruefung.md wurden nicht neu erzeugt; sie nennen die Inhaltsangaben nicht wörtlich (nicht geprüft).
- L12-Ergänzung "Fannia" beruht auf der ChatGPT-Prüfung (Vorspann), nicht auf Runde 7; am Druckbild noch nicht eigens bestätigt.
