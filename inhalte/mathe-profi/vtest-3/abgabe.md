# Abgabe vtest-3 (Grundlage der Gegenprüfung)

Stand 03.12.2026 (nach Werkstatt-Urteil 1368), Zweig `schreiber-vtest-3`. Nichts eingespielt. Alle Zahlen sind aus den JSON-Dateien und den Blind-Auswertungen unter `ergaenzung/blind/` gezählt.

## 1. Umfang und Etappen

Berichtigung (Urteil 1374): Lernziel = Teilfähigkeit gilt nicht überall. Die Aufgaben-Auswahl der App läuft je Lernziel (`variante_gruppe`, siehe `ergaenzung/etappen-abgleich.md`); das Feld Teilfähigkeit `t` (`inhalte/themen/<thema>.json`) teilen sich in zahlen.ganz und zahlen.potenzen_basis mehrere Lernziele. Von den 28 Paaren (Lernziel, Teilfähigkeit) mit Aufgaben dieser Runde (18 der alten Runde, 10 der Ergänzung) sind bei fünf Paaren (ganz deuten, ordnen, sach; potenzen berechnen, vertauschen) die Teilfähigkeiten schon über ein Geschwister-Lernziel versorgt; deren 25 Aufgaben sind Vorrat. Zahlen: 61 Aufgaben Vorrat (36 alte Runde + 25 Ergänzung), 115 im Spiel = 23 Lernziele mal 5 (1 Test, 2 Korrektur, 2 Sicherung); 61 + 115 = 176.

| Thema | Aufgaben (Kennungen) | Lernziele mit Aufgaben (Etappe) | Etappen des Themas |
|---|---|---|---|
| messen.volumen | 28 (VT3-001..028) | quader, liter, rueckwaerts, verstehen | 7 |
| daten.darstellen | 21 (029..049) | relative_haeufigkeit, saeulendiagramm, irrefuehrend | 6 |
| daten.kennwerte | 14 (050..063) | mittelwert, mittel_rueckwaerts | 3 |
| funktionen.grundbegriffe | 35 (064..098) | mengen, stelle, graph_lesen, punkt_graph, sachzusammenhang | 9 |
| geometrie.winkel | 28 (099..126) | kreuzung, uhr, figuren, verstehen | 7 |
| gleichungen.formeln | 10 (127..136) | zwei_schritte, einsetzen | 5 |
| zahlen.ganz | 25 (137..161) | schriftlich_plus_minus, umkehraufgabe, deuten, ordnen, sach | siehe etappen-abgleich.md |
| zahlen.potenzen_basis | 15 (162..176) | negativ, berechnen, vertauschen | siehe etappen-abgleich.md |

Je Lernziel der Ergänzung (VT3-127..176): 1 Test (Stufe 3), 2 Korrektur, 2 Sicherung. Je Lernziel der alten Runde (VT3-001..126) liegen 1 Test, 3 Korrektur und 3 Sicherung vor; gespielt werden 1 Test, 2 Korrektur, 2 Sicherung, die übrigen 2 je Lernziel tragen `vorrat: true` (siehe Abschnitt 2 und `auswahl_alt.py`).

## 2. "Neu nötig" und "Vorrat"

