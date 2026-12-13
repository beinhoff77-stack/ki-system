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
  Koordinaten gerundete Bekanntwerte, nicht gegen die COMNAP-Tabelle geprüft.
- `lernExStationenFuer(d)`: Stationen 1 bis 21 immer; 22 bis 24 nur, wenn die Expedition in der Kindliste steht oder der Server 24 zählt. So bleibt die App ohne die drei in der Datenbank bei "von 21".
  Test: "EX-App: Stationen 22 bis 24" (ohne und mit, hell und dunkel, 360 px).
- Kartenstecknadeln: kommen aus `schule.reise_station` und `reise_station_expedition` (je 21 Zeilen). Für die drei fehlen diese Zeilen; ein Datenbankpaket dafuer ist NICHT gebaut (offen). Ohne sie:
  Station im Stempelbuch ja, Nadel auf der Karte nein. Die Zuordnung (FK) blockiert zugleich die Rücknahme der Expedition.
- Eine Änderung an `lernen.js` braucht beim Release Versions- und Cache-Nummer; hier nicht geändert.

## Durchspielen als Entwurf mit dem Testkind (nur Beschreibung)
1. Pakete einspielen (Entwurf). Nur Testkinder sehen Entwürfe, und nur bei erfüllten Voraussetzungen: das Testkind braucht die Etappen (je 4, bei Pflasterplatz die der Bezugs-Einheiten) im Stand "gelandet".
2. Die fehlenden Etappen des Testkinds legt man über die Testkind-Funktionen an (Landung als Testkind), nie bei den echten Kindern.
3. Als Testkind anmelden, Expedition öffnen, Teile a bis e lösen; ein Durchlauf fehlerfrei (300), ein zweiter mit einem Fehler (200).
4. Aufräumen: Zeilen des Testkinds in versuch, sterne, karte_stand, expedition_angebot (und die erzeugten Stände) entfernen; erst dann lassen sich Rücknahme-Pakete ausführen
   (sie brechen vorher bewusst ab). Daten der echten Kinder bleiben unberührt.
