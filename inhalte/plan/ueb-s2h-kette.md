# UEB-S2H: Inventar der Kette von `api.schule_reise_karte` und Härtung

Stand 8.12.2026. Lebender Quelltext aller 45 Funktionen der Kette aus `pg_proc` gelesen (md5 der Fixtures: `tools/tests/ueb_s2h_live/manifest.json`), Aufrufgraph per Textsuche `schule.<name>(`. Nur gelesen, nichts geändert.

Kette: `api.schule_reise_karte` -> `ueb_s1_karte` -> `ueb_s2_karte` -> `reise_karte` (Kind- und Leiter-Basis); nur für Eltern/Lehrer zusätzlich `ueb_s2_etappen` (-> `ueb_s1_r3`, `ueb_s2_spruenge`, `versuch_wertung`, `karte_ziel`, `karte_wdh_in`, `lern_datum`) und `ueb_s2_wdh_tage` (-> `ueb_s1_wdh_tage`, `ueb_s2_schleifen`). Unter `reise_karte`: `rk_d_basis`, `thema_stufe`, `stufe_etappen`, `etappen_alle`, `nachbessern`(`_start`, `_folge_noetig`), `pflicht_lernziele` und kleine Hilfen.

## Aufteilung in zwei Pakete (Entscheidung des Projektleiters, 8.12.2026)
- **UEB-S2H** (zur Einreichung): vier Funktionen, die NUR im Eltern-/Lehrer-Pfad laufen: `ueb_s2_etappen`, `ueb_s2_schleifen`, `ueb_s1_r3`, `ueb_s1_wdh_tage`; dazu die Hilfsfunktionen `ueb_ganz`, `ueb_zaehler_zahl`, `ueb_zeit`. Datei: `supabase/migrations/20270103_ueb_s2h.sql`.
- **UEB-S2K** (vorbereitet, NICHT zur Einspielung freigegeben; betrifft Kind-Ansicht und zentralen Regelleser): `reise_karte`, `rk_d_basis`, `nachbessern`, `etappen_alle`, `stufe_etappen`, `wd_regel`; Hilfsfunktion nur `ueb_ganz` (gleicher Text wie in S2H, beide Pakete dürfen sie anlegen). Datei: `supabase/migrations/20270104_ueb_s2k.sql` (Dateikopf mit Freigabehinweis). Auslöser wären nur von Hand geschriebene unbrauchbare Werte in `einheit.inhalt`, `thema.klasse_fest` bzw. `schule.regel`.
- S2H, S2K und UEB-S3 sind voneinander unabhängig (alle Reihenfolgen getestet). Dieselbe Erzeugerdatei und dasselbe Testskript (`ueb_s2h_einspielen.py`, `ueb_s2h_test.py`, Teil S2K) bauen und prüfen beide.

### Beleg „nur Eltern-Pfad“ (Aufrufgraph, live gelesen)
Gesucht in `pg_proc.prosrc` ALLER Funktionen (alle Schemas), in Sichten, Triggern, Richtlinien und `cron.job` (nur SELECT):
| Funktion | wird aufgerufen von (ganz live) | Pfad |
|---|---|---|
| `ueb_s2_etappen` | nur `ueb_s2_karte`, und zwar NACH `if not coalesce(p_leiter, false) then return v; end if;` (Kind-Pfad kehrt vorher mit `reise_karte` zurück) | nur Leiter |
| `ueb_s2_schleifen` | nur `ueb_s2_wdh_tage` | nur Leiter (`ueb_s2_wdh_tage` wird nur in `ueb_s2_karte` nach demselben Return aufgerufen) |
| `ueb_s1_wdh_tage` | nur `ueb_s2_wdh_tage` | nur Leiter |
| `ueb_s1_r3` | `ueb_s2_etappen` und `ueb_s1_etappen` (siehe unten) | nur Leiter |
Kein Treffer in `karte_buchen`, `landung_speichern`, `karte_wdh_ereignis`, Triggern (`karte_wdh_zaehler` u. a.), Üben/Tests, `reise_karte` oder einer anderen Funktion, Sicht, Richtlinie, Cron-Aufgabe. Rückwärts: `ueb_s2_karte` wird nur von `ueb_s1_karte` aufgerufen, diese nur von `api.schule_reise_karte`; alle drei sind für `anon`/`authenticated` nicht direkt ausführbar.
**Nebenbefund:** `schule.ueb_s1_etappen(bigint)` (md5 prosrc `58d9a5d3dbfa679c5bc918cf8d42b404`) ist ein toter Rest aus UEB-S1: derselbe Quelltext mit den alten Casts (`wdh_erlass.erlassen`, `landung.am`, `wdh_stufe`), von NIEMANDEM aufgerufen, für `anon`/`authenticated` nicht ausführbar. Nicht gehärtet (nicht in der Kette); kann bei Gelegenheit ersatzlos gelöscht werden.

