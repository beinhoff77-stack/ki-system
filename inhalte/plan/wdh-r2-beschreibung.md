# WDH-R2 – kein Rückfall in der Wiederholung, Zähler je Wiederholung, Lesepaket (Entwurf)

Stand 05.12.2026. **Entwurf, im Nachbau getestet, nicht eingespielt.** Die fünf Wiederholungen heißen in allen Texten **A–E** (Wiederholung A = `wdh_stufe` 0 bei der Antwort, E = Stufe 4). „Stufe 1–3“ bleibt die Schwierigkeit der Aufgaben.

## 1. Regel: kein Rückfall mehr
**Heute** (`karte_buchen`, Fehlerzweig der Wiederholung): erster Fehler → `wdh_fehler := 1`, `wdh_stufe := greatest(wdh_stufe − 1, 0)`, `faellig_am := jetzt + 1 Tag`, `wdh_ab := jetzt`, `wdh_lerntage := 1`. Zweiter Fehler in Folge → Etappe wieder offen.

**Neu:** `wdh_stufe` bleibt. Alles andere wie heute (`wdh_fehler := 1`, `wdh_ab`, `wdh_lerntage := 1`, `faellig_am` +1 Tag). Die gleiche Wiederholung kommt am nächsten Lerntag noch einmal; eine richtige Antwort bringt sie dann durch (Stufe + 1, ein Wiederholungs-Stern). **Der zweite Fehler in Folge öffnet die Etappe unverändert.**

**Schalter** `schule.regel` `wdh_rueckfall`: `0` = neue Regel (Standard), `1` = alte Regel (Stufe sinkt um eins). Die Rücknahme der Regel ist damit ein einzelnes `update` ohne Funktionswechsel (`wdh_r2_ruecknahme.sql`).

**Umsetzung:** `karte_buchen` wird an **genau einer Stelle** ersetzt (Textersatz in `pg_get_functiondef`, Kopf, Rechte und Einstellungen bleiben). Bindung an den geprüften Stand: md5 `28265ece…` (NB-S2, live am 3.12.) oder `f2864a65…` (NB-S2 plus STUFE3-REGEL, im Repo nachgerechnet); nachher `021c3a52…` bzw. `0c3226bf…`. Jeder andere Stand: Abbruch ohne Änderung. Alle übrigen Funktionen bleiben unverändert (geprüft über eine Summe aus Quelltext, Einstellungen und Rechten aller Funktionen in `schule` und `api`).

### Alle Stellen im Repo, die den Rückfall kennen
| Stelle | Befund | Änderung |
|---|---|---|
| `karte_buchen` (jüngster Stand: `20261119_w176_h_muss.sql` plus NB-S2 `20261201_nb_s2_…`, plus STUFE3-REGEL) | **die einzige Stelle, die die Stufe senkt** | **ja, diese eine Zeile** |
| ältere Fassungen derselben Zeile (`20261116_w150_r1`, `_r3`, `_sitzt_regel_6`, `20261118_w176_t1`, `20261119_w176_h_muss`) | Migrations-Historie, nicht mehr maßgeblich | nein |
| `versuch_test_wdh` (Flugtest-Weg, WD-6) | kennt **keinen** Rückfall: falsche, getippte oder zweite Testantworten tun nichts, richtige bringen eine Stufe vor | nein |
| `misch_buchen` / `karte_faellig_machen` (H8) | falsche Mischkarte macht die Etappe nur fällig (kein Stufenverlust, nie wieder öffnen); gibt es keine offene Ausgabe, geht die Antwort an `karte_buchen` und folgt damit der Regel | nein |
| Trigger `karte_wdh_ereignis` | Ergebnisfeld `stufe_neu := new.wdh_stufe`: bei einem Fehler jetzt die **unveränderte** Stufe statt einer niedrigeren. Die App wertet `stufe_neu` nicht aus (nur `bestanden`, `sterne`, `naechste_in`) | nein |
| Trigger `karte_wdh_ereignis`, Zweig „Rückfall nach dem Ablegen“ (Stufe 2, nächster Lerntag) | **anderer Rückfall** (abgelegte Etappe kommt wieder), überschreibt die Stufe ohnehin | nein, bleibt |
| `supabase/tests/wd_s_rauchtest.sql` Fall 7 („Rückfall beim Üben/im Nachtest“) | betrifft die abgelegte Etappe (Stufe 2) und bleibt wahr | nein |
| App `lernen.js` (Z. 6755, 6766) und `tests/lernen.test.cjs` (Z. 3428) | Text: „Ein Fehler: Die Etappe kommt am nächsten Lerntag wieder. Zwei Fehler hintereinander: Die Etappe ist wieder offen.“ – sagt nichts über die Stufe, bleibt richtig | nein |
| `inhalte/pruefung/nach/nachstellen-v074.test.cjs` Z. 74 | alte Nachstellung (`wdh_stufe − 1`) in einem JS-Test, nicht Teil der Regel | nein (Hinweis) |
| `supabase/tests/*rauchtest.sql` (z. B. `w176_h8`, `wd_s`) | setzen Karten selbst und prüfen Stufen ohne einen Fehler im Wiederholungszweig; ein Lauf gegen die Datenbank nach R2 ist nicht Teil dieses Auftrags | nein (Hinweis) |
| Einstellungskatalog (`tools/einstellungen_katalog.py`) | kennt `wdh_rueckfall` noch nicht | **offen**, siehe Fragen |

