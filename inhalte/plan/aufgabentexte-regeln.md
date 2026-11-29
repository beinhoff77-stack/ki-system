# Regeln für Aufgabentexte

**Vorschlag von mathe-profi, Entscheidung beim Projektleiter.** Gilt für alle Chats, die Aufgaben schreiben.
Stand 29.11.2026.

Anlass: Der Nutzer fand am 29.11. beim Zusehen zwei Aufgaben in der laufenden App, die ein Kind nicht
verstehen kann. Beide waren **rechnerisch richtig** und durch alle bisherigen Prüfungen gelaufen. Unsere
Prüfskripte rechnen Lösungen nach, kontrollieren Formen, Stufen, Mischungen und Dopplungen – sie prüfen
nie, **ob ein Kind den Text lesen kann**. Diese Lücke schließen die zwei Regeln unten.

## R1 – Variable in einer Rate muss eingeführt sein

> Kommt in einer Sachaufgabe eine Variable vor, muss der Text sagen, wofür sie steht, **bevor** sie in einer
> Größe oder Rate benutzt wird.

Eine Länge als Term ist in Ordnung, das ist eine Maßangabe: „Ein Rechteck ist (x + 1)/2 m lang.“
Eine Geschwindigkeit, ein Preis oder eine Menge **pro** Zeit oder Stück nur dann, wenn vorher steht, was die
Variable zählt oder misst.

| so nicht | so |
|---|---|
| Ein Drucker druckt 60/x Seiten pro Sekunde, und zwar 5x/2 Sekunden lang. | Ein Drucker braucht für 60 Seiten genau x Sekunden. Er läuft zweieinhalbmal so lange, also 5x/2 Sekunden. |
| Ein Zug fährt 90/x km pro Minute, und zwar 2x Minuten lang. | Ein Zug braucht für 90 km genau x Minuten. Er fährt doppelt so lange, also 2x Minuten. |

## R2 – Benannte Darstellungen müssen bekannt oder sichtbar sein

> Nennt ein Aufgabentext eine benannte Darstellung (Malgitter, Baumdiagramm, Kreisdiagramm, Säulendiagramm,
> Zahlenstrahl, Koordinatensystem, Schrägbild …), muss sie **entweder in der Erklärung der Lernkarte
> vorkommen oder der Aufgabe als `grafik` beiliegen** – und die beiliegende Grafik muss die genannte
> Darstellung sein, nicht eine andere.

Gewöhnliche Wörter wie Zeile, Spalte, Tabelle, Netz oder Achse fallen **nicht** darunter, das ist normales
Deutsch. Gemeint sind Namen von Schemata, die man kennen muss.

Zusatz, aus demselben Fund: **Der Text darf dem Gelernten nicht widersprechen.** Die Erklärung zu
`zahlen.rechengesetze / schriftlich` zeigt die Teilprodukte als **Zeilen** (347 · 20, dann 347 · 6, dann
„zusammen“). Eine Aufgabe, die den Zehnerwert eine **Spalte** nennt, führt ein Kind in die Irre, das die
Erklärung verstanden hat. Das prüft kein Skript – das muss beim Schreiben mitgedacht werden.

## Prüfen

```
python3 -I inhalte/mathe-profi/pruefen-aufgabentexte.py              # alle Runden
python3 -I inhalte/mathe-profi/pruefen-aufgabentexte.py rollend-12   # eine Runde
```

Endet mit „OK“, wenn keine Aufgabe gegen R1 oder R2 verstößt. Zusätzlich meldet das Skript als **Hinweis**
(kein Fehler), wenn ein Text auf „die Tabelle / die Abbildung / die Skizze“ verweist, der Aufgabe aber keine
Grafik beiliegt. Vorschlag: beide Regeln nach einer Schonfrist in `tools/inhalt_pruefen.py` übernehmen, dann
fällt so etwas schon beim Bauen durch.

## Stand am 29.11.2026: 2 448 Aufgaben aus 15 Runden geprüft

R1: **0 Treffer im Vorrat.** Die drei bekannten Fälle (Drucker, Zug, Becken) stehen im Bestand unter
`terme.bruchterme / multiplizieren`; Berichtigung liegt in
`inhalte/mathe-profi/berichtigung-einkleidung/`.

R2: **8 Treffer**, davon zwei echte Mängel und sechs Grenzfälle.

| | Runde | Kennung | Lernkarte | Befund |
|---|---|---|---|---|
| **Mangel** | rollend-11 | S3-V013 | zahlen.rechengesetze/schriftlich | nennt ein „Malgitter“, beiliegt eine Tabelle; das Wort kommt im ganzen Bestand nicht vor. **Berichtigt**, siehe `berichtigung-einkleidung/darstellung.json` |
| **Mangel** | rollend-12 | R5-V123 | geometrie.winkel/um_punkt | nennt ein „Kreisdiagramm“, beiliegt eine Tabelle |
| Grenzfall | rollend-6 | K6-V119 | bruch.prozent/verstehen | nennt ein Kreisdiagramm ohne Grafik; die 40 % stehen aber im Text, das Bild wird nicht gebraucht |
| Grenzfall | rollend-11 | S3-V003 | zahlen.natuerlich/strahl_eintragen | „Zeitstrahl“ als Kulisse; die Lernkarte lehrt den Zahlenstrahl |
| Grenzfall | rollend-4 | A1-V06 | gleichungen.einfach/ohne_loesung | „Koordinatensystem“ als Bezugsrahmen in Worten |
| Grenzfall | rollend-8 | K7-V050 | geometrie.kreis/umkehrung | dito |
| Grenzfall | rollend-8 | K7-V136 | raum.schraegbilder/lage | dito |
| Grenzfall | rollend-10 | K9B-V027 | abbildungen.aehnlichkeit/schwerpunkt | dito |

Die vier „Koordinatensystem“-Fälle sind vermutlich harmlos: Das Wort beschreibt dort nur, worin Punkte
liegen, kein Bild zum Ablesen. Ob die Lernkarte es trotzdem einführen sollte, entscheidet der
Projektleiter. **Zu tun bleibt genau eine fremde Aufgabe: R5-V123 in rollend-12.**

## Was die Regeln nicht prüfen

Zu lange Texte, zu viele Bedingungen auf einmal, unrealistische Zahlen, überflüssige Köder auf ohnehin
überladenen Aufgaben. Beide gefundenen Aufgaben hatten zusätzlich eine überflüssige Angabe – zulässig beim
Aufgabentyp `pruefung`, aber nur, wenn der Rest des Textes trägt.
