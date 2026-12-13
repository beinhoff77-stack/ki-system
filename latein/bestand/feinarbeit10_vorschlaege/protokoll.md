# Feinarbeit 10 – Protokoll (13.12.2026)

Skripte: /home/claude/skripte/feinarbeit10/ (t1.py, t2.py, t3.py = Texte; pruef.py = Prüfung/Maß; teil2_spec.py = Teilungsvorschläge; bau.py = Ausgabe). Maßgebliche Dateien unverändert (nur gelesen). Python mit `python3 -I`.

## Teil 1 – Regeltexte Band 2 und B1 L13

- Enthalten: 80 Schritte (Band 2: 77, B1 L13: 3); fehlend 0, überzählig 0. Ausgabe: /home/claude/ergebnisse/feinarbeit10/regeltexte_b2_neu.json
- B1 L13: Der vorhandene Text ist NICHT eigen (kein `regel_stand`, noch buchnah mit „S.209“, „Verweis T9.3“, „Kasten“). Deshalb ebenfalls neu gefasst; `regel_alt` = bisheriger Text.
- Abstand (SequenceMatcher auf kleingeschriebenen Leerraum-Tokens, autojunk=False, ×100 gerundet): Höchstwert 51, Mittel 38.4, Median 39; Schritte ab 55: 0 (Erstfassung hatte 9 darüber, neu strukturiert: L27-GESCHAFFT, L32-GESCHAFFT, L36-G2F, L38-GESCHAFFTa/b, L42-G1S, L45-G1S, L45-G2Sa, L48-WH1S).
- Klassen: unter 30: 12, 30–44: 45, 45–54: 23.
- Formen mit Längen-/Kürzezeichen aus `regel_alt` stehen im neuen Text (Wortstück-Ebene, Bindestriche trennen, Groß/Klein egal): 79 von 80 Schritten ohne Abweichung; 1 Abweichung bewusst: G-B2-L38-G1S, alt „orāvērunt“ (Tippfehler im Altext, ohne Längenzeichen auf o), neu „ōrāvērunt“ wie im Buchbeispiel.
- Satzvergleich (Satz > 6 Wörter, Ähnlichkeit ≥ 0,8 zu einem Altsatz): nach Überarbeitung nur noch Latein-/Übersetzungsbeispiele und reine Formenlisten (z. B. Neptun-Beispiel, Verbenlisten).
- Keine Verweise auf Seiten/Kästen/Tabellen/T-Nummern/Übungen im neuen Text; Verweis auf Formen („siehe Formen“) nur bei Schritten mit nicht leerem Feld `formen` (Skriptprüfung). Abkürzungen (PPP, PPA, PC, KNG, AcI, Abl. abs.) beim ersten Auftreten ausgeschrieben bzw. erklärt; „immer/stets/niemals“ nur noch in deutschen Übersetzungen („(immer) wenn“, „niemals“ in Buchbeispielen).
- Wortzahl neue Texte: Mittel 99, Maximum 192 (Teilung siehe Teil 2).

### 8 Beispiele (alt → neu, Anfang)

