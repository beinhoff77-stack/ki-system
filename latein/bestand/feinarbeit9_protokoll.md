# Feinarbeit 9 – Protokoll Fassung 7 (13.12.2026)

Auftrag: Fassung 6 (bestand/alt_v6/) + Vorschläge der Feinarbeit 9 (bestand/feinarbeit9_vorschlaege/) + Korrekturen des Zweitprüfers ChatGPT (ergebnisse/gpt/1757-1777) = Fassung 7. Alles per Skript (python3 -I) in /home/claude/skripte/feinarbeit9/f7/: `bau_regel.py` (+ `texte_f7.py` = alle redaktionellen Eingriffe, `mass.py` = Abstandsmaß), `bau_englisch.py`, `bau_lemmata.py`, `pruefen_f7.py`, `gen_protokoll.py`; Rohergebnisse als `pruefung.json`, `regel_protokoll.json`, `englisch_protokoll.json` ebenda. Nicht committet.

## 0. Sicherung und Dateien

- Fassung 6 unverändert gesichert in `bestand/alt_v6/` (lernziele.json, lemmata.json, woerter.json; SHA-256 beginnt mit 2f26fd16c46f8426, 160874c89630987b, 1fd67d43cbeadc11).
- `plan/englisch_v2.json` bleibt unverändert (SHA-256 beginnt mit e647236018a56c0d); neu: `plan/englisch_v3.json`.
- Fassung 7: `bestand/lernziele.json`, `bestand/lemmata.json`, `bestand/woerter.json` (gleiches JSON-Format wie Fassung 6: indent 1, ohne ASCII-Escapes), `plan/englisch_v3.json`.

Konfliktregeln für ChatGPT-Urteile: 1766 geht bei Widerspruch vor 1757/1758/1764; 1768 ersetzt die Liste in 1764; 1775 geht vor 1761, 1776 vor 1762; 1771-1774 gehen vor 1760 (spätere, je Lemma gegen das Buch abgeglichene Fassung); 1770 (Positivliste) geht vor den Brückenhinweisen in 1759; 1769 vor 1759. Entscheidungen des Projektleiters im Auftrag gehen allem vor (z. B. 5 Homonym-Paare nicht zusammenlegen, obwohl 1761 es empfahl).

## A. Regeltexte (lernziele.json, 125 Schritte Band 1/3)

Vorgehen: Ausgangstext = `regel_neu` aus regeltexte_neu.json; dazu (1) Ersatzsätze/Streichungen aus 1766, 1758, 1768 als Teilersetzung (Skript prüft, dass die zu ersetzende Stelle genau einmal vorkommt), (2) die 20 Texte mit Abstand „nah“ (≥ 55) von mir eigenständig neu strukturiert (Formen und Fachwörter unverändert), (3) erneut gemessen mit dem Maß aus 1768 (SequenceMatcher, kleingeschriebene Leerraum-Tokens, autojunk=False, Verhältnis alt/neu × 100; Skript reproduziert alle 125 Werte aus 1768 exakt). Bisheriger Text (Fassung 6, `regel`) steht jetzt in `regel_alt` (bei diesen 125 war es nirgends belegt; B1 L13 und Band 2 unberührt, Skriptprüfung: gleich). Neue Felder je Schritt: `regel_stand` = „F7 eigen, ChatGPT geprüft“, `regel_abstand` (nah/mittel/eigenstaendig), `regel_offen` (Liste, leer wenn nichts offen). Zusätzlich (nicht verlangt): `regel_abstand_wert` (Zahl) und `regel_offen_hinweis` (Stichwort → Begründung, nur bei 14 Schritten mit offenen Punkten).

Hinweis Darstellung: In vier Texten (G-B3-L58-G2F, L61-WHS, L63-GESCHAFFT, L67-GESCHAFFT) steht eine Liste mit Zeilenumbrüchen (`\n`, Zeilenanfang „– “), weil ChatGPT 1758/1768 scanbare Listen verlangt; die App muss Zeilenumbrüche anzeigen (sonst Fließtext mit Gedankenstrichen).

### Ergebnisse

- Bearbeitet: 125 Schritte (Band 1: 75, Band 3: 50).
- Abstand nach Fassung 7: {'eigenstaendig': 59, 'mittel': 66}; Höchstwert 54. Die 20 Texte, die in 1768 „nah“ waren, liegen jetzt bei 20–52 (alle unter 55: bestanden).
- Längenzeichen: jedes Wortstück mit Längen-/Kürzezeichen aus dem alten Text steht im neuen (Wortstück-Ebene, Bindestriche trennen, wie im ersten Protokoll): bestanden, Abweichungen: 0.
- In den drei am-Druck-Fällen (B1 L04 G2 F, L23 G1 F, L07 G1 F) sind die lateinischen Formen (cupĕre, cupiō, capere/capiam, fīli-ī, Bezeichnung „kons. Konj. (ī)“) Zeichen für Zeichen unverändert; geändert ist nur der deutsche Erklärsatz (kurzes i laut ChatGPT 1766, passend zu cupi-t, capiam, fīli-ī), die Bezeichnung „(ī)“ steht weiter im Text und ist als am_druck_pruefen markiert.

