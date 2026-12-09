# SM1 – Schwere Aufgaben Stufe 3 (Paket 2)

20 Aufgaben für fünf Lernkarten, auf denen ein Kind der Jgst. 8 alle Erstversuche richtig hatte.
Nichts eingespielt, keine fremde Datei geändert.

| Thema | Lernkarte | Aufgaben | Art | Stufe | zählt |
|---|---|---|---|---|---|
| `terme.bruchterme` | `erweitern` | 4 | verknuepfen | 3 | ja |
| `terme.bruchterme` | `multiplizieren` | 4 | verknuepfen | 3 | ja |
| `terme.potenzgesetze_ganzzahlig` | `exponent_und_potenz` | 4 | verknuepfen | 3 | ja |
| `terme.umformen` | `produkte` | 4 | verknuepfen | 3 | ja |

**Fassung 2 (9.12.), nach der Nachprüfung des Projektleiters.** Geändert: zwei Fehlbilder, deren
Beschreibung nicht zum gespeicherten Wert passte (V012, V015); die zweideutige Frage in V005
(„ausmultipliziert" ergänzt); „vor x" in V001, V002, V004 durch „ax² + bx + c, gib b an" ersetzt;
g und h_d in V018 im Text erklärt; **V013 bis V016 ersetzt** – reines Monom-Multiplizieren ist der
Tätigkeit nach `mehrschritt` und gehört damit zu Stufe 2. Die vier neuen verbinden je zwei Regeln:
Produkt und Termwert, Produkt und Rückwärtsrechnen, zwei Produkte im Vergleich, Produkt und
Minusklammer. Dazu Regelzuordnung für alle 20 Aufgaben aus `regeln-uebersicht/kennungen.json`.
| `gleichungen.formeln` | `geometrie` | 4 | verknuepfen | 3 | ja |

Antwortform durchgehend `zahl`. Je Aufgabe zwei Fehlbilder mit nachrechenbarer Rechnung.

## Wichtiger Fund beim Bauen

Gebaut werden sollten Aufgaben der Art **`mehrschritt` auf Stufe 3**: die lange Rechnung mit
mehreren Stolpersteinen. Das geht nicht. `tools/inhalt_pruefen.py` legt in `GEDANKEN` fest:

```
1: direkt, erkennen
2: mehrschritt, einkleidung, umkehr, darstellung
3: rueckwaerts, verknuepfen, begruenden, fehler, transfer, parameter, pruefung
```

mit dem Kommentar „Die Stufe folgt aus dem Typ, nicht aus der Größe der Zahlen" (Bau-Auftrag F).

**Damit ist mein Befund vom 7.12. zu berichtigen.** Dass es im Bestand und im ganzen Vorrat null
Aufgaben mit Stufe 3 und `mehrschritt` gibt, ist **kein Versehen, sondern diese Regel**. Die App
ordnet die lange Rechnung bewusst der mittleren Stufe zu und versteht unter „schwer" eine andere
Denkart. Das ist eine Entscheidung, keine Lücke.

Offen bleibt die Frage dahinter: Soll die lange, fehleranfällige Routine auch auf der schwersten
Stufe geübt werden? Dafür spricht eine Probearbeit (das Kind löste die Knobel-nahen Aufgaben und
ließ die lange Rechnung liegen) – eine Stichprobe von eins. Dagegen, dass die Einteilung stimmig ist.

**Stattdessen gebaut:** dieselben Rechnungen als Art `verknuepfen`, auf Stufe 3 erlaubt und
fachlich zutreffend – jede Aufgabe verlangt, mehrere Regeln in einer Rechnung zu verbinden
(faktorisieren, kürzen, ausmultiplizieren; zwei Potenzgesetze; Formel umstellen und einsetzen).

## Geprüft

- `python3 -I inhalte/mathe-profi/schwer-1/bauen.py` – endet mit OK. Prüft je Aufgabe: Lösung mit
  sympy nachgerechnet, Feld `c` ergibt den gespeicherten Wert, jedes Fehlbild ergibt genau seinen
  gespeicherten Wert und nicht die richtige Antwort, keine zwei gleichen Fehlbilder, die Antwort
  steht weder im Fragetext noch im Hinweis, Stufe und Art stimmen, Kennungen eindeutig.
- `python3 -I tools/inhalt_pruefen.py` an Kopien der vier Themen-Dateien mit den neuen Aufgaben:
  **Code 0, alle vier OK.** Die Kopien liegen nicht im Repo.
- Das eigene Prüfskript fand vor der Abgabe vier Mängel: zweimal stand die Antwort als Ziffer im
  Aufgabentext, zweimal war ein Fehlbild nicht sauber nachrechenbar.
- `tools/inhalt_pruefen.py --verrat --streng`: keiner der 56 Befunde betrifft diese 20 Aufgaben.
- **Was kein Skript prüft:** ob die Beschreibung eines Fehlbilds zu seinem Wert passt. Genau daran
  sind V012 und V015 gescheitert. `bauen.py` gibt jetzt alle Fehlbilder zum Gegenlesen aus.

## Annahmen

- `verknuepfen` ist für diese Aufgaben die richtige Art. Wer Bau-Auftrag F enger liest, könnte
  `mehrschritt` für zutreffender halten – dann braucht es die Regeländerung oben.
- Die fünf Lernkarten sind nach einem einzigen Kind ausgewählt (100 % Erstversuche auf 765
  Aufgaben). Für ein zweites Kind können andere Karten dran sein.

## Offen

- Wirkung ungeprüft. Sie zeigt sich erst beim Üben: Fällt die Quote auf diesen Karten von 100 auf
  etwa 75 Prozent, sitzt die Schwierigkeit richtig.
