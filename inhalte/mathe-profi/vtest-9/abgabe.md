# Runde 9 (VT9-001 bis VT9-100): Abgabe

Block 10 in auswahl.json; Aufgaben im selben Aufbau wie vtest-4. Je Etappe ein Lernziel mit 5 Aufgaben (1 Test, 2 Korrektur, 2 Sicherung).

## gleichungen.lgs2 (9 Lernziele, 45 Aufgaben)

md5 gleichungen.lgs2.json: `4b43429f870a99dbafe4888873dd5f3b`

| Etappe (Lernziel) | Kennungen | Rolle (Test / Korrektur / Sicherung) |
|---|---|---|
| pruefen | VT9-001 bis VT9-005 | 001 Test, 002 Korrektur, 003 Korrektur, 004 Sicherung, 005 Sicherung |
| grafisch | VT9-006 bis VT9-010 | 006 Test, 007 Korrektur, 008 Korrektur, 009 Sicherung, 010 Sicherung |
| einsetzen | VT9-011 bis VT9-015 | 011 Test, 012 Korrektur, 013 Korrektur, 014 Sicherung, 015 Sicherung |
| gleichsetzen | VT9-016 bis VT9-020 | 016 Test, 017 Korrektur, 018 Korrektur, 019 Sicherung, 020 Sicherung |
| addition | VT9-021 bis VT9-025 | 021 Test, 022 Korrektur, 023 Korrektur, 024 Sicherung, 025 Sicherung |
| verfahren | VT9-026 bis VT9-030 | 026 Test, 027 Korrektur, 028 Korrektur, 029 Sicherung, 030 Sicherung |
| loesbarkeit | VT9-031 bis VT9-035 | 031 Test, 032 Korrektur, 033 Korrektur, 034 Sicherung, 035 Sicherung |
| loesung_parameter | VT9-036 bis VT9-040 | 036 Test, 037 Korrektur, 038 Korrektur, 039 Sicherung, 040 Sicherung |
| sachaufgabe | VT9-041 bis VT9-045 | 041 Test, 042 Korrektur, 043 Korrektur, 044 Sicherung, 045 Sicherung |

## messen.kreisberechnung (6 Lernziele, 30 Aufgaben)

md5 messen.kreisberechnung.json: `c3e9e253cb59928c23c5c091ba1f116a`

| Etappe (Lernziel) | Kennungen | Rolle (Test / Korrektur / Sicherung) |
|---|---|---|
| umfang | VT9-046 bis VT9-050 | 046 Test, 047 Korrektur, 048 Korrektur, 049 Sicherung, 050 Sicherung |
| flaeche | VT9-051 bis VT9-055 | 051 Test, 052 Korrektur, 053 Korrektur, 054 Sicherung, 055 Sicherung |
| exakt | VT9-056 bis VT9-060 | 056 Test, 057 Korrektur, 058 Korrektur, 059 Sicherung, 060 Sicherung |
| verstehen | VT9-061 bis VT9-065 | 061 Test, 062 Korrektur, 063 Korrektur, 064 Sicherung, 065 Sicherung |
| sektor | VT9-066 bis VT9-070 | 066 Test, 067 Korrektur, 068 Korrektur, 069 Sicherung, 070 Sicherung |
| zusammengesetzt | VT9-071 bis VT9-075 | 071 Test, 072 Korrektur, 073 Korrektur, 074 Sicherung, 075 Sicherung |

## funktionen.gebrochen (5 Lernziele, 25 Aufgaben)

md5 funktionen.gebrochen.json: `46529f047d75abd51f458c49496023a7`

| Etappe (Lernziel) | Kennungen | Rolle (Test / Korrektur / Sicherung) |
|---|---|---|
| definitionsmenge | VT9-076 bis VT9-080 | 076 Test, 077 Korrektur, 078 Korrektur, 079 Sicherung, 080 Sicherung |
| asymptoten | VT9-081 bis VT9-085 | 081 Test, 082 Korrektur, 083 Korrektur, 084 Sicherung, 085 Sicherung |
| achsenpunkte | VT9-086 bis VT9-090 | 086 Test, 087 Korrektur, 088 Korrektur, 089 Sicherung, 090 Sicherung |
| parameter | VT9-091 bis VT9-095 | 091 Test, 092 Korrektur, 093 Korrektur, 094 Sicherung, 095 Sicherung |
| beurteilen | VT9-096 bis VT9-100 | 096 Test, 097 Korrektur, 098 Korrektur, 099 Sicherung, 100 Sicherung |

## Werkzeugänderung

- `tools/vtest_pruefen.py`: +2 Zeilen in `kontext()`. Einheiten ohne Eintrag in `inhalte/plan/rollend-einheiten.json` (hier funktionen.gebrochen) nehmen ihren Plan aus dem Feld `plan_zusatz` in `auswahl.json`. Bestehende Runden verhalten sich unverändert.

## Offene Zweifel

- funktionen.gebrochen hat keine id und keinen Plan-Eintrag; Runde 9 trägt sie über `plan_zusatz` (lgs2 id 22, Kreis id 29). Die Zuordnung zum Plan bitte prüfen.
- vtest_pruefen gibt 6 Hinweise (VT9-012, 017, 032, 077, 082): die Zeilen-Heuristik liest Ketten mit Variablen wie `x − 5 = 10` falsch; die Rechnungen stimmen im Zusammenhang (Gegenrechnung 0 Abweichungen).
- Die Blindpakete (blind/) sind noch nicht von fremden Lösern bearbeitet; Bilder sind dort als Text beschrieben.
- Rechnen mit π ≈ 3,14 steht in jeder Kreis-Aufgabe im Text; ob die Lernkarten das zuvor genauso einführen, sollte ein Mensch stichprobenartig prüfen.
- Die Aufgaben der Etappe beurteilen (VT9-096 bis 100) setzen voraus, dass die Lernkarten „Wert wird nie angenommen“ als Folge der Asymptote erklären; die Karte dazu ist nicht Wort für Wort gegengelesen.
