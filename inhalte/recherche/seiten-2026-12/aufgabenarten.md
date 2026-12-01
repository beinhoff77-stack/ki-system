# Aufgabenarten auf realmath.de und Vergleich mit unserer App (Stand 2026-12-01)

Kennzeichnung: **[G]** gelesen (WebFetch, Seite oder Repo-Datei), **[E]** Einschätzung/Meinung von mir, **[?]** nicht erkennbar. Alle Beschreibungen in eigenen Worten; keine Aufgabentexte oder Lösungen übernommen. Alle realmath-Adressen beginnen mit https://realmath.de/Neues/ .

## 0. Was schon vorliegt (nicht doppelt gemacht)

| Datei (unter /home/claude/ki-system/inhalte/) | Stand | Kernaussage |
|---|---|---|
| `recherche/tief-10-erklaeren-aufgabenformen.md` | 25.11.2026 | Katalog von 12 neuen Aufgabenformen jenseits Zahl/Auswahl (Gegenbeispiel nennen, Punkte im Gitter, Diagramm lesen/ergänzen, Tabellenkalkulation, Begründungs-Puzzle, Immer/manchmal/nie, Fehler markieren, Zahl auf Strahl, Wertetabelle, Kartenpaare zuordnen, Winkel einstellen). Bewertet je Form Prüfbarkeit und 360-px-Tauglichkeit. realmath kommt dort nicht vor. |
| `recherche/tief-12-ideensammlung-aufgaben.md` | 25.11.2026 | 61 Aufgaben-Muster (Z1–Z10, AL1–AL10, G1–G9, GE1–GE8, FR1–FR9, D1–D8, FU1–FU7), Top-20-Liste. Befund: es fehlen offene Antworten mit Bedingungsprüfung, Begründen mit Struktur, Geometrie ohne Formel, Daten aus eigener Erhebung, Struktur-Aufgaben (Päckchen, Mauern, Rechendreiecke), Spiele. |
| `recherche/sucher-a-deutsch.md` (Z. 29, 164) | 25.11.2026 | realmath.de nur genannt; „Suchtreffer ohne verwertbare Detailseiten“. **realmath war nie ausgewertet.** |
| `pruefmaterial/rs/katalog.md`, `…/rs/auswertung.md` | 22.11.2026 | 125 Arbeiten RS Bayern, 1389 Einzelaufgaben, nach Stoff-Klasse 7/8. Aufgabenformen amtlicher Tests siehe Abschnitt 3. |
| `pruefmaterial/gym/katalog.md`, `…/gym/auswertung.md` | 22.11.2026 | 53 Arbeiten Kl. 5, 73 Arbeiten Kl. 8 (Gym und artverwandt); Formen-Lücken Kl. 5/8. |
| `plan/aufgabentypen-auswahl.md`, `plan/form-takt.md`, `plan/bedingung-format.md`, `plan/fehlerkarten.md` | 25.–28.11.2026 | Entscheidung für 20 neue Aufgabentypen, Takt „jede 3. Aufgabe neue Form“, Antworttyp `bedingung`, Fehler-Bordkarten. |

Folge: **Neu ist hier nur** der realmath-Katalog (Abschnitt 2), der Vergleich mit der App-Ist-Lage (Abschnitt 4) und der Abgleich mit den Ideenlisten (Abschnitt 5).

## 1. Methode und harte Grenzen (wichtig für die Belastbarkeit)

- Abrufe: 90 WebFetch-Aufrufe insgesamt (Teil 1 und 2); keine Downloads, kein Skript, kein curl. 24 Aufrufe scheiterten mit „client_error“ (nicht umgangen, nicht wiederholt). Viele der gescheiterten Adressen stammten aus den Titellisten der Klassenübersichten; die Listen wurden vom Abrufwerkzeug zusammengefasst und enthalten möglicherweise ungenaue Adressen [E].
- **WebFetch liefert eine Textfassung ohne Skript.** Bei realmath sind die Übungen JavaScript-Oberflächen. Gesichert sichtbar sind: Anleitungszeile, Knöpfe („prüfe“, „neu“, „Tastatur freigeben“, teils „löse“, „Umform-prüf“, Hilfe-Symbol), Punkteziel, Bild-/Feldtyp-Hinweise. **Nicht sichtbar** sind fast überall: Verhalten bei falscher Antwort, Punktevergabe, Hilfetexte, Aussehen. Diese Felder stehen unten als [?]. Wer das genau wissen will, muss die Seiten von Hand im Browser durchspielen (Test-Skript des Auftraggebers).
- Geöffnete Übungsseiten mit Inhalt: Kl. 5: 8, Kl. 6: 8, Kl. 7: 9, Kl. 8: 9, Kl. 9: 6, Kl. 10: 4 (zusammen 44). **Das Ziel „mindestens 10 je Klasse“ ist für Kl. 5–8 knapp (8–9), für Kl. 9 und 10 nicht erreicht**, weil die Seite viele Abrufe ablehnte. Für 9/10 stützt sich der Katalog zusätzlich auf die schon vorhandene Vorarbeit `/home/claude/arbeit/realmath/bestand.md`.
- Nicht erreichbar/gescheitert u. a.: Kl. 6 `ganzezahlen/zahlenmauer01`; Kl. 8 `summenterme/addundsub01`, `terme/termquiz`, `gleichungen/gleichungvar1`, `hyperbel/hyperbelquiz`, `linfkt/besondere-geraden-aufg2`, `extrem/extremwert001`; Kl. 9 `parabueb/parabelzeichnen`, `parabelmemory1`, `pythaueb/pythagoras1`, `dreieck/dreiecksflaeche`, `reellezahlen/radizieren1`, `wurzel/wurzelgleichung01`, `zentrischestreckung/bestimmeps`; Kl. 10 `exponentialfunktion/exponentialquiz`, `exponentialuebung`, `trigonometrie/sinuswerte`, `trigo/eisico`, `10zwo/ap2003a1/ap2003a1`, `wachstum/zinseszins`. Die Abschlussprüfungs-Seiten (Kl. 10) konnten deshalb nicht untersucht werden.

## 2. Katalog der Aufgabenarten bei realmath (24 Einträge)

