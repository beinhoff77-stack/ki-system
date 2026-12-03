# Katalog der einstellbaren Serverregeln

Stand 04.12.2026, berichtigt laut Gegenprüfung 1403. **Entwurf, nichts gebaut, nichts eingespielt.** Maschinenlesbar: `inhalte/plan/einstellungen-katalog.json` (diese Datei ist daraus erzeugt, Erzeuger: `tools/einstellungen_katalog.py`). Kompakte Tabelle: `inhalte/plan/einstellungen-bereiche.md`. Entwurf der Seite: `inhalte/design/einstellungen/entwurf4/index.html`.

Alle Werte gelten **gemeinsam für alle Kinder** (Tabelle `schule.regel`). Innere Regeln (Sperrfristen, Stau-Takt, Erlass) bleiben außen vor; je Wert ein erlaubter Bereich, ein Standard mit „Zurücksetzen“, jede Änderung mit Datum.

## Zählung

63 Regeln stehen in der Datenbank, dazu `stufe3_nicht_schwer_an` (inzwischen live, Wert 0) = 64 Einträge in 63 + 1; **einstellbar: 46** (Stufe 1: 15, Stufe 2: 22, Stufe 3: 9), gesperrt sichtbar: 2, später: 4, nicht einstellbar: 14 (9 innere Regeln, 3 technisch). Dazu 6 Besprechen-Zusatzpunkte als eigenes Paket (unten).

Stufen der Schreibfreigabe: **1** Anzeigegrenzen des Cockpits und alle Sterne-Tarife · **2** Üben und Landung, Wiederholung, Tests (drei Werte) · **3** Nachprüfung (erst nach Speichern von Kriterien und Frist je Besprechung) und Advent mit Saisonregeln. Alle Gruppen bleiben sichtbar; was noch nicht freigegeben ist, erscheint gesperrt mit „kommt mit Stufe n“.

| Gruppe | Einträge | einstellbar | gesperrt sichtbar | später | nicht einstellbar (innere / technisch) |
|---|---|---|---|---|---|
| Besprechen | 6 | 6 | 0 | 0 | 0 (0 / 0) |
| Üben und Landung | 10 | 7 | 1 | 1 | 1 (0 / 1) |
| Wiederholung | 21 | 12 | 0 | 0 | 9 (9 / 0) |
| Tests | 8 | 3 | 0 | 3 | 2 (0 / 2) |
| Sterne | 13 | 13 | 0 | 0 | 0 (0 / 0) |
| Advent | 6 | 5 | 1 | 0 | 0 (0 / 0) |

Lesehilfe: **Standard** = heutiger Wert. **Wirkt ab**: sofort · nächster Lerntag · nur neue Fälle · unklar. **Risiko hoch** = Rückfrage, Server verlangt `bestaetigt`. **Block** = gemeinsam in einem Aufruf speichern.

## Besprechen

| Regel | Was sich für das Kind ändert | Typ · Bereich | Standard (heute) | Stufe | Wirkt ab | Risiko |
|---|---|---|---|---|---|---|
| **Zu besprechen ab … Fehlern**<br>`cockpit_fehler` | Ab so vielen gewichteten Fehlern (Flugtest und Nachtragstest doppelt, selbst berichtigte nicht) in den letzten Lerntagen steht eine Etappe im Cockpit unter „Zu besprechen“. Höher: nur deutliche Fälle stehen oben; niedriger: schon wenige Fehler fallen auf. | zahl · 1–10 (Schritt 1) | 2 Fehler | 1 | sofort | niedrig: ändert nur, was der Lehrer oben sieht |
| **Zeitraum des Cockpits: letzte … Lerntage**<br>`cockpit_lerntage` | So viele Lerntage zurück werden Fehler im Cockpit gezählt. Länger: auch ältere Fehler bleiben sichtbar (auch bei längst Gelandetem); kürzer: nur Frisches zählt. | zahl · 3–60 (Schritt 1) | 20 Lerntage | 1 | sofort | niedrig: ändert nur die Anzeige im Cockpit |
| **Nachprüfung: so viele Aufgaben insgesamt**<br>`cockpit_nachpruefung_anzahl` | Nach „Besprochen“ prüft die App mit so vielen Aufgaben nach (höchstens eine je Lerntag), ob die Etappe sitzt. Mehr: gründlicher, aber länger offen; weniger: schnelleres Urteil. | zahl · 1–5 (Schritt 1) | 3 Aufgaben | 3 · Block nachpruefung | sofort | mittel: kann laufende Nachprüfungen von „offen“ zu „bestanden“ oder „nicht bestanden“ drehen |
| **Nachprüfung bestanden bei … richtigen Antworten**<br>`cockpit_nachpruefung_richtig` | So viele richtige Antworten braucht die Nachprüfung zum Bestehen. Höher: strenger; niedriger: schneller bestanden. Ist es nicht mehr erreichbar, kommt die Etappe wieder nach oben. | zahl · 1–5 (Schritt 1) | 2 richtige | 3 · Block nachpruefung | sofort | mittel: entscheidet, wann eine besprochene Etappe als erledigt gilt oder wiederkommt |
| **Frist der Nachprüfung in Lerntagen**<br>`cockpit_nachpruefung_lerntage` | Nach so vielen Lerntagen ab dem Besprechungstag gilt die Nachprüfung als „überfällig“, aber erst bei MEHR als dieser Frist (sie bleibt trotzdem offen). Länger: mehr Zeit; kürzer: früher ein Hinweis an den Lehrer. | zahl · 3–60 (Schritt 1) | 10 Lerntage | 3 | sofort | niedrig: ändert nur die Kennzeichnung „überfällig“ |
| **Nachprüfungskarten je Lerntag: höchstens …**<br>`cockpit_nachpruefung_je_lerntag` | So viele Etappen werden an einem Lerntag höchstens nachgeprüft. Mehr: Nachprüfungen sind schneller durch, verdrängen aber neue Aufgaben; weniger: ruhiger für das Kind. | zahl · 1–5 (Schritt 1) | 3 Etappen | 3 | sofort | mittel: mehr Nachprüfungskarten verdrängen am selben Tag neue Aufgaben |