- Ergänzung (VT3-127..176): 25 Aufgaben "neu nötig" (formeln zwei_schritte und einsetzen, ganz schriftlich_plus_minus und umkehraufgabe, potenzen negativ), 25 mit `vorrat: true` (ganz deuten, ordnen, sach; potenzen berechnen, vertauschen; die Etappe ist schon über ein Geschwister-Lernziel versorgt, Begründung im Feld `vorrat_grund`). Die 25 Vorrats-Aufgaben VT3-137..146 und 157..171 bleiben Vorrat. Beleg: `ergaenzung/etappen-abgleich.md`.
- Alte Runde (VT3-001..126): nicht aus dem Repo belegbar, ob die Etappe schon Verstehens-Aufgaben hat; alle 18 Lernziele gelten als "neu nötig". Wegen der Auflage 1 (1 + 2 + 2 statt 1 + 3 + 3) sind je Lernziel eine Korrektur und eine Sicherung als `vorrat: true` markiert (36 Aufgaben, Liste mit Begründung in `auswahl_alt.py`, im Feld `vorrat_grund` jeder Aufgabe): VT3-003, 006, 011, 012, 018, 021, 023, 028, 030, 034, 039, 040, 044, 048, 053, 056, 060, 063, 065, 070, 074, 077, 080, 084, 088, 091, 095, 098, 100, 104, 109, 110, 116, 117, 123, 126. Ins Einspielpaket gehören alle übrigen Aufgaben der alten Runde: je Lernziel 1 Test (die Kennung steht an erster Stelle des Lernziels), 2 Korrektur, 2 Sicherung. Ein Prüfskript zählt das: in allen 23 Lernzielen mit Spielpaket ergibt es 1 + 2 + 2.

## 3. Verlauf der Blindläufe (Antworten wie Soll / Aufgaben, "zweimal gelesen")

| Lauf | Gegenstand | Aufgaben | wie Soll | "zweimal" |
|---|---|---|---|---|
| Ergänzung 1 | formeln 10, ganz 25, potenzen 15 | 50 | 50 | 15 |
| Ergänzung 2 | überarbeitete Aufgaben | 26 | 26 | 14 |
| Ergänzung 3 | nochmals überarbeitete | 14 | 14 | 0 |
| alt 1 | darstellen 21, grundbegriffe 35, winkel 28 | 84 | 83 (VT3-073: Textmehrdeutigkeit, Soll richtig, Text geklärt) | 26 (8 / 9 / 9) |
| alt 2 | darstellen 18, grundbegriffe 22, winkel 17, kennwerte 14, volumen 28 | 99 | 99 | 1 (kennwerte VT3-056) |
| alt 3 (Antworten und Auswertung in `ergaenzung/blind/*alt3*`) | darstellen 8, grundbegriffe 15, kennwerte 7, volumen 12 | 42 | 42 | 0 |
| alt 4 (Paket liegt vor, Lauf steht aus) | siehe Abschnitt 8 | 58 | – | – |
| alt 5 (Nachbesserung nach Urteil 1374, Pakete `ergaenzung/blind/paket-alt5-*.md`, Lauf steht aus) | VT3-071, 079, 081 (funktionen.grundbegriffe), VT3-132 (gleichungen.formeln) | 4 | – | – |

Alt 3: alle 42 Antworten wie Soll, keine Aufgabe zweimal gelesen. Die zweiten Lesarten und die "unsicher"-Vermerke betreffen Lernkarten-Stoff, der gedacht und nicht abgeschrieben werden muss (Verstehens-Aufgaben). Daraus umgesetzt: unbekannte Wörter ersetzt (VT3-050 "multipliziert" durch "malgenommen", VT3-039 "Verhältnis" in Option und Fehlbild, VT3-065 "Funktionswert" durch "Ausgabe"); VT3-046 und VT3-047 (Prozentänderung nicht auf den Karten) siehe Abschnitt 8.

Einschätzung des Lesers (leicht / mittel / schwer) für alt 2: darstellen 5/10/3, grundbegriffe 15/7/0, winkel 6/9/2, kennwerte 4/8/2, volumen 11/11/6. Ob die in Urteil 1368 neu gefassten Tests (Abschnitt 8) jetzt als anspruchsvoll gelesen werden, zeigt erst der Lauf alt 4.

## 4. Als blind geprüft gelten

