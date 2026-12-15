# Expeditionen Klasse 6 und 7: Inhalte der übrigen 13 (Entwurf)

Stand 14.12.2026, Zweig `helfer-expeditionen-plan`. Nur Inhalte (JSON) und Prüfskript; **keine** Einspielpakete, **kein** App-Code, keine Datenbank-Schreibzugriffe.
Konzept: `inhalte/plan/expeditionen-je-schuljahr.md` (Abschnitt 4.1 und 4.2; die drei Klasse-7-Muster stehen in `expeditionen-k7a-paket.md`).
Erzeuger: `inhalte/generatoren/expeditionen_kl67.py` (Lösungen mit `Fraction` gerechnet, `python3 -I inhalte/generatoren/expeditionen_kl67.py`).
Nachrechnen mit zweitem Rechner: `python3 -I -B tools/tests/expedition_kl67_nachrechnen.py` (Rückgabewert 1 bei Abweichung).

## Geschriebene Expeditionen (13 von 13, Reihenfolge des Konzepts)

Alle in `inhalte/expeditionen/`, Klasse `{"gym_by": 6}` bzw. `{"gym_by": 7}`, je 5 Teile a–e, je 4 Voraussetzungen, jede Voraussetzung in mindestens einem Teil als Bezug, mindestens 3 Themen je Expedition.

| Schlüssel | Titel | Teil-Arten a–e | Voraussetzungen (Thema : Lernziel) |
|---|---|---|---|
| 6-pizzaabend | Pizzaabend | zahl, auswahl, zahl, zahl, auswahl | bruch.brueche:bruchteil_von · bruch.brueche:vergleichen · groessen.proportional:dreisatz · zahlen.teilbarkeit:vielfache |
| 6-preisschilder | Preisschilder | zahl, zahl, luecken, auswahl, zahl | groessen.einheiten:masse · bruch.dezimal:runden · bruch.dezimal:dezimal_zu_bruch · bruch.brueche:vergleichen |
| 6-rezept | Rezept für die Klassenfeier | luecken, zahl, zahl, zahl, auswahl | bruch.brueche:gemischte_zahlen · bruch.rechnen:brueche_mal · bruch.rechnen:dezimal_mal · groessen.proportional:dreisatz |
| 6-teppichboden | Teppichboden | zahl, zahl, zahl, zahl, auswahl | messen.flaechen_vielecke:trapez · messen.flaechen_vielecke:zusammengesetzt · messen.flaechen:rechteck · bruch.rechnen:dezimal_mal |
| 6-regentonne | Regentonne | zahl, zahl, luecken, zahl, auswahl | messen.volumen:liter · messen.volumen:zusammengesetzt · messen.flaechen_vielecke:oberflaeche · groessen.einheiten:zeit |
| 6-groessenordnungen | Größenordnungen | luecken, luecken, zahl, zahl, auswahl | zahlen.potenzen_zehner:gross_wissenschaftlich · …:klein_wissenschaftlich · terme.potenzgesetze:negativer_exponent · zahlen.potenzen_basis:zehner |
| 6-sparbuch | Sparbuch und Sonderangebot | zahl, zahl, zahl, zahl, auswahl | bruch.prozent:rabatt_aufschlag · finanzen.zinsen:jahreszinsen · finanzen.zinsen:zinssatz · bruch.dezimal:runden |
| 6-klassenumfrage | Klassenumfrage | zahl, luecken, zahl, zahl, auswahl | daten.darstellen:relative_haeufigkeit · daten.darstellen:kreisdiagramm · daten.kennwerte:mittelwert · bruch.prozent:prozentsatz |
| 7-seerosenteich | Seerosenteich | luecken, zahl, zahl, luecken, auswahl | terme.aufstellen:sachsituation · terme.aufstellen:muster · terme.potenzgesetze_natuerlich:anwenden · terme.umformen:zusammenfassen |
| 7-fliesenornament | Fliesenornament | luecken, zahl, luecken, zahl, auswahl | abbildungen.kongruenz:achsenspiegelung · abbildungen.kongruenz:symmetrie · abbildungen.kongruenz_teil2:verschiebung · geometrie.grundbegriffe:koordinaten |
| 7-taxi_leihrad | Taxi oder Leihrad | luecken, luecken, zahl, zahl, auswahl | terme.aufstellen:uebersetzen · terme.umformen:ausmultiplizieren · gleichungen.linear:beide_seiten · gleichungen.linear:sach |
| 7-sportfest | Sportfest-Auswertung | zahl, luecken, zahl, zahl, auswahl | daten.boxplot:median · daten.boxplot:quartile · daten.kennwerte:mittel_tabelle · daten.darstellen:relative_haeufigkeit |
| 7-treffpunkt | Treffpunkt im Park | zahl, zahl, zahl, zahl, auswahl | abbildungen.kongruenz:mittelsenkrechte · geometrie.konstruktion:planfigur · geometrie.kreis:thales · geometrie.kreis:umkreis_inkreis |

