# Einspielpaket 6 „Verstehen in Tests“ (Urteil 1374) – nicht eingespielt

Dateien: `tools/tests/aus/vtest6_einspielen.sql`, `vtest6_probe.sql` (Probe = gleicher Ablauf, am Ende `raise exception` mit Ergebnistext, alles zurückgerollt).
Erzeugt mit `python3 -I tools/vtest_sql.py --paket 6 --pakete` (Prüfen: `--pakete --pruefen`). Test: `python3 -I tools/tests/vtest6_test.py` (`RB_PG_PORT=…`, wenn 55433 belegt ist).

## Inhalt
13 Themen, 53 Lernziele, 265 Aufgaben (je Lernziel 1 Test, 2 Korrektur, 2 Sicherung), 806 Fehlbilder, 250 Regeln, keine Schema-Kennzeichen.

| Thema | Einheit | Lernziele | Aufgaben | Fehlbilder |
|---|---|---|---|---|
| daten.darstellen | 13 | 3 | 15 | 42 |
| daten.kennwerte | 14 | 2 | 10 | 26 |
| zahlen.ganz | 39 | 2 | 10 | 29 |
| zahlen.potenzen_basis | 41 | 1 | 5 | 15 |
| geometrie.winkel | 49 | 4 | 20 | 58 |
| messen.volumen | 95 | 4 | 20 | 56 |
| funktionen.linear | 17 | 11 | 55 | 158 |
| terme.umformen_teil2 | 305 | 2 | 10 | 27 |
| messen.koerper_darstellung | 28 | 6 | 30 | 99 |
| messen.koerper_berechnung | 52 | 5 | 25 | 82 |
| stochastik.kombinatorik | 53 | 7 | 35 | 115 |
| groessen.proportional | 67 | 4 | 20 | 65 |
| groessen.proportional_teil2 (Datei `_b`: faktor, graph) | 304 | 2 | 10 | 34 |

## Nicht enthalten
- Dateien: funktionen.grundbegriffe, gleichungen.formeln (vtest-3), stochastik.grundbegriffe (vtest-4), groessen.proportional_teil2.json (vtest-5).
- 51 Aufgaben mit `"vorrat": true` (vtest-3; ganze Lernziele deuten, ordnen, sach in zahlen.ganz und berechnen, vertauschen in zahlen.potenzen_basis sowie je 2 Zusatzaufgaben in Lernzielen von volumen, darstellen, kennwerte, winkel). `tools/vtest_pruefen.py` liest sie nicht mehr als Paket-Aufgaben.

## Etappen-Regel beim Einspielen
Je Gruppe (Lernziel): ist von diesem Paket noch nichts da und hat die Etappe (Einheit + Teilfähigkeit `aufgabe.teilfaehigkeit`) schon eine freigegebene Aufgabe mit Kennzeichen in `schule.aufgabe_vtest` (Schema zählt nicht), wird das Lernziel übersprungen (kein Abbruch, nichts geschrieben). Der Bericht nennt je Thema Lernziele/neu/fertig/übersprungen/geschriebene Aufgaben und die übersprungenen Paare mit der belegenden Kennung. Im Paket selbst hat jede Etappe nur ein Lernziel (Erzeuger bricht sonst ab). Zweitlauf: „fertig“, nichts geändert. Nur INSERT (aufgabe über `aufgaben_einfuegen`, aufgabe_regel, aufgabe_fehlbild, aufgabe_vtest); kein DROP, DELETE, UPDATE; Bestand per Fingerabdruck geprüft.

## Quellen (unverändert, md5)
Zweige/Commits: vtest-3 `f8e99447`, vtest-4 `10a0b168`, vtest-5 `814ae9de`. Zusätzlich aus `814ae9de` (Obermenge der drei): `inhalte/mathe-profi/vtest-1/auswahl.json` (md5 e38cf24f442b2745cfee5f9c6ff8e5a5) und `tools/vtest_pruefen.py` als Ausgangsstand (dann erweitert). Die Auswahl wird fürs Paket im Speicher auf die 13 Themen beschnitten, die Datei bleibt unverändert.

