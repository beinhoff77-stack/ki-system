# Expeditionen in jedem Schuljahr – Bestandsaufnahme und Konzept

Stand 13.12.2026. Nur Konzept, kein Einspielpaket, keine Änderung an Datenbank, App oder Version.
Vorgabe des Nutzers: Expeditionen sollen **in jedem Schuljahr kommen, sinnvoll verteilt**, nicht „lange nichts, dann alles auf einmal“; **6 bis 8 je Schuljahr** wären optimal.
Keine Kinderdaten in dieser Datei. Alle Prozentwerte unten sind Anteile an den Etappen des Schuljahrs (siehe 2.1) und gelten für ein Kind, das den Lehrplan in der Lehrplan-Reihenfolge durcharbeitet.

Belegt = aus Datenbank (nur SELECT) oder Repo gelesen. Abgeleitet = aus Belegtem gerechnet. Offen = nicht geprüft.

## 1 So funktioniert es heute (belegt)

**Datenmodell.** `schule.expedition` (schluessel, klasse jsonb, titel, einleitung, grafik, voraussetzungen jsonb, status, version), Teile als Zeilen in `schule.aufgabe` mit `pool = 'expedition'`, `expedition_id`, `teil` (Migration `20261118_w176_t4_expeditionen.sql`). Je Kind und Expedition eine Zeile in `schule.expedition_angebot` (angeboten_am, spaeter_am, spaeter_bis; `20261125_ex_s_expedition.sql:34`).

**Wann gilt eine Expedition als angeboten?** Der Zustand wird **live berechnet**, nicht gespeichert: `schule.expedition_zustand` (`..._w176_t4_expeditionen.sql:149`) liefert `geschafft` (alle Teile erledigt), `begonnen` (mindestens ein Versuch), `angeboten` (wenn `expedition_voraussetzungen_ok`), sonst NULL. `expedition_voraussetzungen_ok` (`20261125_ex_f_expedition_familie.sql:25`) verlangt für **jede** Voraussetzung eine `karte_stand` mit `sitzt = true`, passendem Lernziel und gleicher Themen-Familie (`teil_stamm`). Es gibt **keine** Klassenprüfung, **keine** Obergrenze und **keine** Staffelung.

**Wann wird „geprüft“?** Trigger `karte_expedition_angebot` auf `karte_stand` (nach INSERT oder UPDATE von `sitzt`) ruft `expedition_angebot_ausloesen` → `expedition_angebot_pruefen(kind, thema)` (`20261125_ex_s_expedition.sql:63–98`). Die Funktion legt für **alle** jetzt erfüllten, noch nicht geschafften Expeditionen, die das gerade gelandete Thema in ihren Voraussetzungen haben, in einem Schritt eine Zeile an (`angeboten_am` = späteste Landung unter den Voraussetzungen). Ohne Landung (Teilung, „Kann schon“, neu eingespielte Expedition) entsteht keine Zeile; die Expedition erscheint trotzdem, weil der Zustand live berechnet wird (Zeitstempel fehlt dann).

**Mehrere gleichzeitig, Reihenfolge, „später“.** Beliebig viele. Sortierung in `expeditionen_kind` (`20261125_ex_s_expedition.sql:143`): begonnen, dann angeboten und nicht ausgeblendet, dann ausgeblendet, je nach `angeboten_am`, dann id. `expedition_stand` (`:169`) liefert `oben_id` (begonnen vor angeboten, älteste zuerst). „Später“ (`expedition_spaeter`, `:188`) setzt `spaeter_bis` auf das heutige Datum des Kindes; ausgeblendet ist die Expedition nur bis zum Ende dieses Kalendertags, am nächsten Tag ist sie wieder oben.

**Wo in der App?** `lernen.js`: Kind-Startseite und Abflugtafel zeigen **eine** große Karte (die oberste), weitere nur als Zeile „+k weitere“ bzw. im Reisepass (`lernExKarte` um Zeile 830–855, Reisekarte `:3316`, `:3339`); Ansicht „Expedition freigeschaltet“ nach der Landung (`:758–800`, `lernExNachLandung :808`); Stempel-Sammlung „Antarktis“ im Reisepass (`:1187–1243`, Station je Expedition, gruppiert nach `klasse`); Eltern und Lehrer: Lernstand `:6814`, Seite „Expeditionen“ `:6826`. Sterne: Regel `sterne_expedition_geschafft` / `_fehlerfrei` in `schule.regel` (live 200 / 300; Standardwert im Code 150 / 200, `wd_regel`-Rückfall und `lernen.js:763`).

