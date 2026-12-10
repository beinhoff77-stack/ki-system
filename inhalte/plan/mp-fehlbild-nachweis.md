# Nachweis der Fehlbilder und Auswahl-Optionen (SM1, SS1), Fassung 2 mit den Korrekturen des Projektleiters

Erzeugt von `python3 -I tools/mp_fehlbild_nachweis.py` (sympy für die richtigen Rechnungen, Fractions für die Fehlhandlungen; jede Zeile wird beim Erzeugen gegen den gespeicherten Wert geprüft).
Quelle: `inhalte/mathe-profi/{schwer-1,schulsprache-1}` plus `inhalte/mathe-profi/projektleiter-korrekturen.json`. Regel: lässt die Beschreibung mehr als eine Rechnung zu, ist das ein Fund.

Geprüft: 58 Fehlbilder (40 SM1 + 18 SS1), 60 Optionen in 15 Auswahl-Aufgaben. Funde: 2.

## Fehlbilder

| Kennung | Aufgabe | richtige Rechnung | Fehlhandlung laut Beschreibung | ausgerechnet | gespeichert | passt |
|---|---|---|---|---|---|---|
| SM1-V001 F1 | (3x−6):(x+4) erweitern auf Nenner x²+x−12, b | (3x−6)(x−3) = 3x²−9x−6x+18, b = −15 | nur 3x mit (x − 3) malgenommen, die −6 vergessen | 3x·(x−3) = 3x²−9x → b = -9 | -9 | ja |
| SM1-V001 F2 | (3x−6):(x+4) erweitern auf Nenner x²+x−12, b | (3x−6)(x−3) = 3x²−9x−6x+18, b = −15 | bei beiden x-Gliedern das Vorzeichen verloren: 9x + 6x = 15x | −9x−6x ohne Minus → +9x+6x = 15x → b = 15 = 15 | 15 | ja – war: „beim Ausmultiplizieren ein Vorzeichen verloren“ (ein Vorzeichenfehler ergibt −3 oder 3, nicht 15); LIVE seit 9.12., Text über KORREKTUR (Entscheidung Projektleiter) |
| SM1-V002 F1 | (5−2x):(x−3) erweitern auf Nenner x²−9, b | (5−2x)(x+3) = −2x²−x+15, b = −1 | beide x-Glieder addiert statt subtrahiert | 5·1 + 2·3 = 11 = 11 | 11 | ja |
| SM1-V002 F2 | (5−2x):(x−3) erweitern auf Nenner x²−9, b | (5−2x)(x+3) = −2x²−x+15, b = −1 | das Minus vor dem x-Glied uebersehen | Lesart A (Ergebnis −2x²−x+15, Minus vor −x übersehen): 1; Lesart B (Eingabe −2x als +2x gelesen): (5+2x)(x+3) → 5+6 = 11 = Fehlbild 1 = 1 | 1 | mehrdeutig – zwei Rechnungen möglich (A = 1 gespeichert, B = 11); die Gegenrechnung hat nur A betrachtet. LIVE seit 9.12.; NICHT geändert, Entscheidung offen. Vorschlag: „im Ergebnis das Minus vor dem x-Glied (−x) übersehen“ |
| SM1-V003 F1 | (x+2):(3−x) auf Nenner x−3, b | (x+2)·(−1) = −x−2, b = −2 | den Zaehler nicht mit erweitert | Zähler x+2 bleibt: b = 2 = 2 | 2 | ja |
| SM1-V003 F2 | (x+2):(3−x) auf Nenner x−3, b | (x+2)·(−1) = −x−2, b = −2 | statt mit −1 mit −3 erweitert | (x+2)·(−3) = −3x−6: b = −6 = -6 | -6 | ja |
| SM1-V004 F1 | (x+1):(2x−6) auf Nenner 2x²−18, b | (x+1)(x+3) = x²+4x+3, b = 4 | mit 2(x + 3) erweitert, die 2 doppelt gezaehlt | (x+1)·2(x+3) = 2x²+8x+6: b = 8 = 8 | 8 | ja |
| SM1-V004 F2 | (x+1):(2x−6) auf Nenner 2x²−18, b | (x+1)(x+3) = x²+4x+3, b = 4 | nur den alten Zaehler abgeschrieben | x+1: b = 1 = 1 | 1 | ja |
| SM1-V005 F1 | (4x²−16):(3x)·9x³:(2x+4), Zahl vor x² | 6x²(x−2) = 6x³−12x², −12 | beim Kuerzen das Minus in (x − 2) verloren | 6x²(x+2) = 6x³+12x²: 12 = 12 | 12 | ja |
| SM1-V005 F2 | (4x²−16):(3x)·9x³:(2x+4), Zahl vor x² | 6x²(x−2) = 6x³−12x², −12 | 2x + 4 als (x + 2) statt 2(x + 2) zerlegt und den Faktor 2 im Nenner verloren | 4(x−2)(x+2)·9x³ : (3x·(x+2)) = 12x²(x−2) = 12x³−24x² → −24 = -24 | -24 | ja – war: „die 4 nicht gegen die 2 gekürzt“ (Nichtkürzen ändert den Wert nicht); Text über projektleiter-korrekturen.json (Entscheidung Projektleiter) |
| SM1-V006 F1 | (3−x):(x²−9)·(x+3):2 | −(x−3)/((x−3)(x+3))·(x+3)/2 = −1/2 | 3 − x wie x − 3 behandelt, also das Minus verloren | +1/2 = 1/2 | 1/2 | ja |
| SM1-V006 F2 | (3−x):(x²−9)·(x+3):2 | −(x−3)/((x−3)(x+3))·(x+3)/2 = −1/2 | am Ende 2 : 1 statt 1 : 2 gerechnet | −1/2 → −2/1 = −2 = -2 | -2 | ja |
| SM1-V007 F1 | (x²−25):(x²+10x+25)·(x+5):x bei x=4 | (x−5)/x = −1/4 | das Minus beim Einsetzen verloren | (4−5)/4 = −1/4 → +1/4 = 1/4 | 1/4 | ja |
| SM1-V007 F2 | (x²−25):(x²+10x+25)·(x+5):x bei x=4 | (x−5)/x = −1/4 | (x + 5) statt (x − 5) uebrig gelassen | (4+5)/4 = 9/4 = 9/4 | 9/4 | ja |
| SM1-V008 F1 | (2a−6):a²·a³:(9−a²) bei a=2 | −2a/(a+3) = −4/5 | 9 − a² wie a² − 9 behandelt, also das Minus verloren | 2a/(a+3) = 4/5 = 4/5 | 4/5 | ja |
| SM1-V008 F2 | (2a−6):a²·a³:(9−a²) bei a=2 | −2a/(a+3) = −4/5 | den Nenner 3 + a vergessen | −2a = −4 = -4 | -4 | ja |
| SM1-V009 F1 | (2a⁻³b²)⁻²·(4a²b⁻¹)², Hochzahl bei b | b: 2·(−2) + 1·2·(−1)… = −4 + (−2) = −6 | beide Hochzahlen von b positiv genommen | 4 + 2 = 6 = 6 | 6 | ja |
| SM1-V009 F2 | (2a⁻³b²)⁻²·(4a²b⁻¹)², Hochzahl bei b | b: 2·(−2) + 1·2·(−1)… = −4 + (−2) = −6 | bei der zweiten Klammer (b⁻¹)² als b² gerechnet | erste Klammer −4, zweite Klammer +2 statt −2: −4 + 2 = −2 = -2 | -2 | ja – war: „bei der ersten Klammer 2·(−2) = −4 vergessen und nur −2 behalten“ (zwei Rechnungen ergaben −2); LIVE seit 9.12., Text über KORREKTUR (Entscheidung Projektleiter) |
| SM1-V010 F1 | (2x⁻³)⁴:(8x⁻⁵), Hochzahl bei x | −12 − (−5) = −7 | beim Teilen die Hochzahlen addiert statt abgezogen | −12 + (−5) = −17 = -17 | -17 | ja |
| SM1-V010 F2 | (2x⁻³)⁴:(8x⁻⁵), Hochzahl bei x | −12 − (−5) = −7 | die Minuszeichen der Hochzahlen weggelassen | 12 − 5 = 7 = 7 | 7 | ja |
| SM1-V011 F1 | (5m⁻¹n³)²·(2mn⁻²)⁻¹, Hochzahl bei n | 6 + 2 = 8 | bei der zweiten Klammer das Vorzeichen nicht gedreht | 6 + (−2) = 4 = 4 | 4 | ja |
| SM1-V011 F2 | (5m⁻¹n³)²·(2mn⁻²)⁻¹, Hochzahl bei n | 6 + 2 = 8 | die zweite Klammer bei n ganz vergessen | 6 = 6 | 6 | ja |
| SM1-V012 F1 | (a⁻²)⁻³·a⁻⁴:a⁵ bei a=2 | a⁶·a⁻⁴:a⁵ = a⁻³ = 1/8 | am Ende a³ statt a⁻³ | 2³ = 8 = 8 | 8 | ja |
| SM1-V012 F2 | (a⁻²)⁻³·a⁻⁴:a⁵ bei a=2 | a⁶·a⁻⁴:a⁵ = a⁻³ = 1/8 | beim Teilen die 5 addiert statt abgezogen | 6−4+5 = 7 → 2⁷ = 128 = 128 | 128 | ja |
| SM1-V013 F1 | (−3x²y)(2xy³)(−x³)·½ bei x=1,y=2 | 3x⁶y⁴ → 3·16 = 48 | das Malnehmen mit ½ vergessen | 6·1·2⁴ = 96 = 96 | 96 | ja |
| SM1-V013 F2 | (−3x²y)(2xy³)(−x³)·½ bei x=1,y=2 | 3x⁶y⁴ → 3·16 = 48 | nur eines der beiden Minuszeichen beachtet | (−3)·2·1·½ = −3 → −3·16 = −48 (gleich, welches Minus fehlt) = -48 | -48 | ja |
| SM1-V014 F1 | (−2a³)(−5ab²)(−ab) = −10240, b=1, a | −10a⁵ = −10240, a⁵ = 1024, a = 4 | bei a⁵ = 1024 stehen geblieben und die fünfte Wurzel vergessen | 1024 = 1024 | 1024 | ja |
| SM1-V014 F2 | (−2a³)(−5ab²)(−ab) = −10240, b=1, a | −10a⁵ = −10240, a⁵ = 1024, a = 4 | das Minus des Ergebnisses auf a übertragen | a⁵ = −1024 → a = −4 = -4 | -4 | ja |
| SM1-V015 F1 | A=(4u²v)(−3uv³)(⅔v²), B=(−2u³v³)(9v³), Unterschied der Zahlen | z_A = −8, z_B = −18, Unterschied 10 | bei B das Minus übersehen | |−8 − 18| = 26 = 26 | 26 | ja |
| SM1-V015 F2 | A=(4u²v)(−3uv³)(⅔v²), B=(−2u³v³)(9v³), Unterschied der Zahlen | z_A = −8, z_B = −18, Unterschied 10 | beide Terme für gleich gehalten | 0 = 0 | 0 | ja |
| SM1-V016 F1 | (−p²q³)(−4pq)(−2p³q²)·¼, dann 3p⁶q⁶ − Ergebnis | Produkt −2p⁶q⁶; 3 − (−2) = 5 | das Minus vor der negativen Zahl nicht gedreht | 3 − 2 = 1 = 1 | 1 | ja |
| SM1-V016 F2 | (−p²q³)(−4pq)(−2p³q²)·¼, dann 3p⁶q⁶ − Ergebnis | Produkt −2p⁶q⁶; 3 − (−2) = 5 | in der falschen Richtung abgezogen | −2 − 3 = −5 = -5 | -5 | ja |
| SM1-V017 F1 | Trapez A=(a+c):2·h, A=52,5, a=11, h=5, c | (11+c)/2·5 = 52,5 → c = 10 | bei a + c stehen geblieben und a nicht abgezogen | 2·52,5/5 = 21 = 21 | 21 | ja |
| SM1-V017 F2 | Trapez A=(a+c):2·h, A=52,5, a=11, h=5, c | (11+c)/2·5 = 52,5 → c = 10 | das Malnehmen mit 2 vergessen | 52,5/5 − 11 = −0,5 = -1/2 | -1/2 | ja |
| SM1-V018 F1 | Prisma V=g·h_d:2·h, V=180, g=8, h_d=5, h | 20·h = 180 → h = 9 | bei der Grundflaeche das Halbieren vergessen | G = 8·5 = 40 → 180/40 = 4,5 = 9/2 | 9/2 | ja |
| SM1-V018 F2 | Prisma V=g·h_d:2·h, V=180, g=8, h_d=5, h | 20·h = 180 → h = 9 | die Dreieckshoehe mit der Prismenhoehe verwechselt | h = h_d = 5 = 5 | 5 | ja |
| SM1-V019 F1 | Kreis u=25,12, π≈3,14, Fläche | r = 25,12:(2·3,14) = 4; 3,14·16 = 50,24 | mit dem Durchmesser 8 statt dem Radius 4 gerechnet | 3,14·64 = 200,96 = 5024/25 | 5024/25 | ja |
| SM1-V019 F2 | Kreis u=25,12, π≈3,14, Fläche | r = 25,12:(2·3,14) = 4; 3,14·16 = 50,24 | den Umfang als Flaeche abgeschrieben | 25,12 = 628/25 | 628/25 | ja |
| SM1-V020 F1 | Quader O=148, a=5, b=4, c | 2(20+5c+4c) = 148 → c = 6 | den Teil 4c vergessen | (74−20)/5 = 10,8 = 54/5 | 54/5 | ja |
| SM1-V020 F2 | Quader O=148, a=5, b=4, c | 2(20+5c+4c) = 148 → c = 6 | 5c und 4c zu 20c zusammengefasst | 54/20 = 2,7 = 27/10 | 27/10 | ja |
| SS1-V005 F1 | Termwert 4a−7 für a=3 | 4·3−7 = 5 | die 7 nicht abgezogen | 4·3 = 12 = 12 | 12 | ja |
| SS1-V005 F2 | Termwert 4a−7 für a=3 | 4·3−7 = 5 | 4a als 4 + a gelesen | 4+3−7 = 0 = 0 | 0 | ja |
| SS1-V006 F1 | Termwert 5−2·(x−8) für x=3 | 5 − 2·(−5) = 15 | die Klammer 3 − 8 als +5 genommen | 5 − 2·5 = −5 = -5 | -5 | ja |
| SS1-V006 F2 | Termwert 5−2·(x−8) für x=3 | 5 − 2·(−5) = 15 | von links nach rechts gerechnet statt Punkt vor Strich | (5−2)·(−5) = −15 = -15 | -15 | ja |
| SS1-V007 F1 | Preis 45+28·h für h=4 | 45 + 112 = 157 | zuerst addiert statt Punkt vor Strich | (45+28)·4 = 292 = 292 | 292 | ja |
| SS1-V007 F2 | Preis 45+28·h für h=4 | 45 + 112 = 157 | die Stundenzahl gar nicht eingesetzt | 45+28 = 73 = 73 | 73 | ja |
| SS1-V008 F1 | 3x−12 = 0, x | 3x = 12 → x = 4 | mal statt geteilt gerechnet | 3·12 = 36 = 36 | 36 | ja |
| SS1-V008 F2 | 3x−12 = 0, x | 3x = 12 → x = 4 | das Vorzeichen beim Umstellen nicht gedreht | 3x = −12 → x = −4 = -4 | -4 | ja |
| SS1-V014 F1 | 240 + 15·32 | 240 + 480 = 720 | zuerst addiert statt Punkt vor Strich | (240+15)·32 = 8160 = 8160 | 8160 | ja |
| SS1-V014 F2 | 240 + 15·32 | 240 + 480 = 720 | die Mitgliederzahl gar nicht eingesetzt | 240+15 = 255 = 255 | 255 | ja |
| SS1-V016 F1 | 12 + 1·k = 3·k, k | 12 = 2k → k = 6 | die Preise je Kilometer addiert statt abgezogen | 12/(3+1) = 3 = 3 | 3 | ja |
| SS1-V016 F2 | 12 + 1·k = 3·k, k | 12 = 2k → k = 6 | den Grundpreis als Antwort abgeschrieben | 12 = 12 | 12 | ja |
| SS1-V017 F1 | 4n+3 für n=6 | 24 + 3 = 27 | die 3 nicht addiert | 4·6 = 24 = 24 | 24 | ja |
| SS1-V017 F2 | 4n+3 für n=6 | 24 + 3 = 27 | die 3 abgezogen statt addiert | 24 − 3 = 21 = 21 | 21 | ja |
| SS1-V018 F1 | Folge 5, 9, 13, 17: Figur 20 | 5 + 19·4 = 81 | 20 Schritte statt 19 gerechnet | 5 + 20·4 = 85 = 85 | 85 | ja |
| SS1-V018 F2 | Folge 5, 9, 13, 17: Figur 20 | 5 + 19·4 = 81 | den Startwert 5 vergessen | Lesart A: 5 + 19·4 = 81 ohne den Startwert 5 = 76; Lesart B: Formel 4n+1 ohne das +1 = 4·20 = 80 = 76 | 76 | mehrdeutig – zwei Rechnungen möglich (A = 76 gespeichert, B = 80). Entscheidung Projektleiter: Beschreibung bleibt, Wert 76 (war 80). Bei Bedarf eindeutig machen: „ohne den Startwert 5“ |
| SS1-V019 F1 | 6n−2 = 100, n | 6n = 102 → n = 17 | bei 6n = 102 stehen geblieben | 100 + 2 = 102 = 102 | 102 | ja |
| SS1-V019 F2 | 6n−2 = 100, n | 6n = 102 → n = 17 | die Plättchenzahl als Figurennummer eingesetzt | 6·100 − 2 = 598 = 598 | 598 | ja – war: „Plaettchenzahl“; Schreibweise über projektleiter-korrekturen.json behoben |

