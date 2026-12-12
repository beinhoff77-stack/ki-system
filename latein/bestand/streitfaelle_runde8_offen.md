# Streitfälle Runde 8 (offen) – Längenzeichen-Abgleich der Grammatik gegen den geprüften Wortschatz (Teil B)

**Stand 12.12.: Klassen „sehr wahrscheinlich“ und „möglich“ am Druckbild geprüft, Ergebnis siehe streitfaelle_runde8_band1_2.md und streitfaelle_runde8_band3.md (Einarbeitung: feinarbeit8_protokoll.md); die 298 Fälle „wahrscheinlich echte Formvariante“ sind NICHT einzeln geprüft (Stichprobe der Prüfer auf den geöffneten Seiten: alle richtig).** Ergebnis der Prüfung: von 44 Zeilen der Klassen „sehr wahrscheinlich Fehler“ (17) und „möglich“ (27) waren 22 Zeilen Fehler der Datei (berichtigt), 22 Zeilen sind Eigenheiten des Buchs (Datei richtig, Buch druckt so; erfasst in buch_auffaelligkeiten.json, Gruppe E). Der Satz „Nichts davon ist eingearbeitet“ unten gilt für den Stand vom Morgen des 12.12.; die Tabellen in Abschnitt 3 und 4 sind unverändert der damalige Stand (Zählung der Zeilen nach Einarbeitung: siehe feinarbeit8_protokoll.md, Abschnitt D).

Stand 12.12.2026. Skripte: /home/claude/skripte/feinarbeit7/laengen_lib.py, laengen_pruefen.py, laengen_bericht.py, handurteile.py, laengen_ausgabe.py (python3 -I). Maschinenlesbar: streitfaelle_runde8_offen.json (alle Verdachtsfälle, Prüfumfang, Recall-Test).

**Nichts davon ist eingearbeitet.** Alle Einträge sind Hinweise für die Prüfung am Druckbild; die Grammatikdateien stehen nach Teil A (Runde 7). Einschätzung = Urteil nach Handsortierung der Trefferliste, kein Beleg.

## 1. Zahlen

**Referenzmaterial (geprüft):** woerter.json (1753 Einträge), lemmata.json (1272 Lemmata, Grundform und Stammformen), Anhang band1/2/3_formen_buch_konsens.json (5791 Tabellenzellen, 2447 Stammformen-Felder); zusammen 4297 verschiedene Wortformen mit Zeichen (4213 ohne Zeichen). Zellen mit Status nur_in_A/strittig sind als schwächer gekennzeichnet, aber mitgezählt.

**Prüfumfang Grammatik** (sechs Dateien, Felder formen, buchbeispiele_kurz[].lat, regel, titel, kann[].text; Vorkommen = einzelne Wortformen im Text, Fragmente wie "-ēbā-" und Wörter unter 3 Buchstaben ausgenommen):

| | Band 1 | Band 2 | Band 3 | gesamt |
|---|---|---|---|---|
| Lateinische Wortformen geprüft (Vorkommen) | 5854 | 5840 | 3706 | 15400 |
| davon exakt mit denselben Zeichen belegt | 5403 | 5357 | 3291 | 14051 |
| davon Stamm (≥4 Buchstaben) belegt, Endung anders | 195 | 240 | 293 | 728 |
| davon Klasse 1: gleiche Buchstaben, andere Zeichen | 33 | 8 | 11 | 52 |
| davon Klasse 2: Stamm gleich, andere Zeichen im Stamm | 107 | 87 | 60 | 254 |
| davon unprüfbar (kein geprüftes Gegenstück) | 116 | 148 | 51 | 315 |
| Verschiedene lateinische Wortformen (distinkt) | 1004 | 1229 | 748 | 2443 |
| davon unprüfbar (distinkt) | 57 | 81 | 32 | 161 |
| nicht ausgewertet: Fließtext ohne Zeichen und ohne Treffer (überwiegend Deutsch) | 4184 | 4126 | 2447 | 10757 |
| nicht ausgewertet: Wörter unter 3 Buchstaben | 1608 | 1496 | 679 | 3783 |

Hinweis: Die Unprüfbaren sind überwiegend Eigennamen (Mārcus, Rūfus, Aenēās, Menelāus, Cicerō …), Fachwörter und Formen, die im Anhang nicht als Tabellenzelle stehen (z. B. Gen. Sg. von Namen). Häufigste: siehe Abschnitt 6.

**Verdachtsfälle** (eine Zeile = Wortform an einer Fundstelle; eine Stelle kann mehreren Klassen angehören und steht dann in beiden Spalten):

| Band | Klasse | sehr wahrscheinlich Fehler | möglich | wahrscheinlich echte Formvariante | ausgeschlossen (deutsch/Fachwort) |
|---|---|---|---|---|---|
| 1 | 1 gleiche Buchstaben | 2 | 1 | 28 | 8 |
| 1 | 2 Stamm | 3 | 1 | 101 | 0 |
| 1 | 3 Muster | 2 | 0 | 21 | 0 |
| 2 | 1 gleiche Buchstaben | 3 | 16 | 2 | 3 |
| 2 | 2 Stamm | 2 | 4 | 82 | 0 |
| 2 | 3 Muster | 0 | 0 | 1 | 0 |
| 3 | 1 gleiche Buchstaben | 5 | 4 | 6 | 1 |
| 3 | 2 Stamm | 2 | 1 | 57 | 0 |
| 3 | 3 Muster | 2 | 0 | 0 | 0 |
| alle | Zeilen ohne Doppelzählung | 17 | 27 | 298 | 12 |

