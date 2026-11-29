# Prüfung der Aufgabentexte, Welle 1 (R1/R2 und Lesbarkeit)

Stand 29.11.2026. Grundlage: `inhalte/plan/aufgabentexte-regeln.md`, Skript `inhalte/mathe-profi/pruefen-aufgabentexte.py`.
Es wurde **nichts an Aufgaben geändert**; dies ist nur eine Meldung.

## 1. Umfang

| Quelle | Aufgaben | Kennungen |
|---|---|---|
| vtest-1a/zahlen.rechengesetze.json | 35 | VT1A-021 … VT1A-055 |
| vtest-1a/zahlen.potenzen_basis.json | 20 | VT1A-001 … VT1A-020 |
| vtest-1b/gleichungen.bruch.json | 20 | VT1B-022 … VT1B-041 |
| vtest-2/zahlen.natuerlich.json | 35 | VT2-085 … VT2-119 |
| vtest-2/terme.umformen.json | 15 | VT2-029 … VT2-043 |
| **Summe** | **125** | |

## 2. Skript (Teil 1)

Die JSON-Struktur in `vtest-*` ist dieselbe wie in `rollend-*` (Liste `aufgaben`, je Eintrag `thema`, `lernkarte`,
`aufgabe.f.text`, optional `aufgabe.f.grafik`). Geändert wurde nur die Auswahl der Dateien:

```
python3 -I inhalte/mathe-profi/pruefen-aufgabentexte.py                 # wie bisher: rollend-1 … rollend-15
python3 -I inhalte/mathe-profi/pruefen-aufgabentexte.py vtest-1a        # Ordner (alle JSON direkt darin)
python3 -I inhalte/mathe-profi/pruefen-aufgabentexte.py vtest-1b/gleichungen.bruch.json   # einzelne Datei
python3 -I inhalte/mathe-profi/pruefen-aufgabentexte.py --welle1        # die 125 Aufgaben dieser Datei
python3 -I inhalte/mathe-profi/pruefen-aufgabentexte.py --alle          # rollend-* und vtest-*
```

Regression: ohne Argument weiterhin 2 448 Aufgaben, 14 Meldungen (8 R2, 6 Hinweise), Ausgabe bis auf die Spaltenbreite der
Ordnernamen identisch.

## 3. Skriptergebnis Welle 1

**125 Aufgaben geprüft, 0 Treffer.** R1: 0. R2: 0. Hinweise (Text verweist auf Tabelle/Abbildung ohne Grafik): 0.
Keine der 125 Aufgaben hat eine `grafik`; keine verweist auf eine.

Zur Einordnung (nicht Teil der Welle 1): `--alle` meldet zusätzlich 5 R2-Treffer in den **übrigen** vtest-1b-Dateien:
VT1B-003 und VT1B-010 (bruch.prozent, „Kreisdiagramm“), VT1B-084, VT1B-088, VT1B-091 (messen.flaechen_vielecke,
„Koordinatensystem“). Diese sind hier **nicht** gelesen worden.

## 4. Eigene Lesung der 125 Texte (Teil 3)

Gelesen wurden Text, Antwortoptionen (`a`) bzw. Schablone und für jede Lernkarte die Erklärung in
`inhalte/themen/<thema>.json` (Regel, Einstieg, Schritte, Fehler, Wörter, Bild). Bei etwa 20 Aufgaben wurde zusätzlich
die Lösung kurz nachgerechnet; dabei fiel kein Rechenfehler auf (das ist aber keine vollständige Rechenprüfung).

### 4.1 Echte Mängel

