# Release 0.99.0 – Zieldatum je Kind (App-24, vorbereitet auf `helfer-app-zd`, NICHT live)

Grundlage: `helfer-app-098` (0.98.0 / `v193`) mit `lernen-app` 61f87d03 (ZD-S1 Serverteil, nicht eingespielt). Live nur nach „Live“ des Nutzers.

## Versionssprung 0.98.0 → 0.99.0, Cache `v193` → `v194`
`index.html` 21 · `lernen/index.html` 6 · `app.js`, `lernen/schule.js` je 1 · `sw.js` `HUELLE` 24 + Cache-Name · `tests/lernen.test.cjs` 2 feste Versionsadressen.
Release-Test: `RELEASE_CACHE_VORHER=v193 node --test tests/lernen-tempo.test.cjs`.

## Inhalt (Schnittstelle `inhalte/plan/zd-s1-schnittstelle.md`; die App rechnet nichts selbst)
- **Kind, Startseite:** Datumsstempel über der Karte (eigenes Element vor `.rk-karte`, Karten-Code unverändert; ohne Karte über der Abflugtafel bzw. unter dem Kopf). Lage an Wort UND Form: FRÜHER DA (doppelter Rahmen), IM PLAN, VERSPÄTET (eckig, andersherum gedreht), GESCHAFFT (rund), ohne Prognose „ZIEL <Datum>“ (gestrichelt). Eine Zeile „x Etappen je Lerntag bis TT.MM.“, klein „du schaffst gerade y · n Lerntage pro Woche“. Ändert sich das Datum nach einer Landung: kurze Stempel-Animation (nicht bei reduzierter Bewegung).
- **Kind, „Mein Weg → Stand“:** Block „Mein Ziel“ über den Stand-Inhalten: Ankunft voraussichtlich, Lage, Zieldatum und Abstand, nötig je Lerntag / schaffst du gerade / Etappen offen / Lerntage pro Woche, je Bedingung Ist/Soll als Balken.
- **Lehrer, Überblick:** eine Zeile oben (Ziel, Prognose, Abstand, nötig je Lerntag, andere Prognose klein) mit „ändern“; ohne Ziel „Ziel setzen“. Maske an Ort und Stelle: Zieldatum, Lerntage je Woche, Titel, Bedingungen als Zeilen (+ Bedingung, ✕, „Klasse von–bis“ erzeugt Zeilen), Tempo-Art, Link „Pausen bearbeiten“ (bestehendes Einstellen-Blatt), Live-Vorschau (`schule_ziel_vorschau`, entprellt 400 ms), Speichern, Abbrechen, „Ziel ablösen/beenden“.
- **Edge-Funktion (nur Repo, nicht ausgeliefert):** `schule_ziel_setzen`, `_vorschau`, `_abloesen`, `_lesen` in `AKTIONEN`.
- **Ohne Server-Teil:** fehlt das Feld `ziel`, zeigt die App nichts (auch keine Lehrer-Zeile); fehlen die Aktionen, meldet die Maske „noch nicht verfügbar“.
