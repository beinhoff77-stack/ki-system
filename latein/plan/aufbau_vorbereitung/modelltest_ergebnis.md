# Modellvergleich: freie Uebersetzungen bewerten (13.12.2026)

Vom Projektleiter selbst durchgefuehrt. Testdaten: 240 blind geschriebene Schuelerantworten zu 30 eigenen Saetzen (versuch_antworten/testdaten.json; je Satz 4 richtige r1-r4, 4 falsche f1-f4; Saetze und Musterloesungen in der von ChatGPT korrigierten Fassung saetze_v2.json). Jede Antwort einzeln an ein Modell ueber OpenRouter (Serverfunktion latein-bewertung-test im Supabase-Projekt, Aufruf nur mit Motor-Token; Temperatur 0; Anbieter ohne Datenspeicherung; Anweisung siehe Funktionsquelltext). Auswertung per SQL gegen die Soll-Urteile.

## Ergebnis (je 120 richtige und 120 falsche Antworten)

| Verfahren | richtige angenommen | falsche abgelehnt | falsche durchgewinkt | unlesbar | Wartezeit Mittel / 95 % | Kosten 240 Anfragen |
|---|---|---|---|---|---|---|
| Variantenliste ohne KI | 51 | 118 | 2 | 0 | unter 1 ms | 0 |
| GPT-6 Luna, Denken "low" | 112 | 120 | 0 | 0 | 1,7 s / 2,7 s | 0,022 $ |
| GPT-6 Luna, Denken "minimal" (Ausgabe auf 300 Tokens begrenzt) | 109 | 120 | 0 | 3 | 1,7 s / 2,9 s | 0,022 $ |
| Claude Haiku 5.5, Denken "low" | 113 | 118 | 2 | 0 | 2,0 s / 3,0 s | 0,048 $ |
| Claude Haiku 5.5, Denken aus | 110 | 108 | 12 | 1 | 0,8 s / 1,0 s | 0,028 $ |
| Gemini 3.1 Flash-Lite, Denken minimal | 112 | 109 | 11 | 0 | 0,7 s / 1,0 s | 0,038 $ |
| Gemini 3.5 Flash-Lite, Denken minimal | 103 | 114 | 6 | 0 | 0,7 s / 0,9 s | 0,050 $ |
| Mistral Small 4, Denken aus | 106 | 110 | 9 | 1 | 0,5 s / 0,8 s | 0,007 $ |
| Mistral Nemo | 110 | 95 | 24 | 1 | 0,8 s / 1,7 s | 0,003 $ |
| Mistral Large 4 | - | - | - | 240 | 3,0 s | 0,223 $ |

Mistral Large 4: Fehlversuch. Das Modell verbrauchte die gesamte Ausgabegrenze (300 Tokens) fuer internes Nachdenken und lieferte keine Antwort; nicht wiederholt (Budget).

Nach Stufe (richtig beurteilt von je 80): Luna low 79 / 77 / 76; Haiku low 78 / 76 / 77.

## Gegenprobe der Soll-Urteile
Die 24 Antworten, bei denen mindestens zwei guenstige Modelle vom Soll abwichen, gingen zusaetzlich an zwei teure Modelle: Claude Sonnet 5.5 stimmte in 23 von 24 mit dem Soll ueberein (1 unlesbar), GPT-6.1 Sol in 22 von 24. Die Soll-Urteile halten also.

## Kosten des Tests
Zusammen rund 0,54 $ (rund 0,50 EUR), davon 0,22 $ fuer den Fehlversuch mit Mistral Large 4.

## Einordnung
- Typischer Fehler der Modelle ohne Denk-Modus: Tempus-, Numerus- und Personenfehler (Typ f2) werden durchgewinkt.
- Die Testantworten sind kuenstlich und breit gestreut; echte Kinderantworten koennen anders verteilt sein.
- Geprueft wurde nur richtig/falsch. Ob Fehlerart und Hinweis fuer das Kind stimmen, ist nicht ausgewertet.
- Rohantworten liegen nur voruebergehend in der Datenbank (net._http_response) und verfallen.