### regel_offen

- **zu_lang_teilen** (10): G-B1-L01-G2F, G-B1-L04-G2F, G-B1-L17-G1S, G-B1-L19-G1F, G-B1-L20-G1S, G-B1-L23-G1F, G-B1-L24-G1S, G-B3-L51-G1F, G-B3-L53-WHS, G-B3-L68-G2S
- **braucht_tabelle_oder_beispiel** (3): G-B3-L52-G1F, G-B3-L54-G3S, G-B3-L61-WHS
- **am_druck_pruefen** (3): G-B1-L04-G2F, G-B1-L07-G1F, G-B1-L23-G1F

Begründungen je Schritt stehen im Feld `regel_offen_hinweis`.

### Alle 125 Schritte

Abstand alt = Wert aus 1768 (Vorschlagstext), neu = Fassung 7. Eingriff: voll = Text eigenständig neu gefasst, ersetz = Teilersetzung, – = unverändert gegenüber Vorschlag.

| Schritt | 1768 | alt | neu | Klasse | Eingriff | Quelle des Eingriffs | offen |
|---|---|---|---|---|---|---|---|
| G-B1-L01-G1F | ok | 23 | 23 | eigenstaendig | – |  |  |
| G-B1-L01-G2F | ändern | 33 | 33 | eigenstaendig | – |  | zu_lang_teilen |
| G-B1-L01-G3Fa | ändern | 41 | 38 | eigenstaendig | ersetz | 1766: Kürzung kein Tabellenphänomen |  |
| G-B1-L01-G3S | ok | 36 | 36 | eigenstaendig | – |  |  |
| G-B1-L01-G3Fb | ok | 42 | 42 | mittel | – |  |  |
| G-B1-L01-G4F | ändern | 45 | 37 | eigenstaendig | ersetz | 1766: graue Tabelle fehlt |  |
| G-B1-L02-G1F | ok | 35 | 35 | eigenstaendig | – |  |  |
| G-B1-L02-G2F | ändern | 44 | 44 | mittel | ersetz | 1758/1768: „Aussageweisen“ weniger schulüblich |  |
| G-B1-L02-G+S | ok | 41 | 41 | mittel | – |  |  |
| G-B1-L02-G3F | ok | 47 | 47 | mittel | – |  |  |
| G-B1-L03-G1F | ok | 47 | 47 | mittel | – |  |  |
| G-B1-L03-G2F | ok | 32 | 32 | eigenstaendig | – |  |  |
| G-B1-L03-G2S | ok | 41 | 41 | mittel | – |  |  |
| G-B1-L04-G1F | ok | 38 | 38 | eigenstaendig | – |  |  |
| G-B1-L04-G2F | ändern | 38 | 36 | eigenstaendig | ersetz | 1766: widersprüchliche Vokallänge (Vorlage); Formen unverändert, Erklärsatz ohne Längenbehauptung | zu_lang_teilen, am_druck_pruefen |
| G-B1-L05-G1F | ändern | 34 | 30 | eigenstaendig | ersetz | 1766: Neutra ausnehmen |  |
| G-B1-L05-G2F | ok | 43 | 43 | mittel | – |  |  |
| G-B1-L05-G2S | ändern | 29 | 28 | eigenstaendig | ersetz | 1766: Schlusssatz widerspricht Vollverb |  |
| G-B1-L06-G1F | ok | 22 | 22 | eigenstaendig | – |  |  |
| G-B1-L06-G1S | ok | 44 | 44 | mittel | – |  |  |
| G-B1-L06-G2F | ok | 43 | 43 | mittel | – |  |  |
| G-B1-L07-G1F | ändern | 20 | 19 | eigenstaendig | ersetz | 1766: kein zweifaches langes ī (Vorlage „Doppel-ī“); Formen unverändert | am_druck_pruefen |
| G-B1-L07-G1S | ok | 57 | 21 | eigenstaendig | voll | 1768: Abstand „nah“, Erklärung eigenständig neu strukturiert |  |
| G-B1-L07-G2F | ok | 55 | 44 | mittel | voll | 1768: Abstand „nah“, Erklärung eigenständig neu strukturiert |  |
| G-B1-L08-G1F | ok | 54 | 54 | mittel | – |  |  |
| G-B1-L08-G1S | ok | 34 | 34 | eigenstaendig | – |  |  |
| G-B1-L08-G2S | ok | 26 | 26 | eigenstaendig | – |  |  |
| G-B1-L08-G+F | ok | 55 | 30 | eigenstaendig | voll | 1768: Abstand „nah“, Erklärung eigenständig neu strukturiert |  |
| G-B1-L09-G1S | ok | 45 | 45 | mittel | – |  |  |
| G-B1-L09-G2S | ändern | 39 | 26 | eigenstaendig | ersetz | 1757/1758/1768: Wechselpräpositionen begrenzen, Sprachvergleich, Tabellenverweis gelöscht |  |
| G-B1-L10-G1F | ok | 47 | 47 | mittel | – |  |  |
| G-B1-L10-G2F | ändern | 35 | 31 | eigenstaendig | ersetz | 1766: Tabellenverweis (Formen stehen als Tabelle in formen) |  |
| G-B1-L10-G2S | ok | 36 | 36 | eigenstaendig | – |  |  |
| G-B1-L11-G1F | ok | 45 | 45 | mittel | – |  |  |
| G-B1-L11-G1S | ok | 47 | 47 | mittel | – |  |  |
| G-B1-L11-G+F | ok | 51 | 51 | mittel | – |  |  |
| G-B1-L11-G2F | ok | 35 | 35 | eigenstaendig | – |  |  |
| G-B1-L12-G1S | ändern | 58 | 42 | mittel | voll | 1766 („beginnt immer“) + nah-Neustrukturierung |  |
| G-B1-L12-G1F | ok | 34 | 34 | eigenstaendig | – |  |  |
| G-B1-L12-G2F | ändern | 29 | 30 | eigenstaendig | ersetz | 1766: Tabelle fehlt |  |
| G-B1-L12-G+S | ok | 33 | 33 | eigenstaendig | – |  |  |
| G-B1-L14-G1F | ok | 51 | 51 | mittel | – |  |  |
| G-B1-L14-G2S | ok | 56 | 43 | mittel | voll | 1768: Abstand „nah“, Erklärung eigenständig neu strukturiert |  |
| G-B1-L14-G2F | ändern | 62 | 42 | mittel | voll | 1758/1768: Layoutnotiz „Absatzzählung“ gestrichen + nah-Neustrukturierung |  |
| G-B1-L15-G1F | ok | 56 | 48 | mittel | voll | 1768: Abstand „nah“, Erklärung eigenständig neu strukturiert |  |
| G-B1-L15-G2F | ok | 57 | 51 | mittel | voll | 1768: Abstand „nah“, Erklärung eigenständig neu strukturiert |  |
| G-B1-L16-G1F | ok | 31 | 31 | eigenstaendig | – |  |  |
| G-B1-L16-G1S | ändern | 50 | 48 | mittel | ersetz | 1766: „stets“ zu absolut |  |
| G-B1-L16-G2F | ändern | 67 | 48 | mittel | voll | 1766: Gleichung verwechselt Infinitiv und Tempus + nah-Neustrukturierung |  |
| G-B1-L17-G1S | ändern | 46 | 46 | mittel | – |  | zu_lang_teilen |
| G-B1-L17-G2S | ok | 51 | 51 | mittel | – |  |  |
| G-B1-L18-G1F | ok | 48 | 48 | mittel | – |  |  |
| G-B1-L18-G1S | ok | 58 | 20 | eigenstaendig | voll | 1768: Abstand „nah“, Erklärung eigenständig neu strukturiert |  |
| G-B1-L18-G2S | ok | 62 | 52 | mittel | voll | 1768: Abstand „nah“, Erklärung eigenständig neu strukturiert |  |
| G-B1-L19-G1F | ändern | 42 | 42 | mittel | – |  | zu_lang_teilen |
| G-B1-L19-G2F | ändern | 39 | 37 | eigenstaendig | ersetz | 1766: Hunderter |  |
| G-B1-L20-G1F | ok | 49 | 49 | mittel | – |  |  |
| G-B1-L20-G1S | ändern | 53 | 53 | mittel | – |  | zu_lang_teilen |
| G-B1-L20-G2F | ok | 47 | 44 | mittel | ersetz | 1758: präziser und verständlicher |  |
| G-B1-L20-G2S | ändern | 58 | 37 | eigenstaendig | voll | 1766: kein allgemeiner s-Test + nah-Neustrukturierung |  |
| G-B1-L20-G3S | ok | 37 | 37 | eigenstaendig | – |  |  |
| G-B1-L21-G1F | ok | 60 | 24 | eigenstaendig | voll | 1768: Abstand „nah“, Erklärung eigenständig neu strukturiert |  |
| G-B1-L21-G2F | ok | 48 | 48 | mittel | – |  |  |
| G-B1-L21-G3S | ok | 36 | 36 | eigenstaendig | – |  |  |
| G-B1-L22-G1F | ok | 39 | 39 | eigenstaendig | – |  |  |
| G-B1-L22-G1S | ändern | 50 | 32 | eigenstaendig | ersetz | 1758/1768: Beispielsatz einblenden (Buchbeispiel aus buchbeispiele des Schritts), beide Formen übersetzt |  |
| G-B1-L22-G2S | ok | 41 | 41 | mittel | – |  |  |
| G-B1-L22-G3S | ok | 41 | 41 | mittel | – |  |  |
| G-B1-L23-G1F | ändern | 41 | 40 | mittel | ersetz | 1766: wie L04, „Kasten unten“ entfernt; Formen unverändert | zu_lang_teilen, am_druck_pruefen |
| G-B1-L23-G1S | ok | 47 | 47 | mittel | – |  |  |
| G-B1-L23-G2F | ok | 52 | 52 | mittel | – |  |  |
| G-B1-L23-G3S | ok | 47 | 47 | mittel | – |  |  |
| G-B1-L24-G1S | ändern | 45 | 41 | mittel | ersetz | 1766: Subjunktion hat kein Tempus, Subjektregel zu weit (Teilung in drei Karten bleibt offen) | zu_lang_teilen |
| G-B1-L24-G2F | ok | 35 | 35 | eigenstaendig | – |  |  |
| G-B1-L24-G2S | ändern | 47 | 39 | eigenstaendig | ersetz | 1758/1768: Beleg mit Übersetzung ergänzt (Buchbeispiel des Schritts), Einstiegssatz nach 1768 |  |
| G-B3-L51-G1F | ändern | 27 | 27 | eigenstaendig | – |  | zu_lang_teilen |
| G-B3-L51-G1S | ok | 34 | 34 | eigenstaendig | – |  |  |
| G-B3-L51-G2Fa | ändern | 41 | 41 | mittel | ersetz | 1758/1768: Klammer ohne Einstiegsbeispiel entfernt |  |
| G-B3-L51-G2Fb | ok | 30 | 30 | eigenstaendig | – |  |  |
| G-B3-L52-G1F | ändern | 44 | 44 | mittel | – |  | braucht_tabelle_oder_beispiel |
| G-B3-L52-G2S | ok | 42 | 42 | mittel | – |  |  |
| G-B3-L53-GS-F | ändern | 52 | 47 | mittel | ersetz | 1758/1768: PC ausgeschrieben, S/F aufgelöst |  |
| G-B3-L53-WHF | ok | 51 | 51 | mittel | – |  |  |
| G-B3-L53-WHS | ändern | 32 | 32 | eigenstaendig | – |  | zu_lang_teilen |
| G-B3-L54-G1F | ändern | 49 | 44 | mittel | ersetz | 1766: auch NcI |  |
| G-B3-L54-G1S | ok | 48 | 48 | mittel | – |  |  |
| G-B3-L54-G2F | ok | 44 | 44 | mittel | – |  |  |
| G-B3-L54-G3S | ändern | 48 | 47 | mittel | ersetz | 1768: Kontextkorrektur (Zeitfolge daneben anzeigen: App) | braucht_tabelle_oder_beispiel |
| G-B3-L55-G1F | ok | 38 | 38 | eigenstaendig | – |  |  |
| G-B3-L55-G1S | ok | 36 | 36 | eigenstaendig | – |  |  |
| G-B3-L55-G2S | ändern | 46 | 41 | mittel | ersetz | 1766: a/b ohne Beispiel |  |
| G-B3-L56-G1S | ok | 18 | 18 | eigenstaendig | – |  |  |
| G-B3-L56-G2S | ok | 41 | 41 | mittel | – |  |  |
| G-B3-L57-G1S | ok | 50 | 50 | mittel | – |  |  |
| G-B3-L57-G2S | ok | 36 | 36 | eigenstaendig | – |  |  |
| G-B3-L57-G2F | ok | 62 | 41 | mittel | voll | 1768: Abstand „nah“, Erklärung eigenständig neu strukturiert |  |
| G-B3-L58-G1F | ändern | 48 | 45 | mittel | ersetz | 1766: Konflikt mit L59 |  |
| G-B3-L58-G2F | ändern | 28 | 35 | eigenstaendig | voll | 1758/1768: als fünf Zeilen gesetzt, Satz aus 1768 |  |
| G-B3-L59-G1F | ok | 50 | 50 | mittel | – |  |  |
| G-B3-L59-G2F | ändern | 32 | 24 | eigenstaendig | ersetz | 1766: „immer“ |  |
| G-B3-L60-G1F | ok | 63 | 24 | eigenstaendig | voll | 1768: Abstand „nah“, Erklärung eigenständig neu strukturiert |  |
| G-B3-L60-G2S | ok | 37 | 37 | eigenstaendig | – |  |  |
| G-B3-L60-G2F | ok | 50 | 50 | mittel | – |  |  |
| G-B3-L61-WHS | ok | 33 | 41 | mittel | voll | 1758/1768: nach Kasus gegliedert, Liste statt Fließsatz (Beispiele zu den Ablativen fehlen in der Vorlage) | braucht_tabelle_oder_beispiel |
| G-B3-L61-G1S | ok | 44 | 44 | mittel | – |  |  |
| G-B3-L61-G2S | ok | 55 | 40 | mittel | voll | 1768: Abstand „nah“, Erklärung eigenständig neu strukturiert |  |
| G-B3-L62-WHF | ok | 65 | 25 | eigenstaendig | voll | 1768: Abstand „nah“, Erklärung eigenständig neu strukturiert |  |
| G-B3-L62-WHS | ok | 40 | 40 | mittel | – |  |  |
| G-B3-L62-GF | ok | 57 | 36 | eigenstaendig | voll | 1768: Abstand „nah“, Erklärung eigenständig neu strukturiert |  |
| G-B3-L62-GS | ok | 32 | 32 | eigenstaendig | – |  |  |
| G-B3-L63-G1S | ok | 33 | 33 | eigenstaendig | – |  |  |
| G-B3-L63-GESCHAFFT | ok | 39 | 38 | eigenstaendig | voll | 1758/1768: „für uns sammeln“, vier Einträge als Liste |  |
| G-B3-L63-G2S | ok | 34 | 34 | eigenstaendig | – |  |  |
| G-B3-L64-G1F | ok | 44 | 44 | mittel | – |  |  |
| G-B3-L64-G1S | ok | 31 | 31 | eigenstaendig | – |  |  |
| G-B3-L64-G2S | ok | 46 | 46 | mittel | – |  |  |
| G-B3-L65-G1F | ändern | 60 | 46 | mittel | voll | 1766: Perfektstamm ≠ Perfekt + nah-Neustrukturierung |  |
| G-B3-L65-G2S | ok | 38 | 38 | eigenstaendig | – |  |  |
| G-B3-L66-G1F | ok | 31 | 31 | eigenstaendig | – |  |  |
| G-B3-L66-G2S | ok | 40 | 40 | mittel | – |  |  |
| G-B3-L67-G1S | ok | 26 | 26 | eigenstaendig | – |  |  |
| G-B3-L67-G2S | ok | 42 | 42 | mittel | – |  |  |
| G-B3-L67-GESCHAFFT | ok | 60 | 31 | eigenstaendig | voll | 1758/1768: Liste statt Absatz + nah-Neustrukturierung |  |
| G-B3-L68-G1S | ok | 37 | 37 | eigenstaendig | – |  |  |
| G-B3-L68-G2S | ändern | 53 | 53 | mittel | – |  | zu_lang_teilen |

