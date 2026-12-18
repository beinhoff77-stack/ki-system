# Vorprüfung Phase S (Sichtbarschalten) – Tranche 3 und 4

Stand 18.12.2026. Nur lesend erhoben (SELECT an Supabase-Projekt sdgzwxiqcijxfpcjpydw, Schema schule; Funktionstexte per pg_get_functiondef; Pakete und App aus dem Zweig helfer-h3-t34, Commit bc0bdb78). Nichts eingespielt, nichts geschrieben. Dieser Bericht enthält nur Zählungen, keine Namen und keinen Werkstatt-Wortlaut.

Kennzeichnung: **[gemessen]** = heute an der Datenbank abgefragt; **[Code]** = aus Paket-, Funktions- oder App-Text abgeleitet; **[Annahme]** = nicht belegt.

## 0 Kurzfazit

1. Alle Vorbedingungen der sechs S-Pakete sind heute erfüllt **[gemessen]**: Funktionsbindung (103 Funktionen), Auslöser, Einheiten (freigegeben, Version 1, Inhalt wie "vor"), 304 neue Aufgaben unsichtbar mit den erwarteten Satz-Hashes, 546 Fehlbilder (Satz-Hash je Einheit gleich), Städte-Hashes je Land, keine GeoNames-Nummer schon vorhanden.
2. Null-/Leerprüfung **[gemessen]**: Für Kind 1, Kind 2 und das Testkonto sind alle Zählungen zu den neuen Aufgaben, zu den sechs Einheiten und den neun Etappen null (Versuche, Stände, Karten, laufende Tests, Misch-/Wiederholungszeilen, Sterne, Zusatzflug-Buchungen). Keine Sitzung läuft.
3. **Risiko Lernpause:** Beide Kinder haben heute noch Versuche abgegeben (Versuche in anderen Einheiten laufen). Paket S selbst bricht nur ab, wenn Verweise auf die neuen Aufgaben oder Stände der neun Etappen auftauchen; andere Einheiten stören nicht. Trotzdem Lernpause nach Manifest einhalten, sonst legt ein Lesen der Einheit (siehe 2.4) Stände zeitnah an.
4. Wirkung auf die Kinder heute **[gemessen + Code]**: Kein Kind hat in den sechs Einheiten eine Landung, einen Flugtest oder einen Stand. Es kann deshalb kein "sitzt"/gelandeter Zustand wieder aufgehen, kein Nachtragstest entstehen und kein Sterne-Bestand sich ändern.
5. Sichtbare Folgen: Flugtest-Fragen 8→10, 7→8, 8→10, 5→6, 11→13, 11→12 (wie erwartet). Kind 2 sieht in Klasse 8 die Prozent-Zahl des Schuljahrs leicht sinken (Nenner wächst um 2 Etappen), siehe 2.6.
6. **Abweichung von der Erwartung:** "Beide Kinder E85 als Zusatz" gilt nur als Route-Zeile (art = zusatz, offen). Die Zusatz-Logik der Funktionen (zusatz_eingeplant, Zusatzflug) greift für E85 nicht, weil das Thema (76) kein zusatz-Feld hat und die Route-Zeile art = zusatz ist; E85 zeigt für beide Kinder die Stufe "nicht_im_plan". Echter Zusatzflug im Sinne der Funktionen ist bei Kind 2 nur E307 (Thema 279, zusatz gym_by) und die nicht betroffene Einheit 306. Details 2.5.
7. Städte: alle neun Orte existieren, Koordinaten weichen von Online-Quellen um höchstens 2,4 km ab (alle unter 20 km). Befunde zu Reihenfolge und Schreibweise in Abschnitt 3.

## 1 Null-/Leerprüfung und Vorbedingungen

### 1.1 Zählungen heute (alle [gemessen], 18.12.2026)

Neue Aufgaben: 304 gesamt (Einheit 25: 63, 60: 35, 85: 67, 307: 35, 17: 71, 33: 33), davon 0 freigegeben, 304 Regelzeilen, 546 Fehlbilder (114 / 53 / 108 / 68 / 140 / 63), 0 Kennzeichnungen "nicht schwer", 0 Kann-Sätze der neun Etappen. Das entspricht dem Soll "nach U" im Manifest (Abschnitt 7) in allen Spalten; die komplette Abgleich-Abfrage (`h3_luecken_t3_abgleich_abfragen.sql`) lieferte je Einheit versuche_neu = 0, staende_neu = 0, laufende_tests = 0, neu_abweichend = 0.

