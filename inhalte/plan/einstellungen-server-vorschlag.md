# Einstellungsseite: Vorschlag für den Server (nur Text, nichts gebaut)

Form wie `schule_cockpit_besprochen` (`20261222_cockpit_s2.sql`): ein Eintrag in der Aufrufliste von `supabase/functions/lernen-api/index.ts`, dahinter `api.schule_...(text schluessel, jsonb daten)` und eine interne Funktion `schule.*`; Rechte nur über den Elternschlüssel (`schule.ist_lern` verneint), kein Zugriff für anon/authenticated auf die Tabellen, RLS an.

## Zwei Aufrufe
1. **`schule_einstellungen_lesen {}`** liefert in einer Antwort: den Katalog (je Schlüssel: Gruppe, Untergruppe, Titel, Erklärung, Typ, min, max, Schritt, Einheit, Standard, wirkt ab, Risiko, Abhängigkeiten mit Art hart/weich, Status), die geltenden Werte aus `schule.regel`, je Wert „geändert am“ und den Verlauf (die letzten n Einträge des Änderungsprotokolls, neueste zuerst). Nur Schlüssel mit `einstellbar = ja` werden geliefert; innere, technische und „später“-Regeln erscheinen nur als Zahlen (`innere`, `spaeter`).
2. **`schule_einstellung_setzen {schluessel, wert, alt, anfrage_id}`** ändert genau einen Schlüssel:
   - `alt` ist die Bedingung: stimmt der aktuelle Wert nicht, Antwort „Stand veraltet“ mit dem aktuellen Wert (kein Überschreiben fremder Änderungen, z. B. aus zwei offenen Fenstern).
   - `anfrage_id` (8–100 Zeichen, je Schlüssel einmalig im Protokoll): gleiche Anfrage noch einmal ändert nichts und liefert dieselbe Antwort. Das trägt „Nochmal senden“ bei „Ausgang ungewiss“.
   - Der Server prüft selbst Typ, Bereich, Schritt und die harten Abhängigkeiten gegen die gespeicherten Werte der Partner; die Maske ist nur Vorprüfung. Ein Schlüssel, der nicht im Katalog mit `einstellbar = ja` steht, wird abgelehnt.
   - Sperre (Transaktionssperre je Schlüssel), Wert in `schule.regel` ersetzen, Eintrag ins Protokoll (Schlüssel, alt, neu, wer, wann, anfrage_id, wirkt ab), Antwort: neuer Wert, Zeit, Protokoll-Id.
   - Hohes Risiko: Die Rückfrage macht die Maske. Der Server verlangt dafür nur `bestaetigt: true` bei Schlüsseln mit Risiko „hoch“ (sonst Ablehnung), damit kein anderer Aufrufer die Rückfrage umgeht.

## Wo der Katalog liegt
In der Datenbank, nicht in der App: Tabelle `schule.regel_katalog` neben `schule.regel` (schluessel primary key, gruppe, untergruppe, einstellbar, titel, erklaerung, typ, min, max, schritt, einheit, standard jsonb, wirkung_ab, risiko, risiko_grund, bereich_geschaetzt, abhaengigkeit jsonb, reihenfolge) und `schule.regel_protokoll` (id, schluessel, alt, neu, wer, am, anfrage_id, wirkt_ab; unique (schluessel, anfrage_id)). Befüllt einmalig aus `inhalte/plan/einstellungen-katalog.json`. Gründe: ein Ort für Bereich und Prüfung (Server und Maske lesen dasselbe), keine neue App-Version bei geänderten Grenzen, `schule.wd_regel` und die bestehenden Leser bleiben unverändert. Fremdschlüssel von `schule.regel_katalog` auf `schule.regel` ist nicht möglich (nicht jede Regel steht im Katalog); stattdessen eine Prüfung im Einspielpaket, dass jeder Katalog-Schlüssel in `schule.regel` existiert.

## Offene Fragen
- Soll der Server `ist_test` für die Schalter mit „nur Testkind“ (Wert 2) beim Setzen zusätzlich warnen, wenn gerade kein Testkind existiert?
- Wie lange wird das Protokoll aufbewahrt (Speicherplatz der Datenbank ist knapp; Vorschlag: unbegrenzt, da wenige Zeilen)?
- Wer darf ändern: nur der Elternschlüssel oder auch der Lehrerschlüssel? (Die Seite liegt im Lehrerbereich.)
- Gleichzeitige Änderung zweier abhängiger Werte (z. B. Runde und „bis Klasse 6“): bei Einzelspeichern ist die Reihenfolge Sache des Nutzers (Maske zeigt den Grund). Oder ein Aufruf mit mehreren Schlüsseln, alles oder nichts?
- Die vier Schlüssel ohne Fundort im Repo (`leitplanke`, `nachtest_folgerunden`, `schwelle_gesichert`, `schwelle_rueckreise`): Nach der Durchsicht der Datenbank entscheiden, ob sie in den Katalog gehören.
- `stufe3_nicht_schwer_an` erscheint erst nach Einspielen von STUFE3-REGEL.
