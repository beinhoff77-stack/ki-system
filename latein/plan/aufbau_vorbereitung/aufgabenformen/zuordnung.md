# Zuordnung der Buch-Übungen und Lernziele zu App-Aufgabenformen

Stand 13.12.2026. Skripte: `skripte/zuordnung.py` (Rechnung), `skripte/zuordnung_md.py` (diese Datei). Alle Einzelzuordnungen: `zuordnung.json`. Formen und Einstufung: `katalog.md`.

**Kennzeichnung:** *gezählt* = aus den Daten per Skript gezählt; *Urteil* = meine Regeln und Einstufungen (Schlüsselwörter in Tätigkeit/Lösungsart); *Annahme* = nicht aus den Daten.

## 0. So wurde zugeordnet (Urteil)

- Aus `loesungsart` jeder Übung werden die Tätigkeiten herausgelesen (übersetzen, bestimmen, zuordnen, …). Jede Tätigkeit ist ein **Teil**. Aus dem Text `taetigkeit` wird je Teil verfeinert: Wird ein Wort, ein Satz oder ein Text übersetzt? Ist es eine Funktion im Satz oder eine Form? Ist es Recherche oder Gruppenarbeit?
- Jeder Teil bekommt eine Form A01–A20 (Katalog) und damit S, S+, K oder N. **N** ist eine vierte Klasse, die der Auftrag nicht nannte: Recherche, Gruppenarbeit, mündlich, Basteln, Vermutungen ohne Soll-Lösung. Das lässt sich nicht sinnvoll in der App prüfen, hat aber auch nichts mit dem Sprachmodell zu tun. Ohne N würden diese Übungen die Anteile verfälschen.
- **Klasse der Übung = schwerste Klasse ihrer Teile** (K vor S+ vor S; N nur, wenn alle Teile N sind). Das ist streng: Eine Übung mit neun einfachen Teilen und einer Satzübersetzung zählt als K.
- **Mit Ersatz:** Für jeden K-Teil gibt es eine nächstbeste S/S+-Form (z. B. Satzübersetzung → Baustein-Übersetzung A09). Sie übt dasselbe nur teilweise (siehe Katalog). Die Spalte „mit Ersatz“ zeigt, wie viele Übungen ohne Sprachmodell wenigstens ersatzweise übbar sind.
- **Eigene Stichprobe (Urteil):** 45 zufällig gezogene Übungen von Hand gesichtet: 41 stimmig, 4 diskutabel (9 %), z. B. Fremdwort-Rückführung (nach der Sichtung verbessert), Mindmap-Teil, Berichtigen auf Deutsch oder Latein. Nicht alle 886 sind von Hand geprüft; die Anteile haben deshalb eine Unsicherheit von grob ±5 Prozentpunkten (Annahme).

## 1. Gesamt (gezählt)

**Übungen** (Klasse = schwerste Klasse der Teile):

| | Anzahl | S | S+ | K | N (nicht in App) |
|---|---|---|---|---|---|
| alle 886 Übungen | 886 | 214 (24 %) | 162 (18 %) | 461 (52 %) | 49 (6 %) |

**Teile** (1 475 Teile aus 886 Übungen):

| | Teile | S | S+ | K | N |
|---|---|---|---|---|---|
| alle Teile | 1475 | 684 (46 %) | 190 (13 %) | 510 (35 %) | 91 (6 %) |

**Mit Ersatzformen** (jeder K-Teil durch seine nächstbeste S/S+-Form ersetzt): S 368, S+ 469, K 0, N 49. Das heißt: Für **jede** app-taugliche Übung gibt es eine Form ohne Sprachmodell, aber bei 461 Übungen prüft sie nur einen Teil dessen, was das Buch verlangt (freie Formulierung, Begründung).

## 2. Je Band (gezählt)

| | Anzahl | S | S+ | K | N (nicht in App) |
|---|---|---|---|---|---|
| Band 1 | 413 | 115 (28 %) | 62 (15 %) | 191 (46 %) | 45 (11 %) |
| Band 2 | 278 | 67 (24 %) | 39 (14 %) | 169 (61 %) | 3 (1 %) |
| Band 3 | 195 | 32 (16 %) | 61 (31 %) | 101 (52 %) | 1 (1 %) |

Je Band und Art der Aufgabe:

| | Anzahl | S | S+ | K | N (nicht in App) |
|---|---|---|---|---|---|
| Band 1: Lektionsübung | 227 | 79 (35 %) | 39 (17 %) | 105 (46 %) | 4 (2 %) |
| Band 1: Üben und Vertiefen (zwischen den Lektionen) | 79 | 23 (29 %) | 21 (27 %) | 32 (41 %) | 3 (4 %) |
| Band 1: Sach-/Textaufgabe (Zusatzlesetexte) | 107 | 13 (12 %) | 2 (2 %) | 54 (50 %) | 38 (36 %) |
| Band 2: Lektionsübung | 205 | 45 (22 %) | 28 (14 %) | 130 (63 %) | 2 (1 %) |
| Band 2: Üben und Vertiefen (zwischen den Lektionen) | 73 | 22 (30 %) | 11 (15 %) | 39 (53 %) | 1 (1 %) |
| Band 3: Lektionsübung | 137 | 25 (18 %) | 41 (30 %) | 70 (51 %) | 1 (1 %) |
| Band 3: Üben und Vertiefen (zwischen den Lektionen) | 58 | 7 (12 %) | 20 (34 %) | 31 (53 %) | 0 (0 %) |

## 3. Je Lektion (nur Lektionsübungen, gezählt)

Zahlen in Klammern: Anteil an den Übungen der Lektion. Zwischenabschnitte (Üben/Vertiefen) stehen in Abschnitt 4.

