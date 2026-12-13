# KI-Bewertung der Latein-Uebersetzungen: Kosten und Wartezeit (Stand 13.12.2026)

Kurs: 1 EUR = 1,0820 USD (EZB-Referenzkurs 11.12.2026, abgerufen 13.12.2026). Alle Preise USD je 1 Mio. Token, Listenpreis, ohne Caching/Batch.
Annahmen (vom Auftraggeber): Satz 700 ein / 150 aus; Text 1500 / 500; 25 Tage; 2 Kinder; 4 Texte je Kind und Woche = 2*4*25/7 = ca. 28,6 Texte im Monat (gerechnet).

## Tabelle

| Modell | Preis ein/aus (USD/Mio) | Cent je Satz | Cent je Text | EUR/Monat bei 20 / 50 / 100 Saetzen je Kind u. Tag | Wartezeit (GESCHAETZT) 150 / 500 Ausgabe-Token |
|---|---|---|---|---|---|
| Claude Haiku 5.5 | 0,10 / 0,50 | 0,013 | 0,037 | 0,14 / 0,35 / 0,68 | ca. 2,2 s / 4,3 s |
| GPT-6 Luna (OpenAI, klein) | 0,10 / 0,50 | 0,013 | 0,037 | 0,14 / 0,35 / 0,68 | ca. 2,7 s / 5,8 s |
| Gemini 3.5 Flash-Lite | 0,30 / 2,50 | 0,054 | 0,157 | 0,59 / 1,40 / 2,75 | ca. 1,7 s / 4,2 s |
| Gemini 3.8 Flash (bis 31.12.2026) | 0,75 / 3,75 | 0,100 | 0,277 | 1,08 / 2,59 / 5,10 | ca. 4,4 s / 9,1 s |
| Gemini 3.8 Flash (ab 1.1.2027) | 1,50 / 7,50 | 0,201 | 0,555 | 2,17 / 5,18 / 10,21 | wie oben |
| GPT-6.1 Terra (OpenAI, mittel) | 1,00 / 5,00 | 0,134 | 0,370 | 1,45 / 3,46 / 6,81 | ca. 5,0 s / 12,3 s |
| Claude Sonnet 5.5 | 2,00 / 10,00 | 0,268 | 0,739 | 2,89 / 6,91 / 13,61 | ca. 2,6 s / 5,8 s |

Ueber OpenRouter: gleiche Token-Preise, aber 5,5 % Gebuehr beim Kaufen von Guthaben (Standard-Konto) => Monatswerte x 1,055 (gerechnet). Beispiel Sonnet bei 100: 14,36 EUR statt 13,61 EUR.

Rechenbeispiel Haiku 5.5, 1 Satz: 700*0,10/1e6 + 150*0,50/1e6 = 0,00007 + 0,000075 = 0,000145 USD = 0,0134 Cent. Monat (50): 2*50*25 = 2500 Saetze * 0,000145 = 0,3625 USD + 28,6 Texte * (1500*0,10+500*0,50)/1e6 = 0,0114 USD => 0,374 USD = 0,35 EUR.

Kernaussage (gerechnet): Selbst das teuerste Modell (Sonnet 5.5) kostet bei der hoechsten Nutzung unter 14 EUR im Monat; die kleinen Modelle unter 1 EUR bis ca. 3 EUR. Kosten sind kein Auswahlkriterium, Qualitaet bei Latein (Sinnpruefung) ist es. Das ist nicht getestet: Empfehlung Test mit 30-50 echten Kinder-Antworten.

