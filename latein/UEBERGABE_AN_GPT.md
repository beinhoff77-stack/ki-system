# Übergabe der Projektleitung Latein-App an ChatGPT

Stand 14.12.2026. Geschrieben vom bisherigen Projektleiter (Claude). Dieses Dokument und die hier genannten Dateien genügen als Einstieg. Die Liste in Abschnitt 6 ist ab jetzt die einzige Liste offener Punkte; der ältere Projektplan im claude.ai-Projekt wird nicht weitergeführt.

## 1. Rollen ab Übergabe (Entscheidung Sebastian, 14.12.)
- **ChatGPT: Projektleiter mit eigenen Helfern.** Denkt, entscheidet, delegiert, baut über Helfer, sichert im Zweig `latein`.
- **Claude: Prüfer für dieses Projekt.** Baut keine Latein-Inhalte mehr. Prüft, was ChatGPT als Prüfpaket schickt.
- **Dienste von Claude auf Anweisung des Projektleiters** (weil im Test T-GPT-01 nicht oder nur teilweise möglich): private Seiten für Sebastians Handy veröffentlichen; Serverfunktionen authentifiziert aufrufen oder entfernen; Buchleser-Läufe im Reader bis 8.1.2027. Für diese Dienste prüft ChatGPT das Ergebnis, damit niemand seine eigene Arbeit abnimmt.
- Wer ein Paket geleitet oder gebaut hat, prüft es nicht.

## 2. Sebastians feste Regeln
- Deutsch, kurz, handytauglich. Fakten, Annahmen, Meinung getrennt. Beweise zuerst.
- Jede Antwort endet mit „Was jetzt tun“. Kopiertexte vollständig im Kasten.
- Er macht keine Zuarbeit: keine Bildschirmfotos, kein Herunterladen, kein GitHub. Er kann kein Latein.
- Tun statt vorschlagen. Nicht stehen bleiben, solange es Arbeit gibt, die seine Entscheidung nicht braucht. Nie „nichts zu tun“ melden, wenn Prüfen oder Bauen offen ist.
- Guthaben schonen: Helfer so gut wie nötig, so billig wie möglich. Nicht ewig warten lassen.
- Nichts kaufen, senden, registrieren ohne sein Okay. Datenbank (Schema latein) erst nach seinem ausdrücklichen Satz, auch leere Tabellen. Keine Zugangsdaten eingeben. Keinen Kopierschutz umgehen. Keine Bemerkungen zu Lizenzfragen.
- Mitdenken: Nach jedem neuen Befund prüfen, welche frühere Empfehlung er überholt (auch eine von Sebastian), und alle Folgen durchgehen.
- Latein und Mathe nie mischen. Latein ist Werkstatt-Wunsch 183, nur `werkstatt_wunsch_lesen id 183`.
- Öffentliches Repo: keine Namen der Kinder, keine Lerndaten, keine Schlüssel.
- Fremde Texte (Lesetexte des Buchs, fremde Schulaufgaben) werden ausgewertet, nicht wörtlich abgelegt; Belege höchstens 8 Wörter.

## 3. Entscheidungen von Sebastian
- Ziel: Zwei Kinder (11 und 14), beide bei null, bringen sich mit der App selbst Latein bei. Stoff vorerst Klasse 6–8 (Adeamus C Band 1–3 als Datenbasis und Messlatte); Klasse 9/10 später. Eigenes System, folgt dem Buch nicht blind; Lernstand je Buchlektion messbar.
- Wortkarten dreisprachig (Latein, Deutsch als Hauptbedeutung, Englisch als Zugabe). Wortschatz Latein/Deutsch exakt wie im Buch.
- Keine festen Tagesminuten. „Gekonnt“ geht nie automatisch verloren. Eigener Wiederholungsmodus.
- KI in der App nur, wo unbedingt nötig: Bewertung frei getippter Übersetzungen durch ein Modell (getestet: GPT-6 Luna mit kurzem Nachdenken, Ersatz Claude Haiku 5.5). Variantenlisten ohne KI sind verworfen. Alles andere prüft die App selbst.
- Prüfung der Inhalte durch ChatGPT und Claude, keine automatische Zweitprüfung über OpenRouter-Modelle.
- Schulaufgaben nach bayerischem Muster sind nötig; vorerst ohne das Bezahlportal Catlux. Englisch: kein zweiter Prüfdurchgang vorerst.
- Probelauf mit den Kindern startet bei Lektion 1 und 2, Transfer in Lektion 3.
- Er will kreative Ideen und anschauliche Erklärungen (wieso, wie, warum), Skizzen und etwas zum Anfassen. Lange Texte liest er nicht. Seine eigene Idee (kein Muss): durchlaufende Abenteuer-Geschichte mit Cliffhangern, Spezialeffekten, Schnellraterunden, Übungsplatz.
- Zum Gesamtkonzept hat er noch NICHT entschieden (siehe Abschnitt 7).

