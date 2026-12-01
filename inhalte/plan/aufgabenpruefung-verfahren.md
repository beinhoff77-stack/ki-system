# Aufgabenprüfung – Verfahren (Werkstatt 1295/1297)

Stand 01.12. Grundlage für die umgestellte Aufgabenprüfung. Die Werkzeuge lesen nur; keines ändert Aufgaben, App-Code oder die Datenbank.

## Ablauf in Schritten

1. **Register erzeugen** – `python3 -I tools/aufgaben_register.py --schreiben`
   Eine Zeile je Aufgabe (zurzeit 29 782) mit stabilem Schlüssel, Versions-Hash, Vorlage, Pool, Stufe, Typ, Antwortform, Freigabe laut Datei,
   Klasse je Schulart. Danach `--pruefen-zusammenfassung` = 0 (die Zusammenfassung im Repo ist aktuell).
2. **Mit der Datenbank abgleichen** (Projektleiter) – `tools/aufgaben_register_abgleich.sql` ausführen (nur SELECT):
   Abfrage 1 als CSV an `--abgleich-themen DATEI.csv` (je Thema Zahl und Hash-Summe gleich/verschieden),
   für abweichende Themen Abfrage 2 (Filter in der letzten Zeile) als CSV an `--abgleich DATEI.csv` (welche Aufgabe nur im Register / nur in der Datenbank).
   Erst wenn ein Thema gleich ist, gelten Prüfergebnisse aus den Dateien auch für die App.
   **In Stücken** (SQL nur als Text bis 4 kB, Ergebnis begrenzt): `tools/aufgaben_register_abgleich_kurz.sql`. Abfrage 1 liefert eine kurze
   JSON-Zeile je Thema (`{"t","n","f","s"}`, s = erste 16 Zeichen der Hash-Summe); alle Zeilen in eine Datei unter `/home/claude/arbeit/`
   (z. B. `abgleich-themen.jsonl`, eine JSON-Zeile je Ergebniszeile) und `--abgleich-themen DATEI`. Abfrage 2 je abweichendem Thema seitenweise
   (`where t = '…'`, `offset 0, 400, 800 …` bis leer); ALLE Seiten eines Themas in dieselbe Datei, dann `--abgleich DATEI` (vergleicht nur die
   Themen, die in der Datei stehen; Hash über die ersten 12 Zeichen).
   **Im Server** (ohne Ergebnis-Mengen im Kontext): `python3 -I tools/aufgaben_register.py --hashdatei` schreibt
   `inhalte/aufgabenpruefung/register-hashes.txt` (je Aufgabe Hash 12, Thema, Quelle, Frage-Hash 12; keine Inhalte). Datei per `net.http_get`
   (raw.githubusercontent, Zweig lernen-app) holen, die id der Antwort in die letzte Zeile von `tools/aufgaben_register_abgleich_server.sql`
   setzen, Ergebniszeile in eine Datei legen und `--server-ergebnis DATEI` lesen; ids je Thema mit `tools/aufgaben_register_abgleich_server_ids.sql`.
   **Live-Freigabe je Datenbank-Zeile** (Korrektur 1304): `tools/aufgaben_register_freigabe.sql` (Hash-Datei wie oben in
   `net._http_response`; letzte Zeile: id, Arten, offset, Zeilen je Seite). Zurück kommen nur Abweichungen vom Normalfall „genau eine
   freigegebene Entsprechung“: m (gesperrt/mehrfach), v (Inhalt unter anderer Lernkarte/Pool), f (fehlt live), d (reine Datenbank-Zeile, getrennt).
   Seiten (Arten 'mvf' vollständig, 'd' nach Bedarf) als Dateien in ein Verzeichnis, dann `--freigabe VERZEICHNIS` →
   `inhalte/aufgabenpruefung/freigabe-stand.json`. Regel: aktiv, wenn mindestens eine passende Live-Zeile frei ist; gesperrt, wenn alle passenden
   gesperrt sind; fehlt; unbekannt (gemeldet, nie still ausgelassen). Technikprüfung, Kinderansicht (`--thema`) und Kennzahlen lassen live
   Gesperrtes aus und nennen die Zahl (`--mit-gesperrten` schaltet das ab). Neue Berichtigung: `--paket-pruefen vorschlag.json` nennt Vorgänger,
   die live nicht aktiv sind. NICHT gefiltert: Lesungen (Prüfstand) und Zweitlauf/Rücknahme der Pakete.
   Inhalt einzelner Zeilen: `tools/aufgaben_register_inhalt_ids.sql`, gelesen mit `--db-inhalt DATEI`.
