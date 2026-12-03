# Katalog der einstellbaren Serverregeln

Stand 03.12.2026. **Entwurf, nichts gebaut, nichts eingespielt.** Maschinenlesbare Fassung: `inhalte/plan/einstellungen-katalog.json` (diese Datei ist daraus erzeugt). Klickbarer Entwurf der Seite: `inhalte/design/einstellungen/entwurf3/index.html`.

Alle Werte gelten **gemeinsam für alle Kinder** (Tabelle `schule.regel`). Grundsätze: innere Regeln (Sperrfristen, Stau-Takt, Erlass) bleiben außen vor; je Wert ein erlaubter Bereich, ein Standard mit „Zurücksetzen“, jede Änderung mit Datum.

## Zählung

63 Regeln stehen heute in der Datenbank, dazu 1 in Vorbereitung (`stufe3_nicht_schwer_an`) = 64 Einträge. **Einstellbar: 52** (davon 1 noch nicht in der Datenbank), nicht einstellbar: 12 (9 innere Regeln, 3 technisch).

| Gruppe | Einträge | einstellbar | nicht einstellbar (innere Regel / technisch) |
|---|---|---|---|
| Besprechen | 6 | 6 | 0 (0 / 0) |
| Üben und Landung | 10 | 9 | 1 (0 / 1) |
| Wiederholung | 21 | 12 | 9 (9 / 0) |
| Tests | 8 | 6 | 2 (0 / 2) |
| Sterne | 13 | 13 | 0 (0 / 0) |
| Advent | 6 | 6 | 0 (0 / 0) |

Lesehilfe: **Standard** = heutiger Wert (Ausnahme `cockpit_lerntage`: Repo-Standard 10, heute 20). **Bereich~** = vom Verfasser geschätzt, nicht belegt. **Wirkt ab**: sofort · nächster Lerntag · nur neue Fälle · unklar. **Risiko hoch** = Rückfrage vor dem Speichern.

## Besprechen

| Regel | Was sich für das Kind ändert | Typ · Bereich | Standard (heute) | Wirkt ab | Risiko |
|---|---|---|---|---|---|
| **Zu besprechen ab … Fehlern**<br>`cockpit_fehler` | Ab so vielen Fehlern in den letzten Lerntagen steht eine Etappe im Cockpit unter „Zu besprechen“. Höher: nur deutliche Fälle stehen oben; niedriger: schon wenige Fehler fallen auf. Fehler im Flugtest zählen doppelt. | zahl · 1–10 (Schritt 1) | 2 Fehler | sofort | niedrig: ändert nur, was der Lehrer oben sieht |
| **Zeitraum des Cockpits: letzte … Lerntage**<br>`cockpit_lerntage` | So viele Lerntage zurück werden Fehler im Cockpit gezählt. Länger: auch ältere Fehler bleiben sichtbar (auch bei längst Gelandetem); kürzer: nur Frisches zählt. | zahl · 3–60 (Schritt 1) | 10 Lerntage (heute 20 Lerntage) | sofort | niedrig: ändert nur die Anzeige im Cockpit |
| **Nachprüfung: so viele Aufgaben insgesamt**<br>`cockpit_nachpruefung_anzahl` | Nach „Besprochen“ prüft die App mit so vielen Aufgaben nach (höchstens eine je Lerntag), ob die Etappe sitzt. Mehr: gründlicher, aber länger offen; weniger: schnelleres Urteil. | zahl · 1–10 (Schritt 1) | 3 Aufgaben | sofort | mittel: kann laufende Nachprüfungen von „offen“ zu „bestanden“ oder „nicht bestanden“ drehen |
| **Nachprüfung bestanden bei … richtigen Antworten**<br>`cockpit_nachpruefung_richtig` | So viele richtige Antworten braucht die Nachprüfung zum Bestehen. Höher: strenger; niedriger: schneller bestanden. Ist es nicht mehr erreichbar, kommt die Etappe wieder nach oben. | zahl · 1–10 (Schritt 1) | 2 richtige | sofort | mittel: entscheidet, wann eine besprochene Etappe als erledigt gilt oder wiederkommt |
| **Frist der Nachprüfung in Lerntagen**<br>`cockpit_nachpruefung_lerntage` | Nach so vielen Lerntagen ab dem Besprechungstag gilt die Nachprüfung als „überfällig“ (sie bleibt trotzdem offen). Länger: mehr Zeit; kürzer: früher ein Hinweis an den Lehrer. | zahl · 3–60 (Schritt 1) | 10 Lerntage | sofort | niedrig: ändert nur die Kennzeichnung „überfällig“ |
| **Nachprüfungskarten je Lerntag: höchstens …**<br>`cockpit_nachpruefung_je_lerntag` | So viele Etappen werden an einem Lerntag höchstens nachgeprüft. Mehr: Nachprüfungen sind schneller durch, verdrängen aber neue Aufgaben; weniger: ruhiger für das Kind. | zahl · 1–10 (Schritt 1) | 3 Etappen | nächster Lerntag | mittel: mehr Nachprüfungskarten verdrängen am selben Tag neue Aufgaben |

- `cockpit_fehler` – Wirkung: Das Cockpit rechnet bei jedem Öffnen neu. · Quelle: `supabase/migrations/20261220_cockpit_s1.sql:83,195`; `inhalte/plan/cockpit-schnittstelle.md`
- `cockpit_lerntage` – Wirkung: Das Cockpit rechnet bei jedem Öffnen neu. · Anmerkung: Im Repo ist 10 als Standard dokumentiert; heute gilt 20 (Entscheidung vom 3.12.2026). Standard in dieser Seite = 10, damit „Zurücksetzen“ den dokumentierten Wert herstellt. · Wert beim Einspielen / Repo-Standard: 10 Lerntage · Quelle: `supabase/migrations/20261220_cockpit_s1.sql:84,195`; `inhalte/plan/cockpit-schnittstelle.md (Tabelle „Einstellbare Regeln“)`
- `cockpit_nachpruefung_anzahl` – Abhängigkeit: `cockpit_nachpruefung_richtig <= cockpit_nachpruefung_anzahl` (hart) – Die geforderte Zahl richtiger Antworten darf nicht größer sein als die Zahl der Aufgaben. · Wirkung: Das Ergebnis einer Nachprüfung wird beim Abruf gerechnet; laufende Nachprüfungen können dadurch kippen. · Quelle: `supabase/migrations/20261222_cockpit_s2.sql:140,319-323`
- `cockpit_nachpruefung_richtig` – Abhängigkeit: `cockpit_nachpruefung_richtig <= cockpit_nachpruefung_anzahl` (hart) – Nicht mehr richtige verlangen, als es Aufgaben gibt (der Server kappt sonst auf die Aufgabenzahl). · Wirkung: Das Ergebnis wird beim Abruf gerechnet; laufende Nachprüfungen können kippen. · Quelle: `supabase/migrations/20261222_cockpit_s2.sql:141,323`
- `cockpit_nachpruefung_lerntage` – Quelle: `supabase/migrations/20261222_cockpit_s2.sql:142,319`
- `cockpit_nachpruefung_je_lerntag` – Wirkung: Das Tagesbudget wird aus dem Ausgabe-Protokoll des laufenden Tages gezählt; heute schon Ausgegebenes bleibt. · Quelle: `supabase/migrations/20261222_cockpit_s2.sql:143,387,421`

