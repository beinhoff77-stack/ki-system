# Bericht Lesetexte (Band 1–3) – Zusammenführung und Prüfung

Stand 11.12.2026. Fakten und Meinung sind getrennt; Meinung ist ausdrücklich gekennzeichnet.

## 1. Dateien

- `lesetexte.json` (68 Lektionen, 95 Zwischenabschnitte, 140 Lesetexte)
- `niveau_je_lektion.md` / `.csv`
- `vorgriffe_pruefung.md` (Tabelle der 118 Vorgriffe)
- `/home/claude/latein/band1/aufgaben/band1_buchanalyse_GPT.json` und `/home/claude/latein/band1/pruefung/lesetexte_helfer_gegen_GPT.md` (Band 1, L6–L25)
- Kopien der sechs Helferdateien als `lesetexte_<Name>.json` in `latein/band1|2|3/aufgaben/`
- Skripte: `/home/claude/skripte/lesetexte_bau/`

## 2. Prüfzahlen (Fakten)

- Lektionen: Band 1 25, Band 2 25, Band 3 18 = 68; fehlende Lektionen: 0.
- Jede Lektion hat genau einen Hauptlesetext auf S+3: Abweichungen 0 (keine). Band 1 L25 liegt ebenfalls auf S+3 = 147; eine Abweichung ist in den Daten nicht zu finden (L25 hat laut Bestand nur keine Wortschatz-/Grammatikseiten, die Helfer lasen S. 144–147).
- Lesestück der Einstiegsseite (Rolle einstieg): vorhanden in 55 Lektionen; fehlt in 13 (Band 2 L38–L50: der Helfer erfasste dort nur den Haupttext, ob ein Einstiegsstück existiert, ist offen).
- Zwischenabschnitte: 95 (Band 1: 32, Band 2: 38, Band 3: 25), davon mit Zusatzlesetext: 17.
- Seitenlücken Band 1 (S. 12–147, erste bis letzte Lektionsseite): keine; Zwischenabschnitte außerhalb dieses Bereichs: S. 8–149 (Band-Anfang/-Ende); Seiten von zwei Abschnitten doppelt belegt: 0; Abschnittsseiten auf Lektionsseiten: 0.
- Seitenlücken Band 2 (S. 12–147, erste bis letzte Lektionsseite): keine; Zwischenabschnitte außerhalb dieses Bereichs: S. 8–153 (Band-Anfang/-Ende); Seiten von zwei Abschnitten doppelt belegt: 0; Abschnittsseiten auf Lektionsseiten: 0.
- Seitenlücken Band 3 (S. 10–105, erste bis letzte Lektionsseite): keine; Zwischenabschnitte außerhalb dieses Bereichs: S. 6–111 (Band-Anfang/-Ende); Seiten von zwei Abschnitten doppelt belegt: 0; Abschnittsseiten auf Lektionsseiten: 0.
- Dubletten an den Nahtstellen der sechs Helferbereiche: 0 (keine doppelten Abschnitte, Titel oder Kennungen). Nahtstellen: L12/L13 (S. 71/72), L25/Band 2, L37/L38 (S. 75/76), L59/L60 (S. 61/62) ohne Zwischenabschnitt dazwischen.
- Auffälligkeiten der Rohdaten: Band 2 L26–37 schreibt Titel mit ae/ue/oe statt Umlauten (z. B. „Freiheit fuer Rom!“), Band 2 L38–50 mit Umlauten; Band 3 L51–59 trägt zeilen = 0 (als null übernommen) und Freitext in `einleitung_deutsch` (als True/False plus Original); Band 3 L60–68 L64 hat gelesene Seiten 84–89 (S. 84–85 Zwischenabschnitt).
- Wortzahl-Status: gezählt 137, geschätzt 3 (T-B3-L52-E, T-B3-S31, T-B3-S55).

## 3. Kernaussagen zum Niveau (Fakten, aus `niveau_je_lektion.md`)

