# Vorgabe WK, fünfte Runde: „Was wackelt“ als Steuer-Cockpit (Entwurf 5, Fassung 5j)

Designer, 2.12.2026. Entwurf, nicht freigegeben. Dateien: `index.html` (Cockpit), `besprechung.html` (Besprechungsseite), `daten5.js` (gemeinsame erfundene Daten). Klickbar, reines JS, erfundene Daten „Testkind“, Mathe Klasse 8, Bruchgleichungen), Bilder: `bilder/` (390, 820, 1280; hell).
Die Seite bindet die **echte `style.css`** ein (`../../../../style.css`) und trägt Bereichsleiste und Kind-Kopf (Markup aus `lernKindKopf`, lernen.js ~1654) statisch – so sieht sie im Rahmen der App aus. Nur die Klassen `wc-…` sind neu. **Fassung 5b (nach Rückmeldung „generell schon sehr gut“): siehe Abschnitt „5b“ ganz unten; die Abschnitte davor sind darauf angepasst.** Aufruf aus dem Repo-Ordner, Parameter `?n=10` (zehn Etappen oben), `?auf=defmenge` (Etappe offen).
App-Code und Server unverändert.

## Aufbau (von oben)
1. Eine Zeile: „5 Etappen zu besprechen · 12 in der Unter Beobachtung“ (zweiter Teil öffnet die Unter Beobachtung). Zahl auch am Reiter.
2. Je Flug eine Karte. Kopf: Flugname, „13 von 88 falsch · 15 %“, „sonst 12 %“, Zahl der Etappen; Tipp klappt den Flug auf/zu.
3. Je Etappe EINE Zeile (feste Spalten): Kästchen · Titel mit „Warum“-Zeile · „3 / 14“ und % · drei Kästchen Stufe 1/2/3 (grau bei 0). Spaltenkopf einmal oben.
4. Etappe aufgeklappt: Verlauf (klein), je Fehler eine Zeile: Kästchen · Stufe (1–3) · Aufgabe · Zeit mit Ampel · „eingegeben statt richtig“ · Datum · „Lösungsweg zeigen“ (Link). Darunter zwei Handlungen: Besprechen · Beobachten.
5. „Unter Beobachtung“ (zum Aufklappen): alle Etappen mit Fehlern, die nicht oben stehen. Je Zeile Kästchen (direkt für die Besprechung wählen), Etappe, Flug, Zustand („beobachtet seit …“, „besprochen am … · Nachprüfung 2 von 3“, „einzelne Fehler · 2 in 10 Lerntagen“).
6. Unten fest: „Besprechung starten · n gewählt“ (aus bei 0). Führt zur Besprechungsseite.
7. Ganz unten, nur im Entwurf: Schalter 5 / 10 Etappen oben, Zurücksetzen.

## Zustände (klickbar)
- Kästchen Etappe = alle ihre Aufgaben wählen (teilweise = Strich); Kästchen Aufgabe wählt einzeln. Die Zahl unten zählt gewählte Aufgaben.
- Besprechen: sind Aufgaben gewählt, bleiben sie; sonst werden alle der Etappe gewählt. Etappe klappt zu, Meldung. (Wer nichts tut, lässt die Etappe stehen – dafür gibt es keinen Knopf mehr.)
- Beobachten: Etappe wandert nach „Unter Beobachtung“ („beobachtet seit 2.12.“), Meldung mit Rückgängig. Sie kommt erst bei neuem Fehler wieder nach oben.
- Aus „Unter Beobachtung“ wird eine Etappe einfach angekreuzt und kommt so in die Besprechung.
- „Wieder da“ (Beispiel „Bruchterme addieren“): kleiner Warm-Chip „↺ wieder da“, dünner Balken links, Warum-Zeile „nach Besprechung am 24.11. · 2 neue Fehler“, Verlauf „2× besprochen (12.11., 24.11.) · Nachprüfung 1 von 3 richtig“. Nach „besprochen“ steht die Etappe unter Beobachtung mit „Nachprüfung 0 von 3“; zählen die übrigen alten Fehler als erledigt, es erscheinen nur die neuen.

