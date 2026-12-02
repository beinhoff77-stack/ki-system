# Postfach schreiber-luecken58

## 2026-12-02 – FERTIG: fünf neue Etappen für die Lehrplan-Lücken Nr. 14, 9, 13 (nichts eingespielt)

| Thema (Teil) | Etappe | Stelle | Pflicht | Aufgaben |
|---|---|---|---|---|
| 18 zahlen.rechengesetze | zahlenfolge „Zahlenfolgen fortsetzen“ | nach sach | Kür für alle | 18 Ü (4/6/8), 2 Knobel, 1 T, 3 K, 6 S |
| 26 groessen.proportional, Teil 2 (Thema 276, Einheit 304) | graph „Zuordnungen im Graphen lesen“ | nach pruefen | rs_I, rs_II_III; Kür gym_by, MYP | dto. |
| 26 Teil 2 | faktor „Faktor und Ursprungshalbgerade“ | nach graph | rs_I, rs_II_III; Kür gym_by, MYP | dto. |
| 26 Teil 1 (Thema 26, Einheit 67) | verhaeltnis „Verhältnisgleichungen lösen“ | nach geschickt | rs_I, rs_II_III; Kür gym_by, MYP | dto. |
| 99 messen.flaechen_vielecke (Einheit 93) | herleiten „Warum gilt die Flächenformel?“ | nach trapez | gym_by; Kür Realschule, MYP | dto. |

Nr. 10 wurde auf Entscheidung des Nutzers nicht gebaut. 150 Aufgaben, 323 Fehlbilder, 5 Kann-Sätze, 5 Städte, keine Aufgaben-Regel, keine Lehrplan-Zuordnung geändert.

- Generator: `inhalte/generatoren/_luecken58.py` (Hook-Blöcke „LUECKEN58“ in groessen_proportional.py, zahlen_rechengesetze.py, messen.flaechen_vielecke.py). Alte Aufgaben/Karten unverändert, neue Aufgaben hinten.
- Fehlbilder: `inhalte/plan/luecken58-fehlbilder.json`. Pakete: `tools/luecken58_sql.py` -> `supabase/migrations/20261218_luecken58_neue_etappen.sql` (= `tools/tests/aus/luecken58_einspielen.sql`) und `tools/tests/aus/luecken58_probe.sql`. Test: `python3 -I tools/tests/luecken58_test.py` (Nachbau mit erfundenen Daten, endet mit OK).
- Pflicht je Gruppe: nur in den genannten Gruppen; fehlt pflicht_je_schulart (Thema 18, 99, vermutlich 276), legt das Paket den Eintrag der Gruppe aus der wirksamen Liste + Etappe an.
- Probe: innerer Block, Rollback, danach Schreib-Zähler-Vergleich (auch in Untertransaktion), Meldung unter 600 Zeichen (ist 121 Zeichen bei Erfolg), voller Bericht als NOTICE.
- Prüfungen: inhalt_pruefen OK, Verrat-Regeln streng (V-L/K/E/D/Z/A/LL) ohne Meldung, vtest_pruefen OK, Register neu, Blindlösung 150/150 = Soll.

## Offen / nicht prüfbar
- Land und Klasse von Thema 276 (Teil 2) unbekannt; Städte Mandeville/Port Antonio nehmen Jamaika an (Probe meldet die Land-Nr. und prüft nur, dass der Teil genau ein Flug-Land hat).
- GeoNames-Städte nur über die GeoNames-Seiten geprüft (Biel/Bienne 2661513, Ambato 3660689, Mandeville 3489577, Port Antonio 3489005, Holguín 3556969 (statt Trinidad, in Kuba vergeben; Städte live gegengeprüft)); ob sie schon verwendet sind, prüft die Probe.
- „Wieder offen“: Thema 18 (Kür) darf den Flug der Kinder nicht öffnen; Thema 99 herleiten ist Pflicht für gym_by und öffnet einen fertigen Flug von Kind 2 (6/8). Die Probe stoppt dann (NICHT bestanden) und nennt es.
- Lehrplan-Zuordnung (Thema 99: 85, 86–89, 365–370, 595, 596; Thema 26: 572, 601, 604–606; Thema 18: 31–35, 584): nichts geändert, Bericht in der Probe.
- Regelbezug: 5 Karten stehen in regelbezug-lernkarten.json als „offen“ (Redaktion), ohne Aufgaben-Regel.
- Gegen die echte Datenbank nichts geprüft (nur Nachbau), pruefen-aufgabentexte.py prüft nur die Batch-Ordner (7 fremde Treffer, keiner an den neuen Etappen).

