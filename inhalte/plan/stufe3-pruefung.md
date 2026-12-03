# Prüfung der Stufe-3-Aufgaben vom Typ „fehler“ (und Stichprobe anderer Typen)

Reine Durchsicht, nichts an Aufgaben, App oder Datenbank geändert. Stand des Repos: Zweig `lernen-app`, Commit f62cc0df (3.12.).
Gekennzeichnet ist durchgehend, was **gesichert** (gezählt, reproduzierbar) und was **Einschätzung** (mein Urteil zur Schwierigkeit) ist.

## 1. Kurzfassung

- **Gesichert:** Im Bestand liegen 1 227 Aufgaben mit Stufe 3 und Typ `fehler` (1 194 davon laut Datei aktiv, 19 im Verstehensmodus, 14 durch Berichtigung ersetzt). Die Stufe 3 kommt allein aus dem Typ: `tools/inhalt_pruefen.py` führt `fehler` in der Liste der Stufe-3-Typen, die App wertet jede Stufe-3-Aufgabe mit Stufe-3-Typ (außer `knobel`) als „schwere Aufgabe“ (`lernen.js`, `lernIstSchwer`).
- **Einschätzung:** Von den 1 194 aktiven `fehler`-Aufgaben halte ich **426 (36 %) für zu leicht**, 293 (25 %) für grenzwertig und 475 (40 %) für passend. Am stärksten betroffen sind Klasse 9 (48 % zu leicht), Klasse 6 (45 %) und Klasse 8 (43 %); am wenigsten Klasse 5 (19 %).
- **Einschätzung:** Das Problem ist nicht auf `fehler` beschränkt. In einer Stichprobe von 180 anderen Stufe-3-Aufgaben (30 je Klasse) waren 26 % zu leicht und 50 % grenzwertig; nur 24 % hielt ich für klar Stufe 3.
- **Gesichert:** Die Aufgabe aus dem Auftrag ist `T:daten.darstellen#174` (Etappe `absolute_haeufigkeit`, Klasse 6, Datenbank-id 32061 laut Auftrag). Sie steht in meiner Tabelle als „zu leicht“.
- **Gesichert/Einschätzung:** Es gibt keine Etappe, in der nach Abzug der als zu leicht eingestuften `fehler`-Aufgaben fast nichts übrig bleibt (die meisten Etappen haben 8–13 Stufe-3-Aufgaben). Das Bild kippt erst, wenn man auch die grenzwertigen und die zu leichten anderer Typen abzieht (Abschnitt 5). Die Landung („schwere Aufgabe gelöst“) wird also vor allem **entwertet, nicht blockiert**.

## 2. Datenquelle und Vorgehen

**Quellen im Repo (gesichert):**

| Quelle | Pfad | Schlüssel im Register | Stufe-3-`fehler`, aktiv |
|---|---|---|---|
| Themen-Bestand | `inhalte/themen/*.json` (97 Dateien, Feld `aufgaben[]`; Stufe `s`, Typ `g`) | `T:<thema>#<Index>` | 832 |
| Rollende Vorrats-Runden | `inhalte/mathe-profi/rollend-*/*.json` | `R:<Kennung>` | 348 |
| Berichtigungen | `inhalte/mathe-profi/bestand-berichtigung-*/vorschlag.json` | `B:<Kennung>` | 14 |
| Verstehens-Tests | `inhalte/mathe-profi/vtest-*` | `V:<Kennung>` | 19 (Freigabe „verstehensmodus“) |

Alle Aufgaben liest `tools/aufgaben_register.py` (nur lesend) zu einem Register zusammen (30 321 Aufgaben; Ergebnis wie `inhalte/aufgabenpruefung/register-themen.json`). Ich habe das Register lokal erzeugt (nicht eingecheckt, liegt in der ignorierten Datei `inhalte/aufgabenpruefung/erzeugt/`) und daraus alle Aufgaben mit Stufe 3 gezogen: 8 771 (davon 1 227 Typ `fehler`). Ohne die freiwilligen Knobel-Bordkarten (`bonus`) und ohne ersetzte oder Verstehensmodus-Aufgaben sind es **6977 freie Stufe-3-Aufgaben**, davon 1194 vom Typ `fehler`.

**Wo Stufe und Typ stehen (gesichert):** In der Aufgabe `s` (Stufe) und `g` (Typ). `README.md` unter `inhalte/`: „Die Stufe folgt aus dem Typ“; `tools/inhalt_pruefen.py` (`GEDANKEN`) ordnet Stufe 3 die Typen rueckwaerts, verknuepfen, begruenden, fehler, transfer, parameter, pruefung zu (`knobel` nur als Bonus). Eine Aufgabe mit unpassendem Typ ist ein Prüffehler; ein Prüfer für „ist die einzelne Aufgabe wirklich schwer“ existiert nicht.

**Ist der freigegebene Bestand im Repo vollständig nachvollziehbar? Nur teilweise.**