## Antworten auf die Gestaltungsfragen
**(a) Farben.** Stufe nur in einem Blau von hell (1) nach dunkel (3), als Zahl in kleinem Feld – dieselben Felder in der Zeile und bei den Fehlern. Ampelgrün/-gelb/-rot gibt es nur für die Zeit, zusätzlich mit Zeichen (● üblich, ▲ länger, ▲▲ viel länger), damit sie ohne Farbsehen lesbar ist. „Eingegeben“ und „richtig“ bleiben neutral (richtig fett), also kein Rot/Grün außerhalb der Zeit. Regel für die Ampel im Entwurf: bis 1,3× üblich grün, bis 2× gelb, darüber rot (Vorschlag, Wert vom Server).
**(b) Verwandte Etappen.** Stehen als Karte „Bruchterme und Bruchgleichungen“ mit vier Etappen untereinander; die Flug-Überschrift trägt die Quote, die Zeilen nur ihre eigenen Zahlen. Die gleichen Spalten machen den Vergleich (zum Beispiel wo Stufe 3 sitzt) ohne Diagramm möglich.
**(c) „Wieder da“.** Leise, aber dreifach auffindbar: Chip in Warmton (Farbe `--warn` der App, kein Rot), dünner Balken am Zeilenrand, Warum-Zeile mit Datum. Ist der Flug zugeklappt, trägt auch die Flug-Überschrift den Chip. Keine Fläche, kein Fettdruck, kein Ton.
**(d) Zehn Etappen am Handy.** Etappen sind schon einzeilig (60 px); darum bleibt es lesbar, wenn nur der erste Flug (der mit den meisten Fehlern) offen ist und die anderen Flüge als zweizeilige Köpfe (Quote, „sonst“) zugeklappt sind (Bild 05; ab sieben Etappen, sonst alle Flüge offen). Etappen sind immer zugeklappt, bis man tippt.

## Gegenüber Entwurf 4
Neu: Einheit ist die Etappe unter dem Flug (statt Thema/Lernkarte); Liste nur über der Schwelle; Auswahl und feste Leiste „Besprechung starten“; zwei Handlungen je Etappe (Besprechen, Beobachten); „Unter Beobachtung“ mit Auswahl; Verlauf und „wieder da“; Zeit mit Ampel je Fehler. Gestrichen: Auswertung mit vier Kacheln, „Letzte Lerntage“, „Nur einmal passiert“, Tabelle „Letzte Fehler“, Zeitraum-Umschalter, „Erledigtes ansehen“, Fehlerart/Denk-Art und Tipp-Hinweis, technische Fußnoten. Übernommen: Kopf, Farben, schlanke Zeilen, „statt“-Darstellung, Lösungsweg nur auf Wunsch.

## Datenbedarf (Server)
Je Etappe (einheit_id + lernziel): Flug (thema_id, Name), Fehlerzahl und Antworten im Fenster (10 Lerntage bzw. letzte 20), Fehler je Stufe, Grund für „steht hier“ (Regel, die griff), Zustand (liste/beobachtet/besprochen/unter Schwelle) mit Datum, Verlauf (Daten der Besprechungen, Nachprüfung n von 3), Zahl neuer Fehler seit Besprechung. Je Fehler: Stufe, Aufgabe, eingegebene und richtige Antwort, Datum, Zeit gebraucht und übliche Zeit der Aufgabe/Stufe (oder fertige Ampel), Lösungsweg. Je Flug: falsch, Antworten, eigener Schnitt des Kindes ohne diesen Flug. Schreibend: Etappe beobachten, Aufgaben für die Besprechung vormerken, Zuordnung zur Besprechung. Zahlendreher und Knobel-Aufgaben filtert der Server.

## Offene Fragen (höchstens fünf)
1. Reicht das Ankreuzen als „Vormerken“, oder soll „Besprechen“ je Etappe ein eigener Schritt sein, der die Auswahl bestätigt (jetzt: Kurzweg „alle wählen“)?
2. Was soll „–“ merken (nichts, wie gewünscht, oder später wieder in Ruhe lassen für einen Tag)?
3. Ab wann gilt die Zeit als „länger“ und „viel länger“ (Vorschlag 1,3× und 2×) und woher kommt „üblich“ – Kind selbst oder alle Kinder?
4. Ab sieben Etappen nur den ersten Flug aufklappen – ist die Grenze richtig, oder immer alle Flüge zu?
5. Soll „Unter Beobachtung“ nach Zustand (beobachtet, besprochen, einzeln) gegliedert werden oder bleibt eine Liste?

