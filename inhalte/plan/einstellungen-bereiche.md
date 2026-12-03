# Einstellungsseite Fassung 1: Bereiche der einstellbaren Werte

Aus `einstellungen-katalog.json` erzeugt. Wirkt ab: S sofort, L nächster Lerntag, N nur neue Fälle, ? unklar. Risiko: n/m/h. Geschätzt: Bereich nur vorgeschlagen.

| Schlüssel | Typ | min | max | Schritt | Standard | heute | wirkt ab | Risiko | gesch. | Abhängigkeit |
|---|---|---|---|---|---|---|---|---|---|---|
| cockpit_fehler | zahl | 1 | 10 | 1 | 2 | 2 | S | n | n |  |
| cockpit_lerntage | zahl | 3 | 60 | 1 | 20 | 20 | S | n | n |  |
| cockpit_nachpruefung_anzahl | zahl | 1 | 10 | 1 | 3 | 3 | S | m | n | np_richtig <= np_anzahl |
| cockpit_nachpruefung_richtig | zahl | 1 | 10 | 1 | 2 | 2 | S | m | n | np_richtig <= np_anzahl |
| cockpit_nachpruefung_lerntage | zahl | 3 | 60 | 1 | 10 | 10 | S | n | n |  |
| cockpit_nachpruefung_je_lerntag | zahl | 1 | 10 | 1 | 3 | 3 | L | m | n |  |
| anwenden_pflicht | schalter | 0 | 1 | 1 | 0 | 0 | N | h | n |  |
| form_jede | zahl | 0 | 10 | 1 | 3 | 3 | S | n | j |  |
| landung_sauber_fehler_max | zahl | 0 | 4 | 1 | 2 | 2 | N | m | j |  |
| landung_sauber_mehr_max | zahl | 0 | 10 | 1 | 4 | 4 | N | m | j |  |
| landung_sauber_stufe_gesenkt_max | zahl | 0 | 2 | 1 | 0 | 0 | N | m | n |  |
| landung_sauber_lerntage_max | zahl_oder_aus | 1 | 30 | 1 | null | null | N | m | j |  |
| landung_wenig_fehler_max | zahl | 1 | 5 | 1 | 2 | 2 | N | n | j | landung_wenig_fehler_max <= 5 (weich) |
| stufe3_nicht_schwer_an | schalter | 0 | 1 | 1 | 1 | (fehlt) | N | m | n |  |
| wdh_runde_max | zahl | 4 | 30 | 1 | 12 | 12 | L | m | n | max_bis_kl6 <= max |
| wdh_runde_max_bis_kl6 | zahl | 3 | 30 | 1 | 10 | 10 | L | m | n | max_bis_kl6 <= max; min <= max_bis_kl6 |
| wdh_runde_min | zahl | 0 | 12 | 1 | 6 | 6 | L | n | n | min <= max_bis_kl6 |
| wdh_runde_teiler | zahl | 1 | 5 | 1 | 1 | 1 | L | m | n |  |
| wdh_gesetzt_je_lerntag | zahl | 1 | 8 | 1 | 3 | 3 | ? | m | j |  |
| wdh_nur_selbst | schalter | 0 | 1 | 1 | 1 | 1 | S | m | n |  |
| wdh_test_arten | liste_auswahl | – | – | – | ["blocktest"] | ["blocktest"] | S | m | n |  |
| misch_jede | zahl | 2 | 10 | 1 | 4 | 4 | S | n | n |  |
| misch_jede_bis_kl6 | zahl | 2 | 10 | 1 | 6 | 6 | S | n | n |  |
| misch_ab_gelandet | zahl | 0 | 10 | 1 | 3 | 3 | S | n | n |  |
| fehlerkarten_an | schalter3 | 0 | 2 | 1 | 1 | 1 | S | m | n |  |
| fehlerkarten_max | zahl | 0 | 6 | 1 | 3 | 3 | S | m | j |  |
| nachtest_wiederholung_lerntage | zahl | 1 | 14 | 1 | 3 | 3 | S | m | j |  |
| nachtest_min_aufgaben | zahl | 3 | 10 | 1 | 5 | 5 | N | m | j |  |
| verstehen_test_an | schalter3 | 0 | 2 | 1 | 1 | 1 | N | m | n |  |
| sterne_uebung_richtig | zahl | 0 | 500 | 5 | 10 | 10 | N | n | n |  |
| sterne_uebung_mit_hilfe | zahl | 0 | 500 | 5 | 5 | 5 | N | n | n | s_uebung_mit_hilfe <= s_uebung_richtig (weich) |
| sterne_wdh_richtig | zahl | 0 | 500 | 5 | 10 | 10 | N | n | n |  |
| sterne_test_richtig | zahl | 0 | 500 | 5 | 20 | 20 | ? | n | n |  |
| sterne_bonus_richtig | zahl | 0 | 500 | 5 | 30 | 30 | N | n | n |  |
| sterne_landung_ohne_fehler | zahl | 0 | 500 | 5 | 80 | 80 | N | n | n | s_landung_ohne_fehler >= s_landung_wenig_fehler (weich) |
| sterne_landung_wenig_fehler | zahl | 0 | 500 | 5 | 40 | 40 | N | n | n | s_landung_wenig_fehler >= s_landung_sonst (weich) |
| sterne_landung_sonst | zahl | 0 | 500 | 5 | 10 | 10 | N | n | n |  |
| sterne_etappe_abgelegt | zahl | 0 | 500 | 5 | 30 | 30 | N | n | n |  |
| sterne_flug_abgelegt | zahl | 0 | 500 | 5 | 100 | 100 | N | n | n |  |
| sterne_ort_geschafft | zahl | 0 | 500 | 5 | 100 | 100 | N | n | n |  |
| sterne_expedition_geschafft | zahl | 0 | 500 | 5 | 150 | 150 | N | n | n |  |
| sterne_expedition_fehlerfrei | zahl | 0 | 500 | 5 | 200 | 200 | N | n | n | s_expedition_fehlerfrei >= s_expedition_geschafft (weich) |
| advent_aktiv | schalter3 | 0 | 2 | 1 | 1 | 1 | S | m | n |  |
| advent_start | datum | 2026-11-01 | 2026-12-31 | 1 | 2026-12-01 | 2026-12-01 | S | m | j | a_start <= a_nachholen_bis; a_nachholen_bis <= a_start + 60 Tage |
| advent_nachholen_bis | datum | 2026-12-24 | 2027-02-28 | 1 | 2027-01-06 | 2027-01-06 | S | h | j | a_start <= a_nachholen_bis; a_nachholen_bis <= a_sichtbar_bis; a_nachholen_bis <= a_start + 60 Tage |
| advent_sichtbar_bis | datum | 2026-12-24 | 2027-03-31 | 1 | 2027-01-06 | 2027-01-06 | S | n | j | a_nachholen_bis <= a_sichtbar_bis |
| advent_max_pro_tag | zahl | 1 | 5 | 1 | 2 | 2 | S | n | n |  |
| advent_tausch | schalter | 0 | 1 | 1 | 1 | 1 | S | m | n |  |