## 2. Zähler je Wiederholung
- **Spalte** `schule.karte_stand.wdh_fragen jsonb not null default '{}'`: `{"A": {"richtig": n, "falsch": n, "tipp": n}, …}`. Schlüssel nur, wo etwas gezählt wurde.
- **Gezählt** wird jede Antwort, die der Trigger `karte_wdh_ereignis` als Wiederholung wertet: Antwort auf eine **fällige, gelandete** Etappe, egal ob Check-in-Runde, Üben auf fälliger Etappe, Mischkarte (mit gültiger Ausgabe) oder Flugtest-Weg (`versuch_test_wdh`, nur richtige Antworten kommen dort an). Mischkarten ohne gültige Ausgabe (`schule.kein_wdh`) und nicht fällige Etappen zählen nicht. Der Flugtest-Sprung einer nicht fälligen Etappe zählt nicht.
- **Buchstabe** = `wdh_stufe` zum Zeitpunkt der Antwort (0 → A … 4 → E). Nach einem Fehler bleibt die Stufe: dieselbe Wiederholung sammelt weiter.
- **Art:** `falsch`; `richtig` mit Tipp oder im zweiten Versuch (Merker `schule.antwort_hilfe`) → `tipp`; sonst `richtig`.
- **Nach dem Wiederaufgehen** (zwei Fehler, später wieder gelandet) wird **nie zurückgesetzt**, nur weiter summiert; die Wiederholungen beginnen dann wieder bei A, die Zahlen von früher bleiben.
- **Umsetzung:** neuer Trigger `karte_wdh_zaehler` (BEFORE UPDATE, läuft per Namensreihenfolge nach `karte_wdh_ereignis`), eigene neue Funktion, kein bestehender Quelltext ändert sich. **Kein bestehender Code liest die Spalte** (im Test geprüft: nur der Zähler-Trigger enthält den Namen). Ein Fehler im Zähler fängt der Trigger ab, die Antwort geht trotzdem durch. Zweiter Schalter `wdh_fragen_zaehlen` (1/0).
- **Grenzen, ehrlich:** (1) Eine richtige Mischkarte **mit Tipp** ändert die Karte gar nicht (`misch_buchen` bucht nur ohne Hilfe), daher kein Eintrag dort. (2) Für die Zeit **vor** der Einführung gibt es keine Zahlen; die Spalte beginnt leer.

## 3. Paket
| Datei | Inhalt |
|---|---|
| `tools/tests/wdh_r2_einspielen.py` | Erzeuger |
| `tools/tests/wdh_r2_test.py` | Nachbau-Test |
| `supabase/migrations/20261229_wdh_r2.sql` = `tools/tests/aus/wdh_r2_einspielen.sql` | Einspielen |
| `tools/tests/aus/wdh_r2_probe.sql` | Probe, rollt alles zurück |
| `tools/tests/aus/wdh_r2_ruecknahme.sql` | Rücknahme der Regel: `wdh_rueckfall = 1`, ohne Funktionswechsel |