Die Voraussetzungen sind genau die des Konzepts (4.1 und 4.2). Jede Expedition ist eine zusammenhängende Geschichte; spätere Teile nennen die Werte früherer Teile im Text selbst (kein Folgefehler-Domino). Die letzten Teile (e) sind Deutung oder Entscheidung als Auswahl mit drei bis vier Antworten; die falschen Antworten sind typische Fehler und im Lösungsweg erklärt („Falsch: …“).

## Antarktis-Stationen (Vorschlag; das Konzept nennt keine Stationen für diese 13)

Gewählt: Stationen, die in `inhalte/reise/aufbau-vorschlag.json` noch nicht vorkommen. Koordinaten in Dezimalgrad (Süd/West negativ). **Nicht** in `aufbau-vorschlag.json` oder `lernen.js` eingetragen (das ist Sache des Pakets/Werkstatt).

| Expedition | Station | Betreiber | Breite | Länge | Quelle |
|---|---|---|---|---|---|
| 6-pizzaabend | Marambio-Station | Argentinien | −64,241014 | −56,626753 | Wikipedia „Marambio Base“ |
| 6-preisschilder | Great-Wall-Station | China | −62,216838 | −58,961855 | Wikipedia „Great Wall Station (Antarctica)“, GeoNames 8521030 (−62,21611 / −58,96194) |
| 6-rezept | Bellingshausen-Station | Russland | −62,198591 | −58,960547 | Wikipedia „Bellingshausen Station“, Gegenprobe COMNAP-Katalog 2017 (62°12′S 58°58′W) |
| 6-teppichboden | Wernadskyj-Station (Vernadsky) | Ukraine | −65,245722 | −64,257220 | Wikipedia „Research stations in Antarctica“ (Tabelle) |
| 6-regentonne | Aboa-Station | Finnland | −73,050 | −13,417 | Wikipedia „Research stations in Antarctica“ (nur 3 Stellen) |
| 6-groessenordnungen | SANAE IV | Südafrika | −71,673611 | −2,828611 | Wikipedia „SANAE IV“; COMNAP-Katalog 2017: 71°40′37,2″S 2°50′41,9″W (rund 0,01° Abweichung) |
| 6-sparbuch | King-Sejong-Station | Südkorea | −62,222803 | −58,788256 | Wikipedia „King Sejong Station“; COMNAP-Katalog 2017: 62°13′39,4″S 58°47′19,0″W |
| 6-klassenumfrage | Jang-Bogo-Station | Südkorea | −74,624015 | 164,228815 | Wikipedia „Jang Bogo Station“; COMNAP-Katalog 2017: 74°37′38″S 164°14′16″E |
| 7-seerosenteich | Nowolasarewskaja-Station (Novolazarevskaya) | Russland | −70,776944 | 11,823889 | Wikipedia „Novolazarevskaya Station“ |
| 7-fliesenornament | Carlini-Station (früher Jubany) | Argentinien | −62,237972 | −58,666722 | Wikipedia „Research stations in Antarctica“ (Zeile „Jubany“) |
| 7-taxi_leihrad | Gabriel-de-Castilla-Station | Spanien | −62,977917 | −60,560667 | Wikipedia „Research stations in Antarctica“ |
| 7-sportfest | Comandante-Ferraz-Station | Brasilien | −62,085278 | −58,391389 | Wikipedia „Research stations in Antarctica“ (62°05′07″S 58°23′29″W) |
| 7-treffpunkt | Belgrano-II-Station | Argentinien | −77,874389 | −34,620806 | Wikipedia „Research stations in Antarctica“ |