| Datei | md5 |
|---|---|
| vtest-3/messen.volumen.json | 38835757fcc2611c265a38c4d9b04cfb |
| vtest-3/daten.darstellen.json | 8df98065c5ece2cad16e09d2dbfa1d09 |
| vtest-3/daten.kennwerte.json | a63c7baa201fb88127ce5c53874c3e0b |
| vtest-3/geometrie.winkel.json | dbaa5d0844c46805c4a5a9343aa71f09 |
| vtest-3/zahlen.ganz.json | 64e5d57e819edbb23117404323a3d620 |
| vtest-3/zahlen.potenzen_basis.json | 003c180900e77bf5e150d348840a24d2 |
| vtest-4/funktionen.linear.json | cf29f28964c619c6bb91136856c09ec6 |
| vtest-4/terme.umformen_teil2.json | 39a0ca8f3097df9eadfaefb96a9cabba |
| vtest-5/stochastik.kombinatorik.json | 264917a185e3bb3d8e6272dc4ba39271 |
| vtest-5/groessen.proportional.json | 9662307c0febfb691702619e648937e7 |
| vtest-5/groessen.proportional_teil2_b.json | b20af8baecc5b300288751158cfff723 |
| vtest-5/messen.koerper_darstellung.json | 1ba455ef21a0bd451d52cfaf2478ec44 |
| vtest-5/messen.koerper_berechnung.json | 4a5fb7a7f97b541ae8dc41deff65e27f |

## Voraussetzung FT-A (Stand live)
`schule.test_starten_intern(bigint, jsonb)` hat live nicht mehr den VTEST-S-Text (md5 fd87f054…), sondern den von FT-A (`tools/tests/aus/fta_einspielen.sql`, Migration `20261218_fta_flugtest_alle_etappen.sql`, prosrc-md5 4c310a915ec15a6149dfecb1813ab3f3). Das Paket verlangt deshalb diesen Stand; die vier anderen Funktionen (etappen_stand, karte_landet, nachtest_auswahl, nachtest_stand) weiter im Stand VTEST-S. FT-A fügt nur das Tor `test_bereit` vor der Auswahl ein (Zeilenvergleich: nur Einfügungen); die Auswahl der Verstehens-Aufgaben über `aufgabe_vtest.ersetzt_test` ist unverändert. Welle 1 bis 3 bleiben unverändert (sie verlangen noch fd87…, eingespielte Pakete).

## Rücknahme
Nichts löschen: die neuen Aufgaben sperren (`freigegeben = false`), gefunden über die Kennungen `VT3-…`, `VT4-…`, `VT5-…` in `schule.aufgabe_vtest`. Im bisherigen Modus (Schalter `verstehen_test_an` 0) sind sie ohnehin unsichtbar.

## Offene Annahmen (nur am Nachbau geprüft, nicht an der echten Datenbank)
Einheiten-ids und Lernziele laut `rollend-einheiten.json`; alte Test-Aufgabe je Lernziel kommt aus `inhalte/themen` und muss live genau einmal stehen (Teilfähigkeit gleich); Plätze (`reihenfolge` 84…/85…/86… und −96…/−95…/−94…) frei; VTEST-S eingespielt; Wellen 1 und 2 stehen live; Versorgung einer Etappe = freigegebene Zeile in `aufgabe_vtest` mit gleicher `teilfaehigkeit` in derselben Einheit.

## Nachtrag (Urteil 1379): Einheit 28, Etappe „netz“
In Einheit 28 (messen.koerper_darstellung), Etappe „netz“ ist die historische Test-Aufgabe gesperrt. Die App zieht dort eine andere, unmarkierte freigegebene Aufgabe als Test. Nach dem Einspielen von Paket 6 wählt der Verstehens-Modus den neuen Test.

### Ergänzung (Urteil 1384): die Aufgaben-ids im Fall Einheit 28 / netz (live gelesen)
- **16541**: die historische Test-Aufgabe der Etappe „netz“, gesperrt (`freigegeben = false`). Paket 6 erkennt sie trotzdem als „alte Test-Aufgabe“ (die Erkennung verlangt nicht „freigegeben“), `aufgabe_vtest.ersetzt_test` von VT5-056 zeigt auf sie.
- **52512**: die andere, unmarkierte (nicht in `aufgabe_vtest`) freigegebene Test-Aufgabe derselben Etappe. Sie zieht im bisherigen Modus (Schalter `verstehen_test_an` 0) und für alle Kinder ohne Verstehens-Modus.
- **VT5-056**: im Verstehens-Modus (Schalter 1, bei 2 für das Testkind) der Test der Etappe; produktiv als Aufgabe **55585** eingespielt.
- Die beiden Auswahlmodi sind als Nachbaufall in `tools/tests/vtest8_test.py` festgehalten (`netz_fall`, `netz_pruefen`): historische Test-Aufgabe gesperrt, unmarkierter Test dazu, dann Paket 6. Schalter 0: Flugtest enthält den unmarkierten Test, weder die gesperrte noch VT5-056; Schalter 1: VT5-056, weder die gesperrte noch den unmarkierten. Im Nachbau haben die Aufgaben andere ids; die live-ids stehen nur hier.
