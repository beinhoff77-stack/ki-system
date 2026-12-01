# Release 0.97 – Auslieferungsliste (vorbereitet, NICHT ausgeführt)

Stand: integrierter Arbeitsstand `lernen-app` (ab 26ffdf23, mit den Nachbesserungen zu Urteil 1261). Grundlage: Release-Regel in `inhalte/plan/ladezeiten.md`, Urteil 1230 (gemeinsames Release mit Versionssprung), Urteil 1241, Urteil 1246 und Urteil 1261; dazu der Zusatz „Rahmenschmuck“ (Kartendekoration fest am Rahmen statt mitlaufender Ebene).
Live geht nur, was der Nutzer mit „Live“ freigibt; Merge auf `main` erst danach.

**Vorbereitet (App-8, Urteil 1272):** Abschnitt 1 ist auf dem Zweig `helfer-app-fix6` als eigener Release-Commit umgesetzt (0.97.0 überall, Cache `v190`, `LERN_ADVENT.karte = 'test'`, `LERN_TEST_MISCHEN` unverändert `true`). Release-Test mit `RELEASE_CACHE_VORHER=v189` grün. Nicht auf `main`, nicht live.

## 0. Reihenfolge (Klartext)

Entscheidung des Nutzers (zuerst): Kartendekoration nur fürs Testkind. **Geltender Stand ab 0.97.1: `LERN_ADVENT.karte = true` – Schmuck für alle** (Abschnitt App-15).

1. **Live 0.97** (dieses Release, `LERN_ADVENT.karte = 'test'`, Server-Schalter `advent_aktiv` noch `0`).
2. **Testkind-Belegung**: Probe-Türen auf der Eltern-Seite setzen (Abschnitt „Pilot mit dem Testkind“).
3. **`advent_aktiv = 2`** (nur das Testkind); danach die Pilotseite vollständig neu laden.
4. **Pilot am Testkind**: Etappe schaffen → Tür nach der Etappe → Kalender (eine Seite mit „Meine Gutscheine“) → Gutschein einlösen; Karte ziehen und zoomen: der Rahmenschmuck (Tannengehänge oben) bleibt stehen, die Karte läuft flüssig darunter; Zoom-Knöpfe, ⓘ und Pins am oberen Rand bleiben bedienbar.
5. **Advent für alle**: `advent_aktiv = 1` (Kalender, Türchen, Gutscheine für beide Kinder; die Kartendekoration gilt seit 0.97.1 schon für alle).
6. **Dekoration für alle**: erst nach der Probe des Nutzers am echten Handy – `LERN_ADVENT.karte = true`, Release mit Versionssprung.
   Die Handy-Probe prüft: Ziehen UND Zwei-Finger-Zoom flüssig (Ziel der Bildrate: ≥ 95 % der Karte ohne Schmuck; im Testrechner ohne Grafikkarte gemessen 85–99 %, siehe ADV 14), und oben bleibt alles bedienbar – Zoom-Knöpfe, ⓘ, Regel-Universum und Pins, die unter das Tannengehänge geraten.

## 1. Gemeinsam in EINEM Release umstellen (0.96.0 → 0.97.0)

| Stelle | Was | Anzahl heute |
|---|---|---|
| `index.html` | jedes `?v=0.96.0` (CSS und JS) | 21 |
| `lernen/index.html` | jedes `?v=0.96.0` | 6 |
| `app.js` | `const APP_VERSION = '0.96.0'` | 1 |
| `lernen/schule.js` | `const APP_VERSION = '0.96.0'` | 1 |
| `sw.js` | jede `?v=0.96.0` in `HUELLE` (inkl. `./lernen-advent.js` und `./lernen-advent.css`) | 24 |
| `sw.js` | Cache-Name `CACHE_PREFIX + 'v189'` → `'v190'` | 1 |

Hinweise:
- `lernen-advent.js` und `lernen-advent.css` stehen in keinem HTML. `lernen.js` lädt sie mit **seinem eigenen** `?v=` nach (`LERN_ADVENT_QUELLE`), also automatisch in derselben Version. In `HUELLE` müssen sie trotzdem mit der neuen Version stehen.
- Der Cache-Name muss sich bei jedem Release ändern, sonst bleibt die alte Hülle auf den Geräten.
- Assets nie unter alter Adresse mit neuem Inhalt ausliefern: erst alle `datei?v=0.97.0` veröffentlichen, dann die beiden HTML-Einstiege und `sw.js` (oder alles in einem Schritt).

