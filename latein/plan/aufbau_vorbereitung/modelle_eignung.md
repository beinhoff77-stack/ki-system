# Eignung von KI-Modellen: Latein-Uebersetzungen von Kindern (Kl. 6-8) bewerten

Stand 13.12.2026. Legende: **[B]** = belegt (Link in Quellenliste), **[E]** = Einschaetzung (nicht belegt). Preise = USD je 1 Mio. Tokens Ein/Aus.
Wichtig vorab: **Fuer keines der 13 Modelle gibt es einen direkten Beleg zu Latein-Uebersetzung-Bewerten.** Alle Eignungsaussagen sind Indizien von Vorgaengern/Verwandten oder Einschaetzung. Der eigene Test mit 240 Antworten ist die einzige harte Evidenz.

## Tabelle

| Modell | Preis (Seite / Nutzerkatalog) | Denk-Modus | JSON | Tempo (OpenRouter, P50) | Beleg Latein / Deutsch / Bewerten | Einschaetzung |
|---|---|---|---|---|---|---|
| anthropic/claude-haiku-5.5 (Anthropic, 07.10.2026, 1M Kontext) [B1] | 0,10/0,50 = Katalog [B1] | Ja, adaptiv, **standardmaessig AN**, abschaltbar [B1] | auf Seite nicht angegeben [B1] | bis 210 tok/s; Latenz 0,59 s best, 1,05-1,59 s Standard [B1] | kein Beleg | Guter Kandidat; Denken muss explizit ausgeschaltet werden, sonst Kosten/Zeit hoch [E] |
| openai/gpt-6-luna (OpenAI, 22.09.2026, 1,1M) [B2] | 0,10/0,50 = Katalog; Flex 0,05/0,25 [B2] | Effort-Stufen wohl vorhanden, Seite nennt es nicht als Parameter [B2] | nicht angegeben [B2] | 69-141 tok/s Standard; Latenz 1,3-2,0 s [B2] | kein Beleg | Guter Kandidat; Denk-Default pruefen [E] |
| mistralai/mistral-small-2603 = Small 4 (Mistral, 16.03.2026, 262K, Apache 2.0, hybrides MoE) [B3][B4] | 0,15/0,60 = Katalog [B3] | Ja: reasoning_effort "none" bis "high" [B4] | Seite: nicht angegeben [B3] | bis 194 tok/s; Latenz 0,24-0,32 s [B3] | Im M-GATE-Benchmark enthalten (Deutsch Tier 1, Latein nicht) [B9] | Sehr schnell; Ja/Nein bei Kasusfehlern unsicher [E] |
| google/gemini-3.1-flash-lite (Google, 07.05.2026, 1M) [B5] | 0,25/1,50 = Katalog [B5] | Ja, Stufen minimal/low/medium/high [B5] | nicht angegeben [B5] | 328 tok/s (AI Studio); Latenz ~0,4 s [B5] | Beschreibung nennt Uebersetzung/Klassifikation als Zielaufgaben (Drittseite) [B13]; kein Latein-Beleg | Schnell, solide Mehrsprachigkeit erwartet [E] |
| google/gemini-3.5-flash-lite (Google, 21.07.2026, 1M) [B6] | 0,30/2,50 = Katalog; Cache-Read 0,03 [B6] | Effort-Filter vorhanden, nicht erklaert [B6] | nicht angegeben [B6] | 126-157 tok/s; Latenz 0,5-0,7 s [B6] | kein Beleg (Verwandter Gemini 3.5 Flash in M-GATE [B9]) | Teurer als 3.1; lohnt nur bei klarem Qualitaetsplus [E] |
| z-ai/glm-5.3 (Z.ai, 18.08.2026, 1M) [B7] | Seite 0,0697/1,40 = Katalog [B7] | **Immer AN, nicht abschaltbar**, Stufen low/high/max (Default max) [B7] | Ja, JSON-Schema via response_format [B7] | 115-360 tok/s je Anbieter; Latenz 0,22-0,32 s (ohne Denkzeit!) [B7] | kein Beleg (GLM 5.2 in M-GATE [B9]) | Denkzeit macht Ausgabe teuer/langsam: 240 Anfragen bei ~1000 Denk-Tokens = ca. 0,35 USD [E, gerechnet] |
| mistralai/mistral-nemo (Mistral/NVIDIA, 19.07.2024, 12B, 131K) [B8] | 0,03/0,03 [B8] | Nein/nicht angegeben [B8] | nicht bestaetigt; Funktionsaufrufe ja [B8] | bis 53 tok/s; Latenz 0,43 s [B8] | kein Beleg | Alt, klein; als Untergrenze nuetzlich, Latein/Kasus vermutlich schwach [E] |
| mistralai/ministral-8b-2512 (= Ministral 3 8B, 02.12.2025, 262K) [B10] | 0,15/0,15 [B10] | nicht angegeben [B10] | nicht angegeben [B10] | 100-107 tok/s; Latenz 0,24-0,27 s [B10] | kein Beleg | Sehr klein; Kasusfehler-Erkennung vermutlich schwach, bei 8 Modellen entbehrlich [E] |
| mistralai/mistral-large-4-0 (Mistral, 06.10.2026, 1M; Name deutet ~1T gesamt/52B aktiv, nur aus URL abgeleitet) [B11] | 0,70/2,10 = Katalog [B11] | Effort-Varianten (High/Medium) vorhanden, nicht erklaert [B11] | **Ja** [B11] | 79-96 tok/s; Latenz 0,93-1,25 s [B11] | Vorgaenger "Mistral Large" in M-GATE [B9]; kein Latein-Beleg | Mittelklasse-Testkandidat; Preis/Nutzen offen [E] |
| google/gemini-3.8-flash (Google, 02.09.2026) [B12] | **Seite 0,75/3,75 (50 % Rabatt auf 1,50/7,50)**; Katalog 0,83/4,13 weicht ab [B12] | Effort-Filter (High/Medium/Low) [B12] | nicht angegeben [B12] | 73-100 tok/s; Latenz ~2,1-2,3 s [B12] | kein Beleg | Fuer Test zu teuer/langsam [E] |
| openai/gpt-6.1-terra (OpenAI, 26.10.2026, 1,1M) [B14] | 1/5 = Katalog; Flex 0,5/2,5 [B14] | Ja, Low bis Max [B14] | nicht angegeben [B14] | 48-68 tok/s; Latenz 1,8-2,9 s [B14] | kein Beleg | Fuer Test zu teuer [E] |
| anthropic/claude-sonnet-5.5, openai/gpt-6.1-sol (Bezug) | 2/10 (Katalog, nicht neu geprueft) | - | - | - | kein Beleg | Als "Lehrer" nur auf strittigen Faellen [E] |

