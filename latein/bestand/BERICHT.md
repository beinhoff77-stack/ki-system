# BERICHT Bestand Adeamus (Band 1-3)

Erzeugt mit /home/claude/skripte/bestand/bauen.py, uebersicht.py, bericht.py. Eingaben nur gelesen.

## 1. Summen

| | Band 1 | Band 2 | Band 3 | gesamt |
|---|---|---|---|---|
| Lektionen | 25 | 25 | 18 | 68 |
| Wörter/Einträge gesamt | 619 | 685 | 449 | 1753 |
| davon lernwort | 610 | 464 | 371 | 1445 |
| davon wendung | 0 | 124 | 78 | 202 |
| davon kasten_stammform | 0 | 97 | 0 | 97 |
| davon wortangabe_lektuere | 9 | 0 | 0 | 9 |
| Grammatikschritte | 78 | 64 | 50 | 192 |
| Kann-Aussagen | 177 | 192 | 108 | 477 |
| Wortschatz-Ziele | 24 | 25 | 18 | 67 |
| Übungen in Lektionen | 227 | 205 | 137 | 569 |
| Übungen in Zwischenabschnitten | 186 | 73 | 58 | 317 |
| Übungen gesamt | 413 | 278 | 195 | 886 |
| Zwischenabschnitte mit Übungen | 29 | 6 | 4 | 39 |
| Einführungsabschnitte (W/G-Kennungen) | 73 | 73 | 55 | 201 |
| Formentabellen (nur gezählt) | 19 | 56 | 38 | 113 |
| Stammformenzeilen (nur gezählt) | 109 | 232 | 335 | 676 |
| Einträge in lernziele.json (Schritte+Kann+Wortschatz) | 279 | 281 | 176 | 736 |

Band 1: Wendungen und Kastenzeilen sind in der Quelle nicht markiert, daher stehen alle 610 Zeilen L1-24 als "lernwort" (Wendungen = 0, Kasten = 0 ist ein Artefakt, keine Tatsache).

### Prüfung gegen Eingaben (nach Neuladen)

- B1 Vokabelzeilen: Eingabe 619 / Bestand 619 OK
- B2 Vokabelzeilen (Eingabe) = Zeilen mit pos: Eingabe 584 / Bestand 584 OK
- B2 Wörter = Zeilen + Wendungen aus Zeilen: Eingabe - / Bestand 685 OK
- B3 Vokabelzeilen (Eingabe) = Zeilen mit pos: Eingabe 376 / Bestand 376 OK
- B3 Wörter = Zeilen + Wendungen aus Zeilen: Eingabe - / Bestand 449 OK
- Schritte band1_grammatik_L01-12_neu.json: Eingabe 41 / Bestand 41 OK
- Kann band1_grammatik_L01-12_neu.json: Eingabe 94 / Bestand 94 OK
- Schritte band1_grammatik_L13-24_neu.json: Eingabe 37 / Bestand 37 OK
- Kann band1_grammatik_L13-24_neu.json: Eingabe 83 / Bestand 83 OK
- Schritte band2_grammatik_GPT.json: Eingabe 64 / Bestand 64 OK
- Kann band2_grammatik_GPT.json: Eingabe 192 / Bestand 192 OK
- Schritte band3_grammatik_L51-59_A.json: Eingabe 25 / Bestand 25 OK
- Kann band3_grammatik_L51-59_A.json: Eingabe 57 / Bestand 57 OK
- Schritte band3_grammatik_L60-68_A.json: Eingabe 25 / Bestand 25 OK
- Kann band3_grammatik_L60-68_A.json: Eingabe 51 / Bestand 51 OK
- B1 Übungen Lektionen: Eingabe 227 / Bestand 227 OK
- B1 Übungen Zwischenabschnitte: Eingabe 186 / Bestand 186 OK
- B2 Übungen gesamt (Eingabe summe): Eingabe 278 / Bestand 278 OK
- B3 Übungen gesamt (Eingabe summe): Eingabe 195 / Bestand 195 OK
- B1 Summe Lektionen-Übungen aus lektionen.json: Eingabe 227 / Bestand 227 OK

## 2. Auffälligkeiten

