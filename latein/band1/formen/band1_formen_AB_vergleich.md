# Vergleich Abschrift A / B – Adeamus Band 1, Formentabellen S.240–249 und Stammformen S.250–253

Skript: /home/claude/skripte/band1_AB_vergleich.py (Zahlen), /home/claude/skripte/band1_AB_md.py (diese Datei). Konsens: /home/claude/ergebnisse/band1_formen_buch_konsens.json

## Zahlen

| Größe | Anzahl |
|---|---|
| Formen-Zellen verglichen (S.240–243, 247–249; nicht-leere Zellen, Zusätze abgetrennt) | 739 |
| davon identisch | 736 |
| davon abweichend | 3 |
| Deutsche Bedeutungen an Pronomen-Zellen (S.241) getrennt verglichen | 36 (identisch 36, abweichend 0) |
| Zellen nur in A vorhanden (S.244–246, B hat dort nur Titel/Inhaltsnotiz) | 153 (nicht verglichen, siehe Abweichung „fehlt in B“) |
| Stammformenzeilen verglichen (S.250–253) | 109 |
| davon identisch (Infinitiv, Präsens, Perfekt, Deutsch, Nr.) | 105 |
| davon abweichend | 4 (je 1 Feld) |
| Hinweiszeilen zu Stammformen-Gruppen (S.250) | 3 von 3 identisch |

Je Seite (Formen-Zellen): S.240: 152 Zellen, 0 abweichend; S.241: 82 Zellen, 0 abweichend; S.242: 66 Zellen, 0 abweichend; S.243: 81 Zellen, 0 abweichend; S.247: 124 Zellen, 0 abweichend; S.248: 195 Zellen, 0 abweichend; S.249: 39 Zellen, 3 abweichend

## Strukturunterschiede ohne Inhaltsunterschied (nicht als Abweichung gezählt)

- A: Zeilen als Strings mit ` | ` / ` || ` (links Präsensstamm, rechts Perfektstamm); B: Objekte mit `bezeichnung` + `formen` pro Spalte, Perfektstamm als eigene Spalte(n), Zeilenbezeichnung kombiniert („Präs. / Perf. 1. Sg.“).
- Verbundene Zellen: A listet die Form einmal (Zusatz „(verbunden)“, „(jeweils verbunden)“, „(m/f)“, „(n)“ usw.), B setzt sie in die erste Spalte mit „(m/f/n verbunden)“ und lässt die übrigen leer. Die Zusätze (A 55, B 52 Stück) wurden vor dem Vergleich abgetrennt; als Zusatztexte unterscheiden sie sich nur in der Schreibweise und wurden nicht als Abweichung gewertet.
- A-Zeilen „Kopf:“, „Spalten:“, „Hinweis:“, „Fußnote:“ sind Metazeilen (nicht gezählt); B legt diese Angaben in `spalten`, Titel und `hinweise`.
- S.243 Numeralia 1–12: A führt die römische Zahl als Zeilenbezeichnung, B als eigene Zelle; Inhalt gleich.
- Stammformen: A als Textzeile mit „[Gruppe]“, „nr.“ und „(Hinweis: …)“; B als Felder (gruppe, nr, infinitiv, praesens, perfekt, deutsch, eingerueckt). Eingerückte Zeilen (Kompositum) sind in A durch Leerzeichen, in B durch `eingerueckt` markiert; die Folge der 109 Zeilen ist identisch.
- Die Hinweise unter Nr. 1, 4, 14 stehen in A in der Zeile, in B in `hinweise` (Wortlaut identisch).
- Titel/Musterwort-Zeilen weichen in der Schreibweise des Titels leicht ab („:“ vs „–“); Spaltenköpfe wurden nicht Zelle für Zelle verglichen.

## Abweichungen (nach Seite sortiert)

