# H3-T3/4: Durchsicht der neun nachgeholten Etappen (18.12.2026)

Nur geprüft, nichts an Paketen oder Erzeugern geändert. Grundlage: Zweig `helfer-h3-t34` (e50bec7a), Inhalte über `tools/h3_luecken_t3.py` (lade_entwurf, karte_von, fb_daten) ausgelesen; Bilder mit dem App-Code (`lernen.js`: lernBild, lernErklaerung) in Headless-Chrome gerendert. Echte Datenbank nur per SELECT bzw. STABLE-Funktionen (test_bereit, pflicht_lernziele) gelesen.
Nicht doppelt: 307/403, 17/104–105, 33/500–502 (anderer Helfer).

## 1. Fundliste

Zahl: **muss vor Sichtbar 2 · sollte 15 · Stil 10**

### muss vor Sichtbar
| # | Einheit/Etappe | Platz/Karte | Problem | Ersatz |
|---|---|---|---|---|
| M1 | 25 gerundet | 395 (Übung S3, pruefung) | Das Beispiel im Aufgabentext verrät die Lösung: „(5,92 als 592)“ – √35 ≈ 5,92, Lösung Lücke 2 = 592. | „… gerundet in Hundertsteln an (z. B. 3,47 als 347).“ |
| M2 | 17 sachaufgabe | Karte, Einstiegsbild und Schrittbild 2 | `bild` hat keine `graphen` → lernKoordinaten nimmt den Geometrie-Zweig (gleicher Maßstab) und dehnt die x-Achse auf −9 … 21 km: negative Kilometer, Achse gestaucht (gerendert geprüft). | Im Karten-`bild` `"streckung": 1` ergänzen (gerendert geprüft: x 0 … 12 km, alle Schrittbilder richtig). |

