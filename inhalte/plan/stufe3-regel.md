# STUFE3-REGEL – zu leichte Stufe-3-Aufgaben zählen nicht als „schwere Aufgabe“ für die Landung

Stand 03.12.2026, gebaut, **nicht eingespielt**; nachgezogen nach den Live-Lese-Abfragen vom 3.12. (siehe unten). Entscheidung des Nutzers vom 3.12. Grundlage ist die Zweitdurchsicht (`inhalte/plan/stufe3-zweitdurchsicht.md`, Liste `inhalte/plan/stufe3-nicht-schwer.json`): 384 Aufgaben, die beide Leser als zu leicht werten (alle Übung, Typ `fehler`).

## 1. Wo heute entschieden wird, dass die schwere Aufgabe erfüllt ist (Repo-Migrationen)
- **Gesetzt** wird `karte_stand.schwer_ok` an genau einer Stelle, in `schule.karte_buchen`. Die Stelle wird nur bei einer eigenen Lösung (richtig ohne Tipp) und nur bei einer Aufgabe erreicht, die in der Etappe zum ersten Mal als Nachweis zählt (`gezaehlt`):
  `if a.stufe = 3 and (a.typ is null or a.typ in (…schwere Typen…)) then k.schwer_ok := true; end if;`
  - Eingeführt in W150-6 (`20261116_w150_sitzt_regel_6_mit_schwer.sql`, damals nur `stufe = 3`);
  - Typ-Bedingung seit W150-F (`20261118_w150_f_stufen_typ_bonus.sql`);
  - als ganze Funktion in T1/H-Muss (`20261118_w176_t1_punkteregel.sql`, `20261119_w176_h_muss.sql`);
  - spätere Textersetzungen (LB-3, NB-S/NB-S2, FT-S) ändern andere Stellen von `karte_buchen`.
- **Zurückgesetzt** wird `schwer_ok` nur beim Wiederöffnen einer Karte (W150-6, Zeile `k.schwer_ok := false`).
- **Geprüft** wird `schwer_ok` in der Landeregel `schule.karte_landet` (LB-3, FT-S, VTEST-S): `(schwer_ok or not karte_schwer_noetig(einheit, lernziel))`. `karte_schwer_noetig` (W150-6, FT-S) fragt, ob es in der Etappe eine freigegebene, zählende Stufe-3-Übung gibt.
  - `karte_buchen` ruft die Landeregel an der Stelle `if not v_war_gelandet and schule.karte_landet(k) then` (VTEST-S prüft diese Stelle).
- **Angezeigt** wird `schwer_ok` in `etappen_stand` (Tempo-S1, VTEST-S) und an der Karte (W150-6, FT-S). Das ist nur Lesen.
- **Tests:** Flugtest-Gutschrift und „kann schon“ setzen `sitzt` direkt, nicht `schwer_ok`. Testantworten laufen nicht über die Stelle (`karte_buchen` bucht nur Übung). Andere Setzer gibt es im Repo nicht.

