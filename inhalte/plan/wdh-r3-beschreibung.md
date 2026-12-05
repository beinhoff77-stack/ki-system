# WDH-R3 „Zurückgeben“ – verlorene Wiederholungs-Stufen einmalig zurück

Stand 05.12.2026. Gebaut und im Nachbau getestet, **nicht eingespielt**. Aufbauend auf WDH-R1 (Zweig `helfer-wdh-r1b`, Commit 2097475b): Erzeuger, Sperr-Muster und Tests sind dessen Vorbild. Der Datenbank-Stand (Zahlen, keine Namen) kommt aus dem Eingang vom 5.12.

## Ursache (an den Funktionsquellen gelesen)
`schule.plan_setzen_intern` (jüngste Fassung `20261120_lb3_kann_wiederholen.sql`) ruft je betroffenem Flug eine von drei Funktionen auf; jede legt einen Schnappschuss `{einheit_id, lernziel, vorher: karte_lage(k)}` je Karte in `route_aenderung.ereignis -> 'karten'`:

| Aufruf aus dem Plan-Schritt | Funktion (jüngste Fassung) | Wirkung auf eine **sitzende** Karte |
|---|---|---|
| Aktion „Wieder in die Wiederholung“ (`wieder_wdh_themen`) | `flug_wieder_wdh` (LB-3) | `wdh_stufe` 0, `wdh_fehler` 0, `wdh_ab` jetzt, `wdh_lerntage` 1, `faellig_am` +1 Tag. **Ohne Warnung, für alle sitzenden Etappen des Flugs.** |
| Flug neu auf „Kann er – aber wiederholen“ (`kann_wdh_themen`) | `flug_wdh_setzen` (LB-3 Nachbesserung, WD-4-Ersetzung: `wdh_lerntage` = Staffeltag) | dasselbe, auch für selbst gelandete Etappen (Muss 1) |
| Flug aus „Kann er – aber wiederholen“ genommen (oder Ort fällt aus dem Plan) | `flug_wdh_zuruecknehmen` (LB-3 Nachbesserung) | gesetzte Etappen: bleibt gelandet nur, wenn selbst gelandet oder nach der Landeregel gelandet; **sonst wieder offen** (`sitzt` falsch, Stufe 0, Takt weg) |

`wdh_sprung` und `wdh_erlass` fasst **keine** der drei an. Das Zurücksetzen sieht man an `wdh_ab`: Es steht danach auf der Zeit des Protokolleintrags (gleiche Transaktion, `now()`).

## Was das Paket tut
- **Einträge** werden über ihre **Merkmale** gefunden (`anlass 'plan'`, mindestens eine Karte mit `vorher.wdh_stufe > 0`) **und** gegen die erwarteten Zahlen geprüft: ids, Einheiten, Zahl der **Elemente** in `karten[]` (Elemente mit `vorher = null` zählen mit, sind aber nie Kandidaten; die Meldung nennt auch die Zahl mit vorher-Objekt), Zahl der Karten mit Stufe > 0, Summe der Stufen, Zeit (UTC), Kopf (`entfernt`, `wieder_offen`, `karten_zurueck`, `fertig_durch_abwahl`), nicht zurückgenommen, Kind-Zuordnung (272 = Kind-ID 1, 274 und 108 = Kind-ID 2, hart). **Jede Abweichung, auch ein zusätzlicher Eintrag mit verlorener Stufe, bricht ohne Änderung ab.**
- **Je Etappe:** verloren = `vorher.wdh_stufe`; **neu = min(4, heutige Stufe + verloren)**. Nie ablegen, nie senken.
- **Nur Etappen,** die heute sitzen, seit dem Eintrag nicht neu gelandet sind (`sitzt_am` gleich `vorher.sitzt_am`), nicht abgelegt sind, nicht in der heutigen **offenen** Runde stehen (`wdh_runde.fertig_am` leer, Eintrag unbearbeitet) und deren Zurücksetzen nachweisbar ist (`wdh_ab` nicht vor dem Eintrag; sonst wäre z. B. bei „gelandet geblieben“ gar nichts verloren gegangen). Übersprungene meldet die Probe mit Grund (`schon`, `abgelegt`, `neu_gelandet`, `nicht_gelandet`, `ohne_wdh_ab`, `kein_reset_nachweis`, `in_runde`, `obergrenze`).
- **Fälligkeit nie früher als bisher** – dieselbe Regel wie WDH-R1: Differenz der Standardabstände (1, 3, 7, 14, 30) zwischen neuer und heutiger Stufe. Nicht fällig: `wdh_lerntage` + Differenz, `faellig_am` + Differenz Tage, `wdh_ab` bleibt (Altweg ohne Lerntage: nur `faellig_am`). Schon fällig: `wdh_ab` = jetzt, `wdh_lerntage` = Differenz, `faellig_am` = jetzt + Differenz. Selbstprüfung: keine Etappe nachher fällig, die vorher nicht fällig war; je Kind nicht mehr fällige als vorher.
- **Geändert werden nur** `wdh_stufe`, `wdh_lerntage`, `faellig_am` und – nur bei schon fälligen Etappen – `wdh_ab`. Das Paket prüft danach, dass **alle anderen Spalten aller Karten aller Kinder** unverändert sind (das schließt `wdh_fragen` aus WDH-R2 ein).