### sollte
| # | Einheit/Etappe | Platz/Karte | Problem | Ersatz |
|---|---|---|---|---|
| S1 | 25 klammer | Karte, Merke | Regel ohne Fall q < 0, obwohl 89 und 404 genau das prüfen. | „Bei (x − p)² = q mit q ≥ 0 direkt die Wurzel ziehen: ⟦x = p − √q oder x = p + √q⟧. Ist q negativ, gibt es keine Lösung.“ |
| S2 | 25 gerundet | Karte, Merke | „a“ ist nirgends eingeführt; „gibt es nur gerundete Werte“ ungenau. | „Ist bei x² = a die Zahl a keine Quadratzahl, gibst du die Lösungen als Dezimalzahl gerundet an. Exakt schreibst du ⟦±√a⟧.“ |
| S3 | 25 klammer | 401, Lösungsweg | „t − 1 = 2 (die Zeit nach dem Wurf)“ unverständlich. | „(t − 1)² = 4 ⇒ t − 1 = 2 oder t − 1 = −2 ⇒ t = 3 oder t = −1. Nur t = 3 passt, t = −1 läge vor dem Wurf.“ |
| S4 | 60 exp_log | Karte, Schritte | Kann-Satz-Beispiel f(x) = 2ˣ + 4 und das Vertauschen von x und y (Aufgaben 79–89) kommen auf der Karte nicht vor. | Schritt 4 ergänzen: „f(x) = 2ˣ + 4, gesucht f⁻¹(68): erst 4 abziehen, 2ˣ = 64, dann log₂ 64 = ⟦6⟧.“ |
| S5 | 60 exp_log | Karte Merke; 390 | „log_b x“ wird wörtlich mit Unterstrich angezeigt (gerendert). | Merke: „Der ⟦Logarithmus⟧ ist die Umkehrung von bˣ. Der Logarithmus zur Basis b von x fragt: b hoch wie viel ergibt x?“ · 390: „… geht der Graph des Logarithmus zur Basis b durch (49 | 2)?“ |
| S6 | 60 exp_log | 356, Option 1 | „Weil −4 keine Zweierpotenz ist, aber 4 schon.“ ist nicht eindeutig falsch. | Option: „Weil man −4 nicht durch 2 teilen kann.“ · FB 2: „Prüfe: −4 : 2 = −2 geht. Woran liegt es wirklich?“ |
| S7 | 85 explizit | Karte | Kann-Satz „prüfen, ob eine Zahl in der Folge vorkommt“ fehlt auf der Karte (Aufgaben 336, 338, 339, 342, 343). | Schritt ergänzen: „Kommt 40 vor? 3n − 2 = 40 ⇒ n = 14. n ist eine natürliche Zahl, also ist 40 = a₁₄.“ |
| S8 | 85 erkennen | 79, Fehlbild 2 (Wert −36) | Text „letzte Differenz noch einmal benutzt“ passt nicht: −36 IST die letzte Differenz (−24 − 12), nicht −24 + (−36). | „Kann es sein, dass du den Abstand der letzten beiden Glieder angegeben hast? Gesucht ist das nächste Glied – prüfe die Quotienten.“ |
| S9 | 307 verschiebung_eigenschaften | Karte, Wörter | „Umlaufsinn“, „Urbild“, „winkeltreu/flächentreu/parallelentreu“ in 12 Aufgaben/Lösungswegen, nicht erklärt. | Wörter: [„Umlaufsinn“, „Reihenfolge A → B → C im oder gegen den Uhrzeigersinn“], [„Urbild“, „die Figur vor dem Verschieben (Original)“], [„winkeltreu, flächentreu“, „Winkel bzw. Fläche bleiben gleich“]. |
| S10 | 307 | 97 FB1, 98 FB1, 99 FB2, 100 FB1 | „Prüfe am Bild …“ – die Aufgaben haben kein Bild. | „Zeichne ein Dreieck ABC und verschiebe es: Laufen A′, B′, C′ noch in derselben Drehrichtung?“ (Rest des Satzes wie bisher) |
| S11 | 307 | 405, Schablone | „A = □ FE“ kollidiert mit Punkt A; Länge ohne Einheit. | „C′(□ | □); Fläche = □ FE; A′B′ = □ LE“ |
| S12 | 17 sachaufgabe | Karte, Merke | „Die Grundgebühr zuerst abziehen“ falsch, wenn die Grundgebühr gesucht ist (356, 359, 360) oder Tarife verglichen werden. | „Bedingung in den Tarif einsetzen und nach dem gesuchten Parameter auflösen. Ist der Preis pro Einheit gesucht, ziehst du zuerst die ⟦Grundgebühr⟧ ab.“ |
| S13 | 17 parallelenschar | Grafiken 27, 102, 204, 205, 308, 311 | t = −3 / 1 / 3 liegt zwischen den Gitterlinien (schritt_y automatisch 2); Gerade läuft durch Achsenzahlen. | `"schritt_y": 1` in allen acht Grafiken (gerendert geprüft). |
| S14 | 33 bedingung_lesen | 480, 482, FB 3 | Option „6/85“ = A + B, nicht „alle Personen“. | „Kann es sein, dass du die Anzahlen von A und B addiert hast? Geteilt wird nur durch die Gruppe hinter dem Strich.“ |
| S15 | 33 | 107, Option 0 | „… mehr als 70 Personen befragt“ bei Flügen. | „Ja, wenn mehr als 70 Flüge gezählt wurden.“ Hinweis: dieselbe Satzschablone wie 500–502 steht auch in den Übungen 107, 481, 483 – an den anderen Helfer. |