## 2. Schalter vor dem Live-Gang prüfen

| Schalter | Datei | heute | Entscheidung |
|---|---|---|---|
| `LERN_TEST_MISCHEN` | `lernen.js` | `true` | laut Urteil 1230 erst nach „Mischen“ live; sonst auf `false` |
| `LERN_MISCHEN_ZAHLENFOLGE_BEHALTEN` | `lernen.js` | `false` | offene Frage an den Nutzer |
| `LERN_ADVENT.karte` | `lernen.js` | `true` (seit 0.97.1; vorher `'test'`) | `true` = Rahmenschmuck der Reisekarte für alle, `false` = gar nicht, `'test'` = nur für Testkinder (`ist_test`), reguläre Kinder ohne Schmuck. Ausgeliefert wird `'test'` (Urteil 1246; Entscheidung des Nutzers: zuerst nur das Testkind). Unabhängig vom Server-Schalter. Der ausgelieferte Wert ist die **Obergrenze** (Urteil 1261): ein Gerät kann nur einschränken (localStorage `lern.advent.karte` = `aus`), nie erweitern; andere Werte werden ignoriert |
| Server-Schalter Advent | Datenbank | – | ADVENT-S (helfer-advent-s2) muss vor oder mit der App eingespielt sein (`erwartet_nr`, `schon_offen`, `andere_tuer`) |

### Rahmenschmuck statt mitlaufender Kartenebene (Zusatz „Rahmenschmuck“)
- Die Weihnachts-Dekoration der Reisekarte ist EIN stehender Streifen oben am Kartenrahmen (Tannengehänge mit Lichtern in fester Folge Gold · Rot · Warmweiß · Grün, Goldschleifen, Zweigbüschel mit Goldstern, leichte Schneekante mit Eiszapfen, ruhiger Lichtschein). Er zieht und zoomt nicht mit, hat keine Animation und keine Schleife und wird nur bei neuer Größe/Lage neu gezeichnet.
- Entfallen: Tönung/Nordlicht unter der Karte, Mützen und Schneehäubchen auf den Pins, Stern über „gerade dran“, Tannen/Pakete, Schnee, Schlitten, Stiefel (6.12.), Feuerwerk (31.12.), Qualitätsstufen (`LERN_ADVENT.qualitaet`) und die Bildraten-Messung. Bleiben: Schneehaube auf „Gerade dran“, Mütze am Jugendwort-Schild.
- Alte Gerätemerker (`lern.advent.qualitaet`, `lern.advent.aus`, `lern.advent.langsam`) wirken nicht mehr.

### Kartenschmuck getrennt vom Server-Schalter
- Die Dekoration der Reisekarte hängt nur am Gerätedatum (1.12.–6.1.) und an `LERN_ADVENT.karte` – **nicht** am Server-Schalter `advent_aktiv`. Auch Kinder mit `advent_aktiv = 0` sehen sie.
- Ausgeliefert wird seit 0.97.1 `LERN_ADVENT.karte = true`: alle Lernenden sehen die Dekoration (vorher `'test'`, nur das Testkind). Gar nicht: `false` (eine Zeile in `lernen.js`, Release mit Versionssprung). Einzelgerät abschalten: localStorage `lern.advent.karte = aus`.

### Pilot mit dem Testkind (Server-Schalter `advent_aktiv = 2`)
- Eltern-Seite „Adventskalender“ (`#/adventeltern`) → Testkind → Probe-Türen belegen (nur geschlossene Türen; `schule_advent_belegung_setzen`, `lernender_id` = Testkind):
  - Tür 1 Gutschein „Probe-Gutschein“ (zum Einlösen),
  - Tür 2 Krampus „Probe-Aufgabe“ (Eltern haken ab),
  - Tür 3 Sterne 50,
  - Tür 4 Bild (Motiv beliebig, ein Satz),
  - Tür 5 Gutschein Variante Tauschkarte (nur wenn Tausch an),
  - Tür 6 Karte (fest), Tür 24 Karte mit Sterne-Jackpot (fest).
