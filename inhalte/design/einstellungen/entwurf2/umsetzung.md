# Einstellungen für Eltern und Lehrer: Fassung 2 (nur erfundene Daten)

Öffnen: `index.html` (reines JS, echte `style.css`; Kinder "Kind 1", "Kind 2", "Testkind"). Zustände per Adresse: `?blatt=k2` / `?blatt=alle` (Bestätigungsblatt offen, Quelle `kind=tk`), `?g=besprechen` (eine Gruppe offen), `?auf=1` (alle offen), `?inn=1` (innere Regeln), `?hist=besprechen` (Verlauf offen), `?demo=1` (drei Änderungen vorgemerkt, Leiste sichtbar), `?kind=k2`.

Erreichbar von der Karte "Verwalten" auf "Was ist los?" (Zurück-Pfeil und Link führen dorthin; im Entwurf nur als Hinweis).

## Aufbau
Eine Seite, fünf Gruppen plus "Innere Regeln", alle zugeklappt mit Kurzfassung der aktuellen Werte (Seite zu: 673 / 550 / 550 px bei 390 / 820 / 1280). Kopf je Gruppe: Titel, "je Kind" bzw. "alle Kinder", Kurzfassung, Marke "N weicht ab" (amber, vom Standard) oder "N neu" (blau, noch nicht gespeichert).

Je Wert: Beschriftung in Lehrersprache, Bedienelement (Zähler − / + mit tippbarem Feld und Einheit, Schalter an/aus, Datumsfeld), "erlaubt a–b", bei Abweichung "weicht ab · Standard X · zurücksetzen", bei ungespeicherter Änderung "neu, nicht gespeichert" mit hellblauem Grund. Grenzen hängen voneinander ab (Mindestens ≤ Bis Klasse 6 ≤ Runde; Rückreise < bestanden), die Plus/Minus-Tasten sperren am Rand.

- **Besprechen**: Kind-Umschalter oben (Kind 1, Kind 2, Testkind, Punkt = Kind hat Abweichungen), 8 Werte, Vorschau "damit stünden bei diesem Kind N Etappen oben" (Platzhalter, ändert sich beim Verstellen), darunter "Diese Werte übernehmen: für Kind 1 / für Kind 2 / für alle meine Kinder". **Neu in Fassung 2:** "für Kind X" und "für alle meine Kinder" öffnen zuerst ein Bestätigungsblatt (in der Optik der App, kein Browser-Dialog; Handy: Blatt von unten, ab 700 px mittig). Es nennt die betroffenen Kinder und je Kind nur die Werte, die sich ändern, als alt → neu (alt durchgestrichen); sind Werte schon gleich, steht "Schon gleich, nichts zu ändern" und "Übernehmen" ist gesperrt. Knöpfe "Übernehmen (n)" und "Abbrechen" (Abbrechen hat den Anfangsfokus; Esc, Klick daneben und Abbrechen ändern nichts; Tab bleibt im Blatt). Erst "Übernehmen" merkt die Werte vor (blau, zählt in der Leiste), gespeichert wird erst mit "Speichern". Für spätere fremde Kinder dieselbe Maske: das Kind kommt als weiterer Chip, "für alle meine Kinder" meint nur eigene.
- **Wiederholung, Tests, Advent**: wie im Auftrag. Nachtest "an" nennt die festen Abstände 10, 25, 60 Lerntage als Hinweis.
- **Sterne** (13 Zahlen): kompakt als Tabelle "Aktion | Sterne", gruppiert in fünf Blöcke (Üben, Tests/Knobeln, Landung, Ablegen, Expedition); ab 880 px zwei Spalten nebeneinander. Schritt 5.
- **Innere Regeln**: zugeklappt, nur lesen, je Regel ein Satz Warum, Marke "fest".
- **Speichern**: feste Leiste unten "3 Änderungen · Verwerfen · Speichern" (nur sichtbar, wenn etwas offen ist). Nach dem Speichern steht bei der Gruppe "zuletzt geändert am …", der Verlauf ("Änderungen ansehen", je Gruppe) bekommt die Einträge (wer/was, alt → neu).