3. **Technikprüfung** – `python3 -I tools/aufgaben_technik.py --schreiben` (alle Aufgaben, etwa 30 s).
   FEHLER sind maschinell sicher; LESEFALL und HINWEIS gehen an einen Leser (Schritt 4).
4. **Kinderansicht** – `node tools/kinderansicht.cjs --thema T [--je-vorlage] [--fotos]` oder `--liste schluessel.txt`
   (Browser wie die Tests: `PW_TEST_EXECUTABLE=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome`).
   Ergebnis `blind.jsonl`: genau das, was das Kind sieht – ohne Lösung. Lesefälle der Technikprüfung (T4, T6) werden **an dieser Ansicht**
   entschieden, nicht an der Inhaltsdatei (Lehre aus dem Fehlalarm „Hinweis ↔ Schablone“ in funktionen.linear: die App zeigt dort ein
   Termfeld und keinen Feldhinweis).
5. **Blindlösung** – ein zweiter Leser bekommt nur `blind.jsonl` (und die Lernkarte), löst, nennt Antwort, unbekannte Wörter, zweite Lesarten.
   Danach `python3 -I tools/aufgaben_register.py --soll-blatt blind.jsonl > soll.jsonl` legt Soll, Tipp, Lösungsweg, Rechnung und Grafikwerte daneben.
6. **Lesungen übernehmen** – `python3 -I tools/aufgaben_register.py --lesungen-importieren` liest `inhalte/aufgabenpruefung/lesung/*.json`
   (idempotent) und schreibt je gelesener Aufgabe einen Eintrag der Prüfart kinderansicht (abdeckung „einzeln“), je Geschwister einen mit
   abdeckung „vorlage“ (vorlage_von). Hash = Inhalt im Stand der Lesung (stand_commit). Ergebnis: ok → ok; grenzfall und mangel → mangel (normal);
   mangel + kritisch → fehler (kritisch, nicht bestätigt). Gemeldet und nicht übernommen: Schlüssel, die nicht im Register stehen, und Etappe
   (bei Gelesenen auch Pool), die nicht zum Register passt; nur gemeldet: Zitate im Beleg, die nicht wörtlich in der Aufgabe stehen.
7. **Prüfstand fortschreiben** – je geprüfte Aufgabe eine Zeile:
   `python3 -I tools/aufgaben_register.py --eintragen SCHLÜSSEL PRÜFART ERGEBNIS [--schwere kritisch|normal] [--bestaetigt] [--pruefer NAME] [--beleg TEXT]`
   (Prüfart technik | kinderansicht | blindloesung | gegenpruefung; Ergebnis ok | mangel | fehler | behoben). Der Eintrag trägt den aktuellen
   Hash: ändert sich die Aufgabe, gilt sie für diese Prüfart wieder als ungeprüft.
8. **Kennzahlen** – `python3 -I tools/aufgaben_kennzahlen.py --schreiben`; vor einer Sperrung
   `--sperren liste.txt` („was wäre, wenn“: welche Etappen würden unvollständig).

## Dateien