## Üben und Landung

| Regel | Was sich für das Kind ändert | Typ · Bereich | Standard (heute) | Wirkt ab | Risiko |
|---|---|---|---|---|---|
| **Sachaufgabe zum Landen verlangen**<br>`anwenden_pflicht` | An: Eine Lernkarte gilt erst als gelandet, wenn das Kind mindestens eine Sachaufgabe gelöst hat (nur dort, wo es solche Übungen gibt). Aus: wie bisher. | schalter · 0/1 | aus | nur neue Fälle | hoch: Kinder können Karten ohne passende Sachaufgabe nicht mehr landen; Vorrat an Sachaufgaben muss reichen |
| **Aufgabe in neuer Form: jede … Aufgabe**<br>`form_jede` | Innerhalb einer Lernkarte kommt jede so-vielte Aufgabe in einer neuen Form (wenn eine ungelöste da ist). Kleiner: mehr Abwechslung; größer: seltener. 0 schaltet den Takt aus. | zahl · 0–10 (Schritt 1)~ | 3 . Aufgabe | sofort | niedrig: ändert nur die Reihenfolge der Aufgabenformen |
| **Saubere Landung: höchstens … Fehler**<br>`landung_sauber_fehler_max` | Mit so vielen endgültigen Fehlern gilt eine Landung noch als „sauber“ (nicht „Sturmflug“). Höher: mehr Landungen zählen als sauber; niedriger: strenger. Hängt am Erlass von Wiederholungen. | zahl · 0–4 (Schritt 1)~ | 2 Fehler | nur neue Fälle | mittel: steuert Abzeichen und – über „sauber gelandet“ – den Erlass von Wiederholungen |
| **Saubere Landung: höchstens … Bordkarten mehr als nötig**<br>`landung_sauber_mehr_max` | So viele Bordkarten über dem Ziel darf das Kind brauchen und trotzdem „sauber“ landen. Höher: großzügiger; niedriger: strenger. | zahl · 0–10 (Schritt 1)~ | 4 Bordkarten | nur neue Fälle | mittel: wie „Höchstens … Fehler“: beeinflusst Abzeichen und Erlass |
| **Saubere Landung: Stufe höchstens … mal gesenkt**<br>`landung_sauber_stufe_gesenkt_max` | So oft darf die Schwierigkeitsstufe während der Übung sinken (nach je zwei Fehlern in Folge), ohne dass die Landung ihre Auszeichnung „sauber“ verliert. 0: gar nicht. | zahl · 0–2 (Schritt 1) | 0 mal | nur neue Fälle | mittel: wie die anderen Regeln der sauberen Landung |
| **Saubere Landung: höchstens … Lerntage**<br>`landung_sauber_lerntage_max` | Optionale Zeitgrenze: Länger als so viele Lerntage bis zur Landung zählt nicht mehr als „sauber“. Heute keine Grenze („null“). | zahl_oder_aus · 1–30 (Schritt 1) oder keine Grenze~ | null (keine Grenze) | nur neue Fälle | mittel: eine Grenze macht langsame, aber saubere Landungen zu „Sturmflug“ |
| **Landungs-Bonus „wenige Fehler“: bis … Fehler**<br>`landung_wenig_fehler_max` | Bis zu so vielen Fehlern gibt die Landung den mittleren Sternebonus („wenig Fehler“); darüber den kleinen. Höher: mehr Kinder erhalten den mittleren Bonus. | zahl · 1–5 (Schritt 1)~ | 2 Fehler | nur neue Fälle | niedrig: verschiebt nur, welcher Sternebonus gilt |
| **Landung erst mit Verstehens-Aufgabe**<br>`verstehen_landung_an` | An: Eine bisher nie gelandete Etappe landet erst, wenn das Kind eine Verstehens-Aufgabe richtig gelöst hat. „Nur Testkind“ zum Ausprobieren. Aus: wie bisher. | schalter3 · 0 aus · 1 an · 2 nur Testkind | aus | nur neue Fälle | hoch: die App zeigt dieses Verhalten noch nicht an (im Repo „vtest-s2“ offen); ohne App-Teil kann ein Kind scheinbar „hängen“ |
| **Zu leichte Stufe-3-Aufgaben zählen nicht als „schwer“**<br>`stufe3_nicht_schwer_an` | An: 380 Aufgaben, die die Durchsicht als zu leicht gewertet hat, zählen nicht mehr als „die schwere Aufgabe“ für die Landung (Schutzregel: hat eine Etappe keine andere schwere Aufgabe, zählt jede). Aus: wie bisher. | schalter · 0/1 | an (noch nicht in der Datenbank) | nur neue Fälle | mittel: Landungen werden später möglich als bisher bei Aufgaben der Liste |