- `cockpit_fehler` – Wirkung: Das Cockpit rechnet bei jedem Öffnen neu. · Quelle: `supabase/migrations/20261220_cockpit_s1.sql:83,195`; `inhalte/plan/cockpit-schnittstelle.md`
- `cockpit_lerntage` – Wirkung: Das Cockpit rechnet bei jedem Öffnen neu. · Anmerkung: Standard 20 (Entscheidung 3.12.2026). Achtung: Der Rückfallwert im SQL-Code (schule.wd_regel('cockpit_lerntage', 10)) ist noch 10 und gilt nur, wenn die Regel fehlt; die Seite zeigt immer den Wert aus schule.regel. · Wert beim Einspielen / Repo-Standard: 10 Lerntage · Quelle: `supabase/migrations/20261220_cockpit_s1.sql:84,195`; `inhalte/plan/cockpit-schnittstelle.md (Tabelle „Einstellbare Regeln“)`
- `cockpit_nachpruefung_anzahl` – Abhängigkeit: `cockpit_nachpruefung_richtig <= cockpit_nachpruefung_anzahl` (hart) – Die geforderte Zahl richtiger Antworten darf nicht größer sein als die Zahl der Aufgaben. · Wirkung: Das Ergebnis einer Nachprüfung wird beim Abruf gerechnet; laufende Nachprüfungen können dadurch kippen. · Stufe 3: Erst nachdem Kriterien und Frist beim Anlegen einer Besprechung gespeichert werden; heute werden alte Besprechungen bei einer Änderung neu gewertet. · Quelle: `supabase/migrations/20261222_cockpit_s2.sql:140,319-323`
- `cockpit_nachpruefung_richtig` – Abhängigkeit: `cockpit_nachpruefung_richtig <= cockpit_nachpruefung_anzahl` (hart) – Nicht mehr richtige verlangen, als es Aufgaben gibt (der Server kappt sonst auf die Aufgabenzahl). · Wirkung: Das Ergebnis wird beim Abruf gerechnet; laufende Nachprüfungen können kippen. · Stufe 3: Erst nachdem Kriterien und Frist beim Anlegen einer Besprechung gespeichert werden; heute werden alte Besprechungen bei einer Änderung neu gewertet. · Quelle: `supabase/migrations/20261222_cockpit_s2.sql:141,323`
- `cockpit_nachpruefung_lerntage` – Stufe 3: Erst nachdem Kriterien und Frist beim Anlegen einer Besprechung gespeichert werden; heute werden alte Besprechungen bei einer Änderung neu gewertet. · Quelle: `supabase/migrations/20261222_cockpit_s2.sql:142,319`
- `cockpit_nachpruefung_je_lerntag` – Wirkung: Wirkt schon bei der nächsten Ausgabe, gerechnet gegen das heutige Budget. · Stufe 3: Erst nachdem Kriterien und Frist beim Anlegen einer Besprechung gespeichert werden; heute werden alte Besprechungen bei einer Änderung neu gewertet. · Quelle: `supabase/migrations/20261222_cockpit_s2.sql:143,387,421`

## Üben und Landung

