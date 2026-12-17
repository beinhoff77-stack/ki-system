# Sachaufgaben 13 – Nachweis (22 Aufgaben, je zwei Rechenwege, Fehlbilder)

Erzeugt von `tools/sachaufgaben13_nachweis.py` aus `inhalte/generatoren/_sachaufgaben13.py`; nicht von Hand ändern. Prüfen: `python3 -I tools/sachaufgaben13_nachweis.py --pruefen`.
Weg 1 = Ausdruck `c` der Aufgabe, exakt mit Brüchen. Weg 2 = eigene, anders gebaute Rechnung im Skript. Beide müssen dasselbe liefern, sonst bricht das Skript ab.

## 1. Einheit 22 · gleichungen.lgs2 · Etappe loesung_parameter · Stufe 2 · einkleidung · zahl · Platz 342 · Regel id.algebra.gleichung_loesen

Frage: Ein Elektriker verlangt 30 € für die Anfahrt und 40 € pro Stunde. Eine Elektrikerin verlangt nichts für die Anfahrt, aber k € pro Stunde. Für k = 50: Nach wie vielen Stunden kosten beide gleich viel?

- Lösung: **3** Stunden
- Weg 1: `30 / (50 - 40)` = 3
- Weg 2: Tabelle Stunde für Stunde: erst bei 3 h sind 40 · 3 + 30 = 150 und 50 · 3 = 150 gleich (einzige Stelle bis 999 h); Decimal: 30 : (50 − 40) = 3 → 3
- Beide Wege gleich: ja

Fehlbilder:

1. Wert `0.6` – nur durch k geteilt (30 : 50), statt erst k − 40 zu bilden. Nachweis: `30 / 50` = 0,6 ≠ 3.
2. Wert `0.75` – durch den Stundenpreis des Elektrikers geteilt: 30 : 40. Nachweis: `30 / 40` = 0,75 ≠ 3.
3. Wert `10` – nur den Unterschied der Stundenpreise 50 − 40 angegeben. Nachweis: `50 - 40` = 10 ≠ 3.

## 2. Einheit 22 · gleichungen.lgs2 · Etappe loesung_parameter · Stufe 3 · transfer · auswahl · Platz 341 · Regel id.algebra.gleichung_loesen

Frage: Zwei große Wasserbecken werden gleichzeitig gefüllt. In Becken A sind schon 20 Liter, pro Minute kommen 8 Liter dazu. Becken B ist leer, pro Minute kommen k Liter dazu. Für welche k ist nach einiger Zeit in beiden Becken genau gleich viel Wasser?

Optionen: (0) für jedes k über 0 · (1) nur für k = 8 · (2) nur für k > 8 · (3) nur für k < 8

- Lösung: **nur für k > 8** (Option 2)
- Weg 1: 8x + 20 = k · x ⇒ (k − 8) · x = 20 ⇒ x = 20 : (k − 8). Für k = 8 steht da 0 · x = 20: keine Lösung. Für k < 8 wäre x negativ. Nur für k > 8 gibt es einen Zeitpunkt x > 0.
- Weg 2: Durchprobieren k = 1; 4; 7; 8; 8,5; 9; 12; 30 über 10 000 Minuten: B holt A nur für 8,5; 9; 12; 30 ein. Einsetzen von x = 20 : (k − 8) erfüllt die Gleichung, für k < 8 ist x negativ, für k = 8 nicht definiert. → nur für k > 8
- Beide Wege gleich: ja

Fehlbilder:

1. Wert `0` – nicht geprüft, wann k − 8 null oder negativ wird. Nachweis: Option 0 „für jedes k über 0“ ist nicht die Lösung (Option 2; siehe Weg 1 und Weg 2).
2. Wert `1` – genau verkehrt: Für k = 8 steht da 0 · x = 20, das hat keine Lösung. Nachweis: Option 1 „nur für k = 8“ ist nicht die Lösung (Option 2; siehe Weg 1 und Weg 2).
3. Wert `3` – für k < 8 ist k − 8 negativ, also auch x = 20 : (k − 8): kein Zeitpunkt in der Zukunft. Nachweis: Option 3 „nur für k < 8“ ist nicht die Lösung (Option 2; siehe Weg 1 und Weg 2).

## 3. Einheit 58 · geometrie.kreis · Etappe beweis · Stufe 2 · einkleidung · auswahl · Platz 334 · Regel id.geometrie.deckungsgleich

Frage: Ein runder Platz hat den Mittelpunkt M. Am Rand stehen drei Laternen A, B und C; A und B stehen sich genau gegenüber. Tim misst bei C den Winkel zwischen den Richtungen zu A und zu B: 89°. Er sagt: „Dann gilt der Satz des Thales hier nicht.“ Was stimmt?