- **Weiche** je Teil (karte_buchen, Spalte, Funktion, Trigger): alt / neu / sonst; „sonst“ → Abbruch ohne Änderung. Zweitlauf: „schon eingespielt, nichts geändert“.
- **Vorher/Nachher** (im selben Lauf): alle Karten **aller Kinder** (jede Spalte außer `wdh_fragen`), Sterne je Kind (Zahl und Summe) und alle Funktionen außer den zwei betroffenen sind danach gleich; `wdh_fragen` ist überall `{}`. Sonst Abbruch.
- **Selbsttest am Testkind** in einer Untertransaktion (zurückgerollt, Muster COCKPIT-S4): erster Fehler (Stufe bleibt, Zähler `C falsch 1`), richtig am nächsten Lerntag (Stufe 3, `C richtig 1`), Tipp (`D tipp 1`), zwei Fehler (Etappe offen, `D falsch 2`), alte Regel (Stufe sinkt), Zähler aus (nichts gezählt).
- **Sperre:** eine Transaktion, `lock_timeout` 3 s. `ALTER TABLE` und `CREATE TRIGGER` brauchen kurz eine Tabellensperre auf `karte_stand`; Sperrkonflikt = sauberer Abbruch. Am besten einspielen, wenn niemand übt.
- **Probe-Meldung** (Beispiel Nachbau): `WDH-R2 PROBELAUF bestanden – eingespielt; karte_buchen alt -> neu; 8 Karten und alle Sterne gleich, übrige Funktionen gleich; wdh_rueckfall=0, wdh_fragen_zaehlen=1; Selbsttest Testkind bestanden (…) – ALLES zurückgerollt`.
- **Rücknahme** (Schalter): bleibt stehen (kein DROP): Spalte, Zähler-Trigger, die geänderte `karte_buchen` (mit Schalter). Wer auch den Wortlaut der Funktion zurück will, braucht ein eigenes Paket; vorgesehen ist es nicht.

## 4. Entwurf Lesepaket (nicht gebaut): Etappen-Matrix je fertigem Flug
**Ort:** `schule_reise_karte`, `kontinente[].fluege[]`, bei jedem **fertigen** Flug (alle Etappen gelandet) ein Feld `wdh_matrix: { etappen: [...] }`. Die Quelle der Reisekarten-Funktion wurde für diesen Entwurf nicht erneut gelesen; Namen und Form folgen dem Auftrag. Nur lesend.

Je Etappe:
| Feld | Quelle | Genauigkeit |
|---|---|---|
| `lernziel` | `karte_stand.lernziel` | exakt |
| `landung_am` | Ortstag (`schule.lern_datum(kind, ts)`) der **ersten** Landung | siehe unten |
| `landung_art` | `direkt` / `sauber` / `gesetzt` (`gesetzt_am` oder `wdh_gesetzt_am` gesetzt → `gesetzt`, sonst `landung_art`) | `landung_art` ist die der **letzten** Landung; bei wieder gelandeten Etappen nicht die erste |
| `wieder_auf_am` | `karte_stand.geoeffnet_am` | nur das **letzte** Wiederöffnen; mehrere Öffnungen sind nicht rekonstruierbar |
| `aufgaben_bis`, `fehler_bis` | Zeilen in `schule.versuch` (Übungsaufgaben der Etappe über `aufgabe.einheit_id` + `variante_gruppe`, `pool = 'uebung'`, zählend, ohne Testsitzung) bis zur ersten Landung; Fehler = `richtig = false` | exakt, **wenn** `landung_am` exakt ist und `versuch` nicht bereinigt wird (offene Frage) |
| `aufgaben_danach`, `fehler_danach` | dieselbe Zählung nach der ersten Landung | wie oben; enthält Wiederholungen **und** Üben nach dem Wiederöffnen, nicht getrennt |
| `wdh` | genau 5 Einträge A–E: `{buchstabe, status, fragen}` | siehe unten |
| `naechste_in` | `schule.karte_wdh_in(k)`: Lerntage bis fällig, `0` = fällig, `null` = abgelegt oder nicht gelandet | exakt |