## Prüfung (selbst, Chrome, Playwright)
390: erste Handlung (Kästchen/Etappe tippen) im ersten Bildschirm sichtbar (unter dem festen App-Kopf, der am Handy rund 150 px braucht). Alle Knöpfe und Kästchen mindestens 44 × 44 px (gemessen in allen drei Breiten, Zustand „Etappe offen“). Kein Querrollen. Die Warum-Zeile und der Zeilenkopf nennen jede Angabe nur einmal; die Zeit-Legende steht einmal je aufgeklappter Etappe.

## 5b – Änderungen nach der Rückmeldung (Stand vor 5c)
**Cockpit.** „Stehen lassen“ entfällt, es bleiben „Besprechen“ und „Beobachten“ (Unterzeile „erst bei neuem Fehler wieder zeigen“). Einheitliche Wörter: Zeile oben „5 Etappen zu besprechen · 12 unter Beobachtung“, unterer Bereich „Unter Beobachtung“, Zustände „beobachtet seit …“. Auch dort hat jede Etappe ein Kästchen. Fehler dieser Etappen zeigt das Cockpit dort nicht einzeln; gewählt wird die ganze Etappe.

**Besprechungsseite** (`besprechung.html`, Knopf „Besprechung starten · n gewählt“; Auswahl reist über `sessionStorage`).
- Arbeitsblatt für die Stunde, ein Block je gewählter Etappe, untereinander; am Rechner links eine schmale Liste der Etappen mit Häkchen (ab 1000 px). Unten fest: „n von m besprochen“ und „Zurück zum Cockpit“.
- Block: Etappe (groß), Flug und kleiner Grund; Links „Erklärung der Etappe“ und „Regel im Regel-Universum“ (Blatt über der Seite, „‹ Zurück“ oder Escape, nichts geht verloren); die gewählten Aufgaben als große Terme – **die falsche Antwort des Kindes steht nirgends**; „Lösungsweg zeigen“ je Aufgabe, zu Beginn zu.
- Je Etappe EINE „Neue Aufgabe zum Ausprobieren“ mit Stufe (gleiche Art, gleiche Stufe oder höher), hell abgesetzt, ohne Eingabefeld, mit Hinweis „hier wird nichts eingegeben oder gespeichert“. Gibt es keine ungesehene, steht „schon einmal gesehen am …“ (Beispiel Bruchgleichungen lösen).
- Ein Knopf „Besprochen“ je Etappe (kein „verstanden/unsicher“, keine Notiz). Danach schrumpft der Block zu einer Zeile „✓ … Besprochen am 2.12.“ mit „Wieder öffnen“. Sind alle besprochen, erscheint „Alle besprochen“ mit „Zurück zum Cockpit“; dort stehen die Etappen unter Beobachtung als „besprochen am 2.12. · Nachprüfung 0 von 3“.

**Zusätzlicher Datenbedarf des Servers.** Je Etappe: eine neue, vom Kind noch nicht gesehene Aufgabe gleicher Art und Stufe oder höher (samt Lösungsweg) oder, wenn es keine gibt, die am längsten nicht gesehene mit Datum; Erklärung der Etappe und Regel-Kennung (liegen als `daten/regelbezug.json` schon vor); Schreiben „Etappe besprochen“ (Datum, Person) mit Start der Nachprüfung. Die Aufgaben der Besprechung enthalten bewusst keine Antwort des Kindes (die Liste kommt ohne `antwort`).

**Später: dieselbe Seite als Nachschlage-Ansicht im Menü des Kindes (nur vorgesehen).** Anders wäre: (1) Quelle sind nicht die gewählten Aufgaben, sondern die Etappen mit „besprochen“-Vermerk; vor dem Vermerk zeigt die Ansicht die Etappe nicht. (2) Keine Auswahl, kein Cockpit-Rückweg, kein Knopf „Besprochen“ und keine Lehrer-Zeilen wie „Grund“. (3) Die Aufgaben des Lehrers verschwinden oder bleiben nur, wenn der Lehrer sie freigibt; die „Neue Aufgabe“ könnte dort selbstständig im Üben gelöst werden (dann mit Eingabe – eigene Entscheidung). (4) Kindergerechte Sprache, kein Lehrerkopf. Der Block und das Regel-Blatt lassen sich unverändert wiederverwenden.

