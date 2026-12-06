# Teil A (COCKPIT-S4): schreibende Einstiegspunkte, Zustände, Prüfregeln

Stand: App 0.99.16 / Cache v210 (Schalter `LERN_BESPR_NEHMEN_AN = true`) mit Nacharbeit 2 (Branch `helfer-app-09916`: Sperren während des Lesens vereinheitlicht, Sitzungsprüfung nach später Schreibantwort, neutrale Meldung bei „nichts geändert“; der Schritt auf 0.99.16/v210 ändert nur Versionsangaben). Prüfunterlage für die externe Gegenprüfung. Die Schnittstelle selbst steht in `cockpit-s4-schnittstelle.md`. Bezüge auf die Werkstatt nur mit Nummern.

Kürzel: Cockpit = `lernCockpitSeite` („Was wackelt“), Besprechungsseite = `lernBesprechungSeite`. `S.aid` = Map der ungeklärten anfrage_ids (Schlüssel `<einheit>.<lernziel>:x:<besprechung_id>` beim Entfernen, `<einheit>.<lernziel>` bzw. `…:z` bei „Besprochen“/„Wieder öffnen“). `S.job` = offener Sammelvorgang. `S4` = Server kennt `etappen[]` und `besprechung_id` (aus der Hilfe-Liste, `hilfe.s4`).

## a) Alle schreibenden Einstiegspunkte von Teil A

| Nr | Auslöser | Ansicht | Funktion | Serveraktion |
|---|---|---|---|---|
| E1 | gefüllter Besprechen-Knopf (Symbol/„Besprechen“) einer Etappe „in Besprechung“ | Cockpit | `rausnehmen` | `schule_cockpit_besprechung_etappe` mit `entfernen:true`, `besprechung_id` |
| E2 | „Noch einmal versuchen“ in der Meldung nach E1 | Cockpit | `rausnehmen` (nur wenn `S.aid` den Schlüssel noch hat) | wie E1, dieselbe anfrage_id |
| E3 | Hauptknopf „Aufnehmen“ der Leiste (neue Auswahl) | Cockpit | `aufnehmen` -> `aufnehmenSammel(keys)` | `schule_cockpit_besprechung_etappe` mit `etappen[]` (höchstens 60 je Block), `besprechung_id` der angezeigten Besprechung oder keine (Server legt an) |
| E4 | Hauptknopf „Offener Auftrag … Noch einmal versuchen“ | Cockpit | `aufnehmen` -> `fortsetzen(S.job)` | nur noch nicht bestätigte Blöcke |
| E5 | „Noch einmal versuchen“ in der Meldung nach E3 | Cockpit | `fortsetzen(J)` (an die Auftragsinstanz gebunden) | wie E4 |
| E6 | „Auftrag verwerfen“ | Cockpit | `verwerfen` | schreibt nichts; liest nur neu |
| E7 | „Beobachten“ / „Nicht mehr beobachten“ / „Rückgängig“ der Meldung | Cockpit | `beobachten` | `schule_cockpit_beobachten` (anfrage_id je Klick; bei „Noch einmal“ dieselbe) |
| E8 | Aufnehmen ohne S4 oder bei Schalter false | Cockpit | `aufnehmen` (Einzelschleife) | `schule_cockpit_besprechung_etappe` je Etappe, `anfrage_id` aus `S.anf` je Etappe |
| E9 | „Aus der Besprechung nehmen“ (Link an der Karte) mit Rückfrage-Dialog | Besprechungsseite | `nehmen` | `schule_cockpit_besprechung_etappe` mit `entfernen:true`, `besprechung_id` (beim Öffnen der Rückfrage gebunden) |
| E10 | „Noch einmal versuchen“ in der Meldung nach E9 | Besprechungsseite | `nehmen({bestaetigt, bindung})` (nur wenn `S.aid` den Schlüssel hat) | wie E9, dieselbe Bindung und anfrage_id |
| E11 | „Besprochen“ (Knopf an der Karte) | Besprechungsseite | `besprochen(e)` | `schule_cockpit_besprochen` |
| E12 | „Wieder öffnen“ (Link bei heute besprochenen Etappen) | Besprechungsseite | `besprochen(e, {zurueck:true})` | `schule_cockpit_besprochen` mit Rücknahme |
| E13 | „Noch einmal versuchen“ in der Meldung nach E11/E12 | Besprechungsseite | `besprochen` (nur wenn `S.aid` den Schlüssel hat) | dieselbe anfrage_id |