Gemeinsame Rahmenmerkmale (alle gelesenen Seiten, sofern nicht anders vermerkt) [G]:
- Eine Übung = eine eigene Seite mit fester Adresse. Zwei Grundknöpfe: **prüfe** (Prüfung nur auf Knopfdruck) und **neu** (neue Zufallsaufgabe; die Aufgabe wird beim Seitenaufruf erzeugt). Keine Anmeldung sichtbar.
- Punkte/Rang: Fast jede Seite fragt, ob man ein Punkteziel schafft (gesehen: 199, 245, 275, 285, 290, 295, 299, 385, 395, 400, 495). Eine „Champion“-Rangstufe wird genannt. **Wie Punkte vergeben werden, ist nirgends lesbar [?].**
- Stufen: in Titeln „Level 1/2/3“, „Profi“, „TopProfi“, „Champion“ (nach Titeln; z. B. Mauer-Gleichung -1-/-Profi-/-Champion-).
- Eingabe: Schalter „Tastatur freigeben“ (Bildschirmtastatur für Zahlen und Terme) fast überall dort, wo getippt wird.
- Rückmeldung bei falscher Antwort, zweiter Versuch, Lösung zeigen: **[?] auf keiner Seite lesbar**, außer bei A7 (Zeilenprüfung, siehe dort).

Format je Eintrag: Name · Ablauf · Rückmeldung · Zufall/Hilfen · gesehen für · Beispiele · Stärken/Schwächen [E].

### A1 Zahlenmauer und Pyramide
- Ablauf: Mauer oder Pyramide aus Steinen; zwei Nachbarn ergeben den Stein darüber (Summe, bei Varianten Differenz, Produkt, Quotient). Einige Steine fehlen und werden getippt. Eine Aufgabe je „neu“-Klick, Schritt für Schritt von unten nach oben.
- Rückmeldung: auf Knopf „prüfe“ [G]; Inhalt der Rückmeldung [?].
- Zufall: ja (beim Aufruf erzeugt). Hilfen: Bildschirmtastatur. Stufen: Level 1, 2, Profi, TopProfi (nach Titeln).
- Gesehen: Kl. 5 Addition (6 Steine), Kl. 6 Dezimal- und Bruch-Pyramide, Kl. 7 rationale Zahlen, Kl. 8 Term-Pyramide (acht Zellen unten, Tastatur), Kl. 7 „Mauer-Gleichung“ (Mauer ergänzen, daraus Gleichung aufstellen, nach x lösen, Ziel > 275 Punkte).
- Adressen: Klasse5/addieren/zahlenmaueraddnat6a.php · Klasse6/bruadd/pyramideaddbruch.php · Klasse8/summenterme/pyramidesum.php · Klasse7/gleichungen/gleichmauer01.php
- Stärken [E]: Struktur und Rechenfertigkeit, endloser Nachschub, gleiche Form über sieben Jahrgänge (Wiedererkennung). Schwächen [E]: Wert liegt im Rechentraining; Lösungsstrategie (von unten nach oben) wird nicht verlangt zu begründen.

### A2 Memory (Kartenpaare)
- Ablauf: Kartenfeld; Klick auf eine „realmath-Karte“ deckt eine Zahl oder einen Term auf; passende Paare finden (z. B. Römische Zahl ↔ Zahl, Quadratzahl ↔ Wurzel, Bruch ↔ Dezimal, Term ↔ Term, Parabel ↔ Gleichung nach Titeln). Knopf „neu“ startet neu.
- Rückmeldung: [?]; Punkteziel 199–245 sichtbar. Kartenzahl, Zeitlimit, Fehlversuch-Abzug [?].
- Zufall: nach Titeln mischbar [?]. Hilfen: Hinweis „auf die Rechenart achten“ beim Term-Memory; kurze Erklärung zu gleichartigen Termen auf der Seite.
- Gesehen: Kl. 5 Römische Zahlen/Dual/Quadratzahlen/Einmaleins; Kl. 6 Bruch↔Dezimal (viele Stufen: Zehntel, Fünftel, Achtel, Profi); Kl. 8 Terme, Quadratzahlen; Kl. 9 Wurzeln, Parabeln.
- Adressen: Klasse5/dual/roemischmemory1.php · Klasse6/bruchteil/memorydivbruch.php · Klasse8/terme/memoryterm01.php · Klasse9/wurzel/wurzelmemory1.php
- Stärken [E]: motivierend, gut zum Automatisieren fester Paare (Quadratzahlen, Wurzeln, Bruch↔Dezimal). Schwächen [E]: Ratenspiel möglich; prüft Wiedererkennen, kein Rechenweg, kein Verstehen; Lernwert niedrig bei Themen ohne feste Paare.

### A3 Zuordnen durch Ziehen (Drag & Drop)
- Ablauf: Eine Tabelle mit vier Vorgaben (z. B. gemischte Zahlen oder gemeine Brüche) und sechs erzeugten Gegenstücken; jedes Gegenstück wird per Ziehen neben seinen Partner gelegt; Pfeil „↑“ macht eine Zuordnung rückgängig. Knöpfe „prüfe“, „neu“ und **„löse“** (zeigt vermutlich die Lösung; Funktion nicht erklärt [?]).
- Rückmeldung [?]. Zufall: ja. Hilfe: ein Beispiel im Anleitungstext.
- Gesehen: Kl. 6 Bruch↔Dezimal, unechte Brüche ↔ gemischte Zahlen.
- Adressen: Klasse6/dezimalzahlen/bruch-dezimal.php · Klasse6/kuerzen/gemischt-unecht.php
- Stärken [E]: mehr Zuordnungen als Zufallsraten (6 auf 4 mit Überhang); „löse“-Knopf erlaubt Lernen aus der Lösung. Schwächen [E]: am Handy wegen Ziehen heikel; kein Fehlerhinweis erkennbar.