- Auf Dateiebene ja: Die Aufgaben samt Stufe und Typ stehen vollständig in den Dateien. Das Feld „Freigabe“ im Register (`ja`, `nein_ersetzt`, `verstehensmodus`) ist **„Freigabe laut Datei“**: `ja` heißt hier nur „aktive, nicht ersetzte Aufgabe“. Das Register setzt es für Themen-Aufgaben pauschal.
- Die **tatsächliche Freigabe** (Entwurf/freigegeben, gesperrt) steht nur in der Datenbank. Der Abgleich ist im Repo beschrieben (`inhalte/plan/aufgabenpruefung-verfahren.md`, `tools/aufgaben_register_abgleich*.sql`), aber ein Ergebnis davon (`freigabe-stand.json`) liegt nicht im Repo. Ich konnte also nicht prüfen, welche der Aufgaben live wirklich freigegeben oder gesperrt sind.
- **Datenbank-ids fehlen im Repo vollständig.** Ich kann nur die eine im Auftrag genannte id (32061) über den Wortlaut zuordnen. Alle anderen Kennungen in der Tabelle sind Register-Schlüssel (`T:` Thema#Index, 0-basiert in `aufgaben[]`; `R:`/`V:`/`B:` Kennung). Die Datenbank-id lässt sich über Thema + Lernkarte + Reihenfolge bzw. den Versions-Hash (`inhalte/aufgabenpruefung/register-hashes.txt`) nachschlagen.
- Klasse: Ich nehme `gym_by` aus dem Register; fehlt es, steht „(RS)“ bzw. MYP-Jahr. 5 Aufgaben (Thema `finanzen.zinseszins`) haben keine Klassenangabe.

**Vorgehen bei der Beurteilung (Einschätzung):** Ich habe alle 1 227 `fehler`-Aufgaben gelesen (Text, richtige Antwort). Maßstab:

- **zu leicht:** Die Fehlersuche erledigt sich, indem man die Grundaufgabe einmal selbst rechnet (ein Rechen- oder Regelschritt, Nachrechnen, Ablesen, Abzählen) – oder die Frage ist „wie lautet das richtige Ergebnis?“ zu einer Einschritt-Rechnung. Kein Gedanke über den Fehler nötig.
- **grenzwertig:** zwei Routineschritte oder ein einzelner Fakt mit einer kleinen Denkhürde; eher Stufe 2.
- **passt:** mehrzeilige Rechnung, in der die Fehlerzeile gefunden und berichtigt werden muss; eine Behauptung, die mit einer Begründung geprüft oder widerlegt werden muss; typische Fehlvorstellung, die man erkennen muss (z. B. Prozentpunkte, Gegenbeispiel, Berühren statt Schneiden, Scheinlösung).
- Grenzen des Urteils: Die Aufgaben mit „In welcher Zeile steckt der Fehler?“ (332, praktisch alle aus `rollend`) habe ich nur bis zur Frage gelesen (ca. 90 Zeichen) und als „passt“ gewertet, weil sie mehrere Zeilen verlangen. Kinderperspektive und Vorwissen je Schulart sind ein Urteil, keine Messung; ein zweiter Leser (oder eine Probe mit den Kindern) würde einzelne Aufgaben anders einordnen.

## 3. Gesamtzahlen

**Gesichert (gezählt):** freie Stufe-3-Aufgaben je Klasse (ohne Bonus) und davon Typ `fehler`. **Einschätzung:** die Spalten zu leicht / grenzwertig / passt (nur die aktiven `fehler`-Aufgaben).

| Klasse | S3 gesamt (frei, ohne Bonus) | davon Typ fehler | geprüft (fehler, frei) | zu leicht | grenzwertig | passt | zu leicht in % |
|---|---|---|---|---|---|---|---|
| 5 | 1230 | 238 | 238 | 45 | 57 | 136 | 19 % |
| 6 | 835 | 135 | 135 | 61 | 29 | 45 | 45 % |
| 7 | 1075 | 223 | 223 | 59 | 46 | 118 | 26 % |
| 8 | 1390 | 225 | 225 | 97 | 49 | 79 | 43 % |
| 9 | 1369 | 227 | 227 | 109 | 60 | 58 | 48 % |
| 10 | 1027 | 141 | 141 | 55 | 52 | 34 | 39 % |
| ohne Angabe | 51 | 5 | 5 | 0 | 0 | 5 | 0 % |
| **Summe** | 6977 | 1194 | 1194 | 426 | 293 | 475 | 36 % |

Mit allen Freigaben (auch 19 Verstehensmodus, 14 ersetzte):

| Klasse | geprüft (alle Freigaben) | zu leicht | grenzwertig | passt |
|---|---|---|---|---|
| 5 | 238 | 45 | 57 | 136 |
| 6 | 149 | 61 | 29 | 59 |
| 7 | 224 | 59 | 46 | 119 |
| 8 | 242 | 108 | 50 | 84 |
| 9 | 228 | 109 | 60 | 59 |
| 10 | 141 | 55 | 52 | 34 |
| ohne Angabe | 5 | 0 | 0 | 5 |
| **Summe** | 1227 | 437 | 294 | 496 |

Nach Antwortform (Einschätzung, aktive `fehler`-Aufgaben): `zahl`/`luecken` („Wie heißt das richtige Ergebnis?“): 54 zu leicht, 28 grenzwertig, 1 passt; `auswahl`: 372 zu leicht, 265 grenzwertig, 474 passt. Fast alle zu leichten kommen aus dem Themen-Bestand (412 von 426), kaum aus den rollenden Runden (4).

## 4. Alle als „zu leicht“ eingestuften Aufgaben (Einschätzung)

Kennung = Register-Schlüssel (`T:` Thema#Index, `R:`/`V:`/`B:` Kennung). Einzige bekannte Datenbank-id: 32061 = `T:daten.darstellen#174`. „Freigabe“ leer = aktiv laut Datei.

Grund-Code (grobe Zuordnung nach Antwortform und Wortlaut, nicht je Aufgabe von Hand begründet):
- **A** (54): Zahl oder Lücken sind gesucht; das ist das Ergebnis einer Einschritt-Grundaufgabe, der Fehler des Kindes spielt keine Rolle.
- **B** (318): Ein einzelner Rechen- oder Regelfehler (Vorzeichen, Klammer, Formel, Exponent …) ist genannt; Nachrechnen dieser einen Rechnung genügt.
- **C** (65): Ein einzelner Fakt oder Merksatz wird geprüft („Stimmt das?“), ohne Gedankenkette.

| Kennung | Etappe (Einheit / Teilfähigkeit) | Kl. | Anriss | Grund | Freigabe |
|---|---|---|---|---|---|
| T:geometrie.grundbegriffe#23 | geometrie.grundbegriffe / koordinaten | 5 | Jemand soll A(−1 / 3) eintragen. Er geht vom … | C |  |
| T:geometrie.winkel#11 | geometrie.winkel / ergaenzen | 5 | Jemand rechnet: α = 74° und β bilden einen … | B |  |
| T:gleichungen.einfach#22 | gleichungen.einfach / verstehen | 5 | Bei x + 7 = 15 nimmt jemand nur … | B |  |
| T:groessen.einheiten#107 | groessen.einheiten / masse | 5 | Jemand schreibt 2 kg 30 g = 2 300 … | B |  |
| T:groessen.einheiten#145 | groessen.einheiten / zeit | 5 | Jemand rechnet: 3 h 15 min = 315 min. … | B |  |
| T:groessen.einheiten#178 | groessen.einheiten / kommaschreibweise | 5 | Jemand schreibt 2 kg 5 g = 2,5 kg. … | B |  |
| T:groessen.einheiten#189 | groessen.einheiten / kommaschreibweise | 5 | Jemand schreibt 5 € 5 ct = 5,5 €. … | B |  |
| T:groessen.einheiten#21 | groessen.einheiten / schaetzen | 5 | Ein Kind schreibt: „Ein Fußballfeld ist etwa 100 cm.“ … | B |  |
| T:groessen.einheiten#65 | groessen.einheiten / laenge | 5 | Jemand rechnet 3 m 5 cm = 35 cm. … | B |  |
| T:groessen.proportional#113 | groessen.proportional / dreisatz | 5 | Jemand rechnet: 7 Hefte kosten 21 €, also kostet … | B |  |
| T:groessen.proportional#119 | groessen.proportional / dreisatz | 5 | Jemand rechnet: 7 kg kosten 35 €, also kostet … | B |  |
| T:groessen.proportional#130 | groessen.proportional / dreisatz | 5 | Jemand rechnet: 3 Hefte kosten 27 €, also kostet … | B |  |
| T:groessen.proportional#21 | groessen.proportional / begriff | 5 | Eine Tabelle: 0 → 0, 2 → 5, 4 … | A |  |
| T:groessen.proportional#320 | groessen.proportional / graph | 5 | Ein Kind liest im Graphen ab: „Nach 5 Minuten … | B |  |
| T:messen.flaechen#102 | messen.flaechen / einheiten | 5 | Jemand rechnet: 4 m² = 40 dm². Was ist … | B |  |
| T:messen.flaechen#142 | messen.flaechen / kommaschreibweise | 5 | Jemand schreibt: 7 m² 5 dm² = 7,5 m². … | B |  |
| T:messen.flaechen#228 | messen.flaechen / sachaufgaben | 5 | Jemand berechnet den Zaun für einen Garten (12 m … | B |  |
| T:messen.flaechen#63 | messen.flaechen / rechteck | 5 | Jemand berechnet den Umfang eines Rechtecks mit 8 cm … | B |  |
| T:stochastik.kombinatorik#239 | stochastik.kombinatorik / verstehen | 5 | Stimmt die Aussage? „Werden zwei Würfel geworfen, gibt es … | B |  |
| T:stochastik.kombinatorik#65 | stochastik.kombinatorik / zaehlprinzip | 5 | Jemand berechnet die Codes eines Schlosses mit 3 Rädchen … | B |  |
| T:zahlen.ganz#149 | zahlen.ganz / ordnen | 5 | Jemand schreibt /−6/ = −6. Was ist falsch? | B |  |
| T:zahlen.ganz#180 | zahlen.ganz / addieren | 5 | Jemand rechnet (−27) + 15 = −42. Was ist … | B |  |
| T:zahlen.ganz#192 | zahlen.ganz / addieren | 5 | Jemand rechnet (−8) + (−5) = 3. Was ist … | B |  |
| T:zahlen.ganz#222 | zahlen.ganz / subtrahieren | 5 | Ein Kind rechnet 9 − (−12) = −3. Was … | B |  |
| T:zahlen.ganz#235 | zahlen.ganz / subtrahieren | 5 | Jemand rechnet 4 − (−9) = −5. Was ist … | B |  |
| T:zahlen.ganz#394 | zahlen.ganz / gleichungen | 5 | Jemand löst x + 8 = −3 so: x … | B |  |
| T:zahlen.ganz#66 | zahlen.ganz / verstehen | 5 | Eine Zahlengerade hat 11 Striche bei −10, −8, −6, … | B |  |
| T:zahlen.natuerlich#21 | zahlen.natuerlich / stellenwert | 5 | Jemand schreibt für 4 Tausender und 7 Zehner die … | A |  |
| T:zahlen.natuerlich#96 | zahlen.natuerlich / ziffern_zu_zahlwort | 5 | Jemand liest 30 015 als „dreitausendfünfzehn“. Was ist falsch? | B |  |
| T:zahlen.potenzen_basis#102 | zahlen.potenzen_basis / berechnen | 5 | Jemand sagt: „30² = 60.“ Was ist falsch? | C |  |
| T:zahlen.potenzen_basis#218 | zahlen.potenzen_basis / negativ | 5 | Jemand rechnet (−3)² = −9. Was ist falsch? | B |  |
| T:zahlen.potenzen_basis#43 | zahlen.potenzen_basis / berechnen | 5 | Jemand rechnet 7² = 14. Was ist falsch? | B |  |
| T:zahlen.potenzen_basis#49 | zahlen.potenzen_basis / berechnen | 5 | Jemand rechnet 9² = 18. Was ist falsch? | B |  |
| T:zahlen.rechengesetze#22 | zahlen.rechengesetze / vorrang | 5 | Jemand rechnet 5 + 3 · 4 = 32. … | B |  |
| T:zahlen.rechengesetze#259 | zahlen.rechengesetze / ganz | 5 | Jemand rechnet (−3) · (−4) = −12. Was ist … | B |  |
| T:zahlen.rechengesetze#299 | zahlen.rechengesetze / ganz | 5 | Jemand rechnet (−30) : (−6) = −5. Was ist … | B |  |
| T:zahlen.rechengesetze#3 | zahlen.rechengesetze / vorrang | 5 | Jemand rechnet 108 − 27 : 9 = 9. … | B |  |
| T:zahlen.rechengesetze#458 | zahlen.rechengesetze / gleichungen | 5 | Jemand löst (−7) · x = 56 mit x … | B |  |
| T:zahlen.rechengesetze#9 | zahlen.rechengesetze / vorrang | 5 | Jemand rechnet 48 − 16 : 8 = 4. … | B |  |
| T:zahlen.teilbarkeit#167 | zahlen.teilbarkeit / primzahl | 5 | Jemand sagt: „9 ist ungerade, also eine Primzahl.“ Stimmt … | C |  |
| T:zahlen.teilbarkeit#178 | zahlen.teilbarkeit / primzahl | 5 | Jemand sagt: „15 ist ungerade, also eine Primzahl.“ Stimmt … | C |  |
| T:zahlen.teilbarkeit#20 | zahlen.teilbarkeit / teiler | 5 | Jemand schreibt die Teiler von 20 so auf: 2, … | B |  |
| T:zahlen.teilbarkeit#202 | zahlen.teilbarkeit / primfaktoren | 5 | Jemand schreibt: 99 = 9 · 11. Ist das … | B |  |
| T:zahlen.teilbarkeit#210 | zahlen.teilbarkeit / primfaktoren | 5 | Jemand schreibt: 30 = 6 · 5. Ist das … | B |  |
| T:zahlen.teilbarkeit#54 | zahlen.teilbarkeit / vielfache | 5 | Jemand zählt die Vielfachen von 4 auf: 4, 8, … | B |  |
| T:bruch.brueche#270 | bruch.brueche / erweitern | 6 | Ein Kind erweitert 3/4 mit 5 und schreibt 15/4. … | A |  |
| T:bruch.brueche#286 | bruch.brueche / kuerzen | 6 | Ein Kind kürzt 21/28 mit 7 und schreibt 3/28. … | A |  |
| T:bruch.brueche#344 | bruch.brueche / gemischte_zahlen | 6 | Ein Kind schreibt 3 2/5 = 6/5, weil 3 … | A |  |
| T:bruch.brueche#356 | bruch.brueche / gemischte_zahlen | 6 | Ein Kind schreibt 17/4 = 3 5/4. Wie heißt … | A |  |
| T:bruch.brueche#417 | bruch.brueche / ggt | 6 | Jemand sagt: „ggT(14, 49) = 1, denn 1 teilt … | C |  |
| T:bruch.brueche#427 | bruch.brueche / ggt | 6 | Jemand sagt: „ggT(42, 24) = 1, denn 1 teilt … | C |  |
| T:bruch.brueche#499 | bruch.brueche / verhaeltnis_kuerzen | 6 | Jemand kürzt 24 : 36 zu 4 : 6 … | B |  |
| T:bruch.dezimal#201 | bruch.dezimal / stellenwerte | 6 | Ein Kind schreibt 3 + 4/100 als 3,4. Wie … | A |  |
| T:bruch.dezimal#229 | bruch.dezimal / runden | 6 | Ein Kind rundet 2,449 erst auf Hundertstel (2,45) und … | A |  |
| T:bruch.dezimal#249 | bruch.dezimal / bruch_zu_dezimal | 6 | Ein Kind schreibt 3/4 = 3,4. Wie heißt die … | A |  |
| T:bruch.dezimal#267 | bruch.dezimal / dezimal_zu_bruch | 6 | Ein Kind schreibt 0,07 = 7/10. Wie heißt der … | A |  |
| T:bruch.dezimal#289 | bruch.dezimal / verstehen | 6 | Ein Kind rundet 5,96 auf Zehntel und schreibt 5,10. … | B |  |
| T:bruch.dezimal#326 | bruch.dezimal / merkwerte | 6 | Ein Kind schreibt 1/8 = 0,8. Wie heißt die … | A |  |
| T:bruch.prozent#174 | bruch.prozent / prozent_bedeutung | 6 | Ein Kind schreibt 3/4 = 34 %. Was ist … | B |  |
| T:bruch.prozent#189 | bruch.prozent / prozentwert | 6 | Ein Kind rechnet 4 % von 250 € so: … | A |  |
| T:bruch.prozent#202 | bruch.prozent / prozentsatz | 6 | Ein Kind rechnet: „15 von 60 sind 60 : … | A |  |
| T:bruch.prozent#216 | bruch.prozent / grundwert | 6 | Ein Kind rechnet: „20 % sind 30 €, also … | A |  |
| T:bruch.rechnen#292 | bruch.rechnen / dezimal_plus_minus | 6 | Ein Kind rechnet 5,3 + 2,48 = 7,51, weil … | A |  |
| T:bruch.rechnen#332 | bruch.rechnen / dezimal_mal | 6 | Ein Kind rechnet 0,6 · 0,6 = 3,6. Wie … | A |  |
| T:bruch.rechnen#351 | bruch.rechnen / dezimal_geteilt | 6 | Ein Kind rechnet 1,5 : 0,05 und verschiebt das … | A |  |
| T:bruch.rechnen#361 | bruch.rechnen / rechenvorteile | 6 | Ein Kind rechnet 60 : 6 : 2 = … | B |  |
| T:bruch.rechnen#379 | bruch.rechnen / gemischt | 6 | Für den Mittelwert von 52 und 60 tippt ein … | A |  |
| T:bruch.rechnen#393 | bruch.rechnen / fehler_finden | 6 | Ein Kind rechnet: (−1,8) − (−4,3) = −6,1. Das … | A |  |
| T:bruch.rechnen#416 | bruch.rechnen / brueche_mal | 6 | Ein Kind rechnet 2/5 · 3/5 = 6/5. Wie … | A |  |
| T:bruch.rechnen#425 | bruch.rechnen / brueche_geteilt | 6 | Ein Kind rechnet 5/6 : 2/3 = 6/5 · … | A |  |
| T:bruch.rechnen#449 | bruch.rechnen / potenzen | 6 | Ein Kind rechnet (2/5)² = 4/5. Wie heißt das … | A |  |
| T:bruch.rechnen#461 | bruch.rechnen / potenzen | 6 | Ein Kind rechnet 0,2³ = 0,6. Wie heißt das … | A |  |
| T:daten.darstellen#174 (DB-id 32061) | daten.darstellen / absolute_haeufigkeit | 6 | In der Liste „rot, blau, rot, rot, gelb, blau, … | A |  |
| T:daten.darstellen#185 | daten.darstellen / relative_haeufigkeit | 6 | Bei 24 Würfen gab es 6 Treffer. Ein Kind … | A |  |
| T:daten.darstellen#212 | daten.darstellen / saeulendiagramm | 6 | Maßstab: 1 cm steht für 5 Kinder. Ein Kind … | A |  |
| T:daten.darstellen#220 | daten.darstellen / kreisdiagramm | 6 | Ein Kind zeichnet 25 % als Kreisausschnitt mit 25°. … | A |  |
| T:daten.kennwerte#117 | daten.kennwerte / mittel_rueckwaerts | 6 | Ein Kind sagt: „Mein Mittelwert aus 5 Tests ist … | A |  |
| T:daten.kennwerte#90 | daten.kennwerte / mittelwert | 6 | Ein Kind rechnet den Mittelwert von 4, 6, 8 … | A |  |
| T:finanzen.zinsen#156 | finanzen.zinsen / zinssatz | 6 | Jemand rechnet für 1 500 € und 105 € … | B |  |
| T:finanzen.zinsen#262 | finanzen.zinsen / zeitanteil | 6 | Jemand rechnet für 4 500 € zu 2 % … | B |  |
| T:finanzen.zinsen#58 | finanzen.zinsen / rollen | 6 | Ein Kind sagt: „Bei einem Kredit bekomme ich Zinsen, … | C |  |
| T:finanzen.zinsen#76 | finanzen.zinsen / jahreszinsen | 6 | Jemand rechnet: 3 % von 4 200 € sind … | B |  |
| T:finanzen.zinsen#90 | finanzen.zinsen / jahreszinsen | 6 | Ein Kind rechnet: „4 % Zinsen auf 750 € … | A |  |
| T:mengen.grundbegriffe#110 | mengen.grundbegriffe / vereinigung | MYP1 | Jemand rechnet: n(A) = 6, n(B) = 4, n(A … | B |  |
| T:mengen.grundbegriffe#160 | mengen.grundbegriffe / verstehen | MYP1 | n(A) = 9, n(B) = 13, n(A ∩ B) … | B |  |
| T:mengen.grundbegriffe#165 | mengen.grundbegriffe / verstehen | MYP1 | n(A) = 12, n(B) = 8, n(A ∩ B) … | B |  |
| T:mengen.grundbegriffe#35 | mengen.grundbegriffe / elemente | MYP1 | Jemand schreibt für A = die Teiler von 9: … | B |  |
| T:mengen.grundbegriffe#71 | mengen.grundbegriffe / schnitt | MYP1 | Jemand bestimmt für A = {2; 4; 6; 8} … | C |  |
| T:messen.flaechen_vielecke#17 | messen.flaechen_vielecke / parallelogramm | 6 | Jonas berechnet ein Parallelogramm mit g = 6 cm, … | A |  |
| T:messen.flaechen_vielecke#225 | messen.flaechen_vielecke / drachen_raute | 6 | Eva berechnet für eine Raute mit e = 9 … | B |  |
| T:messen.flaechen_vielecke#45 | messen.flaechen_vielecke / dreieck | 6 | Lea berechnet ein Dreieck mit g = 7 cm … | A |  |
| T:messen.flaechen_vielecke#89 | messen.flaechen_vielecke / trapez | 6 | Tim rechnet für ein Trapez (a = 9 cm, … | A |  |
| T:messen.volumen#209 | messen.volumen / verstehen | 6 | Jemand gibt das Volumen eines Würfels mit 3 cm … | B |  |
| T:messen.volumen#79 | messen.volumen / einheiten | 6 | Tom rechnet: 3,7 dm³ = 370 cm³. Was stimmt? | B |  |
| T:terme.potenzgesetze#103 | terme.potenzgesetze / potenz_begriff | 6 | Ein Kind rechnet 5³ = 15. Wie heißt das … | A |  |
| T:terme.potenzgesetze#51 | terme.potenzgesetze / negativer_exponent | 6 | Ein Kind rechnet 5⁻² = 1/10. Wie heißt der … | A |  |
| T:terme.potenzgesetze#67 | terme.potenzgesetze / fehler_finden | 6 | Ein Kind rechnet −4² = 16. Wie heißt das … | A |  |
| T:terme.potenzgesetze#71 | terme.potenzgesetze / fehler_finden | 6 | Ein Kind rechnet 3⁻² = −9. Wie heißt das … | A |  |
| T:terme.potenzgesetze#80 | terme.potenzgesetze / fehler_finden | 6 | Ein Kind rechnet (2/3)² = 4/3. Wie heißt das … | A |  |
| T:zahlen.potenzen_zehner#200 | zahlen.potenzen_zehner / zehnerpotenz | 6 | Lena rechnet: 10³ = 30, denn 10 · 3 … | B |  |
| T:zahlen.potenzen_zehner#213 | zahlen.potenzen_zehner / gross_wissenschaftlich | 6 | Tom rechnet: 3 · 10⁴ + 5 · 10⁴ … | B |  |
| T:zahlen.potenzen_zehner#223 | zahlen.potenzen_zehner / vorsilben_gross | 6 | Mia rechnet: 2,5 MW = 2 500 W. Was … | B |  |
| T:zahlen.potenzen_zehner#245 | zahlen.potenzen_zehner / klein_wissenschaftlich | 6 | Ein Kind schreibt: 0,00058 = 5,8 · 10⁻³. Was … | B |  |
| T:zahlen.potenzen_zehner#263 | zahlen.potenzen_zehner / vergleichen_pruefen | 6 | Ein Kind schreibt: 94 000 = 9,4 · 10⁻⁴. … | B |  |
| T:zahlen.potenzen_zehner#265 | zahlen.potenzen_zehner / vergleichen_pruefen | 6 | Ein Kind schreibt: 63 000 = 6,3 · 10³. … | B |  |
| T:zahlen.potenzen_zehner#267 | zahlen.potenzen_zehner / vergleichen_pruefen | 6 | Ein Kind schreibt: 520 000 = 5,2 · 10⁻⁵. … | B |  |
| T:abbildungen.determinanten2#118 | abbildungen.determinanten2 / dreieck | 7 (RS) | Jemand berechnet das Dreieck mit AB = (4 / … | B |  |
| T:abbildungen.determinanten2#35 | abbildungen.determinanten2 / det_berechnen | 7 (RS) | Jemand rechnet die Determinante von a = (5 / … | B |  |
| T:abbildungen.determinanten2#8 | abbildungen.determinanten2 / det_berechnen | 7 (RS) | Jemand rechnet die Determinante von a = (4 / … | B |  |
| T:abbildungen.kongruenz#181 | abbildungen.kongruenz / verschiebung | 7 | Jemand soll P(2 / 5) mit v = (−3 … | C |  |
| T:abbildungen.kongruenz#24 | abbildungen.kongruenz / achsenspiegelung | 7 | Jemand spiegelt P(4 / −3) an der x-Achse und … | B |  |
| T:abbildungen.kongruenz#362 | abbildungen.kongruenz / vektor_koordinaten | 7 | Lina rechnet den Vektor von A(4 / 2) nach … | B |  |
| T:abbildungen.kongruenz#415 | abbildungen.kongruenz / verketten | 7 | Ein Kind rechnet: (4 / −2) + (−1 / … | B |  |
| T:abbildungen.kongruenz#445 | abbildungen.kongruenz / mittelpunkt | 7 | Ein Kind berechnet den Mittelpunkt von A(−4 / 6) … | B |  |
| T:abbildungen.vektoren#152 | abbildungen.vektoren / addition | 7 (RS) | Jemand rechnet (3 / −2) + (−5 / 4) … | B |  |
| T:abbildungen.vektoren#18 | abbildungen.vektoren / vektor_bestimmen | 7 (RS) | Jemand rechnet für A(3 / −2) und B(1 / … | B |  |
| T:abbildungen.vektoren#70 | abbildungen.vektoren / bildpunkt | 7 (RS) | Jemand verschiebt P(3 / −2) mit v = (−4 … | B |  |
| R:G8-12 | bruch.prozent_grundwert / prozentsatz | 7 | Ein Preis fällt von 50 € auf 40 €. … | A |  |
| T:bruch.prozent_grundwert#179 | bruch.prozent_grundwert / faktor | 7 | Jemand sagt: „Eine Abnahme um 6 % bedeutet den … | C |  |
| T:bruch.prozent_grundwert#193 | bruch.prozent_grundwert / vermehrt | 7 | Jemand rechnet für „200 € plus 15 %“: 200 … | B |  |
| T:bruch.prozent_grundwert#199 | bruch.prozent_grundwert / vermindert | 7 | Tom soll den Preis einer Jacke für 240 € … | B |  |
| T:daten.boxplot#18 | daten.boxplot / median | 7 | Werte: 8; 3; 12; 5; 9. Jemand sagt: „Der … | C |  |
| T:daten.boxplot#28 | daten.boxplot / median | 7 | Jemand sagt: „Der Median von 5, 8, 10, 16 … | C |  |
| T:daten.boxplot#79 | daten.boxplot / kennwerte | 7 | Ein Kind sagt: „Die Spannweite von 12, 5, 9, … | A |  |
| T:geometrie.konstruktion#226 | geometrie.konstruktion / vierecke_konstruieren | 7 | Jan sagt: „Im Drachenviereck sind alle vier Seiten gleich … | C |  |
| T:geometrie.konstruktion#95 | geometrie.konstruktion / vierecke | 7 | Jemand sagt: „Ein Viereck mit vier gleich langen Seiten … | C |  |
| T:geometrie.kreis#142 | geometrie.kreis / tangente | 7 | Jemand zeichnet die Tangente im Punkt B so, dass … | B |  |
| T:geometrie.kreis#179 | geometrie.kreis / lage | 7 | Jemand sagt: „Der Kreis hat r = 4 cm, … | C |  |
| T:geometrie.kreis#211 | geometrie.kreis / umkreis_inkreis | 7 | Jemand konstruiert den Inkreismittelpunkt als Schnittpunkt der Mittelsenkrechten. Was … | C |  |
| R:GE4-15 | geometrie.winkelsaetze / aussenwinkel | 7 | In einem Dreieck ist der Außenwinkel bei C 130° … | A |  |
| T:geometrie.winkelsaetze#11 | geometrie.winkelsaetze / scheitel_neben | 7 | Jemand sagt: „Zwei Geraden schneiden sich, ein Winkel ist … | C |  |
| T:geometrie.winkelsaetze#120 | geometrie.winkelsaetze / innenwinkelsumme | 7 | Jemand sagt: „In einem rechtwinkligen Dreieck ist α = … | C |  |
| T:geometrie.winkelsaetze#129 | geometrie.winkelsaetze / innenwinkelsumme | 7 | Jemand sagt: „Ein Dreieck hat die Winkel 28°, 58° … | C |  |
| T:geometrie.winkelsaetze#60 | geometrie.winkelsaetze / stufen_wechsel | 7 | Jemand sagt: „Stufenwinkel sind immer gleich groß.“ Was stimmt? | C |  |
| T:gleichungen.linear#185 | gleichungen.linear / umformen | 7 | Jemand löst 7x − 4 = 3x + 8 … | B |  |
| T:gleichungen.linear#239 | gleichungen.linear / umformen | 7 | Jemand löst 5x + 12 = −3 so: „/ … | B |  |
| T:gleichungen.linear#65 | gleichungen.linear / umformen | 7 | Jemand löst 8 − 2(x − 3) = 4 … | B |  |
| T:groessen.verhaeltnisse#32 | groessen.verhaeltnisse / kuerzen | MYP2 | Jemand kürzt 24 : 36 zu 4 : 6 … | B |  |
| T:terme.aufstellen#12 | terme.aufstellen / struktur | 7 | Mit der Formel =C2+C3/2 soll der Mittelwert der Zahlen … | B |  |
| T:terme.aufstellen#121 | terme.aufstellen / deuten | 7 | Jemand übersetzt „das Doppelte der Summe aus x und … | C |  |
| T:terme.aufstellen#127 | terme.aufstellen / deuten | 7 | Jemand übersetzt „das Doppelte von x, vermehrt um 2“ … | C |  |
| T:terme.aufstellen#162 | terme.aufstellen / termwert | 7 | Lea setzt x = −3 in x² + 2 … | B |  |
| T:terme.aufstellen#172 | terme.aufstellen / uebersetzen | 7 | Jemand übersetzt „die Hälfte der Summe aus x und … | C |  |
| T:terme.aufstellen#187 | terme.aufstellen / sachsituation | 7 | Ein Verleih verlangt 4 € Grundgebühr und 2,50 € … | B |  |
| T:terme.aufstellen#201 | terme.aufstellen / muster | 7 | Eine Folge hat 5, 9, 13, 17 Plättchen. Jemand … | B |  |
| T:terme.potenzgesetze_natuerlich#114 | terme.potenzgesetze_natuerlich / geteilt_gleiche_basis | 7 | Ein Kind rechnet 10⁶ : 10² = 10³. Wie … | A |  |
| T:terme.potenzgesetze_natuerlich#124 | terme.potenzgesetze_natuerlich / geteilt_gleiche_basis | 7 | Ein Kind rechnet: 3⁹ : 3³ = 3³. Welcher … | B |  |
| T:terme.potenzgesetze_natuerlich#136 | terme.potenzgesetze_natuerlich / geteilt_gleiche_basis | 7 | Ein Kind rechnet: 5⁶ : 5² = 5³. Was … | B |  |
| T:terme.potenzgesetze_natuerlich#17 | terme.potenzgesetze_natuerlich / mal_gleiche_basis | 7 | Ein Kind rechnet a³ · a⁴ = a¹². Wie … | A |  |
| T:terme.potenzgesetze_natuerlich#174 | terme.potenzgesetze_natuerlich / anwenden | 7 | Ein Kind rechnet 2⁴ · 2³ = 4⁷. Das … | A |  |
| T:terme.potenzgesetze_natuerlich#200 | terme.potenzgesetze_natuerlich / potenz_von_potenz | 7 | Ein Kind rechnet (x⁴)³ = x⁷. Richtig ist xᵏ. … | A |  |
| T:terme.potenzgesetze_natuerlich#208 | terme.potenzgesetze_natuerlich / potenz_von_potenz | 7 | Ein Kind rechnet (3²)³ = 9⁶. Was ist falsch? | B |  |
| T:terme.potenzgesetze_natuerlich#24 | terme.potenzgesetze_natuerlich / mal_gleiche_basis | 7 | Ein Kind rechnet: 3³ · 3³ = 9⁶. Welcher … | B |  |
| T:terme.potenzgesetze_natuerlich#43 | terme.potenzgesetze_natuerlich / mal_gleiche_basis | 7 | Ein Kind rechnet 2³ · 2⁴ · 2 = … | A |  |
| T:terme.potenzgesetze_natuerlich#67 | terme.potenzgesetze_natuerlich / gleicher_exponent | 7 | Ein Kind rechnet 2³ · 3³ = 6⁹. Richtig … | A |  |
| T:terme.potenzgesetze_natuerlich#73 | terme.potenzgesetze_natuerlich / gleicher_exponent | 7 | Ein Kind rechnet: 2³ · 5³ = 10⁶. Was … | B |  |
| T:terme.potenzgesetze_natuerlich#88 | terme.potenzgesetze_natuerlich / gleicher_exponent | 7 | Ein Kind rechnet: 2⁴ · 5⁴ = 10⁸. Was … | B |  |
| T:terme.umformen#104 | terme.umformen / ausmultiplizieren | 7 | Jemand rechnet: x(x + 4) = x² + 4. … | B |  |
| T:terme.umformen#130 | terme.umformen / ausmultiplizieren | 7 | Jemand rechnet: −3(2x − 4) = −6x − 12. … | B |  |
| T:terme.umformen#166 | terme.umformen / summe_mal_summe | 7 | Jemand rechnet: (x + 7)(x + 2) = x² … | B |  |
| T:terme.umformen#252 | terme.umformen / binomisch | 7 | Jemand rechnet: (x + 6)² = x² + 36. … | B |  |
| T:terme.umformen#27 | terme.umformen / zusammenfassen | 7 | Jemand fasst 5x² + 3x zu 8x³ zusammen. Was … | B |  |
| T:terme.umformen#6 | terme.umformen / zusammenfassen | 7 | Jemand rechnet: 3x + 9y = 12xy. Was stimmt? | B |  |
| T:terme.umformen#60 | terme.umformen / produkte | 7 | Jemand rechnet: 9x · 2x = 18x. Was stimmt? | B |  |
| T:terme.umformen#96 | terme.umformen / minusklammer | 7 | Jemand rechnet: 7x − (3x − 5) = 4x … | B |  |
| T:funktionen.gebrochen#124 | funktionen.gebrochen / achsenpunkte | 8 | Für die Temperatur eines Tees gilt vereinfacht T(t) = … | B |  |
| T:funktionen.gebrochen#230 | funktionen.gebrochen / asymptoten | 8 | Jemand gibt für f(x) = 3/(x − 2) + … | B |  |
| T:funktionen.gebrochen#94 | funktionen.gebrochen / achsenpunkte | 8 | Für die Nullstelle von f(x) = 4/(x − 1) … | B |  |
| R:F1-12 | funktionen.grundbegriffe / punkt_graph | 8 | Liegt P(−2 / 7) auf dem Graphen von f(x) … | B |  |
| T:funktionen.grundbegriffe#159 | funktionen.grundbegriffe / stelle | 8 | Für f(x) = 4x − 6 soll man die … | B |  |
| T:funktionen.grundbegriffe#204 | funktionen.grundbegriffe / wertetabelle | 8 | In der Tabelle zu f(x) = x² steht (−3 … | C |  |
| T:funktionen.grundbegriffe#250 | funktionen.grundbegriffe / graph_lesen | 8 | Jemand liest „f(2) = 5“ ab, weil der Graph … | B |  |
| T:funktionen.grundbegriffe#338 | funktionen.grundbegriffe / punkt_graph | 8 | Für die Kosten gilt f(x) = 12 + 4x. … | B |  |
| T:funktionen.grundbegriffe#353 | funktionen.grundbegriffe / sachzusammenhang | 8 | Für „5 € Grundgebühr und 2 € je Stunde“ … | B |  |
| T:funktionen.grundbegriffe#56 | funktionen.grundbegriffe / mengen | 8 | Für f(x) = 2x mit D = {1; 2; … | B |  |
| R:F2-15 | funktionen.linear / zwei_punkte | 8 | P(−2 / 5) und Q(2 / −3) liegen auf … | A |  |
| T:funktionen.linear#164 | funktionen.linear / aufstellen | 8 | Gerade mit m = 2 durch P(3 / 1): … | B |  |
| T:funktionen.linear#209 | funktionen.linear / schnittpunkte | 8 | Für y = 2x + 1 und y = … | B |  |
| T:funktionen.linear#255 | funktionen.linear / lage | 8 | Jemand sagt: „y = 2x + 1 und y … | C |  |
| T:funktionen.linear#276 | funktionen.linear / deuten | 8 | Für K(x) = 0,09x + 10 (x Minuten, K … | C |  |
| T:funktionen.linear#320 | funktionen.linear / graph_ablesen | 8 | Jemand zeichnet y = −2x + 1: Start bei … | B |  |
| T:funktionen.linear#35 | funktionen.linear / ablesen | 8 | Jemand liest bei y = 3 − 2x die … | B |  |
| T:funktionen.linear#362 | funktionen.linear / einsetzen | 8 | Jemand schreibt für die Schar y = −2x + … | B |  |
| T:funktionen.linear#48 | funktionen.linear / zwei_punkte | 8 | Jemand rechnet für P(0 / 3), Q(6 / −9): … | B |  |
| T:funktionen.linear#53 | funktionen.linear / zwei_punkte | 8 | Jemand rechnet für P(−3 / −3), Q(1 / −11): … | B |  |
| T:funktionen.linear#76 | funktionen.linear / zwei_punkte | 8 | Tom rechnet die Steigung der Geraden durch A(2 / … | B |  |
| T:funktionen.scharen#219 | funktionen.scharen / sachaufgabe | 8 (RS) | Bei 5 € Grundgebühr und 3 € pro Stunde … | B |  |
| T:funktionen.scharen#35 | funktionen.scharen / einsetzen | 8 (RS) | Jemand schreibt für die Schar y = −2x + … | B |  |
| B:BB3-07 | gleichungen.bruch / definitionsmenge | 8 | Eine Klasse mietet einen Bus für 240 €. Dazu … | B |  |
| B:BB3-19 | gleichungen.bruch / graphisch | 8 | Für eine Fahrt von 120 km mit v km/h … | B |  |
| T:gleichungen.bruch#141 | gleichungen.bruch / ueber_kreuz | 8 | Für zwei Boote gilt 24/(v − 2) = 36/(v … | B | nein_ersetzt |
| T:gleichungen.bruch#183 | gleichungen.bruch / hauptnenner | 8 | Jemand multipliziert 2/x + 1 = 5/x mit x … | B |  |
| T:gleichungen.bruch#252 | gleichungen.bruch / verhaeltnis | 8 | Jemand löst x : 4 = 6 : 8 … | B |  |
| T:gleichungen.bruch#277 | gleichungen.bruch / verhaeltnis | 8 | Beton wird aus Zement und Kies im Verhältnis 1 … | C |  |
| T:gleichungen.bruch#322 | gleichungen.bruch / graphisch | 8 | Für die Fahrzeit gilt t(v) = 120/v. Jemand liest … | B | nein_ersetzt |
| T:gleichungen.bruch#44 | gleichungen.bruch / definitionsmenge | 8 | Für die Kosten pro Kind gilt (240 + 4x)/x … | C | nein_ersetzt |
| T:gleichungen.bruch#57 | gleichungen.bruch / ein_bruch | 8 | Jemand löst 8/(x − 2) = 4 so: 8 … | B |  |
| T:gleichungen.bruch#94 | gleichungen.bruch / ein_bruch | 8 | Ein Auto fährt eine Strecke in 3/4 Stunden mit … | B |  |
| B:BB5-03 | gleichungen.formeln / ein_schritt | 8 | Ein Rechteck hat A = 20 cm² und a … | B |  |
| B:BB7-05 | gleichungen.formeln / ein_schritt | 8 | An einem Widerstand R = 3 Ω (Ohm) liegt … | B |  |
| B:BB7-07 | gleichungen.formeln / ein_schritt | 8 | An einem Widerstand R = 10 Ω (Ohm) liegt … | B |  |
| T:gleichungen.formeln#153 | gleichungen.formeln / einsetzen | 8 | Für 120 km bei 80 km/h rechnet jemand t … | B |  |
| T:gleichungen.formeln#183 | gleichungen.formeln / geometrie | 8 | Ein Dreieck hat A = 24 cm² und g … | B |  |
| T:gleichungen.formeln#2 | gleichungen.formeln / ein_schritt | 8 | Ein Rechteck hat A = 20 cm² und a … | B | nein_ersetzt |
| T:gleichungen.formeln#27 | gleichungen.formeln / ein_schritt | 8 | An einem Widerstand R = 10 Ω liegt die … | B | nein_ersetzt |
| T:gleichungen.formeln#5 | gleichungen.formeln / ein_schritt | 8 | An einem Widerstand R = 3 Ω liegt U … | B | nein_ersetzt |
| T:gleichungen.formeln#65 | gleichungen.formeln / zwei_schritte | 8 | Jemand stellt K = G + n · p … | B |  |
| T:gleichungen.lgs2#164 | gleichungen.lgs2 / gleichsetzen | 8 | Jemand setzt y = 2x + 4 und y … | B |  |
| T:gleichungen.lgs2#183 | gleichungen.lgs2 / addition | 8 | Jemand addiert I: 2x + y = 7 und … | B |  |
| T:gleichungen.lgs2#329 | gleichungen.lgs2 / sachaufgabe | 8 | Für „Ein Heft kostet 2 € mehr als ein … | B |  |
| T:gleichungen.lgs2#351 | gleichungen.lgs2 / sachaufgabe | 8 | In einer Kasse liegen 25 Münzen, nur 1-€- und … | C |  |
| T:gleichungen.lgs2#37 | gleichungen.lgs2 / pruefen | 8 | Jemand prüft (3 / 1) für I: x + … | B |  |
| T:gleichungen.lgs2#49 | gleichungen.lgs2 / grafisch | 8 | Gegeben: I: y = −2x − 3 II: y … | B |  |
| T:gleichungen.lgs2#76 | gleichungen.lgs2 / grafisch | 8 | Gegeben: I: y = 3x − 1 II: y … | B |  |
| T:gleichungen.lgs2#88 | gleichungen.lgs2 / einsetzen | 8 | Ben setzt I: y = 2x + 1 in … | B |  |
| T:gleichungen.ungleichungen#178 | gleichungen.ungleichungen / intervall | 8 | Jemand schreibt für −1 ≤ x < 4 das … | B |  |
| T:gleichungen.ungleichungen#215 | gleichungen.ungleichungen / pruefen | 8 | Jemand löst −4x + 2 > −2 so: − … | B |  |
| T:gleichungen.ungleichungen#37 | gleichungen.ungleichungen / umformen | 8 | Ben löst 2x + 6 > 10 so: 2x … | B |  |
| T:gleichungen.ungleichungen#56 | gleichungen.ungleichungen / umdrehen | 8 | Mia löst 3 − 5x < 18 so: −5x … | B |  |
| T:groessen.indirekt#72 | groessen.indirekt / erkennen | 8 | Indirekt proportional: 4 Personen brauchen 6 Stunden. Jemand rechnet … | B |  |
| T:groessen.indirekt#81 | groessen.indirekt / erkennen | 8 | In der Tabelle einer indirekten Proportionalität hat sich ein … | C |  |
| T:groessen.indirekt#91 | groessen.indirekt / erkennen | 8 | In der Tabelle einer indirekten Proportionalität hat sich ein … | C |  |
| T:messen.koerper_darstellung#122 | messen.koerper_darstellung / zylinder | 8 | Für das Etikett einer Dose mit 8 cm Durchmesser … | B |  |
| T:messen.koerper_darstellung#213 | messen.koerper_darstellung / ansichten | 8 | Jemand zeichnet als Vorderansicht einer stehenden Dose einen Kreis. … | B |  |
| T:messen.koerper_darstellung#96 | messen.koerper_darstellung / zylinder | 8 | Jemand berechnet die Mantelfläche eines Zylinders mit d = … | B |  |
| T:messen.kreisberechnung#111 | messen.kreisberechnung / exakt | 8 | Ein Brunnen hat einen runden Rand mit 2 m … | B |  |
| T:messen.kreisberechnung#117 | messen.kreisberechnung / verstehen | 8 | Ein Kreis hat r = 9 cm. Jemand rechnet … | B |  |
| T:messen.kreisberechnung#126 | messen.kreisberechnung / verstehen | 8 | Ein Kreis hat r = 7 cm. Jemand rechnet … | B |  |
| T:messen.kreisberechnung#192 | messen.kreisberechnung / sektor | 8 | Für einen Ausschnitt mit α = 90° und r … | B |  |
| T:messen.kreisberechnung#66 | messen.kreisberechnung / flaeche | 8 | Für einen Kreis mit d = 10 cm rechnet … | B |  |
| T:messen.kreisberechnung#81 | messen.kreisberechnung / exakt | 8 | Lea rechnet für einen Kreis mit d = 10 … | A |  |
| T:messen.prisma_zylinder#128 | messen.prisma_zylinder / zylinder_volumen | 8 | Für r = 3 cm und h = 10 … | B |  |
| T:messen.prisma_zylinder#139 | messen.prisma_zylinder / zylinder_volumen | 8 | Für d = 10 cm und h = 4 … | B |  |
| T:messen.prisma_zylinder#16 | messen.prisma_zylinder / prisma_volumen | 8 | Ein Dreiecksprisma (g = 10 cm, Dreieckshöhe 3 cm, … | B |  |
| T:messen.prisma_zylinder#178 | messen.prisma_zylinder / zylinder_oberflaeche | 8 | Jemand berechnet die Oberfläche eines Zylinders (r = 2 … | B |  |
| T:messen.prisma_zylinder#233 | messen.prisma_zylinder / verstehen | 8 | Nina rechnet den Mantel eines Zylinders (d = 8 … | B |  |
| T:messen.prisma_zylinder#243 | messen.prisma_zylinder / verstehen | 8 | Nina rechnet den Mantel eines Zylinders (d = 10 … | B |  |
| T:messen.prisma_zylinder#99 | messen.prisma_zylinder / prisma_umstellen | 8 | Ein Prisma hat 72 cm³ und G = 9 … | B |  |
| T:stochastik.grundbegriffe#202 | stochastik.grundbegriffe / gegenereignis | 8 | Jemand sagt: Das Gegenereignis von „mindestens eine Sechs“ ist … | C |  |
| B:BB3-24 | terme.bruchterme / definitionsmenge | 8 | Eine Klasse mietet einen Bus für 240 €, dazu … | C |  |
| B:BB3-25 | terme.bruchterme / termwert | 8 | Eine Klasse mietet einen Bus für 36 €, dazu … | B |  |
| B:BB3-38 | terme.bruchterme / addieren | 8 | Beide Pumpen pumpen gleichmäßig. Pumpe A leert ein Becken … | B |  |
| B:BB3-43 | terme.bruchterme / multiplizieren | 8 | Ein Kanister mit x Litern Saft kostet 4 €. … | B |  |
| T:terme.bruchterme#137 | terme.bruchterme / kuerzen | 8 | Kosten von (4x + 8) € werden auf 4 … | B |  |
| T:terme.bruchterme#178 | terme.bruchterme / erweitern | 8 | Jemand erweitert 2/(x + 3) mit x und schreibt … | B |  |
| T:terme.bruchterme#230 | terme.bruchterme / addieren | 8 | Zwei Pumpen schaffen pro Stunde 1/x und 1/(2x) eines … | B | nein_ersetzt |
| T:terme.bruchterme#276 | terme.bruchterme / multiplizieren | 8 | Ein Saft kostet 4/x Euro pro Liter, man kauft … | B | nein_ersetzt |
| T:terme.bruchterme#290 | terme.bruchterme / fehler_finden | 8 | Tim rechnet: 2/x − (x − 1)/x = (2 … | B |  |
| T:terme.bruchterme#41 | terme.bruchterme / definitionsmenge | 8 | Pro Kind kostet ein Ausflug (240 + 4x)/x Euro. … | C | nein_ersetzt |
| T:terme.bruchterme#52 | terme.bruchterme / termwert | 8 | Für T(x) = (x + 6)/(x − 2) rechnet … | B |  |
| T:terme.bruchterme#90 | terme.bruchterme / termwert | 8 | Der Durchschnittspreis ist (36 + 2x)/x Euro. Jemand rechnet … | B | nein_ersetzt |
| T:terme.potenzgesetze_ganzzahlig#119 | terme.potenzgesetze_ganzzahlig / terme_vereinfachen | 8 | Ein Kind schreibt 3x⁻⁴ = 1/(3x⁴). Was ist falsch? | B |  |
| T:terme.potenzgesetze_ganzzahlig#126 | terme.potenzgesetze_ganzzahlig / terme_vereinfachen | 8 | Ein Kind vereinfacht 8a² : (2a⁻³) zu 4a⁻¹. Wie … | A |  |
| T:terme.potenzgesetze_ganzzahlig#147 | terme.potenzgesetze_ganzzahlig / fehler_ganz | 8 | Ein Kind rechnet: 2⁻¹ + 2⁻¹ = 2⁻². Welcher … | B |  |
| T:terme.potenzgesetze_ganzzahlig#152 | terme.potenzgesetze_ganzzahlig / fehler_ganz | 8 | Ein Kind setzt x = 2 in 3x⁻² ein … | A |  |
| T:terme.potenzgesetze_ganzzahlig#159 | terme.potenzgesetze_ganzzahlig / fehler_ganz | 8 | Ein Kind rechnet: (−2)⁻² = −1/4. Was ist falsch? | B |  |
| T:terme.potenzgesetze_ganzzahlig#16 | terme.potenzgesetze_ganzzahlig / warum_gilt | 8 | Ein Kind sagt: „Das Muster 2², 2¹, 2⁰, 2⁻¹ … | C |  |
| T:terme.potenzgesetze_ganzzahlig#49 | terme.potenzgesetze_ganzzahlig / gleiche_basis_ganz | 8 | Ein Kind rechnet a⁶ : a⁻² = a⁴. Richtig … | A |  |
| T:terme.potenzgesetze_ganzzahlig#57 | terme.potenzgesetze_ganzzahlig / gleiche_basis_ganz | 8 | Ein Kind rechnet 5⁻² · 5⁻³ = 5⁶. Welcher … | B |  |
| T:terme.potenzgesetze_ganzzahlig#8 | terme.potenzgesetze_ganzzahlig / warum_gilt | 8 | Ein Kind rechnet 10² · 10⁻⁵ = 10⁻¹⁰. Richtig … | A |  |
| T:terme.potenzgesetze_ganzzahlig#89 | terme.potenzgesetze_ganzzahlig / exponent_und_potenz | 8 | Ein Kind rechnet (x⁻³)² = x⁻¹. Richtig ist xᵏ. … | A |  |
| T:terme.potenzgesetze_ganzzahlig#96 | terme.potenzgesetze_ganzzahlig / exponent_und_potenz | 8 | Ein Kind rechnet 2⁻² · 3⁻² = 6⁻⁴. Was … | B |  |
| T:terme.quadratische_extreme#112 | terme.quadratische_extreme / extremwert | 8 (RS) | Jemand liest bei T(x) = (x + 3)² − … | B |  |
| T:terme.quadratische_extreme#151 | terme.quadratische_extreme / mit_faktor | 8 (RS) | Jemand bestimmt für T(x) = −2x² + 8x + … | C |  |
| T:terme.quadratische_extreme#19 | terme.quadratische_extreme / ergaenzen | 8 (RS) | Jemand schreibt: x² + 6x + 6 = (x … | B |  |
| T:terme.quadratische_extreme#48 | terme.quadratische_extreme / scheitelform | 8 (RS) | Jemand formt um: x² − 10x + 7 = … | B |  |
| T:terme.quadratische_extreme#5 | terme.quadratische_extreme / ergaenzen | 8 (RS) | Jemand schreibt: x² + 16x + 16 = (x … | B |  |
| T:terme.quadratische_extreme#73 | terme.quadratische_extreme / scheitelform | 8 (RS) | Jemand formt x² + 8x + 3 um zu … | B |  |
| B:BB4-13 | zahlen.intervalle / schreiben | 8 | Jemand schreibt −9 ≤ x ≤ 6 als ]−9; … | B |  |
| T:zahlen.intervalle#127 | zahlen.intervalle / enthalten | 8 | Jemand zählt die ganzen Zahlen in ]−2; 3[ so: … | B |  |
| T:zahlen.intervalle#174 | zahlen.intervalle / beurteilen | 8 | Jemand sagt: „−2,5 liegt in [−2; 3], weil −2,5 … | C |  |
| T:zahlen.intervalle#37 | zahlen.intervalle / lesen | 8 | Jemand liest ]−3; 2] als „alle Zahlen von −3 … | B |  |
| T:zahlen.intervalle#57 | zahlen.intervalle / schreiben | 8 | Jemand schreibt −9 ≤ x ≤ 6 als ]−9; … | B | nein_ersetzt |
| T:abbildungen.aehnlichkeit#168 | abbildungen.aehnlichkeit / strahlensatz2 | 9 | Es gilt AB ∥ A'B'. Jemand rechnet AB : … | B |  |
| T:abbildungen.aehnlichkeit#238 | abbildungen.aehnlichkeit / flaeche_volumen | 9 | Jemand sagt: „Verdoppelt man alle Seiten eines Rechtecks, verdoppelt … | C |  |
| T:abbildungen.aehnlichkeit#280 | abbildungen.aehnlichkeit / anwendung | 9 | Stab 2 m, Stabschatten 3 m, Baumschatten 18 m. … | B |  |
| T:abbildungen.aehnlichkeit#77 | abbildungen.aehnlichkeit / schwerpunkt | 9 | Jemand berechnet den Schwerpunkt von A(0 / 0), B(4 … | B |  |
| T:funktionen.folgen#104 | funktionen.folgen / arithmetisch | MYP4 | a₁ = 5, d = 3. Jemand rechnet a₁₀ … | B |  |
| T:funktionen.folgen#140 | funktionen.folgen / geometrisch | MYP4 | a₁ = 2, q = 3. Jemand rechnet a₄ … | B |  |
| T:funktionen.folgen#148 | funktionen.folgen / erkennen | MYP4 | Geometrische Folge mit a₁ = 4, q = 3. … | B |  |
| T:funktionen.folgen#178 | funktionen.folgen / erkennen | MYP4 | Geometrische Folge mit a₁ = 5, q = 2. … | B |  |
| T:funktionen.folgen#32 | funktionen.folgen / explizit | MYP4 | Jemand berechnet für aₙ = 2n² das Glied a₃ … | B |  |
| T:funktionen.folgen#69 | funktionen.folgen / rekursiv | MYP4 | a₁ = 2, aₙ₊₁ = 3 · aₙ − … | B |  |
| T:funktionen.potenz#160 | funktionen.potenz / parameter | 9 | Jemand bestimmt a bei y = a · x³ … | C |  |
| T:funktionen.potenz#199 | funktionen.potenz / negativ | 9 | Jemand rechnet 4⁻² = −16. Was stimmt? | B |  |
| T:funktionen.potenz#32 | funktionen.potenz / werte | 9 | f(x) = −x⁴. Jemand rechnet f(−2) = (−(−2))⁴ = … | B |  |
| T:funktionen.potenz#357 | funktionen.potenz / spiegeln | 9 | Jemand spiegelt P(3 / −5) für die Umkehrfunktion zu … | B |  |
| T:funktionen.quadratisch#137 | funktionen.quadratisch / nullstellen | 9 | Jemand liest bei y = (x − 3)(x + … | B |  |
| T:funktionen.quadratisch#193 | funktionen.quadratisch / punkte | 9 | Jemand rechnet für f(x) = −x² + 2 so: … | B |  |
| T:funktionen.quadratisch#236 | funktionen.quadratisch / bestimmen | 9 | Jemand setzt für den Scheitel S(3 / 2) an: … | B |  |
| T:funktionen.quadratisch#292 | funktionen.quadratisch / schnittpunkte | 9 | Jemand setzt y = x² + 2x und y … | B |  |
| T:funktionen.quadratisch#34 | funktionen.quadratisch / scheitel | 9 | Jemand liest bei y = 2(x − 1)² + … | B |  |
| T:funktionen.quadratisch#73 | funktionen.quadratisch / parameter | 9 | Jemand liest bei y = (x + 7)² + … | B |  |
| T:funktionen.quadratisch#93 | funktionen.quadratisch / umformen | 9 | Jemand rechnet: y = x² + 8x + 10 … | B |  |
| T:funktionen.transformation#160 | funktionen.transformation / kombiniert | 9 (RS) | Jemand liest bei y = −0,5(x + 4)² − … | B |  |
| T:funktionen.transformation#168 | funktionen.transformation / kombiniert | 9 (RS) | Jemand liest bei y = −2(x + 2)² + … | B |  |
| T:funktionen.transformation#22 | funktionen.transformation / nach_oben | 9 (RS) | Jemand sagt: „y = x² − 4 ist die … | C |  |
| T:funktionen.transformation#56 | funktionen.transformation / nach_rechts | 9 (RS) | Jemand sagt: „y = (x + 5)² ist die … | C |  |
| T:gleichungen.lgs3#168 | gleichungen.lgs3 / loesen | 9 | Jemand berechnet bei (I) x + 2y + z … | B |  |
| T:gleichungen.lgs3#212 | gleichungen.lgs3 / parabel | 9 | Jemand setzt den Punkt (−2 / 5) in y … | B |  |
| T:gleichungen.lgs3#256 | gleichungen.lgs3 / sachaufgabe | 9 | Jemand übersetzt „Die zweite Zahl y ist doppelt so … | C |  |
| T:gleichungen.lgs3#36 | gleichungen.lgs3 / pruefen | 9 | Jemand prüft (1 / 1 / 1) für (I) … | B |  |
| T:gleichungen.lgs3#76 | gleichungen.lgs3 / stufenform | 9 | Jemand löst (I) x + y + z = … | B |  |
| T:gleichungen.potenz#157 | gleichungen.potenz / umformen | 9 | Jemand löst 2x³ + 7 = 61 so: x³ … | B |  |
| T:gleichungen.potenz#245 | gleichungen.potenz / sachaufgabe | 9 | Jemand berechnet die Kante eines Würfels mit 27 dm³ … | B |  |
| T:gleichungen.potenz#5 | gleichungen.potenz / gerade | 9 | Jemand löst x⁴ = 256 mit x = 4. … | B |  |
| T:gleichungen.potenz#77 | gleichungen.potenz / ungerade | 9 | Jemand löst x³ = −27 mit x = ±3. … | B |  |
| T:gleichungen.quadratisch#12 | gleichungen.quadratisch / reinquadratisch | 9 | Jemand löst 5x² = 320 so: x = ±√320. … | B |  |
| T:gleichungen.quadratisch#160 | gleichungen.quadratisch / ergaenzung | 9 | Jemand ergänzt x² + 10x = 11 zu x² … | C |  |
| T:gleichungen.quadratisch#203 | gleichungen.quadratisch / loesungsformel | 9 | Jemand rechnet bei x² − 4x − 5 = … | B |  |
| T:gleichungen.quadratisch#34 | gleichungen.quadratisch / reinquadratisch | 9 | Jemand löst (x + 9)² = 4 so: x … | B |  |
| T:gleichungen.quadratisch#5 | gleichungen.quadratisch / reinquadratisch | 9 | Jemand löst 5x² = 5 so: x = ±√5. … | B |  |
| T:gleichungen.reinquadratisch#117 | gleichungen.reinquadratisch / umformen | 9 (RS) | Jemand löst x² − 9 = 16 so: „x … | B |  |
| T:gleichungen.reinquadratisch#143 | gleichungen.reinquadratisch / gerundet | 9 (RS) | Jemand rundet √19 ≈ 4,358 auf eine Dezimale zu … | B |  |
| T:gleichungen.reinquadratisch#192 | gleichungen.reinquadratisch / klammer | 9 (RS) | Jemand löst (x − 6)² = 4 so: x … | B |  |
| T:gleichungen.reinquadratisch#31 | gleichungen.reinquadratisch / schaetzen | 9 (RS) | Jemand schätzt √233 ≈ 116,5. Was stimmt? | C |  |
| T:gleichungen.reinquadratisch#46 | gleichungen.reinquadratisch / grundform | 9 (RS) | Jemand löst x² = 25 so: x = 5. … | B |  |
| T:gleichungen.reinquadratisch#7 | gleichungen.reinquadratisch / schaetzen | 9 (RS) | Jemand schätzt √108 ≈ 54. Was stimmt? | C |  |
| T:gleichungen.reinquadratisch#72 | gleichungen.reinquadratisch / grundform | 9 (RS) | Jemand löst x² = 16 so: x = 4. … | B |  |
| T:gleichungen.reinquadratisch#89 | gleichungen.reinquadratisch / umformen | 9 (RS) | Jemand löst 3x² = 48 so: x = ±√48. … | B |  |
| T:gleichungen.trig#137 | gleichungen.trig / anzahl | 9 | Jemand gibt für sin x = −1 im Bereich … | B |  |
| T:gleichungen.trig#141 | gleichungen.trig / anzahl | 9 | Jemand gibt für cos x = 1 im Bereich … | B |  |
| T:gleichungen.trig#199 | gleichungen.trig / umformen | 9 | Jemand löst 3 sin x + 2 = 5 … | B |  |
| T:gleichungen.wurzel#183 | gleichungen.wurzel / zwei_seiten | 9 (RS) | Jemand löst √(x + 5) = x − 1 … | B |  |
| T:gleichungen.wurzel#223 | gleichungen.wurzel / sachaufgabe | 9 (RS) | Jemand rechnet bei t = √(h : 5) und … | B |  |
| T:gleichungen.wurzel#34 | gleichungen.wurzel / definitionsmenge | 9 (RS) | Jemand bestimmt für √(2x − 8) die Definitionsmenge D … | C |  |
| T:gleichungen.wurzel#46 | gleichungen.wurzel / quadrieren | 9 (RS) | Jemand löst √(4x + 76) = 4 so: 4x … | B |  |
| T:gleichungen.wurzel#57 | gleichungen.wurzel / quadrieren | 9 (RS) | Jemand löst √(5x + 50) = 10 so: 5x … | B |  |
| T:gleichungen.wurzel#86 | gleichungen.wurzel / isolieren | 9 (RS) | Jemand quadriert √(x + 3) + 10 = 13 … | B |  |
| T:gleichungen.wurzel#96 | gleichungen.wurzel / isolieren | 9 (RS) | Jemand quadriert √(x − 2) − 11 = 29 … | B |  |
| T:sonder.graphentheorie#70 | sonder.graphentheorie / euler | MYP4 | Jemand sagt: „Mein Graph hat 4 Knoten mit ungeradem … | B |  |
| T:stochastik.bedingt#103 | stochastik.bedingt / baum | MYP4 | Bei 3 roten und 2 blauen Kugeln rechnet jemand … | B |  |
| T:stochastik.bedingt#31 | stochastik.bedingt / tafel | MYP4 | 50 Kinder fahren Rad, 20 davon tragen eine Brille; … | B |  |
| T:stochastik.bedingt#68 | stochastik.bedingt / formel | MYP4 | P(B) = 0,5, P(A ∩ B) = 0,1. Tim … | B |  |
| T:stochastik.verknuepft#204 | stochastik.verknuepft / verstehen | 9 | P(A) = 0,5, P(B) = 0,4, P(A ∩ B) … | B |  |
| T:stochastik.verknuepft#212 | stochastik.verknuepft / verstehen | 9 | P(A) = 0,4, P(B) = 0,6, P(A ∩ B) … | B |  |
| T:stochastik.verknuepft#267 | stochastik.verknuepft / elemente | 9 | Jemand schreibt für A = die Teiler von 9: … | B |  |
| T:stochastik.verknuepft#303 | stochastik.verknuepft / schnitt | 9 | Jemand bestimmt für A = {2; 4; 6; 8} … | C |  |
| T:stochastik.verknuepft#35 | stochastik.verknuepft / verknuepfen | 9 | Jemand sagt: „A ∪ B heißt: A und B … | C |  |
| T:stochastik.verknuepft#362 | stochastik.verknuepft / mengen_verstehen | 9 | n(A) = 9, n(B) = 13, n(A ∩ B) … | B |  |
| T:stochastik.verknuepft#367 | stochastik.verknuepft / mengen_verstehen | 9 | n(A) = 12, n(B) = 8, n(A ∩ B) … | B |  |
| T:stochastik.verknuepft#76 | stochastik.verknuepft / additionssatz | 9 | Jemand rechnet bei P(A) = 0,5 und P(B) = … | B |  |
| T:trigo.allgemein#113 | trigo.allgemein / sinussatz_seite | 9 | α = 25°, β = 81°, a = 6 … | B |  |
| T:trigo.allgemein#138 | trigo.allgemein / sinussatz_seite | 9 | α = 37°, β = 79°, a = 7 … | B |  |
| T:trigo.allgemein#223 | trigo.allgemein / kosinussatz_seite | 9 | Jemand rechnet für a = 4 cm, b = … | B |  |
| T:trigo.allgemein#268 | trigo.allgemein / kosinussatz_winkel | 9 | Gegeben a = 4 cm, b = 5 cm, … | B |  |
| T:trigo.allgemein#330 | trigo.allgemein / anwendung | 9 | Bei einer Flussvermessung ist c = 200 m, α … | B |  |
| T:trigo.allgemein#36 | trigo.allgemein / einheitskreis | 9 | Jemand sagt: „cos 150° = cos 30°, weil 150° … | C |  |
| T:trigo.allgemein#56 | trigo.allgemein / additionstheoreme | 9 | Jemand rechnet mit cos α = 0,8, sin α … | B |  |
| T:trigo.allgemein#97 | trigo.allgemein / flaeche | 9 | Jemand berechnet die Fläche eines Dreiecks mit a = … | B |  |
| T:trigo.pythagoras#124 | trigo.pythagoras / umkehrung | 9 | Jemand prüft das Dreieck 5 cm, 12 cm, 13 … | C |  |
| T:trigo.pythagoras#169 | trigo.pythagoras / koordinaten | 9 | Jemand berechnet den Abstand von P(1 / 2) und … | B |  |
| T:trigo.pythagoras#211 | trigo.pythagoras / raum | 9 | Jemand rechnet die Raumdiagonale eines Quaders 2 cm × … | B |  |
| T:trigo.pythagoras#249 | trigo.pythagoras / anwendung | 9 | Jemand berechnet die Höhe eines gleichseitigen Dreiecks mit 10 … | B |  |
| T:trigo.pythagoras#38 | trigo.pythagoras / hypotenuse | 9 | Jemand rechnet bei Katheten 6 cm und 8 cm: … | B |  |
| T:trigo.pythagoras#47 | trigo.pythagoras / kathete | 9 | Hypotenuse 25 cm, Kathete 20 cm. Jemand rechnet a … | B |  |
| T:trigo.pythagoras#51 | trigo.pythagoras / kathete | 9 | Hypotenuse 10 cm, Kathete 8 cm. Jemand rechnet a² … | B |  |
| T:trigo.pythagoras#80 | trigo.pythagoras / kathete | 9 | Hypotenuse 30 cm, Kathete 24 cm. Jemand rechnet a … | B |  |
| T:trigo.rechtwinklig#123 | trigo.rechtwinklig / seite | 9 | Im Dreieck mit γ = 90°, c = 10 … | B |  |
| T:trigo.rechtwinklig#168 | trigo.rechtwinklig / winkel | 9 | Gegenkathete 4 m, Ankathete 7 m. Jemand rechnet α … | B |  |
| T:trigo.rechtwinklig#250 | trigo.rechtwinklig / anwendung | 9 | Ein Turm wird aus 50 m Abstand unter 40° … | B |  |
| T:trigo.rechtwinklig#36 | trigo.rechtwinklig / seiten | 9 | Im Dreieck ABC ist β = 90°. Jemand nennt … | C |  |
| T:trigo.rechtwinklig#78 | trigo.rechtwinklig / verhaeltnisse | 9 | Jemand schreibt: sin α = Ankathete : Hypotenuse. Was … | B |  |
| T:zahlen.rationale_exponenten#123 | zahlen.rationale_exponenten / umwandeln | 9 | Jemand schreibt ⁵√(x²) = x^(5/2). Was stimmt? | B |  |
| T:zahlen.rationale_exponenten#162 | zahlen.rationale_exponenten / zusammenfassen | 9 | Jemand rechnet (x^(1/2))^(1/3) = x^(5/6). Was stimmt? | B |  |
| T:zahlen.rationale_exponenten#211 | zahlen.rationale_exponenten / gleichung_exp | 9 | Jemand löst x^(1/2) = 9 mit x = 3. … | B |  |
| T:zahlen.rationale_exponenten#221 | zahlen.rationale_exponenten / verstehen | 9 | Jemand rechnet 81^(3/2) = 81 · 3 : 2. … | B |  |
| T:zahlen.rationale_exponenten#225 | zahlen.rationale_exponenten / verstehen | 9 | Jemand rechnet 4^(3/2) = 4 · 3 : 2. … | B |  |
| T:zahlen.rationale_exponenten#37 | zahlen.rationale_exponenten / nte_wurzel | 9 | Jemand rechnet ⁴√16 = 4, weil 16 : 4 … | B |  |
| T:zahlen.rationale_exponenten#79 | zahlen.rationale_exponenten / potenz_wert | 9 | Jemand rechnet 16^(3/4) = 16³ : 4 = 1 … | B |  |
| T:zahlen.reell#124 | zahlen.reell / wurzel_mal | 9 | Jemand rechnet: √9 · √16 = √25 = 5. … | B |  |
| T:zahlen.reell#166 | zahlen.reell / teilweise | 9 | Jemand vereinfacht: √50 = 25√2. Was stimmt? | B |  |
| T:zahlen.reell#205 | zahlen.reell / zusammenfassen | 9 | Jemand rechnet: √2 + √8 = √10. Was stimmt? | B |  |
| T:zahlen.reell#287 | zahlen.reell / heron | 9 | Jemand rechnet für √8 mit dem Startwert 2: x₁ … | B |  |
| T:zahlen.wurzeln_basis#127 | zahlen.wurzeln_basis / kubikwurzel | 9 | Jemand rechnet: ∛64 = 8, weil 8 · 8 … | B |  |
| T:zahlen.wurzeln_basis#174 | zahlen.wurzeln_basis / abschaetzen | 9 | Jemand sagt: „√50 liegt zwischen 25 und 26, denn … | C |  |
| T:zahlen.wurzeln_basis#184 | zahlen.wurzeln_basis / wurzel_deuten | 9 | Jemand rechnet: √(16 + 121) = √16 + √121 … | B |  |
| T:zahlen.wurzeln_basis#190 | zahlen.wurzeln_basis / wurzel_deuten | 9 | Jemand rechnet: √(36 + 49) = √36 + √49 … | B |  |
| T:zahlen.wurzeln_basis#215 | zahlen.wurzeln_basis / wurzel_deuten | 9 | Jemand sagt: „√64 = 32, denn Wurzelziehen heißt halbieren.“ … | C |  |
| T:zahlen.wurzeln_basis#258 | zahlen.wurzeln_basis / wurzel_sache | 9 | Jemand rechnet: „Ein Würfel hat 64 cm³ Volumen. Eine … | B |  |
| T:zahlen.wurzeln_basis#37 | zahlen.wurzeln_basis / quadratwurzel | 9 | Jemand rechnet: √1 600 = 400, weil √16 = … | B |  |
| T:zahlen.wurzeln_basis#81 | zahlen.wurzeln_basis / wurzel_dezimal | 9 | Jemand rechnet: √0,9 = 0,3. Was stimmt? | B |  |
| T:abbildungen.matrizen#154 | abbildungen.matrizen / rechnen | 10 (RS) | Jemand rechnet (1 2; 3 4) · (1 0; … | B |  |
| T:abbildungen.matrizen#202 | abbildungen.matrizen / skalarprodukt | 10 (RS) | Jemand berechnet für a = (−2 / 1) und … | B |  |
| T:abbildungen.matrizen#216 | abbildungen.matrizen / skalarprodukt | 10 (RS) | Jemand berechnet für a = (−6 / −1) und … | B |  |
| T:abbildungen.matrizen#76 | abbildungen.matrizen / abbildungsmatrix | 10 (RS) | Jemand sagt: „Die Matrix (0 1; 1 0) beschreibt … | C |  |
| T:daten.normalverteilung#138 | daten.normalverteilung / zwert | MYP5 | μ = 50, σ = 5, x = 40. … | B |  |
| T:daten.standardabweichung#33 | daten.standardabweichung / abweichung | MYP5 | Jemand berechnet für 3; 5; 10 (Mittelwert 6) die … | B |  |
| T:daten.standardabweichung#46 | daten.standardabweichung / varianz | MYP5 | Werte: 19; 20; 1; 12, x̄ = 13. Mia … | B |  |
| T:daten.standardabweichung#55 | daten.standardabweichung / varianz | MYP5 | Werte: 23; 23; 4; 4; 1, x̄ = 11. … | B |  |
| T:daten.zweidimensional#106 | daten.zweidimensional / gerade | MYP5 | Jemand deutet y = 5x + 40 (x: Lernzeit … | B |  |
| T:daten.zweidimensional#31 | daten.zweidimensional / ablesen | MYP5 | Im Streudiagramm Lernzeit (x, in h) – Punkte (y) … | C |  |
| T:funktionen.betrag#31 | funktionen.betrag / betrag | MYP5 | Jemand rechnet: /−3/ + /5/ = /−3 + 5/ … | B |  |
| T:funktionen.exponential_log#191 | funktionen.exponential_log / graph | 10 | Jemand sagt: „Der Graph von f(x) = 2 · … | C |  |
| T:funktionen.exponential_log#25 | funktionen.exponential_log / werte | 10 | Jemand rechnet für f(x) = 4 · 3^x: „f(2) … | B |  |
| T:funktionen.ganzrational#28 | funktionen.ganzrational / grad | 10 | Jemand sagt: „f(x) = 3x² − x⁴ + 7 … | C |  |
| T:funktionen.ganzrational#282 | funktionen.ganzrational / term_bestimmen | 10 | Jemand stellt für die Nullstellen 1 und −4 den … | C |  |
| T:funktionen.ganzrational#67 | funktionen.ganzrational / ausmultiplizieren | 10 | Jemand schreibt: (x + 2)³ = x³ + 8. … | B |  |
| T:funktionen.reihen#149 | funktionen.reihen / verstehen | MYP5 | Geometrische Reihe mit a₁ = 2, q = 2, … | B |  |
| T:funktionen.reihen#156 | funktionen.reihen / verstehen | MYP5 | Geometrische Reihe mit a₁ = 4, q = 2, … | B |  |
| T:funktionen.reihen#176 | funktionen.reihen / verstehen | MYP5 | Geometrische Reihe mit a₁ = 2, q = 2, … | B |  |
| T:funktionen.reihen#205 | funktionen.reihen / rekursiv | MYP5 | a₁ = 2, aₙ₊₁ = 3 · aₙ − … | B |  |
| T:funktionen.reihen#238 | funktionen.reihen / arithmetisch | MYP5 | a₁ = 5, d = 3. Jemand rechnet a₁₀ … | B |  |
| T:funktionen.reihen#273 | funktionen.reihen / geometrisch | MYP5 | a₁ = 2, q = 3. Jemand rechnet a₄ … | B |  |
| T:funktionen.reihen#31 | funktionen.reihen / summenzeichen | MYP5 | Jemand schreibt: ∑ₖ₌₁³ (k + 1) = 1 + … | B |  |
| T:funktionen.reihen#67 | funktionen.reihen / arith | MYP5 | Jemand rechnet 1 + 2 + … + 50 … | B |  |
| T:funktionen.trig#103 | funktionen.trig / periode | 10 | Jemand sagt: „f(x) = sin(0,5x) hat die Periode 180°.“ … | C |  |
| T:funktionen.trig#113 | funktionen.trig / periode | 10 | Jemand sagt: „f(x) = sin(4x) hat die Periode 1 … | C |  |
| T:funktionen.trig#30 | funktionen.trig / bogenmass | 10 | Jemand rechnet: „2 im Bogenmaß sind 2 · 180° … | B |  |
| T:funktionen.trig#312 | funktionen.trig / eigenschaften | 10 | Jemand sagt: „cos x hat im Intervall [0; 2π] … | C |  |
| T:funktionen.umkehr#170 | funktionen.umkehr / exp_log | 10 (RS) | Jemand rechnet log₅ 25 = 5. Was stimmt? | B |  |
| T:funktionen.umkehr#207 | funktionen.umkehr / spiegeln | 10 (RS) | Jemand spiegelt P(3 / −5) für die Umkehrfunktion zu … | B |  |
| T:gleichungen.exponential#111 | gleichungen.exponential / mit_log_loesen | 10 | Jemand löst 3 · 2^x = 30 so: „lg(3 … | B |  |
| T:gleichungen.exponential#153 | gleichungen.exponential / potenzregel | 10 | Jemand löst 2^x = 3^(x − 1) so: „x … | B |  |
| T:gleichungen.exponential#200 | gleichungen.exponential / wachstum | 10 | Jemand löst 80 · 1,04^t = 240 so: „t … | B |  |
| T:gleichungen.exponential#242 | gleichungen.exponential / verstehen | 10 | Jemand formt 5 · 3^x = 39 um zu … | B |  |
| T:gleichungen.exponential#244 | gleichungen.exponential / verstehen | 10 | Jemand formt 2 · 2^x = 76 um zu … | B |  |
| T:gleichungen.exponential#25 | gleichungen.exponential / logarithmus | 10 | Jemand rechnet: „log₂(1/8) = 1/3, weil 2³ = 8.“ … | B |  |
| T:gleichungen.exponential#68 | gleichungen.exponential / gleiche_basis | 10 | Jemand löst 4^x = 2⁶ so: „Die Basen sind … | B |  |
| T:gleichungen.polynom#194 | gleichungen.polynom / verstehen | 10 | Bei x⁴ − 45x² + 324 = 0 gibt … | B |  |
| T:raum.pyramide_kegel_kugel#109 | raum.pyramide_kegel_kugel / kegel_volumen | 10 | Jemand berechnet einen Kegel mit d = 10 cm … | B |  |
| T:raum.pyramide_kegel_kugel#193 | raum.pyramide_kegel_kugel / kugel | 10 | Jemand berechnet das Volumen einer Kugel mit r = … | B |  |
| T:raum.pyramide_kegel_kugel#23 | raum.pyramide_kegel_kugel / pyr_volumen | 10 | Jemand berechnet das Volumen einer quadratischen Pyramide (a = … | B |  |
| T:raum.pyramide_kegel_kugel#271 | raum.pyramide_kegel_kugel / verstehen | 10 | Jemand rechnet die Mantelfläche eines Kegels mit r = … | B |  |
| T:raum.schraegbilder#100 | raum.schraegbilder / koordinaten | 10 | Ein Quader hat A(0 / 0 / 0) und … | B |  |
| T:raum.schraegbilder#178 | raum.schraegbilder / axialschnitt | 10 | Jemand berechnet den Axialschnitt eines Zylinders (r = 4 … | B |  |
| T:raum.schraegbilder#204 | raum.schraegbilder / wahre_groesse | 10 | Max misst im Schrägbild (q = 0,5) eine Tiefenkante … | C |  |
| T:raum.schraegbilder#248 | raum.schraegbilder / raumwinkel | 10 | Ben misst im Schrägbild eines Quaders zwischen Vorder- und … | B |  |
| T:sonder.optimierung#32 | sonder.optimierung / bereich | MYP5 | Bedingungen I: 3x + 2y ≤ 18, II: x … | C |  |
| T:sonder.optimierung#55 | sonder.optimierung / aufstellen | MYP5 | Eine Bäckerei stellt x Kuchen und y Torten her. … | B |  |
| T:stochastik.mehrstufig#111 | stochastik.mehrstufig / ohne_zuruecklegen | 10 | 5 Lose, davon 2 Gewinne; man zieht 2 Lose. … | B |  |
| T:stochastik.mehrstufig#153 | stochastik.mehrstufig / gegenereignis | 10 | Jemand rechnet: „Bei 3 Würfen ist P(mindestens eine Sechs) … | B |  |
| T:stochastik.mehrstufig#26 | stochastik.mehrstufig / pfad_mult | 10 | Jemand rechnet beim zweimaligen Würfeln: „P(zwei Sechsen) = 1/6 … | B |  |
| T:stochastik.mehrstufig#314 | stochastik.mehrstufig / verstehen | 10 | 7 gelbe und 3 weiße Kugeln, zwei Kugeln ohne … | B |  |
| T:stochastik.simulation#61 | stochastik.simulation / regel | 10 | Jemand will p = 0,25 mit den Zahlen 00 … | C |  |
| T:stochastik.simulation#99 | stochastik.simulation / zufallsziffern | 10 | Regel: 0 bis 4 = Treffer. Ein Kind zählt … | B |  |
| T:zahlen.schranken#67 | zahlen.schranken / messen | MYP5 | Eine Länge wurde auf ganze cm gemessen: 8 cm. … | C |  |

## 5. Betroffene Etappen

Etappe = Einheit (Thema) + Teilfähigkeit. **Gesichert:** Es gibt 680 Etappen mit freien Stufe-3-Aufgaben; in 645 davon ist mindestens eine vom Typ `fehler`; in 339 steckt mindestens eine, die ich für zu leicht halte. Die Aufgabe aus dem Auftrag: Etappe `daten.darstellen / absolute_haeufigkeit` (Klasse 6) hat 10 freie Stufe-3-Aufgaben, davon 2 vom Typ `fehler`, davon 1 zu leicht.

**Einschätzung (nur `fehler`-Aufgaben einzeln beurteilt):** Eine Etappe, in der nach Abzug der zu leichten kaum echte Stufe-3-Aufgaben bleiben, gibt es nicht. Es bleiben mindestens 3 übrig; die meisten Etappen haben 8–13 Stufe-3-Aufgaben, und der Typ `fehler` stellt meist 1–4 davon. Die Spalte „ohne zu leichte“ ist eine **Obergrenze**, weil die zu leichten Aufgaben der anderen Typen (Stichprobe: etwa jede vierte) nicht einzeln gezählt sind.

**a) Etappen mit mindestens 3 zu leichten `fehler`-Aufgaben (17 Etappen)**