- Band 1: Wörter Haupttext Mittel 176.9 (Min 96, Max 193); Wörter je Satz Mittel 5.5 (4.0–8.4); längster Satz Mittel 12.2 (9–17); Fußnoten Mittel 3.2 (0–7); Schritte je Lektion Mittel 3.1; neue Lemmata Mittel 18.1; Schwierigkeit Mittel 3.2.
- Band 2: Wörter Haupttext Mittel 187.1 (Min 174, Max 196); Wörter je Satz Mittel 7.1 (4.0–10.8); längster Satz Mittel 16.8 (11–36); Fußnoten Mittel 3.7 (1–6); Schritte je Lektion Mittel 3.1; neue Lemmata Mittel 18.3; Schwierigkeit Mittel 3.6.
- Band 3: Wörter Haupttext Mittel 186.7 (Min 177, Max 194); Wörter je Satz Mittel 10.6 (7.1–16.5); längster Satz Mittel 25.4 (16–37); Fußnoten Mittel 2.9 (0–6); Schritte je Lektion Mittel 2.8; neue Lemmata Mittel 20.2; Schwierigkeit Mittel 3.9.
- Die Wortzahl des Haupttexts steigt nur in Band 1 (L1 96 Wörter auf rund 175–193 ab L6); danach liegt sie in Band 2 und 3 konstant bei 171–196. Die Satzlänge (Wörter je Satz) wächst von Band zu Band (5,5 / 7,1 / 10,6), die Zahl der Sätze sinkt (33 / 28 / 18).
- Größte Sprünge je Band (Zahlen, Auswahl): Band 1 L9→L10 Wörter je Satz 5,4→8,4 und längster Satz 12→17; L20→L21 Fußnoten 0→7. Band 2 L42→L43 Wörter je Satz 6,2→10,8, L43→L44 zurück auf 4,6, L49→L50 4,2→9,5 und längster Satz 12→25; L26→L27 längster Satz 36→16. Band 3 L61→L62 Wörter je Satz 8,9→16,5 und längster Satz 16→37, L62→L63 zurück auf 9,5; L67→L68 8,3→14,6. Vollständige Liste in `niveau_je_lektion.md`.
- Meinung: Die Sprünge von Lektion zu Lektion sind groß und wechseln in beide Richtungen; die Texte folgen nicht einer glatten Kurve. Schwierigkeitsnoten sind zwischen den sechs Helfern nicht geeicht.

## 4. Vorgriffe (Fakten)

- 118 Meldungen geprüft. Echter Vorgriff: 11; schon eingeführt – Helfer irrt: 70; Wort schon Lernwort, Grammatikschritt später: 23; als Fußnote/Wortangabe gestützt? unbekannt: 5; nicht prüfbar: 9.
- Echte Vorgriffe: T-B1-L04-E: dei als Nominativ Plural von deus (unregelmäßig); Nebensatzeinleiter '; T-B1-L04-H: Nebensatz mit ubi (ubi Romani deos ... colunt); T-B1-L04-H: Adjektiv mit Substantiv in 'libri Sibyllini' (Kongruenz erst in L11); T-B1-L04-H: Neutrum-Plural futura als Objekt; T-B2-L30-H: Participium coniunctum (comprehensum occiderunt, militibus superatis) ; T-B2-L31-H: PC-aehnliche Wendung ex illis oppidis captis (formell erst L32); T-B2-L34-H: Genitivus subiectivus/obiectivus (L35); T-B2-L36-H: Konjunktiv in indirekter Frage (comperisset ... esse) - nicht eingefue; T-B3-L62-H: Gerundivum prädikativ (relinquendae) wird erst in L63 vertieft; T-B1-S10: sum/es (1./2. Person von esse) im Comic, in L1 nur est/sunt; T-B1-S63: Adjektiv maximus in 'pontifex maximus' (Adjektive erst ab L11).
- Voraussetzung: Fußnoteninhalte stehen nicht im Bestand; die Urteile bei Fußnotenstütze bleiben offen. Meinung: Die Helfer haben den Bestand nicht gekannt; die meisten gemeldeten „Vorgriffe“ in Band 2/3 sind frühere Stoffe.

## 5. Vergleich mit ChatGPT, Band 1 L6–L25 (Fakten, Kurzform)

