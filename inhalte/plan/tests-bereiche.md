# Tests: Rundgang, Bereichs-Läufe, voller Lauf

Der volle Lauf (698 Tests) dauert auf dem 2-Kern-Rechner etwa 37 Minuten. Für die Arbeit zwischendurch gibt es deshalb
einen kurzen Rundgang und Läufe je Bereich. Die Tests selbst sind unverändert; welcher Test zu welchem Bereich gehört,
steht in `tests/bereiche.json`.

## Befehle

Vorher einmal (nur auf diesem Rechner ohne Browser-Download):
`export PW_TEST_EXECUTABLE=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome` (das Startskript setzt ihn selbst, wenn die Datei da ist).

| Befehl | Was er tut |
|---|---|
| `npm run test:rundgang` | 14 Seiten-Tests (jede Seite bei 390 und 1280 px) + 41 ausgewählte bestehende Tests, 55 Tests |
| `npm run test:bereich -- cockpit besprechung` | nur die Tests dieser Bereiche (ein oder mehrere) |
| `npm run test:bereiche` | alle Bereiche mit Zahl der Tests und Beschreibung |
| `npm run test:zuordnung` | prüft nur, ob jeder Test in genau einem Bereich liegt |
| `npm run test:voll` | alle Tests in einem Prozess, wie bisher `node --test tests/lernen*.test.cjs` |
| `npm run test:voll:parallel` | dieselben Tests in zwei Prozessen, die 10 Zeitmess-Tests danach einzeln |
| `node tools/tests/lauf.cjs liste [bereich]` | Tests (Name, Datei:Zeile) je Bereich |

Vor jedem Lauf prüft das Skript: jeder Test liegt in genau einem Bereich, kein Testname kommt doppelt vor, in
`bereiche.json` steht kein Name, den es nicht mehr gibt. Sonst bricht es mit einer Liste ab (Exit-Code 2).
Ein neuer Test muss deshalb in `bereiche.json` eingetragen werden (Name unter `namen` oder ein Muster unter `muster`
des Bereichs; die Meldung nennt einen Vorschlag). Bei einem Lauf mit Namensfilter fehlt ein Test nie unbemerkt:
am Ende steht „erwartet: n, stimmt“.

`npm test` bleibt wie es war (`node --test tests/*.test.cjs`, also auch die Unterkunfts-Tests).

## Bereiche

| Bereich | Tests | deckt ab |
|---|---|---|
| `kind-ueben` | 48 | Erklären, Üben, Bordkarten, Takt der nächsten Bordkarte, Auswahl-Antworten mischen, Lücken/Strich, Dauer |
| `landung-wdh` | 68 | Landebildschirm, Knobeln, Sterne, Check-in/Wiederholungsrunde, Mischkarten, Nachbessern, abgelegte Etappen |
| `test-korrektur` | 23 | Flugtest (Auskunft bereit/laufend), Testergebnis, Korrektur, Nachtragstest |
| `cockpit` | 51 | Cockpit „Was wackelt“: Beobachten, Zählung, Pakete, Etappenzeile, Kinder-Umschalter |
| `besprechung` | 88 | Besprechung starten, Besprechungsseite, Besprochen/Wieder öffnen, Herausnehmen, Sammelvorgänge, späte Antworten |
| `ueberblick` | 38 | Überblick (Matrix, Leiste) und Kind-Seite (Tage, Entwicklung) |
| `lehrplan` | 47 | Lehrplan-Matrix, Fahrplan/Planen, Schutz-Rückfragen, Kind-/Reiterwechsel |
| `einstellungen` | 44 | Einstellungsseite, Revisionen, Konflikte, Zugangswechsel, Schalter |
| `regeln-info` | 53 | Regel-Universum, Tafeln, Suche, „Ändern lassen“, Info-Seite, Reisewörter |
| `expedition` | 9 | Expeditionen auf der Abflugtafel, Stempel-Sammlung, Elternansicht |
| `advent` | 35 | Adventskalender, Gutscheine, Rahmenschmuck, Bildrate |
| `start-ziel` | 42 | Eltern-/Lehrer-Startseite, Fehlerseiten, Zieldatum und Prognose, Pausen |
| `reisekarte` | 72 | Reisekarte (Ebenen, Flaggen, Haltestellen), Startkarte, „Mein Weg“, Stempel über der Karte |
| `netz-sw` | 54 | gleichzeitige Abrufe, Wartefristen, Ausfälle, Kind-/Zugangswechsel, Service-Worker, Release-Regeln |
| `bruch` | 24 | Darstellung von Brüchen (reine Funktionstests) |
| `sonstiges` | 2 | Einzelfälle |
| `rundgang` | 14 | die Seiten-Tests des Rundgangs (`tests/rundgang.test.cjs`) |