| Kennung | Befund | Vorschlag (nur Hinweis) |
|---|---|---|
| VT1A-001, -002, -003, -005, -011, -012, -013 | „**Hochzahl**“ (in -003 und -011 nur in den Optionen). Die Erklärung von `zahlen.potenzen_basis` führt nur „**Exponent**“ ein (Regel, Wörter, Merke); „Hochzahl“ steht nirgends. Systematisch: 7 von 20 Aufgaben. | „Exponent“ verwenden. |
| VT1A-017 | Fünf Bedingungen in einem Block (verdoppelt sich jede Stunde; 96 gezählt; Stundenzahl unbekannt, mindestens 1; Verdopplung genau zur vollen Stunde; Anfangszahl natürlich). Der Satz „verdoppelt sich immer genau zur vollen Stunde“ wiederholt den ersten Satz fast. Stufe 2. | Satz zur vollen Stunde streichen; Rest straffen. |
| VT1A-034 | Richtige Antwort (Option 2: „Zahlen nehmen ihre Rechenzeichen mit, dann darf man bei Plus und Minus umstellen“) **widerspricht der Erklärung der Lernkarte `vorteil`**: dort steht „Tauschen geht nur bei plus und mal“, „Bei minus tauschen ist falsch“. Wer die Karte verstanden hat, wählt Option 3. Das „Minus wandert mit“ lehrt erst die Folgekarte `differenz_summe`. | Zur Folgekarte verschieben oder Optionen so ändern, dass die Karte nicht verneint wird. |
| VT2-039, VT2-041 | „**gleichwertig**“. Die Erklärung von `terme.umformen / aequivalenz` führt „**äquivalent**“ ein; „gleichwertig“ steht im ganzen Thema nicht. VT2-041 nennt es im Text, VT2-039 in den Optionen. (VT2-043 erklärt das Wort im Text selbst, dort in Ordnung.) | „äquivalent“ oder Kurzdefinition im Text. |
| VT2-092 | Zeile 1 und Optionen nutzen „**Millionenklasse, Tausenderklasse, Einerklasse**“. Die Erklärung von `ziffern_zu_zahlwort` kennt nur „Dreiergruppen“ und „Gruppenwort“; „Klasse“ in diesem Sinn wird nicht eingeführt. | „Dreiergruppe“ verwenden. |
| VT2-108 | Überladen und unklar: „ein Produkt aus zwei **anderen** positiven natürlichen Faktoren“ (anders als was?), vier Angaben zu den Faktoren, dazu der ganze Satz über die erste Schätzerin (beide aufgerundet, „sicher zu groß“), der für die Antwort **nicht gebraucht** wird (überflüssige Angabe auf überladenem Text). Stufe 3. | Satz über die erste Schätzerin streichen, „anderen“ klären. |

### 4.2 Grenzfälle

| Kennung | Befund |
|---|---|
| VT1B-022, -025, -027, -028, -032, -033, -034, -036 | „**Grundmenge ℚ**“: „Grundmenge“ führt die Erklärung von `gleichungen.bruch` nicht ein (0 Treffer; sie führt ℚ nur als „alle Bruchzahlen“ ein). Stoff der 7. Klasse, vermutlich bekannt, aber nicht über die Karte abgesichert. |
| VT1B-028 | „Für welche **dieser** Zahlen a …“: kein Bezug für „dieser“. |
| VT1B-038 | „In beiden Fällen stehen die Zahlen im Verhältnis 2 : 3“ kann als „bleibt so“ gelesen werden; gewollt ist gerade die Unterscheidung Alter (Differenz, 13) und Zucker (Verhältnis, 15). Ein Kind kann den Satz als Aufforderung zu zweimal 15 verstehen. |
| VT1A-011 | „**nichtnegative** ganze Zahl“ für n: schweres Wort für Klasse 5, nicht eingeführt. Besser „n = 0, 1, 2, …“. |
| VT1A-026 | Optionen sprechen von der „**Art** eines Terms“; die Karte `termaufbau` sagt „Name“ (Summe, Produkt …). |
| VT1A-029 | Großer Term (136 · 89 + 64 · 112 − 20) : 4 mit Rabatt-Kulisse; der Text sagt nicht „ohne auszurechnen“ (wie VT1A-032), Kind könnte voll rechnen. |
| VT1A-031 | Vier Bedingungen in einem Satz (natürlich, > 5, keine endet auf 0, △ > □), dazu zwei Symbole. Stufe 3, noch tragbar. |
| VT1A-036 | Das Zerlegen **beider** Faktoren (vier Teilprodukte) behandelt die Karte `verteilen` nicht (nur Zahl · Klammer). Stufe 3. |
| VT2-040 | Streichholzfiguren nur in Worten („Figur 1: 4 Hölzer, Figur 2: 7 Hölzer“), keine Skizze. Kein Verweis auf ein Bild, also kein Hinweis-Fall, aber schwer vorstellbar. |
| VT2-090 | Verneinung mit Klammer: „… das Wort tausend **nicht** vor (**auch nicht** als Teil eines Wortes …)“. Lesbar, aber schwer. |
| VT2-110 | Fünf Angaben in einem Satzgefüge (nur addieren, möglichst wenige Zeichen, danach mit Abziehen, 10 bis 99, „genau zwei Zahlen“, genau 5 gespart). Stufe 3. |
| VT2-113 | Fünf Sätze Regelblock vor einer Stufe-2-Frage; jede Regel wird gebraucht, aber das ist viel Text. |
| VT2-031 | x²-Glieder: Die Karte `zusammenfassen` zeigt nur x und y. „Gleichartig“ ist ableitbar. |

