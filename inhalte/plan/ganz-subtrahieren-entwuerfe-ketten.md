# Entwürfe für die Etappe „ketten“ (NICHT eingespielt)

Stand 17.12.2026, Zweig `helfer-ganz-subtrahieren`. **Nicht eingespielt, nicht freigegeben, in keiner Themen-Datei und in keinem Paket.** Entwurf für die spätere Etappe `ketten` (Thema `zahlen.ganz`).

Herkunft: Diese beiden Aufgaben standen als Plätze 90800 und 90801 im Übungspaket `ganz_subtrahieren_aufgaben_subtrahieren_*` der Etappe `subtrahieren`. Der Prüfer hat am 17.12. entschieden, sie aus diesem Paket zu nehmen: Sie setzen „Minus vor einer Klammer“ voraus, das die Karte `ketten` behandelt. Sie wurden durch zwei Aufgaben ohne neuen Klammerstoff ersetzt (Abschnitt 3a in `ganz-subtrahieren-nacharbeit.md`).

Wortlaute unverändert vom Stand des Commits 678214e0; alle Lösungen und Fehlbilder wurden beim Erzeugen aus dem Rechenausdruck nachgerechnet (−(15 + 36) − [−98 − (14 + 126)] = 187; −(6 − 15) − (−4) = 13). Vor einer Verwendung erneut: Dublettenprüfung gegen die Datenbank, Regelbezug (`rr.plusminus`), Stufe 3, Platz, Paket.

- **Berechne −(15 + 36) − [−98 − (14 + 126)].**
  Etappe subtrahieren, Pool uebung, Stufe 3, Typ pruefung, Antwortform zahl, Lösung **187**, Rechnung `-(15 + 36) - (-98 - (14 + 126))`
  Lösungsweg: Innen zuerst: 15 + 36 = 51 und 14 + 126 = 140. Dann −51 − (−98 − 140) = −51 − (−238) = −51 + 238 = 187.
  Tipp: Rechne zuerst in den runden Klammern, dann in der eckigen. Das Minus vor einer Klammer gehört zu ihrem Ergebnis.
  Fehlbilder:
   - Antwort 289 (Rechnung 15+36+98+14+126): [alle_addiert] Kann es sein, dass du alle Zahlen addiert hast? Rechne klammerweise von innen nach außen und beachte jedes Minus vor einer Klammer.
   - Antwort −289 (Rechnung -51-238): [nicht_gedreht] Prüfe das letzte Minus: Vor der eckigen Klammer steht − (−238). Daraus wird + 238.
- **Jemand rechnet −(6 − 15) − (−4) = 9 − 4 = 5. Was ist falsch?**
  Etappe subtrahieren, Pool uebung, Stufe 3, Typ fehler, Antwortform auswahl, Lösung Option 2 („Aus − (−4) wird + 4, richtig ist 9 + 4 = 13.“); Optionen: Nichts, 5 stimmt. / Aus − (−4) wird + 4, richtig ist 9 + 4 = 13. / Die Klammer ergibt −9, es muss −9 − (−4) = −5 heißen.
  Lösungsweg: Die Klammer ist 6 − 15 = −9, mit dem Minus davor wird daraus 9. Dann gilt: 9 − (−4) = 9 + 4 = 13. Der Fehler liegt im letzten Schritt: − (−4) ist + 4.
  Tipp: Prüfe jeden Schritt einzeln: erst die Klammer, dann das letzte Minus.
  Fehlbilder:
   - Option 1 „Nichts, 5 stimmt.“: [rechnung_stimmt] Prüfe den letzten Schritt: Was wird aus „9 − (−4)“? Rechne die Aufgabe noch einmal selbst.
   - Option 3 „Die Klammer ergibt −9, es muss −9 − (−4) = −5 heißen.“: [minus_vor_klammer_vergessen] Prüfe das Minus vor der Klammer: −(6 − 15) ist −(−9) und damit +9, nicht −9.