Summe 698 Lern-Tests + 14 Rundgang-Tests = 712, 0 nicht zugeordnet. Die Zuordnung folgt dem Hauptthema des Tests;
manche Tests berühren zwei Bereiche (z. B. COCKPIT-S2 liegt in `besprechung`).

## Faustregel: welche Änderung, welcher Lauf

| Änderung | Lauf |
|---|---|
| reine Darstellung (CSS, Texte, Abstände) | `test:rundgang` + der betroffene Bereich |
| eine Seite oder ein Knopf (z. B. nur Cockpit) | der Bereich der Seite (+ Rundgang) |
| Speicherlogik, Server-Aufrufe, Fristen, Sitzung/Zugang, Service-Worker | betroffene Bereiche + `netz-sw` + vor Live `test:voll` |
| gemeinsamer Code (lernen.js Kern, app.js, sw.js, Routing) | `test:voll` |
| größeres Paket vor dem Live-Schalten | immer `test:voll` (oder `test:voll:parallel`) |

## Gemessene Zeiten (Rechner mit 2 Kernen; andere Helfer liefen teils gleichzeitig, Last in Klammern)

- Voller Lauf, ein Prozess (alt, Lauf 18:14 Uhr): 698 Tests, 694 bestanden, 0 rot, 4 übersprungen, 37,2 min.
  Die Summe der Einzeltests ist 37,1 min: Aufbau/Abbau (Browser, Server) machen nur wenige Sekunden aus, Beschleunigung
  durch „Browser wiederverwenden“ bringt nichts.
- Voller Lauf parallel (neu): 698 Tests, 694 bestanden, 0 rot, 4 übersprungen, 24,1 min (Last 2,7–4,2, also unter Fremdlast).
- Rundgang: 2 min 50 s (Last 3,6–4,6); davon 14 Seiten-Tests etwa 20–30 s.
- `ueberblick` (38 Tests): 2,0 min (Last 2,3–3,1). `einstellungen` (44): 5,5 min (Last 1,7–2,3; ein einziger Test dauert 3,5 min).
  `cockpit besprechung` (139): 8,6 min (Last 1,0–1,7).

## Was der Rundgang findet – und was nicht

Findet: Seite lässt sich gar nicht öffnen, JavaScript-Fehler (Seiten- und Konsolenfehler), leerer Hauptinhalt,
„undefined“/„NaN“ im Text, Querrollen bei 390 oder 1280 px, Hauptknopf reagiert nicht, grobe Server-Nachbau-Brüche.
Geprüft: mit einer absichtlich eingebauten Störung (Skriptfehler + Mindestbreite) wurden alle 14 Seiten-Tests rot.

Findet nicht: Randfälle (Netzfehler, späte Antworten, Doppelklicks, Zugangswechsel), Speicherlogik, genaue Texte,
Layout im Detail (Überlappungen, Tippflächen, Kontrast), Zeitverhalten, Service-Worker-Wechsel alt→neu,
Zieldatum-Rechnung. Dafür gibt es die Bereichs-Läufe und den vollen Lauf.

## Schwankende / zeitabhängige Tests

Diese 10 Tests messen Zeit (Bildrate beim Ziehen „ADV 14“, „LZ-App: Wechsel flüssig < 100 ms“, Fristen in App-12/3,
App-16/4, 1361 (2), 1372-1, DAUER-S, ADV 27, WT). Im parallelen Lauf laufen sie nach den beiden Gruppen einzeln
(`allein` in `bereiche.json`). Läuft auf dem Rechner gleichzeitig etwas anderes, können sie trotzdem schwanken.
Mit `LERN_CPU=4` drosselt der Test die Browser-CPU (bestehende Einstellung).

## Technik

- `tools/tests/lauf.cjs`: Startskript. `tools/tests/auflisten.cjs`: listet die Tests einer Datei, ohne Browser.
- Namensfilter über `node --test --test-name-pattern=^Name$` je Test.
- `tests/rundgang.test.cjs` holt Testserver, Browser und Server-Nachbau aus `tests/lernen.test.cjs`
  (`tests/hilfe/lernen-bausteine.cjs` liest dort den Kopf und die gebrauchten Hilfsfunktionen, ohne die Datei zu ändern).
  Ändert jemand den Kopf von `lernen.test.cjs` grundlegend, meldet das der Rundgang mit einer klaren Fehlermeldung.
- Die bestehenden Tests schreiben beim Lauf Bilder in `inhalte/pruefung/…/bilder` (Git zeigt sie als geändert) –
  nach einem Lauf nicht mit committen.