**Filtert etwas nach Klasse?** Nein. `expedition.klasse` ordnet nur ein (Gruppen im Reisepass, Anzeige für Eltern); festgelegt in `inhalte/README.md:283` und `inhalte/AUFTRAEGE.md:1713` („reine Einordnung, kein Ausschluss“). Folge: Ein Kind bekommt jede Expedition, deren Voraussetzungen bei ihm sitzen, egal aus welcher Klasse.

**Sonderfall „Kann schon“.** Steht ein Block der Route auf `kann_schon`, gibt es dort keine Karten; die Voraussetzungen aus diesem Block gelten nie als erfüllt (die Prüfung liest nur `karte_stand`).

**Wie sind die 21 gebaut?** 10 × Klasse 5 (`5-*.json`), 11 × Klasse 8 (`8-*.json`), alle `freigegeben`, Version 2. 3 bis 5 Voraussetzungen, 4 bis 5 Teile (K5: 4–5, K8: 4). Teil-Typen insgesamt 47 `zahl`, 27 `auswahl`, 16 `luecken`; keine Expedition-Grafik, 15 Teile mit Grafik; Stufe je Teil nicht gesetzt (Teile steigen von a nach d). Einleitung 151 bis 305 Zeichen. Autor: „Claude (Expeditionen Klasse 5)“ bzw. „Claude (Auftrag Expeditionen Klasse 8)“, ein Chat je Klasse (Zweige `expedition-kl5`, `expedition-kl8`, Meldungen `inhalte/postfach/expedition-kl*.md`), alle 20 am 18.11.2026, Korrekturen nach fachlicher Prüfung (Prüfergebnis 853: 17 von 21 freigabereif, 4 mit Textauflagen) am 20.11.

**Quelle, Werkzeug, Hausregeln.**
- Quelle: `inhalte/expeditionen/<klasse>-<name>.json`, erzeugt von `inhalte/generatoren/expedition_<name>.py` (Helfer `_exp8.py`, `_expedition_kl5.py`; Lösungen rechnet das Programm mit `Fraction`).
- Prüfen: `python3 -I tools/inhalt_pruefen.py inhalte/expeditionen/<datei>.json` (oder `--alle`); prüft Felder, Voraussetzungen gibt es, Plan-Klasse jedes Themas ≤ Klasse der Expedition, Bezug jedes Teils in den Voraussetzungen, Nachrechnen (`c`), keine doppelten Fragetexte, mindestens 3 Themen (H12).
- Import: `schule.expedition_importieren(p jsonb, p_status)` (`20261119_w176_h_sollte.sql:19`, H12-Härtung: 3–5 Teile, mindestens 3 Themen, Lernkarten gültig, Freigabe nur mit freigegebenen Bezugs-Flügen). Register/Paket: `tools/aufgaben_register.py` nimmt die JSON-Dateien auf (Schlüssel `X:<Expedition>:<Teil>`).
- Stationen: `tools/ex_stationen.py` erzeugt aus `inhalte/reise/aufbau-vorschlag.json` (21 Antarktis-Stationen, Reihenfolge = Stationsnummer) den Block `LERN_EX_STATIONEN` in `lernen.js`. Eine Expedition ohne Station fällt in der App auf den Titel zurück (`lernen.js:1200`), erscheint also trotzdem.
- Hausregeln: `inhalte/README.md:247–286` (Format, Regeln, kein Folgefehler-Domino, nur App-Antwortformen, kein Selbstzeichnen, keine Namen realer Personen), `inhalte/AUFTRAEGE.md:1640–1660` (Auftrag, u. a. „jede Voraussetzung mindestens 3 Themen“, „Schwierigkeit steigt von a nach d, letzter Teil Deutung/Entscheidung“), `inhalte/plan/aufgabentexte-regeln.md` (R1/R2: Variable in einer Rate einführen, benannte Darstellungen bekannt oder sichtbar), `inhalte/pruefung/kind/expedition/umsetzung.md` (Kinderseite).
- Bekannte Lücke im Prüfskript: Voraussetzungen aus Teil-Themen (`..._teil2`, `..._teil3`) meldet `inhalt_pruefen.py` als „Thema gibt es nicht in inhalte/themen“ (heute schon bei `8-schulfest`). Für Vorschläge mit Teil-Themen (unten 7-2, 7-3) muss das Skript zuerst das Basis-Thema auflösen (wie `ex_stationen.py`, `re.sub(r'_teil\d+$', ...)`).

## 2 Verteilung heute

### 2.1 Wie die Stelle im Schuljahr bestimmt wird (abgeleitet)

