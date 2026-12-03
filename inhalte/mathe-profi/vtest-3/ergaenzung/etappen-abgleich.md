# Abgleich der Lernziele mit den Etappen der Datenbank

Quellen: `inhalte/themen/<thema>.json` (Feld `l` = Lernziel, Feld `t` = Teilfähigkeit der Aufgaben), `tools/vtest_sql.py`, `supabase/migrations/20261212_vtest_s.sql`.

## Was die Unterlagen sagen (Fakten)
- Die Aufgaben der Verstehens-Pakete werden über `a.variante_gruppe = Lernziel` zugeordnet. Die Auswahl im Test (`test_starten_intern`, `etappen_stand`) läuft je `lernziel` (variante_gruppe), nicht je Teilfähigkeit.
- Das Feld Teilfähigkeit (`t`) steht an jeder Aufgabe. Mehrere Lernziele teilen sich dieselbe Teilfähigkeit.
- `t` in den drei Themen, so wie in den Themendateien (Lernziel = Teilfähigkeit, sonst abweichend):

| Thema | Lernziel (Etappe) -> Teilfähigkeit | Verstehens-Aufgaben in anderen Runden (nach Lernziel) |
|---|---|---|
| gleichungen.formeln | ein_schritt, zwei_schritte, pruefen, einsetzen, geometrie (gleich) | ein_schritt, pruefen, geometrie (vtest-1b Welle 2) |
| zahlen.ganz | deuten -> verstehen; zahlengerade -> verstehen; ordnen -> ordnen; betrag -> ordnen; schriftlich_plus_minus -> schriftlich; addieren -> addieren; subtrahieren -> subtrahieren; umkehraufgabe -> gleichungen; ketten -> verbinden; sach -> verbinden; verstehen -> begruenden | zahlengerade, betrag, addieren, subtrahieren, ketten, verstehen (vtest-1a Welle 2) |
| zahlen.potenzen_basis | schreibweise -> begriff; berechnen -> berechnen; quadrat -> berechnen; vertauschen -> begriff; zehner -> zehner; negativ -> negativ; sach -> anwenden | schreibweise, quadrat, zehner, sach (vtest-1a Welle 1) |

## Ergebnis je Lernziel meiner Aufgaben
Die Fehlliste der Datenbank (nach Teilfähigkeit): formeln zwei_schritte, einsetzen; ganz gleichungen, schriftlich; potenzen negativ.

| Lernziel (meine Aufgaben) | Teilfähigkeit | Fehlt laut Datenbank? | Urteil |
|---|---|---|---|
| formeln / zwei_schritte | zwei_schritte | ja | neu nötig |
| formeln / einsetzen | einsetzen | ja | neu nötig |
| ganz / schriftlich_plus_minus | schriftlich | ja | neu nötig |
| ganz / umkehraufgabe | gleichungen | ja | neu nötig |
| potenzen / negativ | negativ | ja | neu nötig |
| ganz / deuten | verstehen | nein (zahlengerade hat dieselbe Teilfähigkeit) | unklar |
| ganz / ordnen | ordnen | nein (betrag hat dieselbe Teilfähigkeit) | unklar |
| ganz / sach | verbinden | nein (ketten hat dieselbe Teilfähigkeit) | unklar |
| potenzen / berechnen | berechnen | nein (quadrat hat dieselbe Teilfähigkeit) | unklar |
| potenzen / vertauschen | begriff | nein (schreibweise hat dieselbe Teilfähigkeit) | unklar |

Begründung "unklar": Nach den Quellen entscheidet die App je Lernziel (variante_gruppe). Dann hat jedes dieser fünf Lernziele noch keine Verstehens-Test-Aufgabe, und meine Aufgaben sind nötig. Wertet die Datenbank-Auswertung dagegen je Teilfähigkeit, wäre die Etappe schon versorgt, und diese 25 Aufgaben (deuten 5, ordnen 5, sach 5, berechnen 5, vertauschen 5) wären Vorrat.

## Frage an den Koordinator
Hat die Abfrage "72 Etappen in 18 Themen" nach `schule.aufgabe.teilfaehigkeit` oder nach `schule.aufgabe.variante_gruppe` gruppiert? Namen der Fehlliste (`gleichungen`, `schriftlich`) sind Teilfähigkeiten, keine Lernziel-Namen (`umkehraufgabe`, `schriftlich_plus_minus`). Bitte dieselbe Abfrage nach `variante_gruppe` mit den Namen deuten, ordnen, sach (zahlen.ganz) und berechnen, vertauschen (zahlen.potenzen_basis).