## B. Englisch (plan/englisch_v3.json)

Aufbau wie englisch_v2.json (meta + lemmata, Reihenfolge und alle v2-Felder unverändert), neu je Lemma: `englisch_v3` (gültiger Text), `stand`, `bruecke_en` (null, wo keine Brücke), bei Bedarf `bruecke_warnung`, `bruecke_entfernt` ({vorher, grund}), `falscher_freund`, `streitfall_f9` ({urteil_chatgpt, quelle_ls}), `hinweis_f9`, `quelle_f9`. Kopf: meta.hinweis = „Englisch ist Lernhilfe, kein Lösungsschlüssel.“, meta.stand_bedeutung, meta.zahlen_f7, meta.v2_stand/v2_status.

- `stand`: v2 unveraendert 992, F9 Helfer 51, F9 ChatGPT 229 (zusammen 1272).
- 101 Streitfälle: Entscheidung des Helfers (englisch_entscheidungen.json); bei den 17 von ChatGPT 1769 geänderten dessen Fassung (alle 101 stimmen mit 1769 überein: bestanden; 17 Änderungen übernommen: True). „F9 Helfer“ = Streitfall, Helfer-Entscheidung weicht von v2 ab und wurde von ChatGPT bestätigt; „v2 unveraendert“ bei Streitfällen = Entscheidung gleich v2.
- 212 Lemmata aus 1771-1774 (Buchabgleich): Vorschlag ChatGPT übernommen (alle abweichend von v2); eckige Zusätze aus 1771/1774 (curare „Zeile L63 trennen“, praemium, species) stehen als `hinweis_f9`, nicht im Englischtext. Die 1760-Stichprobenkorrekturen sind in diesen 212 enthalten (alle 10 ChatGPT-Fälle; beatus: laut 1760 keine Änderung). Wo 1760 und 1771-1774 abweichen, gilt 1771-1774:
  - L-auctoritas: 1760 „prestige/standing; influence“ → übernommen 1771-1774 „standing, prestige; influence“
  - L-praemium: 1760 „reward, wages; price/prize“ → übernommen 1771-1774 „reward, pay; prize“
  - L-discedere: 1760 „to part, go apart; go away, depart“ → übernommen 1771-1774 „to part, disperse; to depart“
  - L-noscere: 1760 „to get to know, recognize; (perf.) know“ → übernommen 1771-1774 „to get to know; to recognize; (perf.) to know“
  - L-temptare: 1760 „to try/attempt; attack; touch/test“ → übernommen 1771-1774 „to try; to attack; to feel, touch“
  - L-afferre: 1760 „to bring, carry to; report“ → übernommen 1771-1774 „to bring; to report“
