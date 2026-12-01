# BBT1 – Testaufgaben (Stufe 2: Pakete gebaut und am Nachbau getestet; NICHTS eingespielt)

Stand 01.12.2026. Anlass: Gegenprüfung 1307 – die Test-Aufgaben von BB4-03, BB5-06, -17, -24 gehören nicht zu den anspruchsvollsten ihrer Etappe (BB4 fünfte
und BB5 vierte Fassung haben sie ausgesetzt). Hier je Etappe eine neue Test-Aufgabe; Stufe 2 ersetzt 1:1 (neue im Vorrat test einfügen, alte sperren).

**Maßstab:** schwer innerhalb dessen, was die Etappe und die früheren Etappen des Themas lehren (keine Technik einer späteren Etappe; Lehre aus dem
Welle-1-Blindlauf), Antwort als Zahl mit eigenem Ansatz (nicht aus Optionen ratbar), Stufe 3. Kreis: π-Regel wie BB5/BB6.

| Neu | Etappe (Einheit) | alt (live) | Aufgabe | Soll | Fehlbilder |
|---|---|---|---|---|---|
| BBT1-01 | gleichungen.ungleichungen / umdrehen (27) | 16393 (auswahl, s2) | Für wie viele ganze Zahlen x gilt zugleich −2x + 7 > 1 und 5 − 4x < 21? | 6 | 7 (eine Grenze mitgezählt bzw. Differenz der Grenzen), 8 (beide mitgezählt), 0 (nicht umgedreht) |
| BBT1-02 | messen.koerper_darstellung / netz (28) | 16541 (auswahl, s2) | Streifen 9/12/15 cm, Höhe gesucht; drei Dreiecke mit je zwei Seiten und Umfang (A 9/12, U 30; B 6/15, U 36; C 9/15, U 36; Flächen angegeben); Netzfläche 468 cm² | 10 cm | 10,77 (A), 10,55 (B), 11,5 (ein Dreieck), 13 (keins), 8,7 (wie Volumen) |
| BBT1-03 | messen.kreisberechnung / umfang (29) | 16680 (zahl, s2) | Fahrrad 70 cm, 500 Umdrehungen; Anhängerrad 700 Umdrehungen auf derselben Strecke: Durchmesser (ganze cm), ohne π-Satz (π kürzt sich) | 50 cm (Toleranz 0) | 98 (Verhältnis falsch herum), 157 (Umfang), 25 (Radius), 219,9 (nur Fahrradumfang) |
| BBT1-04 | messen.kreisberechnung / flaeche (29) | 16736 (zahl, s2) | Kreis mit Umfang 31,4 cm; Quadrat mit derselben Fläche: Seitenlänge (eine Nachkommastelle) + π-Satz | 8,9 cm (ohne Toleranz – π-Taste 8,858 und 3,14 8,860 runden beide auf 8,9; Gegenprüfung 1313) | 7,9 (gleicher Umfang), 19,6 (Fläche : 4), 17,7 (d als r), 78,5 (Wurzel vergessen), 8,8 (abgeschnitten), 9,0 (auf ganze cm) |

