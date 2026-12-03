# Abgabe vtest-3 (Grundlage der Gegenprüfung)

Stand 03.12.2026, Zweig `schreiber-vtest-3`. Nichts eingespielt. Alle Zahlen sind aus den JSON-Dateien und den Blind-Auswertungen unter `ergaenzung/blind/` gezählt.

## 1. Umfang und Etappen

In allen acht Themen ist Lernziel = Teilfähigkeit (`t` in `inhalte/themen/<thema>.json`), die Abbildung ist also die Identität. Die Aufgaben-Auswahl der App läuft je Lernziel (`variante_gruppe`, siehe `ergaenzung/etappen-abgleich.md`).

| Thema | Aufgaben (Kennungen) | Lernziele mit Aufgaben (Etappe = Teilfähigkeit) | Etappen des Themas |
|---|---|---|---|
| messen.volumen | 28 (VT3-001..028) | quader, liter, rueckwaerts, verstehen | 7 |
| daten.darstellen | 21 (029..049) | relative_haeufigkeit, saeulendiagramm, irrefuehrend | 6 |
| daten.kennwerte | 14 (050..063) | mittelwert, mittel_rueckwaerts | 3 |
| funktionen.grundbegriffe | 35 (064..098) | mengen, stelle, graph_lesen, punkt_graph, sachzusammenhang | 9 |
| geometrie.winkel | 28 (099..126) | kreuzung, uhr, figuren, verstehen | 7 |
| gleichungen.formeln | 10 (127..136) | zwei_schritte, einsetzen | 5 |
| zahlen.ganz | 25 (137..161) | schriftlich_plus_minus, umkehraufgabe, deuten, ordnen, sach | siehe etappen-abgleich.md |
| zahlen.potenzen_basis | 15 (162..176) | negativ, berechnen, vertauschen | siehe etappen-abgleich.md |

Je Lernziel: 1 Test (Stufe 3), 2 Korrektur, 2 Sicherung (Stufen 3 und 2 gemischt, Verteilung wie in `tools/vtest_pruefen.py` ausgegeben).

## 2. "Neu nötig" und "Vorrat"

- Ergänzung (VT3-127..176): 25 Aufgaben "neu nötig" (Lernziele, deren Teilfähigkeit laut Datenbank fehlt: formeln zwei_schritte und einsetzen, ganz schriftlich_plus_minus und umkehraufgabe, potenzen negativ), 25 mit `vorrat: true` (ganz deuten, ordnen, sach; potenzen berechnen, vertauschen; Etappe ist schon über ein Geschwister-Lernziel versorgt, Begründung im Feld `vorrat_grund`). Beleg: `ergaenzung/etappen-abgleich.md`.
- Alte Runde (VT3-001..126): nicht aus dem Repo belegbar. In den Runden vtest-1a/1b/2 gibt es keine Verstehens-Aufgaben zu diesen fünf Themen (nur zu geometrie.grundbegriffe, einem anderen Thema), die Fehlliste der Datenbank für diese Themen liegt nicht im Repo. Bis die Koordination sie liefert, gilt: alle 126 sind "neu nötig", keine mit `vorrat`.

## 3. Verlauf der Blindläufe (Antworten wie Soll / Aufgaben, "zweimal gelesen")

| Lauf | Gegenstand | Aufgaben | wie Soll | "zweimal" |
|---|---|---|---|---|
| Ergänzung 1 | formeln 10, ganz 25, potenzen 15 | 50 | 50 | 15 |
| Ergänzung 2 | überarbeitete Aufgaben | 26 | 26 | 14 |
| Ergänzung 3 | nochmals überarbeitete | 14 | 14 | 0 |
| alt 1 | darstellen 21, grundbegriffe 35, winkel 28 | 84 | 83 (VT3-073: Textmehrdeutigkeit, Soll richtig, Text geklärt) | 26 (8 / 9 / 9) |
| alt 2 | darstellen 18, grundbegriffe 22, winkel 17, kennwerte 14, volumen 28 | 99 | 99 | 1 (kennwerte VT3-056) |
| alt 3 (Paket liegt vor, Lauf steht aus) | darstellen 8, grundbegriffe 15, kennwerte 7, volumen 12 | 42 | – | – |