- `anwenden_pflicht` – Wirkung: Gilt nur für Karten, die noch nicht gelandet sind; Geschafftes wird nicht zurückgenommen. · Quelle: `supabase/migrations/20261203_ft_s_form_takt.sql:76-78`; `inhalte/plan/form-takt.md (Regel 6)`
- `form_jede` – Wirkung: Gilt ab der nächsten Bordkarte. · Anmerkung: 0 = kein Takt (lernen.js:625). Die Obergrenze 10 ist geschätzt; 1 hieße „jede Aufgabe in neuer Form“. · Quelle: `supabase/migrations/20261203_ft_s_form_takt.sql:74`; `inhalte/plan/form-takt.md`; `lernen.js:625`
- `landung_sauber_fehler_max` – Wirkung: Die Landungsart wird bei der Landung gespeichert; frühere Landungen ändern sich nicht. · Quelle: `supabase/migrations/20261120_ab_s_abschluss.sql:40,92-97`
- `landung_sauber_mehr_max` – Quelle: `supabase/migrations/20261120_ab_s_abschluss.sql:41,93`
- `landung_sauber_stufe_gesenkt_max` – Anmerkung: Der Code senkt höchstens zweimal (v_st < 2); darum Obergrenze 2. · Quelle: `supabase/migrations/20261120_ab_s_abschluss.sql:42,75-77,94`
- `landung_sauber_lerntage_max` – Anmerkung: null = keine Grenze; in der Maske als Schalter „Grenze“ plus Zahl. · Quelle: `supabase/migrations/20261120_ab_s_abschluss.sql:43,98`
- `landung_wenig_fehler_max` – Abhängigkeit: `landung_wenig_fehler_max <= 5` (weich) – Mehr als fünf Fehler sollen nicht mehr als „wenig“ gelten (Vorschlag). · Quelle: `supabase/migrations/20261122_fp_s_faire_punkte.sql:33,68-70`
- `verstehen_landung_an` – Wirkung: Betrifft nur Etappen, die noch nicht gelandet sind. · Anmerkung: In lernen.js kommt „verstehen“ nicht vor: die App-Seite fehlt noch. · Quelle: `supabase/migrations/20261212_vtest_s.sql:133`; `inhalte/plan/neuer-stil/server-schritt.md (Schalter, (c))`
- `stufe3_nicht_schwer_an` – Wirkung: Wirkt beim Buchen künftiger Antworten; schon gesetzte „schwer erfüllt“-Vermerke bleiben bis zum Wiederöffnen der Karte. · Anmerkung: Noch nicht in schule.regel eingespielt (Paket gebaut, nicht eingespielt). Standard 1 laut Plan; heutiger Wert: noch nicht vorhanden. · Quelle: `supabase/migrations/20261223_stufe3_regel.sql:441`; `inhalte/plan/stufe3-regel.md`

## Wiederholung

| Regel | Was sich für das Kind ändert | Typ · Bereich | Standard (heute) | Wirkt ab | Risiko |
|---|---|---|---|---|---|
| **Tägliche Runde: höchstens … Aufgaben**<br>`wdh_runde_max` | Obergrenze der Wiederholungsaufgaben, die das Kind an einem Tag bekommt (ab Klasse 7). Höher: Wiederholungsstau baut sich schneller ab, die Lernzeit wird länger. | zahl · 4–30 (Schritt 1) | 12 Aufgaben | nächster Lerntag | mittel: verlängert oder verkürzt die tägliche Lernzeit spürbar |
| **Tägliche Runde bis Klasse 6: höchstens … Aufgaben**<br>`wdh_runde_max_bis_kl6` | Wie oben, aber für Kinder bis Klasse 6. Niedriger: kürzere Runden für die Jüngeren. | zahl · 3–30 (Schritt 1) | 10 Aufgaben | nächster Lerntag | mittel: verlängert oder verkürzt die tägliche Lernzeit |
| **Alles Fällige, wenn nur … Aufgaben fällig sind**<br>`wdh_runde_min` | Sind höchstens so viele Wiederholungen fällig, kommen alle dran. Bei „Teiler 1“ (heute) hat der Wert keine Wirkung, weil ohnehin alle Fälligen bis zur Obergrenze kommen. | zahl · 0–12 (Schritt 1) | 6 Aufgaben | nächster Lerntag | niedrig: heute ohne Wirkung (Teiler = 1) |
| **Tagesrunde = Fälliges geteilt durch …**<br>`wdh_runde_teiler` | 1: alle fälligen Wiederholungen bis zur Obergrenze. 2 bis 5: nur die Hälfte bis ein Fünftel pro Tag (mindestens „Alles Fällige bis …“). Höher: kürzere Runden, der Stau bleibt länger. | zahl · 1–5 (Schritt 1) | 1 | nächster Lerntag | mittel: 5 war der frühere Wert; 1 baut Stau am schnellsten ab, verlängert aber die Runden |
| **Neu „gesetzte“ Etappen je Lerntag: höchstens …**<br>`wdh_gesetzt_je_lerntag` | Etappen, die ohne eigene Übung als „kann das Kind schon“ gesetzt wurden, kommen höchstens so viele je Lerntag erstmals in die Wiederholung. Höher: schneller durch, aber mehr Wiederholungen am Tag. | zahl · 1–8 (Schritt 1)~ | 3 Etappen | unklar | mittel: verteilt Wiederholungslast neu |
| **Wiederholung zählt nur, wenn selbst richtig**<br>`wdh_nur_selbst` | An: Eine Wiederholung ist nur bestanden, wenn sie im ersten Versuch ohne Tipp richtig war. Aus: auch mit Hilfe oder im zweiten Versuch. | schalter · 0/1 | an | sofort | mittel: lockert oder verschärft, wann Wiederholungsstufen und Sterne vergeben werden |
| **Richtige Testaufgaben zählen als Wiederholung für …**<br>`wdh_test_arten` | Eine richtige Testaufgabe (erster Versuch, ohne Tipp) bringt eine gelandete Etappe eine Wiederholungsstufe voran. Hier wählen, welche Tests das tun: Flugtest und Nachtragstest, Korrektur, Nachtest. Nichts gewählt: aus. | liste_auswahl · Auswahl: blocktest, korrektur, nachtest | ["blocktest"] | sofort | mittel: mehr Testarten = mehr übersprungene Wiederholungen |
| **Mischkarte: beim Üben jede … Bordkarte**<br>`misch_jede` | Beim Üben ist jede so-vielte Bordkarte eine Mischkarte aus einer schon gelandeten Etappe (Klasse 7 und höher). Kleiner: mehr Mischkarten; größer: seltener. | zahl · 2–10 (Schritt 1) | 4 . Bordkarte | sofort | niedrig: verändert nur den Mix der Übungskarten |
| **Mischkarte bis Klasse 6: jede … Bordkarte**<br>`misch_jede_bis_kl6` | Wie oben, aber für Kinder bis Klasse 6 (dort seltener, damit das Neue Vorrang hat). | zahl · 2–10 (Schritt 1) | 6 . Bordkarte | sofort | niedrig: verändert nur den Mix der Übungskarten |
| **Mischkarten erst ab … gelandeten Etappen im Flug**<br>`misch_ab_gelandet` | Mischkarten erscheinen erst, wenn im aktuellen Flug so viele Etappen gelandet sind. 0: gleich von Anfang an. Höher: Mischkarten beginnen später. | zahl · 0–10 (Schritt 1) | 3 Etappen | sofort | niedrig: verändert nur, wann Mischkarten anfangen |
| **Fehler-Bordkarten bevorzugt wiederholen**<br>`fehlerkarten_an` | An: Aufgaben, die das Kind falsch hatte, kommen in der Wiederholung und als Mischkarte bevorzugt wieder – bis es sie selbst richtig löst. „Nur Testkind“ zum Ausprobieren. Aus: wie bisher. | schalter3 · 0 aus · 1 an · 2 nur Testkind | an | sofort | mittel: verändert die Auswahl der Wiederholungs- und Mischkarten für alle Kinder |
| **Fehlerkarte: höchstens … Mal hintereinander bevorzugt**<br>`fehlerkarten_max` | So oft kommt eine Fehlerkarte bevorzugt zurück, solange das Kind sie nicht selbst löst; danach läuft die normale Auswahl. 0: nie bevorzugt. Höher: hartnäckigeres Nachfassen, aber auch Frust. | zahl · 0–6 (Schritt 1)~ | 3 Mal | sofort | mittel: zu hohe Werte lassen dieselbe schwere Aufgabe immer wiederkehren |