## Belege zur Eignung (allgemein, nicht modellspezifisch)

**Latein**
- Latein-Benchmark RespondeoQA (LREC 2026): getestet LLaMa 3.3 70B, Qwen QwQ 32B, o3-mini. Alle schlechter bei "Skill"-Fragen (Grammatik/Anwendung) als bei Wissensfragen; Uebersetzung **nach** Latein deutlich schwaecher als nach Englisch [B15][B16]. Keine Modelle dieser Liste.
- Kurowsky (Digital Classics Online 2025/2026): qualitative Tests von ChatGPT (4.0, Stand Mai 2025) bei Latein/Altgriechisch; Folgeartikel betont "philologische Kontrolle bleibt unverzichtbar" [B17][B18]. Volltext war nicht abrufbar (Bot-Schutz), daher nur Abstract/Snippets gesichtet.
- Scholl (Miszelle zu Kurowsky): ChatGPT-Uebersetzung wuerde in der Schule "mit einem Fehler" bewertet; "Glaettung auf Kosten der Textstruktur" [B19].
- Torres Aguilar 2025: Latein-Uebersetzung bleibt wegen Morphologie/Kasus/freier Wortstellung schwierig; GPT-5 als Referenz [B20].
- Fachdidaktik: Friedrich-Verlag und Beyer (Fortbildung 2024) zu KI im Lateinunterricht, ohne Modellvergleich [B21][B22].

