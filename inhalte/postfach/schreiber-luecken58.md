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