- `wdh_runde_max` – Abhängigkeit: `wdh_runde_max_bis_kl6 <= wdh_runde_max` (hart) – Die Obergrenze bis Klasse 6 darf nicht größer sein. · Wirkung: Die Größe wird beim Anlegen der Tagesrunde festgelegt; die heutige Runde bleibt wie begonnen. · Quelle: `supabase/migrations/20261122_wd_s_wiederholungen.sql:61,128-134`; `supabase/migrations/20261128_wd5_staffel_drosseln.sql:43`; `inhalte/plan/wd6-schnittstelle.md`
- `wdh_runde_max_bis_kl6` – Abhängigkeit: `wdh_runde_max_bis_kl6 <= wdh_runde_max` (hart) – Darf nicht über „Tägliche Runde: höchstens“ liegen.; `wdh_runde_min <= wdh_runde_max_bis_kl6` (hart) – „Alles Fällige bis …“ darf nicht darüber liegen. · Quelle: `supabase/migrations/20261122_wd_s_wiederholungen.sql:62,131-134`
- `wdh_runde_min` – Abhängigkeit: `wdh_runde_min <= wdh_runde_max_bis_kl6` (hart) – Darf nicht über der Obergrenze bis Klasse 6 liegen. · Quelle: `supabase/migrations/20261122_wd_s_wiederholungen.sql:60,131-134`; `inhalte/plan/wd6-schnittstelle.md (Z. 97)`
- `wdh_runde_teiler` – Anmerkung: Frühere Werte laut Migration: 5 (WD-1), 2 („mildere Stufe“); heute 1 (Entscheidung A). Bereich 1–5 aus diesen dokumentierten Werten. · Wert beim Einspielen / Repo-Standard: 5 · Quelle: `supabase/migrations/20261128_wd5_staffel_drosseln.sql:43-51`
- `wdh_gesetzt_je_lerntag` – Wirkung: Wird in schule.wdh_staffel_tag gelesen; wann diese Funktion neu verteilt, ist nicht geprüft. · Quelle: `supabase/migrations/20261128_wd5_staffel_drosseln.sql:39-41`; `supabase/migrations/20261122_wd_s4_nacharbeit_921.sql:123`
- `wdh_nur_selbst` – Wirkung: Gilt für neue Antworten. · Quelle: `supabase/migrations/20261122_wd_s3_frische_aufgaben.sql:35`
- `wdh_test_arten` – Wirkung: Gilt für neue Testantworten. · Quelle: `supabase/migrations/20261217_wd6_wiederholung_gezielt.sql:123,102`; `inhalte/plan/wd6-schnittstelle.md (Z. 51, 85)`
- `misch_jede` – Quelle: `supabase/migrations/20261118_w176_t3_mischkarten.sql:21`; `supabase/migrations/20261217_wd6_wiederholung_gezielt.sql (misch_takt)`
- `misch_jede_bis_kl6` – Quelle: `supabase/migrations/20261118_w176_t3_mischkarten.sql:22`
- `misch_ab_gelandet` – Quelle: `supabase/migrations/20261118_w176_t3_mischkarten.sql:23`
- `fehlerkarten_an` – Anmerkung: Beim Einspielen war der Schalter 0 (aus); heute 1 (an). · Wert beim Einspielen / Repo-Standard: aus · Quelle: `supabase/migrations/20261210_fb_s_fehlerkarten.sql:99`; `inhalte/plan/fehlerkarten.md (Z. 52, 57)`
- `fehlerkarten_max` – Anmerkung: Der Server erlaubt 0–20; hier vorsichtig 0–6 vorgeschlagen. · Quelle: `supabase/migrations/20261210_fb_s_fehlerkarten.sql:101`; `inhalte/plan/fehlerkarten.md (Z. 54)`

## Tests