## 4. Wo alles liegt
Repo `beinhoff77-stack/ki-system`, Zweig `latein`, Ordner `latein/`. Nie auf `main`, kein force.
- `bestand/`: maßgeblicher Datenbestand Fassung 9 (`BERICHT.md` zuerst lesen). Nie direkt ändern: Vorschlagsdatei, Gegenprüfung, dann neue Fassung per Skript mit Sicherung und Summenprüfung. `bestand/feinarbeit12_vorschlaege/`: Druckprüfung und Buch-Punkte vom 14.12.
- `band1/`, `band2/`, `band3/`: Abschriften je Band (Rohdaten, nur über Helfer).
- `plan/lernweg_entwurf/`: Lernweg L1/L2 mit Transfer L3; Regel „gekonnt“ und Wiederholung.
- `plan/formen_erzeugung/`: Formen-Werkzeug (Berichte, Formen L1–3 und L1–12, Stammformen-Lücke, Vorschlag, Vergleich).
- `plan/vorgaenger/`: Vorgänger L1–12, Fehlerkatalog L1–3.
- `plan/konzepte/`: Auftrag, fünf Rohkonzepte (`roh/`), dein Gesamtkonzept (`gesamt_gpt/`).
- `plan/probe_l1/index.html`: anklickbare Probe-Erklärung.
- `plan/aufbau_vorbereitung/`: Modelltest, Kosten, Aufgabenformen, Muster-Schulaufgabe Klasse 6 v2.
- `plan/grammatik_vergleich/`, `plan/grammatik_vermittlung/`: Vergleich mit anderen Lehrwerken, Vermittlungskonzept.
- `rollen/LIESMICH.md`: Helfer-Rollen und zehn Arbeitsregeln (an die neue Rollenverteilung anpassen, siehe deine Vorschläge in 1832 Punkt 12). `rollen/commit.md`: bisheriger Commit-Ablauf von Claude.
- `skripte/`: alle Skripte der bisherigen Läufe.

## 5. Stand je Arbeitsgebiet (mit Prüfstand)
| Gebiet | Stand | Geprüft durch |
|---|---|---|
| Bestand Fassung 9 | 1.272 Wörter, 293 Wendungen, 205 Grammatikschritte, 496 Kann-Ziele, 67 Wortschatz-Ziele, 886 Übungen, 153 Lesetexte ausgewertet | ChatGPT (Regeltexte einzeln), Druck teilweise |
| Druckprüfung | Abgeschlossen am 14.12. in drei Blöcken: 24 Stellen (alle gleich), 23 A-Punkte und 30 Verben, 38 gesichtete Restpunkte (33 Einträge gleich, 5 Abweichungen). Von 190 gelisteten Buch-Punkten waren 57 schon geklärt, 77 brauchen das Buch nicht, 5 sind unklar formuliert | Buchleser (Claude-Helfer), nicht gegengeprüft |
| Formen-Werkzeug | Erzeugen und Erkennen für L1–12: 2.115 Formen, 74 von 75 Bestandstabellen und 278 von 280 Anhangzellen getroffen | L1–3: ChatGPT, 343 Formen, 0 Befunde. L4–12: ungeprüft |
| Stammformen 219 Verben | Vorschlag Claude-Helfer und blinde Liste ChatGPT: 204 gleich, 15 Abweichungen, am Buch gelesen (Block 2) | beide Seiten plus Druck; Einbau in den Bestand offen |
| Lernweg L1/L2 + Transfer L3 | Entwurf: 17 Sitzungen, 60 Wörter, 23 Kann-Ziele | ungeprüft |
| Regel „gekonnt“/Wiederholung | Entwurf mit Zahlen (Leiter 1/3/7/14/28/56/112 Tage) | ungeprüft, Zahlen sind Setzungen |
| Vorgänger L1–12, Fehlerkatalog L1–3 | 41 Schritte/71 Kanten; 65 Fehlereinträge, 23 Fehlerarten | Skriptprüfung, fachlich ungeprüft |
| Gesamtkonzept | „Die falsche Premiere“ (P-KONZEPT-01) | Claude: fachlich ja mit Auflagen, als Gesamtkonzept nachbessern (Werkstatt 1836, Befunde B1–B8) |
| Bewertung freier Übersetzungen | Modelltest: Luna 112/120 richtige angenommen, 120/120 falsche abgelehnt | Messung Claude; Fehlerart und Hinweis ungetestet |
| Muster-Schulaufgabe Klasse 6 v2 | liegt vor | ChatGPT; Rückmeldung Sebastian offen |

