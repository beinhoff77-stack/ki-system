# STUFE3-EINSCHALTEN, Fassung 2 (Stand 12.12.2026)

Zweck: Schalter `stufe3_nicht_schwer_an` 0 -> 1 (Entscheidung des Nutzers 11.12.) mit Bindung an den heutigen Live-Stand, plus Textkorrektur der einen Katalogzeile.

## Warum Fassung 2
`stufe3_regel_einschalten.sql` (und `_probe`) binden karte_buchen an den Stand vom 3.12. (Zurückersetzen der STUFE3-Zeile = md5 28265ece...). Seit EINST-WDH2 (20270110) ist karte_buchen live md5 090da56f...; das Zurückersetzen ergibt heute be2e2062... -> die alte Datei bricht mit "karte_buchen nicht im STUFE3-REGEL-Stand" ab (nichts geändert). Alle anderen alten Bindungen passen noch (einheit_lesen_intern mit zurückersetzter Stelle = 842c0310..., zwei Helfer-md5, 380 Zeilen, Schalter 0). `stufe3_regel_zuruecksetzen*.sql` (Variante b, Karten) binden keine md5 und sind nicht betroffen.

## Dateien (neu; die alten bleiben unverändert)
- `tools/tests/aus/stufe3_regel_einschalten_v2.sql` / `..._v2_probe.sql` (Probe = Einspiel-Datei bis auf `v_probe boolean := true`)
- `tools/tests/aus/stufe3_regel_zuruecksetzen_v2.sql` / `..._v2_probe.sql` = RÜCKNAHME (Schalter 0 + alter Katalogtext). Nicht zu verwechseln mit `stufe3_regel_zuruecksetzen.sql` (Variante b).
- Erzeuger `tools/tests/stufe3_einschalten_v2.py`, Test `tools/tests/stufe3_einschalten_v2_test.py`, Live-Text `tools/tests/stufe3_v2_live/einheit_lesen_intern.sql`.

## Bindungen (alle vor jeder Änderung, sonst Abbruch "nichts geändert")
karte_buchen md5 090da56f... und STUFE3-Zeile genau einmal; einheit_lesen_intern md5 dbd307dd... mit genau einem Aufruf von stufe3_uebungen_markieren; aufgabe_schwer_zaehlt md5 c8c70736...; stufe3_uebungen_markieren md5 07803183...; Tabelle 380 Zeilen; einst_lesen() md5 5f28b575..., einst_regel_geaendert() md5 6a5f10cd...; Auslöser regel_einst_revision mit voller Definition (pg_get_triggerdef), aktiv, kein Auslöser auf regel_katalog; Katalogzeile gesperrt und genau wie live (md5 ohne revision/geaendert_am e1189b11...) oder wie vom Paket (4cb3621e...). Sperre `pg_advisory_xact_lock(hashtext('schule.regel_einstellungen'))`.

## NULL-Sicherheit (Gegenprüfung 1713)
Eingangsprüfung in allen vier Dateien: `v_fehlt` listet jedes fehlende Objekt (Tabellen aufgabe, einheit, karte_stand, aufgabe_nicht_schwer, regel, regel_katalog, regel_protokoll; Funktionen karte_buchen, einheit_lesen_intern, beide Helfer, aufgabe_zaehlt, wd_regel, einst_lesen, einst_regel_geaendert) -> Abbruch "nichts geändert: fehlt: ...". Auch die Rücknahme verlangt karte_buchen und einheit_lesen_intern (ohne md5). Alle Vergleiche mit `is distinct from` / `is not distinct from`; kein `<>` mehr in den Dateien. Die Probe meldet nie "nicht vollständig": Lücke in der Wirkungsprobe (kein Testkind, keine passende Aufgabe, NULL-Ergebnis) = Abbruch.

## Ablauf
Wert 0 und Text alt: Regel 0 -> 1 (Auslöser: Revision +1, Protokollzeile), danach nur die Felder `heutiger_wert` (0 -> 1) und `begruendung` der einen Katalogzeile. Selbstprüfung: Revision +1, Protokoll +1 (alt 0, neu 1), Katalog-Zeilenzahl unverändert, md5 über alle anderen Katalogzeilen (inkl. Revision) und alle anderen Regeln unverändert, neue Zeilen-md5, wd_regel = 1, einst_lesen() zeigt Wert und Text, Wirkung gegen die Schutzregel. Wert 1 und Text neu: "schon eingeschaltet, nichts geändert". Alles andere: Abbruch. Keine starren Gesamtzählungen des Katalogs.
Probe: gleiche Datei mit v_probe := true; zusätzlich Wirkungsprobe mit Testkind (Schalter 0/1, schwer_zaehlt, karte_buchen) in Untertransaktion; endet mit Ausnahme "... PROBELAUF bestanden – ... ALLES zurückgerollt".

## Katalogtext (nur diese eine Zeile `stufe3_nicht_schwer_an`)
- heutiger_wert 0 -> 1
- begruendung alt: "Inzwischen live mit Wert 0. Einschalten läuft über ein eigenes Paket, nicht über die Seite (laut Gegenprüfung 1403); gesperrt, kein Zurücksetzen."
- begruendung neu: "Eingeschaltet (Wert 1) über das eigene Einschalt-Paket, nicht über die Seite (laut Gegenprüfung 1403); gesperrt, kein Zurücksetzen über die Seite. Zurück auf 0 nur über das eigene Rücknahme-Paket."
- unverändert (bleiben richtig): titel, erklaerung ("An: ... Aus: wie bisher."), wirkung_hinweis, anmerkung (Standard 0), risiko_grund.
Die Textkorrektur ändert die Revision nicht (nur der Auslöser auf schule.regel erhöht sie, einmal je Schalterwechsel).

## Reihenfolge
1. Probe `..._einschalten_v2_probe.sql` (muss "PROBELAUF bestanden" melden). 2. `..._einschalten_v2.sql`. 3. Zweitlauf optional (meldet "schon eingeschaltet, nichts geändert"). Rücknahme: `..._zuruecksetzen_v2_probe.sql`, dann `..._zuruecksetzen_v2.sql`. Bestehendes schwer_ok bleibt in beiden Richtungen unberührt.
Wird vorher ein weiteres Paket eingespielt, das karte_buchen oder einheit_lesen_intern ändert, bricht das Einschalten ab (gewollt); dann Bindung neu rechnen.

## Nicht getestet
Echte Datenbank (nur gelesen, nichts eingespielt); Probe/Einschalten gegen die echten 380 Zeilen und echten Daten (Test: Nachbau mit Testliste von 4 Aufgaben, Datei mit "4" statt "380"); Verhalten unter parallelem Betrieb (lock_timeout 3 s); App-Seite; einheit_lesen_intern im Nachbau mit Stummeln für Hilfsfunktionen (nur der Text ist echt).
