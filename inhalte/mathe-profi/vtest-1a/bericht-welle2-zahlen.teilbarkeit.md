# Welle 2, Kind 1 (Klasse 5): zahlen.teilbarkeit – Themenbericht

Stand 30.11.2026. Nichts ist eingespielt. 20 Aufgaben `VT1A-121` bis `VT1A-140` in `zahlen.teilbarkeit.json` (Quelltext `th_zahlen_teilbarkeit.py`). Lehrplan `M5 3`.

## Auswahl der Lernziele

`inhalte/themen/zahlen.teilbarkeit.json` hat 6 Pflicht-Lernziele und `neunerregel` als Vertiefung. `tools/vtest_pruefen.py` zählt aber nach `inhalte/plan/rollend-einheiten.json` („lz“): 7 Lernziele, Reihenfolge teiler, vielfache, endziffer, quersumme, neunerregel, primzahl, primfaktoren. Das ergibt ⌈7/2⌉ = 4. `bauen.py` zählt für Welle 2 jetzt genauso; bei allen anderen Einheiten sind beide Listen gleich.

Gewählt: Muster `VRVRVVR`.

| Nr. | Lernziel | gewählt | Begründung |
|---|---|---|---|
| 1 | teiler | ja | Paar-Regel, das gleiche Paar zählt einmal, rückwärts (3 Teiler → 49). |
| 2 | vielfache | nein | Siebenerreihe; die Verwechslung Teiler/Vielfache prüfen Fehlbilder in `teiler` mit. |
| 3 | endziffer | ja | Nur die letzte Ziffer; Regeln für 2 und 5 verknüpfen. |
| 4 | quersumme | nein | Die Regel für 3 wird in `neunerregel` gegen die Regel für 9 gestellt. |
| 5 | neunerregel | ja | „Durch 3“ heißt nicht „durch 9“; fehlende Ziffer rückwärts. |
| 6 | primzahl | ja | 1 ist keine Primzahl, ungerade heißt nicht prim (91), Produkt zweier Primzahlen. |
| 7 | primfaktoren | nein | Siehe unten. |

**Korrektur während der Arbeit:** Zuerst hatte ich `teiler, endziffer, primzahl, primfaktoren` gewählt. Dabei hatte ich die Reihenfolge der Lernziele falsch gelesen (ich hatte die Liste `tf` statt `lz` genommen). In der richtigen Reihenfolge ergibt das `VRVRRVV`, also zwei R nebeneinander: Das Werkzeug meldet einen FEHLER. Darum ist jetzt `neunerregel` statt `primfaktoren` gewählt. Die 5 schon geschriebenen Aufgaben zu `primfaktoren` liegen in `vorrat-folgerunde/welle2-teilbarkeit-primfaktoren.py`. Sie sind nicht Teil der Runde, nicht gegengerechnet und nicht blind gelöst. Anmerkung: `neunerregel` ist in der Lernkarte eine Vertiefung. Ob für eine Vertiefung ein Verstehens-Test kommen soll, entscheidet der Auftraggeber. Der Rhythmus des Werkzeugs lässt nur diese Wahl oder `vielfache, quersumme, primzahl, primfaktoren` zu.

**Nachtrag nach der Blindlösung (Bitte des Auftraggebers: neunerregel gegen primfaktoren tauschen):** Das geht nicht. In der Reihenfolge der `lz` (teiler, vielfache, endziffer, quersumme, neunerregel, primzahl, primfaktoren) ergibt teiler, endziffer, primzahl, primfaktoren das Muster `VRVRRVV`. Das sind zwei R nebeneinander (quersumme, neunerregel), `tools/vtest_pruefen.py` meldet dafür einen FEHLER. Ohne `RR` ginge primfaktoren nur mit `vielfache, quersumme, primzahl, primfaktoren` (`RVRVRVV`), und dafür müssten die 10 Aufgaben zu teiler und endziffer ersetzt werden. Darum bleibt neunerregel gewählt. Soll statt dessen das Werkzeug die Vertiefung nicht mitzählen (dann 6 Lernziele, ⌈6/2⌉ = 3), entscheidet der Auftraggeber.

## Wortlisten (Vorgabe 1)

| Lernziel | neu in der Etappe | aus früheren Etappen | Erklärung in der Aufgabe (Regel 1) |
|---|---|---|---|
| teiler | Teiler („passt ohne Rest“), Teilerpaar, 1 und die Zahl selbst sind immer Teiler, gleichmäßig verteilen | – | keine nötig („Kästchen“ für die Lücke ist Grundschulwortschatz) |
| endziffer | Endziffer, teilbar („geht ohne Rest“), gerade, Teilbarkeitsregel | + Vielfache, Siebenerreihe, Einmaleins-Reihe | keine nötig |
| neunerregel | Neunerregel; „durch 9 ⇒ durch 3“, nicht umgekehrt | + Quersumme, Regel für 3 | keine nötig |
| primzahl | Primzahl („genau zwei Teiler“), Prüfzahl, 1 ist keine Primzahl, Abbruch, wenn Prüfzahl · Prüfzahl größer ist | alle oben | keine nötig |

