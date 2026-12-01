# Bestands-Berichtigung 5 – Lesung an der Kinderansicht (NICHTS eingespielt, Kennnummern FEHLEN)

Stand 02.12.2026. Nur mit dem ausdrücklichen Satz des Nutzers einspielen. Verfahren wie `bestand-berichtigung-4`: freigegebene Aufgaben sind unveränderlich;
je Paar die berichtigte Aufgabe NEU einfügen (gleiche Einheit, Lernkarte, **Vorrat**, Stufe, Typ, Antworttyp, Teilfähigkeit), Fehlbilder schreiben, die alte
sperren; „nur sperren“ ohne Ersatz, wo der Vorrat das trägt. Alles oder nichts. Quelle: `inhalte/aufgabenpruefung/lesung/*.json`.

**Zahlen:** 41 Paare – berichtigt 14, Toleranz 23 (davon π 22), nur Tipp 4 – und 1 nur gesperrt (zusammen 42 Vorgänger, 93 Fehlbilder, 10 Einheiten).

## Ablauf (Kennnummern zuerst)
1. **Kennnummern lesen:** die vier Abfragen `kennnummern_lesen/01.sql` … `04.sql` (je ≤ 4 kB, nur SELECT) an der echten Datenbank. Suche über Einheit
   (bei funktionen.gebrochen null = alle Einheiten, die Spalte `einheit` liefert die id), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten als
   jsonb-Text), Lösung (index bzw. wert); Tipp und Lösungsweg per md5. Eintragen nur bei treffer = 1, freigegeben, tipp_gleich, weg_gleich,
   keine_fehlbilder = true und in_aufgabe_vtest = false. Die exakte Gleichheit (ganze Frage, Antworten, Lösung) prüft der Probelauf.
   Zusätzlich: **Einheit-id von funktionen.gebrochen** (Spalte `einheit` bei BB5-01) in `kennnummern.json`, Feld `einheiten`, eintragen.
2. `bauen.py` → `python3 -I tools/bestand_berichtigung5_sql.py --pakete` (bricht ab, solange eine Kennnummer oder die Einheit fehlt) →
   `python3 -I tools/tests/bestand_berichtigung5_test.py`.
3. Probelauf `tools/tests/aus/bestand_berichtigung5_probe.sql`, dann Einspielen, dann zweiter Lauf.

## Betrieb
- Paket wie BB4: Block `do $bb5s$` (nur sperren) vor dem Paar-Block `do $bb5$` (BB3-Paket unter dem Namen BB5), eine Transaktion, Lernpause, alle oder keins,
  Voraussetzung VTEST-S. **Ohne** die VT1B-170-Ausnahme von BB4: kein Vorgänger darf in `schule.aufgabe_vtest` stehen (die Test-Vorgänger BB5-06, -17, -24
  liegen in Einheiten ohne VTEST-Welle; die Lese-Abfragen zeigen es).
- **Erwarteter Bericht am Live-Stand:** `neu_eingefuegt` 41, `alte_gesperrt` 41, `regeln_neu` 0, `fehlbilder_neu` 93, `einheiten_geaendert` 10,
  `zurueckgestellt` [], `sollantworten_richtig` 41, `fehlantworten_gueltig_und_falsch` 93, `schreibzeilen_je_tabelle` {aufgabe 83, aufgabe_fehlbild 93,
  einheit 10}, `nur_sperren` {gesperrt 1, ids {BB5-42: …}, einheiten [67], Übungen dreisatz n → n − 1, Lernkarten-Regeln gleich},
  `kennnummern_geprueft` true, `fehler` 0. Zweiter Lauf: `schon_berichtigt` 41, `schon_gesperrt` 1.
- **Vorrat/Testrollen:** jede neue Fassung im Vorrat der alten; die drei Test-Aufgaben (BB5-06 Würfelnetz, BB5-17 und BB5-24 Kreis) bleiben Test; das Paket
  prüft, dass die Zahl freigegebener Aufgaben je Einheit/Lernkarte/Vorrat gleich bleibt (Nachbau: Test-Aufgaben je Etappe vorher = nachher).
- **Erkennung neu/alt:** Das Paket erkennt die neue Fassung an Frage und Antworten. Darum hat jede neue Fassung einen anderen Text, auch die nur-Tipp-Fälle
  (minimal umformuliert, z. B. „Jede Packung“ statt „Eine Packung“) und BB5-15 („Gib eine ganze Zahl an.“).

