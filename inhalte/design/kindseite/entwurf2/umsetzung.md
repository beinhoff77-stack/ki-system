# Kind-Seite des Lehrers, Reiter „Überblick“ – Entwurf 2

Klickbarer Entwurf (`index.html`, Daten in `daten.js`; alles erfunden: Testkind, Mathe Klasse 8, 10 Lerntage, „heute“ = Mi 2.12.2026; Länder und Städte ausgedacht). Echte `style.css`, Kopf wie `lernKindKopf`, Karten wie `lw-ue-karte`. Entwurf 1 bleibt unverändert daneben (`../entwurf1`). Bilder in `bilder/` (390 / 820 / 1280): `01-zugeklappt`, `02-aufgeklappt`, `03-aeltere`, `04-nach-tag`, `05-nach-tag-aeltere`.

## 1. Dreiteilung, nichts doppelt
Ein Flug steht in genau einem Bereich; die Zuordnung rechnet der Entwurf aus den Etappen (`status()` in `daten.js`):
- **FERTIG:** alle Etappen gelandet und Flugtest bestanden.
- **GERADE DRAN:** mindestens eine Etappe gelandet (oder in Arbeit), aber nicht fertig. Mehrere Flüge möglich. „Alle Etappen gelandet, Flugtest offen“ ist Dran mit der Marke **Flugtest offen** (Beispiel Norwegen).
- **ALS NÄCHSTES:** noch keine Etappe gelandet. Dort steht nur „5 Etappen“, kein „2 von 5“, dazu der Fahrplan-Platz (3, 4, 5).
„Fahrplan ändern“ bleibt unter „Als nächstes“, „Im Lehrplan öffnen“ unter „Gerade dran“.

## 2. Gerade dran, aufklappbar
Zugeklappt eine flache Zeile je Flug: „Formeln umstellen · Bhutan   2/5 Etappen ▬“ (Minibalken) bzw. „… Flugtest offen“. Aufgeklappt die Etappen mit Stadt und Zustand: **gelandet am 2.12.** / **wieder gelandet am …** / **▶ gerade in Arbeit** / **offen**; bei Flugtest offen zusätzlich die Zeile „Flugtest – offen“. Der blaue Hintergrund liegt nur auf der Karte, keine Kacheln in Kacheln.

## 3. FERTIG: Datum klein dahinter
Standardansicht **nach Flug**: je Zeile ein fertiger Flug, neueste zuerst: „Lineare Funktionen · Portugal   3 Etappen · Mi 2.12.“ (Datum klein, grau, rechts). Aufklappen zeigt **alle** Etappen des Flugs mit Stadt, Marke (gelandet / wieder gelandet) und eigenem Landedatum, zuletzt „Flugtest – bestanden“. Letzte 7 Tage sichtbar, älter hinter „Ältere anzeigen · 2 Flüge“. Hier gibt es keine Trennzeilen für Tage ohne Landung: in einer Flugliste ohne Tagesüberschrift würden sie nichts bedeuten (Entscheidung: weglassen).
- **Abweichung von der Lesart des Nutzers:** „je Zeile ein Flug an einem Tag mit den **an diesem Tag** gelandeten Etappen“ würde einen Flug über mehrere Tage wiederholen und angefangene Flüge doppelt zeigen (FERTIG und DRAN). Deshalb zeigt „nach Flug“ nur **fertige** Flüge, einmal, mit Fertig-Datum; die Tageslandung steht je Etappe im Aufgeklappten.
- **Alternative „nach Tag“** (Umschalter oben in der Karte, Ansicht aus Entwurf 1): je Tag Summe, darunter die Flüge mit den **an diesem Tag** gelandeten Etappen (auch von Flügen, die noch dran sind – dort kommen Flüge also zwangsläufig zusätzlich zu „Gerade dran“ vor). Tage ohne Landung als schmale graue Zeile („kein Lerntag“, „Lerntag, keine Landung“), aufeinanderfolgende zusammengefasst. Das Datum steht hier als Tageszeile, weil das die Gliederung ist.

## 4. Sprache des Kindes
Hinter jedem Flug klein das **Land** („· Bhutan“), hinter jeder Etappe klein die **Stadt** („Nach x auflösen · Thimphu“) – in allen drei Bereichen und in beiden Ansichten.

## 5. Rest der Seite
„Zu besprechen“ und „Stand“ als graue gestrichelte Platzhalter unter den drei Bereichen (unverändert wie heute). „Diese Woche“ bleibt als flacher Streifen ganz oben (Entwurf 1).

## Aufteilung
- **Laptop (≥ 1100 px):** oben „Diese Woche“ über die ganze Breite; darunter links FERTIG (breit), rechts GERADE DRAN über ALS NÄCHSTES; darunter die Platzhalter. Begründung: Gegenwart und Zukunft stehen gestapelt rechts, die längste Liste links.
- **Tablet/Handy:** eine Spalte: Diese Woche → Gerade dran → Als nächstes → Fertig → Platzhalter. Begründung: Dran und Nächstes sind kurz und für den Lehrer die erste Frage; die lange Fertig-Liste kommt zuletzt. (Die Reihenfolge Fertig → Dran → Nächstes wäre eine zeitliche Lesart; das wäre mit einer Zeile in `grid-template-areas` umstellbar.)

## Höhen (gemessen, Kartenbereich)
Zugeklappt: 1053 px (390), 936 (820), 611 (1280). Mit geöffneten Flügen: 1764 / 1576 / 1126. Tippflächen ≥ 44 px, kein Querrollen, keine Konsolenfehler (390/820/1280).

## Was der Server liefern müsste
1. **Etappen mit Zustand je Flug:** gelandet (Datum), wieder gelandet (Art), gerade in Arbeit, offen – für alle Flüge der Seite (nicht nur die geschafften).
2. **Land je Flug, Stadt je Etappe** (die Wörter des Kindes; existieren in der Lernreise, hier nur aus dem Fahrplan/Reise lesen).
3. **Flugtest:** Ergebnis und Datum je Flug; „offen“ = alle Etappen gelandet, Test nicht bestanden.
4. **Lerntage mit Datum** (für „nach Tag“: „Lerntag, keine Landung“ gegenüber „kein Lerntag“).
5. **Fahrplan-Platz** der nächsten drei Flüge.
6. Tagesgrenze (Zeitzone) der Landedaten.

## Offene Fragen
1. Ist „nur fertige Flüge je Zeile“ (mit Etappen und deren Tagen im Aufgeklappten) die gewollte Lesart, oder soll die Zeile je Flug **und Tag** stehen (dann zählt der Flug mehrfach, auch angefangene)?
2. Reihenfolge am Handy: Dran → Nächstes → Fertig (so im Entwurf) oder Fertig → Dran → Nächstes?
3. Welche Platznummer bekommen die Flüge unter „Als nächstes“, wenn mehrere Flüge dran sind (Entwurf: laufende Fahrplan-Plätze 3–5)?
4. „Ältere anzeigen“ zählt im Entwurf Flüge (nach Flug) bzw. Lerntage (nach Tag): passt das?
5. Soll „nach Tag“ bleiben oder reicht eine der beiden Ansichten?
