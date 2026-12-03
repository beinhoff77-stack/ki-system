# Entwurf 6: Felder für „Was wackelt“

Stand: nur Lesen der Migrationen `20261220_cockpit_s1.sql` und `20261222_cockpit_s2.sql` (dort liefert `schule.cockpit_lesen` bzw. `schule_cockpit_lesen` zuletzt Stand 2). Kein Server-Code geschrieben.

## Schon geliefert (je Etappe)
`lernziel`, `titel`, `kann`, `bereich`, `zustand` (u. a. `wieder_da`, `beobachtet`), `gruende`, `falsch`, `gewicht` (gewichtet), `bearbeitet` (beide nur im Fenster), `selbst_berichtigt`, `stufen.{1,2,3}.{falsch,bearbeitet}`, `fehler[]` (mit `test`, `stufe`, `am`, `dauer_ms`, `ampel`), `beobachtet`, `verlauf` (Besprechung, Nachprüfung).

## Schon geliefert (je Flug und gesamt)
`einheit_id`, `titel`, `etappen_gesamt`, `etappen_oben`, `etappen_unten`, `etappen_ohne_fehler`, `falsch`, `bearbeitet`, `stufen` (über den ganzen Flug im Fenster), `fenster.{lerntage,von}`, `regeln.flugtest_gewicht`, `heute`, `zahlen.{oben,unten}`.

## Neu nötig
| Feld | Ebene | Wofür | Quelle in der Datenbank (nur Hinweis) |
|---|---|---|---|
| `gelandet_am` | Etappe | „✓ 21.11.“; leer = nie gelandet | `karte_stand.sitzt_am` (bei Setzung „Kann er“ ohne echte Landung evtl. anders kennzeichnen; `landung_art`, `landung->>'am'`) |
| `bordkarten` | Etappe | „9 Bordkarten“ (nur Fassung C, aufgeklappt) | wohl aus `karte_stand.landung` bzw. Zähler eigene Lösungen; zu prüfen |
| `antworten_gesamt` | Etappe | „19 Aufg.“ (alle Antworten, nicht nur Fenster) | Zählung über `schule.versuch` je Einheit und Lernziel; `karte_stand.richtig + falsch` nur, wenn dort jede Antwort gezählt wird; zu prüfen |
| `wdh_stufe` | Etappe | „↻ 2“ | `karte_stand.wdh_stufe` |
| `faellig_am` | Etappe | „fällig seit 1.12.“ / „9.12.“ | `karte_stand.faellig_am` |
| `wdh_faellig` (bool) | Etappe | Punkt in Fassung C, Hervorhebung | `schule.karte_faellig(karte_stand)` (Server entscheidet, nicht die Seite) |
| `flug.stand` | Flug | „Etappe 5 von 13“ / „Flugtest offen“ / „fertig seit 22.11.“ | Art (`bei_etappe`, `flugtest_offen`, `fertig`), `etappe_nr`, `fertig_am`; ähnliche Zahlen (gelandet, fertig, test_offen) gibt es in `schule_lehrplan_matrix` (Migration `20261127_sj_s_schuljahr.sql`), im Cockpit fehlen sie |

## Nicht nötig vom Server
- Flug-Kopf als Summe der angezeigten Etappen („3 Etappen: 7 von 19 falsch“, Stufen-Summen): rechnet die Seite aus `etappen[]` je Bereich. Die bisherigen Flug-Zahlen (`falsch`, `bearbeitet`, `stufen`) werden dann im Kopf nicht mehr gezeigt.
- „fällig“ in Flug-Kopf (Fassung C: „↻ 2 fällig“): Zählen von `wdh_faellig` auf der Seite.
- Fensterlänge: `fenster.lerntage` kommt schon; die 20 im Entwurf sind ein Regelwert (`cockpit_lerntage`, Standard bisher 10), keine neue Spalte.
- „gewichtet 3 · Flugtest ×2“: `gewicht` und `falsch` sind schon da, `regeln.flugtest_gewicht` auch.

## Hinweis
Etappen, die nur wegen Beobachten/Besprechung im Cockpit stehen, aber im Fenster keine Antworten haben, brauchen die neuen Felder genauso (`ep` in `cockpit_lesen` erfasst sie bereits).
