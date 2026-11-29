# Korrektur nach der Lese-Prüfung (Welle 1), Runde VT1A

Stand 29.11.2026. Grundlage: `inhalte/plan/aufgabentexte-regeln.md` und `inhalte/mathe-profi/pruefung-aufgabentexte-welle1.md`.
Maßstab: Ein Aufgabentext (mit Optionen, Lösungsweg und Rückmeldungen) benutzt nur Fachwörter und Darstellungen, die die Erklärung seiner Lernkarte (oder einer früheren Etappe desselben Themas) einführt, und widerspricht ihr nicht.
Geändert wurde nur der Wortlaut. Lösungen, Pools und Schema-Kennzeichen sind gleich geblieben. 034 ist neu gebaut (Lösung neu, Pool und Schema gleich).

Prüfläufe: `bauen.py` OK · `gegenrechnung.py` 55 Sollantworten, 0 Abweichungen · `tools/vtest_pruefen.py --runde 1a` OK · `pruefen-aufgabentexte.py vtest-1a` OK.

## Befund → geschlossen wie

| Kennung | Befund | geschlossen wie |
|---|---|---|
| 001, 002, 003, 005, 011, 012, 013 und weitere Stellen in 004, 014, 017, 018 | „Hochzahl“, die Karte sagt „Exponent“ | überall „Exponent“ (Text, Optionen, Lösungsweg, Rückmeldungen), Grammatik angepasst („der Exponent“, „mit dem Exponenten“) |
| 034 | richtige Antwort setzte das Mitwandern des Minus voraus, die Karte `vorteil` sagt: Tauschen nur bei plus und mal | neu gebaut: vier Zeilen „vorher = nachher“, richtig ist nur das Tauschen bei mal (4 · 19 · 25 = 4 · 25 · 19); die Ablenker tauschen oder fassen bei minus oder geteilt zusammen. Pool Sicherung und Schema (nachgebautes Bestandsformat) bleiben |
| 017 | fünf Angaben, ein Satz doppelt | drei Angaben, je Satz eine: verdoppelt sich zu jeder vollen Stunde; jetzt 96; mindestens eine volle Stunde vergangen |
| 011 | „nichtnegative ganze Zahl“ | „eine der Zahlen 0, 1, 2, 3, …“ |
| 026 | „Art“ eines Terms | „Name“, Lösungsweg „richtet sich nach der letzten Rechnung“ wie auf der Karte |
| 029 | Hinweis fehlte | „Überlege, ohne den Term auszurechnen.“ |
| 031 | vier Bedingungen in einem Satz | auf drei kurze Sätze verteilt; Lösungsweg mit „tauschen und zusammenfassen“ |
| 036 | Zerlegen beider Faktoren nicht auf der Karte | Text macht das erste Verteilen vor: 368 · 47 = 368 · (40 + 7) = 368 · 40 + 368 · 7; „Teilprodukte“ und Rechteck entfernt |

## Wortschatz-Abgleich aller 55 Aufgaben

Bei allen 55 Aufgaben habe ich Text, Optionen, Lösungsweg und Rückmeldungen gegen die Erklärung der jeweiligen Lernkarte gelesen. Dabei zusätzlich geändert:
- „natürliche Zahl“ (keine der beiden Karten führt das Wort ein): 001, 002, 005, 012, 014, 015, 022, 025, 039, 041, 044, 045, 053, 054 → „eine der Zahlen 1, 2, 3, …“, „beliebige Zahl“ oder weggelassen
- „quadrieren“ (Karte: „mal sich selbst“): 005, 008, 009
- „Endziffer“, „Endnull“: 009, 011 → „letzte Ziffer“, „Nullen am Ende“
- „durch 4 teilbar“: 009 (Rückmeldung) gestrichen
- „Flächeninhalt“: 007 → „bedeckt eine Fläche von …“
- „Zehnfache“: 013 → „zehnmal so groß wie“
- „Verhältnis“: 020 → „2-mal so viele Mitglieder“
- „Rechenschritt“, „Gleichrangiges“: 028, 030 → „letzte Rechnung“, „sonst von links nach rechts“ (Karte `punkt_strich`/`termaufbau`)
- „verbinden“: 024 → Umschreibung
- Rechteck als Darstellung des Verteilens: 037 (Satz im Lösungsweg gestrichen), 040 (als Einkauf erzählt: Zahl der Kinder · Preis für Tasche und Mütze)
- „Summand“: 039 → „Zahl zum Dazuzählen“
- „Lösung“ (Karte `umkehraufgabe_mal`: „gesuchte Zahl x“): 041, 043, 044, 045
- „Teiler“ (führt erst die spätere Karte `schriftlich_geteilt` ein; in 044 zudem im Sinn von Teilbarkeit): 042, 044, 050 → „Malreihe“, „durch 6 teilen“, „Aufrunden von 9 auf 10“
- „positive ganze Zahl“: 042 → „lässt sich ohne Rest durch 6 teilen“
- „Drittel“: 045 → „Sie wird durch 3 geteilt.“

Bewusst gelassen: Faktor, Produkt, Summe, addieren (Grundwortschatz der Grundschule; die Karte `zahlen.rechengesetze` benutzt „Faktor“, „Produkt“ und „Summe“, die Potenz-Karte nicht), Rechteck in 008 (Gegenstand, keine Darstellung), Sachwörter in 051 (Tarif, Grundgebühr, Gigabyte).
