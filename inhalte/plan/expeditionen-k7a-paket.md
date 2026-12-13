# Expeditionen Klasse 7, erste drei: Spielplatz-Umbau, Preisentwicklung, Pflasterplatz

Zweig `helfer-expeditionen-k7a`. Inhalte: `inhalte/expeditionen/7-*.json` (Erzeuger `inhalte/generatoren/expedition_*.py`, gemeinsame Bausteine `_exp7.py`).
Pakete: `tools/expedition_paket.py --pakete` schreibt 16 Dateien nach `tools/tests/aus/expedition_k7_*.sql`. Test: `python3 -I -B tools/tests/expedition_paket_test.py`.
Nachrechnen mit einem zweiten, unabhängigen Rechner: `python3 -I -B tools/tests/expedition_k7_nachrechnen.py` (Rückgabewert 1 bei Abweichung).

## Reihenfolge beim Einspielen (nur auf ausdrücklichen Satz des Nutzers; im Code erzwungen)
1. Je Expedition (drei Stück, beliebige Reihenfolge): `..._probe.sql` (Meldung "PROBELAUF bestanden … zurückgerollt"), dann `..._einspielen.sql`. Status danach `entwurf`: nur Testkinder sehen die Expedition,
   und nur, wenn sie die Voraussetzungen erfüllen.
2. Stationen: `expedition_k7_stationen_probe.sql`, dann `expedition_k7_stationen_einspielen.sql` (legt 3 Zeilen in `reise_station` und 3 in `reise_station_expedition` an). Bricht ab, wenn eine der drei
   Expeditionen fehlt oder nicht der eingespielte Stand ist.
3. Freigabe: `expedition_k7_freigabe_probe.sql` ansehen, dann `expedition_k7_freigabe_einspielen.sql`. Bricht ab, solange eine der drei Stationen samt Zuordnung fehlt. Setzt nur `status` (entwurf -> freigegeben).
4. Rücknahme in umgekehrter Reihenfolge: `freigabe_ruecknahme*`, dann `stationen_ruecknahme*` (bricht ab, solange eine Expedition freigegeben ist), dann `..._ruecknahme*` je Expedition
   (bricht ab, solange die Stationszuordnung hängt, und bei Versuchen, Sternen, Wiederholungen, Mischkarten, Rückmeldungen und Angeboten echter Kinder).
   Die Zähler der Identitäten laufen auch bei Probe und Rücknahme weiter; Ids springen deshalb.

## Was die Kinder in den Zwischenzuständen sehen (alte App = Stand live, 21 Stationen; neue App = dieser Zweig)
Abgeleitet aus dem Code (`lernen.js`, `reise_karte`, `expedition_stand`) und den lokalen Tests; nicht auf der echten Datenbank ausprobiert.
| Zustand der Datenbank | alte App | neue App |
|---|---|---|
| A: weder Expeditionen noch Stationszeilen | wie heute | wie heute (21 Stationen, "von 21") |
| B: drei Entwürfe, keine Stationszeilen | Kinder: nichts. Testkind (bei erfüllten Voraussetzungen): Karte "Expedition freigeschaltet" mit "STATION ? VON 24", Satz "an der <Station>" fehlt, keine Nadel | Kinder: nichts. Testkind: "STATION 22 VON 24" mit Stationsname, Sammlung 24 Plätze, keine Nadel |
| C: drei Entwürfe + Stationszeilen | Kinder: drei zusätzliche graue Nadeln (gesperrt) auf der Antarktis-Karte, Zähler "von 21". Testkind wie B, dazu grüne Nadel | Kinder: nichts Neues (Nadeln 22 bis 24 werden ausgeblendet, solange die Expedition nicht sichtbar ist). Testkind: vollständig (Ansicht, Sammlung, Nadel) |
| D: freigegeben (nach C) | Kinder mit erfüllten Voraussetzungen: Angebot mit "STATION ? VON 24", Sammlung 21 Plätze aber "von 24"; unschön, nichts bricht | alles vollständig: Station 22 bis 24, 24 Plätze, Klasse-7-Gruppe, Nadeln |
| E: freigegeben ohne Stationszeilen (verhindert die Reihenfolge) | wie D ohne Nadel | wie D ohne Nadel |
Empfehlung: neue App (mit Versions- und Cache-Erhöhung durch den Koordinator) vor Schritt 3 ausliefern; Schritte 1 und 2 sind für Kinder mit der alten App harmlos bis auf die grauen Nadeln in C.