| Einheit / Teilfähigkeit | Kl. | S3 gesamt | davon fehler | zu leicht | grenzwertig | S3 ohne zu leichte (Obergrenze) | verschiedene S3-Typen |
|---|---|---|---|---|---|---|---|
| funktionen.linear / zwei_punkte | 8 | 13 | 4 | 4 | 0 | 9 | 7 |
| zahlen.potenzen_zehner / vergleichen_pruefen | 6 | 8 | 3 | 3 | 0 | 5 | 4 |
| funktionen.reihen / verstehen | MYP5 | 9 | 3 | 3 | 0 | 6 | 5 |
| gleichungen.quadratisch / reinquadratisch | 9 | 9 | 3 | 3 | 0 | 6 | 5 |
| terme.potenzgesetze / fehler_finden | 6 | 9 | 3 | 3 | 0 | 6 | 6 |
| trigo.pythagoras / kathete | 9 | 10 | 4 | 3 | 0 | 7 | 5 |
| gleichungen.formeln / ein_schritt | 8 | 11 | 4 | 3 | 0 | 8 | 5 |
| terme.potenzgesetze_ganzzahlig / fehler_ganz | 8 | 11 | 4 | 3 | 0 | 8 | 7 |
| terme.potenzgesetze_natuerlich / geteilt_gleiche_basis | 7 | 11 | 5 | 3 | 0 | 8 | 6 |
| terme.potenzgesetze_natuerlich / gleicher_exponent | 7 | 12 | 3 | 3 | 0 | 9 | 7 |
| terme.potenzgesetze_natuerlich / mal_gleiche_basis | 7 | 13 | 5 | 3 | 0 | 10 | 7 |
| zahlen.wurzeln_basis / wurzel_deuten | 9 | 15 | 5 | 3 | 0 | 12 | 5 |
| zahlen.rechengesetze / vorrang | 5 | 20 | 6 | 3 | 1 | 17 | 7 |
| zahlen.potenzen_basis / berechnen | 5 | 22 | 6 | 3 | 1 | 19 | 8 |
| groessen.proportional / dreisatz | 5 | 28 | 6 | 3 | 0 | 25 | 8 |
| gleichungen.linear / umformen | 7 | 38 | 9 | 3 | 0 | 35 | 8 |
| groessen.indirekt / erkennen | 8 | 40 | 5 | 3 | 1 | 37 | 7 |