## Zusicherung (präzise)
**Nach UEB-S2H + UEB-S3 kann ein unbrauchbarer Wert in `karte_stand.wdh_fragen` und in den übrigen von den vier Funktionen gelesenen Feldern (`wdh_erlass`, `landung`, `gezaehlt`, Sterne-Bezug, Sicherungstabellen `wdh_rueckwirkung_sicherung`/`wdh_zurueckgabe_sicherung`) den Eltern-Überblick nicht mehr abbrechen.**
NICHT abgedeckt, bekannte Restrisiken:
| Restrisiko | Wer schreibt den Wert | Heute ein solcher Wert? | Schließt |
|---|---|---|---|
| `einheit.inhalt.etappen` keine Liste (trifft `reise_karte`, also auch die Kind-Ansicht; vorbestehend) | Importfunktionen (ohne Listenprüfung) oder von Hand | nein (SELECT-Vergleich: 105 von 105 Listen) | UEB-S2K |
| `thema.klasse_fest` mit Text/riesiger Zahl (`rk_d_basis`) | `thema_teilen_ausfuehren`/`tl_teilen` aus handgemachtem Plan, ohne Prüfung | nein (173 Werte, alle gültig) | UEB-S2K |
| `regel.wert` von Hand als Bruch/Text/zu große Zahl (`wd_regel`-Restzweig; trifft auch `ueb_s1_wdh_tage` über `wd_regel`) | nur SQL (die Seite prüft über `einst_setzen` gegen den Katalog; „innere Regeln“ nur per SQL) | nein (die 38 von `wd_regel` gelesenen Schlüssel alle gültig) | UEB-S2K |
| Zeitzonen-Text `lernender.zeitzone`/`lerntag.zeitzone` (ungültiger Name wirft in `at time zone`) | Anmeldung/Einstellungen bzw. `lerntag_aus_versuch` aus `lernender.zeitzone`, ohne CHECK | nein (0 ungültige) | späteres CHECK-Paket (z. B. gegen `pg_timezone_names`), schreibend, nicht Teil von S2H/S2K |
Hinweis: Hängt eine dieser Auslöser-Zeilen schon in der Kind-Ansicht (`reise_karte`), bricht auch `ueb_s2_karte(true, …)` ab, weil sie `reise_karte` aufruft. Die Selbstprüfung von S2H überspringt dann nur diesen Teil (Kind-Ansicht ist nicht Sache von S2H); der Test zeigt, dass diese vier Fälle nach S2H allein noch werfen (dokumentiertes Restrisiko) und nach S2K nicht mehr.

## Wer schreibt die gespeicherten Werte
| Wert | Schreiber | Prüfung davor |
|---|---|---|
| `karte_stand.wdh_fragen` | Trigger `karte_wdh_zaehler` (nur A–E, richtig/falsch/tipp, ganze Zahlen) | keine CHECK-Regel; von Hand beschreibbar |
| `karte_stand.landung`, `gezaehlt`, `wdh_erlass` | `landung_speichern`, `karte_buchen`, `karte_wdh_ereignis` (feste Texte, Zeiten aus `now()`) | keine CHECK-Regel |
| `regel.wert` | Seite über `einst_setzen` (Katalog `regel_katalog`: Typ, Bereich, Schritt; `einst_wert_fehler`) | geprüft für „einstellbar = ja“; die „inneren Regeln“ (z. B. `wdh_spruenge_max`, `wdh_erlass_*`) sind für die Seite gesperrt, nur per SQL |
| `einheit.inhalt` | `einheit_importieren`, `einheit_abgleichen`, `thema_teilen_ausfuehren`, `tl_teilen` (Importpaket) | keine Prüfung, dass `etappen` eine Liste ist |
| `thema.klasse_fest` | `thema_teilen_ausfuehren`, `tl_teilen` (aus dem Teilungsplan, von Hand gemacht) | keine Prüfung auf ganze Zahlen |
| `sterne.bezug`, `wdh_*_sicherung.vorher/nachher` | `karte_wdh_ereignis`, WDH-R1/R3-Läufe | keine CHECK-Regel |
| `regel_protokoll.alt/neu`, `testsitzung.aufgaben/ergebnis` | Trigger / Testfunktionen | in der Kette nur durchgereicht bzw. nicht gelesen |

