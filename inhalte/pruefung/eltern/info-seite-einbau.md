# Einbau-Hinweise für den App-Helfer

Zu `info-seite.md`. Ich habe nichts an der App geändert.

## Abschnitte und Sprungmarken

`#info-inhalt`, `#info-erste-schritte`, `#info-kindseite`, `#info-wackelt`, `#info-besprechen`, `#info-ziel`, `#info-lernen`, `#info-stufen`, `#info-sterne`, `#info-verwalten`, `#info-begriffe`. Die App benutzt Hash-Routing, die Marken müssen also per `scrollIntoView` gesetzt werden, nicht als `href="#…"`.

## Bestehende Sprungziele (erhalten)

- `#/info` (Links in lernen.js Z. 1472, 1754, 1762, 6476).
- `#/info/stufen` (Z. 7652, ⓘ „Stufe“ im Lehrplan). `viewInfo` sucht dafür die `details` mit der Überschrift „Was kann ich selbst ändern?“. Bei neuem Aufbau auf den Abschnitt „Stufen“ umstellen.

## Tests

`tests/lernen.test.cjs`: Z. 918 erwartet 7 `details.lern-info-frage` und die Texte „Wie wird gelernt?“, „Worauf baut die App auf?“, „Arbeitsliste in drei Bereichen“, „Lehrplan von:“, „Reisekarte:“ und die Überschrift „Erste Schritte“. Diese Prüfungen müssen angepasst werden. Z. 7543 prüft die Reihenfolge der Nachschlagen-Links, bleibt unberührt.

## Länge und Gliederung

Rund 2200 Wörter, lesbar in 6–7 Minuten. Vorschlag: Inhaltsverzeichnis oben mit Sprungmarken, jeder Abschnitt ein `details`, „Erste Schritte“ und „Besprechen“ offen. Das Besprechen als Schritte 1–5 mit Zwischenüberschriften.

## Als Kasten setzen

- „Die Nachprüfung“ (Hinweiskasten).
- „So planst du eine Besprechungsstunde“ (anderer Ton, deutlich als Empfehlung markiert).
- Der Satz „Eine Etappe wieder herausnehmen kann die App nicht“ (Zitatkasten).

## Einstellungen (0.99.8)

Entscheidung: Nur ein kurzer Satz im Abschnitt „Verwalten“, ohne Stufen-Details. Er gilt auch, wenn die Seite vor den Einstellungen erscheint, solange der Menüpunkt „Einstellungen“ unter „Verwalten“ vorhanden ist. Falls nicht: den Satz erst mit 0.99.8 einbauen.
