# Nacharbeit B5 (11.12.2026): Auslöser-Härtung, Texte

## (3) Auslöser-Prüfungen (Gegenprüfung 1620 a bis c): wo gehärtet wird
Härtung = voller Vergleich mit `pg_get_triggerdef(oid)` gegen den Sollwert (deckt WHEN, UPDATE OF, Argumente, Zeitpunkt, Ereignisse, ROW/STATEMENT, Funktion ab), zusätzlich Name, `tgenabled = 'O'`, nicht intern.

| Stelle | Schwäche | Eingespielt? | Wo gehärtet |
|---|---|---|---|
| a) EINST-NP Teil A: Einspielen, Selbstprüfung, Rücknahme (`tgtype = 23`) | WHEN (false), UPDATE OF anderer Spalte würden durchgehen | ja, Einspiel-Datei bleibt | **Rücknahme: `einst_np_werte_ruecknahme_v3.sql` maßgeblich (v2 von der Gegenprüfung abgelehnt: fehlende Hülle ergab NULL).** Einspielen/Selbstprüfung: erst in einer künftigen Fassung von Teil A (nur bei Neueinspielen nach Rücknahme; B prüft den Auslöser schon voll, deshalb ist die Lücke im Betrieb abgedeckt). |
| b) NP-RUNDE `karte_np_takt`: gar keine Auslöser-Prüfung, Rücknahme löscht nach Namen | fremder Auslöser gleichen Namens würde überschrieben/gelöscht | ja, Einspiel-Datei bleibt | **Rücknahme: `np_runde_ruecknahme_v3.sql` maßgeblich (v2 abgelehnt: np0-Sicherungsstand nur auf Existenz geprüft).** Einspielen: künftige Fassung (Einspielen ersetzt den Auslöser ohnehin per drop/create; Prüfung vorher: `pg_get_triggerdef` von `karte_np_takt` muss fehlen oder dem Sollwert entsprechen). |
| c) `regel_einst_revision` (EINST-S1, geprüft in EINST-ERLASS, -WDH2, -NP B nur nach Name/Funktion) | Auslöser mit WHEN oder ohne DELETE würde unbemerkt Revisionen auslassen | ja | **Neue Pakete** prüfen ihn voll: `einst_texte_b5` tut es schon (Sollwert `CREATE TRIGGER regel_einst_revision AFTER INSERT OR DELETE OR UPDATE ON schule.regel FOR EACH ROW EXECUTE FUNCTION schule.einst_regel_geaendert()`, live gelesen 11.12.2026). Alle künftigen Katalog-Pakete übernehmen diese Zeile. Rücknahmen brauchen sie nicht (sie ändern nur Katalogzeilen). |

Wie gebaut: v2-Dateien aus den alten (`rueck_v2_erzeugen.py`), v3 aus v2 (`rueck_v3_erzeugen.py`) durch genau benannte Textersetzungen; alte und v2-Dateien bleiben unverändert. Text-Paket: Generator `einst_texte_b5.py` (exakte Fingerabdrücke alt/neu, Texte wörtlich).

Maßgebliche md5 (12.12.2026): einst_np_werte_ruecknahme_v3.sql 037e11655a812f6a40c64e11c01cd687, np_runde_ruecknahme_v3.sql 3abfea02be038fa1b5f5c7c69be096f5, einst_texte_b5_einspielen.sql e5fc8acb61bd2d2733c5bb8fa9572790, einst_texte_b5_probe.sql 4a72ecda50097d26a6648382b6bd1909, einst_texte_b5_ruecknahme.sql 1004369e57e71865e5493a9a40aebc61; `einst_erlass_ruecknahme_v2.sql` 2057cc8f9ba9e8c6a0337c03d1e57fad (unverändert).

## (4) Textvorschläge (nichts in die App eingebaut)

a) Zusatz im Erlass-Hinweis (Feld „Wirkt ab“ der zwei Zeilen), Wortlaut: „Ist die erste fällige Wiederholung falsch oder mit Tipp gelöst, ist der Erlass für diese Etappe verbraucht.“ Gebaut als kleines Katalog-Paket `einst_texte_b5` (nur Texte, relative Zählung, Revision unverändert): `supabase/migrations/20270114_einst_texte_b5.sql`, Probe, Rücknahme, Test. Nicht eingespielt.

b) Absatz für die Info-Seite (Eltern), z. B. nach dem Kasten „Die Nachprüfung“ oder bei den Wiederholungen:
„**Erlass.** Landet eine Etappe ohne Fehler oder nur mit wenigen Fehlern und wird die erste Wiederholung richtig gelöst, ohne Tipp, entfallen die nächsten ein oder zwei Wiederholungen: Die Etappe springt gleich weiter. Wie viele entfallen, kannst du unter Einstellungen → Wiederholungsstufen einstellen („Erlass nach direkter Landung“ und „nach sauberer Landung“; 0 heißt: nichts entfällt). Ist die erste fällige Wiederholung falsch oder mit Tipp gelöst, ist der Erlass für diese Etappe verbraucht. Eine Änderung gilt ab der nächsten bestandenen ersten Wiederholung.“

c) Katalogtext für den gesperrten Wert `cockpit_nachpruefung_je_lerntag` (im selben Paket, ändert die Bindung nicht, weil die Zeile von B nicht gebunden wird):
- erklaerung: „Wirkt nicht mehr: Seit die Nachprüfung in der täglichen Wiederholungsrunde läuft, gibt es keine eigenen Nachprüfungskarten je Lerntag mehr. Wie viele Nachprüf-Fragen in die Runde kommen, stellst du unter „Nachprüfung in der Wiederholungsrunde: höchstens … Fragen je Tag“ ein.“
- stufe_grund: „Der Wert wirkt nicht mehr, seit die Nachprüfung in der täglichen Wiederholungsrunde läuft; er bleibt gesperrt und wird nicht mehr gelesen.“
- wirkung_hinweis: „Keine Wirkung mehr.“; risiko_grund: „keine, der Wert wird nicht mehr gelesen“; risiko mittel auf niedrig (sonst zeigt die Seite „Risiko mittel: keine …“).
Folge: Das Paket ändert die Erlass-Zeilen; solange es drin ist, brechen die Rücknahmen von WDH2 und ERLASS ab. Darum ist es Nr 0 der Rücknahme-Reihenfolge.

## (5) „Frist der Nachprüfung in Lerntagen“ ohne Risiko-Kennzeichen
Ja, gewollt: Der Katalogwert `risiko` ist `niedrig` (live gelesen; seit dem Katalogentwurf 26.12.: „ändert nur die Kennzeichnung ‚überfällig‘“). `lernen.js` zeigt Marke und Risikotext nur für `mittel` und `hoch` (Zeilen 10279 und 10304). Im Code von NP-RUNDE ist `ueberfaellig` nur ein Kennzeichen im Ergebnis (np_runde_vorlage.sql Z. 64), es steuert keine Auswahl. Die drei anderen Werte sind `mittel`.
