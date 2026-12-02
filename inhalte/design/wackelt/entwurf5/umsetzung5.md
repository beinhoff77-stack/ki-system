# Vorgabe WK, fünfte Runde: „Was wackelt“ als Steuer-Cockpit (Entwurf 5)

Designer, 2.12.2026. Entwurf, nicht freigegeben. Datei: `index.html` (klickbar, reines JS, erfundene Daten „Testkind“, Mathe Klasse 8, Bruchgleichungen), Bilder: `bilder/` (390, 820, 1280; hell).
Die Seite bindet die **echte `style.css`** ein (`../../../../style.css`) und trägt Bereichsleiste und Kind-Kopf (Markup aus `lernKindKopf`, lernen.js ~1654) statisch – so sieht sie im Rahmen der App aus. Nur die Klassen `wc-…` sind neu. Aufruf aus dem Repo-Ordner, Parameter `?n=10` (zehn Etappen oben), `?auf=defmenge` (Etappe offen).
App-Code und Server unverändert.

## Aufbau (von oben)
1. Eine Zeile: „5 Etappen zu besprechen · 12 in der Zwischenablage“ (zweiter Teil öffnet die Zwischenablage). Zahl auch am Reiter.
2. Je Flug eine Karte. Kopf: Flugname, „13 von 88 falsch · 15 %“, „sonst 12 %“, Zahl der Etappen; Tipp klappt den Flug auf/zu.
3. Je Etappe EINE Zeile (feste Spalten): Kästchen · Titel mit „Warum“-Zeile · „3 / 14“ und % · drei Kästchen Stufe 1/2/3 (grau bei 0). Spaltenkopf einmal oben.
4. Etappe aufgeklappt: Verlauf (klein), je Fehler eine Zeile: Kästchen · Stufe (1–3) · Aufgabe · Zeit mit Ampel · „eingegeben statt richtig“ · Datum · „Lösungsweg zeigen“ (Link). Darunter die drei Handlungen: Besprechen · Weglegen · Stehen lassen.
5. Zwischenablage (zum Aufklappen): Etappe, Flug, Zustand („weggelegt am …“, „besprochen am … · Nachprüfung 2 von 3“, „einzelne Fehler · 2 in 10 Lerntagen“), Knopf „Hochholen“.
6. Unten fest: „Besprechung starten · n gewählt“ (aus bei 0). Führt zur Besprechungsseite (nicht Teil des Entwurfs; im Entwurf nur eine Meldung).
7. Ganz unten, nur im Entwurf: Schalter 5 / 10 Etappen oben, Zurücksetzen.

## Zustände (klickbar)
- Kästchen Etappe = alle ihre Aufgaben wählen (teilweise = Strich); Kästchen Aufgabe wählt einzeln. Die Zahl unten zählt gewählte Aufgaben.
- Besprechen: sind Aufgaben gewählt, bleiben sie; sonst werden alle der Etappe gewählt. Etappe klappt zu, Meldung.
- Weglegen: Etappe wandert in die Zwischenablage („weggelegt am 2.12.“), Meldung mit Rückgängig.
- Stehen lassen: nichts ändert sich, nur Zuklappen.
- Hochholen: Etappe steht wieder oben bei ihrem Flug, Warum-Zeile „von Ihnen zurückgeholt am …“; Rückgängig möglich.
- „Wieder da“ (Beispiel „Bruchterme addieren“): kleiner Warm-Chip „↺ wieder da“, dünner Balken links, Warum-Zeile „nach Besprechung am 24.11. · 2 neue Fehler“, Verlauf „2× besprochen (12.11., 24.11.) · Nachprüfung 1 von 3 richtig“. Nach „besprochen“ zählen die übrigen alten Fehler als erledigt, es erscheinen nur die neuen.