Optionen: (0) Tim hat recht: Eine Messung von 89° widerlegt den Satz. · (1) Der Satz gilt nur ungefähr: Alles von 89° bis 91° ist erlaubt. · (2) Der Satz ist bewiesen: Der Winkel ist genau 90°, Tim misst ungenau. · (3) Erst wenn man sehr oft 90° misst, ist der Satz bewiesen.

- Lösung: **Der Satz ist bewiesen: Der Winkel ist genau 90°, Tim misst ungenau.** (Option 2)
- Weg 1: A und B stehen sich gegenüber, also ist [AB] ein Durchmesser, und C liegt auf dem Kreis. Der Satz des Thales ist bewiesen (gleich lange Radien, gleichschenklige Dreiecke): Der Winkel bei C ist genau 90°. Messen ist nie ganz genau; 89° ist ein Messfehler, kein Gegenbeispiel.
- Weg 2: vier Punkte C mit Bruch-Koordinaten auf dem Kreis: Skalarprodukt der Richtungen nach A und B ist exakt 0, der Winkel also genau 90° (nie 89°); dazu die Winkelrechnung des Beweises α + β + (α + β) = 180° → Der Satz ist bewiesen: Der Winkel ist genau 90°, Tim misst ungenau.
- Beide Wege gleich: ja

Fehlbilder:

1. Wert `0` – Messfehler mit Gegenbeispiel verwechselt: Ein bewiesener Satz gilt immer. Nachweis: Option 0 „Tim hat recht: Eine Messung von 89° widerlegt den Satz.“ ist nicht die Lösung (Option 2; siehe Weg 1 und Weg 2).
2. Wert `1` – aus der Messungenauigkeit eine Regel gemacht: Der Satz sagt genau 90°. Nachweis: Option 1 „Der Satz gilt nur ungefähr: Alles von 89° bis 91° ist erlaubt.“ ist nicht die Lösung (Option 2; siehe Weg 1 und Weg 2).
3. Wert `3` – Messen liefert nur eine Vermutung; auch viele Messungen sind kein Beweis. Nachweis: Option 3 „Erst wenn man sehr oft 90° misst, ist der Satz bewiesen.“ ist nicht die Lösung (Option 2; siehe Weg 1 und Weg 2).

## 4. Einheit 58 · geometrie.kreis · Etappe beweis · Stufe 2 · einkleidung · zahl · Platz 335 · Regel id.geometrie.deckungsgleich

Frage: Am Rand eines kreisrunden Teichs mit Mittelpunkt M liegen drei Bojen A, B und C. A und B liegen sich genau gegenüber. Von C sind Seile zu A, zu B und zu M gespannt. Der Winkel ∠BAC ist 35° groß. Wie groß ist der Winkel ∠MCB zwischen den Seilen nach M und nach B?

- Lösung: **55** °
- Weg 1: `90 - 35` = 55
- Weg 2: Winkelsumme im Dreieck ABC: β = 180° − 90° − 35° = 55°; Dreieck BMC ist gleichschenklig (MB = MC), also ∠MCB = β = 55°. Koordinaten-Gegenprobe (Fließkomma): ∠BAC = 35°, ∠MCB = 55.000000° → 55
- Beide Wege gleich: ja

Fehlbilder:

1. Wert `35` – den Winkel ∠ACM angegeben (Basiswinkel im Dreieck AMC); gefragt ist ∠MCB. Nachweis: `35` = 35 ≠ 55.
2. Wert `90` – den ganzen Winkel bei C (Satz des Thales) angegeben. Nachweis: `90` = 90 ≠ 55.
3. Wert `70` – den Mittelpunktswinkel ∠BMC = 2 · 35° angegeben. Nachweis: `2 * 35` = 70 ≠ 55.
4. Wert `145` – 180° − 35° gerechnet. Nachweis: `180 - 35` = 145 ≠ 55.

## 5. Einheit 68 · abbildungen.determinanten2 · Etappe umlaufsinn · Stufe 2 · einkleidung · zahl · Platz 0 · Regel id.geometrie.deckungsgleich

Frage: Ein Vermesser läuft die drei Grenzsteine eines Grundstücks in der Reihenfolge A(10 | 20), B(30 | 50), C(40 | 10) ab (Angaben in Metern). Berechne den Flächeninhalt des Grundstücks mit der Determinante aus AB und AC.