| Datei | Inhalt | im Repo |
|---|---|---|
| `tools/aufgaben_register.py` | Register, Hash, Abgleich, Export für die Kinderansicht, Soll-Blatt, Prüfstand-Eintrag | ja |
| `tools/aufgaben_register_abgleich.sql` | zwei SELECT-Abfragen für die Datenbank (Hash in derselben Normalform) | ja |
| `tools/aufgaben_register_abgleich_kurz.sql` | dieselben Abfragen in Stücken (< 4 kB, JSON-Zeilen, seitenweise) | ja |
| `inhalte/aufgabenpruefung/lesung/*.json` | Lesungen an der Kinderansicht (Quelle für den Prüfstand) | ja |
| `tools/aufgaben_technik.py` | Technikprüfung (Regeln T1–T6, ruft die bestehenden Prüfer auf) | ja |
| `tools/kinderansicht.cjs` | Kinderansicht mit dem echten Render-Code (`lernAufgabe` in `lernen.js`) | ja |
| `tools/aufgaben_kennzahlen.py` | Kennzahlen je Thema, „was wäre, wenn“ | ja |
| `inhalte/aufgabenpruefung/register-themen.json` | je Thema: Zahl je Quelle/Pool/Freigabe, Hash-Summe | ja |
| `inhalte/aufgabenpruefung/pruefstand.jsonl` | Prüfstand je Aufgabe (nur anhängen) | ja |
| `inhalte/aufgabenpruefung/technik-lauf.md` | letzter Lauf der Technikprüfung: Zahlen je Regel, T2 und T3 vollständig, T5_TERM nach Schablone | ja |
| `inhalte/aufgabenpruefung/kennzahlen.md` | letzte Kennzahlen | ja |
| `inhalte/aufgabenpruefung/erzeugt/` | `register.jsonl`/`.csv` (≈ 20 MB), `technik.jsonl`, `kinderansicht/` | nein (.gitignore, erzeugbar) |
| Tests | `tools/tests/aufgaben_register_test.py` (mit lokalem Postgres), `aufgaben_technik_test.py`, `aufgaben_kennzahlen_test.py`, `kinderansicht_test.cjs` (`node --test`) | ja |