## Eingabewerte und Neuerzeugen
Alle Werte, die an der echten Datenbank hängen, stehen in `tools/expedition_real.json` (nur gelesen mit dem SELECT `tools/expedition_real_lesen.sql`, den `python3 -I -B tools/expedition_paket.py --real-sql` schreibt).
Neu erzeugen: SELECT auf der echten Datenbank ausführen, Spalte `real` unverändert als `tools/expedition_real.json` speichern, dann `python3 -I -B tools/expedition_paket.py --pakete`
(oder mit `--real DATEI`). Fehlende oder falsch geformte Werte sind ein harter Fehler. Abhängigkeit der Bindungen:
- `expedition_importieren(jsonb, text)`: Einspiel-Pakete (3 x Probe/Einspielen).
- `expedition_sichtbar(bigint, schule.expedition)`: Einspiel-Pakete, Rücknahme-Pakete der Expeditionen, Freigabe und Freigabe-Rücknahme.
- `expedition_voraussetzungen_ok(bigint, schule.expedition)`: Einspiel-Pakete, Freigabe, Freigabe-Rücknahme.
- `expedition_zustand(bigint, schule.expedition)`: Freigabe, Freigabe-Rücknahme.
- `fremd_expedition`, `fremd_aufgabe` (volle Zeilen der übrigen Expeditionen und Teile): alle Pakete außer Stationen. `fremd_station`, `fremd_station_expedition`: nur Stationen-Pakete.
- `bezug` (Thema- und Einheit-Ids der sieben Themen): Einspiel-Pakete und Freigabe (Soll-Hashes).
Die Stationen-Pakete binden keine Funktion; sie prüfen zusätzlich: keine Trigger und keine weiteren Fremdschlüssel auf den Stationstabellen.

## Was die Pakete prüfen (jedes für sich, alles in einer Transaktion)
- Bindung an den Ausgangszustand: md5 der eingebetteten Datei, Soll-Hashes (Kopf und Teile) aus der Datei und den echten Bezugs-Ids, Thema- und Einheits-Ids der zehn Etappen,
  Zahl und md5 der übrigen Expeditionen und ihrer Teile. Abweichung: Abbruch mit "Paket erwartet X, Datenbank liefert Y".
- Zweiter Lauf: Zustand "fertig" (auch nach der Freigabe) schreibt nichts.
- Fingerabdruck aller Tabellen des Schemas vor und nach (Zeilenzahl und Summe der Zeilen-Hashes; Löschungen und Änderungen zeigen sich), Schreibprüfung über xmin: erlaubt sind nur
  `expedition` und `aufgabe` (Einspielen) bzw. `expedition` (Freigabe).

## Stand nach Gegenprüfung (Nachbesserung)
- Fingerabdrücke: je Vorgang sind nur die tatsächlich erlaubten Änderungen ausgenommen (Einspielen: eigene Expedition und eigene Teile; Rücknahme: genau 1 Expedition und n Teile gelöscht,
  Angebote nur von Testkindern; Freigabe: nur der Kopf-Status der betroffenen Expeditionen). Alles andere (Geschwister-Expeditionen, Teile, Angebote) wird vollständig verglichen.
  Negativtests: Teil, Kopf oder Angebot einer anderen Expedition gelöscht oder geändert -> Abbruch.