- Lösung: **550** m²
- Weg 1: `abs((20) * (-10) - (30) * (30)) / 2` = 550
- Weg 2: Schnürsenkel-Formel über A, B, C: -550 (negativ = im Uhrzeigersinn), Betrag 550; Rechteck 30 · 40 = 1200 minus Eckdreiecke 650 = 550 → 550
- Beide Wege gleich: ja

Fehlbilder:

1. Wert `-550` – Betrag vergessen: Eine Fläche ist nie negativ. Nachweis: `((20) * (-10) - (30) * (30)) / 2` = −550 ≠ 550.
2. Wert `1100` – nicht halbiert: Der Betrag der Determinante gehört zum Parallelogramm. Nachweis: `abs((20) * (-10) - (30) * (30))` = 1100 ≠ 550.
3. Wert `-1100` – die Determinante selbst angegeben. Nachweis: `(20) * (-10) - (30) * (30)` = −1100 ≠ 550.
4. Wert `350` – Vorzeichenfehler in der Determinante: −200 + 900 statt −200 − 900. Nachweis: `abs((20) * (-10) + (30) * (30)) / 2` = 350 ≠ 550.

## 6. Einheit 68 · abbildungen.determinanten2 · Etappe umlaufsinn · Stufe 3 · transfer · auswahl · Platz -1 · Regel id.geometrie.deckungsgleich

Frage: Ein Mähroboter soll den Rand einer dreieckigen Rasenfläche gegen den Uhrzeigersinn abfahren. Die Ecken sind P(1 | 1), Q(3 | 6) und R(7 | 2); er startet in P. In welcher Reihenfolge muss er fahren?

Optionen: (0) P → Q → R → P · (1) P → R → Q → P · (2) Beide Reihenfolgen laufen gegen den Uhrzeigersinn. · (3) Keine: P, Q und R liegen auf einer Geraden.

- Lösung: **P → R → Q → P** (Option 1)
- Weg 1: Vektor PQ = (2 | 5), Vektor PR = (6 | 1). Determinante: 2 · 1 − 5 · 6 = −28. Negativ: P → Q → R läuft im Uhrzeigersinn. Andersherum, also P → R → Q, läuft es gegen den Uhrzeigersinn (Determinante aus PR und PQ: 6 · 5 − 1 · 2 = 28).
- Weg 2: Schnürsenkel-Formel: P, Q, R ergibt −14 (im Uhrzeigersinn), P, R, Q ergibt +14 (gegen den Uhrzeigersinn); Determinante von der Ecke Q aus ebenfalls −28 → P → R → Q → P
- Beide Wege gleich: ja

Fehlbilder:

1. Wert `0` – Vorzeichen falsch gedeutet: Die Determinante aus PQ und PR ist −28, P → Q → R läuft also im Uhrzeigersinn. Nachweis: Option 0 „P → Q → R → P“ ist nicht die Lösung (Option 1; siehe Weg 1 und Weg 2).
2. Wert `2` – Umkehren der Reihenfolge dreht den Umlaufsinn um: Es stimmt nur eine Richtung. Nachweis: Option 2 „Beide Reihenfolgen laufen gegen den Uhrzeigersinn.“ ist nicht die Lösung (Option 1; siehe Weg 1 und Weg 2).
3. Wert `3` – auf einer Geraden lägen die Punkte nur bei Determinante 0; hier ist sie −28. Nachweis: Option 3 „Keine: P, Q und R liegen auf einer Geraden.“ ist nicht die Lösung (Option 1; siehe Weg 1 und Weg 2).

## 7. Einheit 49 · geometrie.winkel · Etappe uhr · Stufe 2 · einkleidung · zahl · Platz 341 · Regel id.geometrie.winkel

Frage: Die erste Schulstunde dauert 45 Minuten. Um wie viel Grad dreht sich der Minutenzeiger der Klassenuhr in dieser Zeit?

- Lösung: **270** °
- Weg 1: `45 * 6` = 270
- Weg 2: Anteil der vollen Drehung: 45/60 von 360° = 270°; Decimal 45 · 6 = 270 → 270
- Beide Wege gleich: ja

Fehlbilder:

1. Wert `45` – Minuten und Grad gleichgesetzt. Nachweis: `45` = 45 ≠ 270.
2. Wert `22.5` – mit dem Stundenzeiger gerechnet: 45 : 2. Nachweis: `45 / 2` = 22,5 ≠ 270.
3. Wert `1350` – mit 30° pro Minute gerechnet; 30° gehören zu einem Stundenabstand. Nachweis: `45 * 30` = 1350 ≠ 270.
4. Wert `90` – den Rest zur vollen Drehung angegeben: 360° − 270°. Nachweis: `360 - 45 * 6` = 90 ≠ 270.