**Deutsch / mehrsprachig**
- M-GATE (2026): 53 Modelle, Deutsch als Sprache enthalten (Latein nicht). Darunter Haiku 4.5, Mistral Small 4, Mistral Large, Gemini 3.5 Flash, GLM 5.2. Befund: Fehlererkennung in Grammatik nahe Zufall, Modelle neigen zum **Durchwinken** fehlerhafter Texte [B9].

**Automatisches Bewerten**
- LLM-Bewerter vergeben oft **grosszuegigere** Noten als Lehrkraefte (MOOC-Studie) [B23].
- Kleine Judge-Modelle: ca. 60-65 % der Fehlurteile sind "faelschlich akzeptiert" (Default-Accept) [B24].
- Denkende kleine Modelle urteilen konsistenter als nicht-denkende (Qwen3 0,6-4B) [B25].
- Kleine offene Modelle (<30B) koennen fuer Uebersetzungs-Qualitaetsbewertung brauchbar sein [B26].
- Mittlere Antwortqualitaet ist am schwersten zu bewerten (Mid-Range-Degradation) [B27] - passt zu "fast richtig"-Antworten der Kinder [E].

## Bekannte Schwaechen kleiner Modelle bei dieser Aufgabe
- **Zu nachgiebig / Fehler uebersehen**: [B9][B23][B24].
- **Kasus-/Konstruktionsfehler (AcI, Ablativus absolutus)**: kein direkter Beleg fuer Bewertung; Latein-Skill-Fragen sind generell schwaecher [B15]. Rest ist [E].
- **Laengenzeichen-Halluzination**: kein Beleg gefunden; [E].
- **Strukturierte Ausgabe**: nur fuer GLM-5.3 und Mistral Large 4 auf der Seite bestaetigt; bei den anderen **auf der Seite nicht angegeben**, im eigenen Test pruefen (Parse-Fehlerquote mitzaehlen) [B7][B11]. Einzelne Parse-Fehler kleiner Modelle bei M-GATE [B9].

## Empfehlung Testaufstellung (240 Testantworten)

Annahme Tokens je Anfrage: 700 ein / 150 aus = 168.000 ein + 36.000 aus je Modell. Budget 1 EUR (bei ca. 1 EUR = 1,1 USD rund 1,1 USD; hier vorsichtig mit **1,00 USD** gerechnet). Kosten = Ein*Preis + Aus*Preis (gerechnet, ohne Denk-Tokens).

**Lauf 1: Denk-Modus aus/minimal, Temperatur 0, JSON-Ausgabe, max_tokens 400**

| Modell | Kosten Lauf 1 (USD) | Warum |
|---|---|---|
| claude-haiku-5.5 | 0,035 | Billig, 1M Kontext, Denken abschaltbar [B1] |
| gpt-6-luna | 0,035 | Gleicher Preis, anderer Anbieter |
| mistral-small-2603 | 0,047 | reasoning_effort "none" belegt [B4], sehr schnell |
| gemini-3.1-flash-lite | 0,096 | Thinking-Level "minimal" [B5], Uebersetzungs-Fokus [B13] |
| gemini-3.5-flash-lite | 0,140 | Neuere Generation, Vergleich zu 3.1 |
| mistral-large-4-0 | 0,193 | Mittelklasse-Massstab, JSON bestaetigt [B11] |
| mistral-nemo | 0,006 | Untergrenze: zeigt, ab wann "billig" zu schwach ist |
| **Summe Lauf 1** | **0,552** | |

**Lauf 2: Denk-Modus an (niedrig/mittel), nur Haiku 5.5 und Luna**: je ca. 0,137 bei angenommenen 1000 Denk+Ausgabe-Tokens (Annahme [E]) = **0,274**; max_tokens 2000 (Worst-Case je Modell bei Volllauf 240x2000: Haiku/Luna 0,24 + 0,017 = ca. 0,26).

**Bezug (Lehrer)**: claude-sonnet-5.5 (oder gpt-6.1-sol) nur auf **ca. 40 strittigen Faellen** (Modelle uneinig oder Abweichung von Soll-Urteil): 40/240 x 0,696 = **ca. 0,116**. Auf allen 240: 0,696 - sprengt Budget.