## π-Fälle (Auftrag 2) – Gesamtzahl 22
Rechnerisch geprüft: alle 180 Zahl-Aufgaben der Themen messen.kreisberechnung und messen.prisma_zylinder, deren Rechenausdruck π enthält (`nachrechnen.py`).
**22** liefern mit π ≈ 3,14 (so lehrt es die Karte: „π, die Kreiszahl, etwa 3,14“; das Beispiel der Fläche rechnet mit der π-Taste) ein Ergebnis außerhalb
der alten Toleranz; mit exaktem π alle richtig. Die übrigen 158 passen (meist durch Runden). Lücken-Aufgaben mit π: keine betroffen. Runden-Aufgaben dieser
Einheiten nennen „π ≈ 3,14“ ausdrücklich und rechnen damit, zwei ohne diesen Satz (K8-V156, K8-V159) passen mit π und 3,14 (nicht betroffen). Von der Lesung genannte Geschwister, die rechnerisch passen (#35, #44, #48,
#51, #54, #204, #213, #231), sind nicht im Paket.
Berichtigung je Aufgabe: Satz „Rechne mit der π-Taste oder mit 3,14.“ ans Textende (die Karte legt nichts anderes fest; 22/7 nennt sie nicht – wird nur
ausgewiesen); Toleranz = kleinste Stufe der verlangten Rundung, die exaktes π und 3,14 (gerundet und ungerundet) einschließt; zwei Fehlbilder je Aufgabe
(Radius/Durchmesser, Umfang/Fläche, Anteil vergessen, (R − r)², …), die mit π und mit 3,14 sicher außerhalb liegen, ebenso „mit 3 statt π“. Bei BB5-16
Tipp „Runde erst am Ende.“ (statt π-Taste), bei BB5-30 Tipp ohne Formel und ohne „Kreisring“.

| Paar | Vorrat | Soll (exakt π) | mit 3,14 | Toleranz neu | 22/7 (nur ausgewiesen) | 22/7 richtig? | Abstand nächster Fehlwert |
|---|---|---|---|---|---|---|---|
| BB5-16 | uebung | 370.7 | 370.5 | 0.2 | 370.9 | ja | 16.7 |
| BB5-17 | test | 443 | 442.7 | 0.3 | 443.1 | ja | 20 |
| BB5-18 | sicherung | 465 | 464.7 | 0.3 | 465.1 | ja | 21 |
| BB5-19 | uebung | 706.9 | 706.5 | 0.4 | 707.1 | ja | 31.9 |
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


## Vorratsnachweis nur sperren
BB5-42 (groessen.proportional [173], dreisatz, uebung): Übungen der Etappe 36 → 35 (Themen-Datei + Runden), Stufe 3 danach 8, anwenden danach 5, Typen
danach 12; karte_ziel, karte_typen_noetig, karte_schwer_noetig, karte_anwenden_noetig gleich. Das Paket prüft es live (sonst Abbruch).

## Paare
| Paar | Art | Vorgänger | Lernkarte | Vorrat (alt = neu) | Quelle | Änderung |
|---|---|---|---|---|---|---|
| BB5-01 | berichtigt | funktionen.gebrochen [123] | achsenpunkte | uebung | T:funktionen.gebrochen#123 | Frage: „…, also g(x) größer als 0 ist?“; Tipp: Nullstelle und dann „größer als 0“; Lösungsweg erklärt 160 → 161. |
| BB5-02 | berichtigt | gleichungen.einfach [146] | ohne_loesung | uebung | T:gleichungen.einfach#146 | Endlicher Zahlenbereich für a (0 bis 7) und Frage nach der Anzahl: „Für wie viele …“; Lösung 6 (0, 2, 3, 4, 5, 6) – neue Lösung. |
| BB5-03 | berichtigt | gleichungen.formeln [2] | ein_schritt | uebung | T:gleichungen.formeln#2 | Diese Option wie in den Schwesteraufgaben mit falschem Schluss: „20 : 4 = 5 ist größer, also passt es“. |
| BB5-04 | berichtigt | groessen.proportional [178] | dreisatz | bonus | T:groessen.proportional#178 | Satz „Man holt nur ganze Kannen.“ in den Text; Tipp führt erst auf die genaue Zahl, dann auf ganze Kannen. |
| BB5-05 | berichtigt | messen.kreisberechnung [196] | sektor | uebung | T:messen.kreisberechnung#196 | Satz „Beide Torten sind gleich hoch.“ in den Text; die Option zur Höhe ist damit ein echter Fehlweg. |
| BB5-06 | berichtigt | messen.koerper_darstellung [56] | netz | test | Geschwister (Test, gleicher Fehler, rechnerisch gefunden) | „überlappen“ ersetzt durch den Fehlweg „muss die Form eines Kreuzes haben“; die richtige Option klarer: „2 × 2-Quadrat; an einer Würfelecke treffen sich nur drei Flächen“. |
| BB5-07 | berichtigt | messen.koerper_darstellung [57] | netz | korrektur | T:messen.koerper_darstellung#57 | „überlappen“ ersetzt durch den Fehlweg „muss die Form eines Kreuzes haben“; die richtige Option klarer: „2 × 2-Quadrat; an einer Würfelecke treffen sich nur drei Flächen“. |
| BB5-08 | berichtigt | messen.koerper_darstellung [62] | netz | sicherung | T:messen.koerper_darstellung#62 | „überlappen“ ersetzt durch den Fehlweg „muss die Form eines Kreuzes haben“; die richtige Option klarer: „2 × 2-Quadrat; an einer Würfelecke treffen sich nur drei Flächen“. |
| BB5-09 | berichtigt | messen.koerper_darstellung [63] | netz | sicherung | T:messen.koerper_darstellung#63 | „überlappen“ ersetzt durch den Fehlweg „muss die Form eines Kreuzes haben“; die richtige Option klarer: „2 × 2-Quadrat; an einer Würfelecke treffen sich nur drei Flächen“. |
| BB5-10 | berichtigt | stochastik.grundbegriffe [66] | rel_haeufigkeit | sicherung | T:stochastik.grundbegriffe#66 | Satz „Gib sie als Dezimalzahl an.“ in den Text (wie in den Schwesteraufgaben). |
| BB5-11 | berichtigt | stochastik.grundbegriffe [77] | rel_haeufigkeit | uebung | T:stochastik.grundbegriffe#77 | Satz „Gib sie als Dezimalzahl an.“ in den Text (wie in den Schwesteraufgaben). |
| BB5-12 | berichtigt | stochastik.grundbegriffe [116] | laplace | uebung | T:stochastik.grundbegriffe#116 | Satz „Gib sie als Dezimalzahl an.“ in den Text (wie in den Schwesteraufgaben). |
| BB5-13 | berichtigt | stochastik.grundbegriffe [147] | laplace_pruefen | sicherung | T:stochastik.grundbegriffe#147 | Satz „Gib sie als Dezimalzahl an.“ in den Text (wie in den Schwesteraufgaben). |
| BB5-14 | berichtigt | stochastik.grundbegriffe [161] | laplace_pruefen | uebung | T:stochastik.grundbegriffe#161 | Satz „Gib sie als Dezimalzahl an.“ in den Text (wie in den Schwesteraufgaben). |
| BB5-15 | toleranz | groessen.einheiten [308] | verstehen | uebung | T:groessen.einheiten#308 | Toleranz 5 (78–88); Satz „Gib eine ganze Zahl an.“ (die neue Fassung braucht einen anderen Text, siehe README); der Lösungsweg nennt den Bereich. |
| BB5-16 | toleranz | messen.kreisberechnung [8] | umfang | uebung | T:messen.kreisberechnung#8 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,2 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-17 | toleranz | messen.kreisberechnung [14] | umfang | test | T:messen.kreisberechnung#14 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,3 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-18 | toleranz | messen.kreisberechnung [18] | umfang | sicherung | Geschwister von #8 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,3 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
| BB5-19 | toleranz | messen.kreisberechnung [33] | flaeche | uebung | T:messen.kreisberechnung#33 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 0,4 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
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
| BB5-30 | toleranz | messen.kreisberechnung [165] | sektor | uebung | T:messen.kreisberechnung#165 | Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text; Toleranz 2 (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); Lösungsweg nennt das Ergebnis mit 3,14. |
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
| BB5-42 | **nur sperren** | groessen.proportional [173] | dreisatz | uebung | T:groessen.proportional#173 | Soll „Man kann auch über eine andere Zwischenmenge rechnen“ widerspricht der Regel der Etappe dreisatz („Erst auf 1 Stück schließen“); die Zwischenmenge lehrt erst die Etappe „geschickt“. Umschreiben in derselben Etappe ginge nur als Wiedergabe der Regel. Vorrat: Übungen 36 → 35, Stufe 3 danach 8, anwenden danach 5, Typen danach 12; Lernkarten-Regeln gleich. |

## Entscheidungen und offene Fragen
- **Würfelnetze:** Mit einem Falt-Nachweis (`netz.py`) gefunden: vier ungültige Netze mit 2 × 2-Block (#56 Test, #57, #62, #63), in denen auch
  „überlappen …“ stimmt. #56 (Test) stand nicht in der Lesung und ist mitgenommen. Die Netze #47, #49, #58 (ungültig ohne Block) und #55, #70 (gültig) sind
  eindeutig.
- **groessen.proportional #173: nur gesperrt** (die Etappe dreisatz lehrt „erst auf 1 Stück“, die Zwischenmenge kommt erst in „geschickt“; umschreiben ginge
  nur als Wiedergabe der Regel). Vorrat trägt es.
- **gleichungen.einfach #146:** neue Frage „Für wie viele der Zahlen a = 0, 1, …, 7 hat a · x = 7 in ℕ keine Lösung?“ – Lösung 6 (neue Lösung).
- **funktionen.gebrochen #123:** Soll 161 stimmt (bei 160 Heften ist der Gewinn genau 0); Frage und Tipp sagen jetzt „größer als 0“.
- **Auftrag nannte groessen.proportional #33** als Tipp-Fall: Die Lesung führt #33 als „ok“ (Sicherung ohne Tipp, Lösung stimmt). Nicht aufgenommen –
  gemeint war vermutlich **#18** (Tipp über Kosten bei einer Keks-Aufgabe), der ist drin.
- **Nicht aufgenommen:** stochastik.kombinatorik #206 (gleicher Tipp wie #200, nennt die Lösung 8 aber nicht); R:K9A-V120 (Kategorien g, j, k – braucht eine
  neue Erklärung, nicht nur einen Tipp); stochastik.grundbegriffe #175, #190, #203 (ohne „Dezimalzahl“, aber die Angaben stehen schon als Dezimalzahlen;
  Lesung: ok) – bitte entscheiden.
