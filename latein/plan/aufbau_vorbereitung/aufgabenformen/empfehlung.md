# Empfehlung: Wie die App übt, prüft und wo sie das Sprachmodell braucht

Stand 13.12.2026. **[gezählt]** = aus Daten und Versuchen, **[Urteil]** = meine Bewertung, **[Annahme]** = nicht belegt. Belege: `katalog.md`, `zuordnung.md`, `bausteine.md`.

## Kern in fünf Sätzen

1. Das **Üben** kann die App fast ganz selbst prüfen: Formen erkennen und bilden, Wortschatz, Satzbau erkennen, Fragen zum Text. [Urteil, gestützt durch die Zählung in Punkt 2]
2. Auch **Teil B der Schulaufgabe** (ein Viertel der Note) geht ohne Sprachmodell: Beim amtlichen Test für Klasse 6 sind 37 von 45 Punkten mit reinen System-Aufgaben und 8 mit Aufgaben mit kleiner Lösungsliste abgedeckt, keiner braucht ein Modell. [gezählt nach der Aufgabenliste, Zuordnung von mir]
3. Das Modell braucht man **nur für die freie Übersetzung** von Sätzen und Texten (Teil A, drei Viertel der Note) und für freie Begründungen. Freie Übersetzungen gehen direkt an das Modell zur Bewertung; eine Variantenliste davor entfällt (verworfen). [Urteil]
4. Ohne Modell erkennt die App nur, was sie vorher kennt: Die Variantenliste nahm nur 51 von 120 richtigen Übersetzungen an. Die Baustein-Übersetzung (deutsche Bausteine anklicken, darunter gezielte Fehlerbausteine) nahm 24 von 24 wortnahen, aber nur 2 von 24 freien Formulierungen an und winkte keinen falschen Satz durch. [gezählt]
5. Das Modell wird je Kind und Tag im Schnitt etwa 3 bis 4 Mal gefragt (0 bis 10), Kosten weit unter einem Cent am Tag. [Annahme, Punkt 3]

## 1. Lernweg je Lernziel

| Stufe | Was das Kind tut | Form (Katalog) | Wer prüft |
|---|---|---|---|
| 1 Neu lernen | Regelkarte lesen, Beispiele; Wörter als Karteikarte | A19, dazu eine Verständnisfrage A01 | System |
| 2 Einüben | Erst erkennen: Form antippen, Konstruktion markieren (A06, A08, A03). Dann bilden: Lücke mit Auswahl, später selbst tippen (A05, A07). Dann übersetzen: Wort für Wort (A10), danach Bausteine (A09) oder kurze deutsche Wörter (A11) | je nach Stufe des Ziels | System |
| 3 Festigen | Nach zwei Lektionen und nach einigen Tagen gemischte Wiederholung in neuer Verpackung, neue Störantworten; Fehler in fertiger Übersetzung finden (A17) | A09, A07, A17 | System |
| 4 Anwenden im Text | Kurzer bekannter Lesetext: erst Fragen ohne Übersetzung (A15), dann Satz für Satz selbst übersetzen | A15, dann A12/A13 | System; bei Übersetzung direkt Modell |
| 5 Probe-Schulaufgabe | Wie in der Schule: Teil A Text von 60–70 Wörtern frei übersetzen (3/4), Teil B zwölf Punkte im Stil des amtlichen Tests (1/4). Rückmeldung je Satz, keine amtliche Note | A13; A15, A06, A08, A03, A04, A07, A11 | Teil A System + Modell; Teil B System |

Die Form je Ziel steht für alle 496 Kann-Ziele in `zuordnung.json`. Ziele „erkennen“ (203) und „bilden“ (127) sind bis auf vier ganz mit System-Aufgaben messbar. Bei den 166 Übersetzungszielen messen die System-Formen die Entscheidung (Zeit, Kasus, Konstruktion), nicht die eigene Formulierung; dafür braucht es in Stufe 4 und 5 das Modell (102 Ziele „teilweise“, 5 Ziele ausdrücklich „frei übersetzen“). [gezählt, Zuordnung = Urteil]

## 2. Was in den Buch-Übungen steckt [gezählt]

Von 886 Übungen sind 214 reine System-Aufgaben, 162 mit kleiner Lösungsliste, 461 (52 %) verlangen im Kern freie Übersetzung oder Erklärung, 49 (6 %) sind Recherche oder Gruppenarbeit und gehören nicht in die App. Für jede der 461 gibt es eine Ersatzform ohne Modell, die aber nur einen Teil übt.

## 3. Wo das Modell eingesetzt wird, wie oft, was es kostet

