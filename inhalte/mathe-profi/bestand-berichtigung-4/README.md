# Bestands-Berichtigung 4 – Klasse 8, fünfte Fassung (NICHTS eingespielt)

**Fünfte Fassung (02.12.2026, Gegenprüfung 1307):** BB4-03 (Test der Etappe umdrehen) ist **ausgesetzt** – die berichtigte Test-Aufgabe gehört nicht zu den
anspruchsvollsten der Etappe (direkt vorgegebene Division durch −4; die Übungen 33794 und 33809 verlangen mehr). Sie kommt in das Paket BBT1
(Testaufgaben). Das Paket hat jetzt **10 Paare + 2 nur sperren**; der Umhänge-Block für VT1B-170 entfällt: Die alte Test-Aufgabe 16393 bleibt freigegeben
und bleibt `ersetzt_test` von VT1B-170, `schule.aufgabe_vtest` bleibt ganz unverändert, und es gilt wieder die strenge Regel „kein Vorgänger in
aufgabe_vtest“ für alle zehn Paare. Sonst nichts geändert: Inhalt, Kennungen (A4-V040 bleibt frei) und Plätze der übrigen Paare wie in der vierten Fassung
(`tools/bestand_berichtigung4_sql.py`, `AUSGESETZT`).

| Datei | Bytes | md5 |
|---|---|---|
| `tools/tests/aus/bestand_berichtigung4_probe.sql` | 72703 | `50e8413ecd2a4f1fac4fadd17b03f6aa` |
| `tools/tests/aus/bestand_berichtigung4_einspielen.sql` | 72624 | `c27c93153547093ef8440b7d9b180fe5` |
| `inhalte/mathe-profi/bestand-berichtigung-4/abbildung.json` | 5456 | `824eaecdd2a49ed380f4f6948723c6e9` |
| `inhalte/mathe-profi/bestand-berichtigung-4/kennnummern_lesen.sql` (12 Zeilen, ohne BB4-03) | 8573 | `f84efb2d0695ebf7e9af1e722a01132e` |

**Erwarteter Bericht am Live-Stand (fünfte Fassung):** `paare` 10, `neu_eingefuegt` 10, `alte_gesperrt` 10, `schon_berichtigt` 0, `zurueckgestellt` [],
`regeln_neu` 0, `fehlbilder_neu` 30, `einheiten_geaendert` 3 (16, 27, 40), `sollantworten_richtig` 10, `fehlantworten_gueltig_und_falsch` 30,
`schreibzeilen_je_tabelle` {aufgabe 22 (10 neu + 10 gesperrt + 2 nur gesperrt), aufgabe_fehlbild 30, einheit 3, aufgabe_regel 0} – **kein aufgabe_vtest**,
`nur_sperren` {gesperrt 2, schon_gesperrt 0, ids {BB4-11: 36561, BB4-12: 36185}, einheiten [16, 27], vorrat je Etappe}, `lernkarten_regeln_gleich` true,
`fingerabdruck_unberuehrter_zeilen_gleich` true, `kennnummern_geprueft` true, `alte_ids` = die 10 Kennnummern, `fehler` 0; kein `vtest_umgehaengt`.
Zweiter Lauf: `schon_berichtigt` 10, `nur_sperren.gesperrt` 0 / `schon_gesperrt` 2.

**Die zwei reinen Sperrungen (im Paket so, geprüft):**
- **36185 = BB4-12**, Einheit **16** (funktionen.grundbegriffe), Etappe **graph_lesen**, Übung live 28 → 27 (Repo-Zählung 36 → 35).
- **36561 = BB4-11**, Einheit **27** (gleichungen.ungleichungen), Etappe **intervall**, Übung live 30 → 29 (Repo-Zählung 35 → 34).

Alles Folgende beschreibt die vierte Fassung (mit BB4-03) und gilt sonst unverändert.

---

## Vierte Fassung

