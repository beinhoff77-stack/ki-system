# Entwurfsflüge: Prüfung nach dem neuen Prüfverfahren

Stand: Commit 8a99deb6 (Worktree helfer-entwurf-pruefung), 2026-12-05. Geprüft: 10 Themen, 57 Etappen, 2156 Aufgaben (Datei inhalte/themen/*.json). Es wurde keine Aufgabe und kein App-Code geändert.

## Zusammenfassung

1. Technikprüfung: 0 FEHLER in allen 10 Themen. 17 Lesefälle, davon 16 Fehlalarme; echt ist nur groessen.verhaeltnisse#52 (Tipp verweist auf ein Bild, das fehlt).
2. Wirklich gelesen (Kinderansicht plus Blindlösung): 551 Aufgaben = alle Aufgaben der 19 Vorrang-Etappen (485) plus 49 Tests der übrigen Etappen und 17 Lesefälle (Überschneidungen abgezogen: 551 verschiedene Schlüssel). Weitere 298 Geschwister wurden nur über ihre Vorlage mitgeprüft, nicht einzeln gelesen. Rund 1400 Aufgaben wurden nicht gelesen.
3. Blindlösung: 485/485 (Vorrang) und 49/49 (Tests) stimmen mit dem Soll überein, keine ungeklärte Abweichung.
4. KRITISCH: mengen.grundbegriffe#140 (venn, Test): die Beschriftung „33 Jugendliche“ im Venn-Bild verrät die Antwort (Vorgabe A.1/B.10/B.13). Dasselbe Muster in #117, #141, #142, #147, #148 (nur per Datenprüfung gefunden, nicht einzeln gelesen).
5. Sperrung von #140 allein reicht nicht: venn hat nur diesen einen Test, Etappe würde unvollständig. Venn ist nicht freigabefähig, bis ein Ersatz-Test da ist.
6. NORMAL: bedingt/baum (#77, #81, #82, #86, #92 Test, #93, #95) verlangt Pfadsumme und Gegenereignis, die in der Erklärung nicht stehen (nur in stochastik.mehrstufig). Entscheidung nötig: Erklärung ergänzen oder Voraussetzung im Plan festlegen.
7. NORMAL, mehrdeutig: umkehr#162 und #188 („ˣ⁻¹“), umkehr#172 (zwei vertretbare Optionen), transformation#185 (Fläche oder Umfang), transformation#155 (Tipp nennt Spiegeln), reinquadratisch#156 (künstliches Eingabeformat), zinseszins#160 (1,601 gegen 1,60 knapp), verhaeltnisse#52 (Bild fehlt).
8. Stufe zu hoch (Stufe 3 statt 2): umkehr#186, #170; transformation#3, #10, #12, #22; reinquadratisch#46, #72, #197; mengen#91, #110.
9. „Nicht freigegeben“ = 245 überzählige Übungen ohne Typ `g` in diesen 10 Themen (rund 17 % von 1472 Übungen); sie sperren den Haupt-Chat. Nach der Sperrung bleibt jede Etappe über der Mindestzahl, nur venn kippt durch #140.
10. Freigabefähig sind alle gelesenen Etappen außer venn (nicht) und baum (nur mit Entscheidung zur Pfadsumme). Für die 38 nicht vorrangigen Etappen gilt das nur für die gelesenen Teile (Tests, Lesefälle, Technik).

## Etappen im Überblick

Spalten: Aufgaben gesamt/freigegeben; Übungen je Stufe freigegeben/alle; Test/Korrektur/Sicherung; Lesetiefe; Urteil. Die Mängel stehen darunter.

| Thema/Etappe | ges/frei | Stufe 1 | Stufe 2 | Stufe 3 | T/K/S | gelesen | Urteil |
|---|---|---|---|---|---|---|---|
| gleichungen.reinquadratisch/schaetzen | 39/32 | 6/10 | 6/8 | 8/9 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| gleichungen.reinquadratisch/grundform | 41/33 | 7/11 | 6/10 | 8/8 | 1/3/6 | Vorrang, voll | nach Sperrung/Korrektur einzelner Aufgaben freigabefähig: #46, #72 |
| gleichungen.reinquadratisch/umformen | 42/36 | 6/10 | 10/12 | 8/8 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| gleichungen.reinquadratisch/gerundet | 39/31 | 4/8 | 7/9 | 8/10 | 1/3/6 | Vorrang, voll | nach Sperrung/Korrektur einzelner Aufgaben freigabefähig: #156 |
| gleichungen.reinquadratisch/klammer | 40/32 | 6/10 | 6/10 | 8/8 | 1/3/6 | Vorrang, voll | nach Sperrung/Korrektur einzelner Aufgaben freigabefähig: #197 |
| gleichungen.reinquadratisch/sachaufgabe | 38/34 | 5/8 | 7/8 | 10/10 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| groessen.verhaeltnisse/kuerzen | 38/35 | 6/7 | 9/10 | 8/9 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| groessen.verhaeltnisse/gleichwertig | 39/32 | 6/9 | 6/10 | 8/8 | 1/3/6 | nur Tests + Lesefälle | nach Sperrung/Korrektur einzelner Aufgaben freigabefähig: #52 |
| groessen.verhaeltnisse/aufteilen | 39/34 | 4/8 | 9/9 | 9/10 | 1/3/6 | Vorrang, voll | freigabefähig |
| groessen.verhaeltnisse/proportion | 36/34 | 4/6 | 10/10 | 8/8 | 1/3/6 | Vorrang, voll | freigabefähig |
| groessen.verhaeltnisse/einheitsrate | 38/37 | 9/9 | 6/7 | 10/10 | 1/3/6 | Vorrang, voll | freigabefähig |
| groessen.verhaeltnisse/aenderung | 40/33 | 5/7 | 8/13 | 8/8 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| funktionen.transformation/nach_oben | 37/35 | 5/6 | 9/9 | 9/10 | 1/3/6 | Vorrang, voll | nach Sperrung/Korrektur einzelner Aufgaben freigabefähig: #3, #10, #12, #22 |
| funktionen.transformation/nach_rechts | 38/36 | 9/9 | 7/8 | 8/9 | 1/3/6 | Vorrang, voll | freigabefähig |
| funktionen.transformation/strecken | 38/30 | 4/8 | 6/8 | 8/10 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| funktionen.transformation/spiegeln | 36/34 | 5/7 | 9/9 | 8/8 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| funktionen.transformation/kombiniert | 37/36 | 6/7 | 10/10 | 8/8 | 1/3/6 | Vorrang, voll | nach Sperrung/Korrektur einzelner Aufgaben freigabefähig: #185, #155 |
| funktionen.transformation/punkte | 36/33 | 6/7 | 7/9 | 8/8 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| funktionen.folgen/explizit | 37/36 | 7/7 | 9/10 | 8/8 | 1/3/6 | Vorrang, voll | freigabefähig |
| funktionen.folgen/rekursiv | 36/36 | 7/7 | 9/9 | 8/8 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| funktionen.folgen/arithmetisch | 36/34 | 4/6 | 10/10 | 8/8 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| funktionen.folgen/geometrisch | 35/34 | 6/6 | 7/8 | 9/9 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| funktionen.folgen/erkennen | 38/31 | 4/6 | 6/11 | 9/9 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| abbildungen.vektoren/vektor_bestimmen | 37/31 | 4/8 | 7/9 | 8/8 | 1/3/6 | Vorrang, voll | freigabefähig |
| abbildungen.vektoren/bildpunkt | 42/30 | 4/8 | 6/12 | 8/10 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| abbildungen.vektoren/gegenvektor | 40/31 | 4/8 | 7/12 | 8/8 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| abbildungen.vektoren/addition | 39/30 | 4/8 | 6/10 | 8/9 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| abbildungen.vektoren/punkt_berechnen | 39/31 | 4/8 | 7/11 | 8/8 | 1/3/6 | Vorrang, voll | freigabefähig |
| abbildungen.vektoren/eigenschaften | 38/35 | 9/10 | 6/8 | 8/8 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| finanzen.zinseszins/jahr | 38/31 | 5/7 | 6/9 | 8/10 | 1/3/6 | Vorrang, voll | freigabefähig |
| finanzen.zinseszins/faktor | 38/30 | 4/8 | 6/8 | 8/10 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| finanzen.zinseszins/formel | 40/30 | 4/8 | 6/8 | 8/12 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| finanzen.zinseszins/rueck | 38/30 | 4/8 | 6/8 | 8/10 | 1/3/6 | Vorrang, voll | freigabefähig |
| finanzen.zinseszins/vergleich | 35/30 | 4/6 | 6/8 | 8/9 | 1/3/6 | Vorrang, voll | nach Sperrung/Korrektur einzelner Aufgaben freigabefähig: #160 |
| funktionen.umkehr/umkehrbar | 36/34 | 7/7 | 7/9 | 8/8 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| funktionen.umkehr/werte | 40/34 | 4/8 | 10/11 | 8/9 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| funktionen.umkehr/linear | 40/35 | 9/9 | 6/11 | 8/8 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| funktionen.umkehr/quadratisch | 35/32 | 4/7 | 8/8 | 8/8 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| funktionen.umkehr/exp_log | 38/36 | 7/7 | 9/10 | 8/9 | 1/3/6 | Vorrang, voll | nach Sperrung/Korrektur einzelner Aufgaben freigabefähig: #162, #188, #172, #186, #170 |
| funktionen.umkehr/spiegeln | 38/31 | 4/8 | 7/8 | 8/10 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| funktionen.scharen/einsetzen | 39/35 | 6/8 | 9/11 | 8/8 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| funktionen.scharen/parallelenschar | 37/33 | 6/7 | 7/9 | 8/9 | 1/3/6 | Vorrang, voll | freigabefähig |
| funktionen.scharen/bueschel | 36/34 | 6/7 | 7/7 | 9/10 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| funktionen.scharen/wirkung | 36/35 | 7/8 | 8/8 | 8/8 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| funktionen.scharen/loesung_parameter | 37/33 | 4/8 | 8/8 | 9/9 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| funktionen.scharen/sachaufgabe | 39/38 | 7/7 | 10/11 | 9/9 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| stochastik.bedingt/tafel | 36/34 | 6/7 | 8/8 | 8/9 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| stochastik.bedingt/formel | 36/30 | 4/8 | 6/8 | 8/8 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| stochastik.bedingt/baum | 35/34 | 7/7 | 7/7 | 8/9 | 1/3/6 | Vorrang, voll | freigabefähig unter Vorbehalt (Pfadsumme/Gegenereignis ungelehrt, #77 #81 #82 #86 #92 #93 #95) |
| stochastik.bedingt/unabhaengig | 36/31 | 4/7 | 7/8 | 8/9 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| stochastik.bedingt/rueckschluss | 35/35 | 8/8 | 6/6 | 9/9 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| stochastik.bedingt/verstehen | 36/33 | 7/7 | 6/7 | 8/10 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| mengen.grundbegriffe/elemente | 38/36 | 8/8 | 8/10 | 8/8 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| mengen.grundbegriffe/schnitt | 38/38 | 7/7 | 11/11 | 8/8 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |
| mengen.grundbegriffe/vereinigung | 40/40 | 7/7 | 13/13 | 8/8 | 1/3/6 | nur Tests + Lesefälle | nach Sperrung/Korrektur einzelner Aufgaben freigabefähig: #91, #110 |
| mengen.grundbegriffe/venn | 40/40 | 7/7 | 13/13 | 8/8 | 1/3/6 | nur Tests + Lesefälle | nicht freigabefähig (Test #140 verrät die Lösung; Sperren lässt keinen Test übrig) |
| mengen.grundbegriffe/verstehen | 38/33 | 5/7 | 6/9 | 10/10 | 1/3/6 | nur Tests + Lesefälle | freigabefähig |

Technik je Etappe: keine FEHLER; je Etappe gezählte HINWEISE (Warnungen zu Ziffernmustern) und LESEFÄLLE stehen in inhalte/aufgabenpruefung/erzeugt/technik.jsonl und wurden hier nicht einzeln ausgewertet; die 17 Lesefälle sind entschieden (siehe oben).

## Mängel mit Schlüssel

Kritisch:
- T:mengen.grundbegriffe#140 (venn, Test): Beschriftung „33 Jugendliche“ gibt die Lösung vor. Vorschlag: Beschriftung ohne Zahl oder Frage ändern.
- T:mengen.grundbegriffe#117, #141, #142, #147, #148: gleiches Muster, nur über Daten festgestellt (nicht gelesen), vorsorglich ebenfalls ersetzen oder sperren.

Normal:
- stochastik.bedingt#77, #81, #86, #92 (Test), #93, #95: Pfadsumme nicht erklärt. #82: „Gegenereignis“ nicht erklärt.
- funktionen.umkehr#162, #188: Exponent „ˣ⁻¹“ mehrdeutig, mit Klammern schreiben. #172: zwei Optionen vertretbar. #186, #170: Stufe zu hoch.
- funktionen.transformation#185: Fläche oder Umfang unklar. #155: Tipp passt nicht. #3, #10, #12, #22: Stufe zu hoch.
- gleichungen.reinquadratisch#156: Eingabeformat künstlich. #46, #72, #197: Stufe zu hoch. Außerdem sechs fast gleiche Aufgaben „Anzahl Lösungen x² = −N“ in grundform (Variation gering).
- finanzen.zinseszins#160: Abstand 1,601 zu 1,60 beim Runden kaum sichtbar.
- groessen.verhaeltnisse#52: Text und Tipp verweisen auf ein nicht vorhandenes Bild.
- mengen.grundbegriffe#91, #110: Stufe zu hoch.
- Kosmetik: Beschriftungen überlappen in einigen Grafiken.

Die Lesungen liegen in inhalte/aufgabenpruefung/lesung/<thema>.json und sind in pruefstand.jsonl importiert (849 neue Einträge). Die Blindlösung ist dort nicht als eigene Prüfart geführt (Konvention: nur kinderansicht über die Lesung).

## Warum Aufgaben „nicht freigegeben“ sind

In den Dateien gibt es keine Markierung. „Nicht freigegeben“ bedeutet: überzählige Übungen ohne Typ `g` (sperren den Haupt-Chat, DB-Feld freigegeben=false). In den 10 Themen sind das 245 Übungen. Abgeglichen mit den Postfach-Listen: 7 Themen genau, bedingt 17 und folgen 11 laut stufen-rsib-2.md. Wirkung auf die Vollständigkeit (Kennzahlen mit --sperren): alle Etappen bleiben vollständig, außer venn, wenn #140 dazu gesperrt wird (dann kein Test mehr). Mindestzahl AUFTRAEGE.md (Stufe 1 ≥4 aus 2 Typen, Stufe 2 ≥6 aus 3, Stufe 3 ≥8 aus 4) ist in der Tabelle je Etappe erfüllt (Anzahl, nicht die Typenzahl je Stufe einzeln nachgezählt).

## Gesichert, Annahme, nicht geprüft

Gesichert (selbst nachgeprüft):
- Technikprüfung ohne FEHLER; Registerlauf über alle 2156 Aufgaben.
- 551 Aufgaben in der Kinderansicht gelesen, blind gelöst und mit dem Soll verglichen; Stufe, Lernziel, Sprache, Tipp und Lösungsweg je Vorrang-Etappe beurteilt.
- Mängelliste oben.

Annahme:
- Die 298 Geschwister einer Vorlage sind in Text und Aufbau gleichartig wie die gelesene Vorlage. Das stimmt für #117, #141, #142, #147, #148 (gleiches Muster), also kann es auch bei anderen Geschwistern Mängel geben, die nur die gelesene Vorlage verraten hätte.
- Die 245 überzähligen Übungen entsprechen dem Freigabestatus in der Datenbank; der Live-Status wurde nicht abgefragt (keine DB-Werkzeuge).
- Etappe baum: Ob die Pfadsumme Voraussetzung sein darf, ist eine Planentscheidung, keine Tatsache.

Nicht geprüft:
- Rund 1400 Aufgaben der 38 Nicht-Vorrang-Etappen (nur Tests, Lesefälle und Technik).
- Live-Freigabestatus in der Datenbank.
- Die „kategorie“-Buchstaben der Lesungen sind nirgends dokumentiert; ich habe sie nach Gebrauch in vorhandenen Lesungen gesetzt.
- Die Themen sind laut Stand „aufgelöst“ (klasse {}); die Lernkarten liegen in den Zielthemen. Ob diese Entwurfsflüge eigenständig freigegeben werden, entscheidet der Haupt-Chat.
