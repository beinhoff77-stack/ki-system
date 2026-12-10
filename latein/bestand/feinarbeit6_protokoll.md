# Protokoll Feinarbeit 6 (11.12.2026)

Aufgaben: A Runde-6-Ergebnisse (Datei falsch / sicher) einarbeiten; B zehn Wendungen mit leerer deutscher Bedeutung; C Auffälligkeiten des Buchs als Daten; D Restliste; E Bestand als Fassung 4 neu bauen und prüfen. Beleg „Runde 6 Band 3“ = band3/pruefung/streitfaelle_runde6_band3.md, „Runde 6 Band 1/2“ = band1/pruefung/streitfaelle_runde6_band1_2.md (Zeilen nach der Spalte Nr). Skripte: /home/claude/skripte/feinarbeit6/ und /home/claude/skripte/bestand_v4/ (python3 -I).

## 0. Sicherungen und Aufbau

- Kopien neben den Quelldateien (Endung .vor_feinarbeit6): band3/wortschatz/band3_wortschatz_v1.json, band3/grammatik/band3_grammatik_L60-68_A.json, bestand/lemmata.json, bestand/streitfaelle_runde6_offen.md, fuer_gpt/band3_wortschatz_v1_pruefdatei.txt, fuer_gpt/band3_grammatik_L60-68_A.json.
- Fassung 3 (neu gebaute Dateien) liegt in bestand/alt_v3/: woerter, lernziele, uebungen, einfuehrungen, lektionen, BERICHT.md, zwischen_bauen.json, zwischen_chk.json.
- Vorab geprüft: der Bau skripte/bestand_v3/bauen.py reproduziert woerter, lernziele, uebungen, einfuehrungen byte-gleich zum Bestand (Ausgangslage sauber).
- Unverändert gelassen (Rohabschriften, Entscheidung Feinarbeit 5): band2_formentabellen_buch_A.json (visere), band2_stammformen_B.json (finxī), band3_formentabellen_buch_A.json (ignōscere, praecēpī, ōdī) und die übrigen A-/B-Lesungen. Maßgebliche Fassung sind die Konsens-Dateien, die die Runde-6-Werte bereits tragen.
- Nicht angefasst: lesetexte.json, niveau_je_lektion.*, vorgriffe_pruefung.md, lesetexte_bericht.md, uebung_ziel_*, stichwort_gruppen.json (md5 vorher = nachher, siehe E), band2/pruefung/streitfaelle_runde6b_band2.md (anderer Helfer). lemmata.json nur an 17 protokollierten Feldern.

## A. Ist-Wert-Prüfung aller Zeilen der beiden Runde-6-Dateien

90 Prüfpunkte (eine Druckzeile kann mehrere Felder haben). Ergebnis: **schon richtig 70**, **geändert 5**, offen 15 (siehe streitfaelle_rest.md), Abweichung nach dem Bau 0. Maßgebliche Quelle für Tabellen und Stammformen: band{N}_formen_buch_konsens.json; für Wortschatz und Grammatik: Bestand/woerter.json bzw. lernziele.json (gebaut aus den Quelldateien). „Ist vor“ = Stand bei Beginn der Feinarbeit 6.

Seit Feinarbeit 5 schon richtig, obwohl Runde 6 „Datei falsch“ für eine Rohabschrift meldete (A/B-Dateien unverändert): Band 3 īgnōscere/īgnōscō/īgnōvī (S.200), praecēpi (S.204), odī (S.206 Nr.164); Band 2 vīsere (S.266 Nr.95), fīnxī (S.263 Nr.50, die B-Rohlesung finxī ist falsch, die Konsens-Datei richtig).

