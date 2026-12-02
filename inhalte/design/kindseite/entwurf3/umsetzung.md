# Kind-Seite des Lehrers, Reiter „Überblick“ – Entwurf 3 (ganze Seite, kompakt)

Klickbarer Entwurf (`index.html`, `daten.js`; alles erfunden: Testkind, Mathe Klasse 8, 10 Lerntage, „heute“ = Mi 2.12.2026, Länder/Städte ausgedacht). Echte `style.css`, Kopf wie `lernKindKopf`. Bilder in `bilder/` (390/820/1280): `01-zugeklappt`, `02-aufgeklappt` (alles offen), `03-nach-tag`, `04-nach-tag-aufgeklappt`, `05-aeltere`. Entwurf 1 und 2 bleiben daneben. Links in der Seite: „Zu besprechen“ springt in das Cockpit-Muster `../../wackelt/entwurf5/index.html`.

## 1. Inventar: was die Kind-Seite heute zeigt (lernen.js: `lernKindKopf`, `lernUeberblickKarten`, `lernZdLehrerKarte`)
| Element | Wozu der Lehrer es braucht · wie oft | Markierung | Im Entwurf 3 |
|---|---|---|---|
| Zurück ‹ | zurück zur Kinderliste · selten | – | unverändert (App-Kopf) |
| Kinder-Umschalter (Chips, Pfeile, Alt+←/→) | Kind wechseln · mehrmals je Sitzung | – | unverändert |
| Reiter Überblick / Was wackelt (+Zahl) / Lehrplan | Navigation · ständig | Zahl am Reiter **doppelt** zur Karte „Zu besprechen“ | unverändert |
| Lernen starten ›, ⚙ Einstellen, ⓘ (Handy: ⋯-Menü) | Kind starten / Schulart, Klasse, Stufen, Notizen / Hilfe · gelegentlich | – | unverändert (App-Kopf); „Verwaltung“ in „Mehr“ verweist auf ⚙ |
| **Gerade dran** (Titel, „Etappe j von n“, Balken, „Im Lehrplan öffnen“) | woran das Kind jetzt arbeitet · täglich | Sprung „Im Lehrplan öffnen“ **doppelt** zum Reiter Lehrplan | Abschnitt „Gerade dran · n“ mit allen angefangenen Flügen einzeilig + Minibalken; Link bleibt, steht im Aufgeklappten |
| **Als nächstes** (Plätze 2–4, „Fahrplan ändern“) | was kommt · täglich bis wöchentlich | „Fahrplan ändern“ **selten**, doppelt zum Reiter Lehrplan | Abschnitt „Als nächstes · 3“; „Fahrplan ändern“ nach „Mehr“ |
| **Zu besprechen** (Zahl, bis 3 Titel, „Zu Was wackelt“) | was der Lehrer tun muss · täglich | **doppelt** zur Zahl am Reiter und zum Cockpit | eine warme Zeile mit Zahl, 3 Titeln und Sprung ›, keine Karte |
| **Diese Woche** (Lerntage, Bordkarten, % richtig, „zuletzt …“, Ampel-Rand, Pausentext) | wie läuft es · täglich | – | Textzeile ganz oben mit grünem Rand |
| **Ziel** (Zieldatum, Lage, Prognose, nötig/schafft je Lerntag, Etappen offen; Ziel setzen/ändern/ablegen) | liegt das Kind im Plan · wöchentlich, Pflege selten | Pflege-Knöpfe **selten** | Zielzeile neben „Diese Woche“ (Datum, Lage, Abstand, Tempo); Pflege in „Mehr“ |
| **Zuletzt geschafft** (3 Flüge, Stufenzeichen, Datum, „kann schon“) | was ist erledigt · wöchentlich | „kann schon“ ohne Datum (siehe Fragen) | „Fertig“ nach Flug / nach Tag |
| **Stand** (Ringe je Klasse + kleine Ringe der anderen Schularten, „x/y Themen“, Tabelle „noch x von y Flügen · Etappen“, Zusatz eingeplant, Einstufung je Schulart) | Standort im Lehrplan · gelegentlich | Ringe und Tabelle zeigen **dieselben Zahlen doppelt**; ganzer Block **selten**, Reiter Lehrplan zeigt ihn größer | nur Textzeilen in „Mehr“; Ringe bleiben im Reiter Lehrplan |
| **Notiz zum Kind** (heute nur in ⚙ Einstellen) | Merkzettel (Prüfung, Besonderheiten) · selten | auf dem Überblick heute nicht sichtbar | **neu und optional**: eine Zeile in „Mehr“ |

## 2. Neue Ordnung nach den Fragen des Lehrers
1. **Wie läuft es?** Eine Kopfzeile (zwei Teile): „Diese Woche: 5 Lerntage · 205 Bordkarten · 85 % richtig · zuletzt heute“ und „Ziel 15.1. IM PLAN · 3 Tage früher · schafft 2,1, nötig 1,8 Etappen je Lerntag“. Am Laptop in einer Zeile, am Handy drei Zeilen.
2. **Woran arbeitet das Kind?** „Gerade dran · 2“.
3. **Was muss ich tun?** „Zu besprechen · 5 …“ als warme Zeile mit Sprung ins Cockpit (am Laptop über die ganze Breite oberhalb der drei Spalten, am Handy zwischen Dran und Nächstes).
4. **Was kommt?** „Als nächstes · 3“.
5. **Was ist geschafft?** „Fertig · 4 in 7 Tagen“ mit Umschalter **nach Flug | nach Tag**.
6. **Selten:** „Mehr“ (einzeilig zugeklappt mit der Stand-Kurzfassung „Kl. 7 100 % · Kl. 8 41 % · Kl. 9 6 %“); aufgeklappt: Stand im Lehrplan (Zeilen, Einstufung, Zusatz), Fahrplan, Ziel, Notiz, Verwaltung – je Zeile mit Link.
Am Laptop stehen Dran | Nächstes | Fertig in **drei Spalten einer gemeinsamen Karte**; am Handy untereinander in dieser Reihenfolge (Dran, Zu besprechen, Nächstes, Fertig).