## Sterne – ausdrücklich: keine
An den Stern-Regeln geprüft (`karte_wdh_ereignis`, jüngste Fassung `20261217_wd6_wiederholung_gezielt.sql`):
- Sterne für Wiederholungen werden **nur bei einer Antwort** gebucht (`new.richtig > old.richtig`, bestanden): `wdh:<einheit>:<lernziel>:<Epoche von wdh_ab>`, einmalig je Beginn (`on conflict do nothing`). Das Kind hat sie für die damals bestandenen Wiederholungen bekommen. Nach dem Zurücksetzen bekam es für die neuen Wiederholungen **neue** Sterne (anderer Beginn, anderer Bezug) – es wird also nichts doppelt gebucht, aber auch nichts nachgebucht.
- Das Paket ändert weder `richtig` noch `falsch`: Der Trigger kehrt bei diesem UPDATE sofort zurück („keine Antwort“), bucht nichts; das Paket enthält keine Sterne-Anweisung (Test) und prüft Zahl und Summe aller Sterne vorher/nachher.
- **Erlass-Sterne** gibt es für diese Etappen nicht (der Vermerk `wdh_erlass` besagt, dass der Erlass schon behandelt ist).
- **Nebenwirkung, nicht belegt:** `karte_sicher` hängt an `wdh_stufe >= 4` (plus Mischkarte/Nachtest). Etappen auf Stufe 4 können „sicher“ werden, ein Ort danach „abgeschlossen“; die Ort-Sterne bucht der Trigger `route_sterne` einmal je Ort beim nächsten Plan-Speichern. Dessen Quelle liegt nicht im Repo; Annahme: Der Ort war vor dem Zurücksetzen schon fertig, die Ort-Sterne sind dann schon gebucht.

## `wdh_sprung` und `wdh_erlass`: unverändert, begründet
`flug_wieder_wdh` und die anderen beiden lassen beide Felder stehen. Die zurückgegebene Stufe schließt Sprünge ein, die früher gegeben wurden; `wdh_sprung` zählt sie weiterhin, die Obergrenze `wdh_spruenge_max` je Landung bleibt gültig. Ein Ändern würde einen zweiten Erlass erlauben (Doppelung). Der Vermerk der Korrektur steht in der eigenen Sicherungstabelle, nicht in `wdh_erlass`.

## Sicherung
Eigene Tabelle **`schule.wdh_zurueckgabe_sicherung`** (lauf `wdh_r3`; je Etappe Protokoll-id, verlorene Stufen, die vier Spalten vorher/nachher, `zurueck_am`). Begründung gegen die R1-Tabelle mit `lauf = 'wdh_r3'`: R3 muss in **jeder** Reihenfolge laufen, auch ohne R1 (die R1-Tabelle entsteht erst mit R1) und ohne deren Spalten `teil`/`sterne_*`; eine zweite Anlage aus R3 könnte mit einer nachgebesserten R1-Definition kollidieren. RLS an, keine Rechte für Clients.

## Wahl der Einträge (Paketkopf)
`v_wahl bigint[] := '{272}'` – **Standard nur 272**. Zum Mitnehmen die Zeile von Hand ändern (`'{272,274}'`, `'{272,274,108}'`); nur die drei geprüften ids sind erlaubt. Die Probe meldet **auch die nicht gewählten** Einträge („ok x/y von n/m [Gründe]“); damit lässt sich vorab sehen, was 274 und 108 tun würden. Dieselbe Datei als Probe: `tools/tests/aus/wdh_r3_probe.sql`.

