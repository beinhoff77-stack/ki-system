# SS1 – Aufgaben in Schulsprache (Paket 3)

24 Aufgaben für `terme.aufstellen`, Gym Klasse 7: gleiche Inhalte wie im Bestand, aber mit den
Formulierungen einer echten Schulaufgabe. Nichts eingespielt, keine fremde Datei geändert.

| Lernkarte | Aufgaben | Stufen | Antwortformen |
|---|---|---|---|
| `struktur` | 4 | 1, 2, 2, 3 | auswahl 3 · zahl 1 |
| `termwert` | 4 | 1, 2, 2, 3 | zahl 4 |
| `uebersetzen` | 4 | 1, 2, 2, 3 | auswahl 4 |
| `sachsituation` | 4 | 1, 2, 2, 3 | auswahl 2 · zahl 2 |
| `muster` | 4 | 1, 2, 3, 3 | zahl 3 · auswahl 1 |
| `deuten` | 4 | 1, 2, 3, 3 | auswahl 4 |

Zusammen: Stufe 1 sechsmal, Stufe 2 zehnmal, Stufe 3 achtmal · auswahl 15, zahl 9.

**Fassung 2 (9.12.), nach der Nachprüfung des Projektleiters.** Geändert: V023 (richtige Option war
1,33-mal so lang), V015 (zwei fast gleiche falsche Optionen), V021 (Ablenker „Preis bei einer
Stunde" war vertretbar, jetzt „bei null Stunden"), V002 („Erstelle einen Gliederungsbaum" ist in der
App nicht ausführbar, jetzt „Stelle dir … vor"), V003 (doppelte Aufforderung), V004 und V020 (Tipp
nannte die Begründung fast wörtlich). Neu: **Fehlbilder für alle neun Zahl-Aufgaben** und
**Regelzuordnung für alle 24** – 23 mit Kennung, V020 bewusst ohne, weil der Katalog für
Teilbarkeitsproben keine hat.

## Was anders ist

Keine Aufgabe beginnt mit **Welche**, **Was** oder **Wie viele**. Stattdessen: *Erstelle einen
Gliederungsbaum*, *Bestimme die Termart*, *Stelle einen Term auf*, *Gib den Term an*, *Berechne den
Termwert*, *Beschreibe in Worten*, *Entscheide und begründe*, *Prüfe die Rechnung*, *Erkläre, wie
dieser Term entstanden ist*. Das Wort **Erkläre** kam im ganzen Bestand bisher null Mal vor.

Das Begründen läuft über Auswahl mit echten Fehlbegründungen als Ablenker, nicht über Freitext –
Freitext ist maschinell nicht bewertbar. Beispiel aus `struktur`:

> Entscheide und begründe: Ist 7 + x · 3 eine Summe oder ein Produkt?
> · Eine Summe, weil zuletzt addiert wird. · Ein Produkt, weil ein Malpunkt darin steht.
> · Ein Produkt, weil Punkt vor Strich gilt. · Eine Summe, weil der Term mit einer Zahl beginnt.

## Wirkung, gemessen

| | Aufgaben | beginnt mit Welche/Was/Wie viele | mit Schul-Operator |
|---|---|---|---|
| bisher | 216 | 16,2 % | 21,3 % |
| die 24 neuen | 24 | 0 % | 75 % |
| zusammen | 240 | 14,6 % | 26,7 % |

**Einordnung:** Mein Befund vom 7.12. galt dem *ganzen* Bestand (44 % der 27 289 Aufgaben beginnen
mit einer von vier Formulierungen). Auf dieser Lernkarte ist die Lage besser als im Schnitt; die 24
Aufgaben heben den Anteil um gut fünf Punkte – spürbar, aber kein Umschwung.

## Geprüft

- `python3 -I inhalte/mathe-profi/schulsprache-1/bauen.py` – endet mit OK. Prüft je Aufgabe:
  Schul-Operator vorhanden, Text beginnt nicht mit den vier häufigen Formulierungen, Art passt zur
  Stufe (Bau-Auftrag F), bei `zahl` ergibt Feld `c` den gespeicherten Wert und die Antwort steht
  nicht im Text, bei `auswahl` vier verschiedene Optionen und die richtige nicht auffällig länger.
  Zusätzlich: die richtige Option ist über die vier Plätze verteilt, nicht immer Platz 1.
- `python3 -I tools/inhalt_pruefen.py` an einer Kopie der Themen-Datei mit den 24 neuen Aufgaben:
  **Code 0, OK.** Die Kopie liegt nicht im Repo.
- Das eigene Skript fand vor der Abgabe sechs Mängel: zweimal stand die Antwort im Text, einmal war
  die richtige Option zu lang, einmal fehlte der Operator, und die richtige Antwort stand in allen
  dreizehn Auswahl-Aufgaben auf Platz 1. Zwei Ablenker waren selbst vertretbar und wurden ersetzt.

## Annahmen und Offenes

- Dass die Formulierung überhaupt der Grund für das Scheitern war, ist **nicht belegt**. Es stützt
  sich auf eine Probearbeit. Diese 24 Aufgaben sind zugleich der Test dafür: Löst das Kind sie
  ähnlich gut wie die bisherigen, war die These falsch, und das große Paket entfällt.
- Die Zuordnung der Operatoren zu den Lernkarten folgt dem bayerischen Gymnasiallehrplan nach
  meiner Kenntnis, nicht einer gelesenen Quelle.
