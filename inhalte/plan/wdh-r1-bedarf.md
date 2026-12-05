# WDH-R1 – was vor dem Bau von der echten Datenbank gebraucht wird

Stand 05.12.2026. Noch nichts gebaut. Ablage der gelesenen Dateien bitte unter `/home/claude/arbeit/wdh-r1-eingang/` (außerhalb des Repos).

## Schon aus dem Repo klar (Vorschlag für den Weg)
- `schule.karte_wdh_ereignis` (WD-6, Repo-md5 80e2d20d…) bucht nur, wenn sich `sitzt`/`sitzt_am` (setzt dann Vermerk und Sprung zurück) oder `richtig`/`falsch` ändern, oder beim „Rückfall nach dem Ablegen“ (alte Zeile ohne `wdh_ab`/`faellig_am`/`wdh_lerntage`, neue mit `wdh_ab`, Etappe in `schule.abgelegt`).
- Ein Update, das nur `wdh_stufe`, `wdh_lerntage`, `faellig_am`, `wdh_erlass`, `wdh_sprung` (bei vorhandenem `wdh_ab`) ändert, läuft unverändert durch: kein Umgehungsschalter, kein Abschalten nötig. Gesetzte Etappen ohne `wdh_ab` sind der einzige Sonderfall (siehe Frage unten).
- Begriff „Stufe 5“: Im Takt ist `wdh_stufe` höchstens 4 (Abstand 30); die fünfte bestandene Wiederholung legt ab. Ich lese „kommt auf Stufe 5“ als „Stufe + erlassen ≥ 5 → ablegen über `schule.wdh_ablegen`“. (Der normale Erlass im Trigger deckelt dagegen bei 4 und legt nie ab.)

## Funktionen: `pg_get_functiondef`, `md5(prosrc)`, Einstellungen, Eigentümer
| Funktion | Repo-md5 (zu prüfen) | wofür |
|---|---|---|
| `schule.karte_wdh_ereignis()` + Triggerdefinition auf `schule.karte_stand` (alle Trigger der Tabelle) | 80e2d20d3df01cae6795a2be342f19ad | Nachweis, dass das Update nichts auslöst |
| `schule.wdh_ablegen(bigint, bigint, text)` | bbaf0ed15dfb58431b2e3813a7210aad | Ablegen bei Stufe 5, Sterne, Flug abgelegt? |
| `schule.wdh_staffel_tag(bigint)` | 39ab6018bc495bf3d32717436849f692 | Takt für gesetzte Etappen (wdh_gesetzt_je_lerntag) |
| `schule.wdh_runde_holen(bigint, date)` | (per Textersatz von WD-5 geändert – live lesen) | Rundengröße vorher/nachher in der Probe, Sperre `wdh_runde_sperre` |
| `schule.wdh_runde_sperre(...)` falls vorhanden | – | gleiche Sperre je Kind |
| `schule.karte_faellig(schule.karte_stand)`, `schule.karte_wdh_in(schule.karte_stand)` | 3f038037…, 39d2e6f2… | fällig vorher/nachher |
| Funktion(en), die „Kann er – aber wiederholen“ setzen (`wdh_gesetzt_am`, z. B. `plan_setzen_intern` / Setz-Funktion von LB-3) | – | Muster für wdh_ab/faellig_am gesetzter Etappen |
| Trigger/Funktionen auf `schule.sterne` (z. B. Konto, Abzeichen) | – | Nebenwirkungen der Gutschrift und einer Gegenbuchung |

## Tabellen: Spalten, Schlüssel/Unique, Check-Bedingungen, Trigger
- `schule.karte_stand` (alle Spalten; v. a. wdh_*, gesetzt_am, wdh_gesetzt_am, landung_art, landung, sitzt_am).
- `schule.sterne` – **wichtig**: erlaubt `menge` negative Werte? Welche `grund`-Werte erlaubt die Check-Bedingung? Unique auf (lernender_id, grund, bezug)? Davon hängt ab, ob die Rücknahme gegenbuchen kann.
- `schule.abgelegt`, `schule.wdh_runde`, `schule.wdh_runde_etappe`, `schule.wdh_staffel_sicherung` (Muster der Sicherung).
- `schule.versuch` (Spalten, insbesondere `versuch_nr`, `anlauf`, `hilfe`, `misch`, `testsitzung_id`) – für die Variante „streng“.

## Daten (nur Zahlen, Kind-IDs)
- Gesetzte Etappen von Kind 2 **ohne** `wdh_ab` bzw. ohne `faellig_am`: Zahl je Stufe.
- Je Kind: Zahl der Etappen mit `wdh_erlass = {"vor_wd6": true}` nach `landung_art` × `wdh_stufe` × `wdh_sprung` (Gegenprobe zu deinen Zahlen).
- Variante „streng“: Gibt es für die erste Wiederholung nach `sitzt_am` einen auswertbaren Versuch? (Stichprobe: je Kind Zahl der vor_wd6-Etappen, bei denen der erste Versuch nach `sitzt_am` + 1 Tag existiert, mit richtig/versuch_nr/anlauf/hilfe.)
- Läuft bei einem Kind gerade eine Runde/ein Test (Muster: offene `wdh_runde` von heute, `testsitzung.status = 'laeuft'`)?

## Offene Fachfrage an dich vorab
- Gesetzte Etappen von Kind 2 (B): `wdh_ab` behalten und nur Stufe/Abstand ändern (dann werden sie je nach `wdh_ab` sofort fällig oder später) oder neu staffeln nach `wdh_staffel_tag` (höchstens 3 je Lerntag)? Vorschlag: `wdh_ab` behalten, wo vorhanden; nur ohne `wdh_ab` staffeln.
