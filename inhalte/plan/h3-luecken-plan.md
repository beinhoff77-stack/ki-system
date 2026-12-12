# Lücken nachholen aus den zehn Entwurfs-Einheiten (Plan)

Entscheidung: Die zehn Entwurfs-Einheiten (Realschule/IB) werden nicht freigegeben. Nur fehlende Inhalte kommen gezielt in bereits freigegebene Themen. Stand: 12.12., Datenbank nur gelesen.

Kennzeichnung: **belegt** = in Datenbank/Repo gelesen; **abgeleitet** = aus Belegtem geschlossen; **unsicher** = nicht geprüft.

## Grundlagen (belegt)
- Alle 15 Entwurfs-Etappen haben freigegebene Übungsaufgaben, die die Hausregel erfüllen (Stufe 1 mindestens 4 aus 2 Typen, Stufe 2 mindestens 6 aus 3, Stufe 3 mindestens 8 aus 4). Zahlen je Etappe siehe Tabelle.
- Die Entwurfs-Aufgaben haben keine Fehlbilder, keine Regelzuordnung und keine Voraussetzungen je Etappe. Das fehlt in allen Paketen und muss einmalig bewusst nachgezogen oder als Lücke akzeptiert werden.
- Lehrplan (Repo `inhalte/recherche/lehrplan-2026-12`): Für "Verhältnis aufteilen", Folgen, Zinseszins, bedingte Wahrscheinlichkeit gibt es in den Punktelisten Realschule/Gymnasium keinen Beleg. Klassenstufe der Entwürfe: IB MYP 2 = ungefähr Klasse 7 (abgeleitet, nicht belegt). Wo die Spalte "Klasse" "ungeklärt" sagt, ist das ehrlich so.
- Neue Etappen kommen als Vertiefung, nicht als Pflicht (sonst ändern sich Pflichtlisten bestehender Kinder).

## Lückentabelle
Spalten: Etappe (Entwurfs-Einheit) | Ziel (Einheit-Id) | Übungen frei S1/S2/S3 | Klasse | Wirkung auf Kinder | Tranche

| Etappe | Zielthema | S1/S2/S3 | Klasse | Kinder | Tr. |
|---|---|---|---|---|---|
| verhaeltnisse/aufteilen (79), FEHLT ganz | bruch.brueche (9) hinter `gleichwertig`; Alternative groessen.proportional (67) | 4/9/9 (+Bonus, Test, Korrektur, Sicherung = 34 frei) | ungeklärt (kein Lehrplanbeleg) | Kein Kind hat 9 oder 67 begonnen: keine Wirkung | 1 |
| verhaeltnisse/einheitsrate (79) | groessen.proportional (67), hinter `verhaeltnis` | 9/6/10 | ungeklärt | Einheit 67 unberührt | 2 |
| transformation/strecken (73) | funktionen.quadratisch (19) | 4/6/8 | ungeklärt | Einheit 19 unberührt | 2 |
| folgen/explizit (84) | funktionen.reihen (85) | 7/9/8 | ungeklärt | Einheit 85 unberührt | 3 |
| folgen/erkennen (84) | funktionen.reihen (85) | 4/6/9 | ungeklärt | wie oben | 3 |
| vektoren/eigenschaften (69) | abbildungen.kongruenz (54) | 9/6/8 | ungeklärt | Einheit 54 unberührt | 3 |
| umkehr/werte (77) | funktionen.potenz (18) oder grundbegriffe (16) | 4/10/8 | ungeklärt | unberührt | 4 |
| umkehr/exp_log (77) | funktionen.exponential_log (60) | 7/9/8 | ungeklärt | unberührt | 4 |
| scharen/parallelenschar (71) | funktionen.linear (17) | 6/7/8 | ungeklärt | unberührt | 4 |
| scharen/sachaufgabe (71) | funktionen.linear (17) | 7/10/9 | ungeklärt | unberührt | 4 |
| bedingt/verstehen (82) | stochastik.verknuepft (33) | 7/6/8 | ungeklärt | unberührt | 4 |
| reinquadratisch/klammer (74) | gleichungen.quadratisch (25) | 6/6/8 | ungeklärt | unberührt | 4 |
| reinquadratisch/gerundet (74) | gleichungen.quadratisch (25) | 4/7/8 | ungeklärt | unberührt | 4 |
| zinseszins/jahr (89) | finanzen.zinsen (2) | 5/6/8 | ungeklärt | **Kind 2 hat Einheit 2 gelandet (8 Karten)**: neue Etappe verändert seinen Weg | 5 |
| zinseszins/rueck (89) | finanzen.zinsen (2) oder bruch.prozent_grundwert (55) | 4/6/8 | ungeklärt | **Kind 2 hat Einheit 2 und 55 gelandet** | 5 |