Es gibt keine feste „Standard-Route“ im Code: Die Route eines Kindes ist ein Plan (`schule.route`, gesetzt über `plan_setzen_intern`, z. B. nach `inhalte/plan/lehrplan-kinder-entscheidung.md` mit Wechsel der Gebiete). Für die Verteilung nehme ich die **Lehrplan-Reihenfolge**: Jahrgang je Schulart aus `schule.thema_jahrgang(thema)` (Plan-Klasse aus Lehrplanzuordnung oder `klasse_fest`), Reihenfolge innerhalb des Jahrgangs aus `thema.lehrplan_reihenfolge`. Die Stelle einer Etappe ist (Etappen davor + Platz der Etappe im Thema) / alle Etappen des Jahrgangs. Eine Expedition geht auf, wenn ihre **letzte** Voraussetzung gelandet ist. Annahme: gleichmäßiges Tempo, Anteil der Etappen ≈ Anteil der Zeit. Schuljahr = 38 Schulwochen.
Etappen je Jahrgang (Gymnasium Bayern): Klasse 6 = 83, Klasse 7 = 77 Etappen.

### 2.2 Klasse 5 (10 Expeditionen) – klumpt spät

| Stelle im Jahr | Expedition |
|---|---|
| 55 % | 5-pyramide |
| 75 % | 5-roemerstrasse |
| 77 % | 5-uhrturm, 5-kettennachricht, 5-schatzsuche, 5-wetterstation |
| 79 % | 5-oase |
| 82 % | 5-flug_toronto |
| 91 % | 5-zeltplatz |
| 98 % | 5-aquarium |

Nichts in der ersten Jahreshälfte, dann 9 von 10 im letzten Viertel (Wochen 28–37), davon vier am selben Punkt. Ursache: `groessen.einheiten:zeit` (74–80 %) steckt in 5 Expeditionen, `groessen.einheiten` und `groessen.proportional` stehen im Lehrplan von Klasse 5 ganz hinten.

### 2.3 Klasse 8 (11 Expeditionen) – klumpt früh, dann Lücken

| Stelle im Jahr | Expedition |
|---|---|
| 30 % | 8-kerzen, 8-handytarif, 8-roller |
| 33 % | 8-garten |
| 37 % | 8-radtour, 8-klassenfahrt |
| 56 % | 8-schuelerzeitung |
| 81 % | 8-saftbar, 8-schulfest |
| 95 % | 8-zelt |
| 97 % | 8-pool |

Nichts vor 30 %, dann 6 zwischen 30 und 37 % (Wochen 11–14), danach 19 Wochen Pause bis auf eine, dann 4 in den letzten sechs Wochen. Ursache: `gleichungen.ungleichungen:sachaufgabe` (30 %) ist Voraussetzung von 7 der 11.

### 2.4 Klassen 6, 7, 9, 10: keine Expeditionen. Für ein Kind dieser Klassen kommt nichts, außer es hat Stoff aus Klasse 5 oder 8 gelandet.

## 3 Zielbild je Klassenstufe (Gymnasium Bayern)

Ziel: **6 bis 8 Expeditionen je Schuljahr**, etwa alle 4 bis 6 Wochen Stoff eine, mit etwas im ersten Drittel, in der Mitte und am Ende. Jede Expedition hat 3 bis 5 Teile, mindestens 3 Themen, und ihre letzte Voraussetzung liegt an der geplanten Stelle; ältere Voraussetzungen dürfen aus dem Vorjahr kommen (Vorgabe für Bau: höchstens eine pro Expedition aus einem früheren Jahrgang).

| Klasse | Heute | Ziel | Weg dorthin (ohne Löschen) |
|---|---|---|---|
| 5 | 10, erste bei 55 % | 7 | 1 neue früh (Zahlen/Koordinaten, ca. 25 %), 3 bestehende mit anderer Voraussetzung statt `groessen.einheiten:zeit` (Version 3: oase, wetterstation, kettennachricht) → früher; vier späte als „Zusatz“ (Staffel, siehe 5) |
| 6 | 0 | 8 | 8 neue (Abschnitt 4.1) |
| 7 | 0 | 8 | 8 neue (Abschnitt 4.2) |
| 8 | 11, erste bei 30 % | 8 (+3 Zusatz) | 1 neue früh (ca. 10 %: Funktionsbegriff + Stoff Kl. 6/7), Staffel gleicht 30–37 % aus; kerzen, roller, radtour als „Zusatz“ |
| 9 | 0 | 8 (Skizze 4.3) | neue |
| 10 | 0 | 8 (Skizze 4.3) | neue |