| Lektion | Übungen | S | S+ | K | N |
|---|---|---|---|---|---|
| B1-L01 | 8 | 3 (38 %) | 1 (12 %) | 4 (50 %) | 0 (0 %) |
| B1-L02 | 12 | 3 (25 %) | 2 (17 %) | 7 (58 %) | 0 (0 %) |
| B1-L03 | 9 | 1 (11 %) | 3 (33 %) | 5 (56 %) | 0 (0 %) |
| B1-L04 | 9 | 4 (44 %) | 3 (33 %) | 2 (22 %) | 0 (0 %) |
| B1-L05 | 11 | 5 (45 %) | 2 (18 %) | 4 (36 %) | 0 (0 %) |
| B1-L06 | 9 | 2 (22 %) | 4 (44 %) | 3 (33 %) | 0 (0 %) |
| B1-L07 | 9 | 4 (44 %) | 3 (33 %) | 2 (22 %) | 0 (0 %) |
| B1-L08 | 9 | 3 (33 %) | 0 (0 %) | 5 (56 %) | 1 (11 %) |
| B1-L09 | 8 | 2 (25 %) | 1 (12 %) | 5 (62 %) | 0 (0 %) |
| B1-L10 | 9 | 3 (33 %) | 1 (11 %) | 5 (56 %) | 0 (0 %) |
| B1-L11 | 11 | 5 (45 %) | 0 (0 %) | 6 (55 %) | 0 (0 %) |
| B1-L12 | 9 | 3 (33 %) | 2 (22 %) | 4 (44 %) | 0 (0 %) |
| B1-L13 | 9 | 3 (33 %) | 2 (22 %) | 3 (33 %) | 1 (11 %) |
| B1-L14 | 8 | 4 (50 %) | 1 (12 %) | 3 (38 %) | 0 (0 %) |
| B1-L15 | 9 | 3 (33 %) | 2 (22 %) | 4 (44 %) | 0 (0 %) |
| B1-L16 | 8 | 2 (25 %) | 0 (0 %) | 6 (75 %) | 0 (0 %) |
| B1-L17 | 8 | 2 (25 %) | 1 (12 %) | 4 (50 %) | 1 (12 %) |
| B1-L18 | 8 | 2 (25 %) | 1 (12 %) | 5 (62 %) | 0 (0 %) |
| B1-L19 | 10 | 4 (40 %) | 4 (40 %) | 2 (20 %) | 0 (0 %) |
| B1-L20 | 8 | 3 (38 %) | 1 (12 %) | 4 (50 %) | 0 (0 %) |
| B1-L21 | 9 | 4 (44 %) | 2 (22 %) | 3 (33 %) | 0 (0 %) |
| B1-L22 | 8 | 2 (25 %) | 1 (12 %) | 5 (62 %) | 0 (0 %) |
| B1-L23 | 9 | 3 (33 %) | 1 (11 %) | 5 (56 %) | 0 (0 %) |
| B1-L24 | 10 | 3 (30 %) | 0 (0 %) | 7 (70 %) | 0 (0 %) |
| B1-L25 | 10 | 6 (60 %) | 1 (10 %) | 2 (20 %) | 1 (10 %) |
| B2-L26 | 12 | 4 (33 %) | 0 (0 %) | 8 (67 %) | 0 (0 %) |
| B2-L27 | 12 | 2 (17 %) | 2 (17 %) | 8 (67 %) | 0 (0 %) |
| B2-L28 | 9 | 1 (11 %) | 0 (0 %) | 7 (78 %) | 1 (11 %) |
| B2-L29 | 8 | 4 (50 %) | 0 (0 %) | 3 (38 %) | 1 (12 %) |
| B2-L30 | 11 | 4 (36 %) | 1 (9 %) | 6 (55 %) | 0 (0 %) |
| B2-L31 | 9 | 2 (22 %) | 1 (11 %) | 6 (67 %) | 0 (0 %) |
| B2-L32 | 8 | 1 (12 %) | 2 (25 %) | 5 (62 %) | 0 (0 %) |
| B2-L33 | 10 | 2 (20 %) | 2 (20 %) | 6 (60 %) | 0 (0 %) |
| B2-L34 | 8 | 1 (12 %) | 2 (25 %) | 5 (62 %) | 0 (0 %) |
| B2-L35 | 7 | 1 (14 %) | 1 (14 %) | 5 (71 %) | 0 (0 %) |
| B2-L36 | 10 | 2 (20 %) | 2 (20 %) | 6 (60 %) | 0 (0 %) |
| B2-L37 | 6 | 0 (0 %) | 1 (17 %) | 5 (83 %) | 0 (0 %) |
| B2-L38 | 6 | 3 (50 %) | 0 (0 %) | 3 (50 %) | 0 (0 %) |
| B2-L39 | 7 | 2 (29 %) | 0 (0 %) | 5 (71 %) | 0 (0 %) |
| B2-L40 | 7 | 1 (14 %) | 0 (0 %) | 6 (86 %) | 0 (0 %) |
| B2-L41 | 7 | 1 (14 %) | 0 (0 %) | 6 (86 %) | 0 (0 %) |
| B2-L42 | 8 | 3 (38 %) | 3 (38 %) | 2 (25 %) | 0 (0 %) |
| B2-L43 | 9 | 0 (0 %) | 3 (33 %) | 6 (67 %) | 0 (0 %) |
| B2-L44 | 7 | 0 (0 %) | 2 (29 %) | 5 (71 %) | 0 (0 %) |
| B2-L45 | 7 | 1 (14 %) | 0 (0 %) | 6 (86 %) | 0 (0 %) |
| B2-L46 | 7 | 3 (43 %) | 2 (29 %) | 2 (29 %) | 0 (0 %) |
| B2-L47 | 8 | 2 (25 %) | 0 (0 %) | 6 (75 %) | 0 (0 %) |
| B2-L48 | 7 | 2 (29 %) | 2 (29 %) | 3 (43 %) | 0 (0 %) |
| B2-L49 | 9 | 2 (22 %) | 2 (22 %) | 5 (56 %) | 0 (0 %) |
| B2-L50 | 6 | 1 (17 %) | 0 (0 %) | 5 (83 %) | 0 (0 %) |
| B3-L51 | 10 | 5 (50 %) | 2 (20 %) | 3 (30 %) | 0 (0 %) |
| B3-L52 | 7 | 1 (14 %) | 3 (43 %) | 3 (43 %) | 0 (0 %) |
| B3-L53 | 7 | 0 (0 %) | 3 (43 %) | 4 (57 %) | 0 (0 %) |
| B3-L54 | 8 | 0 (0 %) | 1 (12 %) | 7 (88 %) | 0 (0 %) |
| B3-L55 | 7 | 1 (14 %) | 5 (71 %) | 1 (14 %) | 0 (0 %) |
| B3-L56 | 9 | 4 (44 %) | 1 (11 %) | 4 (44 %) | 0 (0 %) |
| B3-L57 | 8 | 2 (25 %) | 1 (12 %) | 5 (62 %) | 0 (0 %) |
| B3-L58 | 9 | 1 (11 %) | 4 (44 %) | 4 (44 %) | 0 (0 %) |
| B3-L59 | 7 | 1 (14 %) | 4 (57 %) | 2 (29 %) | 0 (0 %) |
| B3-L60 | 7 | 1 (14 %) | 2 (29 %) | 3 (43 %) | 1 (14 %) |
| B3-L61 | 8 | 2 (25 %) | 2 (25 %) | 4 (50 %) | 0 (0 %) |
| B3-L62 | 8 | 2 (25 %) | 3 (38 %) | 3 (38 %) | 0 (0 %) |
| B3-L63 | 7 | 1 (14 %) | 1 (14 %) | 5 (71 %) | 0 (0 %) |
| B3-L64 | 8 | 1 (12 %) | 2 (25 %) | 5 (62 %) | 0 (0 %) |
| B3-L65 | 7 | 1 (14 %) | 2 (29 %) | 4 (57 %) | 0 (0 %) |
| B3-L66 | 7 | 1 (14 %) | 3 (43 %) | 3 (43 %) | 0 (0 %) |
| B3-L67 | 6 | 0 (0 %) | 1 (17 %) | 5 (83 %) | 0 (0 %) |
| B3-L68 | 7 | 1 (14 %) | 1 (14 %) | 5 (71 %) | 0 (0 %) |