### A4 Zuordnen/Auswählen durch Anklicken (Quiz)
- Ablauf: Bild (Graph, Behälter, Zahlenstrahl-Lösungsmenge, Viereck) und 4 Antwortmöglichkeiten oder Kästchen; Kind klickt die passende Antwort bzw. verbindet Behälter und Füllgraph; „prüfe“/„neu“. Teils Mehrfachauswahl (Vierecke: mehrere Antworten können richtig sein).
- Rückmeldung [?]. Zufall: ja (nach „neu“).
- Gesehen: Kl. 7 Lösungsmengen von Ungleichungen (vier Antworten, ankreuzen), Ortslinien-Quiz (Level 1, in Text- und Formelschreibweise), Kl. 8 Füllgraphen (Behälter ↔ Graph, Ziel 385 Punkte), Viereck-Eigenschaften (Mehrfachwahl), Kl. 10 Logarithmus-Graphen A–D ↔ Gleichung.
- Adressen: Klasse7/ungleichung/ungleichloes.php · Klasse7/ortslinien/lp-ortslinie01.php · Klasse8/relation/fuellgraphen01.php · Klasse8/vierecke/vierquiz.php · Klasse10/logarithmusfunktion/logarithmusquiz.php
- Stärken [E]: Darstellungswechsel (Graph ↔ Gleichung ↔ Situation) ist stark für Verstehen; Mehrfachwahl vermeidet „eine Antwort ist richtig“-Raten. Schwächen [E]: Auswahl, Wiedererkennen.

### A5 Marker verschieben (Zeichnen durch Ziehen oder Pfeiltasten)
- Ablauf: Auf dem Bild liegen farbige Punkte/Ringe/Spitzen; das Kind verschiebt sie mit Maus oder Pfeiltasten (feine Schritte) so, dass die Darstellung stimmt; „prüfe“/„neu“. Teils Umschalter „Lernmodus/Übungsmodus“ (Vektor).
- Rückmeldung: [?]; Toleranz bei der Prüfung [?].
- Gesehen: Kl. 5 Werte in Säulendiagramm eintragen (3 Marker blau/rot/grün), „Falsches Diagramm“ (Ablese-Kreuz „×“), Kl. 6 Streifendiagramm (Längen verändern), Kl. 7 Vektor zeichnen, Boxplot zeichnen (3 farbige Ringe, Hilfe-Symbol), Kl. 8 Ursprungsgerade nachzeichnen (Punkt B, Ziel 299), Kl. 9 Bildpunkt/Bilddreieck bei zentrischer Streckung (Punkte A′ B′ C′ mit Pfeiltasten), nach Vorarbeit auch Parabel-Scheitel.
- Adressen: Klasse5/diagramm/saeulendiagramm02a.php · Klasse7/stochastik/boxplotzeichnen.php · Klasse7/vektor/vektorzeichnen.php · Klasse9/zentrischestreckung/zent-dreieck-1a.php
- Stärken [E]: echtes Zeichnen/Konstruieren mit Messprüfung; deckt die Lücke „zeichnen“ (9–18 % der Prüfungsaufgaben, siehe Abschnitt 3). Schwächen [E]: Handy, Genauigkeit, Pfeiltasten-Gefummel; der Rechenweg wird nicht gezeigt.

### A6 Zahl oder Term eintippen (Einzelfeld, Raster, Tastatur)
- Ablauf: Aufgabe erzeugt, Kind trägt Zahl, Term, Bruch oder Prozent in Felder oder ein Raster ein (z. B. Term zu einem Quadrat ergänzen, Logarithmen zusammenfassen, % in Feld, Kürzungszahl, Massen umrechnen). Meist eine Antwort je Aufgabe; Variante mit mehreren Zeilen.
- Rückmeldung [?]. Hilfen: Bildschirmtastatur mit Formelsymbolen, bei Massen eine Merktabelle auf der Seite, Beispiel als Bild, Hilfe-Symbol (Binome), Lösungsbeispiele als Bild unten.
- Gesehen: Kl. 6 Massen, Prozent aus Diagramm; Kl. 7 Zehnerpotenzen („Wähle richtig“, Ziel 285); Kl. 8 Binome 1. Formel (Raster, Ziel 295); Kl. 10 Logarithmus-Gesetze (Raster, Ziel 299), Kl. 9 Sinus-Gleichung (Anzahl, dann Lösungen auf eine Stelle).
- Adressen: Klasse6/dezimal/massen01.php · Klasse8/binome/binomevar01a.php · Klasse10/logarithmusfunktion/logarithmus-rechnen-1.php · Klasse10/tangens/goniosin01.php
- Stärken [E]: freie Eingabe von Termen (nicht nur Zahl). Schwächen [E]: nur Endergebnis prüfbar [?].

### A7 Umformzeilen mit Sofortprüfung je Zeile (Gleichung lösen)
- Ablauf: Die Gleichung steht oben; das Kind schreibt jede Umformung als eigene Zeile hinter ein Äquivalenzzeichen ⇔, bis die Lösungsmenge „L = { }“ steht (Grundmenge angezeigt). **Knopf „Umform-prüf“ prüft jede Zeile sofort**; „prüfe“ prüft die Lösungsmenge; „neu“; 9 verschiedene Gleichungsarten in einer Übung (Hinweis „0-Fehler-Durchlauf“).
- Rückmeldung: Zeilenprüfung auf Knopfdruck [G]; was bei einem Fehler erscheint [?]; vollständiger Lösungsweg gezeigt? [?].
- Zufall: ja. Hilfen: Tastatur; Hilfe-Symbol nicht erkennbar. Stufen: „Level -1-“, Ziel 290 Punkte.
- Gesehen: Kl. 7/8 Gleichungen (Seiten gleichung.php, gleichungvar0.php).
- Adressen: Klasse7/gleichungen/gleichung.php · Klasse8/gleichungen/gleichungvar0.php
- Stärken [E]: prüft den **Rechenweg**, nicht nur das Ergebnis; erste falsche Zeile wird findbar. Das ist laut Repo der Wunsch „Zeilenprüfer“ (`recherche/tief-4-rechenweg-ki-tutor.md`). Schwächen [E]: nur auf Knopfdruck, kein erklärender Hinweis erkennbar.