| Runde 6 Nr | Band | Seite | Stelle | Quelle | Ist vor Fassung 4 | Soll laut Druck | Ist nach Fassung 4 | Ergebnis |
|---|---|---|---|---|---|---|---|---|
| T1-4 | 3 | 114 | 53.14 ambō | W-B3-L53-18 | ambō, ambae, ambō (Dekl. wie duō) | ambō, ambae, ambō (Dekl. wie duō) | ambō, ambae, ambō (Dekl. wie duō) | schon richtig |
| T1-5 | 3 | 114 | 53.2 complūrēs | W-B3-L53-02 | complūrēs, complūra (Pl.);\nGen. complūrium | complūrēs, complūra (Pl.);\nGen. complūrium | complūrēs, complūra (Pl.);\nGen. complūrium | schon richtig |
| T1-6 | 3 | 114 | 53.15 trāns (Ellipse) | W-B3-L53-19 |  |  |  | nicht entscheidbar -> Restliste |
| T1-1 | 3 | 117 | 55.10 fīdūcia | W-B3-L55-13 | fidūcia, -ae f | fīdūcia, -ae f | fīdūcia, -ae f | geändert (Feinarbeit 6) |
| T2-2 | 3 | 122 | 59.17 īgnōminia | W-B3-L59-18 | ignōminia, -ae f | īgnōminia, -ae f | īgnōminia, -ae f | geändert (Feinarbeit 6) |
| T1-3 | 3 | 132 | 68.19 cōnsentīre | W-B3-L68-19 | cōnsentīre, cōnsentiō, cōnsēnsī, cōnsēnsum | cōnsentīre, cōnsēntiō, cōnsēnsī, cōnsēnsum | cōnsentīre, cōnsēntiō, cōnsēnsī, cōnsēnsum | geändert (Feinarbeit 6) |
| T1-7 | 3 | 126 | 63.11 cūrāre/dare/suscipere/trādere (Klammer) | W-B3-L63-12 | cūrāre\ndare\nsuscipere\ntrādere (zusammengefasst durch geschweifte Klammer: (m. Gerundivum im Akk.)) | cūrāre\ndare\nsuscipere\ntrādere (zusammengefasst durch geschweifte Klammer: (m. Gerundivum im Akk.)) | cūrāre\ndare\nsuscipere\ntrādere (zusammengefasst durch geschweifte Klammer: (m. Gerundivum im Akk.)) | schon richtig |
| T1-10 | 3 | 156 | L60 G2 F Beispiel quādam | G-B3-L60-G2F | Chrīstiānī Deum incrēdibilī quōdam religiōne colunt. | Chrīstiānī Deum incrēdibilī quādam religiōne colunt. | Chrīstiānī Deum incrēdibilī quādam religiōne colunt. | geändert (Feinarbeit 6) |
| T1-10b | 3 | 156 | L60 G2 F Kasustabelle Abl. f quādam | G-B3-L60-G2F | quādam | quādam | quādam | schon richtig |
| T1-11 | 3 | 163 | L64 G1 F fi-t | G-B3-L64-G1F | fī-t | fi-t | fi-t | geändert (Feinarbeit 6) |
| T1-21 | 3 | 187 | Anhang 9 Überschrift ne (Tabelle vorhanden; Überschriftszeilen „ne“ ohne Strich in der Datei) | konsens B3 Tabelle S.187 | Einleitende Wörter | Einleitende Wörter | Einleitende Wörter | schon richtig |
| T1-22 | 3 | 189 | Perf. starkes Passiv ich wurde gerufen | konsens B3 Tabelle S.189 | ich wurde gerufen | ich wurde gerufen | ich wurde gerufen | schon richtig |
| T2-10 | 3 | 198 | Nr.14 ārdēre arsī | konsens B3 | arsī | arsī | arsī | schon richtig |
| T2-x1 | 3 | 199 | Nr.30 cōnsentīre, Präsens im Anhang | konsens B3 | cōnsentiō | cōnsentiō | cōnsentiō | schon richtig |
| T1-13 | 3 | 200 | īgnōscere (Inf.) | konsens B3 | īgnōscere | īgnōscere | īgnōscere | schon richtig |
| T1-13b | 3 | 200 | īgnōscere (Präsens) | konsens B3 | īgnōscō | īgnōscō | īgnōscō | schon richtig |
| T1-13c | 3 | 200 | īgnōscere (Perfekt) | konsens B3 | īgnōvī | īgnōvī | īgnōvī | schon richtig |
| T2-8/9 | 3 | 200 | Nr.41 sinere (Präsens) | konsens B3 | sinō | sinō | sinō | schon richtig |
| T2-8/9b | 3 | 200 | Nr.41 sinere (Perfekt) | konsens B3 | sīvī | sīvī | sīvī | schon richtig |
| T2-2 | 3 | 201 | intellegere (Präsens) | konsens B3 | intéllegō | intéllegō | intéllegō | schon richtig |
| T2-6 | 3 | 201 | neglegere (Präsens) | konsens B3 | néglegō | néglegō | néglegō | schon richtig |
| T2-7 | 3 | 201 | Nr.58 fingere (Perfekt) | konsens B3 | fīnxī | fīnxī | fīnxī | schon richtig |
| T2-16/17/18 | 3 | 202 | occidere (Präsens) | konsens B3 | óccidō | óccidō | óccidō | schon richtig |
| T2-16/17/18b | 3 | 202 | occidere (Perfekt) | konsens B3 | óccidī | óccidī | óccidī | schon richtig |
| T2-16/17/18c | 3 | 202 | Nr.78 occīdere (Präsens) | konsens B3 | occīdō | occīdō | occīdō | schon richtig |
| T2-5 | 3 | 202 | Nr.82 tangere (Perfekt) | konsens B3 | tétigī | tétigī | tétigī | schon richtig |
| T2-23 | 3 | 203 | Nr.105 visere (Infinitiv) | konsens B3 | vīsere | vīsere | vīsere | schon richtig |
| T1-9/17 | 3 | 204 | cōnspicere (Perfekt) | konsens B3 | cōnspexī | cōnspexī | cōnspexī | schon richtig |
| T2-15 | 3 | 204 | Nr.111 parere (Infinitiv) | konsens B3 | parere | parere | parere | schon richtig |
| T1-14 | 3 | 204 | Nr.113 praecipere (Perfekt) | konsens B3 | praecēpi | praecēpi | praecēpi | schon richtig |
| T1-28 | 3 | 206 | Nr.156 ferre (m. NcI) Schriftbild | konsens B3 |  |  |  | nicht entscheidbar -> Restliste |
| T1-18 | 3 | 206 | Nr.161 placēre (mihi) | konsens B3 | mihi placet | mihi placet | mihi placet | schon richtig |
| T1-15 | 3 | 206 | Nr.164 ōdisse (Perfekt) | konsens B3 | odī | odī | odī | schon richtig |
| T2-20 | 3 | 207 | Nr.168 īre (PPP) | konsens B3 | itum | itum | itum | schon richtig |
| T3-1 | 3 | 178 | Anhang 3.1 Dat. Sg. mihi | konsens B3 Tabelle S.178 | mihi | mihi | mihi | schon richtig |
| T3-2/3 | 3 | 182 | Anhang 4.2 Nr.11 undecim | konsens B3 Tabelle S.182 | undecim | undecim | undecim | schon richtig |
| T2-22 | 3 | 118 | L56 latus | W-B3-L56-23 | latus, lateris n | latus, lateris n | latus, lateris n | schon richtig |
| T2-11 | 3 | 124 | L61 causā | W-B3-L61-19 | causā (m. Gen.; nachgestellt) | causā (m. Gen.; nachgestellt) | causā (m. Gen.; nachgestellt) | schon richtig |
| T2-23b | 3 | 125 | L62 praecipere (Wortschatz) | W-B3-L62-02 | praecipere, praecipiō, praecēpī, praeceptum | praecipere, praecipiō, praecēpī, praeceptum | praecipere, praecipiō, praecēpī, praeceptum | schon richtig |
| T1-8 | 1 | 176 | L23 īnfēlix | W-B1-L23-05 | īnfēlix; Gen. īnfēlīcis | īnfēlix; Gen. īnfēlīcis | īnfēlix; Gen. īnfēlīcis | schon richtig |
| T1-9 | 1 | 166 | L15 Kasten cōnspicere | W-B1-L15-19 | cōnspicere, cōnspiciō, cōnspēxī | cōnspicere, cōnspiciō, cōnspēxī | cōnspicere, cōnspiciō, cōnspēxī | schon richtig |
| T1-17 | 1 | 252 | Nr.55 cōnspicere (Perfekt) | konsens B1 | cōnspēxī | cōnspēxī | cōnspēxī | schon richtig |
| T2-5 | 1 | 252 | Nr.40 tangere (Perfekt) | konsens B1 | tétigī | tétigī | tétigī | schon richtig |
| T2-8/9 | 1 | 251 | Nr.19 sinere (Präsens) | konsens B1 | sinō | sinō | sinō | schon richtig |
| T2-8/9b | 1 | 251 | Nr.19 sinere (Perfekt) | konsens B1 | sīvī | sīvī | sīvī | schon richtig |
| T2-2 | 1 | 251 | intellegere (Präsens) | konsens B1 | intéllegō | intéllegō | intéllegō | schon richtig |
| T2-6 | 1 | 251 | neglegere (Präsens) | konsens B1 | néglegō | néglegō | néglegō | schon richtig |
| T2-7 | 1 | 251 | Nr.30 fingere (Perfekt) | konsens B1 | fīnxī | fīnxī | fīnxī | schon richtig |
| T2-10 | 1 | 250 | Nr.5 ardere (Perfekt) | konsens B1 | arsī | arsī | arsī | schon richtig |
| T1-18/T2-3 | 1 | 253 | Nr.62 placēre (mihī) | konsens B1 | mihī placet | mihī placet | mihī placet | schon richtig |
| T3-1 | 1 | 241 | Tab. 3.1 Dat. Sg. mihī | konsens B1 Tabelle S.241 | mihī | mihī | mihī | schon richtig |
| T3-2/3 | 1 | 243 | Tab. 4.2 Nr.11 ūndecim | konsens B1 Tabelle S.243 | ūndecim | ūndecim | ūndecim | schon richtig |
| W-L15-31 | 1 | 166 | W-B1-L15-31 tangere | W-B1-L15-31 | tangere, tangō, tétigī | tangere, tangō, tétigī | tangere, tangō, tétigī | schon richtig |
| W-L15-37 | 1 | 166 | W-B1-L15-37 neglegere | W-B1-L15-37 | neglegere, néglegō, neglēxī | neglegere, néglegō, neglēxī | neglegere, néglegō, neglēxī | schon richtig |
| W-L16-03 | 1 | 168 | W-B1-L16-03 intellegere | W-B1-L16-03 | intellegere, intéllegō, intellēxī | intellegere, intéllegō, intellēxī | intellegere, intéllegō, intellēxī | schon richtig |
| W-L16-09 | 1 | 168 | W-B1-L16-09 fingere | W-B1-L16-09 | fingere, fingō, fīnxī | fingere, fingō, fīnxī | fingere, fingō, fīnxī | schon richtig |
| T2-10 W | 1 | 175 | W-B1-L22-04 ardere | W-B1-L22-04 | ārdēre, ārdeō, ārsī | ārdēre, ārdeō, ārsī | ārdēre, ārdeō, ārsī | schon richtig |
| redīre | 1 | 173 | W-B1-L21-09 redīre (Bedeutung) | W-B1-L21-09 | zurückgehen, zurückkehren | zurückgehen, zurückkehren | zurückgehen, zurückkehren | schon richtig |
| sinō L21 | 1 | 173 | W-B1-L21-22 sinere | W-B1-L21-22 |  |  |  | nicht entscheidbar -> Restliste |
| hīc L1 | 1 | 150 | W-B1-L01-13 hīc | W-B1-L01-13 |  |  |  | nicht geprüft -> Restliste |
| intéllegō L7 | 1 | 157 | W-B1-L07-21 intellegere | W-B1-L07-21 |  |  |  | nicht geprüft -> Restliste |
| T2-13/14 | 2 | 263 | īgnōscere (Inf.) | konsens B2 | īgnōscere | īgnōscere | īgnōscere | schon richtig |
| T2-9 | 2 | 263 | Nr.37 sinere (Präsens) | konsens B2 | sinō | sinō | sinō | schon richtig |
| T2-9b | 2 | 263 | Nr.37 sinere (Perfekt) | konsens B2 | sīvī | sīvī | sīvī | schon richtig |
| T2-2/6 | 2 | 263 | intellegere (Präsens) | konsens B2 | intéllegō | intéllegō | intéllegō | schon richtig |
| T2-2/6b | 2 | 263 | neglegere (Präsens) | konsens B2 | néglegō | néglegō | néglegō | schon richtig |
| T2-7/T1-16 | 2 | 263 | Nr.50 fingere (Perfekt) | konsens B2 | fīnxī | fīnxī | fīnxī | schon richtig |
| T2-5 | 2 | 265 | Nr.73 tangere (Perfekt) | konsens B2 | tétigī | tétigī | tétigī | schon richtig |
| T2-4/T1-17 | 2 | 266 | Nr.98 cōnspicere (Perfekt) | konsens B2 | cōnspexī | cōnspexī | cōnspexī | schon richtig |
| T1-12/23 | 2 | 266 | Nr.95 visere (Infinitiv) | konsens B2 | vīsere | vīsere | vīsere | schon richtig |
| T1-20/T2-15 | 2 | 266 | Nr.99 parere (Infinitiv) | konsens B2 | parere | parere | parere | schon richtig |
| T1-18/T2-3 | 2 | 267 | Nr.110 placēre (mihi) | konsens B2 | mihi placet | mihi placet | mihi placet | schon richtig |
| T2-20 | 2 | 267 | Nr.114 īre (PPP) | konsens B2 | itum | itum | itum | schon richtig |
| T2-10 | 2 | 261 | Nr.12 ardere (Perfekt) | konsens B2 | arsī | arsī | arsī | schon richtig |
| 22 | 2 | 253 | Perf. starkes Passiv ich wurde gerufen | konsens B2 Tabelle S.253 | ich wurde gerufen | ich wurde gerufen | ich wurde gerufen | schon richtig |
| T-ne | 2 | 251 | Einleitende Wörter, Überschrift ne | konsens B2 Tabelle S.251 | – ne | – ne | – ne | schon richtig |
| T-mihi2 | 2 | 244 | Tab. 3.1 Dat. Sg. mihi | konsens B2 Tabelle S.244 | mihi | mihi | mihi | schon richtig |
| T-undecim | 2 | 247 | Tab. 4.2 XI undecim | konsens B2 Tabelle S.247 | undecim | undecim | undecim | schon richtig |
| T-parere | 2 | 156 | L28 parĕre | W-B2-L28-09 | parĕre, pariō, peperī | parĕre, pariō, peperī | parĕre, pariō, peperī | schon richtig |
| T-hic28 | 2 | 156 | L28 hic | W-B2-L28-11 | hic, haec, hoc | hic, haec, hoc | hic, haec, hoc | schon richtig |
| Nicht geprüft L27 | 2 | 155 | W-B2-L27-22 īgnōscere | W-B2-L27-22 |  |  |  | nicht geprüft -> Restliste |
| Nicht geprüft L30 | 2 | 158 | W-B2-L30-12 cōnspēxī | W-B2-L30-12 |  |  |  | nicht geprüft -> Restliste |
| Nicht geprüft L32a | 2 | 161 | W-B2-L32-02 intellegō | W-B2-L32-02 |  |  |  | nicht geprüft -> Restliste |
| Nicht geprüft L32b | 2 | 161 | W-B2-L32-03 neglegō | W-B2-L32-03 |  |  |  | nicht geprüft -> Restliste |
| Nicht geprüft L35a | 2 | 164 | W-B2-L35-02 ītum | W-B2-L35-02 |  |  |  | nicht geprüft -> Restliste |
| Nicht geprüft L35b | 2 | 164 | W-B2-L35-07 redīre | W-B2-L35-07 |  |  |  | nicht geprüft -> Restliste |
| Nicht geprüft L36 | 2 | 166 | W-B2-L36-01 sino/sivi | W-B2-L36-01 |  |  |  | nicht geprüft -> Restliste |
| Nicht geprüft L37 | 2 | 167 | W-B2-L37-02 fīnxī | W-B2-L37-02 |  |  |  | nicht geprüft -> Restliste |
| Nicht geprüft L38 | 2 | 168 | W-B2-L38-03 tetigī | W-B2-L38-03 |  |  |  | nicht geprüft -> Restliste |
| Nicht geprüft L50 | 2 | 183 | W-B2-L50-07 vīsere | W-B2-L50-07 |  |  |  | nicht geprüft -> Restliste |