## 8. Einheit 49 · geometrie.winkel · Etappe uhr · Stufe 2 · einkleidung · zahl · Platz 342 · Regel id.geometrie.winkel

Frage: Ein Kuchen muss 50 Minuten im Ofen bleiben. Um wie viel Grad dreht sich der Stundenzeiger der Küchenuhr in dieser Zeit?

- Lösung: **25** °
- Weg 1: `50 / 60 * 30` = 25
- Weg 2: 1° in 2 Minuten: 50 : 2 = 25°; Anteil von 12 Stunden: 50/720 von 360° = 25° → 25
- Beide Wege gleich: ja

Fehlbilder:

1. Wert `300` – mit dem Minutenzeiger gerechnet: 50 · 6. Nachweis: `50 * 6` = 300 ≠ 25.
2. Wert `100` – 50 · 2 statt 50 : 2 gerechnet. Nachweis: `50 * 2` = 100 ≠ 25.
3. Wert `50` – Minuten und Grad gleichgesetzt. Nachweis: `50` = 50 ≠ 25.
4. Wert `1500` – 50 · 30 gerechnet; 30° schafft der Stundenzeiger erst in einer ganzen Stunde. Nachweis: `50 * 30` = 1500 ≠ 25.

## 9. Einheit 50 · groessen.einheiten · Etappe zeit · Stufe 2 · einkleidung · luecken · Platz 347 · Regel id.verhaeltnisse.groesse

Frage: Ein Regionalzug fährt um 9:47 Uhr ab und kommt um 12:05 Uhr an. Wie lange dauert die Fahrt? [□ h □ min]

- Lösung: **2 | 18**
- Weg 1: `(12 * 60 + 5 - (9 * 60 + 47)) // 60` = 2 ; `(12 * 60 + 5 - (9 * 60 + 47)) % 60` = 18
- Weg 2: Minute für Minute gezählt: 138 min = 2 h 18 min; in Teilen 13 min + 2 h + 5 min → 2 | 18
- Beide Wege gleich: ja

Fehlbilder:

1. Wert `3` – 12 − 9 = 3 Stunden gerechnet, ohne auf die Minuten zu achten. Nachweis: Lücke 1: `12 - 9` = 3 ≠ 2.
2. Wert `42` – 47 − 5 gerechnet, statt über die volle Stunde zu gehen. Nachweis: Lücke 2: `47 - 5` = 42 ≠ 18.
3. Wert `13` – nur die 13 min bis zur vollen Stunde; die 5 min danach fehlen. Nachweis: Lücke 2: `60 - 47` = 13 ≠ 18.
4. Wert `52` – 47 + 5 gerechnet; es zählen die 13 min bis 10:00 Uhr, nicht die 47. Nachweis: Lücke 2: `47 + 5` = 52 ≠ 18.

## 10. Einheit 50 · groessen.einheiten · Etappe zeit · Stufe 2 · einkleidung · luecken · Platz 348 · Regel id.verhaeltnisse.groesse

Frage: Ein Fußballspiel beginnt um 15:30 Uhr. Es dauert zweimal 45 Minuten, dazwischen sind 15 Minuten Pause. Wann ist das Spiel zu Ende? [□:□ Uhr]

- Lösung: **17 | 15**
- Weg 1: `(15 * 60 + 30 + 2 * 45 + 15) // 60` = 17 ; `(15 * 60 + 30 + 2 * 45 + 15) % 60` = 15
- Weg 2: Abschnitt für Abschnitt auf der Uhr: 15:30 → 16:15 (1. Halbzeit) → 16:30 (Pause) → 17:15 (2. Halbzeit) → 17 | 15
- Beide Wege gleich: ja

Fehlbilder:

1. Wert `16` – eine Stunde zu früh: zum Beispiel nur eine Halbzeit gerechnet (15:30 Uhr + 45 min = 16:15 Uhr). Nachweis: Lücke 1: `(15 * 60 + 30 + 45) // 60` = 16 ≠ 17.
2. Wert `0` – die Pause vergessen: 15:30 Uhr + 90 min = 17:00 Uhr. Nachweis: Lücke 2: `(15 * 60 + 30 + 2 * 45) % 60` = 0 ≠ 15.

## 11. Einheit 51 · messen.flaechen · Etappe kommaschreibweise · Stufe 2 · einkleidung · zahl · Platz 318 · Regel rr.stellenwert

Frage: Ein Teppich ist 8 m² 5 dm² groß. Auf dem Preisschild soll die Fläche in m² mit Komma stehen. Welche Zahl gehört auf das Schild?

