# Welle 3 (Klasse 5): messen.flaechen – Themenbericht

Stand 01.12.2026. Nichts ist eingespielt. 20 Aufgaben `VT1A-181` bis `VT1A-200` in `messen.flaechen.json` (Quelltext `th_messen_flaechen.py`). Lehrplan `M5 4`. Warum dieses Thema: siehe `bericht-welle3-groessen.einheiten.md` (Route Klasse 5: g1, dann r1 nach den schon vergebenen d1 und ge3).

## Auswahl der Lernziele

7 Pflicht-Lernziele, keine Vertiefung: ⌈7/2⌉ = 4. Gewählt: **einheitsquadrate, einheiten, zerlegen, verstehen**, Muster `VRVRVRV`.

| Lernziel | gewählt | Begründung |
|---|---|---|
| einheitsquadrate | ja | Reihen mal Quadrate pro Reihe; rückwärts; zwei verschiedene Rechtecke gleich groß. |
| rechteck | nein | Formel A = a · b; ihr Verstehen steckt in einheitsquadrate und verstehen. |
| einheiten | ja | Umrechnungszahl 100 statt 10, Auslegen als Begründung. |
| kommaschreibweise | nein | Zwei Stellen je Einheit; dieselbe Idee prüft groessen.einheiten/kommaschreibweise. |
| zerlegen | ja | Zerlegen und Ergänzen, rückwärts; beide Wege ergeben dasselbe. |
| sachaufgaben | nein | Rand oder Fläche wird in verstehen (VT1A-198) geprüft. |
| verstehen | ja | Gleicher Umfang ist nicht gleiche Fläche; Verdoppeln vervierfacht; größte Fläche bei festem Umfang. |

## Wortlisten (Vorgabe 1)

| Lernziel | neu in der Etappe | aus früheren Etappen | Erklärung in der Aufgabe (Regel 1) |
|---|---|---|---|
| einheitsquadrate | Flächeninhalt, Einheitsquadrat, cm², „Reihen mal Quadrate pro Reihe“ | – | keine nötig |
| einheiten | Flächeneinheit, dm², Umrechnungszahl 100, km², ha, a, m² | + A = a · b, m², Umfang u | keine nötig |
| zerlegen | zerlegen, ergänzen, „8 m × 6 m“ | + Kommaschreibweise | keine nötig |
| verstehen | Gegenbeispiel (Karte), „gleicher Umfang heißt nicht gleiche Fläche“ | + ringsherum, Rand oder Fläche | keine nötig; 196 fragt die Bedingung ausgeschrieben, ohne „widerlegt“ |

Regel-Kennungen nur aus dem Einheitenkatalog (`id.flaeche_raum.auslegen`, `id.flaeche_raum.aus_dem_rechteck`):
- einheitsquadrate und einheiten: `id.flaeche_raum.auslegen`. Die Lernkarte einheiten nennt `id.verhaeltnisse.groesse`, das im Katalog nicht bei dieser Einheit steht; die Aufgaben begründen die 100 durch Auslegen.
- zerlegen und verstehen: `id.flaeche_raum.aus_dem_rechteck`.

## Tabelle je Aufgabe (Vorgabe 19)

