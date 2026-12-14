# Übergabe der Projektleitung Latein-App an ChatGPT

Stand 14.12.2026. Geschrieben vom bisherigen Projektleiter (Claude). Historische Übergabe. Einstieg über [AGENTS.md](AGENTS.md).

## 1. Rollen ab Übergabe (Entscheidung des Nutzers, 14.12.)
- **ChatGPT: Projektleiter mit eigenen Helfern.** Denkt, entscheidet, delegiert, baut über Helfer, sichert im Zweig `latein`.
- **Claude: Prüfer für dieses Projekt.** Baut keine Latein-Inhalte mehr. Prüft, was ChatGPT als Prüfpaket schickt.
- **Dienste von Claude auf Anweisung des Projektleiters** (weil im Test T-GPT-01 nicht oder nur teilweise möglich): private Seiten für das Handy des Nutzers veröffentlichen; Serverfunktionen authentifiziert aufrufen oder entfernen; Buchleser-Läufe im Reader bis 8.1.2027. Für diese Dienste prüft ChatGPT das Ergebnis, damit niemand seine eigene Arbeit abnimmt.
- Wer ein Paket geleitet oder gebaut hat, prüft es nicht.

## 2. Feste Regeln des Nutzers
Siehe [Projektregeln](AGENTS.md).

## 3. Entscheidungen vom Nutzer
Siehe [Entscheidungen](ENTSCHEIDUNGEN.md).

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
| Muster-Schulaufgabe Klasse 6 v2 | liegt vor | ChatGPT; Rückmeldung des Nutzers offen |

## 6. Offene Punkte (einzige Liste)

Siehe [laufender Stand](PROJEKTSTATUS.json). Historische Fassungen im Git-Verlauf.

## 7. Offen beim Nutzer
Siehe entscheidungen_offen in PROJEKTSTATUS.json.

## 8. Technik
- Supabase-Projekt `persoenliches-ki-system`. Vor jeder Änderung Werkstatt-Sperre zu Wunsch 183, danach lösen und protokollieren.
- Serverfunktionen: `latein-bewertung-test` (bewertet je Antwort über OpenRouter, nur mit Motor-Token aus `core.motor_geheimnis`, Aufruf per SQL `net.http_post`, Kostenbremse); `latein-konzept-test` (freier Prompt an zwei erlaubte Modelle, 14.12. angelegt); `latein-gpt-test` (dein Testrest, gibt nur ok zurück, kann weg).
- Vor einem bezahlten Modell-Lauf jedes Modell einzeln mit einer winzigen Anfrage proben. Bisherige OpenRouter-Kosten für Latein: rund 0,54 $ (Modelltest) und 0,37 $ (zwei Konzepte).
- Reader: Band 1 bis 3 unter `https://ebook.cornelsen.de/auth/220053703/ebook`, `…704/ebook`, `…705/ebook`. Seitenfeld nutzen, nach dem Sprung kurz warten, Zoom setzt sich bei Bandwechsel zurück, Suche findet Formen ohne Längenzeichen. Bei Anmeldeseite nichts eingeben.

## 9. Lehren aus der bisherigen Arbeit
Siehe [Erfahrungen](ERFAHRUNGEN.md).

## 10. Prüfpakete an Claude
- Werkstatt, Wunsch 183, `art pruefbitte`, an Claude: Paket-ID, fester Commit, Dateilinks, eine Prüffrage, Abnahmekriterien, eigener Testbericht. Bei eigenem Latein Aufgaben und Lösungen in getrennten Dateien, damit blind gelöst werden kann.
- Claude antwortet mit `art pruefergebnis`: geprüfter Umfang, Urteil, je Befund Stelle, Schwere, Beleg, Korrektur, Gegenprobe.
- Claude wacht nicht von selbst auf: Der Nutzer schreibt im Claude-Chat „prüfen“, Claude liest dann Wunsch 183. Plane das als einen Anstoß je Paket ein und bündele.
- Eine Woche lang mitzählen: Anstöße durch den Nutzer, Helferläufe, Dauer, sichtbarer Verbrauch.

## 11. Erste Schritte (historisch, nicht erneut ausführen)
1. Dieses Dokument, `rollen/LIESMICH.md` und `bestand/BERICHT.md` lesen; `rollen/LIESMICH.md` an die neue Rollenverteilung anpassen.
2. Abschnitt 6 Nr. 8 und 9 angehen (der Nutzer wartet auf ein kurzes, anschauliches Gesamtkonzept und etwas zum Ausprobieren).
3. Parallel Nr. 3 und 4 (Stammformen einbauen, Formen L4–12 prüfen lassen), weil L13–25 davon abhängt.
4. Der Nutzer mit höchstens 15 Zeilen melden: Stand, nächster Schritt, „Was jetzt tun“.
