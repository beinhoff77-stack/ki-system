# Herkunft der Konzepte (intern, nicht an Bewerter weitergeben)

Stand 13.12.2026. Aufruf über Serverfunktion `latein-konzept-test` (neu, nur mit Motor-Token, feste Erlaubnisliste mit 2 Modellen, Ausgabe höchstens 12.000 Tokens). Auftragstext wörtlich, Systemsatz "Antworte auf Deutsch, vollständig, in Markdown, ohne Rückfragen.", Denk-Stufe medium (Gemini zweiter Lauf: low).

| Datei | Modell | Ausgabe-Tokens (davon Denken) | Eingabe-Tokens | Kosten USD | Dauer | Ende |
|---|---|---|---|---|---|---|
| roh/konzept_C.md | google/gemini-4-neon (Lauf 2, effort low) | 9.350 (1.360) | 1.580 | 0,14499 | laut Antwort 5,0 s; real unter 3 Min. | stop, vollständig |
| roh/konzept_D.md | meta/muse-spark-1.3 (Lauf 1, effort medium) | 7.656 (628) | 1.499 | 0,03441 | laut Antwort 3,0 s; real unter 3 Min. | stop, vollständig |

Nicht verwendet: Gemini Lauf 1 (effort medium): 12.000 Ausgabe-Tokens, davon 6.313 Denken, abgeschnitten in Abschnitt 5 (Übung 6), 0,18474 USD; Text verworfen.
Proben (je "Antworte mit OK", 50 Tokens): Gemini 0,000867 USD (Antwort leer, alles im Denken), Muse 0,000199 USD ("OK").
Gesamtkosten: ca. 0,365 USD (Grenze 1,50 USD). Läufe: Gemini 2, Muse 1.

Änderungen an den Antworten: Kopfzeile ersetzt durch "# Konzept: <Name>" (C: "Gesamtkonzept: CLAVIS – Die Latein-Werkstatt" -> "Konzept: CLAVIS – Die Latein-Werkstatt"; D: "Gesamtkonzept: Die Rom-Werkstatt – Latein aus Warum gebaut" -> "Konzept: FORUM – Frag. Ordne. Rom. Und Mach."). Sonst unverändert (Tippfehler des Modells in D, "fpendig", bleibt). Keine Selbstnennung oder Signatur der Modelle in den Texten gefunden.
