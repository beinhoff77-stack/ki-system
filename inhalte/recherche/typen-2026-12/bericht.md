# Bericht: Denk-Art (`g`) für Aufgaben ohne Art – Zuordnungsvorschlag

Stand: 2026-12-01. Nur Repo `/home/claude/ki-system` gelesen, nichts im Repo verändert, keine Datenbank, keine Council-/Konten-Werkzeuge.
Ergebnisdateien in `/home/claude/arbeit/typen/`: `zuordnung.csv` (7 110 Zeilen), `zuordnung_ueberzaehlig.csv` (3 062 Zeilen, nur Regeln), `bericht.md`,
dazu `zaehlung_je_thema.csv`, `schieflagen_lernkarten.csv`, `auswertung_tabellen.md` und die Skripte (Abschnitt 9).

## 1. Wo die Aufgaben liegen, Felder, Abgleich mit der Datenbank (Fakten)

- Aufgaben stehen je Thema in `inhalte/themen/<thema>.json`, Liste `aufgaben[]` (97 Dateien, 26 458 Aufgaben); Lernkarten in `inhalt.etappen`.
  Felder: `l` Lernkarte, `t` Teilfähigkeit, `p` Pool (`uebung`/`test`/`korrektur`/`sicherung`/`bonus`), `s` Stufe, `g` Art, `y` Antworttyp, `f` Frage, `o` Lösung, `w` Weg, `h` Tipp (`inhalte/README.md`, Tabelle „Aufgabe“, Z. 47–60).
