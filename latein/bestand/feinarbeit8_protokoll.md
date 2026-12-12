# Feinarbeit 8 – Protokoll (12.12.2026)

Grundlage: bestand/streitfaelle_runde8_band1_2.md und streitfaelle_runde8_band3.md (Druckbild, je Stelle zwei Lesungen). Grundsatz „Beweise zuerst“: Buchwortlaut nur nach Urteil „Datei falsch“ dieser zwei Dateien; Zeilennummern (Z.) beziehen sich auf diese Dateien. Skripte: skripte/feinarbeit8/ (a_quellen.py, d_kontrolle.py, e_auffaelligkeiten.py, f_pruefung.py, g_protokoll.py, diff_v5_v6.py) und skripte/bestand_v6/ (Kopie von bestand_v5 mit Fassung 6). Sicherungen: Quelldateien und fuer_gpt-Dateien als *.vor_feinarbeit8 daneben; bisherige Bestand-Dateien (BERICHT.md, einfuehrungen, lektionen, lernziele, lesetexte, uebungen, woerter, zwischen_*, buch_auffaelligkeiten.json/.md) in bestand/alt_v5/; streitfaelle_runde8_offen.md und streitfaelle_rest.md als *.vor_feinarbeit8.

## 1. Änderungen in Quelldateien (Grammatik)

24 Wortersetzungen (Band 1: 7, Band 2: 11, Band 3: 6), 4 neue Felder seite_bis, 3 Vermerke im Feld unsicher.

