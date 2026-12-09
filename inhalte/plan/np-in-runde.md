# NP-RUNDE – Nachprüfung in der täglichen Wiederholungs-Runde (Entwurf, 9.12.2026)

Entscheidung des Nutzers (9.12.): Die Nachprüfung nach „Besprochen“ gehört in die Wiederholungsfragen (Check-in), verteilt auf 7 Lerntage, ohne Verfall.
Paket: `supabase/migrations/20270111_np_runde.sql` (= `tools/tests/aus/np_runde_einspielen.sql`), Probe `np_runde_probe.sql`, Rücknahme `np_runde_ruecknahme.sql`. Test: `tools/tests/np_runde_test.py` (lokaler PostgreSQL-Nachbau mit den Live-Funktionstexten aus `tools/tests/np_runde_live/`, md5(prosrc) gegen Live geprüft). Prüfklasse 3.

## Bestand (Live 9.12., Funktionstexte gelesen)
- Die Runde legt `wdh_runde_holen` einmal je Kind und Lerntag beim ersten Abruf an (`wiederholung_intern`, API `schule_wiederholung`): fällige Etappen (`karte_faellig`), Größe `wdh_runde_groesse` (6 bis 12, Kl. ≤ 6: 10), ein Drittel die am längsten fälligen, Rest Fehler zuerst. Die App zeigt die Zeilen mit `pflicht` als Check-in „n von runde“; „Runde gemacht“ setzt der Server (`wdh_runde_pruefen`).
- Die Aufgabe je Zeile wählt `wdh_aufgabe_waehlen` (frisch, nicht aus den letzten 3 Lerntagen, zufällig).
- Die Antwort geht über `uebung_pruefen_wd` -> `versuch` -> Trigger `versuch_karte` -> `karte_buchen` (richtig/falsch, bei gelandeten Etappen die Wiederholung: falsch = wdh_fehler 1 und morgen wieder fällig, zweites falsch = Etappe wieder offen; richtig und fällig = Stufe + 1) und Trigger `karte_wdh_ereignis` (Zeile „bearbeitet“, Sterne `wdh`, Erlass, Ablegen) und `karte_wdh_zaehler` (wdh_fragen A–E nur bei FÄLLIGER Etappe).
- Wichtig: Ist die Etappe NICHT fällig, tut `karte_wdh_ereignis` nichts weiter – aber `karte_buchen` bucht auch dann „falsch“ als Wiederholungs-Fehler (morgen fällig, beim zweiten Mal wieder offen). Das verhindert das Paket für Nachprüf-Fragen (Trigger `karte_np_takt`).
- Die App liest nur: `runde`, `runde_offen`, `runde_gemacht`, `faellig`, je Aufgabe `pflicht`, `lernziel`, `wdh_stufe` (nur Anzeige in der Etappen-Übersicht, nicht im Check-in).

## Entwurf
1. Je offener Nachprüfung höchstens eine Frage je Lerntag. Frage k kommt frühestens am Lerntag 1 + v + 2·(k-1) (v = 0, 1, 2 nach Rang der Besprechung mod 3, damit die Etappen versetzt kommen). Lerntag 1 = erster Lerntag NACH dem Besprechungstag; Altfälle: nach dem Einspiel-Datum (Regel `cockpit_np_runde_ab`). Spätestens am Lerntag 7 kann die dritte Frage kommen.
2. Die Fragen werden beim Anlegen der Tagesrunde als Zeilen mit `np_aufgabe_id` ergänzt (`np_runde_ergaenzen`, aus `wdh_runde_holen`-Hülle), zusätzlich zu den fälligen Wiederholungen, `ziel` steigt entsprechend. Nichts verbraucht ein Kontingent: unbeantwortet = am nächsten Lerntag wieder (die Runde wird neu gebildet). Obergrenze `cockpit_np_runde_max` = 4 je Runde (Standardwert; Reihenfolge: Etappen ohne gezählte Antwort zuerst, dann älteste Besprechung).
3. Nur gelandete Etappen mit geprüfter/freigegebener Einheit, Status offen, heute noch nicht beantwortet, nicht schon als reguläre Zeile in der Runde (dann zählt die reguläre Frage für beides – das tat `cockpit_nachpruefung` schon). Aufgabe: Übung, Stufe 2/3, aus der Menge `cockpit_np_aufgabe`, nicht schon gezählt, in den letzten 3 Lerntagen nicht gesehen.
4. Nachprüf-Frage = KEINE Wiederholung: bei nicht fälliger Etappe setzt `karte_np_takt` Stufe, Fälligkeit, wdh_fehler, sitzt, Erlass und wdh_fragen auf den Stand vor der Antwort zurück. Richtig/falsch zählt für die Nachprüfung und für das Cockpit („neuer Fehler“, 2 falsch = nicht bestanden/wieder da). Übungssterne wie bei jeder Übungsaufgabe (nicht Wiederholungssterne).
5. Frist 7 Lerntage (Regel `cockpit_nachpruefung_lerntage` 10 -> 7), gezählt nach dem Besprechungstag (Altfälle: nach dem Einspiel-Datum); überfällig erst am 8. Lerntag. Hülle um `cockpit_nachpruefung`.
6. Mischkarten-Nachprüfung aus (Variante A, empfohlen): `cockpit_np_karten` liefert `[]`, solange `cockpit_np_runde` = 1. Gründe: sonst doppelte Ausgabe derselben Etappe und das alte Budget. Regel auf 0 = alter Weg.
7. Wieder offene Etappe: keine Frage, solange nicht gelandet; Frist läuft weiter. Wieder gelandet: Fragen setzen ein.