Je Konto, getrennt, Anzahl Zeilen mit Bezug zu den sechs Einheiten oder den 304 Aufgaben:

| Zählung | Kind 1 | Kind 2 | Testkonto |
|---|---|---|---|
| Versuche auf den 304 neuen Aufgaben | 0 | 0 | 0 |
| Versuche auf irgendeiner Aufgabe der sechs Einheiten | 0 | 0 | 0 |
| karte_stand in den sechs Einheiten | 0 | 0 | 0 |
| lernziel_stand in den sechs Einheiten | 0 | 0 | 0 |
| Testsitzungen in den sechs Einheiten (alle Stati) | 0 | 0 | 0 |
| davon laufend; Sitzungen, die eine neue Aufgaben-ID enthalten | 0 / 0 | 0 / 0 | 0 / 0 |
| misch_ausgabe / wiederholung auf neuen Aufgaben | 0 / 0 | 0 / 0 | 0 / 0 |
| abgelegt, besprochen, flug_erstabschluss, zusatz_geschafft, rueckmeldung, wackelt_status (sechs Einheiten) | je 0 | je 0 | je 0 |
| Sterne mit Bezug auf die sechs Orte (block:58, 65, 68, 72, 91, 234) | 0 | 0 | 0 |

Alle Tabellen mit Spalten aufgabe_id, np_aufgabe_id, neue_aufgabe_id, ersetzt_test (aufgabe_nicht_schwer, aufgabe_vtest, cockpit_besprechung_etappe, cockpit_np_ausgabe, cockpit_np_erstwert, misch_ausgabe, rueckmeldung, versuch, wdh_runde_etappe, wiederholung) und alle Tabellen mit einheit_id und lernziel (abgelegt, besprochen, cockpit_beobachten, cockpit_besprechung_etappe, cockpit_np_ausgabe, karte_stand, lernziel_stand, misch_ausgabe, rueckmeldung, wackelt_status, wdh_*) wurden über information_schema gefunden und gezählt: überall 0. Route-Zeilen sind Plan, kein Fortschritt (siehe 2.5).

Allgemeiner Stand (nur Zählungen): Kind 1: 76 Karten, 75 sitzen; Kind 2: 141 Karten, 134 sitzen; Testkonto: 8 Karten, 7 sitzen – keine davon in den sechs Einheiten. Laufende Testsitzungen insgesamt: 0. Beide Kinder haben heute noch Versuche abgegeben.

### 1.2 Was die S-Pakete als Vorbedingung prüfen (Zeilen im Paket, Beispiel Einheit 85; die sechs Pakete haben je 24 `raise exception`, Zeile 80 überall "Versuche, Sitzungen oder Stände")

Datei `tools/tests/aus/h3_luecken_t3_e85_s_einspielen.sql`:

