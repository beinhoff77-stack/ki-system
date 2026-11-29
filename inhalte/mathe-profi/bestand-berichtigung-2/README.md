# Bestands-Berichtigung 2 – fünf Aufgaben (NICHTS eingespielt)

Stand 29.11.2026. Nur mit dem ausdrücklichen Satz des Nutzers einspielen. Gleiches Verfahren wie
`bestand-berichtigung-1` (siehe dort `einspielen.md`): freigegebene Aufgaben sind unveränderlich, also je Paar
neue berichtigte Aufgabe einfügen (gleiche Einheit, Lernkarte, Vorrat, Stufe), Fehlbilder schreiben, alte Aufgabe
sperren (`freigegeben = false`). Versuche, Karten-Stände und Sterne bleiben unberührt.

| Arbeitskennung | Kennung neu | Einheit | Lernkarte | Stufe | Lösung | Vorgänger | Kennnummer live | Fehlbilder |
|---|---|---|---|---|---|---|---|---|
| BB2-1 Zug | `K8-V184` | 34 | multiplizieren | 2 | 180 km | Themen-Aufgabe (terme.bruchterme, Index 273) | 36862 | 2 |
| BB2-2 Drucker | `K8-V185` | 34 | multiplizieren | 3 | 150 | Themen-Aufgabe (Index 275) | 36867 | 2 |
| BB2-3 Becken | `K8-V186` | 34 | multiplizieren | 3 | 400 l | Themen-Aufgabe (Index 278) | 36851 | 3 |
| BB2-4 Malgitter | `S3-V066` | 44 | schriftlich (Teilfähigkeit `verfahren`) | 3 | 180 | S3-V013 (rollend-11) | 48605 | 3 |
| BB2-5 Torte | `R5-V212` | 49 | um_punkt | 2 | 105° | R5-V123 (rollend-12) | unbekannt (Wahlpaar) | 3 |

Plätze: `abbildung.json` (Fortsetzung der Vergabe von BB1: 90668–90670, 90892, 90561). Kennungen ebenso im Anschluss an BB1.

## Dateien
- `bauen.py` – baut `vorschlag.json` aus den Quellen (`berichtigung-einkleidung/berichtigung.json`, `…/darstellung.json`,
  `pruefung-aufgabentexte-welle1.md` Abschnitt 5) und prüft: Nachrechnung mit Brüchen, Fehlbilder, Typ/Stufe, R1/R2
  (`pruefen-aufgabentexte.py`), keine Wörter „Malgitter/Kreisdiagramm/Sektor/Spalte“ mehr, alter Text genau einmal, neuer nie im Bestand.
- `vorschlag.json` – die fünf Paare im Format von BB1, dazu `ersetzt.live` (Gegenprobe) und `ersetzt.pflicht`.
- `abbildung.json` – BB2-… → endgültige Kennung, Platz, Vorgänger.
- Paket: `tools/bestand_berichtigung2_sql.py` (importiert `tools/bestand_berichtigung1_sql.py`, ändert sie nicht),
  `tools/tests/aus/bestand_berichtigung2_probe.sql` und `…_einspielen.sql`, Test `tools/tests/bestand_berichtigung2_test.py`.

## Ablauf
1. Voraussetzungen wie BB1: RB-S, FT-S, **NF-S** eingespielt (sonst bricht das Paket mit „erst NF-S einspielen“ ab).
2. Probelauf `bestand_berichtigung2_probe.sql` in einer Lernpause → nur `PROBELAUF bestanden, ALLES zurückgerollt …` zählt.
   Soll-Bericht: `neu_eingefuegt` 5 (bzw. 4, wenn R5-V123 nicht live ist), `alte_gesperrt` gleich, `regeln_neu` 0, `fehlbilder_neu` 13 (bzw. 10),
   `einheiten_geaendert` 3 (bzw. 2), `zurueckgestellt` [], `uebersprungen` [] (bzw. der Eintrag zu BB2-5).
3. Einspielen `bestand_berichtigung2_einspielen.sql` in einer Lernpause bis nach dem Commit, keine parallelen Inhaltsimporte.
4. Nachkontrolle: zweiter Lauf = `schon_berichtigt` 5 (bzw. 4), schreibt nichts.

## Was gegenüber BB1 dazukommt
- **Gegenprobe:** die über den Inhalt (Einheit, Vorrat, Lernkarte, Antworttyp, Frage-JSON, Antworten, Lösung, bei Runden-Aufgaben Platz)
  erkannte alte Aufgabe muss die live gelesene Kennnummer, Einheit, Stufe, Vorrat, Antworttyp (Malgitter zusätzlich Teilfähigkeit
  `verfahren`) haben, sonst Abbruch.
- **Wahlpaar R5-V123:** fehlt die alte Aufgabe, die neue, und steht in Einheit 49 kein Aufgabentext gleich dem alten oder neuen → Paar
  übersprungen und im Bericht (`uebersprungen`) gemeldet. Steht der Text da, wird die Aufgabe aber nicht erkannt (andere Lösung, anderer Platz)
  → Abbruch wie bei den Pflichtpaaren. Wird R5-V123 später eingespielt, holt ein neuer Lauf das Paar nach.
- **Zählprüfungen** am Ende: neu = gesperrt; Regeln/Fehlbilder = Soll der neu eingefügten Paare; neu + fertig + zurückgestellt + übersprungen = alle Paare.

## Inhaltliche Entscheidungen (zur Durchsicht)
- Bruchterme: Die drei Themen-Aufgaben hatten keine Fehlbilder; neu je 2–3 nachgerechnete (Zug 90/45, Drucker 300/24, Becken 200/800/500).
- Malgitter: ohne Grafik; Fehlbilder 1380/1200/48 aus `darstellung.json` (die alten 2580/1060 bezogen sich auf das Gitter). Form `bruecke` bleibt.
- Torte: Fehlbild-Werte 255/150/195 unverändert; in zwei Fehlbild-Texten „den Sektor der …“ → „das Stück der …“, damit das Wort nirgends mehr steht.
- Präfix K8 für die Bruchterm-Themen-Aufgaben (Hauptrunde des Themas, rollend-7), wie BB1 K5A/K6 vergab.

## Nicht geprüft (nur an der echten Datenbank sichtbar)
- Ob die Inhalte live byteidentisch mit den Repo-Quellen sind (Frage-JSON, Lösung, Platz von S3-V013 = 11896, Stufe); das Paket bricht sonst ab.
- Ob R5-V123 live ist (Platz 12564 in Einheit 49).
- Ob BB1 schon eingespielt ist (für BB2 egal: Plätze und Kennungen überschneiden sich nicht).
- Anzeige in der App (Zahlenfeld, Tabelle mit neuem Kopf), offene Mischkarten/Testsitzungen zum Zeitpunkt des Laufs.