- Lösung: **8,05** m²
- Weg 1: `8 + 5 / 100` = 8,05
- Weg 2: 8 m² = 800 dm², mit 5 dm² sind es 805 dm²; 805 : 100 = 8,05 (Decimal) → 8,05
- Beide Wege gleich: ja

Fehlbilder:

1. Wert `8.5` – die 5 dm² als nur eine Stelle geschrieben; bei Flächen sind es zwei Stellen. Nachweis: `8 + 5 / 10` = 8,5 ≠ 8,05.
2. Wert `805` – alles in dm² angegeben statt in m². Nachweis: `8 * 100 + 5` = 805 ≠ 8,05.
3. Wert `8.005` – drei Stellen für die kleinere Einheit genommen, wie bei kg und g. Nachweis: `8 + 5 / 1000` = 8,005 ≠ 8,05.

## 12. Einheit 51 · messen.flaechen · Etappe kommaschreibweise · Stufe 2 · einkleidung · zahl · Platz 319 · Regel rr.stellenwert

Frage: Ein Schulgarten ist 6,4 a groß. Im Antrag für den neuen Zaun muss die Fläche in m² stehen. Wie viele m² sind das?

- Lösung: **640** m²
- Weg 1: `64 * 100 / 10` = 640
- Weg 2: Stellenweise: 6 a = 600 m², 0,4 a = 40 m², zusammen 640 m²; Decimal 6,4 · 100 = 640 → 640
- Beide Wege gleich: ja

Fehlbilder:

1. Wert `64` – nur mal 10 gerechnet: Komma eine Stelle verschoben. Nachweis: `64 * 10 / 10` = 64 ≠ 640. Kennung `fb.stellenwert.eine_stelle_daneben` (Regel `rr.stellenwert`).
2. Wert `6400` – mal 1 000 gerechnet: drei Stellen statt zwei. Nachweis: `64 * 1000 / 10` = 6400 ≠ 640.
3. Wert `604` – als 6 a 4 m² gelesen; die 4 steht aber für 40 m². Nachweis: `6 * 100 + 4` = 604 ≠ 640.
4. Wert `0.064` – durch 100 geteilt statt mal 100. Nachweis: `64 / 10 / 100` = 0,064 ≠ 640.

## 13. Einheit 54 · abbildungen.kongruenz · Etappe winkelhalbierende · Stufe 2 · einkleidung · zahl · Platz 471 · Regel id.geometrie.abstand

Frage: Zwei gerade Straßen treffen sich an einer Kreuzung unter einem Winkel von 64°. Ein Radweg beginnt an der Kreuzung und verläuft genau auf der Winkelhalbierenden. Wie groß ist der Winkel zwischen dem Radweg und jeder der beiden Straßen?

- Lösung: **32** °
- Weg 1: `64 / 2` = 32
- Weg 2: Koordinaten: Summe der beiden gleich langen Richtungspfeile; Winkel zu beiden Straßen je 32,000000° (Fließkomma); Probe 32° + 32° = 64° → 32
- Beide Wege gleich: ja

Fehlbilder:

1. Wert `128` – verdoppelt statt halbiert. Nachweis: `64 * 2` = 128 ≠ 32.
2. Wert `64` – den ganzen Winkel angegeben, nicht halbiert. Nachweis: `64` = 64 ≠ 32.
3. Wert `116` – den Nebenwinkel 180° − 64° berechnet. Nachweis: `180 - 64` = 116 ≠ 32.
4. Wert `58` – den Nebenwinkel halbiert: (180° − 64°) : 2. Nachweis: `(180 - 64) / 2` = 58 ≠ 32.

## 14. Einheit 54 · abbildungen.kongruenz · Etappe winkelhalbierende · Stufe 2 · einkleidung · zahl · Platz 472 · Regel id.geometrie.abstand

Frage: Zwei gerade Wege gehen von einem Tor aus. Ein Brunnen steht genau auf der Winkelhalbierenden zwischen den Wegen. Vom Brunnen zum linken Weg sind es auf dem kürzesten Weg 12 m. Ein Kind läuft vom Brunnen auf dem kürzesten Weg zum rechten Weg und wieder zurück. Wie viele Meter läuft es?

- Lösung: **24** m
- Weg 1: `2 * 12` = 24
- Weg 2: Beispiel mit Brüchen: Wege y = 0 und 4x − 3y = 0, Brunnen P(24 | 12) auf der Winkelhalbierenden: Abstände 12 und 12, gleich; hin und zurück 12 + 12 = 24 → 24
- Beide Wege gleich: ja