- Ergänzung: alle 50 sind nach Lauf 3 geprüft; nach Urteil 1368 geändert und noch nicht erneut gelesen: VT3-127, 128, 129, 132, 133, 137, 138, 142, 143, 147, 148, 149, 152, 153, 157, 158, 163, 167, 168, 172, 173.
- Alte Runde: alle Aufgaben, die weder in alt 3 gelesen noch in alt 4 geändert sind, gelten nach alt 1 / alt 2 als geprüft; die in alt 3 gelesenen (42) gelten als geprüft, soweit sie nicht in alt 4 erneut stehen.
- Neu zu lesen (Paket `ergaenzung/blind/paket-alt4-*.md`, 58 Aufgaben): daten.darstellen 5 (VT3-029, 031, 037, 039, 046), daten.kennwerte 3 (050, 052, 059), funktionen.grundbegriffe 13 (064, 065, 067, 071, 073, 078, 079, 081, 085, 087, 089, 092, 094), geometrie.winkel 8 (101, 106, 108, 111, 113, 114, 118, 125), messen.volumen 8 (001, 004, 008, 010, 015, 016, 024, 027), gleichungen.formeln 5 (127, 128, 129, 132, 133), zahlen.ganz 11 (137, 138, 142, 143, 147, 148, 149, 152, 153, 157, 158), zahlen.potenzen_basis 5 (163, 167, 168, 172, 173).

## 5. Bewusste zweite Lesarten (beabsichtigte Fehlbilder, keine Textmängel)

VT3-101 ("gegenüber" statt "neben"), 106 (Stundenzeiger bleibt stehen), 123 (180° als stumpf), 041 (nur Höhen vergleichen), 043 (Säulenhöhe ab 0), 052, 059 (Folgefehler-Zeile), 051 (nur Kinder mit Erspartem), 076 (Definitionsmenge ignorieren), 004, 009, 010 (Fehler-Detektiv-Zeilen).

## 6. Werkzeuge (grün)

`python3 -I inhalte/mathe-profi/vtest-3/bauen.py` (feste Prüfungen), `gegenrechnung.py` (126 Aufgaben, 0 Abweichungen), `ergaenzung/bauen.py` und `ergaenzung/gegenrechnung.py` (50, 0), `tools/vtest_pruefen.py --runde 3` (0 Fehler, 176 Aufgaben), `pruefen-aufgabentexte.py vtest-3` (0 auffällig). Änderungsskripte: `alt2_anwenden.py`, `alt3_anwenden.py`, `alt4_anwenden.py` (Hilfen) mit `alt4_volumen.py`, `alt4_darstellen.py`, `alt4_kennwerte.py`, `alt4_grundbegriffe.py`, `alt4_winkel.py`, `alt4_ergaenzung.py`, `alt4_leser.py`.

## 7. Offene Punkte für die Gegenprüfung

- Lehrplan-Zweifel aus der README (u. a. VT3-036, 043, 113, 118).
- Die Gliederung der Fehlerzeilen hängt nicht mehr von der App ab (Abschnitt 8, Punkt "Fehlerzeilen"); eine Änderung an `lernen.js` oder `style.css` ist nicht nötig.
- Kein Paket zum Einspielen, keine Einspielung, kein Eintrag in `WELLEN`.

## 8. Urteil 1368, Punkt für Punkt: erledigt wie

**Bestätigt (keine Arbeit):** md5, Werkzeuge grün, die 25 Vorrats-Aufgaben bleiben Vorrat. ("Lernziel gleich Teilfähigkeit" ist berichtigt: Abschnitt 1, Urteil 1374.)

**daten.kennwerte (Urteil JA):** keine inhaltliche Änderung außer den Fehlerzeilen (siehe unten), einem Wort (VT3-050) und Denkhilfen in der Lösung der Rückwärts-Korrektur-Aufgaben VT3-058, 059, 060.

**messen.volumen:**
- VT3-027: "Ein leeres quaderförmiges Becken …"; das Becken ist zu Beginn leer, damit die Wasserhöhe bei 0 beginnt.
- Tests neu gefasst, je mit zwei Gedankenschritten aus dem Stoff der Etappe: VT3-001 (Quader mit gemischten Einheiten, ein Würfel hat dasselbe Volumen, gesucht ist die Würfelkante), VT3-008 (Becken zur Hälfte gefüllt, Gläser zu 250 ml; 1 cm³ gleich 1 ml nutzen), VT3-015 (jetzt wirklich rückwärts: Wasser steht schon 3 dm hoch, 80 Liter kommen dazu, neue Höhe gesucht). VT3-022 unverändert.
- Rückwärts-Korrektur VT3-016, 017, 018: Denkhilfe und Probe im Lösungsweg.

