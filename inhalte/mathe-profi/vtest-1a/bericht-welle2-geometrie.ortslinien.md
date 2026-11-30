# Welle 2, Kind 1 (Klasse 5): geometrie.ortslinien – Themenbericht

Stand 30.11.2026. Nichts ist eingespielt. 15 Aufgaben `VT1A-106` bis `VT1A-120` in `geometrie.ortslinien.json` (Quelltext `th_geometrie_ortslinien.py`). Lehrplan `M5 2` (Gymnasium: Lernbereich 2; `themenliste.json` nennt für die Realschule M7 5).

## Auswahl der Lernziele

6 Pflicht-Lernziele, also ⌈6/2⌉ = 3. Das Thema steht nicht in `vtest-1/auswahl.json`. Gewählt: Muster `RVRVRV`.

| Nr. | Lernziel | gewählt | Begründung |
|---|---|---|---|
| 1 | kreislinie | nein | innerhalb/auf/außerhalb; der Vergleich Abstand–Radius steckt in allen drei gewählten Lernzielen. |
| 2 | parallelen | ja | Zwei Seiten, rückwärts über g, Streifen mit Rand, Parallelen zu beiden Achsen. |
| 3 | zwei_kreise | nein | Zwei Kreise kommen in `verstehen` vor (Gegenbeispiel „Kreis im Kreis“). |
| 4 | verknuepfen | ja | Beide Parallelen prüfen, Höchstzahl bei freiem Abstand, alle möglichen Anzahlen. |
| 5 | sachsituationen | nein | „Höchstens“ als Kreisfläche wird in `verstehen` geprüft. |
| 6 | verstehen | ja | Gegenbeispiel muss die Bedingung erfüllen; genau/höchstens/mindestens; unendlich viele. |

Lieber hätte ich `zwei_kreise` und `verknuepfen` zusammen genommen; das ergäbe aber zwei R am Anfang (`RRVVRV`). Die Inhalte von `zwei_kreise` stehen deshalb in `verstehen` (VT1A-116).

## Darstellung der Figuren

Keine Grafik. Lagen stehen in Worten („M ist 5 cm von g entfernt“) oder mit Koordinaten wie in der Erklärung („g ist die waagrechte Gerade durch (0 | −1)“).

## Wortlisten (Vorgabe 1)

| Lernziel | neu in der Etappe | aus früheren Etappen | Erklärung in der Aufgabe (Regel 1) |
|---|---|---|---|
| parallelen | Parallele, „waagrecht durch (0 \| 1)“, y-Koordinate, zwei Parallelen, Streifen („höchstens d Abstand“) | Kreislinie, Radius r, Mittelpunkt M, innerhalb/auf/außerhalb, Abstand zu M | 109: Was zum Streifen gehört, steht im Text („alle Punkte, die höchstens 3 von g entfernt sind“); keine Regel |
| verknuepfen | verknüpft („mit und verbunden“), Tangente, eine Parallele trifft den Kreis in 2, 1 oder 0 Punkten, beide Parallelen prüfen | + zwei_kreise: Schnittpunkt, überlappen, Kreis im Kreis | 111 und 113: Die Variable d wird eingeführt, bevor sie benutzt wird („Alle Punkte mit dem Abstand d von g …“, Vorgabe 3) |
| verstehen | Skizze, unendlich viele, genau/höchstens/mindestens | + sachsituationen: Kreisfläche (Innere samt Rand), ≤, Abstandsbedingung | 119: „Der Rand gehört zur Kreisfläche.“ (aus der Karte; klärt den Grenzfall, verrät nicht die Zahl) |

„Mittelparallele“ (Bestand rollend-4) kommt nur im Lösungsweg vor, nicht im Aufgabentext.

## Tabelle je Aufgabe (Vorgabe 19)