**Erfasste Quellen:** inhalte/themen (Bestand), mathe-profi/rollend-* und fachwoerter (Vorrat), vtest-* oberste Ebene (Verstehen in Tests),
bestand-berichtigung-* (alle; Vorgänger und „nur sperren“ bekommen „nein_ersetzt“), expeditionen, und Paket-Fassungen: Aufgaben, die in einem
Einspiel-Paket (`tools/tests/aus/*einspielen*.sql`, `vtest_w1_austausch.sql`) stehen, aber in keiner Quelldatei mehr (`P:<Paket>:<Kennung>`,
z. B. die zwölf Welle-1-Fassungen vor dem Austausch). **Nicht erfasst:** vtest-*/vorrat-folgerunde (beiseitegelegt),
vtest-1a/auswahl-welle2 (keine Aufgaben), schritt1/*.neu.json und aufgaben-auftrag1–3.json (Entwürfe, nicht eingespielt),
berichtigung-einkleidung (Textersetzungen ohne eigene Zeile), Generatoren und HTML-Blätter.

**Schlüssel:** `T:<thema>#<Index in aufgaben[], 0-basiert>` (wie die Lesprüfungen und die Berichtigungen), `R:<Kennung>` (rollend, Fachwörter),
`V:<Kennung>` (vtest), `B:<BB-Kennung>` (Berichtigung; Feld kennung = endgültige Kennung), `X:<Expedition>:<Teil>`.
Der Themen-Schlüssel bleibt stabil, solange Themen-Dateien nur hinten ergänzt werden (bisher so gehandhabt; Berichtigungen ändern sie nicht).

**Hash (Normalform):** md5 über `frage::text ␟ antworten::text ␟ loesung::text ␟ tipp ␟ loesungsweg` (␟ = U+001F, fehlend = leer);
`jsonb::text` ist die Postgres-Textform (Schlüssel nach Länge, dann bytweise; „, “ und „: “; Umlaute wörtlich; Zahlen wie numeric, −0.0 → 0.0).
Python bildet sie nach; der Test spielt alle Aufgaben in ein lokales Postgres und vergleicht jeden Hash und jede Summe.

## Kennzahlen

1. **Geprüft / auswählbar** je Pool und Prüfart (Kinderansicht gesamt und davon einzeln gelesen; der Rest ist über die gelesene Vorlage abgedeckt). Auswählbar = Freigabe „ja“ (Verstehens-Modus: auch vtest, ohne die ersetzte alte Test-Aufgabe),
   nicht gesperrt. Technik = keine FEHLER-Meldung; Kinderansicht und Blindlösung = Prüfstand-Eintrag ok/mangel (nicht kritisch) auf den aktuellen Hash.
2. **Offene bestätigte kritische Fehler**, daneben kritische Befunde der Leser (unbestätigt) (Prüfstand: fehler + kritisch + bestätigt, ohne späteres „behoben“); daneben die maschinell sicheren
   Technik-FEHLER (unbestätigt).
3. **Etappen mit vollständigem Vorrat / alle Etappen**: ≥ 6 zählende Übungen mit ≥ 2 Typen (und, wenn die Etappe Stufe 3 hat, ≥ 1 davon),
   je ≥ 1 Test, Korrektur, Sicherung – jeweils auswählbar und ohne offenen kritischen Fehler. Dieselbe Rechnung mit Sperrliste.

## Was maschinell sicher ist – und was Lesefall bleibt

| sicher (FEHLER) | Lesefall (Leser an der Kinderansicht entscheidet) |
|---|---|
| Sollindex außerhalb, Lücken ≠ Sollwerte, doppelte Optionen (T1) | Verweis auf Abbildung/Tabelle/Graph ohne Grafik (T4) – Wörter, kein Verständnis |
| Zahlenaussagen: nicht genau eine wahre Option, nur wenn alle Optionen vollständig verstanden sind und die Frage sicher nach der Wahrheit fragt (T2) | Hinweis/Tipp enthält Soll oder Wortlaut der richtigen Option (T6) – kann gewollt sein; „sichtbar“ sagt, ob das Kind ihn überhaupt sieht |
| Toleranz bei Grenze/Rundungsrichtung (T3); Soll mit exaktem π, mit 3,14 außerhalb der Toleranz und kein Hinweis auf die π-Taste im Text (T7_PI) | Soll mit vielen Nachkommastellen ohne Toleranz (T5_STELLEN); π-Abweichung, obwohl der Text die π-Taste verlangt (T7_PI_TASTE) |
| Lücken-Soll keine ganze Zahl; Text-Soll mit Leerraum; Term-Eingabe mit dem echten Lese-Code der App nicht lesbar (T5) | Meldungen von pruefen-aufgabentexte (R1, R2), vorrat_pruefen (i–iv), vtest_pruefen-Hinweise |
| Fehler von inhalt_pruefen und vtest_pruefen | Verständlichkeit, zweite Lesart, Sachlage, Fachwörter – nur Blindlösung |

Grenzen: T2 entscheidet nur reine Zahlenaussagen (Vergleiche, Gleichungen, Teilbarkeit, Primzahl, gerade/ungerade); Fragen nach der passenden
Rechnung („Welche Rechnung ist richtig?“) gelten als nicht entscheidbar. T5 stützt sich auf `lernen.js` und die Bewertung in den Migrationen
(`schule.antwort_bewerten`: Lücken nur ganze Zahlen) – weicht die Datenbank davon ab, zeigt das der Abgleich nicht; dann die Funktion live lesen.
Die Kinderansicht zeigt die Bordkarte allein (ohne Lernkarte, ohne Tastenfeld unten); im Test mischt die App die Optionen, die Ansicht zeigt
Dateireihenfolge.