**Woher die erste Landung kommen kann – und was künftig mitgeschrieben werden muss.** `sitzt_am` und `landung.am` werden bei jeder erneuten Landung **überschrieben**. Heute rekonstruierbar:
1. `schule.sterne` mit `grund = 'landung'`, `bezug = 'landung:<einheit>:<lernziel>'`: einmal je Kind und Etappe (eindeutig, `on conflict do nothing`), `am` = Zeit der **ersten** echten Landung. Gibt es nur für Landungen seit FP-S (22.11.) und nicht für gesetzte Etappen. Das ist die beste Quelle für die Vergangenheit.
2. Gesetzte Etappen: `gesetzt_am` / `wdh_gesetzt_am` (Zeit der Setzung, kann beim Zurücknehmen entfallen).
3. Notfalls die Zeit des Versuchs, mit dem die Landeregel erfüllt war (Näherung aus `versuch`, nicht eindeutig).
4. Sonst `sitzt_am`, was bei nie wieder geöffneten Etappen die erste Landung ist, bei wieder gelandeten **nicht**.
**Künftig mitschreiben:** neue Spalte `erste_landung_am timestamptz`, einmalig gesetzt (rein zusätzlicher Trigger: `sitzt` wechselt auf wahr und die Spalte ist leer → `sitzt_am`), Rückfüllung aus 1.–4. mit Kennzeichen „geschätzt“, wo nur 3. oder 4. gilt. Ebenso ein kleines Ereignisprotokoll (Landung, Wiederöffnen) statt des einzelnen `geoeffnet_am`, wenn mehrere Öffnungen sichtbar sein sollen. Beides ist **nicht** Teil von R2.

**`wdh` je Buchstabe:**
- `status`: `bestanden` (Buchstabe < `wdh_stufe`), `dran` (Buchstabe = `wdh_stufe`, Etappe gelandet und nicht abgelegt), `spaeter` (danach), `erlassen`; abgelegt = alle fünf `bestanden`.
- `erlassen`: aus `wdh_erlass.erlassen` und `wdh_sprung`. Der Erlass nach der ersten Wiederholung liegt unmittelbar nach dem ersten bestandenen Buchstaben; **Flugtest-Sprünge** sitzen irgendwo, ihre Lage ist nicht gespeichert. Die Matrix zeigt sie nach den Regeln des Erlasses und kennzeichnet die Einträge mit `lage_genau: false`. Auch die Rückwirkung aus WDH-R1 (`weg: 'rueckwirkung'`) speichert nur die Zahl, nicht die Lage.
- `status` beschreibt nur den **laufenden** Durchgang seit der letzten Landung. Frühere Durchgänge vor einem Wiederöffnen sind nur über `fragen` sichtbar.
- `fragen`: `{richtig, falsch, tipp}` aus `wdh_fragen`. **Für die Vergangenheit nicht lieferbar:** vor R2 wurde nichts gezählt (`fragen: null`, dazu `fragen_ab` = Einspieldatum). Eine Näherung aus `versuch` (Antworten nach der Landung) würde Üben auf nicht fälligen Etappen und Fälligkeitsgeschichte vermischen und ist deshalb **nicht** vorgesehen.

**Ehrlich nicht exakt für die Vergangenheit:** Lage von Flugtest-Sprüngen; erste Landung ohne Landungs-Stern; `landung_art` und `wieder_auf_am` bei mehrfachen Landungen/Öffnungen; Fragen je Wiederholung vor R2; `aufgaben_bis/danach` hängen an `landung_am`.

**Laufzeit/Umfang:** Je fertigem Flug 5 bis 10 Etappen, je Etappe 5 Einträge; bei einem Kind mit vielen fertigen Flügen ist die Antwort der Reisekarte spürbar größer und eine Zählung aus `versuch` je Etappe kommt dazu. Empfehlung: nur für Flüge, die gerade ausgeklappt werden (Parameter `wdh_matrix: [flug_id…]`, Standard aus), nicht in jeder Antwort. Gemessen ist nichts.