## 4. Zwischenabschnitte (Üben und Vertiefen, Sach-/Textaufgaben; gezählt)

Kennung = Band und Seitenangabe des Abschnitts im Buch (Z26-30 = Abschnitt zu den Lektionen 26–30 usw.).

| Abschnitt | Aufgaben | S | S+ | K | N |
|---|---|---|---|---|---|
| B1-Z32 | 5 | 0 | 0 | 3 | 2 |
| B1-Z33 | 4 | 0 | 0 | 1 | 3 |
| B1-Z34 | 3 | 0 | 1 | 2 | 0 |
| B1-Z35 | 16 | 9 | 2 | 4 | 1 |
| B1-Z37 | 5 | 0 | 0 | 4 | 1 |
| B1-Z58 | 5 | 0 | 0 | 3 | 2 |
| B1-Z59 | 7 | 0 | 0 | 3 | 4 |
| B1-Z60 | 1 | 0 | 0 | 1 | 0 |
| B1-Z61 | 16 | 6 | 5 | 5 | 0 |
| B1-Z63 | 5 | 1 | 0 | 3 | 1 |
| B1-Z84 | 5 | 0 | 0 | 2 | 3 |
| B1-Z85 | 4 | 1 | 0 | 0 | 3 |
| B1-Z86 | 2 | 0 | 0 | 0 | 2 |
| B1-Z87 | 17 | 3 | 6 | 8 | 0 |
| B1-Z89 | 4 | 2 | 0 | 2 | 0 |
| B1-Z90 | 3 | 1 | 0 | 2 | 0 |
| B1-Z116 | 5 | 0 | 0 | 5 | 0 |
| B1-Z117 | 3 | 0 | 0 | 1 | 2 |
| B1-Z118 | 10 | 4 | 0 | 2 | 4 |
| B1-Z119 | 17 | 3 | 4 | 9 | 1 |
| B1-Z121 | 3 | 1 | 0 | 2 | 0 |
| B1-Z122 | 3 | 1 | 0 | 2 | 0 |
| B1-Z136 | 5 | 0 | 0 | 4 | 1 |
| B1-Z137 | 11 | 0 | 1 | 5 | 5 |
| B1-Z139 | 1 | 0 | 0 | 0 | 1 |
| B1-Z140 | 10 | 1 | 3 | 6 | 0 |
| B1-Z141 | 4 | 1 | 0 | 2 | 1 |
| B1-Z142 | 9 | 1 | 0 | 5 | 3 |
| B1-Z148 | 3 | 1 | 1 | 0 | 1 |
| B2-Z26-30 | 19 | 6 | 3 | 10 | 0 |
| B2-Z31-35 | 16 | 5 | 2 | 9 | 0 |
| B2-Z36-39 | 13 | 5 | 3 | 5 | 0 |
| B2-Z40-42 | 10 | 2 | 2 | 6 | 0 |
| B2-Z43-44 | 6 | 1 | 1 | 4 | 0 |
| B2-Z45-50 | 9 | 3 | 0 | 5 | 1 |
| B3-Z51-54 | 15 | 0 | 8 | 7 | 0 |
| B3-Z55-58 | 12 | 1 | 3 | 8 | 0 |
| B3-Z59-63 | 15 | 5 | 5 | 5 | 0 |
| B3-Z64-68 | 16 | 1 | 4 | 11 | 0 |

## 5. Welche Formen kommen wie oft vor (gezählt: Teile)

