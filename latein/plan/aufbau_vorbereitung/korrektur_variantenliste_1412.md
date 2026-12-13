# Korrektur: Variantenliste ohne KI (Stand 14.12.2026)

Beschluss: Die Variantenliste ohne KI ist als Bewertungsverfahren verworfen (versuch_ergebnis.md, modelltest_ergebnis.md). Freie Übersetzungen bewertet direkt ein KI-Modell (GPT-6 Luna, Denken „low“; Ersatz Claude Haiku 5.5). Sicherungen der Vorlagen: `/home/claude/skripte/korrektur_1412/sicherung/`.

## A. Geänderte Stellen

| # | Datei (unter plan/) | Zeile | alt | neu |
|---|---|---|---|---|
| 1 | aufbau_vorbereitung/aufgabenformen/empfehlung.md | 9 | „Die App prüft zuerst selbst und fragt das Modell nur, wenn sie die Antwort nicht kennt.“ | „Freie Übersetzungen gehen direkt an das Modell zur Bewertung; eine Variantenliste davor entfällt (verworfen).“ |
| 2 | aufbau_vorbereitung/aufgabenformen/empfehlung.md | 20 | „bei Übersetzung zuerst System, dann Modell“ | „bei Übersetzung direkt Modell“ |
| 3 | grammatik_vermittlung/konzept.md | 6 | „…ein Sprachmodell kommt nur bei freien Übersetzungen ins Spiel, die die Variantenliste nicht erkennt.“ | „…ein Sprachmodell kommt nur bei freien Übersetzungen ins Spiel und bewertet sie direkt.“ |
| 4 | grammatik_vermittlung/konzept.md | 21 | „frei: Variantenliste, nur bei Nichterkennen Sprachmodell (Modelltest)“ | „frei: Sprachmodell direkt (Modelltest)“ |
| 5 | grammatik_vermittlung/entscheidungen.md | 55 | „Zweistufig: Zuerst die Variantenliste (kostet nichts). Nur wenn sie ‚unbekannt‘ sagt, fragt das System das Modell, …“ und Schlusssatz „Jede vom Modell als ‚richtig‘ bewertete neue Antwort wandert in die Variantenliste …“ | „Direkt: Das Modell bewertet jede freie Übersetzung und darf ausschließlich aus einer festen Liste ‚richtig / falsch / Fehlerart X‘ wählen.“ Rest des Absatzes (Hinweistext aus Katalog) unverändert. Schlusssatz ersatzlos entfernt. |
| 6 | grammatik_vermittlung/entscheidungen.md | 61 | „Nur die freie Übersetzung, die die Variantenliste nicht erkennt, braucht ein Modell.“ | „Nur die freie Übersetzung braucht ein Modell.“ |
| 7 | grammatik_vermittlung/entscheidungen.md | 85 | „als Testdaten für Variantenliste und Modell“ | „als Testdaten für das Modell“ |
| 8 | grammatik_vermittlung/muster_akkusativ.md | 116 | „Prüfung: Variantenliste (z. B. …). Wird die Antwort von der Liste nicht erkannt, geht sie an die Prüfinstanz (Modelltest: …; die Variantenliste allein nahm nur 51 von 120 richtigen an).“ | „Prüfung direkt durch die Prüfinstanz (zulässige Fassung z. B. …; Modelltest: …; die Variantenliste allein nahm nur 51 von 120 richtigen an und ist verworfen).“ |
| 9 | grammatik_vermittlung/muster_aci.md | 107 | „Akzeptiert (Variantenliste, aus lemmata …)“ | „Akzeptiert (zulässige Fassungen, aus lemmata …)“ |
| 10 | grammatik_vermittlung/muster_aci.md | 108 | „Variantenliste: ‚dass der Sklave …‘“ | „Zulässige Fassungen: ‚dass der Sklave …‘“ |
| 11 | grammatik_vermittlung/muster_aci.md | 119 | „Prüfung durch Variantenliste (…) und nur bei Nichterkennen durch die Prüfinstanz mit festen Fehlerarten.“ | „Prüfung direkt durch die Prüfinstanz mit festen Fehlerarten (zulässige Fassungen: …).“ |

Summe: 11 Stellen in 5 Dateien geändert (Diff gegen Sicherung: 2 + 2 + 3 + 1 + 3 Zeilen). Keine weiteren Änderungen.