### Geänderte Stellen je Band (Teil A)

- Band 1: 0 (alle geprüften Stellen schon richtig; 3 offen: Restliste)
- Band 2: 0 (alle geprüften Stellen schon richtig; 10 Wortschatzzeilen nicht geprüft: Restliste)
- Band 3: 5 (Wortschatz 3: fīdūcia, īgnōminia, cōnsēntiō; Grammatik 2: quādam, fi-t)

### Änderungsliste A: Quelldateien (Datei | Kennung/Stelle | Feld | alt | neu | Beleg)

| Datei | Stelle | Feld | alt | neu | Beleg |
|---|---|---|---|---|---|
| band3/wortschatz/band3_wortschatz_v1.json | W-B3-L55-13 (55.10) | latein | fidūcia, -ae f | fīdūcia, -ae f | Runde 6 Band 3 (band3/pruefung/streitfaelle_runde6_band3.md), Zeile T1-1 (S.117, sicher) |
| band3/wortschatz/band3_wortschatz_v1.json | W-B3-L59-18 (59.17) | latein | ignōminia, -ae f | īgnōminia, -ae f | Runde 6 Band 3 (band3/pruefung/streitfaelle_runde6_band3.md), Zeile T2-2 (S.122, sicher) |
| band3/wortschatz/band3_wortschatz_v1.json | W-B3-L68-19 (68.19) | latein | cōnsentīre, cōnsentiō, cōnsēnsī, cōnsēnsum | cōnsentīre, cōnsēntiō, cōnsēnsī, cōnsēnsum | Runde 6 Band 3 (band3/pruefung/streitfaelle_runde6_band3.md), Zeile T1-3 (S.132, sicher); nur Präsensform |
| band3/wortschatz/band3_wortschatz_v1.json | W-B3-L52-18/-19 (52.12) | deutsch_zuordnung (neues Feld) |  | ['das Kleid steht mir', 'Für einen Senator schickt es sich, die Toga zu tragen.'] | Runde 6 Band 3 (band3/pruefung/streitfaelle_runde6_band3.md), Zeilen T4-1, T4-2 |
| band3/wortschatz/band3_wortschatz_v1.json | W-B3-L54-13 (54.12) | deutsch_zuordnung (neues Feld) |  | ['stolz auf den Sieg/hochmütig wegen des Siegs'] | Runde 6 Band 3 (band3/pruefung/streitfaelle_runde6_band3.md), Zeilen T4-3 |
| band3/wortschatz/band3_wortschatz_v1.json | W-B3-L57-26 (57.21) | deutsch_zuordnung (neues Feld) |  | ['die untergehende Sonne, der Sonnenuntergang; der Westen'] | Runde 6 Band 3 (band3/pruefung/streitfaelle_runde6_band3.md), Zeilen T4-4 |
| band3/wortschatz/band3_wortschatz_v1.json | W-B3-L58-15/-16 (58.11) | deutsch_zuordnung (neues Feld) |  | ['ich halte mich in Italien auf/befinde mich in Italien', 'ich beschäftige mich mit den Künsten'] | Runde 6 Band 3 (band3/pruefung/streitfaelle_runde6_band3.md), Zeilen T4-5, T4-6 |
| band3/wortschatz/band3_wortschatz_v1.json | W-B3-L58-27/-28 (58.21) | deutsch_zuordnung (neues Feld) |  | ['Ich verwende Mühe auf die Götterverehrung.', 'Ich verbringe Zeit bei der Götterverehrung.'] | Runde 6 Band 3 (band3/pruefung/streitfaelle_runde6_band3.md), Zeilen T4-7, T4-8 |
| band3/wortschatz/band3_wortschatz_v1.json | W-B3-L66-21/-22 (66.18) | deutsch_zuordnung (neues Feld) |  | ['der/die/das ja', ''] | Runde 6 Band 3 (band3/pruefung/streitfaelle_runde6_band3.md), Zeilen T4-9, T4-10 |
| band3/grammatik/band3_grammatik_L60-68_A.json | L60 G2 F (Z/G-B3-L60-G2F), buchbeispiele_kurz[0].lat | lat | Chrīstiānī Deum incrēdibilī quōdam religiōne colunt. | Chrīstiānī Deum incrēdibilī quādam religiōne colunt. | Runde 6 Band 3 (band3/pruefung/streitfaelle_runde6_band3.md), Zeile T1-10 (S.156, sicher) |
| band3/grammatik/band3_grammatik_L60-68_A.json | L64 G1 F (G-B3-L64-G1F), formen[0] "Indikativ Präsens", Zeile 3. P., Sg. | formen-Zelle | fī-t | fi-t | Runde 6 Band 3 (band3/pruefung/streitfaelle_runde6_band3.md), Zeile T1-11 (S.163, sicher); deckt sich mit Anhang S.197 (Runde 4 c) |

