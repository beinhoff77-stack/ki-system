# Release 0.97 – Auslieferungsliste (vorbereitet, NICHT ausgeführt)

Stand: Zweig `helfer-app-fix3`. Grundlage: Release-Regel in `inhalte/plan/ladezeiten.md` und Urteil 1230 (gemeinsames Release mit Versionssprung).
Live geht nur, was der Nutzer mit „Live“ freigibt; Merge auf `main` erst danach.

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
| `LERN_ADVENT.qualitaet` | `lernen.js` | `'auto'` | automatische Stufe der Kartenebene |
| Server-Schalter Advent | Datenbank | – | ADVENT-S (helfer-advent-s2) muss vor oder mit der App eingespielt sein (`erwartet_nr`, `schon_offen`, `andere_tuer`) |

## 3. Prüfung (automatisch)

- Test „1175/5 Release-Regel“ in `tests/lernen-tempo.test.cjs`. Er prüft:
  - eine Version in beiden HTML-Einstiegen, in `HUELLE` und in beiden `APP_VERSION`;
  - jede `?v=`-Datei beider Einstiege steht in `HUELLE`;
  - seit 0.97 zusätzlich: `lernen-advent.js` und `lernen-advent.css` stehen mit derselben Version in `HUELLE`, und `lernen.js` leitet die Advent-Adressen aus seinem eigenen `?v=` ab.
- Cache-Name: Mit `RELEASE_CACHE_VORHER=v189 node --test tests/lernen-tempo.test.cjs` prüft derselbe Test, dass der Cache-Name **nicht** mehr der des vorigen Releases ist. Diese Prüfung gehört zum Release-Lauf.
- Danach alle Tests: `tests/lernen.test.cjs`, `tests/lernen-tempo.test.cjs`, `tests/lernen-regeln.test.cjs`.

## 4. Nach dem Live-Gang am Testkind

- Neu laden: Die App meldet 0.97.0, und die alte Hülle ist weg (Service Worker mit neuem Cache-Namen).
- Advent: Türchen nach einer Etappe, Kalender, „Meine Gutscheine“; auf einem langsamen Gerät stehen Schnee und Schlitten still.
- Test mit Auswahl-Bordkarten: Reihenfolge gemischt (falls eingeschaltet), Antworten und Ergebnis stimmen.