- **Expedition X:5-roemerstrasse:b:** nicht nach diesem Verfahren. Expeditionsteile tragen expedition_id/teil und liegen im Vorrat „expedition“, den der
  Schutz-Trigger nicht sperrt; das Paket fügt nur Themen-/Runden-Aufgaben ein. Berichtigung: in Teil b die Meilenzahl nennen („Der Meilenstein CXLIV zeigt
  Meile 144.“) über den Expeditions-Import; das Term-Feld behebt die App (nachweis-t5-term.md).
- **Einheiten außerhalb des Plans:** funktionen.gebrochen fehlt in `inhalte/plan/rollend-einheiten.json` (Einheit-id an der Datenbank lesen), gleichungen.formeln
  hat kein max_r (Plätze ab 90 001, wie bei VTEST). Präfixe der neuen Kennungen nach der Hauptrunde; funktionen.gebrochen hat keine Runde: **FGB** (neu).
- **Vorgabe 20:** Blindlösung steht aus – `/home/claude/arbeit/blind-bb5/blind.json` (41 Aufgaben mit Rolle, Netz-Grafik als Zellenliste), Soll getrennt.

## Prüfungen
`bauen.py` OK; `nachrechnen.py` 0 Abweichungen (22 π-Fälle, 31 Optionen, Vollständigkeit π und Netze); `pruefen-aufgabentexte` 0 auffällig;
`tools/tests/bestand_berichtigung5_test.py` OK (Teil 2 am Nachbau: Lese-Abfragen 42 × 1 Treffer, Probe ohne/mit Kennnummern, Negativfälle, Einspielen,
Antwortprobe aller 22 π-Fälle mit π und 3,14 sowie der Fehlwege, BB5-15 78–88, zweiter Lauf).

## Dateien
`inhalt.py`, `bauen.py`, `nachrechnen.py`, `netz.py`, `vorschlag.json`, `kennnummern.json` (42 × null, Feld einheiten), `kennnummern_lesen/01–04.sql`;
`tools/bestand_berichtigung5_sql.py`, `tools/tests/bestand_berichtigung5_test.py`; Pakete und `abbildung.json` erst nach den Kennnummern.