**G-B1-L13-G1F** (Abstand 46)
- alt: Das Perfekt ist im Lateinischen wie im Deutschen eine Vergangenheitsform. Im Deutschen entsteht es aus einer Form von „haben“ oder „sein“ und dem Part …
- neu: Das Perfekt ist eine Vergangenheitsform, im Lateinischen wie im Deutschen. Deutsch baust du es aus „haben“ oder „sein“ und dem Partizip II (ich habe g …

**G-B2-L26-G2F** (Abstand 47)
- alt: Substantive der u-Deklination enden im Nom. Sg. auf -us und im Gen. Sg. auf langes -ūs (vultus, vultūs). Sie sind in der Regel maskulin; zwei Ausnahme …
- neu: In der u-Deklination endet der Nominativ Singular auf -us, der Genitiv Singular auf langes -ūs (vultus, vultūs). Meistens sind diese Wörter männlich.  …

**G-B2-L27-G1Sb** (Abstand 24)
- alt: Soll beim Passiv angegeben werden, welche Person etwas mit dem Subjekt tut, steht im Lateinischen ā/ab + Ablativ. Sachen u. Ä. stehen dagegen ohne Prä …
- neu: Willst du beim Passiv sagen, von welcher Person etwas getan wird, setzt du ā oder ab mit dem Ablativ. Bei Sachen und Ähnlichem steht der bloße Ablativ …

**G-B2-L30-G2F** (Abstand 31)
- alt: Perfekt Passiv: wird in allen Konjugationen mit dem PPP und einer Form von esse im Präsens gebildet. Lerntipp: lat. PPP + Präsens von esse; dt. Präsen …
- neu: Perfekt, Plusquamperfekt und Futur II Passiv bildest du in allen Konjugationen aus dem PPP und einer Form von esse. Welche Zeit entsteht, hängt von de …

**G-B2-L33-G2S** (Abstand 24)
- alt: Das PPA kann – wie das PPP (→ L32 G2 S) – auch die Funktion eines Adverbiales übernehmen und dann mit einem Adverbialsatz wiedergegeben werden (→ L33  …
- neu: Wie das PPP kann das PPA auch Adverbiale sein und mit einem Adverbialsatz wiedergegeben werden. Dabei drückst du die Gleichzeitigkeit aus. Die Sinnric …

**G-B2-L36-G1S** (Abstand 46)
- alt: Im Lateinischen kann der Konjunktiv Imperfekt eine Situation oder Handlung in der Gegenwart beschreiben, die nicht wirklich geschieht, also nicht real …
- neu: Der Konjunktiv Imperfekt kann im Lateinischen etwas beschreiben, das in der Gegenwart nicht wirklich ist. Das nennt man Irrealis der Gegenwart. Im Deu …

**G-B2-L41-G2S** (Abstand 47)
- alt: 1. Ort, Ausgangspunkt und Richtung werden üblicherweise mit Präpositionen ausgedrückt. Im Lateinischen stehen bei Städtenamen ohne Attribut keine Präp …
- neu: Ort, Ausgangspunkt und Richtung drückt man meist mit Präpositionen aus. Bei Städtenamen ohne Attribut fehlt die Präposition. Dafür gibt es drei Kasus. …

**G-B2-L47-G2S** (Abstand 42)
- alt: 1. Im Gegensatz zu direkten Fragen hängen indirekte Fragen von einem übergeordneten Satz ab. 2. Im Lateinischen stehen indirekte Fragesätze immer im K …
- neu: Indirekte Fragen hängen im Unterschied zu direkten Fragen von einem übergeordneten Satz ab. Im Lateinischen stehen sie im Konjunktiv. Es gibt drei Art …

### Fachliche Zweifel / Hinweise je Schritt

- G-B1-L13-G1F: Alter Text war buchnah (kein regel_stand), daher neu gefasst. Betonungshinweis nach den Buchformen: -ērunt mit betontem langem ē; Aussage zu -imus (kurzes i) ist meine Ergänzung nach der Quantitätsregel, bitte am Druck prüfen.
- G-B1-L13-G1S: Alter Text war buchnah (kein regel_stand), daher neu gefasst; Verweis L13 Ü5b gestrichen.
- G-B1-L13-G2F: Alter Text enthielt 'S.209/S.210', 'Verweis T9.3' und 'L5 G2 F': Verweise gestrichen. Alter Text war buchnah (kein regel_stand), daher neu gefasst statt nur gemeldet.
- G-B2-L26-G2F: Der Merkteil zur konsonantischen Deklination (Endungen nach Geschlecht) steht im Buch an dieser Stelle; er gehört sachlich zur konsonantischen Deklination, bleibt hier der Vollständigkeit halber.
- G-B2-L27-G1F: Bezeichnung 'kons. Konj. (ī)' (Feld formen) wie im Druck; vgl. Zweifel zu 'ī' bei cupĕre/capere in Band 1 (Vokal kurz, Bezeichnung am Druck prüfen).
- G-B2-L27-G2F: Text ist lang (rund 150 Wörter), Teilung in Teil 2 vorgeschlagen. Randhinweis 'agēris ↔ agēris' im Alttext: ersten Wert mit kurzem e (agěris) gesetzt, am Druck prüfen.
- G-B2-L28-G1F: Alttext 'immer in KNG-Kongruenz' zu 'richtet sich nach' umformuliert.
- G-B2-L29-G1S: Alter Text sagt für prīmus/ūnus 'immer ein als'; neu 'ergänzt du als' ohne 'immer' (Buchaussage unverändert gemeint, am Druck prüfen).
- G-B2-L29-G2F: Fachlicher Zweifel: 'cum duōbus mīlibus mīlitibus' steht so im Buch (Dativ/Ablativ mīlitibus); klassisch wäre nach mīlia der Genitiv (mīlitum). Form unverändert übernommen, am Druck prüfen. Text ist lang, Teilung vorgeschlagen.
- G-B2-L30-G1F: Text lang, Teilung vorgeschlagen.
- G-B2-L32-G2S: Alter Text enthielt 'Geschafft! (S.204)' mit PC-Bonbon (Stoff steht auch in L32-GESCHAFFT); beide Schritte inhaltlich gedoppelt, wie im Buch. Text lang, Teilung vorgeschlagen. Im Satz 'Philosophus rogātus adulēscentēs docuit' habe ich auf das Beispiel nur verwiesen (Buchbeispiel des Schritts).
- G-B2-L33-G1S: Verweis 'L32 G1 S' auf einen anderen Schritt bleibt stehen (nur Schrittname, kein Buchverweis); bitte in der App als Link zeigen oder streichen.
- G-B2-L35-WHF: Alter Text verwies auf T10.1, T10.1.1-3, T10.3, T9: gestrichen. Text lang, Teilung vorgeschlagen. Der Hinweis auf eine deutsche Formenübersicht (T9) entfällt; falls die App eine hat, dort verlinken.
- G-B2-L36-G1S: Deutsche Beispiele (riefe, sähe, kämen, sprächen) und Hinweis auf starke Verben aus dem Alttext übernommen (T9-Verweis gestrichen).
- G-B2-L36-G1F: 'kons. Konjugation (ī)': Bezeichnung wie im Druck; vgl. Zweifel zu ī/kurzem i in Band 1, am Druck prüfen. Merkhilfe 'immer gilt' aus dem Alttext zu 'ist' abgeschwächt formuliert.
- G-B2-L36-G2F: Text lang, Teilung vorgeschlagen. Alttext enthielt 'immer gilt': in Merkhilfe als Gleichung formuliert.
- G-B2-L37-G1S: Fachlicher Zweifel: Alttext 'steht in der Regel das Perfekt (hier: cōnspēxit)' bezog sich auf ein nicht mitgeliefertes Beispiel; ich habe die Aussage auf 'sobald' eingegrenzt, weil das Imperfekt (cum accēdēbat) in den Buchbeispielen steht. cōnspēxit ohne Satz übernommen, bitte am Druck prüfen. Text lang, Teilung vorgeschlagen.
- G-B2-L38-G1S: Fachlicher Zweifel: Alttext nennt 'nē ... parceret' ohne Satz und Übersetzung (nicht in den Buchbeispielen); ich habe nur die Form ohne Übersetzung übernommen, bitte am Druck prüfen. Alttext verwendet 'adeō' als Hinweiswort, steht nur in der Regel. Text lang, Teilung vorgeschlagen. Alttext schreibt 'orāvērunt' (ohne Längenzeichen auf dem ersten o, Tippfehler); im neuen Text 'ōrāvērunt' wie im Buchbeispiel, daher meldet die Formenprüfung dort genau diese eine Abweichung (bewusst).
- G-B2-L43-GS: Alttext 'niemals wörtlich oder als Relativsatz' abgeschwächt zu 'passen nicht' (Zweitprüfer-Kritik an Absolutaussagen); sachlich nach Buch gemeint. Text lang, Teilung vorgeschlagen.
- G-B2-L45-G1S: Buchaussage 'in der Regel in Nebensätzen' übernommen; der Konjunktiv Präsens steht auch in Hauptsätzen (Aufforderung, Wunsch), das behandelt das Buch hier nicht.
- G-B2-L45-G2Sa: Wie L45-G1S: 'in der Regel in Nebensätzen' nach Buch.
- G-B2-L47-G2S: Alttext 'immer im Konjunktiv' zu 'im Konjunktiv' abgeschwächt (Zweitprüfer-Kritik an 'immer').
- G-B2-L48-WH2F: Fachlicher Zweifel: Alttext schreibt Imperfekt Konjunktiv als '-rē', in L36 G1 F als '-re-' (Moduszeichen); Längenzeichen am Druck prüfen. 'kons. Konjugation (ī)': Bezeichnung wie im Druck (vgl. Zweifel zu ī/kurzem i in Band 1).
- G-B2-L50-WH2S: Alttext 'immer in KNG-Kongruenz' zu 'stimmen überein' umformuliert.

## Teil 2 – Teilung langer Regelkarten

- 26 Schritte, 84 Teilkarten (Ausgabe: regelkarten_teilung.json; Teilkarten heißen <id>#1 …, zusätzlich Feld `id`).
- Auswahl: die 10 Schritte mit `zu_lang_teilen` (B1: L01-G2F, L04-G2F, L17-G1S, L19-G1F, L20-G1S, L23-G1F, L24-G1S; B3: L51-G1F, L53-WHS, L68-G2S) plus 16 weitere mit mehr als 150 Wörtern (Band 1: L05-G2S, L13-G2F, L15-G2F, L22-G1F, L24-G2S; Band 2: L27-G2F, L29-G1S, L29-G2F, L30-G1F, L32-G1S, L32-G2S, L34-G2S, L35-WHF, L36-G2F, L38-G1S, L43-GS). Grundlage: Fassung-7-Text bzw. mein neuer Band-2-/L13-Text.
- Prüfungen: Teilkarten sind wörtliche Ausschnitte des Gesamttexts (nur Umordnung ganzer Sätze/Absätze, kein Satz geändert); jedes Segment genau einmal verwendet; Vielfachmenge der lateinischen Formen mit Längenzeichen in den Teilkarten = Gesamttext (0 Abweichungen); Wörter je Teilkarte höchstens 88 (alle unter 90); je Schritt 2 bis 4 Teilkarten.
- Auffälligkeiten in den unveränderten Fassung-7-Texten (bewusst nicht geändert, da Teilung ohne Inhaltsänderung): noch Buchverweise „S.212/213“, „S.221“, „S.231/232“, „L4 Üb9“, „(Tabelle)“ in B1 L04-G2F, L15-G2F, L19-G1F, L22-G1F, L23-G1F, L24-G1S; unerklärte Abkürzung „PFA“ in B3 L53-WHS; „Aeneas-Beispiel“ in B1 L24-G1S ohne sichtbaren Satz.

| Schritt | Wörter gesamt | Teilkarten (Wörter) |
|---|---|---|
| G-B1-L01-G2F | 234 | Nomen, Substantiv und Deklination (73); Der Bauplan eines Substantivs (56); Nominativ Singular: a- und o-Deklination (39); Artikel und Genus (66) |
| G-B1-L04-G2F | 231 | Kons. Konjugation mit i-Erweiterung (62); Der Imperativ (58); Konjugation erkennen, Betonung (65); Verwechslungsfallen und Überblick (46) |
| G-B1-L05-G2S | 160 | esse als Hilfsverb (32); esse als Vollverb (59); Attribut oder Prädikatsnomen (69) |
| G-B1-L13-G2F | 160 | Perfektstamm bei der konsonantischen Konjugation (46); Stammformen lesen (44); esse und posse (70) |
| G-B1-L15-G2F | 161 | Dehnungsperfekt (60); Perfekt ohne Veränderung des Stammes (52); Geschafft: alle Perfektarten (49) |
| G-B1-L17-G1S | 274 | Was ist ein AcI? (56); Wann steht ein AcI? (56); Übersetzen und unterscheiden (88); Zeitverhältnis: Gleichzeitigkeit (74) |
| G-B1-L19-G1F | 300 | Drei Gruppen: ein-, zwei- und dreiendig (75); Kongruenz und Endungen (85); Drei Abweichungen (64); Lernform und Überblick (76) |
| G-B1-L20-G1S | 182 | Possessivpronomina im Lateinischen (77); Reflexiv oder nicht? (64); Lateinisch genauer: suus oder eius (41) |
| G-B1-L22-G1F | 152 | Bedeutung und Bildung (67); Merkhilfen (32); Weitere Formen: velle, nōlle, mālle, īre (53) |
| G-B1-L23-G1F | 239 | Futur I: Bedeutung und Verfahren (81); Formen von agere und capere (40); esse und posse (38); velle, nōlle, mālle und īre (80) |
| G-B1-L24-G1S | 296 | Beiordnung und Unterordnung (76); Adverbialsatz und Sinnrichtungen (73); dum und postquam: Zeitverhältnis (73); Nebensätze erkennen (74) |
| G-B1-L24-G2S | 168 | Futur II (86); Alle Tempora im Überblick (82) |
| G-B2-L27-G2F | 157 | Imperfekt Passiv (56); Futur I Passiv: a- und e-Konjugation (60); Futur I Passiv: i- und konsonantische Konjugation (41) |
| G-B2-L29-G1S | 157 | Substantiv als Prädikativum (85); Adjektiv als Prädikativum (72) |
| G-B2-L29-G2F | 182 | Zahlen 11 bis 19 (70); Zahlen 20 bis 99 (26); Hunderter und Tausender (86) |
| G-B2-L30-G1F | 178 | PPP bilden (56); Unregelmäßiges PPP und Stammformen (70); Mischform und Beispiele (52) |
| G-B2-L32-G1S | 170 | Das PC als Attribut (51); Vorzeitigkeit und Wortstellung (39); Wörtlich oder als Relativsatz (80) |
| G-B2-L32-G2S | 192 | PC als Adverbiale (54); Sinnrichtungen (53); PC ohne Bezugswort (29); Das PC-Bonbon (56) |
| G-B2-L34-G2S | 164 | Beiordnung (85); Präpositionalausdruck (52); Ablativ der Empfindung (27) |
| G-B2-L35-WHF | 181 | Zeiten aus dem Präsensstamm (77); Zeiten aus dem Perfektstamm (Aktiv) (65); Passiv und Merke (39) |
| G-B2-L36-G2F | 156 | Aktiv (84); Passiv und die drei Modi (72) |
| G-B2-L38-G1S | 172 | ut und nē mit Konjunktiv; Wunsch (80); Final (36); Konsekutiv (56) |
| G-B2-L43-GS | 173 | Aufbau des Ablativus absolutus (39); Unterschied zum PC (38); Übersetzen, Sinnrichtung, Zeitverhältnis (50); Zusätze und Beispiel (46) |
| G-B3-L51-G1F | 178 | Die drei Steigerungsstufen (36); Komparativ (65); Superlativ (77) |
| G-B3-L53-WHS | 192 | Passivbildung und Zeitverhältnis (60); Attribut und Adverbiale (52); Übersetzungsarten (80) |
| G-B3-L68-G2S | 203 | Verschränkter Relativsatz mit AcI (45); Übersetzungsmöglichkeiten beim AcI (68); Verschränkung mit Abl. abs. (32); Vergleich und Notlösung (58) |