| Regel | Was sich für das Kind ändert | Typ · Bereich | Standard (heute) | Stufe | Wirkt ab | Risiko |
|---|---|---|---|---|---|---|
| **Sachaufgabe zum Landen verlangen**<br>`anwenden_pflicht` | An: Eine Lernkarte gilt erst als gelandet, wenn das Kind mindestens eine Sachaufgabe gelöst hat (nur dort, wo es solche Übungen gibt). Aus: wie bisher. | schalter · 0/1 | aus | 2 | sofort | hoch: Kinder können Karten ohne passende Sachaufgabe nicht mehr landen; Vorrat an Sachaufgaben muss reichen |
| **Aufgabe in neuer Form: jede … Aufgabe**<br>`form_jede` | Innerhalb einer Lernkarte kommt jede so-vielte Aufgabe in einer neuen Form (wenn eine ungelöste da ist). Kleiner: mehr Abwechslung; größer: seltener. 0 (Takt aus) schaltet das ab; 1 ist nicht erlaubt. | zahl_oder_aus · 0 (aus) oder 2–10 | 3 . Aufgabe | 2 | sofort | niedrig: ändert nur die Reihenfolge der Aufgabenformen |
| **Saubere Landung: höchstens … Fehler**<br>`landung_sauber_fehler_max` | Mit so vielen endgültigen Fehlern gilt eine Landung noch als „sauber“ (nicht „Sturmflug“). Höher: mehr Landungen zählen als sauber; niedriger: strenger. Hängt am Erlass von Wiederholungen. | zahl · 0–4 (Schritt 1) | 2 Fehler | 2 | sofort | mittel: steuert Abzeichen und – über „sauber gelandet“ – den Erlass von Wiederholungen |
| **Saubere Landung: höchstens … Bordkarten mehr als nötig**<br>`landung_sauber_mehr_max` | So viele Bordkarten über dem Ziel darf das Kind brauchen und trotzdem „sauber“ landen. Höher: großzügiger; niedriger: strenger. | zahl · 0–10 (Schritt 1) | 4 Bordkarten | 2 | sofort | mittel: wie „Höchstens … Fehler“: beeinflusst Abzeichen und Erlass |
| **Saubere Landung: Stufe höchstens … mal gesenkt**<br>`landung_sauber_stufe_gesenkt_max` | So oft darf die Schwierigkeitsstufe während der Übung sinken (nach je zwei Fehlern in Folge), ohne dass die Landung ihre Auszeichnung „sauber“ verliert. 0: gar nicht. | zahl · 0–2 (Schritt 1) | 0 mal | 2 | sofort | mittel: wie die anderen Regeln der sauberen Landung |
| **Saubere Landung: höchstens … Lerntage**<br>`landung_sauber_lerntage_max` | Optionale Zeitgrenze: Es zählen verschiedene Übungstage; mehr als so viele Tage bis zur Landung zählen nicht mehr als „sauber“. Heute keine Grenze (JSON-null). | zahl_oder_aus · null (aus) oder 1–30 | null | 2 | sofort | mittel: eine Grenze macht langsame, aber saubere Landungen zu „Sturmflug“ |
| **Landungs-Bonus „wenige Fehler“: bis … Fehler**<br>`landung_wenig_fehler_max` | Bis zu so vielen Fehlern gibt die Landung den mittleren Sternebonus („wenig Fehler“); darüber den kleinen. Höher: mehr Kinder erhalten den mittleren Bonus. | zahl · 1–5 (Schritt 1) | 2 Fehler | 2 | sofort | niedrig: verschiebt nur, welcher Sternebonus gilt |

- `anwenden_pflicht` – Wirkung: Gilt auch für begonnene, nie gelandete Etappen; Geschafftes wird nicht zurückgenommen. · Quelle: `supabase/migrations/20261203_ft_s_form_takt.sql:76-78`; `inhalte/plan/form-takt.md (Regel 6)`
- `form_jede` – Wirkung: Gilt ab der nächsten Bordkarte. · Anmerkung: Erlaubt 0 (aus) oder 2–10 (lernen.js:625: 0 = kein Takt). · Quelle: `supabase/migrations/20261203_ft_s_form_takt.sql:74`; `inhalte/plan/form-takt.md`; `lernen.js:625`
- `landung_sauber_fehler_max` – Wirkung: Gilt bei der nächsten Landungswertung, auch für laufende Übungen. · Quelle: `supabase/migrations/20261120_ab_s_abschluss.sql:40,92-97`
- `landung_sauber_mehr_max` – Wirkung: Gilt bei der nächsten Landungswertung, auch für laufende Übungen. · Quelle: `supabase/migrations/20261120_ab_s_abschluss.sql:41,93`
- `landung_sauber_stufe_gesenkt_max` – Wirkung: Gilt bei der nächsten Landungswertung, auch für laufende Übungen. · Anmerkung: Der Code senkt höchstens zweimal (v_st < 2); darum Obergrenze 2. · Quelle: `supabase/migrations/20261120_ab_s_abschluss.sql:42,75-77,94`
- `landung_sauber_lerntage_max` – Wirkung: Gilt bei der nächsten Landungswertung, auch für laufende Übungen. · Anmerkung: null ist ein gültiger, gewollter Wert („keine Grenze“) und etwas anderes als eine fehlende Eingabe. Maske: Schalter „Grenze“ plus Zahl; eine leere Zahl wird abgelehnt, nicht als null gespeichert. · Quelle: `supabase/migrations/20261120_ab_s_abschluss.sql:43,98`
- `landung_wenig_fehler_max` – Wirkung: Gilt bei der nächsten Landungswertung, auch für laufende Übungen. · Quelle: `supabase/migrations/20261122_fp_s_faire_punkte.sql:33,68-70`

## Wiederholung