Fehlbilder:

1. Wert `12` – nur den Hinweg gerechnet. Nachweis: `12` = 12 ≠ 24.
2. Wert `6` – den Abstand halbiert; halbiert wird der Winkel, die Abstände sind gleich. Nachweis: `12 / 2` = 6 ≠ 24.
3. Wert `48` – den Abstand zum rechten Weg doppelt so groß angenommen. Nachweis: `2 * (2 * 12)` = 48 ≠ 24.

## 15. Einheit 7 · groessen.indirekt · Etappe dreisatz · Stufe 2 · einkleidung · zahl · Platz 335 · Regel rr.verhaeltnis

Frage: Der Heuvorrat eines Reitstalls reicht für 12 Pferde genau 15 Tage. Jedes Pferd frisst täglich gleich viel. Wie viele Tage reicht derselbe Vorrat für 9 Pferde?

- Lösung: **20** Tage
- Weg 1: `12 * 15 / 9` = 20
- Weg 2: Vorrat 180 Tagesrationen, Tag für Tag 9 verbraucht: nach 20 Tagen leer; Produktprobe 9 · 20 = 12 · 15 = 180 → 20
- Beide Wege gleich: ja

Fehlbilder:

1. Wert `11.25` – direkt proportional gerechnet: 15 · 9 : 12. Nachweis: `15 * 9 / 12` = 11,25 ≠ 20. Kennung `fb.verhaeltnis.falsche_richtung` (Regel `rr.verhaeltnis`).
2. Wert `18` – 15 + 3 gerechnet: 3 Pferde weniger, also 3 Tage mehr. Nachweis: `15 + (12 - 9)` = 18 ≠ 20. Kennung `fb.verhaeltnis.addiert_statt_malgenommen` (Regel `rr.verhaeltnis`).
3. Wert `12` – 15 − 3 gerechnet. Nachweis: `15 - (12 - 9)` = 12 ≠ 20.
4. Wert `180` – beim Vorrat für ein Pferd stehen geblieben. Nachweis: `12 * 15` = 180 ≠ 20.

## 16. Einheit 7 · groessen.indirekt · Etappe dreisatz · Stufe 2 · einkleidung · zahl · Platz 336 · Regel rr.verhaeltnis

Frage: Für die Klassenfahrt wird ein Bus gemietet. Der Bus kostet immer gleich viel, egal wie viele mitfahren. Bei 24 Kindern zahlt jedes Kind 15 €. Wie viel zahlt jedes Kind, wenn 30 Kinder mitfahren?

- Lösung: **12** €
- Weg 1: `24 * 15 / 30` = 12
- Weg 2: Produktgleichheit: 30 · p = 24 · 15 = 360 nur für p = 12; Decimal 360 : 30 = 12 → 12
- Beide Wege gleich: ja

Fehlbilder:

1. Wert `18.75` – direkt proportional gerechnet: 15 · 30 : 24. Nachweis: `15 * 30 / 24` = 18,75 ≠ 12. Kennung `fb.verhaeltnis.falsche_richtung` (Regel `rr.verhaeltnis`).
2. Wert `21` – 15 + 6 gerechnet: 6 Kinder mehr, also 6 € mehr. Nachweis: `15 + (30 - 24)` = 21 ≠ 12. Kennung `fb.verhaeltnis.addiert_statt_malgenommen` (Regel `rr.verhaeltnis`).
3. Wert `9` – 15 − 6 gerechnet. Nachweis: `15 - (30 - 24)` = 9 ≠ 12.
4. Wert `360` – den Gesamtpreis des Busses angegeben. Nachweis: `24 * 15` = 360 ≠ 12.

## 17. Einheit 30 · raum.schraegbilder · Etappe lage · Stufe 2 · einkleidung · auswahl · Platz 335 · Regel id.flaeche_raum.haut

Frage: Eine Turnhalle hat die Form eines Quaders. Ein Seil ist am Boden entlang der vorderen Wand gespannt (von links nach rechts). An der Decke hängt eine Leuchtröhre entlang der rechten Seitenwand (von vorne nach hinten). Wie liegen die Geraden von Seil und Leuchtröhre zueinander?

Optionen: (0) parallel · (1) schneiden sich · (2) windschief · (3) identisch