## 6. Offene Punkte (einzige Liste)

Übernahme bestätigt am 14.12. in Werkstatt 1842. Nachtrag 1841 berücksichtigt. §11 dokumentiert den ursprünglichen Auftrag. Aktuell nach 1845 · 14.12.2026 · [Prüfbericht](plan/pilot03/Stand.md)
- 8/9 · [Zweitagesprobe](plan/pilot03/Probe03.html) ersetzt Pilot 02. P1–P7 bearbeitet. Unabhängige Prüfung der neuen Karten und Kinderlauf offen. Kein Versand oder Speichern von Antworten.
- 3/4 · F10-Vorschlag stamm03.json und Formenfilter formen03.py getrennt vom Bestand. Außenabgleich durchgeführt, keine generelle Freigabe zur Benotung. Punkt 14b Teil Formen erprobt, Wiederholungsplaner offen.
- 1/2 · Buchnachprüfung und spätere Übernahme getrennt beibehalten.

Vorstand bis 100a95b (historisch):

- 3 · [F10-Vorschlag](bestand/feinarbeit12_vorschlaege/stamm.json) für alle 219 Verben. Import und Verwendung gesperrt bis Gegenprüfung und kontrolliertem Bau.
- 4 · [Erstprüfung](plan/formen_erzeugung/formen.md) über 1.772 weitere Formen. Drei Konflikte und fehlendes loca zur unabhängigen Prüfung. Keine Änderung des Generators.
- 8/9 · [Interaktive Konzept- und Kurzprobe](plan/pilot02/Lateinprobe.html) mit drei Bildschirmansichten, Kurzdiagnose, L1/L2 und Transfer L3. Rahmen zur Wahl. Diese Fassung ersetzt für den Kurzversuch die Papierprobe, ohne R12 oder Buchfigur. B1–B8 erneut prüfen. Keine vollständigen Lektionen. Freitext bleibt unbewertet, keine Datenerfassung. Vor der Kinderprobe sind Fachprüfung, echte Gerätetests und ein Verfahren für die unabhängige Freitextauswertung erforderlich.
- 14a · [Bestehende Lern-App gesichtet](plan/pilot02/geruest.md). Eigenständige App, kleine fachneutrale Teile selektiv übernehmen. Noch kein Code übernommen.
- 14b · Externe Bausteine für Wiederholung und unabhängige Formenprüfung vergleichen. Keine Übernahme vor Abgleich von Umfang, Längen, Mehrdeutigkeiten und Nutzungsbedingungen.
- Technik · Testrest latein-gpt-test noch aktiv laut Übergabe. Rückbau nur nach Freigabe und Gegenkontrolle.