### Klärung 274 und 108
Fakt: Die drei Funktionen schreiben denselben Schnappschuss; **der Eintrag sagt nicht, welche Funktion lief.** Aus dem Eintrag allein ist die Absicht nicht zu lesen. Die Probe (Gründe je Etappe) liefert den Rest.
- **274** (Kind 2, Einheit 93, 7 gesetzte Etappen, 3 mit Stufe, Summe 5, `wieder_offen 1`): `wieder_offen` zählt Orte, die vom Stand „fertig“ zurück auf „offen“ gingen. Das passiert, wenn ein Flug **aus „Kann er – aber wiederholen“ genommen** wird (oder ein Flug zurück in den Plan kommt). Passend dazu der Schnappschuss nur gesetzter Etappen = `flug_wdh_zuruecknehmen`. **Annahme (nicht belegt):** der Lehrer hat den Flug bewusst auf „Lernen“ zurückgestellt. Dort werden unbelegte gesetzte Etappen **absichtlich wieder offen** gemacht (Stufe weg, Takt weg). Das Paket gibt dann ohnehin nichts zurück, weil die Etappen nicht mehr sitzen (`nicht_gelandet`) oder neu gelandet sind (`neu_gelandet`). Bei Kind 2 bekamen die gesetzten Etappen außerdem schon mit WDH-R1 Teil B zwei Wiederholungen vor. **Empfehlung: nicht mitnehmen.**
- **108** (Kind 2, Einheit 2, 8 Karten, 1 mit Stufe 2, `fertig_durch_abwahl 1`, 20.11. 12:53, am Tag der Einführung der Funktion): `fertig_durch_abwahl` zählt Orte, die in diesem Schritt „fertig“ wurden – es sagt **nicht**, dass dieser Flug abgewählt wurde (Abwählen allein erzeugt gar keinen Schnappschuss). Ein Schnappschuss entsteht nur durch die drei Funktionen. **Annahme:** ein früher Versuch mit der neuen Funktion; Verlust 2 Stufen bei einer Etappe. **Empfehlung: nicht mitnehmen**, außer die Probe meldet `E108 ok1/2` und der Nutzer bestätigt, dass das Zurücksetzen nicht gewollt war.
- **272** (Kind 1, Einheit 1, 13 Karten, 12 mit Stufe, Summe 30; in derselben Minute folgt eine zweite Planänderung mit nur Stufe 0): eindeutig ungewollt (Stand des Datenbank-Eingangs). **Standard.**

## Verträglichkeit mit WDH-R1 und WDH-R2 (Nachbau, getestet)
Angenommen werden alle Zustände, in denen die vier Funktions-md5 (wie R1) stimmen und außer `karte_wdh_ereignis` höchstens `karte_wdh_zaehler` (R2) als UPDATE-Trigger ohne Spaltenliste steht:

| Zustand | R3 |
|---|---|
| weder R1 noch R2 | läuft |
| nur R1 | läuft; Sicherung `wdh_r1` unverändert |
| R1, dann R2 (geplante Reihenfolge) | läuft; `karte_wdh_zaehler` bleibt zugelassen, `wdh_fragen` bleibt überall `{}` (im Test nachgewiesen, dazu die Selbstprüfung „keine andere Spalte geändert“) |
| nur R2 | läuft |
| offener R1-Anspruch bei den zurückzugebenden Etappen (n > 0) | **Abbruch** |
| fremder UPDATE-Trigger ohne Spaltenliste oder auf die geänderten Spalten | **Abbruch** |
| md5 einer der vier Funktionen weicht ab | **Abbruch** |
| erwartete Einträge fehlen/weichen ab oder ein weiterer Eintrag mit verlorener Stufe existiert | **Abbruch** |

**Obergrenze und Doppelung (Test, alle Reihenfolgen):** R3 und R1 lesen die **heutige** Stufe und deckeln beide bei 4; R3 schreibt `wdh_sprung`/`wdh_erlass` nie, R1 begrenzt über `wdh_sprung` (2). Ergebnis: Stufe ≤ 4, Sprung ≤ 2, kein Stern doppelt, nie früher fällig; R1>R3, R3>R1 und R1>R3>R1 liefern dieselben Stufen.