| Regel | Was sich für das Kind ändert | Typ · Bereich | Standard (heute) | Wirkt ab | Risiko |
|---|---|---|---|---|---|
| **Nachtest: Abstand in Lerntagen**<br>`nachtest_abstaende_lerntage` | Nach wie vielen Lerntagen ein Nachtest fällig wird: erster, zweiter, dritter Nachtest (danach gilt der letzte Abstand). Heute steht dort ein Wert (9999), der Nachtests praktisch abschaltet; üblich waren 10, 25 und 60. | zahlenliste · 1–365 (Schritt 1)~ | [9999] | sofort | hoch: von „praktisch aus“ auf 10/25/60 gestellt macht sehr viele Nachtests auf einmal fällig; der Aufgabenvorrat muss reichen |
| **Nachtest wiederholen nach … Lerntagen**<br>`nachtest_wiederholung_lerntage` | War ein Nachtest nicht bestanden, kommt die nächste Runde nach so vielen Lerntagen (ab der Korrektur). Kürzer: schnelleres Nachhaken; länger: mehr Zeit zum Üben. | zahl · 1–14 (Schritt 1)~ | 3 Lerntage | sofort | mittel: verschiebt Fälligkeiten bereits nicht bestandener Nachtests |
| **Nachtest: mindestens … Aufgaben je Flug**<br>`nachtest_min_aufgaben` | Gesamtzahl der Nachtest-Aufgaben eines Flugs; sie wird auf die Pflicht-Etappen verteilt (aufgerundet, mindestens 1 je Etappe). Mehr: gründlicher, braucht mehr Aufgabenvorrat. | zahl · 3–10 (Schritt 1)~ | 5 Aufgaben | nur neue Fälle | mittel: mehr Aufgaben verbrauchen den Vorrat schneller („Vorrat erschöpft“) |
| **Test bestanden ab … % richtig**<br>`schwelle_gesichert` | Ab diesem Anteil richtiger Antworten gilt eine Etappe nach dem Test als gesichert. Höher: strenger. (Bedeutung aus der früheren Entwurfsseite übernommen; im Repo nicht belegt.) | anteil · 50–100 % (Schritt 5) | 80 % | unklar | hoch: Schlüssel im Repo nicht gefunden, Auswirkung nicht belegt; entscheidet, ob Etappen gesichert gelten |
| **Rückreise, wenn Test unter … % richtig**<br>`schwelle_rueckreise` | Liegt das Testergebnis unter diesem Anteil, muss das Kind zurück in die Übung („Rückreise“). Höher: öfter zurück. (Bedeutung aus der früheren Entwurfsseite übernommen; im Repo nicht belegt.) | anteil · 10–95 % (Schritt 5) | 60 % | unklar | hoch: Schlüssel im Repo nicht gefunden; schickt Kinder zurück in die Übung |
| **Tests mit Verstehens-Aufgaben**<br>`verstehen_test_an` | An: In Verstehens-Etappen zieht der Test die Verstehens-Aufgabe, und die Korrektur kommt in gleicher Art. „Nur Testkind“ zum Ausprobieren. Aus: wie bisher. | schalter3 · 0 aus · 1 an · 2 nur Testkind | an | nur neue Fälle | mittel: ändert, welche Aufgaben im Flugtest kommen |

- `nachtest_abstaende_lerntage` – Abhängigkeit: `liste aufsteigend` (hart) – Jeder Abstand mindestens so groß wie der vorige. · Wirkung: Fälligkeit wird bei jedem Abruf neu gerechnet; schon abgeschlossene Flüge können sofort Nachtests fällig haben. · Anmerkung: Bedeutung von 9999 = „aus“ ist aus dem Code abgeleitet (Fälligkeit ab 9999 Lerntagen), nicht ausdrücklich dokumentiert. · Wert beim Einspielen / Repo-Standard: [10, 25, 60] · Quelle: `supabase/migrations/20261208_nf_s_nachtest_freigegeben.sql:79,98-113`; `inhalte/plan/neuer-stil/bestand.md (Z. 96)`
- `nachtest_wiederholung_lerntage` – Quelle: `supabase/migrations/20261208_nf_s_nachtest_freigegeben.sql:80,94-96`
- `nachtest_min_aufgaben` – Wirkung: Die Anzahl wird beim Start einer Testsitzung festgelegt. · Quelle: `supabase/migrations/20261124_nt_s_nachtest_menge.sql:11-19`
- `schwelle_gesichert` – Abhängigkeit: `schwelle_rueckreise <= schwelle_gesichert - 0.05` (hart) – Die Rückreise-Grenze muss mindestens 5 Prozentpunkte unter der Bestehensgrenze liegen. · Wirkung: Die Auswertung steht nicht im Repo (Live-Datenbank). · Anmerkung: Bereich 50–100 % in 5er-Schritten ist vom Nutzer für den Entwurf 2 festgelegt; Bedeutung und Wirkstelle sind unbelegt. · Quelle: (kein Fundort im Repo); `inhalte/design/einstellungen/entwurf2/umsetzung.md (Bereich 50–100 %, 5er-Schritte)`
- `schwelle_rueckreise` – Abhängigkeit: `schwelle_rueckreise <= schwelle_gesichert - 0.05` (hart) – Mindestens 5 Prozentpunkte unter der Bestehensgrenze. · Wirkung: Die Auswertung steht nicht im Repo (Live-Datenbank). · Anmerkung: Bereich 10–95 % ist vom Nutzer für den Entwurf 2 festgelegt; Bedeutung und Wirkstelle sind unbelegt. · Quelle: (kein Fundort im Repo); `inhalte/design/einstellungen/entwurf2/umsetzung.md (Bereich 10–95 %)`
- `verstehen_test_an` – Wirkung: Gilt für Testsitzungen, die ab jetzt gestartet werden. · Anmerkung: Beim Einspielen war der Schalter 0; heute 1. · Wert beim Einspielen / Repo-Standard: aus · Quelle: `supabase/migrations/20261212_vtest_s.sql:132`; `inhalte/plan/neuer-stil/server-schritt.md (Z. 45, 78)`

## Sterne

