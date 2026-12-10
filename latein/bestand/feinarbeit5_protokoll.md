# Protokoll Feinarbeit 5 (10.12.2026)

Aufgaben: A Streitfall-Entscheidungen Runde 1-4 nachtragen; B abgeleitete Felder (gehoert_zu, stichwort, wortart_grob, lemma_id) korrigieren; C Bestand als Fassung 3 neu bauen und prüfen. Skripte: /home/claude/skripte/feinarbeit5/ und /home/claude/skripte/bestand_v3/ (python3 -I).

## 0. Sicherungen und Aufbau

- Vor jeder Änderung Kopie mit Endung .vor_feinarbeit5 neben: die drei band{1,2,3}_formen_buch_konsens.json, die sechs fuer_gpt-Prüfdateien (je Band formentabellen_pruefdatei.json und stammformen_pruefdatei.txt) und streitfaelle_runde6_offen.md.
- Der alte Bestand (woerter, lernziele, uebungen, einfuehrungen, lektionen, BERICHT.md, zwischen_*.json) liegt in /home/claude/latein/bestand/alt_v2/.
- Nicht angefasst: uebung_ziel_zuordnung.json, uebung_ziel_zuordnung_bericht.md, uebung_ziel_nachbesserung_protokoll.md (anderer Helfer); stichwort_gruppen.json (liegt unverändert, durch lemmata.json abgelöst); A- und B-Quelldateien (Rohlesungen).
- Aufbau (Annahme zur Umsetzung des Auftrags "eine maßgebliche Fassung je Band"): die Dateien band{N}_formen_buch_konsens.json sind für alle drei Bände die einzige maßgebliche Fassung (Tabellen plus Stammformen). Für Band 2/3 enthielten sie vorher nur Tabellen; die Stammformen wurden aus A aufgebaut und Zeile für Zeile mit B verglichen (Status beide_gleich/entschieden/strittig). Neuer Status "entschieden" mit Feld "entscheidung". Die Prüfdateien in fuer_gpt sind Byte-Kopien (json) beziehungsweise aus den Konsens-Stammformen erzeugt (txt). Strukturwechsel: die Band-2/3-Formentabellen-Prüfdateien waren vorher Kopien von A, jetzt Kopien des Konsens.

## A. Entscheidungen Runde 1-4: Prüfung gegen die maßgebliche Fassung

75 Prüfpunkte (alle Stellen der Runden 1-4 einschließlich Zusätzen). Vorher in maßgeblicher Fassung: 63 in Ordnung, 12 fehlend oder noch strittig. Nachher: 74 in Ordnung, 1 ohne Befund (Runde 1 Nr.4 cōnspicere: kein Beschluss für Ausgabe C).

Vollständige Tabelle. Spalten: Runde | Stelle | Entscheidung (erwarteter Wert) | vorher in maßgeblicher Fassung | nachher.