## 2. Gewählte kleinste Änderung
- Neue Tabelle `schule.aufgabe_nicht_schwer` (aufgabe_id, Register-Schlüssel, Grund, Quelle). Die Aufgaben selbst bleiben unverändert.
- Neue Funktion `schule.aufgabe_schwer_zaehlt(aufgabe)`. Ergebnis wahr, außer wenn alle drei gelten: der Schalter ist an, die Aufgabe steht in der Tabelle und ihre Etappe hat noch eine andere echte schwere Aufgabe (Schutzregel, siehe 4).
- `schule.karte_buchen` wird an **genau der Stelle, an der `schwer_ok` gesetzt wird**, um `and schule.aufgabe_schwer_zaehlt(a)` ergänzt (Markierung `-- STUFE3-REGEL`). Das Paket ersetzt nur diese eine Stelle im live vorhandenen Text: genau einmal vorhanden, sonst Abbruch.
- **Unverändert:** `karte_landet`, `etappen_stand`, `karte_schwer_noetig` und alle übrigen Funktionen. Die vtest-Pakete, die den Text von `karte_landet`/`etappen_stand` verlangen, sind damit nicht betroffen.
- **Harte Bindung:** Live-md5 von `karte_buchen` vor dem Einspielen = `28265ece5fe8745fd0d985a1a4312488` (Lese-Abfrage 3.12.). Im Zweitlauf muss das Zurückersetzen der einen Stelle genau diesen Stand ergeben, sonst bricht das Paket ab.
- **Folge:** Der md5 von `karte_buchen` ändert sich. Ein künftiges Paket, das den md5 von `karte_buchen` als Vorbedingung bindet, braucht den neuen Wert. Paket und Probe melden „md5 alt -> neu“.
- **Schalter:** `schule.regel` `stufe3_nicht_schwer_an`; 1 = Regel wirkt, 0 = wie bisher. **Standard 0** (STUFE3-REGEL-C, Urteil 1391): Das Hauptpaket legt die Regel mit 0 an, eingeschaltet wird nur mit dem getrennten Einschalt-Paket (siehe 5). Fehlt die Zeile, gilt 0.
- **Neu (STUFE3-REGEL-C):** Funktion `schule.stufe3_uebungen_markieren(jsonb)` und Feld `schwer_zaehlt` je Übung in `schule_einheit_lesen` (siehe 5). Dafür wird `schule.einheit_lesen_intern` an **genau einer Stelle** der Rückgabe geändert: `'uebungen', v_ueb,` -> `'uebungen', schule.stufe3_uebungen_markieren(v_ueb),`.
  - **Harte Bindung** wie bei `karte_buchen`: Stelle genau einmal und Live-md5 vor dem Einspielen = `842c0310caf98465077cae45738db520` (Lese-Datei `stufe3_regel_einheit_lesen.sql`, 3.12.: Stelle alt 1, neu 0). Im Zweitlauf und im Einschalt-Paket muss das Zurückersetzen der einen Stelle genau diesen Stand ergeben.
  - **Rechte (live 3.12.):** `api.schule_einheit_lesen(text, jsonb)` ist `security definer`, Eigentümer postgres, und ruft `einheit_lesen_intern` (nicht secdef, Eigentümer postgres). Die ganze Kette läuft also im Recht von postgres; `revoke from public` auf `stufe3_uebungen_markieren` und `aufgabe_schwer_zaehlt` stört nicht. Die Rolle `council_mcp` hat im Repo nur Rechte auf `api.*`-Funktionen, nie auf `schule.*` direkt – sie braucht die Hilfsfunktionen nicht.
  - **Folge:** Der md5 von `einheit_lesen_intern` ändert sich; das Paket meldet „el alt -> neu“. Die alten Pakete W150-F und AB-S, die diese Stelle als Anker benutzen, würden bei einem erneuten Lauf mit „nicht gefunden“ abbrechen (nichts geändert). Sie sind eingespielt und werden nicht wiederholt.
  - `etappen_stand`, `karte_landet`, `test_starten_intern` und `aufgabe_anzeige` bleiben unverändert.

## 3. Karten, die schwer_ok schon mit einer jetzt zu leichten Aufgabe erfüllt haben
- **Gelandete Etappen bleiben gelandet.** Nichts wird aberkannt; die Regel gilt für künftige Buchungen.
- **Nicht gelandete Karten mit `schwer_ok` allein aus zu leichten Aufgaben** (erkannt über `karte_stand.gezaehlt`, Schutzregel-Etappen ausgenommen):
  - **(a) bleibt** – das Hauptpaket ändert keine Karte. Die Karte kann ohne echte schwere Aufgabe landen; das betrifft höchstens die Karten, die die Lese-Datei zählt.
  - **(b) zurücksetzen** – eigenes Paket `stufe3_regel_zuruecksetzen.sql` mit Probe, nur nach Entscheidung. Es setzt `schwer_ok = false` nur bei nicht gelandeten Karten und hält jede in `schule.stufe3_regel_zurueck` fest (Rücknahme möglich).
  - **Live 3.12.:** 0 nicht gelandete Karten betroffen (gelandet: 3, alle Kind-ID 2 – bleiben). Variante (b) ist **nicht nötig, Stand 3.12.**; es bleibt bei (a). Das Zurücksetz-Paket bleibt im Repo, falls sich das ändert.
  - **Empfehlung (vor dem Live-Ergebnis):** (b), wenn die Zahl klein ist. Dann gilt die Regel auch für Karten, die noch auf dem Weg sind; das Kind braucht nur eine weitere echte schwere Aufgabe. Nachteil: Ein schon angezeigtes „schwer erfüllt“ verschwindet. Bei vielen betroffenen Karten (a).
  - **Grenze:** `gezaehlt` gibt es seit H3. `schwer_ok` aus der Zeit davor ist nicht zuzuordnen und bleibt in beiden Varianten.