Lesende Aufrufe (ändern keinen Serverstand, machen aber Zustand ungültig): Cockpit `laden`, Besprechungsseite `laden`/`neuLaden`, „Erneut laden“ in Meldungen.

## b) Zustände je Auslöser

Gemeinsam: Während ein Schreibvorgang für eine Etappe läuft (`S.schreibt`), ist ihr Knopf gesperrt. Ein zweiter Klick auf denselben Knopf wirkt nicht (Doppelklick = ein Aufruf). Jede späte Antwort nach Seiten- oder Zugangswechsel wird verworfen (`aktiv()`/`da()`: kein Neuladen, keine Meldung, keine Navigation).

| Auslöser | Zustand vorher -> nachher | Schreibziel und anfrage_id | Abbruch / Netzfehler | Wiederholung | Besprechung inzwischen ersetzt / abgelegt / aufgelöst | Seiten- / Zugangswechsel | Doppelklick |
|---|---|---|---|---|---|---|---|
| E1 Cockpit Entfernen | Etappe „in Besprechung“ -> (nach Lesen) wieder oben; Knopf sofort „in Arbeit“, danach gesperrt, bis das Lesen gelang; der Einstieg (auch E2) wird bei offenem Auftrag, Lesefehler oder laufendem Lesen nicht ausgeführt | besprechung_id = angezeigte offene Besprechung bzw. die der Etappe; fehlt sie, wird nie gesendet (Meldung + Neuladen). anfrage_id: neu je Absicht, in `S.aid` unter `k:x:bid` | Meldung „Ausgang ungewiss“ / „Nicht gespeichert“ mit „Noch einmal versuchen“, Knopf wieder frei | E2: dieselbe besprechung_id und anfrage_id; Antwort `wiederholt` zählt als Erfolg | `andere_besprechung`: nichts geändert, Meldung, Liste neu gelesen; `aufgeloest`/`abgelegt`: Meldung nach Antwortfeld, Liste neu gelesen; „schon besprochen“: Meldung ohne Wiederholknopf | späte Antwort verworfen | zweiter Klick wirkt nicht (`S.schreibt`) |
| E3 Sammelaufruf | Auswahl -> `S.job` (Ziel, Blöcke mit Nutzlast und je eigener anfrage_id); Auswahl gesperrt, solange ein Block offen ist | Ziel = angezeigte offene Besprechung bei Auftragsbeginn, danach die besprechung_id der Antwort des ersten bestätigten Blocks; nie neu aus dem Stand gelesen. anfrage_id je Block, fest im Auftrag | offener Block bleibt unbestätigt, `S.job` bleibt stehen, Meldung + Hauptknopf „noch n Etappen“ | E4/E5: nur offene Blöcke, gleiche Nutzlast, Ziel-ID, anfrage_id; bestätigte Blöcke nie noch einmal | `andere_besprechung`: Auftrag endet, Meldung nennt bestätigte und nicht gesendete Etappen; Block 1 ohne Ziel und ohne aufgenommene Etappe: Auftrag endet sauber, Folgeblöcke werden nie ohne Ziel gesendet; Block 1 mit aufgenommenen Etappen aber ohne besprechung_id: Fehler „Antwort unvollständig“, Folgeblock nicht gesendet | späte Antwort verworfen; Auftrag lebt nur in der Seiteninstanz | Hauptknopf gesperrt (`S.nimmt`); Doppelklick auf Hauptknopf/Meldungsknopf = ein Aufruf |
| E4/E5 Fortsetzen | `S.job` -> weiter bzw. beendet | wie E3 (Auftragsinstanz) | wie E3 | idempotent über die feste anfrage_id | wie E3 | ein alter Knopf einer verworfenen/beendeten Instanz tut nichts (`S.job !== J`) | wie E3 |
| E6 Verwerfen | `S.job` -> leer; Auswahl leer, erst nach dem Neulesen frei | schreibt nicht | Lesen schlägt fehl: Meldung mit „Erneut laden“, Auswahl bleibt gesperrt (`S.verwirft`) | – | zeigt nach dem Lesen den Serverstand | alte Meldung („Noch einmal versuchen“) sofort geschlossen und wirkungslos | zweiter Klick wirkt nicht |
| E7 Beobachten | Etappe oben <-> beobachtet; Etappe gesperrt, bis das Lesen gelang; Zeilenknöpfe und Meldungsaktionen sind außerdem gesperrt, solange ein Lesen läuft (`S.laedt`) | je Klick neue anfrage_id; „Rückgängig“ trägt `beobachten_id` | Meldung mit „Noch einmal versuchen“ (dieselbe anfrage_id) | dieselbe anfrage_id: Server ändert nichts doppelt | Server entscheidet (`neuerer Vermerk` u. ä.) | späte Antwort verworfen (Sitzung des Aufrufers geprüft, kein Nachlesen, keine Meldung); Beobachten ist während eines offenen Auftrags gesperrt | gesperrt über `S.schreibt` |
| E8 Aufnehmen ohne S4 (Ausnahme) | Einzelaufrufe je Etappe | anfrage_id je Etappe in `S.anf`, keine besprechung_id | Meldung, Rest bleibt gewählt | gleiche ID je Etappe | Server legt neu an / hängt an wie bisher (Verhalten von 0.99.13) | AUSNAHME: die Schleife läuft nach dem Verlassen der Seite weiter (Verhalten von 0.99.11 bei Schalter false, bewusst nicht geändert) | wie E3 |
| E9 Besprechungsseite Entfernen | Karte bleibt bis zur Antwort; danach Seite neu gelesen | besprechung_id beim Öffnen der Rückfrage gebunden (`S.bid`), nur mit `hilfe.s4`; anfrage_id neu je Absicht in `S.aid`. Bei `andere_besprechung` wird `S.bid` erst mit der angekommenen Leseantwort umgestellt | Meldung mit „Noch einmal versuchen“ (E10) | E10: dieselbe Bindung und anfrage_id, auch wenn inzwischen eine andere Besprechung offen ist | `andere_besprechung`: Meldung + Neulesen der genannten Besprechung; `aufgeloest`: zurück zum Cockpit mit Meldung (nur nach Antwortfeld); `abgelegt`: Meldung „abgelegt“ | späte Antwort verworfen (keine Navigation, keine Meldung); Sitzungsende schließt den Dialog | gesperrt über `S.schreibt` und `S.liest` |
| E11/E12 Besprochen / Wieder öffnen | Etappe offen <-> besprochen; Karte gesperrt bis zur Antwort, während des Nachlesens (`S.liest`) und, falls das Lesen scheitert, bis „Erneut laden“ | Auftrag = Besprechung (`S.bid` beim Erstklick) + Aktion + Etappe + anfrage_id, als EIN Auftrag gebunden; anfrage_id neu je Absicht in `S.aid` (`k` bzw. `k:z`) | Meldung mit „Noch einmal versuchen“ (E13) | E13 sendet genau diesen Auftrag (gleiches Ziel, gleiche anfrage_id), nur solange `S.aid` den Schlüssel hat. Zeigt die Seite inzwischen eine andere Besprechung, VERFÄLLT der Auftrag: kein Versand, Meldung „Die Besprechung hat sich geändert, bitte neu prüfen“, Neulesen (der Server kennt bei `schule_cockpit_besprochen` kein `andere_besprechung`, ein Versand mit neuem Ziel wäre nicht sicher) | Server entscheidet (`geaendert:false`): nach gelungenem Nachlesen steht die neutrale Meldung „Nichts geändert: … war schon besprochen/offen“, nie „besprochen – jetzt unter Beobachtung“ / „ist wieder offen“; Seite liest neu | späte Antwort verworfen (Sitzung des Aufrufers geprüft, kein Nachlesen, keine Meldung) | gesperrt über `S.schreibt` (alle Karten) und `S.liest` |

