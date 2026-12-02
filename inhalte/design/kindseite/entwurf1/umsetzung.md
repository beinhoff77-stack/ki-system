# Kind-Seite des Lehrers, Reiter „Überblick“ – Entwurf 1

Klickbarer Entwurf (`index.html`, Daten in `daten.js`, alles erfunden: Testkind, Mathe Klasse 8, 10 Lerntage, „heute“ = Mi 2.12.2026). Optik wie in der App: echte `style.css`, Kopf wie `lernKindKopf`, Karten wie `lw-ue-karte` (Überschrift `lw-ue-h`, Nummernkreis `lw-nr`, Gerade dran blau, Diese Woche mit grünem Rand bei „zuletzt heute“). Bilder in `bilder/` (390 / 820 / 1280): `01-zugeklappt` (Standard: nur der neueste Tag offen), `01b-alle-tage-zu`, `02-aufgeklappt` (zwei Tage, Flüge und „Als nächstes“ offen), `03-aeltere` („Ältere anzeigen“ offen).

## Aufteilung der Seite (Vorschlag)
- **Oben zwei flache Streifen** statt zwei großer Karten: „Gerade dran: Formeln umstellen · 0/5 Etappen · [Im Lehrplan öffnen]“ und „Diese Woche: 5 Lerntage · 205 Bordkarten · 85 % richtig · zuletzt heute“. Je eine bis zwei Zeilen (ca. 60 bzw. 45 px statt der bisherigen Kartenhöhe); die Tipp-Fläche „Im Lehrplan öffnen“ bleibt 44 px hoch. Der Platz geht an die beiden Listen darunter.
- **Laptop (ab 1100 px): zwei Spalten.** Reihe 1: die zwei Streifen nebeneinander. Reihe 2: links „Zuletzt geschafft · je Tag“ (breiter, 1,5 : 1, weil es die längste und meistgelesene Liste ist), rechts „Als nächstes“ samt „Fahrplan ändern“. So sieht man Vergangenheit und Zukunft ohne Scrollen nebeneinander.
- **Tablet und Handy: eine Spalte in der Reihenfolge** Gerade dran → Diese Woche → Als nächstes → Zuletzt geschafft. Begründung: „Als nächstes“ ist kurz (drei Zeilen, ca. 190 px) und gehört zu „Gerade dran“; die lange, aufklappbare Tagesliste steht ganz unten und schiebt nichts weg.
- Nicht gezeichnet, in der App unverändert darunter: „Zu besprechen“ und „Stand“.

## Zuletzt geschafft · je Tag
- Je Tag eine Zeile: **Datum, Wochentag, „heute/gestern“, Summe** („4 Etappen“, „3 Etappen · 1 Flugtest“). Tag antippen klappt die Flüge dieses Tages auf (Standard: nur der neueste Tag offen, damit die Liste zugeklappt niedrig bleibt), jeden Flug kann man weiter zu seinen Etappen aufklappen. Etappenzeile: Titel und kleine Marke **gelandet** (grün) oder **wieder gelandet** (warm, nach Nachbessern). Ein Flug mit Flugtest trägt die Marke **★ Flugtest bestanden** schon zugeklappt; aufgeklappt steht zusätzlich eine Zeile „Flugtest – bestanden“.
- **Letzte 7 Kalendertage** sichtbar, alles Ältere hinter „Ältere anzeigen · n Lerntage“ (gleiche Darstellung, „Ältere ausblenden“).
- **Tage ohne Landung: schmale graue Zeile, nicht weglassen.** Begründung: Lücken sind für den Lehrer genau die Information („Warum war am Montag nichts?“) und kosten nur ca. 26 px; aufeinanderfolgende gleiche Tage werden zu einer Zeile zusammengefasst („Do 19.11. – Fr 20.11. · kein Lerntag“). Zwei Fälle: „kein Lerntag“ und „Lerntag, keine Landung“ (gelernt, aber nichts geschafft).

## Als nächstes
Die nächsten 3 Flüge des Fahrplans, eine Zeile je Flug: Platz-Nummer, Titel, „2 von 5“ mit Minibalken (gelandete von allen Etappen). Aufklappen zeigt die Etappen (Unterthemen) mit „gelandet“ oder „offen“. „Fahrplan ändern“ bleibt unverändert (hier nur Platzhalter-Hinweis).

## Höhen (gemessen, Bereich der Karten)
Standard (neuester Tag offen): 942 px bei 390, 904 bei 820, 614 bei 1280. Alle Tage zu: 850 / 812 / 522. Alles ohne Querrollen, Tipp-Flächen ≥ 44 px, keine Konsolenfehler (geprüft 390/820/1280).

## Was der Server liefern müsste
1. **Landungen mit Datum und Etappe:** je Etappe `sitzt_am` (Datum, nicht nur Tag-Text), `einheit_id`/Flug-Titel, Etappentitel. Heute liefert `lernGeschaffteFluege` nur geschaffte **Flüge** (Datum der letzten Landung); nötig ist die Liste der **Etappen-Landungen** der letzten ca. 14 Tage.
2. **Landungsart je Landung:** normal / wieder gelandet (nach Nachbessern oder „wieder da“) – unklar, ob der Server das heute unterscheidet.
3. **Flugtest-Ergebnisse mit Datum** (bestanden am …; nicht bestanden gehört nicht in „geschafft“).
4. **Lerntage** (Datum je Lerntag, existiert als `ls.lerntage`), damit „kein Lerntag“ und „Lerntag, keine Landung“ unterscheidbar sind.
5. **Fahrplan:** je Flug die Etappenliste mit gelandet/offen (liegt im Fahrplan/`schule_lernstand` vor, für die nächsten 3 Flüge mitliefern).
6. **Zeitzone:** Tag = Lerntag des Kindes (Mitternacht welcher Zone?).

## Offene Fragen
1. Welche Landungsarten gibt es wirklich (gelandet, wieder gelandet, „kann schon“, durch Flugtest)? Brauchen wir mehr Marken?
2. Soll „kann schon“ (ohne Datum) in der Tagesliste vorkommen oder weiter nur als eigene Zeile „ohne Datum“ unten?
3. Zählt ein Tag mit 23:30 Uhr Landung zum nächsten Tag (Lerntag-Grenze)?
4. Stimmt die Reihenfolge am Handy (Als nächstes vor Zuletzt geschafft)? Alternativ Zuletzt geschafft zuerst, wenn der Lehrer vor allem zurückschaut.
5. Soll der neueste Tag immer offen sein, oder alle Tage zugeklappt starten (850 statt 942 px)?