**Vergleich mit den härtesten Übungen der Etappe** (Repo; die live-ids nennt die Gegenprüfung):
- **umdrehen:** #84 (live 33794: Parameter a aus der Lösungsmenge, ein Umdrehen) und #60 (live 33809: x auf beiden Seiten lösen und vier Werte prüfen,
  ein Umdrehen); Schwester #86 (ein Term, zwei strikte Grenzen). BBT1-01 verlangt zwei Umformungen mit Umdrehen, das Schneiden der Lösungsmengen und das
  Zählen mit einer eingeschlossenen und einer ausgeschlossenen Grenze – mindestens so schwer, nichts außerhalb der Etappe („zugleich“ und Zählen wie #86).
- **netz:** #50 (live 16574: Höhe rückwärts aus der Netzfläche) und #80 (Karton für 30 Würfel mit 10 % Zuschlag). BBT1-02 verlangt eine eigene
  Netzentscheidung, bei der der Umfangsvergleich allein nicht genügt (alle drei Dreiecke haben den Umfang des Streifens), und danach die Netzfläche nach der
  Regel der Karte. Grenzfall zum Prüfen (Blindlösung): Die Karte sagt „Streifen so lang wie der Umfang“; dass die Rechtecke einzeln zu den Seiten passen
  müssen, folgt aus dem Falten, steht aber nicht wörtlich auf der Karte.
- **umfang:** #13 (Riesenrad rückwärts) und #30 (Seil um den Ball). BBT1-03: zwei Räder, dieselbe Strecke, rückwärts zum Durchmesser – oder über u ~ d
  (R:K9B-V068 in der Etappe).
- **flaeche:** #58 (Radius aus Quadratfläche, Wurzel durch Probieren) und #40 (Zaun: Quadrat oder Kreis). BBT1-04 verbindet beide Richtungen
  (Umfang → r → A → Quadratseite durch Probieren).

**Stufe 2 (nach den Lese-Abfragen):** Paket wie BB4–BB6 mit zwei Besonderheiten: (1) Stufe, Typ und bei BBT1-01/-02 der Antworttyp ändern sich – die alte
Aufgabe wird mit IHREM Antworttyp erkannt; (2) BBT1-01: VT1B-170 (aufgabe_id 52098, ersetzt_test = 16393) wird auf die neue Aufgabe umgehängt (Block aus
BB4, vierte Fassung). Prüfung je Etappe: genau eine freigegebene Test-Aufgabe vorher und nachher.

**Lese-Abfragen** (`kennnummern_lesen/`, nur SELECT): 01 – die vier alten Test-Aufgaben (gefunden, freigegeben, Tipp leer, Fehlbilder, Verweise in
aufgabe_vtest, Test-Aufgaben der Etappe); 02 – alle freigegebenen Stufe-3-Übungen/-Sicherungen der vier Etappen und die ids 33794, 33809, 16574 (für den
Vergleich mit Live-Aufgaben, die nicht im Repo stehen). Beide am Nachbau gelaufen.

**Blindlösung:** `bauen.py --blind /home/claude/arbeit/blind-bbt1` – Auftrag „Einordnung in die Etappe“; je Aufgabe die Übungen/Sicherungen der Etappe
(Repo) und die Karten des Themas.

Dateien: `bauen.py` (Daten, Prüfung, vorschlag.json, Lese-Abfragen, blind), `vorschlag.json`, `kennnummern_lesen/01.sql`, `02.sql`.

## Stufe 2 (nach der Blindlösung vom 01.12.)

Neu gefasst: BBT1-01 (beide Grenzen ausgeschlossen: Anzahl 6 ≠ Differenz 7; Fehlbild 0 = nicht umgedreht), BBT1-02 (Seiten des passenden Dreiecks
nicht ablesbar: zwei Seiten + Umfang, dritte berechnen; Zahlenvergleich und Umfangsvergleich führen je auf ein falsches Dreieck; danach Rückwärtsrechnung
wie #50/live 16574). BBT1-03 ohne π-Satz, Fehlbild 219,9; BBT1-04 Fehlbild 78,5. Neue Blindlösung nur 01/02: `/home/claude/arbeit/blind-bbt1-v2/`.

Paket: `tools/testaufgaben1_sql.py` (B3-Paket unter dem Namen BBT1, Platz-Regel BB6, Umhänge-Block VT1B-170 aus BB4). Kennung/Platz = die für BB4-03,
BB5-06, -17, -24 reservierten (A4-V040/27/90649, K5A-V180/28/90592, K9B-V115/29/90630, K9B-V121/29/90637). Alte Aufgabe mit eigenem Antworttyp und eigener
Stufe erkannt. Dateien in `tools/tests/aus/bbt1/` (Unterordner, damit die Platz-Suche von BB4–BB6 die reservierten Plätze nicht als belegt liest).
Test: `python3 -I tools/tests/testaufgaben1_test.py`.