Ein Schreibvorgang zur Zeit (Besprechungsseite): Solange irgendein Schreibvorgang läuft (`S.schreibt` nicht leer), sind die schreibenden Knöpfe aller Karten gesperrt (`schreibtAnderes()`); dasselbe gilt in den Einstiegsfunktionen. Eine Überlappung A/B ist damit ausgeschlossen.

Welche Sperre gilt wo (Stand Nacharbeit 2). Die Zeilen E1–E8 (Cockpit) gelten nur bei Schalter an UND S4-Server; ohne S4 oder bei Schalter false gilt im Cockpit keine der neuen Sperren. Für die Besprechungsseite (E9–E13) trifft das nicht zu: Der Lese-Wrapper (`lesen`), die Lesesperre (`S.liest`), die kartenübergreifende Schreibsperre (`schreibtAnderes()`), die Sitzungsprüfung von `besprochen()` und die neutrale Meldung bei `geaendert:false` hängen am lokalen Schalter `LERN_BESPR_NEHMEN_AN` und wirken bei Schalter true auch ohne S4. Bei Schalter false verhält sich die Besprechungsseite wie 0.99.14 (Lese-Wrapper ruft nur `laden`, Wortlaut der Meldungen wie bisher).

| Einstieg | Sperre am Einstieg (auch bei Meldungsaktion „Noch einmal versuchen“/„Rückgängig“) | Zeilenknopf gesperrt bei |
|---|---|---|
| E1/E2 Cockpit Entfernen (`rausnehmen`) | `S.schreibt` der Etappe, `S.nimmt`, offene Rückmeldung der Etappe (`S.offen2`), offener Auftrag oder „Auftrag verwerfen“ (`jobOffen()`), Lesefehler, laufendes Lesen (`S.laedt`), Sitzung (`aktiv()`) | `dis`: Schreiben der Etappe, `S.nimmt`, `jobOffen()`, Lesefehler, `S.laedt`, `S.offen2` |
| E3/E4/E5 Cockpit Sammelvorgang (`aufnehmen`, `fortsetzen`) | `S.nimmt`, `S.verwirft`, jedes Schreiben einer Etappe (`S.schreibt`, nur `aufnehmen`), Lesefehler, `S.laedt`; `fortsetzen` zusätzlich Auftragsinstanz und Sitzung | Hauptknopf: dieselben Bedingungen |
| E6 Verwerfen | `S.nimmt`, kein Auftrag, `S.verwirft` (sendet nichts) | Knopf nur bei offenem Auftrag und ohne `S.nimmt` |
| E7 Cockpit Beobachten (`beobachten`) | `S.schreibt` der Etappe, `S.offen2`, `S.nimmt`, `jobOffen()`, Lesefehler, `S.laedt` | wie E1 |
| E8 Aufnehmen ohne S4 | `S.nimmt`, `S.verwirft` (Einzelpfad, bewusst nicht erweitert; im Cockpit gilt ohne S4 keine der neuen Sperren) | `S.nimmt` |
| E9/E10 Besprechungsseite Entfernen (`nehmen`) | `S.schreibt` der Karte, Sitzung, laufendes Lesen (`S.liest`), irgendein Schreibvorgang (`S.schreibt`) | dieselben Bedingungen |
| E11/E12/E13 Besprechungsseite (`besprochen`) | `S.schreibt` der Karte, `S.liest`, irgendein Schreibvorgang, Sitzung | dieselben Bedingungen |