## Belegt: Preise (Abruf 13.12.2026; Abrufwerkzeug lieferte teils "gespeicherte Kopie", Zeitstempel je Quelle unten)
- Anthropic (platform.claude.com/docs/en/about-claude/pricing): Haiku 5.5 0,10 / 0,50 (bis 100.000 Prompt-Token; darueber 0,50 / 2,50); Sonnet 5.5 2 / 10. Batch 50 % Rabatt. Cache-Lesen 0,1x (Haiku) bzw. 0,05x (Sonnet 5.5 = 0,10 USD); Cache schreiben 1,25x (5 min) / 2x (1 h). Mindestaufladung Guthaben 5 USD.
- OpenAI (developers.openai.com/api/docs/pricing): GPT-6 Luna 0,10 / 0,50 (Cache 0,01); GPT-6.1 Terra 1,00 / 5,00 (Cache 0,05); Batch/Flex halber Preis. Hinweis: Die Seite fuehrt keine "mini/nano"; Luna = kleinste, Terra = mittlere Stufe (Zuordnung von mir). Mindestaufladung: Seite nicht abrufbar, unbelegt.
- Google (aistudio.google.com/docs/pricing, frueher ai.google.dev): Gemini 3.5 Flash-Lite 0,30 / 2,50 (Cache 0,03 + 1,00 USD/Std Speicher); Gemini 3.8 Flash 0,75 / 3,75 nur bis 31.12.2026, ab 1.1.2027 1,50 / 7,50. Batch 50 %. Aeltere Gemini 2.5 Flash-Lite 0,10 / 0,40 (nicht berechnet; aelteres Modell). Ausgabe schliesst Denk-Token ein.
- OpenRouter (openrouter.ai/pricing und Modellseiten): kein Aufschlag auf Token-Preise; Guthaben-Kaufgebuehr 5,5 % (Standard), 8 % (Business); Mindestaufladung auf der Seite nicht genannt (unbelegt). Modellpreise dort identisch zu den Anbietern (Haiku 0,10/0,50; Sonnet 2/10; Luna 0,10/0,50; Terra 1/5; Flash-Lite 0,30/2,50; 3.8 Flash 0,75/3,75). Regionale EU/US-Endpunkte kosten +10 %. Kostenlose Modelle (":free"): 20 Anfragen/min, 50/Tag (1.000/Tag nach Kauf von mind. 10 Credits).
- Kostenloses Kontingent Gemini: Flash/Flash-Lite-Modelle im Free Tier verfuegbar; konkrete Tageslimits stehen nicht auf der abgerufenen Seite (in AI Studio einsehbar, aendern sich). Beim Free Tier werden Inhalte zur Produktverbesserung verwendet, Menschen koennen sie lesen; AGB: keine sensiblen/personenbezogenen Daten einreichen; Dienste nicht fuer Angebote, die Unter-18-Jaehrige erreichen. => Fuer eine Kinder-App ungeeignet, nur bezahlter Tarif.

## Belegt: Wartezeit (OpenRouter-Modellseiten, P50, "Latency" und "Throughput" je Anbieter)
- Haiku 5.5: 1,05-1,59 s, 162-175 tok/s (Anthropic 1,26 s / 162).
- Sonnet 5.5: 0,86-1,97 s, 91-115 tok/s (Anthropic 1,33 s / 112).
- GPT-6 Luna: 1,19-2,09 s, 59-123 tok/s (OpenAI 1,38 s / 114).
- GPT-6.1 Terra: 1,80-2,94 s, 48-68 tok/s (OpenAI 1,84 s / 48).
- Gemini 3.5 Flash-Lite: 0,54-0,69 s, 126-157 tok/s.
- Gemini 3.8 Flash: 2,12-2,30 s, 73-76 tok/s.
Vorbehalt: Die Seite nennt "Latency" als Gesamt-Rundlaufzeit und gibt keine Zeit bis zum ersten Token an. Artificial Analysis (artificialanalysis.ai/leaderboards/models, abgerufen) liefert nur "First Answer Token" fuer Denk-Modus "Max" (z. B. Haiku 5.5 168 s, Flash-Lite 4,7 s) und ist fuer eine Bewertung ohne langes Nachdenken nicht uebertragbar. Keine Ausgabegeschwindigkeit dort abrufbar.
Geschaetzt (nicht belegt): Wartezeit = Latenz + Ausgabe-Token / Durchsatz, mit Mittelwerten der Anbieter-Zeilen. Wenn die Latenz schon die Gesamtzeit ist, sind die Werte zu hoch. Realistisch: wenige Sekunden. Wichtig: Wird "Denken/Reasoning" eingeschaltet, steigen Ausgabe-Token (und Kosten) und Zeit stark; fuer die App abschalten oder klein halten. Kurze Struktur-Ausgabe (JSON) einhalten.