## Offene Fragen an den Nutzer (5b, höchstens drei)
1. Sollen die Aufgaben in der Besprechung die ursprüngliche Aufgabe des Kindes zeigen (gleicher Term, ohne Antwort) – so ist es jetzt – oder ebenfalls abgewandelt?
2. Nach „Besprochen“ gilt „Nachprüfung 0 von 3“: reichen drei Aufgaben in 10 Lerntagen, und soll die Nachprüfung die „Neue Aufgabe“ aus der Stunde ausschließen?
3. Soll „Wieder öffnen“ in der Besprechung dauerhaft sein oder nur bis zum Verlassen der Seite?

## 5c – Besprechungen ablegen, Erklärung und Regel eingeblendet
**Ablage der Besprechungen (Cockpit).** In der Zeile oben steht neben „unter Beobachtung“ der Link „Besprechungen (1 offen)“; unter den Flügen steht der zugeklappte Bereich „Besprechungen – 1 offen · 4 abgelegt“ (eine Zeile). Aufgeklappt: Gruppe „Offen“ (eine Zeile: Datum · Zahl der Etappen · „2 von 3 besprochen“ · „Fortsetzen“) und „Abgelegt“ (je Zeile Datum, Etappen, „2 von 2 besprochen“, „Ansehen“). Annahme wie vorgegeben: höchstens eine offene Besprechung. „Besprechung starten · n gewählt“ legt neu Angekreuztes in die offene Besprechung (gibt es keine, entsteht eine neue); ein Hinweis im Bereich sagt das einmal. Eine Besprechung gilt als abgelegt, sobald alle ihre Etappen besprochen sind – das entscheidet die Seite, es gibt keinen Knopf „Ablegen“. Erfundene Daten: eine offene (1.12., „2 von 3“) und vier abgelegte (27.11., 24.11., 12.11., 5.11.). Zustand liegt im Entwurf in `sessionStorage` (Zurücksetzen unten im Cockpit setzt ihn zurück).
**Abgelegte Besprechung** öffnet dieselbe Seite nur zum Lesen: Aufgaben, Lösungsweg, neue Aufgabe, Erklärung und Regel wie sonst; statt „Besprochen“ steht „Besprochen am …“, kein „Wieder öffnen“, unten „Abgelegt · nur zum Lesen“. Eine offene Besprechung lässt sich fortsetzen; schon besprochene Etappen stehen darin als Zeile „✓ … Besprochen am …“.

**Erklärung und Regel eingeblendet (keine neue Seite).** Ab 1000 px erscheint rechts neben dem Etappenblock eine Spalte (Breite 300–380 px, bleibt beim Scrollen stehen) mit dem Umschalter „Erklärung | Regel“ und „Schließen ✕“; die Aufgaben bleiben sichtbar. Darunter (Handy, Tablet) erscheint dasselbe als Blatt von unten (bis 88 % der Höhe, abgedunkelter Hintergrund, „‹ Zurück“, Escape, Tippen daneben). Beide Wege zeigen denselben Inhalt; Wechsel der Fenstergröße schaltet um. Entscheidung zur linken Liste: **bei offener Spalte schrumpft sie zu einem schmalen Streifen (Nummer und Häkchen, 56 px)** statt zu verschwinden, weil man so weiter zwischen Etappen springen kann und die Aufgaben ihre Breite (großer Term, 28 px) behalten; ohne Spalte steht die Liste mit Namen (250 px) wie bisher. **Platzhalter:** Am Blatt und in der Spalte steht deutlich „Platzhalter … in der echten App erscheinen hier die vorhandene Erklärung der Etappe und das echte Regel-Blatt (gleiche Bausteine wie in der Kinder-App) – nicht dieser erfundene Text.“

**Zusätzlicher Datenbedarf.** Besprechungen als eigene Datensätze: Datum, Etappen mit gewählten Aufgaben, je Etappe „besprochen am“; abgeleitet offen/abgelegt. Die Erklärung und das Regel-Blatt kommen aus den vorhandenen Bausteinen (Erklärung der Etappe, `ruBlattOeffnen`), die Seite liefert nur Etappe und Regel-Kennung.

**Offene Fragen (5c).**
1. Soll eine offene Besprechung, in der später nichts mehr passiert (z. B. 14 Tage), automatisch abgelegt oder gelöscht werden – oder bleibt sie offen, bis sie fertig ist?
2. Sollen Etappen im Cockpit, die in der offenen Besprechung liegen, dort eine kleine Markierung („in Besprechung“) bekommen, damit man sie nicht doppelt ankreuzt?
3. Darf der Lehrer aus einer abgelegten Besprechung eine Etappe wieder in eine neue Besprechung nehmen, oder genügt das Ankreuzen im Cockpit?

