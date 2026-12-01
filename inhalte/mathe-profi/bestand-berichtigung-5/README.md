# Bestands-Berichtigung 5 – vierte Fassung (NICHTS eingespielt)

**Vierte Fassung (02.12.2026, Gegenprüfung 1307):** Die drei Test-Aufgaben **BB5-06** (Prismennetz, aus den Optionen mit zwei Additionen entscheidbar),
**BB5-17** und **BB5-24** (Kreis, direkte Formelanwendung) sind **ausgesetzt** – die Test-Aufgabe muss zu den anspruchsvollsten ihrer Etappe gehören; sie
kommen in das Paket BBT1. Die alten Test-Aufgaben (16541, 16680, 16736) bleiben freigegeben, die Testplätze ändern sich nicht. Das Paket hat jetzt
**29 Paare + 4 nur sperren**. Sonst nichts geändert: Inhalt, Kennungen und Plätze der übrigen Paare wie in der dritten Fassung; Kennung und Platz der drei
ausgesetzten bleiben reserviert (`abbildung.json`, Feld `ausgesetzt`; BB6 und spätere Pakete weichen ihnen aus). `kennnummern_lesen/01–03.sql` neu erzeugt
(ohne die drei; nur zum Nachlesen).

| Datei | Bytes | md5 |
|---|---|---|
| `tools/tests/aus/bestand_berichtigung5_probe.sql` | 109926 | `c2f5140a34c8b8422ebc8a63954f2b86` |
| `tools/tests/aus/bestand_berichtigung5_einspielen.sql` | 109847 | `1aa0645b616eae39c315c138b1538220` |

**Erwarteter Bericht am Live-Stand (vierte Fassung):** `paare` 29, `neu_eingefuegt` 29, `alte_gesperrt` 29, `schon_berichtigt` 0, `regeln_neu` 0,
`fehlbilder_neu` 66, `einheiten_geaendert` 11, `zurueckgestellt` [], `sollantworten_richtig` 29, `fehlantworten_gueltig_und_falsch` 66,
`schreibzeilen_je_tabelle` {aufgabe 62 (29 neu + 29 gesperrt + 4 nur gesperrt), aufgabe_fehlbild 66, aufgabe_regel 0, einheit 12},
`nur_sperren` {gesperrt 4, schon_gesperrt 0, ids BB5-07 16584 / -08 16646 / -09 16617 / -42 33932, einheiten [28, 67]}, `kennnummern_geprueft` true,
`alte_ids` = die 29 Kennnummern, `fehler` 0. Zweiter Lauf: `schon_berichtigt` 29, `schon_gesperrt` 4.

Alles Folgende beschreibt die dritte Fassung und gilt sonst unverändert.

---

## Dritte Fassung: Bestands-Berichtigung 5 – Lesung an der Kinderansicht, dritte Fassung (Kennnummern eingetragen, Pakete gebaut; NICHTS eingespielt)

Stand 02.12.2026. Nur mit dem ausdrücklichen Satz des Nutzers einspielen. Verfahren wie `bestand-berichtigung-4`: freigegebene Aufgaben sind unveränderlich;
je Paar die berichtigte Aufgabe NEU einfügen (gleiche Einheit, Lernkarte, **Vorrat**, Stufe, Typ, Antworttyp, Teilfähigkeit), Fehlbilder schreiben, die alte
sperren; „nur sperren“ ohne Ersatz, wo der Vorrat das trägt. Alles oder nichts. Quelle: `inhalte/aufgabenpruefung/lesung/*.json`; zweite Fassung nach der
Blindlösung der ersten (41 von 41 im Soll; 6 Mängel, 2 Grenzfälle); dritte Fassung mit den live gelesenen Kennnummern.