Keine dieser Tabellen ist für `anon`/`authenticated` direkt beschreibbar (keine Tabellenrechte); Änderungen laufen über Funktionen oder von Hand. Wer „von Hand“ sagt, meint auch ein handgemachtes Paket: das ist der Fall, den dieses Paket abdeckt.

## Tabelle: alle 45 Funktionen
Bewertung: **werfen** = kann bei einem unerwarteten, aber gültigen JSON-/Textwert werfen (-> in UEB-S2H abgesichert); **nicht** = kann nicht werfen (Begründung); **vor** = vorgelagert geprüft (wo).

| Funktion | liest gespeichertes JSON / Text, rechnet | Bewertung |
|---|---|---|
| `ueb_s2_etappen` | `wdh_fragen` (richtig/falsch/tipp `::int`), `wdh_erlass.erlassen` (`::int` nach Regex ohne Längengrenze, dann Rechnungen mit int), `wdh_erlass.am`, `landung.am` (`::timestamptz`), `gezaehlt`-Werte, `sterne.bezug` (`::bigint`), `*_sicherung.vorher.wdh_stufe` (`::int`), `einheit.inhalt.etappen` (`jsonb_array_elements`) | **werfen**: gehärtet |
| `ueb_s2_schleifen` | `wdh_fragen` (`::int`, Summe) | **werfen**: gehärtet |
| `ueb_s1_r3` | `wdh_zurueckgabe_sicherung.nachher/vorher.wdh_stufe` `::int` ohne Prüfung | **werfen**: gehärtet |
| `ueb_s1_wdh_tage` | `landung.wieder_gelandet` (`::boolean`), `landung.am` (`::timestamptz`); `7 * v_max` (int) mit Regelwert | **werfen**: gehärtet (bigint, Text-/Zeitprüfung) |
| `reise_karte` | `einheit.inhalt.etappen` (`jsonb_array_elements`: Nicht-Liste wirft); übrige Casts auf eigene Ableitungen (`thema_stufe`, `rk_d_basis`) | **werfen**: gehärtet (Kind-Ansicht betroffen) |
| `rk_d_basis` | `thema.klasse_fest->>schulart` `::int`, dazu `+ 5` | **werfen**: gehärtet |
| `nachbessern`, `etappen_alle`, `stufe_etappen` | `einheit.inhalt.etappen` (`jsonb_array_elements`) | **werfen**: gehärtet |
| `wd_regel` | `regel.wert`: Zweig „sonst“ castet Text/Bruch/Zahl über int-Bereich (`1.5`, `"abc"`, `1e12` werfen) | **werfen** (nur bei handgemachter Zeile; EINST-WDH hat den Fall `5.0` schon gehärtet): gehärtet; Wert unbrauchbar -> Standardwert des Aufrufers |
| `ueb_s2_spruenge` | `regel_protokoll.alt/neu` und `wdh_test_sprung.am` nur durchgereicht (`jsonb_agg`), `abgelegt.bezug` Text; ruft `wd_regel` | **nicht**: keine Casts auf gespeicherte Werte; Verbraucher liest `am` aus getypter Spalte, `neu->>'w'` nur als Text; `wd_regel` gehärtet |
| `ueb_s2_wdh_tage` | `s.v->'anzahl'`, `s.v->'liste'` aus eigener Ableitung | **nicht**: nur Weitergabe |
| `ueb_s2_karte` | `(f->>'thema_id')::bigint`, `f->>'stufe'` aus der Antwort von `reise_karte` (bigint/Text, selbst erzeugt) | **nicht**: Werte stammen aus getypten Spalten der Funktion davor |
| `ueb_s1_karte`, `api.schule_reise_karte` | `p_daten->>'lernender_id'` `::bigint` (Anfrage-Eingabe, nicht gespeichert) | **nicht** (kein gespeicherter Wert; Unsinn in der Anfrage soll abgewiesen werden) |
| `thema_stufe` | nur Zählungen aus Tabellenspalten, `stufe_etappen`, `pflicht_lernziele` | **nicht**: keine JSON-Casts |
| `pflicht_lernziele` | `einheit.inhalt->'bewertung'`, `#>`, `jsonb_array_elements_text` | **nicht**: `jsonb_typeof(..) = 'array'` vor jedem Zugriff, `->`/`#>` auf Nicht-Objekte liefern NULL; im Nachbau mit Text/Zahl/Objekt/Nicht-Text-Listen geprüft |
| `nachbessern_start` | Argumente sind die Antworten von `reise_karte`/`nachbessern` (selbst erzeugt) | **nicht** |
| `karte_wdh_in`, `karte_faellig` | getypte Spalten; `lerntag.zeitzone`/`lernender.zeitzone` in `at time zone` | **nicht für JSON**; Text-Rest siehe unten (Zeitzone) |
| `karte_ziel`, `aufgabe_zaehlt`, `versuch_wertung`, `karte_sicher`, `reise_etappe_stand`, `flug_ohne_test`, `zusatz_eingeplant`, `thema_kann_schon`, `thema_kann_wdh`, `thema_einheit`, `nachbessern_folge_noetig`, `kind_s1_flug_gesetzt` | nur getypte Spalten; kein JSON | **nicht** |
| `lern_datum`, `heute_tag` | `at time zone coalesce(lernender.zeitzone, ..)` | **nicht für JSON**; Text-Rest siehe unten |
| `wdh_runde_groesse` | `wd_regel` (gehärtet), int-Vergleiche, `ceil(numeric)::int` mit `wd_regel`-Teiler >= 1 | **nicht**: Wert über `wd_regel`, kein Überlauf (Regelwerte nur bis 999 999 999) |
| `kind_gruppe`, `kind_zweig`, `pflicht_schluessel`, `lern_ich`, `wer_tn`, `ist_leiter`, `ist_lern`, `ist_plan`, `sieht`, `zugriff` | Text/Tabellenspalten, kein JSON | **nicht** |