## 5d – Zwei Kennzeichnungen unter Beobachtung, „in Besprechung“
Nutzer bestätigt: eine offene Besprechung, in die hinzugefügt werden kann (so umgesetzt, 5c). Sobald bei einer Etappe „Besprochen“ geklickt ist, liegt sie unter Beobachtung.
**Besprochen oder nur beobachtet.** Zwei ruhige Kennzeichnungen, jeweils Zeichen + Wort + Tönung (nicht nur Farbe):
- **besprochen:** Chip „✓ besprochen“ in der Tönung der App (`--accent-soft`, dunkelgrüne Schrift), Zustand „am 2.12. · Nachprüfung 1 von 3“, leichte Tönung der Zeile und durchgezogener Balken links.
- **nur beobachtet:** Chip „○ beobachtet“ neutral grau, Zustand „seit 27.11.“, keine Tönung, blasser Balken links.
- „einzelne Fehler“ (unter der Schwelle) bleibt ein schlichter Umrissstift ohne Balken.
Grün dient hier nur als App-Ton (Etappe erledigt), nicht als Ampel; die Zeit-Ampel bleibt allein bei den Fehlerzeilen. Nach „Besprochen“ auf der Besprechungsseite erscheint die Etappe so im Cockpit mit „Nachprüfung 0 von 3“.
**„in Besprechung“ (Frage 2 aus 5c).** Etappen, die in der offenen Besprechung liegen und noch nicht besprochen sind, tragen im Cockpit – in der Liste oben und unter Beobachtung – eine kleine Umrandungsmarke „in Besprechung“ neben dem Titel (Beispiel: Einsetzungsverfahren). Besprochene Etappen verlieren sie und zeigen „✓ besprochen“.
Bilder: `24-zwei-kennzeichnungen`, `25-in-besprechung` (390 / 820 / 1280). Offene Frage: soll „✓ besprochen“ nach bestandener Nachprüfung (3 von 3) wieder neutral werden oder dauerhaft so stehen bleiben?

## 5e – Beobachtete Etappen aufklappbar, Stufenzeile, schlankere Besprechungen
**1) Unter Beobachtung wie oben.** Die Etappen dort sind jetzt dieselben Zeilen wie in der Liste (Kästchen, Titel, „n / m“, Stufenzellen) und klappen auf: Fehlerzeilen mit Stufe als Zahl im Blau, Zeit-Ampel, „eingegeben statt richtig“, Lösungsweg-Link, Kästchen je Aufgabe. In der Zeile steht statt des „Warum“ der Flug und der Zustand mit Chip („✓ besprochen am … · Nachprüfung 1 von 3“, „○ beobachtet seit …“); die Tönung aus 5d bleibt. Im aufgeklappten Zustand gibt es nur „Besprechen“ (kein „Beobachten“, die Etappe liegt ja schon dort).

**2) „sonst 12 %“ ersetzt durch „Schnitt des Kindes: 12 %“.** Entscheidung: nicht weglassen, weil die Prozentzahl des Flugs ohne Vergleich nichts sagt; mit dem ausgeschriebenen Wort ist der Bezug klar. Sie steht neben „13 von 88 falsch · 15 %“ in derselben Zeile (am Handy bei Platzmangel sauber als zweite Zeile). Die Prozentzahl bleibt, weil nur sie mit dem Schnitt vergleichbar ist; je Stufe gibt es dafür keine Prozente.

**3) Fehler je Stufe: falsch / bearbeitet.** Je Flug eine eigene Zeile unter der Überschrift: „1 3/40 · 2 6/30 · 3 4/18“ (Stufenzahl im Blau, kleine Schrift, Strich bei Stufen ohne Aufgaben). Je Etappe stehen die Stufen in den drei Zellen am Zeilenende: oben die Fehlerzahl (Blau, grau bei 0), darunter klein „/bearbeitet“; so bleibt es eine Zeile je Etappe und man kann die Spalten hinunter vergleichen. Eine Erklärzeile steht einmal über der Liste („Stufe 1–3 = Schwierigkeit. Zahlen: falsch / bearbeitet.“). Zahlen sind in sich stimmig (Stufen ergeben Gesamt, Etappen bleiben unter dem Flug). Am Handy bricht keine Stufenzeile um.
Zusätzlicher Datenbedarf: je Stufe die Zahl bearbeiteter und falscher Antworten, je Flug und je Etappe im Fenster; die Gesamtzahlen bleiben.