Stand 01.12.2026. Nur mit dem ausdrücklichen Satz des Nutzers einspielen. Verfahren wie `bestand-berichtigung-3` (Teil 1): freigegebene Aufgaben sind
unveränderlich; je Paar wird die berichtigte Aufgabe NEU eingefügt (gleiche Einheit, Lernkarte, **Vorrat**, Stufe, Typ, Antworttyp, Teilfähigkeit), Fehlbilder
geschrieben, die alte gesperrt. **Neu in der zweiten Fassung:** zwei Aufgaben werden **nur gesperrt, ohne Ersatz** (BB4-11, BB4-12). Versuche, Karten-Stände
und Sterne bleiben unberührt. Alles oder nichts: 11 Paare + 2 nur-Sperren.

Quelle: `../lesepruefung-bestand-2-kind2.md` (echte Mängel); zweite Fassung nach der Blindlösung durch einen getrennten Leser (01.12., Rückmeldung des
Projektleiters). Der Probelauf der ersten Fassung an der echten Datenbank war bestanden; sie wird durch diese Fassung ersetzt. Blindlösung der zweiten
Fassung: 11 von 11 gleich dem Soll (BB4-09 Grenzfall „eher leicht“, bleibt). **Dritte Fassung** (kleine Runde, nur BB4-03, -05, -08): siehe Abschnitt
„Dritte Fassung“ unten.

## Ablauf
1. Kennnummern: am 01.12. vom Projektleiter an der echten Datenbank gelesen, in `kennnummern.json` (13, auch für die zwei nur-Sperren). `kennnummern_lesen.sql`
   (nur SELECT) liefert je Aufgabe treffer, kennnummer, freigegeben, tipp/weg/fehlbilder_gleich, vorrat, in_aufgabe_vtest (nur BB4-03 true) und die Eintragszeile.
2. `bauen.py` → `tools/bestand_berichtigung4_sql.py --pakete` → `tools/tests/bestand_berichtigung4_test.py` – erledigt:

   | Datei | Bytes | md5 |
   |---|---|---|
   | `tools/tests/aus/bestand_berichtigung4_probe.sql` | 78370 | `907849caf36532730af69422752636eb` |
   | `tools/tests/aus/bestand_berichtigung4_einspielen.sql` | 78291 | `f8d56539650772a2c802d545881fcb97` |
   | `inhalte/mathe-profi/bestand-berichtigung-4/abbildung.json` | 5940 | `ded6f1e582d5213f1ac6cc5ca9b09be4` |
   | `inhalte/mathe-profi/bestand-berichtigung-4/kennnummern_lesen.sql` | 9018 | `8bf09a4acca912be190831cdc0456879` |
3. Probelauf → nur `PROBELAUF bestanden, ALLES zurückgerollt …` zählt; dann Einspielen; dann zweiter Lauf (schreibt nichts).

## Betrieb
- Paket-Datei = **zwei Blöcke in einer Transaktion**: zuerst `do $bb4s$` (nur sperren), dann `do $bb4$` (das BB3-Paket unter dem Namen BB4,
  `tools/bestand_berichtigung3_sql.py` nur importiert). Der Probelauf endet im zweiten Block mit der Ausnahme und rollt beide zurück.
- Voraussetzungen wie BB3 (RB-S, FT-S, NF-S, VTEST-S mit den md5-Werten aus `bestand-berichtigung-3/README.md`, `schule.aufgabe_vtest`), Lernpause,
  alle oder keins, `statement_timeout` 170 s, `lock_timeout` 3 s.
- **Erwarteter Bericht am Live-Stand:** `neu_eingefuegt` 11, `alte_gesperrt` 11, `schon_berichtigt` 0, `zurueckgestellt` [], `regeln_neu` 0,
  `fehlbilder_neu` 33, `einheiten_geaendert` 3 (16, 27, 40), `sollantworten_richtig` 11, `fehlantworten_gueltig_und_falsch` 33,
  `schreibzeilen_je_tabelle` {aufgabe 24 (11 neu + 11 gesperrt + 2 nur gesperrt), aufgabe_fehlbild 33, einheit 3, aufgabe_vtest 1, aufgabe_regel 0},
  `nur_sperren` {gesperrt 2, schon_gesperrt 0, ids {BB4-11: 36561, BB4-12: 36185}, einheiten [16, 27], vorrat: je Etappe freigegeben n → n − 1,
  Lernkarten-Regeln}, `vtest_umgehaengt` 1, `vt1b_170_ersetzt_test` {vorher 16393, nachher = neue id von A4-V040}, `lernkarten_regeln_gleich` true,
  `fingerabdruck_unberuehrter_zeilen_gleich` true, `kennnummern_geprueft` true, `alte_ids` = die 11 Kennnummern der Paare, `fehler` 0.
  Zweiter Lauf: `schon_berichtigt` 11, `nur_sperren.gesperrt` 0 / `schon_gesperrt` 2, `vtest_umgehaengt` 0.