Nur für **(a)** freie Übersetzung, wenn die App die Antwort nicht selbst erkennt, und **(b)** freie Begründungen, falls solche Aufgaben vorkommen (der amtliche Test hat keine). Zusätzlich möglich: beim *Erstellen* der Aufgaben Vorschläge für Fehlerbausteine holen und von Hand prüfen, keine Prüfung im Betrieb.

**Annahmen** [Annahme]: 5 Lerntage je Woche; an 3 Tagen ein Text mit 6 Sätzen, jeder Satz eine Anfrage; die App erledigt davon etwa ein Drittel selbst (im Versuch erkannte sie 43 % der richtigen Antworten); alle drei Wochen eine Probe-Schulaufgabe (6 Sätze); freie Begründungen höchstens 2 am Tag. Ergebnis: Tage ohne Text 0 bis 2 Anfragen, Tage mit Text 4 bis 6, Probe-Tag 6 bis 8, **im Schnitt 3 bis 4 je Kind und Tag**.

**Kosten:** 240 Test-Anfragen kosteten 0,022 $ (GPT-6 Luna, Denken „low“, 1,7 s Wartezeit im Mittel) [gezählt]; bei 4 Anfragen am Tag unter 0,001 $, auch bei fünffach längeren Anfragen unter einem Cent [Annahme]. **Güte:** Luna nahm 112 von 120 richtigen an und lehnte alle 120 falschen ab; Haiku 5.5 „low“ nahm 113 an, winkte 2 falsche durch; ohne Denkmodus winkten Modelle 6 bis 24 falsche durch [gezählt]. Ob Fehlerart und Hinweis für das Kind stimmen, wurde nicht geprüft; die Testantworten sind künstlich.

## 4. Was ohne Internet geht

- **Alles mit System-Prüfung**, wenn Aufgaben und Wortlisten vorher auf dem Gerät liegen: Karteikarten, Auswahl, Zuordnen, Reihenfolge, Formen bestimmen und tippen, Markieren, Bausteine, Gitter, Fehler finden, Fragen zum Text, kurze Wörter. [Annahme: lokale Speicherung, noch nicht gebaut]
- **Freie Übersetzungen** nur mit Selbstkontrolle: Das Kind schreibt, die App speichert, zeigt die Musterlösung und stellt 3–4 Prüffragen („Wer ist Subjekt? Welche Zeit?“). Das Modell prüft nach, sobald Internet da ist. Ein kleines Modell auf dem Gerät wurde nicht getestet. [Urteil]

## 5. Welche Lücke bleibt ohne Sprachmodell

1. **Rückmeldung zur freien Übersetzung**, der Hauptform der Schule. Bausteine prüfen Entscheidungen, nicht Formulierung, und lehnen Umbauten ab (Aktiv statt Passiv, Nebensatz statt Hauptsatz): 22 von 48 richtigen Testantworten waren nicht baubar. [gezählt]
2. **Freie Begründungen.** Ersatz: die richtige Begründung auswählen (Wiedererkennen). [Urteil]
3. **Unvorhergesehene Fehler.** Bausteine erkennen nur Fehler, für die jemand einen Fehlerbaustein angelegt hat: regelhaft erzeugt waren 15 von 48 Testfehlern messbar, mit Handarbeit 48 von 48. Keiner der 7 Vokabelfehler stand in der Verwechslungsliste. [gezählt]
4. **Genaue Diagnose.** „Falsche Zeit gewählt“ geht, „Satz nicht verstanden, weil …“ nicht. [Urteil]

## 6. Zu entscheiden [Urteil]

1. **Baustein-Übersetzung ja oder nein?** Brauchbar für Stufe 1–2 (exakt, kein Modell), 14 bis 23 Minuten Handarbeit je Satz (13 mit einem Erzeuger, Annahme), ersetzt freie Übersetzung nicht.
2. **Fehlerbausteine automatisch erzeugen?** Für Fälle, Zeiten, Zahlen ja, wenn einmal eine Liste deutscher Wortformen für die 1 300 Lernwörter angelegt wird; Vokabelverwechslungen und Gegenbegriffe nur von Hand oder mit Modell-Vorschlag beim Erstellen.
3. **Erst echte Kinderantworten sammeln**, bevor Stufen und Schwellen feststehen. Alle Versuchszahlen beruhen auf künstlichen Antworten.

Vermerk 14.12.: Die Schätzung der Modell-Anfragen je Kind und Tag (Zeilen 5, 33, 35) beruht auf der Annahme, dass die verworfene Variantenliste rund 43 % selbst erledigt. Zahl ist neu zu rechnen.