| Regel | Was sich für das Kind ändert | Typ · Bereich | Standard (heute) | Wirkt ab | Risiko |
|---|---|---|---|---|---|
| **Übung richtig (erster Versuch, ohne Tipp)**<br>`sterne_uebung_richtig` | Sterne für eine selbst richtig gelöste Übungsaufgabe. Höher: das Kind sammelt schneller. | zahl · 0–500 (Schritt 5) | 10 Sterne | nur neue Fälle | niedrig: ändert nur künftig vergebene Sterne |
| **Übung richtig mit Tipp oder im 2. Versuch**<br>`sterne_uebung_mit_hilfe` | Sterne, wenn die Übung erst im zweiten Versuch oder mit Tipp richtig war. | zahl · 0–500 (Schritt 5) | 5 Sterne | nur neue Fälle | niedrig: ändert nur künftig vergebene Sterne |
| **Wiederholung bestanden**<br>`sterne_wdh_richtig` | Sterne je bestandener Wiederholung. | zahl · 0–500 (Schritt 5) | 10 Sterne | nur neue Fälle | niedrig: ändert nur künftig vergebene Sterne |
| **Testaufgabe richtig**<br>`sterne_test_richtig` | Sterne je richtiger Testaufgabe. | zahl · 0–500 (Schritt 5) | 20 Sterne | unklar | niedrig: ändert nur künftig vergebene Sterne |
| **Knobel-Aufgabe richtig**<br>`sterne_bonus_richtig` | Sterne für eine Knobel-Bordkarte, die im ersten Versuch richtig war (je Aufgabe einmal). | zahl · 0–500 (Schritt 5) | 30 Sterne | nur neue Fälle | niedrig: ändert nur künftig vergebene Sterne |
| **Landung ohne Fehler**<br>`sterne_landung_ohne_fehler` | Landungs-Bonus ohne Fehler. | zahl · 0–500 (Schritt 5) | 80 Sterne | nur neue Fälle | niedrig: ändert nur künftig vergebene Sterne |
| **Landung mit wenigen Fehlern**<br>`sterne_landung_wenig_fehler` | Landungs-Bonus mit 1 bis „wenig Fehler“-Grenze Fehlern. | zahl · 0–500 (Schritt 5) | 40 Sterne | nur neue Fälle | niedrig: ändert nur künftig vergebene Sterne |
| **Landung sonst**<br>`sterne_landung_sonst` | Landungs-Bonus bei mehr Fehlern. | zahl · 0–500 (Schritt 5) | 10 Sterne | nur neue Fälle | niedrig: ändert nur künftig vergebene Sterne |
| **Etappe abgelegt**<br>`sterne_etappe_abgelegt` | Sterne, wenn eine Etappe nach den Wiederholungen abgelegt wird. | zahl · 0–500 (Schritt 5) | 30 Sterne | nur neue Fälle | niedrig: ändert nur künftig vergebene Sterne |
| **Flug abgelegt**<br>`sterne_flug_abgelegt` | Sterne, wenn alle Etappen eines Flugs abgelegt sind. | zahl · 0–500 (Schritt 5) | 100 Sterne | nur neue Fälle | niedrig: ändert nur künftig vergebene Sterne |
| **Ort geschafft**<br>`sterne_ort_geschafft` | Sterne, wenn der letzte Flug eines Orts geschafft ist (einmal je Ort). | zahl · 0–500 (Schritt 5) | 100 Sterne | nur neue Fälle | niedrig: ändert nur künftig vergebene Sterne |
| **Expedition geschafft**<br>`sterne_expedition_geschafft` | Sterne, wenn alle Teile einer Expedition erledigt sind. | zahl · 0–500 (Schritt 5) | 150 Sterne | nur neue Fälle | niedrig: ändert nur künftig vergebene Sterne |
| **Expedition fehlerfrei**<br>`sterne_expedition_fehlerfrei` | Sterne, wenn jeder Teil im ersten Versuch ohne Tipp richtig war (statt „geschafft“). | zahl · 0–500 (Schritt 5) | 200 Sterne | nur neue Fälle | niedrig: ändert nur künftig vergebene Sterne |

- `sterne_uebung_richtig` – Wirkung: Bereits gebuchte Sterne bleiben. · Quelle: `supabase/migrations/20261122_fp_s_faire_punkte.sql`; `lernen.js:681`
- `sterne_uebung_mit_hilfe` – Abhängigkeit: `sterne_uebung_mit_hilfe <= sterne_uebung_richtig` (weich) – Mit Hilfe sollte nicht mehr bringen als ohne. · Wirkung: Bereits gebuchte Sterne bleiben. · Quelle: `supabase/migrations/20261122_fp_s_faire_punkte.sql:29`
- `sterne_wdh_richtig` – Wirkung: Bereits gebuchte Sterne bleiben. · Quelle: `supabase/migrations/20261122_wd_s_wiederholungen.sql:65`
- `sterne_test_richtig` – Wirkung: Bereits gebuchte Sterne bleiben. Die Stelle, die den Wert liest, steht nicht im Repo. · Quelle: `supabase/tests/ab_s_abschluss_rauchtest.sql:173`; `supabase/tests/w177_nachtragstest_rauchtest.sql`
- `sterne_bonus_richtig` – Wirkung: Bereits gebuchte Sterne bleiben. · Quelle: `supabase/migrations/20261118_w150_f_stufen_typ_bonus.sql:35`
- `sterne_landung_ohne_fehler` – Abhängigkeit: `sterne_landung_ohne_fehler >= sterne_landung_wenig_fehler` (weich) – Ohne Fehler sollte nicht weniger bringen als mit wenigen. · Wirkung: Bereits gebuchte Sterne bleiben. · Quelle: `supabase/migrations/20261122_fp_s_faire_punkte.sql:30,69`
- `sterne_landung_wenig_fehler` – Abhängigkeit: `sterne_landung_wenig_fehler >= sterne_landung_sonst` (weich) – Wenige Fehler sollten nicht weniger bringen als viele. · Wirkung: Bereits gebuchte Sterne bleiben. · Quelle: `supabase/migrations/20261122_fp_s_faire_punkte.sql:31,69`
- `sterne_landung_sonst` – Wirkung: Bereits gebuchte Sterne bleiben. · Quelle: `supabase/migrations/20261122_fp_s_faire_punkte.sql:32,70`
- `sterne_etappe_abgelegt` – Wirkung: Bereits gebuchte Sterne bleiben. · Quelle: `supabase/migrations/20261122_wd_s_wiederholungen.sql:66`
- `sterne_flug_abgelegt` – Wirkung: Bereits gebuchte Sterne bleiben. · Quelle: `supabase/migrations/20261122_wd_s_wiederholungen.sql:67`
- `sterne_ort_geschafft` – Wirkung: Bereits gebuchte Sterne bleiben. · Quelle: `supabase/migrations/20261126_zp_s_zusatz_plan.sql:9,109`
- `sterne_expedition_geschafft` – Wirkung: Bereits gebuchte Sterne bleiben. · Quelle: `supabase/migrations/20261125_ex_s_expedition.sql:17`; `lernen.js:758`
- `sterne_expedition_fehlerfrei` – Abhängigkeit: `sterne_expedition_fehlerfrei >= sterne_expedition_geschafft` (weich) – Fehlerfrei sollte nicht weniger bringen. · Wirkung: Bereits gebuchte Sterne bleiben. · Quelle: `supabase/migrations/20261125_ex_s_expedition.sql:18`; `lernen.js:758`

## Advent