**Zahlen (dritte Fassung):** 32 Paare – berichtigt 12, Toleranz 16 (π), nur Tipp 4 – und 4 nur gesperrt (36 Vorgänger; 73 Fehlbilder, 12 Einheiten).
**Entfallen (schon gesperrt, entfällt):** BB5-22 (#34, id 16712), BB5-26 (#59, 4604), BB5-27 (#161, 16773), BB5-31 (#200, 16758), BB5-32 (#202, 16688),
BB5-34 (#209, 16790) – alle messen.kreisberechnung, Übung, Einheit 29, live schon `freigegeben = false`: keine neue Fassung, nichts sperren
(`vorschlag.json`, Feld `entfallen`; `kennnummern.json`, Feld `schon_gesperrt`). Die Etappe braucht sie nicht: Einheit 29 hat in flaeche/sektor/
zusammengesetzt je 26–29 Übungen im Repo, und keine nur-Sperrung liegt in Einheit 29 (die Paare tauschen 1:1).

## Dritte Fassung – was geändert ist
- **Kennnummern** (36) und Einheit funktionen.gebrochen = **15** in `kennnummern.json` eingetragen; `einheiten_live` = vom Projektleiter gemeldete Einheiten,
  `bauen.py` prüft die bestimmte Einheit dagegen.
- **Einheiten geteilter Themen berichtigt:** BB5-12, -13, -14 (stochastik.grundbegriffe laplace/laplace_pruefen) → **Einheit 309**; BB5-38
  (groessen.proportional erkennen) → **Einheit 304**. Geprüft und richtig: BB5-10, -11 (rel_haeufigkeit) → 31; BB5-04, -39, -42 (dreisatz/geschickt) → 67.
  *Ursache:* `bauen.py` nahm `plan[thema]['id']` für jede Aufgabe einer Themen-Datei. Geteilte Themen verteilen ihre Lernkarten aber auf Teil-Einheiten:
  `inhalte/plan/rollend-einheiten.json` hat `stochastik.grundbegriffe` (31, lz begriffe/rel_haeufigkeit/darstellen) und `stochastik.grundbegriffe_teil2`
  (309, lz laplace/laplace_pruefen/gegenereignis/grosse_zahlen), ebenso `groessen.proportional` (67) und `groessen.proportional_teil2` (304, lz erkennen/
  vervielfachen/pruefen); `regelbezug-lernkarten.json`, Feld `teile`, ordnet X_teilN dem Thema X zu. *Berichtigt:* `bauen.py::einheit_thema` wählt unter
  dem Thema und seinen Teilen den Planeintrag, dessen `lz` die Lernkarte enthält (genau einer, sonst Abbruch); `vorschlag.json` trägt ihn als
  `einheit_thema`, das Werkzeug nimmt daraus Einheit, max_r (Platz) und Kennungs-Schema (309: K9A wie Runde 9; 304: G2T2 wie Runde 2, Teil 2).
- **Mindestzahl Korrektur 2** (statt 1) in `bauen.py` und im Paket (Block nur sperren); BB5-07: Korrektur netz 4 → 3 im Repo.
- Weitere Würfelnetze (#47, #49, #55, #58, #70; #51, #52, #74) **nicht** im Paket (Entscheidung Projektleiter).
- `kennnummern_lesen/01–04.sql` neu geschrieben (36 statt 42 Vorgänger, Einheit 309/304/15 statt 31/67/null) – nur zum Nachlesen, nicht mehr nötig.

## Ablauf
1. Kennnummern: eingetragen (2026-12-01).
2. `bauen.py` → `python3 -I tools/bestand_berichtigung5_sql.py --pakete` → `python3 -I tools/tests/bestand_berichtigung5_test.py` (alle OK).
3. Probelauf `tools/tests/aus/bestand_berichtigung5_probe.sql`, Einspielen `…_einspielen.sql`, zweiter Lauf.

## Betrieb
- Paket wie BB4: Block `do $bb5s$` (nur sperren) vor dem Paar-Block `do $bb5$`; eine Transaktion, Lernpause, alle oder keins, Voraussetzung VTEST-S; kein
  Vorgänger darf in `schule.aufgabe_vtest` stehen (keine Ausnahme).
- **Erwarteter Bericht am Live-Stand:** `paare` 32, `neu_eingefuegt` 32, `alte_gesperrt` 32, `schon_berichtigt` 0, `regeln_neu` 0, `fehlbilder_neu` 73,
  `einheiten_geaendert` 12, `zurueckgestellt` [], `sollantworten_richtig` 32, `fehlantworten_gueltig_und_falsch` 73, `schreibzeilen_je_tabelle`
  {aufgabe 68, aufgabe_fehlbild 73, aufgabe_regel 0, einheit 12}, `nur_sperren` {gesperrt 4, schon_gesperrt 0, ids BB5-07 16584 / -08 16646 / -09 16617 /
  -42 33932, einheiten [28, 67], Vorrat je Etappe mit den Live-Zahlen}, `kennnummern_geprueft` true, `alte_ids` = Kennnummern, `fehler` 0.
  Zweiter Lauf: `schon_berichtigt` 32, `schon_gesperrt` 4.
- **Vorrat/Testrollen:** jede neue Fassung im Vorrat der alten; Test-Aufgaben BB5-06 (neues Prisma-Netz), BB5-17, BB5-24 bleiben Test.
- **Erkennung neu/alt** über Frage und Antworten: jede neue Fassung hat einen anderen Text.

## Kennungen, Einheiten, Plätze
| Paar | Kennung | Art | Einheit | Platz | Kennnummer alt |
|---|---|---|---|---|---|
| BB5-01 | FGB-V001 | berichtigt | 15 | 90001 | 36103 |
| BB5-02 | A1-V007 | berichtigt | 6 | 90600 | 27499 |
| BB5-03 | RFO-V041 | berichtigt | 21 | 90001 | 16127 |
| BB5-04 | G2-V008 | berichtigt | 67 | 90634 | 33933 |
| BB5-05 | K9B-V113 | berichtigt | 29 | 90628 | 36704 |
| BB5-06 | K5A-V180 | berichtigt | 28 | 90592 | 16541 |
| BB5-10 | K8-V235 | berichtigt | 31 | 90592 | 36807 |
| BB5-11 | K8-V236 | berichtigt | 31 | 90593 | 36791 |
| BB5-12 | K9A-V181 | berichtigt | 309 | 90579 | 36808 |
| BB5-13 | K9A-V182 | berichtigt | 309 | 90580 | 36782 |
| BB5-14 | K9A-V183 | berichtigt | 309 | 90581 | 36801 |
| BB5-15 | G1-V018 | toleranz | 50 | 90656 | 33870 |
| BB5-16 | K9B-V114 | toleranz | 29 | 90629 | 16806 |
| BB5-17 | K9B-V115 | toleranz | 29 | 90630 | 16680 |
| BB5-18 | K9B-V116 | toleranz | 29 | 90631 | 16764 |
| BB5-19 | K9B-V117 | berichtigt | 29 | 90632 | 16690 |
| BB5-20 | K9B-V118 | toleranz | 29 | 90634 | 16684 |
| BB5-21 | K9B-V119 | toleranz | 29 | 90635 | 16685 |
| BB5-23 | K9B-V120 | toleranz | 29 | 90636 | 4721 |
| BB5-24 | K9B-V121 | toleranz | 29 | 90637 | 16736 |
| BB5-25 | K9B-V122 | toleranz | 29 | 90638 | 4617 |
| BB5-28 | K9B-V123 | toleranz | 29 | 90639 | 16759 |
| BB5-29 | K9B-V124 | toleranz | 29 | 90640 | 16665 |
| BB5-30 | K9B-V125 | toleranz | 29 | 90644 | 16719 |
| BB5-33 | K9B-V126 | toleranz | 29 | 90645 | 16792 |
| BB5-35 | K9B-V127 | toleranz | 29 | 90656 | 16786 |
| BB5-36 | K9B-V128 | toleranz | 29 | 90657 | 36700 |
| BB5-37 | K8-V237 | toleranz | 94 | 90414 | 36745 |
| BB5-38 | G2T2-V002 | tipp | 304 | 90574 | 11921 |
| BB5-39 | G2-V009 | tipp | 67 | 90635 | 33926 |
| BB5-40 | RFO-V042 | tipp | 21 | 90002 | 37204 |
| BB5-41 | K5A-V181 | tipp | 53 | 90534 | 19544 |

## Vorratsnachweis nur sperren
Zahl im Repo (Themen-Datei + eingespielte Runden-Pakete; BB1–BB5 tauschen 1:1). Die Themen-Dateien tragen **kein Freigabe-Feld** (Felder l, t, p, s, g,
y, f, a, o, h, w, c): live schon gesperrte Aufgaben zählt der Nachweis im Repo mit. Maßgeblich ist darum die Prüfung im Paket an den Live-Zahlen
(freigegeben vorher/nachher je Einheit/Lernkarte/Vorrat, sonst Abbruch „Vorrat trägt das Sperren nicht“). Mindestens danach: Übung 6 (karte_ziel voll),
Sicherung 5 (größte Nachtest-Menge), **Korrektur 2**. Lernkarten-Regeln (nur Übungen) vorher = nachher. Wer vorab sicher sein will: Live-Zahl freigegebener
Aufgaben für Einheit 28 netz korrektur (braucht ≥ 3) und sicherung (≥ 7) sowie Einheit 67 dreisatz uebung (≥ 7).
| Nur sperren | Vorgänger | Etappe | Vorrat | Anzahl vorher → nachher | mindestens | gesperrt in Etappe/Vorrat | Lernkarten-Regeln danach |
|---|---|---|---|---|---|---|---|
| BB5-07 | messen.koerper_darstellung [57] | netz | korrektur | 4 → 3 | 2 | 1 | karte_ziel=6, karte_typen_noetig=2, karte_schwer_noetig=True, karte_anwenden_noetig=True (vorher gleich) |
| BB5-08 | messen.koerper_darstellung [62] | netz | sicherung | 8 → 6 | 5 | 2 | karte_ziel=6, karte_typen_noetig=2, karte_schwer_noetig=True, karte_anwenden_noetig=True (vorher gleich) |
| BB5-09 | messen.koerper_darstellung [63] | netz | sicherung | 8 → 6 | 5 | 2 | karte_ziel=6, karte_typen_noetig=2, karte_schwer_noetig=True, karte_anwenden_noetig=True (vorher gleich) |
| BB5-42 | groessen.proportional [173] | dreisatz | uebung | 36 → 35 | 6 | 1 | karte_ziel=6, karte_typen_noetig=2, karte_schwer_noetig=True, karte_anwenden_noetig=True (vorher gleich) |

## Zweite Fassung – was geändert ist
- **BB5-01** (funktionen.gebrochen #123): Frage nach der Heftzahl, bei der der Gewinn **genau 0** ist (Nullstelle, Soll 160) – das übt die Etappe; Tipp
  „Wo hat g eine Nullstelle?“, Lösungsweg dazu.
- **BB5-06** (Test, koerper_darstellung #56): neue Test-Aufgabe zur Karte „Netze von Prismen“: „Das Netz eines Prismas soll aus zwei Dreiecken mit den
  Seiten 3 cm, 4 cm und 5 cm und einem Streifen aus drei Rechtecken bestehen. Die Rechtecke sind 3 cm, 4 cm und 6 cm breit und je 10 cm hoch. Lässt sich
  daraus das Prisma falten?“ – richtig: „Nein, denn der Streifen ist 13 cm lang, der Umfang 12 cm.“; drei Fehlwege (nur Teile gezählt; Rechteckhöhe mit
  Dreiecksseite verwechselt; „immer vier Rechtecke“ wie beim Quader). Vier gleich gebaute Optionen mit Begründung (53–61 Zeichen), drei mit „Nein“.
  Anspruch: verknüpft Grundfläche (Umfang), Streifenlänge und Kantenlängen; die übrigen Aufgaben der Etappe sind überwiegend Netzflächen-Rechnungen und
  Würfelnetze. Stufe 2 bleibt (Verfahren: Stufe wie der Vorgänger).
- **BB5-07, -08, -09** (Würfelnetze #57, #62, #63): **nur gesperrt** (Vorrat siehe oben).
- **Weitere Würfelnetz-Aufgaben desselben Baus in der Etappe (gemeldet, NICHT im Paket):** #47, #49, #55, #70 (Übung), #58 (Korrektur) – „Lässt sich das
  Netz aus 6 Quadraten zu einem Würfel falten?“ mit denselben vier Optionen; dazu würfelbezogene Aufgaben anderen Baus #51, #52, #74 (Gegenseiten, sechstes
  Quadrat). Entscheidung: nicht in diesem Paket.
- **BB5-19** (kreisberechnung #33): Durchmesser 26 cm statt 30 cm (nicht mehr das Beispiel der Erklärung); Soll 530,9 cm², Toleranz 0,3, Fehlbilder neu.
- **BB5-03** (formeln #2): Optionen „0,2 ist kleiner als 4, also ist b falsch“ / „0,2 · 20 = 4, also passt es“ / „20 : 4 = 5 ist größer, also passt es“ /
  „4 · 0,2 = 0,8 und nicht 20“ – keine Einheiten-Option mehr, drei Optionen mit Rechnung, genau eine zeigt den Fehler.
- **BB5-30** (kreisberechnung #165): **umgeschrieben statt gesperrt** – „Vom Drehpunkt bis zur Spitze ist er 55 cm lang. Das Wischblatt beginnt erst 12 cm
  vom Drehpunkt entfernt …“; eine Lesart; Weg „großer Ausschnitt minus kleiner Ausschnitt“ mit dem Stoff der Etappe sektor (ohne das Wort Kreisring);
  Tipp „Welcher Ausschnitt wird nicht gewischt?“.
- **„,0“:** `antwort_bewerten` nimmt 443 und 443,0 (Soll als ganze Zahl gespeichert) und ebenso 2463/2463,0, 3015/3015,0 – im Test geprüft.

## π-Fälle (Gesamtzahl 22; 6 davon entfallen, live schon gesperrt: BB5-22, -26, -27, -31, -32, -34)
Alle 180 Zahl-Aufgaben mit π der Themen messen.kreisberechnung und messen.prisma_zylinder nachgerechnet; 22 liegen mit 3,14 außerhalb der alten Toleranz.
Je Aufgabe: Satz „Rechne mit der π-Taste oder mit 3,14.“, Toleranz für exaktes π und 3,14, zwei Fehlbilder sicher außerhalb (auch mit 3,14), „mit 3 statt
π“ falsch; 22/7 nur ausgewiesen. Lücken- und Runden-Aufgaben nicht betroffen; Geschwister #35, #44, #48, #51, #54, #204, #213, #231 passen rechnerisch.

| Paar | Vorrat | Soll (exakt π) | mit 3,14 | Toleranz neu | 22/7 (nur ausgewiesen) | 22/7 richtig? | Abstand nächster Fehlwert |
|---|---|---|---|---|---|---|---|
| BB5-16 | uebung | 370.7 | 370.5 | 0.2 | 370.9 | ja | 16.7 |
| BB5-17 | test | 443 | 442.7 | 0.3 | 443.1 | ja | 20 |
| BB5-18 | sicherung | 465 | 464.7 | 0.3 | 465.1 | ja | 21 |
| BB5-19 | uebung | 530.9 | 530.7 | 0.3 | 531.1 | ja | 23.9 |
| BB5-20 | korrektur | 1385.4 | 1384.7 | 0.7 | 1386.0 | ja | 62.4 |
| BB5-21 | korrektur | 2463 | 2461.8 | 1.3 | 2464.0 | ja | 111 |
| BB5-22 (entfällt) | uebung | 452.4 | 452.2 | 0.3 | 452.6 | ja | 20.4 |
| BB5-23 | uebung | 907.9 | 907.5 | 0.5 | 908.3 | ja | 40.9 |
| BB5-24 | test | 506.7 | 506.5 | 0.3 | 506.9 | ja | 22.8 |
| BB5-25 | sicherung | 2123.7 | 2122.6 | 1.1 | 2124.6 | ja | 95.7 |
| BB5-26 (entfällt) | uebung | 615.8 | 615.4 | 0.4 | 616.0 | ja | 27.8 |
| BB5-27 (entfällt) | uebung | 265.1 | 264.9 | 0.2 | 265.2 | ja | 12 |
| BB5-28 | korrektur | 316.8 | 316.6 | 0.2 | 316.9 | ja | 14.3 |
| BB5-29 | sicherung | 307.9 | 307.7 | 0.2 | 308.0 | ja | 13.9 |
| BB5-30 | uebung | 3017 | 3015.0 | 2 | 3018.0 | ja | 136 |
| BB5-31 (entfällt) | uebung | 505.8 | 505.5 | 0.3 | 506.0 | ja | 22.8 |
| BB5-32 (entfällt) | uebung | 480.7 | 480.4 | 0.3 | 480.9 | ja | 21.7 |
| BB5-33 | uebung | 452.4 | 452.2 | 0.3 | 452.6 | ja | 20.4 |
| BB5-34 (entfällt) | uebung | 254.5 | 254.3 | 0.2 | 254.6 | ja | 11.5 |
| BB5-35 | uebung | 603.2 | 602.9 | 0.4 | 603.4 | ja | 12.2 |
| BB5-36 | sicherung | 9617 | 9615.0 | 2 | 9618.0 | ja | 145 |
| BB5-37 | uebung | 5655 | 5652.0 | 3 | 5657.0 | ja | 255 |


## Paare und nur-Sperren
| Paar | Art | Vorgänger | Lernkarte | Vorrat (alt = neu) | Quelle | Änderung |
|---|---|---|---|---|---|---|
| BB5-01 | berichtigt | funktionen.gebrochen [123] | achsenpunkte | uebung | T:funktionen.gebrochen#123 | Zweite Fassung: Frage nach der Heftzahl, bei der der Gewinn genau 0 ist (Nullstelle, Soll 160); Tipp und Lösungsweg dazu. |
| BB5-02 | berichtigt | gleichungen.einfach [146] | ohne_loesung | uebung | T:gleichungen.einfach#146 | Endlicher Zahlenbereich für a (0 bis 7) und Frage nach der Anzahl: „Für wie viele …“; Lösung 6 (0, 2, 3, 4, 5, 6) – neue Lösung. |
| BB5-03 | berichtigt | gleichungen.formeln [2] | ein_schritt | uebung | T:gleichungen.formeln#2 | Optionen: zwei Rechnungen mit falschem Schluss („…, also passt es“) wie in den Schwesteraufgaben, ein Größenvergleich, die richtige Probe; keine Einheiten-Option mehr. |
| BB5-04 | berichtigt | groessen.proportional [178] | dreisatz | bonus | T:groessen.proportional#178 | Satz „Man holt nur ganze Kannen.“ in den Text; Tipp führt erst auf die genaue Zahl, dann auf ganze Kannen. |
| BB5-05 | berichtigt | messen.kreisberechnung [196] | sektor | uebung | T:messen.kreisberechnung#196 | Satz „Beide Torten sind gleich hoch.“ in den Text; die Option zur Höhe ist damit ein echter Fehlweg. |
| BB5-06 | berichtigt | messen.koerper_darstellung [56] | netz | test | Geschwister (Test, gleicher Fehler) – zweite Fassung nach der Blindlösung | Neue Test-Aufgabe zur Karte: Netz eines Dreiecksprismas beurteilen (zwei gleiche Grundflächen, Streifen so lang wie der Umfang); vier gleich gebaute Optionen mit Begründung, genau eine stimmt. |
| BB5-07 | **nur sperren** | messen.koerper_darstellung [57] | netz | korrektur | T:messen.koerper_darstellung#57 (zweite Fassung: nur sperren) | Würfelnetz mit 2 × 2-Block; die Etappe „Netze von Prismen“ lehrt nur zwei Grundflächen und einen Streifen – Würfelnetz-Regeln, 2 × 2-Block und Würfelecke stehen nicht auf der Karte, das Muster der Optionen ist lernbar (Blindlösung). Der Vorrat der Etappe trägt die Sperrung. Vorrat korrektur: 4 → 3 (mindestens 2). |
| BB5-08 | **nur sperren** | messen.koerper_darstellung [62] | netz | sicherung | T:messen.koerper_darstellung#62 (zweite Fassung: nur sperren) | Würfelnetz mit 2 × 2-Block; die Etappe „Netze von Prismen“ lehrt nur zwei Grundflächen und einen Streifen – Würfelnetz-Regeln, 2 × 2-Block und Würfelecke stehen nicht auf der Karte, das Muster der Optionen ist lernbar (Blindlösung). Der Vorrat der Etappe trägt die Sperrung. Vorrat sicherung: 8 → 6 (mindestens 5). |
| BB5-09 | **nur sperren** | messen.koerper_darstellung [63] | netz | sicherung | T:messen.koerper_darstellung#63 (zweite Fassung: nur sperren) | Würfelnetz mit 2 × 2-Block; die Etappe „Netze von Prismen“ lehrt nur zwei Grundflächen und einen Streifen – Würfelnetz-Regeln, 2 × 2-Block und Würfelecke stehen nicht auf der Karte, das Muster der Optionen ist lernbar (Blindlösung). Der Vorrat der Etappe trägt die Sperrung. Vorrat sicherung: 8 → 6 (mindestens 5). |
| BB5-10 | berichtigt | stochastik.grundbegriffe [66] | rel_haeufigkeit | sicherung | T:stochastik.grundbegriffe#66 | Satz „Gib sie als Dezimalzahl an.“ in den Text (wie in den Schwesteraufgaben). |
| BB5-11 | berichtigt | stochastik.grundbegriffe [77] | rel_haeufigkeit | uebung | T:stochastik.grundbegriffe#77 | Satz „Gib sie als Dezimalzahl an.“ in den Text (wie in den Schwesteraufgaben). |
| BB5-12 | berichtigt | stochastik.grundbegriffe [116] | laplace | uebung | T:stochastik.grundbegriffe#116 | Satz „Gib sie als Dezimalzahl an.“ in den Text (wie in den Schwesteraufgaben). |
| BB5-13 | berichtigt | stochastik.grundbegriffe [147] | laplace_pruefen | sicherung | T:stochastik.grundbegriffe#147 | Satz „Gib sie als Dezimalzahl an.“ in den Text (wie in den Schwesteraufgaben). |
| BB5-14 | berichtigt | stochastik.grundbegriffe [161] | laplace_pruefen | uebung | T:stochastik.grundbegriffe#161 | Satz „Gib sie als Dezimalzahl an.“ in den Text (wie in den Schwesteraufgaben). |
| BB5-15 | toleranz | groessen.einheiten [308] | verstehen | uebung | T:groessen.einheiten#308 | Toleranz 5 (78–88); Satz „Gib eine ganze Zahl an.“ (die neue Fassung braucht einen anderen Text, siehe README); der Lösungsweg nennt den Bereich. |
| BB5-16 | toleranz | messen.kreisberechnung [8] | umfang | uebung | T:messen.kreisberechnung#8 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,2 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-17 | toleranz | messen.kreisberechnung [14] | umfang | test | T:messen.kreisberechnung#14 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,3 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-18 | toleranz | messen.kreisberechnung [18] | umfang | sicherung | Geschwister von #8 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,3 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-19 | berichtigt | messen.kreisberechnung [33] | flaeche | uebung | T:messen.kreisberechnung#33 | Durchmesser 26 cm statt 30 cm (neue Lösung 530,9 cm²); π-Satz, Toleranz und Fehlbilder neu. |
| BB5-20 | toleranz | messen.kreisberechnung [46] | flaeche | korrektur | Geschwister von #33 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,7 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-21 | toleranz | messen.kreisberechnung [47] | flaeche | korrektur | Geschwister von #33 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,3 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-22 (entfällt) | toleranz | messen.kreisberechnung [34] | flaeche | uebung | Geschwister von #33/#45 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,3 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-23 | toleranz | messen.kreisberechnung [41] | flaeche | uebung | Geschwister von #33/#45 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,5 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-24 | toleranz | messen.kreisberechnung [45] | flaeche | test | T:messen.kreisberechnung#45 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,3 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-25 | toleranz | messen.kreisberechnung [50] | flaeche | sicherung | Geschwister von #33/#45 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,1 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-26 (entfällt) | toleranz | messen.kreisberechnung [59] | flaeche | uebung | Geschwister von #33/#45 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,4 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-27 (entfällt) | toleranz | messen.kreisberechnung [161] | sektor | uebung | π-Prüfung (rechnerisch) | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,2 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-28 | toleranz | messen.kreisberechnung [172] | sektor | korrektur | π-Prüfung (rechnerisch) | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,2 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-29 | toleranz | messen.kreisberechnung [178] | sektor | sicherung | π-Prüfung (rechnerisch) | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,2 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-30 | toleranz | messen.kreisberechnung [165] | sektor | uebung | T:messen.kreisberechnung#165 | Text: Länge vom Drehpunkt bis zur Spitze (55 cm), Wischblatt ab 12 cm – Weg „großer minus kleiner Ausschnitt“ mit dem Stoff der Etappe; π-Satz, Toleranz 2; Tipp als Frage ohne Formel. |
| BB5-31 (entfällt) | toleranz | messen.kreisberechnung [200] | zusammengesetzt | uebung | T:messen.kreisberechnung#200 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,3 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-32 (entfällt) | toleranz | messen.kreisberechnung [202] | zusammengesetzt | uebung | Geschwister von #200 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,3 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-33 | toleranz | messen.kreisberechnung [207] | zusammengesetzt | uebung | Geschwister von #200 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,3 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-34 (entfällt) | toleranz | messen.kreisberechnung [209] | zusammengesetzt | uebung | Geschwister von #200 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,2 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-35 | toleranz | messen.kreisberechnung [211] | zusammengesetzt | uebung | Geschwister von #200 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,4 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-36 | toleranz | messen.kreisberechnung [225] | zusammengesetzt | sicherung | T:messen.kreisberechnung#225 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 2 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-37 | toleranz | messen.prisma_zylinder [181] | zylinder_oberflaeche | uebung | T:messen.prisma_zylinder#181 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 3 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-38 | tipp | groessen.proportional [18] | erkennen | uebung | T:groessen.proportional#18 | Tipp auf Packungen und Kekse bezogen; Text minimal: „Jede Packung“ statt „Eine Packung“. |
| BB5-39 | tipp | groessen.proportional [219] | geschickt | bonus | T:groessen.proportional#219 | Tipp: „Wie viele Stück mehr sind 30 als 18 – und wie viel kosten sie mehr?“; Text minimal: „Rechne ohne …“. |
| BB5-40 | tipp | gleichungen.formeln [82] | pruefen | uebung | T:gleichungen.formeln#82 | Tipp ohne die Zahl 7,5; Text minimal: „Jemand stellt … um“. |
| BB5-41 | tipp | stochastik.kombinatorik [200] | grenzen | uebung | T:stochastik.kombinatorik#200 | Tipp ohne Zahlen; Text minimal: „Insgesamt gibt es 6 Spiele.“ |
| BB5-42 | **nur sperren** | groessen.proportional [173] | dreisatz | uebung | T:groessen.proportional#173 | Soll „Man kann auch über eine andere Zwischenmenge rechnen“ widerspricht der Regel der Etappe dreisatz („Erst auf 1 Stück schließen“); die Zwischenmenge lehrt erst die Etappe „geschickt“. Umschreiben in derselben Etappe ginge nur als Wiedergabe der Regel. Vorrat uebung: 36 → 35 (mindestens 6). |

## Entscheidungen (bestätigt) und Rest
- groessen.proportional #18 ist der gemeinte Tipp-Fall (#33 bleibt draußen). Expedition X:5-roemerstrasse:b getrennt. kombinatorik #206, R:K9A-V120,
  stochastik #175/#190/#203 nicht aufgenommen. Präfix FGB für funktionen.gebrochen; Plätze ab 90 001 für gleichungen.formeln.
- Würfelnetze #47, #49, #55, #58, #70 und #51, #52, #74: nicht in diesem Paket. Mindestzahlen Übung 6, Sicherung 5, Korrektur 2.

## Prüfungen
`bauen.py` OK; `nachrechnen.py` 0 Abweichungen; `pruefen-aufgabentexte` 0 auffällig; `tools/tests/bestand_berichtigung5_test.py` OK (Nachbau: Lese-Abfragen
36 × 1 Treffer, Probe ohne Kennnummern; danach Vorgänger auf die Live-Kennnummern umgestellt und die GESCHRIEBENEN Dateien probe/einspielen gelaufen:
Probelauf, Negativfälle inkl. Vorrat Übung/Sicherung/Korrektur unter Mindestzahl, Einspielen, Antwortprobe aller 16 π-Fälle mit „,0“, zweiter Lauf).

## Dateien
`inhalt.py`, `bauen.py`, `nachrechnen.py`, `netz.py`, `vorschlag.json`, `kennnummern.json` (36 Kennnummern, Felder einheiten, schon_gesperrt, einheiten_live), `abbildung.json`, `kennnummern_lesen/01–04.sql`;
`tools/bestand_berichtigung5_sql.py`, `tools/tests/bestand_berichtigung5_test.py`, `tools/tests/aus/bestand_berichtigung5_{probe,einspielen}.sql`.