| Runde | Stelle | Entscheidung | vorher | nachher |
|---|---|---|---|---|
| 1.1 | B1 L13 S.164 ūnus | ūnus, -a, -um; Gen. ūnīus, Dat. ūnī | in Ordnung; gefunden: ['ūnus, -a, -um; Gen. ūnīus, Dat. ūnī'] | in Ordnung |
| 1.1 | B1 L13 S.164 ūnus | ūnus, -a, -um; Gen. ūnīus, Dat. ūnī | in Ordnung; gefunden: ['ūnus, -a, -um; Gen. ūnīus, Dat. ūnī'] | in Ordnung |
| 1.2 | B1 L13 S.164 urbs | urbs, urbis f; Gen. Pl. urbium | in Ordnung; gefunden: ['urbs, urbis f; Gen. Pl. urbium'] | in Ordnung |
| 1.2 | B1 L13 S.164 urbs | urbs, urbis f; Gen. Pl. urbium | in Ordnung; gefunden: ['urbs, urbis f; Gen. Pl. urbium'] | in Ordnung |
| 1.3 | B1 L14 S.165 tam | tam (bei Adj.) | in Ordnung; gefunden: ['tam (bei Adj.)'] | in Ordnung |
| 1.3 | B1 L14 S.165 tam | tam (bei Adj.) | in Ordnung; gefunden: ['tam (bei Adj.)'] | in Ordnung |
| 1.4 | B1 L15 S.166 cōnspicere | (kein Beschluss für Ausgabe C) | FEHLT/offen (kein Beschluss: Befund gilt nur für Allgemeine Ausgabe (Form fehlt dort); Ausgabe C offen (Runde 6 Nr.9, 17)); gefunden: ['cōnspicere, cōnspiciō', 'cōnspicere, cōnspiciō, cōnspēxī'] | FEHLT/offen (kein Beschluss: Befund gilt nur für Allgemeine Ausgabe (Form fehlt dort); Ausgabe C offen (Runde 6 Nr.9, 17)) |
| 1.5 | B1 L15 S.166 mōns | mōns, montis m; Gen. Pl. montium | in Ordnung; gefunden: ['mōns, montis m; Gen. Pl. montium'] | in Ordnung |
| 1.5 | B1 L15 S.166 mōns | mōns, montis m; Gen. Pl. montium | in Ordnung; gefunden: ['mōns, montis m; Gen. Pl. montium'] | in Ordnung |
| 1.6 | B1 L16 S.168 īgnis | īgnis, īgnis m | in Ordnung; gefunden: ['īgnis, īgnis m'] | in Ordnung |
| 1.6 | B1 L16 S.168 īgnis | īgnis, īgnis m | in Ordnung; gefunden: ['īgnis, īgnis m'] | in Ordnung |
| 1.7 | B1 L17 S.169 iubēre | iubēre, iubeō, iūssī (m. Akk.) | in Ordnung; gefunden: ['iubēre, iubeō, iūssī (m. Akk.)'] | in Ordnung |
| 1.7 | B1 L17 S.169 iubēre | iubēre, iubeō, iūssī (m. Akk.) | in Ordnung; gefunden: ['iubēre, iubeō, iūssī (m. Akk.)'] | in Ordnung |
| 1.8 | B1 L18 S.170 agere (Deutsch) | tun; handeln, verhandeln; treiben | in Ordnung; gefunden: ['tun; handeln, verhandeln; treiben'] | in Ordnung |
| 1.8 | B1 L18 S.170 agere (Deutsch) | tun; handeln, verhandeln; treiben | in Ordnung; gefunden: ['tun; handeln, verhandeln; treiben'] | in Ordnung |
| 1.9 | B1 L18 S.170 intereā | intereā | in Ordnung; gefunden: ['intereā'] | in Ordnung |
| 1.9 | B1 L18 S.170 intereā | intereā | in Ordnung; gefunden: ['intereā'] | in Ordnung |
| 1.10 | B1 L19 S.171 nūllus | nūllus, -a, -um; Gen. nūllīus, Dat. nūllī | in Ordnung; gefunden: ['nūllus, -a, -um; Gen. nūllīus, Dat. nūllī'] | in Ordnung |
| 1.10 | B1 L19 S.171 nūllus | nūllus, -a, -um; Gen. nūllīus, Dat. nūllī | in Ordnung; gefunden: ['nūllus, -a, -um; Gen. nūllīus, Dat. nūllī'] | in Ordnung |
| 1.11 | B1 L21 S.173 ars | ars, artis f; Gen. Pl. artium | in Ordnung; gefunden: ['ars, artis f; Gen. Pl. artium'] | in Ordnung |
| 1.11 | B1 L21 S.173 ars | ars, artis f; Gen. Pl. artium | in Ordnung; gefunden: ['ars, artis f; Gen. Pl. artium'] | in Ordnung |
| 1.12 | B1 L23 S.176 īnfēlix | īnfēlix; Gen. īnfēlīcis | in Ordnung; gefunden: ['īnfēlix; Gen. īnfēlīcis'] | in Ordnung |
| 1.12 | B1 L23 S.176 īnfēlix | īnfēlix; Gen. īnfēlīcis | in Ordnung; gefunden: ['īnfēlix; Gen. īnfēlīcis'] | in Ordnung |
| 1.13 | B1 L5 S.154 fīlius | fīlius m | in Ordnung; gefunden: ['fīlius m'] | in Ordnung |
| 1.13 | B1 L5 S.154 fīlius | fīlius m | in Ordnung; gefunden: ['fīlius m'] | in Ordnung |
| 1.14 | B1 L9 S.159 vestis | vestis, vestis f; Gen. Pl. vestium | in Ordnung; gefunden: ['vestis, vestis f; Gen. Pl. vestium'] | in Ordnung |
| 1.14 | B1 L9 S.159 vestis | vestis, vestis f; Gen. Pl. vestium | in Ordnung; gefunden: ['vestis, vestis f; Gen. Pl. vestium'] | in Ordnung |
| 1.15 | B1 L3 S.152 quaesō (Latein) | quaesō/quaesumus | in Ordnung; gefunden: ['quaesō/quaesumus'] | in Ordnung |
| 1.15 | B1 L3 S.152 quaesō (Latein) | quaesō/quaesumus | in Ordnung; gefunden: ['quaesō/quaesumus'] | in Ordnung |
| 1.15 | B1 L3 S.152 quaesō (Deutsch) | (ich) bitte / wir bitten | in Ordnung; gefunden: ['(ich) bitte / wir bitten'] | in Ordnung |
| 1.15 | B1 L3 S.152 quaesō (Deutsch) | (ich) bitte / wir bitten | in Ordnung; gefunden: ['(ich) bitte / wir bitten'] | in Ordnung |
| 1.16 | B1 L7 S.157 intellegere | intellegere, intéllegō | in Ordnung; gefunden: ['intellegere, intéllegō'] | in Ordnung |
| 1.16 | B1 L7 S.157 intellegere | intellegere, intéllegō | in Ordnung; gefunden: ['intellegere, intéllegō'] | in Ordnung |
| 1.16 | B1 L16 S.168 intellegere | intellegere, intéllegō, intellēxī | in Ordnung; gefunden: ['intellegere, intéllegō, intellēxī'] | in Ordnung |
| 1.16 | B1 L16 S.168 intellegere | intellegere, intéllegō, intellēxī | in Ordnung; gefunden: ['intellegere, intéllegō, intellēxī'] | in Ordnung |
| 1.17 | B3 L51 S.112 inīquus, inīque ferre | inīquus, -a, -um inīque ferre | in Ordnung; gefunden: ['inīquus, -a, -um inīque ferre'] | in Ordnung |
| 1.17 | B3 L51 S.112 inīquus | inīquus, -a, -um | in Ordnung; gefunden: ['inīquus, -a, -um'] | in Ordnung |
| 1.17 | B3 L51 S.112 inīque ferre | inīque ferre | in Ordnung; gefunden: ['inīque ferre'] | in Ordnung |
| 1.18 | B3 L54 S.115 victōriā ēlātus (Deutsch) | stolz auf den Sieg/hochmütig wegen des Siegs | in Ordnung; gefunden: ['stolz auf den Sieg/hochmütig wegen des Siegs'] | in Ordnung |
| 1.18 | B3 L54 S.115 victōriā ēlātus (Deutsch) | stolz auf den Sieg/hochmütig wegen des Siegs | in Ordnung; gefunden: ['stolz auf den Sieg/hochmütig wegen des Siegs'] | in Ordnung |
| 1.19 | B3 L57 S.119 continēre (Deutsch) | zusammenhalten; festhalten, im Zaum halten; enthalten | in Ordnung; gefunden: ['zusammenhalten; festhalten, im Zaum halten; enthalten'] | in Ordnung |
| 1.19 | B3 L57 S.119 continēre (Deutsch) | zusammenhalten; festhalten, im Zaum halten; enthalten | in Ordnung; gefunden: ['zusammenhalten; festhalten, im Zaum halten; enthalten'] | in Ordnung |
| 2.1a | B1 S.249 īre, Präs. / Perf. 2. Sg. | īstī | FEHLT/offen; gefunden: ['īstī [strittig]'] | in Ordnung |
| 2.1b | B1 S.249 īre, Präs. / Perf. 2. Pl. | īstis | FEHLT/offen; gefunden: ['īstis [strittig]'] | in Ordnung |
| 2.1c | B1 S.249 īre, Inf. Präs. | īsse | FEHLT/offen; gefunden: ['īsse [strittig]'] | in Ordnung |
| 2.2 | B1 S.251 Nr.28 intellegere (Präsens) | intéllegō | in Ordnung; gefunden: ['intéllegō'] | in Ordnung |
| 2.3 | B1 S.251 Nr.28 neglegere (Präsens) | néglegō | in Ordnung; gefunden: ['néglegō'] | in Ordnung |
| 2.4 | B1 S.251 Nr.30 fingere (Perfekt) | fīnxī | in Ordnung; gefunden: ['fīnxī'] | in Ordnung |
| 2.5 | B1 S.252 Nr.40 tangere (Perfekt) | tétigī | in Ordnung; gefunden: ['tétigī'] | in Ordnung |
| 2.6 | B1 S.252 Zwischenüberschrift (Kons. Konjugation (ĭ)) | Kons. Konjugation (ĭ) | in Ordnung; gefunden: ['Kons. Konjugation (ĭ)'] | in Ordnung |
| 2.6 | B1 S.247 Spaltenüberschrift (kons. Konj. (ĭ)) | kons. Konj. (ĭ) | FEHLT/offen; gefunden: ['kons. Konj. (ī)'] | in Ordnung |
| 2.7 | B1 S.247 Präsens-Formen (voca-t, voca-nt, mone-t, mone-nt, audi-t \| vocā-s, vocā-mus, vocā-tis, monē-s, audī-s) | voca-t, voca-nt, mone-t, mone-nt, audi-t, vocā-s, vocā-mus, vocā-tis, monē-s, audī-s | in Ordnung; gefunden: ['voca-t, voca-nt, mone-t, mone-nt, audi-t, vocā-s, vocā-mus, vocā-tis, monē-s, audī-s'] | in Ordnung |
| 2.7 | B1 S.247 3. Pl. i-Konj. | audi-u-nt | in Ordnung; gefunden: ['audi-u-nt'] | in Ordnung |
| 2.8 | B3 L59 S.122 prīnceps | prīnceps, prīncipis m | in Ordnung; gefunden: ['prīnceps, prīncipis m'] | in Ordnung |
| 2.9 | B3 L59 S.122 proficīscī (Latein) | proficīscī, proficīscor, profectus sum | in Ordnung; gefunden: ['proficīscī, proficīscor, profectus sum'] | in Ordnung |
| 2.9 | B3 L59 S.122 proficīscī (Deutsch) | aufbrechen; marschieren; reisen | in Ordnung; gefunden: ['aufbrechen; marschieren; reisen'] | in Ordnung |
| 2.10 | B3 L60 S.123 cōnfīdere | cōnfīdere, cōnfīdō, cōnfīsus sum (m. Dat.) | in Ordnung; gefunden: ['cōnfīdere, cōnfīdō, cōnfīsus sum (m. Dat.)'] | in Ordnung |
| 2.10 | B3 L60 S.123 Deō cōnfīsus | Deō cōnfīsus | in Ordnung; gefunden: ['Deō cōnfīsus'] | in Ordnung |
| 2.11 | B3 L67 S.131 īnscrībere | īnscrībere, īnscrībō, īnscrīpsī, īnscrīptum | in Ordnung; gefunden: ['īnscrībere, īnscrībō, īnscrīpsī, īnscrīptum'] | in Ordnung |
| 2.12 | B3 L68 S.132 īnferior | īnferior, īnferius | in Ordnung; gefunden: ['īnferior, īnferius'] | in Ordnung |
| 3.1 | B2 S.263 Nr.50 fingere (Perfekt) | fīnxī | in Ordnung; gefunden: ['fīnxī'] | in Ordnung |
| 3.1 | B2 S.263 Nr.49 exstinguere (Perfekt) | exstīnxī | in Ordnung; gefunden: ['exstīnxī'] | in Ordnung |
| 3.2 | B2 S.266 Nr.95 visere | vīsere, vīsō, vīsī, – | FEHLT/offen; gefunden: ['visere, vīsō, vīsī, –'] | in Ordnung |
| 3.3 | B2 L28 S.156 parĕre | parĕre, pariō, peperī | in Ordnung; gefunden: ['parĕre, pariō, peperī'] | in Ordnung |
| 3.4 | B3 S.200 īgnōscere | īgnōscere, īgnōscō, īgnōvī, – | FEHLT/offen; gefunden: ['ignōscere, ignōscō, ignōvī, –'] | in Ordnung |
| 3.5 | B3 S.204 Nr.113 praecipere | praecipere, praecipiō, praecēpi, praeceptum | FEHLT/offen; gefunden: ['praecipere, praecipiō, praecēpī, praeceptum'] | in Ordnung |
| 3.6 | B3 S.206 Nr.164 ōdisse | ōdisse, –, odī | FEHLT/offen; gefunden: ['ōdisse, –, ōdī'] | in Ordnung |
| 3.7 | B3 S.198 docēre (Nr.12) | 12 docēre, doceō, docuī, doctum | in Ordnung; gefunden: ['12 docēre, doceō, docuī, doctum'] | in Ordnung |
| 3.8 | B3 S.206 Nr.150 cōnfīdere | cōnfīdere (m. Abl.), cōnfīdō, cōnfīsus sum | in Ordnung; gefunden: ['cōnfīdere (m. Abl.), cōnfīdō, cōnfīsus sum'] | in Ordnung |
| 3.Zusatz | B2 S.266 Nr.99 parere (ohne Zeichen auf e) | parere, pariō, peperī, partum | in Ordnung; gefunden: ['parere, pariō, peperī, partum'] | in Ordnung |
| 3.Zusatz | B3 S.204 Nr.111 parere (ohne Zeichen auf e) | parere, pariō, peperī, partum | in Ordnung; gefunden: ['parere, pariō, peperī, partum'] | in Ordnung |
| 4.a | B3 S.177 ācer, Dat. Sg. (m, f, n und dīves) | ācr-ī, ācr-ī, ācr-ī | FEHLT/offen; gefunden: ['(offen; A=ācr-ī \| B=ācr-is) [strittig], (offen; A=ācr-ī \| B=ācr-is) [strittig], ācr-ī'] | in Ordnung |
| 4.b | B3 S.185 dum (m. Ind. Präs.), Bedeutung | während (Übs. gleichzeitig zur übergeordneten Handlung) | FEHLT/offen; gefunden: ['(offen; A=während (Übs. gleichzeitig zur übergeordneten Handlung \| B=während (Übs. gleichzeitig z | in Ordnung |
| 4.c | B3 S.197 fierī, Präs. 1. Sg.\|2. Sg.\|3. Sg. | fī-ō, fī-s, fi-t | FEHLT/offen; gefunden: ['fī-ō, fī-s, (offen; A=fi-t \| B=fī-t) [strittig]'] | in Ordnung |
| 4.d | B3 S.197 Überschrift fierī | 11.3.5 fierī – „gemacht werden, werden; enstehen, geschehen“ | in Ordnung; gefunden: ['11.3.5 fierī – „gemacht werden, werden; enstehen, geschehen“'] | in Ordnung |

### Änderungsliste A (Datei | Kennung | Feld | alt | neu | Beleg)

| Datei | Stelle | Feld | alt | neu | Beleg |
|---|---|---|---|---|---|
| band1/formen/band1_formen_buch_konsens.json | Tabelle 9.1 S.247 (tabellen[15]) Spaltenkopf 5 | spalten[4] und 21 Zellen .spalte | kons. Konj. (ī) | kons. Konj. (ĭ) | Runde 2 Nr.6 (sicher): Spaltenüberschrift S.247 „kons. Konj. (ĭ)“ mit Breve (kein Makron); 22 Stellen (1 Kopf + 21 Zellbezüge) |
| band1/formen/band1_formen_buch_konsens.json | Tabelle 9.2.3 īre S.249, Inf. Präs. / Inf. Perf. | formen[1].status/entscheidung | wert īsse, status strittig (a=isse, b=īsse) | wert īsse (unverändert), status entschieden | Runde 2 Nr.1c |
| band1/formen/band1_formen_buch_konsens.json | Tabelle 9.2.3 īre S.249, Präs. / Perf. 2. Sg. | formen[1].status/entscheidung | wert īstī, status strittig (a=istī, b=īstī) | wert īstī (unverändert), status entschieden | Runde 2 Nr.1a |
| band1/formen/band1_formen_buch_konsens.json | Tabelle 9.2.3 īre S.249, Präs. / Perf. 2. Pl. | formen[1].status/entscheidung | wert īstis, status strittig (a=istis, b=īstis) | wert īstis (unverändert), status entschieden | Runde 2 Nr.1b |
| band1/formen/band1_formen_buch_konsens.json | S.251 Nr.(eingerückt) intellegere | status/entscheidung (praesens) | praesens intéllegō, status strittig (a=intellegō) | praesens intéllegō (unverändert), status entschieden | Runde 2 Nr.2 |
| band1/formen/band1_formen_buch_konsens.json | S.251 Nr.(eingerückt) neglegere | status/entscheidung (praesens) | praesens néglegō, status strittig (a=neglegō) | praesens néglegō (unverändert), status entschieden | Runde 2 Nr.3 |
| band1/formen/band1_formen_buch_konsens.json | S.251 Nr.30 fingere | status/entscheidung (perfekt) | perfekt fīnxī, status strittig (a=finxī) | perfekt fīnxī (unverändert), status entschieden | Runde 2 Nr.4 |
| band1/formen/band1_formen_buch_konsens.json | S.252 Nr.40 tangere | status/entscheidung (perfekt) | perfekt tétigī, status strittig (a=tetigī) | perfekt tétigī (unverändert), status entschieden | Runde 2 Nr.5 |
| band2/formen/band2_formen_buch_konsens.json | Stammformen S.263 Nr.50 fingere | perfekt | perfekt=fīnxī (Abschrift A, bisher maßgeblich) | perfekt=fīnxī | Runde 3 Nr.1 |
| band2/formen/band2_formen_buch_konsens.json | Stammformen S.266 Nr.95 visere | infinitiv | infinitiv=visere (Abschrift A, bisher maßgeblich) | infinitiv=vīsere | Runde 3 Nr.2 |
| band2/formen/band2_formen_buch_konsens.json | (ganze Datei) | stammformen, status_erklaerung, fassung, *_A | (Abschnitt fehlte; Stammformen nur in Abschrift A und stammformen_B) | 232 Zeilen neu aufgebaut aus A+B (230 beide_gleich, 0 strittig, 2 entschieden) | Aufbau: Konsens-Datei wird für Band 2/3 aus A erzeugt; A und B bleiben unverändert |
| band3/formen/band3_formen_buch_konsens.json | Stammformen S.200 Nr.(eingerückt) ignōscere | infinitiv; praesens; perfekt | infinitiv=ignōscere; praesens=ignōscō; perfekt=ignōvī (Abschrift A, bisher maßgeblich) | infinitiv=īgnōscere; praesens=īgnōscō; perfekt=īgnōvī | Runde 3 Nr.4 |
| band3/formen/band3_formen_buch_konsens.json | Stammformen S.204 Nr.(eingerückt) praecipere | perfekt | perfekt=praecēpī (Abschrift A, bisher maßgeblich) | perfekt=praecēpi | Runde 3 Nr.5 |
| band3/formen/band3_formen_buch_konsens.json | Stammformen S.206 Nr.164 ōdisse | perfekt | perfekt=ōdī (Abschrift A, bisher maßgeblich) | perfekt=odī | Runde 3 Nr.6 |
| band3/formen/band3_formen_buch_konsens.json | (ganze Datei) | stammformen, status_erklaerung, fassung, *_A | (Abschnitt fehlte; Stammformen nur in Abschrift A und stammformen_B) | 335 Zeilen neu aufgebaut aus A+B (330 beide_gleich, 2 strittig, 3 entschieden) | Aufbau: Konsens-Datei wird für Band 2/3 aus A erzeugt; A und B bleiben unverändert |
| band3/formen/band3_formen_buch_konsens.json | S.177 kons. Dekl. ācer, Dat. Sg. (m) | tabellen[3].zeilen[2].formen[0] | A=ācr-ī \| B=ācr-is (strittig, ohne Wert) | form=ācr-ī, status entschieden | Runde 4 a |
| band3/formen/band3_formen_buch_konsens.json | S.177 kons. Dekl. ācer, Dat. Sg. (f) | tabellen[3].zeilen[2].formen[1] | A=ācr-ī \| B=ācr-is (strittig, ohne Wert) | form=ācr-ī, status entschieden | Runde 4 a |
| band3/formen/band3_formen_buch_konsens.json | S.185 8.1 Subjunktionen mit Indikativ, temporal, dum (m. Ind. Präs.) | tabellen[24].zeilen[1].formen[1] | A=während (Übs. gleichzeitig zur übergeordneten Handlung \| B=während (Übs. gleichzeitig zur übergeordneten Handlung) (strittig, ohne Wert) | form=während (Übs. gleichzeitig zur übergeordneten Handlung), status entschieden | Runde 4 b |
| band3/formen/band3_formen_buch_konsens.json | S.197 fierī Präsens 3. Sg. | tabellen[37].zeilen[3].formen[0] | A=fi-t \| B=fī-t (strittig, ohne Wert) | form=fi-t, status entschieden | Runde 4 c |
| fuer_gpt/band{1,2,3}_formentabellen_pruefdatei.json | (ganze Datei) | Inhalt | Band 1: Kopie von band1_formen_buch_konsens.json (Stand vor Feinarbeit 1); Band 2/3: Kopie der Abschrift A | Kopie der jeweiligen Konsens-Datei (neuer Stand) | Aufbau: Prüfdatei = maßgebliche Fassung (Konsens) |
| fuer_gpt/band{1,2,3}_stammformen_pruefdatei.txt | (ganze Datei) | Inhalt | aus Stammformen von Konsens (B1) bzw. A (B2/B3) erzeugt | aus Stammformen der Konsens-Datei erzeugt (gleiches Zeilenformat), am Ende Liste der am Buch entschiedenen Stellen | Aufbau: Prüfdatei = maßgebliche Fassung (Konsens) |

Beobachtungen, nicht entschieden und nicht geändert: (1) W-B3-L65-11 "ōdisse, ōdī" und W-B3-L62-02 "praecēpī" tragen im Wortschatz Makron, der Anhang (S.204/206) druckt "praecēpi" und "odī" (Runde 3 Nr.5/6: im Anhang wie gedruckt führen). (2) Spaltenkopf "(ī)" statt "(ĭ)" steht auch in Band-2/3-Tabellen; Runde 2 Nr.6 gilt nur für Band 1. (3) Band 3 Stammformen: zwei Ellipsen-Zeilen ("…" gegen "...") bleiben im Status strittig, Wert aus A. (4) Zwölf Abweichungen der A/B-Rohabschriften von den entschiedenen Wortschatzwerten (abschriften_abweichungen.json) bleiben unverändert, Rohlesungen werden nicht angeglichen. Alle Wortschatz-Entscheidungen (Runde 1 Nr.1-3, 5-19; Runde 2 Nr.8-12; Runde 3 Nr.3) standen bereits richtig in band1 v4, band2 v1, band3 v1 und woerter.json; dort keine Änderung.

## B. Abgeleitete Felder in woerter.json

Wirkung (Feld-Diff alt_v2 gegen Fassung 3): {"geaenderte_felder": 139, "neue_felder": 1824, "entfallene_felder": 0, "neue_eintraege": 0, "entfallene_eintraege": 0}. Alle Änderungen kommen aus skripte/bestand_v3/korrekturen_abgeleitet.json; beim Bau prüft ein assert, dass der alte Wert zutrifft.

### B1 gehoert_zu bei Wendungen

53 Einträge geprüft (43 fachlich_zugeordnet, 10 unklar in lemmata.json, je einzeln gegengelesen); 51 geändert, 2 unverändert gelassen. Alter Wert bleibt in gehoert_zu_positionell; Mehrfach-Kernwörter in gehoert_zu_weitere (Regel: Inhaltswort/Substantiv zuerst); gehoert_zu_sicherheit nur bei mittel/zweifelhaft. Leeres gehoert_zu bedeutet: Zuordnung zweifelhaft (z. B. W-B2-L29-25).

| Kennung | buch_latein | gehoert_zu alt | gehoert_zu neu | weitere | Sicherheit | Beleg/Grund |
|---|---|---|---|---|---|---|
| W-B1-L02-24 | nōn dēbēre | W-B1-L02-23 | W-B1-L01-23 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war intrāre (falsch) |
| W-B1-L02-25 | salvēte! | W-B1-L02-23 | W-B1-L02-13 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war intrāre (falsch); salvēte! = Plural zu salvē! |
| W-B1-L03-15 | amīcōs fābulam docēre | W-B1-L03-14 | W-B1-L03-05 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war monēre (falsch) |
| W-B1-L05-24 | nōn iam | W-B1-L05-23 | W-B1-L02-19 |  | mittel | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war claudere (falsch); nōn iam = nicht mehr, Bedeutungsträger iam (mittel; Alternative nōn) |
| W-B1-L09-30 | in lectum sē abdere | W-B1-L09-29 | W-B1-L09-22 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war mūtāre (falsch) |
| W-B1-L13-33 | verba facere | W-B1-L13-31 | W-B1-L04-15 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war quam (falsch); Alternative verbum |
| W-B1-L14-30 | tempus agere | W-B1-L14-29 | W-B1-L06-12 |  | mittel | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war māter (falsch); Alternative tempus (mittel) |
| W-B1-L15-38 | ut dīcunt | W-B1-L15-37 | W-B1-L15-20 |  | mittel | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war neglegere (falsch); ut dīcunt (mittel; Alternative ut-1) |
| W-B1-L20-26 | mentem āmittere | W-B1-L20-25 | W-B1-L19-01 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war novus (falsch); Alternative mens |
| W-B1-L21-23 | mentem mūtāre | W-B1-L21-22 | W-B1-L09-29 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war sinere (falsch); Alternative mens |
| W-B1-L22-15 | multā nocte | W-B1-L22-14 | W-B1-L22-03 |  | mittel | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war pius (falsch); mittel |
| W-B1-L22-16 | prīmā nocte | W-B1-L22-14 | W-B1-L22-03 |  | mittel | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war pius (falsch); mittel; Alternative primus nicht lemmatisiert |
| W-B1-L22-17 | prīmā lūce | W-B1-L22-14 | W-B1-L19-25 |  | mittel | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war pius (falsch); mittel |
| W-B1-L22-18 | nūllo modō |  | W-B1-L12-22 | W-B1-L19-18 | hoch | lemmata.json unklar, eigene Beurteilung (Feinarbeit 5); nūllō modō: beide Wörter sind Lernwörter (modus L12, nūllus L19); Substantiv als Hauptkernwort |
| W-B1-L22-19 | meī, -ōrum m (Pl.) |  | W-B1-L20-15 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; ohne gehört_zu; meī = substantiviertes Plural von meus (fachlich eindeutig) |
| W-B1-L22-20 | et … et … |  | W-B1-L01-09 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; ohne gehört_zu; et … et … (fachlich eindeutig) |
| W-B1-L22-21 | ex eō tempore |  | W-B1-L11-25 | W-B1-L09-13, W-B1-L10-17 | hoch | lemmata.json unklar, eigene Beurteilung (Feinarbeit 5); ex eō tempore: Inhaltswort tempus als Hauptkernwort; ē/ex und is (eō) als weitere |
| W-B1-L22-22 | dē vītā dēcēdere |  | W-B1-L20-01 |  | mittel | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; ohne gehört_zu; dē vītā dēcēdere (mittel; Alternative vita) |
| W-B1-L22-23 | in mentem venīre |  | W-B1-L15-25 |  | mittel | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; ohne gehört_zu; in mentem venīre (mittel; Alternative mens) |
| W-B1-L23-17 | lacrimās tenēre | W-B1-L23-15 | W-B1-L17-05 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war iūrāre (falsch); Alternative lacrima |
| W-B1-L24-09 | procul ab urbe | W-B1-L24-08 | W-B1-L18-21 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war mūrus (falsch); Alternativen urbs, ā/ab |
| W-B2-L26-35 | pācem facere | W-B2-L26-34 | W-B1-L15-24 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war spērāre (falsch); Alternative pax |
| W-B2-L27-11 | rēs pūblica, reī pūblicae f | W-B2-L27-10 | W-B2-L26-11 | W-B2-L27-02 | hoch | lemmata.json unklar, eigene Beurteilung (Feinarbeit 5); rēs pūblica: feste Verbindung; rēs Hauptkernwort (Substantiv), pūblicus (Lernwort derselben Lektion, L27-02) weiteres |
| W-B2-L27-26 | ōrātiōnem habēre | W-B2-L27-25 | W-B1-L04-09 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war exilium (falsch); Alternative oratio |
| W-B2-L29-25 | Amīcus mihi auxilium negat. | W-B2-L29-24 |  |  | zweifelhaft | lemmata.json unklar, eigene Beurteilung (Feinarbeit 5); Beispielsatz Amīcus mihi auxilium negat.: enthält negāre (hier „verweigern“, B1 nur „leugnen; sagen, dass nicht“) und auxilium; zu welchem Lernwort der Satz im Buch gehört, ist aus den Daten nicht zu erkennen (steht unter ubī (Subj.), das im Satz nicht vorkommt) -> gehoert_zu bleibt leer (Zweifel), Wörter des Satzes in kernwort_lemma_ids |
| W-B2-L29-26 | superāre (m. Abl.) vī superāre | W-B2-L29-24 | W-B1-L15-33 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war ubī (falsch) |
| W-B2-L31-31 | mōre Graecōrum | W-B2-L31-30 | W-B1-L11-26 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war carmen (falsch) |
| W-B2-L34-31 | cōnsilium habēre | W-B2-L34-30 | W-B1-L04-09 |  | mittel | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war prōvincia (falsch); mittel; Alternative consilium |
| W-B2-L34-32 | homō dē plēbe | W-B2-L34-30 | W-B1-L16-07 | W-B1-L09-26 | hoch | lemmata.json unklar, eigene Beurteilung (Feinarbeit 5); homō dē plēbe: beide Nomen Lernwörter; homō Hauptkernwort |
| W-B2-L36-29 | diēs noctēsque | W-B2-L36-28 | W-B2-L26-12 | W-B1-L22-03 | hoch | lemmata.json unklar, eigene Beurteilung (Feinarbeit 5); diēs noctēsque: zwei gleichrangige Substantive; in Reihenfolge der Wendung |
| W-B2-L36-30 | sub monte | W-B2-L36-28 | W-B1-L15-11 | W-B1-L09-18 | hoch | lemmata.json unklar, eigene Beurteilung (Feinarbeit 5); sub monte: Substantiv mōns Hauptkernwort, Präposition sub weiteres |
| W-B2-L37-21 | ubī (prīmum) (m. Ind. Perf.) | W-B2-L37-20 | W-B2-L29-24 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war cum (prīmum) (Geschwistereintrag); Kernwort ubī in der Bedeutung sobald |
| W-B2-L37-22 | ut (prīmum) (m. Ind. Perf.) | W-B2-L37-20 | W-B1-L10-19 |  | mittel | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war cum (prīmum) (Geschwistereintrag); Kernwort ut (m. Ind. Perf.) = sobald; mittel |
| W-B2-L37-37 | dum haec geruntur | W-B2-L37-36 | W-B1-L24-04 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war ventus (falsch); Alternative gerere |
| W-B2-L39-25 | iterum atque iterum | W-B2-L39-24 | W-B1-L04-24 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war suprēmus (falsch) |
| W-B2-L40-17 | vocāre/dīcere (m. dopp. Akk.) | W-B2-L40-16 | W-B1-L02-06 | W-B2-L33-06 | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war ipse (falsch); Sammeleintrag mit zwei Verben |
| W-B2-L40-18 | putāre/dūcere/habēre (m. dopp. Akk.) | W-B2-L40-16 | W-B1-L17-16 | W-B2-L33-07, W-B1-L04-09 | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war ipse (falsch); Sammeleintrag mit drei Verben |
| W-B2-L40-19 | facere/reddere (m. dopp. Akk.) | W-B2-L40-16 | W-B2-L31-03 | W-B2-L39-21 | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war ipse (falsch); Sammeleintrag mit zwei Verben |
| W-B2-L40-20 | sē (pārem) praestāre | W-B2-L40-16 | W-B2-L35-18 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war ipse (falsch) |
| W-B2-L42-10 | crīminī dare (, quod) | W-B2-L42-09 | W-B2-L30-18 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war īgnōtus (falsch); Alternative crimen |
| W-B2-L42-21 | dī (Nom./Vok. Pl.) = deī | W-B2-L42-20 | W-B1-L04-03 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war praeceps (falsch) |
| W-B2-L42-22 | rēs bene ēvenit | W-B2-L42-20 | W-B2-L37-08 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war praeceps (falsch) |
| W-B2-L47-30 | salūtem dīcere | W-B2-L47-29 | W-B2-L33-06 |  | mittel | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war dēmōnstrāre (falsch); mittel; Alternative salus |
| W-B2-L47-31 | mē fugit | W-B2-L47-29 | W-B1-L18-02 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war dēmōnstrāre (falsch) |
| W-B2-L49-26 | terrā marīque | W-B2-L49-25 | W-B1-L15-10 | W-B1-L22-09 | hoch | lemmata.json unklar, eigene Beurteilung (Feinarbeit 5); terrā marīque: zwei gleichrangige Substantive; in Reihenfolge der Wendung |
| W-B2-L50-18 | in summō templō | W-B2-L50-17 | W-B1-L04-06 | W-B2-L32-10 | hoch | lemmata.json unklar, eigene Beurteilung (Feinarbeit 5); in summō templō: Substantiv templum Hauptkernwort, summus weiteres |
| W-B2-L50-19 | prōmissum praestāre | W-B2-L50-17 | W-B2-L35-18 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war cella (falsch) |
| W-B3-L53-26 | vim afferre | W-B3-L53-25 | W-B2-L49-12 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war venēnum (falsch); Alternative vis |
| W-B3-L56-16 | vellem/nōllem | W-B3-L56-15 | W-B3-L56-15 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu utinam beibehalten; enthaelt zugleich velle/nolle (Konj. vellem/nōllem) |
| W-B3-L56-17 | velim/nōlim | W-B3-L56-15 | W-B3-L56-15 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu utinam beibehalten; enthaelt zugleich velle/nolle (Konj. velim/nōlim) |
| W-B3-L57-29 | vel etiam | W-B3-L57-28 | W-B2-L27-13 | W-B1-L01-21 | hoch | lemmata.json unklar, eigene Beurteilung (Feinarbeit 5); vel etiam: zwei Adverbien/Partikeln, gleichrangig; in Reihenfolge der Wendung |
| W-B3-L59-23 | mihi persuāsum est (m. AcI) | W-B3-L59-22 | W-B2-L41-14 |  | hoch | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war captīvus (falsch) |
| W-B3-L61-21 | bonō animō esse | W-B3-L61-19 | W-B1-L13-11 |  | mittel | lemmata.json fachlich_zugeordnet, einzeln gegengelesen; gehört_zu war causā (falsch); mittel; Alternativen bonus, esse |

### B2 abgeschnittene stichwort-Felder (Skript: Stichwort endet an "(" im Wort oder ist leer)

| Kennung | buch_latein | stichwort alt | stichwort neu | formangaben alt | formangaben neu | Grund |
|---|---|---|---|---|---|---|
| W-B2-L37-32 | dext(e)r, dext(e)ra, dext(e)rum | dext | dext(e)r | (e)r, dext(e)ra, dext(e)rum | dext(e)ra, dext(e)rum | Stichwort bei „(“ im Wort abgeschnitten (dext); Wortform steht so im Buch |
| W-B2-L37-33 | dext(e)ra, -ae f | dext | dext(e)ra | (e)ra, -ae f | -ae f | Stichwort bei „(“ im Wort abgeschnitten (dext) |
| W-B3-L57-25 | sōl (-is) oriēns (-entis) m | sōl | sōl oriēns | (-is) oriēns (-entis) m | (-is) (-entis) m | Stichwort bei „(-is)“ abgeschnitten (sōl); zweites Wort oriēns gehört zum Stichwort |
| W-B3-L57-26 | sōl (-is) occidēns (-entis) m | sōl | sōl occidēns | (-is) occidēns (-entis) m | (-is) (-entis) m | Stichwort bei „(-is)“ abgeschnitten (sōl); zweites Wort occidēns gehört zum Stichwort |
| W-B3-L63-08 | exter(us), -era, -erum | exter | exter(us) | (us), -era, -erum | -era, -erum | Stichwort bei „(“ im Wort abgeschnitten (exter); Wortform exter(us) steht so im Buch |
| W-B1-L17-06 | (in) memoriā tenēre |  | in memoriā tenēre | (in) memoriā tenēre |  | Zeile beginnt mit Klammer, Stichwort war leer; Klammer-Zeichen entfernt, Wortlaut sonst gleich (Wendung) |
| W-B2-L43-10 | (līberōs) ēdere |  | līberōs ēdere | (līberōs) ēdere |  | Zeile beginnt mit Klammer, Stichwort war leer; Klammer-Zeichen entfernt (Wendung) |
| W-B2-L43-11 | (verba) ēdere |  | verba ēdere | (verba) ēdere |  | Zeile beginnt mit Klammer, Stichwort war leer; Klammer-Zeichen entfernt (Wendung) |
| W-B2-L47-06 | (id/hoc) restat, ut ... |  | id/hoc restat | (id/hoc) restat, ut ... | ut ... | Zeile beginnt mit Klammer, Stichwort war leer; Wortlaut bis zum Komma ohne Klammer-Zeichen, Rest in formangaben |
| W-B2-L47-12 | (utrum) ... an ...? |  | utrum ... an | (utrum) ... an ...? |  | Zeile beginnt mit Klammer, Stichwort war leer; Korrelativpaar utrum ... an (utrum im Buch eingeklammert) |
| W-B2-L47-15 | (utrum) ... an ... (indirekte Frage) |  | utrum ... an | (utrum) ... an ... (indirekte Frage) | (indirekte Frage) | Zeile beginnt mit Klammer, Stichwort war leer; Korrelativpaar utrum ... an, Zusatz in formangaben |

Bewusst leer: W-B3-L66-22 (im Relativsatz im Konj.): Grammatikhinweis „(im Relativsatz im Konj.)“ ohne lateinisches Wort; Stichwort bleibt leer

### B3 wortart_grob gegenüber lemmata.json

67 Abweichungen gefunden; 66 korrigiert, 1 bewusst belassen.

| Kennung | buch_latein | lemma_id | alt | neu | Grund |
|---|---|---|---|---|---|
| W-B1-L01-07 | est | L-esse | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L01-19 | sunt | L-esse | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L01-14 | properāre | L-properare | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L01-15 | labōrāre | L-laborare | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L01-16 | clāmāre | L-clamare | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L01-17 | sedēre | L-sedere | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L01-18 | gaudēre | L-gaudere | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L01-23 | dēbēre | L-debere | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L02-03 | cēnāre | L-cenare | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L02-06 | vocāre | L-vocare | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L02-08 | rīdēre | L-ridere | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L02-09 | imperāre | L-imperare | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L02-10 | pārēre | L-parere-1 | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L02-11 | cessāre | L-cessare | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L02-12 | salūtāre | L-salutare | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L02-14 | venīre | L-venire | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L02-15 | audīre | L-audire | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L02-16 | dormīre | L-dormire | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L02-17 | dēspērāre | L-desperare | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L02-22 | aperīre | L-aperire | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L02-23 | intrāre | L-intrare | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L03-02 | tacēre | L-tacere | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L03-03 | rogāre | L-rogare | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L03-04 | respondēre | L-respondere | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L03-05 | docēre | L-docere | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L03-07 | laudāre | L-laudare | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L03-10 | amāre | L-amare | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L03-11 | cūrāre | L-curare | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B3-L63-12 | cūrāre dare suscipere trādere (zusammengefasst durch geschweifte Klammer: (m. Gerundivum im Akk.)) | L-curare | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L03-13 | spectāre | L-spectare | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L03-14 | monēre | L-monere | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L03-21 | nārrāre | L-narrare | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L03-22 | quaesō/quaesumus | L-quaeso | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L04-07 | īgnōrāre | L-ignorare | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L04-09 | habēre | L-habere | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L04-10 | timēre | L-timere | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L08-18 | licet (m. Dat. und Inf.) | L-licet | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L17-07 | oportet, oportuit | L-oportet | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L18-13 | cōnstat, cōnstitit | L-constat | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B1-L23-04 | cēterī, -ae, -a | L-ceteri | verb | sonst | Regel hat das Wort fälschlich als Verb gelesen (Endung -rī/-lle) |
| W-B2-L26-29 | ōrāre | L-orare | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B2-L26-30 | indicāre | L-indicare | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B2-L26-34 | spērāre | L-sperare | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B2-L28-12 | ille, illa, illud | L-ille | verb | sonst | Regel hat das Wort fälschlich als Verb gelesen (Endung -rī/-lle) |
| W-B2-L30-26 | inquam/inquīs/inquit/ inquiunt | L-inquam | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B2-L35-29 | aestimāre | L-aestimare | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B2-L40-30 | interest (m. Gen.) | L-interesse | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B2-L47-22 | pudet, puduit (m. Akk. + Gen.) | L-pudet | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B3-L65-12 | fertur/feruntur (m. NcI) | L-ferre | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B2-L50-14 | āiō (āis, āit, āiunt) | L-aio | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B3-L52-17 | decet, decuit (m. Akk.) | L-decet | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B3-L59-05 | loquī, loquor, locūtus sum | L-loqui | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B3-L59-07 | proficīscī, proficīscor, profectus sum | L-proficisci | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B3-L59-11 | ūtī, ūtor, ūsus sum (m. Abl.) | L-uti | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B3-L59-12 | cōnsequī, cōnsequor, cōnsecūtus sum (m. Akk.) | L-consequi | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B3-L60-09 | impetrāre | L-impetrare | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B3-L60-15 | revertī, revertor, revertī | L-reverti | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B3-L62-07 | sequī, sequor, secūtus sum (m. Akk.) | L-sequi | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B3-L63-10 | patī, patior, passus sum | L-pati | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B3-L64-13 | īrāscī, īrāscor, īrātus sum | L-irasci | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B3-L65-24 | libet, libuit | L-libet | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B3-L67-02 | adipīscī, adipīscor, adeptus sum | L-adipisci | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B3-L67-03 | fruī, fruor, frūctus sum (m. Abl.) | L-frui | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B3-L67-07 | īnsequī, īnsequor, īnsecūtus sum (m. Akk.) | L-insequi | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B3-L67-24 | nāscī, nāscor, nātus sum | L-nasci | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |
| W-B3-L68-08 | alloquī, alloquor, allocūtus sum | L-alloqui | sonst | verb | mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht |

Bewusst unverändert: W-B2-L46-09 rēs gestae, rērum gestārum f (Pl.) bleibt substantiv: rēs gestae, rērum gestārum f (Pl.) ist ein Substantiv (Genus f angegeben, Pluralwort, feste Verbindung); „mehrwortausdruck“ ist eine Strukturangabe des Lemma-Helfers, keine Wortart; im groben Schema (verb/substantiv/sonst) bleibt substantiv. Das weicht von der Annahme des Lemma-Helfers ab.

### B4 Wendungen mit leerem buch_deutsch

Statt der genannten drei sind es zehn (W-B3-L52-18, -19, L54-13, L57-26, L58-15, -16, -27, -28, L66-21, -22), schon in BERICHT.md Fassung 2 so geführt. In keiner Quelle (v1, A, B) ist die deutsche Zeile leer; die Zuordnung der deutschen Zeilen zu den Wendungen ist mehrdeutig. Nichts ergänzt. Neue Tabelle 4 in streitfaelle_runde6_offen.md ("am Buch prüfen: Bedeutung vorhanden?").

### B5 auffaelligkeiten aus lemmata.json

Von 8 fehlte nur L-redire (W-B2-L35-07, "zurückgehen" gegen B1 L21-09 "zurückgehen, zurückkehren"); als Tabelle 5 an streitfaelle_runde6_offen.md angehängt. Die übrigen 7 stehen bereits in Tabelle 1-3. In runde6_offen wurden nur Zeilen angehängt; sonst nichts verändert.

### B6 Neue Felder

lemma_id bei lernwort/kasten_stammform (1451), kernwort_lemma_ids bei Wendungen (293), entspricht_lemma_id bei Wortangaben der Lektüre (4 mit Wert).

## C. Prüfungen am neu gebauten Bestand (Fassung 3)

Bau: bauen.py, uebersicht.py (alle Checks OK), diff_v2_v3.py, bericht.py aus skripte/bestand_v3. Prüfskript c_pruefen.py:

- OK: Wörter 1753
- OK: Schritte 205
- OK: Kann 496
- OK: Wortschatz-Ziele 67
- OK: Übungen 886
- OK: Einführungen 201
- OK: Einstiege 68
- OK: Kennungen woerter: 0 verschwunden, 0 neu
- OK: Kennungen lernziele: 0 verschwunden, 0 neu
- OK: Kennungen uebungen: 0 verschwunden, 0 neu
- OK: Kennungen einfuehrungen: 0 verschwunden, 0 neu
- OK: lernziele.json byte-gleich zu alt_v2
- OK: uebungen.json byte-gleich zu alt_v2
- OK: einfuehrungen.json byte-gleich zu alt_v2
- OK: Buchwortlaut aller 1753 byte-gleich zu Fassung 2
- OK: keine Änderung außerhalb der Fassung-3-Felder
- OK: jede wort_id aus lemmata trägt passende lemma_id
- OK: jede lemma_id existiert in lemmata.json
- OK: lernwort/kasten_stammform ohne lemma_id: 0
- OK: kernwort_lemma_ids existieren
- OK: Wendungen: 293 mit kernwort_lemma_ids
- OK: gehoert_zu/weitere verweisen auf vorhandene IDs
- OK: fuer_gpt Band 1 Formentabellen-Prüfdatei = Konsens
- OK: fuer_gpt Band 2 Formentabellen-Prüfdatei = Konsens
- OK: fuer_gpt Band 3 Formentabellen-Prüfdatei = Konsens

Kennungen vorher/nachher: 0 verschwunden, 0 neu. lernziele, uebungen, einfuehrungen byte-gleich zu Fassung 2. lektionen.json: 2 geänderte Felder (formen_quelle Band 2/3: jetzt Konsens).

## Offen

- Runde 1 Nr.4 cōnspicere: Beschluss gilt nur für die Allgemeine Ausgabe; Ausgabe C am Buch prüfen.
- ōdī/praecēpī: Wortschatz mit Makron, Anhang wie gedruckt ohne; am Buch klären, ob Wortschatz angepasst werden soll.
- Band-2/3-Tabellen mit Spaltenkopf (ī): am Buch prüfen.
- Zwei Ellipsen-Zeilen Band 3 strittig; zehn Wendungen ohne Bedeutung (Tabelle 4); L-redire (Tabelle 5).
- 13 Zuordnungen mit gehoert_zu_sicherheit mittel/zweifelhaft; W-B2-L29-25 ohne gehoert_zu.