### Stil
St1 307: A'C' (Apostroph, 91–95) neben A′ (Strich, 363–405) – einheitlich ′. · St2 307 108/362: Fehlbild „eine Zahl des Vektors“, gerechnet sind beide → „die Zahlen des Vektors“. · St3 17 31/33/347/360: Hinweis „Tippe den Term ein“ bei Lücken □x + □ (bestehende Konvention, 152× im Bestand). · St4 85 erkennen Wörter „Nachbar minus Glied“ → „nächstes Glied minus Glied davor“. · St5 25 gerundet 392 FB 3 (Option „4,0“): „Kann es sein, dass du auf Ganze gerundet hast? Eine Dezimale heißt eine Stelle nach dem Komma.“ · St6 25 gerundet 67 Lösungsweg „≈ 9,1“ bei zwei Dezimalen → „≈ 9,10“. · St7 17 Karten: Graphnamen („t = 7“, „m = 2“, „falsch“) überdecken Linie bzw. Punkt P. · St8 17 sachaufgabe: „m = 0,35 €“ → „0,35 € pro kWh“. · St9 85 erkennen 438 Lösungsweg „16/19; 0,8125; 10/13“ einheitlich als Brüche. · St10 25 gerundet 55/56: Toleranz 0,1 bei „auf eine Dezimale“ nimmt auch 9,6/9,8 an (falls Toleranz einschließend wirkt) – prüfen.

Alle übrigen Lösungen, Lösungswege und Fehlbild-Werte nachgerechnet: stimmig.

## 2. Ablesegrafiken E17 parallelenschar
Liste stimmt (8 Grafiken: 25, 27 Übung; 102 Test; 204, 205 Korrektur; 308, 311, 312 Sicherung). Alle: x −5…5, y −6…6, Achsen und Steigung richtig, Gerade schneidet die y-Achse genau bei der Lösung.
| Platz | m / t | Ergebnis |
|---|---|---|
| 25 | 1,5 / −4 | ok (t auf Gitterlinie) |
| 27 | −1,5 / −3 | ok, aber t zwischen Gitterlinien; Gerade durch „−2“ |
| 102 | 2,5 / 1 | ok, t zwischen Gitterlinien |
| 204 | −1 / 3 | ok, t zwischen Gitterlinien, streift „4“ |
| 205 | −0,75 / 3 | ok, t zwischen Gitterlinien |
| 308 | −2 / −3 | ok, t zwischen Gitterlinien; Gerade durch „−2“ |
| 311 | −3 / 1 | ok, t zwischen Gitterlinien; Gerade durch „2“ |
| 312 | −3 / −4 | ok; Gerade durch „−2“ |
Empfehlung S13 (`schritt_y: 1`). PNG lokal unter /home/claude/h3t34-bilder/ (nicht im Repo).

