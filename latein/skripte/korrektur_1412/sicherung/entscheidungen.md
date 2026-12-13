# Offene Entscheidungen für den Auftraggeber und Versuche vor dem Bau

Stand 13.12.2026. Fünf Entscheidungen, jede in einfachen Worten, mit meiner Empfehlung und dem, was dafür oder dagegen spricht (belegt / abgeleitet / Einschätzung). Querverweise: `konzept.md`, `forschung.md`.

---

## Entscheidung 1: Soll das Kind die Regel selbst herausfinden, oder bekommt es sie gleich gesagt?

**Worum es geht.** Es gibt zwei Wege: Das Kind sieht erst Beispielsätze und soll daraus selbst die Regel erkennen (wie in der Einführung im Buch), oder es sieht ein, zwei Beispiele und bekommt die Regel sofort in einem Satz.

**Was bekannt ist.**
- *Belegt:* Im Mittel wirkt "Regel erklären und üben" besser als "nur Beispiele ohne Regel" (Meta-Analyse Q01, 49 Studien; Schülerstudie Q04, 92 Jugendliche). Die Studien betreffen überwiegend Erwachsene (Q18).
- *Belegt:* Geführtes Entdecken mit Rückmeldung ist weder bestätigt noch widerlegt (Q05, dünn).
- *Belegt als Meinung:* Die Latein-Fachdidaktik (Kuhlmann) empfiehlt bei jüngeren Schülern eher das Entdecken, ohne Studie (Q32).
- *Einschätzung:* Ohne Lehrkraft, die falsche Vermutungen korrigiert, ist freies Entdecken riskant.

**Empfehlung.** Mischform wie im Konzept: Station 1 (zwei Beispiele, Frage, sofort aufgelöst) und danach gleich die Regel in einem Satz. Kein freies Regelnfinden. Das ist ein Teil dessen, was mit den Kindern erprobt wird (siehe unten).

---

## Entscheidung 2: Darf das Kind weitermachen, wenn es eine Station nicht schafft?

**Worum es geht.** Wenn die Prüfung einer Station (z. B. Unterscheiden) nicht bestanden wird: Wird der nächste Schritt gesperrt, oder darf das Kind mit Warnung weiter?

**Was bekannt ist.**
- *Belegt (mittel):* Lernen bis zum Beherrschen vor dem Weitergehen hat im Schnitt gewirkt (Q24, 108 Auswertungen, Effekt 0,52 bei selbst erstellten Tests, bei standardisierten Tests nur etwa 0,1).
- *Belegt:* Anfänger brauchen Anleitung (Q09).
- *Einschätzung:* Eine harte Sperre ohne Lehrkraft kann das Kind festfahren und demotivieren. Die Wirkung bei Kindern ist nicht geprüft.

**Empfehlung.** Zwei weiche Sperren: Innerhalb eines Schritts geht es nur nach dem Bestehen der Station weiter (kleine Schleifen, höchstens zwei). Nach zwei Fehlversuchen: "Für heute genug, morgen noch einmal", die Karte wird als "wackelt" markiert, die Eltern sehen es im Cockpit. Ein späterer Schritt, der auf dem wackelnden aufbaut, wird nicht gesperrt, aber das Voraussetzungs-Prüfen in Station 0 holt die Lücke zurück. Härtere Sperren nur, wenn der Versuch mit den Kindern zeigt, dass sie sonst Lücken mitschleppen.

---

## Entscheidung 3: Wer schreibt die vielen Aufgaben, und wer prüft sie?

**Worum es geht.** Der Ablauf braucht je Schritt eigene Aufgaben für sechs Stationen. Das Buch hat dafür zu wenig: 91 Prozent der Ziele werden nur in Mischübungen geprüft (Nachricht 1744), 275 von 496 Zielen nur in der Einführungslektion (1743). Bei 205 Schritten sind das grob 25 bis 40 Aufgaben je Schritt, also rund 5.000 bis 8.000 Aufgaben (*Einschätzung*, nicht gerechnet).