### A8 Mehrschritt-Felder (Verfahren durchlaufen)
- Ablauf: Eine Anleitung in vier Schritten; Felder für a, b, c bzw. p, q, die Diskriminante D, eine Auswahl „Anzahl der Lösungen“, dann Felder für die Lösungsmenge (je nach Fall keine, eine oder zwei). Hilfe-Symbol mit Lösungshinweisen. „prüfe“/„neu“, Ziel 275 Punkte.
- Rückmeldung: Zwischenschritte einzeln oder nur am Ende geprüft [?].
- Gesehen: Kl. 9 pq-Formel, abc-Formel, Kl. 10 Sinus-Gleichung.
- Adressen: Klasse9/quadgleich/pqformel0.php · Klasse9/quadgleich/abcformel00.php
- Stärken [E]: Gerüst, das das Verfahren sichtbar macht; Fall „keine Lösung“ wird eigens abgefragt. Schwächen [E]: nach Schema, wenig Verstehen.

### A9 Fehlersuche bei zwei erfundenen Schülern (Paul und Paula)
- Ablauf: Zwei Namen mit je sieben Aufgaben und unterschiedlichen Ergebnissen; Kind soll herausfinden, wer sich verrechnet hat, und „markiert den Fehler“ in einer Tabelle mit leeren Zeilen (Ungleichungen und Gleichungen). „prüfen“/„neu“, Ziel 275.
- Rückmeldung [?]; wie markiert wird [?].
- Gesehen: Kl. 7 (Gleichungen und Ungleichungen).
- Adressen: Klasse7/gleichungen/fehlerfinden.php · Klasse7/gleichungen/jgsttest2004.php (Titel dort: „wo ist der Fehler?“, Bezug zu einem Jahrgangsstufentest 2004 wird auf der Seite nicht erwähnt)
- Stärken [E]: Verstehen statt Rechnen; Fehlerkultur. Schwächen [E]: nur Fehler finden, nicht berichtigen (nicht erkennbar).

### A10 Entscheiden und dann eintragen (zweiteilig)
- Ablauf: Zuerst Auswahl „direkt“ oder „indirekt“ (Proportionalität), danach den fehlenden Wert in Eingabefelder; Textaufgabe wird beim Start erzeugt.
- Rückmeldung [?]. Gesehen: Kl. 7.
- Adresse: Klasse7/indprop/indirpropvar-1.php
- Stärken [E]: trennt Modellwahl und Rechnung. Schwächen [E]: Begründung fehlt.

### A11 Falsches Diagramm (Fehler im Bild finden)
- Ablauf: Ein Säulendiagramm mit einer nicht stimmenden Säule; das Kind liest mit einem verschiebbaren „×“ Werte ab und bestimmt die falsche Säule. „prüfe“/„neu“, Level 1.
- Rückmeldung [?]; ob man die Säule anklickt [?]. Gesehen: Kl. 5.
- Adresse: Klasse5/diagramm/saeulendiagramm03a.php
- Stärken [E]: Daten + Kritik (lehrplannah). Schwächen [E]: nur Level 1 gesehen.

### A12 Spiel mit Rechnung (Darts „501 Double Out“)
- Ablauf: Drei Dartpfeile; Kind addiert deren Punkte, zieht von einem „Punkterest“ ab und trägt den neuen Stand ein; Erklärung der Punktewertung abrufbar; Level 1.
- Rückmeldung [?]. Gesehen: Kl. 5. Adresse: Klasse5/addisubi/dartgut.php
- Stärken [E]: Rechnen in Spielgeschichte. Schwächen [E]: Spielregeln vorausgesetzt.

### A13 Zahl im Raster anklicken (Kopfrechnen)
- Ablauf: Eine Rechenaufgabe wird erzeugt; Kind klickt die Ergebniszahl in einem Raster 1–100 an; Klick rückgängig machen möglich; „prüfe“/„neu“. Gesehen: Kl. 5 (Einmaleins, Grundrechenarten). Adresse: Klasse5/grundrechenarten/kopfrechnen.php
- Stärken [E]: schnell, ohne Tastatur (handytauglich). Schwächen [E]: Raten möglich.

### A14 Zahlen-Puzzle (Rasterrätsel)
- Ablauf: Raster mit grauen Produktfeldern und weißen freien Feldern; die Ziffern 1–9 dürfen je nur einmal vorkommen; jede Zeile und Spalte muss das genannte Produkt ergeben; Eingabe per Tastatur; „prüfen“/„neu“; Level 1 und 2.
- Rückmeldung [?]. Gesehen: Kl. 5 Einmaleins. Adresse: Klasse5/multiplizieren/puzzlemulti.php
- Stärken [E]: Strategie und Struktur (Teilbarkeit!). Schwächen [E]: unlösbar für schwache Kinder ohne Hinweis (Hilfe nur die Regel).

### A15 Kombinatorik-Eingabe (Zahlenschloss)
- Ablauf: Ein Zahlenschloss-Code wird erzeugt; einige Stellen sind zu ergänzen; Letzte Ziffer fest, nur unterschiedliche Kombinationen zählen; Kombinationen werden in ein Tabellenraster eingetragen; „prüfen“/„neu“; Level 1.
- Gesehen: Kl. 5 (Folgen/Zählen). Adresse: Klasse5/folgen/zahlenschloss00.php
- Stärken [E]: Systematisches Zählen. Schwächen [E]: Zahl der Eingaben unklar [?].

### A16 Verteilen (Kugeln auf Schachteln für einen Vergleich)
- Ablauf: Zwei Schachteln A und B, ein Vorrat an Kugeln; Kugeln werden verteilt, bis der vorgegebene Vergleich (Bruch-Verhältnis) stimmt; ein Klick auf eine Kugel legt sie zurück. „prüfen“/„neu“.
- Gesehen: Kl. 6 („Bruch als Vergleich … zeichnen“). Adresse: Klasse6/bruchteile/bruchsetzen.php
- Stärken [E]: handlungsorientiert, Bruch als Verhältnis. Schwächen [E]: wenig Rückmeldungs-Details [?].

### A17 Zeichnen mit eingeblendetem Werkzeug (Geodreieck/Stift)
- Ablauf: Auf dem Bildschirm liegen ein Geodreieck und ein Stift; das Kind zeichnet damit eine Senkrechte; Erklärvideo verlinkt; Ziel „mehr als 400 Punkte“.
- Toleranz, Zahl der Aufgaben, Rückmeldung [?]. Gesehen: Kl. 5. Adresse: Klasse5/geogrund/senkrecht01.php
- Stärken [E]: nachgebautes Geodreieck gegen Papier-Zeichnen; Schwächen [E]: Feinmotorik am Bildschirm, keine echte Handfertigkeit.

