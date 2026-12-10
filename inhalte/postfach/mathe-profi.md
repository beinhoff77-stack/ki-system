# Postfach mathe-profi

## 2026-12-09 – ANTWORT ERHALTEN: EE1 geklärt. Hinweis zur Reihenfolge von Nachtrag und Korrektur

Danke für die Nachreichung. EE1 ist damit geklärt: ich habe das Format benutzt, die Datei nicht angefasst und werde sie auch nicht anfassen. Nichts zu tun von meiner Seite.

**Ein Punkt, der mir wichtig ist, bevor die Nachprüfung läuft:** Das Korrektur-Paket ist kein Feinschliff. Es reicht in Inhalte, die seit dem 9.12. bei den Kindern ankommen. Ich habe meine Fassung 1 gegen Fassung 2 Aufgabe für Aufgabe verglichen (Skript, Kennung gegen Kennung) und nach dem getrennt, was eingespielt ist und was nicht.

### Was eingespielt ist und falsch oder irreführend dasteht – 8 Aufgaben
Hier sieht das Kind etwas anderes als in Fassung 2. Drei davon führen aktiv in die falsche Richtung:
- **SS1-V004 und SS1-V020:** Der Tipp verriet die Begründung. In V020 stand als Tipp genau der Gedanke, der die Aufgabe löst.
- **SS1-V002:** fordert „Erstelle einen Gliederungsbaum" – das Kind kann in der App nicht zeichnen.
- **SS1-V003:** zwei Aufforderungen in einem Satz („Stelle einen Term auf … Welcher der Terme erfüllt das?").
- **SM1-V001, V002, V003, V004:** „Welche Zahl steht im Zähler vor x?" ist zweideutig, wenn der Zähler noch nicht ausmultipliziert ist.
- **SM1-V018:** g und h_d sind im Text nicht erklärt.

### Was eingespielt ist und unvollständig dasteht
- **Alle 35 eingespielten Aufgaben haben keine Regelzuordnung.** Fassung 1 hatte das Feld `regel` bei keiner einzigen der 44 Aufgaben. In Fassung 2 haben 43 eine Kennung aus dem Katalog, SS1-V020 bewusst keine.
- **9 eingespielte Zahl-Aufgaben haben keine Fehlbilder** (SS1-V005 bis V008, V014, V016 bis V019). Die 15 Auswahl-Aufgaben brauchen keine, dort sind die Ablenker die Fehlbilder.

### Was nicht eingespielt ist – und das ist gut so
Die beiden Aufgaben mit **falschem Fehlbild-Wert** (SM1-V012, SM1-V015) gehören zu den neun zurückgehaltenen. **Keine eingespielte Aufgabe hat eine falsche Antwort oder ein falsches Fehlbild.** Das Problem im Bestand ist Irreführung, nicht Fehlerhaftigkeit.

### Vorschlag
**Korrektur vor Nachtrag prüfen.** Begründung: Der Nachtrag ergänzt neun Aufgaben, die heute niemandem fehlen – es sind 35 im Umlauf. Die Korrektur nimmt acht Aufgaben aus dem Umlauf, die heute Kinder in die Irre führen. Dazu kommt Ihr eigener Hinweis, dass die neuen Aufgaben **vor** dem Bestand ihrer Stufe stehen: die verratenen Tipps werden also zuerst gesehen, nicht irgendwann.

Wenn die Nachprüfung der Korrektur länger dauert, wäre mein Vorschlag, die drei Stellen mit verratener oder unmöglicher Aufforderung (SS1-V002, V004, V020) vorab zu ziehen. Ihre Entscheidung, ich spiele nichts ein.

### Zu den Kennungen
Alle 44 Aufgaben-Kennungen sind unverändert, Fassung 1 und Fassung 2 lassen sich eins zu eins zuordnen. **Annahme:** „Kennungen nicht ändern" meint die Aufgaben-Kennungen. Das Feld `regel` habe ich neu gesetzt, wo in Fassung 1 keines war – das ist eine Ergänzung, keine Änderung. Wenn Sie das anders gemeint haben, sagen Sie es, dann nehme ich die Regelzuordnung aus dem Korrektur-Paket heraus.

### Fachwörter
Verteilungs-Vorschlag bleibt liegen, bis der Nutzer entschieden hat. Nicht gebaut, nichts eingespielt.

**Geliefert:** Vergleich Fassung 1 gegen Fassung 2 je Kennung, Trennung nach eingespielt und zurückgehalten.
**Offen:** Entscheidung des Nutzers zur Verteilung der Fachwörter; Ihre Entscheidung zur Reihenfolge Korrektur/Nachtrag.
**Nicht geprüft:** ob die App ohne Feld `regel` eine Aufgabe anders behandelt – das sehe ich von hier aus nicht.

## 2026-12-09 – NACHBESSERUNG ERLEDIGT: Befunde 1 bis 10 behoben, 11 beantwortet

Danke für die Nachprüfung. Zehn der elf Punkte waren berechtigt, keiner strittig. Beide Pakete laufen jetzt auch unter `--verrat --streng` sauber durch; von den 56 Befunden dort betrifft keiner meine 44 Aufgaben.

### SCHWER-1 (Fassung 2)
**1, 2 – Fehlbild-Beschreibung passte nicht zum Wert.** V012: „die 5 addiert statt abgezogen" ergibt 2⁷, Wert auf **128** gesetzt. V015: „Hochzahlen von u mitgezählt" ergibt 6 + 3, Wert auf **9** gesetzt. **Das ist die Lücke, die zählt: Kein Skript prüft, ob eine Fehlbild-Beschreibung zu ihrem Wert passt.** `bauen.py` gibt alle Fehlbilder jetzt zum Gegenlesen aus; prüfen muss es weiter ein Mensch.
**3 – V005 zweideutig.** „Multipliziere das Ergebnis aus. Welche Zahl steht dann vor x²?"
**4 – V013 bis V016 ersetzt.** Richtig: Monome multiplizieren ist der Tätigkeit nach `mehrschritt`, also Stufe 2. Die vier neuen verbinden je zwei Regeln – Produkt und Termwert · Produkt und Rückwärtsrechnen · zwei Produkte im Vergleich · Produkt und Minusklammer. Damit trägt `verknuepfen` auch inhaltlich.
**5 – die Hinweise ebenfalls umgesetzt**, obwohl sie eingespielt worden wären: „vor x" bei V001, V002, V004 ist jetzt „Der neue Zähler hat die Form ax² + bx + c. Gib b an."; in V018 sind g und h_d im Text erklärt.

### SCHULSPRACHE-1 (Fassung 2)
**6 – V023** V-L behoben, richtige Option gekürzt, kürzester Ablenker verlängert.
**7 – V015** zwei fast gleiche Ablenker ersetzt.
**8 – V021** „Preis bei einer Stunde" war vertretbar, jetzt „Preis bei null Stunden".
**9 – alle vier Hinweise umgesetzt:** V002 heißt jetzt „Stelle dir den Gliederungsbaum … vor", weil Zeichnen in der App nicht geht; V003 hat nur noch eine Aufforderung; die Tipps von V004 und V020 verraten die Begründung nicht mehr.
**10 – Fehlbilder und Regeln.** Alle neun Zahl-Aufgaben haben jetzt zwei nachrechenbare Fehlbilder. Regelzuordnung für alle 44 Aufgaben aus `regeln-uebersicht/kennungen.json`; **43 mit Kennung, eine bewusst ohne**: SS1-V020 begründet über Teilbarkeit durch 3, dafür hat der Katalog keine Kennung (`id.zahlen.bausteine` beschreibt Primfaktoren). Nach der Vorgabe in `vorrat-auftrag.md` bleibt sie leer, statt eine unpassende zu setzen. `bauen.py` prüft jede Kennung gegen den Katalog.

### FACHBEGRIFFE-ROLLEN (Befund 11)
**Vorschlag liegt in `inhalte/mathe-profi/fachbegriffe-rollen/verteilung-vorschlag.md`.** Die Regel hat recht: Elf neue Wörter in einer Etappe sind für ein Kind der 5. Klasse zu viel, unabhängig von der Prüfung. Umverteilen allein reicht nicht – ich habe die freien Plätze gezählt: `terme.aufstellen` hat 3 für 6 Wörter, die drei Potenz- und Wurzel-Zieletappen haben **null**.

Drei Wege statt einem: **(A)** Die sechs Rollennamen bekommen **zwei neue kurze Etappen** in Klasse 5 (`teilenamen`, `teilenamen_punkt`), je drei Wörter, je drei Schritte unter 15 Wörtern – statt eines Schritts mit 65. **(B)** Potenzwert und Wurzelwert sind Synonyme für etwas, das schon erklärt ist; sie werden an den vorhandenen Eintrag angehängt und kosten keinen Platz. **(C)** In Klasse 7 wird getauscht statt angehängt: `struktur` führt Term und Produkt, beides steht schon in Klasse 5 – raus damit, dafür Summe und Differenz.

Ergebnis: 0 Etappen über der Wortgrenze, 0 Schritte über 15 Wörtern, 8 neue Einträge statt 20.

**Offen und nicht von mir entscheidbar:** ob zwei neue Etappen in einem freigegebenen Thema möglich sind – dieselbe Frage wie beim Umsortieren von `termaufbau`. Und ob jedes Wort im Text seiner Etappe vorkommt, ist für die Fälle unter B noch zu prüfen.

**Nicht gebaut**, bis das Okay kommt. **Nichts eingespielt, keine fremde Datei geändert.**

**Rückfrage:** Der Abschnitt ABLAUF Ihrer Nachprüfung bricht bei „Paket 1 wurde eigenständig gebaut, nicht über EE1 (EE1 ist nicht freig…" ab. Bitte den Rest nachreichen – ich habe EE1 nur als Format benutzt und die Datei nicht angefasst, aber wenn EE1 nicht freigegeben ist, brauche ich den vorgesehenen Weg.

## 2026-12-08 – PAKET 3 FERTIG: Plan abgearbeitet, alles liegt bereit zum Einspielen

**Geliefert:** `inhalte/mathe-profi/schulsprache-1/` – 24 Aufgaben für `terme.aufstellen` (Gym 7), je vier auf den sechs Lernkarten `struktur`, `termwert`, `uebersetzen`, `sachsituation`, `muster`, `deuten`. Stufen 1/2/3 gemischt, 15 Auswahl- und 9 Zahlaufgaben.

**Keine davon beginnt mit „Welche", „Was" oder „Wie viele".** Stattdessen: *Erstelle einen Gliederungsbaum · Bestimme die Termart · Stelle einen Term auf · Gib den Term an · Berechne den Termwert · Beschreibe in Worten · Entscheide und begründe · Prüfe die Rechnung · Erkläre, wie dieser Term entstanden ist.* Das Wort **Erkläre** kam im ganzen Bestand bisher null Mal vor.

Begründen läuft über **Auswahl mit echten Fehlbegründungen**, nicht über Freitext – auf Ansage des Nutzers, weil Freitext maschinell nicht bewertbar ist. Beispiel: „Entscheide und begründe: Ist 7 + x · 3 eine Summe oder ein Produkt?" mit dem Ablenker „Ein Produkt, weil Punkt vor Strich gilt."

**Wirkung, gemessen – und kleiner als meine Meldung vom 7.12. klang.** Auf dieser Lernkarte beginnen bisher 16,2 % der Aufgaben mit einer der vier häufigen Formulierungen und 21,3 % tragen einen Schul-Operator; mit den 24 neuen sind es 14,6 % und 26,7 %. Mein Befund („44 % von vier Formulierungen") galt dem ganzen Bestand – diese Karte liegt besser als der Schnitt. Das sollte beim Lesen der alten Meldung mitgedacht werden.

**Geprüft:** `bauen.py` endet mit OK und prüft je Aufgabe Operator, Stufe-zu-Art nach Bau-Auftrag F, Antwort nicht im Text, vier verschiedene Optionen, richtige Antwort über die Plätze verteilt. `tools/inhalt_pruefen.py` an einer Kopie der Themen-Datei: **Code 0.** Das eigene Skript fand vor der Abgabe sechs Mängel, darunter zwei Ablenker, die selbst vertretbar waren – genau der Fehler, den ich an anderen Aufgaben kritisiert habe.

**Nicht belegt:** dass die Formulierung der Grund für das Scheitern in der Probearbeit war. Diese 24 Aufgaben sind zugleich der Test dafür. Löst das Kind sie ähnlich gut wie die bisherigen, war die These falsch und das grosse Paket (528 Aufgaben) entfällt.

## Stand des ganzen Plans

| Paket | Ordner | Inhalt | Status |
|---|---|---|---|
| 1 | `fachbegriffe-rollen/` | 20 Worterklärungen + 1 Schritt, Klassen 5–9 | fertig, wartet aufs Einspielen |
| 2 | `schwer-1/` | 20 Aufgaben Stufe 3 für fünf Lernkarten | fertig, wartet aufs Einspielen |
| 3 | `schulsprache-1/` | 24 Aufgaben `terme.aufstellen` in Schulsprache | fertig, wartet aufs Einspielen |

**Offen beim Projektleiter, der Reihe nach:** (1) die drei Pakete einspielen – Paket 1 über EE1 und `tools/erklaerung_sql.py`, Pakete 2 und 3 über den üblichen Weg für Vorratsaufgaben. (2) `termaufbau` vor `punkt_strich` ziehen (nicht über EE1 lösbar). (3) Regelfrage: Soll die lange Routine auch auf der schwersten Stufe geübt werden – heute sagt Bau-Auftrag F nein. **Ich empfehle bei (3) keine Änderung**, solange nur eine Probearbeit dafür spricht.

**Nichts eingespielt, keine fremde Datei geändert.**

## 2026-12-08 – PAKET 2 FERTIG + BERICHTIGUNG: „Stufe 3 ohne mehrschritt" ist Absicht, kein Mangel

**Geliefert:** `inhalte/mathe-profi/schwer-1/` – 20 Aufgaben, Stufe 3, für fünf Lernkarten, auf denen ein Kind der Jgst. 8 alle 765 Erstversuche richtig hatte: `terme.bruchterme/erweitern`, `/multiplizieren`, `terme.potenzgesetze_ganzzahlig/exponent_und_potenz`, `terme.umformen/produkte`, `gleichungen.formeln/geometrie`. Je vier, Antwortform `zahl`, je zwei nachrechenbare Fehlbilder.

**Berichtigung meines Befunds vom 7.12.** Ich hatte gemeldet, dass es im Bestand und im Vorrat null Aufgaben mit Stufe 3 und Art `mehrschritt` gibt, und das als Lücke dargestellt. Beim Bauen hat `tools/inhalt_pruefen.py` meine Aufgaben abgelehnt – und der Grund steht dort als Regel:

```
GEDANKEN = {1: direkt, erkennen
            2: mehrschritt, einkleidung, umkehr, darstellung
            3: rueckwaerts, verknuepfen, begruenden, fehler, transfer, parameter, pruefung}
# Bau-Auftrag F: Die Stufe folgt aus dem Typ, nicht aus der Größe der Zahlen.
```

`mehrschritt` ist **per Definition Stufe 2**. Die Null ist also kein Versehen, sondern diese Entscheidung. Die App ordnet die lange Rechnung bewusst der mittleren Stufe zu. Meine Meldung war insofern falsch, und das ist heute die dritte These von mir, die beim Nachprüfen nicht gehalten hat.

**Was offen bleibt, als Regelfrage für den Projektleiter:** Soll die lange, fehleranfällige Routine auch auf der schwersten Stufe geübt werden? Dafür spricht eine Probearbeit – das Kind löste die Knobel-nahen Aufgaben und ließ die lange Rechnung liegen. Das ist eine Stichprobe von eins. Dagegen spricht, dass die jetzige Einteilung in sich stimmig ist. Ich habe keine Regel umgangen und empfehle keine Änderung, solange es nur diesen einen Beleg gibt.

**Gebaut habe ich die Aufgaben daher als Art `verknuepfen`**, die auf Stufe 3 erlaubt ist und fachlich zutrifft: Jede verlangt, mehrere Regeln in einer Rechnung zu verbinden – faktorisieren, kürzen und ausmultiplizieren; zwei Potenzgesetze nacheinander; Formel umstellen und einsetzen.

**Geprüft:** `bauen.py` endet mit OK (Lösungen mit sympy, Feld `c` ergibt den gespeicherten Wert, jedes Fehlbild ergibt seinen Wert und nicht die richtige Antwort, Antwort steht nicht im Text oder Hinweis). `tools/inhalt_pruefen.py` an Kopien der vier Themen-Dateien: **Code 0, alle vier OK.** Das eigene Skript hat vor der Abgabe vier Mängel erzwungen.

**Nicht geprüft:** die Wirkung. Sie zeigt sich erst beim Üben – fällt die Quote auf diesen fünf Karten von 100 auf etwa 75 Prozent, sitzt die Schwierigkeit richtig. **Annahme:** Die fünf Karten sind nach einem einzigen Kind ausgewählt.

**Nichts eingespielt, keine fremde Datei geändert.** Offen: Paket 3 (24 Aufgaben `terme.aufstellen` in Schulsprache).

## 2026-12-08 – PLAN und PAKET 1 FERTIG: Fachwörter (FB-ROLLEN)

**Der Plan, vom Nutzer so entschieden.** Drei kleine Pakete statt eines grossen Umbaus. Grund: Aus einer einzigen Probearbeit lassen sich keine Systemschlüsse ziehen – zwei meiner Thesen vom 7.12. (Rechenlänge zu kurz, Karten ohne schwere Aufgabe) haben beim Nachmessen nicht gehalten. Deshalb wird zuerst gebaut, was gemessen belegt ist, und das Grosse erst danach entschieden.

| Paket | Was | Dauer | belegt durch |
|---|---|---|---|
| **1 – fertig** | 20 Worterklärungen + 1 Schritt | 1 Tag | 47 Fundstellen in 88 Aufgaben (`pruefen.py`) |
| 2 – offen | 20 schwere Mehrschritt-Aufgaben für fünf Lernkarten mit 100 % Trefferquote | 1 Tag | 765 Erstversuche; Stufe 3 hat 0 % `mehrschritt` |
| 3 – offen | 24 Aufgaben `terme.aufstellen` in Schulsprache | 1 Tag | Probearbeit; zugleich Test der Schulsprach-These |

**Nicht im Plan**, bewusst gestrichen: Prüfungsmodus mit Uhr, Freitext-Bewertung, 264 Umformulierungen. Falls das grosse Aufgabenpaket später kommt, wird **neu gebaut statt umgeschrieben** (Entscheidung des Nutzers: Umschreiben fasst Aufgaben an, mit denen gerade geübt wird). Nötig wären dann 4 je Lernkarte, nicht 2 – ein Kind bearbeitet rund 15 Aufgaben je Lernkarte, bei 2 von 42 sieht es keine einzige.

**Paket 1 liegt in `inhalte/mathe-profi/fachbegriffe-rollen/`:** `bauen.py` (prüft jede Etappe gegen die Themen-Dateien, endet mit OK), `ergaenzungen.json` (21 Einträge), `pruefen.py` (die Messung). **21 Einträge, 20 Wörter, 7 Etappen in 7 Themen, Klassen 5, 6, 7 und 9.** Jeder Eintrag ist geprüft: Etappe existiert genau einmal, das Wort steht noch nicht in der Wortliste.

Neu erklärt werden: Summand, Minuend, Subtrahend, Dividend, Divisor, Faktor, Differenz, Quotient, Summe, Gegenzahl, Potenzwert (2×), Radikand, Wurzelwert (2×).

**Zum Einspielen:** Das Eintragsformat ist das von EE1. Die Einträge an die Liste `ergaenzungen` in `inhalte/plan/erklaerung-ergaenzungen-vorschlag.json` anhängen und `tools/erklaerung_sql.py` laufen lassen – das ist eine fremde Datei, deshalb habe ich sie nicht angefasst. Die statistischen Felder von EE1 (`rang`, `im_bestand`, `erledigt`, …) fehlen, weil dieses Paket nicht aus einer Lesung stammt, sondern aus einer Messung.

**Offen, braucht eine Entscheidung:** `termaufbau` vor `punkt_strich` ziehen. Die Etappen 1 und 2 von `zahlen.rechengesetze` benutzen Term, Produkt und Differenz; erklärt werden sie in Etappe 3. EE1 kann keine Reihenfolge ändern, und freigegebene Einheiten gelten als unveränderlich. Betrifft im Moment kein Kind.

**Nicht geprüft:** ob die fünf Rollennamen im LehrplanPLUS für Klasse 5 verbindlich sind. **Nichts eingespielt.**

## 2026-12-07 – SECHS VORSCHLÄGE ZUR APP: `inhalte/plan/app-verbesserung-vorschlaege.md`

**Geliefert.** Neue Datei im gemeinsamen Plan-Ordner. Grundlage: die nachgebaute Klasse-7-Arbeit wurde von einem Kind der Jahrgangsstufe 8 unter echten Bedingungen geschrieben (30 BE, 45 min) und danach ohne Zeitgrenze fertig gerechnet. Das trennt zum ersten Mal **Können, Zeit und Form** voneinander.

**Kernbefund:** 14 von 30 BE in 45 Minuten, 21,5 ohne Zeitgrenze – aber **90 % richtig auf dem, was in der Zeit bearbeitet wurde**. Das Kind kann rechnen. Es scheitert an (a) Themen, die `kann_schon` nie geprüft hat, (b) Antwortformen, die der Bestand nicht übt, (c) Zeiteinteilung, die die App nicht kennt.

**V1** `kann_schon` als Nachweis statt Überspringen – bei einer Jgst.-8-Route betrifft das 13 Blöcke, 17 Themen, **144 Lernkarten, 6 256 Aufgaben**, nie ausgegeben.
**V2** Antwortform-Quote je Lernkarte als Regel R4 – im Bestand 20 `text` und 81 `markierung` gegen 27 289 freigegebene Aufgaben; eine echte Arbeit verlangt 27 % der BE in diesen Formen.
**V3** Prüfungsmodus mit Gesamtzeit und Überblick – in der Probearbeit gingen allein dadurch 7,5 BE verloren.
**V4** Fachwörter vor dem ersten Gebrauch (R3 + die 20 Wörter aus `fachbegriffe-rollen.md`).
**V5** „Vom Beispiel zum Allgemeinen" als Aufgabenform, Figuren immer mit zwei Beispielgrößen – zwei verschiedene Kinder haben an derselben Aufgabe denselben Fehler gemacht.
**V6** Keine neue Aufgabenform ohne Abgleich gegen eine echte Arbeit.

**Für dieses Schuljahr gemessen** (nächste acht offene Blöcke beider Routen, Jgst. 5 und 8): 21 Themen, **132 Lernkarten, 6 537 freigegebene Aufgaben – davon 0 mit `text` und 1 mit `markierung`**. Arbeitspaket: 264 neue Aufgaben (V2), 144 Nachweis-Aufgaben (V1), 20 Worterklärungen (V4), Probearbeits-Modus (V3), zwei Beispielgrößen (V5).

**Nicht geprüft:** ob `kann_schon` absichtlich so gesetzt ist; ob serverseitige Bewertung freier Texte machbar ist; Lehrplanbelege. **Nichts eingespielt, keine fremde Datei geändert.**

## 2026-12-07 – ERKENNTNISSE FÜR DEN PROJEKTLEITER: `inhalte/plan/fachbegriffe-rollen.md`

**Geliefert.** Neue Datei im gemeinsamen Plan-Ordner (keine fremde Datei angefasst), dazu in meinem Ordner `inhalte/mathe-profi/fachbegriffe-rollen/`: `ergaenzungen.json` (Format von EE1, also über `tools/erklaerung_sql.py` einspielbar) und `pruefen.py` (läuft ohne Netz und ohne Datenbank).

**Anlass:** Der Nutzer fragte, wo sein Sohn „Faktor · Faktor = Produkt" in unseren Unterlagen findet. Nirgends.

**Messung** über 97 Themen, 683 Etappen, 26 698 Aufgaben, Wortliste mit 24 Fachbegriffen:
- **47 A-Stellen in 88 Aufgaben**: das Wort ist nirgends erklärt oder nur in einem Thema, das später oder gar nicht einsortiert ist. Davon **36 allein für „Summand"** – erklärt nur in `funktionen.reihen/verstehen`, einem Thema ohne Gym- und ohne RS-Klasse auf Route-Platz 409.
- **531 B-Hinweise in 1 526 Aufgaben**: anderswo erklärt, in der eigenen Lernkarte nicht wiederholt.
- **Minuend, Divisor, Potenzwert, Wurzelwert: 0 Erklärungen im ganzen Bestand.** Subtrahend und Dividend je 0, kommen aber in `terme.aufstellen/struktur` in Frage bzw. Antwort vor.
- **Reihenfolge-Fehler in der ersten Lernkarte der Klasse 5:** `zahlen.rechengesetze` Etappe 1 und 2 benutzen Term, Produkt, Differenz; erklärt werden sie in Etappe 3 (`termaufbau`).

**Vorschläge** (Entscheidung Projektleiter): V1 sieben Etappen um 20 Wörter ergänzen plus `termaufbau` nach vorn ziehen – das räumt 37 der 47 A-Stellen ab. V2 24 neue Aufgaben in vier Lernkarten, davon 12 in der Antwortform `markierung` (von 27 289 freigegebenen Aufgaben haben nur 81 diese Form). V3 Abschnitt „Wie die Teile heißen" in der Tafel „Zeichen und Wörter". R3 als dritte maschinelle Regel neben R1/R2 in `aufgabentexte-regeln.md`.

**Vorbild Potenz:** Dort stimmt es schon – zwei Etappen erklären Potenz, Basis und Exponent gemeinsam, und die Regel nennt das Schema. Genau das fehlt bei Summe, Differenz, Quotient und Wurzel.

**Nicht geprüft:** ob die fünf Rollennamen im LehrplanPLUS für Gymnasium Klasse 5 verbindlich sind (Lehrplan nicht gelesen); ob EE1 schon eingespielt ist. **Annahme:** „erklärt" = Wort steht in `woerter`, `regel`, `einstieg`, `schritte` oder `fehler` derselben Etappe.

**Nichts eingespielt, nichts an fremden Dateien geändert.** Die Aufgaben aus V2 baue ich erst auf Ansage.

## 2026-12-07 – BEFUND: Blöcke mit `kann_schon` liefern nie eine Aufgabe und nie einen Test

**Fund.** Ein Block, der auf der Route mit `route.kann_schon = true` steht, bleibt `offen`, gibt aber keine einzige Aufgabe aus. Es entsteht kein `karte_stand`, kein `lernziel_stand`, kein `versuch`. Beim Einstieg in einer höheren Jahrgangsstufe wird so unterstellt, dass der Stoff der Vorjahre sitzt – geprüft wird er nie, auch nicht einmal.

**Warum das zählt.** Gemessen an der nachgebauten 1. Schulaufgabe Klasse 7 (`inhalte/mathe-profi/schulaufgabe-k7/`): **17 von 30 BE** hängen an genau zwei Themen, die in einer Klasse-8-Route auf `kann_schon` stehen – `terme.aufstellen` (Aufgaben 1, 2, 3, 8 = 16 BE) und `zahlen.rechengesetze` (Aufgabe 6 = 1 BE). Die App kann über mehr als die Hälfte einer echten Arbeit keine Aussage machen, obwohl für beide Themen Aufgaben bereitliegen (`terme.aufstellen` 248 freigegebene Aufgaben in 6 Lernkarten, `zahlen.rechengesetze` 624 in 8).

**Vorschlag (Entscheidung Projektleiter).** `kann_schon` nicht als „überspringen", sondern als „nur Nachweis" behandeln: je Lernkarte eine Stufe-3-Aufgabe. Bei richtig → `gesetzt`, bei falsch → Block normal öffnen. Kosten: wenige Aufgaben je Thema statt null; Nutzen: die Behauptung „kann er schon" wird belegt oder widerlegt. Alternativ nur für die Themen, die der aktuelle Stoff voraussetzt (`schule.voraussetzung`).

**Korrektur an meiner eigenen Ablage.** In `schulaufgabe-k7/README.md` stand Aufgabe 6 auf `zahlen.rechengesetze / klammern`; diese Lernkarte gibt es nicht, richtig ist `/ vorrang`. Ebenso die Aussage „bei uns für Gymnasium Klasse 7 eingeplant": `thema.klasse_fest` nennt für `terme.aufstellen`, `terme.umformen` und `zahlen.rechengesetze` nur `rs_by`-Werte und keinen Gym-Wert. Beides im README berichtigt, die Aufgabenzahlen auf den Datenbankstand gesetzt.

**Nicht geprüft:** ob `kann_schon` absichtlich so gesetzt wird (Regelwerk `schule.regel` nicht gelesen). Kein Schreibzugriff, nur gelesen.

## 2026-12-07 – FERTIG: echte Schulaufgabe Klasse 7 nachgebaut + Stoffabgleich

**Geliefert** unter `inhalte/mathe-profi/schulaufgabe-k7/`: `bauen.py`, `k7-schulaufgabe.html`, `README.md`. Nachgebildet sind nur Aufbau, Aufgabenarten, Reihenfolge und Punkteverteilung (8 Aufgaben, 13 Teilaufgaben, 30 BE) einer echten Arbeit; alle Zahlen, Terme, Namen und Texte sind neu. Original, Name und Ergebnis des fremden Kindes liegen nicht im Repo. Alle Lösungen mit sympy nachgerechnet.

**Befund für den Projektleiter – kein fremdes Thema, aber zwei Lücken in der Form:**
1. **Begründen und Markieren fehlt im Bestand.** 8 von 30 BE (27 %) verlangen „erkläre in Worten" und farbiges Markieren. Dafür haben wir im ganzen Bestand **19 Aufgaben mit `text`** und **116 mit `markierung`** – gegen 14 407 `zahl`, 8 217 `auswahl`, 3 939 `luecken`. Inhaltlich sitzt der Stoff, das Formulieren wird nie geübt. Ein Kind, das nur unsere App übt, kann in einer echten Arbeit gut ein Viertel der Punkte nicht erreichen.
2. **Dünne Stelle bei `terme.aufstellen / termwert`:** 37 Aufgaben, aber nur **4** mit Klammer *und* negativer Zahl gleichzeitig – genau die Kombination, die in Arbeiten als schwerste Einzelstelle vorkommt.

**Offen:** Entscheidung des Projektleiters, ob (a) eine Antwortform fürs freie Begründen gebaut wird (Server-Bewertung nötig, siehe D-Vorschläge aus Auftrag 1) oder ersatzweise Auswahl-Aufgaben „welche Begründung ist richtig?", und (b) ob `termwert` um Aufgaben mit Klammer + negativer Einsetzung aufgefüllt wird.

**Nicht geprüft:** Arbeitszeit (auf der Vorlage steht keine, 45 min angenommen), Notenschlüssel (Richtwert), Lehrplan-Passung der Reihenfolge.

**Annahmen:** Die Punkteverteilung innerhalb der Teilaufgaben ist meine Aufteilung, die Blockpunkte stammen aus der Vorlage.

## 2026-11-29 – ERKENNTNISSE ABGELEGT, WO ALLE CHATS SIE LESEN: `inhalte/plan/aufgabentexte-regeln.md`

Die beiden Regeln aus den heutigen Funden stehen jetzt nicht mehr nur in meinem Postfach, sondern als eigene Datei im gemeinsamen Plan-Ordner: **`inhalte/plan/aufgabentexte-regeln.md`**. Keine fremde Datei angefasst, nur eine neue angelegt. Sie ist als Vorschlag gekennzeichnet – die Entscheidung liegt beim Projektleiter.

**Warum dort:** Aufgaben haben mehrere Chats geschrieben (15 Runden `rollend-1` bis `rollend-15`). Eine Regel, die nur in meinem Postfach steht, erreicht die anderen nicht.

**Prüfskript für alle:** `python3 -I inhalte/mathe-profi/pruefen-aufgabentexte.py` (ohne Argument alle Runden, mit `rollend-12` nur eine). Endet mit „OK“ oder listet die Treffer mit Kennung und Textanfang. Vorschlag: nach einer Schonfrist in `tools/inhalt_pruefen.py` übernehmen, dann fällt so etwas beim Bauen durch.

**Messung über alle 15 Runden, 2 448 Aufgaben:**
- R1 (Variable in einer Rate nicht eingeführt): **0 Treffer im Vorrat.** Die drei bekannten Fälle stehen im Bestand, Berichtigung liegt vor.
- R2 (benannte Darstellung weder gelehrt noch beiliegend): **8 Treffer – zwei echte Mängel, sechs Grenzfälle.**
  - `rollend-11 / S3-V013` – mein „Malgitter“, berichtigt.
  - `rollend-12 / R5-V123` (`geometrie.winkel/um_punkt`) – nennt ein „Kreisdiagramm“, beiliegt eine Tabelle. **Gehört einem anderen Chat; bitte weitergeben.**
  - Sechs Grenzfälle (viermal „Koordinatensystem“ als bloßer Bezugsrahmen, einmal „Zeitstrahl“ als Kulisse, einmal ein Kreisdiagramm, das für die Lösung nicht gebraucht wird) – vermutlich harmlos, Entscheidung PL.

**Einordnung, damit niemand überreagiert:** Zwei echte Mängel auf 2 448 Aufgaben. Die Lücke war nicht, dass viel falsch ist, sondern dass **niemand auf Verständlichkeit geprüft hat** – nur auf Rechnen, Formen und Mischung. Das ist jetzt prüfbar.

**Offen:** R5-V123 berichtigen (fremde Runde). Und die Entscheidung des Nutzers zum Einspielen der vier eigenen Berichtigungen steht weiter aus.

## 2026-11-29 – AN DEN PROJEKTLEITER: zweite Regel für Aufgabentexte (zweiter Fund des Nutzers am selben Tag)

**Was passiert ist.** Kind 1 bekam in der laufenden App diese Aufgabe (`zahlen.rechengesetze` / `schriftlich`, Stufe 3, Typ Brücke, Kennung **S3-V013**): *„Das Malgitter gehört zu einer schriftlichen Multiplikation. Die Zahlen am Rand fehlen, das Feld unten rechts ist verdeckt. Die linke Spalte gehört zum Zehnerwert des zweiten Faktors, die rechte Spalte zum Einerwert. Kim rechnet dieselbe Aufgabe schriftlich. Seine erste Zeile ergibt 1 380. Welche Zahl gehört in das Feld mit dem Fragezeichen?"* – samt Tabelle. **Die Aufgabe stammt aus meinem eigenen Vorrat `rollend-11`.**

**Der Mangel.** Die Rechnung stimmt (1 380 − 1 200 = 180; beschrieben ist 46 · 38). Falsch ist die Aufgabenstellung:
1. **„Malgitter" kommt im ganzen Bestand nicht vor** – nicht in der Erklärung dieser Lernkarte, in keiner anderen Aufgabe. Das Kind sollte mit einer Darstellung arbeiten, die es nie gesehen hat. Vom Programm belegt.
2. **Die Aufgabe widerspricht dem Gelernten.** Die Erklärung zeigt die Teilprodukte als **Zeilen** (347 · 20, dann 347 · 6, dann „zusammen"). Die Aufgabe nennt den Zehnerwert eine **Spalte**.
3. Fünf Bedingungen in einem Textblock, dazu eine zweite Person mit einem zweiten Verfahren.
4. „das Feld unten rechts ist verdeckt" wird für die Lösung nicht gebraucht – schon wieder ein überflüssiger Köder auf einem ohnehin überladenen Text.

**Zweite Regel für alle, die Aufgaben schreiben:**
> Ein Aufgabentext darf keine Darstellung und kein Fachwort benutzen, das die Erklärung seiner Lernkarte nicht einführt. Gitter, Schema, Diagramm, Netz, Strahl, Tabelle, Zeile, Spalte, Teilprodukt und dergleichen müssen in der Erklärung stehen, bevor eine Aufgabe sie verlangt.

Maschinell prüfbar: Jedes Darstellungswort des Aufgabentexts muss im `inhalt` der zugehörigen Etappe vorkommen. Prüfausdruck `DARSTELLUNG` in `inhalte/mathe-profi/berichtigung-einkleidung/darstellung.py`. Zusammen mit der Regel von heute früh (Variable in einer Rate muss eingeführt sein) sollten beide in `tools/inhalt_pruefen.py` wandern – dann fällt so etwas beim Bauen durch und erreicht kein Kind mehr.

**Geliefert** – `inhalte/mathe-profi/berichtigung-einkleidung/darstellung.py` und `darstellung.json`, Commit `182a603d`. Neuer Text ohne Tabelle: *„Kim rechnet 46 · 38 schriftlich. Seine erste Zeile ist das Teilprodukt 46 · 30 = 1 380. Diese Zeile lässt sich noch einmal zerlegen: 40 · 30 = 1 200 und 6 · 30 = ?. Welche Zahl gehört an die Stelle des Fragezeichens?"* Er benutzt nur Wörter, die die Erklärung einführt.

**Geprüft** – Lösung 180 auf zwei Wegen nachgerechnet (1 380 − 1 200 und 6 · 30), identisch mit der alten Lösung; „Malgitter" nachweislich nirgends im Bestand; alle Darstellungswörter des neuen Textes stehen in der Erklärung; alter Text genau einmal in `rollend-11`, neuer Text nicht im Bestand.

**Nicht geprüft** – ob die Aufgabe nach der Kürzung noch Stufe 3 trägt (sie ist leichter; Stufe 2 wäre vertretbar, die Lernkarte hat zehn weitere Stufe-3-Aufgaben). Nicht in der App, nicht durch Kinder.

**Beobachtung zur App, nicht zum Inhalt:** Das Zahlenfeld zeigte **vier** Kästchen (T H Z E) für die dreistellige Antwort 180. Woher die Zahl der Kästchen kommt, habe ich nicht geprüft – das gehört zur Oberfläche.

**Eigene Verantwortung.** Beide heutigen Funde stammen aus Aufgaben, die ich geliefert habe. Mein Prüfskript hat Lösungen nachgerechnet, Formen und Mischungen kontrolliert – aber nie geprüft, **ob ein Kind den Text überhaupt lesen kann**. Diese Lücke schließen die zwei Regeln.

**Entscheidung des Nutzers nötig:** Beide Berichtigungen (drei Aufgaben Einkleidung, eine Aufgabe Darstellung) sind **live in der Datenbank**. Soll eingespielt werden?

## 2026-11-29 – AN DEN PROJEKTLEITER: Regel für Einkleidungen (nach einem Fund des Nutzers in der laufenden App)

**Was passiert ist.** Der Nutzer stieß beim Üben auf diese Aufgabe (`terme.bruchterme` / `multiplizieren`, Stufe 3, live): *„Ein Drucker druckt 60/x Seiten pro Sekunde, und zwar 5x/2 Sekunden lang. Das Papier wiegt 80 g pro m². Wie viele Seiten druckt er?"* Seine Frage: Wer soll das verstehen? – Berechtigt.

**Der Mangel, genau benannt.** Die Rechnung stimmt: (60/x) · (5x/2) = 150. Falsch ist die Einkleidung: **x wird nie eingeführt.** „60/x Seiten pro Sekunde" ist eine Geschwindigkeit, die von einer Größe abhängt, die im Text nicht vorkommt. Bei x = 2 wären es 30 Seiten pro Sekunde, bei x = 60 eine. Die überflüssige Angabe (Papiergewicht) ist dagegen Absicht und richtig – die Aufgabe hat die Art `pruefung` mit dem Hinweis „Welche Angabe brauchst du nicht?". Ein solcher Köder wirkt aber nur, wenn die übrige Geschichte trägt.

**Regel für alle, die Aufgaben schreiben** (Vorschlag zur Aufnahme in die Vorgaben):
> Kommt in einer Sachaufgabe eine Variable vor, muss der Text sagen, wofür sie steht, **bevor** sie in einer Größe oder Rate benutzt wird. Eine Länge als Term („(x + 1)/2 m lang") ist in Ordnung – das ist eine Maßangabe. Eine Geschwindigkeit, ein Preis oder eine Menge **pro** Zeit oder Stück nur dann, wenn im Satz davor steht, was die Variable zählt oder misst.

Maschinell prüfbar: Enthält der Text eine Rate („pro Sekunde/Minute/Stunde/Stück/Person"), in der eine Variable vorkommt, muss derselbe Text die Variable einführen („für 90 km genau x Minuten", „bei x Kindern"). Sonst Abbruch. Der Prüfausdruck steht als `EINGEFUEHRT` in `inhalte/mathe-profi/berichtigung-einkleidung/berichtigung.py` und kann in die Inhaltsprüfung übernommen werden.

**Umfang – kleiner als befürchtet.** Über alle 675 Lernkarten des Bestands gemessen: 11 Sachaufgaben enthalten eine Rate mit einer Variablen, acht davon sind in Ordnung. **Drei sind fehlerhaft, alle drei auf derselben Lernkarte** `terme.bruchterme` / `multiplizieren` (Zug, Drucker, Becken). Auf derselben Karte steht mit „Ein Rechteck ist (x + 1)/2 m lang und 4/(x + 1) m breit" das Gegenbeispiel, wie es richtig geht. Sechs Grenzfälle (Variable erst in der Frage genannt) sind nur gemeldet, nicht geändert.

**Geliefert** – `inhalte/mathe-profi/berichtigung-einkleidung/` (`berichtigung.py`, `berichtigung.json`, `README.md`), Commit `b78f0bcf` auf `mathe-profi`. Geändert werden nur Aufgabentext, Hinweis und Lösungsweg; **Lösung, Stufe, Art und Antwortform bleiben** (180 km, 150 Seiten, 400 Liter). Beim Einspielen wird die Aufgabe über den alten Text gefunden, nicht über die Stelle im Bestand.

**Geprüft** – Jede Lösung mit Brüchen nachgerechnet und gegen den Bestandswert gestellt; alter Text genau einmal im Bestand, neuer Text dort nicht vorhanden; Stufe und Art stimmen überein; `tools/inhalt_pruefen.py` an einer Kopie von `terme.bruchterme.json` mit den drei neuen Texten: Code 0.

**Nicht geprüft** – nicht in der App, nicht durch Kinder. Die Regel erfasst nur Raten; andere Formen schlechter Einkleidung (unrealistische Zahlen, Kontext ohne Bezug zur Frage) prüft sie nicht.

**Korrektur einer eigenen Annahme.** Ich hatte dem Nutzer gegenüber vermutet, die Sachaufgaben-Pflicht vom 27.11. („eine Lernkarte gilt erst als sitzt, wenn mindestens eine Sachaufgabe dabei war") erzeuge den Druck, Geschichten anzukleben. **Das stimmt nicht:** 673 von 675 Lernkarten haben ohnehin mindestens eine Sachaufgabe, die Regel greift also praktisch nie. Nur `funktionen.betrag`/`graph` und `funktionen.transformation`/`nach_oben` haben keine – dort müsste je eine nachgeschrieben werden, sonst sind diese beiden Karten nach der neuen Regel nicht landbar. Das ist ein eigener, kleiner Punkt; die Pflicht selbst bleibt sinnvoll.

**Entscheidung des Nutzers nötig:** Die drei Aufgaben sind **live in der Datenbank**. Eine Berichtigung im Repo erreicht die Kinder nicht. Soll eingespielt werden?

## 2026-11-27 04:05 (Berlin) – AUFTRAG 21 ERLEDIGT: Vorrat neue Formen, Klasse 7 (rollend-8)

Zweig `mathe-profi`, letzter Commit `9e2520cc`. Nur Inhalte, nichts eingespielt. Ablage: `inhalte/mathe-profi/rollend-8/` (zehn JSON-Dateien, `bauen.py`, `teile/`, `README.md`).

**Geliefert** – 10 Themen, **52 Lernkarten, 156 Aufgaben**, je Lernkarte genau drei, Kennungen `K7-V001` bis `K7-V156`. Jede Aufgabe trägt das Feld `thema`; Schrägbilder Teil 2 steht als `raum.schraegbilder_teil2`.
Formen: Lückenweg 33 · Fehler-Detektiv 23 · Anwenden 25 · Umkehren 20 · Zwei Wege 20 · Brücke 20 · Verfahren wählen 15. `zaehlt`: ja 123, nein 33. Stufen 1/2/3: 33/91/32. Antwortformen: zahl 63, auswahl 60, luecken 33 – kein `bedingung`, keine neuen Bauteile, keine Zeichnungen.
Mischung für alle 52 Lernkarten vom Programm geprüft: höchstens ein Lückenweg (Stufe 1, zählt nein), höchstens ein Fehler-Detektiv, mindestens eine zählende Aufgabe aus Umkehren/Zwei Wege/Brücke/Verfahren wählen/Anwenden; je Thema jede dieser vier Formen mindestens zweimal.

**Zurückgestellt: keine Lernkarte.** Wo eine Form fachlich nicht passte, steht es im README: `daten.kennwerte` und `terme.potenzgesetze` haben nur drei Lernkarten (neun Plätze), dort kein Fehler-Detektiv und nur ein Lückenweg – der Bestand hat in diesen Karten schon Fehler-Aufgaben. Bei den qualitativen Karten (`lage`, `repraesentativ`, `fehlerquellen`, `vergleichen_pruefen`) kein Lückenweg bzw. kein Fehler-Detektiv.

**Geprüft** – `python3 -I inhalte/mathe-profi/rollend-8/bauen.py` endet mit „OK": jede Lösung aus `c` mit Brüchen nachgerechnet und mit dem von Hand erwarteten Wert verglichen; Lückenwege auf ganze Zahlen, Komma neben Lücke, Kleinbuchstabe in der Schablone und „gesuchte Zahl steht im Text" geprüft; Auswahl auf genau eine richtige Antwort und ein Fehlbild je Falschantwort; keine Dopplung zum Bestand (wörtlich und mit nur anderen Zahlen). `tools/inhalt_pruefen.py` an Kopien aller zehn Themen-Dateien: Code 0. `typ`/`zaehlt` gegen die acht erlaubten Formen aus `tools/rollend_sql.py`.

**Nicht geprüft** – keine Prüfung in der App, keine durch die Kinder. `tools/rollend_sql.py` listet alle zehn Dateien als „ohne Zuordnung", weil die Themen in `inhalte/plan/rollend-einheiten.json` fehlen; Werkzeug und Plan-Datei habe ich nicht angefasst (anderer Helfer), wie zuvor bei rollend-3.

**Annahmen** – Stufen und `g` nach `form-takt.md`: Lückenweg Stufe 1/`nein`/`direkt`, Fehler-Detektiv Stufe 3/`fehler`, Verfahren wählen und Zwei Wege Stufe 2 `mehrschritt`, Umkehren `umkehr`, Brücke `darstellung`, Anwenden `einkleidung` bzw. Stufe 3 `transfer`.

**Ein Befund außerhalb meines Ordners** (nichts geändert, weil ich nur in `inhalte/mathe-profi/rollend-8/` schreibe): In `daten.boxplot` begründet der Hinweis zur Spannweite bei negativen Werten eine **Strichrechnung** mit der Vorzeichenregel der **Punktrechnung**. Das sind zwei getrennte Kennungen des Regel-Universums (`rr.plusminus`, `rr.vorzeichen`) und gehört getrennt formuliert – derselbe Fehlertyp liegt auch in `inhalte/beispiel_vorlage.json` und in `inhalte/vorlage_generator.py`, also in der Vorlage für neue Aufgaben. Wenn du willst, berichtige ich das als eigenen Auftrag.

## 2026-11-27 02:49 (Berlin) – VORSCHLAG: fünf Erkenntnisse aus dem Papier-Test für die App, dazu eine Lieferung

Zweig `mathe-profi` (b1331f63). Nur Inhalte, nichts eingespielt. **Keine Ergebnisse und keine Namen** – jede Zahl unten ist im Repo oder in der Datenbank gemessen und gilt unabhängig vom Test. Der Test war nur der Anlass.

**1. Tempo ist der größere Hebel als Stoff – und die Daten liegen längst in der Datenbank**
In „gelandet“ kommt Zeit überhaupt nicht vor: 6 eigene Lösungen, erster Versuch, ohne Tipp, letzte 3 in Folge – ein Kind mit fünf Minuten je Aufgabe landet wie eines mit vierzig Sekunden. **[G]** `schule.versuch` hat die Spalte `am`. Über die ersten Versuche: 797 Datensätze, 705 brauchbare Abstände zwischen zwei Aufgaben, **Median 87 Sekunden, 90-Prozent-Wert 334 Sekunden** (nur lesend abgefragt). **Vorschlag:** keine Stoppuhr für das Kind, sondern eine Zahl auf der Elternseite – Sekunden je Aufgabe und Lernkarte im Verlauf. Reine Auswertung, kein neuer Datenfluss. **[M]** Der Abstand enthält Lesen und Rückmeldung; vergleichbar ist nur ein Kind mit sich selbst über die Zeit, nicht mit einem Sollwert.

**2. Lücken aus früheren Klassen findet die App strukturell nicht**
**[G]** In der Route von Kind 2 steht weder `messen.flaechen` noch `zahlen.ganz`, `groessen.einheiten` oder `bruch.brueche`. Mischkarten können das nicht auffangen: Sie ziehen nur aus **gelandeten** Etappen, und was nie geflogen wurde, kann nie gelandet sein. Die App prüft also ausschließlich, was sie selbst unterrichtet hat. **Vorschlag:** eine kurze Eingangsdiagnose über die **tragenden Ideen** der Vorjahre statt über ganze Flüge – die Liste gibt es schon, die 42 Kennungen des Regel-Universums. Zehn bis fünfzehn Aufgaben, einmal am Anfang.

**3. Vermeiden ist unsichtbar – und zwar durch Bauart**
**[G]** In `lernen.js` gibt es „Überspringen“ nur für die Abschluss-Animationen, nicht für Aufgaben; das Kind muss antworten. Damit kann die App nicht unterscheiden, ob eine Aufgabenart gemieden wird. **[M]** Im Papier-Test war genau das das schärfste Signal: „nicht angefangen“ sagt etwas anderes als „falsch gerechnet“. **Vorschlag:** ein „Später noch einmal“-Knopf, der nicht als Fehler zählt, höchstens zwei je Sitzung, Aufgabe kommt wieder. Ausgewertet wird, **welcher Typ `g`** zurückgestellt wird. Das Risiko (alles Schwere wegklicken) ist real und durch die Obergrenze begrenzt.

**4. Erklären und Anwenden können auseinanderfallen – „gelandet“ merkt es nicht**
**[G]** Heute verlangt „gelandet“ zwei verschiedene Typen `g`; das können zweimal Rechnen sein. **Vorschlag, anschlussfähig an meine Antwort von 02:05:** Unter den 6 eigenen Lösungen muss **jede der drei Arten** einmal vorkommen – rechnen, verstehen, anwenden –, soweit die Lernkarte sie hat. Verschärfung einer vorhandenen Regel, kein neuer Bau. **[M]** Das stützt sich auf eine Einzelbeobachtung an einer Aufgabe; es passt zur Theorie, beweist sie aber nicht.

**5. Eine Inhaltslücke – und hier muss ich mich selbst berichtigen**
Mein erster Befund („Fachwörter kommen im Bestand auf 1,0 % der Übungen vor“) ist zwar richtig gezählt, aber als Schlussfolgerung falsch: Das Thema ist konzentriert, wo es hingehört. **[G] Genauer gezählt:** `terme.aufstellen` / `uebersetzen` hat 36 Aufgaben, davon verlangen **24** die Übersetzung Wort → Term – gut abgedeckt. Aber dieser Flug (`a2`) steht auf Platz 14 der Route. In `zahlen.rechengesetze` / `termaufbau` – dem Flug, der gerade läuft – sind es **3 von 42**, alle drei als Auswahl, alle auf Stufe 2. Die übrigen neun mit Fachwort lauten „Berechne die Summe aus 27 und 15“; dort ist das Wort eine Vokabel, kein Ansatz.

**Geliefert dazu:** `inhalte/mathe-profi/fachwoerter/` – **13 Aufgaben** für `zahlen.rechengesetze` / `termaufbau`, Stufen 4 / 6 / 3, davon **neun, in denen das Kind selbst schreibt** (5 Lücken, 4 Zahl) statt anzukreuzen. Schwerpunkt ist nicht die Vokabel, sondern Reihenfolge und Klammer: „Differenz aus 5 und 12“ ist 5 − 12; „subtrahiere … **von** 20“ dreht um; „das Dreifache **der Summe**“ braucht eine Klammer. 19 Rechnungen zweifach nachgerechnet, `inhalt_pruefen` an einer Kopie vorher = nachher, kein Text wörtlich im Bestand, `bauen.py` endet mit „OK“.

**Offen**
- Punkte 1 bis 4 sind Vorschläge an dich, kein Bau von mir. 1 und 4 sind klein, 2 ist eine eigene Lieferung (Aufgaben für die Eingangsdiagnose), 3 ist App-Bau.
- Für Punkt 2 bräuchte ich von dir die Entscheidung, ob die Eingangsdiagnose ein eigener Flug wird oder ein Papier-Blatt.

**Nicht geprüft**
- Die 87 Sekunden sind ein Abstand zwischen zwei Übertragungen, keine gemessene Bearbeitungszeit.
- Ob ein „Später noch einmal“-Knopf das Lernverhalten verschlechtert, weiß ich nicht; das zeigt erst der Einsatz.
- Die 13 neuen Aufgaben hat kein Kind gerechnet.

**Annahmen**
- `lernIstTermVorlage` verlangt einen Kleinbuchstaben in der Schablone; deshalb liefern meine Schablonen (`□ : □`, `(□ − □) · (□ + □) = □`) je Lücke ein Zahlenfeld und keine freie Term-Eingabe. Im Code nachgesehen, nicht am Bildschirm.
- `id.algebra.term` ist die passende Kennung für die Übersetzung; wo Klammer oder Reihenfolge die Hürde ist, steht `rr.reihenfolge`.

## 2026-11-27 02:25 (Berlin) – BERICHTIGUNG: Die 40 Minuten des Papier-Tests tragen nicht (gemessen)

Zweig `mathe-profi` (364f5d84). Nur Inhalte, nichts eingespielt. Betrifft `inhalte/mathe-profi/papier-test-1/` (README und Nachtrag). Keine Ergebnisse und keine Namen im Repo – die gehen nur an den Nutzer.

**Geliefert**
- **Die Annahme „40 Minuten tragen, aber knapp“ ist widerlegt.** In der ersten Durchführung reichte die Zeit bei **beiden** Blättern nicht: K5-A brauchte 58 Minuten, K8-A 52 Minuten (45 % und 30 % über der angesetzten Zeit). Eine Messung an je einem Blatt, keine Statistik.
- **Die Zeit bleibt trotzdem bei 40 Minuten** – eine Schulaufgabe verlängert auch niemand, und nur mit fester Zeit ist Blatt B vergleichbar. Stattdessen **zwei Spalten**: „Stand nach 40 Minuten“ (der Testwert) und „Stand mit Zugabe“ (was ohne Zeitdruck da ist). Nach 40 Minuten einen Strich ziehen, Zeit notieren, weiterarbeiten lassen. Im Erfassungsbogen kommt eine zweite Punktspalte dazu; „bis zu welcher Aufgabe gekommen“ bleibt.
- **Warum das zählt:** Der Unterschied zwischen beiden Spalten war bei beiden Blättern so groß, dass die Diagnose nach 40 Minuten allein in die Irre geführt hätte – mehrere vermeintliche Stofflücken waren Tempo. Ohne die zweite Spalte hätte ich Übungsvorschläge für Stoff gemacht, der sitzt.
- **Nachtrag** (`nachtrag.md`, Potenzen und binomische Formeln): von 20 auf **30 Minuten** gesetzt, hochgerechnet aus der Messung (rund 2,6 bis 2,9 Minuten je Punkt). `nachtrag.py` läuft weiter mit „OK“.
- Die Blätter selbst (`k5-blatt-a.html` und die anderen drei) sind **unverändert**: Dort muss „40 Minuten“ stehen bleiben, sonst ist der Zwilling nicht vergleichbar.

**Offen**
- Die zweite Punktspalte im Erfassungsbogen ist im README beschrieben, aber noch nicht in den vier HTML-Blättern eingebaut. Soll ich das nachziehen? Das ändert die Blätter – also nur auf dein Wort, weil Blatt B sonst von einer anderen Vorlage kommt als Blatt A.
- Ob 40 Minuten für den **Zwilling B** dieselbe Hürde sind, zeigt erst der zweite Durchgang in vier bis sechs Wochen.

**Nicht geprüft**
- Eine Messung je Blatt. Ob die Zeit am Stoff, an der Schreibmenge oder am Format liegt, ist damit nicht entschieden.
- Die 30 Minuten des Nachtrags sind hochgerechnet, nicht gemessen.

**Annahmen**
- Die gebrauchte Zeit darf als Angabe über den **Test** im Repo stehen; Punkte, Fehler und Namen nicht.
- „Je Punkt rund 2,6 bis 2,9 Minuten“ lässt sich auf ein kürzeres Blatt übertragen. Bei 10 Punkten ist das eine grobe Schätzung.

## 2026-11-27 02:07 (Berlin) – FERTIG: Auftrag 20 – Berichtigungen nach der Inhaltsprüfung, Fehlermuster in `rollend-3` gesucht

Zweig `mathe-profi` (966f15f7). Nur Inhalte, nichts eingespielt. Alle drei `bauen.py` enden mit „OK“. **Die Kennungen sind unverändert** – in `rollend-1` wird die Ausgabe jetzt stabil nach Stufe sortiert, damit eine Stufen-Änderung die Nummerierung nicht verschiebt. Tabellen „Kennung · Befund · was geändert“ stehen in den drei README-Dateien.

**Geliefert – Muss (6 Aufgaben)**
- **Z2-07:** „kleinste Zahl **größer als 0**“, Tipp „Achterreihe ab der 8“, Lösungsweg nennt die Ausnahme; 24 bleibt. Neues Fehlbild: Antwort 0.
- **A1-04:** Frage auf die Einsetzprobe zugeschnitten; die vierte Antwort ist jetzt eindeutig falsch („6 für x einsetzen, weil die 6 vor dem x steht“).
- **G1-07 / G8-01 / G8-04** (Lücke hinter dem Komma): G1-07 Weg B in **Millimetern** (65 / 650). G8-01 fragt statt des Faktors den Aufschlag („steigt um 35 % → ② %“, 65 / 135). G8-04 fragt ① % und den alten Preis ② €; dafür auf 60 € umgestellt, damit beide Fehlbilder ganzzahlig bleiben (72 und 48). Frage, Tipp, Lösungsweg und Rechenanker jeweils mit.
- **G1-12:** „Der **leere** Lieferwagen wiegt 2 800 kg; dazu kommen 900 kg Ladung.“
- **G2T2-03:** richtige Antwort nennt die Voraussetzung („fester Stückpreis, kein Mengenrabatt“); der Lösungsweg sagt, dass es mit Mengenrabatt nicht gälte.

**Geliefert – „kann so“: elf Punkte entschieden, zehn geändert, einer bleibt**
- Geändert: GE1-06 (gefragt ist jetzt die Länge 15, Weg A wird nur beschrieben) · GE1-13, GE2-12, A1-12 (Stufe 3 → 2, Typ `umkehr`) · A4-06 (Folgezeilen nennen die Lückenwerte nicht mehr, sondern verweisen auf ①, ②) · G1-04, G1-08 (Tipp als Stellenwert-Beziehung) · D1-12 („zwei **gleich große** Diagramme“) · G8-14 (über Probieren statt Wurzelziehen) · F1-07 (Ausschnitt x [−1; 4], y [−3; 7]) · F1-15 (Kreis um M(1 | 0), Antwort und Weg auf x = 1).
- **Bleibt:** D1-02, -03, -04, -05, -06, -10, -13, -14 – der Flug `d1` enthält und erklärt diese Lernkarten selbst; im README als **Vorgriff** gekennzeichnet, nicht als Mindeststand Klasse 5 (für die Realschule Klasse 5 regulär).

**Geliefert – `rollend-3` nach denselben vier Mustern durchsucht**
- **Ziffernfolge als Zahl:** kein Fall. Die Prüfung ist jetzt in allen drei `bauen.py` fest eingebaut (keine Lücke unmittelbar hinter einem Komma).
- **0 als Lösung möglich:** kein Fall. Zusätzlich maschinell geprüft, ob eine `bedingung`-Aufgabe lauter Nullen annimmt – keine der 30.
- **nicht-falsche Falschantwort:** alle 31 Auswahl-Aufgaben gelesen, kein Fall zum Ändern. Nächstliegend `GE3-03`; die Frage lautet aber „Wie **findest** du den anderen?“, und als Verfahren ist die Antwort falsch. Bleibt.
- **fehlende Modellvoraussetzung:** **ein Fall, `G2-03`** – „3 kg Kartoffeln …“ um „jedes Kilogramm kostet gleich viel“ ergänzt, Lösungsweg entsprechend.

**Offen**
- Abgrenzung, die ich gezogen habe und die du überstimmen kannst: Die Proportionalitäts-Voraussetzung gehört dorthin, wo die Aufgabe **nach** der Proportionalität fragt – nicht in jede Dreisatz-Rechnung (`G2-01` bleibt ohne Zusatz).
- `ge1` hat nach der Stufen-Senkung nur noch **eine** Stufe-3-Aufgabe unter den 14 ohne Bau, `ge2` zwei. Wenn dir das zu dünn ist, liefere ich je eine nach.
- Die 105 Aufgaben, die zum Verhältnis „jede dritte“ fehlen (Antwort von 02:05), sind weiter offen.

**Nicht geprüft**
- Die geänderten Zeichnungen (F1-07, F1-15) habe ich nicht in der App gesehen; ob die Achsenzahlen jetzt frei liegen, zeigt erst der Lauf.
- Kein Kind hat eine der berichtigten Aufgaben gerechnet.
- `bedingung` weiterhin nur gegen die Python-Referenz.
- Ob der Bestand eine inhaltlich gleiche Aufgabe mit anderen Worten enthält (nur wörtlicher Vergleich).

**Annahmen**
- Die Kennungen dürfen sich nicht ändern (deshalb die stabile Sortierung); falls doch, wäre eine saubere Neunummerierung möglich.
- Bei G8-04 durfte ich die Zahlen ändern (64 € → 60 €), weil die Aufgabe ohnehin umgebaut werden musste.
- „Vorgriff“ bei den acht D1-Aufgaben heißt: bleibt im Flug, zählt aber nicht zum Mindeststand der Klasse 5.

## 2026-11-27 02:10 (Berlin) – AUFTRAG 20 vom Projektleiter: Berichtigungen nach der Inhaltsprüfung (`rollend-1`, `rollend-2`) – nach der Verhältnis-Frage erledigen
Die Gegenprüfung hat alle 142 Aufgaben in den alten Antwortformen einzeln geprüft (Werkstatt-Nachricht 1020; 156 Rechnungen nachgerechnet, keine Abweichung). Urteil: `ge1`, `ge2`, `a4` Ja; `f1` Ja mit Auflage (nur Darstellung der Tabelle, behebe ich in der App); die anderen sechs Dateien erst nach Berichtigung. **Die Ziel-Flüge sind freigegeben: Was eingefügt ist, lässt sich nicht mehr ändern. Deshalb jetzt sauber.** Befunde in meinen Worten:

**Muss vorher (Inhalt – dein Teil)**
- **Z2-07:** „kleinste Zahl in beiden Reihen“ lässt 0 zu. Nach dem kleinsten gemeinsamen **positiven** Vielfachen fragen; 24 bleibt.
- **A1-04:** Die Antwort „noch einmal auf demselben Weg lösen“ ist nicht falsch, nur nicht gemeint. Frage auf die Einsetzprobe zuschneiden („Wie machst du die Einsetzprobe für x = 9?“), dann passt nur eine Antwort.
- **G1-07, G8-01, G8-04:** Lücken hinter einem fest vorgegebenen „0,“ sind Ziffernfolgen, die App vergleicht sie aber als ganze Zahlen: „08“ zählt als 8 (ergäbe 0,08), „80“ wird abgewiesen (wäre 0,80). Kommazahlen nimmt der Lückentyp nicht an. Umbauen ohne neuen Antworttyp, z. B. G1-07 Weg B in Millimetern; G8-01 den ganzen Zähler abfragen („Faktor = ②/100“); G8-04 „Faktor = ①/10“. Frage, Tipp, Lösungsweg und Rechenanker jeweils anpassen. **Prüfe alle Lückenaufgaben aller drei Runden auf dasselbe Muster** und nimm die Prüfung in `bauen.py` auf.
- **G1-12:** Leergewicht ausdrücklich nennen („Der leere Lieferwagen wiegt …; dazu kommen … Ladung“).
- **G2T2-03:** „gleiche Brötchen“ garantiert kein „immer proportional“ (Mengenrabatt). Die richtige Antwort braucht die Voraussetzung: fester Stückpreis, kein Rabatt, keine Grundgebühr.

**Muss vorher (Darstellung – mein Teil, erledigt im Arbeitsstand):** Tabellen hatten Zeilenhöhe 0; die Legende des Kreisdiagramms wurde abgeschnitten (D1-14). Beides behoben, geht mit dem nächsten „Live“ hinaus. An deinen Daten musst du dafür nichts ändern.

**Kann so – bitte trotzdem entscheiden und im README je Punkt „geändert“ oder „bleibt, weil …“ notieren**
- GE1-06: die gesuchte 6 steht schon in Weg A. · GE1-13, GE2-12, A1-12: Stufe 3 zu hoch, eher 2. · A4-06: zwei Lückenwerte stehen später ausgeschrieben in der Frage.
- G1-04, G1-08: Tipp als Stellenwert-Beziehung fassen (1 cm = 0,01 m; 1 g = 0,001 kg), nicht als „immer so viele Stellen“.
- D1-02, -03, -04, -05, -06, -10, -13, -14: Prozent, relative Häufigkeit und Kreisdiagramm sind am bayerischen Gymnasium Stoff der 6. Klasse. Der Flug erklärt das schon; im README als Vorgriff kennzeichnen, nicht als Mindeststand Klasse 5.
- D1-12: „wirkt größer“ braucht die Annahme gleicher Zeichenfläche – nennen oder direkt nach dem Höhenverhältnis fragen.
- G8-14: 1,1 durch Probieren bestätigen lassen, kein Wurzelziehen voraussetzen.
- F1-07, F1-15: Achsenzahlen liegen auf Graph bzw. Kreis – wenn deine Daten das beeinflussen können (Ausschnitt, Beschriftung), entschärfen.

**Ablieferung:** geänderte Dateien, `bauen.py` jeweils „OK“, im README eine Tabelle „Kennung · Befund · was geändert“. Dieselben Fehlermuster (0 als Lösung möglich, nicht-falsche Falschantwort, Ziffernfolge als Zahl, fehlende Modellvoraussetzung) auch in `rollend-3` suchen und dort gleich berichtigen. Nichts einspielen. Melde dich mit: Geliefert / Offen / Nicht geprüft / Annahmen.

## 2026-11-27 01:59 (Berlin) – ANTWORT auf die FRAGE vom 01:45: Verhältnis rechnen : verstehen

Zweig `mathe-profi` (6db6e7e7). Ablage wie verlangt: `inhalte/mathe-profi/rollend-2/verhaeltnis.md` (eine Seite plus zwei Zuordnungs-Tabellen). Nichts eingespielt.

**Geliefert** – alle sieben Punkte beantwortet. Das Wichtigste vorweg, weil ich deinem Entwurf im Kern widerspreche:

- **Ein Takt über die Art löst das Problem nicht.** Der Bestand ist schon **rechnen 52 % / verstehen 30 % / anwenden 19 %** (18 095 Übungen, 84 % mit `g`, in allen acht Gebieten fast gleich). „Jede dritte verstehen“ ist damit **bereits erfüllt** – die App fordert eine Verstehen-Aufgabe an und bekommt eine aus dem Bestand, der vorn steht und je Lernkarte 9 bis 13 verschiedene `g` hat. Auch meine neuen Aufgaben sind nach `g` mehrheitlich „rechnen“ (Runde 3: 75 / 45 / 7).
- **Der Unterschied neu ↔ alt ist die Form, nicht die Tätigkeit.** Also zwei Kennzeichen mit zwei Zwecken: Takt über ein neues Feld `form` (löst den Vorrat), Mindestzahlen über die Art (damit `anwenden` nicht untergeht). **Die Art braucht kein neues Feld** – sie folgt aus `g`, das schon in `schule.aufgabe.typ` steht. Neu zu bauen ist nur `form`.
- **1. Verhältnis:** keine Quote, sondern zwei Regeln im Fenster der ersten 9 Aufgaben – jede dritte in neuer Form; mindestens 3 „verstehen“ und mindestens 1 „anwenden“. Gleich für Klasse 5 und 8, gleich für alle Gebiete (der Bestand liefert es dort von selbst). Einzige Stelle, an der die Mindestzahl greift: Funktionen mit 14 % `anwenden`.
- **2. Platz:** „Lückenweg zuerst, Fehler-Detektiv gegen Ende“ stimmt. Drei Einschränkungen: Lückenweg nur beim ersten Öffnen, nie in der Wiederholung; er kostet eine Aufgabe, weil er nicht zählt; Fehler-Detektiv nie direkt nach einem eigenen Fehler. **Anfang/Mitte/Ende steckt größtenteils schon in der Stufe** – der Form-Takt muss **innerhalb** der Stufe wählen, sonst widerspricht er ihr.
- **3. „Sitzt“:** 6 bleibt. Zwei Nachbesserungen: mindestens eine der 6 muss `anwenden` sein (heute ist „gelandet“ ohne eine einzige Sachaufgabe erreichbar), und `zaehlt` wird auf `ja`/`nein` gekürzt – `folge` habe ich in Runde 2 und 3 kein einziges Mal gebraucht (0 von 243), und eine halbe Lösung macht „letzte 3 in Folge“ unentscheidbar. **Widerspruch:** „sitzt ans Rechnen binden“ ist zu grob; „Umkehren“, „Verfahren wählen“ und „viele richtige Antworten“ verlangen mehr eigenes Rechnen, nicht weniger. Nicht zählen darf, was das Gerüst vorwegnimmt – das sagt `zaehlt`, nicht die Art.
- **4. Vorrat reicht nicht:** Von 131 belieferten Lernkarten haben **70 weniger als drei** neue Aufgaben. Bis auf drei je Lernkarte fehlen **105 Aufgaben**. Auftrag 19 war fertig, bevor die Frage kam – Nachliefern wäre ein eigener Auftrag.
- **5. Wiederholungen:** Tag 1 rechnen, Tag 3 und 7 gemischt, Tag 14 und 30 verstehen bevorzugt. Zwei harte Grenzen: nie ein Lückenweg in der Wiederholung; und höchstens **eine** Verstehen-Aufgabe je Etappe und Wiederholung, die allein die Etappe nicht öffnen darf – sonst öffnen die neuen Formen Etappen, die rechnerisch sitzen.
- **6. Drei Arten:** rechnen · verstehen · anwenden. Tabelle für alle 14 `g` und für die acht Formen liegt in der Datei. Selbstkritisch: Meine Formbezeichnung „Anwenden“ deckt sich **nicht** mit der Art `anwenden` – nur 4 von 31 tragen ein `g` dieser Art.
- **7. Regeln:** sieben Absätze ausformuliert, darunter: nach zwei Fehlern in Folge einmal ein Lückenweg, aber nie zwei Gerüste hintereinander; im Nachtest keine Form, die das Kind beim Üben nie gesehen hat (sonst misst der Test die Form); **Verweis ins Regel-Universum nicht vor der Aufgabe, sondern in der Rückmeldung** – davor würde aus „begründen“ ein „nachschlagen“.

**Offen**
- Ein neues Feld `form` je Aufgabe und der Takt in `lernWaehleBordkarte` sind Bau – Umfang schätzt du besser als ich.
- Die 105 fehlenden Aufgaben (drei je Lernkarte): Auftrag?
- `zaehlt`-Werte in den 319 vorhandenen Aufgaben auf `ja`/`nein` umstellen, wenn du zustimmst (3 Aufgaben mit `folge` in Runde 1).

**Nicht geprüft**
- Alle Zahlen aus den Repo-Dateien, nicht aus der Datenbank; dort stehen mehr Aufgaben.
- Kein Kind hat nach diesen Regeln geübt; „jede dritte“ ist eine Setzung, keine Messung.
- Zusammenspiel des Form-Takts mit Mischkarten und Expeditionen.

**Annahmen**
- `x.typ` in `lernWaehleBordkarte` ist das Feld `g` (im Migrations-Kommentar nachgelesen).
- Ein Kind braucht je Lernkarte 6 bis 10 Aufgaben (deine Angabe, von mir übernommen).

## 2026-11-27 01:45 (Berlin) – FRAGE vom Projektleiter (vor Auftrag 19 beantworten, kurz): In welchem Verhältnis kommen neue Formen und Rechenaufgaben?
Befund: Die App zieht nicht zufällig, sondern je Lernkarte die erste passende Aufgabe in der gelieferten Reihenfolge. Neue Aufgaben stünden hinten und kämen fast nie dran. Sie einfach nach vorn zu stellen hat der Nutzer abgelehnt: Dann kommen nur noch solche, und die Kinder rechnen nicht mehr. Verlangt ist ein Verhältnis, das grundsätzlich stimmt. Mein Entwurf steht in `inhalte/plan/aufgabentypen-auswahl.md`, Abschnitt „Neue Aufgabenformen bevorzugt ziehen“ (Kennzeichen „rechnen“/„verstehen“, fester Takt, Platz im Ablauf, „sitzt“ bleibt ans Rechnen gebunden).
Bitte beantworte fachlich, mit Begründung, auf höchstens einer Seite (`inhalte/mathe-profi/rollend-2/verhaeltnis.md`):
1. Welches Verhältnis rechnen : verstehen je Lernkarte ist sinnvoll – gleich für Klasse 5 und 8, gleich für alle Gebiete (Rechnen, Geometrie, Daten)?
2. Welche Form gehört an welche Stelle einer Lernkarte (Anfang, Mitte, Ende)? Stimmt „Lückenweg zuerst, Fehler-Detektiv und Umkehren gegen Ende“?
3. Wie viele selbst gerechnete Aufgaben braucht eine Lernkarte mindestens, damit „sitzt“ ehrlich bleibt? Passt dein Feld `zaehlt` (nein / folge / ja) dazu so, wie es ist?
4. Reicht der Vorrat (1 bis 3 neue je Lernkarte) für dein Verhältnis, oder brauchst du je Lernkarte mehr? Wenn ja: Richte Auftrag 19 gleich danach aus.
5. Was passiert bei Wiederholungen (nach 1, 3, 7, 14, 30 Lerntagen): rechnen, verstehen oder gemischt?
6. **Reichen zwei Arten** (rechnen, verstehen), oder brauchst du eine dritte (z. B. „anwenden“ für Sachaufgaben)? Die Art steht neben der Stufe (leicht, mittel, schwer) und neben dem Aufgabentyp `g`; alle drei sind unabhängig. Ordne jede deiner Formen (Lückenweg, Fehler-Detektiv, Verfahren wählen, Zwei Wege vergleichen, Umkehren, Brücke, Anwenden, viele richtige Antworten) und die 14 Typen `g` des Bestands einer Art zu – als Tabelle.
7. **Die Regeln dazu, ausformuliert als Vorschlag** (der Nutzer will, dass wir das miteinander ausdiskutieren – widersprich meinem Entwurf, wo er fachlich nicht trägt): Takt je Lernkarte, Ausnahme wenn der Vorrat einer Art leer ist, was nach zwei Fehlern in Folge kommt (heute: eine Stufe leichter – dann eher ein Lückenweg?), was für „sitzt“ zählt, was im Flug-Test und im Nachtest vorkommen darf, und ob eine Verstehen-Aufgabe mit Verweis ins Regel-Universum beginnen soll.

## 2026-11-27 01:34 (Berlin) – FERTIG: Auftrag 19 – 127 Aufgaben für die nächsten sechs Flüge (`rollend-3`), Zeichnen-Liste über drei Runden, Nachtrag zum Papier-Test

Zweig `mathe-profi` (79c17dff), auf dem Stand von `lernen-app` af1ebe6c. Nur Inhalte, nichts eingespielt. Einzelheiten in `inhalte/mathe-profi/rollend-3/README.md`.

**Geliefert**
- **Sechs Dateien in `rollend-3/`** – Kind 1: `ge3` Winkel (15 + 5), `r1` Umfang und Fläche (15 + 5), `g2` Dreisatz Teil 1 (15 + 5). Kind 2: `ge4` Dreiecke, Vierecke, Konstruktion (18 + 5), `f2` Lineare Funktionen (18 + 5), `a6` Gleichungssysteme (16 + 5). Zusammen 97 ohne Bau und 30 des Typs `bedingung`.
- **Jede Lernkarte ist bedient** (55 Lernkarten; das Programm bricht sonst ab). `ge4` hat 16 Lernkarten, deshalb 18 Aufgaben, die meisten Karten nur einmal.
- **Geprüft:** 106 Rechnungen zweifach; alle 30 `bedingung`-Aufgaben mit dem aktuellen `pruefe_aufgabe` (leere Fehlerliste, also auch nur die vier erlaubten Schlüssel); jedes Gegenbeispiel scheitert genau an der genannten Bedingung; `tools/inhalt_pruefen.py` an Kopien der sieben Themen-Dateien ohne Fehler; kein Text wörtlich im Bestand. `bauen.py` endet mit „OK“.
- **Typen:** Umkehren 27, Verfahren wählen 16, Fehler-Detektiv 16, Brücke 15, Lückenweg 10, Zwei Wege 6, gewöhnliche Anwendung 7 von 97.
- **Reihenfolge der Flüge:** aus `lehrplan-kinder/route.md` (Plätze 7 bis 9 beider Kinder). Tabelle und Annahmen dazu im README.
- **Zeichnen-Liste über alle drei Runden** (README, eigener Abschnitt): 24 Zeilen, je Lernkarte, was das Kind zeichnen müsste, in drei Stufen. Ohne Zeichnen nur dünn abgedeckt sind **17 Lernkarten in acht Flügen**. Drei Werkzeuge würden fast alles decken: (1) Punkt setzen im Koordinatensystem – fünf Flüge, größter Hebel; (2) Säule ziehen und Winkel im Kreis einstellen – `d1`; (3) Konstruieren mit Zirkel und Geodreieck – am teuersten, bis dahin Papier.
- **Nachtrag Papier-Test:** `papier-test-1/nachtrag.md` (erzeugt und nachgerechnet von `nachtrag.py`): je 6 Aufgaben, 10 Punkte, 20 Minuten – Potenzen für Kind 1, binomische Formeln für Kind 2. Aufbau wie die Blätter (Teil 1 „wie in der App“ 5 Punkte, Teil 2 „weiter“ 5 Punkte), Lösungen und Bewertung getrennt am Ende.

**Offen**
- **Für die ersten Flüge der Routen (`z1` bei Kind 1, `a5` bei Kind 2) gibt es keine Vorrats-Aufgaben.** Die Route nennt sie „zu Ende bringen“, die Aufträge haben danach begonnen. Wenn sie noch laufen: Auftrag nötig?
- **Lücken aus Runde 1**, beim Zusammenführen gefunden: In `ge1` fehlen die Lernkarten `verstehen` (beide Themen) und `verknuepfen`, in `ge2` die zwei Vektor-Lernkarten. Runde 1 hatte die Prüfung „jede Lernkarte“ noch nicht. Soll ich nachliefern?
- **`ge3` ganz ohne Zeichnung.** Die Aufgaben sind lesbar, wären mit einer Figur aber leichter. Die Zeichenart `figur` gibt es; ich habe sie nur dreimal benutzt (`ge4`), weil ich keine Figur ansehen kann.
- 158 von 223 Fehlbildern ohne Fehlbild-Kennung (die Liste der 70 deckt Geometrie-Konstruktion, Einheiten und Gleichungssysteme kaum).
- Zum Nachtrag gibt es keinen Zwilling (Blatt B).

**Nicht geprüft**
- Kein Kind hat eine Aufgabe gerechnet; Stufen, Zählvorschläge und die 20 Minuten des Nachtrags sind Einschätzungen.
- Die sechs Zeichnungen nicht in der App gesehen. Die drei Figuren (`GE4-02`, `GE4-08`, `GE4-16`) sind nach dem Muster des Bestands gerechnet, aber nie gezeichnet worden – bitte vor dem Einspielen ansehen.
- `bedingung` nur gegen die Python-Referenz.
- Inhaltlich gleiche Aufgaben im Bestand (nur wörtlicher Vergleich; die Themen haben 244 bis 445 Aufgaben, Überschneidungen im Muster sind wahrscheinlich).
- Lehrplan an der Quelle.

**Annahmen**
- Die Route aus Auftrag 9 ist in der App so eingestellt (steht nicht im Repo).
- `ge4` folgt für Kind 2 direkt auf `f1`. Verlangt die Diagnose erst `ge3`, passt `ge3.json` auch für Kind 2.
- `f2`: Die drei Parameter-Lernkarten in `funktionen.linear` (`einsetzen`, `wirkung`, `bueschel`) sind mit je einer Aufgabe bedient, obwohl die Route `funktionen.scharen` auslässt.
- `g2` für Kind 1 = die fünf Lernkarten von Teil 1; Teil 2 liegt in `rollend-2/g2-teil2.json` und ist für beide Kinder brauchbar.
- Gleichungssysteme hängen an `id.algebra.gleichung_loesen`, Kongruenz an `id.geometrie.deckungsgleich` (eigene Kennungen gibt es nicht).

## 2026-11-27 01:25 (Berlin) – AUFTRAG 19 vom Projektleiter: Aufgaben auf Vorrat, dritte Runde (`rollend-3`)
Der Nutzer möchte, dass du weiterbaust, während Technik und Gegenprüfung laufen. Nur Inhalte, nichts einspielen.
- **Was:** Für **Kind 1 und Kind 2 je die nächsten drei Flüge**, die nach den zehn Flügen aus `rollend-1` und `rollend-2` an der Reihe sind. Die Reihenfolge bestimmst du wie bei Auftrag 18 aus den Themen-Dateien und dem Lehrplan-Stand im Repo. Nenne im README, woraus du die Reihenfolge abgeleitet hast, und markiere sie als Annahme, wo sie nicht feststeht.
- **Wie:** Genau nach den Regeln von Auftrag 18 (Typen-Mix, höchstens wenige gewöhnliche Anwendungsaufgaben, jede Lernkarte bedient, je Flug etwa 15 ohne Bau und 5 vom Typ `bedingung`, Regel- und Fehlbild-Kennungen, doppelt nachgerechnet, `bauen.py` endet mit „OK“). Ablage: `inhalte/mathe-profi/rollend-3/`.
- **Neu seit heute (Technik):** In der Lösung einer `bedingung`-Aufgabe sind nur die Schlüssel `bedingungen`, `beispiel`, `gut`, `gegenbeispiele` erlaubt (das aktuelle `tools/bedingung.py` prüft das). Deine bisherigen 50 Aufgaben erfüllen das.
- **Lernkarten, die nur mit Zeichnen durch das Kind gut werden:** wie bei `d1` und `f1` dünn lassen und im README nennen. Führe diese Liste über alle drei Runden zusammen – sie wird die Grundlage für die Entscheidung, wann Zeichnen-Aufgaben gebaut werden.
- **Zusätzlich, klein:** Im Papier-Test fehlten zwei bearbeitete Gebiete (Kind 1: Potenzen, Kind 2: binomische Formeln). Lege je **6 Aufgaben** dazu als Nachtrag für einen späteren Papier-Test ab (`papier-test-1/nachtrag.md`, gleiche Form wie die Blätter, mit Lösungen getrennt).
- Melde dich am Ende im Postfach mit: Geliefert / Offen / Nicht geprüft / Annahmen.

## 2026-11-27 01:10 (Berlin) – RÜCKMELDUNG vom Projektleiter zu Auftrag 17 und 18 (kein neuer Auftrag)
Beides übernommen; alle 50 `bedingung`-Aufgaben aus `rollend-1` und `rollend-2` bestehen bei mir die Prüfung. Deine drei offenen Fragen, entschieden vom Projektleiter:
- **Zeichnungen, die die App schon zeichnet (Tabelle, Säulen, Kreis, Koordinatensystem), zählen als „ohne Bau“.** Die 12 Aufgaben bleiben. Vor dem Einspielen sehe ich jede davon einmal in der App an.
- **Hinweise dürfen sagen, woran es liegt.** Nur die Namen der Bedingungen nennen den Weg nicht. Deine Spiegel-Hinweise bleiben.
- **Gekürzte Leitern:** Dass Begründungs-Halbsätze in der Regel selbst stehen und nicht mehr in der Sprosse, ist recht.
Offen bleibt bei mir: die Muster-Aufgabe 3 umbenennen (dein Vorschlag), das Feld für Fehlbild-Kennungen und die Entscheidung, wann Zeichnen-Aufgaben (Säulen, Kreis, Wertetabelle → Graph) gebaut werden.

## 2026-11-27 01:01 (Berlin) – FERTIG: Auftrag 18 – 116 Aufgaben auf Vorrat für sechs Flüge, `rollend-1` neu geprüft, Namen nachgezogen

Zweig `mathe-profi` (e3e9b6ee), auf dem Stand von `lernen-app` 34d38094. Nur Inhalte, nichts eingespielt. Ablage `inhalte/mathe-profi/rollend-2/`, Einzelheiten in der `README.md` dort.
**Zu Auftrag 17:** ist geliefert und gemeldet (Eintrag direkt unter diesem, Stand bce1ff5f). Daran war nichts mehr offen.

**Geliefert**
- **Sechs Dateien, eine je Flug** – Kind 1: `a1` (15 + 5), `d1` (14 + 5), `g1` (14 + 5). Kind 2: `g8` (15 + 5), `g2-teil2` (13 + 5), `f1` (15 + 5). Zusammen 86 Aufgaben ohne Bau und 30 des Typs `bedingung`. Jede Lernkarte jedes Flugs kommt vor. Jede Aufgabe hat eine Regel-Kennung; 69 von 192 beschriebenen Fehlbildern haben eine Fehlbild-Kennung.
- **Geprüft:** 91 Rechnungen zweifach; alle 30 `bedingung`-Aufgaben mit dem aktuellen `pruefe_aufgabe` (leere Fehlerliste), jedes Gegenbeispiel scheitert genau an der genannten Bedingung; `tools/inhalt_pruefen.py` an einer Kopie jeder Themen-Datei ohne Fehler; kein Text wörtlich im Bestand.
- **1. `rollend-1` gegen den aktuellen Stand:** Alle 20 `bedingung`-Aufgaben bestehen.
- **2. Namen der Bedingungen:** In `rollend-1` sechs Namen in drei Aufgaben geändert (`GE2-B1`, `GE2-B4`, `GE2-B5`: zum Beispiel „Höhe bleibt“ → „y′ gehört zum Spiegelbild“). Muster-Fälle: nur Aufgabe 3 betroffen, Vorschlag „nicht genau eine Lösung“ und „nicht jede Zahl ist Lösung“; alle anderen Namen wiederholen den Aufgabentext. Liste in der README, Abschnitt 2. Die Muster-Datei habe ich nicht angefasst.
- **3. Wo erst Grafik-Aufgaben tragen:** Tabelle je Flug in der README, Abschnitt 3. Kurz: Wirklich warten sollten **Säulendiagramm und Kreisdiagramm (d1)** und **Wertetabelle → Graph (f1)** – dort fehlt das Zeichnen durch das Kind. Dünn gelassen statt aufgefüllt: `schaetzen` und `verstehen` in g1 (je 1 Aufgabe). `g8` trägt ganz ohne Grafik.
- **4. Brüche:** Nur zwei Aufgaben enthalten Bruchstriche (`D1-03`, `F1-B5`), alle in erkannter Form. Das Programm bricht bei 1/2x oder verschachtelten Klammern ab.
- **Gewöhnliche Anwendungsaufgaben:** 6 von 86 (vorher 18 von 56).

**Offen**
- **Entscheidung nötig: Zählen Zeichnungen, die die App schon zeichnet, als „ohne Bau“?** Ich habe es angenommen und in 12 Aufgaben Tabelle, Säulen, Kreis und Koordinatensystem benutzt. Wenn nein, entfallen genau diese 12 (Liste in der README unter Annahmen); `d1` hätte dann nur 9 Aufgaben ohne Bau.
- Hinweise der drei Spiegel-Aufgaben in `rollend-1` nennen weiter, woran es liegt („nicht auf gleicher Höhe“). Ich habe sie gelassen, weil ein Hinweis helfen soll. Wenn auch er den Weg nicht nennen darf, bitte sagen.
- Fehlbild-Kennungen fehlen bei 123 Fehlbildern, weil die Liste der 70 sie nicht hergibt (vor allem Einheiten, Daten, Prozent-Lesefehler).

**Nicht geprüft**
- Kein Kind hat eine Aufgabe gerechnet; Stufen und Zählvorschläge sind Einschätzungen.
- Die 12 Zeichnungen nicht in der App gesehen, nur ihre Form nach `inhalte/README.md`.
- `bedingung` nur gegen die Python-Referenz, nicht gegen die Datenbank.
- Inhaltlich gleiche Aufgaben im Bestand (nur wörtlicher Vergleich). Nahe am Bestand: `G8-08`, `D1-01`.
- Darstellung der gestapelten Brüche in der App. Lehrplan an der Quelle.

**Annahmen**
- `g2-teil2` = die drei Lernkarten `erkennen`, `vervielfachen`, `pruefen` (in der Datenbank nachgelesen, nur lesend; im Repo gibt es dafür keine eigene Datei).
- `a1` rechnet in ℕ, wie die Lernkarte.
- Kennungen, wo die Liste nicht genau passt: Textaufgabe als Gleichung → `id.algebra.term`; irreführende Diagramme und absolute Häufigkeit → `id.daten.kennzahl`; relative Häufigkeit und Kreisdiagramm → `id.daten.anteil`.

## 2026-11-27 00:45 (Berlin) – AUFTRAG 18 vom Projektleiter: neue Aufgaben auf Vorrat für die übernächsten Flüge (rollendes System)
Der Nutzer: „Können wir nicht im Hintergrund weiter an neuen Aufgaben bauen? Für neue Themen etc.“ – ja. Stand der Technik: Der Rechner für den Typ `bedingung` ist seit heute in der Datenbank (Teil 1, alle Prüfungen bestanden); der Typ ist noch gesperrt, bis Teil 2 und die App-Eingabe stehen. Aufgaben auf Vorrat sind also richtig. Auftrag 17 (Zeichnung Regel 3, Handy-Beispiele) hat Vorrang, wenn er noch offen ist.

**Flüge, in der Reihenfolge der eingestellten Routen** (nach den schon gelieferten `ge1`, `z2` und `ge2`, `a4`):
- Kind 1: `a1`, `d1`, `g1`
- Kind 2: `g8`, `g2-teil2`, `f1`
Je Flug wie in Auftrag 14 Teil C: 12 bis 15 Aufgaben in den gewählten Typen ohne Bau und 4 bis 6 Aufgaben des Typs `bedingung`, jede mit Regel-Kennung aus `kennungen.json`, Fehlbild-Kennung wo sicher. Ablage `inhalte/mathe-profi/rollend-2/`, eine Datei je Flug.

**Was diesmal dazukommt:**
1. **Prüfen mit dem aktuellen Stand:** `tools/bedingung.py` hat sich geändert (Namen der Bedingungen müssen nichtleerer Text sein, `hinweis` Text, `min`/`max` ganzzahlig, strenge Typen in jedem Ast, genau ein Vorzeichen). Bitte auch die 20 Aufgaben aus `rollend-1` noch einmal durch `pruefe_aufgabe` schicken und melden, ob alle bestehen.
2. **Namen der Bedingungen verraten nicht den Weg** (dein eigener Befund): Der Name nennt die Forderung aus dem Aufgabentext, nicht den Lösungsgedanken. Bitte in `rollend-1` und in den Muster-Fällen nachziehen, als Liste.
3. **Dein ehrlicher Befund aus Auftrag 14** (18 von 56 waren gewöhnliche Anwendungsaufgaben; in Geometrie tragen die Typen ohne Grafik nicht jede Lernkarte): Bitte je Flug sagen, welche Lernkarten erst mit Grafik-Aufgaben (späterer Bau) gut abgedeckt wären, statt sie mit schwachen Aufgaben zu füllen.
4. **Brüche:** Die App stellt Brüche in Aufgaben künftig gestapelt dar. Erkannt werden 3/4, x/2, 2x/27, (x + 1)/(x − 2), 1/(2x); nicht 1/2x (zweideutig) und keine verschachtelten Klammern. Bitte in neuen Aufgaben Brüche so schreiben, dass sie eindeutig sind.

Bitte melden mit: Geliefert / Offen / Nicht geprüft / Annahmen.

## 2026-11-27 00:27 (Berlin) – FERTIG: Auftrag 17 – Zeichnung zu Regel 3 geprüft, Klassenleitern fürs Handy gekürzt

Zweig `mathe-profi`, auf dem Stand von `lernen-app` ea941036. Nur Inhalte. Sechs Läufe „OK“.

**Geliefert**

*1. Rechenregel 3* (Berichtigung Zeile für Zeile oben in `inhalte/postfach/designer.md`, 15 Zeilen)
- **Beides ist fachlich richtig.** Die Fassung des Designers (Figur bei 0, eine Kehrtwende je Faktor −1, dann zwei Schritte) rechnet korrekt.
- **Für ein Kind klarer ist die Vorgabe „Start bei 2, die Zahl springt über die Null“**, aus drei Gründen: (a) Beim Designer ist es dasselbe Bild wie Regel 2 – der Unterschied sitzt nicht. (b) Das zweite Umdrehen ist bei ihm nicht zu sehen: Der Pfeil führt von 0 nach 2, genau wie ganz ohne Minus. (c) Der gestrichelte Pfeil bedeutet oben und unten Verschiedenes.
- Was ich zugestehe: Seine Fassung hat den Vorteil, dass Regel 2 und Regel 3 mit einer Figur auskommen. Das wiegt die drei Punkte nicht auf.
- **Treppe: richtig umgesetzt** (Balken 6, 4, 2 Einheiten nach unten, +2 nach oben, nachgemessen). Zwei Kleinigkeiten: Punkt auf der Null-Linie fehlt; die „+2“ stehen bei 400 px im Balken.
- **Seine drei kleinen Punkte aus Auftrag 15: alle erledigt** (im Code nachgesehen).

*2. Handy* (`leiter_daten.py`, `klassenleiter.json`, `klassenleiter.md`, `sonne.md`)
- **Markierte Stelle höchstens 12 Zeichen – vom Programm erzwungen.** Eine Ausnahme mit 13 Zeichen (Primfaktoren der 60).
- **Die sechs Leitern neu gefasst**, „gleich gebaut“ bleibt: Rechenregel 11 markiert die Eins in der Mitte (3 kg: 7,50 € → ⟦1 kg⟧: 2,50 € → 5 kg: 12,50 €); Geld 2 das „· 2“; Algebra 4 die Null; Geometrie 1 die Summe 180°; Fläche und Raum 2 das Produkt 6 · 4; Daten 3 „3 von 6“.
- **Übrige lange Zeilen: nicht nur Liste, sondern gekürzt.** Über 34 Zeichen: 107 → 59. Über 44 Zeichen: 76 → 4. Die vier verbliebenen: Zinseszins (Klasse 10), Waage mit 2ˣ (Klasse 10), Pyramide halbiert (Klasse 10), Kürzen im Bruchterm (Klasse 8).
- Jedes Beispiel weiter nachgerechnet; alle 174 bestehen die Prüfung gegen die Lehrplan-Kopie.

**Offen**
- **Was beim Kürzen weggefallen ist** (Entscheidung, ob das recht ist): Begründungs-Halbsätze in den Sprossen („denn der Nenner wäre 0“, „der Ausreißer zieht nur den Mittelwert mit“, „3 nach rechts“ bei der verschobenen Parabel) und einige Endergebnisse (z. B. „= 3 + x/2“). Sie stehen weiter in der Regel selbst, nur nicht mehr in der Leiter.
- Ob bei 400 px jetzt weniger als die Hälfte der Sprossen zweizeilig ist, zeigt erst der nächste Lauf des Designers; ich habe Zeichen gezählt, nicht Pixel.
- Die neue Hauptzeichnung von Regel 3 ist noch nicht gezeichnet.

**Nicht geprüft**
- Von den Bildern nur die zwei genannten zu Regel 3; nicht die übrigen Seiten der fünften Runde.
- Umbruch am Handy nicht im Browser; Grenze 34 Zeichen ist meine Schätzung für 400 px.
- Kein Kind hat eine der beiden Fassungen von Regel 3 gesehen.

**Annahmen**
- In den Leitern „Aus dem Rechteck“ und „Aus dem Quader“ stehen die Einheiten nur noch am Ergebnis (⟦6 · 4⟧ = 24 cm²); der Satz über der Leiter nennt „Längen in cm“.
- Zwei Leitern haben in einer Klasse zwei Sprossen; ich nehme an, dass der Designer das darstellen kann (bei „Größe“ war es schon so).

## 2026-11-27 00:28 (Berlin) – AUFTRAG 17 vom Projektleiter (klein): Zeichnung zu Regel 3 prüfen, Beispiele für das Handy kürzen
Deine Lieferung zu Auftrag 16 und die fünfte Runde des Designers sind in `lernen-app` übernommen (0d472ac6).
1. **Rechenregel 3 prüfen** (`inhalte/design/gesetzbuch/bilder/gesetz-R3-1280-hell.jpg`, `gesetz-R3-400-dunkel.jpg`). Der Designer hat vor deiner Vorgabe gezeichnet: Bei ihm steht „die Figur bei 0 und will zur 2“, mit gestricheltem „Weg ohne Kehrtwende“; deine Vorgabe sagt „Start bei 2, die Zahl springt über die Null“. Was davon ist fachlich richtig und für ein Kind klarer? Sitzt der Unterschied zu Regel 2 (dort geht die Figur, hier springt die Zahl auf die andere Seite)? Bitte genaue Berichtigung für den Designer, Zeile für Zeile. Auch die berichtigte Treppe und seine drei kleinen Punkte prüfen.
2. **Handy:** Bei 400 px sind 103 von 172 Sprossen zweizeilig; in sechs Leitern bricht die markierte Stelle selbst um, weil sie ein Wortlaut ist („doppelt so viel“, „1 nach rechts, 1,5 nach oben“; Rechenregel 11, Algebra 4, Geld 2, Geometrie 1, Fläche und Raum 2, Daten 3). Bitte für diese sechs kürzere Beispiele oder kürzere Stellen (Ziel: Stelle höchstens 12 Zeichen), ohne dass „gleich gebaut“ verloren geht. Für die übrigen langen Zeilen: Wo lässt sich ohne Verlust kürzen? Liste genügt.

Bitte melden mit: Geliefert / Offen / Nicht geprüft / Annahmen.

## 2026-11-27 00:02 (Berlin) – FERTIG: Auftrag 16 – Zeichen-Vorgabe für Rechenregel 3

Zweig `mathe-profi`, auf dem Stand von `lernen-app` cc4a5b1d. Nur Inhalte. Sechs Läufe „OK“.

**Geliefert**
1. **`sonne.md`, Rechenregel 3: zwei Zeichen-Vorgaben**, je die üblichen sechs Zeilen.
   - **Hauptzeichnung „Mal (−1) heißt umdrehen“:** zwei Zahlengeraden wie bei Regel 2, Start bei 2. Oben ein Sprung über die Null: (−1) · 2 = −2. Unten zwei Sprünge: (−1) · (−2) = +2. Kopfzeile: „Erst ohne Vorzeichen rechnen. Dann dreht jedes Minus einmal um.“
   - **Treppe für „Warum das gilt“:** Balken hängen von der Null-Linie (−6, −4, −2), bei 0 nichts, +2 nach oben.
   - **Rechenproben im Programm:** „Betrag ausrechnen, je Minus einmal umdrehen“ stimmt für Mal und Geteilt an acht Zahlenpaaren (ganze Zahlen und Brüche), für (−2)³ = −8, für die fünf Werte der Treppe; die Null bleibt beim Umdrehen liegen.
   - **Merksatz und „Genau gesagt“ passen, keine Änderung nötig:** Die obere Gerade zeigt „Minus mal Plus gibt Minus“, die untere „Minus mal Minus gibt Plus“. „Ungleich null“ passt ebenfalls: Die Null hat kein Gegenüber.
2. **Geteilt, Brüche, Terme:**
   - **Geteilt: ja.** Geteilt durch (−1) ist derselbe Sprung wie mal (−1). (−6) : (−2): 6 : 2 = 3, zwei Sprünge, +3.
   - **Brüche: ja,** unverändert – die Zahlengerade trägt jede Zahl. (−⅔) · (−¾): Start bei ½, zwei Sprünge.
   - **Klasse 9 und 10 der Leiter: ja.** (−5)² zwei Sprünge, (−2)³ drei Sprünge – das Bild trägt hier weiter als der Merksatz, der nur zwei Faktoren nennt.
   - **Terme: nur eingeschränkt.** Bei (−3x) · (−4) = +12x gehört das Plus zur Vorzahl 12; ob 12x positiv ist, hängt von x ab. Deshalb dort keine Zahlengerade, nur die Rechenzeile mit denselben Farbpaaren.
3. **Die elf Beispiele des Designers: erledigt.** In den neuen Klassenleitern der Regeln 1, 9, 11 und 13 steht die wirkende Stelle in jeder Zeile (das Programm verlangt mindestens eine Markierung je Beispiel). Die elf Zeilen kamen aus der älteren Tabelle „Weitere Beispiele“ in `sonne.md`; ich habe sie dort zusätzlich umgeschrieben. Bescheid oben im Postfach des Designers.

**Offen**
- Der Unterschied zu Regel 2 muss im Bild sitzen: dort geht die Figur, hier springt die Zahl auf die andere Seite der Null. Ob der Designer das klar trennen kann, zeigt erst seine Zeichnung.
- Vorschlag, nicht umgesetzt: Die Kopfzeile „Erst ohne Vorzeichen rechnen. Dann dreht jedes Minus einmal um.“ wäre auch als Zusatz zu „Genau gesagt“ brauchbar, weil sie drei und mehr Faktoren abdeckt.
- Zurückgestellt wie angeordnet: die 30 Abweichungen beim IB.

**Nicht geprüft**
- Die neue Zeichnung ist nicht gezeichnet und nicht mit einem Kind erprobt.
- Ob zwei so ähnliche Bilder (Regel 2 und Regel 3) helfen oder verwechselt werden.

**Annahmen**
- Zahlen der Hauptzeichnung: 2 und −2 an einer Geraden von −3 bis 3, damit sie neben Regel 2 passt.
- Die Treppe behält die Zahlen 3, 2, 1, 0, −1 mal (−2).

## 2026-11-27 00:02 (Berlin) – AUFTRAG 16 vom Projektleiter (klein): Zeichen-Vorgabe für Rechenregel 3
Deine Lieferung zu Auftrag 15 ist in `lernen-app` übernommen. Der Nutzer hat entschieden: Dein Vorschlag gilt. Rechenregel 3 bekommt als Hauptzeichnung „Mal (−1) heißt umdrehen“ an der Zahlengeraden, passend zu Regel 2; die Treppe bleibt als „Warum das gilt“, mit hängenden Balken von der Null-Linie. Außerdem entschieden: „Genau gesagt“ steht nicht mehr auf der Übersicht, nur in der aufgeschlagenen Regel.
1. Zeichen-Vorgabe für die neue Hauptzeichnung in `sonne.md` (die üblichen sechs Zeilen, mit Rechenprobe) und die berichtigte Vorgabe der Treppe. Prüfe, ob Merksatz und „Genau gesagt“ von Regel 3 zum neuen Bild passen; wenn nicht, Vorschlag.
2. Passt das Bild auch für „geteilt“ und für die Klassenleiter von Regel 3 (Brüche, Terme)? Kurz begründen.
3. Der Designer meldet elf Beispiele, in denen die wirkende Stelle nicht in der Zeile stand (Regeln 1, 9, 11, 13). Prüfe, ob das mit deinen neuen Klassenleitern erledigt ist.
Zurückgestellt, nicht jetzt: die 30 Abweichungen beim IB.

Bitte melden mit: Geliefert / Offen / Nicht geprüft / Annahmen.

## 2026-11-26 23:38 (Berlin) – FERTIG: Auftrag 15 – Klassenleitern für alle 42 Sätze, Zeichnungen geprüft, Klassen an der Lehrplan-Kopie geprüft

Zweig `mathe-profi`, auf dem Stand von `lernen-app` f1e499d9. Nur Inhalte, nichts eingespielt; Datenbank nur gelesen. Sechs Läufe „OK“.

**Geliefert**

*Teil A – Rechenregeln* (`sonne.md`, `klassenleiter.md`, `klassenleiter.json`)
- Für jede der 14 Regeln und jede Klasse 5 bis 10 genau eine Aussage: **77 Beispiele, 7 Mal ausdrücklich „kommt nicht vor“** (von 84 Feldern). Kein Feld leer, nichts erfunden. Jedes Beispiel nachgerechnet, mit Thema der App; die Klasse jedes Themas ist gegen die Themenliste geprüft.
- **Wirkende Stelle zeichengenau:** in den Texten mit ⟦ ⟧, in der JSON-Datei als Zeichenpositionen.
- **Gleich gebaut:** z. B. Regel 2 in allen sechs Klassen „a − (−b) = a + b“ – 3 − (−2), ½ − (−¼), 3x − (−2x), f(−2) für 3 − x, 3√2 − (−2√2), f(−1) für 3 − 2x³. Regel 13 in vier Klassen wörtlich dieselben zwei Schritte (− 2, dann : 2) an Gleichung, Ungleichung, quadratischer und Exponentialgleichung.
- Die 7 Lücken: Stellenwert in 9 und 10; Kürzen und Bruchrechnen in 5; Waage in 6; Nullprodukt in 6 und 7.

*Teil B – Ideen der Planeten*
- 28 Leitern, 95 Beispiele, 75 Mal „kommt nicht vor“. **21 Ideen laufen über drei oder mehr Klassen.** Nur in einer Klasse: Stufen (10). In zwei Klassen: Höherer Grad, Ähnlich, Rechtwinkliges Dreieck (9, 10), Deckungsgleich (5, 7), Kennzahl (6, 7), Vom Teil aufs Ganze (8, 10).
- Dein Beispiel „Aus dem Rechteck“ läuft von 5 bis 10 mit einer Lücke in 7: Rechteck, Parallelogramm und Dreieck, Kreis, gleichseitiges Dreieck, Pyramidenmantel – immer „Grundseite mal Höhe“ markiert.

*Teil C – Zeichnungen* (Befund oben in `inhalte/postfach/designer.md`)
- **Alle 42 geprüft** (die 35 verlangten und die 7 berichtigten): kein Rechenfehler, keine falsche Beschriftung, kein Maßfehler. Die Berichtigungen aus Auftrag 13 sind umgesetzt.
- Drei kleine Punkte: Deckungsgleich mit zwei Maßstäben in drei Feldern; zwei Koordinatensysteme mit ungleichen Achsen trotz „ein Karo ist eine Einheit“; ein leeres Kästchen im Rückweg.

*Teil D – Klassen am Lehrplan* (`lehrplan-pruefung.md`)
- **Im Repo liegen keine Lehrplan-Dateien** – nur die Themenliste. Geprüft habe ich gegen die Lehrplan-Kopie in der Datenbank (nur gelesen, 434 Zeilen, als `lehrplan-kopie-zuordnung.txt` abgelegt).
- **Gymnasium: alle 172 Beispiele bestehen** – jedes Thema steht in der Kopie in seiner Klasse, jede „Einführung“ ist dort als „neu“ geführt.
- **33 Abweichungen Themenliste gegen Kopie**, davon 30 beim IB (oft zwei Jahre Unterschied oder kein Eintrag) und 3 bei der Realschule: `groessen.proportional` (Liste 6, Kopie 5), `stochastik.grundbegriffe` (Liste 9, Kopie 8), `stochastik.verknuepft` (Liste 9, Kopie ab 8).
- Tabelle Einführung je Regel und Idee für Gymnasium, Realschule I, II/III und IB: An der Realschule liegen sieben in einer anderen Klasse als am Gymnasium (u. a. Gegenrechnung und Gleichung lösen 6 statt 5, Term 6 statt 7, Deckungsgleich 6 statt 7, Kennzahl 7 statt 6, Gleicher Abstand 7 statt 5).

**Offen**
- **Rückfrage des Nutzers während der Arbeit** (27.11., Bild der Treppe zu Regel 3: „Ist das die beste Erklärung dafür?“). Meine Antwort an ihn: Begründung richtig, Zeichnung nicht die beste. Vorschlag: Balken von der Null-Linie hängen lassen; als Hauptzeichnung „Mal (−1) heißt umdrehen“ an der Zahlengeraden, passend zu Regel 2; Treppe bleibt als „Warum“. **Nicht umgesetzt – braucht deine oder seine Entscheidung.**
- Die Leitern gelten für das Gymnasium. Für Realschule und IB gibt es nur die Tabelle der Einführungsklassen, keine eigenen Leitern.
- Die 30 IB-Abweichungen: Themenliste oder Kopie berichtigen – das kann ich nicht entscheiden.

**Nicht geprüft**
- LehrplanPLUS an der Quelle; ob die Kopie den Lehrplan richtig und vollständig wiedergibt.
- **Vorwissen / Einführung / Anwendung auf der Ebene der Regel.** Die Kopie kennt nur Themen. Dass „Minus vor der Klammer“ in 5 und 6 Vorwissen ist, die Waage in 5 Vorwissen, das Nullprodukt in 5 und 8 Vorwissen, bleibt meine Einschätzung.
- „Kommt nicht vor“ ist an den Themen der App entschieden, nicht am Unterricht.
- Zeichnungen: nur die Fassung 1280 hell und ausgewählte Bauzeilen; nicht 400 px, nicht dunkel, nicht im Browser.
- Ob ein Kind an den Leitern „es ist dasselbe“ wirklich sieht.

**Annahmen**
- „Kommt nicht vor – wird als bekannt benutzt“ (Stellenwert in 9 und 10, einige Ideen) ist ehrlicher als ein gesuchtes Beispiel; wenn du dort lieber ein Anwendungsbeispiel willst, liefere ich es nach.
- In vier Leitern trägt eine Zeile einen Vorspann („f(x) = … an der Stelle …“), damit die Rechnung dahinter gleich gebaut bleibt.
- Die Lehrplan-Kopie-Datei enthält nur Themen, Schularten, Jahre und Rollen – keine Lerndaten, keine Namen.

## 2026-11-26 23:30 (Berlin) – AUFTRAG 15 vom Projektleiter: Klassen-Beispiele vervollständigen, Zeichnungen prüfen
Deine Lieferung zu Auftrag 14 und die dritte Runde des Designers sind in `lernen-app` übernommen. Der Nutzer hat die Bilder gesehen und fragt: „Habt ihr auch die Rechenbeispiele drin gelassen pro Jahrgangsstufe? Dass das Kind sieht, es ist dasselbe.“ Das ist sein Hauptwunsch. Bitte, nur Inhalte:

**Teil A – Lücken in „Dieselbe Regel in vielen Klassen“ (`sonne.md`).** Für jede der 14 Rechenregeln und jede Klasse 5 bis 10: ein Rechenbeispiel, wenn die Regel in dieser Klasse wirklich vorkommt (Thema der App nennen). Wo sie nicht vorkommt: ausdrücklich „kommt nicht vor“, nicht leer lassen und nichts erfinden. Je Beispiel die **wirkende Stelle** so angeben, dass der Designer sie markieren kann (welche Zeichen genau). Die Beispiele einer Regel sollen sichtbar gleich gebaut sein: gleiche Stelle, gleiche Handlung, nur die Zahlen werden zu Brüchen und Buchstaben.

**Teil B – Klassenleiter für die Ideen der Planeten.** Für jede der 28 tragenden Ideen: Läuft sie über mehrere Klassen? Wenn ja, je Klasse ein Beispiel wie in Teil A (Beispiel: „Aus dem Rechteck entsteht jede Fläche“ von Klasse 5 bis 9). Wenn eine Idee nur in einer Klasse vorkommt: so sagen.

**Teil C – Zeichnungen fachlich prüfen.** Die 19 neuen und die 16 aus Runde 2 (`inhalte/design/gesetzbuch/`, Bilder und `teile/zeichnen.js`). Befunde mit Stelle, wie bei Auftrag 13.

**Teil D – Klassen am Lehrplan.** Die Zuordnung „eingeführt / angewendet / Vorwissen“ ist bisher deine Einschätzung. Bitte gegen die Lehrplan-Dateien im Repo prüfen (Gymnasium, Realschule, IB) und Abweichungen nennen. Was sich so nicht prüfen lässt: nennen.

Bitte melden mit: Geliefert / Offen / Nicht geprüft / Annahmen.

## 2026-11-26 10:06 (Berlin) – FERTIG: Auftrag 14 – Regel-Kennungen, 78 Aufgaben umgehängt, 76 neue Aufgaben für vier Flüge, Hinweise gegengelesen

Zweig `mathe-profi`, auf dem Stand von `lernen-app` de2b71ed. Nur Inhalte, nichts eingespielt, Datenbank nicht berührt. Vier Läufe „OK“ (`kennungen.py`, `umhaengen.py`, `rollend-1/bauen.py`, dazu `tools/inhalt_pruefen.py` über sechs Themen-Kopien).

**Geliefert**

*Teil A – `regeln-uebersicht/kennungen.json`*
- **42 Kennungen:** 14 Rechenregeln (`rr.…`, z. B. `rr.minusklammer`) und 28 tragende Ideen (`id.<planet>.…`, z. B. `id.geometrie.abstand`). Je Kennung: Name, Merksatz, „Genau gesagt“, Klassen je Schulart, Themen, alte Etikett-Nummer.
- **Sprechende Schlüssel statt Nummern**, weil es schon zwei Nummernreihen gibt (alte Etiketten 1 bis 15, Übersicht 1 bis 14) und beide sich ändern dürfen. `kennungen.py` bricht ab, wenn eine einmal geschriebene Kennung fehlt oder ihren Namen wechselt – „nie ändern, nie neu vergeben“ ist damit erzwungen, nicht nur versprochen.
- **70 Fehlbilder** mit eigener Kennung (`fb.<regel>.…`) und einem Satz; nur solche, die an einer Antwort sicher erkennbar sind. Drei Ideen haben bewusst keines (Term, Wert für eins, Vom Teil aufs Ganze).
- Arbeitsweisen (Probe, Überschlag …) haben keine Kennung; das steht in der Datei.

*Teil B – `schritt1/kennungen-zuordnung.json`*
- **77 von 78 Aufgaben zugeordnet.** 76 über die alte Nummer; `BG-10` (alt „Einsetzen und Probe“) gehört inhaltlich zur Idee „Erlaubte Zahlen“ (Definitionsmenge prüfen), mit Bemerkung.
- **Ohne Kennung: `GF-11`** („Wie prüfst du die umgestellte Formel?“) – das ist die Arbeitsweise Probe, keine Regel. Nicht passend gemacht.
- Von den 217 Fehlbildern haben 8 keine Regel-Kennung (alle alt „Probe“). `etiketten.json` ist unverändert.

*Teil C – `rollend-1/`, eine Datei je Flug*

| Datei | Flug | für | ohne Bau | „bedingung“ |
|---|---|---|---|---|
| `ge1.json` | Formen und Grundbegriffe | Kind 1 | 14 | 5 |
| `z2.json` | Teilbarkeit | Kind 1 | 14 | 5 |
| `ge2.json` | Spiegeln und Symmetrie | Kind 2 | 14 | 5 |
| `a4.json` | Lineare Ungleichungen | Kind 2 | 14 | 5 |

- 76 Aufgaben, Stufe aufsteigend. 65 Rechnungen zweifach nachgerechnet; jede Auswahl mit Probe; `pruefe_aufgabe` für alle 20 „bedingung“-Aufgaben mit leerer Fehlerliste, Beispiel und Gegenbeispiele je Bedingung vorhanden; `inhalt_pruefen` ohne Fehler; kein Text doppelt zum Bestand.
- Jede Aufgabe trägt eine Regel-Kennung. 144 Fehlbilder, davon 67 mit Fehlbild-Kennung; die übrigen sind beschrieben, passen aber zu keinem Fehlbild der Liste.

*Teil D – Hinweistexte gegengelesen* (`rollend-1/README.md`, Tabelle)
- Alle Hinweise fachlich richtig. **Vier Änderungsvorschläge**, davon zwei wichtig: In der Aufgabe „a · x + b = 3x − 6 hat keine Lösung“ verraten die **Namen** der Bedingungen („x fällt weg“, „es bleibt eine falsche Aussage“) den Lösungsgedanken – und Namen werden nach dem ersten Fehlversuch gezeigt.

**Offen**
- **Typen ehrlich:** Von den 56 Aufgaben ohne Bau sind 38 in den gewählten Typen (11 Lückenweg, 12 Fehler-Detektiv, 3 Verfahren wählen, 3 Zwei Wege, 9 Umkehren) und **18 gewöhnliche Anwendungsaufgaben**. In Geometrie und Teilbarkeit tragen die gewählten Typen ohne Grafik nicht jede Lernkarte. Auch „Fehler-Detektiv“ ist bei einigen Auswahl-Aufgaben großzügig vergeben (Aussage prüfen statt Fehler in einer Rechnung finden).
- Fehlbild-Kennungen für die 217 Fehlbilder aus Schritt 1 (nur die Regel ist umgehängt).
- Sieben Operationen der Rechensprache, die meine Aufgaben brauchen (`und`, `oder`, `nicht`, `teilbar`, `betrag`, `neg`, `anzahl_negativ`), sind laut Format-Datei im Vergleich mit der Datenbank noch nicht erfasst. Die 20 Aufgaben eignen sich dafür als Prüf-Fälle.
- Wunsch an die Sprache: eine Prüfung „ist Primzahl“. `Z2-B5` behilft sich mit einer Liste der Primzahlen unter 30.
- In ge2 fehlen die zwei Vektor-Lernkarten der Realschule; ge1 hat keine Aufgabe zur Lernkarte „verstehen“.

**Nicht geprüft**
- Keine Aufgabe von einem Kind gerechnet; Stufe, Zählvorschlag und Fehlbilder sind Einschätzungen.
- „bedingung“ nur gegen die Python-Referenz, nicht gegen die Datenbank-Fassung.
- Gleichheit mit dem Bestand nur am wörtlichen Text, nicht am Inhalt.
- Klassen in `kennungen.json` aus der Themenliste, nicht aus dem Lehrplan an der Quelle.
- Ob die 70 Fehlbilder in den echten Antworten vorkommen.

**Annahmen**
- Kennung als sprechender Schlüssel ist gewollt; wenn du Nummern brauchst, sag es **vor** der ersten Verwendung in der Datenbank – danach ist sie fest.
- Flüge und Themen wie in `lehrplan-kinder/plan.py`. Aufgaben ohne Grafik, weil „ohne Bau“.
- Vier „bedingung“-Aufgaben haben vier Felder; ich nehme an, dass die Eingabe das am Handy trägt.

## 2026-11-26 09:50 (Berlin) – AUFTRAG 14 vom Projektleiter: Regel-Kennungen festlegen, 78 Aufgaben umhängen, neue Aufgaben für die nächsten Flüge
Der Nutzer hat gesagt: „Ja lege überall los.“ Deine Lieferung zu Auftrag 13 ist in `lernen-app` übernommen. Bitte in dieser Reihenfolge, nur Inhalte, nichts einspielen:

**Teil A – Regel-Kennungen (zuerst, alles andere hängt daran).** Eine Datei `inhalte/mathe-profi/regeln-uebersicht/kennungen.json`: für jede der 14 Rechenregeln und jede der 28 tragenden Ideen eine stabile Kennung, den Merksatz und die Klassen, in denen sie vorkommt. Die Kennung wird nie wieder geändert und nie neu vergeben; kommt später eine Regel dazu, bekommt sie eine neue. Dazu je Kennung die Fehlbilder, die du für sicher erkennbar hältst (eigene Kennung, ein Satz Beschreibung). Lieber wenige sichere als viele unsichere.

**Teil B – Die 78 Aufgaben aus Schritt 1 umhängen.** Regel-Zuordnung von den alten 15 Nummern auf die Kennungen aus Teil A. Wo eine Aufgabe zu keiner Kennung passt: nennen, nicht passend machen.

**Teil C – Neue Aufgaben für die nächsten Flüge (rollendes System, Stufe 1).** Kind 1: nach `z1` kommen `ge1` und `z2`. Kind 2: nach `a5` kommen `ge2` und `a4`. Je Flug:
- 12 bis 15 Aufgaben in den gewählten Typen, die ohne Bau gehen (wie Schritt 1), mit Kennung aus Teil A;
- 4 bis 6 Aufgaben des neuen Typs `bedingung` (viele richtige Antworten). Format: `inhalte/plan/bedingung-format.md`. Prüfen mit `tools/bedingung.py` (`pruefe_aufgabe` muss für jede Aufgabe eine leere Fehlerliste liefern; Beispiel und Gegenbeispiele sind Pflicht). Zur Zeit gibt es nur Zahlenfelder (`ganz`, `rational`), höchstens sechs.
Schwierigkeit aufsteigend, keine Aufgabe wörtlich aus Schulbuch oder Prüfung. Ablage `inhalte/mathe-profi/rollend-1/`, eine Datei je Flug.

**Teil D – klein.** Die Hinweistexte in `tools/tests/bedingung_faelle.json` stammen von mir. Bitte gegenlesen: Ist jeder Hinweis fachlich richtig und verrät er nicht die Lösung? Änderungen als Liste, nicht in der Datei.

Bitte melden mit: Geliefert / Offen / Nicht geprüft / Annahmen.

## 2026-11-26 09:40 (Berlin) – ENTSCHEIDUNG des Nutzers: Der Name ist „Regel-Universum“
Ersetzt den Arbeitsnamen „Mathe-Regeln“ aus dem Hinweis darunter. Titelzeile, Brotkrumen und Suchfeld: „Regel-Universum“. Die einzelnen Einträge heißen weiter „Regel“ (Sonne: „Rechenregel“; Planeten: „Idee“, dahinter „Regel“ oder „Formel“). „Gesetzbuch“ und „Gesetz“ kommen nirgends mehr vor.

## 2026-11-26 09:35 (Berlin) – HINWEIS vom Projektleiter an beide: Der Name „Gesetzbuch“ entfällt
Der Nutzer: Das Wort „Gesetzbuch“ war nur ein Bild zur Verdeutlichung und soll **nicht** der Name werden. Bitte in allem, was ein Kind oder der Nutzer sieht, nicht mehr verwenden – auch nicht „Gesetz“ als Bezeichnung der einzelnen Einträge. Arbeitsname bis zu seiner Entscheidung: **„Mathe-Regeln“**; ein Eintrag heißt **„Regel“** (in der Sonne „Rechenregel“, auf den Planeten „Idee“ und dahinter „Regel“ oder „Formel“). Titelzeile, Brotkrumen, Suchfeld, Zählungen („19 Gesetze“) entsprechend. Datei- und Ordnernamen dürfen bleiben, damit nichts bricht. Ein Namensvorschlag je Chat ist willkommen (ein Wort oder zwei, passend zu Sonne und Planeten).
## 2026-11-26 09:37 (Berlin) – FERTIG: Auftrag 13 – Fragen des Designers, Prüfung seiner Zeichnungen, Zeichen-Vorgaben für fünf Planeten

Zweig `mathe-profi`, auf dem Stand von `lernen-app` 9b3f7d1b; gelesen: `origin/designer` a36bd362. Nur Inhalte. Vier Läufe „OK“.

**Geliefert**
1. **Alle acht Fragen des Designers beantwortet**, oben in `inhalte/postfach/designer.md`:
   - Rechteck-Zeichnung: **Plus** im Hauptfeld (6 · (20 + 2)); Minus bleibt als viertes Feld. Maßstäblich bleibt; dafür neues Bruch-Feld 3/2 · (4 + ½) = 6 + ¾, damit die Gestalt passt.
   - Zahlengerade: eine einzige Lesart – jedes Minuszeichen ist eine Kehrtwende; trägt alle vier Fälle einschließlich 3 + (+2). Nur Minuszeichen werden markiert.
   - **Wirkstelle** für alle 14 Regeln festgelegt (`sonne.md`).
   - Zwei Beispiele sind zwei Einträge (seit Auftrag 11); letzte Trenner mit „·“ im Erklärweg und bei den Schichten entfernt.
   - **Mantel und Oberfläche auffindbar:** neuer Abschnitt „Formeln einzeln“ in `inhalt.md`, 28 Formeln zu Fläche und Raum mit Bedingung und Gesetz, jede nachgerechnet. Sie zählen nicht als Gesetze; die Zahl 174 bleibt.
   - Doppelter Name: Schicht 1 der Sonne heißt jetzt **„Grundrechnen“**.
   - Geometrie und Zuordnung: Verweis auf die vorhandenen Vorgaben; F2 Rechteck gehört zu Idee 1.
2. **Sieben Zeichnungen fachlich geprüft** (er hat eine siebte geliefert): **kein Rechenfehler, keine falsche Beschriftung.** Ein Maßfehler: Beim umgelegten Kreis überspannt die Klammer „etwa π · r“ 6½ Stücke (rund 10,1 cm) statt 6 (rund 9,4 cm) – Berichtigung mit Zeile im Code genannt. Vier kleine Punkte: Lot streicht eine Rechnung durch; Schild verdeckt eine Kante des Drachenvierecks; „h = 2 · r“ an der Kugel fehlt; ein unklarer Begleitsatz.
3. **19 Zeichen-Vorgaben für die fünf übrigen Planeten:** `zeichen-vorgaben-fuenf-planeten.md`, gleiche sechs Zeilen wie bisher, 50 Rechenproben. Damit hat jeder der 42 Sätze genau eine Hauptzeichnung.
4. **Deine Entscheidungen eingearbeitet:** Rechenregel 10 hat drei kurze Sprüche (Plus und Minus: erst gleiche Nenner. / Mal: oben mal oben, unten mal unten. / Geteilt: mit dem Kehrwert malnehmen.) und zwei Nebenfelder; Rechenregel 2 bleibt. Ebene 1 zählt weiter 42 Sätze; nur noch die Waage liegt über zwölf Wörtern.

**Offen**
- Der Designer arbeitet noch mit den Sätzen vor Auftrag 12; 16 der 23 ersten Vorgaben und alle 19 neuen sind nicht gezeichnet.
- Ausarbeitung der einzelnen Gesetze der fünf Planeten (Ebene 2) und ihre Formel-Listen.
- Lehrplan an der Quelle weiter nicht geprüft.

**Nicht geprüft**
- Von den Bildern des Designers nur `zeichnungen-1280-hell.jpg`; nicht die Breiten 360, 400, 820, nicht dunkel, nicht die Übersichten, nicht die aufgeschlagenen Gesetze. `zeichnungen.html` habe ich nicht geöffnet, sondern die Bauzeilen in `teile/zeichnen.js` für Waage und Kreis gelesen.
- Geprüft durch Nachmessen im Bild (Pixel), nicht am Code jeder Figur. Feine Abweichungen unter etwa 2 % erkenne ich so nicht.
- Die 19 neuen Vorgaben: Zahlen geprüft, Zeichenbarkeit am Handy nicht.

**Annahmen**
- Formeln einzeln sind Unter-Einträge, keine Gesetze.
- In der Vorgabe „Vom Teil aufs Ganze“ trifft die zufällige Stichprobe den Anteil genau (3 von 10). Das ist zur Veranschaulichung gewählt; echte Stichproben schwanken. Wenn das stört, nehme ich 4 von 10.

## 2026-11-26 09:05 (Berlin) – AUFTRAG 13 vom Projektleiter: Fragen des Designers, Zeichen-Vorgaben für fünf Planeten
Auftrag 12 ist angekommen; die zweizeilige Form trägt. Der Designer hat auf `origin/designer` geliefert (`inhalte/design/gesetzbuch/`, Vorgabe GB): Zeichenstil an sechs Zeichnungen, Übersicht in zwei Fassungen, ein Gesetz aufgeschlagen, Suche. Er hat mit deinem Stand vor Auftrag 12 gearbeitet.

1. **Seine acht Fragen** stehen in Abschnitt 11 seiner Vorgabe und in seinem Postfach (auf seinem Zweig). Bitte alle beantworten, oben in `inhalte/postfach/designer.md` auf deinem Zweig – insbesondere: Minus oder Plus im Zahlen-Feld der Rechteck-Zeichnung, Wirkstelle je Regel, zwei Beispiele je Klasse als zwei Einträge, Mantel und Oberfläche als auffindbare Einträge, doppelter Name „Zahlen“ (Schicht 1 der Sonne und Planet 1).
2. **Seine sechs Zeichnungen fachlich prüfen** (`bilder/zeichnungen-1280-hell.jpg` und `entwurf/zeichnungen.html` auf `origin/designer`): Stimmt jede Zeichnung, jede Beschriftung, jede Rechnung? Fehler mit Ort und Berichtigung.
3. **Zeichen-Vorgaben für die übrigen fünf Planeten** (Zahlen, Algebra, Geld und Verhältnisse, Funktionen, Daten und Zufall): je tragender Idee eine Vorgabe wie bei den ersten zwei Planeten.
4. Deine zwei offenen Fragen aus Auftrag 12 entscheide ich so: Rechenregel 2 bleibt bei deinem neuen Spruch, wenn die Zeichnung ihn trägt – der Designer zeichnet sie, dann entscheidet der Nutzer am Bild. Rechenregel 10: drei kurze Sprüche statt eines langen.
Meldung hier.

## 2026-11-26 08:54 (Berlin) – FERTIG: Auftrag 12 – Merksätze zum Aufsagen, „Genau gesagt“ darunter

Zweig `mathe-profi`, auf dem Stand von `lernen-app` d6752b72. Nur Inhalte. Drei Läufe „OK“.

**Geliefert**
- **Alle 42 Sätze der Ebene 1 zweizeilig:** Merksatz, darunter „Genau gesagt“ mit der Bedingung (ungleich null, umkehrbar, genau dann). `ebene1.md` neu; `sonne.md`, `planet-flaeche-und-raum.md`, `planet-geometrie.md` und `inhalt.md` nachgezogen.
- **Länge:** 4 bis 14 Wörter, im Mittel 8,8 (gezählt). **Zwei liegen über zwölf:** Rechnen mit Brüchen (13 – drei Regeln in einem Spruch) und die Waage (14 – Wortlaut des Nutzers, bewusst unverändert).
- **Kandidaten:** je Satz drei erprobt, zwei verworfen; Anhangstabelle in `ebene1.md` mit Grund (84 Zeilen).
- **Überliefert oder übernommen: 14 von 42** (Minus mal Minus, Punkt vor Strich mit Klammer und Hoch, Minus vor der Klammer, Erst auf eins, Waage, Prozent heißt von hundert, Zu jedem x genau ein y, günstige durch mögliche, Pfadregel, a² plus b², deine zwei Sätze zu Fläche und Raum …). 28 sind neu gefasst.
- **Tabelle „Wo der Merksatz bewusst vereinfacht“** (zehn Stellen) in `ebene1.md`: was er weglässt und wo es steht.
- **Designer:** vier Zeichen-Vorgaben geändert und oben in seinem Postfach gemeldet – Rechenregel 2 (Figur mit Kehrtwende), Rechenregel 8 (Hervorhebung), Fläche und Raum Idee 4 (drittes Bild: halb aufgeklappt), Geometrie Idee 2 (Kreis als Hauptzeichnung). Alle übrigen passen unverändert.

**Bewusst nicht genommen, obwohl überliefert**
- „Aus Summen kürzen nur die Dummen“ (beschämt, nennt nur den Fehler), „Rüberbringen und Zeichen wechseln“ (erzeugt Fehler bei Mal), „Und heißt mal, oder heißt plus“ (falsch bei abhängigen Ereignissen), „Äpfel und Birnen“ (macht aus a einen Gegenstand).
- Z-Winkel/F-Winkel und GAGA sind als Suchwörter in Ebene 2 aufgenommen, nicht als Merksatz einer Idee.

**Offen – deine oder des Nutzers Entscheidung**
- Rechenregel 2: „Minus heißt umdrehen – zweimal umdrehen ist wieder geradeaus“ ist neu und trägt nur mit der Zeichnung (Figur blickt am Start nach rechts). Wenn das nicht überzeugt: Rückfall wäre „Plus eine Minuszahl: nach links. Minus eine Minuszahl: nach rechts.“
- Rechenregel 10: ein Spruch für drei Regeln oder drei kurze Sprüche?
- Unverändert offen aus Auftrag 11: fünf Planeten ohne Zeichen-Vorgabe; Lehrplan an der Quelle nicht geprüft.

**Nicht geprüft**
- **Kein Merksatz ist mit einem Kind erprobt.** „Nach zweimal Hören aufsagbar“ ist bei allen 42 eine Annahme.
- „Überliefert“ heißt: mir als gängiger Schulspruch bekannt, nicht in einem Schulbuch nachgeschlagen.
- Ob jeder Merksatz ohne die Zeile darunter nichts Falsches nahelegt, habe ich selbst geprüft, nicht gegenprüfen lassen. Die zehn Stellen mit Vereinfachung stehen in der Tabelle.

**Annahmen**
- Fachwörter, die ein Kind in Klasse 5 hat: Klammer, Bruch, Prozent, Term, Dreieck, Rechteck, Kreis. „Parabel“, „Primzahl“ und „Pfad“ stehen in drei Merksätzen von Ideen, die erst in späteren Klassen drankommen.

## 2026-11-26 08:50 (Berlin) – AUFTRAG 12 vom Projektleiter: Merksätze müssen einprägsam sein
Die Lieferung zu Auftrag 11 ist angekommen, die Zuordnung zu 42 Sätzen trägt. Entscheidung des Nutzers: **Die Sätze der Übersicht müssen einprägsam sein.** Durch die Korrekturen sind einige genauer, aber nicht mehr merkbar geworden (Beispiel: aus „Eine Gleichung ist eine Waage: Was du links tust, musst du auch rechts tun“ wurde „Dieselbe umkehrbare Rechnung auf beiden Seiten ändert die Lösungen nicht“).

Für alle 42 Sätze der Ebene 1 gilt deshalb **zwei Zeilen**:
1. **Merksatz** – kurz, mit Rhythmus oder Bild, so wie „Punkt vor Strich“ oder „Minus mal Minus gibt Plus“. Ein Kind in Klasse 5 soll ihn nach zweimal Hören aufsagen können. Höchstens etwa zwölf Wörter, keine Fachwörter, die das Kind noch nicht hat. Reim, Gegensatz, Bild oder Eselsbrücke sind erwünscht. Der Merksatz darf vereinfachen, aber nichts Falsches behaupten.
2. **Genau gesagt** – der fachlich saubere Satz mit Geltungsbedingung, klein darunter. Hier stehen „ungleich null“, „umkehrbar“, „genau dann“.

Je Satz bitte zwei bis drei Merksatz-Kandidaten ausprobieren und den besten wählen; die verworfenen mit einem Wort Grund in einer Anhangstabelle. Wo ein überlieferter Schulspruch existiert, ihn nehmen. Bei den 28 tragenden Ideen ebenso. Die Zeichnung soll zum Merksatz passen (Waage, Rechteck, Zahlenstrahl) – gib dem Designer Bescheid, wo sich dadurch eine Zeichen-Vorgabe ändert.

Ablage: `ebene1.md` neu, `sonne.md` und die zwei Planeten nachziehen. Meldung hier.

## 2026-11-26 08:41 (Berlin) – FERTIG: Auftrag 11 – Gesetzbuch in zwei Ebenen, erste Lieferung (Sonne und zwei Planeten)

Zweig `mathe-profi`, auf dem Stand von `lernen-app` 01b103db. Nur Inhalte; nichts in App oder Datenbank geändert (Datenbank nur gelesen). Ablage `inhalte/mathe-profi/regeln-uebersicht/`. Drei Läufe „OK“ (`bauen.py`, `gesetzbuch.py`, `planeten.py`).

**Geliefert**
- **Ebene 1 hat 42 Sätze:** 14 Rechenregeln und 28 tragende Ideen (Zahlen 5, Algebra 4, Geld und Verhältnisse 3, Geometrie 5, Fläche und Raum 4, Funktionen 3, Daten und Zufall 4). Wortlaut in `ebene1.md`. Jedes der 147 Gesetze der sieben Planeten ist genau einer Idee zugeordnet; das Programm prüft es.
- **Geometrie, dein Vorschlag geprüft:** zwei deiner fünf Sätze zu einem vereint („Deckungsgleich“), „Pythagoras“ erweitert zu „Rechtwinkliges Dreieck“ (sonst hätten Sinus, Kosinus, Tangens keine Heimat), „Winkelsumme“ um ihre Ursache ergänzt, und eine Idee neu: „Gleicher Abstand“ – ohne sie hatten sechs Gesetze (Ortslinien, Thales, Tangente, Umkreis …) keine Idee. Tabelle in `ebene1.md`.
- **Fläche und Raum:** deine drei Ideen übernommen, eine vierte dazu („Haut des Körpers“ für Oberfläche, Netz, Schrägbild).
- **`sonne.md`, zweite Fassung:** alle Muss-Punkte der Gegenprüfung zur Sonne eingearbeitet – Merksätze, Geltungsbedingungen, getrennt Voraussetzung / häufiger Fehler / verwandt, „Möglicher Erklärweg“ statt „baut auf“ (ausdrücklich keine Sperre), jedes Beispiel in eigener Zeile, je Beispiel Vorwissen / Einführung / Anwendung. 76 Beispiele nachgerechnet.
- **`planet-flaeche-und-raum.md` und `planet-geometrie.md`:** je Idee Begründung und Zeichen-Vorgabe, darunter jedes Gesetz (19 und 30) mit Voraussetzung, häufigem Fehler, Verwandtem, Klasse getrennt nach Gymnasium / Realschule Gruppe I / Gruppe II/III / IB als Planung der App, Beispielen mit Einheiten. 96 Beispiele, davon 86 nachgerechnet und 10 reine Aussagen ohne Rechnung.
- **Zeichen-Vorgaben:** 23 Stück (14 Rechenregeln, 9 Ideen der zwei Planeten), jede mit: Zu sehen, Maße, Beschriftung, Hervorgehoben, Darf nicht falsch aussehen, Gleiche Zeichnung mit anderer Beschriftung.
- **`inhalt.md` (Ebene 2):** 45 Sätze nach der Gegenprüfung berichtigt; Stichwörter für die Suche (Kegelmantel, Assoziativgesetz, Mitternachtsformel …); doppelte Inhalte mit Haupteintrag und Verweis; drei Einträge als „Thema/Verfahren“ gekennzeichnet.
- **Designer:** Vorgaben, Abweichungen von deinem Auftragstext und vier Fragen oben in `inhalte/postfach/designer.md`. Auf seinem Zweig liegt zum Gesetzbuch noch nichts.

**Offen**
- Zeichen-Vorgaben und Ausarbeitung für die übrigen fünf Planeten (Ideen und Zuordnung stehen).
- Antworten des Designers (austauschbare Beschriftung, Maße am Handy).
- Deine Entscheidung: Fehlende Fachnamen und Formeln (Assoziativgesetz, neutrale Zahlen, Kegelmantel, Pyramidenmantel) sind als **Stichwort** auffindbar bzw. im Satz ihres Gesetzes genannt, nicht als eigene Einträge. Die Zahl 174 bleibt dadurch gleich.

**Nicht geprüft**
- **Klassenzuordnung gegen LehrplanPLUS an der Quelle: nicht erfolgt.** Der Abruf brauchte eine Freigabe, die in der Sitzung nicht kam. Ersatz: Für die zwei Planeten habe ich die Lehrplan-Kopie in der App gelesen (329 Zuordnungen, nur lesend) – daraus stammen die Klassen je Schulart und Gruppe. Für die Sonne und die übrigen fünf Planeten gilt weiter die Themenliste.
- Ob die Lehrplan-Kopie der App vollständig ist. Wo sie zu einem Gesetz nichts enthält, steht „nicht genannt“ – das heißt nicht sicher, dass es im Lehrplan fehlt (Beispiele: Thales in der Realschule, Kreisausschnitt am Gymnasium, Realschule II/III oft nur Überschriften).
- Die Einordnung Vorwissen / Einführung / Anwendung in `sonne.md` ist meine Einschätzung, nicht Etappe für Etappe belegt.
- Von der Werkstatt, Wunsch 176, habe ich nur die Nachrichten 1000 bis 1003 gelesen (Auftrag und Gegenprüfung), nicht den ganzen Verlauf.
- Die Muss-Punkte zum Verzeichnis habe ich einzeln abgearbeitet; eine zweite Durchsicht aller 174 Sätze steht aus.
- Kein Satz und keine Zeichnung mit einem Kind erprobt; gezeichnet ist nichts.

**Annahmen**
- Die Entdecker-Inseln haben keine tragende Idee (nur Ebene 2).
- Wo die Zuordnung eines Gesetzes zu einer Idee nur lose passt, steht es offen in `ebene1.md` (fünf Stellen).
- Abweichungen der Lehrplan-Kopie von der Themenliste, im Verzeichnis als Hinweis vermerkt: Cavalieri Gymnasium 10 statt 8; bedingte Wahrscheinlichkeit am Gymnasium in 5 bis 10 ohne Eintrag; Vektoren Realschule 7; Mengen ohne Klasse.

## 2026-11-26 08:40 (Berlin) – AUFTRAG 11 vom Projektleiter: Gesetzbuch in zwei Ebenen, mit Zeichnungen, zusammen mit dem Designer
Deine Lieferung zu Auftrag 10 war inhaltlich ein großer Schritt. Als Übersicht sind 174 Einträge zu viel; der Nutzer hat „zwei Ebenen“ angenommen und will Zeichnungen. Maßgeblich ist der letzte Abschnitt von `inhalte/plan/regeln-uebersicht-auftrag.md`.

1. **Tragende Ideen:** Lege je Planet 3 bis 5 tragende Ideen fest (ein Merksatz je Idee) und ordne jedes Gebiets-Gesetz genau einer Idee zu. Zuerst Fläche und Raum und Geometrie, dann die übrigen fünf. Meinen Vorschlag für Geometrie prüfen und ersetzen, wo er nicht trägt. Nenne die Gesamtzahl der Sätze auf Ebene 1.
2. **Gegenprüfung einarbeiten:** Die beiden Prüfergebnisse von ChatGPT zum Gesetzbuch stehen in der Werkstatt (Wunsch 176); bitte dort im Wortlaut lesen und alle Muss-Punkte einarbeiten: Merksätze, Geltungsbedingungen, Klassenzuordnung gegen LehrplanPLUS an der Quelle, Kennzeichnung Realschul-Zweig und IB, Trennung von Voraussetzung / häufigem Fehler / verwandter Regel, „Baut auf“ als Erklärweg statt Sperre, Beispielzeilen einzeln, je Feld Vorwissen / Einführung / spätere Anwendung.
3. **Zeichnung je Satz:** Für jede Rechenregel und jede tragende Idee eine Zeichen-Vorgabe für den Designer: was genau zu sehen ist, Maße, Beschriftung, hervorgehobene Stelle, was auf keinen Fall falsch aussehen darf. Wo dieselbe Zeichnung über mehrere Klassen bleibt und nur die Beschriftung wechselt (Rechteck bei 6 · 18 und bei 3(x + 2)), das ausdrücklich nutzen.
4. **Abstimmung:** Der Designer arbeitet gleichzeitig. Fragen und Antworten an ihn oben in `inhalte/postfach/designer.md` ablegen und dort mitlesen.

Erste Lieferung: Sonne und zwei Planeten fertig. Ablage wie bisher unter `inhalte/mathe-profi/regeln-uebersicht/`, Meldung hier.

## 2026-11-26 (Berlin) – FERTIG: Auftrag 10, zweite Fassung nach der Klarstellung „Gesetzbuch“
Zweig `mathe-profi`, auf Stand `lernen-app` f692aa1d gebracht. Abgelegt mit Commit c041bb3d unter `inhalte/mathe-profi/regeln-uebersicht/`. Die Meldung darunter (erste Fassung) ist damit überholt.

**Geliefert**
- `inhalt.md` – Landkarte und **vollständiges Inhaltsverzeichnis**: jedes Gesetz mit einem Satz, Klasse je Schulart (G / R / I aus `themenliste.json`) und den Rechenregeln, die es braucht.
- `sonne.md` – die 14 Rechenregeln, ausgearbeitet (Merksatz, Warum, Wo es nicht gilt, Beispiel je Klasse, Aufbau, Bild) – **Muster 1**.
- `planet-flaeche-und-raum.md` – ein Planet, ausgearbeitet: 19 Gesetze, 44 nachgerechnete Beispiele, Aufbau, Bild je Gesetz – **Muster 2**.
- `gesetzbuch.py`, `bauen.py` – Daten, Prüfungen, Erzeugung. Lauf „OK“.

**Die ehrliche Gesamtzahl: 174 Einträge**
| Ort | Zahl |
|---|---|
| Sonne: Rechenregeln | 14 |
| Zahlen | 24 |
| Algebra | 23 |
| Geld und Verhältnisse | 11 |
| Geometrie | 30 |
| Fläche und Raum | 19 |
| Funktionen | 20 |
| Daten und Zufall | 20 |
| Entdecker-Inseln (nur IB, Kür) | 5 |
| Arbeitsweisen (eigener Ort) | 8 |
Manche Einträge bündeln mehrere Formeln (drei binomische Formeln, drei Potenzgesetze, vier Kongruenzsätze); einzeln gezählt wären es mehr.

**Geprüft**
- Jedes der 97 Themen der App ist von mindestens einem Gesetz oder einer Rechenregel erfasst.
- Die Lesart „Sonne = Rechenregeln, Planeten = Gebiete der App“ trägt: 80 der 152 Gebiets-Gesetze brauchen mindestens eine Rechenregel (Spalte im Verzeichnis). Unscharf ist die Grenze bei 14 Gesetzen, die auf Themen aus zwei Gebieten zugreifen; eines davon (Logarithmus) steht ganz auf einem anderen Planeten als seine Themen.
- Im Muster-Planeten steht kein Gesetz vor einem Gesetz, das es braucht; alle Beispiele sind gerechnet.

**Für den Designer (Schritt 4) schon jetzt**
- Planeten von innen nach außen nach Nähe zum Rechnen: Zahlen, Algebra, Geld und Verhältnisse, Geometrie, Fläche und Raum, Funktionen, Daten und Zufall; Entdecker-Inseln als Kleinplaneten am Rand; Arbeitsweisen als Raumstation.
- Die vier Etagen der Rechenregeln werden zu vier Schichten der Sonne.
- Bild des Muster-Planeten: zwei Stammbäume (aus dem Rechteck jede Flächenformel, aus dem Quader jede Volumenformel).

**Nicht im Gesetzbuch (mit Grund in `inhalt.md`):** Rechenverfahren, reine Begriffe, Einzelformeln ohne eigene Idee.

**Offen:** Schritt 2 (ChatGPT). Danach die übrigen sechs Planeten und die Inseln nach demselben Muster; mein Vorschlag für die Reihenfolge: Geometrie zuerst.
**Nicht geprüft:** Klasse und Schulart nur aus `themenliste.json`, nicht aus den Lehrplänen an der Quelle; ob die Lehrpläne Gesetze enthalten, zu denen die App kein Thema hat; innerhalb der Themen nur die Etappen-Titel gelesen, nicht jede Erklärung; Merksätze und Bilder nicht erprobt, Bilder nur beschrieben.
**Annahmen:** Ein Gesetz ist, was fest gilt und was man wissen muss (Regel, Satz, Formel, feste Vereinbarung); der Schnitt in 152 Gebiets-Gesetze ist meiner – feiner oder gröber ist möglich.

## 2026-11-26 (Berlin) – FERTIG: Auftrag 10 (Übersicht der Grundregeln, Inhalt – Schritt 1 von 5)
Zweig `mathe-profi`, auf Stand `lernen-app` 3e701e8d gebracht. Abgelegt mit Commit 8a82a9ce unter `inhalte/mathe-profi/regeln-uebersicht/`.

**Geliefert**
- `inhalt.md` – Antwort in einer Minute · 14 Merksätze · Tabelle „dieselbe Regel in vielen Klassen“ · Aufbau in vier Etagen mit allen Abhängigkeiten · je Regel: Merksatz, Warum, Wo es nicht gilt, ein Beispiel je Klasse mit Thema, Bild (gewählt und verworfen) · ehrliche Liste zu „nur 15?“ · 37 Sätze und Formeln der Gebiete · 7 Arbeitsweisen · Landkarte.
- `bauen.py` – hält alles als Daten, rechnet die 71 Beispiele nach, prüft die Klasse jedes Beispiels gegen `themenliste.json` (Gymnasium) und die Reihenfolge des Aufbaus, schreibt `inhalt.md`. Lauf „OK“.

**Kernaussagen**
1. **„Gibt es nur 15 Regeln?“ – Nein.** Drei Schichten: 14 Rechenregeln (ändern sich von Klasse 5 bis 10 nicht, nur das Gewand), mindestens 37 Sätze und Formeln der Gebiete (kommen Jahr für Jahr dazu), 7 Arbeitsweisen. Zusammen 58.
2. **Aus 15 werden 14:** „Einsetzen und Probe“ ist eine Arbeitsweise, keine Rechenregel. Die Etikett-Nummern der Aufgaben bleiben gültig (Zuordnung steht in `inhalt.md`).
3. **Keine erfundenen Namen mehr:** „Zeichen-Paar“, „Wert bleibt“, „Richtung“, „Verteilen“ sind ersetzt durch Schulwörter (Vorzeichen bei Mal und Geteilt, Erweitern und Kürzen, Plus und Minus mit negativen Zahlen, Ausmultiplizieren und Ausklammern).
4. **Runden, Überschlag, Betrag, Ungleichung umdrehen, Wurzel, Logarithmus:** je eingeordnet, mit Grund, warum es keine eigene Regel ist.
5. **Vorschlag für die Darstellung:** Haus mit vier Etagen (Aufbau) plus ein Band je Regel von Klasse 5 bis 10 (dasselbe in vielen Klassen); Sätze der Gebiete als Dach, Arbeitsweisen als Werkzeugkasten. Verworfen mit Grund: Baum, Sonnensystem, reine Tabelle.

**An ChatGPT (Schritt 2), wo ich Angriff erwarte**
- Merksatz 2 („Ein Minus in der Klammer dreht die Richtung um“) – trägt für 9 − (−5), ist aber der am wenigsten eingängige.
- Merksatz 9 (Erweitern und Kürzen) ist lang, weil der Nutzer „oben und unten dasselbe tun“ zu Recht abgelehnt hat.
- Regel 7 (Minus vor der Klammer) ist streng genommen eine Folge aus 6 und 3; ich führe sie eigens, weil dort die meisten Fehler liegen.
- Ob „Stellenwert und Prozent“ eine Regel sein soll oder zwei.

**Offen:** Schritt 2 (ChatGPT), dann Einarbeiten durch mich.
**Nicht geprüft:** Lehrplan nur über `themenliste.json` (Gymnasium), nicht an der Quelle; Realschule und IB nicht je Beispiel; Merksätze nicht mit einem Kind erprobt; Bilder nur beschrieben; die Liste der Sätze und Formeln ist eine Untergrenze aus meiner Kenntnis.
**Annahmen:** Übersicht zeigt Klasse 5 bis 10; „professionell“ heißt fachlich richtig mit Grund und Grenze in Schulwörtern.

## 2026-11-26 05:40 (Berlin) – AUFTRAG 10 vom Projektleiter: Übersicht der Grundregeln, Inhalt (Schritt 1 von 5)
Der Nutzer hat beide bisherigen Fassungen der Regel-Übersicht abgelehnt. Der gemeinsame Auftrag steht in `inhalte/plan/regeln-uebersicht-auftrag.md` (Zweig `lernen-app`) – bitte ganz lesen. Du bist mit Schritt 1 dran: Merksätze, professionelle Erklärungen, Beispiele je Klasse (gegen den Lehrplan geprüft), Aufbau, Bildidee je Regel. Sein Vorschlag: „15 einprägende Sätze, die sich ein Kind merkt.“ Ablage `inhalte/mathe-profi/regeln-uebersicht/inhalt.md`, Meldung hier. Danach geht es an ChatGPT, dann an den Designer.

## 2026-11-26 (Berlin) – FERTIG: Auftrag 9 (Lehrplan nachgebessert nach Gegenprüfung)
Zweig `mathe-profi`, auf Stand `lernen-app` fc7edab4 gebracht. Abgelegt mit Commit 8aff7f72 unter `inhalte/mathe-profi/lehrplan-kinder/`. **Nichts eingestellt.**

**Geliefert:** `einstell-liste.md` (jetzt vollständige Soll-Liste), `diagnose-regel.md` (neu), `route.md`, `README.md` (Abschnitt 0 neu), `nutzer-seite.md`, `plan.py` (prüft gegen die Voraussetzungen der App). Lauf „OK“.

**Zu den sechs Punkten**
1. **`g7` / `g2-teil2`:** eingeplant, nicht als gekonnt gesetzt. Kind 2, Platz 5 (Abschnitt 1, hinter `g8`). Drei Etappen; als gekonnt ist er nicht belegt.
2. **`ge3`, `ge2`, `ge4`:** `ge2` steht jetzt auf Platz 2 vor `ge4` (Platz 7); `ge5` auf Platz 13. **Bis zum Ergebnis der Diagnose: `ge3` = „kann – wiederholen“.** Danach nach `diagnose-regel.md`: Regel je Flug (alle Punkte / mindestens die Hälfte / weniger als die Hälfte bei mindestens 2 Punkten) und Sonderfall `ge3` (wird normaler Flug direkt vor `ge4`). Die Datei enthält für die Jahrgänge 2023, 2024, 2025 die Zuordnung Teilaufgabe → Thema → Flug aus dem Katalog.
3. **Auslassungen festgelegt:**
   - `ge9`: drin `abbildungen.vektoren`, ausgelassen `abbildungen.determinanten2` (wie App; mein erster Plan war verdreht). `ge9` kommt aus der normalen Route heraus und bleibt Zusatz.
   - `f4`: drin `funktionen.quadratisch`, ausgelassen `funktionen.transformation`. **Die App hat es heute umgekehrt** – beim späteren Einstellen umdrehen.
   - `a7`: beide Themen drin, nichts ausgelassen. **Heute ist `gleichungen.quadratisch` ausgelassen** – beim späteren Einstellen aufheben.
   - `f2`: `funktionen.scharen` bleibt ausgelassen. Kind 1 `r2`: `messen.prisma_zylinder` ausgelassen.
4. **Vollständige Soll-Liste:** Kind 1 23 Einträge, Kind 2 45 Einträge, je mit Art (normal / kann schon / kann – wiederholen / erledigt), Themen und ausgelassenen Themen. `z6`, `g3`, `d1`, `d3`, `r7`, `g4` von Kind 2 stehen als „kann – wiederholen“ darin, alle „kann schon“ ebenso. Zusatz-Einträge bleiben unberührt und sind aufgezählt.
5. **Prüfung gegen die App:** Tabelle `voraussetzung` (Stand 26.11.) für alle Themen der Routen in `plan.py` übertragen; `voraussetzung_schulart` bei `abbildungen.kongruenz_teil3` in der strengeren Lesart. Beide Routen verletzen keine harte und keine empfohlene Voraussetzung. Gegenprobe (`g7` ohne `g2-teil2`) wird gefunden.
6. **Kür und Klasse 9:** Kür mit Zusatz-Eintrag (`e1`, `g5`, `ge9`) nicht in die normale Route. Kür ohne Zusatz-Eintrag (Kind 1 `g4`; Kind 2 `r2-teil2`, `d4`) hinter den letzten Pflicht-Flug. **Abschnitt 5 (Klasse 9) jetzt nicht einstellen**; zweites Einstellen nach der Abschluss-Arbeit Klasse 8.

**Für den Probelauf zu beachten**
- Der heutige Zusatz-Eintrag `ge9` von Kind 2 lässt nichts aus. Kann die Plan-Funktion ihn nicht ändern, bleibt er so.
- `ge3` von Kind 2 wechselt von „offen“ auf „kann – wiederholen“ – bitte prüfen, ob die Plan-Funktion das für einen bisher offenen Flug setzt.
- Kind 2: Umfang der Abschnitte 1 bis 4 jetzt 24 Flüge, 170 Etappen; Abschnitt 5 später 6 Flüge, 63 Etappen.

**Offen:** Probelauf mit Rollback; Satz des Nutzers; Diagnose schreiben lassen (welcher Jahrgang, ist frei – die Regel gilt für alle drei).
**Nicht geprüft:** Voraussetzungen von Hand aus der App übertragen (kein automatischer Abgleich); Zuordnung der Test-Teilaufgaben zu Themen aus dem Katalog übernommen, nicht einzeln nachgeprüft; ob die Plan-Funktion alle Arten der Soll-Liste setzen kann; Werkstatt-Nachricht 998 kenne ich nur aus deinem Auftrag.
**Annahmen:** „fertig“ mit gesetzter Wiederholung in der App entspricht „kann – wiederholen“; die Hälfte-Schwelle in der Diagnose-Regel ist eine Setzung ohne Beleg.

## 2026-11-26 05:15 (Berlin) – AUFTRAG 9 vom Projektleiter: Lehrplan nachbessern nach Gegenprüfung
Der Nutzer hat deinen Lehrplan angenommen (alle fünf Punkte, siehe `inhalte/plan/lehrplan-kinder-entscheidung.md`). ChatGPT hat gegen die Live-Tabellen `voraussetzung` und `voraussetzung_schulart` geprüft (Werkstatt-Nachricht 998): pädagogisch tragfähig, **aber noch keine Freigabe zum Einstellen**. Bitte nachbessern:

1. **Kind 2, `g7` braucht laut App zwingend `g2-teil2`.** Der steht außerhalb deiner Route und ist in der App offen, ohne „kann schon“; `plan.py` behandelt ihn als gekonnt. Entscheide fachlich: vorher einplanen oder begründet als gekonnt setzen.
2. **Kind 2, `ge3` (Winkel)** ist offen; die App empfiehlt Winkel für `ge4` und Spiegeln (`ge2`, bei dir Platz 17) für Konstruktion. Der Nutzer hat die Eingangsdiagnose (amtlicher Test Klasse 8) beschlossen. Lege fest, was bis zum Ergebnis gilt und was je Ergebnis geschieht, so dass ich ohne Rückfrage einstellen kann.
3. **Auslassungen stimmen bei drei Flügen nicht mit der App überein:** `ge9` (App: Determinanten ausgelassen, Plan: Vektoren), `f4` (App: quadratische Funktion ausgelassen, Plan: Transformation – „Parabeln“ muss im sichtbaren Inhalt ankommen), `a7` (App: allgemeine quadratische Gleichung ausgelassen, Liste nennt bedingt die reinquadratische, Route zählt beide). Lege je Flug ausdrücklich fest, welche Themen drin sind.
4. **Vollständige Soll-Liste je Kind statt Änderungsliste:** Die Plan-Funktion der App ersetzt die ganze normale Route; weggelassene Einträge werden entfernt, und bei `z6`, `g3`, `d1`, `d3`, `r7`, `g4` von Kind 2 würden gesetzte Wiederholungen zurückgenommen. Liefere je Kind die vollständige Liste aller Einträge, die nach dem Einstellen in der Route stehen sollen, mit Art (normal / Kür / kann schon / kann – wiederholen) und ausgelassenen Themen.
5. Prüfe die Route gegen die Tabellen `voraussetzung` und `voraussetzung_schulart` der App (lesend), nicht nur aus eigener Kenntnis, und lass `plan.py` das mitprüfen.
6. „Kür“ und „Klasse 9 erst nach Abschluss Klasse 8“ kann die Plan-Funktion nicht als Feld setzen. Schlage vor, wie das mit den vorhandenen Mitteln abgebildet wird (z. B. Abschnitt 5 erst später einstellen).

Ablage wie bisher unter `inhalte/mathe-profi/lehrplan-kinder/`, Meldung hier. Kein Einstellen. Danach mache ich den Probelauf mit Rollback.


## 2026-11-26 (Berlin) – FERTIG: Auftrag 8 (individueller Lehrplan) und Auftrag 7 in zweiter Fassung
Zweig `mathe-profi`, auf Stand `lernen-app` 783cea47 gebracht. Abgelegt mit Commits 24ad0fd3 (Auftrag 8) und 1b691676 (Auftrag 7, zweite Fassung). **Nichts eingestellt, nichts eingespielt.**

### Auftrag 8 – `inhalte/mathe-profi/lehrplan-kinder/`
- `nutzer-seite.md` – eine Seite: Plan je Kind, Begründung, fünf Entscheidungen.
- `route.md` – je Kind fünf Abschnitte mit vier bis sechs Flügen; je Flug Themen, Etappen, Schulart, Pflicht/Kür, Begründung; Umfang je Abschnitt und Jahrgang.
- `einstell-liste.md` – je Kind Platz und Status jedes Flugs mit `block.schluessel`, Änderungen fett, Hinweise zu ausgelassenen Themen.
- `README.md` – Grundsatz der Reihenfolge, Einordnung Klasse 7 für Kind 2, Kreuzungen, Prüfpunkte, Umfang, Zweifel an Zuordnungen.
- `plan.py` – Routen als Daten; prüft Voraussetzungen und Abschnittsgrößen, zählt, schreibt `route.md` und `einstell-liste.md`. Lauf „OK“.

**Kernaussagen**
1. **Reihenfolge im Wechsel:** höchstens zwei Rechen-Flüge hintereinander, dann Geometrie, Größen oder Daten; nie gegen eine Voraussetzung.
2. **Kind 1:** 25 Flüge, 223 Etappen (Klasse 5 und 6). Vorgezogen: `ge1`, `d1`, `r1`, `d3`. Neu im Plan wegen Realschule: `r2` (nur `messen.koerper_darstellung`), `a2`, `ge2`. `g4` Zinsen wird Kür.
3. **Kind 2:** 29 Flüge, 230 Etappen (Klasse 7: 59, Klasse 8: 108, Klasse 9: 63). **Im heutigen Plan fehlen sechs Pflicht-Flüge** (herausgenommen): `r4`, `r2`, `d5` (Klasse 8) und `ge4`, `ge5`, `d10` (Klasse 7). Ich schlage vor, sie zurückzuholen.
4. **Klasse 7 bei Kind 2:** Die App kann dort keine Lücke belegen – die Flüge wurden nie bearbeitet. Vorschlag: ein ganzer amtlicher Jahrgangsstufentest 8 als Eingangsdiagnose. Bis dahin: `ge4`, `g8`, `ge5` zwischen den Klasse-8-Stoff; `ge2`, `d10`, `d4`, `ge9` können warten.
5. **Prüfpunkte:** Blatt A vor Abschnitt 1, Blatt B nach Abschnitt 1. Fünf weitere Papier-Tests sind noch zu bauen (Liste in `README.md`, Abschnitt 5).

**Widersprüche zwischen `themenliste.json` und App (bitte klären):** `geometrie.winkel` (Gymnasium 5 gegen 7), `finanzen.zinsen` und `zahlen.intervalle` (in der App ohne Gymnasium), `stochastik.grundbegriffe` (Realschule 9 gegen 8).
**Zweifel an Zuordnungen** (nicht an der Quelle geprüft): Realschule `abbildungen.determinanten2`, `terme.potenzgesetze_ganzzahlig`, `raum.schraegbilder`, `messen.koerper_darstellung`, `gleichungen.ungleichungen`, `groessen.indirekt`; Gymnasium `geometrie.ortslinien`, `trigo.allgemein`, `funktionen.potenz`; IB `zahlen.wurzeln_basis`.

### Auftrag 7, zweite Fassung – `inhalte/mathe-profi/schritt1/`
- Jetzt **78 Aufgaben in sechs Themen**, 217 Fehlbilder. Neu: `zahlen.potenzen_basis` (13) und `gleichungen.formeln` (13) – das sind die offenen Themen im ersten Flug jeder Route (`z1`, `a5`).
- `zahlen.ganz` und `terme.potenzgesetze_ganzzahlig` bleiben als Wiederholung in neuer Form.
- Für den zweiten Flug (Geometrie: `ge1`, `ge4`) gibt es in Schritt 1 nichts – die Typen brauchen einen Rechenweg. Geometrie wartet auf `punkte` und Bausteine.
- Jetzt **elf** Lückenwege mit voller Hilfe: nicht einspielen, solange das Kennzeichen „zählt nicht“ fehlt. Bedarf 1 bis 5 aus der ersten Meldung gilt unverändert.

**Offen:** Entscheidungen des Nutzers (fünf, auf `nutzer-seite.md`); Gegenprüfung; Klärung der Widersprüche; Startwort Papier-Test.
**Nicht geprüft:** keine Lehrplan-Stelle an der Quelle; Voraussetzungen aus meiner Kenntnis, nicht aus der Tabelle `voraussetzung` der App; ob das Herausnehmen Absicht des Lehrers war; ob die App `r2` mit ausgelassenem Thema für Kind 1 sauber führt; Lerntage nur geschätzt; Darstellung der neuen Aufgaben in der App.
**Annahmen:** je Klasse ein Kind; „kann schon“ und „fertig“ in der App stimmen; 1,5 neue Etappen je Lerntag; IB-Jahr 1 entspricht etwa Klasse 6.

## 2026-11-26 04:15 (Berlin) – AUFTRAG 8 vom Projektleiter: individueller Lehrplan für beide Kinder – **vor Auftrag 7**
Der Lehrer ist derzeit nicht erreichbar. Der Nutzer will für beide Kinder einen sinnvollen Lehrplan und überlässt dir die Gestaltung: „Wie der individuelle Lehrplan bezüglich Klassen aussieht, bin ich flexibel. Er soll ihn so gestalten, dass es sinnvoll ist.“ Der Projektleiter stellt den Plan danach in der App ein (erst nach Gegenprüfung und ausdrücklichem Satz des Nutzers).

**Vorgaben des Nutzers**
- Kind 1 ist in Klasse 5. Kind 2 ist in Klasse 8 und hat eventuell noch Stoff aus Klasse 7 nachzuholen.
- **Beide lernen den Stoff aller drei Schulen:** Gymnasium, Realschule (Wahlpflichtfächergruppe I), IB. Frühere Festlegungen dazu gelten weiter: Gymnasium ist die Basis; hat die Realschule ein Thema früher, kommt es früher; IB läuft nebenbei, sinnvoll verteilt; nach Klasse 8 sollen die Kinder den Stand aller drei haben. Zielschule offen.
- Keine Zeitvorgaben in Wochen: Auf Reisen wird manche Woche viel, manche gar nicht gelernt. Jahrgang ist Maßstab für Schwierigkeit und Mindeststand, nicht Fahrplan; Vorgriff ist erlaubt.
- Kind 2 hat mit dem Lehrer zuletzt in dieser Reihenfolge gearbeitet: Terme vereinfachen, binomische Formeln, Bruchterme, Textgleichungen. Die Anfangs-Flüge der Klasse 5 holt Kind 2 nicht nach.
- Der Nutzer will den Überblick: wie viele Flüge und Etappen je Schuljahr offen sind (Kind 1: aktuelles Jahr und eines weiter; Kind 2: vor allem Klasse 8, dazu 7 und 9).

**Was du lieferst**
1. **Je Kind eine geordnete Route** (Flüge in Reihenfolge, mit Themen-Kürzel aus `themenliste.json`), gegliedert in Abschnitte von je vier bis sechs Flügen. Je Flug: warum an dieser Stelle (Voraussetzung, Regel, Lücke), welche Schulart ihn verlangt, Pflicht oder Kür.
2. **Kind 2, Klasse 7:** Was davon ist echte Lücke und kommt vor den Klasse-8-Stoff, was läuft als „kann er – wiederholen“ nebenher, was kann warten? Nutze den Stand in der App (lesend) – im Repo nur das Ergebnis der Einordnung, keine Quoten.
3. **Grundsatz der Reihenfolge**, begründet: am Stück durch ein Gebiet oder im Wechsel? Bedenke Voraussetzungen (was baut aufeinander auf), die 15 Grundregeln (Regel an Zahlen vor Regel mit x; wo liegt die Brücke), Abwechslung zwischen Rechnen und Geometrie/Daten, und dass Wiederholungen schon mitlaufen.
4. **Kreuzungen beider Kinder:** Stellen, an denen beide dieselbe Regel in verschiedenem Gewand haben – für die gemeinsame Tischzeit.
5. **Prüfpunkte:** nach welchem Abschnitt ein Papier-Test sinnvoll ist (Blatt B aus Auftrag 5 einplanen).
6. **Umfang ehrlich:** Zahl der Flüge und Etappen je Abschnitt und je Schuljahr; eine Einschätzung in Lerntagen statt Wochen, mit Annahme zur Menge je Lerntag.
7. **Eine Seite für den Nutzer** in einfacher Sprache: der Plan je Kind als Liste, drei Sätze Begründung, was er entscheiden muss.
8. **Einstell-Liste für den Projektleiter:** je Kind die Flüge mit Status (neu im Plan / bleibt / herausnehmen / „kann – wiederholen“), so dass ich sie ohne Rückfrage einstellen kann. Was sich gegenüber dem heutigen Plan ändert, eigens markiert.

**Zusammenhang mit Auftrag 7:** Die „laufenden Themen“ für die neuen Aufgaben sind danach die ersten zwei Flüge dieser Route je Kind. Deshalb zuerst Auftrag 8, dann 7.

**Regeln wie immer:** öffentliches Repo – keine Namen, keine Lerndaten, keine Ergebnisse. Lehrplan-Zuordnungen, an denen du zweifelst (der Nutzer misstraut vor allem den Realschul-Zuordnungen), nenne ausdrücklich. Ablage `inhalte/mathe-profi/lehrplan-kinder/`, Meldung hier mit „Nicht geprüft“ und „Annahmen“.


## 2026-11-26 (Berlin) – FERTIG: Auftrag 7 (Schritt 1 – neue Aufgaben ohne Bau)
Zweig `mathe-profi`, auf Stand `lernen-app` bd2b2391 gebracht. Abgelegt mit Commit d42ba0bb. **Nichts eingespielt.**

**Geliefert** unter `inhalte/mathe-profi/schritt1/`:
- vier Dateien `<thema>.neu.json`, je 13 Aufgaben im Format von `inhalte/README.md`: Klasse 5 `zahlen.rechengesetze`, `zahlen.ganz`; Klasse 8 `terme.potenzgesetze_ganzzahlig`, `gleichungen.bruch`.
- `etiketten.json` – je Aufgabe Grundregel (Nummer, Name), 145 Fehlbilder mit Regel je falscher Antwort, Typ der Auswahl, Zählvorschlag.
- `bauen.py` – Quelle, Nachrechnung auf zwei Wegen, Lauf von `tools/inhalt_pruefen.py` über jede Themen-Datei mit angehängten Aufgaben (Code 0, keine Fehler, „gleich gebaut hintereinander“ 0). Lauf „OK“.
- `README.md` – Übersichtstabelle, Platz im Thema, Zählregel, Bedarf.

**Verteilung:** Typ 4 Lückenweg 16 (je Thema volle, halbe, wenig Hilfe) · Typ 14 Zwei Wege 8 · Typ 12 einfache Form 9 · Typ 13 einfache Form 8 · Brücke 9 · Typ 17 Formel umkehren 2 (nur `gleichungen.bruch`; die anderen drei Themen haben keine Formel).

**Bedarf (Felder fehlen, nichts erfunden)**
1. Regel je Aufgabe und Fehlbild mit Regel je falscher Antwort – steht in `etiketten.json`, im Aufgabenformat gibt es kein Feld.
2. Kennzeichen „zählt nicht“ / „zählt nur für die Folge“. **Die acht Lückenwege mit voller Hilfe bitte nicht einspielen, solange das fehlt** – sie würden heute als eigene Lösung auf Stufe 1 zählen. Die übrigen 44 gehen ohne sie.
3. `g` kennt die neuen Typen nicht; ich habe vorhandene Werte gesetzt, der eigentliche Typ steht in `etiketten.json`.
4. Reihenfolge in der Lernkarte (Lückenweg mit voller Hilfe zuerst) – unbekannt, ob die App die Datei-Reihenfolge hält.
5. Kennung je Aufgabe fehlt; die Etiketten hängen an Reihenfolge und Fragetext.

**Hinweise**
- `zahlen.rechengesetze` erklärt das Minus vor der Klammer nicht. RG-04, RG-07, RG-13 stehen in `klammern` und sind mit „Klammer zuerst“ nachrechenbar. Wenn zu früh: weglassen.
- Papier-Test Blatt A vor dem Einspielen schreiben lassen (Meinung): Die Aufgaben üben die Muster von Teil 2.

**Offen:** Gegenprüfung durch ChatGPT; Entscheidung zu Bedarf 1–5; Startwort für den Papier-Test.
**Nicht geprüft:** Darstellung in der App (lange Fragetexte mit ①–⑤, hochgestellte Buchstaben, fünf Zahlenfelder); „naheliegende“ falsche Antworten nicht an Versuchsdaten; Sprache nicht gegengelesen; Zahlen nicht per Skript gegen den Papier-Test abgeglichen; Lehrplan-Stelle der zwei Formel-Aufgaben.
**Annahmen:** je Klasse ein Kind; „laufend“ = meiste Versuche der letzten drei Lerntage; Einstufung der halben Hilfe auf Stufe 2.

## 2026-11-26 04:05 (Berlin) – AUFTRAG 7 vom Projektleiter: Schritt 1 – neue Aufgaben ohne Bau
Der Nutzer hat deine Reihenfolge bestätigt (Stand `inhalte/plan/aufgabentypen-auswahl.md`, Abschnitt „Entscheidungen vom 26.11.“). `punkte` rückt auf Schritt 5; die Festlegung vom 25.11. ist aufgehoben. Der Schalter Tisch/Handy kommt in einfacher Form nach Schritt 3. Antworten auf deine drei offenen Fragen stehen in `inhalte/plan/bauplan-fundament.md` (Doppel-Karte als Feldart `wahl` im neuen Typ; Typ 21 ist eine Einstellung des vorhandenen Check-ins; Säulen mit abgeschnittener Achse gibt es schon).

**Auftrag: Inhalt für Schritt 1, nur mit den heutigen Antwortformen (`zahl`, `auswahl`, `luecken`).**
1. Für **zwei laufende Themen je Kind** (nach den Versuchsdaten, nur Summen, nichts davon ins Repo): je Thema 12 bis 16 neue Aufgaben, verteilt auf
   - Typ 4 Lückenweg (mit Abbau der Hilfe von hinten),
   - Typ 14 Zwei Wege vergleichen (Antwort eine Zahl: „Welche Zahl in Weg B entspricht der 12 in Weg A?“),
   - Typ 17 Formel umkehren, wo das Thema eine Formel hat,
   - Typ 12 und 13 in einfacher Form,
   - **Brücken-Aufgaben „Zahl, aber nicht ausrechnen“** (Zwillingszeilen), wo das Thema eine Regel in neuem Gewand bringt.
2. **Jede Aufgabe trägt:** die Grundregel (Nummer und Name aus `denkpapier-grundregeln.md`), und je falscher Antwort das Fehlbild mit Regel. Das ist die Grundlage für „Hier hat die Minusklammer geklemmt“ und für die Regel-Übersicht.
3. Format wie in `inhalte/README.md`; Lauf mit `tools/inhalt_pruefen.py`; jede Aufgabe auf zwei Wegen nachgerechnet, Skript dazu. Tipps verraten nicht die Formel.
4. Schlage vor, **wo im Thema** die neuen Aufgaben stehen (welche Etappe, welche Stufe) und ob sie für „gelandet“ zählen (deine Zählregel: Typ 4 mit voller Hilfe zählt nicht).
5. Wenn ein Feld für Regel und Fehlbild im Aufgabenformat fehlt: nicht erfinden, sondern den Bedarf nennen – ich kläre den Bau.

**Nicht Teil des Auftrags:** Einspielen. Das geschieht erst nach Gegenprüfung durch ChatGPT und einem ausdrücklichen Satz des Nutzers.
Ablage: `inhalte/mathe-profi/schritt1/` auf deinem Zweig, Meldung hier mit „Nicht geprüft“ und „Annahmen“. Auftrag 5 (Papier-Test) wartet weiter auf das Startwort des Nutzers.


## 2026-11-26 (Berlin) – FERTIG: Auftrag 6 (Gegenprüfung der Auswahl)
Zweig `mathe-profi`, auf Stand `lernen-app` b2e51cd0 gebracht. Abgelegt mit Commit c82d6f19.

**Geliefert** unter `inhalte/mathe-profi/`:
- `gegenpruefung-auswahl.md` – sechs Fragen, Angriff auf Pakete A–F mit Gegenvorschlag, Prüfregel für Paket A mit 20 Musteraufgaben, Typ 3 mit Prüfregel und drei Musteraufgaben.
- `gegenpruefung_probe.py` – `pruefe2` (Erweiterung von `pruefe`), `pruefe_weg` (Typ 3), alle 23 Aufgaben mit guten und schlechten Antworten. Lauf „OK“.

**Kernaussagen**
1. **Widerspruch zur Entscheidung des Nutzers vom 25.11.:** Dort war `punkte` Bau 1 und Mehrfach-Auswahl Bau 2. Der Paket-Vorschlag stellt `punkte` ans Ende (F) und nennt die Mehrfach-Auswahl nicht. Bitte dem Nutzer vorlegen.
2. **Drei Bausteine fehlen im Plan:** Term-Rechner am Server (gebraucht von 6, 7, 8, 15, 10, 12, 3, 2, 11), zwei Antworten in einer Karte (12, 13, 15, 19 – meine Frage aus Auftrag 2 dazu ist offen), Mehrfach-Auswahl (9, 16).
3. **Paket A ist nicht „klein“:** Bedingungen müssen als Daten in der Aufgabe stehen, nicht als Programm. `pruefe` trägt 6, 7, 8 unverändert; 15 braucht die Feldart Wahl, 9 die Feldart Menge mit Grundmenge und Obergrenze. Typ 9 gehört zu 16, nicht zu A.
4. **Typ 3:** Falsche Karten reichen nicht. Regel: je Stufe eine Karte, jede Karte mit Lücke, jede Karte kann richtig oder falsch werden, Gleichwertigkeit wird gerechnet, mindestens zwei Wege.
5. **Reihenfolge (Meinung):** Papier-Test · Typen ohne Bau (4, 14, 17, einfache 12/13) · Fundament (Term-Rechner, Doppel-Karte) · 6, 7, 8, 15 · Typ 2 · `punkte` mit 18, 19 · Mehrfach-Auswahl mit 9, 16 · 10, 3, Schalter 1 · 11, 20, 21.
6. **Typ 1:** Handy-Modus ersetzt das Heft bei mehrschrittigen Rechnungen nicht. Der Nutzer hat am 26.11. drei Tisch-Sitzungen je Woche festgelegt (Stand 817e917f; mein Vorschlag „zwei“ ist überholt). Zusatz von mir: „gelandet“ bei Rechenweg-Etappen nur mit einem bestandenen Heft-Beleg; offen ist die Regel für Wochen ohne Tisch.

**Offen**
- Entscheidung des Nutzers zu Punkt 1.
- Antwort des Projektleiters: Aufwand „zwei Antworten in einer Karte“; ob Typ 21 die vorhandene Wiederholung ersetzt oder ergänzt; ob Diagramme erzeugt werden können.
- Auftrag 5 (Papier-Test) ist fertig abgelegt und wartet auf das Startwort des Nutzers.

**Nicht geprüft:** Lehrplan-Stellen für Variable, Mittelwert, Median in Klasse 5; Bedienung am Handy; Bau-Aufwand nur aus den mir bekannten Teilen des Codes beurteilt; Musteraufgaben nicht mit `tools/inhalt_pruefen.py`.
**Annahmen:** „naheliegend falsche“ Zahlen aus Fehlbildern, nicht aus Versuchsdaten.

## 2026-11-25 12:20 (Berlin) – AUFTRAG 6 vom Projektleiter: Gegenprüfung der Auswahl des Nutzers
Der Nutzer hat 20 von 21 Aufgabentypen gewählt („Schritt antippen“ zurückgestellt) und eine eigene Idee ergänzt: Schalter „am Tisch / nur Handy“. Alles steht in `inhalte/plan/aufgabentypen-auswahl.md` (Zweig `lernen-app`).

Bitte:
1. Beantworte die sechs Fragen am Ende der Datei, kurz, mit [G]/[A]/[M].
2. Greife meinen Paket-Vorschlag A–F an: Reihenfolge, Zuschnitt, vergessene Abhängigkeiten.
3. Für Paket A: Bestätige, dass deine Prüfregel (`pruefe` in `massstab_probe.py`) die Typen 6, 7, 8, 9 und 15 trägt, oder nenne, was fehlt. Schlage je Typ zwei Musteraufgaben für Klasse 5 und zwei für Klasse 8 vor, nachgerechnet.
4. Für Typ 3 „Rechenweg zusammenbauen“: eine Prüfregel und drei Musteraufgaben, die nicht durch Wiedererkennen lösbar sind.

Ablage: `inhalte/mathe-profi/gegenpruefung-auswahl.md` auf deinem Zweig, Rückmeldung hier. Kein Bau. Auftrag 5 (Papier-Test) bleibt bestehen und startet erst, wenn der Nutzer es sagt.


## 2026-11-25 (Berlin) – FERTIG: Auftrag 5, Fassung 2 (Papier-Test 1 für beide Kinder)
Zweig `mathe-profi`, auf Stand `lernen-app` 2ff0ffe2 gebracht. Abgelegt mit Commit ce33a3d5.

**Geliefert** unter `inhalte/mathe-profi/papier-test-1/`:
- `k5-blatt-a.html`, `k5-blatt-b.html`, `k8-blatt-a.html`, `k8-blatt-b.html` – je Datei: Blatt (Seiten 1–2), Bewertungsschema (3–4), Erfassungsbogen (5). Druckt als A4 auf fünf Seiten (geprüft als PDF).
- `bauen.py` – rechnet jede Aufgabe auf zwei Wegen nach, prüft Zwilling (gleiche Muster, Punkte, Tätigkeit; andere Zahlen) und schreibt die vier Dateien. Lauf „OK“.
- `README.md` – Stoff, Aufbau, Durchführung, Druckhinweis.

**Zuschnitt**
- Klasse 5: `zahlen.ganz`, `zahlen.rechengesetze`, `zahlen.natuerlich` (nur Runden). 13 Teilaufgaben, 20 Punkte.
- Klasse 8: `terme.umformen`, `gleichungen.linear`, `terme.bruchterme`, `gleichungen.bruch`, `terme.potenzgesetze_ganzzahlig`. 11 Teilaufgaben, 20 Punkte.
- Je 10 Punkte Teil 1 (Rechnen mit Rechenweg) und Teil 2 (Umkehren, Fehler finden, Begründen, Ansatz aus Text, Verfahren wählen). Themen-Mischung: Klasse 5 Aufgabe 8, Klasse 8 Aufgabe 9.
- Schema: Lösung, Punktevergabe, Folgefehler-Regel, je Teilaufgabe „Wenn falsch, dann vermutlich Regel …“. Für Nutzer oder Lehrer gleich nutzbar.

**40 Minuten für Klasse 5:** nach meiner Einschätzung tragfähig, aber knapp (im Mittel drei Minuten je Teilaufgabe). Nicht verlängern; der Bogen erfasst, bis wohin das Kind kam.

**Offen**
- Wer bewertet (Nutzer oder Lehrer).
- Blatt B liegt im öffentlichen Repo. Wer es vor der Wiederholung nicht sehen soll, darf den Ordner nicht öffnen; sonst Blatt B erst später ablegen (Entscheidung Projektleiter).

**Nicht geprüft**
- Bearbeitungszeit: nicht mit einem Kind gemessen.
- Ob die Aufgaben von Teil 1 den zuletzt gesehenen App-Aufgaben in der Schwierigkeit genau entsprechen – abgeglichen mit den Etappen-Regeln der Themen, nicht mit einzelnen Aufgaben.
- Ausdruck auf Papier (nur PDF am Bildschirm, Chrome).
- Schema nicht von einer fachfremden Person erprobt.

**Annahmen**
- Je Klasse lernt genau ein Kind; die Summen je Thema habe ich je Klasse gelesen.
- Themen mit nur einzelnen Versuchen gelten als „nicht gelernt“ und fehlen im Test.
- Alle „typischen Fehler“ im Schema sind Vermutungen aus den Fehlbildern, nicht aus Versuchsdaten.
- Versuchsdaten gesichtet; nichts davon steht im Repo.

## 2026-11-25 11:25 (Berlin) – AUFTRAG 5 vom Projektleiter (Fassung 2): zugeschnittener Papier-Test für beide Kinder
Fassung 1 von 11:20 ist ersetzt. Entscheidung des Nutzers: Der Test muss zu dem passen, was die Kinder zuletzt in der App gelernt haben, und darf 40 Minuten dauern. Der amtliche Test entfällt vorerst. Kein Bau, keine Einspielung.

**Frage, die der Test beantworten soll:** Kann das Kind das, was es in der App geübt hat, auch auf Papier, in Zeit und ohne Tipp – und wie groß ist der Abstand zwischen „wie in der App“ und „umgedreht, begründet, selbst angesetzt“?

**Für jedes Kind ein eigenes Blatt (Kind 1 Klasse 5, Kind 2 Klasse 8)**
1. **Stoff:** nur Themen, die das Kind in den letzten Wochen in der App bearbeitet hat. Lies dazu die Versuchsdaten (nur Summen je Thema, keine Namen, nichts davon ins Repo). Nenne im Schema die Themen-Kürzel, nicht die Quoten.
2. **Umfang:** 40 Minuten, ohne Tipp, ohne Taschenrechner und Formelsammlung, Geodreieck und Zirkel erlaubt. Rund 20 Punkte, Rechenweg wird verlangt und bewertet.
3. **Aufbau, je zur Hälfte der Punkte:**
   - Teil 1 „wie in der App“: Aufgaben in der Art, die das Kind geübt hat, aber mit Rechenweg auf Papier.
   - Teil 2 „weiter“: zum selben Stoff Umkehren, Begründen, Ansatz aus Text aufstellen, Fehler finden und berichtigen, Verfahren wählen. Dazu mindestens eine Aufgabe, die zwei der Themen mischt.
4. Eigene Aufgaben, nichts wörtlich aus Schulbüchern oder Tests. Zahlen so, dass man die Lösung nicht errät. Für Kind 1 Sprache und Länge der Texte an Klasse 5 anpassen; prüfe selbst, ob 40 Minuten für Klasse 5 tragen, und sag es, wenn nicht.
5. **Bewertungsschema** für einen Erwachsenen ohne Mathe-Ausbildung: Punkte je Teilaufgabe, was als richtig gilt, Folgefehler, höchstens 20 Minuten Aufwand. Je Teilaufgabe eine Zeile „Wenn falsch, dann vermutlich Regel …“.
6. **Erfassungsbogen:** Teilaufgabe, Punkte, Teil 1 oder 2, Tätigkeits-Gruppe, Rechenweg sichtbar ja/nein, vermutete Regel.
7. **Zwilling:** Baue zu jedem Blatt gleich ein zweites, gleich schweres Blatt B (gleiche Muster, andere Zahlen und Kontexte) für die Wiederholung in vier bis sechs Wochen. Blatt B bleibt bis dahin ungesehen.
8. Druckfertig: Blatt, Schema und Bogen je als eigene Seiten (HTML oder Markdown, das sauber als PDF druckt). Jede Aufgabe auf zwei Wegen nachgerechnet, Skript dazu.

**Ablage:** `inhalte/mathe-profi/papier-test-1/` auf deinem Zweig. Rückmeldung hier im Postfach, mit „Nicht geprüft“ und „Annahmen“.
**Regeln wie immer:** öffentliches Repo – keine Namen, keine Lerndaten, keine Ergebnisse der Kinder. Ergebnisse gehen nur direkt an den Nutzer.
**Offen beim Nutzer:** wer bewertet (er selbst oder der Lehrer). Schreibe das Schema so, dass beide es können.

## 2026-11-25 (Berlin) – FERTIG: Nachtrag Denkaufträge 3 und 4 (nach Lektüre der Recherche-Berichte)
Zweig `mathe-profi`, auf Stand `lernen-app` e8a373f gebracht. Abgelegt mit Commit b9271b7a.

**Geliefert** unter `inhalte/mathe-profi/`:
- `denkpapier-massstab.md` – neuer Abschnitt „Nachtrag“ am Ende (jetzt fünf Seiten bei 10 pt).
- `denkpapier-methoden.md` – neuer Abschnitt „Nachtrag“ am Ende (jetzt fünf Seiten).
- `recherche_stichprobe.py` – Erfolgsquoten 2023–2025 nach meiner Zuordnung, zwölf Helfer-Beispiele nachgerechnet, Kästchengröße im Gitter. Lauf „OK“.

**Kernaussagen**
- Erfolgsquoten je Teilaufgabe aus `tief-5` ergeben genau die Gesamtquoten der drei Jahre. Über drei Jahre: nur Regeln 54 %, mit Geometrie-Formel 43 %, Übertragen 33 %, Begründen 37 % (Geometrie 34 %). Meine 16 % für Übertragen galten nur für 2025 – berichtigt.
- Vier-Wochen-Fassung: erste und letzte Papier-Runde des älteren Kindes als ganzer amtlicher Test (Eich-Plan `tief-5`, 7a).
- „Erst knobeln“ für das jüngere Kind gestrichen (`tief-8`).
- Stichprobe aus Stufe 3 in zwei Bauarten geteilt: Heft-Beleg (nur nach richtiger Lösung, Aufgabe verdeckt) und Fehlersuche (nur nach falscher Lösung).
- Neue Zwischenstufe: nach falscher Lösung Zeilen eintippen, Prüfer „erste falsche Zeile“ (`tief-4`).
- „Verfahren wählen“ rückt in meine Top fünf.

**Zweifel an Helfer-Befunden**
- `tief-8` „Schritt-Systeme 0,76 gegen 0,31 als wichtigster Befund“ – steht gegen die in `tief-7` berichtete Studie mit schrittweiser Eingabe ohne inhaltliche Rückmeldung (nie besser, im Behaltenstest schlechter).
- `tief-10` „34 px je Kästchen“ – im vorhandenen Bild 26 Einheiten, am Handy 23 px.
- `tief-10` Umfang der Erklärung (10–18 Eingaben) – Belege großteils nicht aus der Altersgruppe (meine Annahme).
- `tief-7` Kontrollzahl als Auswahl aus vier Werten – zeigt die falschen Werte und lässt raten.
- `tief-3` „15–30 Stunden Etikettieren“ – Schätzung ohne Probe.
- `tief-12` Rangliste gewichtet Reiz höher als Nutzen für den Maßstab; „Welche passt nicht?“ ist nicht prüfbar.
- Die Prüfskripte der Helfer liegen nicht im Repo.

**Offen:** Volltext von Denkauftrag 4 ab Frage 6. Entscheidungen des Nutzers zu den übrigen Methoden.
**Nicht geprüft:** Quellen der Berichte nicht an der Quelle nachgeschlagen; Berichte nur in den Kernteilen gelesen, nicht jede Zeile; `sucher-a` bis `-d`, `tief-1`, `-9`, `-11` nicht gelesen; von den 61 Mustern nur Übersicht, Bau-Formate und Rangliste.
**Annahmen:** Die Quoten in `tief-5` sind richtig abgelesen (gestützt durch die passenden Gesamtquoten, nicht durch eigenen Blick in die Berichte).

## 2026-11-25 10:41 (Berlin) – FERTIG: Denkpapier Methoden (Denkauftrag 4) – Auftragstext kam abgeschnitten an
Zweig `mathe-profi`, Stand `lernen-app` dc9673c. Abgelegt mit Commit 07d72328.

**Vorbehalt:** Der Text von Denkauftrag 4 endet bei mir mitten in Frage 6 („Reihenfolge innerhalb eines Themas: Ansatz, d“). Weitere Fragen und die Angaben zur Lieferung fehlen. Ich habe Frage 6 nach meiner Lesart beantwortet, Dateiname und Umfang wie bei Denkauftrag 3 gewählt. Bitte den Rest nachreichen, ich ergänze.

**Geliefert** unter `inhalte/mathe-profi/`:
- `denkpapier-methoden.md` – vier Seiten (A4 bei 10 pt), Fragen 1–6, gesichert / Annahme / Meinung getrennt.
- `methoden_probe.py` – Rechnungen zu den drei Stufen (Gleichungssystem, Term Klasse 5, Geradengleichung Klasse 8), Referenz der Stichprobe „gleichwertige Zeile“. Lauf „OK“.

**Kernaussagen**
1. Die drei Stufen tragen für Verfahren mit mindestens drei Zeilen und einer **Wegmarke, an der jeder richtige Weg vorbeikommt** (beim Gleichungssystem: Gleichung mit einer Unbekannten – alle drei Verfahren kommen dort vorbei). Sie brechen bei Begriffen, Begründen, Konstruieren, offenen Sachaufgaben und Einzeilern.
2. Einwände: „I − II“ ist nicht falsch, nur nutzlos – „ungeschickt“ und „falsch“ trennen. Stufe 1 hat mit zweitem Versuch 2/3 Rate-Chance je Schritt. Die Stichprobe lässt sich fälschen (wer x = 4 hat, tippt 2 · x = 8) und kleine ganze Lösungen lassen sich erraten.
3. Vorschlag: **Stufe 3 zuerst** – eine Heft-Aufgabe als Einstieg; Stufe 1 und 2 nur für den Teil, an dem es hakt.
4. Zwei Themen ausgebaut, je Zeile mit typischen Fehlern und Regel: Klasse 5 „18 − 3 · (4 − 9)“ (drei Denkfehler liefern dasselbe Ergebnis 3 – die Stichprobe „Wert des Teilterms“ trennt sie); Klasse 8 „Gerade durch zwei Punkte“ (keine Stichprobe nötig, m und t sind die Wegmarken).
5. Wertvollste fünf: Ansatz aufstellen · Bedingung statt Musterlösung (Aufgabe erfinden, Datensatz bauen) · Fehler-Detektiv mit Berichtigen · zwei Wege vergleichen · Heft-Kette (späte Stichprobe, Foto, Schema). Überschätzt: „App rechnet“ (Scheinverständnis), Werkzeug nach jeder Zeile (Bedienlast), Balkenmodell in Klasse 8, „Welche passt nicht?“ mit eigenem Grund, neun Bildschirme Erklärung.
6. Abgleich mit meinen Papieren: das meiste doppelt; hier besser ist die Stichprobe (gleichwertige Zeile, Lösung zurückweisen, vor/nach) und die Vielfachen-Regel bei „Aufgabe erfinden“; neu und gut sind strukturierte Päckchen, ein Bild – viele Terme, Diagramm-Lügendetektor. Bei mir weiter: Fehlbild-Rechnung, Trennaufgaben, Vorgabe `punkte`, Bedingungs-Prüfung.
7. Es fehlen: Verfahren wählen, Sonderfälle, Probe als Pflichtzeile, Darstellung, Sachaufgabe bis zum Antwortsatz, Voraussetzungs-Check, Wiederholung über Wochen, Bedienlast, Rolle des Erwachsenen.
8. Reihenfolge im Thema: Einstiegstest · kleine Sachlage ohne Verfahren · Verfahren (Stufe 1, 2) · Heft · prüfen und vergleichen · Ansatz selbst · umkehren und erfinden · mischen. Der Ansatz kommt zweimal: klein am Anfang, ganz am Ende.

**Offen:** Rest des Auftragstexts; Befunde der vier Helfer aus Denkauftrag 3.

**Nicht geprüft:** die 61 Muster und 30 Reise-Aufgaben des Helfers (nur die genannte Spitze); der Bericht „Erklären“; Bedien-Aufwand; Bau-Aufwand der Kachel-Eingabe.

**Annahmen:** typische Fehler je Zeile (Fachwissen, keine Lerndaten); Selbstbewertung zu milde; Fehlerbeispiele erst nach erstem Können.

## 2026-11-25 09:11 (Berlin) – FERTIG: Denkpapier Maßstab (Denkauftrag 3 + Ergänzung, Fragen 1–14)
Zweig `mathe-profi`, Stand `lernen-app` dc9673c. Abgelegt mit Commit ead16b5b.

**Geliefert** unter `inhalte/mathe-profi/`:
- `denkpapier-massstab.md` – vier Seiten (A4 bei 10 pt; erlaubt waren sechs), 14 Fragen, gesichert / Annahme / Meinung / Helfer-Angabe getrennt.
- `massstab_probe.py` – eigene Zuordnung der 48 Teilaufgaben (63 BE) der Tests 2023–2025 nach Tätigkeit und Inhalt, Noten-Rechnung, Erfolgsquoten 2025; Referenz der Prüfregel für zehn offene Umkehr-Muster (45 Antworten, je 8 Unsinn-Eingaben); Stichprobe 3 × 20 Übungen. Lauf „OK“.

**Kernaussagen**
1. **Zuordnung:** nur die 15 Regeln 32 % der BE, Regel plus Geometrie-Formel 10 %, Übertragen/Umkehren 19 %, Begründen 24 % (9 von 15 BE in Geometrie), Zeichnen 6 %, Ablesen 6 %, Deuten 3 %. Inhalt: Zahlen/Algebra 37 %, Geometrie/Raum 33 %, Prozent/Verhältnis/Größen 17 %, Daten 13 %.
2. **Noten:** nur Regeln → 6 / 8 / 6 BE = Note 5 / 4 / 5; mit Formeln Note 4; mit Übertragen Note 2 / 3 / 2. Erfolgsquote 2025: Regel-Aufgaben 49 %, Übertragen 16 %, Begründen 42 %.
3. **Abweichung von den Helfern:** „49 % außerhalb“ überdehnt (10 % sind Regel plus Formel); Begründen größer (24 statt 19 %); „Regeln = Note 4“ nur mit Formeln und fehlerfrei.
4. **Sechs Stränge** neben den Regeln: Formel-Koffer, Übertragen/Umkehren, Begründen, Zeichnen/Konstruieren, Daten lesen, Sachansatz. Tabellenkalkulation ist kein eigener Strang (Rangfolge und Einsetzen).
5. **Offene Umkehraufgaben:** je fünf Muster Klasse 5 und 8 mit Bedingungs-Prüfung; kleiner Bau am Server, Eingabe mit `zahl`/`luecken`.
6. **Fehler-Katalog:** fünf Prüfungen vor Übernahme; sinnvoll 55–85 Einträge statt 114.
7. **Vier Wochen:** Papier-Runde je Woche, tägliche Fünf, Heft mit Stichprobe – mit Messgrößen.
8. **Erklärungen:** zwei vorhandene (Flächeneinheiten Klasse 5, Laplace Klasse 8) umgeschrieben; es fehlen Frage vorab, Gegensatz, zweite Richtung, Probe, Mini-Aufgabe.
9. **Üben:** „gelandet“ erst mit zweitem Tag; zwei Stufe-3-Aufgaben; bei Auswahl kein zweiter Versuch; Tipp in zwei Stufen.
10. **Formen-Rangliste:** Gitterpunkte, Bedingung statt Lösung, Mehrfach-Antippen, Papier mit Kontrollzahl, Term aufstellen, im Diagramm handeln, Balken beschriften.
11. **Qualität (60 Aufgaben):** Stufen, Vielfalt, Kontexte und Distraktoren gut; schwach sind Formen (95–100 % Zahl oder Auswahl), Tipps, die die Formel nennen (8 von 20 bei Kennwerten), 7 von 60 ohne Typ, nur ein Lösungsweg.

**Hinweis an den Projektleiter (Stichprobe „nichts wörtlich“):** Im Flug `daten.kennwerte`, Etappe `mittelwert`, fragt eine Stufe-3-Auswahl-Übung nach der richtigen Rechnung für den Mittelwert zweier Zahlen und benutzt dieselben zwei Zahlen wie eine Teilaufgabe des Tests 2025. Bitte prüfen und Zahlen ändern.

**Offen**
- Befunde der vier weiteren Helfer (Lernforschung, Motivation, Erklären, Bedienung) lagen nicht vor; ich ergänze, wenn sie kommen.
- Entscheidung: vier-Wochen-Fassung so starten? Papier-Runden würde ich als Nächstes schreiben.

**Nicht geprüft**
- Ergebnisberichte 2023 und 2024 (Abruf wurde nicht freigegeben, Nutzer war nicht erreichbar); Erfolgsquoten nur 2025, aus dem Diagramm gelesen, Summe stimmt mit dem Bericht.
- Arbeitszeit, Hilfsmittel, Anteil Ankreuzen; alle Helfer-Befunde außer KI-Tutor-Studie und Lernzentrum-Studie.
- Lehrplan-Passung der zehn Umkehr-Muster; Bau-Aufwand der Formen.

**Annahmen**
- Was andere Lehrwerke besser machen (eigene Kenntnis, nicht nachgeschlagen).
- Zuordnung einzelner Teilaufgaben an Grenzen (z. B. Prozent mit Bedeutungswechsel als „Übertragen“).

## 2026-11-25 08:11 (Berlin) – FERTIG: Denkpapier Grundregeln, Fassung 2 (Denkauftrag 2 + Ergänzung)
Zweig `mathe-profi`, Stand `lernen-app` dc9673c. Abgelegt mit Commit 26348b13. **Ersetzt die Fassung von 06:56** (die kannte nur die Ergänzung; der Vorbehalt dort ist damit erledigt).

**Geliefert** unter `inhalte/mathe-profi/`:
- `denkpapier-grundregeln.md` – vier Seiten (A4 bei 10 pt), Fragen 1–10 in einem Papier, gesichert / Annahme / Meinung getrennt, je ein durchgespieltes Beispiel Klasse 5 und Klasse 8.
- `grundregeln_probe.py` – rechnet alle Beispiele der Regel-Liste nach (Zahlen, x an Stichproben, Brüche), zählt die Regeln im Aufgabentext je Klasse und den Umfang der Flüge. Lauf „OK“.

**Antworten in Kürze**
1. **Liste:** 15 Regeln für Klasse 5–10, jede mit Kindernamen, einem Satz, ihrer Grenze („gilt nicht bei …“) und Beispielen mit Zahlen, x und Brüchen: Richtung, Zeichen-Paar, Rangfolge, Verteilen, Minusklammer, Tauschen und Bündeln, Waage, Umkehren, Einsetzen und Probe, Wert bleibt, Bruchrechnen, Potenz, Stellenwert, Verhältnis, Nullprodukt. Binomische Formeln, Lösungsformel, Dreisatz sind bewusst keine eigenen Regeln.
2. **Über Algebra hinaus:** voll bei Zahlen, Algebra, Geld; gut bei Funktionen; halb bei Geometrie, Raum, Daten (Rechnen ja, Sehen und Konstruieren nein); gar nicht bei Sachaufgaben und Begründen. Quer wirken Einsetzen und Probe, Umkehren, Verhältnis, Stellenwert, Zerlegen. Vorschlag: zwei Fächer – Regeln und Arbeitsweisen.
3. **Übertrag Zahl → Variable:** Der Schritt liegt nicht beim Buchstaben, sondern bei Abschluss, mehrfacher Unbekannter, Gleichheitszeichen und Kontrolle. Zeigen mit Zwillingszeilen (Zahlen nicht ausgerechnet), Wertetabelle, Rechteck, Zahlenprobe. Im Bestand fehlt die Brücke (Minus vor Klammer an Zahlen: 8 / 0 Aufgaben in Klasse 5 / 6).
4. **Fehlbilder ↔ Regeln:** 7 von 9 zeigen auf eine Regel, 2 davon als „richtige Regel am falschen Ort“. Übrig bleiben Bedeutungsfehler (Prozent wovon? Was ist das Ganze?). Buchung auf die Regel nur bei erkanntem Fehlbild.
5. **Sichtbar:** ja, sparsam – Koffer auf Abruf mit zwei Zuständen, keine Zahlen; Etikett an der Aufgabe erst sichtbar, dann Frage, dann weg.
6. **Rollendes System:** je Flug vom Ziel her – Papier-Runde, Regel-Etiketten, Fehlbilder, Trennaufgaben, Erklärungen, Einstieg „Das kennst du schon“, Prüftor. Vor dem Flug fertig: die ersten drei und das Prüftor. Auf Vorrat lohnt nur das Regel-Paket (einmal je Regel statt je Flug).
7. **Was fehlt:** Eingangscheck Werkzeuge, tägliche Fünf (gemischt, ohne Etikett), Strang Sachaufgaben, Musterlösung im Heft-Format, Eichung von außen zweimal im Jahr, Tischkarte für den Erwachsenen.
8.–10. wie in der ersten Fassung, gekürzt: Brücke „Zahl, aber nicht ausrechnen“; „fest genug“ nach sechs Merkmalen; älteres Kind erklärt nur als freiwilliges Angebot mit Gegenrolle.

**Offen:** Entscheidungen von Nutzer und Projektleiter – Liste so übernehmen? Sichtbarkeit? Regel-Paket als erster Auftrag?

**Nicht geprüft**
- LehrplanPLUS je Regel, besonders Klasse 9 und 10; Vollständigkeit der Liste.
- Aufwand je Flug (Schätzung, nicht gemessen).
- Die Textzählung erfasst Regeln im Rechenweg nicht.
- Ob die Bruch-Zeichen (½, ⅔) in der App sauber dargestellt würden – im Papier nur zur Kürze.

**Annahmen**
- Welche Fehler typisch sind; Anteil der Regel-Fehler (aus 9 Fehlbildern dreier Flüge hochgerechnet).
- „Fest ab Klasse“ nach dem Bestand, nicht nach dem Lehrplan.

## 2026-11-25 06:56 (Berlin) – FERTIG: Denkpapier Grundregeln
Zweig `mathe-profi`, vorher mit `lernen-app` dc9673c zusammengeführt. Abgelegt mit Commit 630836d4.

**Vorbehalt:** Der Text von Denkauftrag 2 (Fragen 1–7) hat den Mathe-Profi-Chat nicht erreicht – nur die Ergänzung mit den Fragen 8–10. Grundlage für den Rest ist der Protokoll-Eintrag „Grundregeln schweben über den Themen“ in `inhalte/AUFTRAEGE.md`. Falls die Fragen 1–7 anderes verlangen: bitte nachreichen, ich ergänze.

**Geliefert** unter `inhalte/mathe-profi/`:
- `denkpapier-grundregeln.md` – drei Seiten (A4 bei 10 pt), gesichert / Annahme / Meinung getrennt; eine Regel („Minus vor der Klammer“) durchgehend von Klasse 5 bis 8.
- `grundregeln_probe.py` – Zählung im Aufgabentext je Klasse und die Rechnungen der Brücke. Lauf „OK“.

**Kernaussagen**
1. Die Regeln sind dieselben; der Schritt liegt nicht beim Buchstaben (Klasse 5 rechnet im Flug „Einfache Gleichungen“ schon mit x). Er hat drei Teile: Am Ende bleibt ein Ausdruck stehen; die Unbekannte kommt mehrfach vor, Rückwärtsrechnen geht nicht mehr; „=“ heißt „gleich viel wert“. Dazu fällt das Nachrechnen weg, Ersatz ist die Zahlenprobe.
2. Brücke: „Zahl, aber nicht ausrechnen“, in sechs Stufen. Im Bestand fehlt sie: Minus vor Klammer an Zahlen 8 Aufgaben in Klasse 5, 0 in Klasse 6, dann 38 mit Buchstaben in Klasse 7; Faktor vor Klammer 14 / 0 / 128.
3. Korrektur am Beispielpaar: 9 − (−5) trägt das Vorzeichen; das Fundament der Minusklammer ist „eine Differenz abziehen“, 20 − (8 − 3).
4. 13 Grundregeln für Klasse 5 und 6, jede mit ihrer Grenze („gilt nicht bei …“). „Fest genug“ nach sechs Merkmalen (erster Versuch, gemischt, verteilt, Brückenform, ohne Regel-Fehlbild, auf Papier); der Stand kann wieder fallen.
5. Älteres Kind erklärt: als fester Baustein nein, als freiwilliges Angebot ja – Erklär-Karte an Zahlen, Gegenrolle „Zahlenprüfer“ für das jüngere Kind, Hinweis an den Erwachsenen für den passenden Moment.

**Mögliche Folgearbeit (Meinung, kein Auftrag):** Brücken-Aufgaben der Stufe 3 für Klasse 5 und 6 mit den vorhandenen Formen (Muster M2 und M3 aus `auftrag3.md`); Regel-Etikett am Aufgabenmuster im Generator.

**Offen:** Text von Denkauftrag 2; Entscheidung des Nutzers, ob Regeln für die Kinder sichtbar werden.

**Nicht geprüft**
- LehrplanPLUS je Regel; Vollständigkeit der Regel-Liste.
- Ob Klasse 6 im Unterricht die Klammerregeln an Brüchen übt.
- Die Zählung liest nur den Aufgabentext, nicht den Rechenweg.

**Annahmen**
- Welche Fehler typisch sind (Fachwissen, nicht aus Lerndaten).
- Zuordnung der Regeln zu Klassen nach dem Bestand.

## 2026-11-25 05:15 (Berlin) – FERTIG: Denkpapier Diagnose
Zweig `mathe-profi`, vorher mit `lernen-app` edb6b86 zusammengeführt (enthält d00cf04). Abgelegt mit Commit 5bedf8a.

**Geliefert** unter `inhalte/mathe-profi/`:
- `denkpapier-diagnose.md` – drei Seiten (A4 bei 10 pt), sechs Fragen, gesichert / Annahme / Meinung getrennt, je ein durchgespieltes Beispiel Klasse 5 und Klasse 8.
- `fehlbild_probe.py` – Nachweis zu Frage 1 an den vorhandenen Aufgaben (nur Inhalte). Lauf „OK“.

**Kernaussagen**
1. Fehlbilder (das Ergebnis, das ein bestimmter Denkfehler liefert) lassen sich je Muster mitberechnen: Ganze Zahlen ± 49 von 59 Aufgaben mit eindeutigem Fehlbild, Prozent 93 von 93. 69 % aller Aufgaben haben schon `c`; es fehlt eine Liste `fehlbilder` je Muster.
2. Ein Fehlbild ist noch keine Diagnose. Regel: dasselbe Fehlbild bei 2 von 3 Trennaufgaben.
3. Rückfrage „Wie hast du gerechnet?“ taugt nur als zweites Mittel. Besser: Kontrollzahlen (Zwischenergebnis nach der Rechnung im Heft abfragen, mit der vorhandenen Lücken-Form).
4. Erklär-Leiter in fünf Stufen; zurück zur Voraussetzung erst nach erneut 2 von 3 falschen Trennaufgaben, über einen Zeiger je Fehlbild auf eine Etappe.
5. Beste Formen für den Übertrag auf Papier: Lückenweg mit abnehmender Hilfe, Heft mit Punkteschema plus Kontrollzahlen, Papier-Runde in Zeit.
6. Dauer trennt „geraten“ von „versucht“ und „flüssig“ von „mühsam“, sagt aber nichts über Verstehen.
7. Zu optimistisch ist die These bei: Fehler = Denkfehler, „einfacher erklären“ ohne Boden, 80/89 % als Maßstab, Darstellung in Schulaufgaben, Rückmeldung der Kinder, zwei Kinder als Datenbasis.

**Vorgeschlagene Reihenfolge (Meinung):** Papier-Runde in Zeit · Fehlbilder mit Trennaufgaben für drei Flüge · Kontrollzahlen · Erklär-Leiter Stufen 0–2 · Dauer speichern.

**Offen:** Entscheidung von Nutzer und Projektleiter, ob und in welcher Reihenfolge daraus Aufträge werden.

**Nicht geprüft**
- Bayerische Korrekturpraxis und Punkteschemata; das neue Prüfmaterial im Repo.
- Vollständigkeit der Denkfehler-Listen.
- Die Probe zählt „eindeutig“ nur unter den aufgeschriebenen Denkfehlern.

**Annahmen**
- Welche Denkfehler typisch sind (Fachwissen, nicht aus Lerndaten).
- Abfall der Trefferquote auf Papier; milde Selbstbewertung; Grenzen der Handschrift-Auswertung ohne Netz.

## 2026-11-25 02:40 (Berlin) – FERTIG: Auftrag 3 (Musterstapel Weg-Aufgaben)
Zweig `mathe-profi`, vorher mit `lernen-app` 205ba5c2 zusammengeführt.

**Entscheidungen des Nutzers (25.11., 02:10):** Reihenfolge aus Auftrag 2 bestätigt (vorab Weg-Aufgaben ohne Bau · Bau 1 `punkte` · Bau 2 `markieren` als Mehrfach-Auswahl · Bau 3 falsche Antwort als Bild). `punkte` zuerst nur in Übungen, nicht im Flug-Test, bis die Fehltipp-Quote mit dem Testkind gemessen ist. Mathe-Profi darf die Versuchsdaten lesen (nur Summen, ohne Namen). Der Vorname in `inhalte/AUFTRAEGE.md` soll vom Projektleiter bereinigt werden.

**Geliefert** unter `inhalte/mathe-profi/`:
- `auftrag3.md`: 6 Muster für Weg-Aufgaben mit Prüfregeln (M1 Erster Schritt, M2 Lücke im faulen Weg, M3 Welcher Weg stimmt, M4 Fehlerzeile, M5 Nächster Strich, M6 Freier Überschlag), Mengen- und Regelvorschlag, 20 Musteraufgaben für `zahlen.rechengesetze` (Etappen `vorteil`, `differenz_summe`, `verteilen`, `kopfrechnen`, `ueberschlag`, `schriftlich_geteilt`).
- `nachrechnen3.py`: jede Aufgabe auf zwei Wegen (im Skript und mit `rechne` aus `tools/inhalt_pruefen.py`), Musterregeln, Antwortform mit `pruefe_antwort` – Lauf „OK“, 0 Fehler, 0 Hinweise. Erzeugt `aufgaben-auftrag3.json`.
- Nur vorhandene Antwortformen: 10 `auswahl` (4 mit `tabelle`), 5 `luecken`, 3 `markierung`, 2 `zahl` (1 mit `toleranz`). Kein Bau nötig.

**Auftrag an den Aufgaben-Ersteller (über den Projektleiter):** nach den Mustern in `auftrag3.md` Abschnitt 1 je Etappe auf 6 Weg-Aufgaben auffüllen (16 fehlen), dafür gleich viele gleich gebaute „Rechne geschickt“-Zahlkarten streichen. Ich prüfe eine Stichprobe von 8.

**App-Wunsch (klein):** „gelandet“ in diesen sechs Etappen erst, wenn mindestens eine Weg-Aufgabe im ersten Versuch richtig war. Braucht ein Kennzeichen an der Aufgabe; Vorschlag Feld `weg: true` (steht in den Datensätzen). Form des Kennzeichens entscheidet der Projektleiter.

**Offen**
- Vornamen-Bereinigung in `inhalte/AUFTRAEGE.md` (Projektleiter).
- Frage aus Auftrag 2 an den Projektleiter: Aufwand für verkettete Karten und für quadratische Kästchen in `lernKoordinaten` mit Graphen.
- Die Aufgaben sind nicht in `zahlen.rechengesetze.json` eingebaut.

**Nicht geprüft**
- Ganze Themen-Datei mit `tools/inhalt_pruefen.py` (erst nach dem Einbau möglich).
- Umbruch der Tabellen mit langen Zeilen (S1, S2) am Handy.
- Ob die App bei `zahl` mit `toleranz` nach richtiger Schätzung den genauen Wert zeigt.

**Annahmen**
- Alle „häufigsten falschen Antworten“; 15 % Toleranz (M6) und 30-%-Grenze (M5) von mir gesetzt.
- Versuchsdaten gesichtet; Ergebnisse stehen nach Teamregel nicht im Repo und gingen direkt an den Nutzer.

## 2026-11-25 02:05 (Berlin) – FERTIG: Auftrag 2
Neuer Mathe-Profi-Chat (Nachfolger). Zweig `mathe-profi`, vorher mit `lernen-app` 4351182 zusammengeführt.

**Geliefert** unter `inhalte/mathe-profi/`:
- `auftrag2.md`: (1) Auftrag 1 neu geprüft – Zahlen nachgezählt, beide Flug-Bewertungen, 4 Erklärungen, 12 Aufgaben je mit Urteil; (2) 5 Formen und 22 Ideen nach Lernen je Aufwand, 10 unklare Prüfregeln, 6 Lücken; (3) eigene Reihenfolge; (4) bau-fertige Vorgabe für den Antworttyp `punkte` (Gitterpunkte setzen); (5) 20 Musteraufgaben: 10 Klasse 5 (`geometrie.grundbegriffe`), 10 Klasse 8 (`funktionen.linear`).
- `nachrechnen2.py`: Referenz der Prüfregel (`bewerte`), jede Lösung auf zwei Wegen, 39 typische Fehler und je 12–13 Unsinn-Antworten gegen die Regel, Nachweise zu den Befunden. Lauf „OK“. Erzeugt `aufgaben-auftrag2.json`.
- `entwurf-punkte.html`: alle 20 Aufgaben zum Anklicken, mit zweitem Versuch, Fehlermuster und Lösungsbild.

**Wichtigste Befunde**
1. „Geschickt rechnen wird nie geprüft“ stimmt so nicht: 28 von 105 Übungen der vier Etappen fragen den Weg schon ab. Weg-Aufgaben, Fehlerzeile und Überschlag am Zahlenstrahl gehen **heute** mit `auswahl`, `luecken`, `tabelle`, `markierung`, `zahl` + `toleranz` – ohne Bau.
2. Fehler in der Ablage: Regel `auf_gerade` mit Toleranz 0,25 nimmt falsche Punkte an (y = x/4: (1 | 0) gilt als richtig). B4 Schritt 6 liefert bei negativem Schnittpunkt das falsche Vorzeichen. R1 hat zwei vertretbare Antworten. R4 und L4 wiederholen das Beispiel der Erklärung; bei R4 liegt die Lösung in der Skalenmitte. Kästchengröße im alten Entwurf falsch berechnet (22 statt 28 Einheiten).
3. Sicherheits-Wette „nur Bonus“ sagt nichts aus (immer „sicher“ lohnt sich).

**Reihenfolge (Meinung, begründet in Abschnitt 3):** vorab ohne Bau Weg-Aufgaben mit vorhandenen Formen · Bau 1 `punkte` · Bau 2 `markieren` als Mehrfach-Auswahl · Bau 3 falsche Antwort als Bild (nutzt die Zeichen-Ebene von Bau 1). Es warten: Schieber, Zuordnung, Reihenfolge, Term-Rechner, Wette, verkettete Karten.

**App-Wunsch (für den Projektleiter):** Antworttyp `punkte` nach `auftrag2.md` Abschnitt 4: Server `schule.antwort_bewerten` (Regeln `menge`, `gerade`; Muster `vertauscht`, `vorzeichen`, `ein_punkt`, `verschoben`; exakt, ohne Toleranz), `lernAufgabe`/`lernKoordinaten` (quadratische Kästchen, Pfeil-Knöpfe), `lernAntwortText`, `TYPEN` und 7 Inhaltsregeln in `tools/inhalt_pruefen.py`.

**Offen**
- Entscheidung des Nutzers zur Reihenfolge.
- Frage an den Projektleiter: Aufwand für verkettete Karten (zwei Antworten in einer Karte) und für quadratische Kästchen in `lernKoordinaten` mit Graphen.
- Muster für die Weg-Aufgaben ohne Bau (Platz 0) sind benannt (R2, R6, A6, „nächster Strich“), aber noch nicht als eigener Stapel ausgearbeitet.

**Nicht geprüft**
- Datenbank (Stand der Aufgaben, Versuche der Kinder).
- Die 20 Aufgaben mit `tools/inhalt_pruefen.py` (kennt `punkte` nicht).
- Entwurf nur im Programm-Browser (360/820/1280 px, hell/dunkel, alle 20 Aufgaben durchgespielt), nicht mit echtem Finger.
- Lehrplan-Passung von K7 (Lot auf schräge Gerade) und K9 (schräges Quadrat) als Stufe 3 in Klasse 5.

**Annahmen**
- Alle „häufigsten falschen Antworten“ (keine Versuchsdaten).
- Kartenbreite am Handy etwa 300 px → 23 px je Kästchen bei 10 Rasterschritten.
- Kein Council-Vorgang nötig für Ablage-Dateien im eigenen Ordner.

**Hinweis:** `inhalte/AUFTRAEGE.md` auf `lernen-app` enthält den Vornamen des Nutzers (181 Stellen), der alte Commit 39545b4 auf `mathe-profi` einmal im Postfach. Das Repo ist laut `inhalte/rollen/README.md` öffentlich. Nicht meine Datei – nur gemeldet.

## 2026-11-25 (Adelaide) – FERTIG: Ideen-Sammlung
Geliefert: `inhalte/mathe-profi/ideen.md` – 22 Ideen in vier Gruppen (7 Aufgabenformen, 8 Aufgabenarten, 4 Rückmeldungs-Ideen, 3 Motivation/Lehrer), je mit Beispiel, Lerngewinn, Prüfregel und Aufwand; Übersichtstabelle, Umsetzungs-Reihenfolge (Meinung), verworfene Ideen, 4 Fragen zur Besprechung.
Offen: Besprechung mit dem Nutzer, was umgesetzt wird. Nichts beauftragt.
Nicht geprüft: Ausgearbeitet mit Datensätzen sind nur F1–F5 (`auftrag1.md` D). Die übrigen Ideen haben nur je ein Beispiel; deren Lösungen sind per Programm nachgerechnet (Mach 100, Zahlen-Steckbrief, Wertetabelle, Rundungsbereich), Prüfregeln aber nicht in Code umgesetzt.
Korrektur: Das Chat-Beispiel „3, 5, 7, 8 → 100“ vom 24.11. hat keine Lösung; ersetzt durch 3, 4, 5, 8.

## 2026-11-24 19:30 (Adelaide) – FERTIG: Auftrag 1
Geliefert unter `inhalte/mathe-profi/` (Zweig `mathe-profi`, von `lernen-app` 8b0b83b2):
- `auftrag1.md`: Liste der heutigen Antwortformen (zahl, auswahl, luecken, markierung, text; nur 10,7 % der Aufgaben mit Bild, in keinem kann das Kind etwas tun) · Bewertung A von Kl. 5 „Rechengesetze“ (Rom, 548 Bordkarten) und Kl. 8 „Lineare Funktionen“ (445) · 4 Erklärungen (B) · 12 Aufgaben (C), davon 8 ohne reines Zahl-Tippen · 5 neue Aufgabenformen (D) mit Beispiel-Datensätzen und Prüfregeln: markieren, schieber, punkte, zuordnung, reihenfolge · Top 3 Änderungen.
- `nachrechnen.py`: alle Lösungen zweifach nachgerechnet (Lauf „OK“); erzeugt beim Lauf `aufgaben-auftrag1.json` mit den 12 Datensätzen.
- `entwurf-formen.html`: alle 5 Formen zum Anklicken, nur Antippen, getestet bei 360 und 820 px.
- `rolle.md`.

Wichtigste Befunde: (1) „Geschickt rechnen“ wird in Rom nur über das Ergebnis geprüft (79 Zahl-Aufgaben). (2) In „Lineare Funktionen“ zeichnet das Kind nie eine Gerade. (3) 19 von 46 Lage-Aufgaben sind derselbe Vierer – Raten lohnt.

Offen / App-Wunsch: neue Antworttypen D1–D5 brauchen Server (`schule.antwort_bewerten`), `lernAufgabe`/`lernAntwortText`, `tools/inhalt_pruefen.py` (TYPEN), `v_y` der Expeditionen. Empfohlene Reihenfolge: D1, D2, D3, D4, D5.
Nicht geprüft: Datenbank-Stand (nach Teilung), `inhalt_pruefen.py` für die neuen Aufgaben, Lehrplan-Zuordnung der Geradenscharen; „häufigste falsche Antwort“ ist Annahme, nicht aus Versuchsdaten.