**daten.darstellen:**
- Test relative_haeufigkeit neu (VT3-029): aus Anteil und Anzahl die Gesamtzahl erschließen, dann zwei Gruppen zusammen. VT3-032 bleibt Korrektur und ist nun nicht mehr schwerer als der Test.
- VT3-046: Zeile 1 sagt "10 Prozentpunkte", der Begriff wird im Aufgabentext erklärt; Zeile 2 ist damit klar der erste Fehler (die Lösung sagt auch, dass Zeile 1 richtig ist).
- Rechenwege: VT3-036 zweiter Weg 30 · 9 : 18, VT3-043 mit dem Mai als Bezugswert.

**funktionen.grundbegriffe:**
- VT3-064 neu: Wertemenge von x² gegeben, mögliche Stellen zählen (die Obergrenze 12 wird nicht mehr verraten).
- VT3-071 neu: Taxi, Preis gegeben, Stelle suchen, neue Strecke, neuer Preis (nicht mehr dieselbe Umkehrung wie VT3-072). Nach Urteil 1374 nochmals geändert: siehe unten.
- VT3-078: echter Graph in `f.grafik` (Koordinatensystem), Stellen am Graphen zählen. VT3-079 und VT3-081 ebenfalls mit Graph in `f.grafik` (Gerade ab x = 1; zwei Geraden), damit sie Graph-Lesen prüfen und nicht Tabellen fortsetzen.
- VT3-085 neu: Parameter aus zwei Punkten bestimmen, Werte bei x = 0 vergleichen (nicht mehr die wiederholte Punktprobe). VT3-089 neu mit mehr Übertrag: gleicher Preis zweier Tarife, gemeinsamer Punkt.
- VT3-092 neu: zwei Tarife, ab wie vielen GB der zweite billiger ist; die Menge wählt das Kind selbst.

**geometrie.winkel:**
- VT3-106 neu (Test): Drehwinkel des Stundenzeigers gegeben, Uhrzeit erschließen, Winkel zwischen den Zeigern. VT3-111 nun nur volle Stunden, ein Vergleich. VT3-113 neu (Test): drei Teile mit Unterschieden 10°, nicht mehr mit gleichen Stücken lösbar. VT3-118 beginnt mit "Was wäre, wenn alle drei Teilwinkel größer als 30° wären?".
- VT3-125 spricht von gezeichneten Schenkelstücken; die Schenkel selbst sind Strahlen.

**gleichungen.formeln:** VT3-127 neu (aus zwei Fahrten Preis je km und Grundgebühr bestimmen; kein Abrunden mehr), VT3-132 neu (Dreieck: Höhe aus der Fläche, dann doppelte Höhe einsetzen, nach Urteil 1374 weiter geändert; schwerer als 134 und 136, die als Korrektur und Sicherung bleiben). VT3-131 bleibt Sicherung.

**Nachbesserung nach Urteil 1374 (Pakete `ergaenzung/blind/paket-alt5-funktionen.grundbegriffe.md`, `paket-alt5-gleichungen.formeln.md`, noch ungelesen):**
- VT3-071 (Test stelle): war mit "Grundbetrag plus 4 mal 2" lösbar, ohne eine Stelle zu bestimmen. Jetzt zwei Felder: "Ben fährt doppelt so weit wie Anna"; gefragt sind Annas Strecke (9 km, aus 2x + 3 = 21) und Bens Preis (39 €, aus t(18)). Den Preis zu verdoppeln (42) oder die Rechnung ohne Stelle gibt falsche Werte.
- VT3-079 und VT3-081 (graph_lesen): im Text steht jetzt, dass die Gerade außerhalb des gezeichneten Stücks gleichmäßig (linear) weitergeht.
- VT3-132 (Test einsetzen): Verdoppeln genügte (2 · 24 = 48). Jetzt halb so lange Grundseite und doppelt so große Fläche, gefragt die Höhe des zweiten Dreiecks (24 cm): nach h umstellen ist nötig, mit der Grundseite 4 cm und der Fläche 48 cm².
- Änderungen in `e_grundbegriffe.py`, `ergaenzung/e_formeln.py`, Erwartungswerte in `gegenrechnung.py` und `ergaenzung/gegenrechnung.py`, Idee in `ideen.py`. Alle übrigen Themendateien unverändert (md5 wie vorher).