### A18 Baumdiagramm ergänzen
- Ablauf: Baumdiagramm für Ziehen ohne Zurücklegen (rote, grüne, blaue Kugeln); Kind trägt fehlende Werte ein; „prüfe“/„neu“; Tastatur; Ziel 299. Gesehen: Kl. 8. Adresse: Klasse8/wahrscheinlichkeit/baumdiagramm.php
- Stärken [E]: Struktur vorgegeben (wie bei uns `baum`-Bild). Schwächen [E]: Aufbau des Baums selbst wird nicht verlangt.

### A19 Schrittweise Vorführung ohne Eingabe
- Ablauf: „Weiter/Zurück“-Knöpfe führen durch Schritte (Zahlenpfeil-Modell, Höhensatz-Herleitung, Sinussatz-Herleitung, 5-Schritt-Anleitung zum Zeichnen eines Schrägbildes mit Beispielwerten). Das Kind tippt nichts ein.
- Gesehen: Kl. 5, 8, 9, 10. Adressen: Klasse8/schraeg/quadererst.php · Klasse9/pythagoras/hoehsatz.php · 10zwo/sinsatz/sinsatz1.php
- Stärken [E]: eigenes Tempo, zurück möglich. Schwächen [E]: passiv; die Forschung (tief-10 §0 Nr. 1) empfiehlt „erst handeln, dann weiter“.

### A20 Erkunde-Applet mit Schiebern
- Ablauf: Dynamisches Arbeitsblatt: Punkt oder Regler bewegen (Steigungsschild: Punkt bewegen, um x zu ermitteln; Gokart-Gleichungen mit Start/Pause, Zeit-Anzeige, Reiter Graph/Treffpunkt/Geraden/Gleichungen; Flächenformeln durch „geschicktes Probieren“ mit blauen Punkten, danach Auswahl der richtigen Formel).
- Rückmeldung [?]. Gesehen: Kl. 8 Steigung, Kl. 9 Gokarts (LGS), Kl. 9 Flächenformeln (Seite para-drach-1 nur über Vorarbeit bekannt).
- Adressen: Klasse8/steigung/steigungschild.php · Klasse9/gleichungssysteme/gokarts.php
- Stärken [E]: Verstehen durch Variation (Parameter!). Schwächen [E]: keine Aufgabe, solange kein Prüfteil [?].

### A21 Rechner/Generator (Lerntool)
- Ablauf: Eingabefelder und ein „berechne“-Werkzeug (Prisma: Volumen und Oberfläche berechnen lassen); keine Prüfung.
- Gesehen: Kl. 9 Prisma (Text) und Kegelseite mit Übung. Adressen: Klasse9/prisma/prismaquadrat.php · Klasse9/kegel/kegelvolumen.php
- Stärken [E]: Nachrechnen eigener Ergebnisse. Schwächen [E]: Gefahr „Rechner statt Denken“.

### A22 Regel-/Merktabelle als Hilfe auf der Seite
- Kein eigener Aufgabentyp, aber Hilfe: sichtbare Merktabelle (Massen), Beispiel als Bild, Formelbild, Hilfe-Symbol neben der Überschrift (Binome, pq-Formel, Boxplot), verlinkte Erklärvideos (Senkrechte, Höhensatz, Zylinder), Link auf englische Fassung.

### A23 Anleitung zum Zeichnen/Konstruieren (Schrägbild, Pyramide)
- Siehe A19; zusätzlich sind Zeichenaufgaben „Quader zeichnen“, „Würfel zeichnen“ (Kl. 5/6) im Menü, **nicht geöffnet** [?].

### A24 Ganze Prüfungsaufgaben (Abschlussprüfung RS Bayern 2003/2004, Gruppen I und II/III)
- Nur nach Titeln: vier Gruppen-I-Aufgaben (Funktionen, Abbildungen, Raumgeometrie) und Gruppe-II/III-Aufgaben A/B/C 1–3. **Abruf gescheitert, Inhalt und Eingabeform [?].**

### Die „Rangstufen“ (Gamification) im Überblick
- Punkteziel je Seite (199–495), Rang „Champion“, Level 1/2/Profi/TopProfi/Champion in Titeln; Schulranglisten für Lehrkräfte auf Anfrage (laut Vorarbeit). Fehler-Strafe/Bonus [?].

## Übersichtstabelle

| Nr | Name | Eingabe | Prüfung | Zufall | Hilfen | Klassen (gesehen) |
|---|---|---|---|---|---|---|
| A1 | Mauer/Pyramide | tippen | Knopf | ja | Tastatur | 5–8 |
| A2 | Memory | klicken | ? | ? | Hinweis | 5, 6, 8, 9 |
| A3 | Zuordnen ziehen | ziehen, ↑ zurück | Knopf, „löse“ | ja | Beispiel | 6 |
| A4 | Zuordnen anklicken / Quiz | klicken | Knopf | ja | – | 7, 8, 10 |
| A5 | Marker verschieben | ziehen/Pfeiltasten | Knopf | ja | Hilfe-Symbol | 5–9 |
| A6 | Zahl/Term eintippen | tippen, Raster | Knopf | ja | Tastatur, Merktabelle, Bild | 6–10 |
| A7 | Umformzeilen mit Zeilenprüfung | Zeilen tippen | je Zeile + Ergebnis | ja | Tastatur | 7, 8 |
| A8 | Mehrschritt-Felder | tippen + Auswahl | ? | ja | Hilfe-Symbol | 9, 10 |
| A9 | Fehlersuche (2 Schüler) | markieren | Knopf | ja | – | 7 |
| A10 | Entscheiden + Wert | Auswahl + tippen | Knopf | ja | – | 7 |
| A11 | Falsches Diagramm | verschieben | Knopf | ? | Ablese-Kreuz | 5 |
| A12 | Darts-Spiel | tippen | Knopf | ja | Wertungs-Erklärung | 5 |
| A13 | Zahl im Raster anklicken | klicken | Knopf | ja | – | 5 |
| A14 | Zahlen-Puzzle | tippen | Knopf | ja | Regel | 5 |
| A15 | Zahlenschloss | tippen | Knopf | ja | – | 5 |
| A16 | Verteilen | klicken | Knopf | ja | – | 6 |
| A17 | Zeichnen mit Geodreieck | zeichnen | Knopf | ja | Video | 5 |
| A18 | Baumdiagramm | tippen | Knopf | ja | Tastatur | 8 |
| A19 | Schrittvorführung | weiter/zurück | – | nein | – | 5, 8, 9, 10 |
| A20 | Erkunde-Applet | ziehen | meist keine | – | – | 8, 9 |
| A21 | Rechner | tippen | keine | – | – | 9 |
| A22 | Hilfen (Tabellen, Video) | – | – | – | – | 5–9 |
| A23 | Zeichen-Anleitung | – | – | – | – | 6, 8 |
| A24 | Prüfungsaufgaben | ? | ? | nein | ? | 10 |