## Tabelle je Aufgabe (Vorgabe 19)

| Kennung | Lernziel | Rolle | Schema | 1–17 | Blindlösung | offene Zweifel |
|---|---|---|---|---|---|---|
| VT1A-121 | teiler | Test (St. 3) | nein | ok | bestanden | Anspruchsvoll: Man muss sehen, dass nur ein Paar aus gleichen Zahlen eine ungerade Anzahl gibt. |
| VT1A-122 | teiler | Korrektur (St. 2) | nein | 12: drei Fehlbilder trennen „1 und 36 vergessen“ und „6 doppelt“ | bestanden | – |
| VT1A-123 | teiler | Korrektur (St. 2) | nein | ok | bestanden | – |
| VT1A-124 | teiler | Sicherung (St. 2) | ja | 17: die eine Schema-Aufgabe; Wortlaut geändert (Bestand hatte denselben Satz mit anderen Zahlen) | bestanden, danach geändert: Frage umformuliert: „Wie viele verschiedene Mannschaftsgrößen sind möglich?“ | – |
| VT1A-125 | teiler | Sicherung (St. 3) | nein | 10: Längen und Merkmale der Optionen angeglichen (Prüfung in `bauen.py`) | bestanden | – |
| VT1A-126 | endziffer | Test (St. 3) | nein | ok | bestanden | – |
| VT1A-127 | endziffer | Korrektur (St. 2) | nein | ok | bestanden | – |
| VT1A-128 | endziffer | Korrektur (St. 2) | nein | ok | bestanden | – |
| VT1A-129 | endziffer | Sicherung (St. 2) | ja | 17: die eine Schema-Aufgabe; als Kasse mit Cent-Beträgen eingekleidet (Bestand) | bestanden | – |
| VT1A-130 | endziffer | Sicherung (St. 3) | nein | ok | bestanden | Zählen von Anordnungen (3 · 2 · 1) ist in Klasse 5 bekannt, steht aber nicht in der Karte; der Lösungsweg zählt sie einzeln. |
| VT1A-131 | neunerregel | Test (St. 3) | nein | ok | bestanden | – |
| VT1A-132 | neunerregel | Korrektur (St. 2) | nein | ok | bestanden | – |
| VT1A-133 | neunerregel | Korrektur (St. 2) | nein | Wortlaut geändert (Bestand hatte denselben Fragesatz) | bestanden | – |
| VT1A-134 | neunerregel | Sicherung (St. 2) | ja | 17: die eine Schema-Aufgabe | bestanden | – |
| VT1A-135 | neunerregel | Sicherung (St. 3) | nein | ok | bestanden | – |
| VT1A-136 | primzahl | Test (St. 3) | nein | ok | bestanden | 91 = 7 · 13 ist die Falle; die Karte zeigt die Prüfzahl 7 an der 53. |
| VT1A-137 | primzahl | Korrektur (St. 2) | nein | 9: „kleinste Primzahl“, weil 51 auch durch 17 teilbar ist | bestanden | – |
| VT1A-138 | primzahl | Korrektur (St. 2) | nein | ok | bestanden | – |
| VT1A-139 | primzahl | Sicherung (St. 2) | ja | 17: die eine Schema-Aufgabe; Bereich auf 30 erweitert (Zahlen und Ergebnis wie bei einer Bestandsaufgabe) | bestanden | – |
| VT1A-140 | primzahl | Sicherung (St. 3) | nein | ok | bestanden | – |

Regel aller Aufgaben: `id.zahlen.bausteine` (wie alle Lernkarten des Themas).

## Blindlösung (Vorgabe 20)

Durchgeführt vom Auftraggeber (zweiter Leser, nur Text, Optionen und Erklärung der Lernkarte). Alle Antworten stimmen mit dem Soll überein. Gemeldete Wörter und Lesarten habe ich nachgebessert (Spalte „Blindlösung“). Geänderte Aufgaben der ganzen Welle 2, die erneut blind gelöst werden sollen: VT1A-061, 064, 070, 079, 081, 088, 091, 092, 096, 097, 099, 100, 102, 110, 111, 124. Geprüft und unverändert gelassen: VT1A-078 und VT1A-084 (eindeutig; bei 078 legt „wie viel Geld Mia am Ende mehr hat“ die Rechnung fest, bei 084 ist der Grenzfall −6 + 6 = 0 im Text als „rechts von 0“ entschieden).

## Prüfläufe

`bauen.py` OK (140 Aufgaben, `vorrat_pruefen` 0 Meldungen, `vtest_pruefen --auswahl auswahl-welle2/auswahl.json` keine Fehler, nur die 9 Hinweise der Welle 1); `gegenrechnung.py` 140 neu gerechnet, 0 Abweichungen; `pruefen-aufgabentexte.py vtest-1a` 0 auffällig. Welle 1 und die anderen Themen der Welle 2 sind byte-gleich.
