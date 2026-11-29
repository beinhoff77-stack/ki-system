# Korrektur nach der Gegenprüfung, Urteil 1237, Runde VT1A

Stand 29.11.2026. `origin/lernen-app` ist hineingemischt. Es gilt weiter Maßstab A (sinngemäß in der README): Probieren, Einsetzen oder ein eigenes Beispiel machen eine Aufgabe nicht zu Schema. Ein nachgebautes Bestandsformat ist erlaubt, zählt aber als die eine Schema-Aufgabe des Lernziels. Ein Test ist nie Schema.

Prüfläufe:
- `bauen.py`: OK
- `gegenrechnung.py`: 55 Sollantworten, 0 Abweichungen
- `tools/vtest_pruefen.py --runde 1a`: OK – keine Fehler

Bekannte Hinweise des Werkzeugs (keine Fehler): Regel fehlt bei 050 (Überschlag, siehe Vorschlag unten); die Regel von 053 weicht von der Lernkarte ab (bestätigt, `rr.ausmultiplizieren` bleibt).

## Befund → geschlossen wie

| Kennung | Befund | geschlossen wie |
|---|---|---|
| 001 | Ablenker und Grundfall | Ablenker neu, ohne wahre Begründung; Basis und Hochzahl sind beide mindestens 2, der Grenzfall 2² steht in der richtigen Antwort |
| 005 | zweites Schema in schreibweise | neu gebaut als Frage nach der Wirkung (Basis verdoppeln bei Hochzahl 3); schreibweise hat jetzt kein Schema |
| 008 | Vorgehen vorgeschrieben | Zeichnen/Legen nicht mehr verlangt; Schema des Lernziels ist 009 |
| 011/014/015 | Test, Schema und Doppel in zehner | Test 011 = Aussage über die Nullen (n nichtnegative ganze Zahl); 014 = kleinstes □ mit □ · 10⁸ > 7 · 10¹¹ (das eine Schema); 015 = Zahl aus lauter Neunern |
| 022 | Regel versteckt | die Regel des Kindes steht im Text, gefragt ist ihre Wirkung, Terme mit beliebigem □ |
| 029 | Richtung offen | als Zahl-Aufgabe, die Richtung steht im Text |
| 033/034 | Schema in vorteil | 033 mit beliebigem □, kein Schema; 034 ist das Schema |
| 036 | Vorgehen vorgeschrieben | Test ohne verlangte Zeichnung; Schema des Lernziels ist 038 |
| 042 | gleichwertige Ablenker | neu gebaut (x : 6 = □, gefragt x : 3) |
| 043 | letzte Geschichte | ersetzt, passt nicht zur Gleichung |
| 048 | Ablenker mit wahrer Begründung | Optionen ohne Begründungen |
| 049 | Verfahren vorgeschrieben | allgemeine Aussage über einen Überschlag mit lauter aufgerundeten Zahlen |
| 052 | Schema/Ablenker | neu gebaut (fester Buspreis, doppelt so viele Kinder), kein Schema; Schema des Lernziels ist 055 |
| 055 | Optionen | nur noch Gleichungen als Modell |

## Enge Durchsicht aller Auswahl-Aufgaben

Geprüft: keine falsche Option mit für sich wahrer Begründung, wahrer Teilbeobachtung oder richtigem Teilergebnis; keine zwei gleichwertigen Optionen; kein gemeinsamer richtiger Teil in allen Optionen. Dabei zusätzlich geändert:
- 008: Die Begründung „30 cm und 7 cm sind die Seitenlängen“ war für sich wahr, ebenso „zwei Quadrate haben mehr Ecken“. Beide Ablenker haben jetzt falsche Begründungen (Summe einzeln quadrieren; zwei Flächen seien immer mehr als eine).
- 050: „Aufrunden macht beim Teilen den Überschlag zu groß“ stimmt für den Dividenden. Der Ablenker nennt jetzt ausdrücklich das Aufrunden des Teilers und ist damit ganz falsch.

## Kennungen in zehner

| neu | Inhalt |
|---|---|
| Test 011 | Aussage über die Nullen von □ · 10ⁿ |
| 014 (Schema) | kleinstes □ mit □ · 10⁸ > 7 · 10¹¹ |
| 015 | Zahl aus lauter Neunern |

## Schema je Lernziel (höchstens eines)

009 (quadrat), 014 (zehner), 018 (sach Potenzen), 023, 027 (termaufbau), 034 (vorteil), 038 (verteilen), 043 (umkehr), 048, 055. schreibweise hat keines. Kein Test ist Schema.

## Vorschlag für den Katalog (nicht eingetragen)

- Kennung: `rr.ueberschlag`
- Titel: Überschlag (runden, dann rechnen)
- Kurztext: Man rundet die Zahlen auf eine passende Stelle und rechnet mit den gerundeten Zahlen, um die Größe eines Ergebnisses abzuschätzen. Richtung: Werden bei Plus oder Mal alle Zahlen aufgerundet, ist der Überschlag zu groß, werden alle abgerundet, zu klein; bei gemischtem Runden ist die Richtung offen. Beim Minus und beim Geteilt kehrt sich die Wirkung für die zweite Zahl um: Aufrunden des Subtrahenden oder des Teilers macht das Ergebnis kleiner. Grenzen: Ein Überschlag ist eine Schätzung. Eine Frage wie „reicht das Geld?“ entscheidet er nur, wenn er in der sicheren Richtung liegt und die Grenze nicht überschreitet; sonst muss man feiner runden oder genau rechnen.