### Doppelte Kennungen (Suffix a/b vergeben)

- G-B1-L01-G3Fa (Band 1 L1, gedruckt "G3 F", Verb: 3. Person (a-/e-Konjugation))
- G-B1-L01-G3Fb (Band 1 L1, gedruckt "G3 F", Verb: 3. Person (esse))
- G-B3-L51-G2Fa (Band 3 L51, gedruckt "G2 F", Adverb)
- G-B3-L51-G2Fb (Band 3 L51, gedruckt "G2 F", Komparation (der Adverbien))

### Lektionen ohne Grammatikschritt

- Band 1 Lektion 25

### Schritte ohne Kann-Aussage

- keine

### Übungen ohne Schritt-Kandidat (Lektionsübungen / Zwischenabschnitte)

- Band 1: Lektionsübungen 227 von 227 ohne Kandidat; Zwischenabschnitt-Übungen 186 von 186 ohne Kandidat (nie zugeordnet, da keine einzelne Lektion)
- Band 2: Lektionsübungen 153 von 205 ohne Kandidat; Zwischenabschnitt-Übungen 73 von 73 ohne Kandidat (nie zugeordnet, da keine einzelne Lektion)
- Band 3: Lektionsübungen 99 von 137 ohne Kandidat; Zwischenabschnitt-Übungen 58 von 58 ohne Kandidat (nie zugeordnet, da keine einzelne Lektion)
- Band 2+3 Lektionsübungen ohne Kandidat nach Grund: {'mit Symbol W/WH/W1.. ohne passenden Schritt': 42, 'leer oder "-"': 92, 'nur Z/(L)/H/Zauberstab o. ä.': 118}

### Wörter mit gleichem Stichwort in mehreren Lektionen (für Zusammenführung)

Schlüssel = Stichwort ohne Längenzeichen/Groß-Klein; ohne art=wendung. Format: Stichwort | Band-Lektion (Art-Kürzel: l=lernwort, k=kasten, w=wortangabe). Band-1-Zeilen enthalten unmarkierte Wendungen.