Siehe `latein/band1/pruefung/lesetexte_helfer_gegen_GPT.md`. Wortzahl: mittlere absolute Differenz 2,6, maximal 16 (L10); Sätze mittlere Differenz 5,7, maximal 16 (L16); längster Satz mittlere Differenz 5,0, maximal 19 (L24); Fußnotenzahl in allen 20 Texten gleich; Schwierigkeit gleich in 13 von 20, sonst um 1 (ChatGPT höher). Inhaltlich keine harten Widersprüche; vier einseitig belegte Angaben zum Nachsehen (L12 Name Fannia, L13 Ciceros Tadel, L14 Terentia/Pomponia, L16 Fesselung/Täter Gefäß).

## 6. „Unsicher“-Vermerke der Helfer (je Lektion, wörtlich aus den Helferdateien; Zwischenabschnitte haben kein solches Feld)

- B1 L01 (T-B1-L01-E, T-B1-L01-H): Satzzählung nach Satzschlusszeichen; Redeeinleitung mit Doppelpunkt zählt zum folgenden Satz. 'Marcus:' vor der Rede als Wort mitgezählt.
- B1 L02 (T-B1-L02-E, T-B1-L02-H): Satzzählung nach Satzschlusszeichen (Redeeinleitung mit Doppelpunkt zum folgenden Satz). Zählung der Formen in Gruppen ('ca.') nur grob.
- B1 L03 (T-B1-L03-E, T-B1-L03-H): Der Satz mit 'Quis est ...?' ist abgebrochen gedruckt und zählt als ein Satz. Satzzahl und Formenzahlen sind nach Satzzeichen bzw. Einzelzählung ermittelt.
- B1 L04 (T-B1-L04-E, T-B1-L04-H): Der Satz mit ... am Ende ist abgebrochen und als je ein Satz gezählt. Zählung der Formen nach Gruppen ('ca.') nur grob.
- B1 L05 (T-B1-L05-E, T-B1-L05-H): Der Kasten auf S. 28 ist klein gedruckt und wurde nur in der Gesamtansicht gelesen (47 Wörter, Wertung gezählt, aber leicht unsicher). Interjektionen (I-aaa, I-ooo, Huuuu) nicht mitgezählt.
- B1 L06 (T-B1-L06-E, T-B1-L06-H): Satzzahl nach Satzzeichen (Redeeinleitungen zählen zum folgenden Satz); der Satz mit Auslassungspunkten ('Nuper ...') wurde als eigener Satz gezählt. Die Dative wurden einzeln gezählt (14), mehrdeutige Formen wie 'flammis' (Dativ oder Ablativ) als Dativ.
- B1 L07 (T-B1-L07-E, T-B1-L07-H): Satzzählung nach Satzzeichen (Kommasätze wie 'Ego fugio, Cicatricosus me ...' als einer gezählt). Zählung 'Genitiv' lässt Formen mit anderer Deutung (z. B. 'curiae') unter Genitiv zu.
- B1 L08 (T-B1-L08-E, T-B1-L08-H): Satzzahl nach Satzzeichen ('Ha, ha!' als ein Satz); Funktion der Ablative teils mehrdeutig (gaudio, doloribus). Ob 'Hem!' als Wort mitgezählt wird, ist Konvention (hier ja).
- B1 L09 (T-B1-L09-E, T-B1-L09-H): Der abgebrochene Satz 'Certe de Cratino narrare possunt ...' zählt als ein Satz. Zählung der Präpositionen nach einzelnem Vorkommen.
- B1 L10 (T-B1-L10-E, T-B1-L10-H): Der Kasten auf S. 54 ist klein gedruckt (50 Wörter, in der Zoom-Ansicht gelesen). Pronomenzahlen sind Einzelzählungen (ca.).
- B1 L11 (T-B1-L11-E, T-B1-L11-H): Satzzählung nach Satzzeichen. 'Ei!' (Interjektion mit Fußnote 'aua!') als Wort mitgezählt. Die Zählung der Adjektive nach Form (13), 'malum' (Substantiv) nicht mitgezählt.
- B1 L12 (T-B1-L12-E, T-B1-L12-H): Die Pluralformen von qui/quae/quod sind teils mehrdeutig (quae Nom. Pl. n. / Nom. Sg. f.), Zählung nach Singular/Plural ist daher ein Näherungswert. Satzzählung nach Satzzeichen.
- B1 L13 (T-B1-L13-E, T-B1-L13-H): Satzzahlen und Maximallänge geschätzt (Redeeinleitungen/Auslassungspunkte). Zählung der Wörter gilt inkl. Sprecherangaben. Perfektzahl ca.
- B1 L14 (T-B1-L14-E, T-B1-L14-H): Sätze und längster Satz geschätzt; Zählung inkl. Sprecherkürzel (S.76: 68, ohne 61). Formen von velle/nolle/malle ca. gezählt (±2). 'Landgut Tullius' Vater von Quintus: laut Einleitungstext des Buches.
- B1 L15 (T-B1-L15-E, T-B1-L15-H): Satzzahlen und Maximallängen geschätzt; Zählung inkl. Sprecherangaben; Perfektzahl ca. Wortlaut der Quintus-Zeile S.80 (Fabulae ... colunt) nicht ganz sicher.
- B1 L16 (T-B1-L16-E, T-B1-L16-H): Wortlaut Z.30 (Pandora vas aperuit) wegen kleinem Druck nicht ganz sicher. Satzzahlen und Maximallängen geschätzt; Zählung inklusive aller Wörter, keine Sprecherangaben im Text.
- B1 L17 (T-B1-L17-E, T-B1-L17-H): Z. 16-30 im Auftrag b, gedruckt aber nur 28 Zeilen sichtbar (Zählung 28). Satzzahlen/Maximallängen geschätzt. Lesestück S.96 'Ego ut deos imperare' leicht unsicher gelesen.
- B1 L18 (T-B1-L18-E, T-B1-L18-H): Satzzahl und Maximallänge geschätzt; Wortlaut Z. 13/14 leicht unsicher (Minervam deam ... affuisse); Zählung ohne Sprecherangaben (keine im Text).
- B1 L19 (T-B1-L19-E, T-B1-L19-H): Satzzahl/Maximalsatzlänge geschätzt; Z. 1-8 Wortzahl bei Elisionen (-que) als ein Wort gezählt. Aus Zeile 6/7 leicht unsicher in der Zeilentrennung.
- B1 L20 (T-B1-L20-E, T-B1-L20-H): Satzzahlen geschätzt; Zählung S.108 inkl. 6 Sprecherangaben (69 ohne). Zeilenzuordnung einzelner Zeilen (Z. 5/6) leicht unsicher.
- B1 L21 (T-B1-L21-E, T-B1-L21-H): Satzzahl/Maximallänge geschätzt; Wortlaut der letzten Zeile (Praeterea ei placui ...) und einzelner Elisionen unsicher. Zeilenreferenz in Aufgabe b (Z. 18-28) weicht von 27 sichtbaren Druckzeilen ab. Zählung -que als ein Wort.
- B1 L22 (T-B1-L22-E, T-B1-L22-H): Satzzahl/Maximallänge geschätzt; S.124 Wortlaut der ersten Zeile am Rand der Ausschnitte (Graeci Troiam ceperunt) ergänzt. Z. 5 (quem umeris meis imposueram) leicht unsicher.
- B1 L23 (T-B1-L23-E, T-B1-L23-H): Satzzahl und Maximallänge geschätzt; Z. 23 (Quae ne vertit oculos) im Wortlaut leicht unsicher. Perfektzahl ca.
- B1 L24 (T-B1-L24-E, T-B1-L24-H): Satzzahl und Maximallänge geschätzt; Wortlaut von Z. 12-14 und Z. 20 leicht unsicher (kleine Schrift). Anzahl Nebensätze ca.
- B1 L25 (T-B1-L25-E, T-B1-L25-H): Satzzahl und Maximallängen geschätzt (S.144: längster Satz 'Avunculus meus ... petivit' = 18 Wörter). S.146 nur gesichtet, nicht ausgewertet (bereits erfasst). Zählung 'coeperunt' als ein Wort.
- B2 L26 (T-B2-L26-E, T-B2-L26-H): Satzzahl ca. (Zitate unterschiedlich segmentierbar); Vorgriffe nicht gegen Band-1-Bestand geprueft.
- B2 L27 (T-B2-L27-E, T-B2-L27-H): Satzzahl ca.; Vorgriffe nicht gegen Bestand abgeglichen.
- B2 L28 (T-B2-L28-E, T-B2-L28-H): Z. 23: erstes Wort nach 'scire volo:' vom Mauszeiger verdeckt, als 'Ad' angenommen; Satzzahl ca.
- B2 L29 (T-B2-L29-E, T-B2-L29-H): Satzzahl ca.
- B2 L30 (T-B2-L30-E, T-B2-L30-H): Satzzahl ca.; Vorgriffe nicht gegen Bestand geprueft.
- B2 L31 (T-B2-L31-E, T-B2-L31-H): Satzzahl ca.
- B2 L32 (T-B2-L32-E, T-B2-L32-H): Satzzahl ca.
- B2 L33 (T-B2-L33-E, T-B2-L33-H): Satzzahl ca.; Satz Z. 5 'parcent' als Praesens-/Futurform nicht eindeutig.
- B2 L34 (T-B2-L34-E, T-B2-L34-H): Satzzahl ca.
- B2 L35 (T-B2-L35-E, T-B2-L35-H): Satzzahl ca.
- B2 L36 (T-B2-L36-E, T-B2-L36-H): Satzzahl ca.; Konjunktivformen teilweise ca. gezaehlt.
- B2 L37 (T-B2-L37-E, T-B2-L37-H): Satzzahl ca.; 'abdens' in Z. 9 nicht sicher als abdens/abdens gelesen.
- B2 L38 (T-B2-L38-H): Satzzahlen und Maximallängen sind Schätzwerte (Segmentierung von Doppelpunkten/Reden ist Auslegungssache); Wortzahlen gezählt aus vergrößerten Ausschnitten, Fußnotenziffern und Überschrift nicht mitgezählt. Bestandsabgleich der Vorgriffe nur nach Augenschein.
- B2 L39 (T-B2-L39-H): Satzzahlen und Maximallängen sind Schätzwerte (Segmentierung von Doppelpunkten/Reden ist Auslegungssache); Wortzahlen gezählt aus vergrößerten Ausschnitten, Fußnotenziffern und Überschrift nicht mitgezählt.
- B2 L40 (T-B2-L40-H): Satzzahlen und Maximallängen sind Schätzwerte (Segmentierung von Doppelpunkten/Reden ist Auslegungssache); Wortzahlen gezählt aus vergrößerten Ausschnitten, Fußnotenziffern und Überschrift nicht mitgezählt.
- B2 L41 (T-B2-L41-H): Satzzahlen und Maximallängen sind Schätzwerte (Segmentierung von Doppelpunkten/Reden ist Auslegungssache); Wortzahlen gezählt aus vergrößerten Ausschnitten, Fußnotenziffern und Überschrift nicht mitgezählt. Die Satzzahl 47 zählt Rede- und Fragesätze einzeln.
- B2 L42 (T-B2-L42-H): Satzzahlen und Maximallängen sind Schätzwerte (Segmentierung von Doppelpunkten/Reden ist Auslegungssache); Wortzahlen gezählt aus vergrößerten Ausschnitten, Fußnotenziffern und Überschrift nicht mitgezählt.
- B2 L43 (T-B2-L43-H): Satzzahlen und Maximallängen sind Schätzwerte (Segmentierung von Doppelpunkten/Reden ist Auslegungssache); Wortzahlen gezählt aus vergrößerten Ausschnitten, Fußnotenziffern und Überschrift nicht mitgezählt.
- B2 L44 (T-B2-L44-H): Satzzahlen und Maximallängen sind Schätzwerte (Segmentierung von Doppelpunkten/Reden ist Auslegungssache); Wortzahlen gezählt aus vergrößerten Ausschnitten, Fußnotenziffern und Überschrift nicht mitgezählt.
- B2 L45 (T-B2-L45-H): Satzzahlen und Maximallängen sind Schätzwerte (Segmentierung von Doppelpunkten/Reden ist Auslegungssache); Wortzahlen gezählt aus vergrößerten Ausschnitten, Fußnotenziffern und Überschrift nicht mitgezählt.
- B2 L46 (T-B2-L46-H): Satzzahlen und Maximallängen sind Schätzwerte (Segmentierung von Doppelpunkten/Reden ist Auslegungssache); Wortzahlen gezählt aus vergrößerten Ausschnitten, Fußnotenziffern und Überschrift nicht mitgezählt.
- B2 L47 (T-B2-L47-H): Satzzahlen und Maximallängen sind Schätzwerte (Segmentierung von Doppelpunkten/Reden ist Auslegungssache); Wortzahlen gezählt aus vergrößerten Ausschnitten, Fußnotenziffern und Überschrift nicht mitgezählt.
- B2 L48 (T-B2-L48-H): Satzzahlen und Maximallängen sind Schätzwerte (Segmentierung von Doppelpunkten/Reden ist Auslegungssache); Wortzahlen gezählt aus vergrößerten Ausschnitten, Fußnotenziffern und Überschrift nicht mitgezählt.
- B2 L49 (T-B2-L49-H): Satzzahlen und Maximallängen sind Schätzwerte (Segmentierung von Doppelpunkten/Reden ist Auslegungssache); Wortzahlen gezählt aus vergrößerten Ausschnitten, Fußnotenziffern und Überschrift nicht mitgezählt.
- B2 L50 (T-B2-L50-H): Satzzahlen und Maximallängen sind Schätzwerte (Segmentierung von Doppelpunkten/Reden ist Auslegungssache); Wortzahlen gezählt aus vergrößerten Ausschnitten, Fußnotenziffern und Überschrift nicht mitgezählt.
- B3 L51 (T-B3-L51-E, T-B3-L51-H): Zeilenzahl des Lesetexts nicht ermittelbar (Rand 5er-Zählung bis 20+); Sätze ca.; Wörter 13: ohne Sprechernamen gezählt aus Abschrift (±3).
- B3 L52 (T-B3-L52-E, T-B3-L52-H): Zeilenzahl; Wörter 17 aus Abschrift (±3); Ende von Z. 21 unklar.
- B3 L53 (T-B3-L53-E, T-B3-L53-H): Zeilenzahl; Wörter aus Abschrift (±3).
- B3 L54 (T-B3-L54-E, T-B3-L54-H): Zeilenzahl; Wörter aus Abschrift (±3).
- B3 L55 (T-B3-L55-E, T-B3-L55-H): Zeilenzahl, Wörter aus Abschrift (±3).
- B3 L56 (T-B3-L56-E, T-B3-L56-H): Zeilenzahl; Wörter aus Abschrift (±3).
- B3 L57 (T-B3-L57-E, T-B3-L57-H): Zeilenzahl; Wörter ±3.
- B3 L58 (T-B3-L58-E, T-B3-L58-H): Zeilenzahl; Wörter ±3.
- B3 L59 (T-B3-L59-E, T-B3-L59-H): Zeilenzahl; Wörter ±3.
- B3 L60 (T-B3-L60-E, T-B3-L60-H): Satzzahlen sind je nach Segmentierung (Doppelpunkte) geschätzt; Zeilenwörter gezählt.
- B3 L61 (T-B3-L61-E, T-B3-L61-H): Satzzahl in Einstiegstext 66 nach Punkten gezählt.
- B3 L62 (T-B3-L62-E, T-B3-L62-H): Sachtext auf S. 70 nur inhaltlich aufgenommen; Satzzählung bei Doppelpunkten geschätzt.
- B3 L63 (T-B3-L63-E, T-B3-L63-H): Satzzahlen nach Satzzeichen, bei Redeeinleitungen geschätzt.
- B3 L64 (T-B3-L64-E, T-B3-L64-H): Zeilenzählung in der E-Book-Ansicht weicht vom Druck ab; Wörter nach Sätzen gezählt.
- B3 L65 (T-B3-L65-E, T-B3-L65-H): Satzzählung im Dialog nach Satzzeichen (inkl. Fragesätze); Fußnoten keine auf S. 93 erkennbar.
- B3 L66 (T-B3-L66-E, T-B3-L66-H): Satzzählung nach Satzzeichen; Zeilen entsprechen der Druckzählung (25 Zeilen).
- B3 L67 (T-B3-L67-E, T-B3-L67-H): Satzzählung nach Satzzeichen; Inschrift im Kasten mitgezählt (11 Wörter).
- B3 L68 (T-B3-L68-E, T-B3-L68-H): Zeilenzahl 17 nach Druckzählung (Zeilen-Markierungen 5, 10, 15).

