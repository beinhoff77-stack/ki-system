# Einstellungsseite Fassung 1: Bereiche der einstellbaren Werte

Aus `einstellungen-katalog.json` erzeugt (`tools/einstellungen_katalog.py`). Bereiche laut Gegenprüfung 1403, ganzzahlig. Wirkt: S sofort, L nächster Lerntag, N nur neue Fälle. Risiko n/m/h. heute „=“: wie Standard. Stufe/Block: Blöcke werden gemeinsam gespeichert.

| Schlüssel | Typ | min | max | Schritt | Standard | heute | Stufe | wirkt | Risiko | gesch. | Abhängigkeit |
|---|---|---|---|---|---|---|---|---|---|---|---|
| cockpit_fehler | zahl | 1 | 10 | 1 | 2 | = | 1 | S | n | n |  |
| cockpit_lerntage | zahl | 3 | 60 | 1 | 20 | = | 1 | S | n | n |  |
| cockpit_nachpruefung_anzahl | zahl | 1 | 5 | 1 | 3 | = | 3/nachpruefung | S | m | n | np_richtig <= np_anzahl |
| cockpit_nachpruefung_richtig | zahl | 1 | 5 | 1 | 2 | = | 3/nachpruefung | S | m | n | np_richtig <= np_anzahl |
| cockpit_nachpruefung_lerntage | zahl | 3 | 60 | 1 | 10 | = | 3 | S | n | n |  |
| cockpit_nachpruefung_je_lerntag | zahl | 1 | 5 | 1 | 3 | = | 3 | S | m | n |  |
| anwenden_pflicht | schalter | 0 | 1 | 1 | 0 | = | 2 | S | h | n |  |
| form_jede | zahl_oder_aus | 2 (aus: 0) | 10 | 1 | 3 | = | 2 | S | n | n |  |
| landung_sauber_fehler_max | zahl | 0 | 4 | 1 | 2 | = | 2 | S | m | n |  |
| landung_sauber_mehr_max | zahl | 0 | 10 | 1 | 4 | = | 2 | S | m | n |  |
| landung_sauber_stufe_gesenkt_max | zahl | 0 | 2 | 1 | 0 | = | 2 | S | m | n |  |
| landung_sauber_lerntage_max | zahl_oder_aus | 1 (aus: null) | 30 | 1 | null | = | 2 | S | m | n |  |
| landung_wenig_fehler_max | zahl | 1 | 5 | 1 | 2 | = | 2 | S | n | n |  |
| wdh_runde_max | zahl | 4 | 20 | 1 | 12 | = | 2/runde | L | m | n | max_bis_kl6 <= max |
| wdh_runde_max_bis_kl6 | zahl | 3 | 15 | 1 | 10 | = | 2/runde | L | m | n | max_bis_kl6 <= max; min <= max_bis_kl6 |
| wdh_runde_min | zahl | 0 | 10 | 1 | 6 | = | 2/runde | L | n | n | min <= max_bis_kl6 |
| wdh_runde_teiler | zahl | 1 | 5 | 1 | 1 | = | 2 | L | m | n |  |
| wdh_gesetzt_je_lerntag | zahl | 1 | 6 | 1 | 3 | = | 2 | N | m | n |  |
| wdh_nur_selbst | schalter | false | true | – | true | = | 2 | S | m | n |  |
| wdh_test_arten | liste_auswahl | – | – | – | ["blocktest"] | = | 2 | S | m | n |  |
| misch_jede | zahl | 2 | 10 | 1 | 4 | = | 2 | S | n | n |  |
| misch_jede_bis_kl6 | zahl | 2 | 10 | 1 | 6 | = | 2 | S | n | n | misch_jede_bis_kl6 >= misch_jede (weich) |
| misch_ab_gelandet | zahl | 1 | 10 | 1 | 3 | = | 2 | S | n | n |  |
| fehlerkarten_an | schalter3 | 0 | 2 | 1 | 1 | = | 2 | S | m | n |  |
| fehlerkarten_max | zahl | 0 | 6 | 1 | 3 | = | 2 | S | m | n |  |
| nachtest_wiederholung_lerntage | zahl | 1 | 14 | 1 | 3 | = | 2 | S | m | n |  |
| nachtest_min_aufgaben | zahl | 3 | 10 | 1 | 5 | = | 2 | N | m | n |  |
| verstehen_test_an | schalter3 | 0 | 2 | 1 | 1 | = | 2 | N | m | n |  |
| sterne_uebung_richtig | zahl | 0 | 50 | 5 | 10 | = | 1 | N | n | n |  |
| sterne_uebung_mit_hilfe | zahl | 0 | 50 | 5 | 5 | = | 1 | N | n | n | s_uebung_mit_hilfe <= s_uebung_richtig (weich) |
| sterne_wdh_richtig | zahl | 0 | 50 | 5 | 10 | = | 1 | N | n | n |  |
| sterne_test_richtig | zahl | 0 | 50 | 5 | 20 | = | 1 | S | n | n |  |
| sterne_bonus_richtig | zahl | 0 | 100 | 5 | 30 | = | 1 | N | n | n |  |
| sterne_landung_ohne_fehler | zahl | 0 | 200 | 5 | 80 | = | 1 | N | n | n | s_landung_ohne_fehler >= s_landung_wenig_fehler (weich) |
| sterne_landung_wenig_fehler | zahl | 0 | 150 | 5 | 40 | = | 1 | N | n | n | s_landung_wenig_fehler >= s_landung_sonst (weich) |
| sterne_landung_sonst | zahl | 0 | 100 | 5 | 10 | = | 1 | N | n | n |  |
| sterne_etappe_abgelegt | zahl | 0 | 100 | 5 | 30 | = | 1 | N | n | n |  |
| sterne_flug_abgelegt | zahl | 0 | 250 | 5 | 100 | = | 1 | N | n | n |  |
| sterne_ort_geschafft | zahl | 0 | 250 | 5 | 100 | = | 1 | N | n | n |  |
| sterne_expedition_geschafft | zahl | 0 | 300 | 5 | 150 | = | 1 | N | n | n |  |
| sterne_expedition_fehlerfrei | zahl | 0 | 300 | 5 | 200 | = | 1 | N | n | n | s_expedition_fehlerfrei >= s_expedition_geschafft (weich) |
| advent_aktiv | schalter3 | 0 | 2 | 1 | 1 | = | 3 | S | m | n |  |
| advent_nachholen_bis | datum | 2027-01-06 | 2027-01-30 | 1 | 2027-01-06 | = | 3/advent_ende | S | h | n | a_start + 23 Tage <= a_nachholen_bis; a_nachholen_bis <= a_start + 60 Tage; a_nachholen_bis <= a_sichtbar_bis |
| advent_sichtbar_bis | datum | 2027-01-06 | 2027-03-31 | 1 | 2027-01-06 | = | 3/advent_ende | S | n | n | a_nachholen_bis <= a_sichtbar_bis |
| advent_max_pro_tag | zahl | 1 | 5 | 1 | 2 | = | 3 | S | n | n |  |
| advent_tausch | schalter | 0 | 1 | 1 | 1 | = | 3 | S | m | n |  |