Einschätzung des Lesers (leicht / mittel / schwer): alt 2 darstellen 5/10/3, grundbegriffe 15/7/0, winkel 6/9/2, kennwerte 4/8/2, volumen 11/11/6. Die Tests der Lernziele wurden danach in grundbegriffe (071, 078, 085, 092), darstellen (029), kennwerte (057) und volumen (001, 015) ersetzt, um zwei Gedankenschritte mit dem Stoff der Etappe zu verlangen; ob sie jetzt als anspruchsvoll gelesen werden, zeigt erst Lauf alt 3.

## 4. Als blind geprüft gelten (nach alt 2, ohne Änderung seitdem)

- geometrie.winkel: alle 28 (Alt 1 für 099..126 ohne die in alt 2 neu gelesenen; alt 2 für die 17 geänderten).
- daten.darstellen: 21 minus die 8 aus alt 3, also 030, 031, 032, 035..038, 040..043, 048, 049.
- funktionen.grundbegriffe: 35 minus die 15 aus alt 3, also 066, 068, 070, 073, 076, 077, 079, 082, 083, 086..091, 093..097.
- daten.kennwerte: 050..063 minus die 7 aus alt 3, also 051..054, 058, 059, 062.
- messen.volumen: 28 minus die 12 aus alt 3, also 004, 007..014, 016..018, 023, 025, 026, 028.
- Ergänzung: alle 50.

Die Aufgaben der Pakete `blind/paket-alt3-*.md` (42) gelten erst nach dem Lauf alt 3 als blind geprüft.

## 5. Bewusste zweite Lesarten (beabsichtigte Fehlbilder, keine Textmängel)

VT3-101 ("gegenüber" statt "neben"), 106 (Stundenzeiger bleibt stehen), 123 (180° als stumpf), 041 (nur Höhen vergleichen), 043 (Säulenhöhe ab 0), 052, 059 (Folgefehler-Zeile), 051 (nur Kinder mit Erspartem), 076 (Definitionsmenge ignorieren), 004, 009, 010 (Fehler-Detektiv-Zeilen).

## 6. Werkzeuge (grün)

`python3 -I inhalte/mathe-profi/vtest-3/bauen.py` (feste Prüfungen), `gegenrechnung.py` (126 Aufgaben, 0 Abweichungen), `ergaenzung/gegenrechnung.py` (50, 0), `tools/vtest_pruefen.py --runde 3` (0 Fehler, 176 Aufgaben), `pruefen-aufgabentexte.py vtest-3` (0 auffällig). Änderungsskripte: `alt2_anwenden.py`, `alt3_anwenden.py`.

## 7. Offene Punkte für die Gegenprüfung

- Lehrplan-Zweifel aus der README (u. a. VT3-036, 043, 113, 118).
- App: `.lern-frage` (style.css:3136) hat kein `white-space: pre-line`, Zeilenumbrüche der Fehler-Detektiv-Texte werden sonst nicht gezeigt.
- Kein Paket, keine Einspielung, kein Eintrag in `WELLEN`.

## 8. md5 (JSON dieses Verzeichnisses)

    7c22260baa2c53abb8802ef1a511fc6c  geometrie.winkel.json
    c03f27db4e053913e68f8a3c11d2c81b  daten.darstellen.json
    c8c0ea0acbe7e2ac353912d629754bf1  funktionen.grundbegriffe.json
    fb02dc3b28c8ccd7c0fca0f670822c37  daten.kennwerte.json
    c7c4738c204f41f113d648362ff93a23  messen.volumen.json
    7cc1f82e987be64795cd4e06d03d74ae  gleichungen.formeln.json
    61cf4a5ac15f07fa065f42b94a171181  zahlen.ganz.json
    f25599a87f3208fefaa1b204feb8909c  zahlen.potenzen_basis.json