## B. Fundstellen in plan/, nicht geändert

Nicht geändert, weil außerhalb des Auftrags oder Versuchsdokumentation:

- **aufbau_vorbereitung/aufgabenformen/katalog.md, Zeile 134 (Prüfregel A12): noch zweistufig.** „Zuerst prüft die App selbst: exakter Treffer in der Variantenliste/Musterlösung … → angenommen. Alles andere geht an das Sprachmodell.“ Empfehlung: korrigieren.
- **grammatik_vermittlung/entscheidungen.md, Zeile 41:** „Beleg für den Wert einer billigen Prüfung: … Variantenliste allein …“. Kein Zweistufen-Vorschlag, aber stützt sich auf das verworfene Verfahren. Zweifel: umformulieren oder stehen lassen.
- **uebergabe_13-12.md, Zeilen 45 und 47:** „ZU KORRIGIEREN“-Hinweise. Die Sache ist für empfehlung.md und konzept.md erledigt; Übergabe selbst nicht geändert.
- **aufbau_vorbereitung/aufgabenformen/zuordnung.md, Zeile 268** und **skripte/zuordnung_md.py, Zeile 159:** „Gemessen ist nur die Variantenliste (51 von 120 …)“. Feststellung, kein Vorgehen. Unverändert belassen.
- **aufbau_vorbereitung/aufgabenformen/bausteine.md** (Zeilen 205–221, 279–280) und **skripte/bausteine_bericht.py** (Zeilen 319, 328, 368): Vergleich und Messung, kein Vorgehen. Unverändert.
- **aufbau_vorbereitung/aufgabenformen/katalog.md, Zeilen 129, 135:** Messung und Schwäche, kein Vorgehen. Unverändert.
- **aufbau_vorbereitung/modelltest_ergebnis.md** und **versuch_varianten/protokoll.md:** Versuchsdokumentation, per Auftrag nicht geändert.

## C. Zweifel (nicht geändert)

1. empfehlung.md Zeile 33: Annahme „die App erledigt davon etwa ein Drittel selbst (43 % der richtigen Antworten)“ und damit „3 bis 4 Anfragen je Kind und Tag“ stammen aus dem verworfenen Verfahren. Ohne Vorab-Liste steigt die Zahl der Modellanfragen, Kostenaussage in Zeile 5 und 35 prüfen.
2. empfehlung.md Zeile 21 (Tabelle Stufe 5): „Teil A System + Modell“ ist mehrdeutig, weil freie Übersetzung jetzt nur noch Modell ist.
3. muster_aci.md Zeilen 107–108: Ich habe „Variantenliste“ durch „zulässige Fassungen“ ersetzt; das ist eine Wortwahl-Entscheidung, bitte gegenlesen.

## D. Nachtrag 14.12.: Stellen aus B (a und b)

| # | Datei (unter plan/) | Zeile | alt | neu |
|---|---|---|---|---|
| 12 | aufbau_vorbereitung/aufgabenformen/katalog.md | 134 | „Zuerst prüft die App selbst: exakter Treffer in der Variantenliste/Musterlösung oder einer bereits freigegebenen früheren Antwort → angenommen (ohne Modell). Alles andere geht an das Sprachmodell mit“ | „Jede Antwort geht direkt an das Sprachmodell, mit“ |
| 13 | grammatik_vermittlung/entscheidungen.md | 41 | „Beleg für den Wert einer billigen Prüfung:“ | „Messung zur Variantenliste (als Prüfverfahren verworfen):“ |

Zusätzlich: aufbau_vorbereitung/aufgabenformen/empfehlung.md, Dateiende: Vermerk 14.12. zur Neuberechnung der Modell-Anfragen (Zeilen 5, 33, 35) angehängt. Nichts gerechnet.
Sicherung vor den Änderungen: /home/claude/skripte/korrektur_1412/sicherung2/ (katalog.md, entscheidungen.md).

Zweifel zu 12: Der Satz „Die App hält sich an die Entscheidung des Modells und speichert die Antwort als künftigen Treffer.“ steht unverändert im Absatz. „Treffer“ meint die verworfene Variantenliste; bitte entscheiden, ob der Satz gestrichen wird.
