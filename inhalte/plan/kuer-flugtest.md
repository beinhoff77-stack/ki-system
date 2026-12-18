# KF – Kür-Etappen sperren den ersten Flugtest nicht mehr (Plan, 18.12.2026)

Stand: **vorbereitet, nicht eingespielt.** Einspielen nur nach Gegenprüfung und eigenem Satz des Nutzers.
Erzeuger `tools/kuer_flugtest.py`, Test `tools/tests/kuer_flugtest_test.py`, Pakete `tools/tests/aus/kuer_flugtest_*.sql`, Wirkungsabfrage (nur lesen) `tools/tests/aus/kuer_flugtest_wirkung_lesen.sql`.

## Regel
1. Vor dem **ersten** Flugtest (noch kein abgeschlossener `blocktest`) sperren nur noch nicht geschaffte **Pflicht-Etappen der Schulart/Gruppe**.
   Pflicht-Etappen = `schule.stufe_etappen(Kind, Einheit)` – dieselbe vorhandene Funktion, mit der `thema_stufe` schon heute „Test offen“ bestimmt
   (`pflicht_lernziele` über `pflicht_schluessel`: Gruppe, dann Schulart, dann `lernziele_pflicht`; ohne Liste = alle Etappen).
2. Ausnahme: `stufe_etappen` leer (Pflichtliste ausdrücklich leer, z. B. 306/307 für gym_by) → wie heute: alle Etappen sperren, alle Testfragen.
   Ohne jede Pflichtliste liefert `stufe_etappen` alle Etappen → ebenfalls wie heute.
3. Im ersten Flugtest fehlt die Testfrage einer Kür-Etappe (Etappe in `inhalt.etappen`, nicht in `stufe_etappen`), solange `schule.etappe_fertig` für sie nicht gilt
   (gelandet bzw. früher im Test nachgewiesen – dieselbe Prüfung wie `test_bereit`). Gilt für beide Verstehens-Varianten (`verstehen_test_an` an/aus).
   Testfragen zu Lernzielen außerhalb der Etappenliste: unverändert.
4. Unverändert: laufende Sitzung (Start liefert sie wie bisher; `test_bereit` zeigt während eines laufenden Tests und bei Flug ohne Test dieselbe Liste wie heute),
   Nachtragstest, Korrektur, Nachtest, Zusatzflug/„kann er – wiederholen“ (`flug_ohne_test`), alle abgeschlossenen Sitzungen.

## Geänderte Funktionen (Textersatz an 7 Stellen)
| Funktion | md5 alt (DB 18.12.) | md5 neu |
|---|---|---|
| `schule.test_bereit(bigint,bigint)` | 70d15ceea0b61ee7a4d2ef3476ff6698 | 2938bb42387f173e33e8b588843037fc |
| `schule.test_starten_intern(bigint,jsonb)` | 61b22bb14e01ae6a076cf78e54ef4db1 | afa4d7bfa5e2cec6a63fdfa9502b8ec4 |

Gebundene abhängige Funktionen (md5 beim Einspielen geprüft, sonst Abbruch): stufe_etappen, pflicht_lernziele, pflicht_schluessel, kind_gruppe, kind_zweig, etappe_fertig,
lernziele_anlegen, aufgabe_zaehlt, aufgabe_verstehen, verstehen_an, flug_ohne_test, test_antwort_intern, test_abschliessen_intern, nachtest_stand, thema_stufe, api.schule_test_starten.

## Am Funktionstext geprüft (keine weitere Funktion muss geändert werden)
- `test_abschliessen_intern`: `einheit_abgeschlossen`/`flug_erstabschluss` zählen nur `pflicht`-Zeilen → Flug geschafft ohne Kür. Ungetestete Kür-Zeilen bleiben `offen` (pflicht = false).
- Nachtragstest (`test_bereit` v_block, Start): nur `pflicht`-Zeilen mit Status `offen` → eine später gelandete Kür erzwingt **keinen** Nachtragstest (Test F10).
- `nachtest_stand`, `ort_stand`, `thema_stand`, `api.schule_uebersicht`: nur Pflicht-Zeilen → unverändert.
- Korrektur: alle Zeilen mit `fehler` (wie heute); ungetestete Kür wird nie `fehler`.
- Expeditions-Voraussetzungen: `karte_stand.sitzt` (Landung), nicht Test → unverändert.
- Quote/Sterne: Quote = richtige ÷ Fragen dieser Sitzung; Test-Sterne = richtige × `sterne_test_richtig` (`sterne_aus_test`). **Folge:** ohne gelandete Kür weniger Fragen → bis zu (Kür-Fragen × 20) weniger Test-Sterne in diesem Flug.
- Zieldatum/Prozent (`ziel_rechnen_aus` über `schuljahr_fluege_alle`): rechnet mit Landungen, ruft `test_bereit` nicht auf → unverändert. `test_bereit` wird nur von `test_starten_intern` aufgerufen.

## Wirkung an der echten Datenbank (nur lesen, 18.12.2026)
| | Kind 1 | Kind 2 |
|---|---|---|
| Einheiten, deren Flugtest sofort startbar würde | 0 | 0 |
| davon bisher nur durch Kür gesperrt, aber leere Pflichtliste (Ausnahme 2, bleibt gesperrt) | 2 (306, 307) | 0 (306/307 sind Zusatz, ohne Test) |
| Einheiten mit Kür (nicht leere Pflichtliste) / Kür-Etappen | 33 / 54 | 33 / 54 |
| Einheiten ohne Flugtest, in denen Fragen wegfallen (heute keine Kür gelandet) | 29 | 25 |
| wegfallende Testfragen (von bisher) | 50 von 210 | 44 von 204 |
| Einheiten, in denen keine Frage übrig bliebe | 0 | 0 |
Je Einheit fallen 1–6 Fragen weg (33: 6; 18: 4; 8, 17, 23: 3).

## App (lernen.js, nicht geändert)
- Die Sperr-Box „Erst Etappe … “ kommt aus `offene_etappen` des Servers → stimmt danach von selbst.
- „Alle Etappen sitzen – Test starten“ (lernTestBereich) stimmt nicht mehr, wenn Kür offen ist.
- `lernTestFaellig`: „N Bordkarten, eine je Etappe“ zählt alle Etappen (auch Kür) → zu hoch, solange Kür nicht gelandet ist.
- Test-Knopf „Eine Bordkarte je Etappe“ – nur noch je Pflicht- und gelandeter Kür-Etappe.
- `thema_stufe.test_offen` (Reisekarte „Test offen“) zählt schon heute nur `stufe_etappen` → passt jetzt zum Server (bisher: „Test offen“ angezeigt, Start aber gesperrt).

## Testlauf (Nachbau, nicht die echte Datenbank)
`python3 -I tools/tests/kuer_flugtest_test.py` → 79 OK, 0 Fehler.