- Brücken: nur nach Positivliste 1770 (83 Zeilen): 68 Brücken übernommen (33 davon mit `bruecke_warnung`), 15 mit „–“ weggelassen (alte Brücke und Grund in `bruecke_entfernt`), alle übrigen Lemmata `bruecke_en` = null. Falsche Freunde (`falscher_freund`: true) 14 – die Liste (occurrere, sollicitare, convincere, rapere, alter, conficere, cogere, familiaris, infestus, ambulare, princeps, deducere, angustiae, simulacrum) ist meine Auswahl nach dem Wortlaut der Warnungen in 1770; ChatGPT hat nicht selbst markiert. Wo 1759 und 1770 abweichen (porta „portcullis“, parere „repertoire“, opus est, consuescere), gilt 1770.
- Lemmata ohne englische Angabe: 0 (bestanden). IDs aus den ChatGPT-Listen nicht im Bestand: 101er-Liste 0, 212er-Liste 0, Brücken 0 (alle gefunden).
- Grenze (1760/1763/1777): Der Semikolon-Screen zeigt 289 Lemmata mit weniger englischen als deutschen Bedeutungsgruppen; ChatGPT hat davon nur die 212 + 101 einzeln abgeglichen. Englisch ist deshalb Lernhilfe, kein Lösungsschlüssel; vollständig geprüft ist die Basis nicht.

