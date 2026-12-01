# rollend-formeln – Übungsaufgaben im neuen Muster für `gleichungen.formeln` (Klasse 8, Einheit 21)

40 neue Übungsaufgaben (Pool `uebung`), 8 je Etappe, Kennungen RFO-V001 bis RFO-V040. Nichts eingespielt. Eigene Aufgaben, keine Schulbuch- oder Prüfungsaufgaben, neutrale Figurennamen.

## Format und Werkzeuge (aus rollend-15 übernommen)

- `kern.py` unverändert aus `rollend-15` (nur Kopfzeile); `bauen.py` aus `rollend-15` mit geänderter Auswahl (nur `gleichungen.formeln`), Kürzel `RFO`, Umfang „8 Aufgaben je Etappe“ statt „12–18 je Einheit“, zusätzlicher Prüfung „Stufen 1–3, mindestens drei Formen und zwei Antwortformen je Etappe“. Alle übrigen Prüfungen von R15 laufen unverändert (Doppelung gegen Bestand und alle Runden, Fehlbild-Rechnungen, Tipp verrät nichts, Regel-Katalog, `tools/inhalt_pruefen.py`, `tools/vorrat_pruefen.py`, Negativproben).
- `gegenrechnung.py`: eigene, unabhängige Neuberechnung aller 40 Sollwerte (Suchen in der Ausgangsformel, exakte Brüche).
- `blind-<n>-<etappe>.md`: je Etappe die Eingabe für die Blindlösung (Erklärung der Karte bis zu dieser Etappe, Text, Antwortform, Möglichkeiten, Tipp – ohne Lösungen).
- `regeln.py`, `regeln-zuordnung.md`: von `bauen.py` erzeugt.

## Aufbau je Etappe

| Platz | Form | Typ / Stufe | Antwort |
|---|---|---|---|
| 1 | Lückenweg (zählt nicht) | direkt / 1 | Lücken |
| 2 | Anwenden | direkt / 1 | Zahl |
| 3 | Anwenden (Sache) | einkleidung / 2 | Zahl |
| 4 | Umkehren | umkehr / 2 | Zahl |
| 5 | Umkehren | rueckwaerts / 3 | Zahl oder Lücken |
| 6 | Verfahren wählen | mehrschritt / 2 | Auswahl (4) |
| 7 | Zwei Wege oder Brücke | mehrschritt bzw. darstellung / 2 | Zahl |
| 8 | Fehler-Detektiv | fehler / 3 | Auswahl (Zeile) |

Stufen gesamt 10 / 20 / 10; sechs Formen je Etappe, sieben im Gesamtpaket: Lückenweg 5, Anwenden 10, Umkehren 10, Verfahren wählen 5, Zwei Wege 3, Brücke 2, Fehler-Detektiv 5 (Fehlerzeile 1: 1, 2: 2, 3: 2). Regel: `rr.gegenrechnung` (34), `id.flaeche_raum.aus_dem_rechteck` (6, Dreiecksfläche); Fehlbild-Kennungen aus dem Katalog bei 26 Fehlbildern.

## Wortlisten (Vorgabe 1, aus den Erklärungen der Etappen)

- **ein_schritt:** Formel, umstellen, Umkehrrechnung (mal ↔ geteilt, plus ↔ minus), Preis, Kilopreis, Menge. In den Aufgaben jede Formel mit der Bedeutung ihrer Buchstaben eingeführt; kein Wort späterer Etappen (kein „Umfang“, keine „Grundgebühr“).
- **zwei_schritte:** + Grundgebühr, rückwärts. „Aufnahmegebühr“ (V011) und „Anfahrt“ (V010) im Text erklärt.
- **pruefen:** + Umfang (in V017, V022, V024 zusätzlich in Klammern erklärt), Probe mit Zahlen, erfundene Zahlen („keine 0 und keine 1“).
- **einsetzen:** + Einheit, v = s : t, h. „km/h“ und Minuten als Alltagswissen.
- **geometrie:** + Flächenformel A = g · h : 2, Höhe, Grundseite. Rechteck A = a · b steht im Text (V034); Quaderformel als „Zur Erinnerung“-Satz (V036, Regel 1).

## Prüfläufe