- Lese-Datei `stufe3_regel_karten_lesen.sql`: Zahl gelandet / nicht gelandet je Kind (nur IDs) und die nicht gelandeten Karten.

## 4. Etappen ohne verbleibende schwere Aufgabe
- **Lese-Datei** `stufe3_regel_etappen_lesen.sql`: je Etappe die Aufgaben, die `schwer_ok` setzen können (Übung, freigegeben, zählend, Stufe 3 mit schwerem Typ, Einheit geprüft/freigegeben), davon zu leicht, verbleibend.
  - Ausgabe: Etappen mit verbleibend 0 (Schutzregel) und mit weniger als 4 verbleibend.
  - Die Zweitdurchsicht zählte aus den Dateien 21 Etappen mit weniger als 4 verbleibenden Stufe-3-Aufgaben.
- **Schutzregel** (in der Funktion): Hat eine Etappe keine verbleibende schwere Aufgabe, zählt dort weiter jede Stufe-3-Aufgabe mit schwerem Typ. Ein Kind kann also nie wegen der Liste am Landen gehindert werden.
- **Altfall, unabhängig von dieser Regel:** Eine Etappe mit Stufe-3-Übungen nur ohne schweren Typ verlangt nach `karte_schwer_noetig` eine schwere Aufgabe, die keine Aufgabe setzen kann. Die Lese-Datei zählt solche Etappen nicht mit; bei Bedarf eigener Schritt.

## 5. Schnittstelle für die App (STUFE3-REGEL-C, Urteil 1391) – für den App-Helfer
**Anlass:** Die App wählt die „schwere Bordkarte“ heute selbst nach `stufe`/`typ` (lernen.js `lernIstSchwer`, `lernWaehleKern` Teil `schwer`) und verspricht „Fast geschafft: noch eine schwere Bordkarte richtig“ (`e.schwerNoetig && !e.schwerOk`). Mit der Regel könnte sie eine gelistete Aufgabe anbieten, deren richtige Lösung `schwer_ok` nicht setzt – das Versprechen wäre falsch.

**Feld:** `schule_einheit_lesen` -> `uebungen[]` (daraus liest `lernEtappen` die Aufgaben einer Etappe) hat je Übung zusätzlich `schwer_zaehlt: true|false`.
- `true` heißt: Eine richtige Lösung dieser Aufgabe erfüllt die schwere Aufgabe der Etappe (`schwer_ok`), genau nach der Regel in `karte_buchen`: Stufe 3, schwerer Typ (`rueckwaerts, verknuepfen, begruenden, fehler, transfer, parameter, pruefung` oder ohne Typ), zählender Rechenbeleg (`aufgabe_zaehlt`) und `schule.aufgabe_schwer_zaehlt` (Liste, Schalter, Schutzregel).
- `false` bei allen anderen (Stufe 1/2, Knobel, Stufe 3 ohne schweren Typ, `zaehlt = nein`, bei Schalter 1 gelistete Aufgaben einer Etappe mit verbleibender schwerer Aufgabe).
- Bei **Schalter 0** gilt `schwer_zaehlt` = genau die heutige Regel. Die gelisteten Aufgaben haben dann `true`; es ändert sich nichts außer dem neuen Feld.
- Der Wert wird bei **jedem** Aufruf frisch berechnet (Server speichert nichts zwischen).

**Alter Server (Feld fehlt):** Hat eine Übung kein Feld `schwer_zaehlt` (Server ohne STUFE3-REGEL), verhält sich die App wie heute (`lernIstSchwer(x) && x.zaehlt !== 'nein'`). Unterscheidung: `typeof x.schwer_zaehlt === 'boolean'`.