## 2026-12-02 – Nachtrag: FT-A-Punkte in der Probe
- verhaeltnis: Stadt Holguín (GeoNames 3556969, 20.887 / -76.263) statt Trinidad (live vergeben).
- Probe/Einspielen brechen mit „FT-A fehlt“ ab, wenn `schule.test_bereit(bigint,bigint)` fehlt. Je Kind (nur lernender_id) und Teil im Bericht: Flugtest bestanden, Test läuft, neue Pflicht-Etappen, Nachtragstest entsteht, `test_bereit` vorher/nachher, ungesehene Test-/Korrektur-Aufgabe fehlt. Meldung weiter unter 600 Zeichen.
- Reihenfolge: FT-A (20261218_fta_…) vor LÜCKEN58 einspielen.

## 2026-12-02 – Nachbesserung nach unabhängiger Blindprüfung (150/150 Lösungen gleich, Befunde bearbeitet)
Behoben (nur die 150 neuen Aufgaben; Zählung jetzt 327 Fehlbilder):
- L58-013 Auswahl neu (vier Aussagen über das dritte Glied, gleicher Anfang), Tipp neutral. L58-086 neuer Graph (Handyvertrag) mit gleich langen, gleich konkreten Optionen; L58-064 Optionen angeglichen.
- L58-102 ganzzahlig (300 g Mehl : 900 g Brot, Lösungsweg widerspruchsfrei). Dezimal-Division entfernt in 072 (12 kg/84 €), 074 (4 s/12 l), 081 (Tabelle 24/60/90), 114 (32 Latten). 075 ganzzahlig (6 | 18).
- L58-105 jetzt 36 : a = 12 : 3; die Karte lehrt das Vertauschen der Seiten (neuer Schritt, Kann-Satz ergänzt), Tipp passend.
- L58-039: Karte (Schritt 4) lehrt „schnell steigend = schmales Gefäß“, Aufgabe nennt es. L58-041 neue, plausible Falschantworten. L58-138 neue Falschantworten. L58-146 neue Frage und gleich lange Optionen („Überlegung“ statt „Hilfslinie“). L58-140 ohne „Katheten“. L58-132 mit Zeichnung (Rechteck gestrichelt).
- Tipps 124 und 136 verraten den Schritt nicht mehr. Fehlbilder neu beschrieben bzw. ersetzt: 042, 045, 071, 075, 097/117, 100, 106, 109, 111, 128/141, 137, 150; abgeschnittene Dezimal-Fehlbilder (045, 109, 114) entfernt bzw. durch echte Werte ersetzt.
- Kleinigkeiten: 035 „wie hoch steht das Wasser“, 018 schwerere Zahlen (98 unter 96/99/101), 058 neue Aufgabe (Punkte aus der Tabelle).
- Ähnlichkeit: graph mit zwei neuen Bildern (Radfahrerin, Heizöltank) in 037/054/055; faktor 085 mit neuem Graphen (R | 6 | 18), 086 neuer Graph; herleiten 142 mit anderer Figur und anderem Text, 150 als Umkehraufgabe statt dritter Trapez-Diagonale.
Bewusst gelassen: L58-029 (negative Zahl; Thema 18 hat negative Zahlen schon, Kür), L58-050 und L58-110 (Knobel am Rand, als Knobel vertretbar), je Etappe 10 Parallelaufgaben (Test/Korrektur/Sicherung sind gewollt zahlengetauscht).

## 2026-12-02 – Nachbesserung 2 (Nachprüfung)
L58-146 Option mit „zwei Rechtecke“ ersetzt durch eindeutig falsche („Dreieck an der Höhe spiegeln“), Längen angeglichen; L58-105 Karten-Beispiel 30 : a = 10 : 2, Tipp neutral, „regel“ der Karte nennt das Vertauschen; L58-013 zweite „kann“-Option (falsch begründet); L58-142 Länge angeglichen; L58-042 Fehlbild klarer; Karte graph „bei gleichmäßigem Zulauf“; L58-140 Grammatik; Dezimalzahlen im Lösungsweg vermieden in L58-045 (60 cm, a = 24), L58-104 (30 s, 35 Schläge, 70) und L58-120 (4 cm : 12 km, 54 km). L58-060: nur umsortiert, so gewollt.