### Änderungsliste A: lemmata.json (nur Felder, die den Buchwortlaut kopieren)

| Datei | Stelle | Feld | alt | neu | Beleg |
|---|---|---|---|---|---|
| bestand/lemmata.json | L-fiducia (W-B3-L55-13) | grundform | fidūcia | fīdūcia | Runde 6 Band 3, Zeile T1-1 |
| bestand/lemmata.json | L-fiducia (W-B3-L55-13) | auftreten[].buch_latein | fidūcia, -ae f | fīdūcia, -ae f | Runde 6 Band 3, Zeile T1-1 |
| bestand/lemmata.json | L-fiducia (W-B3-L55-13) | stammformen_voll.angabe | fidūcia, -ae f | fīdūcia, -ae f | Runde 6 Band 3, Zeile T1-1 |
| bestand/lemmata.json | L-ignominia (W-B3-L59-18) | grundform | ignōminia | īgnōminia | Runde 6 Band 3, Zeile T2-2 |
| bestand/lemmata.json | L-ignominia (W-B3-L59-18) | auftreten[].buch_latein | ignōminia, -ae f | īgnōminia, -ae f | Runde 6 Band 3, Zeile T2-2 |
| bestand/lemmata.json | L-ignominia (W-B3-L59-18) | stammformen_voll.angabe | ignōminia, -ae f | īgnōminia, -ae f | Runde 6 Band 3, Zeile T2-2 |
| bestand/lemmata.json | L-consentire (W-B3-L68-19) | auftreten[].buch_latein | cōnsentīre, cōnsentiō, cōnsēnsī, cōnsēnsum | cōnsentīre, cōnsēntiō, cōnsēnsī, cōnsēnsum | Runde 6 Band 3, Zeile T1-3 |
| bestand/lemmata.json | L-consentire (W-B3-L68-19) | stammformen_voll.angabe | cōnsentīre, cōnsentiō, cōnsēnsī, cōnsēnsum | cōnsentīre, cōnsēntiō, cōnsēnsī, cōnsēnsum | Runde 6 Band 3, Zeile T1-3 |
| bestand/lemmata.json | W-B3-L52-18 | nicht_lemmatisiert[].buch_deutsch |  | das Kleid steht mir | Runde 6 Band 3, Zeile T4-1 |
| bestand/lemmata.json | W-B3-L52-19 | nicht_lemmatisiert[].buch_deutsch |  | Für einen Senator schickt es sich, die Toga zu tragen. | Runde 6 Band 3, Zeile T4-2 |
| bestand/lemmata.json | W-B3-L54-13 | nicht_lemmatisiert[].buch_deutsch |  | stolz auf den Sieg/hochmütig wegen des Siegs | Runde 6 Band 3, Zeile T4-3 |
| bestand/lemmata.json | W-B3-L57-26 | nicht_lemmatisiert[].buch_deutsch |  | die untergehende Sonne, der Sonnenuntergang; der Westen | Runde 6 Band 3, Zeile T4-4 |
| bestand/lemmata.json | W-B3-L58-15 | nicht_lemmatisiert[].buch_deutsch |  | ich halte mich in Italien auf/befinde mich in Italien | Runde 6 Band 3, Zeile T4-5 |
| bestand/lemmata.json | W-B3-L58-16 | nicht_lemmatisiert[].buch_deutsch |  | ich beschäftige mich mit den Künsten | Runde 6 Band 3, Zeile T4-6 |
| bestand/lemmata.json | W-B3-L58-27 | nicht_lemmatisiert[].buch_deutsch |  | Ich verwende Mühe auf die Götterverehrung. | Runde 6 Band 3, Zeile T4-7 |
| bestand/lemmata.json | W-B3-L58-28 | nicht_lemmatisiert[].buch_deutsch |  | Ich verbringe Zeit bei der Götterverehrung. | Runde 6 Band 3, Zeile T4-8 |
| bestand/lemmata.json | W-B3-L66-21 | nicht_lemmatisiert[].buch_deutsch |  | der/die/das ja | Runde 6 Band 3, Zeile T4-9 |