| Regel | Was sich für das Kind ändert | Typ · Bereich | Standard (heute) | Stufe | Wirkt ab | Risiko |
|---|---|---|---|---|---|---|
| **Tägliche Runde: höchstens … Aufgaben**<br>`wdh_runde_max` | Obergrenze der Wiederholungsaufgaben, die das Kind an einem Tag bekommt (ab Klasse 7). Höher: Wiederholungsstau baut sich schneller ab, die Lernzeit wird länger. | zahl · 4–20 (Schritt 1) | 12 Aufgaben | 2 · Block runde | nächster Lerntag | mittel: verlängert oder verkürzt die tägliche Lernzeit spürbar |
| **Tägliche Runde bis Klasse 6: höchstens … Aufgaben**<br>`wdh_runde_max_bis_kl6` | Wie oben, aber für Kinder bis Klasse 6. Niedriger: kürzere Runden für die Jüngeren. | zahl · 3–15 (Schritt 1) | 10 Aufgaben | 2 · Block runde | nächster Lerntag | mittel: verlängert oder verkürzt die tägliche Lernzeit |
| **Alles Fällige, wenn nur … Aufgaben fällig sind**<br>`wdh_runde_min` | Sind höchstens so viele Wiederholungen fällig, kommen alle dran. Bei „Teiler 1“ (heute) hat der Wert keine Wirkung, weil ohnehin alle Fälligen bis zur Obergrenze kommen. | zahl · 0–10 (Schritt 1) | 6 Aufgaben | 2 · Block runde | nächster Lerntag | niedrig: heute ohne Wirkung (Teiler = 1) |
| **Tagesrunde = Fälliges geteilt durch …**<br>`wdh_runde_teiler` | 1: alle fälligen Wiederholungen bis zur Obergrenze. 2 bis 5: nur die Hälfte bis ein Fünftel pro Tag (mindestens „Alles Fällige bis …“). Höher: kürzere Runden, der Stau bleibt länger. | zahl · 1–5 (Schritt 1) | 1 | 2 | nächster Lerntag | mittel: 5 war der frühere Wert; 1 baut Stau am schnellsten ab, verlängert aber die Runden |
| **Neu „gesetzte“ Etappen je Lerntag: höchstens …**<br>`wdh_gesetzt_je_lerntag` | Etappen, die ohne eigene Übung als „kann das Kind schon“ gesetzt wurden, kommen höchstens so viele je Lerntag erstmals in die Wiederholung. Höher: schneller durch, aber mehr Wiederholungen am Tag. | zahl · 1–6 (Schritt 1) | 3 Etappen | 2 | nur neue Fälle | mittel: verteilt Wiederholungslast neu |
| **Wiederholung zählt nur, wenn selbst richtig**<br>`wdh_nur_selbst` | An: Eine Wiederholung ist nur bestanden, wenn sie im ersten Versuch ohne Tipp richtig war. Aus: auch mit Hilfe oder im zweiten Versuch. | schalter · true/false | true | 2 | sofort | mittel: lockert oder verschärft, wann Wiederholungsstufen und Sterne vergeben werden |
| **Richtige Testaufgaben zählen als Wiederholung für …**<br>`wdh_test_arten` | Eine richtige Testaufgabe (erster Versuch, ohne Tipp) bringt eine gelandete Etappe eine Wiederholungsstufe voran. Hier wählen, welche Tests das tun: Flugtest und Nachtragstest, Korrektur, Nachtest. Nichts gewählt: aus. | liste_auswahl · beliebige Teilmenge von blocktest, korrektur, nachtest | ["blocktest"] | 2 | sofort | mittel: mehr Testarten = mehr übersprungene Wiederholungen |
| **Mischkarte: beim Üben jede … Bordkarte**<br>`misch_jede` | Beim Üben ist jede so-vielte Bordkarte eine Mischkarte aus einer schon gelandeten Etappe (Klasse 7 und höher). Kleiner: mehr Mischkarten; größer: seltener. | zahl · 2–10 (Schritt 1) | 4 . Bordkarte | 2 | sofort | niedrig: verändert nur den Mix der Übungskarten |
| **Mischkarte bis Klasse 6: jede … Bordkarte**<br>`misch_jede_bis_kl6` | Wie oben, aber für Kinder bis Klasse 6 (dort seltener, damit das Neue Vorrang hat). | zahl · 2–10 (Schritt 1) | 6 . Bordkarte | 2 | sofort | niedrig: verändert nur den Mix der Übungskarten |
| **Mischkarten erst ab … gelandeten Etappen im Flug**<br>`misch_ab_gelandet` | Mischkarten erscheinen erst, wenn im aktuellen Flug so viele Etappen gelandet sind. 0: gleich von Anfang an. Höher: Mischkarten beginnen später. | zahl · 1–10 (Schritt 1) | 3 Etappen | 2 | sofort | niedrig: verändert nur, wann Mischkarten anfangen |
| **Fehler-Bordkarten bevorzugt wiederholen**<br>`fehlerkarten_an` | An: Aufgaben, die das Kind falsch hatte, kommen in der Wiederholung und als Mischkarte bevorzugt wieder – bis es sie selbst richtig löst. „Nur Testkind“ zum Ausprobieren. Aus: wie bisher. | schalter3 · 0 aus · 1 an · 2 nur Testkind | an | 2 | sofort | mittel: verändert die Auswahl der Wiederholungs- und Mischkarten für alle Kinder |
| **Fehlerkarte: höchstens … Mal hintereinander bevorzugt**<br>`fehlerkarten_max` | Begrenzt die Serie nicht selbst gelöster Erstversuche, in der eine Aufgabe bevorzugt zurückkommt (nicht die Zahl der Anzeigen). 0: nie bevorzugt. Höher: hartnäckigeres Nachfassen, aber auch Frust. | zahl · 0–6 (Schritt 1) | 3 Mal | 2 | sofort | mittel: zu hohe Werte lassen dieselbe schwere Aufgabe immer wiederkehren |