Gelesen aus Suchergebnis-Auszügen (Wikipedia und Spiegelseiten), **nicht** gegen die COMNAP-Tabelle „Antarctic Facilities“ geprüft, die für die 21 vorhandenen Stationen benutzt wurde. Fünf Stationen liegen auf King George Island (Great Wall, Bellingshausen, King Sejong, Carlini, Ferraz) und würden auf der Karte dicht zusammenstehen; bei Bedarf einzelne gegen weiter verstreute Stationen tauschen (Entscheidung der Karten-Gestaltung).

## Voraussetzungen gegen die echte Datenbank (nur SELECT, Projekt sdgzwxiqcijxfpcjpydw, 14.12.2026)

Geprüft am 14.12.2026 für alle damals 48 verschiedenen (Thema, Lernziel)-Paare (nach der Umstellung von 7-sportfest d auf `daten.darstellen:relative_haeufigkeit`, das 6-klassenumfrage schon enthielt, sind es 47; die Datenbank wurde danach nicht erneut abgefragt): Thema vorhanden, Einheit mit Status `freigegeben`, Lernziel als Etappe in dieser Einheit, und die zugehörige Teilfähigkeit (Zuordnung `inhalt.teilfaehigkeiten[].lernziele`) hat freigegebene Übungsaufgaben: **48 von 48 ja** (damals), 34 bis 150 freigegebene Aufgaben je Teilfähigkeit (Pool ohne `expedition`).
`tools/inhalt_pruefen.py` auf allen 13: OK (Voraussetzungen in `inhalte/themen`, Plan-Klasse jedes Themas ≤ Klasse der Expedition, Bezug in den Voraussetzungen, Nachrechnen `c`, keine doppelten Fragetexte, mindestens 3 Themen).

## Nachrechnen mit zweitem Rechner

`tools/tests/expedition_kl67_nachrechnen.py`: 419 Prüfpunkte, 0 Abweichungen. Enthalten sind
- jede Lösung (zahl und luecken) aus den Ausgangsdaten neu gerechnet (Fraction/Decimal, kaufmännisch gerundet; Geometrie über Koordinaten; Symmetrieachsen der Fliesen-Figur durch Probieren aller infrage kommenden Geraden; Oberfläche der Regentonne durch Zählen der Würfelflächen; Quartile, Mittelwert, Median aus den Listen),
- jede Probe und jede Rechnung in den Lösungswegen (118 Gleichungen „a · b = c“ automatisch ausgewertet; Teil nach „Falsch:“ nur gemeldet, dort sind falsche Rechnungen gewollt),
- jede richtige Auswahl-Antwort und jede falsche Auswahl-Antwort (der beschriebene Fehler wird nachgebaut: nur Zähler verglichen, größerer Nenner = kleinerer Bruch, Komma falsch gesetzt, Reihenfolge der Abbildungen vertauscht, usw.; jede weicht von der Lösung ab),
- Ausgangszahlen stehen im Aufgabentext.
Nicht automatisch auswertbar (12 Textstellen, nur gelesen): Umrechnungen wie „1 kg = 1000 g“, Brüche „0,375 = 3/8“, Zehnerpotenzen mit Klammer-Hochzahl. Die Potenzrechnungen von 6-groessenordnungen (c, e) und 7-seerosenteich (c) sind in eigenen Prüfpunkten gerechnet.
Der bestehende Rechner `expedition_k7_nachrechnen.py` (Spielplatz, Preisentwicklung, Pflasterplatz) läuft unverändert.