Betroffene Buchseiten (Grammatikseiten insgesamt in den sechs Dateien: 135): **24 Seiten** mit Zeilen der Einschätzung "sehr wahrscheinlich Fehler" oder "möglich" (B1 S.192, B1 S.195, B1 S.226, B1 S.234, B2 S.188, B2 S.196, B2 S.200, B2 S.202, B2 S.203, B2 S.211, B2 S.212, B2 S.213, B2 S.215, B2 S.219, B2 S.227, B2 S.230, B2 S.233, B3 S.138, B3 S.139, B3 S.149, B3 S.153, B3 S.161, B3 S.165, B3 S.168); 89 Seiten mit irgendeiner Markierung (einschließlich der erklärbaren).

## 2. Verfahren (Kurzfassung) und Güte

- 1. Normalisierung: Kleinschreibung, Trennstriche weg (vocāv-ī -> vocāvī), Längenzeichen/Breve entfernt für den Buchstabenvergleich.
- 2. Klasse 1: Buchstabenfolge ohne Zeichen kommt im geprüften Material vor, die Wortform mit genau diesen Zeichen aber nicht. Nur wo die Form exakt belegt ist, gilt sie als geprüft (deshalb ist Nominativ -a gegen Ablativ -ā kein Treffer, wenn beide im Material stehen).
- 3. Klasse 2: die Wortform beginnt mit mindestens 4 Buchstaben einer geprüften Form (Referenz höchstens 3 Buchstaben länger als der gemeinsame Anfang), die Zeichen im gemeinsamen Teil unterscheiden sich und keine Referenzform passt exakt. Maschinell als erklärbar markiert (wahrscheinlich echte Formvariante): Kürzung vor auslautendem -t/-m/-r und vor -nt/-nd/-ns, Kürzung vor Vokal, Auslautkürzung der Referenz (Nom. ōrātor gegen ōrātōrem), Unterschied nur im letzten gemeinsamen Vokal (Endung wechselt, Perfektstämme mit angehängter Endung).
- 4. Klasse 3 (Muster): (a) Vokal vor gn ohne Längenzeichen – alle 32 geprüften Formen mit Vokal+gn tragen es; (b) langer Vokal vor Vokal, wenn diese Folge im geprüften Material nicht vorkommt; (c) Endungen/Bildungssilben aus den Anhangstabellen (Fragmente wie -ēbā-, -rīs- ergaben nur Scheintreffer – Breve ĕ, Perfektstamm rīs-, Buchstaben a-/o- –, deshalb nicht aufgeführt; Endungen mit Trennstrich innerhalb von Zellen: kein Treffer).
- 5. Sprache: Fließtext in Erklärtexten ist größtenteils Deutsch. Wörter ohne Längenzeichen im Fließtext werden nur auf Klasse 1 geprüft (Klasse 2 nur für drei von Hand bestätigte Latein-Formen: cupite, misissem, narrat); Wörter in deutschen Anführungszeichen, mit Umlaut oder im deutschen Wortschatz des Projekts sind ausgenommen.
- 6. Handsortierung: alle Klasse-1-Treffer, alle nicht erklärbaren Klasse-2-Treffer und alle Klasse-3-Treffer wurden einzeln gelesen (handurteile.py hält die Begründung je Wortform).

**Gütetest am Altstand:** das Skript wurde auf den Stand vor Runde 7 (Dateien *.vor_feinarbeit7) angewendet. Die 17 in Runde 7 am Druckbild bestätigten Fehlerstellen in den geprüften Feldern (filius ×3, vidēō, magnus, ūnius ×3, ignōrat, ignōrāvit, cōnfidere ×2, cōnfidō, reverti, supplicīō, dignus ×2): **17 von 17 gefunden**; davon 15 Zeilen mit Einschätzung "sehr wahrscheinlich Fehler", der Rest "möglich" (Fließtext ohne Zeichen). Nicht geprüfte Feldart: dignī im Vermerk (unsicher). Falsch-Positiv-Rate lässt sich nicht beziffern, bis das Druckbild die Liste bestätigt; Erwartung: ein Teil der "möglich"-Zeilen sind Eigenarten des Buchs (z. B. Fachbegriffe ohne Zeichen).

## 3. Zu prüfen am Buch: sehr wahrscheinlich Fehler und möglich (nach Band und Seite)

Spalten: Wortform = so in der Grammatikdatei; Vergleich = geprüfte Form mit Quelle (Kennung/Datei); Kl. = Klasse; Hinweis = Begründung der Einschätzung, gegebenenfalls andere Schreibweisen derselben Buchstabenfolge in der Grammatik selbst.

### Band 1