| Form | Name | Klasse | Teile |
|---|---|---|---|
| A12 | Freie Übersetzung eines Satzes | K | 240 |
| A14 | Freie Erklärung/Begründung | K | 219 |
| A03 | Zuordnen (Paare, Gruppen, Bild) | S | 202 |
| A07 | Form tippen (genau eine Lösung) | S | 194 |
| A11 | Kurze freie Eingabe, geschlossene Lösungsmenge | S+ | 180 |
| A20 | Außerhalb der App (Recherche, Gruppe, mündlich, Basteln) | N | 91 |
| A01 | Auswahl (eine richtige) | S | 77 |
| A06 | Form bestimmen (antippen) | S | 64 |
| A02 | Auswahl (mehrere richtige) | S | 58 |
| A13 | Freie Übersetzung eines Textes | K | 51 |
| A05 | Lückentext mit Auswahl | S | 48 |
| A08 | Satzglieder/Wörter im lateinischen Satz markieren | S | 32 |
| A18 | Lateinischen Satz aus Wortbausteinen bauen | S+ | 10 |
| A17 | Übersetzung korrigieren (Fehler antippen, Ersatz wählen) | S | 5 |
| A04 | Reihenfolge | S | 4 |

A09, A10, A15, A16 und A19 kommen in dieser Zählung nicht als Hauptform vor: Sie sind App-Neuschöpfungen ohne Gegenstück im Buch und dienen als Ersatz- oder Zusatzformen (A09, A15 als Ersatz für K-Teile).

## 6. Lernziele: Welche S-Form übt und misst sie, wo braucht es K?

**Regel (Urteil):** Je Kann-Ziel entscheidet seine Stufe (erkennen/bilden/übersetzen) und die Art des Schritts (Formenlehre = *form*, Satzlehre = *satz*) über die Hauptform.

| Stufe | Schritt | Hauptform (Messung) | Zusatzformen (Einüben) | Klasse | Braucht zusätzlich K? |
|---|---|---|---|---|---|
| erkennen | Form | A06 Form bestimmen | A03 Zuordnen, A01 Auswahl der Lesart | S | nein |
| erkennen | Satz | A08 Markieren / A01, A02 Auswahl der Konstruktion | | S | nein |
| bilden | Form | A07 Form tippen | A05 Lücke mit Auswahl (vorher), A03 | S | nein |
| bilden | Satz (lateinisch) | A18 lateinischen Satz aus Bausteinen bauen | A05, A04 | S+ | nein |
| bilden | Satz (deutsche Wiedergabe) | A09 Baustein-Übersetzung | A18, A05 | S+ | teilweise (eigene Formulierung) |
| übersetzen | Form | A11 kurze Eingabe gegen Buchbedeutungen / A01 | A03, A10 | S+ | nein |
| übersetzen | Satz | A09 Baustein-Übersetzung (misst die Entscheidung) | A10 Gitter, A01, A17 Übersetzung korrigieren | S+ | teilweise: freie Formulierung und Einbettung im Text nur mit K (A12/A13) |
| übersetzen | Satz, Ziel verlangt freie Wiedergabe | A09 prüft nur vorgegebene Wiedergaben | | S+ | **nur K** (5 Ziele, Liste unten) |

Gezählt über 496 Kann-Ziele:

| Stufe | Ziele | Hauptform S | Hauptform S+ | K nein | K teilweise | nur K |
|---|---|---|---|---|---|---|
| erkennen | 203 | 203 | 0 | 203 | 0 | 0 |
| bilden | 127 | 88 | 39 | 123 | 4 | 0 |
| uebersetzen | 166 | 0 | 166 | 63 | 98 | 5 |
| gesamt | 496 | 291 | 205 | 389 | 102 | 5 |

Je Band:

| Band | Ziele | Hauptform S | Hauptform S+ | K nein | K teilweise | nur K |
|---|---|---|---|---|---|---|
| 1 | 177 | 122 | 55 | 146 | 31 | 0 |
| 2 | 211 | 104 | 107 | 163 | 47 | 1 |
| 3 | 108 | 65 | 43 | 80 | 24 | 4 |

**Wortschatz-Ziele (67):** Hauptform A19 Karteikarte (Selbsteinschätzung, nicht prüfend), geprüft mit A11 (deutsche Bedeutung tippen, Buchbedeutungen), A01, A03, A07 (lateinisches Wort tippen), im Satz A09. Alle S/S+; K nicht nötig.

**Zusatzziele (5 aufgenommene, `zusatzziele.json`):**

