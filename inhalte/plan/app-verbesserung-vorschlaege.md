# Sechs Vorschläge zur App – aus einer gemessenen Probearbeit

**Vorschlag von mathe-profi, Entscheidung beim Projektleiter.** Stand 7.12.2026.
Gilt für alle Chats, die Inhalte oder Aufgaben bauen. Gehört zu `fachbegriffe-rollen.md` und
`aufgabentexte-regeln.md`.

## Woher die Zahlen kommen

Eine echte 1. Schulaufgabe Klasse 7 Gymnasium wurde nachgebaut (`inhalte/mathe-profi/schulaufgabe-k7/`)
und von einem Kind der Jahrgangsstufe 8 unter echten Bedingungen geschrieben: 30 BE, 45 Minuten.
Danach wurde dasselbe Kind ohne Zeitgrenze fertig gerechnet. Das ergibt drei Messpunkte, die sich
sonst nicht trennen lassen: **Können**, **Zeit** und **Form**.

| | Ergebnis |
|---|---|
| in 45 Minuten | 14 von 30 BE |
| ohne Zeitgrenze | 21,5 von 30 BE |
| von dem, was in 45 min bearbeitet wurde | 14 von 15,5 BE = **90 %** |
| Aufgaben aus `kann_schon`-Themen, in 45 min | 1 von 13 BE |

Der Befund in einem Satz: **Das Kind kann rechnen. Es scheitert an Themen, die die App nie geprüft
hat, an Antwortformen, die die App nie übt, und an der Zeiteinteilung, die die App nicht kennt.**

## Teil A – gilt für jedes Fach

### V1 `kann_schon` heißt Nachweis, nicht Überspringen

Ein Block mit `route.kann_schon = true` gibt keine Aufgabe und keinen Test aus. Bei einer Route mit
Einstieg in Jahrgangsstufe 8 betrifft das **13 Blöcke, 17 Themen, 144 Lernkarten und 6 256
freigegebene Aufgaben** – nie ausgegeben, nie geprüft. In der Probearbeit stammten 13 der 30 BE aus
zwei solchen Themen; erreicht wurde davon 1 BE.

Vorschlag: je Lernkarte eine Stufe-3-Aufgabe als Nachweis. Richtig → `gesetzt`. Falsch → Block
normal öffnen. Kosten: 144 Aufgaben einmalig statt null. Gilt für jedes Fach, in dem Kinder quer
einsteigen – in Latein wäre es dieselbe Lage ab dem zweiten Lernjahr.

### V2 Antwortform-Quote je Lernkarte

Von 27 289 freigegebenen Aufgaben haben **20 die Form `text`** (0,07 %) und **81 `markierung`**
(0,3 %). Gegenüber 14 469 `zahl`, 8 512 `auswahl`, 4 127 `luecken`. In der nachgebauten Arbeit
verlangten **8 von 30 BE** freies Begründen und farbiges Markieren – 27 %.

Noch deutlicher auf der Lernkarte, an der es scheiterte:

| Die Arbeit verlangt | Die App bietet auf derselben Lernkarte |
|---|---|
| Gliederungsbaum zeichnen | 40 Aufgaben, davon 33 zum Ankreuzen |
| in Worten erklären | 39 Aufgaben, davon 30 zum Ankreuzen |
| selbst einen Term aufstellen | 84 Aufgaben: 32 Zahleneingabe, 44 Lücken, 8 Auswahl, **0 frei** |
| einen Fehler beschreiben | 26 Übungen, davon 19 Auswahl und 7 Zahl, **0 Text** |

Vorschlag als maschinelle Regel **R4**: Jede Lernkarte mit `g`-Art `begruenden`, `darstellung`
oder `fehler` braucht mindestens eine Aufgabe in der Form `text` **und** eine in `markierung`.
Prüfbar wie R1–R3. Für `text` braucht es eine Bewertung – entweder serverseitig oder, als
kleinere Stufe, Auswahl-Aufgaben vom Typ „Welche Begründung trägt?" mit echten Fehlbegründungen
als Ablenker.

### V3 Prüfungsmodus mit Gesamtzeit und Überblick

Die App zeigt eine Aufgabe nach der anderen, ohne Gesamtzeit und ohne Sicht auf das, was noch
kommt. Eine Arbeit mit acht Aufgaben in 45 Minuten verlangt eine Fähigkeit, die darin nicht
vorkommt. In der Probearbeit wurden so **7,5 BE verschenkt** – an Aufgaben, die das Kind ohne
Zeitgrenze löst. Das ist der Unterschied zwischen Note 4 und Note 2.

Vorschlag: ein Modus „Probearbeit" – alle Aufgaben auf einer Seite, eine Uhr, freie Reihenfolge,
Markierung „später noch einmal". Am Ende nicht nur Punkte, sondern **die Zeit je Aufgabe**. Das ist
dieselbe Mechanik für jedes Fach.