## Geprüft
Blatt und Ablauf (Abbrechen ändert nichts, Übernehmen merkt 3 Änderungen vor, Verwerfen setzt zurück) bei allen drei Breiten, Blatt-Tasten ≥ 44 px. Playwright bei 390, 820, 1280 px (zu, Besprechen offen, alles offen mit Verlauf, Sterne offen): keine Tap-Ziele unter 44 px (Zähler-Tasten, Schalter, Datum, Chips, Links, Leiste), kein Querrollen, keine Konsolenfehler. Nicht geprüft: Tastatur-/Screenreader-Ablauf im Detail, Echtgerät, Datumsfeld auf iOS.

## Festgelegt (Entscheidung des Nutzers)
Die erlaubten Bereiche gelten so und sind festgelegt: Runde 4–30, bis Kl. 6 3–30, mindestens 0–12 (nie über "bis Kl. 6"), Mischaufgabe jede 2.–10. (auch bis Kl. 6), Mischaufgaben ab 0–10 Etappen, Bestehen 50–100 % (5er-Schritte), Rückreise 10–95 % (immer mindestens 5 unter "bestanden"), Türchen 1–5, Sterne 0–500 (5er-Schritte); ab 1–10 Fehler und 3–60 Lerntage wie vorgegeben. Der Server soll genau diese Grenzen prüfen.

## Erfunden / Annahmen
- Alle Standardwerte = heutige Werte laut Auftrag. Zur Anschauung weicht im Entwurf Kind 2 ab (ab 3 Fehlern, 15 Lerntage) und Testkind (Zahlendreher an). Verlaufseinträge erfunden.
- (Bereiche: jetzt festgelegt, siehe oben. Vorher nur "ab 1–10 Fehler" und "3–60 Lerntage" sind vorgegeben. Alle anderen (Runde 4–30, bis Kl. 6 3–30, mindestens 0–12, Mischaufgabe jede 2.–10., ab 0–10 Etappen, Bestehen 50–100 %, Rückreise 10–95 %, Türchen 1–5, Sterne 0–500 in 5er-Schritten) vorgeschlagen.)
- Vorschau-Zahl ist eine Platzhalterformel.

## Was der Server braucht
1. **Lesen**: je Wert aktueller Wert, Standard, Bereich (min/max/step) und Abhängigkeiten, damit die Maske nichts hart verdrahtet. Regeln "Besprechen" je Kind (Kind-ID), alle anderen je Familie.
2. **Setzen**: eine Anfrage mit allen gesammelten Änderungen (Liste Gruppe/Kind/Schlüssel/neuer Wert), Bereichs- und Abhängigkeitsprüfung, alles oder nichts; Fehlermeldung je Wert zurück. Rechteprüfung: nur eigene Kinder.
3. **Übernehmen** ist reine Oberfläche (setzt Werte für mehrere Kinder in derselben Anfrage).
4. **Protokoll**: je Änderung Zeitpunkt, wer, Kind, Wert alt/neu; lesbar je Gruppe, daraus "zuletzt geändert am".
5. **Vorschau** "stünden N Etappen oben": Server-Funktion, die die Besprechungsregel mit Probewerten auf die echten Antworten des Kindes anwendet, ohne zu speichern.
6. Innere Regeln nur als feste Texte (kein Schreibzugriff).

## Offene Fragen
1. Stimmen die Bereiche (siehe oben)? Besonders: Rückreise und bestanden dürfen sich nicht kreuzen, so gebaut.
2. Soll die Vorschau bei Kind-Wechsel/"für alle" je Kind angezeigt werden?
3. (erledigt: Rückfrage per Bestätigungsblatt)
4. Soll das Blatt bei sehr vielen Unterschieden (mehr als ca. 10 je Kind) einklappen oder scrollen? Jetzt scrollt der Inhalt, die Knöpfe bleiben stehen.