`S.liest` (Besprechungsseite) zählt jetzt jedes Lesen der Seite: Neuabruf („Erneut laden“), Lesen nach „Besprochen“/„Wieder öffnen“ und Lesen nach „Aus der Besprechung nehmen“. Im Cockpit gilt für jedes Lesen `S.laedt`. Nach einem gescheiterten Lesen bleiben die Sperren (Cockpit: `S.lesefehler`; Besprechungsseite: gespeicherte Etappen in `S.veraltet.ks`) bis zu einem gelungenen Lesen. Bewusst zugelassen: Im Cockpit dürfen Zeilenschreibvorgänge verschiedener Etappen nebeneinander laufen (der Hauptknopf ist währenddessen gesperrt); Auswahlknöpfe (rein lokal, kein Schreiben) sind beim Lesen nicht gesperrt, die Auswahl wird nach dem Lesen bereinigt.

Abgrenzung zu Schalter false: `beobachten()` beendet jetzt auch bei Schalter false bzw. ohne S4 die Verarbeitung nach Verlassen der Seite früher (neue Prüfung `lebt()` – bei Schalter false/ohne S4 gleich `da()` – direkt nach der Schreibantwort, im Fehlerzweig und nach dem Nachlesen; vorher wurde erst nach dem Nachlesen geprüft). Das ist eine Verhaltensänderung gegenüber 0.99.14 auch außerhalb der neuen Sperren. Volle Verhaltensgleichheit aller neuen Zeilen bei Schalter false wird nicht behauptet; belegt ist nur, was die Schalter-false-Tests prüfen (kein `etappen[]`, kein Entfernen, kein Link, Wortlaut der Meldungen).