## Abweichungen vom Konzept (Konzept passt nicht zu Datenbank oder Lehrplanstoff)

- Keine: Alle 48 Lernziele des Konzepts gibt es und sie haben freigegebene Übungsaufgaben. (Eine erste Prüfung über das Feld `teilfaehigkeit` der Aufgaben hatte für `gleichungen.linear:beide_seiten` und `:sach` null Treffer gemeldet; das war falsch, weil die Aufgaben dort unter den Teilfähigkeiten `umformen` und `anwenden` stehen. Maßgeblich ist die Zuordnung in `inhalt.teilfaehigkeiten`.)
- Die Konzept-Tabelle nennt keine Antarktis-Stationen; die obigen sind ein Vorschlag.
- 7-treffpunkt rechnet ohne Satz des Pythagoras (kommt erst in Klasse 9): die Hypotenuse BC = 10 m ist gegeben.

## Auflagen aus der fachlichen Gegenprüfung (eingearbeitet 14.12.2026)

Geändert im Erzeuger `inhalte/generatoren/expeditionen_kl67.py` (JSON neu geschrieben), im Nachrechner und hier. 6-teppichboden und 6-klassenumfrage unverändert.

- 6-pizzaabend: b Gruppe C isst die übrigen 5/24, Reihenfolge 5/24 < 3/8 < 5/12 (5, 9, 10 Stücke, zusammen 24); falsche Optionen: nur Zähler, nur Nenner. d fragt nach der kleinsten positiven Stückzahl mit ganzen Pizzen oder ganzen Blechen (24). e „Welches Angebot kostet je Stück weniger?“, alle Optionen mit „je Stück“ (Blech 1,40 € gegen Pizza 1,50 €). Zielwerte a, c, d, e: 9 / 13,50 / 24 / 1,40 gegen 1,50.
- 6-preisschilder: a Lösungsweg „2550 g = (2550 : 1000) kg = 2,55 kg“. e ist eine Zahl-Eingabe (Rückgeld 10,72 €); die Teil-Arten-Tabelle sagt das schon so („zahl“), keine Berichtigung nötig.
- 6-rezept: Mengen je Bleche/Schüsseln statt je Person („statt 4 Blechen Kuchen und 4 Schüsseln Salat jeweils 18“, Schulbasar, Kasse statt Klassenkasse); Zielwerte unverändert 3 1/2 / 3 / 4,05 / 15,75 / 22,95, Rest 2,05. Der Titel „Rezept für die Klassenfeier“ blieb unverändert (steht auch in expeditionen-je-schuljahr.md).
- 6-regentonne: e „drei volle Kannen zu je 12 Litern aus der ersten Tonne, es kommt kein Wasser nach“; falsche Option „Ja, rund 13,3 Tage runde ich auf 14 volle Tage auf“; richtig bleibt 13 volle Tage (nach 13 Tagen 12 l übrig, der 14. Tag braucht 36 l).
- 6-groessenordnungen: c nur Dezimalweg (0,001 : 0,00005 = 20), kein Potenzweg; e Lösungsweg „(40 · 10^(−5)) : (5 · 10^(−5)) = 40 : 5 = 8“; der Fehler „10^(−4) : 10^(−5) = 100“ wird mit Dezimalzahlen (0,0001 : 0,00001 = 10) erklärt, nicht mit einem Quotientengesetz.
- 6-sparbuch: e „Welcher Eurobetrag ist größer?“; letzte Option „Die Zinsen, denn 9,35 € sind mehr als 5,10 € Rabatt“ (1,5 % statt 15 %); der Hinweis erklärt den Fehler, der Lösungsweg auch.
- 7-seerosenteich: a Hinweis „Startzahl und Faktor“; b „Die bedeckten Flächen überlappen sich nicht.“; c nur der Faktor von Woche 3 zu Woche 7 (vier Verdopplungen, 2 · 2 · 2 · 2 = 16, 2^7 = 2^3 · 2^4), kein Quotientengesetz.
- 7-fliesenornament: b Begründung vollständig (Seiten verschieden lang, keine Spiegelung bildet ABC auf sich ab, also Dreiecke tauschen, B auf B′, Mittelsenkrechte von BB′ ist die y-Achse, nur sie kommt infrage und passt).
- 7-taxi_leihrad: e Begründung statt Stichproben (bei 6 km gleich teuer, jeder weitere Kilometer kostet beim Taxi 1 € mehr, also Rad genau über 6 km günstiger).
- 7-sportfest: Einleitung und e „gemessen am Median schneller“ (7b, Median 10,2 s gegen 10,3 s). Teil d prüft Prozentrechnung aus Häufigkeiten (6 von 10 Kindern = 60 %) und kommt ohne Diagramm aus; der Aufgabentext spricht kein Säulendiagramm mehr an. Der Lernziel-Bezug von Teil d und die Voraussetzung stehen deshalb auf `daten.darstellen:relative_haeufigkeit` (vorher `daten.darstellen:saeulendiagramm`, das kein Teil mehr prüft); der Schlüssel kommt aus `inhalte/themen/daten.darstellen.json` (Klasse 6) und wird auch von 6-klassenumfrage benutzt. Ob er in der Datenbank vorhanden ist, wurde hier nicht geprüft.
- 7-treffpunkt: Mit AB = 8 m und AC = 6 m ist β bei B rund 36,87° und γ bei C rund 53,13° (im Text waren sie vertauscht). b: „Bei A sind es 90°, bei C rund 53°. Wie groß ist β bei B ungefähr? Gib ganze Grad an.“ Ziel 37. c „Umkehrung des Satzes von Thales“, d „Nutze U = 2 · π · r und rechne mit π ≈ 3,14“. Zielwerte 4 / ca. 37 / 5 / 31,4 / Mitte von BC.
- Position der richtigen Auswahl-Option: Die App mischt Optionen in Expeditionen nicht (nur in Test-Sitzungen, `lernen.js`), vorher stand sie fast immer an erster Stelle. Jetzt verteilt (Index ab 0): pizzaabend b 2 und e 0, preisschilder d 1, rezept e 1, teppichboden e 2, regentonne e 2, groessenordnungen e 1, sparbuch e 2, klassenumfrage e 0, seerosenteich e 2, fliesenornament e 3, taxi_leihrad e 1, sportfest e 0, treffpunkt e 0.

