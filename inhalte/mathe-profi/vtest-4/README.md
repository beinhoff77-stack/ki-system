# Runde vtest-4 (VT4) – Klasse 8, Themen ohne Verstehens-Aufgaben

Nichts eingespielt. Je Etappe 1 Test (Stufe 3), 2 Korrektur, 2 Sicherung. Aufbau wie `vtest-3/ergaenzung`: `e_<thema>.py` (Quelltext) -> `bauen.py` -> `<thema>.json`; `gegenrechnung.py` (unabhängige Sollwerte); `blind_pakete.py` / `blind_auswerten.py` (Blindlösung, Pakete in `blind/`); `tabelle_erzeugen.py` + `anmerkungen/` -> `pruefung-<thema>.md` (Punkte 1-17).
Prüfung: `python3 -I bauen.py`, `python3 -I gegenrechnung.py`, `python3 -I tools/vtest_pruefen.py --runde 4`, `python3 -I inhalte/mathe-profi/pruefen-aufgabentexte.py vtest-4`.
Kennungen: funktionen.linear VT4-001..055; terme.umformen_teil2 ab VT4-056; stochastik.grundbegriffe danach.
Werkzeug-Änderung: `tools/vtest_pruefen.py` lädt den Bestand auch für Ergänzungs-Einheiten ohne Haupteintrag (V15/V16 greifen sonst nicht).