## 3. Kür und Flugtest
(a) FT-A gilt für ALLE Kür-Etappen: `test_bereit` zählt vor dem ersten Flugtest jede Etappe aus `inhalt.etappen` (Kommentar: „Pflicht und Kür“), ausgenommen nur Etappen ohne zählende Übung. `test_starten_intern` (Flugtest) zieht zudem ALLE freigegebenen `pool = 'test'`-Aufgaben der Einheit (mit verstehen_test_an: je Etappe die erste ersetzende V-Aufgabe), also auch die der Kür. Beispiel Einheit 19: `spiegeln` ist Kür (gym_by), hat 1 Testfrage, sperrt.
Zahlen (SELECT 18.12.): 95 freigegebene Einheiten, 629 Etappen; 66 Einträge in lernziele_vertiefung (37 Einheiten); für die Schulart beider Kinder sind 61 Etappen in 35 Einheiten Kür. Bisher abgeschlossene Flugtests: 24 (8 + 16); davon 9 mit Kür-Testfrage (2 + 7); bei 4 (1 + 3) war die zuletzt vor dem Test gelandete Etappe eine Kür-Etappe (also Verzögerung durch Kür, obere Schätzung; Verzug im Mittel ≈ 1 h bzw. ≈ 11 h). Heute sperrt Kür allein bei einem Kind 2 Einheiten (noch nicht begonnen).
(b) Kleinste Korrektur (Skizze): (1) `test_bereit`, CTE `w`: vor dem Flugtest nur Pflicht-Etappen sperren lassen – `case when v_block then z.pflicht and z.status = 'offen' else (v_pf_null or z.pflicht) end` mit `v_pf_null := schule.pflicht_lernziele(p_l, p_e) is null` (sonst würden Einheiten ohne Pflichtliste gar nicht mehr sperren). (2) `test_starten_intern`, Flugtest-Zweig (beide VTEST-Varianten): Testaufgaben einer Kür-Etappe nur aufnehmen, wenn `schule.etappe_fertig(karte_stand)` wahr ist (Join auf lernziel_stand.pflicht nach lernziele_anlegen + karte_stand). Nachtragstest/Nachtest/Korrektur bleiben (laufen schon nur über Pflicht bzw. Status 'fehler').
Risiko: Einheiten mit leerer Pflichtliste '{}' (z. B. 307 für gym_by – alles Kür): ohne Zusatzregel wäre der Flugtest sofort offen und leer → Entscheidung nötig (wie heute sperren oder „nichts_zu_testen“). Client (Anzeige offene Etappen) bleibt passend, weil die Liste nur kürzer wird. Punkte/Quote des Flugtests ändern sich (weniger Fragen). Aufwand: 2 Funktionen, ca. 10–15 Zeilen, plus Nachbau-Test (Wege: Kür gelandet/nicht gelandet, Liste null/leer/gefüllt) – etwa ein halber Tag.
(c) Beide Kinder haben die Einheiten 85, 33, 307 noch nicht begonnen (keine Karten, keine Lernziel-Zeilen, kein Flugtest). Ohne Korrektur: 85 wechselt von 8 auf 10 sperrende Etappen (erste Kür der Einheit, 2 Testfragen 344/456 kommen in den Flugtest); 33 von 11 auf 12 (davon nur 5 Pflicht; neue Testfrage 493); 307 (gym_by, alles Kür): 5 → 6 (Testfrage 106) – bei einem Kind ist 307 derzeit ohnehin „ohne Test“ (Zusatz/Wiederholung). Mit Korrektur: in 85 sperrt nichts Neues, in 33 sperren nur 5 statt 12 Etappen; 307 hängt an der Entscheidung zu leeren Pflichtlisten. Empfehlung: Korrektur (b) vor oder zusammen mit Paket S von 85/33/307 entscheiden; bis dahin ist das Einspielen unkritisch, weil niemand dort steht.

## 4. Alte Verstehens-Testauswahl in E17
verstehen_test_an ist für beide Kinder an (verstehen_an = true). Flugtest-Zweig: je Etappe mit ersetzender V-Aufgabe (`aufgabe_vtest.ersetzt_test`) nur die erste V-Aufgabe (rn = 1), sonst alle Testaufgaben ohne vtest-Eintrag. Heute: alle 11 Etappen haben eine V-Aufgabe → 11 Fragen (Kennungen 55510 … 55525, eine je Etappe, sortiert nach Etappen-Platz), darunter die drei Kür-Etappen einsetzen/wirkung/bueschel. Die 11 alten Testaufgaben (15793 … 37623) werden nicht gezogen.
Nach Paket S: die Pakete schreiben `aufgabe_vtest` nicht (keine insert/update/delete; nur md5-Fingerabdruck). Die neuen Test-Aufgaben 102 (parallelenschar) und 106 (sachaufgabe) haben keinen vtest-Eintrag → Zweig „not ist_neu“ → beide kommen dazu. Ergebnis: 13 Fragen, die 11 V-Fragen bleiben unverändert, Reihenfolge nach neuem Etappen-Platz (9 und 12). Hinweis: die Zahl „flugtest_fragen“ im Bericht von Paket S zählt nach der alten Regel (ohne vtest) – ergibt ebenfalls 13, beschreibt aber nicht die tatsächlich benutzte V-Auswahl.