**b) Etappen mit sehr wenigen Stufe-3-Aufgaben (höchstens 5; 29 Etappen, davon 4 mit einer zu leichten)** – hier reicht schon eine zu leichte oder grenzwertige, damit die „schwere Aufgabe“ keine echte Hürde mehr ist. Die Einträge mit Zusatz `_teil2`/`_teil3` im Namen stammen aus Vorrats-Runden (Register-Name der Einheit); ob sie in der Datenbank zur selben Etappe zählen wie die Hauptdatei, konnte ich nicht prüfen.

| Einheit / Teilfähigkeit | Kl. | S3 gesamt | davon fehler | zu leicht | grenzwertig | Typen |
|---|---|---|---|---|---|---|
| groessen.proportional_teil2 / tabelle | 5 | 1 | 0 | 0 | 0 | verknuepfen 1 |
| messen.prisma_zylinder_teil2 / cavalieri | 8 | 1 | 0 | 0 | 0 | rueckwaerts 1 |
| stochastik.grundbegriffe_teil2 / gegenereignis | 8 | 1 | 0 | 0 | 0 | transfer 1 |
| stochastik.grundbegriffe_teil2 / grosse_zahlen | 8 | 1 | 0 | 0 | 0 | verknuepfen 1 |
| stochastik.grundbegriffe_teil2 / laplace | 8 | 1 | 0 | 0 | 0 | rueckwaerts 1 |
| stochastik.grundbegriffe_teil2 / laplace_pruefen | 8 | 1 | 0 | 0 | 0 | parameter 1 |
| abbildungen.kongruenz_teil3 / drehung | 7 | 2 | 0 | 0 | 0 | verknuepfen 1, rueckwaerts 1 |
| abbildungen.kongruenz_teil3 / punktspiegelung | 7 | 2 | 0 | 0 | 0 | verknuepfen 1, rueckwaerts 1 |
| abbildungen.kongruenz_teil3 / vektor_drehen | 7 | 2 | 0 | 0 | 0 | transfer 1, verknuepfen 1 |
| geometrie.konstruktion_teil2 / vierecke | 7 | 2 | 0 | 0 | 0 | verknuepfen 2 |
| geometrie.konstruktion_teil2 / vierecke_konstruieren | 7 | 2 | 0 | 0 | 0 | verknuepfen 1, rueckwaerts 1 |
| groessen.proportional_teil2 / begriff | 5 | 2 | 0 | 0 | 0 | pruefung 2 |
| raum.schraegbilder_teil2 / axialschnitt | 10 | 2 | 0 | 0 | 0 | verknuepfen 1, transfer 1 |
| raum.schraegbilder_teil2 / koerper_symmetrie | 10 | 2 | 1 | 0 | 0 | fehler 1, rueckwaerts 1 |
| raum.schraegbilder_teil2 / rotation | 10 | 2 | 1 | 0 | 0 | fehler 1, rueckwaerts 1 |
| raum.schraegbilder_teil2 / koordinaten | 10 | 3 | 1 | 0 | 0 | verknuepfen 1, rueckwaerts 1, fehler 1 |
| terme.umformen_teil2 / ausklammern | 7 | 3 | 1 | 0 | 0 | verknuepfen 2, fehler 1 |
| terme.umformen_teil2 / binomisch | 7 | 3 | 1 | 0 | 0 | verknuepfen 1, fehler 1, rueckwaerts 1 |
| terme.umformen_teil2 / summe_mal_summe | 7 | 3 | 0 | 0 | 0 | rueckwaerts 3 |
| messen.prisma_zylinder / cavalieri | 8 | 4 | 1 | 0 | 1 | rueckwaerts 1, begruenden 1, fehler 1, transfer 1 |
| raum.schraegbilder / koerper_symmetrie | 10 | 4 | 1 | 0 | 1 | rueckwaerts 1, begruenden 1, fehler 1, transfer 1 |
| raum.schraegbilder / raumwinkel | 10 | 4 | 1 | 1 | 0 | rueckwaerts 1, begruenden 1, fehler 1, transfer 1 |
| raum.schraegbilder / wahre_groesse | 10 | 4 | 1 | 1 | 0 | rueckwaerts 1, begruenden 1, fehler 1, transfer 1 |
| terme.umformen / gleichungen_binomisch | 7 | 4 | 1 | 0 | 1 | rueckwaerts 1, begruenden 1, fehler 1, transfer 1 |
| abbildungen.aehnlichkeit / streckung_vektor | 9 | 5 | 1 | 0 | 1 | rueckwaerts 2, begruenden 1, fehler 1, transfer 1 |
| abbildungen.kongruenz / vektor_drehen | 7 | 5 | 2 | 0 | 1 | rueckwaerts 1, begruenden 1, fehler 2, transfer 1 |
| abbildungen.kongruenz / vektor_koordinaten | 7 | 5 | 2 | 1 | 0 | rueckwaerts 1, begruenden 1, fehler 2, transfer 1 |
| geometrie.konstruktion / vierecke_konstruieren | 7 | 5 | 2 | 1 | 0 | rueckwaerts 1, begruenden 1, fehler 2, transfer 1 |
| terme.umformen_teil2 / gleichungen_binomisch | 7 | 5 | 1 | 0 | 0 | verknuepfen 2, fehler 1, transfer 1, rueckwaerts 1 |