**Zählung:** 24 Einträge; davon 21 echte Aufgabenformen (A1–A21), 3 Hilfs- oder Rahmenformen (A22–A24). Im Kern sind es **etwa 12 verschiedene Grundmuster** (tippen, klicken, ziehen, zuordnen, markieren, Zeile-für-Zeile, Mehrschritt, Fehlersuche, Memory, Puzzle, Spiel, Vorführung) in vielen Themen-Verkleidungen [E].

## 3. Aufgabenformen der amtlichen Tests (übernommen, nicht neu erhoben)

Quelle: `/home/claude/ki-system/inhalte/pruefmaterial/rs/auswertung.md` §1 und §3 und `/home/claude/ki-system/inhalte/pruefmaterial/gym/auswertung.md` §3 (Stand 22.11.2026, alle [G] dort ausgezählt, Niveau-Zuordnung dort [A]). Die ISB-PDFs wurden **nicht** erneut geöffnet.

| Form im amtlichen Test | Anteil (RS LehrplanPLUS) 7 I / 7 II/III / 8 I / 8 II/III | in Katalog der App |
|---|---|---|
| zeichnen / konstruieren (Geodreieck, Zirkel, Koordinatensystem, Schrägbild) | 18 / 13 / 9 / 13 % | fehlt |
| begründen / Aussage prüfen | 13 / 6 / 6 / 4 % | nur als Auswahl |
| Fehler finden und berichtigen | 3 / 2 / 7 / 4 % | vereinzelt (Fehler-Detektiv) |
| Lücke ergänzen / rückwärts | 19 / 19 / 16 / 18 % | vorhanden (`luecken`) |
| ankreuzen / zuordnen | 15 / 14 / 15 / 17 % | vorhanden (`auswahl`) |
| Sachaufgabe mit Lösungsweg | 8 / 11 / 13 / 12 % | nur Endergebnis |

Aufbau der ISB-Tests: 45 Minuten, 21 (Stoff 7) bzw. 23 Aufgaben (Stoff 8) zu je 1 Punkt, überwiegend Kurzantwort, kein Taschenrechner bei Jgst. 6 (rs/auswertung.md §1; gym/auswertung.md §0). Seltener/fehlend nach gym/auswertung.md §3: Quadernetz zeichnen, Würfelnetz-Lage, Zahlenfolgen fortsetzen, Tabellenkalkulation, Mehrfachnennungen, offenes „Gib ein Beispiel an …“, Schätzen mit Weg.

## 4. Vergleich mit unserer App

### 4.1 Was unsere App tatsächlich hat (gelesen im Repo)

- **Antworttypen im Client** (`/home/claude/ki-system/lernen.js`, Zeilen 3569–3652): `zahl` (Zahl tippen, Dezimalkomma, optional Einheit und Toleranz, eigene Bildschirmtastatur mit −, Komma, ⌨), `auswahl` (3–4 Antworten, falsche aus typischen Fehlern), `luecken` (Term-Vorlage frei tippen **oder** Zahlenfelder für Bruch □/□, Paare, Punkt), `text`, `markierung` (Strich am Zahlenstrahl antippen), `bedingung` (viele richtige Antworten, serverseitig geprüft; erste verletzte Bedingung wird rückgemeldet).
- **Bestand** `inhalte/themen/*.json`: 97 Themen, 675 Lernkarten, **26 458 Aufgaben**: zahl 14 305, auswahl 8 134, luecken 3 884, markierung 116, text 19 (eigene Zählung). In `themen/` hat keine Aufgabe das Feld `form`.
- **Aufgabentypen `g`** (Gedanke, `inhalte/README.md` „Stufen und Aufgabentypen“): direkt, erkennen, mehrschritt, einkleidung, umkehr, darstellung, rueckwaerts, verknuepfen, begruenden, fehler, transfer, parameter, pruefung, knobel. Häufigkeit in `themen/`: mehrschritt 2 687, direkt 2 384, erkennen 1 445, knobel 1 339, einkleidung 1 157, transfer 1 102, verknuepfen 1 097, umkehr 963, begruenden 938, fehler 834, darstellung 733, rueckwaerts 691, pruefung 594, parameter 534; 9 960 ohne `g`.
- **Formen `form`** (`plan/form-takt.md`, Regel 1; im Client `lernen.js` Z. 584–600): lueckenweg, fehler_detektiv, verfahren_waehlen, zwei_wege, umkehren, bruecke, anwenden, viele_antworten. Takt: jede dritte Aufgabe einer Lernkarte neue Form; nach zwei Fehlern ein Lückenweg. In den Vorratsdateien unter `mathe-profi/` stehen z. B. 591 anwenden, 319 umkehren, 270 bruecke, 261 lueckenweg, 260 fehler_detektiv, 217 zwei_wege, 112 zeichnen, 88 verfahren_waehlen (Zählung über alle JSON in `inhalte/`, gilt nur als Größenordnung; enthält Dubletten durch Zwischenstände). **Ob diese Vorrats-Aufgaben in der Datenbank eingespielt sind, ist ohne Datenbankzugriff nicht prüfbar; die Plandateien (27./28.11.) sagen „nichts eingespielt“.**
- **Entwurfstypen** ohne Client-Code: `punkte` (21 Aufgaben in `mathe-profi/aufgaben-auftrag*.json`), `schieber` (2), `zuordnung` (1), `reihenfolge` (1). Im Client (`lernen.js`) kommen die Wörter `punkte`/`schieber`/`zuordnung` nur als Zeichnungs-Eigenschaften vor, **nicht als Antworttyp**.
- **Rückmeldung und Hilfe:** Tipp-Knopf (Hilfe 1, kostet Sterne), **zweiter Versuch** (außer bei Auswahl mit höchstens 2 Antworten), danach Lösung und **Lösungsweg mit den Zahlen der Aufgabe**, „Kurskorrektur“ (eigene Zahl und Ziel stellengerecht übereinander, Abweichung markiert), **Fehlbild-Erkennung** (Server meldet `grund`: vorzeichen, komma, falsche_einheit, vertauscht, gerundet; je ein Satz), „Fehler-Detektiv: Ist dir das passiert?“ mit dem typischen Fehler der Etappe, Hinweis „gleichwertig, aber nicht ausgeklammert“, `bedingung`-Rückmeldung mit erster verletzter Bedingung. Keine Minuspunkte; Sterne; „gelandet“ (6 eigene Lösungen, mindestens 2 Typen, 1 schwere, die letzten 3 in Folge); **Wiederholung** (fällige Karten, Abstände bis 30 Lerntage), **Mischkarten**, **Flug-Test und Nachtest**, **Expeditionen** (3–5 Teile aus mehreren Themen), **Knobel-Bonus**, Merkheft. Fehler-Bordkarten (falsch gelöste Aufgabe kommt später zurück): Plan und Migration liegen vor, laut `plan/fehlerkarten.md` Stand 28.11. nichts eingespielt.
- **Zeichnungen** (Kind liest ab, zeichnet nicht): Zahlenstrahl, Thermometer, Bruchstreifen, Koordinatensystem (viele Graphenarten, Kreise, Pfeile, Flächen), Figur, Säulen, Kreisdiagramm, Tabelle, Boxplot, Baumdiagramm, Stellenwerttafel (`inhalte/README.md` „Zeichnungen“). „Noch nicht möglich: Schrägbilder und Netze, Flächen zum Färben, Zeichnen durch das Kind.“