Gebunden an (je Einstiegspunkt, was beim Wiederholen aus dem gebundenen Auftrag kommt und nie neu aus dem Stand gelesen wird):

| Einstieg | gebunden an |
|---|---|
| E2 (Cockpit Entfernen, Wiederholen) | besprechung_id `bid` aus dem Erstklick, Etappe `f`/`e`, anfrage_id in `S.aid` |
| E5 (Sammelvorgang, Wiederholen) | Auftragsinstanz `S.job`: Ziel, Nutzlast und anfrage_id je Block |
| E7 (Beobachten, „Noch einmal“ und „Rückgängig“) | Etappe, `anfrageId`, `beobachtenId`; kein Besprechungsziel. Beim Eintritt wird `S.job`/`S.nimmt` geprüft |
| E10 (Besprechungsseite Entfernen, Wiederholen) | `bindung` = besprechung_id des Erstklicks, Etappe, anfrage_id |
| E13 (Besprochen / Wieder öffnen, Wiederholen) | `bindung` = besprechung_id des Erstklicks, Aktion, Etappe, anfrage_id; bei geänderter Seite Verfall |
| E8 (ohne S4) | Etappe und anfrage_id je Etappe (`S.anf`) |

Ungültigwerden von ids durch Lesen: Jedes gelungene Lesen (Cockpit `laden`, Besprechungsseite `laden`) löscht alle `S.aid`-Einträge, deren Etappe nicht mehr schreibt. Eine Meldung, deren „Noch einmal versuchen“ an einen solchen Eintrag gebunden war, wird dabei geschlossen. Eine neue Absicht für dieselbe Etappe bekommt eine neue anfrage_id.

## c) Prüfregeln und die Tests, die sie belegen

Alle Tests stehen in `tests/lernen.test.cjs`.

