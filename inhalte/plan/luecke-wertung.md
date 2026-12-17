# Lücke Wertung: `uebung_pruefen_intern` wertet versteckte Aufgaben und nicht angebotene Expeditionen

Stand 17.12.2026, überarbeitet nach Urteil 1959 (Prüfer: NEIN zur ersten Fassung). Zahlen: `tools/tests/aus/luecke_wertung_abfragen.sql` (rein lesend) und Nacharbeits-Abfragen vom 17.12.2026 (SELECT).

## Befund in einfachen Worten
- Einziger Eingang: `api.schule_uebung_pruefen` -> `uebung_pruefen_wd` -> `uebung_pruefen_intern`. Der Einstieg prüft nur die Einheit (geprüft/freigegeben), nicht die einzelne Aufgabe.
- Eine versteckte Aufgabe (`freigegeben = false`) wurde in geprüften/freigegebenen Einheiten trotzdem gewertet (bewusst seit 18.11.: gesperrt, nachdem das Kind sie geladen hatte). Wer die Kennung kennt, konnte sie beantworten und bekam die Lösung zurück.
- Expedition: Entwürfe sind für echte Kinder schon abgelehnt. Offen war: freigegebene Expedition ohne Angebotszeile (`expedition_angebot`) wurde gewertet; `expedition_zustand` zählt außerdem eine Expedition als „begonnen“, wenn irgendein Versuch da ist – auch einer aus einer Testsitzung.

## Änderung (Minimalregel nach Urteil 1959)
1. Versteckte Aufgabe, echte Kinder: **keine neue Buchung, nie** – auch nicht bei früherem Versuch, offener Misch-/Wiederholungs-Ausgabe, fehlender Etappe, zweitem Anlauf. Einzige Ausnahme: exakt derselbe schon gespeicherte Nicht-Test-Versuch (Kind + Aufgabe + gleiche `client_id`); der bestehende Dedupe-Zweig gibt seine gespeicherte Antwort wieder, ohne Schreibvorgang. Die Ausnahmen „offene Mischkarte“ und „offene Wiederholungs-Runde“ sind gestrichen.
2. Expedition, echte Kinder: nur wenn `expedition_zustand` nicht null ist UND (Angebotszeile ODER ein früherer echter Versuch des Kindes außerhalb einer Testsitzung auf einen Teil dieser Expedition = Bestandsschutz begonnen/geschafft). Eine nur über eine Testsitzung „begonnene“ Expedition zählt nicht. Meldung: „Diese Expedition ist noch nicht freigegeben“ (der Text, den die App schon still behandelt).
3. Testkonto: unverändert.
- Zweiter Anlauf: ein „noch laufender erster Fehlversuch“ ist technisch erkennbar (Zeile mit `wertung_offen`, Anlauf 1, falsch, < 30 min, kein späterer Versuch), wird aber bewusst NICHT als Ausnahme zugelassen: abgelehnt, Seite lädt neu. Der erste Fehlversuch bleibt gebucht und wird nach 30 min bzw. beim nächsten Versuch wie bisher endgültig.
- Restrisiko (bewusst, Entscheidung des Prüfers): Aufgabe geladen, dann versteckt -> Antwort wird abgelehnt („Diese Aufgabe ist noch nicht freigegeben“), die App lädt still neu und zeigt die nächste reguläre Karte (Nachweis unten). Bereits gebuchter Fortschritt bleibt. Ein gleichzeitig laufender Antwortaufruf, der die Aufgabe vor dem Verstecken noch sichtbar liest, wird regulär gebucht (Momentaufnahme, keine Sperre).

## Dateien
- Erzeuger `tools/luecke_wertung.py`; Pakete `tools/tests/aus/luecke_wertung_{probe,einspielen,ruecknahme_probe,ruecknahme}.sql`; Test `tools/tests/luecke_wertung_test.py`.
- Fixtures: `luecke_wertung_echt.sql` + `luecke_wertung_echt2.sql` (echte Funktionstexte, md5-geprüft), `luecke_wertung_schema.sql` (Tabellen wie in der Datenbank). Auslöser auf `versuch`, `karte_stand`, `lerntag`, `lernziel_stand`, `sterne` sind echt.
- Bindung: md5 des heutigen Funktionstexts 50cd286313bee9902a2a8437bee97dce, danach 2ae0d814a2afc3cb700610bc55b11745.
- Rahmen der Pakete (17.12.2026, nach Abbruch der Probe an der echten Datenbank mit `ERROR 42501: permission denied for table pg_proc`): die Rolle postgres ist auf Supabase kein Superuser und darf keine Zeilensperre auf Systemkataloge nehmen. Die Zeile `perform 1 from pg_proc ... for no key update` entfiel; Ersatz: `perform pg_advisory_xact_lock(hashtext('luecke_wertung_paket'))` (WDH-LESE: `'wdh_lese_paket'`) nach den Zeitlimits (Wartezeit höchstens lock_timeout 3 s), vergibt keine Transaktions-ID. Bindung an den Funktionstext (md5 vor und nach dem Ersetzen, eine Transaktion) unverändert; die Funktionstexte (md5 alt/neu) sind unverändert. Test läuft zusätzlich als Nicht-Superuser-Besitzerrolle (altes Paket scheitert dort mit 42501, neues läuft).
- Reihenfolge: Probe -> Einspielen (frische Transaktion) -> bei Problemen Rücknahme-Probe -> Rücknahme. Nichts davon wurde ausgeführt.
- App-Nachweis (Meldung, Neuladen): Skript und Bilder liegen außerhalb des Repos unter /tmp/luecke-nachweis/ (Test-Server-Gerüst aus tests/lernen.test.cjs, App-Stand origin/lernen-app); die App ändert sich nicht.
