# Expeditionen Klasse 7, erste drei: Spielplatz-Umbau, Preisentwicklung, Pflasterplatz

Zweig `helfer-expeditionen-k7a`. Inhalte: `inhalte/expeditionen/7-*.json` (Erzeuger `inhalte/generatoren/expedition_*.py`, gemeinsame Bausteine `_exp7.py`).
Pakete: `tools/expedition_paket.py --pakete` schreibt 20 Dateien (je Expedition 4, Stationen 4, Freigabe 4) nach `tools/tests/aus/expedition_k7_*.sql`. Tests: `python3 -I -B tools/tests/expedition_paket_test.py` (Zustand A: nur K7a) und `python3 -I -B tools/tests/expedition_k7a_gemeinsam_test.py` (Zustand C: Staffelung + K7a).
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

## Stand 14.12. nach der Staffelung (Bindungswerte neu gelesen)
Die echte Datenbank hat die Staffelung (Zustand C) schon; dadurch änderte sich `expedition_zustand` (md5 `896b52f1480397fb59a60eded66f6b43`, vorher `9411b5b3b625d1e475...`). Die übrigen Bindungswerte blieben gleich.
Neu gelesen mit `tools/expedition_real_lesen.sql` (ein SELECT; liefert nur Zählungen, Prüfsummen und Bezugs-Ids, keine Kinder- oder Lerndaten), neu erzeugt mit `--pakete`. Geändert haben sich nur die vier Freigabe-Pakete.
Alle 20 Pakete unter 20 000 Byte:

| Datei | Bytes | md5 |
|---|---|---|
| `expedition_k7_freigabe_einspielen.sql` | 10292 | `54113e26493c400327383353c1f22867` |
| `expedition_k7_freigabe_probe.sql` | 10291 | `e7cd982dd8f1c5cf010e82382014fe31` |
| `expedition_k7_freigabe_ruecknahme.sql` | 10847 | `710c6b1d9efd576e06b345ae6e2abc96` |
| `expedition_k7_freigabe_ruecknahme_probe.sql` | 10846 | `fb2ac34d4ec7266cb1718027337f56ca` |
| `expedition_k7_pflasterplatz_einspielen.sql` | 16008 | `3db033d43909139c725d84ac3359c82f` |
| `expedition_k7_pflasterplatz_probe.sql` | 16007 | `f615415657408dd93d2928ab1b5597ed` |
| `expedition_k7_pflasterplatz_ruecknahme.sql` | 9002 | `4070c505e0aa2dd6ac57e9180e8bdc96` |
| `expedition_k7_pflasterplatz_ruecknahme_probe.sql` | 9001 | `4eaa33d67900173c1a2116224ddc9e91` |
| `expedition_k7_preisentwicklung_einspielen.sql` | 16319 | `55cf2d603be6319ab5f3d68bb547e626` |
| `expedition_k7_preisentwicklung_probe.sql` | 16318 | `5139ec15dd4586c341e800f63fac6506` |
| `expedition_k7_preisentwicklung_ruecknahme.sql` | 9011 | `264674f0e50116eb180d3cb41f182f38` |
| `expedition_k7_preisentwicklung_ruecknahme_probe.sql` | 9010 | `6902f9d742ac75a248046f0c49c2f311` |
| `expedition_k7_spielplatz_einspielen.sql` | 16983 | `344cc4576140c2c9389cfb39e1253a4d` |
| `expedition_k7_spielplatz_probe.sql` | 16982 | `54d62ea3af4d6c3cb8f41b4cbf1ada59` |
| `expedition_k7_spielplatz_ruecknahme.sql` | 8999 | `2fbe2ab7975d9bfd5e7fc7944513e933` |
| `expedition_k7_spielplatz_ruecknahme_probe.sql` | 8998 | `e5828a7d91c731cc44495d0a81504055` |
| `expedition_k7_stationen_einspielen.sql` | 10896 | `08d75f7f79a6aafd03e7375d59fee381` |
| `expedition_k7_stationen_probe.sql` | 10895 | `77a8d85ff96a6ba968deba58a13cda9f` |
| `expedition_k7_stationen_ruecknahme.sql` | 10109 | `e7b2e63e3944aeffb4b5115a5036a21a` |
| `expedition_k7_stationen_ruecknahme_probe.sql` | 10108 | `84eead42f2d86bcfdb9186e9296b42c4` |

### Reihenfolge: zuerst die App, dann die Stationszeilen
1. Neue App ausliefern (Version und Cache vergibt der Koordinator). 2. Entwürfe, 3. Stationen, 4. Freigabe. Grund: sobald die Freigabe durch ist, zählt die Datenbank für JEDES Kind "von 24" (alle sichtbaren Expeditionen),
auch wenn nichts bereit ist; die alte App zeigt dazu nur 21 Plätze. Die neue App zeigt dann 24 Plätze (22 bis 24 gesperrt, mit den fehlenden Etappen).

### Zwischenzustände im gemeinsamen Stand (Staffelung + K7a), im Nachbau getestet (`expedition_k7a_gemeinsam_test.py`)
| Zustand | normales Konto | Testkonto |
|---|---|---|
| drei Entwürfe, Stationen | Zähler 21, nichts wartend, keine Liste | Zähler 24, drei WARTEND (nicht angeboten: die Staffelung gilt auch hier) |
| nach der Freigabe, vor jedem Anstoß | Zähler 24 für alle; Kind mit bereiten Expeditionen: wartend (Reihenfolge: am längsten bereit, dann kleinere Nr.), angeboten 0, Anzeige "beim nächsten Lerntag" (bald_lerntage 1); Kind ohne bereite: wartend [] | wie Entwurf: drei wartend, 24 |
| nach einem Anstoß (Landung oder erster Versuch des Lerntags) | genau eine Wartende wird angeboten, die übrigen warten, bald_lerntage = 15 | gleich |
| nach 15 Lerntagen ohne Anstoß | die nächste wartet weiter; Anzeige "beim nächsten Lerntag" | gleich |
| nächster Anstoß | holt nach (Nachholen eines ausgelassenen Anstoßes) | gleich |
| abgeschlossen | geschafft k von 24 | geschafft 1 von 24 (getestet) |
App (Playwright-Mock, `EX-App: K7a+Staffel (normales Konto|Testkonto)`): wartend -> Platz "bald" ohne Titel und ohne Stationsnamen (Beschriftung "Station N: kommt bald", Blatt "Kommt bald"), Nadel "Kommt bald";
kein Angebot und alte Datenbank (21) -> 22 bis 24 nicht gelistet; kein Angebot und neue Datenbank (24) -> gesperrt; mit Angebot -> normale Station; Zähler "von 21/22/24" und Nadelzahl 1/2/4 je Zustand.
Änderung in `lernExStationenFuer`: wartende Schlüssel zählen als bekannte Stationen (`|| lernExBaldListe(d).includes(s.schluessel)`).
Rücknahme (getestet, umgekehrte Reihenfolge): Freigabe-Rücknahme bricht ab, sobald ein echtes Kind eine Angebotszeile hat (Zeitanker); ohne Angebote geht sie, danach Stationen, dann Entwürfe; Zähler wieder 21.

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
