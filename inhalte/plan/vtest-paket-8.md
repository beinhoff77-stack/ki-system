# Einspielpaket 8 „Verstehen in Tests“ (Urteile 1392/1394) – nicht eingespielt

Dateien: `tools/tests/aus/vtest8_einspielen.sql`, `vtest8_probe.sql` (Probe = gleicher Ablauf, am Ende `raise exception` mit Ergebnistext, alles zurückgerollt).
Erzeugt mit `python3 -I tools/vtest_sql.py --paket 8 --pakete` (Prüfen: `--pakete --pruefen`). Test: `python3 -I tools/tests/vtest8_test.py` (`RB_PG_PORT=…`, wenn 55433 belegt ist; Dauer einige Minuten).
Gleicher Ablauf, gleiche Regeln und Vorbedingung wie Paket 6 und 7 (`vtest-paket-6.md`: Etappen-Regel, FT-A-Stand `test_starten_intern` md5 4c310a915ec15a6149dfecb1813ab3f3, nur INSERT, idempotent). Pakete 6 und 7 dürfen als eingespielt vorausgesetzt werden (andere Einheiten, andere Kennungen), werden aber nicht verlangt.

## Inhalt
5 Themen, 42 Lernziele, 210 Aufgaben (je Lernziel 1 Test, 2 Korrektur, 2 Sicherung), 673 Fehlbilder, 210 Regeln, keine Schema-Kennzeichen, keine Vorrat-Aufgaben (alle 210 der fünf Dateien sind im Paket).

| Thema | Einheit | Lernziele | Aufgaben | Fehlbilder | Kennungen |
|---|---|---|---|---|---|
| bruch.brueche | 9 | 14 | 70 | 231 | VT8-001 bis 070 |
| bruch.dezimal | 10 | 8 | 40 | 122 | VT8-071 bis 110 |
| gleichungen.lgs2 | 22 | 9 | 45 | 147 | VT9-001 bis 045 |
| messen.kreisberechnung | 29 | 6 | 30 | 95 | VT9-046 bis 075 |
| funktionen.gebrochen | 15 | 5 | 25 | 78 | VT9-076 bis 100 |

Je Etappe genau ein Lernziel (Etappe = Lernziel in allen fünf Einheiten); erwartet wird nichts übersprungen (keine frühere Lieferung berührt diese Einheiten mit Verstehens-Aufgaben).

## Einheit 29: die drei LIVE aktiven Alt-Tests (vom Prüfer live festgestellt)
In Einheit 29 weichen drei aktive Alt-Tests von der historischen Themendatei (`inhalte/themen`) ab. Das Paket erkennt als „alte Test-Aufgabe“ (Fingerabdruck: Einheit, Pool test, Lernziel, Teilfähigkeit, Frage, Antworten, Lösung) die LIVE aktive Fassung. Ihren Inhalt liest der Erzeuger bytegenau aus den Berichtigungs-Paketen, die sie angelegt haben (`alt_live` in `tools/vtest_sql.py`); der Test vergleicht ihn mit dem, was der Prüfer live gelesen hat.

| Lernziel | Aufgabe (live) | Platz | Stufe, Typ | Quelle im Repo |
|---|---|---|---|---|
| umfang | Test „Ein Fahrrad mit 70 cm Raddurchmesser zieht einen Kinderanhänger …“, Lösung 50 cm, antworten null | 90630 | 3, transfer | `tools/tests/aus/bbt1/testaufgaben1_einspielen.sql`, BBT1-03 |
| flaeche | Test „Ein Kreis hat den Umfang 31,4 cm. Ein Quadrat hat denselben Flächeninhalt …“, Lösung 8,9 cm | 90637 | 3, verknuepfen | dieselbe Datei, BBT1-04 |
| zusammengesetzt | Test „Ein Viertelkreis hat r = 8 cm … (Kreisabschnitt)“ mit Grafik (Figur, Punkte M, A, B, _1 bis _17, AB gestrichelt), Lösung 18,3 cm², Toleranz 0,1 | 90660 | 2, kein Typ | `tools/tests/aus/bb7/bestand_berichtigung7_einspielen.sql`, BB7-14 |