**4) Besprechungen vereinfacht.** Der Link „Besprechungen“ oben und der Bereich sind weg. Gibt es eine offene Besprechung, steht an der Stelle des Startknopfs unten fest „Besprechung fortsetzen (2 von 3)“ (Hauptknopf). Sind zugleich Etappen angekreuzt, rückt „Fortsetzen“ als zweiter Knopf darüber und der Hauptknopf heißt „Zur Besprechung hinzufügen · n gewählt“ (ohne offene Besprechung bleibt es „Besprechung starten · n gewählt“). Die abgelegten stehen als eine leise, zugeklappte Zeile ganz unten: „Frühere Besprechungen · 4“, aufgeklappt mit „Ansehen“ (nur Lesen, wie in 5c).

Bilder: `20-fruehere-besprechungen`, `26-fortsetzen-und-hinzufuegen`, `27-unter-beobachtung-aufgeklappt` (neu); 01–05, 10–15, 24, 25 neu aufgenommen. Offene Frage: sollen die Stufenzellen je Etappe am Rechner (viel Platz) ausgeschrieben werden („2 von 8“) oder bleibt es bei der Kurzform?

## 5f – Wo bleibt der Rest des Flugs?
Frage des Nutzers am Flug „Bruchterme und Bruchgleichungen“: 13 von 88 falsch, aber die vier gezeigten Etappen ergeben nur 10 von 41. Jetzt aufgelöst:
- **Kopf rechts:** „4 von 9 Etappen“ statt „4 Etappen“ (Gesamtzahl je Flug erfunden, `etappen` in `daten5.js`).
- **Fußzeile unter der letzten gezeigten Etappe** (klein, grau): „3 weitere Fehler in 2 Etappen (Stufe 1: 2 · Stufe 3: 1) · unter Beobachtung ›“ – der Link öffnet den Bereich Unter Beobachtung und springt dorthin; die Etappen stehen dort als „einzelne Fehler“. Darunter nur als Text: „3 Etappen ohne Fehler“. Fehlt beides, entfällt die Fußzeile.
- **Zahlen gehen auf:** gezeigte (10 Fehler, Stufen 1/6/3, bearbeitet 41) + weitere (3 Fehler, Stufen 2/0/1) = Flug gesamt (13; Stufen 3/6/4; bearbeitet 88). Etappen: 4 gezeigt + 2 unter Beobachtung + 3 ohne Fehler = 9. Dasselbe gilt für alle sechs Flüge in den erfundenen Daten (per Skript geprüft; dafür sind die Flugsummen der übrigen Flüge angepasst). Die „weiteren“ Fehler werden aus Flugsumme minus gezeigten gerechnet; verschiebt der Lehrer eine Etappe mit „Beobachten“ nach unten, wächst die Fußzeile mit.
- **Lesbarkeit:** die „/bearbeitet“-Zahlen in den Stufenzellen sind jetzt 12 px (vorher 10 px).
Bilder: `28-flug-rest` (neu); 01–05, 10–15, 20, 24–27 neu aufgenommen.
Zusätzlicher Datenbedarf: je Flug die Zahl aller Etappen und die Fehler je Stufe über alle Etappen des Flugs (nicht nur der gezeigten). Offene Frage: Sollen die „3 Etappen ohne Fehler“ auch antippbar sein (zeigen sie dann nur Namen, oder gehören sie gar nicht in dieses Cockpit)?