- `wdh_runde_max` – Abhängigkeit: `wdh_runde_max_bis_kl6 <= wdh_runde_max` (hart) – Die Obergrenze bis Klasse 6 darf nicht größer sein. · Wirkung: Wirkt beim Erzeugen der nächsten Runde; die heute begonnene Runde behält ihre Größe. · Quelle: `supabase/migrations/20261122_wd_s_wiederholungen.sql:61,128-134`; `supabase/migrations/20261128_wd5_staffel_drosseln.sql:43`; `inhalte/plan/wd6-schnittstelle.md`
- `wdh_runde_max_bis_kl6` – Abhängigkeit: `wdh_runde_max_bis_kl6 <= wdh_runde_max` (hart) – Darf nicht über „Tägliche Runde: höchstens“ liegen.; `wdh_runde_min <= wdh_runde_max_bis_kl6` (hart) – „Alles Fällige bis …“ darf nicht darüber liegen. · Wirkung: Wirkt beim Erzeugen der nächsten Runde; die heute begonnene Runde behält ihre Größe. · Quelle: `supabase/migrations/20261122_wd_s_wiederholungen.sql:62,131-134`
- `wdh_runde_min` – Abhängigkeit: `wdh_runde_min <= wdh_runde_max_bis_kl6` (hart) – Darf nicht über der Obergrenze bis Klasse 6 liegen. · Wirkung: Wirkt beim Erzeugen der nächsten Runde; die heute begonnene Runde behält ihre Größe. · Quelle: `supabase/migrations/20261122_wd_s_wiederholungen.sql:60,131-134`; `inhalte/plan/wd6-schnittstelle.md (Z. 97)`
- `wdh_runde_teiler` – Wirkung: Wirkt beim Erzeugen der nächsten Runde. · Anmerkung: Frühere Werte laut Migration: 5 (WD-1), 2 („mildere Stufe“); heute 1 (Entscheidung A). Bereich 1–5 aus diesen dokumentierten Werten. · Wert beim Einspielen / Repo-Standard: 5 · Quelle: `supabase/migrations/20261128_wd5_staffel_drosseln.sql:43-51`
- `wdh_gesetzt_je_lerntag` – Wirkung: Gilt ab der nächsten Staffelung; bestehende Termine bleiben. · Quelle: `supabase/migrations/20261128_wd5_staffel_drosseln.sql:39-41`; `supabase/migrations/20261122_wd_s4_nacharbeit_921.sql:123`
- `wdh_nur_selbst` – Wirkung: Gilt für neue Antworten. · Anmerkung: JSON-Boolean (true/false), nicht 0/1. · Quelle: `supabase/migrations/20261122_wd_s3_frische_aufgaben.sql:35`
- `wdh_test_arten` – Wirkung: Gilt für neue Testantworten. · Anmerkung: Beliebige Teilmenge von blocktest, korrektur, nachtest (auch leer = aus). · Quelle: `supabase/migrations/20261217_wd6_wiederholung_gezielt.sql:123,102`; `inhalte/plan/wd6-schnittstelle.md (Z. 51, 85)`
- `misch_jede` – Quelle: `supabase/migrations/20261118_w176_t3_mischkarten.sql:21`; `supabase/migrations/20261217_wd6_wiederholung_gezielt.sql (misch_takt)`
- `misch_jede_bis_kl6` – Abhängigkeit: `misch_jede_bis_kl6 >= misch_jede` (weich) – Für Jüngere sollte der Abstand nicht kleiner sein als für Ältere. · Quelle: `supabase/migrations/20261118_w176_t3_mischkarten.sql:22`
- `misch_ab_gelandet` – Anmerkung: 0 erst erlaubt, wenn der ältere App-Pfad 0 verträgt. · Quelle: `supabase/migrations/20261118_w176_t3_mischkarten.sql:23`
- `fehlerkarten_an` – Anmerkung: Beim Einspielen war der Schalter 0 (aus); heute 1 (an). · Wert beim Einspielen / Repo-Standard: aus · Quelle: `supabase/migrations/20261210_fb_s_fehlerkarten.sql:99`; `inhalte/plan/fehlerkarten.md (Z. 52, 57)`
- `fehlerkarten_max` – Anmerkung: Der Server erlaubt 0–20; die Seite 0–6. · Quelle: `supabase/migrations/20261210_fb_s_fehlerkarten.sql:101`; `inhalte/plan/fehlerkarten.md (Z. 54)`

## Tests

| Regel | Was sich für das Kind ändert | Typ · Bereich | Standard (heute) | Stufe | Wirkt ab | Risiko |
|---|---|---|---|---|---|---|
| **Nachtest wiederholen nach … Lerntagen**<br>`nachtest_wiederholung_lerntage` | War ein Nachtest nicht bestanden, kommt die nächste Runde nach so vielen Lerntagen (ab der Korrektur). Kürzer: schnelleres Nachhaken; länger: mehr Zeit zum Üben. Wirkt praktisch nicht, solange Nachtests aus sind. | zahl · 1–14 (Schritt 1) | 3 Lerntage | 2 | sofort | mittel: verschiebt Fälligkeiten bereits nicht bestandener Nachtests |
| **Nachtest: mindestens … Aufgaben je Flug**<br>`nachtest_min_aufgaben` | Zielwert für die Zahl der Nachtest-Aufgaben eines Flugs; sie wird auf die Pflicht-Etappen verteilt (aufgerundet, mindestens 1 je Etappe). Mehr: gründlicher, braucht mehr Aufgabenvorrat. Wirkt praktisch nicht, solange Nachtests aus sind. | zahl · 3–10 (Schritt 1) | 5 Aufgaben | 2 | nur neue Fälle | mittel: mehr Aufgaben verbrauchen den Vorrat schneller („Vorrat erschöpft“) |
| **Tests mit Verstehens-Aufgaben**<br>`verstehen_test_an` | An: In Verstehens-Etappen zieht der Test die Verstehens-Aufgabe, und die Korrektur kommt in gleicher Art. „Nur Testkind“ zum Ausprobieren. Aus: wie bisher. | schalter3 · 0 aus · 1 an · 2 nur Testkind | an | 2 | nur neue Fälle | mittel: ändert, welche Aufgaben im Flugtest kommen |

