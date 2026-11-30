# Bestands-Berichtigung 2 – fünf Aufgaben (NICHTS eingespielt)

Stand 29.11.2026, nachgebessert nach Urteil 1250. Nur mit dem ausdrücklichen Satz des Nutzers einspielen. Gleiches
Verfahren wie `bestand-berichtigung-1` (siehe dort `einspielen.md`): freigegebene Aufgaben sind unveränderlich, also je Paar
neue berichtigte Aufgabe einfügen (gleiche Einheit, Lernkarte, Vorrat, Stufe), Fehlbilder schreiben, alte Aufgabe
sperren (`freigegeben = false`). Versuche, Karten-Stände und Sterne bleiben unberührt.

| Arbeitskennung | Kennung neu | Einheit | Lernkarte | Stufe | Lösung | Vorgänger | Kennnummer live | alte / neue Fehlbilder |
|---|---|---|---|---|---|---|---|---|
| BB2-1 Zug | `K8-V184` | 34 | multiplizieren | 2 | 180 km | Themen-Aufgabe (terme.bruchterme, Index 273) | 36862 | 0 / 2 |
| BB2-2 Drucker | `K8-V185` | 34 | multiplizieren | 3 | 150 | Themen-Aufgabe (Index 275) | 36867 | 0 / 2 |
| BB2-3 Becken | `K8-V186` | 34 | multiplizieren | 3 | 400 l | Themen-Aufgabe (Index 278) | 36851 | 0 / 3 |
| BB2-4 schriftlich (ehem. Malgitter) | `S3-V066` | 44 | schriftlich (Teilfähigkeit `verfahren`) | 3 | 180 | S3-V013 (rollend-11), Platz 11896 | 48605 | 3 / 3 |
| BB2-5 Torte | `R5-V212` | 49 | um_punkt | 2 | 105° | R5-V123 (rollend-12), Platz 12564 | 49509 | 3 / 3 |

Alle fünf Paare sind Pflicht. Neue Plätze: `abbildung.json` (Fortsetzung der Vergabe von BB1: 90668–90670, 90892, 90561),
Kennungen ebenso im Anschluss an BB1.

## Betrieb
- **Einspielen in einer Lernpause**, bis nach dem Commit; **ein Transaktionsaufruf** (die ganze Datei auf einmal, kein BEGIN/COMMIT darin);
  **keine parallelen Inhaltsimporte** (kein eindeutiger Index auf Einheit + Platz).
- Voraussetzungen wie BB1: RB-S, FT-S, **NF-S** eingespielt (sonst Abbruch „erst NF-S einspielen“).
- Reihenfolge: Probelauf `tools/tests/aus/bestand_berichtigung2_probe.sql` → nur `PROBELAUF bestanden, ALLES zurückgerollt …` zählt;
  dann `tools/tests/aus/bestand_berichtigung2_einspielen.sql`; dann Nachkontrolle (zweiter Lauf).
- **Erwarteter Bericht am Live-Stand:** `neu_eingefuegt` 5, `alte_gesperrt` 5, `regeln_neu` 0, `fehlbilder_neu` 13, `einheiten_geaendert` 3,
  `zurueckgestellt` [] (keine Zurückstellung), `sollantworten_richtig` 5, `fehlantworten_gueltig_und_falsch` 13; kein Paar übersprungen
  (das Paket kennt kein Überspringen mehr). Zweiter Lauf: `schon_berichtigt` 5, schreibt nichts.

## Dateien
- `bauen.py` – baut `vorschlag.json` und prüft: Nachrechnung mit Brüchen (Lösung und jedes Fehlbild), Typ/Stufe, R1/R2
  (`pruefen-aufgabentexte.py`), keine Wörter „Malgitter/Kreisdiagramm/Sektor/Spalte“, alter Text genau einmal, neuer nie im Bestand.
