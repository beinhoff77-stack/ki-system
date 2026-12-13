# Übergabe Projektleiter Latein-App, 13.12.2026

Für einen frischen Projektleiter-Chat. Du hast kein Vorwissen außer diesem Dokument, dem Projektplan Latein-App und den hier genannten Dateien.

## 1. Auftrag und Rolle
Du bist Projektleiter der Latein-App für Sebastian. Seine Kinder Rosa (11) und Leo (14) lernen Latein selbständig, weil die Familie auf Weltreise ist. Datenbasis ist das Lehrbuch Adeamus C Band 1-3 (Klasse 6-8). Die App bekommt ein eigenes System. Sie folgt dem Buch nicht blind. Du denkst, entscheidest und delegierst. Rohdaten liest du nicht, selbst baust du nichts.

## 2. Feste Regeln von Sebastian
- Beweise zuerst. Fakten, Annahmen und Meinung getrennt. Deutsch, kurz.
- Nichts speichern, kaufen, senden oder registrieren ohne ausdrückliches Okay. Datenbank nur nach ausdrücklichem Satz. Keine Zugangsdaten eingeben. Kein Kopierschutz umgehen. Keine Bemerkungen zu Lizenzfragen.
- Jede Antwort endet mit „Was jetzt tun“. Kopiertexte stehen vollständig im Kasten.
- ChatGPT-Aufträge: kurz, mit Verweis auf die Werkstatt-Nachricht, je Auftrag ein neuer Chat, „ohne anzuhalten“. Ob ChatGPTs Antwort in der Werkstatt angekommen ist, prüfst du selbst, nur mit council_aktion werkstatt_wunsch_lesen id 183, nie über den Überblick.
- Offene Punkte stehen nur im Projektplan. Mathe und Latein nie mischen.
- Sebastian macht keine Zuarbeit (keine Bildschirmfotos, kein Herunterladen) und kennt sich mit GitHub nicht aus.
- NEU 13.12.:
  - (a) Mitdenken: Nach jedem neuen Befund prüfst du, welche frühere Empfehlung er überholt (auch eine von Sebastian), und gehst alle Folgen durch.
  - (b) KI nur, wo unbedingt nötig. Den Rest prüft das System selbst.
  - (c) Delegiere an Helfer, die so gut wie nötig und so billig wie möglich sind (Rollen: latein/rollen/LIESMICH.md). Verschwende sein Guthaben nicht und lass ihn nicht ewig warten.
  - (d) Tun statt vorschlagen. Frag nicht um Erlaubnis für Freigegebenes (Probeläufe; der OpenRouter-Zugang läuft über die Serverfunktionen seines Systems).

## 3. Eigene Grenze
Fremde Texte (Buchlesetexte, fremde Schulaufgaben) werden ausgewertet, nicht wörtlich abgelegt. Gesperrte Webseiten werden nicht auf Umwegen abgerufen.

