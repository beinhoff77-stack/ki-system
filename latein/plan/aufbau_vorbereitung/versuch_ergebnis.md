# Versuch: freie Uebersetzungen pruefen ohne KI (13.12.2026)

Aufbau: Helfer A schrieb 30 eigene lateinische Saetze (3 Stufen) mit Bausteinvorlagen und Vergleichsprogramm (versuch_varianten/). Helfer B sah nur die lateinischen Saetze und schrieb blind 240 Schuelerantworten (versuch_antworten/antworten.json): je Satz r1 wortnah richtig, r2 frei richtig, r3 richtig mit Tippfehlern, r4 richtig aber umstaendlich, f1-f4 falsch (Kasus, Tempus/Numerus, Vokabel/Konstruktion, kleiner sinnaendernder Unterschied). Der Projektleiter hat die Messung selbst laufen lassen (auswertung.json).

## Ergebnis
| | erkannt | von |
|---|---|---|
| falsche Antworten abgelehnt | 118 | 120 |
| richtige Antworten angenommen (inkl. 1 "fast") | 51 | 120 |

Richtige Antworten nach Art: r1 wortnah 27/30; r2 frei 6/30; r3 mit Tippfehlern 16/30; r4 umstaendlich 2/30.
Richtige Antworten nach Stufe: Stufe 1 22/40; Stufe 2 19/40; Stufe 3 10/40.
Falsch angenommen: S1-02 f2 (Praeteritum statt Praesens, als "fast" gewertet); S1-03 f3 ("hilft nicht" fuer "nōn adest" - strittig, adesse hat im Buch beide Bedeutungen).

## Einordnung
- Die "Soll"-Urteile stammen von Helfer B, nicht von einer Lehrkraft; einzelne koennen strittig sein. ChatGPT prueft Saetze und Musterloesungen (Werkstatt 1791).
- Die Antworten sind absichtlich breit gestreut (je ein Viertel frei bzw. umstaendlich). Wie echte Kinder verteilt schreiben, ist unbekannt.
- Tippfehler: die Haelfte der richtigen Antworten mit Kinder-Tippfehlern wird abgelehnt.