- `nachtest_wiederholung_lerntage` – Quelle: `supabase/migrations/20261208_nf_s_nachtest_freigegeben.sql:80,94-96`
- `nachtest_min_aufgaben` – Wirkung: Die Anzahl wird beim Start einer Testsitzung festgelegt. · Quelle: `supabase/migrations/20261124_nt_s_nachtest_menge.sql:11-19`
- `verstehen_test_an` – Wirkung: Gilt für Testsitzungen, die ab jetzt gestartet werden. · Anmerkung: Beim Einspielen war der Schalter 0; heute 1. · Wert beim Einspielen / Repo-Standard: aus · Quelle: `supabase/migrations/20261212_vtest_s.sql:132`; `inhalte/plan/neuer-stil/server-schritt.md (Z. 45, 78)`

## Sterne

| Regel | Was sich für das Kind ändert | Typ · Bereich | Standard (heute) | Stufe | Wirkt ab | Risiko |
|---|---|---|---|---|---|---|
| **Übung richtig (erster Versuch, ohne Tipp)**<br>`sterne_uebung_richtig` | Sterne für eine selbst richtig gelöste Übungsaufgabe. Höher: das Kind sammelt schneller. | zahl · 0–50 (Schritt 5) | 10 Sterne | 1 | nur neue Fälle | niedrig: ändert nur künftig vergebene Sterne |
| **Übung richtig mit Tipp oder im 2. Versuch**<br>`sterne_uebung_mit_hilfe` | Sterne, wenn die Übung erst im zweiten Versuch oder mit Tipp richtig war. | zahl · 0–50 (Schritt 5) | 5 Sterne | 1 | nur neue Fälle | niedrig: ändert nur künftig vergebene Sterne |
| **Wiederholung bestanden**<br>`sterne_wdh_richtig` | Sterne je bestandener Wiederholung. | zahl · 0–50 (Schritt 5) | 10 Sterne | 1 | nur neue Fälle | niedrig: ändert nur künftig vergebene Sterne |
| **Testaufgabe richtig**<br>`sterne_test_richtig` | Sterne je richtiger Testaufgabe. | zahl · 0–50 (Schritt 5) | 20 Sterne | 1 | sofort | niedrig: ändert nur künftig vergebene Sterne |
| **Knobel-Aufgabe richtig**<br>`sterne_bonus_richtig` | Sterne für eine Knobel-Bordkarte, die im ersten Versuch richtig war (je Aufgabe einmal). | zahl · 0–100 (Schritt 5) | 30 Sterne | 1 | nur neue Fälle | niedrig: ändert nur künftig vergebene Sterne |
| **Landung ohne Fehler**<br>`sterne_landung_ohne_fehler` | Landungs-Bonus ohne Fehler. | zahl · 0–200 (Schritt 5) | 80 Sterne | 1 | nur neue Fälle | niedrig: ändert nur künftig vergebene Sterne |
| **Landung mit wenigen Fehlern**<br>`sterne_landung_wenig_fehler` | Landungs-Bonus mit 1 bis „wenig Fehler“-Grenze Fehlern. | zahl · 0–150 (Schritt 5) | 40 Sterne | 1 | nur neue Fälle | niedrig: ändert nur künftig vergebene Sterne |
| **Landung sonst**<br>`sterne_landung_sonst` | Landungs-Bonus bei mehr Fehlern. | zahl · 0–100 (Schritt 5) | 10 Sterne | 1 | nur neue Fälle | niedrig: ändert nur künftig vergebene Sterne |
| **Etappe abgelegt**<br>`sterne_etappe_abgelegt` | Sterne, wenn eine Etappe nach den Wiederholungen abgelegt wird. | zahl · 0–100 (Schritt 5) | 30 Sterne | 1 | nur neue Fälle | niedrig: ändert nur künftig vergebene Sterne |
| **Flug abgelegt**<br>`sterne_flug_abgelegt` | Sterne, wenn alle Etappen eines Flugs abgelegt sind. | zahl · 0–250 (Schritt 5) | 100 Sterne | 1 | nur neue Fälle | niedrig: ändert nur künftig vergebene Sterne |
| **Ort geschafft**<br>`sterne_ort_geschafft` | Sterne, wenn der letzte Flug eines Orts geschafft ist (einmal je Ort). | zahl · 0–250 (Schritt 5) | 100 Sterne | 1 | nur neue Fälle | niedrig: ändert nur künftig vergebene Sterne |
| **Expedition geschafft**<br>`sterne_expedition_geschafft` | Sterne, wenn alle Teile einer Expedition erledigt sind. | zahl · 0–300 (Schritt 5) | 150 Sterne | 1 | nur neue Fälle | niedrig: ändert nur künftig vergebene Sterne |
| **Expedition fehlerfrei**<br>`sterne_expedition_fehlerfrei` | Sterne, wenn jeder Teil im ersten Versuch ohne Tipp richtig war (statt „geschafft“). | zahl · 0–300 (Schritt 5) | 200 Sterne | 1 | nur neue Fälle | niedrig: ändert nur künftig vergebene Sterne |