Rest ausdrücklich NICHT JSON und nicht Teil von UEB-S2H: `lernender.zeitzone`/`lerntag.zeitzone` sind freier Text ohne CHECK; ein ungültiger Zonenname würde in `at time zone` werfen (live: 0 ungültige von allen Werten). `lerntag.zeitzone` schreibt nur `lerntag_aus_versuch` aus `lernender.zeitzone`. Vorschlag (eigenes, schreibendes Paket): CHECK gegen `pg_timezone_names`.

## Was UEB-S2H und UEB-S2K ändern (Diff unten; S2H = die ersten vier Funktionen, S2K = die übrigen sechs)
Drei Hilfsfunktionen (neu, nur lesend, werfen nie, `search_path` leer, für `public`/`anon`/`authenticated` gesperrt): `schule.ueb_ganz(text)` (1 bis 7 Ziffern -> int, sonst NULL), `schule.ueb_zaehler_zahl(jsonb)` (JSON-Zahl, ganzzahlig, 0 bis 1 000 000; fehlend/JSON null = 0 wie bisher; sonst NULL), `schule.ueb_zeit(text)` (ISO-Zeit, sonst NULL, mit Ausnahmefang).
Zehn Funktionen ersetzt (vier in S2H, sechs in S2K), nur an den Lese-/Cast-Stellen (Diff unten). Verhalten bei einem unzuverlässigen Zähler: die Etappe bleibt, die Fragenzahl dieser Wiederholung (`fragen`, `fragen_falsch`, `fragen_tipp` zusammen) ist `null` = „nicht gezählt“ (die App zeigt den Haken); bei den Schleifen zählt dieser Buchstabe nicht mit. Ungültige Zeit oder Nicht-Liste: wie „nicht vorhanden“. Regelwert unbrauchbar: Standardwert des Aufrufers. Sonst bleibt jede Antwort Byte für Byte gleich.