### Änderungsliste A/B: abgeleitete Felder im neu gebauten Bestand (Feld-Diff Fassung 3 gegen Fassung 4, Skript diff_v3_v4.py)

Je Datei: woerter.json: 25 geänderte Felder, 0 neue, 0 entfallene; lernziele.json: 2 geänderte Felder, 0 neue, 0 entfallene; uebungen.json: 0 geänderte Felder, 0 neue, 0 entfallene; einfuehrungen.json: 0 geänderte Felder, 0 neue, 0 entfallene; lektionen.json: 0 geänderte Felder, 0 neue, 0 entfallene. Kennungen verschwunden: keine; neu: keine.

| Datei | Kennung | Feld | alt | neu | Herkunft |
|---|---|---|---|---|---|
| woerter.json | W-B3-L52-18 | .bemerkung_bestand | ['Wendungen: 2 lateinische vs 3 deutsche eingerückte Zeilen, Zuordnung nicht eindeutig; deutscher Block in erster Wendung'] | ['Wendungen: 2 lateinische vs 3 deutsche eingerückte Zeilen, Zuordnung nicht eindeutig; deutscher Block in erster Wendung', 'Zuordnung der deutschen Zeile am Druckbild geklärt (Runde 6 Band 3, Zeile T4-1)'] | Zuordnungshinweis (Teil B) |
| woerter.json | W-B3-L52-18 | .buch_deutsch |  | das Kleid steht mir | Teil B (deutsch_zuordnung in band3_wortschatz_v1.json) |
| woerter.json | W-B3-L52-19 | .bemerkung_bestand | ['Wendungen: 2 lateinische vs 3 deutsche eingerückte Zeilen, Zuordnung nicht eindeutig; deutscher Block in erster Wendung'] | ['Wendungen: 2 lateinische vs 3 deutsche eingerückte Zeilen, Zuordnung nicht eindeutig; deutscher Block in erster Wendung', 'Zuordnung der deutschen Zeile am Druckbild geklärt (Runde 6 Band 3, Zeile T4-2)'] | Zuordnungshinweis (Teil B) |
| woerter.json | W-B3-L52-19 | .buch_deutsch |  | Für einen Senator schickt es sich, die Toga zu tragen. | Teil B (deutsch_zuordnung in band3_wortschatz_v1.json) |
| woerter.json | W-B3-L54-13 | .bemerkung_bestand | ['Wendungen: 1 lateinische vs 2 deutsche eingerückte Zeilen, Zuordnung nicht eindeutig; deutscher Block in erster Wendung'] | ['Wendungen: 1 lateinische vs 2 deutsche eingerückte Zeilen, Zuordnung nicht eindeutig; deutscher Block in erster Wendung', 'Zuordnung der deutschen Zeile am Druckbild geklärt (Runde 6 Band 3, Zeile T4-3)'] | Zuordnungshinweis (Teil B) |
| woerter.json | W-B3-L54-13 | .buch_deutsch |  | stolz auf den Sieg/hochmütig wegen des Siegs | Teil B (deutsch_zuordnung in band3_wortschatz_v1.json) |
| woerter.json | W-B3-L55-13 | .buch_latein | fidūcia, -ae f | fīdūcia, -ae f | Quelle band3_wortschatz_v1.json (Teil A) |
| woerter.json | W-B3-L55-13 | .stichwort | fidūcia | fīdūcia | abgeleitet aus buch_latein (analyse()) |
| woerter.json | W-B3-L57-26 | .bemerkung_bestand | ['Wendungen: 1 lateinische vs 3 deutsche eingerückte Zeilen, Zuordnung nicht eindeutig; deutscher Block in erster Wendung'] | ['Wendungen: 1 lateinische vs 3 deutsche eingerückte Zeilen, Zuordnung nicht eindeutig; deutscher Block in erster Wendung', 'Zuordnung der deutschen Zeile am Druckbild geklärt (Runde 6 Band 3, Zeile T4-4)'] | Zuordnungshinweis (Teil B) |
| woerter.json | W-B3-L57-26 | .buch_deutsch |  | die untergehende Sonne, der Sonnenuntergang; der Westen | Teil B (deutsch_zuordnung in band3_wortschatz_v1.json) |
| woerter.json | W-B3-L58-15 | .bemerkung_bestand | ['Wendungen: 2 lateinische vs 4 deutsche eingerückte Zeilen, Zuordnung nicht eindeutig; deutscher Block in erster Wendung'] | ['Wendungen: 2 lateinische vs 4 deutsche eingerückte Zeilen, Zuordnung nicht eindeutig; deutscher Block in erster Wendung', 'Zuordnung der deutschen Zeile am Druckbild geklärt (Runde 6 Band 3, Zeile T4-5)'] | Zuordnungshinweis (Teil B) |
| woerter.json | W-B3-L58-15 | .buch_deutsch |  | ich halte mich in Italien auf/befinde mich in Italien | Teil B (deutsch_zuordnung in band3_wortschatz_v1.json) |
| woerter.json | W-B3-L58-16 | .bemerkung_bestand | ['Wendungen: 2 lateinische vs 4 deutsche eingerückte Zeilen, Zuordnung nicht eindeutig; deutscher Block in erster Wendung'] | ['Wendungen: 2 lateinische vs 4 deutsche eingerückte Zeilen, Zuordnung nicht eindeutig; deutscher Block in erster Wendung', 'Zuordnung der deutschen Zeile am Druckbild geklärt (Runde 6 Band 3, Zeile T4-6)'] | Zuordnungshinweis (Teil B) |
| woerter.json | W-B3-L58-16 | .buch_deutsch |  | ich beschäftige mich mit den Künsten | Teil B (deutsch_zuordnung in band3_wortschatz_v1.json) |
| woerter.json | W-B3-L58-27 | .bemerkung_bestand | ['Wendungen: 2 lateinische vs 4 deutsche eingerückte Zeilen, Zuordnung nicht eindeutig; deutscher Block in erster Wendung'] | ['Wendungen: 2 lateinische vs 4 deutsche eingerückte Zeilen, Zuordnung nicht eindeutig; deutscher Block in erster Wendung', 'Zuordnung der deutschen Zeile am Druckbild geklärt (Runde 6 Band 3, Zeile T4-7)'] | Zuordnungshinweis (Teil B) |
| woerter.json | W-B3-L58-27 | .buch_deutsch |  | Ich verwende Mühe auf die Götterverehrung. | Teil B (deutsch_zuordnung in band3_wortschatz_v1.json) |
| woerter.json | W-B3-L58-28 | .bemerkung_bestand | ['Wendungen: 2 lateinische vs 4 deutsche eingerückte Zeilen, Zuordnung nicht eindeutig; deutscher Block in erster Wendung'] | ['Wendungen: 2 lateinische vs 4 deutsche eingerückte Zeilen, Zuordnung nicht eindeutig; deutscher Block in erster Wendung', 'Zuordnung der deutschen Zeile am Druckbild geklärt (Runde 6 Band 3, Zeile T4-8)'] | Zuordnungshinweis (Teil B) |
| woerter.json | W-B3-L58-28 | .buch_deutsch |  | Ich verbringe Zeit bei der Götterverehrung. | Teil B (deutsch_zuordnung in band3_wortschatz_v1.json) |
| woerter.json | W-B3-L59-18 | .buch_latein | ignōminia, -ae f | īgnōminia, -ae f | Quelle band3_wortschatz_v1.json (Teil A) |
| woerter.json | W-B3-L59-18 | .stichwort | ignōminia | īgnōminia | abgeleitet aus buch_latein (analyse()) |
| woerter.json | W-B3-L66-21 | .bemerkung_bestand | ['Wendungen: 2 lateinische vs 1 deutsche eingerückte Zeilen, Zuordnung nicht eindeutig; deutscher Block in erster Wendung'] | ['Wendungen: 2 lateinische vs 1 deutsche eingerückte Zeilen, Zuordnung nicht eindeutig; deutscher Block in erster Wendung', 'Zuordnung der deutschen Zeile am Druckbild geklärt (Runde 6 Band 3, Zeile T4-9)'] | Zuordnungshinweis (Teil B) |
| woerter.json | W-B3-L66-21 | .buch_deutsch |  | der/die/das ja | Teil B (deutsch_zuordnung in band3_wortschatz_v1.json) |
| woerter.json | W-B3-L66-22 | .bemerkung_bestand | ['Wendungen: 2 lateinische vs 1 deutsche eingerückte Zeilen, Zuordnung nicht eindeutig; deutscher Block in erster Wendung'] | ['Wendungen: 2 lateinische vs 1 deutsche eingerückte Zeilen, Zuordnung nicht eindeutig; deutscher Block in erster Wendung', 'Zuordnung der deutschen Zeile am Druckbild geklärt (Runde 6 Band 3, Zeile T4-10)', 'gehört im Druck zur Zeile W-B3-L66-21'] | Zuordnungshinweis (Teil B) |
| woerter.json | W-B3-L68-19 | .buch_latein | cōnsentīre, cōnsentiō, cōnsēnsī, cōnsēnsum | cōnsentīre, cōnsēntiō, cōnsēnsī, cōnsēnsum | Quelle band3_wortschatz_v1.json (Teil A) |
| woerter.json | W-B3-L68-19 | .formangaben | cōnsentiō, cōnsēnsī, cōnsēnsum | cōnsēntiō, cōnsēnsī, cōnsēnsum | abgeleitet aus buch_latein (analyse()) |
| lernziele.json | G-B3-L60-G2F | .buchbeispiele[0].lat | Chrīstiānī Deum incrēdibilī quōdam religiōne colunt. | Chrīstiānī Deum incrēdibilī quādam religiōne colunt. | Quelle band3_grammatik_L60-68_A.json (Teil A), unverändert durchgereicht |
| lernziele.json | G-B3-L64-G1F | .formen[0].zeilen[2][1] | fī-t | fi-t | Quelle band3_grammatik_L60-68_A.json (Teil A), unverändert durchgereicht |

