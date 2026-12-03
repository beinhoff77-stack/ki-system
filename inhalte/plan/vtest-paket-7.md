# Einspielpaket 7 „Verstehen in Tests“ (Urteil 1379) – nicht eingespielt

Dateien: `tools/tests/aus/vtest7_einspielen.sql`, `vtest7_probe.sql` (Probe = gleicher Ablauf, am Ende `raise exception` mit Ergebnistext, alles zurückgerollt).
Erzeugt mit `python3 -I tools/vtest_sql.py --paket 7 --pakete` (Prüfen: `--pakete --pruefen`). Test: `python3 -I tools/tests/vtest7_test.py` (`RB_PG_PORT=…`, wenn 55433 belegt ist).
Gleicher Ablauf, gleiche Regeln und gleiche Vorbedingung wie Paket 6 (siehe `vtest-paket-6.md`: Etappen-Regel, FT-A-Stand `test_starten_intern` md5 4c310a915ec15a6149dfecb1813ab3f3, nur INSERT, idempotent). **Paket 6 darf als eingespielt vorausgesetzt werden**, wird aber vom SQL nicht verlangt (siehe Plätze).

## Inhalt
4 Themen, 12 Lernziele, 60 Aufgaben (je Lernziel 1 Test, 2 Korrektur, 2 Sicherung), 178 Fehlbilder, 60 Regeln, keine Schema-Kennzeichen.

| Thema | Einheit | Lernziele (Etappe) | Aufgaben | Fehlbilder |
|---|---|---|---|---|
| funktionen.grundbegriffe | 16 | mengen, stelle, graph_lesen, punkt_graph, sachzusammenhang (Etappe = Lernziel) | 25 | 70 |
| gleichungen.formeln | 21 | zwei_schritte, einsetzen (Etappe = Lernziel) | 10 | 32 |
| stochastik.grundbegriffe | 31 | begriffe, rel_haeufigkeit, darstellen (Etappe = Lernziel) | 15 | 43 |
| groessen.proportional_teil2 | 304 | vervielfachen (Etappe tabelle), pruefen (Etappe begriff) | 10 | 33 |

Kennungen: VT3-064 bis 136 ohne die Vorrat-Lücken (funktionen.grundbegriffe 064–098, gleichungen.formeln 127–136), VT4-066 bis 080, VT5-041 bis 050.

## Nicht enthalten (Vorrat, 15 Aufgaben)
- funktionen.grundbegriffe: VT3-065, 070, 074, 077, 080, 084, 088, 091, 095, 098 (je eine Korrektur- und eine Sicherungs-Aufgabe der fünf Lernziele).
- groessen.proportional_teil2: VT5-036 bis 040 (ganzes Lernziel erkennen). **VT5-036 trägt trotzdem noch pool „test“ und ersetzt_test, ist aber Vorrat und wird nicht eingespielt.** Für die Etappe „begriff“ (Einheit 304) ist **VT5-046** (Lernziel pruefen) der einzige Verstehens-Test des Pakets. Das Lernziel erkennen liegt in derselben Etappe und behält im Verstehens-Modus seine alte Test-Aufgabe (der Flugtest wählt je Lernziel); der Test zeigt das (alte Test-Aufgabe von erkennen und VT5-046 beide im Flugtest). Ohne das Vorrat-Kennzeichen würde der Erzeuger an der Etappen-Regel abbrechen (Gegenprobe im Test).

