# EINST-ERLASS und EINST-WDH2 – Belege und Textvorschläge (9.12.2026)

Stand: Pakete gebaut und im Nachbau getestet, **nicht eingespielt**. Belege am 9.12.2026 live per SELECT (schule-Funktionen in pg_proc).

## Erlass (wdh_erlass_direkt 0..2, wdh_erlass_sauber 0..2) – reine Katalog-Änderung
- Gelesen wird der Wert nur in `schule.karte_wdh_ereignis()` (Trigger auf karte_stand) und in der Vorschau `schule.ueb_s1_wdh_tage()` (beide über `schule.wd_regel`).
- Zeitpunkt: bei der **ersten fälligen Wiederholung** der Etappe (Vermerk `wdh_erlass` noch leer), nicht bei der Landung. Eine Änderung gilt daher auch für schon gelandete Etappen, deren erste
  Wiederholung noch aussteht. Ist diese erste Antwort falsch, mit Tipp oder im zweiten Versuch, wird der Vermerk „nicht bestanden“ gesetzt und es gibt nie einen Erlass.
- Nur bei eigener Landung (nicht gesetzt, nicht „wieder gelandet“, Landungsart direkt bzw. sauber; Sturm nie).
- Rechnung: `erlassen = least(greatest(Wert,0), greatest(wdh_spruenge_max − wdh_sprung, 0), 4 − Stufe nach der bestandenen Wiederholung)`. Wert 0 → nichts, kein Fehler, keine Division, kein
  negativer Wert; Wert über der Obergrenze (2) oder über „4 − Stufe“ wird gekappt. Sterne: `sterne_wdh_richtig × erlassen`, solange `wdh_erlass_sterne = 1` (bleibt gesperrt).
- App und Info-Seite nennen **keine festen Erlass-Zahlen** (nur die Anzeige „erlassen“ im Überblick, Stand aus dem Server) – keine Änderung nötig.

## Schwelle „Fehler in Folge bis wieder offen“ (wdh_fehler_bis_offen 2..4) – Funktionsänderung
- Die Schwelle stand **fest** in `schule.karte_buchen` (`if k.wdh_fehler >= 1 then` → wieder offen; sonst `k.wdh_fehler := 1`). `karte_stand.wdh_fehler` ist ein Zähler (smallint), jede richtige
  Antwort (auch mit Tipp) und jede Neusetzung setzt ihn auf 0; alle anderen Leser prüfen nur `= 0` oder `> 0` (wdh_fehler(), wdh_gesetzt_erst, wdh_staffel_*) – Werte über 1 sind unkritisch.
- Gezählt werden falsche Antworten aus Üben/Check-in auf eine gelandete Etappe (fällig oder nicht); Mischkarten-Fehler machen nur fällig (misch_buchen), Flugtest-Fehler zählen hier nicht.
- Nicht angeboten: **1** (jeder erste Fehler öffnet, `wdh_rueckfall` wäre wirkungslos) und **„nie“** (Sonderfall im Code, Zähler wüchse ohne Grenze).

## Reihenfolge und bekannte Grenze (EINST-ERLASS und EINST-WDH2)
- EINST-ERLASS zuerst einspielen (Dateien freigegeben, unverändert). EINST-WDH2 erkennt beide Zustände der Erlass-Zeilen (nicht eingespielt / eingespielt; Fingerabdruck) und lehnt alles andere ab.
- Bekannte Grenze: Die freigegebenen ERLASS-Dateien zählen starr (Katalog 66, schreibbar 17 bzw. 19). Bei eingespieltem WDH2 (67 Zeilen) lehnen sie Einspielen und Rücknahme ab (nichts geändert).
  Rücknahme-Reihenfolge deshalb: erst WDH2 zurück, dann ERLASS zurück. Die WDH2-Rücknahme LÖSCHT ihre Katalogzeile (und die Regelzeile, wenn der Wert 2 ist; sonst bleibt der Wert stehen und gilt
  beim erneuten Einspielen wieder), damit die ERLASS-Rücknahme danach möglich ist. Folge: Die Revision der Zeile beginnt beim Neueinspielen wieder bei 0.
- Rücknahme WDH2: schon vorhandene Fehlerzähler 2 oder 3 bleiben stehen; nach der Rücknahme öffnet der nächste Fehler solche Etappen nach der alten Regel.
- Nicht in WDH2 aufgenommen (Nacharbeit): Zusatz im Hinweistext der zwei Erlass-Zeilen („ist die erste fällige Antwort falsch oder mit Hilfe, ist der Erlass verbraucht“) – würde den Fingerabdruck der
  freigegebenen ERLASS-Zeilen ändern und deren Rücknahme blockieren; besser als eigenes kleines Paket nach ERLASS.

## Textvorschläge (App-Dateien werden NICHT geändert; erst wenn die Schwelle live änderbar ist)
- `lernen.js` ~6958 und `inhalte/pruefung/eltern/info-seite.md` Z. 173: „Ein Fehler: Die Etappe kommt am nächsten Lerntag wieder. Zwei Fehler hintereinander: Die Etappe ist wieder offen.“ →
  „Ein Fehler: Die Etappe kommt am nächsten Lerntag wieder. Hintereinander so viele Fehler, wie in den Einstellungen unter „Fehler in Folge, bis eine Etappe wieder offen wird“ steht (heute
  zwei): Die Etappe ist wieder offen.“
- `lernen.js` ~6969 und info-seite.md Z. 194: „Zwei Fehler hintereinander machen die Etappe wieder offen.“ → „Mehrere Fehler hintereinander (Zahl in den Einstellungen, heute zwei) machen die Etappe wieder offen.“
- `lernen.js` ~2777 (Kind-Text): „Erst beim zweiten Fehler übst du sie noch einmal von vorn.“ → „Erst wenn es mehrmals hintereinander nicht stimmt, übst du sie noch einmal von vorn.“
- `lernen.js` ~8971: „in der Wiederholung zweimal falsch“ → „in der Wiederholung mehrmals hintereinander falsch“ (Kommentar Z. 8961 entsprechend).

## EINST-WDH2 Fassung 3 (relative Zählung)
- Die Katalogzählung ist relativ: vorher n/m, nachher n+1/m+1 (Rücknahme n−1/m−1). So bricht WDH2 nicht ab, wenn EINST-NP (oder ein anderes Katalog-Paket) schon eingespielt ist.
- Weiter exakt gebunden: karte_buchen (md5 alt 0c3226bf… oder neu 090da56f…), 8 weitere Funktionen, Trigger, Zeile wdh_rueckfall, „wdh_fehler_bis_offen“ nicht vorhanden, Erlass-Zeilen in einem der zwei bekannten Zustände.
- „Unbekannte Änderungen ablehnen“ bleibt erfüllt, weil das Paket nur seine eigene Zeile (und den einen Satz bei wdh_rueckfall) anfasst und per Rest-md5 beweist, dass alle anderen Katalogzeilen (samt Revision), schule.regel und alle anderen Funktionen vorher = nachher sind; sonst Abbruch ohne Änderung.
- Nicht mehr erkannt: fremde zusätzliche Katalogzeilen, die schon VOR dem Einspielen da waren (sie werden nicht angefasst).
- karte_buchen-Text unverändert: md5 090da56fe3d62ca19dfee8716dd552ef (NP-RUNDE bindet daran).