## B. Zehn Wendungen in Band 3 mit leerer deutscher Bedeutung

Verfahren: In band3_wortschatz_v1.json bleibt der Buchtext (latein/deutsch) unverändert; neu ist je betroffener Stichwortzeile das Feld deutsch_zuordnung (Liste in der Reihenfolge der eingerückten lateinischen Zeilen) mit Beleg (Feld deutsch_zuordnung_beleg), dazu Eintrag in korrekturen. bauen.py (Fassung 4) trägt daraus buch_deutsch ein; der Rohblock bleibt in buch_deutsch_block, die frühere Bemerkung „Zuordnung nicht eindeutig“ bleibt stehen, eine neue Bemerkung hält die Klärung fest. Zeilenumbrüche der Druckzeilen wurden zu einem Leerzeichen zusammengezogen (ohne Leerzeichen nach „/“), exakt wie in der Prüfdatei. lemmata.json: nicht_lemmatisiert[].buch_deutsch (Kopie) mitgezogen.

| Nr | Kennung | buch_latein | buch_deutsch neu | Beleg (Runde 6 Band 3) | Ergebnis |
|---|---|---|---|---|---|
| 1 | W-B3-L52-18 | vestis mē decet | das Kleid steht mir | T4-1 | eingetragen |
| 2 | W-B3-L52-19 | Senātōrem decet togam gerere. | Für einen Senator schickt es sich, die Toga zu tragen. | T4-2 | eingetragen |
| 3 | W-B3-L54-13 | victōriā ēlātus, -a, -um | stolz auf den Sieg/hochmütig wegen des Siegs | T4-3 | eingetragen |
| 4 | W-B3-L57-26 | sōl (-is) occidēns (-entis) m | die untergehende Sonne, der Sonnenuntergang; der Westen | T4-4 | eingetragen |
| 5 | W-B3-L58-15 | in Italiā versor | ich halte mich in Italien auf/befinde mich in Italien | T4-5 | eingetragen |
| 6 | W-B3-L58-16 | in artibus versor | ich beschäftige mich mit den Künsten | T4-6 | eingetragen |
| 7 | W-B3-L58-27 | Labōrem in religiōne cōnsūmō. | Ich verwende Mühe auf die Götterverehrung. | T4-7 | eingetragen |
| 8 | W-B3-L58-28 | Tempus in religiōne cōnsūmō. | Ich verbringe Zeit bei der Götterverehrung. | T4-8 | eingetragen |
| 9 | W-B3-L66-21 | quippe quī, quae, quod | der/die/das ja | T4-9 | eingetragen |
| 10 | W-B3-L66-22 | (im Relativsatz im Konj.) | (leer) | T4-10 | bleibt leer: Zusatzzeile, keine eigene Bedeutung; bemerkung_bestand: „gehört im Druck zur Zeile W-B3-L66-21“ |