## Abweichungen von den Vorgaben
- „Gleichmäßig 1, 3/4, 6/7“: umgesetzt als 1, 3, 5 (+ v), weil die Entscheidung nach 2 richtigen schon an Tag 3 bis 5 fällt und 7 Tage für Fehler-Nachläufer bleiben.
- Falsche Nachprüf-Antwort setzt den Wiederholungs-Takt NICHT in Gang (Vorschlag des Projektleiters). Bisher hat eine falsche Mischkarten-Antwort die Etappe für morgen fällig gemacht (`karte_faellig_machen`). Das entfällt.
- Heute (9.12.) gibt es keine Nachprüf-Frage mehr (die Runde von heute besteht), erster Tag ist der 10.12.
- Wird die Tagesrunde bereits „gemacht“ angelegt (nichts fällig), wird sie durch die Nachprüf-Zeilen wieder geöffnet (`fertig_am` leer): das Kind sieht dann einen Check-in nur mit Nachprüf-Fragen.

## Wirkung auf Kind 1 / Kind 2 (Lerntage ab 10.12., alle Fragen richtig, jeden Tag gelernt)
Kind 1 (5 Etappen): 1, 1, 1, 2, 2, 0, 0 Fragen. Kind 2 (9 Etappen): 1, 2, 4, 2, 2, 1, 0 Fragen (rechnerisch aus dem Live-Stand und der Formel; Fehler bringen eine dritte Frage).

## App
Server-Paket wirkt ohne neue App-Fassung (Runde, `runde`, `pflicht` kommen vom Server). Für eine App-Fassung (nur Texte): Info-Seite „Die Nachprüfung“ (lernen.js ~6926-6934: „Die Aufgaben kommen als ganz normale Bordkarten“, „mehr als 10 gezählte Lerntage“ -> „im täglichen Check-in“, „mehr als 7“); optional in der Besprechungsseite „Frage k von 3 · Lerntag x von 7“ (`lernNpText`). Die Anzeige „überfällig“ bleibt.

## Grenzen
Zweiter Anlauf: wird eine falsche Erstantwort einer Nachprüf-Frage erst bei einer SPÄTEREN Antwort gebucht (Kind bricht ab), gilt für diese Buchung der normale Takt. Mischkarten-Karten von heute (bis 24 h gültig) können für diese Etappe heute noch einmal erscheinen.

## Warum „Trigger setzt Felder nach der Buchung zurück“ (Nacharbeit 9.12.)
Die Alternative (Nachprüf-Antworten gehen an `karte_buchen` vorbei oder `karte_buchen` verlässt früh) wäre sauberer lesbar, ist aber riskanter: Sie verlangt eine Änderung an `karte_buchen`, der meistgeänderten und gerade durch EINST-WDH2 (Migration 20270110) ersetzten Funktion, und würde die Pakete an deren Reihenfolge koppeln. Ein Vorbeibuchen würde zudem die Zähler (richtig/falsch, zuletzt, Nachbessern-Folge, Belege) und alles mitnehmen, was `karte_buchen` heute für die Etappe zählt. Der Trigger `karte_np_takt` lässt `karte_buchen` unberührt und setzt nur die Takt-Felder zurück: sitzt, sitzt_am, wdh_stufe, faellig_am, wdh_ab, wdh_lerntage, wdh_fehler, geoeffnet_am, wdh_erlass, wdh_sprung, und – nur wenn die Buchung die Etappe wieder geöffnet hätte – folge und fehler_folge. Er greift nur, wenn die Hülle um `versuch_buchen` die Antwort als Nachprüf-Frage derselben Etappe markiert hat (Einstellung `schule.np_frage` = Etappe, nur während dieser Buchung, auch bei später nachgebuchter erster Antwort) und die Etappe nicht fällig ist; bei einem Fehler im Trigger bliebe höchstens der heutige Zustand. Ein Test über die echten Live-Funktionen (tools/tests/np_runde_e2e.py, mit und ohne Paket, beide Trigger-Reihenfolgen, beide karte_buchen-Stände) belegt, dass nur Zähler und zuletzt sich ändern.