| Kennung | Lernziel | Rolle | Schema | 1–17 | Blindlösung | offene Zweifel |
|---|---|---|---|---|---|---|
| VT1A-181 | einheitsquadrate | Test (St. 3) | nein | ok; erste Fassung (Fliesen 2 cm) zu nah am Bestand, ersetzt | bestanden | – |
| VT1A-182 | einheitsquadrate | Korrektur (St. 2) | nein | ok | bestanden | – |
| VT1A-183 | einheitsquadrate | Korrektur (St. 2) | nein | ok | bestanden | – |
| VT1A-184 | einheitsquadrate | Sicherung (St. 2) | ja | 17: die eine Schema-Aufgabe | bestanden | – |
| VT1A-185 | einheitsquadrate | Sicherung (St. 3) | nein | ok; die Lage der richtigen Antworten der übrigen Aufgaben bleibt gleich (platz_halten) | bestanden; nach Blindlösung 2 als Zahl-Aufgabe neu (A 9 × 2, Quadrat B 5 × 5, „Wie viele braucht B mehr?“, Antwort 7), keine Optionen mehr; Blindlösung: Blindlauf der Endfassung bestanden (30.11., Werkstatt-Nachricht 1285; Urteil 1288) | – |
| VT1A-186 | einheiten | Test (St. 3) | nein | ok | bestanden | – |
| VT1A-187 | einheiten | Korrektur (St. 2) | nein | ok | bestanden | – |
| VT1A-188 | einheiten | Korrektur (St. 2) | nein | ok; erste Fassung (1 dm, 1 cm) meldete vtest_pruefen als zu ähnlich (dieselben Zahlen) | bestanden | – |
| VT1A-189 | einheiten | Sicherung (St. 2) | ja | 17: die eine Schema-Aufgabe | bestanden, danach geändert: Satz zu ha (Hektar) und a (Ar) ergänzt (nur die Wörter, nicht die 100) | – |
| VT1A-190 | einheiten | Sicherung (St. 3) | nein | ok | bestanden | – |
| VT1A-191 | zerlegen | Test (St. 3) | nein | ok | bestanden | Blindleser ohne Befund. |
| VT1A-192 | zerlegen | Korrektur (St. 2) | nein | ok | bestanden | – |
| VT1A-193 | zerlegen | Korrektur (St. 2) | nein | 5: Lage des oberen Rechtecks in Worten („links genau auf dem unteren“) | bestanden | Blindleser ohne Befund (L-Form eindeutig). |
| VT1A-194 | zerlegen | Sicherung (St. 2) | ja | 17: die eine Schema-Aufgabe | bestanden | – |
| VT1A-195 | zerlegen | Sicherung (St. 3) | nein | ok; die Lage der richtigen Antworten der übrigen Aufgaben bleibt gleich (platz_halten) | bestanden; nach Blindlösung 2 als Zahl-Aufgabe mit Maßen neu (Garten 9 × 5 ohne Beet 4 × 2, zwei falsche Ergebnisse 29 und 45, Antwort 37), keine Optionen mehr; Blindlösung: Blindlauf der Endfassung bestanden (30.11., Werkstatt-Nachricht 1285; Urteil 1288) | – |
| VT1A-196 | verstehen | Test (St. 3) | nein | 10: Frage ausgeschrieben, reine Beispiele ohne Urteilssatz, kein „widerlegt“; zwei Ablenker vertauschen Umfang und Fläche | bestanden, danach geändert: neue Zahlen (5 × 4 und 8 × 1, Umfang 18), nicht das Kartenbeispiel | – |
| VT1A-197 | verstehen | Korrektur (St. 2) | nein | ok | bestanden | – |
| VT1A-198 | verstehen | Korrektur (St. 2) | nein | ok | bestanden | – |
| VT1A-199 | verstehen | Sicherung (St. 2) | ja | 17: die eine Schema-Aufgabe | bestanden, danach geändert: angebahnt: „Berechne zuerst den Umfang des ersten Rechtecks.“ | – |
| VT1A-200 | verstehen | Sicherung (St. 3) | nein | ok | bestanden, danach geändert: „auch ein Quadrat zählt hier als Rechteck“ ergänzt | – |

## Blindlösung

Durchgeführt vom Auftraggeber (aus den JSON erzeugte Blind-Dateien). Alle Antworten stimmen mit dem Soll überein, keine Aufgabe ist als zu schwer gemeldet. Geändert nach der Blindlösung: siehe Spalte „Blindlösung“.

Prüfung von Passung und Transfer (Bitte des Auftraggebers):

- VT1A-199: Sicherung: Breite aus gleichem Umfang; ein Satz nennt den ersten Schritt (Umfang des ersten Rechtecks).

## Prüfläufe

- `bauen.py`: OK (195 Aufgaben).
- `gegenrechnung.py`: 195 neu gerechnet, 0 Abweichungen.
- `pruefen-aufgabentexte.py vtest-1a`: 0 auffällig.
- `vtest_pruefen --auswahl auswahl-welle3/auswahl.json`: keine Fehler.
- Welle 1, Welle 2 und die übrigen Themen der Welle 3 sind byte-gleich.