- abdere | B1-L9(l), B1-L15(l), B2-L30(k)
- abesse | B1-L5(l), B1-L13(l)
- abīre | B1-L21(l), B2-L35(k)
- accēdere | B1-L13(l), B1-L15(l), B2-L34(k)
- accipere | B1-L21(l), B2-L30(k)
- adesse | B1-L5(l), B1-L13(l)
- adīre | B1-L21(l), B2-L35(k)
- adiuvāre | B2-L27(l), B2-L34(k)
- afficere | B1-L8(l), B1-L17(l), B2-L31(k)
- agere | B1-L6(l), B1-L18(l), B2-L39(k)
- alere | B1-L16(l), B2-L46(k)
- āmittere | B1-L9(l), B1-L19(l), B2-L30(k)
- aperīre | B1-L2(l), B1-L16(l), B2-L46(k)
- arcessere | B1-L12(l), B1-L13(l), B2-L33(k)
- augēre | B1-L19(l), B2-L30(k)
- bibere | B1-L12(l), B1-L19(l)
- capere | B1-L22(l), B2-L30(k)
- causa / causā | B1-L23(l), B3-L61(l)
- cēdere | B1-L20(l), B2-L34(k)
- claudere | B1-L5(l), B1-L21(l), B2-L30(k)
- cōgere | B1-L25(w), B2-L39(l)
- cōgnōscere | B1-L11(l), B1-L22(l), B2-L40(k)
- colere | B1-L4(l), B1-L13(l), B2-L36(k)
- colligere | B2-L29(l), B2-L32(k)
- compōnere | B1-L13(l), B1-L14(l), B2-L36(k)
- comprehendere | B1-L7(l), B1-L15(l), B2-L31(k)
- condere | B1-L15(l), B1-L15(l), B2-L30(k)
- cōnspicere | B1-L15(l), B1-L15(l), B2-L30(k)
- convenīre | B1-L10(l), B1-L19(l), B2-L31(k)
- convincere | B1-L7(l), B1-L19(l), B2-L31(k)
- crēdere | B1-L7(l), B1-L17(l), B2-L32(k)
- cum | B1-L9(l), B2-L37(l), B2-L37(l), B2-L39(l)
- cupere | B1-L4(l), B1-L13(l), B2-L33(k)
- currere | B1-L9(l), B1-L15(l), B2-L38(k)
- dare | B1-L6(l), B1-L15(l), B2-L30(k)
- dēcēdere | B1-L8(l), B1-L20(l), B2-L34(k)
- dēfendere | B1-L20(l), B2-L37(k)
- dēmittere | B1-L19(l), B2-L30(k)
- dēpōnere | B1-L11(l), B1-L14(l), B2-L36(k)
- dēscendere | B1-L12(l), B1-L16(l), B2-L37(k)
- dēsinere | B1-L11(l), B1-L14(l), B2-L36(k)
- dīcere | B1-L4(l), B1-L15(l), B2-L33(k)
- dīligere | B1-L10(l), B1-L24(l), B2-L32(k)
- docēre | B1-L3(l), B2-L31(k)
- dūcere | B1-L15(l), B1-L15(l), B2-L33(k)
- effugere | B1-L5(l), B1-L18(l)
- emere | B1-L4(l), B1-L21(l), B2-L38(k)
- esse | B1-L5(l), B1-L13(l)
- exstinguere | B2-L28(l), B2-L37(k)
- facere | B1-L4(l), B1-L15(l), B2-L31(k)
- fingere | B1-L16(l), B2-L37(k)
- flectere | B2-L28(l), B2-L35(k)
- fugere | B1-L6(l), B1-L18(l)
- gaudēre | B1-L1(l), B3-L60(l)
- gerere | B2-L26(l), B2-L31(k)
- hic / hīc | B1-L1(l), B2-L28(l)
- hortus | B1-L25(w), B3-L67(l)
- impōnere | B1-L18(l), B2-L36(k)
- incendere | B1-L4(l), B1-L20(l), B2-L33(k)
- incipere | B1-L5(l), B1-L22(l), B2-L39(k)
- inīre | B1-L21(l), B2-L35(k)
- īnstituere | B1-L14(l), B1-L20(l), B2-L40(k)
- intellegere | B1-L7(l), B1-L16(l), B2-L32(k)
- invenīre | B1-L12(l), B1-L15(l), B2-L31(k)
- īre | B1-L21(l), B2-L35(k)
- iubēre | B1-L17(l), B2-L34(k)
- latus / lātus | B2-L50(l), B3-L56(l)
- liber / līber | B1-L25(w), B2-L31(l), B2-L48(l)
- mittere | B1-L6(l), B1-L16(l), B2-L30(k)
- movēre | B1-L15(l), B2-L33(k)
- neglegere | B1-L15(l), B2-L32(k)
- occidere / occīdere | B2-L30(l), B2-L30(k), B2-L32(l)
- occurrere | B1-L6(l), B1-L20(l), B2-L38(k)
- opprimere | B2-L27(l), B2-L32(k)
- parcere | B1-L14(l), B1-L15(l)
- parere / parĕre / pārēre | B1-L2(l), B2-L28(l), B2-L37(k)
- pellere | B2-L27(l), B2-L34(k)
- perdere | B1-L13(l), B1-L17(l), B2-L32(k)
- pergere | B1-L13(l), B1-L17(l)
- permittere | B1-L20(l), B2-L30(k)
- pervenīre | B2-L29(l), B2-L31(k)
- petere | B1-L7(l), B1-L13(l), B2-L33(k)
- pōnere | B1-L18(l), B2-L36(k)
- pōscere | B1-L4(l), B1-L19(l)
- posse | B1-L6(l), B1-L13(l)
- possidēre | B1-L10(l), B1-L23(l), B2-L38(k)
- post | B1-L9(l), B3-L53(l)
- praeterīre | B1-L21(l), B2-L35(k)
- prōdesse | B1-L10(l), B1-L13(l)
- prōmittere | B2-L27(l), B2-L30(k)
- quaerere | B1-L12(l), B1-L14(l), B2-L33(k)
- quam | B1-L13(l), B2-L34(l)
- quī | B1-L12(l), B2-L47(l)
- quō | B1-L21(l), B3-L67(l)
- rapere | B1-L16(l), B2-L33(k)
- redīre | B1-L21(l), B2-L35(k)
- regere | B2-L27(l), B2-L36(k)
- relinquere | B1-L6(l), B1-L18(l), B2-L30(k)
- reprehendere | B1-L13(l), B1-L15(l), B2-L31(k)
- resistere | B1-L6(l), B1-L18(l)
- respondēre | B1-L3(l), B1-L16(l), B2-L35(k)
- restituere | B1-L21(l), B2-L40(k)
- retinēre | B1-L5(l), B2-L41(k)
- rīdēre | B1-L2(l), B1-L15(l), B2-L42(k)
- sedēre | B1-L1(l), B1-L23(l), B2-L38(k)
- sinere | B1-L21(l), B2-L36(k)
- sōl | B2-L36(l), B3-L57(l)
- solēre | B2-L37(l), B3-L60(l)
- stāre | B1-L9(l), B1-L18(l)
- subīre | B1-L21(l), B2-L35(k)
- sūmere | B1-L11(l), B1-L15(l), B2-L46(k)
- suscipere | B1-L18(l), B2-L39(k)
- sustinēre | B1-L14(l), B2-L41(k)
- tangere | B1-L15(l), B2-L38(k)
- tempestās | B1-L25(w), B2-L26(l)
- tollere | B1-L19(l), B2-L37(k)
- torquēre | B1-L17(l), B2-L42(k)
- trādere | B1-L16(l), B2-L32(k)
- trānsīre | B2-L29(l), B2-L35(k)
- ut | B1-L10(l), B2-L38(l)
- vendere | B1-L4(l), B1-L20(l), B2-L32(k)
- venīre | B1-L2(l), B1-L15(l), B2-L31(k)
- vertere | B1-L23(l), B2-L37(k)
- vidēre | B1-L5(l), B1-L15(l), B2-L42(k)
- vincere | B1-L7(l), B1-L15(l), B2-L31(k)