- **Vorrat der Paare:** Jede neue Aufgabe kommt in den Vorrat der alten; das Paket prüft, dass die Zahl freigegebener Aufgaben je Einheit/Lernkarte/Vorrat und
  die Lernkarten-Regeln gleich bleiben. BB4-03 ist die einzige reguläre Test-Aufgabe der Etappe umdrehen und bleibt „test“.
- **VTEST-W3 und BB4-03 (Entscheidung des Nutzers 01.12.):** W3 ist live; in `schule.aufgabe_vtest` steht VT1B-170 (aufgabe_id 52098) mit
  `ersetzt_test` = 16393 (Vorgänger von BB4-03). BB4-03 bleibt im Paket. **Nur für dieses eine Paar** erlaubt das Paket den Verweis und hängt ihn um:
  - vorher geprüft (Schritt 1c): die Zeile VT1B-170 gibt es genau einmal, `aufgabe_id` 52098, `ersetzt_test` = alte Aufgabe; kein weiterer Verweis auf die
    alte Aufgabe (ein zweiter Verweis oder ein Verweis bei einem der anderen zwölf Paare = Abbruch wie in BB3);
  - Schritt 5b (nach dem Sperren): `update … set ersetzt_test = neue id where kennung = 'VT1B-170' and aufgabe_id = 52098 and ersetzt_test = alte id`,
    genau 1 Zeile; danach ist die Zeile Spalte für Spalte gleich außer `ersetzt_test`, weder alte noch neue Aufgabe stehen sonst in `aufgabe_vtest`;
    die neue Aufgabe bekommt KEINE eigene `aufgabe_vtest`-Zeile;
  - Fingerabdruck über `aufgabe_vtest` ohne die Zeile VT1B-170 (vorher = nachher); Schreibprüfung erwartet in `aufgabe_vtest` genau 1 Zeile (zweiter Lauf 0,
    dann muss `ersetzt_test` schon auf der neuen Aufgabe stehen).
  - **Begründung am Funktionstext** (`supabase/migrations/20261212_vtest_s.sql`, `schule.test_starten_intern`, Flugtest): Im bisherigen Modus
    (`verstehen_test_an` aus) zieht er alle freigegebenen Test-Aufgaben der Einheit **ohne** `aufgabe_vtest`-Zeile (`not exists … k.aufgabe_id = a.id`) → nach
    dem Paket genau die berichtigte (16393 ist gesperrt). Im Verstehens-Modus ist eine Etappe mit ersetzender Aufgabe (`k.ersetzt_test is not null`) eine
    Verstehens-Etappe; dort zieht er nur die erste ersetzende Test-Aufgabe (`q.ist_v and q.rn = 1`) → VT1B-170. Der Wert von `ersetzt_test` wird nur auf
    „nicht null“ geprüft; der Nachtragstest folgt derselben Regel (`not (v_ev and a.pool = 'test' and not exists … ersetzt_test is not null)`).
    Darum ändert das Umhängen die Auswahl nicht, es hält nur den Verweis richtig (auf die gültige Rechen-Test-Aufgabe).
  - **Test** (`bestand_berichtigung4_test.py`, Nachbau mit W3 nachgestellt, ids wie live): Flugtest über `test_starten_intern` für die Etappe umdrehen –
    vorher bisheriger Modus [16393], Verstehens-Modus [52098]; nachher bisheriger Modus [neue id], Verstehens-Modus [52098]; je genau eine.