## 5. Entwurf Lesefeld: Wiederholungs-Leiste im Überblick (nicht gebaut)
**Ort – Vorschlag: eigene Leseaktion** `api.schule_wdh_leiste_lesen` (je Kind), **nicht** in `schule_reise_karte`. Gründe: Die Reisekarte wird bei jedem Öffnen der Startseite gelesen; die Leiste braucht je Kind einen Durchgang über alle Karten und eine Simulation über Tage, aber keine der Reisedaten. Als eigene Aktion wird sie nur geladen, wenn der Überblick offen ist, und kann bei Fehlern oder Langsamkeit ausfallen, ohne die Reisekarte zu stören. **Laufzeit (Schätzung, nicht gemessen):** ein Durchgang über die Karten des Kindes (einige hundert Zeilen), je Zeile `karte_wdh_in` (ein kleiner Zähler über `lerntag`), dazu eine Schleife von höchstens 30 Tagen über die Etappen im Speicher; zu erwarten sind einige zehn Millisekunden. Nur lesend, keine Schreibwege, kein Trigger.

### `tage[]` – genau 15 Einträge
Index 7 = heute (Ortstag des Kindes), 0–6 davor, 8–14 danach. **Annahme/offene Frage:** Kalendertage mit Kennzeichen `lerntag`; „7 Lerntage davor“ lässt sich auch als die letzten 7 Tage lesen, an denen das Kind geübt hat. Vorschlag: Kalendertage, damit die Leiste ein festes Raster hat.
| Feld | Vergangenheit (0–6) und heute | Zukunft (8–14) |
|---|---|---|
| `datum` | Ortstag | Ortstag |
| `lerntag` | Zeile in `schule.lerntag` | **Annahme: wahr** (jeder Tag wird geübt); das ist die einzige Quelle für „voraussichtlich“ |
| `in_runde` | `wdh_runde.ziel` des Tages (Zahl der Etappen der Runde) | simulierte Rundengröße |
| `gemacht` | Zahl der `wdh_runde_etappe` mit `bearbeitet_am` | simuliert |
| `liegen_geblieben` | `in_runde − gemacht`, sofern `wdh_runde.fertig_am` leer, plus fällige Etappen außerhalb der Runde (`wdh_runde.faellig − ziel`) | simuliert |
| `neu_faellig` / `uebertrag` | `wdh_runde.faellig` ist die Summe **mit** Übertrag. Näherung: `uebertrag(d) = faellig(Vortag) − gemacht(Vortag)`, `neu_faellig(d) = faellig(d) − uebertrag(d)`, nicht unter 0 | Prognose: `neu_faellig` = Zahl der Etappen mit `karte_wdh_in` = Index (Tage ab heute); `uebertrag` = was am Vortag der Simulation liegen blieb |
| `runde_max` | 10 bis Klasse 6, sonst 12 (Regeln `wdh_runde_max_bis_kl6`, `wdh_runde_max`) | dasselbe |

**Wo die Trennung nur näherungsweise geht (Vergangenheit):** (1) `wdh_runde.faellig` ist ein Schnappschuss beim Anlegen der Runde. (2) Etappen können außerhalb der Runde fällig werden und verschwinden (Mischkarte, Flugtest-Weg, Üben): der Übertrag wird dadurch zu hoch geschätzt. (3) Tage ohne Runde (`wdh_runde` fehlt) bekommen `lerntag = false`, `in_runde`, `gemacht` = 0, der Übertrag läuft über sie hinweg. (4) Neue Fälligkeiten durch Wiederöffnen oder Rückfall nach dem Ablegen erscheinen als `neu_faellig`.

**Prognose:** je sitzender, nicht abgelegter Etappe `karte_wdh_in` (0 = jetzt fällig). Simulation von heute an: Verfügbar(Tag) = Übertrag + neu fällig; gemacht = `min(verfügbar, Rundengröße)` (Rundengröße aus `wdh_runde_groesse`, höchstens `runde_max`), älteste Fälligkeit zuerst (Annahme; die echte Auswahl in `wdh_runde_holen` kann abweichen). **Annahme: jede Runde wird voll gemacht und jede Antwort bestanden.** Eine gemachte Etappe kommt nach dem Abstand ihrer nächsten Stufe (3/7/14/30 Lerntage) wieder; fällt das in den Horizont, wird es als `neu_faellig` gezählt. Nicht berücksichtigt: Erlass und Flugtest-Sprünge (machen die Last kleiner), Fehler (machen sie größer), geplante Setzungen, Tage ohne Üben.