## Antworten auf die Gestaltungsfragen
**(a) Farben.** Stufe nur in einem Blau von hell (1) nach dunkel (3), als Zahl in kleinem Feld – dieselben Felder in der Zeile und bei den Fehlern. Ampelgrün/-gelb/-rot gibt es nur für die Zeit, zusätzlich mit Zeichen (● üblich, ▲ länger, ▲▲ viel länger), damit sie ohne Farbsehen lesbar ist. „Eingegeben“ und „richtig“ bleiben neutral (richtig fett), also kein Rot/Grün außerhalb der Zeit. Regel für die Ampel im Entwurf: bis 1,3× üblich grün, bis 2× gelb, darüber rot (Vorschlag, Wert vom Server).
**(b) Verwandte Etappen.** Stehen als Karte „Bruchterme und Bruchgleichungen“ mit vier Etappen untereinander; die Flug-Überschrift trägt die Quote, die Zeilen nur ihre eigenen Zahlen. Die gleichen Spalten machen den Vergleich (zum Beispiel wo Stufe 3 sitzt) ohne Diagramm möglich.
**(c) „Wieder da“.** Leise, aber dreifach auffindbar: Chip in Warmton (Farbe `--warn` der App, kein Rot), dünner Balken am Zeilenrand, Warum-Zeile mit Datum. Ist der Flug zugeklappt, trägt auch die Flug-Überschrift den Chip. Keine Fläche, kein Fettdruck, kein Ton.
**(d) Zehn Etappen am Handy.** Etappen sind schon einzeilig (60 px); darum bleibt es lesbar, wenn nur der erste Flug (der mit den meisten Fehlern) offen ist und die anderen Flüge als zweizeilige Köpfe (Quote, „sonst“) zugeklappt sind (Bild 05; ab sieben Etappen, sonst alle Flüge offen). Etappen sind immer zugeklappt, bis man tippt.

## Gegenüber Entwurf 4
Neu: Einheit ist die Etappe unter dem Flug (statt Thema/Lernkarte); Liste nur über der Schwelle; Auswahl und feste Leiste „Besprechung starten“; drei Handlungen je Etappe; Zwischenablage mit Hochholen; Verlauf und „wieder da“; Zeit mit Ampel je Fehler. Gestrichen: Auswertung mit vier Kacheln, „Letzte Lerntage“, „Nur einmal passiert“, Tabelle „Letzte Fehler“, Zeitraum-Umschalter, „Erledigtes ansehen“, Fehlerart/Denk-Art und Tipp-Hinweis, technische Fußnoten. Übernommen: Kopf, Farben, schlanke Zeilen, „statt“-Darstellung, Lösungsweg nur auf Wunsch.

## Datenbedarf (Server)
Je Etappe (einheit_id + lernziel): Flug (thema_id, Name), Fehlerzahl und Antworten im Fenster (10 Lerntage bzw. letzte 20), Fehler je Stufe, Grund für „steht hier“ (Regel, die griff), Zustand (liste/weggelegt/besprochen/unter Schwelle) mit Datum, Verlauf (Daten der Besprechungen, Nachprüfung n von 3), Zahl neuer Fehler seit Besprechung. Je Fehler: Stufe, Aufgabe, eingegebene und richtige Antwort, Datum, Zeit gebraucht und übliche Zeit der Aufgabe/Stufe (oder fertige Ampel), Lösungsweg. Je Flug: falsch, Antworten, eigener Schnitt des Kindes ohne diesen Flug. Schreibend: Etappe weglegen, hochholen, Aufgaben für die Besprechung vormerken, Zuordnung zur Besprechung. Zahlendreher und Knobel-Aufgaben filtert der Server.

## Offene Fragen (höchstens fünf)
1. Reicht das Ankreuzen als „Vormerken“, oder soll „Besprechen“ je Etappe ein eigener Schritt sein, der die Auswahl bestätigt (jetzt: Kurzweg „alle wählen“)?
2. Was soll „Stehen lassen“ merken (nichts, wie gewünscht, oder später wieder in Ruhe lassen für einen Tag)?
3. Ab wann gilt die Zeit als „länger“ und „viel länger“ (Vorschlag 1,3× und 2×) und woher kommt „üblich“ – Kind selbst oder alle Kinder?
4. Ab sieben Etappen nur den ersten Flug aufklappen – ist die Grenze richtig, oder immer alle Flüge zu?
5. Soll die Zwischenablage nach Zustand (weggelegt, besprochen, einzeln) gegliedert werden oder bleibt eine Liste?

## Prüfung (selbst, Chrome, Playwright)
390: erste Handlung (Kästchen/Etappe tippen) im ersten Bildschirm sichtbar (unter dem festen App-Kopf, der am Handy rund 150 px braucht). Alle Knöpfe und Kästchen mindestens 44 × 44 px (gemessen in allen drei Breiten, Zustand „Etappe offen“). Kein Querrollen. Die Warum-Zeile und der Zeilenkopf nennen jede Angabe nur einmal; die Zeit-Legende steht einmal je aufgeklappter Etappe.