## Diff (alt -> neu)
### ueb_s2_etappen
```
-            and (ks.landung->>'am')::timestamptz = ks.sitzt_am) eigene,
+            and coalesce(schule.ueb_zeit(ks.landung->>'am') = ks.sitzt_am, false)) eigene,
-           case when jsonb_typeof(ks.wdh_erlass) = 'object' and (ks.wdh_erlass->>'erlassen') ~ '^[0-9]+$' then (ks.wdh_erlass->>'erlassen')::int else 0 end erl_n,
+           case when jsonb_typeof(ks.wdh_erlass) = 'object' then coalesce(schule.ueb_ganz(ks.wdh_erlass->>'erlassen'), 0) else 0 end erl_n,
-             select to_timestamp(substring(s.bezug from ':([0-9]+)$')::bigint) t from schule.sterne s
-              where s.lernender_id = p_l and s.grund = 'wdh' and s.bezug ~ ':[0-9]+$'
+             select to_timestamp(substring(s.bezug from ':([0-9]{1,10})$')::bigint) t from schule.sterne s
+              where s.lernender_id = p_l and s.grund = 'wdh' and s.bezug ~ ':[0-9]{1,10}$'
-    select k.einheit_id, k.lernziel, (s.vorher->>'wdh_stufe')::int alt
+    select k.einheit_id, k.lernziel, schule.ueb_ganz(s.vorher->>'wdh_stufe') alt
-     where k.rw and s.zurueck_am is null and s.nachher->'wdh_erlass'->>'am' = k.wdh_erlass->>'am' and (s.vorher->>'wdh_stufe') ~ '^[0-9]+$'),
+     where k.rw and s.zurueck_am is null and s.nachher->'wdh_erlass'->>'am' = k.wdh_erlass->>'am' and schule.ueb_ganz(s.vorher->>'wdh_stufe') is not null),
-             where case when x.value ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}' then x.value::timestamptz <= g.l_zeit else false end)::int n_at,
+             where coalesce(schule.ueb_zeit(x.value) <= g.l_zeit, false))::int n_at,
-           (select q.o from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality q(x, o)
+           (select q.o from schule.einheit e, jsonb_array_elements(case when jsonb_typeof(e.inhalt->'etappen') = 'array' then e.inhalt->'etappen' else '[]'::jsonb end) with ordinality q(x, o)
-           case when jsonb_typeof(r0.wdh_erlass) = 'object' and (r0.wdh_erlass->>'am') ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}' then (r0.wdh_erlass->>'am')::timestamptz end e_am
+           case when jsonb_typeof(r0.wdh_erlass) = 'object' then schule.ueb_zeit(r0.wdh_erlass->>'am') end e_am
-                       'fragen', case when jsonb_typeof(r.wdh_fragen) = 'object' and r.wdh_fragen ? chr(65 + i) and jsonb_typeof(r.wdh_fragen->chr(65 + i)) = 'object' then coalesce((r.wdh_fragen->chr(65 + i)->>'richtig')::int, 0) + coalesce((r.wdh_fragen->chr(65 + i)->>'falsch')::int, 0) + coalesce((r.wdh_fragen->chr(65 + i)->>'tipp')::int, 0) end,
-                       'fragen_falsch', case when jsonb_typeof(r.wdh_fragen) = 'object' and r.wdh_fragen ? chr(65 + i) and jsonb_typeof(r.wdh_fragen->chr(65 + i)) = 'object' then coalesce((r.wdh_fragen->chr(65 + i)->>'falsch')::int, 0) end,
-                       'fragen_tipp', case when jsonb_typeof(r.wdh_fragen) = 'object' and r.wdh_fragen ? chr(65 + i) and jsonb_typeof(r.wdh_fragen->chr(65 + i)) = 'object' then coalesce((r.wdh_fragen->chr(65 + i)->>'tipp')::int, 0) end,
+                       'fragen', case when w.z[1] is not null and w.z[2] is not null and w.z[3] is not null then w.z[1] + w.z[2] + w.z[3] end,
+                       'fragen_falsch', case when w.z[1] is not null and w.z[2] is not null and w.z[3] is not null then w.z[2] end,
+                       'fragen_tipp', case when w.z[1] is not null and w.z[2] is not null and w.z[3] is not null then w.z[3] end,
-                                                                                    when i = r.passed then 'dran' else 'spaeter' end st) s),
+                                                                                    when i = r.passed then 'dran' else 'spaeter' end st) s
+                       cross join lateral (select case when jsonb_typeof(r.wdh_fragen) = 'object' and r.wdh_fragen ? chr(65 + i) and jsonb_typeof(r.wdh_fragen->chr(65 + i)) = 'object' then array[schule.ueb_zaehler_zahl(r.wdh_fragen->chr(65 + i)->'richtig'), schule.ueb_zaehler_zahl(r.wdh_fragen->chr(65 + i)->'falsch'), schule.ueb_zaehler_zahl(r.wdh_fragen->chr(65 + i)->'tipp')] end z) w),
```