## C. Lemmata und Wörter (keine Kennung geändert oder gelöscht)

**C1 Homonyme.** Die 5 Paare ubi, post, ut, causa, quo sind nicht zusammengelegt: beide Lemmata tragen `gleiches_wort_wie` ([andere lemma_id]) und `verwendung` (kurzer Text nach 1775: ubi Ort/Zeit, post mit/ohne Akk., ut nach Modus, causa Nomen/causā nach Genitiv, quo Richtung/Zweck mit Komparativ). Die 7 anderen Paare (hic, parere, cum, ne, occidere, liber, latus): beide Lemmata tragen `homonym_getrennt_weil` (Grund aus 1775, mit Nennung des Partners; bei occidere der Hinweis, dass occīdī/occidī nur ohne Längenzeichen gleich sind). Die Liste homonym_entscheidungen in lemmata.json bleibt unverändert.

**C2 Kernwörter.** Neu ergänzt (Feld `kernwort_lemma_ids` in woerter.json, gespiegelt in lemmata.json → nicht_lemmatisiert sowie in `wendungen`/`wendungen_zuordnung` des Kernwort-Lemmas, Zuordnungsart wie bei der Wendung; Vermerk in `zuordnung_hinweis`): W-B2-L37-24 +evenire; W-B3-L64-10 +ut-2 (fieri bleibt); W-B3-L51-11 +cupido; W-B3-L67-15 und -16 +neque-nec; W-B3-L62-05 +dare; W-B1-L10-04 +afficere; W-B2-L36-19 +ducere; W-B3-L67-26 +latus-2; W-B2-L47-19 +afficere +honor; W-B2-L38-08 +deponere; W-B3-L56-16 und -17 +velle +nolle. Bei W-B3-L56-16/-17 ist utinam nur noch Querverweis (`querverweis_lemma_ids`; bei L-utinam `querverweis_wendungen` statt `wendungen`), weil es nicht im Text steht (1775). W-B1-L12-24: modus bleibt Kern, is nur als Notiz (`notiz_lemma_ids`: L-is, `notiz`), kein Abrufziel. W-B2-L47-19: zusätzlich `am_druck_pruefen`: „Kasus Caesarī/Caesarem“ und `keine_kasusaufgabe`: true (Quellzeile unverändert).