Daten ISO; `a_nachholen`/`a_sichtbar` nach Saisonbeginn nur verlängern. `wdh_test_arten`: Teilmenge von blocktest, korrektur, nachtest.

## Abhängigkeiten

Blöcke (ein Aufruf): **runde** = wdh_runde_min, wdh_runde_max_bis_kl6, wdh_runde_max · **nachpruefung** = cockpit_nachpruefung_anzahl, _richtig · **advent_ende** = advent_nachholen_bis, advent_sichtbar_bis.

- wdh_runde_min <= wdh_runde_max_bis_kl6 <= wdh_runde_max (hart)
- cockpit_nachpruefung_richtig <= cockpit_nachpruefung_anzahl (hart)
- advent_start + 23 Tage <= advent_nachholen_bis <= advent_start + 60 Tage (hart)
- advent_nachholen_bis <= advent_sichtbar_bis (hart)
- Weich (nur Hinweis): misch_jede_bis_kl6 >= misch_jede; sterne_uebung_mit_hilfe <= sterne_uebung_richtig; sterne_landung_ohne_fehler >= wenig_fehler >= sonst; sterne_expedition_fehlerfrei >= geschafft

## Gesperrt sichtbar / später / nicht einstellbar

- gesperrt `stufe3_nicht_schwer_an`: Inzwischen live mit Wert 0. Einschalten läuft über ein eigenes Paket, nicht über die Seite
- gesperrt `advent_start`: In der laufenden Saison fest (1.12.2026, gesperrt); Verschieben würde die Fälligkeit aller Türchen ändern
- später `verstehen_landung_an`: Die App kann das noch nicht; erst anbieten, wenn der App-Teil fertig ist
- später `nachtest_abstaende_lerntage`: Erste Fassung ohne diese Regel: heute steht der Wert auf „praktisch aus“ (9999); Einschalten macht auf einen Schlag viele Nachtests fällig
- später `schwelle_gesichert`: Im Repo nicht gefunden; erst klären, wo die Schwelle wirkt
- später `schwelle_rueckreise`: Im Repo nicht gefunden; erst klären, wo die Schwelle wirkt
- später: 6 Besprechen-Zusatzpunkte (Knobel, selbst berichtigt, Zahlendreher, Flugtest doppelt, Expeditionen, zwei Tage): eigenes Paket
- nein, innere Regeln (Sperrfrist, Stau-Takt, Erlass): `wdh_sperre_lerntage`, `misch_jede_stau`, `misch_stau_ab`, `misch_ab_stau`, `wdh_erlass_direkt`, `wdh_erlass_sauber`, `wdh_erlass_sterne`, `wdh_spruenge_max`, `fehlerkarten_pause_lerntage`
- nein, technisch `leitplanke`: Kein Beleg im Repo
- nein, technisch `regel_version`: Technische Kennzahl (Protokoll), keine Lernregel
- nein, technisch `nachtest_folgerunden`: Schlüssel wird im Repo nirgends gelesen