### ueb_s2_schleifen
```
-           coalesce((select max(coalesce((x.value->>'richtig')::int, 0) + coalesce((x.value->>'falsch')::int, 0) + coalesce((x.value->>'tipp')::int, 0))
+           coalesce((select max(coalesce(schule.ueb_zaehler_zahl(x.value->'richtig') + schule.ueb_zaehler_zahl(x.value->'falsch') + schule.ueb_zaehler_zahl(x.value->'tipp'), 0))
```

### ueb_s1_r3
```
-  execute $q$select coalesce(jsonb_object_agg(z.einheit_id::text || ':' || z.lernziel, jsonb_build_object('ret', greatest((z.nachher->>'wdh_stufe')::int - (z.vorher->>'wdh_stufe')::int, 0), 'am', z.am)), '{}'::jsonb)
+  execute $q$select coalesce(jsonb_object_agg(z.einheit_id::text || ':' || z.lernziel, jsonb_build_object('ret', greatest(schule.ueb_ganz(z.nachher->>'wdh_stufe') - schule.ueb_ganz(z.vorher->>'wdh_stufe'), 0), 'am', z.am)), '{}'::jsonb)
```

### ueb_s1_wdh_tage
```
-                  case when ks.gesetzt_am is null and ks.wdh_gesetzt_am is null and not coalesce((ks.landung->>'wieder_gelandet')::boolean, false)
-                            and (ks.landung->>'am')::timestamptz is not distinct from ks.sitzt_am
+                  case when ks.gesetzt_am is null and ks.wdh_gesetzt_am is null and not coalesce(ks.landung->>'wieder_gelandet' = 'true', false)
+                            and schule.ueb_zeit(ks.landung->>'am') is not distinct from ks.sitzt_am
-    'schaffbar_7', 7 * v_max, 'verteilung', jsonb_build_object('A', vt[1], 'B', vt[2], 'C', vt[3], 'D', vt[4], 'E', vt[5]), 'schleifen_anzahl', null);
+    'schaffbar_7', 7::bigint * v_max, 'verteilung', jsonb_build_object('A', vt[1], 'B', vt[2], 'C', vt[3], 'D', vt[4], 'E', vt[5]), 'schleifen_anzahl', null);
```

### reise_karte
```
-                   join (select x->>'lernziel' lz, x->>'titel' titel, o::int nr from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]')) with ordinality q(x, o)
+                   join (select x->>'lernziel' lz, x->>'titel' titel, o::int nr from schule.einheit e, jsonb_array_elements(case when jsonb_typeof(e.inhalt->'etappen') = 'array' then e.inhalt->'etappen' else '[]'::jsonb end) with ordinality q(x, o)
```

### rk_d_basis
```
-  select coalesce(jsonb_object_agg(t.id::text, coalesce((t.klasse_fest->>v_sa)::int, j.jahr) + v_plus) filter (where coalesce((t.klasse_fest->>v_sa)::int, j.jahr) is not null), '{}'::jsonb)
+  select coalesce(jsonb_object_agg(t.id::text, coalesce(schule.ueb_ganz(t.klasse_fest->>v_sa), j.jahr) + v_plus) filter (where coalesce(schule.ueb_ganz(t.klasse_fest->>v_sa), j.jahr) is not null), '{}'::jsonb)
```

### nachbessern
```
-    cross join lateral (select x->>'titel' titel, o::int nr from jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality q(x, o)
+    cross join lateral (select x->>'titel' titel, o::int nr from jsonb_array_elements(case when jsonb_typeof(e.inhalt->'etappen') = 'array' then e.inhalt->'etappen' else '[]'::jsonb end) with ordinality q(x, o)
```

### etappen_alle
```
- select array(select x->>'lernziel' from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) x where e.id = p_e) 
+ select array(select x->>'lernziel' from schule.einheit e, jsonb_array_elements(case when jsonb_typeof(e.inhalt->'etappen') = 'array' then e.inhalt->'etappen' else '[]'::jsonb end) x where e.id = p_e) 
```