| Regel | Test |
|---|---|
| R1 Nach Verwerfen oder Abschluss schreibt kein alter Knopf (auch nicht der der alten Meldung) | S4 (19), S4 (20), S4 (21) |
| R2 Wiederholung = identische Nutzlast, besprechung_id, anfrage_id (Entfernen) | S4 (2d), S4 (15), S4 (13), S4 (14) |
| R3 Wiederholung des Sammelvorgangs sendet nur offene Blöcke mit alter Ziel-ID, Nutzlast, anfrage_id; Y bleibt unberührt | S4 (16), S4 (18) |
| R4 Lesen macht ungeklärte Einzel-IDs ungültig; neue Absicht = neue anfrage_id und wird wirklich gesendet | VG A1 (Cockpit), VG A1 (Besprechungsseite) |
| R5 Die Meldung mit totem „Noch einmal versuchen“ schließt, wenn dessen ID durch ein Lesen verfällt; „Besprochen“/„Wieder öffnen“ prüfen dasselbe vor dem Wiederholen | 0.99.15 (4a), 0.99.15 (4b) |
| R6 Während Lesen oder Auftrag sind schreibende Knöpfe gesperrt; die Bindung (`S.bid`) wird erst nach dem angekommenen Lesen umgestellt | VG A4, VG B8, VG B5, S4 (18), S4 (20) |
| R7 `S.liest` wird immer zurückgesetzt, auch wenn das Zeichnen wirft | 0.99.15 (1) |
| R8 Folgeblöcke gehen nie ohne Ziel hinaus; ohne aufgenommene Etappe endet der Auftrag sauber, mit aufgenommenen Etappen ohne Ziel-ID gilt der Ausgang als ungewiss | VG B1, 0.99.15 (2a), 0.99.15 (2b) |
| R9 Eine gesendete Etappe ohne Eintrag in der Antwort zählt nicht als aufgenommen | VG B2 |
| R10 „Liste ist neu geladen“ nur, wenn das Lesen gelang | VG B3 |
| R11 Die Auswahl wird nach dem Lesen auf noch wählbare Etappen bereinigt (nicht mehr da, in Besprechung, beobachtet) | VG B4, 0.99.15 (3) |
| R12 Nach einer Ausnahme nach dem letzten bestätigten Block bleibt kein Auftrag stehen | VG A5 |
| R13 Späte Antwort nach Seiten- oder Zugangswechsel: keine Meldung, keine Navigation, kein Neuladen | S4 (2e), VG A2 |
| R14 Entscheidend ist das Antwortfeld des Servers, nie der lokale Stand (`aufgeloest`, `abgelegt`, `andere_besprechung`) | S4 (2a), S4 (2b), S4 (8), S4 (9), S4 (10), VG A3 |
| R15 „Schon besprochen“ führt zu klarer Meldung ohne Wiederholknopf | S4 (2c) |
| R16 Ohne bestätigte S4-Fähigkeit oder besprechung_id wird nie ein Entfernen gesendet | S4 (11), S4 (1), S4 (22) |
| R17 Schalter false: Verhalten wie 0.99.13 (kein etappen[], kein entfernen, kein Link) | „0.99.15 Schalter im Test auf false gestellt“, S4 (5), S4 (12) |
| R18 Offener Auftrag sperrt die Auswahl; Meldung steht über der Leiste und überdeckt den Hauptknopf nicht; Layout ab 760 px | S4 (18), S4 (20) (berechneter Stil bei 1280 px) |
| R20 Ein Schreibvorgang zur Zeit auf der Besprechungsseite: Knöpfe der anderen Karten gesperrt, nichts wird für sie gesendet | 0.99.15 (5a) |
| R21 Wiederholung von „Besprochen“ trägt dasselbe Ziel und dieselbe anfrage_id | 0.99.15 (5b) |
| R22 Nach gescheitertem Lesen (auch nach Verwerfen) bleiben Auswahl und Hauptknopf gesperrt; zwei überlappende Lesevorgänge (beide Startreihenfolgen, Lesen gelingt/scheitert) heben die Sperre erst am Ende auf, die verbleibende Auswahl ist leer | 0.99.15 (6), 0.99.15 (7) |
| R23 Meldungsaktionen von Beobachten prüfen Auftrag und Nehmen wie die Zeilenknöpfe | 0.99.15 (8) |
| R24 Nur der bestätigte Ausgang wird gemeldet („Gespeichert“ nur bei geändertem Stand; bei `andere_besprechung` kein „steht wieder oben“) | 0.99.15 (9) |
| R25 Cockpit: während ein Lesen läuft, schreiben weder Zeilenknöpfe (Beobachten, Entfernen) noch deren Meldungsaktionen; auch ein erzwungener Klick sendet nichts | 0.99.15 (11a), (11b), (11c) |
| R26 Besprechungsseite: jedes Lesen (Neuabruf, nach „Besprochen“/„Wieder öffnen“, nach Entfernen) sperrt die schreibenden Knöpfe aller Karten | 0.99.15 (13a), (13b), VG A4 |
| R27 Späte Schreibantwort nach Verlassen der Seite (E7, E11, E12): kein Nachlesen, keine Meldung | 0.99.15 (12a), (12b) |
| R28 Antwort `geaendert:false` bei „Besprochen“/„Wieder öffnen“: neutrale Meldung „Nichts geändert“ (Schalter aus: Wortlaut wie 0.99.14) | 0.99.15 (14), (15) |
| R29 Zielwechsel am Server nach gescheitertem „Besprochen“/„Wieder öffnen“: Wiederholung sendet exakt die ursprüngliche Nutzlast (altes Ziel, gleiche anfrage_id) oder gar nichts (nach einem Lesen); nie an das neue Ziel | 0.99.15 (10a), (10b), (10c), (10d) |
| R19 Auslieferung: Cache v210, Versionen 0.99.16 in allen Dateien | Release-/SW-Tests (RELEASE_CACHE_VORHER=v209) |