Die 10 Wendungen ohne Kernwort (1775: nūllō modō, ex eō tempore, rēs pūblica, negāre/auxilium, homō dē plēbe, diēs noctēsque, sub monte, terrā marīque, in summō templō, vel etiam): `kernwort_lemma_ids` standen in woerter.json schon (aus Feinarbeit 6) und stimmen mit 1775 überein; in lemmata.json fehlten sie (zuordnung „unklar“, leere Listen). Jetzt: Spiegel in nicht_lemmatisiert, Eintrag in `wendungen`/`wendungen_zuordnung` der Kernwort-Lemmata, zuordnung = „fachlich_zugeordnet“; die Einträge in `unklar` bleiben stehen mit Zusatzfeld `aufgeloest_f7`. Abweichung von 1775: bei ex eō tempore steht in woerter.json zusätzlich L-e-ex (Funktionswort, 1761: nur optional); ich habe es nicht gelöscht.

**C3 Sammelzeile W-B3-L63-12.** Das Schema erlaubt je Buchzeile nur ein `lemma_id` (hier L-curare). Neu: Feld `weitere_lemma_ids` = [L-dare, L-suscipere, L-tradere], `gemeinsamer_hinweis` = „mit Gerundivum im Akkusativ“ und `bedeutung_je_lemma` bei der Buchzeile (Quellzeile selbst – buch_latein, buch_deutsch, lemma_id, markierung usw. – Zeichen für Zeichen unverändert). In den Lemmata: L-curare behält seine frühere Bedeutung und bekommt für L63 nur „lassen“ (bedeutungen_gesamt, auftreten; der Quelltext der Klammerzeile steht dort im Unterfeld `quellzeile`); L-dare, L-suscipere und L-tradere bekommen ein Auftreten L63 (Bedeutung geben / auf sich nehmen / übergeben, gemeinsamer_hinweis, `quellzeile`) und `wiederholt_in` an der passenden Bedeutung; `verweise_sammeleintrag` dort neu formuliert. Abgeleitete Statistik angepasst: lemmata.zahlen.auftreten_verteilung (dare 3→4, suscipere und tradere 2→3 Auftreten) und zahlen.wendungen_zuordnung (unklar 10→0, fachlich_zugeordnet 43→53).

**C4 W-B3-L66-22**: Feld `ist_notiz_zu` = W-B3-L66-21 (woerter.json und nicht_lemmatisiert); Zeile und Kernwort L-quippe unverändert, nicht gelöscht.

