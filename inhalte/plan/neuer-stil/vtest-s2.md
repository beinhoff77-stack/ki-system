# VTEST-S2 – „Verstehen“ nur mit Kennzeichen (Schnittstellen-Notiz)

Stand 02.12.2026, nichts eingespielt. Paket: `tools/tests/vtest_s2_einspielen.py` → Migration `supabase/migrations/20261214_vtest_s2_verstehen_kennzeichen.sql`
(= `tools/tests/aus/vtest_s2_einspielen.sql`), Probe `tools/tests/aus/vtest_s2_probe.sql`, Test `tools/tests/vtest_s2_test.py`.

## Regel

`schule.aufgabe_verstehen(a)` ist wahr, wenn die Aufgabe Klasse V ist (typ/form wie bisher, kein Lückenweg, keine Schema-Aufgabe) **und**
sie im Übungs-Vorrat liegt **oder** eine Zeile in `schule.aufgabe_vtest` hat. Außerhalb der Übung (test, korrektur, sicherung, expedition, bonus)
macht die Denk-Art einer alten Aufgabe sie also nicht mehr zur Verstehens-Aufgabe; gekennzeichnete Rechen-Aufgaben (ohne V-Art) bleiben Rechnen.
Geändert: nur diese Funktion, eine eingefügte Bedingung (prosrc-md5 `a15fa09d…` → `6f7ba190…`). Keine neue Spalte, kein neues Feld.

## Wer liest aufgabe_verstehen

| Stelle (Fundstelle) | liest | Wirkung von VTEST-S2 |
|---|---|---|
| `karte_verstehen_noetig` (20261212_vtest_s.sql, Z. 299) | Übung | keine (Übungs-Zweig unverändert, Paket prüft das) |
| `karte_verstehen_ok` (Z. 320) | `karte_stand.gezaehlt` = nur Übung (karte_buchen bucht nur pool uebung) | keine |
| → `karte_verstehen_pflicht`, `karte_landet`, `etappen_stand.verstehen_noetig/_ok` | über die beiden | keine |
| `verstehen_korrektur_art` (Z. 333) | Aufgaben der letzten abgeschlossenen Testsitzung (test, korrektur, im Nachtest sicherung) | ja, nur bei alten Aufgaben mit V-Art |
| `test_starten_intern` Teil a Nachtragstest (Z. 375) | test, korrektur | ja (Reihenfolge), nur Verstehens-Modus |
| `test_starten_intern` Teil b Korrektur (Z. 428) | korrektur | ja (Auswahl), nur Verstehens-Modus |
| VTEST-S Kennzahlen im Paketbericht (Z. 613–628), `tools/vtest_sql.py` (Z. 764/813, Vorher/Nachher-Vergleich) | alle | nur Zählung |
| `nachtest_auswahl`, `nachtest_stand` | nur `aufgabe_vtest` (Sichtbarkeit), nicht die Art | keine |
| Fehlerkarten (`fehlerkarte_*`, 20261210) | liest typ/Art nicht | keine |
| App (`lernen*.js`) | liest weder aufgabe_verstehen noch die Art-Liste | keine |

Im Verstehens-Modus aus (Schalter `verstehen_test_an` = 0) liest `test_starten_intern` die Funktion nicht.

## Probe und Einspielen

Beide Pakete vergleichen vorher/nachher (nur lesend): Verstehens-Aufgaben je Vorrat (jede Abweichung mit Kennnummer) und für alle Kinder × alle Etappen
mit Test-/Korrektur-Aufgaben die Auswahl im Verstehens-Modus (Art der falschen Aufgabe, nächste Korrektur, nächste Nachtragstest-Aufgabe), gezählt für alle
(Schalter 1) und für Testkinder (Schalter 2). Abbruch, wenn sich im Übungs-Vorrat etwas ändert oder danach außerhalb der Übung eine Aufgabe ohne
Kennzeichen als Verstehen gilt. Reihenfolge mit TYP1: egal; VTEST-S2 zuerst ist sicherer (dann ist TYP1 außerhalb der Übung ein reines Etikett).