- Ablauf am Testkind: eine Etappe schaffen → Tür nach der Etappe → Kalender (eine Seite mit „Meine Gutscheine“) → Gutschein einlösen → Eltern: Krampus „Erledigt“.
- **Nach dem Umschalten `advent_aktiv` 0 → 2 (oder 2 → 1) die Pilotseite vollständig neu laden** (App schließen bzw. Seite neu laden): Die App merkt sich „nicht aktiv“ für die laufende Sitzung und fragt sonst nicht erneut.

## 3. Prüfung (automatisch)

- Test „1175/5 Release-Regel“ in `tests/lernen-tempo.test.cjs`. Er prüft:
  - eine Version in beiden HTML-Einstiegen, in `HUELLE` und in beiden `APP_VERSION`;
  - jede `?v=`-Datei beider Einstiege steht in `HUELLE`;
  - seit 0.97 zusätzlich: `lernen-advent.js` und `lernen-advent.css` stehen mit derselben Version in `HUELLE`, und `lernen.js` leitet die Advent-Adressen aus seinem eigenen `?v=` ab.
- Cache-Name: Mit `RELEASE_CACHE_VORHER=v189 node --test tests/lernen-tempo.test.cjs` prüft derselbe Test, dass der Cache-Name **nicht** mehr der des vorigen Releases ist. Diese Prüfung gehört zum Release-Lauf.
- Danach alle Tests: `tests/lernen.test.cjs`, `tests/lernen-tempo.test.cjs`, `tests/lernen-regeln.test.cjs`.

## 4. Nach dem Live-Gang am Testkind

- Neu laden: Die App meldet 0.97.0, und die alte Hülle ist weg (Service Worker mit neuem Cache-Namen).
- Advent: Türchen nach einer Etappe, Kalender, „Meine Gutscheine“; auf der Reisekarte (seit 0.97.1 bei allen Lernenden) hängt das Tannengehänge oben fest am Rahmen und bewegt sich beim Ziehen nicht mit.
- Test mit Auswahl-Bordkarten: Reihenfolge gemischt (falls eingeschaltet), Antworten und Ergebnis stimmen.

## 5. Release 0.97.1 (App-9, vorbereitet auf `helfer-app-fix6`, nicht live)

- Inhalt: Reisepass/Stand ohne falsche Nullen, wenn `schule_konto` scheitert (einmal wiederholt, sonst Hinweis „Stand konnte nicht geladen werden“ mit „Erneut versuchen“).
- Versionssprung wie Abschnitt 1: 0.97.0 → 0.97.1 an allen Stellen (`index.html` 21, `lernen/index.html` 6, `sw.js` `HUELLE` 24, beide `APP_VERSION`), Cache `v190` → `v191`.
- Release-Test: `RELEASE_CACHE_VORHER=v190 node --test tests/lernen-tempo.test.cjs`.
- Schalter: `LERN_ADVENT.karte = true` ab 0.97.1 (App-15, siehe unten), `LERN_TEST_MISCHEN = true` unverändert.