- Eindeutige Kennung: `T:<thema>#<Index in aufgaben[], 0-basiert>` (so auch im Register `tools/aufgaben_register.py`); weitere Quellen: `B:` Berichtigung, `X:<Expedition>:<Teil>` (inhalte/expeditionen/*.json, Teile a–e), `R:`/`V:` Vorrat/Verstehens-Tests.
  Das Register zählt 29 904 Aufgaben (thema 26 458, rollend 2 488, vtest 645, berichtigung 197, expedition 90, paket 13, fachwoerter 13); freigegeben laut Datei: 29 050 (209 „nein_ersetzt“, 645 vtest „verstehensmodus“).
- **Abgleich mit der Datenbank (Auftrag: rund 7 105):** Im Repo haben freigegebene Aufgaben ohne `g`: **10 046** (Stufe 1: 1 343 · Stufe 2: 8 345 · Stufe 3: 268 · ohne Stufe: 90 Expedition). Das passt nicht zu 7 105 – die Differenz erklärt sich so:
  - **2 936 davon sind „überzählige“ Übungen** (Pool `uebung`, ohne `g`: Stufe 1 = 1 343, Stufe 2 = 1 325, Stufe 3 = 268). Laut `inhalte/AUFTRAEGE.md` (Z. 1465: überzählige Übungen werden gemeldet, „der Haupt-Chat sperrt sie“; Z. 1478: „‚überzählig‘ sperren“; Z. 1636: sie „verlieren ihr `g`“) und `inhalte/postfach/stufen-kl6.md` (Z. 61, 65: „Typen vergeben: alle nicht überzähligen Übungen“) sind das genau die Aufgaben, die der Haupt-Chat sperrt; sie zählen in der Datenbank nicht als „freigegeben“.
    Das erklärt auch, warum in der Datenbank „alle anderen Aufgaben eine Art tragen“: in der Datei haben **alle** Übungen mit Freigabe eine Art.
  - **Übrig: 7 020 Aufgaben Stufe 2 in den Pools Test/Korrektur/Sicherung** (Sicherung 4 250, Korrektur 2 095, Test 675; darunter 65 Berichtigungs-Aufgaben `B:`: 39/24/2) – das sind die „7 015 Stufe 2 ohne Art“ der Datenbank. **Abweichung 5** (7 020 im Repo gegen 7 015 in der Datenbank): Ursache nicht feststellbar ohne Datenbank (vermutlich live gesperrt/ersetzt; `inhalte/aufgabenpruefung/freigabe-stand.json` liegt im Repo nicht vor).
  - **90 Expeditions-Aufgaben** ohne Stufe: stimmt genau.
  - Annahme (nicht prüfbar): Die 2 936 überzähligen Übungen sind live gesperrt. Falls nicht, brauchen auch sie eine Art; dafür gibt es `zuordnung_ueberzaehlig.csv` (nur Regeln, nicht gelesen).
  - Nicht in der Zählung: 126 vtest-Aufgaben ohne `g` (Freigabe „verstehensmodus“); sie stehen nur in `zuordnung_ueberzaehlig.csv` (nur Regeln). Als „nein_ersetzt“ markierte Aufgaben sind nirgends erfasst.
- Ursache der Stufe-2-Häufung: Die Pools Test/Korrektur/Sicherung sind laut README (Z. 27: „ohne Tipp, Stufe 2“) **per Pool-Regel** auf Stufe 2 gesetzt, unabhängig vom Inhalt. Die Art-Vergabe (Bau-Auftrag F) hat nur die Übungen erfasst.
- Zahl je Stufe/Thema mit und ohne Art: `zaehlung_je_thema.csv` (97 Themen; Spalten S1/S2/S3 mit Art, ohne Art als Übung = überzählig, ohne Art in Test/Korrektur/Sicherung).

## 2. Definitionen der Arten (mit Fundstelle)

Quelle: `inhalte/README.md`, Abschnitt „Stufen und Aufgabentypen (Bau-Auftrag F, 17.11.)“ (Z. 75–103); bestätigt im Kommentar von `supabase/migrations/20261118_w150_f_stufen_typ_bonus.sql` (Z. 20) und durch die Prüfregeln in `tools/inhalt_pruefen.py`.
Grundsatz (README Z. 77): „Die Stufe folgt aus dem Typ, nicht aus der Größe der Zahlen.“ Die Art legt also die Stufe fest (Art × Stufe ist eine Blockmatrix).

| Stufe | Art | Was die Aufgabe verlangt (README) |
|---|---|---|
| 1 | direkt | wie das Beispiel der Lernkarte, andere Zahlen |
| 1 | erkennen | zuordnen, ablesen, benennen |
| 2 | mehrschritt | zwei bis drei Rechenschritte |
| 2 | einkleidung | Sachsituation, die direkt auf die Rechnung führt |
| 2 | umkehr | eine andere Größe ist gesucht als im Beispiel |
| 2 | darstellung | Wechsel zwischen Tabelle, Bild und Term |
| 3 | rueckwaerts | vom Ergebnis über mehrere Schritte zur Ausgangsgröße |
| 3 | verknuepfen | braucht früheren Stoff dazu |
| 3 | begruenden | Aussage prüfen, Gegenbeispiel finden |
| 3 | fehler | Fehler in einer Rechnung finden und deuten |
| 3 | transfer | ungewohnte Einkleidung, Modell selbst aufstellen |
| 3 | parameter | Variable statt Zahl („für welche a …“) |
| 3 | pruefung | Aufbau wie eine echte Prüfungs-/Schulaufgabe |
| Bonus | knobel | Wettbewerbsniveau; nur Pool `bonus`, Stufe 3 |

Weitere Regeln dort: Typ muss zur Stufe passen; je Lernkarte mindestens 2/3/4 Typen auf Stufe 1/2/3 (nur wenn **alle** Übungen ein `g` haben).
Die Definitionen in `inhalte/mathe-profi/` und `inhalte/postfach/stufen-kl*.md` enthalten keine abweichende Fassung; `postfach/stufen-kl6.md` (und die Generatoren `inhalte/generatoren/_stufen_kl*.py`) wenden dieselben Definitionen mit einer groben Textregel an (`vorschlag()` in `_stufen_kl6.py`).
**Beobachtung zur Anwendung:** Die bestehende Vergabe ist locker – z. B. steht „Schreibe 0,976 in Prozent“ als `mehrschritt`, „Wie viel Prozent sind 49/50?“ ebenfalls; derselbe Satzbau trägt in einer Lernkarte teils verschiedene Arten (Übereinstimmung bei identischem Satzbau nur ca. 82 %, gemessen an den Übungen mit Art). Ich habe nach den **Definitionen** entschieden und die bestehende Vergabe nur als Hinweis genutzt.

## 3. Verfahren (nachvollziehbar, alles Lesen)

1. `lade.py` / `daten_dump.py` laden das Register des Repos (nur Lesen, `tools/aufgaben_register.py` wird als Modul geladen, nichts geschrieben).
2. `regeln.py` (Textmerkmale) + `zuordnen.py` ordnen jede Aufgabe ohne Art ein und protokollieren die Regel:
   - `R-D…` darstellung (Bild/Tabelle/Graph lesen oder zuordnen; Umschreiben Bruch/Dezimal/Prozent/Potenz/Term/Zahlsystem; Zahlenstrahl)
   - `R-U…` umkehr (gesuchte Größe liegt rückwärts: Zinssatz, Kapital, ursprünglicher Preis, „fehlender Wert aus Mittelwert“ …; schwache Hinweise → unsicher)
   - `R-E…` einkleidung (Sachtext; nie allein „sicher“, siehe Fehlerquote), `R-M…` mehrschritt (Rechenanweisung mit ≥ 2 Operationen, „danach/zuerst“, Rest)
   - `V-S2` Vorlage: gleicher Satzbau (Jaccard ≥ 0,85, Zahlen maskiert) wie eine Aufgabe **derselben Lernkarte** mit Art auf Stufe 2; „stark“ (= sicher) nur bei ≥ 3 übereinstimmenden Nachbarn mit Ähnlichkeit ≥ 0,95.
   - Hinweis „Stufe fraglich“: `V-S1`/`V-S3` (Satzbau wie typisierte Stufe-1- bzw. Stufe-3-Aufgabe derselben Lernkarte), `R-X`/Formmuster (kurze Einschritt-Anweisung ohne Sachbezug: „Berechne …“, „Runde …“, „Rechne um …“), Stufe-3-Muster („Stimmt die Aussage?“, „Wo steckt der Fehler“, „Für welche k …“).
   - Bei „Stufe fraglich“ steht in `art_vorgeschlagen` die am besten passende **Stufe-2-Art**, in `art_falls_umgestuft` die Art, die bei Umstufung passt (direkt/erkennen bzw. die Stufe-3-Art).
3. **Gelesen:** Aufgaben mit gleichem Satzbau (gleiche Lernkarte, gleicher Antworttyp, Jaccard ≥ 0,7) bilden Gruppen; ich habe **850 Gruppen** (größte zuerst) über je einen Vertreter selbst gelesen und die Art/den Hinweis für die ganze Gruppe festgelegt (`gelesen1…6.json`; Spalte `regel_oder_gelesen = gelesen`; 4 626 Aufgaben, die übrigen Gruppenmitglieder habe ich nicht einzeln angesehen). Dazu **alle 90 Expeditions-Aufgaben einzeln** (`expedition_gelesen.py`).
   Dabei habe ich bei 189 Gruppen den Regelvorschlag geändert (vor allem umkehr→mehrschritt, einkleidung→mehrschritt/umkehr, Einzelhinweise).
4. Alles übrige bleibt Regel + „unsicher“ (1 384 Aufgaben, überwiegend kleine Gruppen von 1–2 Aufgaben).

## 4. Matrizen Art × Stufe

Stufe = bisherige Stufe `s` im Repo (Expedition: „ohne“). Da die Art die Stufe festlegt, ist die Matrix blockweise gefüllt; die Zeile „OHNE ART“ ist der Rest.

### 4.1 VORHER (nur Repo; freigegeben laut Register, alle Quellen, ohne vtest)

| Art | 1 | 2 | 3 | ohne | Summe |
|---|---|---|---|---|---|
| direkt | 2829 | 0 | 0 | 0 | 2829 |
| erkennen | 1533 | 0 | 0 | 0 | 1533 |
| mehrschritt | 0 | 3111 | 0 | 0 | 3111 |
| einkleidung | 0 | 1455 | 0 | 0 | 1455 |
| umkehr | 0 | 1177 | 0 | 0 | 1177 |
| darstellung | 0 | 942 | 0 | 0 | 942 |
| knobel | 0 | 0 | 1339 | 0 | 1339 |
| transfer | 0 | 0 | 1219 | 0 | 1219 |
| verknuepfen | 0 | 0 | 1226 | 0 | 1226 |
| fehler | 0 | 0 | 1165 | 0 | 1165 |
| begruenden | 0 | 0 | 966 | 0 | 966 |
| rueckwaerts | 0 | 0 | 857 | 0 | 857 |
| pruefung | 0 | 0 | 617 | 0 | 617 |
| parameter | 0 | 0 | 568 | 0 | 568 |
| OHNE ART | 1343 | 8345 | 268 | 90 | 10046 |
| **Summe** | 5705 | 15030 | 8225 | 90 | 29050 |

### 4.2 NACHHER (mit Zuordnung der 7 110 Aufgaben; die 2 936 überzähligen Übungen bleiben „OHNE ART“)

| Art | 1 | 2 | 3 | ohne | Summe |
|---|---|---|---|---|---|
| direkt | 2829 | 0 | 0 | 0 | 2829 |
| erkennen | 1533 | 0 | 0 | 0 | 1533 |
| mehrschritt | 0 | 7822 | 0 | 17 | 7839 |
| einkleidung | 0 | 2127 | 0 | 24 | 2151 |
| umkehr | 0 | 1761 | 0 | 11 | 1772 |
| darstellung | 0 | 1995 | 0 | 14 | 2009 |
| knobel | 0 | 0 | 1339 | 0 | 1339 |
| transfer | 0 | 0 | 1219 | 16 | 1235 |
| verknuepfen | 0 | 0 | 1226 | 5 | 1231 |
| fehler | 0 | 0 | 1165 | 0 | 1165 |
| begruenden | 0 | 0 | 966 | 3 | 969 |
| rueckwaerts | 0 | 0 | 857 | 0 | 857 |
| pruefung | 0 | 0 | 617 | 0 | 617 |
| parameter | 0 | 0 | 568 | 0 | 568 |
| OHNE ART | 1343 | 1325 | 268 | 0 | 2936 |
| **Summe** | 5705 | 15030 | 8225 | 90 | 29050 |


Lesehilfe: Zeile „OHNE ART“ nachher = nur die 2 936 überzähligen Übungen (vermutlich gesperrt, nur per Regel in `zuordnung_ueberzaehlig.csv`). Alle 7 020 Test/Korrektur/Sicherung-Aufgaben und alle 90 Expeditions-Aufgaben haben nachher eine Art.
Die Summenzeile bleibt 29 050 (freigegeben laut Register); das ist die Gesamtmenge im Repo, nicht die Zahl der Datenbank (dort fehlen die 2 936).

### 4.3 Nur die neu zugeordneten 7 110 (Art × bisherige Stufe) und Sicherheit

| Art | Stufe 2 | ohne Stufe (Expedition) | Summe | sicher | unsicher |
|---|---|---|---|---|---|
| mehrschritt | 4 711 | 17 | 4 728 | 3 945 | 783 |
| darstellung | 1 053 | 14 | 1 067 | 939 | 128 |
| einkleidung | 672 | 24 | 696 | 352 | 344 |
| umkehr | 584 | 11 | 595 | 466 | 129 |
| transfer | 0 | 16 | 16 | 16 | 0 |
| verknuepfen | 0 | 5 | 5 | 5 | 0 |
| begruenden | 0 | 3 | 3 | 3 | 0 |
| **Summe** | 7 020 | 90 | 7 110 | **5 726** | **1 384** |

Die 5 726 „sicher“ = 4 716 gelesen (4 626 + 90 Expedition) + 1 010 per starker Regel. Gelesen heißt: Vertreter einer Gruppe gelesen, Entscheidung auf die Gruppe übertragen (Abschnitt 3).
Stufe-1- und Stufe-3-Arten kommen bei den Test/Korrektur/Sicherung-Aufgaben **nicht** als Vorschlag vor: Die Stufe bleibt 2 (Pool-Regel); wo der Inhalt nicht passt, steht der Hinweis „Stufe fraglich“ (Abschnitt 6). Nur die Expedition hat keine Stufe und erhielt deshalb auch Stufe-3-Arten.

## 5. Zahl unsicher

**1 384** von 7 110 (19,5 %), alle in `zuordnung.csv` mit `sicherheit = unsicher`. Verteilung: mehrschritt 783, einkleidung 344, umkehr 129, darstellung 128.
Hauptgründe: Aufgabe steht in einer kleinen Gruppe ohne gelesenen Vertreter; Sachtext ohne klares Merkmal (einkleidung vs. mehrschritt); schwache Umkehr-Hinweise; Nachbarn derselben Lernkarte uneins. Sie sind **nicht** einzeln gelesen. Schwerpunkt: `messen.prisma_zylinder` 50, `funktionen.linear` 43, `abbildungen.kongruenz` 41, `stochastik.grundbegriffe` 41, `daten.normalverteilung` 39 (Datei `zaehlung_je_thema.csv`).

## 6. „Stufe fraglich“

**2 536** von 7 110 Aufgaben (35,7 %) tragen einen Hinweis; 2 086 davon sicher zugeordnet, 450 unsicher.

| Hinweis | Anzahl |
|---|---|
| wirkt wie direkt | 1 404 |
| wirkt wie erkennen (Stufe 1) | 588 |
| wirkt wie Stufe 3 (begruenden) | 349 |
| … (fehler) | 105 |
| … (parameter) | 67 |
| … (verknuepfen) | 11 |
| … (pruefung / rueckwaerts / transfer / knobel) | 4 / 3 / 3 / 2 |

Nach Pool: Sicherung 1 535, Korrektur 751, Test 250. Die Spalte `art_vorgeschlagen` hält die passende Stufe-2-Art, `art_falls_umgestuft` die Art bei Umstufung.
Ursache fast immer die Pool-Regel (Abschnitt 1): „Berechne 3/8 : 1/4“ ist ein Einzelschritt wie die Übungen der Stufe 1, steht aber als Sicherung auf Stufe 2.

15 Beispiele (alle „sicher“ zugeordnet; Frage sinngemäß):

| Thema | Kennung | Pool | Vorschlag | Hinweis | Frage (sinngemäß) |
|---|---|---|---|---|---|
| abbildungen.aehnlichkeit | T:abbildungen.aehnlichkeit#262 | test | einkleidung | wirkt wie direkt | Schattenlänge eines Turms aus Stab und Stabschatten (ein Verhältnis) |
| bruch.rechnen | T:bruch.rechnen#134 | sicherung | mehrschritt | wirkt wie direkt | Bruch durch Bruch teilen (3/8 : 1/4) |
| funktionen.quadratisch | T:funktionen.quadratisch#218 | korrektur | mehrschritt | wirkt wie direkt | Parameter a aus Scheitel und Punkt in die Scheitelform einsetzen |
| gleichungen.quadratisch | T:gleichungen.quadratisch#64 | sicherung | mehrschritt | wirkt wie direkt | 3x² + 9x = 0 lösen |
| terme.bruchterme | T:terme.bruchterme#109 | korrektur | mehrschritt | wirkt wie direkt | Bruchterm (x² + 8x)/(2x) kürzen |
| zahlen.natuerlich | T:zahlen.natuerlich#303 | sicherung | mehrschritt | wirkt wie direkt | Achtstellige Zahl auf Zehntausender runden |
| geometrie.kreis | T:geometrie.kreis#172 | korrektur | mehrschritt | wirkt wie erkennen | Wo liegt der Umkreismittelpunkt eines Dreiecks mit zwei gegebenen Winkeln |
| terme.umformen | T:terme.umformen#221 | sicherung | darstellung | wirkt wie erkennen | Welcher Term ist äquivalent zu 7(x + 9) (Auswahl) |
| zahlen.wurzeln_basis | T:zahlen.wurzeln_basis#208 | sicherung | mehrschritt | wirkt wie erkennen | Lösungen von x² = 64 auswählen |
| abbildungen.vektoren | T:abbildungen.vektoren#218 | test | mehrschritt | wirkt wie Stufe 3 (begruenden) | Welche Aussage über die Parallelverschiebung ist richtig |
| gleichungen.exponential | T:gleichungen.exponential#254 | korrektur | mehrschritt | wirkt wie Stufe 3 (begruenden) | Welche der Aussagen ist falsch |
| bruch.prozent_grundwert | T:bruch.prozent_grundwert#158 | test | mehrschritt | wirkt wie Stufe 3 (fehler) | Bekommt man den Nettopreis, wenn man 19 % vom Bruttopreis abzieht |
| gleichungen.linear | T:gleichungen.linear#103 | sicherung | mehrschritt | wirkt wie Stufe 3 (fehler) | Vorgerechnete Gleichungslösung auf den Fehler prüfen |
| abbildungen.matrizen | T:abbildungen.matrizen#217 | test | umkehr | wirkt wie Stufe 3 (parameter) | Für welches t stehen zwei Vektoren senkrecht aufeinander |
| finanzen.zinseszins | T:finanzen.zinseszins#20 | test | mehrschritt | wirkt wie Stufe 3 (verknuepfen) | Wie viel mehr bringt Zinseszins als einfache Zinsen bei 2 Jahren, 4 % |

Einschätzung: Bei „wirkt wie direkt/erkennen“ steht die Aufgabe inhaltlich auf Stufe 1 der Definition; bei „Stufe 3“ prüft sie Aussagen/Fehler und passt zu den Stufe-3-Arten. Das ist ein Hinweis nach Textmuster und nach Lesen der Gruppenvertreter, keine Umstufung. Die Beispiele 1 bis 3 sind grenzwertig (ein Ansatz, aber mehrere Rechenschritte); die Hinweisregel markiert eher zu viel als zu wenig.

## 7. Fehlerrate und Verfeinerung

Stichproben aus den **nicht gelesenen** Regelzuordnungen; Fehler = meine Lesung nach Definition weicht von der Regelzuordnung ab:

| Durchgang | Stichprobe | falsch | Rate | Maßnahme |
|---|---|---|---|---|
| 1 (erste Regelfassung) | 150 | 28 | 19 % | R-E1 nie „sicher“; UMKEHR_STARK enger |
| 2 | 160 | 14 | 8,75 % | römisch/Zweiersystem → darstellung; „fehlenden“ → umkehr; „Mit welchem Faktor“ → darstellung |
| 3 | 170 | 7 | 4,1 % | Einschritt-Formen (Rechne um, Runde, Kürze …) als Hinweis „direkt“ |
| 4 final, **sicher** (ungelesen) | 190 | 1 | **0,5 %** | Ziel < 5 % erreicht |
| 4 final, **unsicher** (ungelesen) | 117 (120 gezogen) | 19 | **16 %** | bleibt „unsicher“, nicht als Wert verwendbar |

Die Fehlerraten der Durchgänge 1 bis 3 sind aus meinen Zwischenprotokollen (nicht einzeln archiviert); die finale Stichprobe (307 Aufgaben, Vorgabe ≥ 300) liegt in `stichprobe_final.json`.
Für den **ungelesenen Teil** (2 394 Aufgaben: 1 010 sicher, 1 384 unsicher) rechne ich mit rund 9 % Fehlern insgesamt (grob 5 + 220 Fälle); dieser Teil ist deshalb nicht verlässlich, **nur der als „sicher“ geführte Teil erfüllt die 5-%-Vorgabe**. Das ist der Grund, die 1 384 „unsicher“ zu führen und nicht „aufzufüllen“.
Der **gelesene Teil** (4 716) beruht auf Gruppenvertretern. Ob alle Mitglieder wirklich passen, habe ich nicht aufgrund einer eigenen Stichprobe gemessen; die Gruppen sind nach Satzbau (Jaccard ≥ 0,7, Zahlen maskiert) gebildet, Ausreißer sind möglich.
Zusätzlicher Vorbehalt: Die bestehende Vergabe in den Übungen ist selbst uneinheitlich (ca. 82 % Übereinstimmung bei identischem Satzbau). Wer „Nachbarvererbung“ (V-S2) nutzt, erbt dieses Rauschen.

Regelnutzung (Auszug aus `zaehlungen.json`): V-S2 664, R-M2 473, R-D1 271, R-E1 188, R-M7 163 u. a.; vollständige Liste in `zaehlungen.json`, Spalte `regel_oder_gelesen` in der CSV.

## 8. Schieflagen

Klasse = `gym_by` aus `inhalte/aufgabenpruefung/register-themen.json` (Annahme: Gymnasium Bayern; „?“ = Thema ohne Eintrag, 750 Aufgaben). Nur die 7 020 Aufgaben mit Stufe 2.

| Klasse | Aufgaben | davon einkleidung+umkehr | Stufe fraglich | unsicher |
|---|---|---|---|---|
| 5 | 1 126 | 236 (21 %) | 609 (54 %) | 199 |
| 6 | 825 | 190 (23 %) | 366 (44 %) | 155 |
| 7 | 925 | 132 (14 %) | 245 (26 %) | 174 |
| 8 | 1 372 | 345 (25 %) | 420 (31 %) | 441 |
| 9 | 1 250 | 121 (10 %) | 447 (36 %) | 109 |
| 10 | 772 | 101 (13 %) | 239 (31 %) | 112 |
| ? | 750 | 131 (17 %) | 210 (28 %) | 194 |

Beobachtungen:
- **Klasse 5/6 sind am stärksten „Stufe fraglich“** (54 % / 44 %): Rechentraining (Brüche, natürliche Zahlen, Teilbarkeit) wird als Sicherung/Korrektur abgefragt, bleibt aber Einschrittrechnung. Themen mit höchstem Anteil „wirkt wie direkt/erkennen“: `zahlen.teilbarkeit` 73 %, `gleichungen.potenz` 68 %, `zahlen.rationale_exponenten` 68 %, `bruch.rechnen` 68 %, `zahlen.natuerlich` 66 %.
  Lernkarten mit 100 % (alle 10 bzw. 15 Aufgaben ohne Art): z. B. `bruch.brueche` (erweitern, gemischte_zahlen, gleichwertig, kuerzen, vergleichen), `bruch.dezimal` (merkwerte, runden), `bruch.rechnen` (brueche_mal, brueche_geteilt, brueche_plus_minus, potenzen, vorzeichen); vollständig in `schieflagen_lernkarten.csv`.
- **Einkleidung und umkehr sind dünn**, besonders in Klasse 9 (10 %) und 10 (13 %) sowie 7 (14 %); dort dominiert mehrschritt (Klasse 9: 1 018 von 1 250 = 81 %). Nach den Definitionen (Sachsituation, andere gesuchte Größe) wäre ein höherer Anteil zu erwarten; es kann an den Aufgaben selbst liegen (reine Rechenaufgaben) oder an meinen eher strengen Regeln (einkleidung nie „sicher“ allein per Regel).
- **Klasse 8 hat die meisten unsicheren** (441 von 1 372, 32 %): Themen `funktionen.linear`, `groessen.proportional`, `gleichungen.ungleichungen`, `funktionen.grundbegriffe`.
- Viele Aufgaben stehen **wörtlich in mehreren Lernkarten** (z. B. Bruchrechnung): gleiche Frage kann dort verschiedene Arten tragen, wenn man die Lernkarte beachtet. Ich habe pro Aufgabe (Kennung) genau eine Art vergeben.

## 9. Fehlt eine Art?

Nein. Alle 7 110 Aufgaben ließen sich mit den 14 vorhandenen Arten einordnen; keine neue Art wird vorgeschlagen. Die rund 2 000 „direkt/erkennen“-artigen Aufgaben (1 404 + 588) sind ein Folge der Pool-Regel (Test/Korrektur/Sicherung = Stufe 2), nicht einer fehlenden Art: Die Stufe-1-Arten direkt/erkennen decken sie ab. Es ist eine Entscheidung nötig, ob solche Aufgaben in den Pools bleiben (dann Stufe 2 mit Art mehrschritt als Näherung) oder nach Stufe 1 gehören.
Als Grenzfall zähle ich 90 Expeditions-Aufgaben (Teile a bis e); sie passen auf transfer (16), einkleidung (24), mehrschritt (17), darstellung (14), umkehr (11), verknuepfen (5), begruenden (3) – ebenfalls ohne neue Art.

## 10. Was nicht geprüft wurde / Annahmen

- Keine Datenbank, kein Live-Stand: Die Zahl 7 105 (7 015 + 90) konnte nur gegen das Repo abgeglichen werden; Differenz 5 bleibt ungeklärt.
- Annahme, nicht geprüft: Die 2 936 überzähligen Übungen sind in der Datenbank gesperrt. Ohne diese Annahme passt die Zahl nicht.
- Nur Gruppenvertreter gelesen, nicht jedes Mitglied; die 1 384 unsicheren und alle ungelesenen Regelzuordnungen sind nur stichprobenhaft geprüft (Abschnitt 7).
- Die überzähligen/vtest-Aufgaben (3 062) sind nur nach Regeln eingeordnet, nicht gelesen, alle „unsicher“.
- Ob Antworten oder Lösungswege der Aufgaben stimmen, habe ich nicht geprüft; ich habe nur die Art bestimmt.
- Antwort-/Bildinhalte (`bild`, Auswahlantworten) wurden bei der Regelzuordnung nicht ausgewertet; Aufgaben, bei denen die Art vom Bild abhängt, sind eher „unsicher“.
- Die Zuordnung der Klasse stammt aus `register-themen.json` (Annahme zu `gym_by`); Realschul-Zuordnung nicht gesondert ausgewertet.
- Nichts im Repo geändert, keine Datenbank beschrieben, nichts übernommen: `zuordnung.csv` ist ein Vorschlag, die Übernahme entscheidest du.

## 11. Dateien in /home/claude/arbeit/typen/

- `zuordnung.csv` (7 110 Zeilen; Trennzeichen Semikolon): Spalten umfang; thema; lernkarte; kennung; datei; index_in_datei; pool; stufe_vorher; art_vorgeschlagen; stufe_laut_art; sicherheit; regel_oder_gelesen; hinweis_stufe_fraglich; art_falls_umgestuft; frage_anfang.
- `zuordnung_ueberzaehlig.csv` (3 062 Zeilen, nur Regeln); `zaehlung_je_thema.csv`; `schieflagen_lernkarten.csv`; `auswertung_tabellen.md`; `zaehlungen.json`; `stichprobe_final.json`.
- Skripte (laufen mit `python3 -I`, lesen nur das Repo): `lade.py`, `zuordnen.py`, `regeln.py`, `cluster.py`, `gelesen_tool.py`, `expedition_gelesen.py`, `schreiben.py`, `schreiben_hilfe.py`, `auswertung.py`, `daten_dump.py`; Lese-Entscheidungen `gelesen1…6.json` (+ `_rang1…6.json`).
