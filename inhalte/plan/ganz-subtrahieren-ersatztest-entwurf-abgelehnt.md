# Offener Entwurf: Ersatz-Test der Etappe `subtrahieren` (vom Prüfer abgelehnt am 17.12., NICHT einspielen)

Stand 17.12.2026, Zweig `helfer-ganz-subtrahieren`. **Abgelehnt, nicht eingespielt, nicht in der Themen-Datei, kein Paket.** Die bisherige Test-Aufgabe der Etappe (Datenbank-Aufgabe 11408, „Wie groß ist der Abstand zwischen −7 und 25 auf der Zahlengeraden?“, Lösung 32) bleibt freigegeben; die Verknüpfung in `aufgabe_vtest` bleibt unverändert.

Was der Entwurf wollte: genau eine Test-Aufgabe mit negativem Start UND negativem Subtrahend, die die bisherige Test-Aufgabe ersetzt (diese wäre gesperrt worden, `freigegeben = false`, nichts gelöscht).

- **Berechne (−15) − (−23).**
  Etappe subtrahieren, Pool test, Stufe 2, Typ –, Antwortform zahl, Lösung **8**, Rechnung `(-15) - (-23)`
  Lösungsweg: Gegenzahl addieren: (−15) − (−23) = (−15) + 23. Verschiedene Vorzeichen: Beträge subtrahieren, 23 − 15 = 8. Der größere Betrag (23) ist positiv, also 8.
  Fehlbilder:
   - Antwort −38 (Rechnung -15-23): [nicht_gedreht] Prüfe das zweite Minus: Aus − (−23) wird + 23. Schreibe um in (−15) + 23 und rechne dann.
   - Antwort 38 (Rechnung 15+23): [betraege_addiert] Kann es sein, dass du die Beträge 15 und 23 addiert hast? Das gilt nur bei gleichen Vorzeichen. Schreibe erst um in (−15) + 23: Die Vorzeichen sind verschieden.
   - Antwort −8 (Rechnung -(23-15)): [vorzeichen_falsch] Prüfe das Vorzeichen des Ergebnisses: Der größere Betrag 23 gehört zur positiven Zahl +23, nicht zu −15.

Die früheren Paketdateien (`ganz_subtrahieren_testersatz_{probe,einspielen,ruecknahme_probe,ruecknahme}.sql`, `_abfragen.sql`, Bindung `tools/ganz_subtrahieren_testersatz_bindung.json`) sind aus dem aktiven Bestand entfernt; sie sind nur noch im Git-Stand 678214e0 nachlesbar. `tools/ganz_subtrahieren_aufgaben.py` erzeugt kein Test-Paket mehr (der Test `tools/tests/ganz_subtrahieren_aufgaben_test.py` prüft das).

Hinweis aus der Prüfung (unverändert gültig): Im Verstehens-Modus (`verstehen_test_an` = 1) wird die bisherige Test-Aufgabe wegen der VTEST-Aufgabe der Etappe ohnehin nicht gestellt; ein Ersatz-Test wäre dort ohne `aufgabe_vtest`-Eintrag (Variante B′) wirkungslos gewesen.