- `vorschlag.json` – die fünf Paare im Format von BB1, dazu `ersetzt.live` (Kennnummer und live gelesene Werte).
- `abbildung.json` – BB2-… → endgültige Kennung, Platz, Vorgänger, Kennnummer live, Zahl der alten Fehlbilder.
- Paket: `tools/bestand_berichtigung2_sql.py` (importiert `tools/bestand_berichtigung1_sql.py`, ändert sie nicht),
  `tools/tests/aus/bestand_berichtigung2_probe.sql` und `…_einspielen.sql`, Test `tools/tests/bestand_berichtigung2_test.py`.

## Was gegenüber BB1 dazukommt
- **Kennnummer-Probe** je Paar, vor der Inhaltserkennung: die Zeile mit der live gelesenen Kennnummer muss da sein und den erwarteten Stand
  haben – Einheit, Vorrat, Lernkarte, Antworttyp, Frage-JSON, Antworten, Lösung, Tipp, Lösungsweg, alte Fehlbilder (genau die Menge aus dem
  RB-S-Nachtrag; bei den Themen-Aufgaben keine), bei Runden-Aufgaben der Platz. Der alte Platz darf von keiner anderen Aufgabe belegt sein.
  Fehlt die Kennnummer oder weicht ein Feld ab → Abbruch mit der Liste der abweichenden Felder.
- **Gegenprobe** nach der Inhaltserkennung: erkannte alte Aufgabe = Kennnummer, mit Einheit, Stufe, Vorrat, Antworttyp wie live (Malgitter
  zusätzlich Teilfähigkeit `verfahren`).
- **Zählprüfungen** am Ende: neu = gesperrt; Regeln/Fehlbilder = Soll der neu eingefügten Paare; neu + fertig + zurückgestellt = alle Paare.

## Inhaltliche Entscheidungen (Urteil 1250 eingearbeitet)
- Zug: gleichbleibendes Tempo; die ganze Fahrt dauert 2x Minuten. Fehlbilder 90 (Zeit nicht verdoppelt), 45 („90 : 2 statt 90 · 2“).
- Drucker: gleichbleibendes Tempo. Fehlbilder 300 (mit 5 statt 5/2), 24 („60 durch 2,5 geteilt, statt mit 2,5 malzunehmen“).
- Becken: „Das Becken ist anfangs leer.“, erste Pumpe mit gleicher Menge in jeder Minute. Fehlbilder 200, 800, 500.
- Schriftliche Multiplikation: Die Zerlegung muss erschlossen werden („Eines davon ist 40 · 30 = 1 200. Wie groß ist das andere?“). Stufe 3 und
  Form `bruecke` bleiben, keine Grafik. Fehlbilder 1380 (ganze Zeile), 1200 (bekanntes Teilprodukt), 48 (Einerziffer 8 statt Zehnerwert 30) –
  drei verschiedene Ursachen.
- Torte: „Für jede Antwortkategorie gibt es ein Stück einer runden Torte: Äpfel, Bananen, Trauben und Sonstiges.“ (Namen aus der Tabelle der
  Aufgabe). Den Satz „Das übrige Stück heißt ‚Sonstiges‘“ habe ich gestrichen, weil er jetzt doppelt wäre. Fehlbild-Werte 255/150/195 unverändert,
  im Text „Sektor“ → „Stück“.
- Präfix K8 für die Bruchterm-Themen-Aufgaben (Hauptrunde des Themas, rollend-7), wie BB1 K5A/K6 vergab.

## Nicht geprüft (nur an der echten Datenbank sichtbar)
- Neu in der Kennnummer-Probe und von Urteil 1250 nicht ausdrücklich bestätigt: Tipp und Lösungsweg der drei Bruchterm-Vorgänger
  sowie die alten Fehlbilder von S3-V013 (erwartet 3 aus `rb_nachtrag_r11.sql`) und der Bruchterm-Vorgänger (erwartet 0).
  Weicht das live ab, bricht der Probelauf mit der Feldliste ab (kein Schaden).
- Plätze der drei Themen-Vorgänger sind nicht bekannt; geprüft wird nur, dass ihr Platz nicht doppelt belegt ist.
- Anzeige in der App (Zahlenfeld, Tabelle mit neuem Kopf), offene Mischkarten/Testsitzungen zum Zeitpunkt des Laufs.