**Realschule und IB.** Die Voraussetzungen sind schulartunabhängig (Thema + Lernziel), aber der Zeitpunkt hängt am Lehrplan der Schulart. Beispiel aus `thema_jahrgang`: `terme.umformen_teil2` liegt am Gymnasium in Klasse 7, an der Realschule in Klasse 8 und im IB in MYP 4 (= Klasse 9); `finanzen.zinsen` Gym 6, RS 7, IB MYP 4. Das Feld `klasse` der Expedition trägt je Schulart eine Zahl (z. B. `{"gym_by": 7, "rs_by": 8, "ib_myp": 9}`). Die Tabelle in 4.1 und 4.2 nennt das Freischaltjahr für RS und IB (Klasse = MYP + 5; „–“ = Thema steht im IB-Lehrplan nicht, die Expedition ginge dort nicht auf). Für RS und IB ist ein eigener Satz mit eigener Stelle im Jahr später sinnvoll; die Gymnasium-Vorschläge gehen aber auch dort auf, nur in anderen Jahren.

## 4 Vorschläge

Alle Voraussetzungen unten sind gegen die Datenbank geprüft: Thema und Lernziel gibt es, Einheit `freigegeben`, jede Etappe hat 34 bis 53 freigegebene Aufgaben; Plan-Klasse jedes Themas ≤ Klasse der Expedition (mit `inhalt_pruefen.py`-Logik gerechnet, außer Teil-Themen, siehe 1). Titel sind Arbeitstitel. „Stelle“ = Prozent des Schuljahrs, in dem die letzte Voraussetzung landet (Woche = % × 0,38).

### 4.1 Klasse 6 (8 Vorschläge)

| Nr | Arbeitstitel | Alltagsgeschichte | Voraussetzungen (thema.lernziel) | Stelle | Woche | RS / IB |
|---|---|---|---|---|---|---|
| 6-1 | Pizzaabend | Eine Pizza und ein Blech werden unter Gästen geteilt, verglichen und für mehr Personen umgerechnet | bruch.brueche.bruchteil_von · bruch.brueche.vergleichen · groessen.proportional.dreisatz (Kl. 5) · zahlen.teilbarkeit.vielfache (Kl. 5) | 13 % | 5 | 6 / 7 |
| 6-2 | Preisschilder | Preise werden gerundet, als Bruch und Dezimalzahl verglichen, Waren nach Gewicht sortiert | bruch.dezimal.runden · bruch.dezimal.dezimal_zu_bruch · bruch.brueche.vergleichen · groessen.einheiten.masse (Kl. 5) | 23 % | 9 | 6 / 7 |
| 6-3 | Rezept für die Klassenfeier | Ein Rezept für 4 wird auf 18 Personen umgerechnet, mit Brüchen und Dezimalzahlen | bruch.brueche.gemischte_zahlen · bruch.rechnen.brueche_mal · bruch.rechnen.dezimal_mal · groessen.proportional.dreisatz (Kl. 5) | 34 % | 13 | 6 / 7 |
| 6-4 | Teppichboden | Ein Zimmer mit Nische bekommt Boden, die Fläche und der Preis werden berechnet | messen.flaechen_vielecke.trapez · messen.flaechen_vielecke.zusammengesetzt · messen.flaechen.rechteck (Kl. 5) · bruch.rechnen.dezimal_mal | 48 % | 18 | 6 / – |
| 6-5 | Regentonne | Eine Regentonne wird mit Gießkannen gefüllt; Liter, Volumen und Zeit | messen.volumen.liter · messen.volumen.zusammengesetzt · messen.flaechen_vielecke.oberflaeche · groessen.einheiten.zeit (Kl. 5) | 59 % | 22 | 6 / – |
| 6-6 | Größenordnungen | Vom Haar bis zur Entfernung zum Mond: Zehnerpotenzen und kleine Zahlen | zahlen.potenzen_zehner.gross_wissenschaftlich · zahlen.potenzen_zehner.klein_wissenschaftlich · terme.potenzgesetze.negativer_exponent · zahlen.potenzen_basis.zehner (Kl. 5) | 71 % | 27 | 7 / 9 |
| 6-7 | Sparbuch und Sonderangebot | Zinsen eines Sparbuchs gegen einen Rabatt abwägen | bruch.prozent.rabatt_aufschlag · finanzen.zinsen.jahreszinsen · finanzen.zinsen.zinssatz · bruch.dezimal.runden | 86 % | 33 | 7 / 9 |
| 6-8 | Klassenumfrage | Eine Umfrage wird ausgezählt, als Diagramm gezeigt und mit dem Mittelwert zusammengefasst | daten.darstellen.relative_haeufigkeit · daten.darstellen.kreisdiagramm · daten.kennwerte.mittelwert · bruch.prozent.prozentsatz | 98 % | 37 | 7 / 7 |

Abstand der Stellen: 13, 23, 34, 48, 59, 71, 86, 98 % (Lücken 8 bis 15 Punkte, im Schnitt alle 4,5 Wochen).
Hinweis: 6-1 bis 6-5 und 6-6 haben je eine Voraussetzung aus Klasse 5; wer dort „Kann schon“ gesetzt hat, bekommt sie nur mit Regel (ii) (Abschnitt 5). Wer sie nicht will, kann diese Etappe durch eine aus Klasse 6 ersetzen (z. B. in 6-1 `bruch.brueche.anteil_bestimmen`).