### Nachträge zu 0.97.1 (App-10 bis App-12, Urteile 1280, 1283, 1287)
- Lesungen sind an Zugang und Schreibgeneration ihres Kindes gebunden; eine überholte Antwort wird nie ausgeliefert.
- Wartefrist (App-12/16): EIN absoluter Endzeitpunkt (Start + 8 s, `LERN_WARTE_MS`) für das Warten auf laufende Buchungen desselben Kindes – gilt für den ganzen Ladevorgang von Übersicht und Konto, auch über die äußere Wiederholung nach einem Netzfehler. Das ist eine Grenze für das WARTEN, keine garantierte Ladezeit (ein einzelner Netzabruf hat keine eigene Zeitgrenze). Danach „Stand konnte nicht geladen werden“ mit „Erneut versuchen“. Wechselt der Zugang während des Ladens, endet der Vorgang ohne Anzeige.
- Fehleranzeige (App-16, Werkstatt-Nachricht 1291): still ist NUR der Elternabruf (`schule_eltern`) mit HTTP 400 und exakt „Nur Eltern“; diese Meldung bei anderen Aktionen oder mit 403 ist nicht still. „Kein Zugriff“ ohne Wiederholen: 403 und die Konto-Absage „Kein Zugriff auf diesen Lernenden“ (HTTP 400). „Erneut versuchen“: Netzabbruch, 5xx, 429 und 400 „Interner Fehler“. Andere fachliche Absagen (übrige 4xx): Hinweis ohne Wiederholen. 401 beendet die Sitzung.
- Live-Prüfung zusätzlich: Schul-Einstieg mit Lehrer-Code → Startseite ohne Alarm.
- App-13: Flaggen (`karte/flaggen/*.svg`) im Service Worker „Cache zuerst“; übrige `karte/`- und `daten/`-Dateien fallen bei jeder Fehlantwort außer 404/410 auf die gespeicherte Fassung zurück. Nicht ladbare Flagge → neutraler Platzhalter statt Safari-„?“. Datumsanzeigen in Ortszeit (Zeitpunkte umgerechnet, reine Tage unverändert). Lange Zahlwörter mit weichen Trennstellen an den Fugen.
- Live-Prüfung zusätzlich (iPhone): Reisekarte Europa hineinzoomen, Land antippen → alle Flaggen bleiben; eingelöster Gutschein zeigt das Ortsdatum.
- Hinweis: Flaggen liegen im versionierten Cache – nach jedem Release werden sie einmal neu geladen.

### App-15: Rahmenschmuck für alle in 0.97.1 (Entscheidung des Nutzers)
- `LERN_ADVENT.karte = true`: der Rahmenschmuck der Reisekarte erscheint im Advent-Fenster bei allen Lernenden, nicht mehr nur beim Testkind. Abschnitt 0, Schritt 6 („Dekoration für alle“) ist damit Teil von 0.97.1.
- Unverändert: Zeitfenster 1.12.–6.1. (Gerätedatum), Geräteschalter `lern.advent` / `lern.advent.karte = aus`, Kalender/Türchen/Gutscheine weiter am Server-Schalter `advent_aktiv`.
- Der Schmuck lädt keine eigenen Dateien (Grafik inline bzw. als Daten-Adresse); `lernen-advent.js`/`.css` stehen versioniert in der Hülle (Cache zuerst). Ziehen/Zoomen löst durch ihn keine Netzanfragen aus (Test App-15).
- Weiter offen aus ADV 14: Bildrate am echten Handy (Ziel ≥ 95 % ohne Schmuck) – die Probe des Nutzers bleibt sinnvoll.

### App-14: einheitliche Prozentzahl (Entscheidung des Nutzers „Einheitlich“)
- „Mein Weg“ › Stand: Mini-Linien, Linienplan-Ringe und Klassen-Detail zeigen für die Schulart des Kindes dieselbe Zahl wie die Reisekarte (gelandete Etappen in %, `schuljahr_stand.klassen[].prozent`), die Flüge stehen daneben („2/15 Flüge“).
- Andere Linien (Realschule, IB MYP bzw. jede Schulart außer der des Kindes): `schuljahr_stand` liefert dafür keine Etappen – dort steht kein Prozent, sondern „f/n Flüge gelandet“. Für eine Etappen-Zahl auch dort müsste der Server `schuljahr_stand` je Schulart liefern (z. B. `schularten: { gym_by: {klassen…}, rs_by: …, ib_myp: … }`).
- Reisepass: „✈ n Flüge gelandet“ neben den Stempeln, mit Hinweis, wofür es einen Stempel gibt.
- Eltern-/Lehrer-Startseite: „x % der Etappen von Klasse k gelandet“ (aus `schuljahr_stand`); fehlt er, „f/n Flüge von Klasse k gelandet“; andere Schularten als Flüge.