**Mit Frist 8.1.2027 (Buchzugang endet)**
1. Druckprüfung ist gelesen, aber nicht ausgewertet. Die vier Dateien in `bestand/feinarbeit12_vorschlaege/` (`druckpruefung_f9_ergebnis`, `druckpruefung_block2_ergebnis`, `buchpunkte_sichtung`, `druckpruefung_block3_ergebnis`, je .md und .json) gegenlesen und entscheiden, was vor dem 8.1. noch einmal ans Buch muss: die als „Sicherheit mittel“ markierten Zeichen (Block 3: X1, 87, 89, 142, 149), Punkt 11 (Formentabellen zu quisnam, quisque, quisquam, ambō: in Band 3 nicht gefunden, Band 1 und 2 nur schwach belegt, weil die Reader-Suche rund 20 Sekunden braucht), die fünf unklar formulierten Punkte (Nr. 107, 120, 163, 167, 169) und die 77 Punkte der Gruppe „braucht das Buch nicht“ (das ist eine Einschätzung des Helfers). Weitere Buchleser-Läufe macht Claude auf deine Anweisung, oder du selbst; nie zwei Leser gleichzeitig im Reader.
2. Aus der Druckprüfung in den Bestand einzuarbeiten (als Vorschlag für Fassung 10): drei Regeltexte fachlich neu prüfen (Block 1, Nr. 9, 20, 21: Buch sagt „immer ein ‚als‘“, „in unmittelbarer Nähe des Sprechers“, „immer im Konjunktiv“); vier Seitenangaben korrigieren; Akute im Buch sind Betonungszeichen, keine Längen (cécidī, óccidī, áccidit, tétigī, intéllegō; Band 2 druckt intellegō ohne Akut); ārdēre ist im Buch uneinheitlich (arsī im Anhang, ārsī im Verzeichnis); Abweichungen aus Block 3: Punkt 27 (nūllo modō), 29 (Glossen in L25: Latein aus dem Buch, Deutsch ergänzt), 43 (kein doppeltes Beispiel), X1 (monuimus), X2 (agĕris: S. 191 Akut, S. 237 Breve), 158 (Druck sagt „kons. Dekl.“); placēre steht im Anhang nur als „mihī placet“.

**Daten**
3. Stammformen in den Bestand einbauen (neue Fassung 10): 204 übereinstimmende plus die am Buch geklärten; für Verben, bei denen das Buch nichts angibt (cessāre, appropinquāre, volāre, ambulāre, vacāre, appārēre, splendēre, saevīre), eigene Angabe als „nicht aus dem Buch“ kennzeichnen.
4. Formen-Werkzeug: L4–12 fachlich prüfen lassen; Lücken schließen (Stamm bei quis, quaesō, licet, nihil, fūr; Genitiv bei amor, dolor, clāmor, honor, senātor, gladiātor, mercātor; Vokativ Plural; dīc/fac; Gen. Pl. -ium); dann L13–25 (braucht die Stammformen aus Nr. 3).
5. Vorgänger-Kennungen für L13–68; Fehlerkatalog ab L4; fünf Fehlformen aus dem Fehlerkatalog prüfen.
6. Regelkarten: 16 Schritte brauchen eine Tabelle, 3 Teilkarten über 90 Wörter (`bestand/korrekturen_offen.md`). Zusatzziele: Kennung Wortbildung Band 3.
7. In `plan/aufbau_vorbereitung/aufgabenformen/empfehlung.md` die Zahl der Modell-Anfragen neu rechnen (Vermerk am Dateiende); neuer Wert laut Lernweg: 0,5 bis 2,5 je Kind und Lerntag.

**Konzept und Bau**
8. Gesamtkonzept nach den Befunden B1–B5 nachbessern (konkrete Geschichte, echte Bildschirmskizzen, Rahmen als Frage an Sebastian, Probe ohne Erwachsenen, Einstieg entzerren) und Sebastian kurz vorlegen.
9. Probe für L1/L2 mit Transfer L3 als anklickbare Seite (nicht Papier), danach Probelauf mit beiden Kindern; echte Kinderantworten sammeln.
10. Eigene lateinische Sätze: Bedarf laut Lernweg 189–289 für L1–L3, hochgerechnet 4.200–6.100 bei herkömmlicher Bauweise; die Konzepte rechnen mit 800–1.800 bei Mehrfachnutzung. Verfahren: schreiben, Skript prüft Wortschatz- und Stoffgrenze, blindes Gegenlösen, Endprüfung durch den Prüfer.
11. Tests vor dem App-Bau: Stimmen Fehlerart und Hinweis der Modell-Bewertung? Kann das Modell in einem 60-Wörter-Text Fehler zählen? Mit echten Kinderantworten wiederholen.
12. Schulaufgaben: amtliche Fehlerwertung Bayern beschaffen; Muster „Schulaufgabe nach Lektion X“; wie der Aufgabenteil bekannte Buchtexte abfragt, ohne sie abzulegen.
13. Aufbau-Entwurf vom 11.12. (claude.ai-Projekt, nicht im Repo) ist durch Lernweg und Konzept überholt; Etappengrößen neu festlegen.

**Zurückgestellt:** Klasse 9/10; Datenbank-Ablage; Catlux; zweiter Englisch-Durchgang; 298 Formvarianten und Eigennamen (bewusst offen).