## 2026-12-02 – Zweite Gegenprüfung (Werkstatt 1353)
Testaufgabe herleiten (L58-141) ist jetzt eine Auswahl der gültigen Herleitung (3 begründete Fehlbilder); Graph-Karte: Zeitachse-Satz auf die gezeigten Graphen beschränkt; Prüfliste „Fehlt“ aktualisiert (Punkte 2, 4, 9 berichtet die Probe). Stopp wiederholung → dran in Thema 99 unangetastet (eigener Auftrag).

## 2026-12-02 – Entscheidung Thema 99 (Werkstatt 1353)
Paket und Probe lassen den Übergang Flugstufe „wiederholung/komplett“ → „dran“ in Thema 99 (Einheit 93) zu, wenn der Flugtest bestanden ist und die einzige Ursache die neue Pflicht-Etappe herleiten (gym_by) ist. Die Probe berichtet ihn je Kind (Stufe, Etappen, gelandet, Ziel vorher/nachher, `test_bereit`-Art nachher, neue Pflicht) und zählt ihn in der Meldung („Übergang 99 erwartet N“). Jeder andere Stufenwechsel bleibt „wieder offen“ = Abbruch. Nachbau-Test deckt beides ab.

## 2026-12-02 – Testaufgabe herleiten nach Blindlösung durch zweiten Leser
Aufgabentext nennt a und c als parallele Seiten; richtige Option präzisiert (Dreieck mit a und h, Dreieck mit c und h); falsche Herleitungen mit Ergebnissen 192, 60 und 48 cm² (nur 192 liegt über dem Umgebungsrechteck), jede mit eigenem Fehlbild.

## 2026-12-02 – Testaufgabe herleiten, Gegenprüfung 1355
Optionen ohne Endwert (nur Zerlegung und Term); eine falsche Option hat denselben Term wie die richtige, aber behauptet Rechtecke; Lösungsweg nennt 96 cm². Fehlbilder je falsche Option.

## 2026-12-02 – Gegenprüfung 1357 (Freigabehindernis Übergang ohne Kind-ID)
Der erwartete Übergang Thema 99 gilt nur noch für `lernender_id` 2, Thema 99 / Einheit 93, Flugtest bestanden, Stufe komplett/wiederholung zu dran und tatsächlich offene Pflichtliste genau [herleiten]; derselbe Übergang bei Kind 1 oder jedem anderen Kind ist „wieder offen“ und bricht ab (Nachbau-Testfälle für Kind 1 und Kind 3). Die Probe gibt je betroffenem Kind (Flugtest bestanden, neue Pflicht) nach dem Einspielen `test_art`, `test_bereit` und offene Lernziele aus und prüft verbindlich nachtrag / false / offen enthält die neue Pflicht (Kind 2 Thema 99: genau herleiten; auch das Einspielen bricht sonst ab). Danach simuliert die Probe die Landung von herleiten (karte_stand, mit dem inneren Block zurückgerollt) und prüft nachtrag / true / leer; sonst „PROBELAUF NICHT bestanden“. Die Kurzmeldung nennt beides (z. B. „K2:nachtrag/nicht bereit/herleiten>K2:nachtrag/bereit/leer“) und bleibt unter 600 Zeichen. Aufgaben unverändert.

## 2026-12-02 – Gegenprüfung 1359 (Zweitlauf nach Landung)
Die Vor-Landungs-Prüfung (nachtrag / nicht bereit / offen enthält die neue Pflicht) gilt nur noch beim Ersteinspielen (Zustand alt). Im Zustand neu (Nachprobe, Wiederanlauf) bestehen Probe und Einspieldatei auch nach regulärem Lernfortschritt (z. B. herleiten bei Kind 2 gelandet); der erworbene Stand bleibt erhalten und wird nur berichtet. Nachbau-Regression: Ersteinspielen mit Übergang, danach Landung, dann Probe und Einspieldatei im Zustand neu (bestehen, karte_stand unverändert; mit der alten Fassung scheitert der Test).
Reichweite: Nur die Probedatei simuliert die Landung (direkter karte_stand-Eintrag, zurückgerollt) und prüft den Nachzustand nachtrag / bereit / offen leer. Die Einspieldatei simuliert keine Landung. Die reale Bedienfolge bis zur Landung (Übungen, Sitzt-Regel, App-Funktionen) ist durch den direkten karte_stand-Eintrag nicht abgedeckt.
