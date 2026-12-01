# TYP1 – Denk-Art für artlose Aufgaben (Vorbereitung, nichts eingespielt)

Werkzeug `tools/typ1_sql.py`, Pakete `tools/tests/aus/typ1_probe.sql` / `typ1_einspielen.sql`, Auswahl `auswahl.md`, Paketzeilen `paketzeilen.json`,
Nachbau-Test `tools/tests/typ1_sql_test.py`. Quelle der Zuordnung: Helfer-Auswertung (CSV außerhalb des Repos), nur Zeilen „sicher“ (5 726).
Einspielen erst nach Gegenprüfung und ausdrücklichem Satz des Nutzers: erst Probe (endet mit „TYP1 PROBELAUF bestanden …“ und Bericht), dann Einspielen;
ein zweiter Lauf meldet „schon eingetragen, nichts geändert“.

## Zahlen

- CSV „sicher“ 5 726 → 35 ausgelassen vor dem Paket (Berichtigungs-Aufgaben `B:`: die BB-Pakete vergleichen beim Zweitlauf auch `typ`; ein gesetzter typ
  würde ihren Zweitlauf abbrechen) → **5 691 Paketzeilen**: mehrschritt 3 917, darstellung 937, umkehr 466, einkleidung 347, transfer 16, verknuepfen 5,
  begruenden 3 (Vorräte: sicherung 3 376, korrektur 1 680, test 545, expedition 90).
- Was live nicht eindeutig passt, lässt das Paket aus und zählt es mit Grund und Kennung (keine / mehrere freigegebene Zeilen, live andere Art, Stufe live
  nicht 2, Einheit nicht freigegeben/geprueft/entwurf). Gesperrte Doppel werden nie angefasst.
- Repo: `g` ist in `inhalte/themen/*.json` (5 601) und `inhalte/expeditionen/*.json` (90) nachgetragen; das Register liest `g` als typ.

## Was sich für ein Kind ändern kann (Punkt 4)

**Wo typ gelesen wird** (Migrationen und `lernen.js`, Stand 8485e52b):

| Stelle | liest typ von | Wirkung der 5 691 neuen Arten |
|---|---|---|
| `karte_buchen` (typen, schwer_ok), `karte_typen_noetig`, `karte_schwer_noetig`, Landeregel | nur Vorrat **uebung** (`a.pool <> 'uebung' → return`) | keine |
| `karte_anwenden_noetig`, `karte_anwenden_ok` (Form-Takt, Sachaufgabe) | uebung bzw. `gezaehlt` (nur uebung) | keine |
| `karte_verstehen_noetig`, `karte_verstehen_ok` (Verstehens-Landung) | uebung / `gezaehlt` | keine |
| Auswahl der nächsten Bordkarte in der App (`lernAnders`, `neuTyp`, `lernIstSchwer`, `lernIstAnwenden`) | `einheit_lesen_intern` liefert nur Vorrat uebung | keine |
| Mischkarten, Wiederholungen (`wdh_aufgabe_waehlen`) | nur Vorrat uebung | keine |
| Lehrer-Ansicht (Typ-Wort) | nur Vorrat uebung | keine |
| Expeditionen | typ wird nirgends gelesen | keine |
| **`schule.aufgabe_verstehen`** (VTEST-S): typ in begruenden, fehler, darstellung, parameter, umkehr, rueckwaerts, transfer = Verstehens-Aufgabe | **alle Vorräte** | **ja, nur im Verstehens-Modus** (siehe unten) |

**Bisheriger Modus (Schalter `verstehen_test_an` = 0, Vorgabe beim Einspielen von VTEST-S):** keine Wirkung auf Kinder. Test, Korrektur und Sicherung
werden dann ohne typ gewählt. Für den bisherigen Modus ist TYP1 ein reines Etikett.

**Verstehens-Modus (Schalter 1 oder 2 – für alle bzw. nur Testkinder):** kein reines Etikett. 542 neue darstellung/umkehr-Aufgaben in Test und Korrektur gelten dann als
„Verstehen“: 134 Test-Aufgaben (134 von 673 Test-Etappen) und 408 Korrektur-Aufgaben (in 188 von 673 Etappen); dazu Sicherung (836) und
Expedition (44), wo typ aber nicht gelesen wird.

- **Korrektur nach dem Flugtest** (`test_starten_intern`, Teil b): `verstehen_korrektur_art` ist die Art der falsch beantworteten Test-Aufgabe(n). Bisher
  war jede alte Test-Aufgabe „Rechnen“; nach TYP1 gelten 134 als „Verstehen“. Fällt ein Kind dort durch, bevorzugt die Auswahl eine ungesehene
  Verstehens-Korrektur (jetzt in 188 Etappen vorhanden). Gibt es keine, kommt eine schon gestellte Verstehens-Korrektur (am längsten her), erst dann eine
  ungesehene Rechen-Korrektur. Vorher kam in diesen Etappen immer eine ungesehene Rechen-Korrektur in Platzreihenfolge. Das ist eine Änderung der
  Auswahl, keine der Bewertung.
- **Nachtragstest** (Teil a, nur Etappen mit ersetzender vtest-Test-Aufgabe): die Reihenfolge stellt Verstehens-Aufgaben nach vorn; neue
  Verstehens-Korrekturen können dadurch vor einer Rechen-Korrektur gezogen werden.
- **Kennzahlen der VTEST-S-Prüfung** (Bericht der Migration) zählen die neuen Verstehens-Aufgaben mit.
- Das Paket meldet im Bericht den Schalterwert (`verstehen_schalter`), die Zahl der geänderten Aufgaben mit `aufgabe_verstehen = wahr` und die offenen
  Korrekturen (Lernziel-Stand „fehler“), deren Art durch das Paket wechselt.

**Folge für die Vorlage:** Ist der Schalter live 0, kann das Paket als Etikett laufen. Ist er 1 oder 2 (oder soll er bald angehen), braucht es eine
fachliche Entscheidung: Sollen alte Rechen-Test- und Korrektur-Aufgaben mit darstellung/umkehr als Verstehen zählen? Wenn nein, die beiden Arten für
test/korrektur zurückhalten (542 Zeilen) oder `aufgabe_verstehen` auf aufgabe_vtest-gekennzeichnete Aufgaben begrenzen (Migration, nicht Teil von TYP1).

## Offene Punkte

- Der Repo-Stand von `typ` muss live nicht gleich sein: Aufgaben, die das Paket live auslässt, haben im Repo trotzdem `g`. Nach dem Einspielen den
  Bericht (`ausgelassen_kennungen`) gegen das Repo legen; bei Bedarf `g` dort zurücknehmen.
- „Stufe fraglich“ (2 086 der 5 726 sicheren Zeilen) bleibt unberührt: TYP1 setzt die Stufe-2-Art, eine Umstufung ist ein eigener Schritt.
- Die 35 Berichtigungs-Aufgaben brauchen einen eigenen Weg: Art in `vorschlag.json` nachtragen und das BB-Paket neu bauen, oder den Zweitlauf-Vergleich
  dort um typ lockern.
