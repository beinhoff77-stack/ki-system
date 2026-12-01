# Bestands-Berichtigung 5 – Lesung an der Kinderansicht, zweite Fassung (NICHTS eingespielt, Kennnummern FEHLEN)

Stand 02.12.2026. Nur mit dem ausdrücklichen Satz des Nutzers einspielen. Verfahren wie `bestand-berichtigung-4`: freigegebene Aufgaben sind unveränderlich;
je Paar die berichtigte Aufgabe NEU einfügen (gleiche Einheit, Lernkarte, **Vorrat**, Stufe, Typ, Antworttyp, Teilfähigkeit), Fehlbilder schreiben, die alte
sperren; „nur sperren“ ohne Ersatz, wo der Vorrat das trägt. Alles oder nichts. Quelle: `inhalte/aufgabenpruefung/lesung/*.json`; zweite Fassung nach der
Blindlösung der ersten (41 von 41 im Soll; 6 Mängel, 2 Grenzfälle).

**Zahlen (zweite Fassung):** 38 Paare – berichtigt 12, Toleranz 22 (alle π), nur Tipp 4 – und 4 nur gesperrt (zusammen 42 Vorgänger, unverändert;
85 Fehlbilder, 10 Einheiten). π-Fälle insgesamt 22 (21 Toleranz + BB5-19 mit neuen Zahlen, Art „berichtigt“).

## Ablauf (Kennnummern zuerst)
1. **Kennnummern lesen:** `kennnummern_lesen/01.sql` … `04.sql` (je ≤ 4 kB, nur SELECT). **Unverändert gegenüber der ersten Fassung** (dieselben 42
   Vorgänger, gleiche md5). Suche über Einheit (bei funktionen.gebrochen null = alle; die Spalte `einheit` liefert die id), Vorrat, Lernkarte, Antworttyp,
   md5(Fragetext), md5(Antworten als jsonb-Text), Lösung; Tipp und Lösungsweg per md5. Eintragen bei treffer = 1, freigegeben, tipp_gleich, weg_gleich,
   keine_fehlbilder = true, in_aufgabe_vtest = false. Dazu die **Einheit-id von funktionen.gebrochen** in `kennnummern.json`, Feld `einheiten`.
2. `bauen.py` → `python3 -I tools/bestand_berichtigung5_sql.py --pakete` → `python3 -I tools/tests/bestand_berichtigung5_test.py`.
3. Probelauf, Einspielen, zweiter Lauf.

## Betrieb
- Paket wie BB4: Block `do $bb5s$` (nur sperren) vor dem Paar-Block `do $bb5$`; eine Transaktion, Lernpause, alle oder keins, Voraussetzung VTEST-S; kein
  Vorgänger darf in `schule.aufgabe_vtest` stehen (keine Ausnahme).
- **Erwarteter Bericht am Live-Stand:** `neu_eingefuegt` 38, `alte_gesperrt` 38, `regeln_neu` 0, `fehlbilder_neu` 85, `einheiten_geaendert` 10,
  `zurueckgestellt` [], `sollantworten_richtig` 38, `fehlantworten_gueltig_und_falsch` 85, `schreibzeilen_je_tabelle` {aufgabe 80, aufgabe_fehlbild 85,
  einheit 10}, `nur_sperren` {gesperrt 4, ids BB5-07/-08/-09/-42, einheiten [28, 67], Vorrat je Etappe}, `kennnummern_geprueft` true, `fehler` 0.
  Zweiter Lauf: `schon_berichtigt` 38, `schon_gesperrt` 4.
- **Vorrat/Testrollen:** jede neue Fassung im Vorrat der alten; Test-Aufgaben BB5-06 (neues Prisma-Netz), BB5-17, BB5-24 bleiben Test (Nachbau: Test-Aufgaben
  je Etappe vorher = nachher).
- **Erkennung neu/alt** über Frage und Antworten: jede neue Fassung hat einen anderen Text (nur-Tipp-Fälle minimal umformuliert, BB5-15 „Gib eine ganze
  Zahl an.“ – vom Projektleiter bestätigt).

