# Tranche 1: Etappe aufteilen nach bruch.brueche (Einheit 9)

Generator: `tools/h3_luecken_t1.py` (ohne Argument schreibt Dateien, `--pruefen` prüft, `--themen` zieht die Themen-Datei nach).
Pakete (`tools/tests/aus/`), je Probe, Einspielen, Rücknahme. Reihenfolge Einspielen: auf_a, auf_b, rf, etappe. Rücknahme umgekehrt: etappe, rf, auf_b, auf_a. Probe und Einspielen unterscheiden sich nur in der Zeile `v_probe`. Je Datei genau eine `do`-Anweisung, unter 20000 Bytes.

| Datei | Bytes | md5 (Anfang) |
|---|---|---|
| auf_a probe / einspielen / ruecknahme | 19486 / 19487 / 18338 | e73f942a / e29878cd / 13c6c760 |
| auf_b probe / einspielen / ruecknahme | 15074 / 15075 / 13923 | 1eefc071 / 1ebd4b5b / 551bd473 |
| rf probe / einspielen / ruecknahme | 17206 / 17207 / 15537 | aa7673be / 837d91af / 97ffb92c |
| etappe probe / einspielen / ruecknahme | 18087 / 18088 / 12946 | efda43df / b7daf724 / 7844619b |

Entscheidungen des Nutzers: Zielthema bruch.brueche hinter gleichwertig; Etappe ist PFLICHT (nicht Vertiefung); Fehlbilder und Regel-Zuordnung kommen ins Paket (rf), bevor eingespielt wird.
Aufgaben: 34 freigegebene Entwurfs-Aufgaben (S1 4, S2 9, S3 9, Bonus 2, Test 1, Korrektur 3, Sicherung 6). Fünf gesperrte Entwurfs-Aufgaben werden nicht übernommen.
Paket rf: Regel `rr.verhaeltnis` für alle 34 Aufgaben (bestehende Regel, keine neue; Alternative als Hauptregel `id.verhaeltnisse.wert_fuer_eins` ist offene Frage). 54 Fehlbilder auf 22 von 22 Übungen. Texte und Belege: `inhalte/plan/h3-luecken-t1-fehlbilder.json`, Quelle `tools/h3_nachweis/fb_t1.py`. Weggelassene (mehrdeutige) Fälle stehen dort unter `weggelassen`.
Nachrechnen unabhängig: `tools/h3_nachweis/nw_aufteilen.py` (39 von 39 Entwurfs-Aufgaben richtig), `tools/h3_nachweis/nw_fehlbilder.py` (zwei getrennte Rechner, 54 Fehlbilder, 0 Abweichungen).
Bindung: Etappe prüft md5 des Einheit-Inhalts (alt `2a405ba7eec76c4086f27b3c3e8f5037`), Trigger-Fingerabdruck, feste Aufgaben-Menge, vorhandenes Paket rf.
Tests: `python3 -I tools/tests/h3_luecken_t1_test.py` gegen lokales PostgreSQL 16 mit echten Zeilen von Einheit 9 (übrige Daten synthetisch): 145 OK, 0 Fehler. Frühere Fassungen: die Fingerabdruck-Prüfungen waren wegen eines Quoting-Fehlers wirkungslos (der frühere Stand "100 OK" ist damit nur eingeschränkt belastbar); behoben, jetzt wirksam.
Wirkung Pflicht (aus Funktionscode abgeleitet, nicht live ausgeführt): Pflichtliste von 12 auf 13, Flugtest eine Frage mehr (Test-Aufgabe Platz 103); fertige Flüge (kann_schon) zählen die neue Etappe als gelandet; Kind 1 hat dort noch nichts angefangen (Zieldatum fest, höchstens eine offene Etappe mehr in der Klasse-6-Zählung); Kind 2 hat auf dem Block kann_schon, keine Mehrarbeit. Kein abgeschlossener Flugtest in Einheit 9, daher kein Nachtragstest.
Stadt: Oldenburg wird als Stopp 9 nach Bremen eingefügt, Hamburg bis Nürnberg rücken um 1 nach hinten. GeoNames 2857458 (nur aus Websuche, nicht direkt geprüft). Wahl ist eigene Ableitung; Oldenburg liegt etwa 45 km westlich von Bremen, nicht auf der Strecke Bremen-Hamburg.

Offene Punkte
- Kann-Satz (Wortlaut), Stadtwahl und GeoNames-Id nicht verifiziert.
- Fehlbild-Texte brauchen Durchsicht durch einen Menschen; Regel-Hauptzuordnung offen (rr.verhaeltnis oder id.verhaeltnisse.wert_fuer_eins).
- Keine Voraussetzungen je Etappe für die neuen Aufgaben.
- Der Eintrag `aufteilen` in `regelbezug-festlegungen.json`, `regelbezug-lernkarten.json` und `daten/regelbezug.json` wurde nachgezogen.
- Echte `einheit_lesen_intern` nicht ausgeführt, nur Nachbildung des Lesepfads.
- Themen-Datei `bruch.brueche.json` hat schon vorher keinen Schlüssel `quellen.aufgaben`, den die Datenbank hat (Abweichung Datei/Datenbank, nicht von diesem Paket).
- Themen-Datei (Pflicht-Fassung) in eigenem Commit nachgezogen, damit `einheit_abgleichen` nichts zurückschreibt.