**Entscheidung R1/R3 (Projektleiter, Nachricht 1459): Zurückgegebene Etappen bekommen keinen nachträglichen R1-Erlass – richtig und gewollt.** Hintergrund (Fakten, an der echten Datenbank gelesen): Live läuft R1, dann R2, dann R3. Eine von der Planänderung zurückgesetzte Etappe stand bei R1 auf Stufe 0 und fiel durch („Stufe ≥ 1“). Von den Etappen des Eintrags 272 haben 11 die Landungsart „ohne Angabe“; für sie gibt es nach den R1-Regeln (Erlass nur bei eigener Landung mit Art direkt oder sauber) **in keiner Reihenfolge** einen Erlass. Die eine Etappe mit Art „sauber“ ist neu gelandet und wird von R3 ausgelassen. Die Entscheidung hat damit bei den echten Daten keine Wirkung.
**Harte Prüfung:** Die Probe meldet **„R1-Anspruch offen: n“** (Etappen, die R3 zurückgäbe und die nach den R1-Regeln – eigene Landung, Art direkt oder sauber, nicht gesetzt, nicht wieder gelandet, Vermerk `vor_wd6` oder kein Vermerk – einen Erlass gehabt hätten, ihn aber wegen Stufe 0 nicht bekamen). **Das Einspielen bricht ohne Änderung ab, wenn n > 0** (dann muss neu entschieden werden). Im Test mit Probe und Abbruch belegt.
**Befund zu R1/R2 (im Nachbau bestätigt):** `wdh_r1_einspielen.sql` bricht **nach R2** mit „Trigger auf schule.karte_stand reagiert auf die geänderten Spalten“ ab (`karte_wdh_zaehler` hat keine Spaltenliste). Für R3 ist das ohne Folge (R3 lässt den Trigger zu); ein R1-Zweitlauf nach R2 ginge nicht, wird aber durch die Entscheidung oben nicht gebraucht.

## Sperren, Abbruch (Gegenprüfungen 1452 und 1459)
**Reihenfolge:** (1) Zeile des Kindes in `schule.lernender`, je aktivem Kind aufsteigend, `FOR NO KEY UPDATE`; (2) Rundensperre je Kind; (3) alle Karten der Kinder `FOR UPDATE` (Kind, Einheit, Lernziel); **erst danach** werden Protokoll, Eignung und Stufen gelesen (Protokoll also nach dem Erwerb der Kind-Sperre neu). `READ COMMITTED` wird geprüft; `lock_timeout` 3 s, Sperrkonflikt = Abbruch ohne Änderung (die Sicherungstabelle entsteht dann nicht). Abbruch auch, wenn ein betroffenes Kind in den letzten 15 Minuten geantwortet hat oder ein Test läuft (Einspielen, Probe **und** Rücknahme; die Rücknahme nimmt dieselbe Reihenfolge).
**Warum diese Reihenfolge deadlock-frei ist** (Quellen): `plan_setzen_intern` (LB-3, auch der Rückgängig-Weg im selben Schritt) nimmt zuerst `lernender` `FOR UPDATE`, dann Karten je Flug (`FOR UPDATE`), keine Rundensperre. `wdh_runde_holen`, Neuverteilung und Rückweg der Staffel (WD-5) nehmen die Rundensperre, dann alle Karten des Kindes in derselben Reihenfolge, keine Kind-Zeile. `karte_buchen` (H-Muss), `versuch_test_wdh` (WD-6) und `misch_buchen` (UPDATE der Karte) nehmen nur ihre eigene Karte. Jeder Weg nimmt also höchstens Kind < Runde < Karte und nie umgekehrt; R3 folgt derselben Ordnung. **Planspeichern und R3 sind je Kind serialisiert** (beide Arten kollidieren): Ein Planschritt, der vor unserer Sperre fertig ist, ist beim Lesen sichtbar; einer, der später kommt, wartet bis zum Ende von R3 und setzt dann unter eigenem Protokolleintrag zurück.
**Abweichung von `plan_setzen_intern` mit Grund:** R3 nimmt `FOR NO KEY UPDATE` statt `FOR UPDATE`. Der Antwortweg fügt Zeilen mit Fremdschlüssel auf `lernender` ein (z. B. `abgelegt`, `wdh_runde`; Sterne je nach Live-Definition) und holt dafür eine Schlüssel-Freigabe der Kind-Zeile, **während er seine Karte hält**. Gegen `FOR UPDATE` wartete er auf uns, wir auf seine Karte: Deadlock. `FOR NO KEY UPDATE` kollidiert mit `FOR UPDATE` des Plans (nötig), nicht mit der Schlüssel-Freigabe. (Ob live jede dieser Tabellen den Fremdschlüssel trägt, ist nicht an der Datenbank geprüft; im Repo tragen ihn mindestens `abgelegt` und `wdh_runde`.)
**Jüngerer Eintrag:** Hat nach dem behandelten Eintrag ein jüngerer Plan-Eintrag **dieselbe Karte** mit Stufe > 0 erneut zurückgesetzt, wird die Karte übersprungen (`spaeter_zurueckgesetzt`): Der spätere Verlust ist ein eigener Fall, und das Paket soll keine Stufe zurückgeben, die ein späterer Schritt schon wieder genommen hat. Ein jüngerer Eintrag mit Stufe 0 (wie die zweite Planänderung in derselben Minute bei 272) ist harmlos und stört nicht. Ein jüngerer Eintrag, der nicht zu den erwarteten ids gehört, bricht ohnehin ab.
**Konkurrenztests im Nachbau** (zweite Verbindung, **echtes** `plan_setzen_intern`, `flug_wieder_wdh`, `flug_wdh_setzen`, `karten_wiederherstellen` aus den Migrationen; `ort_stand` und `lernziele_anlegen` Stummel, `flug_wdh_setzen` in der Fassung vor WD-4): (a) Planspeichern hält die Kind-Sperre → R3 bricht nach 3,0 s mit Sperrkonflikt ab, nichts geändert, keine Sicherungstabelle; nach dem Planschritt bricht R3 wegen der neuen Eintragsmenge ab. (b) R3 hält die Sperren → Planspeichern wartet 3,0 s, sieht danach Stufe 4 im Schnappschuss (R3 war vollständig durch), setzt dann den Flug mit eigenem Eintrag zurück; ein zweiter R3-Lauf bricht ab. Nichts ist halb. (c) Plan-Rückgängig wartet auf R3, stellt danach die Lage vor dem Eintrag her (ganz, nicht halb), markiert den Eintrag als zurückgenommen; R3 bricht danach ab. Dazu der echte Antwortweg (Versuch → `karte_buchen`) vor und während R3 wie zuvor.