| Zeile | Prüfung (gekürzt) | Heutiger Stand |
|---|---|---|
| 21 | frische Transaktion (`pg_current_xact_id_if_assigned() is not null` bricht ab) | Sache des Aufrufers (Rahmen) |
| 24–27 | md5 von `uebung_pruefen_intern` = 2ae0d814… und `wdh_aufgabe_waehlen` = 2c3d5198… | beide gleich **[gemessen]** |
| 28–30 | md5 aller Funktionen in schule/api, die schule.aufgabe, aufgabe_regel oder aufgabe_fehlbild nennen, gleich `v_fn` (103) | 103 vorhanden, Gesamt-md5 gleich `t3_funktionen.json`; `v_fn` in allen sechs S-Paketen identisch zur Datei **[gemessen]** |
| 33 | alle 34 geprüften Tabellen vorhanden | 34 von 34 vorhanden **[gemessen]** |
| 34–35 | Auslöser-md5 der acht Tabellen = 1f900da7… | gleich **[gemessen]** |
| 36–39 | Thema hat genau diese eine Einheit; Zeile sperren | Themen 8, 37, 76, 279, 33, 63 haben je genau eine Einheit (25, 60, 85, 307, 17, 33), je genau ein Reise-Land mit art = flug **[gemessen]** |
| 40 | Einheit freigegeben, Version 1 | gleich **[gemessen]** |
| 42, 52 | Inhalt-md5 = Vorzustand (oder Paketzustand) | alle sechs gleich Vorzustand (z. B. 85: bf463299…) **[gemessen]** |
| 43–46 | Satz-md5 der neuen Aufgaben = erwarteter Zustand (unsichtbar / sichtbar) | alle sechs = "unsichtbar" (z. B. 85: 67, e4dbe7f6…) **[gemessen]** |
| 47–48 | Etappen im Inhalt passen zur Sichtbarkeit | 0 neue Etappen im Inhalt, Zustand 1 (unsichtbar) |
| 58 | Regeln = Zahl der Aufgaben; Fehlbilder = Zahl und Hash | alle sechs gleich (z. B. 85: 67 Regeln, 108 Fehlbilder, Hash 09a402d5…) **[gemessen]** |
| 59–60 | Reise-Land eindeutig | gleich **[gemessen]** |
| 62–66 | Städte-Hash des Landes = `v_st_alt`; GeoNames-Nummern der neuen Städte noch nicht in reise_stadt | alle sechs Länder gleich (z. B. Land 49: 4fcd2a4c…), 0 der 9 GeoNames-Nummern schon vorhanden **[gemessen]** |
| 67–80 | alle Tabellen mit aufgabe_id / np_aufgabe_id / neue_aufgabe_id / ersetzt_test: 0 Verweise; keine Testsitzung mit den Aufgaben-IDs; Tabellen mit einheit_id und lernziel: 0 Zeilen zu den neuen Etappen. Bei jedem Fund Abbruch | überall 0 **[gemessen]** (Tabelle 1.1) |
| 83 | Tabellen-Fingerabdrücke (34) vorher/nachher | Nachweis erst beim Lauf |
| 122 ff. | Schreibprüfung: je Tabelle nur erwartete Zeilen (z. B. 85: aufgabe 67, einheit 1, etappe_text 2, reise_stadt 10) | erst beim Lauf |

Ergebnis: Die Vorbedingungen sind heute erfüllt. **Nicht gemessen:** der Lauf selbst (Probe und Einspielen) an der echten Datenbank; die Transaktions-/Lock-Bedingungen (lock_timeout 3 s) hängen vom Zeitpunkt ab.

### 1.3 Schwachstelle der Vorbedingung

- Zeile 80 prüft nur Verweise auf die neuen Aufgaben und Zeilen der neuen Etappen (Lernziel). Sie prüft **nicht** Lerndaten der Kinder in den sechs Einheiten insgesamt. Das ist ausreichend, weil Pflicht/Kür-Zeilen der neuen Etappen erst durch das Lesen nach S entstehen; heute sind sie 0.
- Nach U bis S gilt: Das Testkonto darf unsichtbare Aufgaben beantworten (so gewollt am 17.12.). Heute 0 Versuche; S bricht ab, falls das zwischendurch geschieht.

## 2 S-Wirkungen

### 2.1 Was jedes S-Paket ändert **[Code]**

Je Einheit (Paket `h3_luecken_t3_e<ID>_s_einspielen.sql`), in einer Transaktion:

1. `schule.einheit`: Status kurz auf "geprueft", `inhalt` ersetzt (neue Etappen samt Karten, Reihenfolge, `bewertung` mit Pflicht/Kür), Status zurück auf "freigegeben". Die Zeile wird gesperrt (`for no key update`). Der Schutzauslöser `einheit_schutz` erlaubt das nur über den Zwischenstatus; Version bleibt 1 (geprüft: "Einheitszeile außer inhalt verändert" bricht ab).
2. `schule.aufgabe`: `freigegeben = true` für die neuen Aufgaben (63 / 35 / 67 / 35 / 71 / 33 = 304).
3. `schule.etappe_text`: je neuer Etappe ein Kann-Satz (2 / 1 / 2 / 1 / 2 / 1 = 9 Zeilen).
4. `schule.reise_stadt`: je neuer Etappe eine Stadt (9 Zeilen) und neue Reihenfolge der vorhandenen Etappen-Städte des Landes (Reihenfolge so, dass sie mit den Etappen im Inhalt laufen; zwischenzeitlich +1000 gegen Konflikte). Schreibprüfung Einheit 85: 10 Zeilen.
5. `schule.aufgabe_nicht_schwer`: 11 Kennzeichnungen (25: 2, 60: 2, 85: 0, 307: 2, 17: 3, 33: 2).
Nicht geändert: Regel, Fehlbilder (liegen schon durch U), Kinderdaten, Routen, Sterne. Alle anderen Tabellen sind per Fingerabdruck (34 Tabellen) abgesichert.