## Auswahl-Optionen (jede einzeln)

| Kennung | Aufgabe | Option | Soll | Bewertung | passt |
|---|---|---|---|---|---|
| SS1-V001 O0 | Termart von 5 − 3·(a+2) | Summe | falsch | Summe: zuletzt wird abgezogen, nicht addiert | ja |
| SS1-V001 O1 | Termart von 5 − 3·(a+2) | Produkt | falsch | Produkt: das Produkt 3·(a+2) steht in der Mitte, nicht oben | ja |
| SS1-V001 O2 | Termart von 5 − 3·(a+2) | Quotient | falsch | Quotient: keine Division | ja |
| SS1-V001 O3 | Termart von 5 − 3·(a+2) | Differenz | richtig | Differenz: zuletzt 5 − (…) | ja |
| SS1-V002 O0 | Termart des Dividenden von (4x+1):7 | Produkt | falsch | Produkt: nichts wird malgenommen | ja |
| SS1-V002 O1 | Termart des Dividenden von (4x+1):7 | Quotient | falsch | Quotient: das ist der ganze Term, nicht der Dividend | ja |
| SS1-V002 O2 | Termart des Dividenden von (4x+1):7 | Summe | richtig | Summe: Dividend 4x+1, zuletzt addiert | ja |
| SS1-V002 O3 | Termart des Dividenden von (4x+1):7 | Differenz | falsch | Differenz: es wird nicht abgezogen | ja |
| SS1-V003 O0 | Differenz, deren Subtrahend ein Produkt ist | 12 − (5 + y) | falsch | 12 − (5+y): Subtrahend ist eine Summe | ja |
| SS1-V003 O1 | Differenz, deren Subtrahend ein Produkt ist | 12 − 5y | richtig | 12 − 5y: Differenz, Subtrahend 5y Produkt | ja |
| SS1-V003 O2 | Differenz, deren Subtrahend ein Produkt ist | 12 · 5 − y | falsch | 12·5 − y: Subtrahend y ist kein Produkt | ja |
| SS1-V003 O3 | Differenz, deren Subtrahend ein Produkt ist | (12 − 5) · y | falsch | (12−5)·y: ist ein Produkt | ja |
| SS1-V004 O0 | 7 + x·3: Summe oder Produkt, begründe | Eine Summe, weil zuletzt addiert wird. | richtig | Summe, weil zuletzt addiert wird: richtig | ja |
| SS1-V004 O1 | 7 + x·3: Summe oder Produkt, begründe | Ein Produkt, weil ein Malpunkt darin steht. | falsch | Produkt wegen Malpunkt: falsch (zuletzt wird addiert) | ja |
| SS1-V004 O2 | 7 + x·3: Summe oder Produkt, begründe | Ein Produkt, weil Punkt vor Strich gilt. | falsch | Produkt wegen Punkt vor Strich: falsch | ja |
| SS1-V004 O3 | 7 + x·3: Summe oder Produkt, begründe | Eine Summe, weil der Term mit einer Zahl beginnt. | falsch | Summe, weil der Term mit einer Zahl beginnt: Schluss richtig, Begründung falsch | ja |
| SS1-V009 O0 | das Dreifache der Summe aus x und 4 | 3x + 4 | falsch | 3x + 4: nur x verdreifacht | ja |
| SS1-V009 O1 | das Dreifache der Summe aus x und 4 | x + 3 · 4 | falsch | x + 3·4: nur die 4 verdreifacht | ja |
| SS1-V009 O2 | das Dreifache der Summe aus x und 4 | (3 + x) · 4 | falsch | (3+x)·4: andere Zahlen | ja |
| SS1-V009 O3 | das Dreifache der Summe aus x und 4 | 3 · (x + 4) | richtig | 3·(x+4): richtig | ja |
| SS1-V010 O0 | 2x + 5 in Worten | die Summe aus x und dem Fünffachen von 2 | falsch | x + 10: Fünffaches von 2 falsch | ja |
| SS1-V010 O1 | 2x + 5 in Worten | das Doppelte von x, vermindert um 5 | falsch | 2x − 5: vermindert statt vermehrt | ja |
| SS1-V010 O2 | 2x + 5 in Worten | die Summe aus dem Doppelten von x und 5 | richtig | Summe aus dem Doppelten von x und 5: richtig | ja |
| SS1-V010 O3 | 2x + 5 in Worten | das Doppelte der Summe aus x und 5 | falsch | 2·(x+5): falsch | ja |
| SS1-V011 O0 | Subtrahiere von 20 das Produkt aus 4 und y | 20 − 4 + y | falsch | 20 − 4 + y: falsch | ja |
| SS1-V011 O1 | Subtrahiere von 20 das Produkt aus 4 und y | 20 − 4y | richtig | 20 − 4y: richtig | ja |
| SS1-V011 O2 | Subtrahiere von 20 das Produkt aus 4 und y | 4y − 20 | falsch | 4y − 20: falsche Richtung | ja |
| SS1-V011 O3 | Subtrahiere von 20 das Produkt aus 4 und y | (20 − 4) · y | falsch | (20−4)·y: falsch | ja |
| SS1-V012 O0 | Schüler: „Doppelte der Differenz aus a und 3“ = 2a − 3 | Falsch: Es muss 2 · (a − 3) heißen, sonst wird nur a verdoppelt. | richtig | Falsch, muss 2·(a−3): richtig | ja |
| SS1-V012 O1 | Schüler: „Doppelte der Differenz aus a und 3“ = 2a − 3 | Falsch: Es muss a − 3 · 2 heißen, weil die Differenz zuerst kommt. | falsch | Falsch, a − 3·2: falscher Term | ja |
| SS1-V012 O2 | Schüler: „Doppelte der Differenz aus a und 3“ = 2a − 3 | Richtig, denn 2a − 3 und 2 · (a − 3) sind gleichwertig. | falsch | Richtig, gleichwertig: 2a−3 ≠ 2a−6 | ja |
| SS1-V012 O3 | Schüler: „Doppelte der Differenz aus a und 3“ = 2a − 3 | Richtig, denn Punkt vor Strich verdoppelt die ganze Differenz. | falsch | Richtig, Punkt vor Strich: falsch | ja |
| SS1-V013 O0 | Eintritt 6, 2 € je Stunde, h Stunden | 2 + 6h | falsch | 2 + 6h: vertauscht | ja |
| SS1-V013 O1 | Eintritt 6, 2 € je Stunde, h Stunden | (6 + 2)h | falsch | (6+2)h = 8h: falsch | ja |
| SS1-V013 O2 | Eintritt 6, 2 € je Stunde, h Stunden | 6h + 2h | falsch | 6h + 2h = 8h: falsch | ja |
| SS1-V013 O3 | Eintritt 6, 2 € je Stunde, h Stunden | 6 + 2h | richtig | 6 + 2h: richtig | ja |
| SS1-V015 O0 | Umfang Rechteck, Breite x, Länge x+3 (im NACHTRAG) | x · x + 3 · 2 | falsch | x·x + 3·2: Fläche, falsch | ja |
| SS1-V015 O1 | Umfang Rechteck, Breite x, Länge x+3 (im NACHTRAG) | 2 · (x + x + 3) | richtig | 2·(x+x+3) = 4x+6: richtig | ja |
| SS1-V015 O2 | Umfang Rechteck, Breite x, Länge x+3 (im NACHTRAG) | 2 · (x + 3) · x | falsch | 2·(x+3)·x: Produkt, falsch | ja |
| SS1-V015 O3 | Umfang Rechteck, Breite x, Länge x+3 (im NACHTRAG) | 4 · x + 3 · 1 | falsch | 4x + 3·1 = 4x+3: falsch | ja |
| SS1-V020 O0 | 3n+1: gibt es eine Figur mit 60? | Nein, denn 60 − 1 = 59 ist nicht durch 3 teilbar. | richtig | Nein, 60−1 = 59 nicht durch 3 teilbar: richtig | ja |
| SS1-V020 O1 | 3n+1: gibt es eine Figur mit 60? | Nein, denn 60 ist nicht durch 3 teilbar. | falsch | Nein, 60 nicht durch 3 teilbar: falsch, 60 = 3·20 | ja |
| SS1-V020 O2 | 3n+1: gibt es eine Figur mit 60? | Ja, denn 3 · 20 = 60 ergibt Figur 20. | falsch | Ja, 3·20 = 60: falsch, 3·20+1 = 61 | ja |
| SS1-V020 O3 | 3n+1: gibt es eine Figur mit 60? | Ja, denn zwischen Figur 19 und 20 liegt eine Figur mit 60. | falsch | Ja, Figur zwischen 19 und 20: falsch | ja |
| SS1-V021 O0 | 50 + 35h: Bedeutung der 35 | für den Preis der Anfahrt | falsch | Anfahrt: das ist die 50 | ja |
| SS1-V021 O1 | 50 + 35h: Bedeutung der 35 | für die Zahl der Stunden | falsch | Zahl der Stunden: das ist h | ja |
| SS1-V021 O2 | 50 + 35h: Bedeutung der 35 | für den Preis bei null Stunden | falsch | Preis bei null Stunden: das ist die 50 | ja |
| SS1-V021 O3 | 50 + 35h: Bedeutung der 35 | für den Preis je Stunde | richtig | Preis je Stunde: richtig | ja |
| SS1-V022 O0 | A = 8·5 − 2x und B = 5(8−x) + 3x gleich? | Ja, aber nur für x = 0. | falsch | Ja, nur für x=0: falsch, für alle x | ja |
| SS1-V022 O1 | A = 8·5 − 2x und B = 5(8−x) + 3x gleich? | Nein, B enthält ein Plus und A ein Minus. | falsch | Nein, Plus/Minus: falsch | ja |
| SS1-V022 O2 | A = 8·5 − 2x und B = 5(8−x) + 3x gleich? | Ja, beide ergeben 40 − 2x. | richtig | Ja, beide 40 − 2x: richtig | ja |
| SS1-V022 O3 | A = 8·5 − 2x und B = 5(8−x) + 3x gleich? | Nein, A ist stets kleiner als B. | falsch | Nein, A stets kleiner: falsch | ja |
| SS1-V023 O0 | 12·9 − 2·x·6, zwei Streifen je x breit und 6 hoch | Von der Fläche 12 · 9 wird ein Streifen abgezogen, x breit und 6 hoch. | falsch | ein Streifen x breit, 6 hoch: 6x statt 12x, falsch (ein Streifen statt zwei) | ja |
| SS1-V023 O1 | 12·9 − 2·x·6, zwei Streifen je x breit und 6 hoch | Von der Fläche 12 · 9 werden zwei Streifen abgezogen, je x breit und 6 hoch. | richtig | zwei Streifen je x breit und 6 hoch: richtig | ja |
| SS1-V023 O2 | 12·9 − 2·x·6, zwei Streifen je x breit und 6 hoch | Zwei Rechtecke mit den Seiten x und 6 werden zur Fläche 12 · 9 addiert. | falsch | zwei Rechtecke addiert: falsch (addiert statt abgezogen) | ja |
| SS1-V023 O3 | 12·9 − 2·x·6, zwei Streifen je x breit und 6 hoch | Zwei Streifen, je x breit und 9 hoch, werden von der Fläche 12 · 9 abgezogen. | falsch | zwei Streifen je x breit und 9 hoch: 18x statt 12x, falsch (falsche Höhe) | ja |
| SS1-V024 O0 | F(x)=4(x+2), Kind: F(3) = 4·3+2 = 14 | Falsch: Die Klammer wird zuerst gerechnet, F(3) = 4 · 5 = 20. | richtig | Falsch, Klammer zuerst: 4·5 = 20: richtig | ja |
| SS1-V024 O1 | F(x)=4(x+2), Kind: F(3) = 4·3+2 = 14 | Falsch: Richtig ist F(3) = 4 · 3 · 2 = 24. | falsch | Falsch, 4·3·2 = 24: falscher Ersatz | ja |
| SS1-V024 O2 | F(x)=4(x+2), Kind: F(3) = 4·3+2 = 14 | Richtig, denn Punkt vor Strich erlaubt es, die Klammer wegzulassen. | falsch | Richtig, Klammer weglassen: falsch | ja |
| SS1-V024 O3 | F(x)=4(x+2), Kind: F(3) = 4·3+2 = 14 | Falsch: Richtig ist F(3) = 4 + 3 + 2 = 9. | falsch | Falsch, 4+3+2 = 9: falscher Ersatz | ja |