Belegt: Übungszahlen (Datenbankabfrage), Kinderlage (karte_stand je Einheit; Kind 1 hat keine der Zieleinheiten, Kind 2 nur 2 und 55). Abgeleitet: Zielthema je Etappe aus der "wo"-Spalte des Abgleichs vom 5.12.; Tranchenreihenfolge.

## Kritische Prüfung "teilweise" Lücken (Streichkandidaten)
Methode: Stichwortabfrage (grob, nur Hinweis) auf freigegebene Aufgaben der Zielthemen gegen Entwurfs-Etappen. Ergebnis, unsicher, weil Stichworte keine inhaltliche Prüfung ersetzen:
- Wahrscheinlich keine echte Lücke: `parallelenschar`/`sachaufgabe` (funktionen.linear hat viele Treffer auf "Schar"/"Parameter"), `werte` (viele Treffer auf Funktionswerte/Umkehr), `jahr` (36 Treffer Zinseszins in vier Zielthemen). Vorschlag: vor dem Bau je eine Stichprobe von 10 Zielaufgaben lesen. Nicht gestrichen, bis das erfolgt ist.
- Wahrscheinlich echte Lücke: `gerundet` (0 Treffer im Ziel), `explizit`, `erkennen`, `eigenschaften` (0 Treffer in Einheit 54), `strecken` (wenige Treffer).
- Unklar: `einheitsrate` (28 Treffer, aber Stichwörter breit), `klammer`, `exp_log`, `verstehen`, `rueck`.
Gestrichen wird erst nach Lesen der Zielaufgaben. Kein Eintrag wird hier ohne Beleg gestrichen.

## Tranchen
1. **aufteilen** (fehlende Etappe nach bruch.brueche, Pflicht, mit Fehlbildern und Regel; fertig als Paket, noch nicht eingespielt: `inhalte/plan/h3-luecken-t1.md`).
2. einheitsrate, strecken: Zieleinheiten unberührt, mittlerer Aufwand, Lücke vermutlich echt.
3. folgen (2 Etappen), vektoren/eigenschaften: eindeutig echte Lücken, noch kein Kind betroffen.
4. Umkehr, Scharen, bedingt, reinquadratisch: erst nach Stichprobenprüfung der "wahrscheinlich keine Lücke"-Fälle.
5. zinseszins (2 Etappen): zuletzt, weil Kind 2 die Zielthemen schon gelandet hat. Neue Etappe in gelandetem Thema verändert seinen Weg (neue Vertiefungskarte, Landkarte). Nur mit ausdrücklicher Entscheidung.

Für neue Übungen mit frühem Platz gelten die Blöcke -52000 (Stufe 1) und -53000 (Stufe 3) anderer Pakete. Tranche 1 verwendet die Plätze der Entwurfs-Aufgaben (37 bis 387) und kollidiert damit nicht. Spätere Pakete müssen die Plätze 37 bis 387 in Einheit 9 für `aufteilen` als belegt behandeln.

Stand Tranche 1 (13.12., nach Gegenprüfung): atomare Einspielung in fünf Paketen (auf_a, auf_b, auf_c, rf, etappe), Details und Tests in `h3-luecken-t1.md`. Flugtest der Einheit 9 geht von 14 auf 15 Fragen (nicht 12 auf 13). Die Plätze 379 bis 387 sind in Einheit 9 auch von neun Aufgaben der variante_gruppe anteil_bestimmen belegt (unschädlich).