**Was bekannt ist.**
- *Fakt:* 86 Formenlehre-Schritte, 92 Satzlehre-Schritte, 26 Wiederholung/Überblick, 134 Schritte mit Formentabellen (lernziele.json).
- *Abgeleitet:* Bei Formen kann das System die Aufgaben selbst erzeugen und prüfen (aus den geprüften Tabellen). Bei Sätzen muss jeder lateinische Satz richtig und mit der Wortliste bis zur Lektion verträglich sein.
- *Beleg für den Wert einer billigen Prüfung:* Im Modelltest hat die Variantenliste allein 118 von 120 falschen Antworten abgelehnt und nur 51 von 120 richtigen angenommen (modelltest_ergebnis.md).

**Empfehlung.** (1) Formenaufgaben automatisch aus den Tabellen. (2) Sätze von einem Sprachmodell vorschlagen, von einer zweiten Instanz gegen die Wortliste bis zur Lektion prüfen lassen, danach Stichprobe durch Sie. (3) Beginnen mit den 82 Kernschritten (Stufe 1), davon zuerst die rund 20 Fundamentschritte aus L1 bis L15. (4) Jeder Satz trägt eine Freigabekennung "geprüft" oder "ungeprüft"; ungeprüfte Sätze kommen nicht zu den Kindern.

---

## Entscheidung 4: Wie weit darf ein Sprachmodell bei freien Übersetzungen mitentscheiden?

**Worum es geht.** Bei freien Übersetzungen (Station 7) gibt es mehr richtige Fassungen, als eine Liste fassen kann. Die Frage: Darf ein Sprachmodell die Antwort bewerten, wenn die Liste sie nicht erkennt, und darf es dem Kind einen Hinweistext schreiben?

**Was bekannt ist.**
- *Belegt (eigener Test, 240 Antworten):* Variantenliste: 51 von 120 richtigen angenommen, 118 von 120 falschen abgelehnt, 2 durchgewinkt. GPT-6 Luna, Denken "low": 112 richtig angenommen, 120 falsche abgelehnt, 0 durchgewinkt, 0,022 Dollar für 240 Antworten. Claude Haiku 5.5 "low": 113 / 118 / 2 durchgewinkt. Ohne Denken oder mit kleinen Modellen: bis 24 von 120 falschen durchgewinkt. Getestet wurde nur richtig/falsch, nicht, ob Fehlerart und Hinweis stimmen; die Testantworten waren künstlich.
- *Belegt:* Rückmeldung mit Erklärung wirkt stärker als nur richtig/falsch (Q20).

**Empfehlung.** Zweistufig: Zuerst die Variantenliste (kostet nichts). Nur wenn sie "unbekannt" sagt, fragt das System das Modell, das ausschließlich aus einer festen Liste "richtig / falsch / Fehlerart X" wählen darf. Den Hinweistext für das Kind liefert der feste Katalog (Fehlerkatalog plus Regelkarte), nicht das Modell, bis der Versuch gezeigt hat, dass ein Modelltext zuverlässig und verständlich ist. Jede vom Modell als "richtig" bewertete neue Antwort wandert in die Variantenliste, nachdem Sie oder die Prüfinstanz sie bestätigt haben.

---

## Entscheidung 5: Was kann das Kind ohne Internet?

**Worum es geht.** Die Kinder lernen teils ohne Internet. Station 0 bis 6 und die Bausteinaufgaben in Station 7 prüft das System selbst und brauchen kein Netz. Nur die freie Übersetzung, die die Variantenliste nicht erkennt, braucht ein Modell.

**Was bekannt ist.**
- *Fakt:* Der Modelltest lief über OpenRouter (Netz nötig).
- *Einschätzung:* Das Kind soll nicht ohne Rückmeldung bleiben.

