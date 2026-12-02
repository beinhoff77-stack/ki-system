# rollend-heft7 – „Konstruieren im Heft, die App prüft das Ergebnis“ (Auftrag HEFT-K7, Kürzel HK7)

63 neue Übungen (HK7-V001 bis V063) für die Konstruktions-Etappen der Klasse 7, nur angehängt (Pool `uebung`), nichts eingespielt.
Bau und Prüfung: `python3 -I inhalte/mathe-profi/rollend-heft7/bauen.py` (muss mit `OK` enden; übernommen aus rollend-15, Abweichungen mit „HEFT-K7“ markiert).
Quelltext je Einheit: `th_*.py`; Zweitrechnung der Sollwerte über Koordinaten: `geo.py`.

## Etappen (Auswahl) und was es schon gab

| Einheit | Etappe | Bestand (Übungen) | neu: A Heft (Stufe 1/2/3) · B Plan ordnen (1/2) · C Fehler finden (3/3) |
|---|---|---|---|
| abbildungen.kongruenz (Teil 1) | mittelsenkrechte (mit Lot) | 20, Eigenschaften/Abstände, Schritte als Auswahl | 3 · 2 · 2 |
| | winkelhalbierende | 20 | 3 · 2 · 2 |
| geometrie.konstruktion (Teil 1) | gleichschenklig | 23, Winkel rechnen | 3 · 2 · 2 |
| | kongruenzsatz (SSS/SWS/WSW/SsW) | 25, Satz erkennen | 3 · 2 · 2 |
| | konstruierbar | 25, Ungleichung/Winkelsumme | 3 · 2 · 2 |
| | planfigur (Höhen) | 19, Schritte als Auswahl, Koordinaten | 3 · 2 · 2 |
| geometrie.kreis | thales | 23 | 3 · 2 · 2 |
| | tangente | 24 | 3 · 2 · 2 |
| | umkreis_inkreis | 23 | 3 · 2 · 2 |

Nicht aufgenommen: Spiegeln/Verschieben/Drehen (im Koordinatengitter ist das Ergebnis schon rechenbar, Messen bringt nichts Neues), Ortslinien (Gym Kl. 5),
`vierecke_konstruieren` (RS Kl. 8), `umkehrung`/`beweis`/`lage` (keine Konstruktion).

## Formen
- **A (Heft):** `form = anwenden`, `zaehlt = nein`, Frage mit **`f.heft = true`**, Zahl mit `toleranz`. Text beginnt mit „Nimm dein Heft, Zirkel und Geodreieck.“
  Gemessen wird nur, was in Klasse 7 nicht rechenbar ist. Sollwert per Formel (Kosinus-/Sinussatz, Pythagoras) und zweitens über Koordinaten (`geo.py`), Abweichung höchstens 0,004.
  Jedes Fehlbild (typische Fehlkonstruktion: falsche Skala, Winkel/Radius an der falschen Ecke, zweite SsW-Lösung, Inkreis statt Umkreis …) liegt außerhalb der Toleranz (bauen.py prüft).
  Lösungsweg: Konstruktionsschritte mit den Zahlen, typische Zeichenfehler, gerechneter Wert und Bereich, der als richtig zählt.
- **B (Plan ordnen):** `verfahren_waehlen`, Auswahl: nächster Schritt (Stufe 1, `erkennen`) bzw. Reihenfolge P/Q/R/S (Stufe 2, `mehrschritt`; gleichwertige Reihenfolgen sind nie unter den Optionen).
- **C (Fehler finden):** `fehler_detektiv`, Stufe 3, Konstruktionsbeschreibung mit genau einem falschen Schritt („In welcher Zeile passiert der erste Fehler?“).

## Toleranzen
| Fall | Toleranz | Grund |
|---|---|---|
| Strecke, ein Konstruktionsschritt | ±0,2 cm | Zirkel/Geodreieck ≈ 1 mm, Ablesen ≈ 1 mm |
| Strecke aus Folgekonstruktion (Schnitt konstruierter Linien, Kreismittelpunkte, Thaleskreis) | ±0,3 cm | Fehler addieren sich |
| Winkel im konstruierten Dreieck | ±2° | Geodreieck 1°, Konstruktion ≈ 1° |
| Winkel aus Folgekonstruktion | ±3° | wie oben |
| Maßstab 1 : 1 000 | ±2 m bzw. ±3 m | = 2 bzw. 3 mm in der Zeichnung |
Bisher gab es im Bestand keine Mess-Aufgaben mit Toleranz (Toleranz nur bei Rundung); bauen.py erlaubt die größere Toleranz nur für Heft-Aufgaben.

## Einspielen (nicht gemacht)
Format der Vorrats-Runden, also `tools/rollend_sql.py`. Dort fehlt nur die Rundennummer: `NAMENSRUNDEN = {'formeln': 50, 'heft7': 51}` (Probe mit dieser Zeile: 63 Aufgaben, 3 Einheiten, OK).
`f.heft` steht in der Frage (jsonb) und braucht keine Datenbankänderung; die App ignoriert es bis zum Heft-Symbol.