## D. Prüfungen (Skript pruefen_f7.py)

| Prüfung | Ergebnis |
|---|---|
| Summen unverändert (1753 Buchzeilen, 1272 Lemmata, 205 Grammatikschritte, 496 Kann-Ziele, 67 Wortschatz-Ziele; zusätzlich 302 nicht_lemmatisiert) | bestanden: 1753 / 1272 / 205 / 496 / 67 |
| Kennungsmengen identisch zu Fassung 6 (woerter, lemmata, lernziele, nicht_lemmatisiert, unklar; auch Reihenfolge) | bestanden |
| Feld-Diff: außerhalb der erlaubten Felder/Einträge nichts geändert | bestanden (Abweichungen: 0) |
| Regeltexte: Längen-/Kürzezeichen-Wortstücke alt ⊂ neu | bestanden |
| Regeltexte: regel_alt = Fassung-6-Text; B1 L13 und Band 2 unverändert; regel_stand überall gesetzt | bestanden |
| Regeltexte: 20 „nah“-Texte nach Neufassung unter 55 (Maß 1768) | bestanden (Höchstwert aller 125: 54) |
| Englisch: kein Lemma ohne englische Angabe | bestanden |
| Englisch: alle lemma_ids der ChatGPT-Listen im Bestand gefunden (101 + 212 + 83) | bestanden |
| Englisch: gleiche Lemma-Reihenfolge wie v2 und lemmata.json; Brücken nur Positivliste | bestanden |
| curare-Regressionstest (1776) | bestanden |
| Wendungen: woerter.json = nicht_lemmatisiert = Lemma-wendungen konsistent; keine Wendung ohne Kernwort | bestanden |
| Homonyme: 10 + 14 Lemmata mit Zusatzfeld, gleiches_wort_wie symmetrisch, alle 24 Lemmata noch vorhanden | bestanden |

### Feld-Diff Fassung 6 → 7 (geänderte Einträge je Datei und Feld)

| Datei | geänderte Einträge | Felder (Anzahl Einträge) |
|---|---|---|
| lernziele | 125 | regel 125, regel_abstand 125, regel_abstand_wert 125, regel_alt 125, regel_offen 125, regel_offen_hinweis 14, regel_stand 125 |
| woerter | 16 | am_druck_pruefen 1, bedeutung_je_lemma 1, gemeinsamer_hinweis 1, ist_notiz_zu 1, keine_kasusaufgabe 1, kernwort_lemma_ids 13, notiz 1, notiz_lemma_ids 1, querverweis_lemma_ids 2, weitere_lemma_ids 1 |
| lemmata.lemmata | 59 | auftreten 4, bedeutungen_gesamt 4, begruendung 1, gleiches_wort_wie 10, homonym_getrennt_weil 14, querverweis_wendungen 1, verweise_sammeleintrag 3, verwendung 10, wendungen 34, wendungen_zuordnung 34 |
| lemmata.nicht_lemmatisiert | 25 | am_druck_pruefen 1, ist_notiz_zu 1, keine_kasusaufgabe 1, kernwort_lemma_ids 23, notiz 1, notiz_lemma_ids 1, querverweis_lemma_ids 2, zuordnung 10, zuordnung_hinweis 23 |
| lemmata.unklar | 10 | aufgeloest_f7 10 |
| lemmata.json Kopfteil | – | nur zahlen: auftreten_verteilung, wendungen_zuordnung |
| englisch_v3.json | 1272 Lemmata mit neuen Feldern; Text geändert bei 280 |  englisch_v3, stand, bruecke_en (+ Zusatzfelder) |

### curare-Regressionstest

- Quellzeile W-B3-L63-12 (buch_latein, buch_deutsch, lemma_id, seite, pos_im_buch, markierung, formangaben) Zeichen für Zeichen unverändert: bestanden.
- L-curare: bedeutungen_gesamt = ['sich kümmern (um), sorgen (für); pflegen', 'lassen']; frühere Bedeutung erhalten, L63 „lassen“; „geben“, „auf sich nehmen“, „übergeben“ stehen weder in bedeutungen_gesamt noch in buch_deutsch der Auftreten (nur im Unterfeld `quellzeile` als Quellzitat): bestanden. Englisch „to look after, nurse; (+ gerundive) to have sth. done“ ohne give/hand over/undertake: bestanden.
- L-dare / L-suscipere / L-tradere: Auftreten L63 mit eigener Bedeutung und Hinweis „mit Gerundivum im Akkusativ“: bestanden / bestanden / bestanden (Auftreten gesamt 4 / 3 / 3).

## E. ChatGPT-Korrekturen, die nicht (vollständig) umgesetzt wurden