## Zusammenspiel mit EINST-WDH2
`karte_buchen` wird vom Paket nicht verändert. Das Paket läuft nur, wenn `karte_buchen` genau einen der zwei geprüften Stände hat (0c3226bf… Live, 090da56f… EINST-WDH2); beide Einspiel-Reihenfolgen und `wdh_fehler_bis_offen` = 3 getestet. Wegen der Nachprüfung (nach zwei falschen von drei nicht mehr bestehbar) gibt es höchstens zwei falsche Nachprüf-Fragen je Etappe.

## Nachbau-Stand (Gegenprüfung 1561)
Echte Live-Texte (md5(prosrc) gegen live): gesamte Buchungskette inkl. karte_landet, karte_ziel, aufgabe_zaehlt, landung_zaehlen/_bonus/_speichern, wdh_ablegen, pflicht_lernziele, versuch_wertung, versuch_test_wdh (Trigger nachgebaut), karte_buchen in beiden Ständen. Bleibende Attrappen, alle ohne Zugriff auf karte_stand/sterne/wdh_*: antwort_bewerten (Richtig/Falsch aus den Testdaten), loesung_sicht, regelbezug_antwort, etappe_fertig, karte_bearbeitungen (nur Anzeige in der Antwort), expedition_* (Pool expedition), kind_zweig (nur andere Schularten als gym_by), aufgabe_anzeige/fehlerkarte_faellig (Mischkarten-/Fehlerkartenauswahl). Nicht nachgebaute Trigger: versuch_dauer, versuch_fehlbild (nur Spalten der Versuchszeile), karte_expedition_angebot, karte_zusatz_abschluss (andere Tabellen, kein Einfluss auf karte_stand/Takt). Test: tools/tests/np_runde_e2e.py, Gruppen a-i.

## EINST-NP (9.12.2026): die Nachprüf-Werte auf der Einstellungsseite

Reines Katalogpaket (`tools/tests/einst_np_einspielen.py`, Migration `20270112_einst_np.sql`), verlangt NP-RUNDE. Keine Funktion, kein Trigger, keine Regel wird geändert.
- Bereiche (schmal, was nicht sinnvoll ist, ist gesperrt): `cockpit_nachpruefung_anzahl` 1–3 (Standard 3; eine vierte Frage läge hinter der kürzesten Frist), `_richtig` 1–3 (Standard 2; harte Bedingung richtig <= anzahl bleibt, beide im Block `nachpruefung`),
  `_lerntage` 7–30 (Standard 7; die dritte Frage kommt frühestens am 7. Lerntag), neu `cockpit_np_runde_max` 3–6 (Standard 4; Beweis in `tools/tests/np_runde_bereich.py`: bei 4 gleichzeitig besprochenen Etappen und Standard 3/2/7 werden mit 2 Etappen überfällig, ab 3 keine).
  `cockpit_nachpruefung_je_lerntag` bleibt gesperrt (wirkt nur im alten Mischkarten-Weg, der mit NP-RUNDE aus ist).
- Wirkung auf laufende Nachprüfungen: anzahl/richtig/lerntage gelten sofort (Ergebnis wird bei jedem Abruf gerechnet, nichts gespeichert; im Hinweistext der Seite); np_runde_max gilt für ab dem nächsten Lerntag neu angelegte Runden.
- Reihenfolge: NP-RUNDE zuerst; ERLASS/WDH2 vor EINST-NP (deren starre Zählung 66/17 bzw. 66/19 lehnt bei eingespieltem EINST-NP ab, ohne Änderung). Rücknahme in umgekehrter Reihenfolge; die NP-RUNDE-Rücknahme bricht ab, solange EINST-NP drin ist.
- Textstellen, die feste Werte nennen (nicht gebaut): `lernen.js` ~6934 und `inhalte/pruefung/eltern/info-seite.md` 131 („mehr als 7 … (Standard)“, schon auf Zweig helfer-app-np); Zeile „**2 falsch** heißt „wieder da“" (ohne „(Standard)“, wird bei anderen Werten falsch) → „So viele falsche, dass „bestanden“ nicht mehr erreichbar ist (Standard 2), heißt „wieder da“"; „Die Aufgaben kommen als ganz normale Bordkarten“ → „… kommen in der täglichen Wiederholungsrunde“; Kommentar `lernen.js` 8486/8690 („2 von 3“) nur Kommentar; Test `tests/lernen.test.cjs` 10855 nennt „k von 3“ (Name). Lehrer-Szenarien nennen keine Nachprüf-Werte.