## 6. Stichprobe anderer Typen mit Stufe 3 (Punkt 4)

**Gesichert:** Gezogen wurden je Klasse 30 zufällige freie Stufe-3-Aufgaben ohne Typ `fehler` und ohne `bonus` (Zufallsstartwert 7; Grundgesamtheit 5783), zusammen 180. **Einschätzung:** Urteil nach demselben Maßstab.

| Klasse | Stichprobe | zu leicht | grenzwertig | passt |
|---|---|---|---|---|
| 5 | 30 | 4 | 13 | 13 |
| 6 | 30 | 6 | 15 | 9 |
| 7 | 30 | 6 | 14 | 10 |
| 8 | 30 | 11 | 13 | 6 |
| 9 | 30 | 8 | 19 | 3 |
| 10 | 30 | 12 | 13 | 5 |

Nach Typ (Einschätzung; kleine Zahlen, Typ `knobel` kommt nur als Bonus vor und ist ausgenommen):

| Typ | Stichprobe | zu leicht | grenzwertig | zu leicht in % |
|---|---|---|---|---|
| begruenden | 30 | 11 | 5 | 37 % |
| verknuepfen | 47 | 15 | 26 | 32 % |
| pruefung | 18 | 5 | 8 | 28 % |
| rueckwaerts | 28 | 7 | 19 | 25 % |
| parameter | 14 | 3 | 5 | 21 % |
| (ohne Typ, Form None) | 6 | 1 | 2 | 17 % |
| transfer | 37 | 5 | 22 | 14 % |

