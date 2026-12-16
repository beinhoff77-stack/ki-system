# Vokabelscore · 17.12.2026 · Wunsch 183

Aktueller Gesprächsstand. Ersetzt für den Aufstieg die Zweierregel aus 510320d. Die pauschale Zweierregel ist gestrichen. Bei Schritten von +1 und −1 folgen beim erstmaligen Erreichen einer Schwelle ab zwei Punkten automatisch zwei richtige Antworten in Folge. Der Wiederaufstieg nach einem Rückfall bleibt gesondert zu klären.

| Ziel | Lernpunkte A/B/C/D | Faktor bis zum Ziel | Score A/B/C/D |
|---|---|---:|---|
| Entdeckung bei fehlerfreiem Verlauf | 4/4/3/2 | 1 | 4/4/3/2 |
| Bronze | 7/6/5/4 | 2 | 10/8/7/6 |
| Silber | 14/12/10/8 | 4 | 38/32/27/22 |
| Gold | 19/16/14/11 | 8 | 78/64/59/46 |
| Diamant | 23/19/17/14 | 16 | 142/112/107/94 |

Je Wort zählen richtige minus falsche Antworten über Runden hinweg. Der Score folgt dem Saldo. Jeder Schritt hat in beiden Richtungen denselben Wert. Bei A führen 14 → 13 → 14 Lernpunkte zu 38 → 34 → 38 Scorepunkten. Diamant ist das Ende. Mehrere Wertungen am Tag möglich, höchstens ein Aufstieg je Wort am Tag. Nach Tagesmaximum aus der Abfrage nehmen.

## Was als Lerntag zählt

Die Klärung vom 16.12.2026 ersetzt für die Vokabelpausen die Kalenderannahme aus der Übergabe 1939. Die Zeitbasis ist verbindlich, die Zahlen sind Pilotwerte. Die alleinstehende Konfiguration beschreibt den Zielstand. App und Prüffassung 1948 verwenden sie noch nicht.

Pro Lernendem zählt jeder Tag mit tatsächlichem Lernen in der Latein-App genau einmal. Drei Sitzungen am selben Datum teilen sich Tagesgrenzen und Lerntag. Auch ein reiner Grammatiktag zählt, selbst wenn die Vokabel gar nicht vorkommt. Ein Tag ohne Lernen zählt nie, auch nach einer langen Unterbrechung. Das Öffnen allein genügt nicht. Bei der späteren Anbindung ist das Datum für Tageswechsel und Reisen einheitlich festzulegen.

Die Fälligkeit ist die Nummer des tatsächlichen Aufstiegslerntags plus Abstand. Der Aufstieg selbst zählt als Ausgangspunkt. Liegt die Fälligkeit auf dem aktuellen Lerntag oder davor, darf das Wort in die Auswahl. Das Zeit- oder Mengenlimit kann die Abfrage verschieben. Dabei bleibt das Wort fällig und die App vergibt keinen automatischen Erfolg. Ein neuer Abstand nach Aufstieg läuft erst ab dem wirklich erreichten nächsten Rang. Diese Regel betrifft die Abfrage des Wortes. Der übrige Unterricht läuft weiter.

## Tagesgrenzen und Pausen · Pilotstand 16.12.2026

Die Werte in VOKABELSCORE.json sind als Konfiguration für die spätere Integration hinterlegt. Die laufende App zu 1948 bleibt unverändert. Dieses Dokument ersetzt die frühere Zweierregel auch gegenüber dem älteren Eintrag in ENTSCHEIDUNGEN.md.

| Ziel | Höchstes Netto-Plus pro Wort und Lerntag auf dem Weg zum Ziel | Abstand nach Erreichen in Lerntagen | Mindestquote |
|---|---|---:|---|
| Entdeckung | A +4, B +4, C +3, D +2 | 1 | aus |
| Bronze | +2 | 3 | aus |
| Silber | +2 | 5 | aus |
| Gold | +1 | 14 | aus |
| Diamant | +1 | 30 bis zur ersten Kontrolle | aus |

Die Entdeckung ist der erste Lernabschnitt. Die richtigen Antworten dort zählen bereits für Bronze. Wie Fehler während der Entdeckung im Detail zu behandeln sind, bleibt offen. Ab abgeschlossener Entdeckung bis zum Erreichen von Silber höchstens zwei Lernpunkte netto pro Tag, danach höchstens einer. Das ist der Zuwachs gegenüber dem Tagesanfang über alle Sitzungen zusammen. Bei +2 ergeben richtig, falsch, richtig, richtig den Saldo +2. Bei +1 ergeben falsch, richtig, richtig den Saldo +1. Die Zahl der Versuche ist damit noch nicht begrenzt.

Sobald Tagesplus oder Ziel erreicht ist, endet die reguläre Abfrage dieses Wortes. Restliches Tagesplus verfällt. Ohne Aufstieg frühestens am nächsten Lerntag weiterüben. Bei Aufstieg gilt der Abstand ab dem tatsächlichen Aufstiegstag. Bronze an Lerntag 3 bedeutet nächste Abfrage frühestens an Lerntag 6. Keine nachgeholten Tageskontingente. Im Unterricht darf das Wort weiterhin vorkommen. Keine zusätzlichen Punkte durch bloßes Anzeigen. Diamant gibt keine weiteren Pluspunkte.

## Rechenprobe