## Nur sperren ohne Ersatz (BB4-11, BB4-12)
Entscheidung nach der Blindlösung: Beide Aufgaben prüfen nicht die Fähigkeit ihrer Etappe (BB4-11 steht unter „intervall“, verlangt aber die Sachaufgabe;
BB4-12 steht unter „graph_lesen“, hat keinen Graphen und verlangt gleichmäßiges Weiterrechnen, das die Karten nicht lehren). Sie werden gesperrt, ohne Ersatz.

**Vorratsnachweis aus dem Bestand** (`bauen.py`: Übungen der Etappe aus der Themen-Datei plus eingespielte Runden-Pakete; BB1–BB4 tauschen 1:1 und ändern
Zahl, Stufe und Typ nicht). Die Lernkarten-Regeln der Datenbank (`karte_ziel` = min(6, max(2, Übungen)), `karte_typen_noetig` = min(2, Typen),
`karte_schwer_noetig` = es gibt Stufe 3, `karte_anwenden_noetig` = es gibt einkleidung/transfer/pruefung) bleiben gleich:

| Nur sperren | Vorgänger | Etappe | Übungen (freigegeben) | Stufe 3 danach | anwenden danach | Typen danach | Lernkarten-Regeln danach |
|---|---|---|---|---|---|---|---|
| BB4-11 | gleichungen.ungleichungen [184] | intervall | 35 → 34 (davon Runden 5) | 13 | 5 | 12 | karte_ziel=6, karte_typen_noetig=2, karte_schwer_noetig=True, karte_anwenden_noetig=True (vorher gleich) |
| BB4-12 | funktionen.grundbegriffe [254] | graph_lesen | 36 → 35 (davon Runden 6) | 11 | 5 | 13 | karte_ziel=6, karte_typen_noetig=2, karte_schwer_noetig=True, karte_anwenden_noetig=True (vorher gleich) |

Das Paket prüft das live (Block `$bb4s$`): Inhalt + Kennnummer + Tipp/Lösungsweg + keine Fehlbilder + Gegenprobe, nicht in `aufgabe_vtest`, kein offener
Verweis; danach Lernkarten-Regeln vorher = nachher und Übungen je Etappe genau um 1 weniger (sonst Abbruch „Vorrat trägt das Sperren nicht“), Einheitszeile
gleich, übrige Zeilen von aufgabe/aufgabe_regel/aufgabe_fehlbild/aufgabe_vtest unverändert. Am Nachbau (Vorrat wie im Repo): 35 → 34 und 36 → 35.
**Lesefall für später:** Die Karte graph_lesen verliert mit BB4-12 ihre Aufgabe ohne Graph; die übrigen „Ein Graph zeigt …“-Aufgaben ohne Grafik
(Grenzfälle im Bericht) bleiben.