**Empfehlung.** Ohne Netz laufen alle selbstprüfbaren Aufgaben komplett. Die freie Übersetzung wird gespeichert, das Kind sieht sofort die Musterfassung und wählt "stimmt / stimmt nicht ganz / ganz anders" (Selbsteinschätzung). Die Bewertung durch die Prüfinstanz folgt, sobald wieder ein Netz da ist, und kann eine Karte nachträglich auf "wackelt" setzen. Eine Station gilt offline als bestanden, wenn der Teil ohne freie Übersetzung bestanden ist; der freie Satz zählt dann nachträglich (A).

---

# Was vor dem Bau mit den zwei Kindern ausprobiert werden sollte

Zwei Kinder sind keine Studie. Es geht darum, Fehler im Entwurf zu finden, nicht Wirksamkeit zu messen. Alle Schwellen im Konzept (7 von 8 und Ähnliches) sind Setzungen und werden hier angepasst.

**Versuchsaufbau (ohne Programmierung):** Die Muster `muster_akkusativ.md` und `muster_aci.md` auf Papier oder als einfache Klickfolge (Folien) nachspielen. Ein Erwachsener liest vor, schreibt Antworten mit und gibt die Rückmeldungen laut nach Skript. Dauer je Muster etwa 30 Minuten. Zwei Tage hintereinander, dann ein dritter Tag nach drei Tagen Pause (Station 8).

1. **Verständlichkeit des Ablaufs:** Wo bleibt das Kind stehen? Versteht es "Merke"-Karte und Rückmeldungen? Laut denken lassen. Messen: Zeit je Station, Zahl der Rückfragen.
2. **Beispiele zuerst oder Regel zuerst (Entscheidung 1):** Bei zwei verschiedenen Schritten je Kind die Reihenfolge tauschen. Beobachten, ob das Kind richtige Regeln selbst findet oder falsche. Nur Beobachtung, keine Statistik.
3. **Eingangs-Check und Überspringen:** Besteht ein Kind Station 0 mühelos? Würde der Kurztest vor Station 3 es richtig überspringen lassen? (Das 14-jährige Kind ist vermutlich weiter; Erwartung, die geprüft werden muss.)
4. **Schwellen:** Wie viele Fehler macht jedes Kind je Station? Sind "7 von 8", "5 von 6", "4 von 5", "2 von 3" zu streng oder zu lasch? Anpassen, bis eine Station selten, aber nicht nie, zurückschickt.
5. **Fehlerrückmeldungen:** Die zwei Rückmeldungen je Muster nach Skript geben. Versteht das Kind den Hinweis? Korrigiert es sich beim zweiten Versuch? Bringt die isolierte Gegenfrage Klarheit? Welche anderen Fehler treten tatsächlich auf (die zwei im Muster sind nur Vermutungen und müssen mit den echten verglichen werden)?
6. **Selbsterklärungs-Frage:** Wird die Warum-Frage (Station 3) gern beantwortet oder als störend empfunden? (Q07 spricht dafür, dass sie eher schadet als nützt; Q08 spricht dafür.)
7. **Ermüdung:** Gesamtdauer eines Tages in einem Schritt (Planung ca. 25 bis 30 Minuten). Wann lässt die Konzentration nach? Gehört Runde B oder C auf einen anderen Tag?
8. **Offline-Fall (Entscheidung 5):** Probelauf ohne Internet mit gespeicherter freier Übersetzung und Selbsteinschätzung. Passt die Selbsteinschätzung des Kindes zur Bewertung der Prüfinstanz?
9. **Echte Kinderantworten sammeln:** Die freien Übersetzungen beider Kinder zu 10 bis 15 Sätzen als Testdaten für Variantenliste und Modell (der Modelltest benutzte künstliche Antworten).
10. **Vorarbeit ohne Kinder:** Voraussetzungen jedes Schritts auf feste Schritt-Nummern bringen (nur 12 von 205 haben das heute); alle [E]-Sätze der beiden Muster durch die Prüfinstanz freigeben.

**Was die Versuche nicht klären:** Ob die Methode auf Dauer besser lehrt als das Buch allein; das zeigt nur ein längerer Vergleich (z. B. Leistung in der echten Schulaufgabe nach dem Wiedereinstieg).
