# Release 0.98.0 – Regel-Universum ↔ Erklärungen (App-20, vorbereitet auf `helfer-app-098`, NICHT live)

Grundlage: `lernen-app` a4b2275a (0.97.2 / `v192`). Live geht nur, was der Nutzer mit „Live“ freigibt; Merge auf `main` erst danach.

## Versionssprung 0.97.2 → 0.98.0, Cache `v192` → `v193`

| Stelle | Was | Anzahl |
|---|---|---|
| `index.html` | jedes `?v=` | 21 |
| `lernen/index.html` | jedes `?v=` | 6 |
| `app.js`, `lernen/schule.js` | `APP_VERSION` | je 1 |
| `sw.js` | `?v=` in `HUELLE` | 24 |
| `sw.js` | `CACHE_PREFIX + 'v193'` | 1 |
| `tests/lernen.test.cjs` | feste Versionsadressen | 3 |

Release-Test: `RELEASE_CACHE_VORHER=v192 node --test tests/lernen-tempo.test.cjs`.

## Inhalt (Entscheidung des Nutzers: nur freiwillig, keine Messung, keine Server- oder Datenbankänderung)

- **Daten:** `daten/regelbezug.json` (≈ 69 kB), gebaut von `node tools/regeln_bauen.cjs` aus `inhalte/plan/regelbezug-lernkarten.json` (Hauptregel je Thema und Lernkarte; die Festlegungen aus `regelbezug-festlegungen.json` sind dort schon eingearbeitet). 657 Lernkarten mit Regel, 18 ausdrücklich ohne (kein Link). Ändert sich `regelbezug-lernkarten.json` (Zweig `regelbezug-offen`), Bau erneut ausführen; `--pruefen` und `tests/lernen-regeln.test.cjs` melden eine veraltete Datei. Nicht in der Hülle; der Service Worker hält `daten/` wie bisher „Netz zuerst, sonst Cache“ vor.
- **Schritt 1:** unter der Erklärung einer Etappe (Reiter „Erklären“ und „Erklärung ansehen“ beim Üben) ein leiser Link „Dazu im Regel-Universum: ‹Regel› ›“. Er öffnet das Blatt der Regel über der Seite, ohne Adresswechsel; „‹ Zurück zur Erklärung/Aufgabe“, die Zurück-Taste und Escape schließen es, Eingaben bleiben stehen. Geteilte Flüge: Nachschlagen über `teil_stamm` der Reisekarte.
- **Schritt 2:** auf dem Blatt einer Rechenregel oder Idee (Kinderansicht) „Kommt bei dir vor in“: Etappen mit dieser Hauptregel in der Klasse des Kindes ± 1 (Ort, Flug, Klasse), Stand „sitzt / offen / noch nicht dran“ aus der in dieser Sitzung schon geladenen Reisekarte (`staedte[].stand`), sonst ohne Stand. Antippen öffnet die Erklärung der Etappe, wenn der Flug zu den Flügen des Kindes gehört. Bis 6 Einträge, der Rest aufklappbar.

## Live-Prüfung zusätzlich

- Am Handy: Link unter einer Erklärung → Blatt → „‹ Zurück“ und die Zurück-Geste des Geräts; danach Aufgabe mit Eingabe unverändert.
- Regel-Universum über das Menü: bei einer Regel der eigenen Klasse erscheint „Kommt bei dir vor in“; Stand erst, nachdem die Reisekarte in dieser Sitzung offen war.