Befund:

- Das Problem tritt bei **allen** Stufe-3-Typen auf, am häufigsten bei **begruenden** (37 % zu leicht: oft eine einzelne Merkregel, z. B. „10⁰ ist 0?“), **verknuepfen** (32 %; oft zwei bekannte Handgriffe nebeneinander) und **pruefung** (28 %: mehrere Teilfragen, aber jede ein Routineschritt). Bei **rueckwaerts** sind nur 25 % klar zu leicht, aber 93 % zu leicht oder grenzwertig (ein Umkehrschritt: Prozent zurück, Gleichung mit einer Unbekannten).
- Auch der Typ **transfer** ist selten ganz leicht (14 %), aber 73 % der Stichprobe sind zu leicht oder grenzwertig; bei **verknuepfen** sind es 87 % – oft eine Sachaufgabe mit zwei bis drei bekannten Schritten.
- Je höher die Klasse, desto häufiger „zu leicht“: Klasse 5–7 etwa 13–20 %, Klasse 8–10 etwa 27–40 %. Ursache vermutlich: Die Stufe-3-Typen wurden pauschal gesetzt, in höheren Klassen sind viele Aufgaben reine Formel-Einsetz-Aufgaben.
- Hochrechnung (grob, Einschätzung): Wenn die Stichprobe typisch ist (Fehlergrenze etwa ± 6 Prozentpunkte), wären von den 5783 Stufe-3-Aufgaben außerhalb von `fehler` rund 1 100–1 900 zu leicht und rund 2 900 grenzwertig.