Alle drei sind im Repo bytegenau gefunden (kein Fall, in dem der Fingerabdruck aus der Datenbank gelesen werden müsste). Steht live in einem dieser Lernziele etwas anderes, findet das Paket die alte Test-Aufgabe nicht genau einmal und bricht ab (nichts geschrieben); der Nachbau-Test zeigt das am historischen Stand.
**Wichtig für die Bewertung:** In diesen drei Lernzielen ersetzt der neue Verstehens-Test (VT9-046 umfang, VT9-051 flaeche, VT9-071 zusammengesetzt) im Verstehens-Modus eine bereits anspruchsvolle Aufgabe (Stufe 3 bzw. 2, bei umfang und flaeche Transfer- bzw. Verknüpfungs-Aufgaben). Die alten bleiben im bisherigen Modus der gewählte Test; `ersetzt_test` der neuen zeigt auf sie (die LIVE aktiven, nicht auf die gesperrten historischen).
Für die übrigen vier Einheiten und die übrigen Lernziele der Einheit 29 gilt die Themendatei als live-gleich (Annahme; sonst Abbruch).

## Plätze (reihenfolge) und Kennungen
Eigene Blöcke **11** (Runde 8: Brüche, Dezimalzahlen) und **12** (Runde 9: LGS, Kreis, gebrochen-rationale Funktionen). `auswahl.json` trägt für beide Runden „Block 10“ (Stand der Schreiber-Zweige, unverändert übernommen); der Block-Versatz steht in `PAKETE['8']['block']` (im Speicher) – mit Block 10 lägen elf Aufgaben auf Plätzen der Bestands-Berichtigungen (Einheit 9: 90862, 90863; 15: 90001; 22: 90738, 90739; 29: 90627 bis 90632, darunter der Test BBT1-03 auf 90630). Test-Platz max_r + 80000 + 1000·Block + Nr.; Einheit 15 ohne max_r in `rollend-einheiten.json` (ab 0: 92001 bis 92005, `OHNE_MAX_R`); Korrektur/Sicherung −100000 + 1000·Block + laufende Nr. (−88999 … und −87999 …). Der Test vergleicht gegen die Texte von Paket 6, 7, Wellen 1 bis 3 und gegen alle Berichtigungs-Pakete (36 Plätze in diesen Einheiten): keine Überschneidung, die Einheiten von Paket 8 kommen in den früheren Paketen gar nicht vor. Hart im SQL: ein belegter Platz oder eine vergebene Kennung = Abbruch, alles zurück (Nachbau-Test mit fremder Aufgabe auf einem Platz in vier Einheiten, vergebener Kennung und mit dem Block 10 gegen Einheit 29).
Block-Grenze im Erzeuger von 9 auf 12 erweitert (`daten`; die Wellen und Pakete 6 und 7 bleiben byte-gleich).

## Einheit 15 (funktionen.gebrochen)
Die Einheit steht weder in `rollend-einheiten.json` noch trägt `plan_zusatz` in `auswahl.json` eine id (`null`); der Erzeuger setzt im Speicher die id 15 (`PAKETE['8']['plan_id']`, Auftrag 1394; auch BB5-01 und BB8-033 liegen dort, Lernziel achsenpunkte). `auswahl.json` bleibt, wie die Zweige sie liefern. Der Nachbau legt die Einheit 15 selbst an (steht dort nicht).

## Quellen (unverändert, md5)
Zweig schreiber-vtest-9-k8, Commit `f4cc87fb` (vtest-9) und schreiber-vtest-8-brueche, Commit `e6ecb4e3` (vtest-8).