- `python3 -I inhalte/mathe-profi/rollend-formeln/bauen.py` → OK (inhalt_pruefen Bestand + neu Code 0 → 0; vorrat_pruefen 40 Aufgaben, 0 Meldungen; 211 Negativproben bestanden).
- `python3 -I inhalte/mathe-profi/rollend-formeln/gegenrechnung.py` → 0 Abweichungen.
- `python3 -I inhalte/mathe-profi/pruefen-aufgabentexte.py rollend-formeln` → 40 geprüft, 0 auffällig.

## Offene Punkte für die Koordination

- **Einspielen:** `tools/rollend_sql.py` erkennt Runden nur an `rollend-<Zahl>` (`runde_von`). Der Ordnername `rollend-formeln` (wie beauftragt) wird dort nicht als Runde gelesen; zum Einspielen braucht es entweder eine Nummer (z. B. `rollend-16`) oder eine Anpassung des Werkzeugs (nicht meine Aufgabe, nichts unter `tools/` geändert).
- Kennungsvorsatz `RFO-V…` neu gewählt (R15 nutzte `R15-V…`).

## Tabelle je Aufgabe (Vorgabe 19)

„✓“: Punkte 1–17 von Hand durchgesehen (Wörter, Variable eingeführt, Sachlage möglich, Zahlenbereich, Modell vollständig, Antwort nicht in Text oder Tipp – letzteres auch vom Werkzeug geprüft, eine richtige Möglichkeit, Fehlbilder als Rechnung). Blindlösung: 1. Lauf 39 von 40 wie Soll (Abweichung V021); nach den Befunden geändert: V005, V012, V013, V015, V016, V020, V021, V023, V029, V032, V036, V037 (Lauf für diese steht aus). V014 geprüft und belassen. 2. Lauf der 12: alle wie Soll. Danach nur Fehlbilder bereinigt (Paket-Werkzeug): ganze Zahlen in den Lücken-Fehlbildern von V009, V015, V025, V031, V033, V039, glatte Werte statt periodischer in V010, V026, V030; Aufgabentexte unverändert. Nach Urteil 1284 geändert (Blindlauf der Endfassung bestanden (30.11., Werkstatt-Nachricht 1285; Urteil 1288)): alle fünf Fehler-Detektive V008, V016, V024, V032, V040 zeigen jede Zeile als vollständige Gleichung; auf jedem zulässigen Rechenweg gibt es genau eine erste falsche Zeile (V016 hatte zwei begründbare Fehlerzeilen, weil man 33 = 6 + 3 · s zuerst ganz durch 3 teilen darf; jetzt steht dort s = 33 : 3 − 6, das ist auf jedem Weg falsch). Tipps von V008 und V040 jetzt „Probe mit dem Ergebnis“, V032 „Prüfe jede Zeile einzeln: Stimmt die Rechnung, und stimmen die Einheiten?“ (Nachtrag nach dem Blindlauf: vorher zeigte „Eine Stunde hat 60 Minuten“ auf Zeile 3), damit kein Tipp auf die Fehlerzeile zeigt. V036 Sachlage Löschwasserbehälter statt Sandkasten. Alle 40 Tipps durchgesehen: keiner nennt ein Ergebnis oder eine Wahl; der Tipp-Knopf steht im Üben schon vor der ersten Antwort.

