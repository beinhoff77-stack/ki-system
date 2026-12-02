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
- **A (Heft):** `form = anwenden`, `zaehlt = nein`, Frage mit **`f.heft = true`**, Zahl mit `toleranz`. Text beginnt mit „Nimm Heft, Zirkel und Geodreieck.“
  Gemessen wird nur, was in Klasse 7 nicht rechenbar ist. Sollwert per Formel (Kosinus-/Sinussatz, Pythagoras) und zweitens über Koordinaten (`geo.py`), Abweichung höchstens 0,004.
  Jedes Fehlbild (typische Fehlkonstruktion: falsche Skala, Winkel/Radius an der falschen Ecke, zweite SsW-Lösung, Inkreis statt Umkreis …) liegt außerhalb der Toleranz (bauen.py prüft).
  Lösungsweg: Konstruktionsschritte mit den Zahlen, typische Zeichenfehler, gerechneter Wert und Bereich, der als richtig zählt.
- **B (Plan ordnen):** `verfahren_waehlen`, Auswahl: nächster Schritt (Stufe 1, `erkennen`) bzw. Reihenfolge P/Q/R/S (Stufe 2, `mehrschritt`; gleichwertige Reihenfolgen sind nie unter den Optionen).
- **C (Fehler finden):** `fehler_detektiv`, Stufe 3, Konstruktionsbeschreibung mit genau einem falschen Schritt („In welcher Zeile passiert der erste Fehler?“).

## Toleranzen (nach der Gegenprüfung, Regel in bauen.py festgeschrieben)
- **Regel:** Toleranz ≥ Worst Case der Fehlerfortpflanzung (1 mm bzw. 1° je Konstruktionsschritt, auch für konstruierte Hilfslinien, dazu 1 mm bzw. 1° Ablesen; im Maßstab umgerechnet),
  mindestens ±0,3 cm bzw. ±3°, Längen auf 0,1 aufgerundet. Jedes Fehlbild liegt mindestens 2 × Toleranz vom Sollwert. Wo beides nicht ging, wurden die Maße geändert
  (V005 Straße unter 30° statt 50°, V010 andere Seiten, V012 Winkel 80° statt 50°, V015 Basis 10/Schenkel 7, V022 Seiten 9/8/10, V029 a = 6,6 cm, V031 SsW mit a deutlich über der Mindestlänge).
- Modell je Aufgabe: `empf.py` (Messwert als Funktion aller gezeichneten Größen); Tabelle mit Worst Case, Toleranz und kleinstem Fehlbild-Abstand: `empfindlichkeit.md` (erzeugt).
- Ergebnis: Längen ±0,3 oder ±0,4 cm, Winkel ±3°, Maßstab 1 cm ≙ 1 m ±0,4 m, 1 : 1 000 ±3 bzw. ±4 m.
- Jede Heft-Aufgabe beginnt gleich: „Nimm Heft, Zirkel und Geodreieck.“ (bauen.py prüft).
- **Klassenstufe:** HK7-V038, V040, V043, V050, V052, V054 sind ab Klasse 9 mit dem Satz des Pythagoras ausrechenbar – für Klasse 7 als Messaufgabe in Ordnung, nicht in höhere Klassen übernehmen.

## Einspielen (nicht gemacht)
Format der Vorrats-Runden, also `tools/rollend_sql.py`. Dort fehlt nur die Rundennummer: `NAMENSRUNDEN = {'formeln': 50, 'heft7': 51}` (Probe mit dieser Zeile: 63 Aufgaben, 3 Einheiten, OK).
`f.heft` steht in der Frage (jsonb) und braucht keine Datenbankänderung; die App ignoriert es bis zum Heft-Symbol.