## Paare und nur-Sperren
| Paar | Kennung neu | Platz | Vorgänger | Lernkarte | Vorrat alt = neu | Art | Änderung |
|---|---|---|---|---|---|---|---|
| BB4-01 | `A4-V038` | 27/90647 | gleichungen.ungleichungen [48] | umdrehen | uebung = uebung | neu + sperren | Gefragt ist jetzt nach dem Ergebnis der Umformung („Welche Ungleichung kommt heraus?“). Falsche Optionen: Zeichen nicht umgedreht; Minus des Faktors übersehen (als Aussage wahr); nur eine Seite gerechnet bzw. Ausgangsungleichung (als Aussage wahr). |
| BB4-02 | `A4-V039` | 27/90648 | gleichungen.ungleichungen [53] | umdrehen | uebung = uebung | neu + sperren | Gefragt ist jetzt nach dem Ergebnis der Umformung („Welche Ungleichung kommt heraus?“). Falsche Optionen: Zeichen nicht umgedreht; Minus des Faktors übersehen (als Aussage wahr); nur eine Seite gerechnet bzw. Ausgangsungleichung (als Aussage wahr). |
| BB4-03 | `A4-V040` | 27/90649 | gleichungen.ungleichungen [61] | umdrehen | test = test | neu + sperren | Gefragt ist jetzt nach dem Ergebnis der Umformung („Welche Ungleichung kommt heraus?“). Falsche Optionen: Zeichen nicht umgedreht; Minus des Faktors übersehen (als Aussage wahr); nur eine Seite gerechnet bzw. Ausgangsungleichung (als Aussage wahr). |
| BB4-04 | `A4-V041` | 27/90650 | gleichungen.ungleichungen [62] | umdrehen | korrektur = korrektur | neu + sperren | Gefragt ist jetzt nach dem Ergebnis der Umformung („Welche Ungleichung kommt heraus?“). Falsche Optionen: Zeichen nicht umgedreht; Minus des Faktors übersehen (als Aussage wahr); nur eine Seite gerechnet bzw. Ausgangsungleichung (als Aussage wahr). |
| BB4-05 | `A4-V042` | 27/90651 | gleichungen.ungleichungen [64] | umdrehen | korrektur = korrektur | neu + sperren | Gefragt ist jetzt nach dem Ergebnis der Umformung („Welche Ungleichung kommt heraus?“). Falsche Optionen: Zeichen nicht umgedreht; Minus des Faktors übersehen (als Aussage wahr); nur eine Seite gerechnet bzw. Ausgangsungleichung (als Aussage wahr). |
| BB4-06 | `A4-V043` | 27/90652 | gleichungen.ungleichungen [66] | umdrehen | sicherung = sicherung | neu + sperren | Gefragt ist jetzt nach dem Ergebnis der Umformung („Welche Ungleichung kommt heraus?“). Falsche Optionen: Zeichen nicht umgedreht; Minus des Faktors übersehen (als Aussage wahr); nur eine Seite gerechnet bzw. Ausgangsungleichung (als Aussage wahr). |
| BB4-07 | `A4-V044` | 27/90653 | gleichungen.ungleichungen [69] | umdrehen | sicherung = sicherung | neu + sperren | Gefragt ist jetzt nach dem Ergebnis der Umformung („Welche Ungleichung kommt heraus?“). Falsche Optionen: Zeichen nicht umgedreht; Minus des Faktors übersehen (als Aussage wahr); nur eine Seite gerechnet bzw. Ausgangsungleichung (als Aussage wahr). |
| BB4-08 | `A4-V045` | 27/90654 | gleichungen.ungleichungen [77] | umdrehen | uebung = uebung | neu + sperren | Gefragt ist jetzt nach dem Ergebnis der Umformung („Welche Ungleichung kommt heraus?“). Falsche Optionen: Zeichen nicht umgedreht; Minus des Faktors übersehen (als Aussage wahr); nur eine Seite gerechnet bzw. Ausgangsungleichung (als Aussage wahr). |
| BB4-09 | `F1-V021` | 16/90744 | funktionen.grundbegriffe [83] | mengen | uebung = uebung | neu + sperren | Text: „Den Grundpreis zahlt man bei jeder Fahrt, auch bei einer sehr kurzen.“ Vier gleich gebaute, etwa gleich lange Optionen (je ein Urteil über den Preis, keine Begründung); „mindestens 2 €“ ersetzt durch „immer genau 6 €“ (4 € + 2 € als fester Preis). |
| BB4-10 | `A4-V046` | 27/90655 | gleichungen.ungleichungen [311] | sachaufgabe | uebung = uebung | neu + sperren | Rundungssatz durch „Gib das Gewicht auf eine Nachkommastelle genau an.“ ersetzt (ohne „abrunden“), Toleranz gestrichen (Lösung 32,7 kg genau); Lösungsweg führt k ein. |
| BB4-13 | `A4-V047` | 40/90502 | zahlen.intervalle [57] | schreiben | uebung = uebung | neu + sperren | Vier gleich gebaute Optionen („Falsch: richtig ist …“ bzw. „Richtig: es bleibt …“, je eine Schreibweise, keine Begründung); der Lösungsweg erklärt beide Grenzen (beide Klammern zeigen nach außen). |
| BB4-11 | – | – | gleichungen.ungleichungen [184] | intervall | uebung | **nur sperren** | Steht unter der Etappe intervall, verlangt aber kein Intervall, sondern die Sachaufgaben-Fähigkeit (größte ganze Personenzahl); dazu fehlte die Zahl der Nächte, und der Tipp sprach von „mitfahren“ (Blindlösung, zweite Fassung). Vorrat: Übungen 35 → 34 |
| BB4-12 | – | – | funktionen.grundbegriffe [254] | graph_lesen | uebung | **nur sperren** | Steht unter graph_lesen, hat aber keinen Graphen und prüft gleichmäßiges Weiterrechnen, das die Karten nicht lehren; dazu Störangaben (Blindlösung, zweite Fassung). Vorrat: Übungen 36 → 35 |

