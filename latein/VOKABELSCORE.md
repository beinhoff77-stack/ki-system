# Vokabelscore · 16.12.2026 · Wunsch 183

Aktueller Gesprächsstand. Ersetzt für den Aufstieg die Zweierregel aus 510320d. Die pauschale Zweierregel ist gestrichen. Bei Schritten von +1 und −1 folgen beim erstmaligen Erreichen einer Schwelle ab zwei Punkten automatisch zwei richtige Antworten in Folge. Der Wiederaufstieg nach einem Rückfall bleibt gesondert zu klären.

| Ziel | Lernpunkte A/B/C/D | Faktor bis zum Ziel | Score A/B/C/D |
|---|---|---:|---|
| Entdeckung bei fehlerfreiem Verlauf | 4/4/3/2 | 1 | 4/4/3/2 |
| Bronze | 7/6/5/4 | 1 | 7/6/5/4 |
| Silber | 14/12/10/8 | 2 | 21/18/15/12 |
| Gold | 19/16/14/11 | 3 | 36/30/27/21 |
| Diamant | 23/19/17/14 | 4 | 52/42/39/33 |

Je Wort zählen richtige minus falsche Antworten über Runden hinweg. Der Score folgt dem Saldo. Jeder Schritt hat in beiden Richtungen denselben Wert. Bei A führen 14 → 13 → 14 Lernpunkte zu 21 → 19 → 21 Scorepunkten. Diamant ist das Ende. Mehrere Wertungen am Tag möglich, höchstens ein Aufstieg je Wort am Tag. Nach Tagesmaximum aus der Abfrage nehmen.

## Tagesgrenzen und Pausen · Pilotstand 16.12.2026

Die Werte in VOKABELSCORE.json sind als Konfiguration für die spätere Integration hinterlegt. Die laufende App zu 1948 bleibt unverändert. Dieses Dokument ersetzt die frühere Zweierregel auch gegenüber dem älteren Eintrag in ENTSCHEIDUNGEN.md.

| Ziel | Höchstes Netto-Plus pro Wort und Tag auf dem Weg zum Ziel | Abstand nach Erreichen | Mindestquote |
|---|---|---:|---|
| Entdeckung | A +4, B +4, C +3, D +2 | 1 Tag | aus |
| Bronze | +2 | 3 Tage | aus |
| Silber | +2 | 5 Tage | aus |
| Gold | +1 | 14 Tage | aus |
| Diamant | +1 | 30 Tage bis zur Kontrolle | aus |

Die Entdeckung ist der erste Lernabschnitt. Die richtigen Antworten dort zählen bereits für Bronze. Wie Fehler während der Entdeckung im Detail zu behandeln sind, bleibt offen. Ab abgeschlossener Entdeckung bis zum Erreichen von Silber höchstens zwei Lernpunkte netto pro Tag, danach höchstens einer. Das ist der Zuwachs gegenüber dem Tagesanfang über alle Sitzungen zusammen. Bei +2 ergeben richtig, falsch, richtig, richtig den Saldo +2. Bei +1 ergeben falsch, richtig, richtig den Saldo +1. Die Zahl der Versuche ist damit noch nicht begrenzt.

Sobald Tagesplus oder Ziel erreicht ist, endet die reguläre Abfrage dieses Wortes. Restliches Tagesplus verfällt. Ohne Aufstieg frühestens am nächsten Tag weiterüben. Bei Aufstieg gilt der Abstand ab dem tatsächlichen Aufstiegstag. Bronze an Tag 3 bedeutet nächste Abfrage frühestens an Tag 6. Keine nachgeholten Tageskontingente. Im Unterricht darf das Wort weiterhin vorkommen. Keine zusätzlichen Punkte durch bloßes Anzeigen. Diamant gibt keine weiteren Pluspunkte.

## Rechenprobe

Bei fehlerfreien Antworten, Nutzung jedes fälligen Tages und ausreichend Zeit ergeben sich folgende früheste Kalendertage. Tag 1 ist die Einführung.

| Gruppe | Entdeckung | Bronze | Silber | Gold | Diamant | Aktive Tage bis Diamant | Erste Kontrolle |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 1 | 3 | 9 | 18 | 35 | 16 | 65 |
| B | 1 | 2 | 7 | 15 | 31 | 12 | 61 |
| C | 1 | 2 | 7 | 15 | 31 | 12 | 61 |
| D | 1 | 2 | 6 | 13 | 29 | 10 | 59 |

## Optionale Mindestquote

Jede Zielstufe hat einen eigenen Schalter und einen Prozentwert. Alle Schalter sind aus, alle Prozentwerte unbelegt. Aktuell gibt es keine zusätzliche Hürde. Vor Aktivierung den Wertebereich 0 bis 100, das Zählfenster, Hilfen, Korrekturen, den Fall ohne Wertungen und die weitere Fälligkeit bei verfehlter Quote festlegen. Vorschlag zur Diskussion ist der Anteil richtiger selbstständiger Erstversuche je Fälligkeit seit dem letzten Aufstieg. Bei wenigen Terminen können unterschiedliche Prozentwerte dieselbe Wirkung haben. Keine automatische Übertragung auf Grammatik.

Offen bleiben Versuchslimit, Untergrenze, Behandlung von Hilfen und Fehlern, Rückstufung und Wiederaufstieg sowie weitere Kontrollen nach Diamant. Alle Zahlen sind Pilotwerte. Nur tatsächlich fällige Ziele bis zu den bestehenden Zeit- und Mengengrenzen einplanen, ohne Mindestmenge.

## Verbindliche Anforderung an das Tool

Alle Regeln müssen im Tool ohne Code- oder Dateibearbeitung veränderbar sein. Das umfasst Gruppen und Wortzuordnung, Zielwerte je Gruppe und Stufe, Punkte für richtig und falsch, Faktoren, Tagesplus, Aufstiegslimit, Stopps, alle Abstände und Kontrollen einschließlich Diamant, Quoten mit Schalter, Prozentwert und Zählweise, Fehler-, Hilfe-, Abbruch- und Abstiegsregeln sowie Zeit- und Mengengrenzen der Wiederholung für Wortschatz und Grammatik. Offene Einstellungen mit null sind unentschieden. Keine versteckten Standardwerte dafür verwenden.

Empfohlene Abnahme für die spätere Bedienoberfläche: Vor dem Speichern berechnete Scores und früheste Aufstiegstage anzeigen, widersprüchliche Eingaben melden, Änderungen versionieren und Rückkehr zu vorigen Einstellungen erlauben. Auswirkungen auf vorhandene Lernstände vor Übernahme klären. Die JSON-Datei enthält die aktuellen Vokabelwerte, die Bedienoberfläche und Anbindung sind noch offen.