## Vorratsnachweis nur sperren
Zahl im Repo (Themen-Datei + eingespielte Runden-Pakete; BB1–BB5 tauschen 1:1). Mindestens danach: Übung 6 (karte_ziel voll), Sicherung 5 (größte
Nachtest-Menge, nachtest_min_aufgaben = 5 bei einer Pflicht-Etappe), Korrektur 1. Lernkarten-Regeln (nur Übungen) vorher = nachher. Das Paket prüft
dasselbe live (sonst Abbruch „Vorrat trägt das Sperren nicht“); am Nachbau mit dem Repo-Vorrat bestanden.

| Nur sperren | Vorgänger | Etappe | Vorrat | Anzahl vorher → nachher | mindestens | gesperrt in Etappe/Vorrat | Lernkarten-Regeln danach |
|---|---|---|---|---|---|---|---|
| BB5-07 | messen.koerper_darstellung [57] | netz | korrektur | 4 → 3 | 1 | 1 | karte_ziel=6, karte_typen_noetig=2, karte_schwer_noetig=True, karte_anwenden_noetig=True (vorher gleich) |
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
  Quadrat). Bitte entscheiden; wird #58 auch gesperrt, bleiben in der Korrektur 2 (Mindestzahl 1).
- **BB5-19** (kreisberechnung #33): Durchmesser 26 cm statt 30 cm (nicht mehr das Beispiel der Erklärung); Soll 530,9 cm², Toleranz 0,3, Fehlbilder neu.
- **BB5-03** (formeln #2): Optionen „0,2 ist kleiner als 4, also ist b falsch“ / „0,2 · 20 = 4, also passt es“ / „20 : 4 = 5 ist größer, also passt es“ /
  „4 · 0,2 = 0,8 und nicht 20“ – keine Einheiten-Option mehr, drei Optionen mit Rechnung, genau eine zeigt den Fehler.
- **BB5-30** (kreisberechnung #165): **umgeschrieben statt gesperrt** – „Vom Drehpunkt bis zur Spitze ist er 55 cm lang. Das Wischblatt beginnt erst 12 cm
  vom Drehpunkt entfernt …“; eine Lesart; Weg „großer Ausschnitt minus kleiner Ausschnitt“ mit dem Stoff der Etappe sektor (ohne das Wort Kreisring);
  Tipp „Welcher Ausschnitt wird nicht gewischt?“.
- **„,0“:** `antwort_bewerten` nimmt 443 und 443,0 (Soll als ganze Zahl gespeichert) und ebenso 2463/2463,0, 3015/3015,0 – im Test geprüft.

## π-Fälle (Gesamtzahl 22)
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
| BB5-22 | uebung | 452.4 | 452.2 | 0.3 | 452.6 | ja | 20.4 |
| BB5-23 | uebung | 907.9 | 907.5 | 0.5 | 908.3 | ja | 40.9 |
| BB5-24 | test | 506.7 | 506.5 | 0.3 | 506.9 | ja | 22.8 |
| BB5-25 | sicherung | 2123.7 | 2122.6 | 1.1 | 2124.6 | ja | 95.7 |
| BB5-26 | uebung | 615.8 | 615.4 | 0.4 | 616.0 | ja | 27.8 |
| BB5-27 | uebung | 265.1 | 264.9 | 0.2 | 265.2 | ja | 12 |
| BB5-28 | korrektur | 316.8 | 316.6 | 0.2 | 316.9 | ja | 14.3 |
| BB5-29 | sicherung | 307.9 | 307.7 | 0.2 | 308.0 | ja | 13.9 |
| BB5-30 | uebung | 3017 | 3015.0 | 2 | 3018.0 | ja | 136 |
| BB5-31 | uebung | 505.8 | 505.5 | 0.3 | 506.0 | ja | 22.8 |
| BB5-32 | uebung | 480.7 | 480.4 | 0.3 | 480.9 | ja | 21.7 |
| BB5-33 | uebung | 452.4 | 452.2 | 0.3 | 452.6 | ja | 20.4 |
| BB5-34 | uebung | 254.5 | 254.3 | 0.2 | 254.6 | ja | 11.5 |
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
| BB5-07 | **nur sperren** | messen.koerper_darstellung [57] | netz | korrektur | T:messen.koerper_darstellung#57 (zweite Fassung: nur sperren) | Würfelnetz mit 2 × 2-Block; die Etappe „Netze von Prismen“ lehrt nur zwei Grundflächen und einen Streifen – Würfelnetz-Regeln, 2 × 2-Block und Würfelecke stehen nicht auf der Karte, das Muster der Optionen ist lernbar (Blindlösung). Der Vorrat der Etappe trägt die Sperrung. Vorrat korrektur: 4 → 3 (mindestens 1). |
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
| BB5-22 | toleranz | messen.kreisberechnung [34] | flaeche | uebung | Geschwister von #33/#45 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,3 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-23 | toleranz | messen.kreisberechnung [41] | flaeche | uebung | Geschwister von #33/#45 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,5 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-24 | toleranz | messen.kreisberechnung [45] | flaeche | test | T:messen.kreisberechnung#45 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,3 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-25 | toleranz | messen.kreisberechnung [50] | flaeche | sicherung | Geschwister von #33/#45 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 1,1 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-26 | toleranz | messen.kreisberechnung [59] | flaeche | uebung | Geschwister von #33/#45 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,4 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-27 | toleranz | messen.kreisberechnung [161] | sektor | uebung | π-Prüfung (rechnerisch) | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,2 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-28 | toleranz | messen.kreisberechnung [172] | sektor | korrektur | π-Prüfung (rechnerisch) | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,2 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-29 | toleranz | messen.kreisberechnung [178] | sektor | sicherung | π-Prüfung (rechnerisch) | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,2 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-30 | toleranz | messen.kreisberechnung [165] | sektor | uebung | T:messen.kreisberechnung#165 | Text: Länge vom Drehpunkt bis zur Spitze (55 cm), Wischblatt ab 12 cm – Weg „großer minus kleiner Ausschnitt“ mit dem Stoff der Etappe; π-Satz, Toleranz 2; Tipp als Frage ohne Formel. |
| BB5-31 | toleranz | messen.kreisberechnung [200] | zusammengesetzt | uebung | T:messen.kreisberechnung#200 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,3 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-32 | toleranz | messen.kreisberechnung [202] | zusammengesetzt | uebung | Geschwister von #200 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,3 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-33 | toleranz | messen.kreisberechnung [207] | zusammengesetzt | uebung | Geschwister von #200 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,3 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-34 | toleranz | messen.kreisberechnung [209] | zusammengesetzt | uebung | Geschwister von #200 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,2 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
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
- Offen: Würfelnetze #47, #49, #55, #58, #70 (siehe oben); Einheit-id funktionen.gebrochen; Blindlösung der zweiten Fassung
  (`/home/claude/arbeit/blind-bb5-v2/`).

## Prüfungen
`bauen.py` OK; `nachrechnen.py` 0 Abweichungen; `pruefen-aufgabentexte` 0 auffällig; `tools/tests/bestand_berichtigung5_test.py` OK (Nachbau: Lese-Abfragen
42 × 1 Treffer, Probe ohne/mit Kennnummern, Negativfälle inkl. Vorrat Sicherung unter 5, Einspielen, Antwortprobe aller π-Fälle mit „,0“, zweiter Lauf).

## Dateien
`inhalt.py`, `bauen.py`, `nachrechnen.py`, `netz.py`, `vorschlag.json`, `kennnummern.json` (42 × null, Feld einheiten), `kennnummern_lesen/01–04.sql`;
`tools/bestand_berichtigung5_sql.py`, `tools/tests/bestand_berichtigung5_test.py`.