Lektionen mit leerem oder „keine“-Vermerk: .

## 7. Aufräumen (Protokoll)

- Prüfung von `lesetexte.json` auf Latein: Skript `pruefung_latein.py` (Heuristik: Wörter ohne deutsches Vorkommen mit lateinischer Endung). 16 Felder enthielten mehr als 8 lateinische Wörter am Stück (alle `grammatik_im_text`, Formenlisten wie „Perfekt ca. 14 (venerunt, …)“); sie wurden auf höchstens 8 Wörter gekürzt (Protokoll `/home/claude/skripte/lesetexte_bau/kuerzungen_protokoll.json`). Belegstellen: 181, längste 8 Wörter. Nach der Kürzung 0 Funde. Die Rohdateien der Helfer (Kopien in `aufgaben/`) enthalten die ungekürzten Formenlisten, sonst keinen Fließtext.
- Gelöscht (36 Dateien mit lateinischem Fließtext der Lesetexte):
  - /home/claude/work_lt2b/L38.txt
  - /home/claude/work_lt2b/L39.txt
  - /home/claude/work_lt2b/L40.txt
  - /home/claude/work_lt2b/L41.txt
  - /home/claude/work_lt2b/L42.txt
  - /home/claude/work_lt2b/L43.txt
  - /home/claude/work_lt2b/L44.txt
  - /home/claude/work_lt2b/L45.txt
  - /home/claude/work_lt2b/L46.txt
  - /home/claude/work_lt2b/L47.txt
  - /home/claude/work_lt2b/L48.txt
  - /home/claude/work_lt2b/L49.txt
  - /home/claude/work_lt2b/L50.txt
  - /home/claude/work_lt2b/S107.txt
  - /home/claude/work_lt2b/S121.txt
  - /home/claude/work_lt2b/S153.txt
  - /home/claude/work_lt2b/S89.txt
  - /home/claude/work_lt3a/l51_t10.txt
  - /home/claude/work_lt3a/l51_t13.txt
  - /home/claude/work_lt3a/l52_t17.txt
  - /home/claude/work_lt3a/l53_t18.txt
  - /home/claude/work_lt3a/l53_t21.txt
  - /home/claude/work_lt3a/l54_t22.txt
  - /home/claude/work_lt3a/l54_t25.txt
  - /home/claude/work_lt3a/l55_t34.txt
  - /home/claude/work_lt3a/l55_t37.txt
  - /home/claude/work_lt3a/l56_t38.txt
  - /home/claude/work_lt3a/l56_t41.txt
  - /home/claude/work_lt3a/l57_t42.txt
  - /home/claude/work_lt3a/l57_t45.txt
  - /home/claude/work_lt3a/l58_t46.txt
  - /home/claude/work_lt3a/l58_t49.txt
  - /home/claude/work_lt3a/l59_t58.txt
  - /home/claude/work_lt3a/l59_t61.txt
  - /home/claude/work_lt3a/z31.txt
  - /home/claude/work_lt3a/z55.txt
- Behalten (kein Fließtext; nur Formenlisten, Belegfragmente bis 5 Wörter, Zählsummen, Skripte, Helfer-JSON): work_lt1a (alle), work_lt1b (alle, inkl. zaehlung_*.txt), work_lt2a (alle), work_lt2b/bau.py, daten.py, notizen.md, zaehl.py, work_lt3a/bau.py, notizen.txt, work_lt3b (alle). Meinung: daten.py, notizen.md und bau.py in lt2b/lt3a enthalten Formenlisten und Kurzzitate; falls auch diese weg sollen, bitte Anweisung.

## 8. Offen

- Band 2 L38–50: Einstiegslesestück nicht erfasst (ob vorhanden, am Buch prüfen).
- Zählweise Sätze/längster Satz uneinheitlich zwischen Helfern und ChatGPT; Nachzählung nach fester Regel nötig (siehe Vergleichsdatei, Abschnitt 5).
- Fußnoteninhalte nicht im Bestand; Vorgriffe mit Fußnotenstütze bleiben unentschieden.
- Rolle des Zusatztexts S. 80 (Band 3, „Beispielsatz zur Einrückmethode“, 21 Wörter) ist als zusatz geführt, ist aber Methodenbeispiel.