| Seite | Lekt. | G-Kennung | Feld | Wortform | Vergleichsform (Quelle) | Kl. | Einschätzung | Hinweis |
|---|---|---|---|---|---|---|---|---|
| 192-193 | 6 | G-B1-L06-G1S | buchbeispiele_kurz[1].lat | narrat | nārrāre (W-B1-L03-21 (wortschatz_lernwort)) | 2 | sehr wahrscheinlich Fehler | Wortschatz W-B1-L03-21: nārrāre; Grammatik Band 1 L18 schreibt nārrant, L06 narrat/narrāre ohne ā (innerhalb der Grammatik uneinheitlich) |
| 192-193 | 6 | G-B1-L06-G1S | regel | narrat | nārrāre (W-B1-L03-21 (wortschatz_lernwort)) | 2 | sehr wahrscheinlich Fehler | Wortschatz W-B1-L03-21: nārrāre; Grammatik Band 1 L18 schreibt nārrant, L06 narrat/narrāre ohne ā (innerhalb der Grammatik uneinheitlich) |
| 192-193 | 6 | G-B1-L06-G1S | regel | narrāre | nārrāre (W-B1-L03-21 (wortschatz_lernwort)) | 1 | sehr wahrscheinlich Fehler | Wortschatz W-B1-L03-21: nārrāre; Grammatik Band 1 L18 nārrant; hier narrāre ohne ā Grammatik intern: narrāre ×1, nārrāre ×1. |
| 195 | 7 | G-B1-L07-G2F | regel | signum | sīgnum (W-B1-L07-01 (wortschatz_lernwort)) | 1,3 | sehr wahrscheinlich Fehler | sīgnum im Wortschatz W-B1-L07-01; hier ohne ī (Muster: Vokal vor gn) |
| 195 | 7 | G-B1-L07-G2F | regel | signī | sīgnum (W-B1-L07-01 (wortschatz_lernwort)) | 2,3 | sehr wahrscheinlich Fehler | sīgnum im Wortschatz W-B1-L07-01; hier ohne ī (Muster: Vokal vor gn) |
| 226 | 21 | G-B1-L21-G2F | formen[0].zeilen[1][2] | istis | istīs (band2_formen_buch_konsens.json S.245 3.3 Demonstrativpronomina / 3.3.1); īstis (band1_formen_buch_konsens.json S.249 9.2.3 īre – „gehen“ / Präs. / Per) | 1 | möglich | Anhang (alle drei Bände) schreibt īstis/īstī; Lektionsseite S.226 evtl. abweichend; Zellen istī und istis gemeinsam am Buch prüfen |
| 234 | 24 | G-B1-L24-G1S | buchbeispiele_kurz[1].lat | cōnspexit | cōnspexī (band2_formen_buch_konsens.json S.266 Nr.98 (anhang_stamm_perfekt)); cōnspēxī (W-B1-L15-19 (wortschatz_kasten_stammform)) | 2 | möglich | Vergleichsmaterial selbst uneinheitlich (cōnspexī und cōnspēxī beide im geprüften Bestand); in der Grammatik cōnspexit gegen cōnspēxit/cōnspēxisset Grammatik intern: cōnspexit ×1, cōnspēxit ×1. |

### Band 2