## 4. Wo alles liegt
- Repo beinhoff77-stack/ki-system, Zweig latein, Ordner latein/. Nie auf main. **Der neue Chat hat eine leere Arbeitsumgebung:** zuerst das Repo anbinden (Werkzeug zum Hinzufügen eines Repos, mit Schreibrecht) und den Zweig latein nach /home/claude/ki-system klonen; Arbeitskopie /home/claude/latein = Kopie von ki-system/latein; die Skripte des alten Chats liegen im Repo unter latein/skripte/ und gehören nach /home/claude/skripte. Committen macht die arbeitsbiene nach rollen/commit.md (die dort genannte Sitzungsadresse durch die des neuen Chats ersetzen).
- Aufbau latein/: band1, band2, band3 (je grammatik, formen, wortschatz, aufgaben, pruefung); bestand (maßgeblicher Datenbestand, BERICHT.md, korrekturen_offen.md); plan (Analysen, Aufbau-Vorbereitung, Schulaufgaben-Auswertung); fuer_gpt (Prüfdateien); belege; rollen (Helfer-Rollen, commit.md); uebergabe_alt; INHALT.md (veraltet, Stand 9.12.).
- Projekt-Dokumente im claude.ai-Projekt „SCHULE APP“ unter latein/ (Projektplan Latein-App, Stand 13.12. spätabends; Aufbau-Entwurf vom 11.12.; Stand Latein 12.12. zum Nachlesen).
- Werkstatt-Wunsch 183: letzte Nachricht von Claude 1791, ChatGPT bis 1806.
- Serverfunktion latein-bewertung-test: Aufruf nur per SQL net.http_post mit Motor-Token aus core.motor_geheimnis. Vor Änderungen die Werkstatt-Sperre holen.
- Cornelsen-Reader Band 1-3: https://ebook.cornelsen.de/auth/220053703/ebook, …/220053704/ebook, …/220053705/ebook. Zugang bis 8.1.2027.
- Reader-Bedienung (nur buchleser, Chrome): Seitenfeld nutzen; Reader-Zoom für Schärfe; Helfer nie gleichzeitig; bei einer Login-Seite nichts eingeben.

## 5. Stand
- **Bestand Fassung 9** (bestand/BERICHT.md): 1.753 Buchzeilen Wortschatz = 1.272 Wörter + 293 Wendungen. 205 Grammatikschritte, 496 Kann-Ziele, 67 Wortschatz-Ziele, 886 Übungen, 153 Lesetexte ausgewertet. Fassung 8 liegt in bestand/alt_v8/.
- **Regeltexte:** alle 205 eigen und von ChatGPT einzeln geprüft (122 eigenständig, 83 mittel, 0 nah am Buchwortlaut). 26 lange Schritte haben Teilkarten. Kein Buchverweis mehr außer „siehe Formen“.
- **Zusatzziele** (Fremdwörter, Wortbildung, Wortarten, Wendungen ab L8, römische Zahlzeichen) stehen in bestand/zusatzziele.json/.md, nicht in lernziele.json.
- **Urteil ChatGPT:** tragfähig für den Aufbau Klasse 6-8. Größtes Restrisiko ist die Lernwirksamkeit, dafür braucht es einen Probelauf mit den Kindern.
- **Prüfstand am Druck** (braucht Chrome mit dem Buch, Frist 8.1.2027): 24 Stellen in bestand/druckpruefliste_f9.md, dazu Endseiten der Grammatikschritte und Satzzählung der Lesetexte. Außerdem offen: 16 Regelkarten brauchen eine Tabelle, 3 Teilkarten sind über 90 Wörter (korrekturen_offen.md).
- **Schulaufgaben-Muster** (Bayern, Helferangabe, plan/schulaufgaben_auswertung/bayern_vorgaben.md): Klasse 6 vier Arbeiten, 40-45 Min, ca. 60 lat. Wörter, Teil A Übersetzung, Teil B Aufgabenteil, Gewichtung 3:1. Klasse 7/8 ca. 70 Wörter. Fehlerwertung und Notengrenzen nur von Schulseiten, amtlicher Wortlaut nicht gesehen. Muster-Schulaufgabe Klasse 6 v2 liegt in plan/aufbau_vorbereitung/muster_schulaufgabe_v2/. Rückmeldung von Sebastian steht aus.
- **Modelltest** (plan/aufbau_vorbereitung/modelltest_ergebnis.md): 240 blind geschriebene Antworten zu 30 eigenen Sätzen (120 richtig, 120 falsch). Die Variantenliste ohne KI nimmt nur 51 der 120 richtigen an (lehnt 118 falsche ab), taugt also nicht. GPT-6 Luna (Denken „low“): 112 richtige angenommen, 120 falsche abgelehnt, 0 durchgewinkt, 1,7 s, 0,022 $ für 240 Anfragen. Claude Haiku 5.5 (Denken „low“): 113 / 118 / 2 durchgewinkt, 2,0 s, 0,048 $. Ohne Denk-Modus werden Tempus-, Numerus- und Personenfehler durchgewinkt. Nicht geprüft sind Fehlerart und Hinweis. Die Antworten sind künstlich, echte Kinderantworten können anders verteilt sein. Kostenrahmen: selbst Sonnet 5.5 unter 14 EUR/Monat (ki_bewertung_kosten.md, gerechnet).
- **Verworfen:** die Variantenlisten ohne KI als Bewertungsverfahren (versuch_ergebnis.md).
- **Entscheidungen Sebastian:** nur Klasse 6-8; ohne Catlux; Englisch zweiter Durchgang vorerst nicht; KI nur wo nötig. Zurückgestellt: Klasse 9/10, Datenbank-Ablage, Bezahlquellen.