## Probe-Meldung (bis 1200 Zeichen), je Kind wie R1
`K<id> E<Etappen>/S<Stufen> <alt>><neu>:<Zahl>,… fäl<vorher>><nachher> rd<Runde vorher>><nachher> in(1-5/6-10/11-20/>20) a/b/c/d>a/b/c/d`; danach je Eintrag `E<id>[(nicht gewählt)] ok<Etappen>/<Stufen> von <Karten mit Stufe>/<verlorene Stufen> [Gründe]`. Beispiel Nachbau: `K1 E2/S5 0>2:1,1>4:1 fäl5>4 rd5>4 in(1-5/6-10/11-20/>20) 1/0/0/1>0/1/0/2`.

## Rücknahme
`tools/tests/aus/wdh_r3_ruecknahme.sql`: **teilweise** – nur Etappen, deren vier Spalten noch genau „nachher“ entsprechen; veränderte werden gemeldet und bleiben. Gleiche Sperre wie das Einspielen. Keine Gegenbuchung, weil keine Sterne gebucht wurden. Zweitlauf ändert nichts. Ein erneutes Einspielen nach der Rücknahme ist nicht vorgesehen (Sicherungszeilen bleiben).

## Dateien
| Datei | Inhalt |
|---|---|
| `tools/tests/wdh_r3_einspielen.py` | Erzeuger (`--pruefen`, `--variante` nur für Tests) |
| `tools/tests/wdh_r3_test.py` | Nachbau-Test |
| `supabase/migrations/20261230_wdh_r3.sql` = `tools/tests/aus/wdh_r3_einspielen.sql` | Einspielen |
| `tools/tests/aus/wdh_r3_probe.sql` | Probe, rollt alles zurück |
| `tools/tests/aus/wdh_r3_ruecknahme.sql` | Rücknahme |
| `inhalte/plan/plan-warnung-entwurf.md` | Teil 2: Warnung beim Ändern des Lehrplans (Entwurf, nicht gebaut) |

## Grenzen des Tests (Fakten)
- Der Nachbau stellt die Protokolleinträge mit den **echten** Funktionen `flug_wieder_wdh` und `flug_wdh_zuruecknehmen` aus den Migrationen her. `flug_wdh_setzen` läuft im Planweg-Test in der Fassung vor der WD-4-Staffelung (Stummel für `lernziele_anlegen`).
- Die Tabelle `route_aenderung` steht in **keiner** Migration im Repo; ihre Spalten stammen aus dem Datenbank-Eingang (`id, lernender_id, route_id, akteur, anlass, alt_position, neu_position, ereignis, am`). `route_sterne` (Trigger) und `wdh_runde_groesse` sind im Repo nicht lesbar bzw. im Nachbau nicht vorhanden.
- Kind-IDs: Kind 1 = ID 1, Kind 2 = ID 2 (hart geprüft; bei Abweichung Abbruch).