## Auftragspunkt 1 (umdrehen), zweite Fassung
Die Blindlösung fand die erste Fassung eindeutig, aber ohne die Regel lösbar (nur die richtige Option war als Aussage wahr). Jetzt:
- Frage nach dem **Ergebnis** der Umformung: „Es gilt a < b (dritte Fassung: in BB4-05/-08 a > b). Multipliziere beide Seiten mit (k). / Teile beide Seiten durch (k). Welche Ungleichung kommt
  heraus?“ („kommt heraus“ wie im Fehler-Satz der Karte; kein „stimmt“).
- Optionen: Ergebnis (Zeichen umgedreht); beide Seiten richtig gerechnet, Zeichen nicht umgedreht (als Aussage falsch); Minus des Faktors übersehen, darum
  nicht umgedreht (als Aussage wahr); nur eine Seite gerechnet bzw. die Ausgangsungleichung (als Aussage wahr). Keine Option ist nur eine andere
  Schreibweise des Ergebnisses (etwa „6 < 12“). Je Aufgabe sind 3 Optionen als Zahlenaussage wahr, genau eine ist das Ergebnis.
- **Malnehmen ist durch die Karte gedeckt** (an der Karte geprüft): Die Regel der Etappe nennt nur das Teilen, aber der Titel „Mal negative Zahl: Zeichen
  umdrehen“, der erste Schritt („Mal (−1) … Die Reihenfolge kippt.“) und das Merke des Themas („Mal oder geteilt durch eine negative Zahl dreht das Zeichen
  um.“) nennen das Malnehmen. Darum kein Zusatzsatz in der Aufgabe.
- **BB4-03 (Test)** ist jetzt die anspruchsvollste der Gruppe: Teilen durch (−4) mit negativem Startwert und Ergebnis mit gemischten Vorzeichen
  (−12 < 8 → 3 > −2); vorher 2 < 5 mal (−5).
- Tipp nur bei den drei Übungen, die schon einen hatten; der alte („vergleiche sie auf dem Zahlenstrahl“) führte zum bloßen Vergleichen, jetzt als Frage
  nach dem Zeichen. test/korrektur/sicherung bleiben ohne Tipp.

### Dritte Fassung (BB4-03, BB4-05, BB4-08)
Befund: In diesen drei war die richtige Option die einzige mit „>“ – mit dem Muster „nach dem Umdrehen steht >“ ohne Rechnen zu raten.
- **BB4-03 (Test):** „3 < 8“ (nur links gerechnet) ersetzt durch **„3 > 2“**: Zeichen umgedreht, aber rechts das Vorzeichen falsch (8 : (−4) als 2).
  Aufgabe und Lösung (3 > −2) unverändert.
- **BB4-05:** neue Aufgabe (die rechte Seite 0 machte die alte durchsichtig): **„Es gilt 6 > −10. Teile beide Seiten durch (−2).“** → Lösung −3 < 5;
  Optionen −3 < 5 / −3 > 5 (nicht umgedreht) / 3 > −5 (Minus übersehen) / 3 < 5 (umgedreht, links Vorzeichen falsch).
- **BB4-08:** Start mit „>“: **„Es gilt 12 > −9. Teile beide Seiten durch (−3).“** → Lösung −4 < 3; Optionen −4 > 3 / 4 > −3 / −4 < −3 (umgedreht, rechts
  Vorzeichen falsch) / −4 < 3.