**Was die App tun soll:**
1. **Auswahl:** Die schwere Bordkarte (Teil `schwer` in `lernWaehleKern`) nur aus Übungen mit `schwer_zaehlt === true` wählen, wenn das Feld da ist. Die übrigen Bedingungen (nicht die letzte, nicht gelöst, `ex(x)`) bleiben.
2. **Markierung:** Drei Punkte / Titel „schwer“ (`lernStufeZeichen`) und jede andere Anzeige „schwere Aufgabe“ an `schwer_zaehlt === true` binden, wenn das Feld da ist. Eine gelistete Stufe-3-Aufgabe ist dann nicht „schwer“ markiert (die Stufe darf weiter angezeigt werden, aber ohne „schwer“).
3. **Versprechen:** „noch eine schwere Bordkarte richtig“ nur zeigen, wenn es in der Etappe mindestens eine Übung mit `schwer_zaehlt === true` gibt, die die App anbieten kann (nicht gelöst; nicht Bonus). Sonst nicht diese Zeile, sondern die allgemeine.
4. **Schutzfall:** Die Schutzregel im Server sorgt dafür, dass eine Etappe mit schweren Aufgaben nie ohne `schwer_zaehlt === true` dasteht (hat sie keine verbleibende echte schwere Aufgabe, zählt jede gelistete wieder). Gibt es trotzdem keine anbietbare Übung mit `schwer_zaehlt === true`, darf die App **nichts versprechen und keine Aufgabe als Ersatz „schwer“ nennen**. Beispiele: alle schon gelöst, oder der Altfall aus 4 (Etappe nur mit Stufe-3-Übungen ohne schweren Typ). `schwerNoetig`/`schwerOk` kommen weiter unverändert aus `etappen_stand`.
5. **Nach der Antwort:** `e.schwerOk` weiter aus `r.karte` übernehmen (unverändert).

**Zwischenspeicher:** Der Server speichert nichts zwischen. Die App hält `schule_einheit_lesen` nur im Speicher (`LERN_NUR_LESEN`, kurze Wiederverwendung, bei jedem Schreibaufruf vergessen, nicht in `LERN_MERKEN`/Dauer-Speicher). Nach dem Einschalten gilt das neue Feld ab dem nächsten Lesen der Einheit. Eine Seite, die vorher geöffnet war und die Einheit nicht neu liest, kann bis dahin noch alte Werte zeigen. Deshalb einschalten, wenn kein Kind übt, oder danach neu laden.

**Reihenfolge (ohne falsches Versprechen):**
1. `20261223_stufe3_regel.sql` (Probe: `stufe3_regel_probe.sql`). Legt Schalter 0 an: Tabelle, Funktionen, Feld sichtbar, Regel **nicht** aktiv. Die Probe prüft beim Testkind beide Schalterstellungen (Feld und `karte_buchen`) und rollt alles zurück.
2. App mit den Punkten 1–4 live (App-Helfer). Mit Schalter 0 ändert sich für die Kinder nichts.
3. Erst dann `stufe3_regel_einschalten.sql` (Probe: `stufe3_regel_einschalten_probe.sql`).
   - Voraussetzungen, hart geprüft: Tabelle mit 380 Einträgen, beide Funktionen im geprüften md5, `karte_buchen` im Regel-Stand (Zurückersetzen ergibt `28265ece…`), `einheit_lesen_intern` liefert das Feld.
   - Weiche: 0 -> 1, 1 -> nichts, sonst Abbruch. Ändert nur die eine Regel-Zeile.
   - Rücknahme: Wert wieder 0 – Feld und `karte_buchen` folgen sofort.

## Zuordnung der Liste zur Datenbank
- Die Liste enthält keine Datenbank-IDs, sondern Register-Schlüssel, Thema, Teilfähigkeit und den Erkennungs-Hash `md5(frage::text ␟ antworten::text)` – denselben, mit dem `einheit_abgleichen`/`aufgaben_einfuegen` Aufgaben wiederfinden.
  - Der Erzeuger ergänzt das Lernziel aus dem Register und rechnet jeden Hash aus dem Repo nach (`inhalte/plan/stufe3-regel-liste.json`).