### 4.2 Klasse 7 (8 Vorschläge)

| Nr | Arbeitstitel | Alltagsgeschichte | Voraussetzungen (thema.lernziel) | Stelle | Woche | RS / IB |
|---|---|---|---|---|---|---|
| 7-1 | Seerosenteich | Die Seerosen im Teich verdoppeln sich jede Woche; Term und Potenz beschreiben das Wachstum | terme.aufstellen.sachsituation · terme.aufstellen.muster · terme.potenzgesetze_natuerlich.anwenden · terme.umformen.zusammenfassen | 16 % | 6 | 7 / 8 |
| 7-2 | Spielplatz-Umbau | Ein Spielplatz wird auf jeder Seite verlängert; der Flächenterm wird ausmultipliziert und ausgeklammert | terme.umformen.ausmultiplizieren · terme.umformen_teil2.summe_mal_summe · terme.umformen_teil2.ausklammern · messen.flaechen_vielecke.zusammengesetzt (Kl. 6) | 23 % | 9 | 8 / – |
| 7-3 | Fliesenornament | Ein Muster auf Fliesen entsteht durch Spiegeln und Verschieben im Koordinatensystem | abbildungen.kongruenz.achsenspiegelung · abbildungen.kongruenz.symmetrie · abbildungen.kongruenz_teil2.verschiebung · geometrie.grundbegriffe.koordinaten (Kl. 5) | 35 % | 13 | 7 / 8 |
| 7-4 | Pflasterplatz | Ein Platz wird mit Sechsecken gepflastert; Winkel an den Ecken, Fläche und Aufpreis | geometrie.winkelsaetze.innenwinkelsumme · geometrie.winkelsaetze.vieleck · messen.flaechen_vielecke.zusammengesetzt (Kl. 6) · bruch.prozent.rabatt_aufschlag (Kl. 6) | 52 % | 20 | 7 / – |
| 7-5 | Taxi oder Leihrad | Zwei Tarife mit Grundgebühr, die Gleichung sagt, wann sie gleich viel kosten | gleichungen.linear.beide_seiten · gleichungen.linear.sach · terme.umformen.ausmultiplizieren · terme.aufstellen.uebersetzen | 64 % | 24 | 7 / 7 |
| 7-6 | Preisentwicklung | Ein Preis steigt zweimal und fällt einmal; Mehrfach-Prozent, Rückrechnen, Zinsen | bruch.prozent_grundwert.zurueck · bruch.prozent_grundwert.mehrfach · bruch.prozent.rabatt_aufschlag (Kl. 6) · finanzen.zinsen.zinssatz (Kl. 6) | 71 % | 27 | 7 / 9 |
| 7-7 | Sportfest-Auswertung | Zwei Klassen laufen 60 m; Median und Quartile entscheiden, wer schneller ist | daten.boxplot.median · daten.boxplot.quartile · daten.kennwerte.mittel_tabelle (Kl. 6) · daten.darstellen.saeulendiagramm (Kl. 6) | 79 % | 30 | 7 / 9 |
| 7-8 | Treffpunkt im Park | Ein Treffpunkt gleich weit von drei Bänken: Mittelsenkrechte, Umkreis, Thaleskreis | abbildungen.kongruenz.mittelsenkrechte · geometrie.konstruktion.planfigur · geometrie.kreis.thales · geometrie.kreis.umkreis_inkreis | 100 % | 38 | 7 / 9 |

Stellen: 16, 23, 35, 52, 64, 71, 79, 100 % (Lücken 7 bis 18 Punkte). Zeitlich nahe beieinander sind die Voraussetzungen innerhalb einer Expedition bewusst nicht alle, aber die **späteste** liegt an der geplanten Stelle, und frühere stammen höchstens aus dem Vorjahr oder aus früheren Themen desselben Jahres.
Für Kinder mit „Kann schon“ vor allem in `terme.aufstellen` (7-1, 7-5) ist Regel (ii) nötig.

### 4.3 Klasse 9 und 10 (nur Skizze, je 8; Stelle nach `lehrplan_reihenfolge`)