## 3. Kompaktheit – so wird gespart
- Eine gemeinsame Karte mit schlanken Abschnittszeilen („GERADE DRAN · 2“); keine Kachel in der Kachel.
- Zugeklappt zeigt jeder Abschnitt nur das Wichtigste: Dran alle Flüge einzeilig (Land hinter dem Flug, „2/5“ + Minibalken oder „Test offen“); Nächstes die Titel in einer Zeile mit Punkten; Fertig nur der letzte Flug + „3 weitere“.
- Marken als kleine Zeichen: ✓ gelandet, ↺ wieder gelandet, ▶ gerade in Arbeit, ○ offen, ★ Flugtest bestanden; Legende in einer grauen Zeile, erscheint nur wenn Etappen offen sind. Nur „Test offen“ bleibt ein Wort-Chip (nicht eindeutig als Zeichen).
- **Fertig, Umschalter:** „nach Flug | nach Tag“ als kleine Reiter im Abschnittskopf; die Wahl merkt sich die Seite (hier `localStorage`, in der App je Lehrer-Gerät). „Nach Tag“ ebenso kompakt: eine Zeile je Tag („Mi 2.12. heute – 4 Etappen · 1 ★“), aufklappbar zu Flügen und Etappen; zugeklappt der neueste Tag + „n weitere Tage“; Tage ohne Landung als schmale graue Zeile.

## 4. Höhen (gemessen, Bereich der Seite unter dem Kopf)
| Zustand | 390 | 820 | 1280 |
|---|---|---|---|
| **Entwurf 2** zugeklappt (nur 3 Bereiche + Platzhalter) | 1053 | 936 | 611 |
| **Entwurf 3** zugeklappt, **ganze Seite** (Kopfzeile, Zu besprechen, 3 Abschnitte, Mehr, Platzhalterzeile) | **653** | **615** | **365** |
| dasselbe ohne die Platzhalterzeile am Ende | 562 | 525 | 275 |
| Entwurf 2 mit geöffneten Flügen | 1764 | 1576 | 1126 |
| Entwurf 3 alles aufgeklappt (Flüge, Etappen, Mehr) | 2032 | 1920 | 1187 |
| Entwurf 3 „nach Tag“ alles aufgeklappt | 2282 | 2170 | 1356 |
Entwurf 3 zeigt also **mehr** als Entwurf 2 (Ziel, „Zu besprechen“, Mehr) und ist zugeklappt trotzdem 400 / 321 / 246 px niedriger. Am Laptop (365 px + ca. 90 px Kopf) passt alles ohne Rollen auf einen Bildschirm; am Handy ca. 650 px + Kopf ≈ ein Bildschirm (Ziel war 1,5). Zahlen für die heutige App-Seite habe ich nicht gemessen.

## 5. Was für die Kompaktheit geopfert wurde
- Alles bleibt erreichbar, aber **verschoben**: Ringe (grafisch) und Tabelle des Standes (jetzt nur Textzeilen in „Mehr“, Ringe nur noch im Reiter Lehrplan), „Fahrplan ändern“ (nach „Mehr“), Ziel-Pflege (nach „Mehr“), große Karte „Zu besprechen“ (eine Zeile; die Zahl am Reiter bleibt).
- **Weggefallen ohne Ersatz im Überblick:** der Satz „Etappe j von n“ (jetzt „2/5“), die kleinen Ringe der anderen Schularten, die Pausen-/Ampel-Erklärtexte unter „Diese Woche“ (nur grüner Rand und „zuletzt heute“), die dritte Zeile „Etappen offen“ der Zielkarte, die Stufenzeichen (◉ ↻) in „Zuletzt geschafft“ (im Entwurf trägt jeder Flug sein Land statt eines Stufenzeichens; Stufe steht im Reiter Lehrplan). Alles Vorschläge, kein Beschluss.
- Zeilen sind echte 44 px hoch (kein unsichtbar vergrößerter Rand: Überlappung hätte die Tippflächen verkleinert); gespart wird stattdessen an Abständen, Karten und Wiederholungen.
- Lange Flugnamen laufen auf dem Handy über zwei Zeilen (Land bleibt dahinter) – kein Abschneiden.

## 6. Was der Server liefern müsste
Wie Entwurf 2 (Etappen mit Zustand und Landedatum, Land, Stadt, Flugtest mit Datum, Lerntage, Fahrplan-Platz) plus: Zielangaben je Kind (heute schon `ziel`), Zahl und Titel „zu besprechen“ (heute `schule_wackelt_lesen`), Stand je Klasse als Zahlen (heute `schuljahr_stand`/Matrix), Notiz zum Kind (heute nur in ⚙).

## 7. Offene Fragen
1. Darf der Überblick den Standring (grafisch) ganz verlieren, wenn der Reiter Lehrplan ihn zeigt?
2. „Kann schon“-Flüge (ohne Datum): in „Fertig nach Flug“ hinten als eigene Zeile „ohne Datum“?
3. Soll „Fahrplan ändern“ zusätzlich als Kurzlink im aufgeklappten „Als nächstes“ stehen (Doppelung bewusst)?
4. Notiz zum Kind auf dem Überblick sichtbar machen (neu) oder nur in ⚙?
5. Reicht „Zu besprechen“ als Zeile, oder soll bei 0 offenen Etappen die Zeile ganz verschwinden?