## Belegt: Datenschutz
- Anthropic API: Eingaben/Ausgaben kommerzieller Produkte werden standardmaessig nicht zum Training verwendet (privacy.claude.com/en/articles/7996868).
- OpenAI API: seit 1.3.2023 kein Training ohne Zustimmung; Missbrauchs-Logs bis 30 Tage (developers.openai.com/api/docs/guides/your-data).
- Google bezahlt: kein Produkt-Training; Protokollierung befristet. Kostenlos: Training/Mensch-Pruefung (ai.google.dev/gemini-api/terms).
- OpenRouter: Prompts standardmaessig nicht geloggt (nur Metadaten); Anbieter, die loggen/trainieren, werden nur bei aktiviertem Training-Schalter genutzt (Docs-FAQ, Stand 5.11.2026 gespeicherte Kopie). Empfehlung: Schalter aus lassen.
- Hinweis: Kinder-Antworten enthalten nur Uebersetzungen; keine Namen mitsenden.

## Belegt: Kostenbremsen
- Anthropic: Mindestaufladung 5 USD; Monatslimit selbst setzbar (Console > Spend limits), bei Erreichen Fehler 400; harte Stufenobergrenze (Start 500 USD/Monat). Workspace-Limits moeglich. Ob automatisches Aufladen aus-/einschaltbar ist: nicht belegt.
- Google: Billing-Stufe 1 Ausgabendeckel 250 USD (Rate-Limit-Seite, Stand 2.11.2026 gespeicherte Kopie); eigenes Budget-Limit nicht belegt (Budget-Alarme sind in Google Cloud nur Warnungen, unbelegt).
- OpenAI: Seite zu Prepaid-Guthaben nicht abrufbar; nicht belegt.
- OpenRouter: Guthaben-Modell (vorausbezahlt, kein Nachbelasten); je API-Schluessel optionales Ausgabenlimit (limit / limit_reset); Guthaben kann nach einem Jahr verfallen (AGB-Hinweis, Stand 5.11.2026).
=> Einfachste Bremse: OpenRouter-Schluessel mit Limit (z. B. 5 USD/Monat) fuer die App; zusaetzlich eigene Tageszaehler in Supabase.

## Nicht abrufbar / Luecken
openrouter.ai/api/v1/models per curl blockiert (Proxy 403); Preise stattdessen von Modellseiten per WebFetch. Mindestaufladung OpenRouter und OpenAI nicht belegt. OpenRouter-Modell-IDs nicht einzeln geprueft (Seiten: anthropic/claude-haiku-5.5, anthropic/claude-sonnet-5.5, openai/gpt-6-luna, openai/gpt-6.1-terra, google/gemini-3.5-flash-lite, google/gemini-3.8-flash).

## Quellenliste
- https://platform.claude.com/docs/en/about-claude/pricing
- https://platform.claude.com/docs/en/api/rate-limits
- https://developers.openai.com/api/docs/pricing
- https://developers.openai.com/api/docs/guides/your-data
- https://aistudio.google.com/docs/pricing
- https://ai.google.dev/gemini-api/terms
- https://ai.google.dev/gemini-api/docs/rate-limits
- https://openrouter.ai/pricing
- https://openrouter.ai/docs/faq
- https://openrouter.ai/docs/api-reference/limits
- https://openrouter.ai/anthropic/claude-haiku-5.5 , /anthropic/claude-sonnet-5.5 , /openai/gpt-6-luna , /openai/gpt-6.1-terra , /google/gemini-3.5-flash-lite , /google/gemini-3.8-flash
- https://artificialanalysis.ai/leaderboards/models
- https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training
- https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-usd.en.html