Ergebnis B: 9 von 10 eingetragen; 1 (W-B3-L66-22) bleibt laut Druck (T4-10) ohne eigene Bedeutung und trägt die Bemerkung „gehört im Druck zur Zeile W-B3-L66-21“. Weiter offen aus B: nichts.

## C. Auffälligkeiten des Buchs

Neue Dateien bestand/buch_auffaelligkeiten.json und .md: 32 Einträge (13 vermutete Druckfehler, 10 bandabweichende Schreibungen, 4 Darstellungsfragen unserer Dateien, 5 Gruppen verschiedener Wörter ohne Befund). empfehlung_fuer_app ist überall leer; sprachlich_ueblich ist nur bei sicherem Wissen gefüllt, sonst „unbekannt“. Keine Buchdaten wurden dafür geändert.

## D. Restliste und Ausgangsliste

- bestand/streitfaelle_rest.md: 15 Stellen „nicht entscheidbar“/„nicht geprüft“ (3 + 12), dazu 3 Stellen mit Restunsicherheit und 5 Hinweise auf weiter offene Punkte früherer Runden.
- bestand/streitfaelle_runde6_offen.md: Absatz „Stand 11.12.: abgearbeitet“ am Anfang ergänzt, Tabellen unverändert.

## E. Prüfungen am neu gebauten Bestand (Fassung 4)