Summe: 125 Stichworte in mehreren Lektionen. Davon über mehrere Bände: 100.

Stichwort mehrfach innerhalb derselben Lektion (z. B. Lernwort und Kasten): 1

- animadvertere | B2-L30: W-B2-L30-09(lernwort), W-B2-L30-25(kasten_stammform)

### Leere Pflichtfelder

- woerter.buch_latein: 0 leer
- woerter.buch_deutsch: 10 leer (W-B3-L52-18, W-B3-L52-19, W-B3-L54-13, W-B3-L57-26, W-B3-L58-15, W-B3-L58-16, W-B3-L58-27, W-B3-L58-28, W-B3-L66-21, W-B3-L66-22)
- woerter.stichwort: 7 leer (W-B1-L17-06, W-B2-L43-10, W-B2-L43-11, W-B2-L47-06, W-B2-L47-12, W-B2-L47-15, W-B3-L66-22)
- lernziele(kann).text: 0 leer
- lernziele(kann).art: 0 leer
- lernziele(kann).titel: 0 leer
- lernziele(kann).seite: 0 leer
- lernziele(schritt).titel: 0 leer
- lernziele(schritt).seite: 0 leer
- lernziele(schritt).regel: 0 leer
- uebungen.taetigkeit: 0 leer
- uebungen.seite: 0 leer
- uebungen.nr: 0 leer

### Leere Felder, die im Bestand strukturell leer bleiben

- woerter.seite: Band 1 leer (Quelle hat keine Seite je Zeile/Lektion; nur Gesamt-Seitenbereich S. 150-177). Band 2/3: seite = Seite der Wortschatzliste der Lektion, nicht der Zeile.
- woerter.buch_zusatz: Band 1 leer (Quelle ohne dritte Spalte); in Band 2/3 nur an Stichwortzeilen, nie an Wendungen aus Zeilenumbruch.
- uebungen.thema/loesungsart/symbole: für alle 227 Lektionsübungen Band 1 leer (Quelle band1_uebungen_zaehlung.json hat nur nr+taetigkeit); daher 0 Schritt-Kandidaten in Band 1 Lektionen.
- lernziele.formen_anzahl: Band 2 überall 0 (64 Schritte), da band2_grammatik_GPT.json ohne Formentabellen geliefert wurde (Hinweis in quelle). Band 2 Formentabellen liegen nur gesammelt im Anhang (56 Tabellen).
- lernziele.voraussetzungen: leer bei 46 von 192 Schritten.
- Wortschatz-Ziel Lektion 25 Band 1: nicht angelegt (nur Wortangaben, keine Lernwörter).
- stichwort leer (7): Zeile beginnt mit Klammer, mechanische Regel liefert nichts, bleibt leer (z. B. "(in) memoriā tenēre", "(utrum) ... an ...?"); Liste siehe Pflichtfelder.