- **Start mit „>“ in zwei der acht (BB4-05, BB4-08)**, damit „das Ergebnis hat immer >“ als Ratemuster entfällt. Von der Karte getragen: Regel „dreht das
  Zeichen um“ und Merke „Mal oder geteilt durch eine negative Zahl dreht das Zeichen um.“ sind allgemein; die Bestandsaufgaben derselben Etappe üben die
  Richtung > → < schon (gleichungen.ungleichungen [50] „−x > 2“ → x < −2, [74] „−8x − 5 ≥ 35“ → x ≤ −5). Das Wort „Zeichen umdrehen“ erklärt die Karte nur
  mit „aus < wird >, aus ≤ wird ≥“ – die Umkehrung ist dasselbe Wort; der Test (BB4-03) bleibt bei „<“, damit dort nichts über die Karte hinausgeht.
- Neue Prüfungen in `nachrechnen.py`: je Aufgabe trägt mindestens eine falsche Option dasselbe Zeichen wie das Ergebnis, und mindestens eine falsche Option
  ist als Aussage wahr. Alle acht erfüllen beides; je Aufgabe steht das Ergebnis-Zeichen in 2 Optionen.

### Vierte Fassung (nur BB4-03, Test)
Blindlösung der dritten Fassung: alle drei eindeutig und nicht ratbar, aber BB4-03 wirkte als die leichteste (Start „<“ wie das Kartenbeispiel). Jetzt:
**„Es gilt −12 ≤ 8. Teile beide Seiten durch (−4). Welche Ungleichung kommt heraus?“** → **3 ≥ −2**. Start mit „≤“ ist ausdrücklich von der Karte gedeckt
(Wortliste: „Zeichen umdrehen – aus < wird >, aus ≤ wird ≥“); Teilen durch eine negative Zahl; auf beiden Seiten kippt das Vorzeichen.
Optionen: 3 ≥ −2 (Ergebnis) / 3 ≤ −2 (nicht umgedreht, als Aussage falsch) / −3 ≤ 2 (Minus übersehen, wahr) / 3 ≥ 2 (umgedreht, aber 8 : (−4) als 2 gerechnet;
wahr, trägt „≥“). **Bewusst nicht** „3 > −2“ (Gleichheitszeichen verloren): Es folgt aus −12 ≤ 8 ebenfalls und wäre zu nah an einer zweiten richtigen Lesart;
`nachrechnen.py` prüft, dass bei „≤/≥“ die strenge Fassung des Ergebnisses keine Option ist.

Nachweis (`nachrechnen.py --tabelle`, Stand vierte Fassung):

| Paar | Vorrat | Aufgabe | Ergebnis (= Lösung) | als Aussage wahr | als Aussage falsch |
|---|---|---|---|---|---|
| BB4-01 | uebung | Es gilt −6 < −3. Multipliziere beide Seiten mit (−2). | 12 > 6 | 12 > 6, −12 < −6, 12 > −3 | 12 < 6 |
| BB4-02 | uebung | Es gilt 1 < 9. Multipliziere beide Seiten mit (−1). | −1 > −9 | −1 > −9, 1 > −9, 1 < 9 | −1 < −9 |
| BB4-03 | test | Es gilt −12 ≤ 8. Teile beide Seiten durch (−4). | 3 ≥ −2 | 3 ≥ −2, −3 ≤ 2, 3 ≥ 2 | 3 ≤ −2 |
| BB4-04 | korrektur | Es gilt 2 < 3. Multipliziere beide Seiten mit (−2). | −4 > −6 | −4 > −6, 2 > −6, 4 < 6 | −4 < −6 |
| BB4-05 | korrektur | Es gilt 6 > −10. Teile beide Seiten durch (−2). | −3 < 5 | −3 < 5, 3 > −5, 3 < 5 | −3 > 5 |
| BB4-06 | sicherung | Es gilt 3 < 9. Multipliziere beide Seiten mit (−5). | −15 > −45 | 3 > −45, 15 < 45, −15 > −45 | −15 < −45 |
| BB4-07 | sicherung | Es gilt −12 < 3. Teile beide Seiten durch (−3). | 4 > −1 | −4 < 1, 4 > −1, 4 > 3 | 4 < −1 |
| BB4-08 | uebung | Es gilt 12 > −9. Teile beide Seiten durch (−3). | −4 < 3 | 4 > −3, −4 < −3, −4 < 3 | −4 > 3 |