Bau: skripte/bestand_v4/bauen.py, uebersicht.py (alle Checks OK, kein ABWEICHUNG im BERICHT.md), diff_v3_v4.py, bericht.py; Prüfskript skripte/feinarbeit6/f_pruefen.py:

- OK: Wörter 1753 (1753)
- OK: Schritte 205 (205)
- OK: Kann 496 (496)
- OK: Wortschatz-Ziele 67 (67)
- OK: Übungen 886 (886)
- OK: Einführungen 201
- OK: Einstiege 68
- OK: Kennungen woerter: 0 verschwunden, 0 neu (0/0)
- OK: Kennungen lernziele: 0 verschwunden, 0 neu (0/0)
- OK: Kennungen uebungen: 0 verschwunden, 0 neu (0/0)
- OK: Kennungen einfuehrungen: 0 verschwunden, 0 neu (0/0)
- OK: uebungen.json byte-gleich zu alt_v3
- OK: einfuehrungen.json byte-gleich zu alt_v3
- OK: lektionen.json inhaltsgleich zu alt_v3
- OK: Feld-Diff woerter.json = Protokoll (genau) (25 Felder; fehlt [] überzählig [])
- OK: Feld-Diff lernziele.json = Protokoll (genau) (2 Felder; fehlt [] überzählig [])
- OK: Diff uebungen/einfuehrungen/lektionen leer
- OK: buch_zusatz und buch_deutsch_block aller 1753 unverändert
- OK: Buchwortlaut (buch_latein/buch_deutsch) nur an den 12 protokollierten Einträgen verändert
- OK: Quelle band3_wortschatz_v1.json: 3 neue Latein-Werte im Bestand
- OK: Grammatikquelle L60/L64 = Bestand (quādam, fi-t)
- OK: lemmata -> woerter: jede wort_id trägt passende lemma_id
- OK: woerter -> lemmata: jede lemma_id existiert und jedes lernwort/kasten_stammform ist in auftreten
- OK: Kopien in lemmata.json (auftreten buch_latein/buch_deutsch) = woerter.json
- OK: lemmata.nicht_lemmatisiert buch_deutsch/buch_latein = woerter.json
- OK: lemmata stammformen_voll.angabe der 3 geänderten Lemmata = neuer buch_latein
- OK: grundform von L-fiducia/L-ignominia im Bestand
- OK: lernwort/kasten_stammform ohne lemma_id: 0
- OK: Wendungen: 293 mit kernwort_lemma_ids
- OK: gehoert_zu/weitere verweisen auf vorhandene IDs
- OK: Band-3-Wendungen mit leerem buch_deutsch: nur W-B3-L66-22 (['W-B3-L66-22'])
- OK: fuer_gpt Band 1 Formentabellen-Prüfdatei = Konsens
- OK: fuer_gpt Band 2 Formentabellen-Prüfdatei = Konsens
- OK: fuer_gpt Band 3 Formentabellen-Prüfdatei = Konsens
- OK: fuer_gpt Band 3 Wortschatz-Prüfdatei = aus band3_wortschatz_v1.json erzeugt
- OK: fuer_gpt Band 3 Grammatik L60-68 = Quelle
- OK: md5 der geschützten Dateien vorher = nachher (ohne lemmata.json) (11 Dateien geprüft)
- OK: lemmata.json geändert (protokollierte Einzelkorrekturen)
- OK: geänderte Dateien in latein/ = erwarteter Satz (9) (überzählig [] fehlt [])
- OK: keine Datei entfernt
- OK: streitfaelle_runde6_band2b-Datei des anderen Helfers nicht von mir angefasst

Dateien in latein/, deren md5 sich geändert hat: latein/band3/grammatik/band3_grammatik_L60-68_A.json, latein/band3/wortschatz/band3_wortschatz_v1.json, latein/bestand/BERICHT.md, latein/bestand/lemmata.json, latein/bestand/lernziele.json, latein/bestand/streitfaelle_runde6_offen.md, latein/bestand/woerter.json, latein/fuer_gpt/band3_grammatik_L60-68_A.json, latein/fuer_gpt/band3_wortschatz_v1_pruefdatei.txt.

Änderungen am Bau-Skript (bestand_v3 -> bestand_v4): bauen.py liest Feld deutsch_zuordnung und trägt buch_deutsch/bemerkung_bestand ein; uebersicht.py nimmt die 13 protokollierten Einträge aus dem Vergleich gegen Fassung 0 aus; bericht.py: Titel „Fassung 4“, neuer Abschnitt 1c, Satz zu den Wendungen angepasst, Pfade bestand_v4.

## Weiter offen

- Restliste streitfaelle_rest.md (15 Stellen).
- Der Wortschatz-Bestand Band 1 wurde nur an der Allgemeinen Ausgabe geprüft (Runde 1 und 6), nicht an Ausgabe C.
- fuer_gpt/band1_wortschatz_v3_pruefdatei.txt gehört noch zu Fassung v3 des Wortschatzes Band 1 (Quelle ist v4) und wurde nicht neu erzeugt, da Band 1 unverändert blieb; eine Band-2-Wortschatz-Prüfdatei gibt es nicht. Die Band-3-Prüfdatei zeigt die Zuordnung der zehn Wendungen nicht (sie gibt den Buchtext wieder).

