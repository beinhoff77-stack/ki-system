# Lücke Wertung: `uebung_pruefen_intern` wertet versteckte Aufgaben und nicht angebotene Expeditionen

Stand 17.12.2026. Befund, Einordnung, Änderung, Risiken: siehe Bericht des Helfers; die Zahlen kommen aus `tools/tests/aus/luecke_wertung_abfragen.sql` (rein lesend).

## Befund in einfachen Worten
- Einziger Eingang: `api.schule_uebung_pruefen` -> `uebung_pruefen_wd` -> `uebung_pruefen_intern`. Der Einstieg prüft nur die Einheit (geprüft/freigegeben), nicht die einzelne Aufgabe.
- Pool `uebung`, `bonus`, `expedition` werden angenommen, andere Pools nicht (Zeile 11).
- Zeilen 21-23: eine versteckte Aufgabe (`freigegeben = false`) wird in geprüften/freigegebenen Einheiten trotzdem gewertet (bewusst seit 18.11.: gesperrt, nachdem das Kind sie geladen hatte). Ein Kind, das die Kennung kennt, kann sie also beantworten und bekommt die Lösung zurück.
- Expedition: Entwürfe sind für echte Kinder schon abgelehnt (Zeilen 18-20, `expedition_sichtbar`). Nur das Testkonto sieht Entwürfe. Offen war: freigegebene Expedition, Voraussetzung erfüllt, aber ohne Angebotszeile (`expedition_angebot`) -> wurde gewertet.

## Änderung (kleinste sichere)
1. Expedition (nur echte Kinder): nur wenn `expedition_zustand(Kind, Expedition)` nicht null ist (angeboten, begonnen, geschafft = genau, was `expeditionen_kind` zeigt).
2. Versteckte Aufgabe (nur echte Kinder): nur noch, wenn die Einheit geprüft/freigegeben ist UND das Kind sie schon einmal beantwortet hat (außerhalb einer Testsitzung) ODER sie als offene Mischkarte / offene Wiederholungs-Runde-Aufgabe bekam.
3. Testkonto: unverändert.

Restrisiko (bewusst): Aufgabe geladen, dann gesperrt, noch nie beantwortet, keine Ausgabe-Zeile -> wird abgelehnt (Meldung „Diese Aufgabe ist noch nicht freigegeben“, Seite neu laden). Das ist der Fall von 18.11. ohne Vorgeschichte; er tritt nur auf, wenn eine Einheit eingespielt wird, während ein Kind sie offen hat.

## Dateien
- Erzeuger `tools/luecke_wertung.py`; Pakete `tools/tests/aus/luecke_wertung_{probe,einspielen,ruecknahme_probe,ruecknahme}.sql`; Test `tools/tests/luecke_wertung_test.py` (Fixture: `tools/tests/luecke_wertung_echt.sql`, echte Funktionstexte).
- Bindung: md5 des heutigen Funktionstexts 50cd286313bee9902a2a8437bee97dce, danach 53ac4b6257c3b8181b5fb0f3425c08bc.
- Reihenfolge: Probe -> Einspielen (frische Transaktion) -> bei Problemen Rücknahme-Probe -> Rücknahme. Nichts davon wurde ausgeführt.