Neue Etappen und Pflicht/Kür für gym_by (aus `inhalt.bewertung` der Pakete, gegengerechnet):

| Einheit | Etappen vorher→nachher | Pflicht gym_by | Kür gym_by | neue Etappen | neue als |
|---|---|---|---|---|---|
| 25 | 8→10 | 8→10 | 0 | gerundet, klammer | Pflicht |
| 60 | 7→8 | 6→7 | 1 | exp_log | Pflicht |
| 85 | 8→10 | 8 | 0→2 | explizit, erkennen | Kür |
| 307 | 5→6 | 0 | 5→6 | verschiebung_eigenschaften | Kür (Thema ist für gym_by ohnehin Zusatz) |
| 17 | 11→13 | 8→10 | 3 | parallelenschar, sachaufgabe | Pflicht |
| 33 | 11→12 | 5 | 6→7 | bedingung_lesen | Kür |

### 2.2 Wer liest diese Felder (Serverfunktionen) **[Code]**

Gelesen wird (a) `einheit.inhalt` (`etappen`, `bewertung.lernziele_pflicht`, `lernziele_vertiefung`, `pflicht_je_schulart`), (b) `aufgabe.freigegeben`, (c) `reise_stadt`/`etappe_text`. Die 103 gebundenen Funktionen lesen aufgabe/regel/fehlbild; für Inhalt und Pflicht sind es insbesondere:

- Inhalt/Etappen: `etappen_alle`, `etappe_jetzt`, `stufe_etappen`, `pflicht_lernziele`, `lernziele_anlegen`, `einheit_lesen_intern`, `etappen_stand`, `thema_stufe`, `reise_karte`, `flug_abschluss`, `schuljahr_fluege_alle` (→ `schuljahr_stand`), `lehrplan_thema`, `lehrplan_matrix`, `cockpit_lesen`, `test_bereit`, `test_starten_intern`, `zusatz_gelandet`, `zusatz_plan_json`, api: `schule_plan_lesen`, `schule_uebersicht`, `schule_lehrplan_uebersicht`, `schule_inhalt_lesen`, `schule_lernstand`, `schule_konto`.
- Sichtbarkeit der Aufgaben: `einheit_lesen_intern`, `etappen_stand`, `mischkarten`, `wdh_aufgabe_da`, `wdh_aufgabe_waehlen(_np0)`, `nachtest_auswahl`, `test_starten_intern`, `test_bereit`, `karte_ziel`, `karte_typen_noetig`, `karte_schwer_noetig`, `uebung_pruefen_intern`.
- Städte: `reise_karte` (Join `reise_stadt` mit den Etappen des Inhalts über das Lernziel), `flug_abschluss`.
- App: Die Edge-Funktion `supabase/functions/lernen-api/index.ts` ist ein reiner Aufruf-Durchleiter (Liste erlaubter RPC-Namen), liest keine dieser Felder selbst. `lernen-welt.js` enthält nur Weltkarten-Umrisse. Die App-Logik ist `lernen.js` (liest `etappen`, `pflicht`, `staedte`, `test_bereit`, `zusatz_plan`, `sterne_flug`, `fluege`/`etappen` der Schuljahr-Prozente).

### 2.3 Sterne **[Code, nichts gemessen außer Zählungen]**

- Vergabe nur durch Ereignisse der Kinder: `sterne_aus_versuch` (10 bzw. 5 je richtiger Übung, Bonus), `sterne_aus_test` (20 je Testpunkt), `landung_bonus` (80 / 40 / 10 je Landung einer Etappe), `sterne_aus_route` und `zusatz_geschafft_buchen` (je 100 für Ort bzw. Zusatzflug, je Block einmal). S schreibt keine Sterne und ändert keinen Stern-Bestand.
- Anzeige: `flug_abschluss` summiert Sterne über Aufgaben des Themas (nur wo Versuche existieren). Heute 0 Sterne mit Bezug zu den sechs Orten **[gemessen]**.
- Folge für spätere Flüge: Jede neue Etappe bringt zusätzlich Landung-Bonus (bis 80) und eine Flugtest-Frage (max. 20 Sterne je Frage) in einen Flug. Ein später bestandener Flugtest/Ort (100 Sterne) ändert sich nicht.