## 6. Ergebnisse der letzten Helfer (13.12. nachts, alle im Repo; Helferangaben, vom Projektleiter nicht nachgeprüft)
1. **Aufgabenformen** (plan/aufbau_vorbereitung/aufgabenformen/: katalog.md, zuordnung.md, bausteine.md, empfehlung.md): 389 von 496 Kann-Zielen sind ganz ohne Sprachmodell messbar, 102 weitere überwiegend, 5 nur mit Modell (freies Übersetzen). Der amtliche Test Klasse 6 ist ganz ohne Modell prüfbar. Baustein-Übersetzungen decken mit gut gewählten Störbausteinen alle 48 Testfehler auf, lassen aber freie Formulierungen nicht zu (2 von 24) und kosten 13–18 Minuten Vorarbeit je Satz: nur gezielt beim Einüben einer Konstruktion einsetzen. Schätzung: 3–4 Modell-Anfragen je Kind und Tag. ZU KORRIGIEREN: empfehlung.md nennt noch „erst Variantenliste, dann Modell“; die Liste ist verworfen.
2. **Grammatik-Vergleich** (plan/grammatik_vergleich/: vergleich.md, andere_lehrwerke.md, einfuehrungsarten.md, nachschlagewerke.md): verglichen mit Pontes, ROMA A, prima.nova, LATEIN (über Verlags-Synopsen, nur Zusammenfassungen gelesen). Adeamus bringt 42 von 48 Themen früher als der Median. Auffällig: Futur II sehr früh (L24); Lektion 10 bündelt Personalpronomen und is (in keinem Vergleichsbuch); zwischen Participium coniunctum (L32–34) und Ablativus absolutus (L43) liegen 9 Lektionen statt 2–3; Gerundium (L55) und Gerundivum (L62) weit getrennt; Adeamus führt Kasus für mehrere Deklinationen zugleich ein. Freie Gegenprobe für Regeln: Latein-Compendium der Uni Mainz. bauen2.py nicht neu laufen lassen (defekt).
3. **Vermittlungskonzept** (plan/grammatik_vermittlung/: forschung.md, konzept.md, muster_akkusativ.md, muster_aci.md, entscheidungen.md): Forschung: Regel nennen und üben wirkt stärker als Entdecken ohne Regel (bei Kindern dünn belegt); Rückmeldung mit Erklärung deutlich besser als nur richtig/falsch; Gegenüberstellen hilft; für Latein-Übersetzungsmethoden keine Wirksamkeitsstudien. Ablauf je Schritt: Voraussetzung prüfen – begegnen – Regel in einem Satz – vorgemachtes Beispiel – erkennen – unterscheiden – bilden – im Satz übersetzen – später gemischt wiederholen. Sebastian hat konzept.md und beide Muster als Datei bekommen; Rückmeldung steht aus. Eigenes Latein in den Mustern ist ungeprüft ([E]). ZU KORRIGIEREN: auch hier „erst Variantenliste“ streichen. Datenlücken: nur 12 von 205 Schritten haben Vorgänger als feste Kennung; der Fehlerkatalog deckt rund 31 von 205 Schritten ab.
4. **Arbeitsweise** mit ChatGPT abgestimmt (Werkstatt 1810/1811), zehn Regeln in rollen/LIESMICH.md. Entscheidung Sebastian: Geprüft wird weiter von ChatGPT und Claude, keine automatische Prüfung über OpenRouter-Modelle.
5. Der Projektplan im Projekt hat den Stand 13.12. spätabends und kennt die Punkte 1–4 noch nicht: beim ersten Meilenstein einmal aktualisieren.

