# H1 prüfen: Schalter stufe3_nicht_schwer_an einschalten? (Stand der echten Datenbank 11.12.2026, nur SELECT)

Keine Änderung, nichts eingespielt. Nur Schlüssel und Zahlen, keine Lerndaten. „echt“ = freigegebene Übung, zählend (aufgabe_zaehlt), Stufe 3, schwerer Typ (oder ohne Typ), nicht in `aufgabe_nicht_schwer`. „gelistet“ = in der Liste (380 Aufgaben, alle zählend, Typ fehler).

## Was die Landung verlangt
- `karte_landet` verlangt `schwer_ok`, wenn `karte_schwer_noetig` wahr ist (die Etappe hat mindestens eine freigegebene, zählende Stufe-3-Übung). Das gilt für alle 683 Etappen, es gibt keine Etappe ohne Stufe 3.
- `schwer_ok` wird nur in `karte_buchen` gesetzt: eigene richtige Lösung, Aufgabe zum ersten Mal als Nachweis der Etappe, Stufe 3, schwerer Typ und `aufgabe_schwer_zaehlt(a)`. Zurückgesetzt wird es nur beim Wiederöffnen einer Etappe.
- `aufgabe_schwer_zaehlt` bei Schalter 1: eine gelistete Aufgabe zählt nur nicht, wenn die Etappe noch mindestens eine echte schwere Aufgabe hat. Hat sie keine (Schutzregel), zählt jede weiter. Ein Kind kann also durch den Schalter nie am Landen gehindert werden.

## (1) Etappen nach Zahl echter schwerer Aufgaben (nach dem Einschalten)
| echte schwere Aufgaben | Etappen |
|---|---|
| 0 | 0 |
| 1 | 0 |
| 2 | 0 |
| 3 | 2 |
| 4 | 1 |
| 5 oder mehr | 680 |
Summe 683. Kleinste Zahl: 3. Mittel 9,3 echte je Etappe. Betroffen (mindestens eine gelistete Aufgabe): 309 Etappen (im Mittel 1,23, höchstens 4 gelistete). Davon in einer noch nicht freigegebenen Einheit: 20. Keine Schutzregel-Etappe, kein Altfall (Stufe 3 ohne schweren Typ): 0.

Etappen mit 0 oder 1: keine. Alle Etappen mit höchstens 5 echten (Schlüssel Thema, Klassen, Einheit, Lernziel; s3 = Stufe-3-Aufgaben, echt, gelistet):
| Thema | Klassen (rs/gym/ib) | Einheit | Lernziel | s3 | echt | gelistet |
|---|---|---|---|---|---|---|
| raum.schraegbilder | 7/10/– | 30 | raumwinkel | 4 | 3 | 1 |
| raum.schraegbilder | 7/10/– | 30 | wahre_groesse | 4 | 3 | 1 |
| abbildungen.kongruenz_teil2 | 7/7/3 | 307 | vektor_koordinaten | 5 | 4 | 1 |
| abbildungen.aehnlichkeit | 9/–/3 | 8 | streckung_vektor | 5 | 5 | 0 |
| funktionen.reihen | –/–/5 | 85 | verstehen | 8 | 5 | 3 |
| messen.flaechen_vielecke | 6/6/– | 93 | drachen_raute | 6 | 5 | 1 |
| messen.prisma_zylinder_teil2 | 9/–/– | 311 | cavalieri | 5 | 5 | 0 |
| zahlen.potenzen_zehner | 7/–/4 | 42 | vergleichen_pruefen | 8 | 5 | 3 |

## (2) Auslieferung der Stufe-3-Aufgaben
- Der Server wählt nicht aus: `einheit_lesen_intern` liefert alle freigegebenen Übungen der Einheit, sortiert nach Stufe, dann Reihenfolge, mit dem Feld `schwer_zaehlt` je Übung (`stufe3_uebungen_markieren`). Die Auswahl der nächsten Aufgabe macht die App (`lernWaehleKern`, Teil „schwer“).
- Sind die Punkte der Etappe voll und fehlt `schwer_ok`, nimmt die App zuerst eine ungelöste Übung mit `schwer_zaehlt = true` (nicht die letzte, wenn möglich anderer Typ). Das Kind muss sich also nicht durch nicht zählende Aufgaben arbeiten. Davor laufen die Stufen wie bisher; eine gelistete Aufgabe zählt dann als normale eigene Lösung (Ziel, Typen, Folge), nur nicht als „schwere“.
- Stufe-3-Aufgaben je Etappe: im Mittel 9,8, höchstens 20, mindestens 4. In der Reihenfolge nach Platz liegen vor der ersten echten schweren im Mittel 0,27 gelistete (nur betroffene Etappen), höchstens 3; in 56 der 309 betroffenen Etappen steht mindestens eine gelistete davor.

