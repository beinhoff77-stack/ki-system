# Überblick: Tabelle „Aufgaben nach Art“ (Entwurf, nur Darstellung)

Stand: Entwurf im Zweig `helfer-ueb-arten-entwurf`. Nichts ist live geschaltet, an Datenbank und Server ist nichts geändert.

## Was die App zeigt
Auf der Überblicksseite eines Kindes (nur Eltern/Lehrer) steht unter „Fertig“ ein Block „Aufgaben nach Art“: Zeilen Etappenfragen, Bonuskarten, Wiederholung A bis E, davon Mischfragen, Tests, Gesamt; Spalten Art, Aufgaben, Fehlerquote, Ø Stufe (Schwierigkeit 1 bis 3). Keine Spalte „Anteil“.

## Neues, optionales Lesefeld
`schule_reise_karte` (Antwort je Kind, oberste Ebene) bekommt `arten`: Liste von Objekten

| Feld | Bedeutung |
|---|---|
| `art` | `etappe`, `bonus`, `wdh_a` bis `wdh_e`, `misch`, `test`, `gesamt` |
| `aufgaben` | Anzahl beantworteter Aufgaben (Zahl ≥ 0) |
| `falsch` | davon falsch (Zahl ≤ aufgaben); die App rechnet falsch / aufgaben |
| `stufe_mittel` | mittlere Schwierigkeit 1 bis 3, sonst `null` |
| `seit` | nur bei `wdh_*`: Datum, ab dem gezählt wird (JJJJ-MM-TT, z. B. 2026-12-05) |

Fehlt `arten` oder ist nichts Brauchbares darin: Block erscheint nicht, Seite bleibt wie heute. Unbrauchbare Einzelwerte, 0 Aufgaben und `null` erscheinen als „–“ (nie als 0 %). Reihenfolge und Zeilen legt die App fest, nicht der Server.

## Woher die Zahlen kämen (nur Beschreibung, kein SQL)
- `etappe`: Versuche auf Übungsaufgaben (`aufgabe.pool = 'uebung'`) ohne `versuch.testsitzung_id` und ohne `versuch.misch`; Stufe aus `aufgabe.stufe`; ab Beginn der Aufzeichnung exakt. (Annahme, im Lesepaket zu prüfen: ob weitere Pools wie `sicherung` oder `korrektur` hier mitzählen.)
- `bonus`: Versuche auf Aufgaben mit `aufgabe.pool = 'bonus'`; Stufe aus `aufgabe.stufe`.
- `test`: Versuche mit gesetzter `versuch.testsitzung_id`; Stufe aus `aufgabe.stufe`.
- `misch`: Versuche mit `versuch.misch` wahr (gültige Mischfragen); Stufe aus `aufgabe.stufe`. Sie zählen auch als Wiederholung, daher steht die Zeile eingerückt als „davon“; sie darf nicht noch einmal in `gesamt` addiert werden.
- `wdh_a` bis `wdh_e`: Zähler `karte_stand.wdh_fragen` je Buchstabe (richtig/falsch/tipp), erst seit 5.12.2026 gezählt; `aufgaben` = richtig + falsch (+ tipp, siehe offene Frage), `stufe_mittel` immer `null` (der Zähler kennt die Schwierigkeit nicht), `seit` = 2026-12-05.
- `gesamt`: Summe aus etappe, bonus, wdh_a bis wdh_e, test (ohne `misch`, weil dort schon enthalten); `stufe_mittel` nur über Zeilen mit bekannter Stufe, nach Aufgaben gewichtet.

## Offen für das Lesepaket
- Zählt „mit Tipp“ als falsch? Festlegen und in `falsch` einheitlich anwenden.
- `versuch.anlauf`: zählen alle Versuche oder nur der erste je Aufgabe und Anlauf? Gleiche Regel für alle Zeilen.