| Datei | md5 |
|---|---|
| vtest-9/gleichungen.lgs2.json | cf371900d53aee6d2d3b5227f4c8cdd4 |
| vtest-9/messen.kreisberechnung.json | 389f332cf236eafe7d5ced42101e868e |
| vtest-9/funktionen.gebrochen.json | 91b5aee80daec21b7be3e2aaf339f2fe |
| vtest-8/bruch.brueche.json | 3a64054127a6fe9c09805712ddf336a2 |
| vtest-8/bruch.dezimal.json | d052d09a41f3f0b46d02b4b870db5b5a |

Zusammengeführt (beide Zweige ändern dieselbe Stelle): `inhalte/mathe-profi/vtest-1/auswahl.json` = Stand von origin/lernen-app + Runde 8 und 9 (Einheiten bruch.brueche, bruch.dezimal; gleichungen.lgs2, messen.kreisberechnung, funktionen.gebrochen mit `plan_zusatz`), und `tools/vtest_pruefen.py` + die zwei Zeilen von Zweig 9 (`plan_zusatz`). Der Test prüft beides gegen die Zweige.

## Abhängigkeiten (Frage zu KIND-S1 und STUFE3-REGEL)
Das Paket bindet nur: `test_starten_intern` (FT-A-Stand), `etappen_stand`, `karte_landet`, `nachtest_auswahl`, `nachtest_stand` (Stand VTEST-S), liest `aufgaben_einfuegen`, `antwort_bewerten`, `fehlbild_*`, `karte_ziel`/`karte_typen_noetig`/`karte_schwer_noetig`/`karte_anwenden_noetig` (Zahl vorher gleich nachher).
- **KIND-S1** (ändert `api.schule_lernstand`, `schule.reise_karte`; neue `kind_s1_*`): von Paket 8 nicht gebunden – bestätigt (Funktionsnamen kommen im SQL nur im Kopfkommentar vor, der Test prüft den Code).
- **STUFE3-REGEL** (ändert `karte_buchen`, `einheit_lesen_intern`; neue Tabelle `aufgabe_nicht_schwer`, Funktionen `aufgabe_schwer_zaehlt`, `stufe3_uebungen_markieren`): von Paket 8 nicht gebunden – bestätigt. `etappen_stand` und `karte_landet` ändert sie nicht (laut Auftrag; im Repo: die Migration ersetzt nur die vier genannten Funktionen und legt zwei neue an). Keine neue Tabelle hängt am Paket; die Fingerabdrücke zählen nur aufgabe, einheit, aufgabe_regel, aufgabe_fehlbild, aufgabe_vtest.

## Rücknahme
Nichts löschen: die neuen Aufgaben sperren (`freigegeben = false`), gefunden über die Kennungen VT8-001 bis 110 und VT9-001 bis 100 in `schule.aufgabe_vtest`. Im bisherigen Modus (Schalter `verstehen_test_an` 0) sind sie ohnehin unsichtbar; die alten Test-Aufgaben (auch die drei live aktiven in Einheit 29) bleiben unberührt.

## Offene Annahmen (nur am Nachbau geprüft, nicht an der echten Datenbank)
- Einheiten-ids 9, 10, 15, 22, 29; Lernziele laut `rollend-einheiten.json` bzw. `plan_zusatz`; die alte Test-Aufgabe je Lernziel steht live genau einmal (in Einheit 29 in der Fassung von BBT1/BB7, sonst laut `inhalte/themen`, Teilfähigkeit gleich) – das Paket bricht sonst ab.
- Plätze 91xxx/92xxx und −88xxx/−87xxx in den fünf Einheiten sind live frei (hart geprüft).
- VTEST-S und FT-A stehen live; Paket 6 und 7 eingespielt; KIND-S1 eingespielt, STUFE3-REGEL noch in Prüfung (beide nicht gebunden).
- Im Nachbau ist der Stand von Einheit 29 live-gleich nachgespielt (die drei Berichtigungs-Zeilen eingefügt, die historischen gesperrt), nicht die Pakete BBT1/BB7 selbst.