## Plätze (reihenfolge) und Kennungen
Eigene Blöcke 7 (vtest-3), 8 (vtest-4), 9 (vtest-5); Paket 6 und die Wellen belegen Block 1 bis 6. Mit den Blöcken von Paket 6 lägen in Einheit 304 zehn Aufgaben (VT5-041…050) auf den Plätzen von VT5-101…110 (faktor, graph) – der Block-Versatz (`PAKETE['7']['block']` in `tools/vtest_sql.py`, im Speicher; `auswahl.json` bleibt unverändert) vermeidet das. Der Test vergleicht Kennungen und Plätze gegen die TEXTE von Paket 6 und der Wellen 1 bis 3: keine Überschneidung. Hart im SQL (wie bisher, je Lernziel im Zustand „neu“): ein belegter Platz der Einheit oder eine schon vergebene Kennung = Abbruch, alles zurück. Im Nachbau geprüft, auch mit einem Paket 7 auf den Blöcken von Paket 6 gegen das eingespielte Paket 6.
Test-Plätze: max_r + 80000 + 1000·Block + Nr. (Einheit 21 ohne max_r in `rollend-einheiten.json`: ab 0, also 87001, 87002); Korrektur/Sicherung: −100000 + 1000·Block + laufende Nr.

## Etappen-Regel beim Einspielen
Wie Paket 6. Erwartet übersprungen wird nichts: Welle 2 hat in Einheit 21 ein_schritt, pruefen, geometrie, Paket 6 in Einheit 304 faktor, graph – andere Etappen. Die Etappen von Einheit 16 und 31 hat keine frühere Lieferung. (Nur am Nachbau geprüft; Fälle „mit“ und „ohne“ fremde Aufgaben im Test.)

## Quellen (unverändert, md5)
| Datei | Zweig, Commit | md5 |
|---|---|---|
| vtest-3/funktionen.grundbegriffe.json | schreiber-vtest-3, `7f8788f1` | cc08c66336be26d5bebffc49c0b62a8e |
| vtest-3/gleichungen.formeln.json | schreiber-vtest-3, `7f8788f1` | 4e794840a871c1f7187a3cb388830866 |
| vtest-4/stochastik.grundbegriffe.json | schreiber-vtest-4-k8, `0e830812` | 320648fa84cabe6a2a6d4da3a0e3a769 |
| vtest-5/groessen.proportional_teil2.json | schreiber-vtest-5-k5, `b9c2bdf3` | 451cc23452c716ab7f32de58a4da719b |

`vtest-3/funktionen.grundbegriffe.json` lag im Repo in einem älteren Stand (md5 bae602bf…); sie ist durch die Fassung von `7f8788f1` ersetzt (Paket 6 nutzt sie nicht). `vtest-1/auswahl.json` (md5 e38cf24f442b2745cfee5f9c6ff8e5a5) bleibt unverändert und wird im Speicher beschnitten (Einträge: Runde 3 funktionen.grundbegriffe und gleichungen.formeln [Ergänzung], Runde 4 stochastik.grundbegriffe, Runde 5 groessen.proportional_teil2).

## Rücknahme
Nichts löschen: die neuen Aufgaben sperren (`freigegeben = false`), gefunden über die Kennungen in `schule.aufgabe_vtest` (die 60 oben). Im bisherigen Modus (Schalter `verstehen_test_an` 0) sind sie ohnehin unsichtbar.

## Offene Annahmen (nur am Nachbau geprüft, nicht an der echten Datenbank)
- Paket 6 ist live eingespielt (265 Aufgaben, 53 Lernziele); VTEST-S und FT-A stehen live (wie bei Paket 6).
- Einheiten-ids und Lernziele laut `rollend-einheiten.json`; je Lernziel steht die alte Test-Aufgabe laut `inhalte/themen` live genau einmal (gleiche Teilfähigkeit); sonst Abbruch.
- Plätze 87xxx/88xxx/89xxx und −93xxx/−92xxx/−91xxx/−90xxx in den Einheiten 16, 21, 31, 304 sind live frei (das Paket prüft es hart); in Einheit 21 ohne max_r gilt der Platz ab 0.
- Die Wellen 1 und 2 stehen live (Welle 3 im Nachbau nicht nachgebaut; sie berührt diese Einheiten nicht).
- Im Verstehens-Modus ersetzt je Lernziel die neue Test-Aufgabe die alte; erkennen in Einheit 304 bleibt beim alten Test (siehe oben).