## Offene Punkte

- Fachliche Gegenprüfung (Zweitmodell/Lehrkraft) steht aus; bei den 21 früheren hatten rund 20 % Textauflagen. Die Auflagen oben sind eingearbeitet, eine erneute Gegenprüfung steht aus. Besonders anschauen: Quartil-Verfahren in 7-sportfest (Median wird bei ungerader Anzahl nicht mitgezählt, nach der Schulbuch-Regel), Deutungs-Antworten in 6-sparbuch (e) und 7-taxi_leihrad (e). Die Verrat-Prüfung der Antwortlängen (`--verrat`) gilt für Themen-Dateien und wurde auf Expeditionen nicht angewendet.
- Keine Grafiken: Figuren (6-teppichboden, 7-fliesenornament, 7-treffpunkt) sind im Text beschrieben. Falls gewünscht, später `figur` ergänzen. 7-sportfest d braucht kein Diagramm (Häufigkeitstabelle im Text).
- 7-fliesenornament b beantwortet „1 Symmetrieachse“; Schülerinnen und Schüler können auch 0 oder 2 antworten, der Lösungsweg erklärt es.
- Stationen eintragen (`aufbau-vorschlag.json`, `tools/ex_stationen.py`, `lernen.js`, Test-Zählung „von 21/24“) und Einspielpakete: erst nach Entscheidung über den Datenbankstand; nichts davon wurde gemacht.
- Stellen im Schuljahr (Konzept 4.1/4.2) unverändert übernommen, nicht neu gerechnet.