### 2.4 Pflicht/Kür, Plan und Route der Kinder **[gemessen + Code]**

- Die Route (Plan) liegt je Ort (Block), nicht je Etappe; S ändert sie nicht. Heute **[gemessen]**:
  - Kind 2: Ort von Einheit 17 (Block 72): normal, offen, Thema 33 im Plan (ausgelassen ist nur Thema 78); Ort von Einheit 307 (Block 234): normal, offen, Thema 279 als Zusatz eingeplant; Ort von Einheit 85 (Block 65): art = zusatz, offen. Orte von 25, 60, 33: entfernt.
  - Kind 1: nur Ort von 85 (art = zusatz, offen); die Orte von 17, 25, 33, 60 sind entfernt; 307 hat keine Zeile.
  - Testkonto: keine Zeile in den sechs Orten.
  - Damit trifft die Erwartung "Kind 2 bekommt E17 und E307 in den Plan" schon heute zu und ist von S unabhängig.
- Etappen-Ebene (Pflicht je Kind): `pflicht_lernziele` nimmt für gym_by (beide Kinder; Gruppe = gym_by) zuerst `pflicht_je_schulart.gym_by`, sonst `lernziele_pflicht`. Gemessen vorher: Pflicht-Etappen 8 / 6 / 8 / 0 / 8 / 5 für 25 / 60 / 85 / 307 / 17 / 33, aus Paket-Inhalt nachher 10 / 7 / 8 / 0 / 10 / 5 (Tabelle 2.1).
- Neue Zeilen in `lernziel_stand` entstehen erst, wenn ein Kind (oder der Start eines Tests) die Einheit liest (`lernziele_anlegen`, `test_starten_intern`, `einheit_lesen_intern`; diese Funktionen schreiben und wurden **nicht** aufgerufen). Das ist beabsichtigt und löscht nichts: bestehende Zeilen bleiben, Kinder haben 0 Zeilen.

### 2.5 Zusatzflug **[gemessen + Code]**

- Echter Zusatzflug im Sinne der Funktionen (`zusatz_eingeplant`): Thema hat `zusatz` für die Gruppe des Kindes und eine Plan-Route (art = normal). Gemessen: bei Kind 2 Thema 279 (E307, 5 → 6 Etappen nach S, 0 gelandet) und Thema 278 (E306, nicht betroffen); Kind 1 und Testkonto: keine. `zusatz_geschafft` gibt es für niemanden (0 Zeilen).
- E85: Beide Kinder haben für Block 65 eine Route-Zeile art = zusatz (offen). Die Funktionen `thema_stufe`, `zusatz_eingeplant`, `zusatz_plan_json`, `schuljahr_fluege_alle` verlangen art = normal bzw. ein `zusatz`-Feld am Thema; Thema 76 hat keines. Gemessen: E85 hat für alle drei Konten Stufe "nicht_im_plan", ist für gym_by auch nicht im Schuljahr-Prozent (kein Jahrgang für gym_by). Die route-Zeile art = zusatz wirkt nur in `reiseoptionen` (Ausschluss als "nächster Ort") und wird an die App als "route" durchgereicht. Folge: Die beiden neuen Kür-Etappen von E85 erscheinen auf der Reisekarte (Flug mit 10 statt 8 Etappen, Städte), zählen aber für niemanden im Plan oder im Prozent. Das Manifest (Abschnitt 5.10) simuliert für 85 einen Zusatzflug im Nachbau (Thema als Zusatz); in der echten Datenbank ist das für E85 nicht der Fall. Gleiches Ergebnis nach S (Plan und Zusatz-Eigenschaft ändert S nicht).
- Für E307 bei Kind 2 gilt nach S: `zusatz_gelandet` bleibt false (0 Etappen gelandet, vorher wie nachher); `zusatz_plan_json` zeigt etappen = 6 statt 5. Ein später bereits geschaffter Zusatzflug bliebe geschafft, würde aber "5 von 6" zeigen (Nachbau-Messung im Manifest, hier nicht neu gemessen).

### 2.6 Flugtest-Fragen, Flugtest-Bereitschaft, Schuljahr-Prozent