### V4 Fachwörter vor dem ersten Gebrauch erklären

Siehe `fachbegriffe-rollen.md`: 47 Stellen in 88 Aufgaben benutzen ein Wort, das im Bestand nicht
oder nur später erklärt ist. In der Probearbeit war **der einzige Fehler im sonst vollständigen
Gliederungsbaum genau ein solches Wort**: „Summe" statt „2. Summand". Minuend, Subtrahend, Dividend
und Divisor hat das Kind richtig verwendet – aus dem Schulunterricht, nicht aus der App; die App
erklärt keines davon.

Vorschlag: R3 verbindlich, die 20 Wörter aus `ergaenzungen.json` nachtragen. In jedem Fach gilt
dasselbe: ein Fachwort, das eine Aufgabe benutzt, muss in derselben Lernkarte oder davor erklärt
sein.

### V5 Der Schritt vom Beispiel zum Allgemeinen als eigene Aufgabenform

Zwei verschiedene Kinder, dieselbe Aufgabe, derselbe Fehler: beide haben am abgebildeten Beispiel
abgezählt und eine **Zahl** statt eines **Terms** hingeschrieben. Das eine Kind baute aus den
Bildzahlen eine Formel, die nur für dieses eine Bild stimmt.

Vorschlag: Figuren- und Musteraufgaben immer mit **zwei** Beispielgrößen zeigen. Dann fällt ein am
Bild abgelesener Term sofort durch. Dazu eine Aufgabenform „Prüfe den Term an einem zweiten
Beispiel". Für Latein wäre das Gegenstück: Regel statt Einzelform.

### V6 Keine neue Aufgabenform ohne Abgleich mit einer echten Arbeit

Die drei Lücken in V2 wären vor dem Bauen sichtbar gewesen, wenn die Aufgabenformen einmal gegen
eine echte Arbeit gehalten worden wären. Vorschlag: Zu jedem Fach und jeder Jahrgangsstufe liegt
eine nachgebaute Arbeit im Bestand; neue Lernkarten werden dagegen geprüft, bevor sie freigegeben
werden.

## Teil B – explizit für dieses Schuljahr

Gemessen über die nächsten acht offenen Blöcke beider Routen (Jahrgangsstufe 5 und 8):

| | Jgst. 5 | Jgst. 8 | zusammen |
|---|---|---|---|
| Themen | 9 | 12 | 21 |
| Lernkarten | 54 | 78 | **132** |
| freigegebene Aufgaben | 2 642 | 3 895 | **6 537** |
| davon `text` | 0 | 0 | **0** |
| davon `markierung` | 0 | 1 | **1** |

In dem, was beide Kinder dieses Schuljahr noch durcharbeiten, gibt es **keine einzige Aufgabe zum
Begründen und eine einzige zum Markieren**. Das ist nicht eine Lücke am Rand, das ist der Normalfall.

**Arbeitspaket für dieses Schuljahr, in dieser Reihenfolge:**

1. **264 Aufgaben** für die 132 anstehenden Lernkarten – je Lernkarte eine `text`- und eine
   `markierung`-Aufgabe (V2). Das größte Paket und der größte Hebel.
2. **144 Nachweis-Aufgaben** für die `kann_schon`-Lernkarten der Jahrgangsstufe-8-Route (V1).
   Erst damit weiß die App, was der Quereinsteiger wirklich kann.
3. **20 Worterklärungen** nachtragen und `termaufbau` vor `punkt_strich` ziehen (V4). Räumt
   37 der 47 R3-Stellen ab und kostet am wenigsten.
4. **Probearbeits-Modus** (V3), danach je Kind vier Probearbeiten im Schuljahr, zeitlich wie eine
   echte Schulaufgabe.
5. **Zwei Beispielgrößen** in allen Figuren- und Musteraufgaben der 132 Lernkarten (V5).

## Nicht geprüft

- Ob `kann_schon` absichtlich so gesetzt wird (`schule.regel` nicht gelesen).
- Ob eine serverseitige Bewertung freier Texte machbar ist. V2 ist auch ohne sie umsetzbar,
  dann aber schwächer.
- Lehrplanbelege: die Zuordnung der Themen zu Jahrgangsstufen stammt aus dem Feld `klasse` der
  Inhaltsdateien, nicht aus dem LehrplanPLUS.

## Annahmen

- Die Punkteverteilung innerhalb der Teilaufgaben der Probearbeit ist meine Aufteilung; die
  Blockpunkte folgen der Vorlage.
- „Was dieses Schuljahr ansteht" = Routen-Positionen 2 bis 9 beider Routen, Stand 7.12.2026.
  Eine Routenänderung verschiebt die Zahlen.