### 4.2 Vergleichstabelle (Aufwand und Nutzen: grobe Einschätzung [E])

| realmath-Aufgabenart | haben wir (wie) | haben wir nicht | Aufwand | Nutzen |
|---|---|---|---|---|
| A1 Mauer/Pyramide/Rechendreieck | Lücken-Antwort mit Zahlenfeldern möglich; Thema-Idee Z3/Z4 in `tief-12` | Bildtyp „Mauer“, Struktur-Aufgabenreihen | klein–mittel (neuer Bildtyp, Zufallsgenerator) | mittel (Struktur, Wiedererkennung über Klassen) |
| A2 Memory | – | Paare-Antworttyp, Mischen, Spielschleife | mittel | niedrig–mittel (nur für feste Paare wie Quadrat/Wurzel) |
| A3 Zuordnen ziehen | `auswahl` (eine aus 3–4); Entwurf `zuordnung` | Antworttyp mit mehreren Paaren, Ziehen/Tippen | mittel | mittel–hoch (Darstellungswechsel, tief-10 Form 11) |
| A4 Quiz Graph↔Gleichung | `auswahl` mit Grafik (Koordinatensystem mit mehreren Graphen, im Beispiel Expedition „Handytarif“) | Mehrfachwahl-Feldart als eigener Typ (geplant „menge“) | klein | hoch (haben wir weitgehend) |
| A5 Marker verschieben/Zeichnen | `markierung` nur Zahlenstrahl; Entwurf `punkte` (21 Aufgaben, Typ 18/19) ohne Client | Antworttyp `punkte`, Säulen/Boxplot ziehen, Vektor, Gerade, Parabel | mittel–groß | **hoch** (Prüfungsanteil „zeichnen“ 9–18 %, bei uns Lücke) |
| A6 Zahl/Term tippen | **ja, mindestens gleichwertig**: Term-Vorlage, Gleichwertigkeits-Hinweis, Toleranz, Tastatur | Formel-Raster mit Formeleditor (MathLive-ähnlich, geplant) | klein | – |
| A7 Umformzeilen mit Zeilenprüfung | Lückenweg (Gerüst mit Lücken), Rechenweg nur als Text | Zeilenprüfer (Gleichwertigkeit jeder Zeile prüfen) | groß (Term-Äquivalenz am Server) | **hoch** (Rechenweg prüfen; Sachaufgabe mit Lösungsweg 8–13 % der Tests) |
| A8 Mehrschritt-Felder (p, q, D …) | `luecken` mit mehreren Zahlenfeldern, Lückenweg; Fehlbild zeigt den typischen Fehler | Auswahl+Feld in einer Aufgabe, Einzelprüfung je Feld | klein | mittel |
| A9 Fehlersuche | **Fehler-Detektiv** (260 Aufgaben in Vorratsdateien), Typ `fehler` (834 im Bestand) | Zeile anklicken + Fehlerart wählen + berichtigen (Typ 12, tief-10 Form 8) | mittel | hoch |
| A10 Entscheiden dann Wert | `verfahren_waehlen` (88), `umkehren`; Expedition mit Teilen | zwei Antwortarten in einer Aufgabe | klein | mittel |
| A11 Falsches Diagramm | Bildtyp `saeulen` mit `y_start` (irreführende Achse); Typ 20 „Diagramm-Lügendetektor“ geplant | Aufgabe „Fehler in Diagramm finden“ als eigene Form | klein | mittel–hoch (Lehrplan „Manipulation erkennen“) |
| A12 Spiel (Darts) | – (Knobel/Expedition als Rahmen) | Spielschleife mit Zufallswürfen | mittel | niedrig–mittel |
| A13 Zahl im Raster klicken | `markierung` (Zahlenstrahl) | Raster 1–100 | klein | niedrig |
| A14 Zahlen-Puzzle | `bedingung` könnte Zeilen-/Spalten-Produkte prüfen (Idee Z1) | Rasterfeld-Eingabe | mittel | mittel (Struktur, Strategie) |
| A15 Zahlenschloss/Kombinatorik | `stochastik.kombinatorik` als Thema, Typ `bedingung` | – | klein | mittel |
| A16 Verteilen/Legen | Bruchstreifen sichtbar, aber nicht legbar | Antworttyp „Anteile verteilen“ | mittel | mittel |
| A17 Zeichnen mit Geodreieck | – (Messwert-Aufgaben nach tief-10 §6; Konstruktion nur Papier) | Zeichen-Werkzeug im Bild | groß | hoch (aber Papier ersetzt es besser; Kontrollwerte nach tief-10) |
| A18 Baumdiagramm ergänzen | Bildtyp `baum` mit „?“ + `luecken` | Baum selbst bauen | klein (vorhanden) | mittel |
| A19 Schrittvorführung | **Bildergeschichte** (Schritte mit Bild, ≤ 15 Wörter je Schritt) | „erst tun, dann weiter“ (tief-10 Bauplan Stufen 1–6) | mittel | hoch (Forschung: handeln vor Regel) |
| A20 Erkunde-Applet | `schieber` 2 Entwürfe | Regler-Zeichnung | groß | hoch für Verständnis (Parameter) |
| A21 Rechner | – (bewusst nicht) | – | – | niedrig |
| A22 Hilfen | Tipp, Lösungsweg, „Wörter“ antippbar | Hilfe-Symbol mit gestuften Hinweisen (mehrere Stufen), Formelsammlung | klein | mittel |
| A24 Prüfungsaufgaben | Typ `pruefung` (594), Test-Pools, Katalogidee „Schulaufgaben-Training“ | ganze 45-min-Probearbeit | mittel | hoch (Maßstab Bayern) |