| Kennung | Etappe | Form | Stufe | Antwort | Soll | Eigenprüfung 1–17 | Blindlösung | offene Zweifel |
|---|---|---|---|---|---|---|---|---|
| RFO-V001 | ein_schritt | lueckenweg | 1 | luecken | [7, 14] | ✓ | bestanden (1. Lauf) | – |
| RFO-V002 | ein_schritt | anwenden | 1 | zahl | 9 | ✓ | bestanden (1. Lauf) | – |
| RFO-V003 | ein_schritt | anwenden | 2 | zahl | 8 | ✓ | bestanden (1. Lauf) | – |
| RFO-V004 | ein_schritt | umkehren | 2 | zahl | 13 | ✓ | bestanden (1. Lauf) | – |
| RFO-V005 | ein_schritt | verfahren_waehlen | 2 | auswahl | y = 5 · x | ✓ | bestanden (1. Lauf), danach geändert: Tipp war die Wahl selbst → Denkanstoß | leicht; die Auswahl prüft nur die Umkehrrechnung von „mal“ |
| RFO-V006 | ein_schritt | zwei_wege | 2 | zahl | 12 | ✓ | bestanden (1. Lauf) | – |
| RFO-V007 | ein_schritt | umkehren | 3 | zahl | 16.6 | ✓ | bestanden (1. Lauf) | – |
| RFO-V008 | ein_schritt | fehler_detektiv | 3 | auswahl | In Zeile 2 | ✓ | bestanden (1. Lauf); nach Urteil 1284 geändert (Blindlauf der Endfassung bestanden (30.11., Werkstatt-Nachricht 1285; Urteil 1288)): Zeilen als vollständige Gleichungen | – |
| RFO-V009 | zwei_schritte | lueckenweg | 1 | luecken | [16, 8] | ✓ | bestanden (1. Lauf) | – |
| RFO-V010 | zwei_schritte | anwenden | 1 | zahl | 5 | ✓ | bestanden (1. Lauf) | – |
| RFO-V011 | zwei_schritte | anwenden | 2 | zahl | 10 | ✓ | bestanden (1. Lauf) | – |
| RFO-V012 | zwei_schritte | umkehren | 2 | zahl | 11 | ✓ | bestanden (1. Lauf), danach geändert: Minus vor dem Produkt (Karte zeigt nur Plus) → Pflanze H = 12 + 1,5 · t | – |
| RFO-V013 | zwei_schritte | verfahren_waehlen | 2 | auswahl | (30 − 5) : 2,5 | ✓ | bestanden (1. Lauf), danach geändert: Möglichkeiten klangen wie die Karte → Rechnungen an einer Fahrt (5 € + 2,5 €/km, 30 €) | – |
| RFO-V014 | zwei_schritte | bruecke | 2 | zahl | 1.5 | ✓ | bestanden (1. Lauf) | Tabelle als Grafik (in der App dargestellt); Grundgebühr aus zwei Zeilen erschließen |
| RFO-V015 | zwei_schritte | umkehren | 3 | luecken | [5, 12] | ✓ | bestanden (1. Lauf), danach geändert: zwei Unbekannte aus zwei Fahrten (nicht von der Karte) → Grundgebühr aus einer Fahrt, dann Strecke rückwärts [5; 12] | zwei Fahrten vergleichen (Steigung) – über die Karte hinaus, als Stufe 3 |
| RFO-V016 | zwei_schritte | fehler_detektiv | 3 | auswahl | In Zeile 1 | ✓ | bestanden (1. Lauf), danach geändert: Zahlen des Kartenbeispiels und Tipp mit der Lösung → 6 € + 3 €/km, 33 €; Tipp „Probe machen“; nach Urteil 1284 geändert (Blindlauf der Endfassung bestanden (30.11., Werkstatt-Nachricht 1285; Urteil 1288)): Zeilen als vollständige Gleichungen | – |
| RFO-V017 | pruefen | lueckenweg | 1 | luecken | [28, 24] | ✓ | bestanden (1. Lauf) | – |
| RFO-V018 | pruefen | anwenden | 1 | zahl | 30 | ✓ | bestanden (1. Lauf) | reines Einsetzen (Stufe 1) als Vorstufe der Probe |
| RFO-V019 | pruefen | anwenden | 2 | zahl | 131 | ✓ | bestanden (1. Lauf) | – |
| RFO-V020 | pruefen | umkehren | 2 | zahl | 18 | ✓ | bestanden (1. Lauf), danach geändert: brauchte 5n − 8 = n → Probe mit n = 4 einer falschen Umstellung (Soll 18) | – |
| RFO-V021 | pruefen | verfahren_waehlen | 2 | auswahl | m = P : k | ✓ | 1. Lauf abweichend, geändert: ABWEICHUNG (Leser: „k = 3 und m = 2“) → neu: vier Umstellungen mit P = 6, k = 3 prüfen, keine 0/1 in den Möglichkeiten (Soll „m = P : k“) | – |
| RFO-V022 | pruefen | zwei_wege | 2 | zahl | 15 | ✓ | bestanden (1. Lauf) | zwei Wege mit gleichwertiger Rechnung (: 3 und · 1/3); prüft das Erkennen der Gleichwertigkeit nur schwach |
| RFO-V023 | pruefen | umkehren | 3 | luecken | [22, 9] | ✓ | bestanden (1. Lauf), danach geändert: brauchte 1 + 2,5s = 3,5s, Antwort 1 → Probe mit s = 5 der vertauschten Umstellung [22; 9] | Lösung 1 – gewollt, zeigt die Kartenregel „keine 1 für die Probe“ |
| RFO-V024 | pruefen | fehler_detektiv | 3 | auswahl | In Zeile 3 | ✓ | bestanden (1. Lauf); nach Urteil 1284 geändert (Blindlauf der Endfassung bestanden (30.11., Werkstatt-Nachricht 1285; Urteil 1288)): Zeilen als vollständige Gleichungen | – |
| RFO-V025 | einsetzen | lueckenweg | 1 | luecken | [4, 240] | ✓ | bestanden (1. Lauf) | – |
| RFO-V026 | einsetzen | anwenden | 1 | zahl | 315 | ✓ | bestanden (1. Lauf) | – |
| RFO-V027 | einsetzen | anwenden | 2 | zahl | 105 | ✓ | bestanden (1. Lauf) | – |
| RFO-V028 | einsetzen | umkehren | 2 | zahl | 14.4 | ✓ | bestanden (1. Lauf) | – |
| RFO-V029 | einsetzen | verfahren_waehlen | 2 | auswahl | 63 km : 14 km/h | ✓ | bestanden (1. Lauf), danach geändert: Kartenbeispiel 45 km / 18 km/h und Tipp mit der Lösung → 63 km / 14 km/h, Tipp „Einheit prüfen“ | – |
| RFO-V030 | einsetzen | bruecke | 2 | zahl | 4.5 | ✓ | bestanden (1. Lauf) | Tabelle als Grafik |
| RFO-V031 | einsetzen | umkehren | 3 | luecken | [12, 105] | ✓ | bestanden (1. Lauf) | – |
| RFO-V032 | einsetzen | fehler_detektiv | 3 | auswahl | In Zeile 3 | ✓ | bestanden (1. Lauf), danach geändert: Kartenfehler t = v : s → Fehler beim Umrechnen 1,5 h = 1 h 50 min (Fehlerzeile 3); nach Urteil 1284 geändert (Blindlauf der Endfassung bestanden (30.11., Werkstatt-Nachricht 1285; Urteil 1288)): Zeilen als vollständige Gleichungen | – |
| RFO-V033 | geometrie | lueckenweg | 1 | luecken | [70, 7] | ✓ | bestanden (1. Lauf) | – |
| RFO-V034 | geometrie | anwenden | 1 | zahl | 7 | ✓ | bestanden (1. Lauf) | – |
| RFO-V035 | geometrie | anwenden | 2 | zahl | 30 | ✓ | bestanden (1. Lauf) | – |
| RFO-V036 | geometrie | umkehren | 2 | luecken | [28, 5] | ✓ | bestanden (1. Lauf), danach geändert: drei Faktoren ohne Anbahnung → Lücken: erst a · b, dann c [28; 5]; nach Urteil 1284 geändert (Blindlauf der Endfassung bestanden (30.11., Werkstatt-Nachricht 1285; Urteil 1288)): Sachlage Löschwasserbehälter statt Sandkasten | Quaderformel steht als Erinnerungssatz im Text (nicht auf der Karte) |
| RFO-V037 | geometrie | verfahren_waehlen | 2 | auswahl | 2 · 18 : 4 | ✓ | bestanden (1. Lauf), danach geändert: Formeln wie die Karte → Rechnungen an einem Dreieck (18 cm², 4 cm) | – |
| RFO-V038 | geometrie | zwei_wege | 2 | zahl | 9 | ✓ | bestanden (1. Lauf) | – |
| RFO-V039 | geometrie | umkehren | 3 | luecken | [36, 6] | ✓ | bestanden (1. Lauf) | – |
| RFO-V040 | geometrie | fehler_detektiv | 3 | auswahl | In Zeile 2 | ✓ | bestanden (1. Lauf); nach Urteil 1284 geändert (Blindlauf der Endfassung bestanden (30.11., Werkstatt-Nachricht 1285; Urteil 1288)): Zeilen als vollständige Gleichungen | – |


## Prüfvermerk (Stand 1.12.)

Blindläufe: 1. Lauf alle 40 (39 wie Soll, V021 abweichend und neu gefasst); 2. Lauf der 12 danach geänderten Aufgaben (alle wie Soll); 3. Lauf nach Urteil 1284: V008, V016, V024, V032, V036, V040 (alle wie Soll; bei den Fehler-Detektiven kein zulässiger Weg mit anderer erster Fehlerzeile). Ausgenommen: Bei V032 wurde danach nur noch der Tipp geändert – diese letzte Fassung wurde nicht erneut blind gelesen. Gegenprüfung: Urteil 1288 (Ja mit Auflagen; Auflage = dieser Vermerk).
