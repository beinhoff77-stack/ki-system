# Expeditionen Klasse 7, erste drei: Spielplatz-Umbau, Preisentwicklung, Pflasterplatz

Zweig `helfer-expeditionen-k7a`. Inhalte: `inhalte/expeditionen/7-*.json` (Erzeuger `inhalte/generatoren/expedition_*.py`, gemeinsame Bausteine `_exp7.py`).
Pakete: `tools/expedition_paket.py --pakete` schreibt 16 Dateien nach `tools/tests/aus/expedition_k7_*.sql`. Test: `python3 -I -B tools/tests/expedition_paket_test.py`.
Nachrechnen mit einem zweiten, unabhängigen Rechner: `python3 -I -B tools/tests/expedition_k7_nachrechnen.py` (Rückgabewert 1 bei Abweichung).

## Reihenfolge beim Einspielen (nur auf ausdrücklichen Satz des Nutzers)
1. Je Expedition: `..._probe.sql` laufen lassen (Meldung "PROBELAUF bestanden … zurückgerollt"), dann `..._einspielen.sql`. Status danach `entwurf`: nur Testkinder sehen die Expedition,
   und nur, wenn sie die Voraussetzungen erfüllen (die Lese-Funktion liefert nur Expeditionen mit Zustand ungleich NULL).
2. Danach Bericht der Probe von `expedition_k7_freigabe_probe.sql` ansehen (je Expedition: Zahl der Kinder ohne Test, denen sie sofort angeboten würde), dann `expedition_k7_freigabe_einspielen.sql`.
   Die Freigabe setzt nur die Spalte `status` von `entwurf` auf `freigegeben` (Version und Zeitstempel bleiben).
3. Rücknahme: `..._ruecknahme_probe.sql` / `..._ruecknahme.sql` je Expedition, `expedition_k7_freigabe_ruecknahme*.sql` für die Freigabe. Sie brechen ab, sobald irgendeine Zeile (Versuch,
   Wiederholung, Mischkarte, Rückmeldung, Sterne, Stationszuordnung …) an der Expedition oder ihren Teilen hängt; nur abgeleitete Angebotszeilen werden mitgelöscht.
   Die Zähler der Identitäten (Expedition, Aufgabe) laufen auch bei Probe und Rücknahme weiter; Ids springen deshalb.

## Was die Pakete prüfen (jedes für sich, alles in einer Transaktion)
- Bindung an den Ausgangszustand: md5 der eingebetteten Datei, Soll-Hashes (Kopf und Teile) aus der Datei und den echten Bezugs-Ids, Thema- und Einheits-Ids der zehn Etappen,
  Zahl und md5 der übrigen Expeditionen und ihrer Teile. Abweichung: Abbruch mit "Paket erwartet X, Datenbank liefert Y".
- Zweiter Lauf: Zustand "fertig" (auch nach der Freigabe) schreibt nichts.
- Fingerabdruck aller Tabellen des Schemas vor und nach (Zeilenzahl und Summe der Zeilen-Hashes; Löschungen und Änderungen zeigen sich), Schreibprüfung über xmin: erlaubt sind nur
  `expedition` und `aufgabe` (Einspielen) bzw. `expedition` (Freigabe).

## Stationen (Antarktis-Karte)
- Ohne Station fällt die App auf den Titel zurück (Sammlung: `lernen.js` um Zeile 1200). Die Bildschirme "Expedition freigeschaltet" und "Expedition geschafft" zeigen dann aber
  "ANTARKTIS · STATION ? VON 24", der Stempel "STATION ?", und der Satz "… an der <Station>." entfällt. Die Zahl 24 kommt vom Server (`expedition_stand.stationen_gesamt` zählt sichtbare
  Expeditionen), die Stationsliste der App hat 21. Das sieht unfertig aus; es bricht nichts.
- Auf der Antarktis-Karte erscheinen nur Stationen aus `karte.antarktis.stationen`.
- Neue Station: Eintrag in `inhalte/reise/aufbau-vorschlag.json` (`expeditionen[]`), `python3 tools/ex_stationen.py` schreibt `LERN_EX_STATIONEN` in `lernen.js`; die Tests in `tests/lernen.test.cjs`
  rechnen fest mit 21 Stationen (Zeilen um 1740, 1768, 4676, 4709, 4738); Änderung an `lernen.js` heißt Versions- und Cache-Nummer erhöhen. Das ist ein eigener App-Auftrag mit Release.