### 4.3 Was wir können, was bei realmath nicht erkennbar ist [E, soweit nicht [G] im Repo]

- Tipp je Aufgabe, **zweiter Anlauf**, Lösung mit **Lösungsweg zu genau dieser Aufgabe** [G Repo]; realmath: Verhalten nicht sichtbar [?].
- **Fehlbild-Erkennung** (typische Fehler mit gezielter Rückmeldung) und Distraktoren aus typischen Fehlern [G Repo]; realmath: nichts davon erkennbar [?].
- **Stufen aus dem Aufgabentyp, nicht aus Zahlengröße** (14 Typen), „gelandet“-Regel mit Typenvielfalt und Sachaufgaben-Pflicht, keine Minuspunkte [G Repo].
- **Wiederholung nach Abständen, Mischkarten, Fehler-Bordkarten (geplant), Flug-Test/Nachtest**, Elternansicht, Stempel und Reisekarte [G Repo]. realmath: Seiten sind einzeln, kein Gedächtnis des Kindes erkennbar (keine Anmeldung).
- **Verknüpfte Expeditionen** über 3+ Themen [G Repo]; **Knobel-Bonus**; **Erklärung mit Alltagsbild, Wörtern, Fehler und Merksatz je Lernkarte** (siehe `erklaerungen.md`).
- Dagegen **bei realmath stärker** [E]: unendlicher Zufallsnachschub je Seite (kein Aufgaben-Vorrat nötig, 26 458 feste Aufgaben bei uns), Hunderte Seiten je Klasse, viele Zeichen-/Zieh-Formen, interaktive Applets, Memory/Puzzle/Spiele, Zeilenprüfung bei Gleichungen.

## 5. Abgleich mit der Ideenliste in `tief-12` (gebaut / offen)

Maßstab: Client-Code in `/home/claude/ki-system/lernen.js` (App 0.99.0), Plan-/Format-Dateien; Datenbank nicht geprüft. [E]

| Idee (tief-12 Top 20 / plan/aufgabentypen-auswahl.md) | Stand |
|---|---|
| Bedingungsprüfung („Server prüft Bedingung“): D1 Datensatz bauen, Z1, Typ 6, 7, 8, 9, 15 | **Client gebaut** (`antworttyp bedingung`, Rechner `tools/bedingung.py`, Migration `20261201_bd_s1…`); 80 Aufgaben in Vorratsdateien; Einspielung offen/unklar |
| Fehler-Detektiv, Lückenweg, Verfahren wählen, Zwei Wege, Umkehren, Brücke, Anwenden (Typen 4, 12, 13, 14, 17) | **gebaut** im Takt (`lernWaehleBordkarte`); Inhalte als Vorrat in `mathe-profi/`, Einspielung laut Plan offen |
| Knobel-Bonus, Expeditionen, Mischkarten, Wiederholung | **gebaut** |
| Fehler-Bordkarten (Wiederholung falsch gelöster Aufgaben) | geplant, Migration vorbereitet, **nicht eingespielt** (Stand 28.11.) |
| `punkte` (Gitterpunkte setzen, Typen 18/19), `schieber`, `zuordnung`, `reihenfolge`; Typ 3 „Rechenweg zusammenbauen“; Typ 11 Kacheln; Typ 2 „Heft mit Stichprobe“; Schalter „Tisch/Handy“ (Typ 1); Typ 20 Lügendetektor; Typ 21 „Gemischte Fünf“ | **offen** (nicht im Client) |
| Tabellenkalkulation, Winkel einstellen, Begründungs-Puzzle (tief-10 Formen 5, 6, 12) | offen |
| Spiele mit Gegner (Nim), Rubriken „Knobel der Woche“, Kinder bauen Aufgaben (B1–B10) | offen |

Neu durch realmath, im Repo bisher nicht erwähnt [E]: **Memory**, **Zahlen-Puzzle**, **Zeilenprüfung je Gleichungsumformung mit festem Kurzziel „0-Fehler-Durchlauf“**, **Zuordnung mit Überhang (6 auf 4) und „löse“-Knopf**, **Sofort-Raster 1–100 zum Antippen**, **Rang- und Punkteziel je Übungsseite**.

## 6. Nicht geprüft

- Verhalten bei falscher Antwort, Punktevergabe, Toleranzen, Hilfetexte, Aussehen, Handytauglichkeit (WebFetch ohne Skript).
- Abschlussprüfungs-Seiten Kl. 10, 24 gescheiterte Abrufe, Seiten außerhalb der Stichprobe.
- Ob unsere Vorrats-Aufgaben (form/bedingung) in der Datenbank liegen (keine DB-Werkzeuge genutzt).
- Rechte: nicht untersucht (Vorarbeit `bestand.md` §4: weder Verlinken noch Einbetten noch Kopieren ausdrücklich geregelt).