## 6. Release 0.97.2: App-17 + App-18 (vorbereitet auf `helfer-app-fix6`, nicht live)
- 0.97.1 / `v191` ist live (main 6377bfbf). Deshalb neue Fassung: 0.97.1 → 0.97.2 an allen Stellen (`index.html` 21, `lernen/index.html` 6, `sw.js` `HUELLE` 24, beide `APP_VERSION`), Cache `v191` → `v192`. Release-Test: `RELEASE_CACHE_VORHER=v191 node --test tests/lernen-tempo.test.cjs`.
- App-17 (Gegenprüfung 1293/1): „Sitzt wieder!“ nur, wenn der Server die Nachbessern-Etappe als sitzend bestätigt (`karte.sitzt`); Folge erfüllt ohne Bestätigung → Karte bleibt, „Fast geschafft – die Etappe sitzt noch nicht ganz“, keine Advent-Abfrage; Status fehlt → Stand neu laden.
- App-18 (Gegenprüfung 1296): Service Worker – entfernte `karte/`-Dateien (404/410) löschen den gespeicherten Eintrag; Flaggen (nur `*.svg`) beim Fehltreffer mit HTTP-Revalidierung. „Mein Weg“ zeigt die Hauptklasse wie die Reisekarte („Mein Schuljahr: Klasse 5 · 26 %“), eine eigene Einstufung ist als „eingestuft“ gekennzeichnet; ohne Pflicht-Etappen überall „–“; Pflichtflüge (Server) und Flüge (alle) getrennt beschriftet.
- App-19 (Technikprüfung T5_TERM): Lücken-Aufgaben bekommen nur noch dann das freie Termfeld, wenn jedes □ ein Koeffizient direkt vor einer Variablen ist und kein „−“ direkt vor einem □ steht (`lernIstTermVorlage`, Spiegel `tools/aufgaben_technik.py`). Damit werden 111 Aufgaben (32 Schablonen: Einheiten, „und/bis/oder“, Polynome mit festem Anteil, Klammerformen, „□x − □“) wieder Kästchen und mit dem Soll lösbar; die 376 echten Term-Aufgaben (19 Schablonen) bleiben Termfeld. Hinweis „Tippe den Term ein …“ erscheint bei Kästchen nicht mehr (11 Aufgaben). Technikprüfung: T5_TERM 111 → 0.
- App-21: Vor dem Senden einer Zahl-, Mehrzahl- oder Lückenantwort (Kästchen und Term) werden alle Strich-Varianten (−, –, —, ‐, ‑, ‒, ﹣, －) zu „-“ (`lernAntwortFuerServer`): iPad-„–4“ kommt als „-4“ an. Gilt für Knobel-Bordkarte, Expedition, Üben/Check-in/Korrektur/Nachbessern (Lernseite), Test und Wiederholen; das Feld zeigt weiter das Getippte; „3–4“ bleibt ungültig. Keine Serveränderung.
- Gegenprüfung 1303 („Muss vorher“): N1 Service Worker – karte/ und daten/ in fester Reihenfolge je Adresse ab Anfragestart; ein älterer Abruf schreibt nach einer jüngeren 404/410 nicht mehr in den Cache. N2 „eingestuft“ aus der gewählten Stufe (auch ohne Server-Daten zu dieser Klasse). N3 Schuljahresblatt: Nachbarklassen ohne Pflicht-Etappen „–“ (auch Vorlesetext), 0/0 nie „geschafft“. N4 freies Termfeld liest alle acht Strich-Varianten. N5 Nachbessern: fehlt `karte.sitzt`, lädt die App bei jeder Folge erst den Stand (`schule_konto`) und zählt nie lokal weiter.
- Gegenprüfung 1308 („Muss vorher“): P1 „Sitzt wieder!“ – die abgeschlossene Etappe wird über Einheit und Lernziel aus der (ggf. neu geladenen) Liste entfernt; der Weiter-Knopf zeigt die nächste offene Etappe. P2 `tools/aufgaben_technik.py`: der Term-Block bekommt `LERN_STRICHE` und `lernStrichMinus` aus `lernen.js` mit (fehlende Abhängigkeit → klare Meldung). Zusatz: Hauptring des Schuljahresblatts mit eigenem Vorlesetext („keine Pflicht-Etappen“ bzw. Prozent).
- Live-Prüfung zusätzlich: Nachbessern bis 3 von 3 – nur mit Bestätigung des Servers „Sitzt wieder!“; „Mein Weg“ und Reisekarte zeigen dieselbe Klassenzahl.