- `sterne_uebung_richtig` – Wirkung: Bereits gebuchte Sterne bleiben. Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen. · Quelle: `supabase/migrations/20261122_fp_s_faire_punkte.sql`; `lernen.js:681`
- `sterne_uebung_mit_hilfe` – Abhängigkeit: `sterne_uebung_mit_hilfe <= sterne_uebung_richtig` (weich) – Mit Hilfe sollte nicht mehr bringen als selbst gelöst. · Wirkung: Bereits gebuchte Sterne bleiben. Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen. · Quelle: `supabase/migrations/20261122_fp_s_faire_punkte.sql:29`
- `sterne_wdh_richtig` – Wirkung: Bereits gebuchte Sterne bleiben. Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen. · Quelle: `supabase/migrations/20261122_wd_s_wiederholungen.sql:65`
- `sterne_test_richtig` – Wirkung: Gilt beim Testabschluss, auch für vorher gestartete Tests. Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen. · Quelle: `supabase/tests/ab_s_abschluss_rauchtest.sql:173`; `supabase/tests/w177_nachtragstest_rauchtest.sql`
- `sterne_bonus_richtig` – Wirkung: Bereits gebuchte Sterne bleiben. Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen. · Quelle: `supabase/migrations/20261118_w150_f_stufen_typ_bonus.sql:35`
- `sterne_landung_ohne_fehler` – Abhängigkeit: `sterne_landung_ohne_fehler >= sterne_landung_wenig_fehler` (weich) – Ohne Fehler sollte nicht weniger bringen als mit wenigen. · Wirkung: Bereits gebuchte Sterne bleiben. Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen. · Quelle: `supabase/migrations/20261122_fp_s_faire_punkte.sql:30,69`
- `sterne_landung_wenig_fehler` – Abhängigkeit: `sterne_landung_wenig_fehler >= sterne_landung_sonst` (weich) – Wenige Fehler sollten nicht weniger bringen als viele. · Wirkung: Bereits gebuchte Sterne bleiben. Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen. · Quelle: `supabase/migrations/20261122_fp_s_faire_punkte.sql:31,69`
- `sterne_landung_sonst` – Wirkung: Bereits gebuchte Sterne bleiben. Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen. · Quelle: `supabase/migrations/20261122_fp_s_faire_punkte.sql:32,70`
- `sterne_etappe_abgelegt` – Wirkung: Bereits gebuchte Sterne bleiben. Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen. · Quelle: `supabase/migrations/20261122_wd_s_wiederholungen.sql:66`
- `sterne_flug_abgelegt` – Wirkung: Bereits gebuchte Sterne bleiben. Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen. · Quelle: `supabase/migrations/20261122_wd_s_wiederholungen.sql:67`
- `sterne_ort_geschafft` – Wirkung: Bereits gebuchte Sterne bleiben. Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen. · Quelle: `supabase/migrations/20261126_zp_s_zusatz_plan.sql:9,109`
- `sterne_expedition_geschafft` – Wirkung: Bereits gebuchte Sterne bleiben. Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen. · Quelle: `supabase/migrations/20261125_ex_s_expedition.sql:17`; `lernen.js:758`
- `sterne_expedition_fehlerfrei` – Abhängigkeit: `sterne_expedition_fehlerfrei >= sterne_expedition_geschafft` (weich) – Fehlerfrei sollte nicht weniger bringen. · Wirkung: Bereits gebuchte Sterne bleiben. Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen. · Quelle: `supabase/migrations/20261125_ex_s_expedition.sql:18`; `lernen.js:758`

## Advent

| Regel | Was sich für das Kind ändert | Typ · Bereich | Standard (heute) | Stufe | Wirkt ab | Risiko |
|---|---|---|---|---|---|---|
| **Adventskalender**<br>`advent_aktiv` | Aus: der Kalender ist nicht aktiv und bucht nichts. An: alle Kinder sehen ihn. „Nur Testkind“ zum Ausprobieren. | schalter3 · 0 aus · 1 an · 2 nur Testkind | an | 3 | sofort | mittel: Abschalten verbirgt den Kalender; geöffnete Türchen und Gutscheine gehen dabei nicht verloren, sind aber nicht sichtbar |
| **Türchen nachholen bis (einschließlich)**<br>`advent_nachholen_bis` | Bis zu diesem Tag gehen Türchen auf oder können nachgeholt werden; danach verfallen geschlossene. Früher: das Kind hat weniger Zeit zum Nachholen. | datum · 2027-01-06 bis 2027-01-30 | 2027-01-06 | 3 · Block advent_ende | sofort | hoch: Ein früheres Datum lässt geschlossene Türchen verfallen – das ist nicht umkehrbar |
| **Kalender sichtbar bis (einschließlich)**<br>`advent_sichtbar_bis` | Bis zu diesem Tag ist der Kalender zu sehen; danach nur noch „Meine Gutscheine“, solange einer offen ist. | datum · 2027-01-06 bis 2027-03-31 | 2027-01-06 | 3 · Block advent_ende | sofort | niedrig: ändert nur, wie lange der Kalender zu sehen ist |
| **Türchen je Kind und Tag: höchstens …**<br>`advent_max_pro_tag` | So viele Türchen kann ein Kind an einem Tag öffnen (je Türchen eine eigene Etappe). Höher: Nachholen geht schneller, mehr Lernlast an einem Tag. | zahl · 1–5 (Schritt 1) | 2 Türchen | 3 | sofort | niedrig: begrenzt nur die Tageslast |
| **Tauschkarte**<br>`advent_tausch` | An: Ein Kind kann Gutscheine mit dem Geschwister tauschen, ohne dessen Zustimmung. Aus: kein Tausch. | schalter · 0/1 | an | 3 | sofort | mittel: Tausch ohne Zustimmung des Geschwisters; schon getauschte Gutscheine bleiben getauscht |