- **Regel:** Gesucht wird eine Stufe-3-Aufgabe mit gleichem Hash und gleichem Lernziel. Gibt es nicht genau eine, zählt nur die in der Einheit des Themas (`schule.thema_einheit`).
  - 7 Hashes stehen in der Liste je zweimal (wortgleiche Aufgaben in zwei Themen); die Einheit trennt sie.
  - Harte Prüfung im Paket: genau eine Aufgabe je Eintrag, keine doppelt, alle 384, sonst Abbruch mit den betroffenen Schlüsseln.
- **Vorab zählen:** `stufe3_regel_zuordnung_lesen.sql` (ein SELECT, ein JSON). Es liefert eindeutig / erst über die Einheit / nicht eindeutig mit Liste, Eigenschaften der zugeordneten Aufgaben und den Stand von `karte_buchen` (md5, Stelle alt/neu je Anzahl).

## Live-Ergebnisse der Lese-Abfragen (3.12., vor dem Einspielen)
- **Zuordnung:** 384 Einträge, davon 380 eindeutig (368 über Hash und Lernziel, 12 erst über die Einheit), keine Aufgabe doppelt.
  - Alle 380 zugeordneten Aufgaben: zählend, Übung, schwerer Typ, freigegeben.
  - 25 davon liegen in einer noch nicht freigegebenen Einheit. Das Paket trägt sie trotzdem ein: Sie wirken, sobald die Einheit freigegeben ist. Probe und Einspielen melden ihre Zahl.
- **Ausgenommen (4):** `T:mengen.grundbegriffe#35`, `T:mengen.grundbegriffe#71`, `T:funktionen.scharen#35`, `T:funktionen.umkehr#207`.
  - Grund: Je zwei wortgleiche Aufgaben mit gleichem Lernziel, keine davon in der Einheit des Themas, also nicht eindeutig zuzuordnen.
  - Sie stehen nicht in der Paket-Liste (`AUSGENOMMEN` im Erzeuger) und zählen **vorerst weiter als schwer**. Die harte Prüfung verlangt jetzt 380.
- **Etappen:** 626 mit schwerer Aufgabe, 289 davon mit zu leichter.
  - Schutzregel: 0 Etappen.
  - Unter 4 verbleibend: 2 (Einheit 30, `raumwinkel` und `wahre_groesse`, je 4 schwere, 1 zu leicht).
- **Karten:** 93 mit `schwer_ok`; nur aus zu leichten Aufgaben: gelandet 3 (Kind-ID 2, bleiben), nicht gelandet 0.

## Dateien
`tools/tests/stufe3_regel_einspielen.py` (Erzeuger), `tools/tests/stufe3_regel_test.py` (Test), `supabase/migrations/20261223_stufe3_regel.sql` = `tools/tests/aus/stufe3_regel_einspielen.sql`, `stufe3_regel_probe.sql`, `stufe3_regel_einschalten(_probe).sql`, vier Lese-Dateien (Zuordnung, Etappen, Karten, `stufe3_regel_einheit_lesen.sql`), `stufe3_regel_zuruecksetzen(_probe).sql`.

## Nur an der echten Datenbank zu klären
- Ob alle 384 Einträge eindeutig zuzuordnen sind (Text, Lernziel und Einheit live gleich dem Repo).
- Ob `karte_buchen` die Stelle live genau einmal hat und welcher md5 vorher gilt.
- Wie viele Etappen unter die Schutzregel fallen und wie viele Karten Variante (b) beträfe.
- Ob die Probe beim Testkind eine passende Etappe findet.
- STUFE3-REGEL-C:
  - Geklärt 3.12.: md5 von `einheit_lesen_intern` (`842c0310…`, Stelle genau einmal, jetzt hart gebunden) und Rechte (Kette läuft als postgres, siehe 2).
  - Ob `einheit_lesen_intern` für das Testkind eine passende Einheit liefert (sonst meldet die Probe „NICHT vollständig“).
  - Laufzeit von `schule_einheit_lesen` mit dem Feld bei großen Einheiten (je Übung ein Nachschlagen; die Hilfsfunktion ist `stable`).