### Unterschiede der Feldformen zwischen den Bänden

- Wortschatz Band 1: lektionen[].nummer / .wortschatz[{latein,deutsch,deutsch_herkunft?}]; Band 2/3: lektionen[].nr/.seite/.anzahl/.woerter[{pos,latein,deutsch,zusatz,markierung,unsicher}] (Band 3 zusätzlich seitenhinweise).
- Wendungen: Band 1 eigene, unmarkierte Zeilen. Band 2 "\n" (zeilengleich latein/deutsch), teils als eigene Tabellenzeile (Markierung "eigene Tabellenzeile"). Band 3 eingerückte Zeilen ("  ..."), in der Zelle auch Umbrüche innerhalb von Lemma und Übersetzung; Zeilenzahl latein/deutsch daher oft ungleich.
- Kästen: Band 2 Markierung beginnt mit "Kasten"; Band 3 hat keine Kasten-Markierung (nur "umrahmter Kasten" gaudēre/audēre, Markierung beginnt mit "Randmarke"/"im selben Kasten"), daher in Band 3 keine kasten_stammform; Stammformen stehen dort in den Wortschatzzeilen selbst.
- Markierung: Band 2 "Randverweis S.nn", Band 3 "Marginale S.nn"/"Randmarke S.nn".
- Grammatik Seite: Band 1 L1-12 als String ("180"), sonst Zahl; Band 3 L60-68 2 Einträge als String. Im Bestand: reine Ziffern zu Zahl umgewandelt, sonst unverändert.
- Grammatik voraussetzungen: Band 2 ein String (Freitext), Band 1/3 Liste von Freitexten (teils mit Verweisen wie "L13 G1 F"); im Bestand überall Liste von Freitexten, nicht in Schritt-IDs aufgelöst.
- Grammatik Band 2: je Schritt genau 3 Kann-Aussagen (erkennen/bilden/uebersetzen), formen leer, buchbeispiele_kurz leer; Quelle ChatGPT-Fassung. Band 1/3: 1-3 Aussagen, mit Formen.
- Kennungen der Schritte: Band 1 G1..G4, G+; Band 2 zusätzlich WH, WH1, WH2, G S; Band 3 zusätzlich "G S/F", WH, "Geschafft", "G F" ("/" wurde zu "-", ergibt z. B. GS-F).
- Übungen: Band 1 Lektionen nur nr+taetigkeit; Band 1 Zwischenabschnitte stehen in band1_einstieg_wg.json (zwischenabschnitte, seiten als String z. B. "35-36"); Band 2/3 in band{N}_uebungen.json (zwischen_uebungen, seite Zahl). Band 2/3 zusätzlich unnummerierte textaufgaben (nicht als Übung übernommen; Anzahl je Lektion in lektionen.json).
- Übungs-Seite: B1 "seite" = Übungsseite (Startseite+2), B2/B3 "uebungsseite".
- symbole: Band 2 Trenner ",", Band 3 ";" und "/" ("W/G1"), leere Symbole Band 2 "-", Band 3 "".

### Nicht mechanisch ableitbar / Entscheidungen