| Kürzel | Ziel | Formen | Klasse |
|---|---|---|---|
| FW | Fremd- und Lehnwörter auf das lateinische Wort zurückführen | A03, A01, A11 | S/S+ |
| WA | Wortarten bestimmen und unterscheiden | A01, A03, A06 | S |
| WB | Wortbildung: Wörter in Bestandteile zerlegen und unbekannte Wörter erschließen | A03, A08, A07, A11 | S/S+ |
| RW | Wendungen aus dem Wortschatz übersetzen und im Satz anwenden | A03, A01, A09, A11 | S/S+ |
| IN | Römische Zahlzeichen lesen, schreiben und anwenden | A07, A01, A03 | S |

### Ziele, die sich nur mit K sinnvoll messen lassen (Urteil, 5 von 496)

Kriterium: Das Ziel verlangt ausdrücklich eine freie oder sinngemäße deutsche Wiedergabe, für die es keine geschlossene Lösungsmenge gibt. Die S-Formen können dann nur prüfen, ob das Kind aus vorgegebenen Möglichkeiten eine passende wählt, nicht, ob es selbst eine gute findet.

| Ziel-ID | Stufe | Wortlaut |
|---|---|---|
| Z-B2-L42-G2S-2 | uebersetzen | Wendungen wie gaudiō/honōrī/auxiliō/odiō/cūrae/cordī esse, crīminī/vitiō dare, auxiliō venīre usw. frei übersetzen |
| Z-B3-L55-G2S-2 | uebersetzen | Das erweiterte Gerundium frei übersetzen (zu-Infinitiv, 'indem/dadurch dass', 'während', 'um ... zu'). |
| Z-B3-L61-G1S-2 | uebersetzen | mit 'von ...' oder freier mit Adjektiv/Adverb übersetzen, auch mit esse |
| Z-B3-L61-G2S-2 | uebersetzen | Mengenausdruck + Genitiv sinngemäß übersetzen ('wenig Geld', 'wer von den Menschen') |
| Z-B3-L68-G2S-2 | uebersetzen | verschränkten Relativsatz frei übersetzen (zwei Sätze, 'von', Einschub, Adverb, Präpositionalausdruck) |

### Ziele, bei denen K das Ziel ergänzt, aber nicht ersetzt (102, „teilweise“)

Alle Übersetzungsziele der Satzlehre (Stufe übersetzen) plus vier Ziele „deutsche Wiedergabe bilden“. Die S+-Form (Baustein-Übersetzung) misst, ob das Kind die richtige Konstruktion und das richtige Tempus/Kasus-Ergebnis wählt. K braucht man erst für die eigene Formulierung im ganzen Satz/Text (Stufe „anwenden im Text“ und Probe-Schulaufgabe). Einzelliste in `zuordnung.json` (Feld `k_noetig`).

### Ziele, die im Buch nur durch K-Übungen geübt werden (gezählt)

Von den 496 Kann-Zielen haben 31 keine zugeordnete Buchübung und 180 nur Buchübungen der Klasse K (also nur Satz-/Textübersetzung oder freies Erklären). Für diese 180 Ziele muss die App eigene S-Aufgaben liefern, wenn das Sprachmodell wegfällt. Alle IDs: `zuordnung.json`, Feld `ziele_nur_k_uebungen_im_buch`.

| Band | Ziele nur mit K-Buchübungen | Ziele ohne Buchübung |
|---|---|---|
| 1 | 42 | 11 |
| 2 | 100 | 15 |
| 3 | 38 | 5 |

Grenze: Die Zuordnung Übung ↔ Ziel (Fassung 2) ist teils „mittel“ sicher; „keine Übung“ heißt nicht „nie geübt“, nur „nicht zugeordnet“.

## 7. Grenzen

- Die Klassen S/S+/K sind **Urteil** über die Form, nicht über die tatsächliche Verlässlichkeit. Gemessen ist nur die Variantenliste (51 von 120 richtigen Antworten erkannt) und die Baustein-Probe (bausteine.md); S-Formen wie A07 oder A06 sind nicht an Kinderantworten erprobt.
- Der Teil „frei schreiben/erklären“ ist oft ein Gesprächsanlass ohne richtig/falsch (Stellungnahme, Wirkung, Vermutung); ein Sprachmodell kann ihn zwar bewerten, es gibt aber keine Soll-Lösung. Er ist hier als K gezählt (Stellungnahme/Wirkung) oder N (Vermutung).
- Die Zuordnung nutzt nur `loesungsart` und `taetigkeit`; den Buchtext der Aufgaben gibt es nicht.