### 4.3 Ausdrücklich in Ordnung

- Zeile/Spalte, Stellenwerttafel, Zahlenstrahl, Abschnitt/Strich/Marke werden in Welle 1 im Sinn der Karten benutzt (VT2-089 nennt
  „Spalten“, passend zur Karte `stellenwert`; VT2-087, VT2-092, VT2-102: „Zeile“ als Zeile der Rechnung eines Kindes, kein Widerspruch).
- Variablen (□, △, x, n, a, b, c, p, q, k) sind in allen 125 Texten im Text eingeführt („steht für“, „Für □ steht …“, „hat n Stellen“,
  „x cm breit“). Keine Rate wie „… pro …“ mit nicht eingeführter Variable.
- Keine Aufgabe verweist auf Tabelle, Abbildung, Skizze oder Diagramm.
- Genau vier Bedingungen, noch tragbar: VT2-085, VT2-089, VT2-105.

### 4.4 Was nicht geprüft wurde

- Lösungsweg `w`, Hinweis `h`, Fehlbilder, Reihenfolge und Richtigkeit der Antwortoptionen (nur stichprobenartig, siehe oben).
- Anzeige in der App (Schablone/Lückenfelder, Zeilenumbrüche, Bild der Karte).
- Die übrigen Dateien in `vtest-1b`, `vtest-2`, `vtest-3` und `vorrat-folgerunde/`.
- Ob „Grundmenge“, „Hochzahl“ usw. in anderen Karten oder im Lehrplan der Kinder als bekannt gelten (nur Abgleich mit der Erklärung der jeweiligen Lernkarte).
- Alters- und Lesbarkeitswerte (Satzlänge, Wortlängen) wurden nicht gemessen, nur gelesen.

## 5. Berichtigter Text für rollend-12 / R5-V123 (`geometrie.winkel` / `um_punkt`)

Befund (Regel R2): Der Text nennt ein „**Kreisdiagramm**“ und „Sektoren“; beides führt die Erklärung nicht ein (sie kennt nur eine
runde Torte, Stücke, „in der Mitte zusammenstoßen“, Vollwinkel, lückenlos). Beigefügt ist eine Tabelle, deren Kopf ebenfalls
„Winkel im Kreisdiagramm“ sagt. Lösung (105), Stufe (2) und Antwortform (`zahl`, °) bleiben unverändert.

**Text** (`aufgabe.f.text`), alt:

> Ein Kreisdiagramm zeigt, welches Obst eine Klasse am liebsten mag. Die Tabelle nennt die Winkel von drei Sektoren. Der übrige Teil des Kreises heißt „Sonstiges“. Wie groß ist der Winkel des Sektors „Sonstiges“?

**Text**, neu:

> Eine Klasse hat abgestimmt, welches Obst sie am liebsten mag. Jede Antwort bekommt ein Stück einer runden Torte. Die Stücke stoßen in der Mitte zusammen und füllen die Torte lückenlos. Die Tabelle nennt die Winkel von drei Stücken an der Spitze in der Mitte. Das übrige Stück heißt „Sonstiges“. Wie groß ist der Winkel des Stücks „Sonstiges“?

Dazu die zwei Stellen, die dasselbe Wort tragen:

| Feld | alt | neu |
|---|---|---|
| `grafik.kopf[1]` | „Winkel im Kreisdiagramm“ | „Winkel in der Mitte“ |
| `h` (Hinweis) | „Alle Sektoren zusammen füllen den Vollwinkel. Wie viel Grad sind schon vergeben?“ | „Alle Stücke zusammen füllen den Vollwinkel, also 360°. Wie viel Grad sind schon vergeben?“ |
| `w` (Lösung) | „Die drei genannten Sektoren sind zusammen …“ | „Die drei genannten Stücke sind zusammen 120° + 90° + 45° = 255° groß. Der Rest bis 360° ist 360° − 255° = 105°.“ |

Alles andere (`c`: 360 - (120 + 90 + 45), `o`: 105 °, Tabellenzeilen 120°/90°/45°, die Fehlbilder 255/150/195) bleibt unverändert.
Die Wörter „Torte“, „Stücke“, „in der Mitte zusammenstoßen“, „lückenlos“, „Vollwinkel“ stammen aus Einstieg, Wörtern und Fehler-Text der Karte.
Die Quelldatei `rollend-12/geometrie.winkel.json` wurde **nicht** geändert.