| Datei | Kennung | Feld | alt | neu | Beleg (Ergebnisdatei, Zeile) |
|---|---|---|---|---|---|
| band1/grammatik/band1_grammatik_L01-12_neu.json | G-B1-L06-G1S (L6 G1 S) | regel | fābulam narrat | fābulam nārrat | streitfaelle_runde8_band1_2.md Z.8-9; streitfaelle_runde8_band1_2.md Nr.1-3 (S.192): nārrat, nārrāre (ā im ersten a), hoch, zwei Lesungen |
| band1/grammatik/band1_grammatik_L01-12_neu.json | G-B1-L06-G1S (L6 G1 S) | buchbeispiele_kurz[1].lat | fābulam narrat | fābulam nārrat | streitfaelle_runde8_band1_2.md Z.7; streitfaelle_runde8_band1_2.md Nr.1-3 (S.192): nārrat, nārrāre (ā im ersten a), hoch, zwei Lesungen |
| band1/grammatik/band1_grammatik_L01-12_neu.json | G-B1-L06-G1S (L6 G1 S) | regel | narrāre: | nārrāre: | streitfaelle_runde8_band1_2.md Z.8-9; streitfaelle_runde8_band1_2.md Nr.1-3 (S.192): nārrat, nārrāre (ā im ersten a), hoch, zwei Lesungen |
| band1/grammatik/band1_grammatik_L01-12_neu.json | G-B1-L07-G2F (L7 G2 F) | regel | signum, signī, n | sīgnum, sīgnī, n | streitfaelle_runde8_band1_2.md Z.10-11; streitfaelle_runde8_band1_2.md Nr.4-5 (S.195, Lerntipp-Randspalte): sīgnum, sīgn-ī, hoch, zwei Lesungen |
| band1/grammatik/band1_grammatik_L13-24_neu.json | G-B1-L21-G2F (L21 G2 F) | formen[0].zeilen[1][1] | istī | īstī | streitfaelle_runde8_band1_2.md Z.12 und Z.47 (Zusatzfund a); streitfaelle_runde8_band1_2.md Nr.6 (S.226, Tabelle īre - Perfekt, 2. P.): īstis, "gleiche Zeile Sg. ebenfalls īstī" (Zusatzfund a), hoch, zwei Lesungen; Anhang S.249 stimmt überein |
| band1/grammatik/band1_grammatik_L13-24_neu.json | G-B1-L21-G2F (L21 G2 F) | formen[0].zeilen[1][2] | istis | īstis | streitfaelle_runde8_band1_2.md Z.12 und Z.47 (Zusatzfund a); streitfaelle_runde8_band1_2.md Nr.6 (S.226, Tabelle īre - Perfekt, 2. P.): īstis, "gleiche Zeile Sg. ebenfalls īstī" (Zusatzfund a), hoch, zwei Lesungen; Anhang S.249 stimmt überein |
| band1/grammatik/band1_grammatik_L13-24_neu.json | G-B1-L24-G1S (L24 G1 S) | buchbeispiele_kurz[1].lat | cōnspexit | cōnspēxit | streitfaelle_runde8_band1_2.md Z.13; streitfaelle_runde8_band1_2.md Nr.7 (S.235): cōnspēxit, hoch, zwei Lesungen |
| band1/grammatik/band1_grammatik_L13-24_neu.json | G-B1-L24-G1S (L24 G1 S) | seite_bis (neues Feld) | None | 235 | streitfaelle_runde8_band1_2.md Z.13, Z.47 (Zusatzfund c); streitfaelle_runde8_band1_2.md Nr.7 und Zusatzfund c: Satz "Aenēās, dum umbrās spectat, Dīdōnem cōnspēxit." steht im Kasten oben auf S.235 (Datei: S.234); seite bleibt 234, seite_bis neu 235 |
| band1/grammatik/band1_grammatik_L13-24_neu.json | G-B1-L21-G2F (L21 G2 F) | unsicher (Bemerkung) | …, is, ii' gelesen als eō, is, iī. [Abweichung zwischen Buchstellen: Grammatikteil S.226 hat istī / istis (Runde 5, 9.12.2026, sicher); der Anhang S.249 (9.2.3 īre) hat īstī / īstis und bleibt unveränd… | …, is, ii' gelesen als eō, is, iī. [Runde 8 (12.12.2026, Druckbild S.226, zwei Lesungen, hoch): Grammatikteil S.226 druckt īstī / īstis (Tabelle īre - Perfekt, 2. P.); der Anhang S.249 (9.2.3 īre) druc… | streitfaelle_runde8_band1_2.md Z.12, Z.47 (Zusatzfunde a, b); streitfaelle_runde8_band1_2.md Nr.6 und Zusatzfund a: Zellen istī/īstis berichtigt, früherer Vermerk zur Abweichung gegen Anhang S.249 gestrichen |
| band1/grammatik/band1_grammatik_L13-24_neu.json | G-B1-L24-G1S (L24 G1 S) | unsicher (Bemerkung) | … umbrās spectat… sinngemäß korrekt.… | … umbrās spectat… sinngemäß korrekt. Runde 8 (S.235, Druckbild, zwei Lesungen): Der Satz mit cōnspēxit steht auf S.235 (seite_bis); cōnspēxit am Druck bestätigt. Dīdōnem im Satz: Datei Didōnem, vom Prü… | streitfaelle_runde8_band1_2.md Z.13; streitfaelle_runde8_band1_2.md Nr.7 |
| band2/grammatik/band2_grammatik_L26-37_A.json | G-B2-L29-G2F (L29 G2 F) | formen[2].zeilen[9][2] | mille | mīlle | streitfaelle_runde8_band1_2.md Z.18; streitfaelle_runde8_band1_2.md Nr.12-15 (S.197, Punkt 6, Tabellenzeile 1000): mīlle (Tabelle, Kann-Text, Regel ×2), hoch, zwei Lesungen |
| band2/grammatik/band2_grammatik_L26-37_A.json | G-B2-L29-G2F (L29 G2 F) | kann[2].text | mille/mīlia | mīlle/mīlia | streitfaelle_runde8_band1_2.md Z.19; streitfaelle_runde8_band1_2.md Nr.12-15 (S.197, Punkt 6, Tabellenzeile 1000): mīlle (Tabelle, Kann-Text, Regel ×2), hoch, zwei Lesungen |
| band2/grammatik/band2_grammatik_L26-37_A.json | G-B2-L29-G2F (L29 G2 F) | regel | mille '1000' | mīlle '1000' | streitfaelle_runde8_band1_2.md Z.20-21; streitfaelle_runde8_band1_2.md Nr.12-15 (S.197, Punkt 6, Tabellenzeile 1000): mīlle (Tabelle, Kann-Text, Regel ×2), hoch, zwei Lesungen |
| band2/grammatik/band2_grammatik_L26-37_A.json | G-B2-L29-G2F (L29 G2 F) | regel | cum mille mīlitibus | cum mīlle mīlitibus | streitfaelle_runde8_band1_2.md Z.20-21; streitfaelle_runde8_band1_2.md Nr.12-15 (S.197, Punkt 6, Tabellenzeile 1000): mīlle (Tabelle, Kann-Text, Regel ×2), hoch, zwei Lesungen |
| band2/grammatik/band2_grammatik_L26-37_A.json | G-B2-L31-G1F (L31 G1 F) | buchbeispiele_kurz[0].lat | Ītaliā | Italiā | streitfaelle_runde8_band1_2.md Z.23-24; streitfaelle_runde8_band1_2.md Nr.17-18 (S.200): Italiā (Großbuchstabe I ohne Strich), hoch, zwei Lesungen |
| band2/grammatik/band2_grammatik_L26-37_A.json | G-B2-L31-G1F (L31 G1 F) | buchbeispiele_kurz[1].lat | Ītaliā | Italiā | streitfaelle_runde8_band1_2.md Z.23-24; streitfaelle_runde8_band1_2.md Nr.17-18 (S.200): Italiā (Großbuchstabe I ohne Strich), hoch, zwei Lesungen |
| band2/grammatik/band2_grammatik_L26-37_A.json | G-B2-L36-G1S (L36 G1 S) | buchbeispiele_kurz[0].lat | , nisi  | , nisī  | streitfaelle_runde8_band1_2.md Z.29; streitfaelle_runde8_band1_2.md Nr.23 (S.211): nisī, hoch, zwei Lesungen |
| band2/grammatik/band2_grammatik_L26-37_A.json | G-B2-L36-G2S (L36 G2 S) | buchbeispiele_kurz[0].lat | , nisi  | , nisī  | streitfaelle_runde8_band1_2.md Z.30-31; streitfaelle_runde8_band1_2.md Nr.24-25 (S.212): nisī ×2, hoch, zwei Lesungen |
| band2/grammatik/band2_grammatik_L26-37_A.json | G-B2-L36-G2S (L36 G2 S) | buchbeispiele_kurz[1].lat | , nisi  | , nisī  | streitfaelle_runde8_band1_2.md Z.30-31; streitfaelle_runde8_band1_2.md Nr.24-25 (S.212): nisī ×2, hoch, zwei Lesungen |
| band2/grammatik/band2_grammatik_L26-37_A.json | G-B2-L36-G2F (L36 G2 F) | regel | mis-isse-m | mīs-isse-m | streitfaelle_runde8_band1_2.md Z.33; streitfaelle_runde8_band1_2.md Nr.26-27 (S.213, s-Perfekt-Spalte): mīs-isse-m (Zelle und Regel), hoch, zwei Lesungen |
| band2/grammatik/band2_grammatik_L26-37_A.json | G-B2-L36-G2F (L36 G2 F) | formen[1].zeilen[0][1] | mis-isse-m | mīs-isse-m | streitfaelle_runde8_band1_2.md Z.32; streitfaelle_runde8_band1_2.md Nr.26-27 (S.213, s-Perfekt-Spalte): mīs-isse-m (Zelle und Regel), hoch, zwei Lesungen |
| band2/grammatik/band2_grammatik_L26-37_A.json | G-B2-L29-G2F (L29 G2 F) | seite_bis (neues Feld) | None | 197 | streitfaelle_runde8_band1_2.md Z.16-22, Z.47 (Zusatzfund c); streitfaelle_runde8_band1_2.md Nr.10-15 und Zusatzfund c: Abschnitt 100-2000 (mille, nōn-gentēsimus, undēsexāgintā, Tabelle) steht auf S.197 (Datei: S.196); seite bleibt 196, seite_bis neu 197 |
| band3/grammatik/band3_grammatik_L51-59_A.json | G-B3-L51-G2Fa (L51 G2 F) | regel | rursus | rūrsus | streitfaelle_runde8_band3.md Z.8; streitfaelle_runde8_band3.md Nr.2 (S.138, Punkt 4): rūrsus, hoch, zwei Lesungen |
| band3/grammatik/band3_grammatik_L51-59_A.json | G-B3-L52-G1F (L52 G1 F) | regel | magnopere, valdē | māgnopere, valdē | streitfaelle_runde8_band3.md Z.11; streitfaelle_runde8_band3.md Nr.5 (S.139, Adverb-Tabelle, Sternchenwort māgnopere*): māgnopere, hoch, zwei Lesungen |
| band3/grammatik/band3_grammatik_L51-59_A.json | G-B3-L59-G2F (L59 G2 F) | buchbeispiele_kurz[0].lat | cōnfirmāvit | cōnfīrmāvit | streitfaelle_runde8_band3.md Z.16 (Sicherheit mittel-hoch); streitfaelle_runde8_band3.md Nr.7 (S.153): cōnfīrmāvit, Sicherheit mittel-hoch (fī-Ligatur), zwei Lesungen |
| band3/grammatik/band3_grammatik_L51-59_A.json | G-B3-L52-G2S (L52 G2 S) | seite_bis (neues Feld) | None | 140 | streitfaelle_runde8_band3.md Z.13, Z.29; streitfaelle_runde8_band3.md Zusatzbefund, F2: Geschafft-Tabelle (fābulā gaudēre ...) steht gedruckt auf S.140 (Datei: S.139); seite bleibt 139, seite_bis neu 140 |
| band3/grammatik/band3_grammatik_L51-59_A.json | G-B3-L57-G1S (L57 G1 S) | seite_bis (neues Feld) | None | 150 | streitfaelle_runde8_band3.md Z.14, Z.30; streitfaelle_runde8_band3.md Nr.6 und Zusatzbefund: Geschafft-Tabelle mit dēspēxeritis steht auf S.150 (Datei: S.149); seite bleibt 149, seite_bis neu 150 |
| band3/grammatik/band3_grammatik_L51-59_A.json | G-B3-L59-G2F (L59 G2 F) | unsicher (Bemerkung) | … dass er Britannien erobern werde.'… | … dass er Britannien erobern werde.' Runde 8 (S.153, Druckbild, zwei Lesungen): cōnfīrmāvit mit ī gelesen; Sicherheit mittel-hoch (fī-Ligatur erschwert die Lesung; bei Reader-Zoom 8 liegt über dem i ei… | streitfaelle_runde8_band3.md Z.16; streitfaelle_runde8_band3.md Nr.7 |
| band3/grammatik/band3_grammatik_L60-68_A.json | G-B3-L65-G1F (L65 G1 F) | buchbeispiele_kurz[0].lat | memini | meminī | streitfaelle_runde8_band3.md Z.20; streitfaelle_runde8_band3.md Nr.10-11 (S.165, Kasten "Die Tempora werden daher so übersetzt"): meminī, hoch, zwei Lesungen |
| band3/grammatik/band3_grammatik_L60-68_A.json | G-B3-L65-G1F (L65 G1 F) | regel | (memini = | (meminī = | streitfaelle_runde8_band3.md Z.21; streitfaelle_runde8_band3.md Nr.10-11 (S.165, Kasten "Die Tempora werden daher so übersetzt"): meminī, hoch, zwei Lesungen |
| band3/grammatik/band3_grammatik_L60-68_A.json | G-B3-L66-G2S (L66 G2 S) | regel | adeō, ita | adeo, ita | streitfaelle_runde8_band3.md Z.28 (Zusatzbefund); streitfaelle_runde8_band3.md Zusatzbefund (S.168, Lerntipp): adeo ohne Längenzeichen, hoch, zwei Lesungen |

Anmerkung: G-B3-L51-G2Fa = erster der zwei Schritte „G2 F“ in Lektion 51 („Adverb“; der zweite, „Komparation (der Adverbien)“, hat im Bestand G-B3-L51-G2Fb und blieb unverändert).

## 2. fuer_gpt-Kopien

- fuer_gpt/band3_grammatik_L51-59_A.json und L60-68_A.json: wieder Kopien der geänderten Quellen (waren nach Feinarbeit 7 byte-gleich zur Quelle).
- fuer_gpt/band1_grammatik_L01-12_neu.json (eingefrorener Altstand): L6 nārrat ×2, nārrāre, L7 sīgnum/sīgnī eingearbeitet (4 Ersetzungen, ohne Vermerke).
- fuer_gpt/band1_grammatik_L13-24_neu.json: L24 cōnspēxit eingearbeitet (1 Ersetzung); die Zellen īstī/īstis standen dort schon richtig (Altstand), keine Änderung nötig. Band 2 hat keine fuer_gpt-Grammatikdatei.

## 3. Abgeleitete Änderungen in bestand/lernziele.json (Feld-Diff Fassung 5 gegen 6, automatisch, Skript diff_v5_v6.py)

25 geänderte Felder, 14 neue Felder; woerter.json, uebungen.json, einfuehrungen.json, lektionen.json: keine Änderung (byte-gleich); Kennungen verschwunden/neu: keine. Der Feld-Diff deckt sich mit Abschnitt 1 (geprüft in f_pruefung.py: dieselben 16 G-Kennungen und Felder; zusätzlich 10 seite_bis und 1 Kann-Text an Z-Einträgen).

| Kennung | Art | Feld | alt | neu |
|---|---|---|---|---|
| G-B1-L06-G1S | geaendert | .buchbeispiele[1].lat | Sevērus amīcīs fābulam narrat. | Sevērus amīcīs fābulam nārrat. |
| G-B1-L06-G1S | geaendert | .regel | …ch im Dativ bei sich haben, z. B. narrāre: Sevērus amīcīs fābulam narrat – 'Severus erzählt den Freunde… | …ch im Dativ bei sich haben, z. B. nārrāre: Sevērus amīcīs fābulam nārrat – 'Severus erzählt den Freunde… |
| G-B1-L07-G2F | geaendert | .regel | … senex, sen-is, m -> kons. Dekl.; signum, signī, n -> o-Dekl. Ab jetzt immer in… | … senex, sen-is, m -> kons. Dekl.; sīgnum, sīgnī, n -> o-Dekl. Ab jetzt immer in… |
| G-B1-L21-G2F | geaendert | .formen[0].zeilen[1][1] | istī | īstī |
| G-B1-L21-G2F | geaendert | .formen[0].zeilen[1][2] | istis | īstis |
| G-B1-L21-G2F | geaendert | .unsicher | …, is, ii' gelesen als eō, is, iī. [Abweichung zwischen Buchstellen: Grammatikteil S.226 hat istī / istis (Runde 5, 9.12.2026, sicher); der Anhang S.249 (9.2.3 īre) hat īstī / īstis und bleibt unveränd… | …, is, ii' gelesen als eō, is, iī. [Runde 8 (12.12.2026, Druckbild S.226, zwei Lesungen, hoch): Grammatikteil S.226 druckt īstī / īstis (Tabelle īre - Perfekt, 2. P.); der Anhang S.249 (9.2.3 īre) druc… |
| G-B1-L24-G1S | geaendert | .buchbeispiele[1].lat | Aenēās, dum umbrās spectat, Didōnem cōnspexit. | Aenēās, dum umbrās spectat, Didōnem cōnspēxit. |
| G-B1-L24-G1S | neu | .seite_bis | None | 235 |
| G-B1-L24-G1S | geaendert | .unsicher | … umbrās spectat… sinngemäß korrekt.… | … umbrās spectat… sinngemäß korrekt. Runde 8 (S.235, Druckbild, zwei Lesungen): Der Satz mit cōnspēxit steht auf S.235 (seite_bis); cōnspēxit am Druck bestätigt. Dīdōnem im Satz: Datei Didōnem, vom Prü… |
| G-B2-L29-G2F | geaendert | .formen[2].zeilen[9][2] | mille | mīlle |
| G-B2-L29-G2F | geaendert | .regel | …rter von centum '100' abgeleitet. mille '1000' wird nur bei den Zahlen ab 2000 dekliniert: duo mīlia '2000', cum mille mīlitibus, aber cum duōbus mīli… | …rter von centum '100' abgeleitet. mīlle '1000' wird nur bei den Zahlen ab 2000 dekliniert: duo mīlia '2000', cum mīlle mīlitibus, aber cum duōbus mīli… |
| G-B2-L29-G2F | neu | .seite_bis | None | 197 |
| G-B2-L31-G1F | geaendert | .buchbeispiele[0].lat | Scīmus urbēs ā Graecīs in Ītaliā aedificātās esse. | Scīmus urbēs ā Graecīs in Italiā aedificātās esse. |
| G-B2-L31-G1F | geaendert | .buchbeispiele[1].lat | Iam Rōmānī scīvērunt urbēs ā Graecīs in Ītaliā aedificātās esse. | Iam Rōmānī scīvērunt urbēs ā Graecīs in Italiā aedificātās esse. |
| G-B2-L36-G1S | geaendert | .buchbeispiele[0].lat | Īnferī Tartarum relinquerent, nisi Plūtō eōs retinēret. | Īnferī Tartarum relinquerent, nisī Plūtō eōs retinēret. |
| G-B2-L36-G2S | geaendert | .buchbeispiele[0].lat | Iūppiter partēs mundī nōn sibi et duōbus frātribus tribuisset, nisi Sāturnum vīcisset. | Iūppiter partēs mundī nōn sibi et duōbus frātribus tribuisset, nisī Sāturnum vīcisset. |
| G-B2-L36-G2S | geaendert | .buchbeispiele[1].lat | Plūtō īnferōs nōn regeret, nisi Iūppiter Sāturnum vīcisset. | Plūtō īnferōs nōn regeret, nisī Iūppiter Sāturnum vīcisset. |
| G-B2-L36-G2F | geaendert | .formen[1].zeilen[0][1] | mis-isse-m | mīs-isse-m |
| G-B2-L36-G2F | geaendert | .regel | …kt ohne Veränderung: monu-isse-m, mis-isse-m, cucurr-isse-m, ēg-isse-m,… | …kt ohne Veränderung: monu-isse-m, mīs-isse-m, cucurr-isse-m, ēg-isse-m,… |
| G-B3-L51-G2Fa | geaendert | .regel | …z, z. B. hodiē, semper, ibi, vix, rursus.… | …z, z. B. hodiē, semper, ibi, vix, rūrsus.… |
| G-B3-L52-G1F | geaendert | .regel | …isten'. Die Wörter mit Sternchen (magnopere, valdē, paulum) hast du noc… | …isten'. Die Wörter mit Sternchen (māgnopere, valdē, paulum) hast du noc… |
| G-B3-L52-G2S | neu | .seite_bis | None | 140 |
| G-B3-L57-G1S | neu | .seite_bis | None | 150 |
| G-B3-L59-G2F | geaendert | .buchbeispiele[0].lat | Claudius praedam ingentem pollicēns animōs mīlitum cōnfirmāvit. | Claudius praedam ingentem pollicēns animōs mīlitum cōnfīrmāvit. |
| G-B3-L59-G2F | geaendert | .unsicher | … dass er Britannien erobern werde.'… | … dass er Britannien erobern werde.' Runde 8 (S.153, Druckbild, zwei Lesungen): cōnfīrmāvit mit ī gelesen; Sicherheit mittel-hoch (fī-Ligatur erschwert die Lesung; bei Reader-Zoom 8 liegt über dem i ei… |
| G-B3-L65-G1F | geaendert | .buchbeispiele[0].lat | memini | meminī |
| G-B3-L65-G1F | geaendert | .regel | …r Tempora: Perfekt = Präsens (memini = ich erinnere mich); Plusquamperf… | …r Tempora: Perfekt = Präsens (meminī = ich erinnere mich); Plusquamperf… |
| G-B3-L66-G2S | geaendert | .regel | …l für einen kausalen Nebensinn; adeō, ita, sic, tālis, tam, tantus sind… | …l für einen kausalen Nebensinn; adeo, ita, sic, tālis, tam, tantus sind… |
| Z-B1-L24-G1S-1 | neu | .seite_bis | None | 235 |
| Z-B1-L24-G1S-2 | neu | .seite_bis | None | 235 |
| Z-B2-L29-G2F-1 | neu | .seite_bis | None | 197 |
| Z-B2-L29-G2F-2 | neu | .seite_bis | None | 197 |
| Z-B2-L29-G2F-3 | neu | .seite_bis | None | 197 |
| Z-B2-L29-G2F-3 | geaendert | .text | Zahlen übersetzen; mille/mīlia richtig deklinieren | Zahlen übersetzen; mīlle/mīlia richtig deklinieren |
| Z-B3-L52-G2S-1 | neu | .seite_bis | None | 140 |
| Z-B3-L52-G2S-2 | neu | .seite_bis | None | 140 |
| Z-B3-L57-G1S-1 | neu | .seite_bis | None | 150 |
| Z-B3-L57-G1S-2 | neu | .seite_bis | None | 150 |
| Z-B3-L57-G1S-3 | neu | .seite_bis | None | 150 |

## 4. Buch-Auffälligkeiten (Teil B)

buch_auffaelligkeiten.json/.md: neue Gruppe E „uneinheitliche Schreibung innerhalb des Buchs: Grammatikteil gegen Wortschatz/Anhang“ mit 10 Einträgen (empfehlung_fuer_app leer); gesamt jetzt 42 Einträge. AUF-B05 (īre S.226/S.249) als erledigt gekennzeichnet (Feld status, Titel, Stelle S.226 berichtigt auf īstī/īstis, Beleg streitfaelle_runde8_band1_2.md Z.12, Z.47).

| Eintrag | Wort | Grammatikstelle(n) am Druck | Vergleichsstelle | Beleg |
|---|---|---|---|---|
| AUF-E01 | Genus Verbi: Grammatikteil ohne Strich auf ī, Anhang verbī mit Strich | S.188 G-B2-L27-G1S (kann[0].text, regel); S.233 G-B2-L45-Geschafft (kann[0].text, regel) | S.240 band1_formen_buch_konsens.json S.240 | streitfaelle_runde8_band1_2.md Z.14-15, Z.38-39 |
| AUF-E02 | Participium coniunctum: Grammatikteil ohne Strich auf ū, Wortschatz coniūnctum | S.202 G-B2-L32-G1S (titel, regel, kann[0].text); S.203 G-B2-L32-G2S (titel); S.227 G-B2-L43-WHS (regel); S.230 G-B2-L44-Geschafft (regel) | S.168 W-B2-L38-28 | streitfaelle_runde8_band1_2.md Z.25-28, Z.36-37 |
| AUF-E03 | nōn-gentēsimus (Grammatik, Punkt 5) gegen nongentēsimus (Tabelle und Anhang) | S.197 G-B2-L29-G2F (regel); S.197 G-B2-L29-G2F (formen[2]) | S.247 band2_formen_buch_konsens.json S.247 | streitfaelle_runde8_band1_2.md Z.22 |
| AUF-E04 | cōnspēxit/cōnspēxisset (Grammatikteil) gegen cōnspexī (Anhang) | S.235 G-B1-L24-G1S (buchbeispiele_kurz[1].lat); S.215 G-B2-L37-G1S (regel); S.219 G-B2-L39-G1S (buchbeispiele_kurz[0].lat) | S.266 band2_formen_buch_konsens.json, Stammformen S.266; S.204 band3_formen_buch_konsens.json, Stammformen S.204; S.166 W-B1-L15-19 | streitfaelle_runde8_band1_2.md Z.13, Z.34-35 |
| AUF-E05 | māximus, māximē (Grammatik Band 3) gegen maximus/maximē (Anhang, Wortschatz) | S.139 G-B3-L52-G1F (formen[0].zeilen[2][4] māximus; formen[1].zeilen[2][4] māximē) | S.177 band3_formen_buch_konsens.json S.177; S.160 W-B2-L31-24 | streitfaelle_runde8_band3.md Z.9-10 |
| AUF-E06 | magnam (Grammatik Band 3, ohne ā) gegen māgnā/māgnus sonst | S.153 G-B3-L59-G2F (buchbeispiele_kurz[2].lat) | S.162 W-B1-L11-06 | streitfaelle_runde8_band3.md Z.17 |
| AUF-E07 | auctoris (Dativus auctoris, Grammatik Band 3, ohne ō) gegen auctōris (Wortschatz) | S.161 G-B3-L63-G1S (regel) | S.157 W-B1-L07-18 | streitfaelle_runde8_band3.md Z.19 |
| AUF-E08 | sic (Lerntipp Grammatik Band 3, ohne Zeichen) gegen sīc (Wortschatz) | S.168 G-B3-L66-G2S (regel) | S.169 W-B1-L17-14 | streitfaelle_runde8_band3.md Z.23, Z.28 |
| AUF-E09 | inīquē (Grammatik Band 3) gegen inīque (Wortschatz) | S.138 G-B3-L51-G2Fa (buchbeispiele_kurz[0].lat) | S.112 W-B3-L51-03 | streitfaelle_runde8_band3.md Z.7 |
| AUF-E10 | dēspēxeritis (Grammatik Band 3, ē) gegen dēspexī (Wortschatz, e) | S.150 G-B3-L57-G1S (formen[0].zeilen[8][1]) | S.180 W-B2-L47-21 | streitfaelle_runde8_band3.md Z.14 |

Nicht aufgenommen: Nr.10-11 undēsexāgintā (kein Gegenstück in Wortschatz/Anhang, daher keine Abweichung innerhalb des Buchs; in der Restliste R23 vermerkt). Verbi und coniunctum sind je zu einem Eintrag zusammengefasst (E01: 4 Zeilen, E02: 6 Zeilen).

## 5. Weitere Dateien (Teil C)

- bestand/streitfaelle_runde8_offen.md: am Anfang Absatz „Stand 12.12.: …“ eingefügt (Sicherung .vor_feinarbeit8); sonst unverändert. streitfaelle_runde8_offen.json unverändert.
- bestand/streitfaelle_rest.md: Nachtrag R16-R23 (Wortschatz W-B3-L51-03 inīque gegen Grammatik inīquē; Wortschatz coniūnctum W-B2-L38-28; Randkasten eo/is/ii; Dīdōnem; Seitenabgrenzung seite_bis; cōnfīrmāvit mittel-hoch; 298 Formvarianten; undēsexāgintā).

## 6. Skript-Kontrolle (Teil D)

Das Abgleich-Skript (skripte/feinarbeit7/laengen_*.py mit handurteile.py, Lauf über skripte/feinarbeit8/d_kontrolle.py; es schreibt NICHT in streitfaelle_runde8_offen.*) wurde auf die geänderten Quelldateien angewendet. Vorher 17 „sehr wahrscheinlich Fehler“ + 27 „möglich“ = 44 Zeilen. Nachher: 3 „sehr wahrscheinlich Fehler“ + 20 „möglich“ = 23 Zeilen (außerdem 303 „wahrscheinlich echte Formvariante“, 12 ausgeschlossen; vorher 298 und 12 – die Zunahme um 5 sind die berichtigten Formen nārrat ×2 (L6 G1 S), mīsissem ×2 (L36 G2 F) und adeo (L66 G2 S), die das Skript jetzt als „erklärbar“ einstuft; es sind die vom Prüfer am Druck bestätigten Schreibungen, also kein neuer Verdacht; nicht einzeln geprüft).

22 der 44 Zeilen sind verschwunden (alle als „Datei falsch“ berichtigt). Verblieben sind 22 der ursprünglichen Zeilen plus 1 neue (L24 G1 S cōnspēxit, nach der Berichtigung vom Skript als „möglich“ markiert, weil das Vergleichsmaterial cōnspexī/cōnspēxī uneinheitlich ist). **Alle 23 verbliebenen Zeilen sind genau die Stellen, die Runde 8 als „Datei richtig – Buch druckt so“ entschieden hat** (bzw. die berichtigte cōnspēxit-Stelle, die der Prüfer ebenfalls am Druck bestätigt hat). Keine andere Stelle verbleibt.

| Band | Seite | Kennung | Feld | Wortform | Einschätzung Skript | Entscheidung Runde 8 |
|---|---|---|---|---|---|---|
| 1 | 234 | G-B1-L24-G1S | buchbeispiele_kurz[1].lat | cōnspēxit | möglich | Datei falsch, berichtigt (Z.13); Buch druckt cōnspēxit |
| 2 | 188 | G-B2-L27-G1S | kann[0].text | Verbi | möglich | Buch druckt so (Z.14-15, 38-39) |
| 2 | 188 | G-B2-L27-G1S | regel | Verbi | möglich | Buch druckt so (Z.14-15, 38-39) |
| 2 | 196 | G-B2-L29-G2F | buchbeispiele_kurz[2].lat | undēsexāgintā | möglich | Buch druckt so (Z.16-17) |
| 2 | 196 | G-B2-L29-G2F | regel | nōn-gentēsimus | möglich | Buch druckt so (Z.22) |
| 2 | 196 | G-B2-L29-G2F | regel | undēsexāgintā | möglich | Buch druckt so (Z.16-17) |
| 2 | 202 | G-B2-L32-G1S | kann[0].text | coniunctum | möglich | Buch druckt so (Z.25-28, 36-37) |
| 2 | 202 | G-B2-L32-G1S | regel | coniunctum | möglich | Buch druckt so (Z.25-28, 36-37) |
| 2 | 202 | G-B2-L32-G1S | titel | coniunctum | möglich | Buch druckt so (Z.25-28, 36-37) |
| 2 | 203 | G-B2-L32-G2S | titel | coniunctum | möglich | Buch druckt so (Z.25-28, 36-37) |
| 2 | 215 | G-B2-L37-G1S | regel | cōnspēxit | möglich | Buch druckt so (Z.34) |
| 2 | 219 | G-B2-L39-G1S | buchbeispiele_kurz[0].lat | cōnspēxisset | möglich | Buch druckt so (Z.35) |
| 2 | 227 | G-B2-L43-WHS | regel | coniunctum | möglich | Buch druckt so (Z.25-28, 36-37) |
| 2 | 230 | G-B2-L44-Geschafft | regel | coniunctum | möglich | Buch druckt so (Z.25-28, 36-37) |
| 2 | 233 | G-B2-L45-Geschafft | kann[0].text | Verbi | möglich | Buch druckt so (Z.14-15, 38-39) |
| 2 | 233 | G-B2-L45-Geschafft | regel | Verbi | möglich | Buch druckt so (Z.14-15, 38-39) |
| 3 | 138 | G-B3-L51-G2F | buchbeispiele_kurz[0].lat | inīquē | möglich | Buch druckt so (band3 Z.7) |
| 3 | 139 | G-B3-L52-G1F | formen[0].zeilen[2][4] | māximus | sehr wahrscheinlich Fehler | Buch druckt so (band3 Z.9-10) |
| 3 | 139 | G-B3-L52-G1F | formen[1].zeilen[2][4] | māximē | sehr wahrscheinlich Fehler | Buch druckt so (band3 Z.9-10) |
| 3 | 149 | G-B3-L57-G1S | formen[0].zeilen[8][1] | dēspēxeritis | möglich | Buch druckt so (band3 Z.14) |
| 3 | 153 | G-B3-L59-G2F | buchbeispiele_kurz[2].lat | magnam | sehr wahrscheinlich Fehler | Buch druckt so (band3 Z.17) |
| 3 | 161 | G-B3-L63-G1S | regel | auctoris | möglich | Buch druckt so (band3 Z.19) |
| 3 | 168 | G-B3-L66-G2S | regel | sic | möglich | Buch druckt so (band3 Z.23) |

## 7. Prüfungen (Teil E)

Aufruf: skripte/bestand_v6/bauen.py, uebersicht.py, bericht.py und skripte/feinarbeit8/diff_v5_v6.py, f_pruefung.py (python3 -I).

- Summen unverändert (BERICHT.md Fassung 6, Abschnitt 1): 1753 Wörter, 205 Grammatikschritte, 496 Kann-Aussagen, 67 Wortschatz-Ziele (zusammen 563 Z-Einträge + 205 G-Einträge = 768 in lernziele.json), 886 Übungen, 201 Einführungen, 68 Einstiege.
- Kennungen identisch (Menge und Reihenfolge) in woerter, lernziele, uebungen, einfuehrungen gegen alt_v5: ja.
- Feld-Diff lernziele: 25 geänderte, 14 neue Felder; deckt sich mit Abschnitt 1 (16 G-Kennungen, gleiche Felder).
- Byte-gleich (md5 vor/nach): 29 von 35 Dateien im Bestand-Ordner, darunter woerter.json, lemmata.json, uebungen.json, lesetexte.json, uebung_ziel_zuordnung.json, einfuehrungen.json, lektionen.json, stichwort_gruppen.json. Geändert (gewollt): lernziele.json, BERICHT.md, buch_auffaelligkeiten.json/.md, streitfaelle_runde8_offen.md, streitfaelle_rest.md.
- BERICHT.md trägt „Fassung 6“ (mit neuem Abschnitt 1e).

## 8. Nicht geändert oder bewusst anders gelöst

- Randkasten „eo, is, ii“ (L21 G2 F): nur Zusatzfund ohne Zwei-Lesungen-Entscheidung und ohne Sicherheitsangabe (Z.47 b) -> Datei bleibt eō, is, iī; Restliste R18; Vermerk im Feld unsicher.
- Seitenangaben: seite blieb unverändert, neu seite_bis (L24 G1 S 235, L29 G2 F 197, L52 G2 S 140, L57 G1 S 150), weil die Ergebnisdateien nur die Lage des Satzes/Abschnitts/der Tabelle am Druck belegen, nicht den Beginn des ganzen Schritts (Restliste R20). Kann-Ziele dieser Schritte erben seite_bis automatisch (10 Z-Einträge).
- Dīdōnem (L24 G1 S): Datei Didōnem; vom Prüfer nicht entschieden (Restliste R19).
- Kann-Text L29 G2 F (mille/mīlia -> mīlle/mīlia) und alle Regeltexte sind in den Quelldateien geändert und über den Bau nach lernziele.json gelangt.
- Einführungen/Übungen/Lesetexte enthalten die Schreibungen der Grammatikseiten nicht wörtlich (Suche nach den alten Wortformen in bestand/*.json: nur Treffer in streitfaelle_runde8_offen.json, gpt_pruefung_1637-1710.json und lemmata/woerter rursus (Wortschatz W-B3, nicht Gegenstand)); nichts angefasst.