- `advent_aktiv` – Wirkung: Der Kalender liest die Einstellung bei jedem Aufruf. · Anmerkung: Beim Einspielen war der Kalender aus (0). · Stufe 3: Erst mit den Saisonregeln für den Advent (Start fest, Enddaten nur verlängern). · Wert beim Einspielen / Repo-Standard: aus · Quelle: `supabase/migrations/20261209_advent_s.sql:184,205-210`; `inhalte/plan/release-0.97.md`
- `advent_nachholen_bis` – Abhängigkeit: `advent_start + 23 Tage <= advent_nachholen_bis` (hart) – Mindestens 23 Tage nach dem Start.; `advent_nachholen_bis <= advent_start + 60 Tage` (hart) – Höchstens 60 Tage nach dem Start.; `advent_nachholen_bis <= advent_sichtbar_bis` (hart) – Nicht nach „Kalender sichtbar bis“. · Wirkung: Nach Beginn der Saison nur verlängern, nicht verkürzen. · Stufe 3: Erst mit den Saisonregeln für den Advent (Start fest, Enddaten nur verlängern). · Quelle: `supabase/migrations/20261209_advent_s.sql:186,205-210,214`
- `advent_sichtbar_bis` – Abhängigkeit: `advent_nachholen_bis <= advent_sichtbar_bis` (hart) – Nicht vor dem Nachhol-Ende. · Wirkung: Nach Beginn der Saison nur verlängern, nicht verkürzen. · Stufe 3: Erst mit den Saisonregeln für den Advent (Start fest, Enddaten nur verlängern). · Quelle: `supabase/migrations/20261209_advent_s.sql:187,205-210,214`
- `advent_max_pro_tag` – Wirkung: Senken wirkt frühestens am nächsten Ortstag des Kindes. · Anmerkung: Der Server erlaubt 1–24; 1–5 ist vom Nutzer für Entwurf 2 festgelegt. · Stufe 3: Erst mit den Saisonregeln für den Advent (Start fest, Enddaten nur verlängern). · Quelle: `supabase/migrations/20261209_advent_s.sql:188,205-210,214`
- `advent_tausch` – Anmerkung: Beim Einspielen war der Tausch aus (0). · Stufe 3: Erst mit den Saisonregeln für den Advent (Start fest, Enddaten nur verlängern). · Wert beim Einspielen / Repo-Standard: aus · Quelle: `supabase/migrations/20261209_advent_s.sql:189,205-210`; `lernen-advent.js:757`

## Gesperrt sichtbar, später, nicht einstellbar

| Regel | heutiger Wert | Art | Begründung |
|---|---|---|---|
| `verstehen_landung_an` (Üben und Landung) | aus | spaeter | Die App kann das noch nicht; erst anbieten, wenn der App-Teil fertig ist (Entscheidung des Nutzers 3.12.2026). |
| `stufe3_nicht_schwer_an` (Üben und Landung) | aus | nein-gesperrt | Inzwischen live mit Wert 0. Einschalten läuft über ein eigenes Paket, nicht über die Seite (laut Gegenprüfung 1403); gesperrt, kein Zurücksetzen. |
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
| `nachtest_abstaende_lerntage` (Tests) | [9999] | spaeter | Erste Fassung ohne diese Regel: heute steht der Wert auf „praktisch aus“ (9999); Einschalten macht auf einen Schlag viele Nachtests fällig (Entscheidung des Nutzers 3.12.2026). |
| `schwelle_gesichert` (Tests) | 80 % | spaeter | Im Repo nicht gefunden; erst klären, wo die Schwelle wirkt (Entscheidung des Nutzers 3.12.2026). |
| `schwelle_rueckreise` (Tests) | 60 % | spaeter | Im Repo nicht gefunden; erst klären, wo die Schwelle wirkt (Entscheidung des Nutzers 3.12.2026). |
| `regel_version` (Tests) | 1 | nein-technisch | Technische Kennzahl (Protokoll), keine Lernregel; eine Änderung würde Testprotokolle verwirren. |
| `nachtest_folgerunden` (Tests) | letzter_abstand | nein-technisch | Schlüssel wird im Repo nirgends gelesen; das Verhalten ist fest im Code. Keine bekannten weiteren Werte. |
| `advent_start` (Advent) | 2026-12-01 | nein-gesperrt | In der laufenden Saison fest (1.12.2026, gesperrt); Verschieben würde die Fälligkeit aller Türchen ändern (laut Gegenprüfung 1403). |

## Später: fehlt noch als Regel (heute fest im Code)

Alle Punkte der Gruppe Besprechen; sie wären neue Zeilen in `schule.regel` und müssten im Code (`schule.cockpit_bearbeitungen`, `schule.cockpit_lesen`) statt der festen Bedingung gelesen werden. Eigenes Paket nach der ersten Fassung; nichts davon ist gebaut.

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

- Vier Schlüssel (`leitplanke`, `nachtest_folgerunden`, `schwelle_gesichert`, `schwelle_rueckreise`) kommen im Repo nirgends vor; sie stammen aus der Live-Datenbank. Die Bedeutung der beiden Schwellen ist unbelegt.
- `sterne_uebung_richtig`, `sterne_test_richtig`: der Anlegepunkt ist nicht in den Migrationen des Repos.
- Bereiche für Fassung 1: festgelegt laut Gegenprüfung 1403 (ganzzahlig, Sterne in 5er-Schritten); Server-Obergrenzen bleiben weiter (Cockpit 1–10 / 3–60, Nachprüfung 1–10, Fehlerkarten 0–20, Advent 1–24).
- Die Seite sendet immer den vollen Wert; Bereich und harte Abhängigkeiten prüft der Server selbst (siehe `einstellungen-server-vorschlag.md`).