- Band 3: 6 Stichwortzeilen mit Wendungen, bei denen lateinische und deutsche eingerückte Zeilenzahl verschieden ist: buch_deutsch der Wendungen leer, deutscher Block in 'buch_deutsch_block' der ersten Wendung, bemerkung_bestand gesetzt: W-B3-L52-17, W-B3-L54-12, W-B3-L57-25, W-B3-L58-14, W-B3-L58-26, W-B3-L66-20
- Wendungen als eigene Tabellenzeile (Band 2: 23, Band 3: 5) werden nach Markierung/Einrückung erkannt und per gehoert_zu an die vorangehende Stichwortzeile gehängt; z. B. W-B2-L29-26 'superāre (m. Abl.)\nvī superāre' bleibt ein Eintrag, Zuordnung unsicher.
- Band 3: Wendung 'quippe quī, quae, quod' + '(im Relativsatz im Konj.)' (L66) als zwei Wendungen getrennt, zweite ist Zusatz zur ersten (Zeilenzahl ungleich).
- Band 3 Stichwort-Zeilen mit mehreren Umbruchzeilen: buch_latein/buch_deutsch behalten die harten Umbrüche (\n); Stichwort wird aus der zusammengesetzten Zeile gebildet. Eingerückte Wendungen sind ohne führende Leerzeichen gespeichert.
- stichwort: Schnitt am ersten Komma, Klammer oder Semikolon (Semikolon ergänzt, da z. B. 'vehemēns;'); ein am Ende stehendes Genuszeichen (f/m/n/m/f) wird vom Stichwort abgetrennt und in genus gesetzt. Bei Wendungen/Sätzen ist stichwort die ganze Phrase.
- wortart_grob: nur Verb wenn Komma und Stammformen folgen und Stichwort auf -re/-rī/-sse/-lle endet (Längenzeichen ignoriert); Genus hat Vorrang (substantiv). Verben ohne Stammformen (z. B. Band 1 L1 'properāre'), Deponentien auf -ī ('ūtī', 'loquī'), Adjektive, Adverbien u. a. = 'sonst'. Zahlen: B1: verb 197, substantiv 157, sonst 265, B2: verb 252, substantiv 156, sonst 277, B3: verb 129, substantiv 110, sonst 210
- Band 1 Lernwörter mit Wortart 'sonst' sind überwiegend Verben ohne Stammformen (kein mechanisches Merkmal für Verb); Zahl: 89 Zeilen enden auf -re/-rī/-sse/-lle ohne Stammformen.
- ergaenzt_nicht_im_buch: 4 Einträge (Band 1 Lektion 25, Herkunft 'ergänzt, steht nicht im Buch'); Text in 'deutsch_herkunft'.
- Schritt-Kandidaten: nur exakte Übereinstimmung eines Symbol-Tokens mit der Kennung (erstes Wort von 'schritt', z. B. G1, G2, WH, WH1, G). 'W', 'W1', 'W2', 'W3' haben keinen Schritt (es gibt keine W-Schritte, nur WH) und bleiben ohne Kandidat; 'G' passt nur auf Schritte mit Kennung 'G'. Beim gleichen G1 in F und S werden beide Schritte genannt.
- Zwischenabschnitt-Übungen: ID Band 2/3 mit Lektionsbereich aus dem Titel (Z26-30, erste Zahl-Zahl-Gruppe); Band 1 mit erster Seite des Abschnitts (U-B1-Z35-05), weil mehrere Abschnitte denselben Lektionsbereich teilen. Schritt-Kandidaten leer.
- Lernziel-Felder: 'art' und 'text' gehören nur Kann-Einträgen; Schritt-Einträge (typ=schritt) tragen 'regel'. Kann-Einträge übernehmen titel/seite/voraussetzungen/formen_anzahl vom Schritt.
- Lernziele-Zahl in lektionen.json = Kann-Aussagen + 1 Wortschatz-Ziel (falls vorhanden); 'lernziele_kann' zählt nur Kann.
- startseite = seite_einstieg aus den einstieg_wg-Dateien (Lektionsstart). Nicht geprüft gegen Inhaltsverzeichnis.
- Nur gezählt, nicht umgebaut: Formentabellen/Stammformen; Band 1 aus formen_buch_konsens, Band 2/3 aus formentabellen_buch_A. Band 2 hat zusätzlich 'grundbegriffe' (38) nicht gezählt.
- Übernommene 'unsicher'-Vermerke der Quelle: Wörter 23, Grammatikschritte 65.