Anteile sind Brüche (0,8 = 80 %). `stufe3_nicht_schwer_an`: noch nicht in der Datenbank. `wdh_test_arten`: Auswahl aus blocktest, korrektur, nachtest.

## Abhängigkeiten (Entwurf, `DEP`)

Maske und Server prüfen gegen den GESPEICHERTEN Stand des Partners; Reihenfolge der Änderungen: erst den kleineren Wert, dann den größeren.

- wdh_runde_max >= wdh_runde_max_bis_kl6 (hart)
- wdh_runde_max_bis_kl6 >= wdh_runde_min (hart)
- cockpit_nachpruefung_anzahl >= cockpit_nachpruefung_richtig (hart)
- advent_start <= advent_nachholen_bis (hart)
- advent_nachholen_bis <= advent_sichtbar_bis (hart)
- advent_nachholen_bis <= advent_start + 60 Tage (hart)
- Weich (nur Hinweis): sterne_uebung_mit_hilfe <= sterne_uebung_richtig; sterne_landung_ohne_fehler >= wenig_fehler >= sonst; sterne_expedition_fehlerfrei >= geschafft

## Später (nicht in Fassung 1)

- `verstehen_landung_an`: Die App kann das noch nicht; erst anbieten, wenn der App-Teil fertig ist
- `nachtest_abstaende_lerntage`: Erste Fassung ohne diese Regel: heute steht der Wert auf „praktisch aus“ (9999); Einschalten macht auf einen Schlag viele Nachtests fällig
- `schwelle_gesichert`: Im Repo nicht gefunden; erst klären, wo die Schwelle wirkt
- `schwelle_rueckreise`: Im Repo nicht gefunden; erst klären, wo die Schwelle wirkt
- 6 Besprechen-Zusatzpunkte (Knobel, selbst berichtigt, Zahlendreher, Flugtest doppelt, Expeditionen, zwei Tage): eigenes Paket nach Fassung 1

## Nicht einstellbar

- `leitplanke`: Kein Beleg im Repo
- `wdh_sperre_lerntage`: innere Regel (Sperrfrist, Stau-Takt, Erlass)
- `misch_jede_stau`: innere Regel (Sperrfrist, Stau-Takt, Erlass)
- `misch_stau_ab`: innere Regel (Sperrfrist, Stau-Takt, Erlass)
- `misch_ab_stau`: innere Regel (Sperrfrist, Stau-Takt, Erlass)
- `wdh_erlass_direkt`: innere Regel (Sperrfrist, Stau-Takt, Erlass)
- `wdh_erlass_sauber`: innere Regel (Sperrfrist, Stau-Takt, Erlass)
- `wdh_erlass_sterne`: innere Regel (Sperrfrist, Stau-Takt, Erlass)
- `wdh_spruenge_max`: innere Regel (Sperrfrist, Stau-Takt, Erlass)
- `fehlerkarten_pause_lerntage`: innere Regel (Sperrfrist, Stau-Takt, Erlass)
- `regel_version`: Technische Kennzahl (Protokoll), keine Lernregel
- `nachtest_folgerunden`: Schlüssel wird im Repo nirgends gelesen
