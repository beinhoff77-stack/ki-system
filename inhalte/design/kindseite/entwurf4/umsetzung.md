# Kind-Seite des Lehrers, Reiter Überblick: Fassung 4 (Entwurf, nur erfundene Daten)

Öffnen: `index.html` (reines JS, echtes `style.css`). Zustände per Adresse: `?auf=1` (alles offen), `?dev=1` (Details offen), `?tag=1` (nach Tag), `?zb=0` (nichts zu besprechen), `?alt=1`.

## Aufbau von oben nach unten
1. **Entwicklungsübersicht** (eine Karte, kein Ring, keine Kacheln in Kacheln)
   - Links: "Letzte 7 Tage": 6 Lerntage · 238 Bordkarten · 85 % richtig · 16 Etappen · 4 Flüge. Darunter "Ziel 28.2. · IM PLAN · zuletzt heute".
   - Rechts (Laptop) bzw. darunter (Handy): Stand je Klassenstufe × Schulart als kleine Tabelle mit Mini-Balken. Hauptschulart (Gymnasium) hervorgehoben und breiter, Realschule und IB MYP schmal zum Vergleich. Zeilen: Kl. 5–7 (zusammengefasst, Minimum), Kl. 8 (Klasse des Kindes, fett), Kl. 9. Sichtbar, nicht hinter "Mehr".
   - "Details" (44 px) klappt auf: Kl. 5 bis 10 einzeln, Vorwoche, Abstand zum Ziel, schafft/nötig je Lerntag, Einstufung, Zusatz.
2. **Gerade dran · Als nächstes · Fertig (nach Flug | nach Tag)** wie Fassung 3. Neu: im aufgeklappten "Als nächstes" steht "Fahrplan ändern"; im aufgeklappten "Fertig" steht als eigene Zeile "Kann schon, ohne Datum · 2 Flüge".
3. **Rest als schlanke Zeilen**: "Zu besprechen · 5" als erste Zeile (warm, Sprung ins Cockpit `wackelt/entwurf5`; bei 0 "Nichts zu besprechen", neutral), dann Fahrplan ändern | Ziel pflegen | Verwaltung, dann Notiz mit "Bearbeiten". Auf dem Laptop stehen Zu besprechen und Notiz links, die drei Verknüpfungen rechts untereinander.

## Entscheidungen
- **Kein Schalter "diese Woche | letzte Woche".** Er kostet nicht nichts: Die App kennt die Landungen der Vorwoche nur über das Kartendatum, und 4 Wochen Lerntage reichen für Aufgaben/Richtig nicht. Stattdessen steht die Vorwoche (Lerntage, Etappen, Flüge) unter "Details" als Text. Ein Schalter lässt sich später ohne Umbau ergänzen.
- Zeitraum fest "letzte 7 Tage" (nicht Kalenderwoche), damit er zur "Fertig"-Sicht (7 Tage) passt.
- Ziel als ein Wert; Details nur unter "Details".
- Stand-Ringe nicht in der Übersicht; Notiz als Zeile; Fahrplan ändern zusätzlich im aufgeklappten "Nächstes"; "kann schon" ohne Datum am Ende von "Fertig".

## Höhen (#ks, geschlossen; alt = Fassung 3)
| Breite | alt | neu | davon Entwicklungsblock zu / offen |
|---|---|---|---|
| 390 | 653 | 779 | 207 / 409 |
| 820 | 615 | 759 | 187 / 335 (einspaltig bis 900) |
| 1280 | 365 | 440 | 104 / 176 |

Der Block ist am Handy im Ziel (~220), am Laptop leicht darunter (~110–140). Gesamthöhe wächst um 75 bis 144 px, weil jetzt Stand und Rest sichtbar sind, die vorher unter "Mehr" lagen. Aufgeklappt: 1990 / 1899 / 896; nach Tag aufgeklappt: 2241 / 2149 / 1146.

## Server-Daten
| Anzeige | Daten | Heute in der App? |
|---|---|---|
| Lerntage, Bordkarten, % richtig (7 Tage) | `ls.lerntage`, `ls.woche` (aufgaben, richtig) | ja, aber unklar, ob `ls.woche` Kalenderwoche oder 7 Tage ist: prüfen |
| Etappen gelandet (7 Tage) | `einheiten[].karten[].sitzt_am` je Karte | ja (Client rechnet wie bei `lernGeschaffteFluege`), Etappe zählt, wenn ihre letzte Karte in 7 Tagen sitzt |
| Flüge abgeschlossen (7 Tage) | Datum der letzten Landung + Flugtest | ja (`lernGeschaffteFluege`) |
| Vorwoche | dieselben Felder für Tag 8 bis 14 | Landungen ja, Aufgaben/Richtig nein (nur 4 Wochen Lerntage) |
| Ziel-Lage | `lernZdLehrerKarte` (zieldatum, lage, prognose, tage_abstand, noetig_je_lerntag, schafft) | ja |
| Stand je Klasse × Schulart | `schule_lehrplan_matrix`; `lernLwRing(...)` rechnet themen/fertig/gelandet/pz je Klasse × Schulart im Client, `schuljahr_stand` für die Hauptschulart | ja; Schularten heute gym_by, rs_by, ib_myp (`LERN_MX_SA`) |
| Kann schon ohne Datum | Flug "kann schon" | ja, aber ohne Datum |

Nichts davon ist gegen einen echten Server geprüft.

## Offene Fragen
1. "Zu besprechen" als erste Zeile des Rests in warmem Ton: so umgesetzt, richtig?
2. Ist `ls.woche` die Kalenderwoche oder gleitende 7 Tage? Das bestimmt, ob die Zahlen der Zeile stimmen.