- Lösung: **windschief** (Option 2)
- Weg 1: Das Seil läuft quer, die Leuchtröhre nach hinten: nicht parallel. Das Seil liegt am Boden, die Leuchtröhre an der Decke: kein gemeinsamer Punkt. Also windschief.
- Weg 2: Koordinaten im Quader 4 x 3 x 2: Seil durch (0|0|0) mit Richtung (4|0|0), Leuchtröhre durch (4|0|2) mit Richtung (0|3|0): Kreuzprodukt nicht null, Spatprodukt nicht null = windschief; Durchprobieren der Punkte findet keinen gemeinsamen → windschief
- Beide Wege gleich: ja

Fehlbilder:

1. Wert `0` – verschiedene Richtungen übersehen: quer und nach hinten ist nicht parallel. Nachweis: Option 0 „parallel“ ist nicht die Lösung (Option 2; siehe Weg 1 und Weg 2).
2. Wert `1` – beide Kanten enden über- bzw. untereinander an der vorderen rechten Ecke, aber eine am Boden und eine an der Decke: kein gemeinsamer Punkt. Nachweis: Option 1 „schneiden sich“ ist nicht die Lösung (Option 2; siehe Weg 1 und Weg 2).
3. Wert `3` – identisch wären sie nur, wenn es dieselbe Gerade wäre. Nachweis: Option 3 „identisch“ ist nicht die Lösung (Option 2; siehe Weg 1 und Weg 2).

## 18. Einheit 30 · raum.schraegbilder · Etappe lage · Stufe 2 · einkleidung · auswahl · Platz 336 · Regel id.flaeche_raum.haut

Frage: Ein Bücherregal hat die Form eines Quaders. Betrachte die vordere Kante des obersten Bretts und die hintere Kante des untersten Bretts. Beide Kanten laufen von links nach rechts. Wie liegen die Geraden durch diese Kanten zueinander?

Optionen: (0) windschief · (1) schneiden sich · (2) identisch · (3) parallel

- Lösung: **parallel** (Option 3)
- Weg 1: Beide Kanten laufen von links nach rechts: gleiche Richtung. Sie liegen an verschiedenen Stellen (oben vorne und unten hinten) und haben keinen gemeinsamen Punkt. Also parallel.
- Weg 2: Koordinaten im Quader 4 x 3 x 2: beide Kanten mit Richtung (4|0|0), durch (0|0|2) und (0|3|0): Kreuzprodukt null, kein gemeinsamer Punkt = parallel; Durchprobieren der Punkte bestätigt es → parallel
- Beide Wege gleich: ja

Fehlbilder:

1. Wert `0` – verschiedene Höhe und Tiefe heißt nicht windschief: Die Richtung ist gleich, also parallel. Nachweis: Option 0 „windschief“ ist nicht die Lösung (Option 3; siehe Weg 1 und Weg 2).
2. Wert `1` – Geraden mit gleicher Richtung und verschiedener Lage haben keinen gemeinsamen Punkt. Nachweis: Option 1 „schneiden sich“ ist nicht die Lösung (Option 3; siehe Weg 1 und Weg 2).
3. Wert `2` – gleiche Richtung, aber zwei verschiedene Geraden. Nachweis: Option 2 „identisch“ ist nicht die Lösung (Option 3; siehe Weg 1 und Weg 2).

## 19. Einheit 30 · raum.schraegbilder · Etappe pyramide · Stufe 2 · einkleidung · zahl · Platz 6 · Regel id.flaeche_raum.haut

Frage: Ein Zelt hat die Form einer Pyramide mit einem sechseckigen Boden. An jeder Kante des Zeltes verläuft eine Stange – auch am Boden. Wie viele Stangen hat das Zelt?

- Lösung: **12** Stangen
- Weg 1: `2 * 6` = 12
- Weg 2: Modell der Sechseck-Pyramide aufgebaut und gezählt: 7 Ecken, 12 Kanten, 7 Flächen → 12
- Beide Wege gleich: ja

Fehlbilder:

1. Wert `6` – nur die Bodenkanten oder nur die Seitenkanten gezählt. Nachweis: `6` = 6 ≠ 12.
2. Wert `7` – die Ecken gezählt (6 + 1) statt der Kanten. Nachweis: `6 + 1` = 7 ≠ 12.
3. Wert `18` – wie beim Prisma gerechnet: 3 · 6. Nachweis: `3 * 6` = 18 ≠ 12.

## 20. Einheit 30 · raum.schraegbilder · Etappe pyramide · Stufe 2 · einkleidung · zahl · Platz 8 · Regel id.flaeche_raum.haut

Frage: Ein Lampenschirm hat die Form einer Pyramide mit achteckiger Grundfläche. Jede Fläche wird einzeln aus Papier ausgeschnitten, auch die Grundfläche. Wie viele Papierteile sind das?