**Gesamt: 0,552 + 0,274 + 0,116 = ca. 0,94 USD** (unter 1 EUR). Puffer ca. 0,06-0,16 USD fuer Wiederholungen; falls Lauf 2 teurer ausfaellt, Lauf 2 nur auf 120 Antworten.

**Nicht im Hauptlauf (Begruendung)**
- glm-5.3: Denken nicht abschaltbar, Standard "max" [B7]; auf 240 ca. 0,35 USD+ [E]; nur optional auf 30 Antworten (ca. 0,04).
- ministral-8b: Aehnlich klein wie Nemo, ersetzbar [E].
- gemini-3.8-flash (0,29 ohne Denken) und gpt-6.1-terra (0,35): zu teuer fuer Budget, zu langsam (Latenz ca. 2-3 s) [B12][B14].

**Einstellungen**
- Temperatur 0; Seed falls moeglich. Mit Denk-Modus: manche Anbieter erzwingen Temperatur 1 [E, pruefen].
- Prompt: Latein-Satz, Musteruebersetzung, Kind-Antwort; Regeln ausdruecklich: Wortstellung/Synonyme/Tippfehler tolerieren, Kasus/Tempus/Numerus/Vokabel/Konstruktion nicht. 3-4 Beispiele (richtig/falsch) im Prompt; Fehlerart als Enum.
- JSON-Schema: {"richtig": bool, "fehlerart": enum|null, "hinweis": string<=120 Zeichen}; Falls response_format nicht greift: JSON im Prompt erzwingen und Parse-Fehlerquote zaehlen.
- Zusaetzlich messen: Falsch-akzeptiert-Rate (zu nachgiebig, wichtigste Zahl), Falsch-abgelehnt-Rate (zu streng), Fehlerart-Treffer, Parse-Fehler, Median-Zeit, echte Kosten.
- Denk-Modus bei Haiku 5.5 explizit abschalten (Default AN) [B1]; bei Luna und Gemini 3.5 Flash-Lite pruefen, ob Denken per Default laeuft (aus der Seite nicht eindeutig).

## Quellen
- [B1] https://openrouter.ai/anthropic/claude-haiku-5.5
- [B2] https://openrouter.ai/openai/gpt-6-luna
- [B3] https://openrouter.ai/mistralai/mistral-small-2603
- [B4] https://mistral.ai/news/mistral-small-4/
- [B5] https://openrouter.ai/google/gemini-3.1-flash-lite
- [B6] https://openrouter.ai/google/gemini-3.5-flash-lite
- [B7] https://openrouter.ai/z-ai/glm-5.3
- [B8] https://openrouter.ai/mistralai/mistral-nemo
- [B9] https://arxiv.org/pdf/2608.03803 (M-GATE)
- [B10] https://openrouter.ai/mistralai/ministral-8b-2512
- [B11] https://openrouter.ai/mistralai/mistral-large-4-0
- [B12] https://openrouter.ai/google/gemini-3.8-flash
- [B13] https://docsbot.ai/models/compare/mistral-small-4/gemini-3-1-flash-lite
- [B14] https://openrouter.ai/openai/gpt-6.1-terra
- [B15] https://arxiv.org/html/2604.20738 (RespondeoQA)
- [B16] https://lrec.elra.info/lrec2026-main-080
- [B17] https://journals.ub.uni-heidelberg.de/index.php/dco/article/view/111062/106648
- [B18] https://journals.ub.uni-heidelberg.de/index.php/dco/article/view/115118/111409
- [B19] https://journals.ub.uni-heidelberg.de/index.php/dco/article/view/115255/111433
- [B20] https://arxiv.org/html/2511.01454
- [B21] https://www.friedrich-verlag.de/friedrich-plus/sekundarstufe/latein-altgriechisch/didaktik/selbststandigkeit-und-ki-18938
- [B22] https://zenodo.org/records/10829822/files/ki_und_lu.pdf
- [B23] https://arxiv.org/pdf/2406.11102
- [B24] https://arxiv.org/pdf/2606.07810 (SLMJury)
- [B25] https://arxiv.org/html/2509.13332v1
- [B26] https://arxiv.org/html/2605.15763v1 (CompactQE)
- [B27] https://arxiv.org/html/2605.07647