## (3) Die zwei aktiven Kinder (Kind 1 = Lernender 1, Kind 2 = Lernender 2; Kind 3 ist das Testkind)
| | Kind 1 | Kind 2 |
|---|---|---|
| Etappen auf der Route (ohne entfernt, fertig, kann schon) | 159 | 148 |
| davon gelandet | 11 | 12 |
| davon offen | 148 | 136 |
| offen und betroffen (mindestens eine gelistete) | 70 | 58 |
| offen mit 0 oder 1 echter schwerer | 0 | 0 |
| kleinste Zahl echter schwerer in einer offenen Etappe | 5 | 4 |
| Karten mit begonnenem Stand: Karten / gelandet / offen | 56 / 55 / 1 | 123 / 114 / 9 |
| offene Karten betroffen, ohne `schwer_ok` | 0 | 4 |
| Karten mit `schwer_ok` | 46 | 80 |
| nicht gelandete Karten, deren `schwer_ok` nur aus gelisteten Aufgaben stammt | 0 | 0 |
| gelandete Karten, deren `schwer_ok` nur aus gelisteten Aufgaben stammt | 0 | 3 |
- Schon gelandete Etappen bleiben gelandet. `schwer_ok = true` bleibt stehen, auch wenn es aus einer gelisteten Aufgabe kam (nichts wird zurückgesetzt, auch nicht beim Einschalten). Es fällt nur weg, wenn die Etappe wieder geöffnet wird; dann braucht das Kind eine der echten schweren Aufgaben.
- Neu betroffen sind also nur künftige Buchungen offener Etappen.

## (4) Was die App dem Kind sagt
- Seit 0.99.7 (STUFE3-REGEL-C) liest die App das Feld `schwer_zaehlt`. Eine gelistete Stufe-3-Übung zeigt die drei Punkte, aber mit dem Wort „Stufe 3“ statt „schwer“ (Stufenzeichen, `lernStufeZeichen`). Der Filter heißt „schwer“ nur, wenn mindestens eine Übung der Etappe `schwer_zaehlt` hat, sonst „Stufe 3“.
- „Fast geschafft: noch eine schwere Bordkarte richtig“ erscheint nur, wenn die App eine ungelöste Übung mit `schwer_zaehlt = true` anbieten kann (`lernSchwerVersprechen`). Gibt es keine, zeigt die Checkliste „schwere – gerade keine neue Bordkarte dafür da“.
- Löst das Kind eine gelistete Aufgabe richtig, gibt es keinen Text „schwere erfüllt“ aus dieser Aufgabe: das Häkchen kommt vom Server (`schwer_ok`) und bleibt aus.
- Kein falscher Text gefunden. Eine Kleinigkeit ausserhalb des Kindes: Die Lehrer-Aufgabenansicht (lernen.js Z. 8119) schreibt für jede Stufe-3-Aufgabe „schwer“, auch für gelistete. Sie betrifft nur die Lehrer-Ansicht und nicht die Landung.
- Der Schalter wirkt sofort für `karte_buchen` und beim nächsten Lesen der Einheit für das Feld. Eine offene Seite zeigt bis zum Neuladen noch die alten Werte (siehe stufe3-regel.md, Abschnitt 5).

## (5) Empfehlung
Der Schalter ist gefahrlos einschaltbar: Jede Etappe behält mindestens 3 echte schwere Aufgaben (kleinste Zahl 3, bei den zwei Kindern 4 und 5), die Schutzregel greift in keiner Etappe, und die App sagt schon heute nur „schwer“, wo es stimmt. Ergänzung von Aufgaben ist nur nachträglich für die zwei Etappen mit 3 echten (Einheit 30: raumwinkel, wahre_groesse) sinnvoll, nötig ist sie nicht. Nach dem Einschalten kurz den Zähler prüfen (offene Karten mit `schwer_ok` aus gelisteten Aufgaben, heute 0) und die Seiten neu laden.
Einschalten bleibt die getrennte Datei `stufe3_regel_einschalten.sql` (nicht Teil dieser Prüfung, nicht ausgeführt).