## Funde

Funde vor den Korrekturen (Stand a90bc9b4) und was daraus wurde:

- SM1-V001 F2: Beschreibung „ein Vorzeichen verloren“ ergibt −3 oder 3, nicht 15 (LIVE) – behoben über KORREKTUR (Text)
- SM1-V005 F2: Beschreibung „die 4 nicht gegen die 2 gekürzt“ passt nicht zu −24 – behoben (Text), Aufgabe im NACHTRAG
- SM1-V009 F2: Beschreibung ließ zwei Rechnungen zu, beide −2 (LIVE) – behoben über KORREKTUR (Text)
- SS1-V018 F2: Wert 80 passte nicht zu „Startwert vergessen“ (= 76) – behoben (Wert 76); Beschreibung bleibt und ist weiter mehrdeutig (76 oder 80)
- SS1-V023 O0/O1/O3: Option 0 und 1 beide 12x (zwei richtige), Option 3 unbestimmt – behoben (Optionen neu)
- SM1-V002 F2: Beschreibung lässt zwei Rechnungen zu (1 oder 11), LIVE – OFFEN: nicht geändert, Entscheidung Projektleiter

Im Endzustand weiterhin als Fund gezählt (2):

- SM1-V002 F2: mehrdeutig – zwei Rechnungen möglich (A = 1 gespeichert, B = 11); die Gegenrechnung hat nur A betrachtet. LIVE seit 9.12.; NICHT geändert, Entscheidung offen. Vorschlag: „im Ergebnis das Minus vor dem x-Glied (−x) übersehen“
- SS1-V018 F2: mehrdeutig – zwei Rechnungen möglich (A = 76 gespeichert, B = 80). Entscheidung Projektleiter: Beschreibung bleibt, Wert 76 (war 80). Bei Bedarf eindeutig machen: „ohne den Startwert 5“

## Nur notiert (Stil, nicht geändert)

- SM1-V018 F2 „Dreieckshöhe mit Prismenhöhe verwechselt“: rechnerisch richtig (h = h_d = 5), nur Stil: Fachwort für Kinder schwer. Nicht geändert.
- SM1-V019 Tipp: Stil. Nicht geändert.
- SS1-V012 und SS1-V009 Tipp: Stil. Nicht geändert.
- Tipps und Schreibweisen mit Korrektur (nicht Rechnung): SS1-V020 Tipp (Term gleich 60 setzen), SS1-V019 F2 (Plättchenzahl), SM1-V012 Tipp (Potenz einer Potenz).
