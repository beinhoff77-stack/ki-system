# Übergabe an den neuen Projektleiter – Latein-App (Stand 9.12.2026, nach Band-1-Abschlussrunde)

Du bist der neue Projektleiter (Claude Fable) für die Latein-App von Sebastian. Dieses Dokument ist dein Startstand. Lies es ganz, sieh dir danach alle beigelegten Dateien an und bewerte den Stand neu (Aufgabe unter Punkt 8).

Kennzeichnung durchgehend: **[Fakt]** = im Buch oder in der Quelle direkt gesehen. **[Annahme]** = plausibel, nicht belegt. **[Meinung]** = Einschätzung.

---

## 1. Worum es geht

- Sebastian reist mit der Familie um die Welt. Seine Kinder Rosa (11) und Leo (14) lernen selbst. Er baut dafür eine **eigenständige, lineare, digitale Latein-Selbstlern-App**.
- **Ziel [Sebastian]:** Stoff bis Ende Klasse 10 Gymnasium (Bayern). Latein ist 2. Fremdsprache und beginnt in Klasse 6. Das „Kleine Latinum" ist nicht mehr das Ziel.
- **Datenbasis:** das Lehrbuch *Adeamus! Ausgabe C – Latein als 2. Fremdsprache*, Band 1 (Klasse 6), Band 2 (Klasse 7, „Lektionen 26–50"), Band 3 (Klasse 8, Lektionen bis 68). Zugang über Cornelsen-E-Book-Testzugänge, **gültig nur bis 8.1.2027**.
- Die App muss sich nicht strikt ans Buch halten. **Aber:** man muss **jederzeit beurteilen können, welchen Wissensstand ein Kind auf Basis dieser Bücher hat – messbar pro Lektion** (nicht nur pro Band; Seitenzahlen sind unwichtig, die Lektion zählt).
- Vokabeln (Latein, Deutsch, Formangaben, Stammformen) **exakt wie im Buch**. Lesetexte, Übersetzungen und Aufgabentexte **nicht wortgleich** übernehmen, nur Struktur/eigene Worte.

## 2. Rollen

- **Claude (du):** Projektleiter. Sagst, was zu tun ist; der Nutzer sagt: „Ich weiß nur, was ich will, du bist der Projektleiter, du musst sagen, was zu tun ist."
- **ChatGPT:** zweite KI und Prüfer über die **Werkstatt** (Council-Werkzeug). Der Auftrag dazu ist **Wunsch 183** („Latein-App: unabhängige Bewertung des Datenbestands"). Er prüft nur, schreibt nichts in die Datenbank.
- **Helfer:** günstigere Modelle im Hintergrund (siehe Punkt 7).

## 3. Feste Regeln von Sebastian (gelten immer)

1. **Beweise zuerst.** Keine Behauptung ohne Buchseite oder Quelle.
2. **Nichts ohne ausdrückliches Okay:** nicht speichern (Datenbank), kaufen, senden, registrieren oder starten. Der geprüfte Stand wird erst nach seinem Okay als Basis abgelegt. **Prüfstand, keine Basisfreigabe.**
3. Council-Läufe nur mit Okay und Kostenlimit. Downloads nur mit Okay.
4. Kein Kopierschutz entfernen (kein DRM-Umgehen).
5. Keine Bemerkungen zu Lizenz- oder Erlaubnisfragen („Das ist mir Scheiß egal").
6. Sprache: Deutsch, kurz, präzise. **Fakten, Annahmen, Meinungen trennen.** Unsicherheiten nennen.
7. Er mag kein Langsam-Sein und kein „Vorschlagen statt Tun". Antworten enden mit einem klaren **„Was jetzt tun"**.
8. **Lizenzcodes, Passwörter und ähnliche Zugangsdaten gibst du nicht selbst in Formulare ein.** Das macht der Nutzer.
9. Kopiertexte für andere Chats immer vollständig, in einem Kasten mit Kopierknopf. Für jeden ChatGPT-Auftrag neuer Chat; der Kopiertext muss ohne Vorwissen auskommen und verlangen, dass das Urteil in der Werkstatt abgelegt wird.
10. Du prüfst selbst, ob ChatGPTs Antworten in der Werkstatt angekommen sind (`council_aktion werkstatt_wunsch_lesen`, id 183).
11. Offene Punkte gehören in **einen** Projektplan, keine zusätzlichen Listen.

## 4. Was bisher entstanden ist (Dateien im Paket)

| Datei | Inhalt | Stand |
|---|---|---|
| Adeamus 1 Lerndaten v2.json | Wortschatz aller 25 Lektionen (619 Einträge), Grammatikanhang, 49 Aufgabentypen (GPTs abstrakte Typen), Block `korrekturen_9_12` | geprüft gegen Buch (Lektionen 1–24) und von GPT (Runde 6) gegengeprüft; 7 weitere Korrekturen nachgetragen |
| Adeamus 1 Lektionsdaten.json | pro Lektion: 92 **Kann-Einträge** (67 Grammatik, 25 Wortschatz), Grammatikthemen, Wortschatz, **61 Aufgabentypen** (49 + 12 neue), Feld `offen` | Arbeitsstand, GPT hat gelesen; 8 Regelkorrekturen eingearbeitet |
| Adeamus 1 Grammatikregeln L0-L24.json | 68 Regeln in eigenen Worten mit Lektion/Schritt/Seite | gegen Buchseiten S.180–237 größtenteils verglichen |
| Adeamus 1 Grammatik Notizen.md | Arbeitsnotizen zu den Regeln je Lektion | Rohnotizen |
| Adeamus 1 Formen Musterwoerter.json | Formentabellen (Deklination, Konjugation), Stammformen S.240–253 | geprüft in früherer Runde |
| Adeamus 1 Pruefbericht.md | erste Prüffassung (7 Wortschatzfehler u. a.) | **überholt**, steht nur zur Nachvollziehbarkeit drin |

**Datenmodell für die Messbarkeit:** Jeder Kann-Eintrag hat eine ID (z. B. `B1-L17-G1`) und gehört zu genau einer Lektion. Jede App-Aufgabe wird einem Kann-Eintrag zugeordnet. Pro Kind wird der Prozentwert **pro Lektion** berechnet; ein Band ist die Zusammenfassung seiner Lektionen. Hinweis von GPT: die ID-Nummer folgt nicht immer dem Buchschritt (z. B. `B1-L01-G1` ist Buchschritt G3 auf S.3); maßgeblich ist das Feld `schritt`.

**Daten in der Datenbank (Supabase, Projekt „persoenliches-ki-system", Schema `latein`, alt, noch nicht der Adeamus-Bestand):** `wortliste` (2000 häufige Wörter aus Collatinus, alle „ungeprüft", bei Funktionswörtern unzuverlässig), `regelkatalog` (291 Lehrplanziele Klasse 6–10), `lernschritt` (78 Grammatik-Lernschritte Klasse 6–8). Der geprüfte Adeamus-Bestand ist dort **nicht** abgelegt. Das ist Absicht, bis Sebastian zustimmt.

## 5. Prüfstand (Fakten)

**Wortschatz Band 1**
- [Fakt] 619 Einträge, 23 Lernwortseiten S.150–176. 15 Korrekturen aus der ersten Prüfrunde (u. a. sub/in, nōs, negāre, pōnere, mortālis, -ne, dum, ita neu) sind eingearbeitet; GPT hat 14 Zielwerte bestätigt und die entfernte vīs-Dublette.
- [Fakt] Sieben weitere Fehler (von GPT gefunden, von Claude im Buch bestätigt) sind korrigiert: vīnum n (S.151), fugere (m. Akk.) in L6 (S.156), honor m ohne Genitiv (S.157), iter, itíneris n (S.166), dēfendere (ā/ab) (S.172), mare Abl. Sg. (S.175), tempestās f (S.146).
- [Fakt] Das Betonungszeichen in itíneris, tétigī, néglegō steht so im Buch.
- **Offen:** nūllō modō (S.175): GPT liest im Buch „nūllo modō" (ohne Längenzeichen auf dem zweiten o), Claude konnte es nicht sicher erkennen. Weitere kleine Wortlautabweichungen: sacrum („Pl." im Buch, „Plural auch" in der Datei), lūdus (Semikolon), gekürzte oder umformulierte Anmerkungen bei prōdesse, cōpia, scelerātus, tam, ager, cōgnōscere, ante, oculōs vertere. Ein druckzeichengetreuer Zeile-für-Zeile-Vollvergleich aller Wortschatzseiten fehlt noch.
- **Offen:** L25 hat laut Inhaltsverzeichnis keinen eigenen Grammatikteil; die acht Lektürehilfen auf S.144–147 sind nicht vollständig geprüft.

**Grammatik Band 1**
- [Fakt] Seiten S.3–5 (Inhaltsverzeichnis) und S.180–237 wurden von Claude gesehen (L1–L5, L17–L24 Zeile für Zeile verglichen; L6–L16 stehen noch aus). Gefundene Fehler sind korrigiert: L4 (Bindevokal-Personen), L5 (-em/-es nur Mask./Fem.), L12 (Kongruenz Numerus+Genus), L19 (Adjektivendungen wie im Buch: meist wie Substantive, abweichend Abl. -ī, Gen. Pl. -ium, Nom./Akk. Pl. n. -ia), L20 (Possessivpronomen „wesentlich seltener"), L21 (Perfekt ire 2.Sg. isti).
- **Offen:** Grammatikseiten **L6–L16 (S.192–215)** noch nicht Zeile für Zeile verglichen; S.238–239 (Grammatische Grundbegriffe) ebenfalls.
- **Offen:** Seitenzuordnung aller 67 Grammatik-Kann-Einträge ist nicht vollständig direkt belegt.

**Aufgabentypen Band 1**
- [Fakt] GPT hat 227 nummerierte Hauptübungen (L1–25) zugeordnet: 182 passen zu den bisherigen Typen 1–49, 45 zu elf neuen Typen (Arbeitsnummern 50–60). Claude hat dazu Typ 61 „Vermutungen zum Text entwickeln" ergänzt (S.136 Ü4, L17, L22). Die Dateien enthalten jetzt 61 Typen.
- [Fakt] Neun Typen haben keine Haupttreffer, sieben davon belegt das Buch auf den Wortschatz-/Methodenseiten S.174 und S.177 (Vokabel abrufen, Merkhilfe, Präfixe, Komposita, Aufnahme, Zeichnen/Singen). Typ 23 „Wörterbuch verwenden": im Buch nur Nachschlagen im eigenen Vokabelverzeichnis (S.174), selbstständige Wörterbucharbeit nicht belegt. Typ 2 und 28 nur teilweise belegt.
- **Offen:** Die Zählung der 227 Hauptübungen durch GPT hat Claude nicht unabhängig nachgezählt. Die Musterlösungen zu Typ 38 und 39 sind unvollständig (Vokativ Plural „puellae" fehlt; „puellae aquam portat" ist bei Dativlesart ebenfalls richtig).

**Urteil von GPT (Runde 6, Nachricht 1560):** Keine 100-%-Übereinstimmung; fachliche Fehler sind von reinen Wortlautabweichungen zu trennen; Quellenstand für L25 und S.217–237 reicht noch nicht für eine vollständige Freigabe. **[Meinung Claude]:** Nach den Korrekturen ist der Stand gut, aber ein Vollvergleich der Wortschatzseiten und die Grammatik L6–L16 fehlen noch bis zur Freigabe.

## 5a. Abschlussrunde Band 1 (9.12., nach Sebastians Wunsch „erst Band 1 komplett fertig")

**Grammatik L6–L16 (S.192–215) und S.238–239: von Claude im Buch Zeile für Zeile gelesen und verglichen [Fakt].** Zwei Korrekturen eingebaut: L7 Gen. Sg. von *filius* = *filiī* (Doppel-ī, laut Buch), L9 Zusatz „ab, pro später" gestrichen (steht nicht im Buch). Sonst keine Abweichung. Damit sind die Regeln L1–L24 gegen das Buch verglichen. Offen bleibt nur die direkte Seitenzuordnung einzelner Kann-Einträge.

**Wortschatz S.150–176: Abgleich durch einen Sonnet-Helfer (Bericht: `Wortschatz Abgleich Bericht.md` im Paket) [Fakt zur Zählung, Befunde des Helfers noch NICHT von Claude am Buch bestätigt].**
- Wortzahlen L1–L24: 610 Wörter, stimmen je Lektion zwischen Buch und Datei. Kein Wort fehlt, keins zu viel.
- **L25: die Datei enthält 9 Einträge (nūbēs, cinis, avunculus, liber, tempestās, hortus, operīre, mediō diē, cōgere), die der Helfer im Lernwortschatz S.150–176 nicht findet.** Herkunft prüfen (vermutlich Lektürehilfen S.144–147). Bis geklärt: als „nicht belegt" behandeln.
- Wortlautabweichungen laut Helfer (vom Neuen am Buch zu bestätigen, dann Datei an den Buchwortlaut anpassen): prōdesse (L10), vīs (L17, Buch: „vīs, –, –, vim, vī f; Pl. vīrēs, vīrium"), ante und praeterīre „(m. Akk.)", quō „(rel. Satzanschluss)" fehlt (L21), sacrum „Pl. die Opferhandlung", cōpia „Pl. auch: die Truppen", scelerātus „Subst. der Verbrecher", ager „Pl. das Land", negāre „sagen, dass nicht", cōgnōscere „Perf. auch", oculōs vertere (L23).
- Längenzeichen, Lesesicherheit nur mittel: Helfer sieht in vīlla und ut dīcunt (L15, S.166ff.) kein Makron, Datei hat eins; umerīs (L18) unklar. **nūllō modō (S.175): bleibt ungeklärt**, auch Claudes Zoom reicht nicht (Reader-Zoom zu schwach). Vorschlag: Seite im Reader maximal vergrößern (Browser-Zoom, nicht Screenshot-Zoom) oder Sebastian um Foto bitten.
- Hinweis des Helfers: Der Reader-Tab heißt „Adeamus Allgemeine Ausgabe Band 1 | E-Book-Migration" (DEMO). Ob das inhaltlich dieselbe Vorlage wie „Ausgabe C" ist, ist **nicht geprüft**. Das ist vor jeder Freigabe zu klären (Titel des Cornelsen-Zugangs, Seitenzahlen stimmen mit dem Inhaltsverzeichnis überein).

**Weiterhin offen in Band 1:** Typ 38/39 Musterlösungen, 227-Übungen-Zählung stichprobenweise nachzählen, Typ 61 durch GPT prüfen lassen, Abschlussurteil von GPT. Danach erst Datenbank (nur mit Sebastians Okay).

**Nachtrag (gleicher Tag):**
- [Fakt] Buch-Identität geklärt: Impressum S.2 nennt ISBN 978-3-637-01921-8 (Schülerbuch, Ausgabe C, 1. Auflage, 4. Druck 2026; E-Book 978-3-637-02377-2). Der Shop-Titel „Allgemeine Ausgabe … E-Book-Migration" ist nur die Benennung des Zugangs.
- [Fakt] Die 9 Einträge in L25 stammen aus den Wortangaben der Lektüre S.144–147 (Feld `wortangaben_lektion_25`), nicht aus dem Lernwortschatz. Das ist so gewollt und in `quelle` vermerkt.
- Die 11 Wortlautanpassungen des Helfers (sacrum, cōpia, scelerātus, ager, negāre, cōgnōscere, ante, praeterīre, vīs, prōdesse, oculōs vertere) sind **in beiden JSON-Dateien eingearbeitet, aber nur auf Helferbasis**. GPT oder du gegenprüfen sie am Buch. Nicht geändert, weil ungeklärt: quō „(rel. Satzanschluss)", nūllō modō, vīlla, ut dīcunt, umerīs.

**Runde 7 (GPT, Werkstatt Nachricht 1564, 9.12.) [Fakt]:** Alle 11 Wortlautänderungen sind vom Buch bestätigt (S.153, 160, 163, 164, 168, 169, 173, 175, 176). Typ 61 fachlich richtig. Typ 38/39 waren falsch/ungeeignet und sind korrigiert (puellae auch Vokativ Pl.; Typ 39 jetzt mit zwei Subjekten: „puella et servus aquam portat" → portant). Kleinigkeiten angepasst: sacrum Komma, lūdus Semikolon, vīs „Pl. auch:". Die Aufgabentypen in `Lerndaten v2` und `Lektionsdaten` sind jetzt identisch (61).
**GPT-Gesamturteil: keine 100-%-Freigabe für Band 1; Prüfstand.** Risiken laut GPT: (1) zulässige Lösungen falsch bewertet, (2) abweichende Typenkataloge je Datei (jetzt behoben), (3) Verwechslung von Teilbestätigung mit buchstabengetreuem Gesamtband.
**Noch offen in Band 1:** Längenzeichen vīlla, ut dīcunt, umerīs (nūllō modō ist nach Buchtextschicht auf „nūllo modō" gesetzt); quō „(rel. Satzanschluss)"; direkte Seitenzuordnung der 67 Grammatik-Einträge; Zählung der 227 Übungen nicht unabhängig nachgezählt; L25-Randangaben. Das ist ein Prüfstand, **keine Basisfreigabe**.

## 6. Band 2 und Band 3

- [Fakt] Freigeschaltet am 9.12.2026 (Bestellung 59413394, 0,00 €), Laufzeit **bis 8.1.2027**. Der Nutzer hat die Lizenzcodes selbst eingegeben.
- Reader-Links (im Chrome-Browser des Nutzers, bereits angemeldet):
  - Band 1: https://ebook.cornelsen.de/auth/220053703/ebook
  - Band 2: https://ebook.cornelsen.de/auth/220053704/ebook
  - Band 3: https://ebook.cornelsen.de/auth/220053705/ebook
- Bedienung des Readers: Doppelseitenansicht; Seitenfeld unten Mitte, Strg+A, Seitenzahl tippen, Return, 3–4 Sekunden warten, dann Zoom auf den Seitenbereich. Gerade Zahl = linke Seite des Doppels.
- [Fakt] Inhaltsverzeichnis Band 3 (S.4–5) gelesen: Lektionen 51–68 (Deponentien, Gerundium/Gerundivum, Konjunktiv im Haupt- und Nebensatz, Relativsätze, Philosophie-/Renaissance-Texte). Band 2 (Lektionen 26–50) Inhaltsverzeichnis noch nicht gelesen.
- **Offen:** Für Band 2 und 3 gibt es noch **nichts erfasst**: weder Wortschatz, Grammatik, Kann-Einträge noch Aufgabentypen. Das muss **vor dem 8.1.2027** passieren, weil danach der Zugang endet.

## 7. Lehrplanabgleich (Bayern LehrplanPLUS, Latein 2. Fremdsprache)

- [Fakt] Klasse 6: ca. 450 Wörter; Klasse 7: ca. 900 kumulativ; Klasse 8: ca. 1300 kumulativ. Klasse 9: Übergangslektüre, Nepos/Caesar/Martial; Klasse 10: Originallektüre (Cicero, Catull, Ovid, Plinius).
- [Fakt] Adeamus! 1 C ist laut amtlichem Verzeichnis für Jgst. 6 zugelassen; Band 2 für Jgst. 7, Band 3 für Jgst. 8 (Quelle laut GPT: km.bayern.de, 5_Gymnasium_LPPLUS-3.pdf, S.35).
- [Fakt, GPT] Band 1 deckt die Klasse-6-Themen ab; kein ganzer Block späterer Klassen als Vorgriff. Nicht belegt sind noch Einzelstellen (Ostia, Aquädukte, Kalender, Auspizien, Aussprache, Lernplanung); Prüfstellen S.136–141, 148–149, 272–275, 118.
- [Annahme] Klasse 9 und 10 brauchen **andere Quellen** als Adeamus (Originalautoren, Edition und Nutzungsstatus je Text dokumentieren). GPT hat dazu Quellen recherchiert (Werkstatt Nachricht 1523: DCC Core, Perseus, Whitaker's Words, Gutenberg u. a. mit Lizenzbefund).

## 8. DEINE AUFGABE (klar definiert)

**Phase A – Bestand übernehmen und neu bewerten (zuerst, ohne Rückfrage an den Nutzer):**
1. Lies dieses Dokument und alle Dateien. Lies in der Werkstatt Wunsch 183 komplett (Nachrichten 1503, 1504, 1507, 1523, 1528, 1556, 1559, 1560 und den Bericht-ZIP 1550–1555).
2. Bewerte unabhängig: Was ist belegt, was nicht? Wo ist der Bestand falsch, unvollständig oder schlecht gebaut? Gib ein Urteil mit Fakten, Annahmen, Meinungen getrennt und nenne, wie sicher du bist.
3. Prüfe besonders das Datenmodell der Messbarkeit (Kann-Einträge pro Lektion): Reicht es, um pro Lektion zu sagen, was ein Kind kann? Was fehlt?

**Phase B – Band 1 abschließen (Ziel: 100 % belegt):**
- Wortschatzseiten S.150–176 Zeile für Zeile gegen die Datei vergleichen (Wortlaut, Längenzeichen, Genus, Zusätze).
- Grammatik L6–L16 (S.192–215) und S.238–239 gegen die Regeln prüfen; Seitenzuordnung der 67 Grammatik-Einträge belegen.
- Typ-Zählung der 227 Hauptübungen stichprobenweise nachzählen; Musterlösungen Typ 38/39 reparieren; nūllō modō klären.
- Danach neue Runde bei ChatGPT (Werkstatt, Wunsch 183), Abschlussurteil einholen.

**Phase C – Band 2 und 3 erfassen (Frist 8.1.2027):** dieselben Listen wie Band 1 (Wortschatz exakt, Grammatikregeln eigene Worte, Kann-Einträge pro Lektion, Aufgabentypen, Formen). Zuerst die Inhaltsverzeichnisse lesen und einen Plan je Lektionsblock machen.

**Phase D – erst nach ausdrücklichem Okay des Nutzers:** geprüften Bestand in die Datenbank ablegen (neue Tabellen, Prüfstatus je Eintrag, alte Collatinus-Daten getrennt halten). Davor höchstens leere Tabellenstruktur vorbereiten, **und auch das nur nach seinem Satz.**

**Danach (noch nicht begonnen):** Konzept der App (Abenteuer-Geschichte Klasse 6–9, eigener Wiederholungsmodus, dreisprachige Wortkarten Latein/Deutsch/Englisch), Quellen für Klasse 9/10. Das ist nachrangig, solange die Datenbasis nicht fertig ist.

## 9. Arbeitsweise: Helfer (wichtig)

- **Du (Fable) steuerst, entscheidest, bewertest und formulierst die Ergebnisse.** Du machst **keine** Fleißarbeit selbst.
- **Billigere Helfer** (Subagenten mit günstigem Modell, z. B. Sonnet oder Haiku) laufen im Hintergrund und **dürfen ohne Rückfrage gestartet werden**. Dafür gedacht:
  - Buchseiten lesen und abschreiben (Reader-Seiten per Zoom lesen, Tabellen strukturieren),
  - Zeile-für-Zeile-Vergleiche (Datei gegen Buchseite),
  - Web-Recherchen und Quellenvergleiche,
  - Zählen, Sortieren, Formatieren von Daten, JSON-Bau.
- Du bleibst bei: Urteil, Konflikte zwischen Helfern entscheiden, Fehlerstellen am Buch selbst gegenprüfen, Freigabe-Vorschläge, Text für den Nutzer.
- **Helfer prüfen sich nicht selbst.** Wichtige Befunde gegen das Buch (oder durch ChatGPT) prüfen lassen, nicht durch denselben Helfer.
- Nicht still auf Helfer warten: dem Nutzer kurz sagen, was läuft.
- **Nicht mit Fable billige Sachen machen.** Wenn du merkst, dass du Seiten abtippst oder Listen vergleichst, gib es an einen Helfer ab.

## 10. Bekannte technische Stolpersteine

- Der Browser-Tab mit dem Cornelsen-Konto kann einfrieren (Screenshots laufen in Zeitüberschreitung). Dann Tab schließen und neuen öffnen, nicht wiederholen.
- Der Reader-Tab für Band 1 war lange stabil. Bei Fehlern frischen Tab öffnen.
- Das Cornelsen-Shop-Formular verlangt Pflicht-Häkchen (Zustimmung zu digitalen Inhalten); die setzt der Nutzer selbst.
- Dateinamen ohne Sonderzeichen halten.

## 11. Offene Nebenpunkte

- Werbewiderspruch-Entwurf in Gmail, nicht gesendet; Newsletter-Bestätigungsmail nicht anklicken.
- Mathe-App/Lern-App („SCHULE APP") ist ein anderer Zweig; hier geht es **nur** um Latein.
- Wunsch 183 bleibt in der Werkstatt offen (Status „freigegeben", noch kein Abschluss).