| Regel | Was sich für das Kind ändert | Typ · Bereich | Standard (heute) | Wirkt ab | Risiko |
|---|---|---|---|---|---|
| **Adventskalender**<br>`advent_aktiv` | Aus: der Kalender ist nicht aktiv und bucht nichts. An: alle Kinder sehen ihn. „Nur Testkind“ zum Ausprobieren. | schalter3 · 0 aus · 1 an · 2 nur Testkind | an | sofort | mittel: Abschalten verbirgt den Kalender; geöffnete Türchen und Gutscheine gehen dabei nicht verloren, sind aber nicht sichtbar |
| **Erstes Türchen ab**<br>`advent_start` | Ab diesem Tag (Ortszeit des Kindes) ist Türchen 1 fällig, Türchen n ab Start + n − 1. Später: alles verschiebt sich. | datum · 2026-11-01 bis 2026-12-31~ | 2026-12-01 | sofort | mittel: verschiebt die Fälligkeit aller Türchen |
| **Türchen nachholen bis (einschließlich)**<br>`advent_nachholen_bis` | Bis zu diesem Tag gehen Türchen auf oder können nachgeholt werden; danach verfallen geschlossene. Früher: das Kind hat weniger Zeit zum Nachholen. | datum · 2026-12-24 bis 2027-02-28~ | 2027-01-06 | sofort | hoch: Ein früheres Datum lässt geschlossene Türchen verfallen – das ist nicht umkehrbar |
| **Kalender sichtbar bis (einschließlich)**<br>`advent_sichtbar_bis` | Bis zu diesem Tag ist der Kalender zu sehen; danach nur noch „Meine Gutscheine“, solange einer offen ist. | datum · 2026-12-24 bis 2027-03-31~ | 2027-01-06 | sofort | niedrig: ändert nur, wie lange der Kalender zu sehen ist |
| **Türchen je Kind und Tag: höchstens …**<br>`advent_max_pro_tag` | So viele Türchen kann ein Kind an einem Tag öffnen (je Türchen eine eigene Etappe). Höher: Nachholen geht schneller, mehr Lernlast an einem Tag. | zahl · 1–5 (Schritt 1) | 2 Türchen | sofort | niedrig: begrenzt nur die Tageslast |
| **Tauschkarte**<br>`advent_tausch` | An: Ein Kind kann Gutscheine mit dem Geschwister tauschen, ohne dessen Zustimmung. Aus: kein Tausch. | schalter · 0/1 | an | sofort | mittel: Tausch ohne Zustimmung des Geschwisters; schon getauschte Gutscheine bleiben getauscht |

- `advent_aktiv` – Wirkung: Der Kalender liest die Einstellung bei jedem Aufruf. · Anmerkung: Beim Einspielen war der Kalender aus (0). · Wert beim Einspielen / Repo-Standard: aus · Quelle: `supabase/migrations/20261209_advent_s.sql:184,205-210`; `inhalte/plan/release-0.97.md`
- `advent_start` – Abhängigkeit: `advent_start <= advent_nachholen_bis` (hart) – Start nicht nach dem Nachhol-Ende.; `advent_nachholen_bis <= advent_start + 60 Tage` (hart) – Nachholzeitraum höchstens 60 Tage. · Wirkung: Verschiebt die Fälligkeit aller Türchen; was mit schon geöffneten Türchen passiert, ist nicht geprüft. · Quelle: `supabase/migrations/20261209_advent_s.sql:185,205-210,214`
- `advent_nachholen_bis` – Abhängigkeit: `advent_start <= advent_nachholen_bis` (hart) – Nicht vor dem Start.; `advent_nachholen_bis <= advent_sichtbar_bis` (hart) – Nicht nach „Kalender sichtbar bis“.; `advent_nachholen_bis <= advent_start + 60 Tage` (hart) – Höchstens 60 Tage nach dem Start. · Quelle: `supabase/migrations/20261209_advent_s.sql:186,205-210,214`
- `advent_sichtbar_bis` – Abhängigkeit: `advent_nachholen_bis <= advent_sichtbar_bis` (hart) – Nicht vor dem Nachhol-Ende. · Quelle: `supabase/migrations/20261209_advent_s.sql:187,205-210,214`
- `advent_max_pro_tag` – Anmerkung: Der Server erlaubt 1–24; 1–5 ist vom Nutzer für Entwurf 2 festgelegt. · Quelle: `supabase/migrations/20261209_advent_s.sql:188,205-210,214`
- `advent_tausch` – Anmerkung: Beim Einspielen war der Tausch aus (0). · Wert beim Einspielen / Repo-Standard: aus · Quelle: `supabase/migrations/20261209_advent_s.sql:189,205-210`; `lernen-advent.js:757`

## Nicht einstellbar

| Regel | heutiger Wert | Art | Begründung |
|---|---|---|---|
| `leitplanke` (Üben und Landung) | {"modus": "pflicht", "…": "Rest im Auftrag abgeschnitten"} | nein-technisch | Kein Beleg im Repo; ein Objekt mit mehreren Feldern gehört nicht auf eine Elternseite. Erst klären, was die Leitplanke steuert. |
| `wdh_sperre_lerntage` (Wiederholung) | 3 | nein-innere-Regel | Innere Regel (Sperrfrist, Stau-Takt oder Erlass): bleibt laut Entscheidung des Nutzers außen vor. Sperrfrist: schützt davor, Antworten aus dem Kopf von gestern zu wiederholen. |
| `misch_jede_stau` (Wiederholung) | 3 | nein-innere-Regel | Innere Regel (Sperrfrist, Stau-Takt oder Erlass): bleibt laut Entscheidung des Nutzers außen vor. Stau-Takt. |
| `misch_stau_ab` (Wiederholung) | 0 | nein-innere-Regel | Innere Regel (Sperrfrist, Stau-Takt oder Erlass): bleibt laut Entscheidung des Nutzers außen vor. Stau-Takt. |
| `misch_ab_stau` (Wiederholung) | 0 | nein-innere-Regel | Innere Regel (Sperrfrist, Stau-Takt oder Erlass): bleibt laut Entscheidung des Nutzers außen vor. Stau-Takt. |
| `wdh_erlass_direkt` (Wiederholung) | 2 | nein-innere-Regel | Innere Regel (Sperrfrist, Stau-Takt oder Erlass): bleibt laut Entscheidung des Nutzers außen vor. Erlass. |
| `wdh_erlass_sauber` (Wiederholung) | 1 | nein-innere-Regel | Innere Regel (Sperrfrist, Stau-Takt oder Erlass): bleibt laut Entscheidung des Nutzers außen vor. Erlass. |
| `wdh_erlass_sterne` (Wiederholung) | an | nein-innere-Regel | Innere Regel (Sperrfrist, Stau-Takt oder Erlass): bleibt laut Entscheidung des Nutzers außen vor. Teil des Erlasses; im Plan als „Vorschlag und Standard“ entschieden. |
| `wdh_spruenge_max` (Wiederholung) | 2 | nein-innere-Regel | Innere Regel (Sperrfrist, Stau-Takt oder Erlass): bleibt laut Entscheidung des Nutzers außen vor. Erlass. |
| `fehlerkarten_pause_lerntage` (Wiederholung) | 2 | nein-innere-Regel | Innere Regel (Sperrfrist, Stau-Takt oder Erlass): bleibt laut Entscheidung des Nutzers außen vor. Sperrfrist; läuft gemeinsam mit der Sperre „3 Lerntage“. |
| `regel_version` (Tests) | 1 | nein-technisch | Technische Kennzahl (Protokoll), keine Lernregel; eine Änderung würde Testprotokolle verwirren. |
| `nachtest_folgerunden` (Tests) | letzter_abstand | nein-technisch | Schlüssel wird im Repo nirgends gelesen; das Verhalten ist fest im Code. Keine bekannten weiteren Werte. |