| Seite | Lekt. | G-Kennung | Feld | Wortform | Vergleichsform (Quelle) | Kl. | Einschätzung | Hinweis |
|---|---|---|---|---|---|---|---|---|
| 188 | 27 | G-B2-L27-G1S | kann[0].text | Verbi | verbī (band1_formen_buch_konsens.json S.240 1 Substantive – a-Dekl. / o-Dekl.) | 1 | möglich | Fachbegriff "Genus Verbi" ohne ī; Anhang S.240 hat Gen. Sg. verbī |
| 188 | 27 | G-B2-L27-G1S | regel | Verbi | verbī (band1_formen_buch_konsens.json S.240 1 Substantive – a-Dekl. / o-Dekl.) | 1 | möglich | Fachbegriff "Genus Verbi" ohne ī; Anhang S.240 hat Gen. Sg. verbī |
| 196 | 29 | G-B2-L29-G2F | buchbeispiele_kurz[2].lat | undēsexāgintā | unde (W-B1-L21-06 (wortschatz_lernwort)); undecim (band2_formen_buch_konsens.json S.247 4.2 1–2000* / XI (anhang_tabelle)) | 2 | möglich | Vergleichskandidaten undecim/ūndecim (anderes Wort); undēsexāgintā selbst im geprüften Material nicht belegt: prüfen |
| 196 | 29 | G-B2-L29-G2F | formen[2].zeilen[9][2] | mille | mīlle (W-B1-L04-19 (wortschatz_lernwort)) | 1 | möglich | Wortschatz W-B1-L04-19 schreibt mīlle (auffällig); Grammatik mille in Erklärtext/Tabelle; Vergleichsform selbst prüfen |
| 196 | 29 | G-B2-L29-G2F | kann[2].text | mille | mīlle (W-B1-L04-19 (wortschatz_lernwort)) | 1 | möglich | Wortschatz W-B1-L04-19 schreibt mīlle (auffällig); Grammatik mille in Erklärtext/Tabelle; Vergleichsform selbst prüfen |
| 196 | 29 | G-B2-L29-G2F | regel | mille ×2 | mīlle (W-B1-L04-19 (wortschatz_lernwort)) | 1 | möglich | Wortschatz W-B1-L04-19 schreibt mīlle (auffällig); Grammatik mille in Erklärtext/Tabelle; Vergleichsform selbst prüfen |
| 196 | 29 | G-B2-L29-G2F | regel | nōn-gentēsimus | nongentēsimus (band2_formen_buch_konsens.json S.247 4.2 1–2000* / DCCCC (anhang_tabel) | 1 | möglich | Anhang S.247: nongentēsimus; Grammatik nōn-gentēsimus Grammatik intern: nōngentēsimus ×1, nongentēsimus ×1. |
| 196 | 29 | G-B2-L29-G2F | regel | undēsexāgintā | unde (W-B1-L21-06 (wortschatz_lernwort)); undecim (band2_formen_buch_konsens.json S.247 4.2 1–2000* / XI (anhang_tabelle)) | 2 | möglich | Vergleichskandidaten undecim/ūndecim (anderes Wort); undēsexāgintā selbst im geprüften Material nicht belegt: prüfen |
| 200 | 31 | G-B2-L31-G1F | buchbeispiele_kurz[0].lat | Ītaliā | italiā (W-B3-L58-15 (wortschatz_wendung)) | 1 | möglich | Wortschatz W-B3-L58-15 italiā ohne Ī; Grammatik Band 1 (Italiam) ebenfalls ohne Ī, Band 2 hier mit Ī: innerhalb der Grammatik uneinheitlich Grammatik intern: ītaliā ×2, italiā ×2. |
| 200 | 31 | G-B2-L31-G1F | buchbeispiele_kurz[1].lat | Ītaliā | italiā (W-B3-L58-15 (wortschatz_wendung)) | 1 | möglich | Wortschatz W-B3-L58-15 italiā ohne Ī; Grammatik Band 1 (Italiam) ebenfalls ohne Ī, Band 2 hier mit Ī: innerhalb der Grammatik uneinheitlich Grammatik intern: ītaliā ×2, italiā ×2. |
| 202 | 32 | G-B2-L32-G1S | kann[0].text | coniunctum | coniūnctum (W-B2-L38-28 (wortschatz_lernwort)) | 1 | möglich | Fachbegriff "Participium coniunctum" ohne Zeichen; Wortschatz W-B2-L38-28 coniūnctum |
| 202 | 32 | G-B2-L32-G1S | regel | coniunctum | coniūnctum (W-B2-L38-28 (wortschatz_lernwort)) | 1 | möglich | Fachbegriff "Participium coniunctum" ohne Zeichen; Wortschatz W-B2-L38-28 coniūnctum |
| 202 | 32 | G-B2-L32-G1S | titel | coniunctum | coniūnctum (W-B2-L38-28 (wortschatz_lernwort)) | 1 | möglich | Fachbegriff "Participium coniunctum" ohne Zeichen; Wortschatz W-B2-L38-28 coniūnctum |
| 203 | 32 | G-B2-L32-G2S | titel | coniunctum | coniūnctum (W-B2-L38-28 (wortschatz_lernwort)) | 1 | möglich | Fachbegriff "Participium coniunctum" ohne Zeichen; Wortschatz W-B2-L38-28 coniūnctum |
| 211 | 36 | G-B2-L36-G1S | buchbeispiele_kurz[0].lat | nisi | nisī (W-B2-L28-23 (wortschatz_lernwort)) | 1 | sehr wahrscheinlich Fehler | Wortschatz W-B2-L28-23 schreibt nisī; drei Beispielsätze der Grammatik ohne Zeichen (Muster: Endlänge verloren) Grammatik intern: nisī ×5, nisi ×3. |
| 212 | 36 | G-B2-L36-G2S | buchbeispiele_kurz[0].lat | nisi | nisī (W-B2-L28-23 (wortschatz_lernwort)) | 1 | sehr wahrscheinlich Fehler | Wortschatz W-B2-L28-23 schreibt nisī; drei Beispielsätze der Grammatik ohne Zeichen (Muster: Endlänge verloren) Grammatik intern: nisī ×5, nisi ×3. |
| 212 | 36 | G-B2-L36-G2S | buchbeispiele_kurz[1].lat | nisi | nisī (W-B2-L28-23 (wortschatz_lernwort)) | 1 | sehr wahrscheinlich Fehler | Wortschatz W-B2-L28-23 schreibt nisī; drei Beispielsätze der Grammatik ohne Zeichen (Muster: Endlänge verloren) Grammatik intern: nisī ×5, nisi ×3. |
| 213 | 36 | G-B2-L36-G2F | formen[1].zeilen[0][1] | mis-isse-m | mīsī (W-B1-L16-04 (wortschatz_kasten_stammform)) | 2 | sehr wahrscheinlich Fehler | Perfektstamm mīs- (Wortschatz mīsī, Anhang, andere Grammatikstellen mīs-era-m, mīs-eri-t); hier mis- ohne ī |
| 213 | 36 | G-B2-L36-G2F | regel | mis-isse-m | mīsī (W-B1-L16-04 (wortschatz_kasten_stammform)) | 2 | sehr wahrscheinlich Fehler | Perfektstamm mīs- (Wortschatz mīsī, Anhang, andere Grammatikstellen mīs-era-m, mīs-eri-t); hier mis- ohne ī |
| 215 | 37 | G-B2-L37-G1S | regel | cōnspēxit | cōnspexī (band2_formen_buch_konsens.json S.266 Nr.98 (anhang_stamm_perfekt)); cōnspēxī (W-B1-L15-19 (wortschatz_kasten_stammform)) | 2 | möglich | Vergleichsmaterial uneinheitlich (cōnspexī und cōnspēxī beide geprüft); Grammatik an anderer Stelle cōnspexit Grammatik intern: cōnspexit ×1, cōnspēxit ×1. |
| 219 | 39 | G-B2-L39-G1S | buchbeispiele_kurz[0].lat | cōnspēxisset | cōnspexī (band2_formen_buch_konsens.json S.266 Nr.98 (anhang_stamm_perfekt)); cōnspēxī (W-B1-L15-19 (wortschatz_kasten_stammform)) | 2 | möglich | Vergleichsmaterial uneinheitlich (cōnspexī und cōnspēxī beide geprüft) |
| 227 | 43 | G-B2-L43-WHS | regel | coniunctum | coniūnctum (W-B2-L38-28 (wortschatz_lernwort)) | 1 | möglich | Fachbegriff "Participium coniunctum" ohne Zeichen; Wortschatz W-B2-L38-28 coniūnctum |
| 230 | 44 | G-B2-L44-Geschafft | regel | coniunctum | coniūnctum (W-B2-L38-28 (wortschatz_lernwort)) | 1 | möglich | Fachbegriff "Participium coniunctum" ohne Zeichen; Wortschatz W-B2-L38-28 coniūnctum |
| 233 | 45 | G-B2-L45-Geschafft | kann[0].text | Verbi | verbī (band1_formen_buch_konsens.json S.240 1 Substantive – a-Dekl. / o-Dekl.) | 1 | möglich | Fachbegriff "Genus Verbi" ohne ī; Anhang S.240 hat Gen. Sg. verbī |
| 233 | 45 | G-B2-L45-Geschafft | regel | Verbi | verbī (band1_formen_buch_konsens.json S.240 1 Substantive – a-Dekl. / o-Dekl.) | 1 | möglich | Fachbegriff "Genus Verbi" ohne ī; Anhang S.240 hat Gen. Sg. verbī |

### Band 3

| Seite | Lekt. | G-Kennung | Feld | Wortform | Vergleichsform (Quelle) | Kl. | Einschätzung | Hinweis |
|---|---|---|---|---|---|---|---|---|
| 138 | 51 | G-B3-L51-G2F | buchbeispiele_kurz[0].lat | inīquē | inīque (W-B3-L51-03 (wortschatz_wendung)) | 1 | möglich | Adverb auf -ē (Standardbildung); Wortschatz W-B3-L51-03 schreibt inīque; Vergleichsform selbst fraglich |
| 138 | 51 | G-B3-L51-G2F | regel | rursus | rūrsus (W-B2-L39-07 (wortschatz_lernwort)) | 1 | möglich | Wortschatz W-B2-L39-07: rūrsus; hier ohne Zeichen im Erklärtext |
| 139 | 52 | G-B3-L52-G1F | formen[0].zeilen[2][4] | māximus | maximus (band3_formen_buch_konsens.json S.177 2.4 Unregelmäßige Komparation / 3) | 1 | sehr wahrscheinlich Fehler | Anhang Band 3 S.177 und Wortschatz: maximus/maximē ohne Zeichen; Grammatik ergänzt ā (Muster: fälschlich ergänztes Längenzeichen) |
| 139 | 52 | G-B3-L52-G1F | formen[1].zeilen[2][4] | māximē | maximē (W-B2-L31-24 (wortschatz_lernwort)) | 1 | sehr wahrscheinlich Fehler | Wortschatz W-B2-L31-24: maximē ohne ā; Grammatik māximē (fälschlich ergänztes Längenzeichen) |
| 139 | 52 | G-B3-L52-G1F | regel | magnopere | māgnopere (band3_formen_buch_konsens.json S.183 Kleine Wörter – 5 Adverbien: unre); māgnitūdinis (W-B2-L29-03 (wortschatz_lernwort)) | 1,3 | sehr wahrscheinlich Fehler | Anhang Band 3 S.183: māgnopere; Grammatik ohne ā (Muster: Vokal vor gn) |
| 149 | 57 | G-B3-L57-G1S | formen[0].zeilen[8][1] | dēspēxeritis | dēspexī (W-B2-L47-21 (wortschatz_lernwort)) | 2 | möglich | Wortschatz dēspexī (kurzes e); Grammatik dēspēxeritis mit ē |
| 153 | 59 | G-B3-L59-G2F | buchbeispiele_kurz[0].lat | cōnfirmāvit | cōnfīrmāre (W-B2-L34-17 (wortschatz_lernwort)) | 2 | sehr wahrscheinlich Fehler | Wortschatz W-B2-L34-17: cōnfīrmāre; hier ohne ī im Wortinnern |
| 153 | 59 | G-B3-L59-G2F | buchbeispiele_kurz[2].lat | magnam | māgnā (W-B1-L11-06 (wortschatz_wendung)); māgnitūdinis (W-B2-L29-03 (wortschatz_lernwort)) | 2,3 | sehr wahrscheinlich Fehler | māgnus/māgnā überall mit ā (Wortschatz, Anhang, andere Grammatikstellen); hier magnam (Muster: Vokal vor gn) Grammatik intern: māgnam ×4, magnam ×1. |
| 161 | 63 | G-B3-L63-G1S | regel | auctoris | auctōris (W-B1-L07-18 (wortschatz_lernwort)) | 1 | möglich | auctōris im Wortschatz W-B1-L07-18; hier Fachbegriff "Dativus auctoris" im Erklärtext ohne Zeichen |
| 165 | 65 | G-B3-L65-G1F | buchbeispiele_kurz[0].lat | memini | meminī (W-B3-L65-10 (wortschatz_lernwort)) | 1 | sehr wahrscheinlich Fehler | Wortschatz W-B3-L65-10: meminī; hier ohne Zeichen, in regel und buchbeispiel Grammatik intern: meminī ×1, memini ×1. |
| 165 | 65 | G-B3-L65-G1F | regel | memini | meminī (W-B3-L65-10 (wortschatz_lernwort)) | 1 | sehr wahrscheinlich Fehler | Wortschatz W-B3-L65-10: meminī; hier ohne Zeichen, in regel und buchbeispiel Grammatik intern: meminī ×1, memini ×1. |
| 168 | 66 | G-B3-L66-G2S | regel | sic | sīc (W-B1-L17-14 (wortschatz_lernwort)) | 1 | möglich | Wortschatz W-B1-L17-14: sīc; hier ohne Zeichen im Erklärtext |

## 4. Als erklärbar markiert: wahrscheinlich echte Formvariante (zur Kenntnis, nach Band, Seite, Kennung)

Je Zeile alle betroffenen Wortformen einer Kennung; Begründung nach Regel bzw. Handurteil in der JSON-Datei (Feld begruendung).

### Band 1

| Seite | G-Kennung | Wortformen (Anzahl Stellen) | Beispiel Vergleichsform |
|---|---|---|---|
| 181-182 | G-B1-L01-G3F | clāma-t (3), clāma-nt (4) | clāmāre |
| 182 | G-B1-L01-G3S | clāmat, clāmant (2), Labōrat, properat, labōrat (2) | clāmāre |
| 184 | G-B1-L02-G2F | cēnā (2) | cēna |
| 185 | G-B1-L02-G+S | labōrat (3) | labōrāre |
| 186 | G-B1-L03-G1F | vocā-ō |  |
| 188 | G-B1-L04-G1F | colĕre | colere |
| 188-189 | G-B1-L04-G2F | cupĕ-re (5), cupi-te (3), cupĕre (2), cupi-tis, colĕre (4) | cupere |
| 190 | G-B1-L05-G1F | mercātōr-em (3), mercātōr-ēs (3) | mercātor |
| 192 | G-B1-L06-G1F | ōrātōr-ēs (2), ōrātōr-ī, ōrātōr-ibus, ōrātōr-em | ōrātor |
| 194 | G-B1-L07-G1F | ōrātōr-ēs (2), ōrātōr-is, ōrātōr-um, ōrātōr-ī, ōrātōr-ibus, ōrātōr-em | ōrātor |
| 195 | G-B1-L07-G1S | clāmōrem (2) | clāmor |
| 195 | G-B1-L07-G2F | spectat, sen-ēs (2) | spectāre |
| 196 | G-B1-L08-G1F | fābul-ā (2), ōrātōr-ēs (2), ōrātōr-is, ōrātōr-um, ōrātōr-ī, ōrātōr-ibus (3), ōrātōr-em, ōrātōr-e | fābula |
| 197 | G-B1-L08-G1S | fābulā (4), sollicitat | fābula |
| 200 | G-B1-L09-G1S | tabernā | taberna |
| 200 | G-B1-L09-G2S | portā, port-ā | porta |
| 203 | G-B1-L11-G1F | gladiātōr-ēs (3) | gladiātor |
| 205 | G-B1-L11-G2F | miser-ā, miser-ārum, miser-ās | misera |
| 206 | G-B1-L12-G1S | timet, habitat, māgnam | timēre |
| 207 | G-B1-L12-G+S | multa (4) | multā |
| 207 | G-B1-L12-G2F | habitat (2) | habitāre |
| 208 | G-B1-L13-G1F | audīvimus (2), audīvistis, audīvistī, audīvit, monuimus, monuistis, monuistī, monuit | audīvī |
| 209 | G-B1-L13-G1S | audīvit | audīvī |
| 215 | G-B1-L16-G1S | dedit | dēdit |
| 218 | G-B1-L18-G1F | vēnisse, vēn-isse | veniat |
| 219 | G-B1-L18-G2S | multa, nārrant, hōrās | multā |
| 220 | G-B1-L19-G1F | omnēs (2), mortāl-ēs (4), celer-ēs (4), multa, ōrātōr-is | omne |
| 223 | G-B1-L20-G1F | Menelāus (3) |  |
| 223 | G-B1-L20-G1S | Menelāus (3), Trōiānī |  |
| 224 | G-B1-L20-G2S | spectat (2) | spectāre |
| 225 | G-B1-L20-G3S | spectat | spectāre |
| 228 | G-B1-L22-G1F | mīs-era-m | misera |
| 229 | G-B1-L22-G1S | Aenēās, fūgit (2), Trōiā |  |
| 229 | G-B1-L22-G2S | Aenēae, Trōiānī, Aenēās, multa, superat, Trōiānīs, īnstant |  |
| 230 | G-B1-L22-G3S | Aenēās, affuit, fūgit, Trōiā, hōrā |  |
| 232 | G-B1-L23-G1S | Aenēās, Italiam |  |
| 234 | G-B1-L24-G1S | Aenēās (3), Italiam (2), Trōiam, vēnit, spectat, umbrās, petīvit, relīquit |  |
| 236 | G-B1-L24-G2F | mīs-eri-t | miser |
| 237 | G-B1-L24-G2S | Rhēae |  |

### Band 2

| Seite | G-Kennung | Wortformen (Anzahl Stellen) | Beispiel Vergleichsform |
|---|---|---|---|
| 187 | G-B2-L26-Geschafft | ōrātōr-is | ōrātor |
| 193 | G-B2-L28-G2S | plēbēiī, Agrippa, māgnam, plēbēius | plēbe |
| 194 | G-B2-L28-G+S | fābulā, plēbēiōrum | fābula |
| 195 | G-B2-L29-G1S | vīcit, pūgnā | vīcī |
| 200 | G-B2-L31-G1S | Dīxit (3) | dīxī |
| 203 | G-B2-L32-G2S | docuit, philosophīs, relīquit | docuī |
| 204 | G-B2-L32-Geschafft | Rōmam (2), vēnit (2) | rōmānus |
| 205 | G-B2-L33-G1F | ōrātōre (2) | ōrātor |
| 206 | G-B2-L33-G2S | timentēs | timēre |
| 207 | G-B2-L34-G1S | fūgērunt, timentēs, Māgnam | fugere |
| 207 | G-B2-L34-G2S | Māgnam | māgnā |
| 212 | G-B2-L36-G2S | tribuisset, vīcisset (2) | tribuī |
| 213 | G-B2-L36-G2F | imperat, monu-isse-m, cucurr-isse-m, dēfend-isse-m (2), audīvisse-m | imperāre |
| 215 | G-B2-L37-G1S | accēdēbat, accessit (2) | accēdere |
| 215 | G-B2-L37-G2S | aliās (2), fēminās (2), reprehendit, petit | alia |
| 217 | G-B2-L38-G1S | Mīnōtaurō, Mīnōs, Mīnōtaurum (2) | minor |
| 218 | G-B2-L38-G2S | Mīnōtaurō, Mīnōtaurus (2), Mīnōs, necārētur | minor |
| 220 | G-B2-L40-G1S | Iāsonī, prōmīsit | iāsōn |
| 221 | G-B2-L40-G2S | Iāsonis, labōrēs, putant, Iāsonem | iāsōn |
| 222 | G-B2-L41-G1F | adiūvit, crūdēlēs, Iāsonem, Mēdēa, īnsidiās | adiūvī |
| 222 | G-B2-L41-G2S | Italiam, Rōmam, Rōmae | italiā |
| 226 | G-B2-L42-G3S | vīcit (2) | vīcī |
| 227 | G-B2-L43-WHS | iūssit | iūssī |
| 229 | G-B2-L44-G1S | relīquit | relīquī |
| 229 | G-B2-L44-G2S | Creonte (2), cupīvit | creō |
| 230 | G-B2-L44-Geschafft | iūssit | iūssī |
| 232 | G-B2-L45-G2F | mīs-eri-m | miser |
| 233 | G-B2-L45-Geschafft | monu-isse-m | monuī |
| 236 | G-B2-L47-G2S | rogat (3) | rogāre |
| 237 | G-B2-L48-WH1S | Interrogativadverb | interrogāre |
| 239 | G-B2-L49-G2F | dūcite (2) | ducis |
| 240 | G-B2-L50-WH2F | ōrātōr-is, ōrātōris | ōrātor |

### Band 3

| Seite | G-Kennung | Wortformen (Anzahl Stellen) | Beispiel Vergleichsform |
|---|---|---|---|
| 139 | G-B3-L52-G1F | gessit (2) | gessī |
| 139 | G-B3-L52-G2S | fābulā | fābula |
| 141 | G-B3-L53-GS-F | dēfēnsūrī, vocāt-ūrus, audīt-ūrus, monit-ūrus, āct-ūrus, pāritūrus (2), victūrus (2) | dēfēnsum |
| 141 | G-B3-L53-WHF | Futur, vocāt-ūrus | futūra |
| 142 | G-B3-L53-WHS | dēfendērunt | dēfendere |
| 143 | G-B3-L54-G1F | vocātūrum (2) | vocātur |
| 143 | G-B3-L54-G1S | missūrum (2), vocāt-ūrum | missum |
| 144 | G-B3-L54-G2F | missūrus (2) | missum |
| 144 | G-B3-L54-G3S | reditūrus (2), Rōmam (2), īgnōrat | reditum |
| 147 | G-B3-L56-G1S | omnēs, petīvissem | omne |
| 149 | G-B3-L57-G1S | crēdidissem, adiūvissem, Omnēs | crēdidī |
| 150 | G-B3-L57-G2S | petit (2) | petītum |
| 152 | G-B3-L58-G1F | pollicē-ris | pollicērī |
| 153 | G-B3-L59-G2F | locūtūrus, praedā, questūrus (3) | locūtus |
| 156 | G-B3-L60-G2F | putant, timent | putāre |
| 157 | G-B3-L61-G1S | māgnae (3) | māgnā |
| 163 | G-B3-L64-G1S | Hērāclītus (2) | herab |
| 165 | G-B3-L65-G1F | cōnsuēvisse, cōgnōvisse | cōnsuēvī |
| 168 | G-B3-L66-G2S | philosophōrum, legantur | philosophor |
| 170 | G-B3-L67-Geschafft | neglēxissem, adiūvissem, Omnēs | neglēxī |
| 171 | G-B3-L68-G1S | dēspērat | dēspērāre |
| 171-173 | G-B3-L68-G2S | nātūrā (5), philosophōs (3), philosophōrum | nātūra |

## 5. Ausgeschlossen (deutsche Wörter oder Fachwörter, die zufällig wie Latein aussehen)

- Nomen (×7): deutsches Wort "Nomen" im Erklärtext
- Dies (×3): deutsches Wort "dies/Dies"
- dies (×2): deutsches Wort "dies/Dies"

## 6. Unprüfbar: häufigste lateinische Wortformen ohne geprüftes Gegenstück

- Band 1: mārcus (11), rūfus (7), aenēās (7), menelāus (6), cicerōnis (5), sisyphum (5), subūrā (4), tirō (3), tullī (3), cicerō (3), armīs (3), lūdīs (3), novam (3), rūfum (2), lūdī (2), lārvae (2), sevērus (2), lūdō (2), pāruisse (2), trōiānī (2), ulixis (2), trōiā (2), mārce (1), tullius (1), rīdē (1), scintillam (1), cole (1), colite (1), colimus (1), colis (1), colitis (1), colit (1), senum (1), senī (1), malī (1), rūfō (1), cratīnum (1), cliēns (1), cicerōnem (1), īnfīnitīvō (1)
- Band 2: iūppiter (6), graecīs (5), thēseus (5), neptūnus (4), thēseō (4), lāius (4), rēge (4), nēsatz (4), menēnius (3), hannibalem (3), carneadēs (3), athēniēnsibus (3), graeciā (3), carthāgine (3), corinthī (3), oedipūs (3), polynīce (3), dīc (3), dūc (3), cicerō (2), graeciam (2), plūtō (2), sāturnum (2), ēgissem (2), neptūnum (2), eurydicēn (2), athēnīs (2), odiō (2), ariadna (2), iocastā (2), thēbās (2), oedipō (2), vīvā (2), lāiō (2), forō (2), dīcite (2), tarquiniō (1), reguntur (1), dīcit (1), coriolānus (1)
- Band 3: ovidium (4), athēnīs (3), dīcitur (3), sōcratēs (3), cūrīs (2), galliā (2), britannī (2), augustum (2), ovidius (2), pythiae (2), pythiā (2), britanniā (2), odiō (2), scīmus (2), graecī (1), ēgērunt (1), gallī (1), gallīs (1), armīs (1), rōmā (1), pāruī (1), dīcit (1), adeāmus (1), pythiam (1), colāmus (1), pāruērunt (1), deum (1), karolus (1), sōcratem (1), dīcat (1), dīxerit (1), epicūrō (1)

## 7. Grenzen

- Das geprüfte Material enthält selbst Uneinheitlichkeiten (z. B. cōnspexī und cōnspēxī, mīlle, inīque, italiā ohne Ī); bei solchen Fällen steht "möglich" und der Hinweis, dass die Vergleichsform selbst fraglich sein kann.
- Formen, die im Wortschatz nur als Endungsangabe stehen (dominus, -ī m), sind nicht rekonstruiert; ihre Fallformen sind nur dort prüfbar, wo der Anhang sie als Zelle führt.
- Fälschlich ergänzte oder fehlende Zeichen in Wortformen ohne jedes Gegenstück (Eigennamen, seltene Wörter, die nur in der Grammatik vorkommen) bleiben unentdeckt; die Liste der Unprüfbaren zeigt, wo.
- Die Felder voraussetzungen, unsicher, regel_alt wurden bewusst nicht geprüft (nicht verlangt).