## d) Annahmen und bekannte Lücken

- Annahme: Der Server hält die in `cockpit-s4-schnittstelle.md` beschriebene Idempotenz über `anfrage_id` ein und liefert bei einer Wiederholung `wiederholt:true`.
- Annahme: `besprechung_id` in der Antwort des ersten Blocks ist die Besprechung, in der alle bestätigten Etappen liegen.
- B6 (Vorab-Prüfung) hat keinen eigenen Test.
- B7: Schreibaufrufe haben keine Frist (kein Zeitlimit); ein hängender Aufruf sperrt die Etappe, bis die Verbindung abbricht.
- Der Verfallszweig in `besprochen()` („Die Besprechung hat sich geändert, bitte neu prüfen“) ist über die Oberfläche nicht erreichbar: `S.bid` ändert sich nur beim Öffnen und in `nehmen()` nach „andere Besprechung“, und jedes Lesen verwirft die ungeklärte anfrage_id samt Meldung. Er hat deshalb keinen eigenen Test; getestet ist seine Wirkung (Tests 10a–10d).
- Zwei gleichzeitig laufende Leseanfragen mit gleichem Schlüssel teilen sich in `lernCall` eine Netzantwort; eine vertauschte Eintreffreihenfolge zweier getrennter Netzantworten lässt sich über die Oberfläche nicht erzeugen. Test (7) belegt genau zwei Aufrufer, die sich eine laufende Netzantwort teilen (beide Startreihenfolgen, beide Ausgänge); er belegt keine allgemeine Unmöglichkeit unterschiedlich geordneter Leseantworten. Die Besprechungsseite nummeriert ihre Lesevorgänge nicht (das Cockpit schon); ein veraltetes Lesen könnte dort ein neueres überschreiben – nicht beobachtet, nicht behoben. Die fehlende Nummerierung der Lesevorgänge auf der Besprechungsseite bleibt Nacharbeit.
- Meldet der Server bei „Besprochen“ `geaendert:false`, merkt sich die Seite die Etappe trotzdem unter „heute besprochen“ (Link „Wieder öffnen“); der Server lehnt eine Rücknahme gegebenenfalls ab. Nicht geändert.
- Gleichzeitiger Erststart (zwei Geräte ohne offene Besprechung) ist nicht gesondert getestet.
- Die automatischen Tests laufen gegen einen Testserver mit Chromium. Echte Proben am 6.12. (Stand 0.99.15, nicht 0.99.16): (1) gegen den echten Server am Rechner mit einem Testzugang: eine Etappe am gefüllten Knopf herausgenommen und wieder aufgenommen, jeweils erfolgreich; (2) am iPhone, vom Nutzer als bestanden gemeldet, Umfang: Herausnehmen am Knopf. Nicht am echten Server geprüft: Fehlerfälle (Abbruch, Ausgang ungewiss, `andere_besprechung`, `aufgeloest`/`abgelegt`) und der Link „Aus der Besprechung nehmen“ auf der Besprechungsseite. Für 0.99.16 gibt es keine eigene Probe am echten Server oder iPhone.
- Ein Gerätewechsel wird nur über den Testserver nachgestellt (Besprechung wird im Test serverseitig ersetzt, abgelegt oder aufgelöst).