**zahlen.ganz:** VT3-147 neu (Test): aus der Richtung des Rundens auf eine Grenze schließen; der Überschlag wird gebraucht, Nachrechnen ist nicht der Weg. VT3-149: "?" statt "□" im Text. VT3-152 neu (Test): zwei Umkehraufgaben nacheinander. Vorrat: VT3-142 (sortieren und die mittlere Zahl bestimmen), VT3-157 (Anstieg über die Null, schwerer als 161).

**zahlen.potenzen_basis:** VT3-172 neu (Test): aus (−1)ⁿ = −1 folgt n ungerade, dann gerade/ungerade bei n + 1, n + 2, 2n. Vorrat VT3-167: "Produkt aus a Faktoren 2".

**Fehlerzeilen-Aufgaben (Blocker):** Die App zeigt keine Zeilenumbrüche. Die Zeilen stehen jetzt in einer Tabelle in `f.grafik` (`typ: "tabelle"`, `kopf: ["Zeile", "Das Kind schreibt"]`, Zeilennummer in der ersten Spalte); `lernen.js` zeichnet diese Tabelle heute für jeden Antworttyp (`lernAufgabe` ruft `lernBild`, dort `lernTafelRoll(lernTabelle(...))`). Der Fragetext besteht aus Einleitung und Frage. Betroffene Aufgaben: VT3-004, 010, 016, 024, 031, 037, 046, 052, 059, 067, 073, 087, 094, 101, 108, 114, 128, 133, 138, 143, 148, 153, 158, 163, 168, 173; VT3-129 (Rätsel A und B) und VT3-137 (zwei Regeln) stehen ebenfalls in einer Tabelle. Zeilen höchstens etwa 55 Zeichen (gekürzt: 037, 067, 073, 094, 101, 108, 114, 143, 168). Erzeugt wird die Tabelle beim Bauen aus den "Zeile n:"-Zeilen (`kern.py`, Funktion `fd_tabelle`); `tools/vtest_pruefen.py` liest die Zeilen auch aus der Tabelle (`zeilen_text`, aus dem Zweig `schreiber-vtest-4-k8` übernommen, Läufe der Runden 1a bis 4 siehe Schlussbericht). **Antwort zur Gliederungsfrage:** keine Abhängigkeit von App 0.99.5.

**Weitere Auflagen:**
1. 1 + 2 + 2 statt 1 + 3 + 3 in der alten Runde: Abschnitt 2.
2. Antworten und Auswertungen der Blindläufe alt 3 und Ergänzung stehen unter `ergaenzung/blind/` (alle committet); Befunde aus alt 3: Abschnitt 3.
3. Rückwärts-Aufgaben: Denkhilfen im Lösungsweg der Korrektur (messen.volumen 016, 017, 018; daten.kennwerte 058, 059, 060; funktionen.grundbegriffe 074; gleichungen.formeln 129).

## 9. md5 (JSON dieses Verzeichnisses)

    dbaa5d0844c46805c4a5a9343aa71f09  geometrie.winkel.json
    8df98065c5ece2cad16e09d2dbfa1d09  daten.darstellen.json
    cc08c66336be26d5bebffc49c0b62a8e  funktionen.grundbegriffe.json
    a63c7baa201fb88127ce5c53874c3e0b  daten.kennwerte.json
    38835757fcc2611c265a38c4d9b04cfb  messen.volumen.json
    4e794840a871c1f7187a3cb388830866  gleichungen.formeln.json
    64e5d57e819edbb23117404323a3d620  zahlen.ganz.json
    003c180900e77bf5e150d348840a24d2  zahlen.potenzen_basis.json