**Flugtest-Fragen** (Formel aus `test_starten_intern`, Schalter `verstehen_test_an` = 1; die neuen Aufgaben haben keinen aufgabe_vtest-Eintrag, je neuer Etappe genau 1 Testaufgabe **[gemessen]**):

| Einheit | heute [gemessen] | nach S [Code, +1 je neuer Etappe] | erwartet |
|---|---|---|---|
| 25 | 8 | 10 | 10 |
| 60 | 7 | 8 | 8 |
| 85 | 8 | 10 | 10 |
| 307 | 5 | 6 | 6 |
| 17 | 11 | 13 | 13 |
| 33 | 11 | 12 | 12 |

**Landbarkeit der neuen Etappen** (SELECT mit der Logik von `karte_ziel` / `karte_typen_noetig`, ohne Filter auf freigegeben): für alle neun Etappen Ziel 6, Typen 2, mindestens 8 Aufgaben Stufe 3 (darunter 0–3 nicht schwer) – gleich den Werten im Paket (`landbar`). Je Etappe 1 Test-, 3 Korrektur-, 6 Sicherungs-, 2 Bonus-Aufgaben **[gemessen]**.

**Flugtest-Bereitschaft (test_bereit)** **[Code; Nachbau-Befund im Manifest 5.2]:** Der erste Flugtest verlangt, dass alle Etappen der Einheit geschafft sind, auch Kür. Heute für alle drei Konten und alle sechs Einheiten: `test_bereit` = false, Testart blocktest, offene Etappen = alle Etappen der Einheit (5 bis 11) **[gemessen]**. Nach S wächst diese Liste um die neuen Etappen (auch die Kür-Etappen von 85, 307, 33). Das ist die offene Entscheidung "Kür sperrt den ersten Flugtest" (Manifest 14, §3), kein Fehler von S.

**Nachtragstest / Rückfall:** Kein Konto hat einen bestandenen Flugtest oder eine gelandete Etappe in den sechs Einheiten **[gemessen]** (0 Testsitzungen, 0 Karten, 0 Stände). Damit: kein Nachtragstest, kein Flug springt von "erledigt" auf "läuft", kein Ort wird wieder "nicht abgeschlossen", keine "sitzt"-Etappe geht wieder auf. Der Mechanismus (Pflicht-Zeile "offen" nach bestandenem Flugtest) wirkt nur bei vorhandenem Flugtest **[Code, Nachbau-Messung im Manifest 5.3/5.4]**. Nicht im Zusammenhang mit S: Kind 2 hat 134 von 141 Karten sitzend; 7 sind nicht sitzend (in anderen Einheiten) – von S nicht berührt.

**Schuljahr-Prozent (Klassen-Ansicht der Kinder und Eltern)** **[gemessen vorher, Rechnung nachher aus der Formel von `schuljahr_stand`]:** Der Nenner "alle Etappen der Pflicht-Flüge der Klasse" wächst:

| Klasse (gym_by) | betroffene Einheit | Nenner Etappen insgesamt vorher→nachher | Nenner Pflicht vorher→nachher |
|---|---|---|---|
| 8 | 17 (+2 Pflicht) | 102 → 104 | 97 → 99 |
| 9 | 25 (+2 Pflicht), 33 (+1 Kür) | 108 → 111 | 88 → 90 |
| 10 | 60 (+1 Pflicht) | 63 → 64 | 58 → 59 |
| 7 | 307 (Zusatz, nicht im Pflicht-Nenner) | Pflicht unverändert, Zusatz +1 | – |

Für Kind 2 Klasse 8 (gelandet 44 von 102, Pflicht 43 von 97): angezeigtes Prozent 43 → 42, Pflicht-Prozent 44 → 43 **[abgeleitet; die gelandeten Etappen stammen aus anderen Einheiten]**. Kind 1 und alle anderen Klassen: 0 gelandet, bleiben 0. Klasse 9 und 10 haben bei Kind 2 keine gelandeten Etappen → 0 vor und nach S. Einheit 85 ist für gym_by in keiner Klasse enthalten.

### 2.7 Anzeige für Eltern/Lehrer

`api.schule_plan_lesen` zählt je Thema "neu" = nicht freigegebene Aufgaben; heute zeigt das für die sechs Einheiten 63 / 35 / 67 / 35 / 71 / 33. Nach S 0. Die Funktionen `schule_inhalt_lesen` und `schule_lehrplan_uebersicht` zeigen die Aufgaben dann als freigegeben **[Code]**.