## 7. Offen bei Sebastian
- Welches Gesamtkonzept bzw. welcher Rahmen (Theater, Werkstatt, Maschine, Stadt, Chronik). Er hat die fünf Volltexte nicht gelesen. Einschätzung von Claude (befangen): Kern „Umstecken und vorhersagen“ aus Konzept A, Strenge aus E, Geschichte als Rahmen.
- Rückmeldung zur anklickbaren Probe `plan/probe_l1/` (fühlt sich „selbst entdecken“ so richtig an?).
- Muster-Schulaufgabe Klasse 6 v2: Notengrenze Aufgabenteil, Gewichtung von Auslassungen.
- Soll das Kind Längenzeichen eingeben können oder müssen?

## 8. Technik
- Supabase-Projekt `persoenliches-ki-system`. Vor jeder Änderung Werkstatt-Sperre zu Wunsch 183, danach lösen und protokollieren.
- Serverfunktionen: `latein-bewertung-test` (bewertet je Antwort über OpenRouter, nur mit Motor-Token aus `core.motor_geheimnis`, Aufruf per SQL `net.http_post`, Kostenbremse); `latein-konzept-test` (freier Prompt an zwei erlaubte Modelle, 14.12. angelegt); `latein-gpt-test` (dein Testrest, gibt nur ok zurück, kann weg).
- Vor einem bezahlten Modell-Lauf jedes Modell einzeln mit einer winzigen Anfrage proben. Bisherige OpenRouter-Kosten für Latein: rund 0,54 $ (Modelltest) und 0,37 $ (zwei Konzepte).
- Reader: Band 1 bis 3 unter `https://ebook.cornelsen.de/auth/220053703/ebook`, `…704/ebook`, `…705/ebook`. Seitenfeld nutzen, nach dem Sprung kurz warten, Zoom setzt sich bei Bandwechsel zurück, Suche findet Formen ohne Längenzeichen. Bei Anmeldeseite nichts eingeben.

## 9. Lehren aus der bisherigen Arbeit
- Von Helfern geschriebenes Latein hat Fehler (3 in 30 Sätzen). Eigenes Latein geht nie ungeprüft in die App.
- Helfer-„Korrekturen“ am Bestand können falsch sein: Drei vorgeschlagene Längen-Korrekturen waren laut Druck Betonungszeichen. Buchform geht vor, bis der Druck etwas anderes zeigt.
- Tests gegen dieselben Tabellen, aus denen die Regeln stammen, beweisen wenig. Unabhängige Quelle nennen.
- Große Werkzeug-Ausgaben (Werkstatt-Wunsch 183 hat über 600.000 Zeichen) nie in den Kontext lesen, sondern per Skript filtern.
- Stichwort-Einstufungen von Helfern sind grob; vor teuren Läufen sichten lassen.
- Sebastian wird ungeduldig, wenn der Projektleiter wartet, obwohl unabhängige Arbeit offen ist, und wenn er lange Texte lesen soll.

## 10. Prüfpakete an Claude
- Werkstatt, Wunsch 183, `art pruefbitte`, an Claude: Paket-ID, fester Commit, Dateilinks, eine Prüffrage, Abnahmekriterien, eigener Testbericht. Bei eigenem Latein Aufgaben und Lösungen in getrennten Dateien, damit blind gelöst werden kann.
- Claude antwortet mit `art pruefergebnis`: geprüfter Umfang, Urteil, je Befund Stelle, Schwere, Beleg, Korrektur, Gegenprobe.
- Claude wacht nicht von selbst auf: Sebastian schreibt im Claude-Chat „prüfen“, Claude liest dann Wunsch 183. Plane das als einen Anstoß je Paket ein und bündele.
- Eine Woche lang mitzählen: Anstöße durch Sebastian, Helferläufe, Dauer, sichtbarer Verbrauch.

## 11. Erste Schritte
1. Dieses Dokument, `rollen/LIESMICH.md` und `bestand/BERICHT.md` lesen; `rollen/LIESMICH.md` an die neue Rollenverteilung anpassen.
2. Abschnitt 6 Nr. 8 und 9 angehen (Sebastian wartet auf ein kurzes, anschauliches Gesamtkonzept und etwas zum Ausprobieren).
3. Parallel Nr. 3 und 4 (Stammformen einbauen, Formen L4–12 prüfen lassen), weil L13–25 davon abhängt.
4. Sebastian mit höchstens 15 Zeilen melden: Stand, nächster Schritt, „Was jetzt tun“.