| Klasse 9 (Stelle) | Themenfeld |
|---|---|
| ca. 13 % | Quadratwurzeln und reelle Zahlen: Seitenlänge aus Fläche |
| ca. 29 % | Parabel und quadratische Gleichung: Wurf, Brückenbogen, Fläche |
| ca. 35 % | Gleichungssysteme mit 3 Unbekannten: gemischte Eintrittspreise |
| ca. 45 % | Wahrscheinlichkeit verknüpfter Ereignisse: Pfadregeln, Spiel |
| ca. 53 % | Ähnlichkeit und Strahlensatz: Schatten, Modell |
| ca. 68 % | Potenzfunktionen und rationale Exponenten: Skalierung, Wachstum |
| ca. 86 % | Pythagoras und Trigonometrie im rechtwinkligen Dreieck: Leiter, Rampe |
| ca. 100 % | Allgemeine Trigonometrie und Gleichungen: Vermessung |

| Klasse 10 (Stelle) | Themenfeld |
|---|---|
| ca. 11 % | Exponentialfunktion und Logarithmus: Wachstum, Zerfall |
| ca. 21 % | Exponentialgleichungen: Zinseszins, Abkühlung |
| ca. 35 % | Mehrstufige Zufallsexperimente |
| ca. 44 % | Simulation: Zufall am Computer, Näherungswerte |
| ca. 57 % | Sinus und Kosinus: Gezeiten, Riesenrad |
| ca. 76 % | Ganzrationale Funktionen und Polynomgleichungen: Verpackung, Optimierung |
| ca. 89 % | Schrägbilder und Raumdarstellung |
| ca. 100 % | Pyramide, Kegel, Kugel: Körperberechnung |

## 5 Regeln gegen „lange nichts, dann alles auf einmal“

Heute entscheidet allein die Landung. Die Vorschläge in 3 und 4 beheben die **Lage** der Expeditionen im Jahr; die Regeln hier verhindern, dass ein Kind, das schnell lernt oder viel auf einmal nachholt, alles gleichzeitig bekommt.

### (i) Staffelung der Angebote – empfohlen
**Regel.** Höchstens eine neue Expedition je N Lerntage; die mit der ältesten erfüllten Voraussetzung zuerst; die übrigen warten. N einstellbar (Vorschlag: 15 Lerntage ≈ 3 Wochen; für 6 bis 8 je Jahr geht 15 bis 20).
**Vorteile.** Wirkt für jedes Kind und jede Klasse, auch für schnelle Kinder, ohne Inhalte zu ändern; nimmt dem Zeitpunkt der Landung den Einfluss.
**Nachteile.** Gleicht Klumpen nur aus, indem sie nach hinten schiebt: Was im Jahr nicht mehr drankommt, läuft ins nächste. Ohne Zusatzregel (iii) und ohne „Zusatz“-Kennzeichnung können sich Reste aus Klasse 5 vor die Klasse-6-Expeditionen stellen.
**Umbau.** Datenbank: Spalte `bereit_am` in `schule.expedition_angebot` (heute `angeboten_am NOT NULL` = Landung), `expedition_angebot_pruefen` legt weiter an, aber `angeboten_am` bleibt leer; neue Funktion `expedition_angebot_nachziehen(kind)` vergibt `angeboten_am`, wenn seit der letzten Vergabe N Lerntage (`schule.lerntag`) vergangen sind; aufgerufen aus dem Trigger **und** aus `schule.lerntag_aus_versuch` (einmal je Lerntag, schreibender Weg); `expedition_zustand`/`expeditionen_kind`/`expedition_stand` zeigen „angeboten“ nur mit `angeboten_am`; Regel `expedition_abstand_lerntage` in `schule.regel` (+ Eintrag im Einstellungskatalog). App: klein (Wartende als „bald“ in der Sammlung statt „gesperrt, noch 0 Etappen“; ohne diese Änderung zeigt `lernen.js:1187 ff.` einen irreführenden Text). Rauchtest `ex_s_rauchtest.sql` anpassen.

### (ii) „Kann schon“ und gesetzte Etappen zählen als erfüllt, nur für Expeditionen der eigenen Klassenstufe und darüber
**Vorteile.** Ein Kind, das früheren Stoff übersprungen hat, bekommt Expeditionen mit Voraussetzungen in diesen Blöcken, statt dass sie dauerhaft unerreichbar bleiben (heute: kein Kartenbestand, also nie erfüllt). Die Expedition prüft nebenbei, ob das „Kann schon“ stimmt; Fehler machen die Etappe nur fällig (H8), öffnen nie.
**Nachteile.** Ohne Klassengrenze würden alle tieferen Expeditionen auf einen Schlag aufgehen (Gegenmittel: die Grenze im Auftrag). Teile wären gewertet, ohne dass eine gelandete Etappe da ist (`expedition_buchen` aktualisiert nur vorhandene Karten, `expedition_etappe` fällt auf die Einheit zurück; Verhalten bei fehlender Karte nicht geprüft).
**Umbau.** `expedition_voraussetzungen_ok`: zusätzlich „oder Route des Kindes hat den Block mit `kann_schon` bzw. das Thema in `kann_schon_themen`“, und nur wenn `expedition.klasse[schulart] >= kind.klasse`; dieselbe Bedingung in der H9-Prüfung der Teile. Keine App-Änderung. Zusätzlich ein Auftrag für Test mit fehlender Karte.