### stufe_etappen
```
-  v_kat := array(select x->>'lernziel' from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) x where e.id = p_e);
+  v_kat := array(select x->>'lernziel' from schule.einheit e, jsonb_array_elements(case when jsonb_typeof(e.inhalt->'etappen') = 'array' then e.inhalt->'etappen' else '[]'::jsonb end) x where e.id = p_e);
```

### wd_regel
```
-  select coalesce((select case when jsonb_typeof(r.wert) = 'number' and (r.wert #>> '{}')::numeric = trunc((r.wert #>> '{}')::numeric)
-                          then (r.wert #>> '{}')::numeric::int else (r.wert #>> '{}')::int end
+  select coalesce((select case jsonb_typeof(r.wert)
+                          when 'number' then case when (r.wert #>> '{}')::numeric = trunc((r.wert #>> '{}')::numeric) and abs((r.wert #>> '{}')::numeric) <= 999999999 then (r.wert #>> '{}')::numeric::int end
+                          when 'string' then case when (r.wert #>> '{}') ~ '^-?[0-9]{1,9}$' then (r.wert #>> '{}')::int end
+                        end
```

## Nachweise
- Nachbau (lokales PostgreSQL, `tools/tests/ueb_s2h_test.py`): 45 Funktionen im LIVE-Wortlaut (md5 geprüft), Tabellen aus dem Live-Katalog, erfundene Daten. ALT und NEU Byte für Byte gleich für gültige Daten (Kinder mit sitzenden, erlassenen, per Flugtest bestandenen, wieder geöffneten, abgelegten, gesetzten Etappen, R3-Rückgabe, Rückwirkung, Etappen ohne Zähler) auf allen geänderten Pfaden. Negativfälle (jeder einzeln auf einer sitzenden Etappe mit `sitzt_am`): `richtig` 2147483648, 1e30, -1, 1.5, Text, Boolean, null, Dezimalform 3.0, 1000001; Buchstabe als Liste/Zahl; `wdh_fragen` als Liste/Zahl/null; unbekannter Buchstabe; ein Buchstabe schlecht und einer gut; drei Höchstwerte (1 000 000) in A und in A–E: `ueb_s2_etappen`, `ueb_s2_schleifen`, `ueb_s2_karte(true, …)` werfen nicht, alle übrigen Felder und Etappen sind bis auf die Fragenzahl identisch mit dem Lauf ohne den Wert, Kind-Ansicht unverändert. Dazu handgemachte Werte an allen übrigen Stellen (Zeiten, Erlass, `gezaehlt`, Sterne-Bezug, Sicherungen, Etappenliste keine Liste, Bewertung, Klasse, Regelwerte inklusive Grenzwerte).
- Mit UEB-S3 in beiden Reihenfolgen: Überblick komplett, nur `arten` fehlt bei kaputten Zählern; S3 allein (ohne S2H) bricht an der alten Kette ab.
- Echte Datenbank (nur SELECT, `tools/tests/aus/ueb_s2h_vergleich.sql`): alter und neuer Ausdruck über alle gespeicherten Werte: 0 Abweichungen an jeder Stelle (175 `karte_stand`-Zeilen, davon 23 Zähler-Einträge A–E; 741 `gezaehlt`-Zeiten; 81 `landung.am`; 317 Sterne-Bezüge; 77 + 11 Sicherungszeilen; 105 Einheiten; 173 Klassenwerte; 38 Regelwerte).
- Nach der Aufteilung (Test `tools/tests/ueb_s2h_test.py`, 1304 Prüfungen, OK; `ueb_s3_test.py` 196 Prüfungen, OK): S2H allein heilt die Zähler-/Zeit-/Erlass-/Sicherungsfälle (Überblick wirft nicht, bis auf die Fragenzahl der betroffenen Wiederholung byte-gleich); die vier K-Restrisiken werfen nach S2H allein noch (dokumentiert), nach S2K nicht mehr. Reihenfolgen S2H -> S3 -> S2K und S3 -> S2K -> S2H getestet; Rücknahme von S2H lässt S2K und S3 unberührt und umgekehrt.
- Echte Datenbank, nur SELECT: `ueb_s2h_vergleich.sql` (zehn Stellen) und `ueb_s2k_vergleich.sql` (klasse_fest 173, einheit.etappen 105, regel 38): überall 0 Abweichungen, 0 neu_null. Live-Stand der zehn Funktionen unverändert (alle ALT, keine Hilfsfunktionen, kein UEB-S3).
