# Nachgebaute 1. Schulaufgabe, Klasse 7 Gymnasium, Thema Terme

Vorlage: eine echte Schulaufgabe von November 2026, die der Nutzer fotografiert hat (bayerisches
Gymnasium, 7. Jahrgangsstufe, 30 BE, Hilfsmittel nicht zugelassen). **Nichts daraus ist wörtlich
übernommen** – nachgebildet sind nur Aufbau, Aufgabenarten, Reihenfolge und Punkteverteilung. Alle
Zahlen, Terme, Namen und Texte sind neu geschrieben. Original und Name des Kindes liegen nicht im Repo.

Bauen: `python3 -I inhalte/mathe-profi/schulaufgabe-k7/bauen.py` → `k7-schulaufgabe.html`, daraus das
PDF. Seiten 1–4 sind die Arbeit, Seiten 5–6 Lösungen und Bewertungsvorschlag – getrennt ausdruckbar.

## Aufbau, wie in der Vorlage

| Nr. | Aufgabenart | BE |
|---|---|---|
| 1 | Gliederungsbaum zu einem Term aufstellen | 4 |
| 2 | Termwert berechnen, negative Zahl einsetzen, Minusklammer | 4 |
| 3 | Zwei Terme für dieselbe Figur deuten, in Worten erklären, farbig markieren | 5 |
| 4 | Terme vereinfachen (a Zusammenfassen · b Potenz einer Potenz · c, d Produkte mit Potenzen) | 8 |
| 5 | Fehler in einer fremden Rechnung finden und beschreiben | 3 |
| 6 | Ein Klammerpaar so setzen, dass ein vorgegebener Wert herauskommt | 1 |
| 7 | Potenzgesetze rückwärts: Lücken füllen | 2 |
| 8 | Term aus einer Realsituation mit zwei Variablen aufstellen | 3 |
| | **Summe** | **30** |

Alle Lösungen sind mit sympy nachgerechnet: 182 · −4y + 4 · m¹² · 12u³v⁴w² · 12p⁸q⁴ ·
8x²y − 8xy² · 1 · 8a¹¹b² · 2mn − m − n (Probe m = 3, n = 4 → 17).

## Abgleich mit unserem Stoff

**Kein einziges fremdes Thema.** Jede der acht Aufgaben trifft eine Lernkarte, die es bei uns gibt
und die vor dem Stoff der Jahrgangsstufe 8 liegt.

Zahl der Aufgaben = freigegebene Aufgaben der Lernkarte in der Datenbank (Stand 7.12.2026).

| Nr. | unsere Lernkarte | Aufgaben im Bestand |
|---|---|---|
| 1 | `terme.aufstellen / struktur` | 40 |
| 2 | `terme.aufstellen / termwert` | 43 |
| 3 | `terme.aufstellen / deuten` + `sachsituation` | 39 + 44 |
| 4a | `terme.umformen / zusammenfassen` | 45 |
| 4b | `terme.potenzgesetze_natuerlich / potenz_von_potenz` | 42 |
| 4c, d | `terme.umformen / produkte` + `terme.potenzgesetze_natuerlich / mal_gleiche_basis` | 40 + 56 |
| 5 | `terme.umformen / minusklammer` | 48 |
| 6 | `zahlen.rechengesetze / vorrang` | 87 |
| 7 | `terme.potenzgesetze_natuerlich / anwenden` | 48 |
| 8 | `terme.aufstellen / muster` + `sachsituation` | 40 + 44 |

**Korrektur gegenüber der ersten Fassung:** Aufgabe 6 gehört zu `zahlen.rechengesetze / vorrang`;
eine Lernkarte `klammern` gibt es in diesem Thema nicht. Die Spalte „Gym-Klasse bei uns" ist
entfernt: `thema.klasse_fest` nennt für `terme.aufstellen`, `terme.umformen` und
`zahlen.rechengesetze` nur `rs_by` (6, 7, 5) und keinen Gym-Wert. Die Themen liegen auf der Route
eines Kindes der Jahrgangsstufe 8 vor dem aktuellen Stand, der Lehrplan-Beleg für „Gymnasium
Klasse 7" fehlt aber – siehe „Nicht geprüft".

## Zwei echte Lücken – nicht im Stoff, sondern in der Form

**1. Freies Schreiben und farbiges Markieren kann die App nicht abfragen.**
Aufgabe 3 (5 BE) verlangt „Erkläre in Worten" plus Markierungen in Skizze und Term; Aufgabe 5 (3 BE)
verlangt „Beschreibe kurz, was er falsch gemacht hat". Zusammen **8 von 30 BE = 27 % der Arbeit**.
Im ganzen Bestand gibt es dafür so gut wie nichts: **19 Aufgaben** mit der Antwortform `text` und
**116** mit `markierung` – gegenüber 14 407 `zahl`, 8 217 `auswahl` und 3 939 `luecken`.
Inhaltlich beherrschen die Kinder den Stoff dieser beiden Aufgaben über `deuten` und `minusklammer`.
Das **Formulieren einer Begründung** üben sie bei uns praktisch nie.

**2. Die schwerste Einzelstelle ist bei uns dünn besetzt.**
Aufgabe 2 kombiniert vier Stolperstellen in einer Zeile: Potenz vor Punkt vor Strich, Minusklammer,
negative Zahl einsetzen, Division mit Bruch. Unsere Lernkarte `termwert` hat 37 Aufgaben, aber nur
**4 davon** enthalten gleichzeitig eine Klammer und eine negative Zahl.

## Dichte

Die Vorlage hat 8 Aufgaben mit 13 Teilaufgaben auf 30 BE. Das ist mehr Aufgaben je Punkt als in
unseren Übungseinheiten und verlangt häufiges Umschalten zwischen Aufgabenarten – acht verschiedene
in einer Arbeit.

## Nicht geprüft

- Keine Vorlage für die Arbeitszeit: auf dem Original steht keine. Ich habe 45 Minuten angenommen.
- Der Notenschlüssel ist ein Richtwert, kein Wert aus der Vorlage.
- Die beiden Skizzen zu Aufgabe 3 und 8 sind im HTML als SVG gezeichnet, nicht aus der Vorlage kopiert.
- Lehrplan-Zuordnung „Gymnasium Klasse 7": nicht belegt. `thema.klasse_fest` führt für drei der vier
  beteiligten Themen keinen `gym_by`-Wert; nur `terme.potenzgesetze_natuerlich` hat `gym_by: 7`.