## 7. Vorschlag: bessere Regel als „Typ fehler = Stufe 3“

Das eigentliche Kriterium ist die **Denkhürde**, nicht das Etikett. `fehler` umfasst sehr verschiedene Aufgaben; ein Typ kann nicht allein über die Stufe entscheiden.

1. **`fehler` aufteilen** in drei Untertypen (Feld `g` bleibt `fehler`, neues Zusatzfeld `fehlerart`):
   - `zeile` („In welcher Zeile steckt der erste Fehler?“ mit mehreren Rechenzeilen und Korrektur): **Stufe 3**.
   - `behauptung` (Aussage mit Begründung, Gegenbeispiel, typische Fehlvorstellung, „Ergebnis stimmt, Begründung nicht“): **Stufe 3**.
   - `einzel` (eine einzelne Rechnung mit einem Fehler; das Kind soll die Rechnung berichtigen oder das richtige Ergebnis nennen): **Stufe 2** (`umkehr`/`einkleidung`), nicht 3.
2. **Maschinelle Vorsperre** in `tools/inhalt_pruefen.py`: Eine Stufe-3-Aufgabe mit `y` = `zahl` oder `luecken` und einem Rechenausdruck `c` mit höchstens zwei Operatoren gilt als Stufe 2 (Fehler/Hinweis beim Einspielen). Der Rechenausdruck `c` ist bei jeder Zahl-Aufgabe Pflicht, die Prüfung ist also ohne Handarbeit möglich.
3. **Stufe-3-Pool je Etappe absichern:** Mindestens 3 Stufe-3-Aufgaben aus mindestens 2 verschiedenen Typen, die den Hürdentest bestehen (Regel 2 und Untertyp aus Regel 1). Aufgaben, die ihn nicht bestehen, bekommen Stufe 2 oder `zaehlt: nein`.
4. **Sofortmaßnahme ohne App-Änderung:** Das Feld `zaehlt` kennt bereits den Wert `nein` (`lernen.js`: „eine Aufgabe mit zaehlt = nein erfüllt die Pflicht nicht und wird hier nie als ‚die schwere‘ gewählt“). Die 437 Aufgaben aus Abschnitt 4 könnten damit aus der „schwere Aufgabe“-Pflicht genommen werden, ohne Stufe oder Aufgabe zu löschen. Die Entscheidung liegt beim Nutzer; ich habe nichts geändert.
5. **Zweiter Leser:** Das Urteil „Hürde“ (zu leicht/grenzwertig/passt) als Prüfart in `pruefstand.jsonl` führen (Prüfarten gibt es schon: technik, kinderansicht, blindloesung, gegenpruefung), damit die Einstufung je Aufgabe nachweisbar ist und mit einer zweiten Einschätzung (anderes Modell oder Lehrkraft) abgeglichen wird.

## 8. Was ich nicht prüfen konnte

- Den Stand der Datenbank (tatsächliche Freigabe, Sperren, Datenbank-ids); keine Datenbank-Werkzeuge.
- Ob Kinder die Aufgaben tatsächlich als leicht erleben (keine Lerndaten, keine Proben).
- Die Aufgaben mit „In welcher Zeile …“ nur bis zur Frage gelesen (Abschnitt 2); die Stufe-3-Aufgaben anderer Typen nur in der Stichprobe.
- Zeichnungen/Grafiken in Aufgaben (Feld `f.grafik`) habe ich nicht angesehen; Aufgaben, die ihre Schwierigkeit erst aus dem Bild beziehen, könnten höher einzustufen sein als hier.