- Lösung: **9** Papierteile
- Weg 1: `8 + 1` = 9
- Weg 2: Modell der Achteck-Pyramide aufgebaut und gezählt: 9 Ecken, 16 Kanten, 9 Flächen → 9
- Beide Wege gleich: ja

Fehlbilder:

1. Wert `8` – die Grundfläche vergessen. Nachweis: `8` = 8 ≠ 9.
2. Wert `16` – die Kanten gezählt (2 · 8) statt der Flächen. Nachweis: `2 * 8` = 16 ≠ 9.
3. Wert `10` – wie beim Prisma gerechnet: 8 + 2. Nachweis: `8 + 2` = 10 ≠ 9.

## 21. Einheit 58 · geometrie.kreis · Etappe umkreis_inkreis · Stufe 2 · einkleidung · auswahl · Platz 332 · Regel id.geometrie.abstand

Frage: In ein dreieckiges Blumenbeet soll ein möglichst großes rundes Wasserbecken gebaut werden. Es soll alle drei Ränder des Beetes berühren. Wo liegt der Mittelpunkt des Beckens?

Optionen: (0) im Schnittpunkt der Mittelsenkrechten · (1) in der Mitte der längsten Seite · (2) im Schnittpunkt der Winkelhalbierenden · (3) in der Ecke mit dem größten Winkel

- Lösung: **im Schnittpunkt der Winkelhalbierenden** (Option 2)
- Weg 1: Das Becken ist der Inkreis des Dreiecks. Sein Mittelpunkt ist von allen drei Seiten gleich weit entfernt: Er ist der Schnittpunkt der Winkelhalbierenden.
- Weg 2: zwei Dreiecke mit Brüchen: im 6-8-10-Dreieck hat nur (2 | 2) zu allen drei Seiten denselben Abstand (2) und liegt innen; im 13-14-15-Dreieck hat der Inkreismittelpunkt (6 | 4) überall Abstand 4, der Umkreismittelpunkt (7 | 33/8) drei verschiedene Abstände → im Schnittpunkt der Winkelhalbierenden
- Beide Wege gleich: ja

Fehlbilder:

1. Wert `0` – Umkreis und Inkreis verwechselt: Die Mittelsenkrechten liefern den Punkt, der von den Ecken gleich weit entfernt ist. Nachweis: Option 0 „im Schnittpunkt der Mittelsenkrechten“ ist nicht die Lösung (Option 2; siehe Weg 1 und Weg 2).
2. Wert `1` – die Mitte einer Seite liegt auf dem Rand: Abstand 0 zu dieser Seite. Nachweis: Option 1 „in der Mitte der längsten Seite“ ist nicht die Lösung (Option 2; siehe Weg 1 und Weg 2).
3. Wert `3` – eine Ecke liegt auf zwei Rändern zugleich; dort passt kein Kreis hinein. Nachweis: Option 3 „in der Ecke mit dem größten Winkel“ ist nicht die Lösung (Option 2; siehe Weg 1 und Weg 2).

## 22. Einheit 58 · geometrie.kreis · Etappe umkreis_inkreis · Stufe 2 · einkleidung · luecken · Platz 333 · Regel id.geometrie.abstand

Frage: Drei Dörfer liegen auf einer Karte bei A(0 | 0), B(8 | 0) und C(0 | 6). Ein Funkmast soll von allen drei Dörfern gleich weit entfernt stehen. Bestimme seinen Standort M. [M(□ | □)]

- Lösung: **4 | 3**
- Weg 1: `8 / 2` = 4 ; `6 / 2` = 3
- Weg 2: alle Gitterpunkte von (−10 | −10) bis (18 | 16) durchsucht: nur (4 | 3) hat zu A, B und C dasselbe Abstandsquadrat (25, also Abstand 5) → 4 | 3
- Beide Wege gleich: ja

Fehlbilder:

1. Wert `2` – den Inkreismittelpunkt (2 | 2) bestimmt; er ist von den Seiten gleich weit entfernt, nicht von den Ecken. Nachweis: Lücke 1: `(8 + 6 - 10) / 2` = 2 ≠ 4.
2. Wert `0` – x = 0 gewählt: Punkte auf der y-Achse (wie die Mitte von [AC]) sind von A und B nicht gleich weit entfernt. Nachweis: Lücke 1: `0` = 0 ≠ 4.
3. Wert `0` – y = 0 gewählt: Die Mitte von [AB] ist nur von A und B gleich weit entfernt, nicht von C. Nachweis: Lücke 2: `0` = 0 ≠ 3.

Summe: 22 Aufgaben, 74 Fehlbilder; alle Lösungen auf zwei Wegen gleich.