- Import-Ergebnis: `teile_geaendert`, `teile_gesperrt`, `status` mit IS DISTINCT FROM verglichen (fehlender Schlüssel = Abbruch).
- Funktionsbindung zur Laufzeit: md5 von `expedition_importieren`, `expedition_sichtbar`, `expedition_voraussetzungen_ok`, `expedition_zustand` wird im Block berechnet und gegen den
  eingebetteten Wert verglichen. Ändert der Staffelungs-Helfer eine dieser Funktionen, müssen die Konstanten `REAL_FUNKTION` in `tools/expedition_paket.py` neu gelesen und die Pakete neu erzeugt werden.
  Fremd-Hash: vollständige Zeilen (21 andere Expeditionen, 90 andere Teile).
- Zeitanker: Eine Staffelung zählt ab der letzten Angebotszeile. Löscht eine Rücknahme Angebotszeilen eines echten Kindes, verschiebt sich dessen Anker still. Deshalb brechen beide Rücknahmen
  ab, sobald eine Angebotszeile eines Kindes ohne Test an der Expedition hängt; Angebote von Testkindern werden gelöscht und gemeldet.
- Prüfer: unbekannter Teil (`_teil999`), fehlender oder defekter Plan, leere Zuordnung = FEHLER (kein Rückfall auf alle Lernziele).
- Fachlich: Sollwerte unverändert, Teile überarbeitet (siehe Bericht), Centbeträge ohne Toleranz (die Bewertung akzeptiert sonst +-0,01).

## Stationen (Antarktis-Karte)
- Einträge 22 bis 24 (Concordia, Kunlun, Dome Fuji) in `aufbau-vorschlag.json`, `aufbau_daten.py`, `.md`; `python3 -I -B tools/ex_stationen.py` schreibt sie nach `LERN_EX_STATIONEN` in `lernen.js`.
  Koordinaten: Concordia und Kunlun nach den Angaben in Wikipedia (Concordia 75°05′59″S 123°19′56″E, Kunlun 80°25′02″S 77°06′58″E), Dome Fuji nach den Angaben des japanischen
  Polarforschungsinstituts NIPR (77°19′01″S 39°42′12″E); nicht gegen die COMNAP-Tabelle geprüft.
- `lernExStationenFuer(d)`: Stationen 1 bis 21 immer; 22 bis 24 nur, wenn die Expedition in der Kindliste steht oder der Server 24 zählt. So bleibt die App ohne die drei in der Datenbank bei "von 21".
  Test: "EX-App: Stationen 22 bis 24" (ohne und mit, hell und dunkel, 360 px).
- Kartennadeln: kommen aus `schule.reise_station` (id, name, betreiber, breite/laenge numeric(9,5) mit Prüfung Antarktis, name eindeutig) und `reise_station_expedition` (expedition_id Schlüssel, station_id),
  gelesen von `schule.reise_karte` (je 21 Zeilen). Das Paket `expedition_k7_stationen_*` legt die drei Zeilen und Zuordnungen an. Koordinaten in der Datenbank auf 5 Stellen gerundet.
  Die App blendet Nadeln der Stationen 22 bis 24 aus, solange die Expedition für das Kind nicht sichtbar ist.
- Eine Änderung an `lernen.js` braucht beim Release Versions- und Cache-Nummer; hier nicht geändert.

## Durchspielen als Entwurf mit dem Testkind (nur Beschreibung)
1. Pakete einspielen (Entwurf). Nur Testkinder sehen Entwürfe, und nur bei erfüllten Voraussetzungen: das Testkind braucht die Etappen (je 4, bei Pflasterplatz die der Bezugs-Einheiten) im Stand "gelandet".
2. Die fehlenden Etappen des Testkinds legt man über die Testkind-Funktionen an (Landung als Testkind), nie bei den echten Kindern.
3. Als Testkind anmelden, Expedition öffnen, Teile a bis e lösen; ein Durchlauf fehlerfrei (300), ein zweiter mit einem Fehler (200).
4. Aufräumen: Zeilen des Testkinds in versuch, sterne, karte_stand, expedition_angebot (und die erzeugten Stände) entfernen; erst dann lassen sich Rücknahme-Pakete ausführen
   (sie brechen vorher bewusst ab). Daten der echten Kinder bleiben unberührt.