### (iii) Expeditionen deutlich unter der Klassenstufe nicht anbieten
Nicht anbieten, wenn `expedition.klasse[schulart] < kind.klasse − D` (Vorschlag D = 2, einstellbar). Für Kinder, die Stoff nacharbeiten (Arbeitsstufe unter der Schulklasse), D bewusst großzügig lassen.
**Vorteile.** Verhindert, dass ein Kind der Klasse 8 plötzlich Klasse-5-Expeditionen bekommt (nützlich zusammen mit (ii)); stoppt Reste aus tieferen Klassen nach (i).
**Nachteile.** Filtert auch Expeditionen, die für nachholende Kinder sinnvoll wären; `klasse` wird erstmals ausschlaggebend (Änderung der Festlegung H9 „nur Einordnung“).
**Umbau.** Filter in `expeditionen_kind`, `expedition_stand` und `expedition_angebot_pruefen` (Join auf `lernender.klasse`, `lernender.schulart`; fehlt die Schulart in der `klasse`-Map: Wert der ersten Schulart). Keine App-Änderung.

### (iv) Weitere Ideen
- **Kern und Zusatz.** Spalte `rolle` ('kern' | 'zusatz') in `schule.expedition`; Zusatz kommt nur dran, wenn keine Kern-Expedition wartet. Damit lassen sich vorhandene Expeditionen **ohne Löschen** aus dem Takt nehmen (Klasse 5: vier späte, Klasse 8: drei aus dem 30-%-Klumpen). Umbau: eine Spalte, Sortierung in (i).
- **Eine zur Zeit.** Keine neue Expedition, solange eine angebotene noch nicht begonnen ist (auch ohne Lerntag-Zähler). Einfacher als (i), bremst aber langsame Kinder.
- **Jahreskappe.** Höchstens M (Vorschlag 8) neue Expeditionen je Klassenstufe und Kind; der Rest bleibt in der Sammlung sichtbar, aber unangeboten.
- **Bau-Regel „Stelle eintragen“.** `tools/inhalt_pruefen.py` rechnet für jede neue Expedition die Stelle im Schuljahr (Lehrplan-Reihenfolge) und warnt, wenn eine andere Expedition derselben Klasse weniger als 8 Prozentpunkte entfernt liegt oder die Voraussetzungen mehr als 30 Prozentpunkte auseinanderliegen. Verhindert neue Klumpen schon beim Bau.
- **Anbieten am Flugende.** Ursprüngliche Idee im Auftrag („am Ende eines Flugs“): Angebot erst, wenn der Flug mit der letzten Voraussetzung abgeschlossen ist, nicht schon nach der Etappe. Weniger Unterbrechungen, aber Verzögerung.

### Empfehlung
1. **(i) mit N = 15 Lerntagen** plus **(iv) Kern/Zusatz** und **(iii) mit D = 2**: gleichmäßig für alle Kinder und Klassen, vorhandene Expeditionen bleiben erhalten.
2. **(ii) erst danach**, weil sie vor allem Kindern mit „Kann schon“ hilft und selbst ein Testthema braucht (fehlende Karten).
3. **Neue Expeditionen** (Abschnitt 4) für Klassen 6 und 7, zwei bis drei früh in Klasse 5 und eine früh in Klasse 8.

### Durchrechnung der Staffelung (abgeleitet)
Annahme: 38 Schulwochen, gleichmäßiges Tempo, Abstand N in Wochen (15 Lerntage ≈ 3, 20 ≈ 4). Angebote in Schulwochen, älteste zuerst.

| Satz | ohne Staffel | N = 3 Wochen | N = 4 Wochen |
|---|---|---|---|
| Klasse 5 heute (10) | 21 28 29 29 29 29 30 31 35 37 (alle 10 im Jahr, erste erst in Woche 21) | 21 28 32 34 38 … (5 im Jahr, 5 laufen ins Folgejahr) | 21 28 32 36 … (4 im Jahr) |
| Klasse 8 heute (11) | 11 11 11 13 14 14 21 31 31 36 37 | 11 14 17 20 23 26 29 32 35 38 41 (9 im Jahr, gleichmäßig) | 11 15 19 23 27 31 35 … (7 im Jahr, 4 laufen ins Folgejahr) |
| Klasse 6 neu (8) | 5 9 13 18 22 27 33 37 | unverändert | unverändert |
| Klasse 7 neu (8) | 6 9 13 20 24 27 30 38 | unverändert | 6 10 14 20 24 28 32 38 |