Die Tabelle zählt die Latein-Lerntage ab Einführung des Wortes als Lerntag 1. Sie zeigt die frühesten Termine bei fehlerfreien Antworten und ausreichendem Budget. Die Spalte „Übungstage am Wort“ zählt nur Lerntage mit tatsächlicher Abfrage dieses Wortes bis einschließlich Diamant.

| Gruppe | Entdeckung | Bronze | Silber | Gold | Diamant | Übungstage am Wort | Erste Kontrolle |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 1 | 3 | 9 | 18 | 35 | 16 | 65 |
| B | 1 | 2 | 7 | 15 | 31 | 12 | 61 |
| C | 1 | 2 | 7 | 15 | 31 | 12 | 61 |
| D | 1 | 2 | 6 | 13 | 29 | 10 | 59 |

### Prüffälle für die Zeitbasis

- Bronze an Lerntag 3. In zwei weiteren Sitzungen am selben Datum bleibt es bei 3. Auch eine lernfreie Woche ändert den Stand nicht. Nach zwei weiteren Latein-Lerntagen steht der Zähler bei 5. Erst am dritten weiteren Lerntag ist das Wort fällig.
- Verschiebt sich Bronze auf Lerntag 5, verschiebt sich die Fälligkeit auf 8. Wird Silber erst an Lerntag 12 erreicht, ist die nächste Abfrage frühestens an 17 möglich.
- Gruppe A erreicht im Idealfall Diamant an Lerntag 35. Die 30 Lerntage beginnen mit dem erreichten Rang. An 64 bleibt die Kontrolle gesperrt, ab 65 ist sie fällig. Die Kontrolle ist keine Voraussetzung für Diamant.
- Ohne fällige Ziele gibt es keine Wiederholungsaufgabe. Bei ausgeschöpftem Budget bleiben ausstehende Ziele für eine spätere Auswahl erhalten.

Die Rechenprobe prüft die Planung. Für die spätere Integration stehen Tests des tatsächlichen Lernzählers in der App noch aus. Die Vokabelmatrix legt keine eigenen Grammatikstufen fest.

## Optionale Mindestquote

Jede Zielstufe hat einen eigenen Schalter und einen Prozentwert. Alle Schalter sind aus, alle Prozentwerte unbelegt. Aktuell gibt es keine zusätzliche Hürde. Vor Aktivierung den Wertebereich 0 bis 100, das Zählfenster, Hilfen, Korrekturen, den Fall ohne Wertungen und die weitere Fälligkeit bei verfehlter Quote festlegen. Vorschlag zur Diskussion ist der Anteil richtiger selbstständiger Erstversuche je Fälligkeit seit dem letzten Aufstieg. Bei wenigen Terminen können unterschiedliche Prozentwerte dieselbe Wirkung haben. Keine automatische Übertragung auf Grammatik.

Offen bleiben Versuchslimit, Untergrenze, Behandlung von Hilfen und Fehlern, Wiederaufstieg sowie weitere Kontrollen nach Diamant. Alle Zahlen sind Pilotwerte. Nur tatsächlich fällige Ziele bis zu den bestehenden Zeit- und Mengengrenzen einplanen, ohne Mindestmenge.

## Verbindliche Anforderung an das Tool

Alle Regeln müssen im Tool ohne Code- oder Dateibearbeitung veränderbar sein. Das umfasst Gruppen und Wortzuordnung, Zielwerte je Gruppe und Stufe, Punkte für richtig und falsch, Faktoren, Tagesplus, Aufstiegslimit, Stopps, alle Abstände und Kontrollen einschließlich Diamant, Quoten mit Schalter, Prozentwert und Zählweise, Fehler-, Hilfe-, Abbruch- und Abstiegsregeln sowie Zeit- und Mengengrenzen der Wiederholung für Wortschatz und Grammatik. Offene Einstellungen mit null sind unentschieden. Keine versteckten Standardwerte dafür verwenden.

Empfohlene Abnahme für die spätere Bedienoberfläche: Vor dem Speichern berechnete Scores und früheste Aufstiegstage anzeigen, widersprüchliche Eingaben melden, Änderungen versionieren und Rückkehr zu vorigen Einstellungen erlauben. Auswirkungen auf vorhandene Lernstände vor Übernahme klären. Die JSON-Datei enthält die aktuellen Vokabelwerte, die Bedienoberfläche und Anbindung sind noch offen.

## Ergänzung 17.12.2026 · verbindliche Bedienvorgabe

Jede veränderliche Zahl und jeder Schalter gehört in die Verwaltung, zentral und individuell überschreibbar. Dazu gehören auch Stopps nach einzelnen Etappen in tatsächlichen Lerntagen, unabhängig von Wortpausen. Noch keine pauschale Etappensperre. Ebenso einstellbar sind Mischanteile, Testumfang, Fristen, Bestehensgrenzen und Nachprüfungen. Bei fehlender Einstellung keine zusätzliche Sperre. Keine im Quelltext verstreuten Zweitwerte.

Pilot ohne Rückfallschutz. Den Rang unmittelbar aus den kumulierten Lernpunkten ableiten. Score je Teilintervall bis zur nächsten Schwelle berechnen und addieren. Beim Rückweg genau das zuletzt durchlaufene Intervall abziehen. Beispiel A 20 → 19 → 18 → 19 Lernpunkte entspricht 94 → 78 → 70 → 78 Score, Gold → Gold → Silber → Gold. Kein doppelter Bonus. Puffer und Schutz separat konfigurierbar vorsehen. Noch keine Schutzlogik aktiviert. Die Behandlung einer Diamantkontrolle und der erneute Pausenbeginn beim Wiederaufstieg bleiben offen.
