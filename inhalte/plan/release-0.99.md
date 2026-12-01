# Release 0.99.0 – Zieldatum je Kind (App-24, vorbereitet auf `helfer-app-zd`, NICHT live)

Grundlage: `helfer-app-098` (0.98.0 / `v193`, enthält App-20/22/23) mit `lernen-app` 72613545 (ZD-S1 Fassung 2, Serverteil nicht eingespielt). Live nur nach „Live“ des Nutzers.

## Versionssprung 0.98.0 → 0.99.0, Cache `v193` → `v194`
`index.html` 21 · `lernen/index.html` 6 · `app.js`, `lernen/schule.js` je 1 · `sw.js` `HUELLE` 24 + Cache-Name · `tests/lernen.test.cjs` 2 feste Versionsadressen.
Release-Test: `RELEASE_CACHE_VORHER=v193 node --test tests/lernen-tempo.test.cjs`.

## Inhalt (Schnittstelle `inhalte/plan/zd-s1-schnittstelle.md`; die App rechnet nichts selbst)
- **Kind, Startseite:** Datumsstempel über der Karte (eigenes Element vor `.rk-karte`, Karten-Code unverändert; ohne Karte über der Abflugtafel bzw. unter dem Kopf). Lage an Wort UND Form: FRÜHER DA (doppelter Rahmen), IM PLAN, VERSPÄTET (eckig, andersherum gedreht), GESCHAFFT (rund), ohne Prognose „ZIEL <Datum>“ (gestrichelt). Daneben kompakt: „3,7 Etappen/Lerntag“, klein „Ziel 31.01. · du: 1,4“ (Vorlesetext ausführlich). Fassung 2: hinterher ohne Prognose-Datum → „VERSPÄTET“ mit Zieldatum und „zurzeit kein Tempo“. Ändert sich das Datum nach einer Landung: kurze Stempel-Animation (nicht bei reduzierter Bewegung).
- **Kind, „Mein Weg → Stand“:** Block „Mein Ziel“ über den Stand-Inhalten: Ankunft voraussichtlich, Lage, Zieldatum und Abstand, nötig je Lerntag / schaffst du gerade / Etappen offen / Lerntage pro Woche, je Bedingung Ist/Soll als Balken.
- **Lehrer, Überblick:** eine kurze Zeile oben (Ziel, vsl. Datum mit Abstand, nötig je Lerntag – nur die eingestellte Tempo-Art) mit „ändern“; erreicht: „geschafft am … · wieder offen: n · ablegen · neues Ziel“; ohne Ziel „Ziel setzen“. Maske an Ort und Stelle: Zieldatum, Lerntage je Woche, Titel, Bedingungen als Zeilen (+ Bedingung, ✕, „Klasse von–bis“ erzeugt Zeilen), Tempo-Art, Link „Pausen bearbeiten“ (bestehendes Einstellen-Blatt), „Zusammen: N Etappen offen“ unter den Bedingungen, „✓ erfüllt“ an der Zeile, Live-Vorschau (`schule_ziel_vorschau`, entprellt 400 ms, beide Prognosen), Speichern, Abbrechen, „Ziel ablegen (verschwindet bei den Kindern)“ mit Rückfrage, „Frühere Ziele“ (`schule_ziel_lesen`) aufklappbar. Tempo-Art Standard `woche` (Fassung 2).
- **Edge-Funktion (nur Repo, nicht ausgeliefert):** `schule_ziel_setzen`, `_vorschau`, `_abloesen`, `_lesen` in `AKTIONEN`.
- **Ohne Server-Teil:** fehlt das Feld `ziel`, zeigt die App nichts (auch keine Lehrer-Zeile); fehlen die Aktionen, meldet die Maske „noch nicht verfügbar“.
- **Caches:** `schule_ziel_setzen`/`_abloesen` sind Schreibaufrufe – die App verwirft dabei Konto- und Übersichts-Speicher (nur im Arbeitsspeicher, höchstens 15 s; nichts dauerhaft im Gerät). `schule_ziel_vorschau` gilt als Lesen.
- **Datumsfeld:** `input type=date` mit `lang="de"`; die Anzeige im Feld folgt trotzdem der Sprache des Browsers (Chromium), alle übrigen Texte sind TT.MM.JJJJ.