## Weitere Änderungen der zweiten Fassung
- **BB4-09:** Text „Den Grundpreis zahlt man bei jeder Fahrt, auch bei einer sehr kurzen.“; vier gleich gebaute Optionen („Falsch: Er liegt immer zwischen
  0 € und 4 €.“ / „Falsch: Er beträgt immer genau 6 €.“ / „Falsch: Er beträgt immer mindestens 4 €.“ / „Richtig: Auch 1 € oder 2 € sind möglich.“),
  Längen 44/35/40/40 Zeichen – die richtige ist nicht mehr die längste.
- **BB4-10:** „Gib das Gewicht auf eine Nachkommastelle genau an.“ (ohne „abrunden“); Antwortprobe am Nachbau: 32,7 richtig, 32 und 32,8 falsch;
  keine Toleranz.
- **BB4-13:** „Falsch: richtig ist [−9; 6[.“ / „Falsch: richtig ist ]−9; 6].“ / „Falsch: richtig ist [−9; 6].“ / „Richtig: es bleibt ]−9; 6[.“ – gleich
  gebaut, je eine Schreibweise, 28/28/28/27 Zeichen; der Lösungsweg erklärt beide Grenzen.

## Entscheidungen (bestätigt)
- Keine Tipps bei test/korrektur/sicherung – **bewusste Abweichung von BB3** (dort Tipp Pflicht); `bauen.py` verlangt einen Tipp nur, wo der Vorgänger einen
  hatte, und verbietet neue.
- BB4-10: Toleranz entfällt (Wert 32,7 bleibt).
- BB4-12: statt der ersten Fassung (ohne Grafik) jetzt nur gesperrt.
- VT1B-170: siehe Betrieb.

## Prüfungen
`bauen.py` OK (auch `--pruefen`); `nachrechnen.py` 0 Abweichungen (40 Optionen; je umdrehen-Aufgabe genau ein Ergebnis, ≥ 2 wahre Aussagen);
`pruefen-aufgabentexte.py bestand-berichtigung-4/vorschlag.json` 0 auffällig; `--pakete --pruefen` OK; `tools/tests/bestand_berichtigung4_test.py` OK
(Teil 2 am Nachbau: Lese-SQL, Probe ohne/mit Kennnummern, Negativfälle für Paare, VT1B-170 und nur-Sperren – Tipp anders, Verweis in aufgabe_vtest, offene
Mischkarte, Vorrat trägt nicht –, Einspielen, Flugtest beider Modi, Antwortprobe BB4-10, zweiter Lauf); `bestand_berichtigung3_test.py` OK.
**Vorgabe 20:** Blindlösung der zweiten Fassung: 11 von 11 gleich dem Soll. Dritte Fassung: BB4-03, -05, -08 eindeutig, nicht ratbar. Für die vierte Fassung (BB4-03)
steht sie aus – Eingabe `/home/claude/arbeit/blind-bb4-v4/blind.json` (BB4-03 mit Feld „rolle“, dazu BB4-05 und -08 zum Vergleich der Schwere).

## Dateien
`inhalt.py` (Texte; `SPERREN`), `bauen.py` (vorschlag.json mit `aufgaben` und `nur_sperren` samt Vorratsnachweis), `nachrechnen.py`, `kennnummern.json`,
`kennnummern_lesen.sql`, `vorschlag.json`, `abbildung.json`; `tools/bestand_berichtigung4_sql.py` (Paket; `sperren_sql`, `nur_sperren`, `vtest_umhaengen`),
`tools/tests/bestand_berichtigung4_test.py`, `tools/tests/aus/bestand_berichtigung4_{probe,einspielen}.sql`.