## 5g – „Unter Beobachtung“ nach Flug gegliedert
Problem: Unten fehlte das Überthema (der Flug); man fand „Bruchterme und Bruchgleichungen“ nicht wieder.
- **Gliederung wie oben:** je Flug eine schlankere Überschrift (graues Band): Flugname (gleiche Schrift wie oben, 15 px) + „2 Etappen“ + Stufenzeile **nur der dort liegenden Etappen** (falsch/bearbeitet je Stufe mit denselben blauen Stufenmarken). Darunter die Etappen mit ihren Zuständen (besprochen / beobachtet / einzelne Fehler).
- **Reihenfolge:** Flüge in derselben Reihenfolge wie oben; Flüge, die nur unten vorkommen, danach. Kommt ein Flug auch oben vor, steht „· auch oben“ in der Überschrift (Brücke zwischen oben und unten).
- **Sprung aus der Fußzeile:** „3 weitere Fehler in 2 Etappen · unter Beobachtung ›“ öffnet den Bereich, scrollt auf die Überschrift genau dieses Flugs (Abstand unter dem festen Kopf berücksichtigt, bei 390 px 160 px, ab 820 px 124 px) und hinterlegt Überschrift und die zwei Etappen kurz gelb (ca. 1,5 s, dann ausblenden; bei reduzierter Bewegung bleibt die Hinterlegung stehen).
- **Etappenzeile unten:** der Flugname vor dem Zustand ist gestrichen.
- Bild: `29-beobachtung-nach-flug` (390/820/1280, Zustand kurz nach dem Sprung, Hinterlegung sichtbar). Weitere Bilder (01–05, 10–15, 20, 24–29) neu aufgenommen.
- Geprüft: 44 px Tippflächen, kein horizontales Scrollen, keine Konsolenfehler bei 390/820/1000/1280.

## 5h – Flug-Überschriften unter Beobachtung einklappbar
Entscheidungen des Nutzers: (1) Flug-Überschriften einklappbar, (2) „n Etappen ohne Fehler“ bleibt reiner Text.
- **Anfangszustand:** alle Flug-Überschriften zugeklappt. Zugeklappt zeigt die Überschrift ▸ Flugname, „n Etappen“ (ggf. „· auch oben“) und die Stufenzeile; die ganze Überschrift ist eine Tippfläche (mindestens 44 px, `aria-expanded`).
- **Sprung aus der Fußzeile:** öffnet nur den Flug, zu dem man springt (er wird aufgeklappt, angescrollt und kurz gelb hinterlegt); die übrigen bleiben zu. Auch die Hinweiszeile nach „Besprechen“ („jetzt unter Beobachtung“) klappt den Flug der gerade besprochenen Etappe auf, damit sie nicht versteckt ist. Auf- und Zuklappen merkt sich der Entwurf nur bis zum Neuladen.
- „n Etappen ohne Fehler“ ist unverändert Text, nicht antippbar. Sonst nichts geändert.
- Bilder: `30-beobachtung-zugeklappt` (alle Flüge zu, Gesamtüberblick), `29-beobachtung-nach-flug` (jetzt mit nur einem offenen Flug), 24 und 27 mit geöffneten Flügen; übrige Bilder neu aufgenommen. Geprüft bei 390/820/1000/1280: Tippflächen ≥ 44 px, kein horizontales Scrollen, keine Konsolenfehler.

## 5i – Zwei gleich gebaute Bereiche; Stufenanzeige in drei Varianten
**A) Einheitlicher Aufbau.** Das Cockpit besteht nur noch aus zwei gleich gebauten Bereichen, „Zu besprechen“ und „Unter Beobachtung“:
Bereichskopf (Pfeil, Titel, „n Etappen“, eine Hinweiszeile) > Flug-Überschrift (einklappbar: Flugname, „n Etappen“, Stufenzeile „Stufe 1: 2 von 22 · …“ der dort liegenden Etappen) > Spaltenkopf (einmal je geöffnetem Flug) > Etappenzeilen > Fehlerzeilen. Dieselben Funktionen `flugGruppe()` und `etappe()` zeichnen beide Bereiche.
- **Unterschied nur durch Farbe und Wort:** „Zu besprechen“ warm (Bernstein: Kopf-Tönung und 6 px Rand links), „Unter Beobachtung“ kühl (Blaugrau: Kopf-Tönung und Rand). Der Rest der Fläche bleibt neutral.
- **Anfangszustand:** „Zu besprechen“ offen mit offenen Flügen, „Unter Beobachtung“ zu. Der Sprung aus der Fußzeile öffnet Bereich und Flug, scrollt hin und hinterlegt kurz gelb (wie 5g/5h).
- **Entfallen (Sonderbauten):** die Zeile „n Etappen zu besprechen · m unter Beobachtung“ mit Link, die reiche Flug-Karte oben (Gesamt „x von y falsch · %“, „Schnitt des Kindes“), die Farbtönung und Randstreifen einzelner Etappenzeilen (besprochen/beobachtet/wieder da). Es bleiben als Ausnahmen: Zustands-Chips unten (besprochen/beobachtet/einzelne Fehler, „wieder da“, „in Besprechung“), der Knopf „Beobachten“ nur oben und die Fußzeile „weitere Fehler … · unter Beobachtung ›“ (Brücke nach unten) mit „n Etappen ohne Fehler“ als Text.
- Die Gesamtzahl des Flugs steht nur noch indirekt da: gezeigte Fehler in der Stufenzeile plus Fußzeile „weitere Fehler (Stufe …)“.

