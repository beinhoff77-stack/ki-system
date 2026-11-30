# Welle 3 (Klasse 5): groessen.einheiten – Themenbericht

Stand 01.12.2026. Nichts ist eingespielt. 20 Aufgaben `VT1A-161` bis `VT1A-180` in `groessen.einheiten.json` (Quelltext `th_groessen_einheiten.py`). Lehrplan `M5 4`.

## Warum dieses Thema

Die Route Klasse 5 (`inhalte/mathe-profi/lehrplan-kinder/route.md`, Kind 1) nennt nach a1 `gleichungen.einfach` die Flüge d1 `daten.darstellen`, g1 `groessen.einheiten`, ge3 `geometrie.winkel` und r1 `messen.flaechen`. `daten.darstellen` und `geometrie.winkel` stehen schon in der Auswahl (`vtest-1/auswahl.json`, Runde 3, Ordner `vtest-3`). Die nächsten zwei Themen ohne Verstehens-Aufgaben sind darum **groessen.einheiten** und **messen.flaechen**.

## Auswahl der Lernziele

8 Pflicht-Lernziele, keine Vertiefung: ⌈8/2⌉ = 4. Gewählt: **laenge, zeit, kommaschreibweise, massstab**, Muster `RVRVVRVR`.

| Lernziel | gewählt | Begründung |
|---|---|---|
| schaetzen | nein | Bezugsgrößen; das Prüfen von Einheiten steckt in den Fehlbildern der anderen. |
| laenge | ja | In die kleinere Einheit mal, zwei Stufen, Einheitentafel mit 0. |
| masse | nein | Umrechnungszahl 1 000 wird in kommaschreibweise (kg/g) geprüft. |
| zeit | ja | 60 statt 100, volle Stunde, über Mitternacht. |
| kommaschreibweise | ja | Stellen nach der Umrechnungszahl, 3,5 m gegen 3,05 m. |
| rechnen | nein | „dieselbe Einheit“ steckt in laenge-Test und massstab-Test. |
| massstab | ja | Malnehmen statt teilen, rückwärts zum Maßstab, Vergrößerung 3 : 1. |
| verstehen | nein | Plausibilität; ohne Kartenbild schwer ohne neue Wörter. |

## Wortlisten (Vorgabe 1)

| Lernziel | neu in der Etappe | aus früheren Etappen | Erklärung in der Aufgabe (Regel 1) |
|---|---|---|---|
| laenge | umrechnen, dm, Einheitentafel, „in die kleinere mal, in die größere teilen“, 1 m = 100 cm, 1 km = 1 000 m | Bezugsgröße, Einheit | keine nötig; mm kommt nicht vor (steht nur im Merke) |
| zeit | Zeitspanne, volle Stunde, h, min, s, 1 h = 60 min, 1 min = 60 s | + Masse, Umrechnungszahl, kg, g | keine nötig („Nachtzug“, „Eieruhr“ Alltag) |
| kommaschreibweise | Kommaschreibweise; bei m/cm zwei, bei kg/g drei Stellen; €/ct | alle oben | keine nötig |
| massstab | Maßstab, 1 : 25 000, Wirklichkeit = Kartenlänge · n, 10 : 1 vergrößert | + dieselbe Einheit | keine nötig (176: „1 : □“ mit Kästchen) |

Regel-Kennungen nur aus dem Einheitenkatalog (`rr.stellenwert`, `id.verhaeltnisse.groesse`):
- laenge, zeit, massstab: `id.verhaeltnisse.groesse`. Die Lernkarte massstab nennt `rr.verhaeltnis` (nicht im Katalog der Einheit) und unter „weitere“ `id.verhaeltnisse.groesse`.
- kommaschreibweise: `rr.stellenwert`. Die Lernkarte nennt keine Regel.

## Tabelle je Aufgabe (Vorgabe 19)

