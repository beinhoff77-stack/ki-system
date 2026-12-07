# Rollennamen der Rechenarten – Befund und Vorschlag

**Vorschlag von mathe-profi, Entscheidung beim Projektleiter.** Gilt für alle Chats, die Erklärungen
oder Aufgaben schreiben. Stand 7.12.2026. Maschinenlesbar: `inhalte/mathe-profi/fachbegriffe-rollen/`
(`ergaenzungen.json` im Format von `erklaerung-ergaenzungen-vorschlag.json`, `pruefen.py` für die Messung).

Anlass: Der Nutzer fragte, wo sein Sohn in unseren Unterlagen „Faktor · Faktor = Produkt“ findet.
Antwort: nirgends. Gemessen über 683 Etappen und 27 289 freigegebene Aufgaben.

## Befund 1 – fünf Rollennamen sind im Bestand nicht erklärt

| Wort | Worterklärung in Etappen | in Aufgaben als Antwort | in Aufgabentexten |
|---|---|---|---|
| Summand | 1 (`funktionen.reihen/verstehen`, **kein Gym-Wert**, Route-Platz 409) | 16 | 18 |
| Minuend | **0** | 0 | 0 |
| Subtrahend | **0** | 1 | 0 |
| Dividend | **0** | 0 | 1 |
| Divisor | **0** | 0 | 0 |
| Potenzwert | **0** | 0 | 0 |

Das Wort **Potenzwert** kommt im ganzen Bestand nicht vor; wir schreiben „Wert der Potenz“ (2 Stellen).
In Schulaufgaben und Schulbüchern steht „Potenzwert“. Ebenso fehlt **Wurzelwert** (0 Stellen).

## Befund 2 – 88 Aufgaben benutzen ein Wort, das das Kind nicht nachschlagen kann

`pruefen.py` prüft 26 698 Aufgaben in 97 Themen gegen eine Liste von 24 Fachbegriffen und trennt
zwei Stufen. **A (Mangel): 47 Stellen in 88 Aufgaben** – das Wort ist nirgends erklärt oder nur in
einem Thema, das später oder gar nicht einsortiert ist. **B (Hinweis): 531 Stellen in 1 526
Aufgaben** – das Wort ist erklärt, aber in einem anderen Thema; eine Wiederholung in der eigenen
Wortliste wäre besser, ist aber keine Lücke.

Die 47 A-Stellen nach Wort: **Summand 36**, Term 5, Summe 2, Gegenzahl 2, Divisor 2, Differenz 1,
Produkt 1, Dividend 1, Subtrahend 1. Ein einziges Wort macht also drei Viertel des Mangels.

## Befund 3 – Aufgaben fragen nach Wörtern, die ihre eigene Lernkarte nicht erklärt

- `terme.aufstellen / struktur` (Gym 7): Die richtige Antwort einer Aufgabe lautet
  „eine Differenz, deren **Subtrahend** ein Produkt ist“. Die Wortliste der Etappe erklärt nur
  Term, Termart, Produkt. Eine weitere Aufgabe nennt im Text den **Dividenden**.
- `zahlen.rechengesetze / termaufbau` (Gym 5): Die **Regel der Etappe selbst** sagt „Plus: Summe,
  minus: Differenz, mal: Produkt, geteilt: Quotient“ – die Wortliste erklärt nur Term, Summe, Produkt.
  **Differenz und Quotient fehlen in derselben Etappe, die sie benutzt.**
- `Summand` trifft ein Kind in **36 Lernkarten** von Klasse 5 bis 10, darunter
  `zahlen.teilbarkeit/neunerregel`, `zahlen.ganz/ketten`, `gleichungen.linear/probe`,
  `terme.bruchterme/kuerzen`. Erklärt ist das Wort nur in `funktionen.reihen/verstehen` – einem
  Thema **ohne Gym- und ohne RS-Klasse**, das auf Route-Platz 409 liegt. Praktisch: nie.
- **Reihenfolge-Fehler in der ersten Lernkarte der Klasse 5:** In `zahlen.rechengesetze` benutzen
  die Etappen 1 (`punkt_strich`) und 2 (`klammern`) in ihren Aufgaben die Wörter Term, Produkt und
  Differenz. Die Etappe, die sie erklärt (`termaufbau`), ist **Etappe 3**.
- `Gegenzahl` wird in `zahlen.ganz` (Klasse 5) in Aufgaben verwendet, erklärt ist das Wort erst in
  `gleichungen.lgs2` (Klasse 8) und `funktionen.ganzrational` (Klasse 10).

## Befund 4 – Potenz zeigt, wie es gehen muss

Bei den Potenzen stimmt alles: `zahlen.potenzen_basis/schreibweise` (Gym 5) und
`terme.potenzgesetze/potenz_begriff` (Gym 6) erklären **Potenz, Basis und Exponent gemeinsam**, und die
Regel der Etappe nennt das Schema: „Die Basis wird so oft malgenommen, wie der Exponent sagt.
3 · 3 · 3 · 3 = 3⁴.“ Genau dieses Muster fehlt bei Summe, Differenz, Quotient und Wurzel.
Einzige Lücke dort: der Potenzwert.

## V1 – Erklärungen ergänzen (nicht neu schreiben)

Über den vorhandenen Weg EE1 (`erklaerung-ergaenzungen-vorschlag.json`, `tools/erklaerung_sql.py`),
damit kein zweiter Mechanismus entsteht. Sieben Etappen, 20 neue Wörter, Wortlaute in `ergaenzungen.json`:

| Etappe | Gym | was dazukommt |
|---|---|---|
| `zahlen.rechengesetze / termaufbau` | 5 | `schritte`: ein Schritt „Wie die Teile heißen“ mit allen vier Rechenarten; `woerter`: Differenz, Quotient, Summand, Minuend, Subtrahend, Dividend, Divisor, Faktor. **Dazu: diese Etappe vor `punkt_strich` ziehen**, sonst benutzen die Etappen 1 und 2 Wörter, die erst Etappe 3 erklärt |
| `zahlen.ganz / zahlengerade` | 5 | `woerter`: Gegenzahl |
| `terme.aufstellen / struktur` | 7 | `woerter`: Summe, Differenz, Quotient, Subtrahend, Dividend, Divisor |
| `zahlen.potenzen_basis / schreibweise` | 5 | `woerter`: Potenzwert |
| `terme.potenzgesetze / potenz_begriff` | 6 | `woerter`: Potenzwert |
| `zahlen.reell / teilweise` | 9 | `woerter`: Wurzelwert (Radikand steht dort schon) |
| `zahlen.rationale_exponenten / nte_wurzel` | 9 | `woerter`: Radikand, Wurzelwert (Wurzelexponent steht dort schon) |

Der Wortlaut des neuen Schritts in `termaufbau`:

> Jede Rechnung hat Namen für ihre Teile. 3 + 4 = 7: 3 und 4 sind **Summanden**, 7 ist die **Summe**.
> 9 − 4 = 5: 9 ist der **Minuend**, 4 der **Subtrahend**, 5 die **Differenz**. 6 · 7 = 42: 6 und 7 sind
> **Faktoren**, 42 ist das **Produkt**. 12 : 4 = 3: 12 ist der **Dividend**, 4 der **Divisor**,
> 3 der **Quotient**.

## V2 – neue Aufgaben, 24 Stück in vier Lernkarten

Je Lernkarte drei Aufgaben in neuer Form (wie `inhalte/plan/vorrat-auftrag.md` vorgibt), zusätzlich
je drei in der Antwortform `markierung`. Begründung für `markierung`: Von 27 289 freigegebenen
Aufgaben haben nur **81** diese Form (zahl 14 469, auswahl 8 512, luecken 4 127, text 20).
„Markiere den Subtrahenden in 5 − 8x“ füllt also zwei Lücken mit einer Aufgabe.

| Lernkarte | Gym | 3 neue Form | 3 markierung |
|---|---|---|---|
| `zahlen.rechengesetze / termaufbau` | 5 | Umkehren, Fehler-Detektiv, Brücke | Summand, Faktor, Divisor markieren |
| `terme.aufstellen / struktur` | 7 | Lückenweg, Umkehren, Zwei Wege vergleichen | Subtrahend, zweiter Summand, Faktor im Term |
| `zahlen.potenzen_basis / schreibweise` | 5 | Lückenweg, Brücke, Umkehren | Basis, Exponent, Potenzwert |
| `zahlen.reell / teilweise` | 9 | Umkehren, Fehler-Detektiv, Anwenden | Radikand, Wurzelexponent, Wurzelwert |

## V3 – Tafel „Zeichen und Wörter“: Abschnitt „Wie die Teile heißen“

Die 34 Fachwörter der Tafel stehen alphabetisch, ein Wort je Zeile. Dadurch stehen die drei Teile
einer Rechnung nie beieinander. Vorschlag: ein fünfter Abschnitt mit fünf Zeilen (Summe, Differenz,
Produkt, Quotient, Potenz), jede mit Zahlenbeispiel und farbig markierten Rollen – die Felder
`rechnung` und `rolle_im_beispiel` gibt es im Tafel-Format schon.

## R3 – Prüfregel (Ergänzung zu R1/R2 in `aufgabentexte-regeln.md`)

> Nennt eine Aufgabe ein Fachwort in Frage, Antwort oder Lösung, muss das Wort in der Wortliste, der
> Regel oder den Schritten **derselben Lernkarte** erklärt sein – oder in einer Lernkarte, die laut
> `schule.voraussetzung` davor liegt und deren Gym-Klasse kleiner oder gleich ist.

`pruefen.py` setzt R3 um und meldet heute **47 A-Stellen in 88 Aufgaben** und 531 B-Hinweise.
Geprüft werden Frage, Antworten, Lösung, Tipp und Lösungsweg. Der Lauf endet mit Rückgabewert 1,
solange eine A-Stelle offen ist – damit lässt er sich in eine Prüfkette hängen.

Reihenfolge der Arbeit, nach Wirkung: **1.** Summand in `zahlen.rechengesetze/termaufbau`
erklären und `termaufbau` vor `punkt_strich` ziehen – das räumt allein 37 der 47 A-Stellen ab.
**2.** Dividend, Divisor, Subtrahend ergänzen (4 Stellen). **3.** Gegenzahl in `zahlen.ganz`
erklären (2 Stellen). **4.** Potenzwert, Wurzelwert, Radikand nachtragen.

## Nicht geprüft

- Ob die fünf Rollennamen im bayerischen Lehrplan für Gymnasium Klasse 5 verbindlich sind. Die Tafel
  führt sie als „ohne Beleg“. Quelle wäre LehrplanPLUS, nicht gelesen.
- Ob EE1 noch offen ist oder bereits eingespielt wurde. Nicht meine Datei, nur verwiesen.
- Die Wortlaute sind nicht mit einem Kind gegengelesen.

## Annahmen

- „Erklärt“ heißt: das Wort steht in `woerter`, `regel` oder `schritte` derselben Etappe. Vorkommen
  nur im Aufgabentext zählt nicht als Erklärung.
- Die Zählung „in Aufgaben“ sucht das Wort als ganzes Wort, Beugungen auf -en/-s mitgezählt.