### Kopfwerte
| Feld | Bedeutung |
|---|---|
| `rueckstand_heute` | `uebertrag` von heute (am Vortag liegen geblieben, Näherung wie oben) |
| `rueckstand_vor_7` | `uebertrag` von Index 0 |
| `abbau_lerntage` | Zahl der Tage bis zum Übertrag 0 in der Simulation (höchstens 30); `null`, wenn der Rückstand in diesem Tempo nicht verschwindet |
| `faellig_7` | alle Wiederholungen, die heute bis Index 13 bearbeitet werden müssten: jetzt fällige + in der Simulation neu fällig |
| `schaffbar_7` | Summe `gemacht` der Simulation über dieselben 7 Tage |
| `schleifen_anzahl` | Etappen mit **3 oder mehr Fragen** (richtig + falsch + tipp) für **eine** Wiederholung oder mit `geoeffnet_am` (wieder aufgegangen). Braucht den neuen Zähler; zählt erst ab R2 und unterschätzt die Vergangenheit |
| `verteilung` | `{A,B,C,D,E}`: anstehende Wiederholungen (sitzende, nicht abgelegte Etappen) nach `wdh_stufe + 1` |

**Wort in der App** (Regel des Nutzers, in der App gebildet, nicht im Server): `rueckstand_heute = 0` → „im Takt“; `rueckstand_heute > rueckstand_vor_7` **und** `abbau_lerntage` leer oder über 7 → „Stau wächst“; sonst „leichter Stau“.

## 6. Tests (Nachbau)
`python3 -I tools/tests/wdh_r2_test.py` endet mit `OK`. Geprüft: Dateien auf dem Stand; Probe rollt zurück (Zustand, Funktionskatalog, Spalte); Einspielen ersetzt nur `karte_buchen`; Zweitlauf; kein Rückfall (Fehler, dieselbe Wiederholung, Stufe + 1, ein Stern); zweiter Fehler öffnet; Zähler über echte Wege (Runde, Tipp, Mischkarte, Flugtest-Weg, nicht fällig nicht, Wiederaufgehen summiert); Zähler an/aus gibt gleiche Karten; nur der Zähler-Trigger enthält `wdh_fragen`; Rücknahme per Schalter (alte Regel wirkt, Funktion unverändert, Zweitlauf); fremder Stand → Abbruch; Stand mit STUFE3-REGEL.

## 7. Offene Fragen
1. **Einstellungskatalog:** `wdh_rueckfall` und `wdh_fragen_zaehlen` fehlen in `tools/einstellungen_katalog.py` / `schule.regel_katalog`. Eintragen (Gruppe „wiederholung“, Schalter, Standard 0 bzw. 1)? Nicht Teil von R2.
2. **Alter Stand von `karte_buchen`:** ob live schon STUFE3-REGEL eingespielt ist, weiß das Paket nicht; es akzeptiert beide Stände. Die Funktionsquelle live habe ich nicht gesehen (nur die Repo-Nachrechnung, md5 `28265ece…` am 3.12.).
3. **Ältere Beobachtung (unverändert):** `karte_buchen` wertet **jede** falsche Antwort auf eine gelandete Etappe als Fehler der Wiederholung, auch wenn die Etappe nicht fällig ist (beim Üben). Das war so und bleibt so; unter der neuen Regel senkt es wenigstens die Stufe nicht mehr. Soll ein Fehler auf einer nicht fälligen Etappe künftig nichts auslösen?
4. **Rücknahme der Funktion:** Soll es zusätzlich ein Paket geben, das den Wortlaut von `karte_buchen` zurückspielt?
5. **`versuch`-Bereinigung:** Werden Zeilen in `schule.versuch` jemals gelöscht (wichtig für `aufgaben_bis/danach`)?
6. **Leiste:** Kalendertage oder Lerntage für die 15 Einträge (Abschnitt 5)?