## Fehlt noch als Regel (heute fest im Code)

Alle Punkte der Gruppe Besprechen; sie wären neue Zeilen in `schule.regel` und müssten im Code (`schule.cockpit_bearbeitungen`, `schule.cockpit_lesen`) statt der festen Bedingung gelesen werden. Nichts davon ist gebaut.

| Vorschlag Schlüssel | Titel | heute fest | Fundstelle |
|---|---|---|---|
| `cockpit_knobel_zaehlt` | Knobel-Aufgaben zählen mit | nein (Knobel-Aufgaben zählen nicht) | `supabase/migrations/20261220_cockpit_s1.sql:158,179`; `inhalte/plan/cockpit-schnittstelle.md (Abschnitt „Nicht gezählt“)` |
| `cockpit_selbst_berichtigt_zaehlt` | Selbst berichtigte Fehler zählen mit | nein (1. Anlauf falsch, 2. richtig: zählt nicht für den Eingang) | `supabase/migrations/20261220_cockpit_s1.sql:143,205,230`; `inhalte/plan/cockpit-schnittstelle.md (Abschnitt „Selbst berichtigt“)` |
| `cockpit_zahlendreher_zaehlt` | Zahlendreher zählen mit | nein (gleiche Ziffern, andere Reihenfolge: zählt nicht, erscheint nicht) | `supabase/migrations/20261220_cockpit_s1.sql:108-121,164` |
| `cockpit_flugtest_gewicht` | Flugtest-Fehler zählen doppelt | ja, Gewicht 2 (Flugtest und Nachtragstest, Testart blocktest) | `supabase/migrations/20261220_cockpit_s1.sql:144,159,256` |
| `cockpit_expedition_zaehlt` | Expeditionen zählen mit | nein (Vorrat expedition ausgeschlossen) | `supabase/migrations/20261220_cockpit_s1.sql:142,158` |
| `cockpit_gleiche_aufgabe_tage` | Dieselbe Aufgabe an zwei Tagen falsch bringt die Etappe nach oben | ja, ab 2 verschiedenen Tagen im Fenster | `supabase/migrations/20261220_cockpit_s1.sql:207,212` |
| `(weitere feste Zahlen im Cockpit)` | Ampel „gelb ab 1,3 × üblich, rot ab 2 × üblich“ und „üblich erst ab 5 Messungen“ | 1,3 / 2,0 / 5 | `supabase/migrations/20261220_cockpit_s1.sql:182-183,243,257` |

## Nicht in `schule.regel`

Zieldatum-Werte (Lerntage je Woche, Tempo, Mindest-Lerntage, Schwelle in Tagen) liegen je Ziel in schule.ziel, nicht in schule.regel; sie gehören nicht auf diese Seite (nur erwähnt). Quelle: supabase/migrations/20261213_zd_s1_zieldatum.sql:158-171,553.

## Annahmen und offene Punkte

- Vier Schlüssel (`leitplanke`, `nachtest_folgerunden`, `schwelle_gesichert`, `schwelle_rueckreise`) kommen im Repo (auch nicht auf den anderen Zweigen, soweit durchsucht) nirgends vor; sie stammen aus der Live-Datenbank. Bei den beiden Schwellen wurde die Bedeutung aus der früheren Entwurfsseite (`inhalte/design/einstellungen/entwurf2/umsetzung.md`) übernommen und ist **unbelegt**.
- `sterne_uebung_richtig`, `sterne_test_richtig`: der ursprüngliche Anlegepunkt ist nicht in den Migrationen des Repos; `sterne_test_richtig` wird nur in Rauchtests, nicht in einer Migration gelesen (Wirkung „unklar“).
- Bereiche aus dem früheren Entwurf 2 (vom Nutzer festgelegt, `entwurf2/umsetzung.md`, Abschnitt „Festgelegt“): Runde 4–30, bis Kl. 6 3–30, mindestens 0–12, Mischkarte jede 2.–10., ab 0–10 Etappen, Bestehen 50–100 %, Rückreise 10–95 % (immer mindestens 5 unter „bestanden“), Türchen 1–5, Sterne 0–500 in 5er-Schritten. Dort waren die Werte je Kind (Besprechen); jetzt gelten alle gemeinsam.
- Bereiche aus dem Server (Prüfung in den Migrationen): Cockpit 1–10 / 3–60, Nachprüfung 1–10 / 3–60, Fehlerkarten 0–2 / 0–30 / 0–20, Erlass 0–2 / 0–4, Stau 1–20 / 0–99 / 0–20, Advent 1–24 und Datumsreihenfolge. Wo der Server weiter erlaubt als die Maske, ist die Maske enger (bewusst).
- Die Maske soll bei einer Änderung dem Server immer den vollen Wert schicken; der Server muss Bereich und harte Abhängigkeiten selbst prüfen (nicht nur die Maske).