Gesamt: 12 Einträge; je Art: fehlt in B: 4, Längenzeichen: 8  (Der Eintrag zur Überschrift S.252 zählt als Längenzeichen und ist in der Liste unten mit enthalten.)


| Nr | Seite | Tabelle/Zeile | Fassung A | Fassung B | Art |
|---|---|---|---|---|---|
| 1 | 244 | 5 Präpositionen | 48 Zellen in 19 Zeilen abgeschrieben | nur Titel/Inhaltsnotiz, keine Zellen | fehlt in B |
| 2 | 245 | 6 Konjunktionen | 13 Zellen in 13 Zeilen abgeschrieben | nur Titel/Inhaltsnotiz, keine Zellen | fehlt in B |
| 3 | 245 | 7 Subjunktionen | 6 Zellen in 6 Zeilen abgeschrieben | nur Titel/Inhaltsnotiz, keine Zellen | fehlt in B |
| 4 | 246 | 8 Deutsche Verben | 86 Zellen in 22 Zeilen abgeschrieben | nur Titel/Inhaltsnotiz, keine Zellen | fehlt in B |
| 5 | 249 | 9.2.3 īre – Zeile „Inf. Präs. / Inf. Perf.“ – Sp. īre: Perfektstamm-Tempus (Perf./Plqupf./Fut. II) | isse | īsse | Längenzeichen |
| 6 | 249 | 9.2.3 īre – Zeile „Präs. / Perf. 2. Sg.“ – Sp. īre: Perfektstamm-Tempus (Perf./Plqupf./Fut. II) | istī | īstī | Längenzeichen |
| 7 | 249 | 9.2.3 īre – Zeile „Präs. / Perf. 2. Pl.“ – Sp. īre: Perfektstamm-Tempus (Perf./Plqupf./Fut. II) | istis | īstis | Längenzeichen |
| 8 | 251 | Stammformen Nr. (Zusatz) intellegere – Feld praesens | intellegō | intéllegō | Längenzeichen |
| 9 | 251 | Stammformen Nr. (Zusatz) neglegere – Feld praesens | neglegō | néglegō | Längenzeichen |
| 10 | 251 | Stammformen Nr. 30 fingere – Feld perfekt | finxī | fīnxī | Längenzeichen |
| 11 | 252 | Stammformen Nr. 40 tangere – Feld perfekt | tetigī | tétigī | Längenzeichen |
| 12 | 252 | Überschrift Stammformen „Kons. Konjugation (…)“ (Gruppen Nr. 53–56, 4 Zeilen) | (ī) | (ĭ) Breve | Längenzeichen |

## Anmerkungen zu den Abweichungen (Fakten / Annahmen getrennt)

Fakten:
- S.249 īre: A schreibt isse/istī/istis, B īsse/īstī/īstis; B vermerkt in `unsicher`, dass im Druck kontrahiert und ohne Strich „īstī, īstis, īsse“ stehe. Entscheidung nur am Buch möglich.
- S.251 intellegō/neglegō: B mit Akut (intéllegō, néglegō), A ohne Zeichen; B vermerkt, die Akzente seien so gedruckt, A hält sie für Anzeigeartefakt.
- S.251 fingere: A finxī, B fīnxī. S.252 tangere: A tetigī, B tétigī (Akut).
- S.252/253 Überschrift: B (ĭ) mit Breve, A (ī).
- S.244–246: B hat keine Zellen erfasst (nur Titel/Inhalt), A 153 Zellen. Für diese Seiten gibt es keinen Zweitabgleich.

Annahmen:
- Die Akut-Zeichen (intéllegō, néglegō, tétigī) könnten Bildschirmartefakte sein; beide Helfer vermerken Artefakte bei ī/ē/ō. Nicht belegt.
- Hinweis aus den Notizen beider Helfer: nur ein Durchlauf je Seite, keine voneinander unabhängige Prüfung am Original über die zwei Abschriften hinaus; gleich heißt nur „beide haben dasselbe gelesen“.