| Kennung | Lernziel | Rolle | Schema | 1–17 | Blindlösung | offene Zweifel |
|---|---|---|---|---|---|---|
| VT1A-161 | laenge | Test (St. 3) | nein | ok | bestanden | – |
| VT1A-162 | laenge | Korrektur (St. 2) | nein | ok | bestanden | – |
| VT1A-163 | laenge | Korrektur (St. 2) | nein | 4: Einheitentafel steht in der Erklärung (laenge); die Tafel ist in Worten beschrieben | bestanden | Fehlbild 4 060 setzt eine Spalte mm voraus, die die Karte nicht hat; es bleibt ein möglicher Fehler beim Anhängen von Nullen. |
| VT1A-164 | laenge | Sicherung (St. 2) | ja | 17: die eine Schema-Aufgabe | bestanden | – |
| VT1A-165 | laenge | Sicherung (St. 3) | nein | ok | bestanden | – |
| VT1A-166 | zeit | Test (St. 3) | nein | 6: Nachtzug über Mitternacht ist vorstellbar | bestanden | – |
| VT1A-167 | zeit | Korrektur (St. 2) | nein | ok | bestanden | – |
| VT1A-168 | zeit | Korrektur (St. 2) | nein | ok | bestanden, danach geändert: angebahnt: „Tipp: Rechne erst die 2 Stunden zurück, dann die 40 Minuten über die volle Stunde.“ | – |
| VT1A-169 | zeit | Sicherung (St. 2) | ja | 17: die eine Schema-Aufgabe | bestanden | – |
| VT1A-170 | zeit | Sicherung (St. 3) | nein | ok | bestanden | – |
| VT1A-171 | kommaschreibweise | Test (St. 3) | nein | ok | bestanden, danach geändert: 3,080 kg statt 3,08 kg (drei Stellen sichtbar, ohne die Regel zu nennen); Fehlbild 992 ersetzt durch 200 (Zehntel gelesen) | – |
| VT1A-172 | kommaschreibweise | Korrektur (St. 2) | nein | ok | bestanden | – |
| VT1A-173 | kommaschreibweise | Korrektur (St. 2) | ja | 17: die eine Schema-Aufgabe | bestanden | – |
| VT1A-174 | kommaschreibweise | Sicherung (St. 2) | nein | ok | bestanden | – |
| VT1A-175 | kommaschreibweise | Sicherung (St. 3) | nein | ok | geändert nach Urteil 1284, Blindlösung ausstehend: Frage auf „Kilogramm genau bis auf das Gramm“ und „Meter genau bis auf den Zentimeter“ bezogen (Urteil 1284) | – |
| VT1A-176 | massstab | Test (St. 3) | nein | ok | bestanden | Zwei Umrechnungsstufen (km → m → cm) und Rückwärtsrechnen; anspruchsvoll, aber nur Wissen der Karte. |
| VT1A-177 | massstab | Korrektur (St. 2) | nein | ok | bestanden | – |
| VT1A-178 | massstab | Korrektur (St. 2) | nein | ok | bestanden | Antwort 5 klein; der Prüfpunkt ist die Richtung (teilen bei Vergrößerung). |
| VT1A-179 | massstab | Sicherung (St. 2) | ja | 17: die eine Schema-Aufgabe | bestanden | – |
| VT1A-180 | massstab | Sicherung (St. 3) | nein | ok | geändert nach Urteil 1284, Blindlösung ausstehend: als eine Zahl gefragt: Wievielmal so lang ist der Weg auf A wie auf B? (5); keine Optionen mit richtigem Teilurteil mehr (Urteil 1284) | – |

## Blindlösung

Durchgeführt vom Auftraggeber (aus den JSON erzeugte Blind-Dateien). Alle Antworten stimmen mit dem Soll überein, keine Aufgabe ist als zu schwer gemeldet. Geändert nach der Blindlösung: siehe Spalte „Blindlösung“.

Prüfung von Passung und Transfer (Bitte des Auftraggebers):

- VT1A-168: Korrektur: rückwärts über die volle Stunde war nicht angebahnt; ein Tipp nennt jetzt die Reihenfolge.
- VT1A-176: Test: Maßstab rückwärts aus Wirklichkeit und Karte; nur „Wirklichkeit = Kartenlänge · n“ und Umrechnen nötig, bleibt.
- VT1A-180: Sicherung: Vergleich zweier Maßstäbe; ein Satz bahnt an, was 1 cm auf jeder Karte draußen bedeutet.

## Prüfläufe

- `bauen.py`: OK (175 Aufgaben).
- `gegenrechnung.py`: 175 neu gerechnet, 0 Abweichungen.
- `pruefen-aufgabentexte.py vtest-1a`: 0 auffällig.
- `vtest_pruefen --runde 1a` (ohne Hilfsdatei; die Einträge stehen in `vtest-1/auswahl.json`): keine Fehler.
- Welle 1, Welle 2 und `gleichungen.einfach` sind byte-gleich.
