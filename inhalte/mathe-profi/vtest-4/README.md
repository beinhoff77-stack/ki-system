# Runde vtest-4 (VT4) – Klasse 8, Themen ohne Verstehens-Aufgaben

Nichts eingespielt. Je Etappe 1 Test (Stufe 3), 2 Korrektur, 2 Sicherung. Aufbau wie `vtest-3/ergaenzung`: `e_<thema>.py` (Quelltext) -> `bauen.py` -> `<thema>.json`; `gegenrechnung.py` (unabhängige Sollwerte); `blind_pakete.py` / `blind_auswerten.py` (Blindlösung, Pakete in `blind/`); `tabelle_erzeugen.py` + `anmerkungen/` -> `pruefung-<thema>.md` (Punkte 1-17).
Prüfung: `python3 -I bauen.py`, `python3 -I gegenrechnung.py`, `python3 -I tools/vtest_pruefen.py --runde 4`, `python3 -I inhalte/mathe-profi/pruefen-aufgabentexte.py vtest-4`.
Kennungen: funktionen.linear VT4-001..055; terme.umformen_teil2 ab VT4-056; stochastik.grundbegriffe danach.
Werkzeug-Änderung: `tools/vtest_pruefen.py` lädt den Bestand auch für Ergänzungs-Einheiten ohne Haupteintrag (V15/V16 greifen sonst nicht).

## Nach dem Blindlauf (Überarbeitung)
Blindlauf: 80 von 80 Antworten wie Soll. 26 Aufgaben geändert (Pakete `blind/paket2-<thema>.md`): funktionen.linear 13, terme.umformen_teil2 5, stochastik.grundbegriffe 8 (Ersatz oder Textänderung); alle übrigen sind unverändert und gelten als blind geprüft.
Grafik: `f.grafik` (typ koordinaten, wie bei den Übungen) ist im Format erlaubt; VT4-009 nutzt sie. Der Blindleser sieht nur die Text-Beschreibung (`beschreibe()` in blind_pakete.py; sie nennt die Gitterpunkte der Geraden, die im Bild liegen).

## Runde 3 (nach dem zweiten Blindlauf)
Zweiter Blindlauf: 26 von 26 wie Soll. 13 Aufgaben geändert (Paket `blind/paket3-<thema>.md`): VT4-006, 008, 011, 016, 024, 029, 041 (funktionen.linear), VT4-066, 067, 068, 070, 074, 076 (stochastik.grundbegriffe); VT4-009 steht nur wegen der neuen Bildbeschreibung im Paket. Grafik jetzt in VT4-006, 008, 009. Übersicht für die Gegenprüfung: `abgabe.md`.

## Runde 4 (nach Werkstatt-Urteil 1368)
27 Aufgaben geändert (Paket `blind/paket4-<thema>.md`): Fehlerzeilen als Tabelle in `f.grafik`, neue Tests VT4-036, 046, 076, Text und Denkhilfen bei 006, 011, 023, 026, 029, 056, 061, 071. Einzelheiten in `abgabe.md`.