| Kennung | Lernziel | Rolle | Schema | 1–17 | Blindlösung | offene Zweifel |
|---|---|---|---|---|---|---|
| VT1A-106 | parallelen | Test (St. 3) | nein | ok | bestanden | Das Fehlbild −1 („von der x-Achse aus“) ist schwach; die beiden anderen tragen. |
| VT1A-107 | parallelen | Korrektur (St. 2) | nein | ok | bestanden | Nah an rollend-1 (gleiche Bauart, Vorgabe 15 erlaubt das); hier mit dem Fehler „nur eine Parallele“. |
| VT1A-108 | parallelen | Korrektur (St. 2) | nein | 10: Option (3 \ | 4) in (2 \ | 4) geändert (Zwillings-Paar mit der richtigen Option, `bauen.py`) |
| VT1A-109 | parallelen | Sicherung (St. 2) | ja | 17: die eine Schema-Aufgabe | bestanden | – |
| VT1A-110 | parallelen | Sicherung (St. 3) | nein | 1: „Abstand von der y-Achse“ ist eine senkrechte Gerade; die Etappe zeigt nur waagrechte. Das Lot kennt das Kind aus grundbegriffe. | bestanden, danach geändert: Satz zur x- und y-Achse ergänzt (ohne „Koordinatensystem“, R2) | Ob „Parallele zur y-Achse“ ohne Bild vorstellbar ist, sollte der Blindleser zeigen. |
| VT1A-111 | verknuepfen | Test (St. 3) | nein | 3: d eingeführt; Zahlen zweimal geändert (Bestand hatte gleiche Zahlen mit gleichem Ergebnis) | bestanden, danach geändert: entschärft: festes d = 6 cm mit falscher Begründung eines Kindes statt frei wählbarem d | Anspruchsvoll für Klasse 5: Man muss einsehen, dass die ferne Parallele nie trifft. Das ist gewollt. |
| VT1A-112 | verknuepfen | Korrektur (St. 2) | nein | 6: Baum, Zaun, Schatz wie in der Erklärung | bestanden | – |
| VT1A-113 | verknuepfen | Korrektur (St. 2) | nein | 9: „kleinstes d“, weil auch d = 9 eine Tangente gibt; Zahlen geändert (Bestand) | bestanden | – |
| VT1A-114 | verknuepfen | Sicherung (St. 2) | ja | 17: die eine Schema-Aufgabe; Antwort 0 | bestanden | – |
| VT1A-115 | verknuepfen | Sicherung (St. 3) | nein | ok | bestanden | – |
| VT1A-116 | verstehen | Test (St. 3) | nein | 10: vorher begann ein falscher Ablenker mit dem richtigen Urteil „Sie ist falsch“; jetzt keine Urteilssätze mehr | geändert nach Urteil 1275, Blindlösung der Endfassung bestanden (30.11., Werkstatt-Nachrichten 1276/1278): vier reine Zahlenbeispiele (Radien, Abstand) ohne Urteilssatz; nach Blindlesung nur die Frage geändert: „Bei welchem Beispiel sind die Radien zusammen größer als der Abstand der Mittelpunkte, und trotzdem gibt es keine zwei Schnittpunkte?“ („widerlegt“ führt die Karte nicht) | „Kreis im Kreis“ steht in der Etappe zwei_kreise, nicht in verstehen; das Kind kennt es aus der Karte. |
| VT1A-117 | verstehen | Korrektur (St. 2) | nein | ok | bestanden (nach Änderung: Optionen neu: Kreislinie, Kreisfläche mit Rand, Kreisfläche ohne Rand, außerhalb; Aussage des Kindes aus dem Text genommen) | – |
| VT1A-118 | verstehen | Korrektur (St. 2) | nein | ok | bestanden | – |
| VT1A-119 | verstehen | Sicherung (St. 2) | ja | 17: die eine Schema-Aufgabe | bestanden | – |
| VT1A-120 | verstehen | Sicherung (St. 3) | nein | 5: drei Angaben | bestanden | – |

Regel aller Aufgaben: `id.geometrie.abstand` (wie alle Lernkarten des Themas).

## Blindlösung (Vorgabe 20)

Durchgeführt vom Auftraggeber (zweiter Leser, nur Text, Optionen und Erklärung der Lernkarte). Alle Antworten stimmen mit dem Soll überein. Gemeldete Wörter und Lesarten habe ich nachgebessert (Spalte „Blindlösung“). Geänderte Aufgaben der ganzen Welle 2, die erneut blind gelöst werden sollen: VT1A-061, 064, 070, 079, 081, 088, 091, 092, 096, 097, 099, 100, 102, 110, 111, 124. Geprüft und unverändert gelassen: VT1A-078 und VT1A-084 (eindeutig; bei 078 legt „wie viel Geld Mia am Ende mehr hat“ die Rechnung fest, bei 084 ist der Grenzfall −6 + 6 = 0 im Text als „rechts von 0“ entschieden).

## Prüfläufe

`bauen.py` OK (120 Aufgaben, `vorrat_pruefen` 0 Meldungen, `vtest_pruefen --auswahl auswahl-welle2/auswahl.json` keine Fehler); `gegenrechnung.py` 120 neu gerechnet, 0 Abweichungen; `pruefen-aufgabentexte.py vtest-1a` 0 auffällig. Welle 1, `zahlen.ganz.json`, `geometrie.grundbegriffe.json` byte-gleich.