**B) Stufenanzeige.** Neue Seite `varianten.html`: dieselbe Flug-Karte (4 Etappen, erfundene Daten) in drei Varianten, jeweils auch in Handy-Breite (360 px, rechts neben der großen Karte; auf dem Handy selbst ist die Seite die Handy-Ansicht).
- **A – nur Text:** eine Zeile je Etappe „3 von 14 · [St. 1] 1/6 · [St. 2] 2/8 · [St. 3] –“, Stufe als kleine farbige Marke. Am Handy bleibt es einzeilig bis ca. 3 Stufen, bricht sonst sauber vor der nächsten Marke um.
- **B – Tabelle mit festen Spalten:** Gesamt | Stufe 1 | Stufe 2 | Stufe 3, jede Zelle „1 von 6“, Fehler > 0 fett, 0 und „–“ grau, keine Kästchenfarben, Spaltenköpfe einmal oben. Am Handy steht der Etappentitel oben, die vier Zellen darunter in gleicher Spaltenbreite (kein Querrollen).
- **C – Balken:** je Stufe ein kurzer Balken (Anteil falsch) plus „1/6“; Gesamt rechts neben dem Titel (Handy: eigene Zeile).
- **Im Cockpit eingebaut: B.** Oben im Cockpit steht „Varianten ansehen“. Prozentzahl je Etappe entfällt.
- Bilder: `31-varianten-a`, `32-varianten-b`, `33-varianten-c` (390/820/1280); Cockpit-Bilder 01–05, 10–15, 20, 24–30 neu. Geprüft bei 390/820/1000/1280: Tippflächen ≥ 44 px, kein horizontales Scrollen, keine Konsolenfehler (Cockpit und Varianten).

## 5j – zurück zu den farbigen Stufenkästchen (flach, eine Zeile)
Entscheidung des Nutzers: Fehleranzeige wieder wie 5h, Aufbau aus 5i bleibt.
- **Etappenzeile:** „3 / 14“ mit „21 %“, rechts drei Stufenkästchen (hell-/mittel-/dunkelblau, „–“ grau, 0 grau). Fehler und Anzahl stehen jetzt **nebeneinander in einer Zeile** („1/6“, „2/8“, 14 px fett), die Kästchen sind dafür breiter und flacher (68 × 30 px am großen Bildschirm, 64 × 30 px am Handy; vorher 34 × 38 px mit zwei Zeilen).
- **Spaltenköpfe:** „St.1 St.2 St.3“ einmal über den Kästchen, unter jeder geöffneten Flug-Überschrift (am großen Bildschirm zusätzlich „Etappe“ und „falsch“).
- **Handy (390 px):** In der ersten Zeile stehen Titel (mit Warum-Zeile) und „3 / 14 · 21 %“; die drei Kästchen stehen **in allen Zeilen einheitlich in einer zweiten Zeile** unter dem Titel, die Spaltenköpfe darüber im selben Raster. Ab 760 px stehen alle in einer Zeile.
- **Flug-Überschrift (in beiden Bereichen gleich):** Name, „n Etappen“, „13 von 88 falsch · 15 %“ (ohne „Schnitt des Kindes“), darunter die Stufenzeile mit kleinen Kästchen „1 3/40 · 2 6/30 · 3 4/18“ (Werte des ganzen Flugs; gezeigte + „weitere“ in der Fußzeile = Flug).
- **Entfernt:** Tabelle (Variante B) im Cockpit, Link „Varianten ansehen“, `varianten.html` und ihre Bilder 31–33.
- **Unverändert aus 5i:** zwei gleich gebaute aufklappbare Bereiche (warm/kühl), einklappbare Flüge, Anfangszustand, Fußzeile mit Sprung, Zustands-Chips.
- Geprüft bei 390/820/1000/1280: Tippflächen ≥ 44 px, kein horizontales Scrollen, keine Konsolenfehler. Bilder 01–05, 10–15, 20, 24–30 neu.