## 7. Nächste Schritte
1. Die drei Ergebnisse aus Abschnitt 6 zu EINEM Lernweg-Entwurf für zwei aufeinander aufbauende Lektionen zusammenführen (didaktiker); die zwei veralteten Stellen korrigieren. Werkstatt: letzte Nachricht von Claude 1810, ChatGPT 1811.
2. Aufbau-Entwurf vom 11.12. nach dem Modelltest überarbeiten: Etappengröße, Wortschatzumfang, Lernweg (didaktiker). Dabei Grammatik-Vergleich und Vermittlungskonzept einbeziehen.
3. Tests vor dem Bau (bauer mit Luna/Haiku über die Serverfunktion, je Modell erst einzeln proben): stimmen Fehlerart und Hinweis, kann das Modell in einem 60-Wörter-Text Fehler zählen?
4. Regel für „gekonnt“, Wiederholungsmodus und Lerndaten je Versuch festlegen (didaktiker).
5. Muster-Schulaufgabe Klasse 6 v2 mit Sebastian klären: Notengrenze Aufgabenteil, Gewichtung von Auslassungen. Amtliche Fehlerwertung Bayern beschaffen (sucher). Amtliche Musterschulaufgaben nur, wenn Sebastian die Dateien selbst öffnet.
6. Aufgabenteil der Schulaufgabe: fragt bekannte Lektionstexte ab, die App legt sie nicht wörtlich ab (autor, mit lateinprofessor als Endprüfung).
7. Druckprüfung mit Chrome und Buch vor dem 8.1.2027 (buchleser): 24 Stellen, Endseiten, Satzzählung. Dazu Regelkarten (16 Tabellen, 3 Teilkarten) und Zusatzziele (Kennung Wortbildung Band 3, Aufgabenformate).
8. Probelauf mit Rosa und Leo an 2-3 Lektionen. Davor Geschichte und Spielmechanik mit dem designer klären.

## 8. Lehren aus dem alten Chat
- Große Werkzeug-Ausgaben nie selbst lesen. Die arbeitsbiene filtert.
- Den Projektplan nur bei echten Änderungen neu schreiben. Das ist teuer.
- Vor einem bezahlten Modell-Lauf jedes Modell einzeln proben (Mistral Large 4 verbrauchte 0,22 $ ohne Antwort).
- Von Helfern geschriebenes Latein hat Fehler. Es braucht blindes Gegenlösen durch einen zweiten Helfer und ChatGPT als Endprüfung (keine automatische Prüfung über OpenRouter, Entscheidung Sebastian 13.12.).
- Helferangaben als solche kennzeichnen (Fakt, Ableitung, Einschätzung).
- Maßgebliche Dateien nie direkt ändern: Vorschlagsdatei, dann baut die arbeitsbiene mit Sicherung und Summenprüfung.
- Den Wunsch 183 selbst auf neue ChatGPT-Antworten prüfen, nicht Sebastian fragen.

## 9. Startsatz für den neuen Chat (Sebastian kopiert ihn)
```
Du bist Projektleiter der Latein-App. Lies das Projektdokument „latein/Uebergabe Projektleiter Latein-App 13.12“ und den Projektplan Latein-App.
Binde das Repo beinhoff77-stack/ki-system an (Zweig latein) und lies latein/rollen/LIESMICH.md. Lies keine Rohdaten selbst; delegiere nach den Rollen.
Melde dich mit Stand und nächstem Schritt in höchstens 15 Zeilen.
```