- **1758/1764/1766** – Zu lange Regelkarten teilen: B1 L24 G1 S (drei Karten Satzbau/Zeiten/Sinnrichtungen), L19 G1 F, L17 G1 S, L01 G2 F, L23 G1 F, L04 G2 F, B3 L68 G2 S, B3 L53 WHS, B1 L20 G1 S, B3 L51 G1 F → absichtlich offen (Auftrag): regel_offen „zu_lang_teilen“; Text nur dort geändert, wo 1766 Sachfehler nennt (L24 G1 S, L23 G1 F, L04 G2 F)
- **1758/1768** – B3 L52 G1 F: Sternchenwörter (māgnopere, valdē, paulum) – eigene Steigerungstabelle einbetten und die drei Adverbien ihren Grundformen zuordnen, sonst Sternchenhinweis entfernen → offen: „braucht_tabelle_oder_beispiel“; Zuordnung zu Grundformen nicht geraten
- **1758/1768** – B3 L61 WHS: Beispiele zu den Ablativfunktionen (als aufklappbare Wiederholung mit je einem Beispiel) → nur nach Kasus gegliedert; keine Beispiele erfunden; offen: „braucht_tabelle_oder_beispiel“
- **1768** – B3 L54 G3 S: Zeitfolge (Consecutio temporum) daneben anzeigen → Kontextsatz geändert; Anzeige der Tabelle ist App-Sache; offen: „braucht_tabelle_oder_beispiel“
- **1766** – B1 L04 G2 F und B1 L23 G1 F: „alle Bezeichnungen mit ī korrigieren“ (cupĕre/capere gehören zur kons. Konjugation mit kurzem i) → nicht geändert (Auftrag: Formen/Bezeichnung nicht ändern); am_druck_pruefen; Erklärsatz nennt kurzes i
- **1766** – B1 L07 G1 F: kein „zweifaches langes ī“ → Formen fīli-us, fīli-ī unverändert; Erklärsatz nach 1766 gefasst; am_druck_pruefen
- **1768** – B3 L51 G1 F und die in 1768 mit „ändern“ markierten langen Karten (B1 L17 G1 S, L19 G1 F, L20 G1 S, L01 G2 F, B3 L53 WHS, B3 L68 G2 S): 1768 nennt keinen konkreten Ersatz außer dem Teilen → Text unverändert, nur Markierung zu_lang_teilen
- **1766** – Annahme: Tabellen-, Seiten- und Kastenverweise („siehe Tabelle“, S.xxx, Kasten, T3.x) entfernen, wenn Formen/Beispiele nicht direkt an der Karte mitgeliefert werden → nicht pauschal gestrichen (Formen stehen im Feld formen der Schritte); 26 Regeltexte enthalten noch solche Verweise, die App muss die Daten mitzeigen
- **1775** – B1 L22-18: Normalform nūllō modō, Quellschreibung (nūllo modō) separat → nicht umgesetzt (kein Feld dafür vorgesehen); Quellzeile unverändert
- **1775** – Rolle des Kernworts in Klammern (evenire „Prädikat“, ut-2 „Inhaltssatz“, cupido „Ablativ“, neque-nec „Negation“, dare „feste Verbindung“, latus-2 „latere, Seite“, ducere „heiraten nur als Wendung“) → nicht gespeichert (Schema kennt keine Rolle je Kernwort); Kernwort selbst ist verknüpft
- **1775/1761** – Keine automatische Freischaltung späterer Lemmata durch Rückverknüpfungen; Funktionswörter (ex, de, in) nur dann als Kernwort, wenn die App Präpositionen trainiert → App-Regel, nicht Daten; L-e-ex bei W-B1-L22-21 bleibt wie in Fassung 6
- **1777** – Bedeutungen an Konstruktion, Numerus und Einführungslektion binden; Migrationstest alter IDs und Lernstände → Datenmodell-/App-Aufgabe; keine IDs geändert
- **1760/1763/1777** – 289 heuristisch markierte Englisch-Zeilen einzeln gegen ein Wörterbuch belegen → nur die 212 + 101 von ChatGPT genannten Lemmata geändert; Rest bleibt „v2 unveraendert“ (Englisch = Lernhilfe)
- **1760** – L-beatus: laut 1760 keine Änderung nötig (Helfervorschlag „happy, blessed“ nicht übernommen) → bewusst nicht geändert
- **1757** – Karten wirken pädagogisch nicht neu strukturiert („Merke“, „Geschafft“, parallele Listen) → nur Hinweis; nicht änderbar ohne Fachredaktion

Mit Einschränkung gelöst (bitte gegenlesen): B1 L22 G1 S und B1 L24 G2 S – Buchbeispiel samt Übersetzung aus dem Feld `buchbeispiele` des Schritts in den Regeltext eingefügt (1758: „Beleg mit Übersetzung ergänzen“); die Übersetzung stammt aus dem Bestand, nicht von mir. B1 L24 G2 S: Satz „Erst wird Amulius davon gehört haben (audīverit), dann wird er handeln (aget)“ nach 1768.

Superseded (kein Fehler): 1759 vs. 1769/1770 (porta „portcullis“, parere „repertoire“, opus est „operate“, consuescere); 1760 vs. 1771-1774 (6 Lemmata, siehe B); 1761 (5 Paare zusammenlegen) vs. Projektleiter-Entscheidung (nicht zusammenlegen); 1762 (dare nur bei eigenem Beleg verknüpfen) vs. 1776 (dare ebenfalls verknüpfen).