### 2.8 Einhaltung der Erwartungen (Zusammenfassung)

| Erwartung | Befund |
|---|---|
| Kind 2 bekommt E17 und E307 in den Plan | gilt schon heute (Route-Zeilen), unabhängig von S [gemessen] |
| beide Kinder E85 als Zusatz | nur Route-Zeile art = zusatz; funktional "nicht_im_plan", nicht im Zusatzflug-Mechanismus (2.5) |
| Flugtest-Fragen 8→10, 7→8, 8→10, 5→6, 11→13, 11→12 | bestätigt (Formel + gemessene Aufgabenzahlen) |
| keine gelandete/"sitzt"-Etappe geht wieder auf | bestätigt: 0 Karten in den sechs Einheiten [gemessen] |
| Sterne unverändert | bestätigt: S schreibt keine Sterne, 0 Sterne mit Bezug zu den sechs Orten [gemessen] |

Nicht simuliert (Begründung): Die Lesefunktionen mit simulierten Werten aufzurufen war nicht möglich, ohne zu schreiben (die Funktionen lesen die echte Tabelle `einheit`/`aufgabe`; ein Test mit geänderten Daten bräuchte eine Transaktion mit Schreibzugriff). Stattdessen: Funktionstexte gelesen, mit den Paketwerten gegengerechnet (Pflicht-Listen, Etappenzahlen, karte_ziel/typen mit Filter ohne `freigegeben`, Schuljahr-Nenner). Der vollständige Wirkungsnachweis ist der Nachbau des Manifests (Abschnitt 5, 230 Funktionen md5-gleich).

## 3 Städte (neun Etappen)

Quelle der Liste: S-Pakete (`v_x.staedte`), GeoNames-Nummern, Position = Platz in der Etappenfolge des Landes nach S. Online-Gegenprüfung 18.12.2026 über Wikipedia-Seiten (Abruf aus Zwischenspeicher, Datum der Kopie in der Antwort) und, wo Wikipedia keine Koordinate lieferte, über Koordinaten-Verzeichnisse (geodatos.net, Wikipedia-Spiegel, NGA GeoNames Server, GeoNames-Seite des Verwaltungsbezirks). Distanz = Großkreisentfernung DB zu Online-Wert.

| Einheit | Etappe | Platz | Ort (Land) | DB: Breite / Länge | Online: Breite / Länge | Abweichung | Quelle |
|---|---|---|---|---|---|---|---|
| 25 | gerundet | 2 | Bucheon (Südkorea, Gyeonggi) | 37,49889 / 126,78306 | 37,500 / 126,783 | 0,1 km | Wikipedia |
| 25 | klammer | 3 | Goyang (Südkorea, Gyeonggi) | 37,65639 / 126,835 | 37,65639 / 126,835 | 0 km | geodatos.net, NGA GeoNames Server; Wikipedia nennt keine Koordinate, bestätigt Land und Lage am Stadtrand von Seoul |
| 60 | exp_log | 8 | Al-Ain (VAE, Abu Dhabi) | 24,19167 / 55,76056 | 24,2075 / 55,74472 | 2,4 km | Wikipedia |
| 85 | explizit | 1 | Sumgait (Aserbaidschan) | 40,58972 / 49,66861 | 40,58972 / 49,66861 | 0 km | Wikipedia (Spiegel), geodatos.net |
| 85 | erkennen | 5 | Göyçay (Aserbaidschan) | 40,65055 / 47,74219 | 40,65306 / 47,74056 | 0,3 km | Wikipedia "Goychay (city)", geodatos.net |
| 307 | verschiebung_eigenschaften | 6 | Tébessa (Algerien) | 35,40417 / 8,12417 | 35,400 / 8,117 | 0,8 km | Wikipedia |
| 17 | parallelenschar | 9 | Aksaray (Türkei) | 38,37255 / 34,02537 | 38,37417 / 34,02889 | 0,4 km | Wikipedia |
| 17 | sachaufgabe | 12 | Çankırı (Türkei) | 40,59995 / 33,6153 | 40,59861 / 33,61917 | 0,4 km | Wikipedia |
| 33 | bedingung_lesen | 10 | Mount Isa (Australien, Queensland) | -20,72523 / 139,49727 | -20,7261 / 139,4938 | 0,4 km | Wikipedia |

