# Einstellungsseite: Vorschlag für den Server (nur Text, nichts gebaut)

Stand: überarbeitet laut Gegenprüfung 1403. Form wie `schule_cockpit_besprochen` (`20261222_cockpit_s2.sql`): ein Eintrag in der Aufrufliste von `supabase/functions/lernen-api/index.ts`, dahinter `api.schule_*(text schluessel, jsonb daten)` und eine interne Funktion `schule.*`.

## Sicherheit
- Nur berechtigte Leiter dürfen lesen und ändern, und zwar solche, die für **alle** betroffenen Kinder zuständig sind (die Werte gelten für alle Kinder gemeinsam). Wer nur für ein Kind zuständig ist, wird abgelehnt.
- Enge Aufrufe: nur die zwei unten. Funktionen `security definer` mit festem `search_path`; Tabellen mit RLS und ohne Rechte für anon/authenticated. Kein direktes Schreibrecht des Clients auf `schule.regel`, Katalog oder Protokoll.
- Keine Zugangsschlüssel in Antworten, Protokoll oder Fehlertexten.

## Zwei Aufrufe
1. **`schule_einstellungen_lesen {}`**: Katalog (Gruppe, Titel, Erklärung, Typ, `json_typ`, min, max, Schritt, Standard, wirkt ab, Risiko, Abhängigkeiten, **Stufe**, Block), geltende Werte, je Wert **Revision** und „geändert am“, Verlauf (neueste zuerst). Nur `einstellbar = ja` und die sichtbar gesperrten; innere, technische und „später“-Regeln nur als Zahlen.
2. **`schule_einstellungen_setzen {aenderungen:[{schluessel, wert, revision}], anfrage_id, bestaetigt?}`** ändert einen Schlüssel **oder mehrere abhängige Werte in einem Aufruf** (z. B. die drei Runden-Werte, Nachprüfung Anzahl/richtig, Advent Nachholen/Sichtbar).
   - **Zielzustand:** Unter einer gemeinsamen Sperre (Transaktionssperre über alle betroffenen Schlüssel, in fester Reihenfolge) wird der Zustand geprüft, der nach der Änderung gelten würde (neue Werte plus unveränderte Partner), nicht Wert für Wert. Alles oder nichts.
   - **Typ und Bereich** streng nach Katalog: `wdh_nur_selbst` ist ein JSON-Boolean (keine Zahl); bei `landung_sauber_lerntage_max` ist JSON `null` ein gültiger Wert (kein Limit), ein fehlendes Feld ist ein Fehler; Daten der Saison nur im erlaubten Fenster, nach Saisonbeginn nur verlängerbar; gesperrte Schlüssel (`stufe3_nicht_schwer_an`, `advent_start`) und Schlüssel höherer, noch nicht freigegebener Stufe werden abgelehnt.
   - **Revision je Regel** (Zähler in `schule.regel_katalog` oder neben dem Wert): stimmt sie nicht, Antwort „Stand veraltet“ mit dem aktuellen Wert. Das schützt auch gegen A→B→A (gleicher Wert, andere Revision), was ein reiner Wertvergleich nicht merkt.
   - **Idempotenz:** `anfrage_id` (8–100 Zeichen). Dieselbe Nummer mit **gleichem Inhalt** liefert die ursprüngliche Antwort und ändert nichts (trägt „Nochmal senden“ bei ungewissem Ausgang). Dieselbe Nummer mit **anderem Inhalt** wird abgelehnt.
   - **Hohes Risiko:** Der Server verlangt `bestaetigt: true` **und** die passende Revision; die Rückfrage selbst macht die Maske, der Server sichert nur ab, dass sie nicht umgangen wird.
   - **Eine Transaktion:** Wertänderung, neue Revision und Protokollzeilen entstehen gemeinsam oder gar nicht.
   - **Protokoll** (`schule.regel_protokoll`): wer, Serverzeit, Anfrage- und Gruppennummer, Schlüssel, alter und neuer Wert (mit Typ), alte und neue Revision, „wirkt ab“, Bestätigung bei hohem Risiko. Unique (Schlüssel, Anfrage-Nr.). Keine Zugangsschlüssel.

## Wo der Katalog liegt
Datenbank, nicht App: Tabelle `schule.regel_katalog` neben `schule.regel`, befüllt aus `inhalte/plan/einstellungen-katalog.json` (erzeugt von `tools/einstellungen_katalog.py`). Server und Maske lesen dieselben Grenzen; `schule.wd_regel` und die bestehenden Leser bleiben unverändert. Das Einspielpaket prüft, dass jeder Katalog-Schlüssel in `schule.regel` existiert. Achtung `cockpit_lerntage`: Standard laut Entscheidung 20, der SQL-Rückfall im Code steht noch auf 10 und muss mit dem Paket angeglichen werden.

## Was Stufe 3 vorher braucht
- **Nachprüfung** (Anzahl, richtig, Lerntage, je Lerntag): Kriterien und Frist müssen **je Besprechung gespeichert** sein (zum Zeitpunkt der Ausgabe), sonst würde eine Änderung bereits ausgegebene Nachprüfungen rückwirkend verändern oder überfällig machen. Erst danach freigeben; „überfällig“ nur bei MEHR als der Frist.
- **Advent:** Saisonregeln (Start fest 01.12.2026, Nachholen bis, sichtbar bis, Tausch, Maximum je Tag) müssen als Saison-Regeln mit Prüfung Start+23 ≤ Nachholende ≤ Start+60 und Nachholende ≤ Sichtende im Server liegen; Senkung von `max_pro_tag` wirkt frühestens am nächsten lokalen Tag.

## Offene Fragen
- Wo liegt die Revision: Spalte in `schule.regel` oder im Katalog?
- Aufbewahrung des Protokolls (Vorschlag: unbegrenzt, wenige Zeilen).
- Vier Schlüssel ohne Fundort im Repo (`leitplanke`, `nachtest_folgerunden`, `schwelle_gesichert`, `schwelle_rueckreise`): nach Durchsicht der Datenbank entscheiden.