Ergebnis. Die neuen Sätze für Klasse 6 und 7 brauchen die Staffel nicht (größte Lücke 6 bis 8 Wochen). Klasse 8 bekommt mit N = 3 Wochen einen Takt von 3 Wochen ab Woche 11 (9 im Jahr; die letzten zwei beginnen das nächste Jahr, dort Zusatz). Klasse 5 bleibt auch mit Staffel in den ersten 20 Wochen leer und läuft mit den Resten ins nächste Jahr: Nur zusätzliche frühe Expeditionen (Abschnitt 3) und der Umbau der Voraussetzung `groessen.einheiten:zeit` lösen das.

## 6 Womit man anfangen sollte

Damit Kinder, die Stoff der Klassen 6 und 7 schon gelandet haben, bald eine erste sinnvolle Expedition bekommen, zuerst diese drei Klasse-7-Vorschläge bauen:
1. **7-2 Spielplatz-Umbau** – Voraussetzungen aus Terme umformen (Stelle 23 %) und Flächen Klasse 6; früh im Jahr, ohne Kann-schon-Abhängigkeit.
2. **7-6 Preisentwicklung** – Voraussetzungen nur aus Prozent und Zinsen (Klasse 6 und 7), ohne Kann-schon-Abhängigkeit.
3. **7-4 Pflasterplatz** – eine Voraussetzungsgruppe liegt in den Winkelsätzen (Stelle 52 %); passt, wenn dieser Flug bald ansteht.
Außerdem ist **6-8 Klassenumfrage** für Kinder, die Klasse 6 abgeschlossen haben, sofort einsetzbar. 

## 7 Aufwand für den Bau einer Expedition nach dem vorhandenen Muster (abgeleitet aus 20 Bauten am 18.11.2026)

| Schritt | Umfang |
|---|---|
| Generator `expedition_<name>.py` | 3–5 Teile, Lösungen mit `Fraction`/`round(...)` gerechnet, Asserts; Vorbild `expedition_pool.py` (49 Zeilen, 4 Teile) |
| Texte | Einleitung 2–4 Sätze; je Teil Frage, Lösungsweg (Gegeben/Gesucht/Ansatz/Rechnung/Antwort), Tipp; Regeln R1/R2 und „kein Folgefehler-Domino“ |
| Selbstprüfung | `inhalt_pruefen.py` OK (bei Teil-Themen erst Skript anpassen, siehe 1) |
| Fachliche Prüfung | Gegenprüfung (ChatGPT): bei den bisherigen 21 hatten 4 Textauflagen, also mit etwa 20 % Nachbesserung rechnen |
| Paket/Import | JSON nach `inhalte/expeditionen/`; Register `tools/aufgaben_register.py` nimmt sie auf; Import `schule.expedition_importieren` durch die Werkstatt (Sperre nötig); Status `freigegeben` nur bei freigegebenen Bezugs-Einheiten (alle Vorschläge erfüllt) |
| Station | Eintrag in `inhalte/reise/aufbau-vorschlag.json` (Station mit Koordinaten) und `python3 -I tools/ex_stationen.py` (ändert `lernen.js`, also Version/Cache und Test-Zählung „von 21“ in `tests/lernen.test.cjs`); ohne Station zeigt die App den Titel (Rückfall, keine Karte) – Version/Cache dann nicht nötig |
| Tests | App-Tests zählen „21 Stationen“ fest (`tests/lernen.test.cjs:1740 ff.`); bei neuen Stationen anpassen |

Zeit: 20 Expeditionen entstanden in zwei Chats an einem Tag, ein Commit je Expedition. Für 16 Vorschläge (Klasse 6 und 7) damit etwa zwei Chats und ein Tag Prüfung und Einspielen; für Klasse 9 und 10 ebenso, zusätzlich Prüfung der Voraussetzungen (Teil-Themen).

## 8 Offen, nicht geprüft

- Realer Zeitbedarf je Kind gegenüber dem Lehrplan-Anteil (Annahme: gleichmäßig). Die tatsächliche Tagesleistung eines Kindes liegt weit über dem Schultempo; die Staffel nach Lerntagen ist deshalb die richtige Achse, nicht die Etappenzahl.
- Verhalten von `expedition_buchen`/`karte_faellig_machen` ohne vorhandene Karte (Regel ii).
- Wie die App die neuen Stationen auf der Antarktis-Karte platziert (nur Rückfall gelesen, `lernen.js:1200`).
- Realschul- und IB-Sätze: nur Freischaltjahr abgeleitet, keine eigene Stelle im Jahr gerechnet.
- Alle Zahlen in 4 verwenden `lehrplan_reihenfolge` der Schulart `gym_by`; die Pläne einzelner Kinder weichen davon ab.