Befund: Alle neun Orte existieren; größte Abweichung 2,4 km (Al-Ain, Mittelpunkt vs. Stadtpunkt), alle weit unter 20 km. Land passt in allen Fällen zum Reise-Land der Einheit (Südkorea, VAE, Aserbaidschan, Algerien, Türkei, Queensland). Keiner der GeoNames-Nummern 1838716, 1842485, 292913, 584923, 586427, 2477461, 324496, 749748, 2065594 ist in reise_stadt schon vorhanden **[gemessen]**. Die GeoNames-Nummern selbst wurden online nicht Stück für Stück aufgerufen; sie stützen sich auf die übereinstimmenden Koordinaten (für Sumgait, Göyçay, Goyang wörtlich gleich zu den GeoNames-Werten in den Verzeichnissen).

Hinweise (keine Fehler):
1. Mount Isa liegt etwa 780 km landeinwärts von Townsville und Cairns (Nachbarn in der Etappenfolge 9 und 11): Auf der Reisekarte ein langer Sprung ins Landesinnere; beabsichtigt oder nicht entscheiden. Al-Ain (Platz 8, 118 km von Fudschaira) und Tébessa (Platz 6, 169 km von Annaba) sind unauffällig.
2. Schreibweise: Neue Namen gemischt (englisch Sumgait, aserbaidschanisch Göyçay, französisch Tébessa, englisch Mount Isa), vorhandene Orte desselben Landes teils deutsch (Schamachy, Gandscha, Scheki). Reine Stilfrage.
3. Reihenfolge Aserbaidschan: Sumgait wird Platz 1 vor Baku (30 km), alle weiteren rücken; Göyçay (Platz 5) liegt 38 km von Gabala (Platz 6), 77 km von Scheki: passt.
4. Goyang (Südkorea): 1842485 ist der Orts-Punkt; der Verwaltungsbezirk Goyang-si hat die Nummer 1842486 (Koordinate 37,667 / 126,833, Differenz unter 2 km) – kein Befund.

## 4 Offene Punkte und Risiken (Reihenfolge nach Gewicht)

1. **Lernpause einhalten:** Beide Kinder sind heute noch aktiv. Rohdaten-Sicherung vor S erneut ziehen und zurücklesen (Manifest 7, Schritt 4), danach die Abgleich-Abfrage: versuche_neu = staende_neu = laufende_tests = 0.
2. **Kein Lauf an der echten Datenbank** (Probe fehlt): Zeilen-Sperren, `statement_timeout` 120 s und die Abruf-Kette `net.http_get` sind nur im Nachbau getestet (Manifest 12). Die Probe (`PROBELAUF bestanden`) vor dem Einspielen je Einheit fahren.
3. **E85 und Zusatz:** Erwartung "E85 als Zusatz" ist funktional nicht erfüllt (2.5). Wenn E85 für die Kinder wirklich als Zusatzflug laufen soll, müsste Thema 76 ein `zusatz`-Feld bekommen (nicht Teil von S) – Entscheidung des Projektleiters. Ohne diese Änderung bleiben die neuen E85-Etappen für beide Kinder "nicht im Plan".
4. **Schuljahr-Prozent Kind 2, Klasse 8** sinkt um 1 Punkt (2.6); ankündigen, damit es nicht als Fehler gelesen wird.
5. **Kür sperrt den ersten Flugtest** (Manifest 14, §3): Mit S wächst die Zahl der Etappen, die vor dem ersten Flugtest gelandet sein müssen, auch bei den Kür-Etappen von 85, 307 und 33. Heute ohne Wirkung (keine Landungen), aber nach S für alle neuen Kinder des Schuljahrs relevant.
6. **Funktionsbindung** bricht bei jeder Änderung an einer der 103 Funktionen ab (Wertungssperre u. a.). Zwischen heute und S kein Werkstatt-Update einspielen oder Liste neu erzeugen.
7. **Mount Isa** (780 km Sprung im Landesinneren) bewusst entscheiden.
8. Nicht geprüft: Anzeige in der App selbst (Browser); Rücknahme-Pakete (nur Kopfzeile gelesen); Verhalten der Funktionen mit tatsächlich freigegebenen neuen Aufgaben bei einem Kind mit Stand (nur Nachbau).
