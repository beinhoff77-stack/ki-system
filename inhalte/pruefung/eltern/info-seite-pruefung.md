# Prüfung des alten Info-Textes (lernen.js 0.99.8, `LERN_INFO_FRAGEN` und `viewInfo`)

Hinweis: Die alte Fassung `inhalte/pruefung/eltern/info-seite.md` (Entwurf vom 16.11.) liegt nur im Zweig `origin/pruefung-eltern`. Geprüft wurde der Text, der wirklich in der App steht (lernen.js).
Nachweis „Code“ = in lernen.js 0.99.8 gelesen. „Plan“ = nur in `inhalte/plan/*.md` oder `supabase/migrations/*.sql` belegt (Stand des Servers ungeklärt).

| Aussage (kurz) | Urteil | Nachweis | Im neuen Text |
|---|---|---|---|
| Schularten Gym/RS Bayern 5–10, IB MYP, MYP = Klasse − 5 | stimmt noch | Code: Lehrplan-Leiste in `lernLehrplan…` | Kindseite, Lehrplan |
| „über 90 Flüge“ | stimmt noch (97 Themen) | `inhalte/themenliste.json` | gestrichen (Zahl veraltet schnell) |
| IB-Zuordnungen teils „Annahme“ | unsicher | nur Planunterlagen | gestrichen |
| Ein Kind lernt jeden Flug nur einmal | stimmt noch | Code | nicht übernommen (kein Elternnutzen) |
| Kontinent/Ort/Flug/Etappe/Bordkarte | stimmt noch | Code: Reisekarte | Lernen, Begriffe |
| „im Schnitt etwa 20 Bordkarten“ | unsicher | nicht im Code belegt | gestrichen |
| Drei Stufen (leicht/mittel/schwer) | stimmt noch | Code: Stufenanzeige | Stufen |
| Knobel: 30 Sterne, Knobel-Stern, zählt nicht für „sitzt“ | stimmt noch / Zahlen Server | Code, Migration w150 | nur Kurzfassung |
| Zweiter Versuch (nicht bei Auswahl mit ≤ 2 Antworten) | stimmt noch | Code lernen.js ~5457 | Lernen |
| Landung: 6 eigene Lösungen, ≥ 2 Arten, schwere, 3 in Folge | stimmt noch | Code, Migration ab_s_abschluss | Lernen |
| „mindestens 2“ bei wenigen Karten | stimmt noch | Migration (karte_ziel = least(6, greatest(2, …))) | Lernen |
| Stufe sinkt nach 2 Fehlern in Folge | stimmt noch | Code | Stufen |
| Drei Landungsfassungen mit Grenzen (2 Fehler, +4 Karten) | stimmt noch | Code `lernAbschlussEtappe` | gekürzt |
| Abzeichen Direkt/Sauber/Ausdauer im Reisepass | unsicher | nicht neu geprüft | gestrichen |
| Wieder offen nach 2 Fehlern in fälliger Wiederholung | stimmt noch | Plan/Migration wd_s | Lernen (verkürzt) |
| Etappe „sicher“ mit Mischkarte und Nachtest | unsicher | nur Plan | gestrichen |
| Reisekarte (Pins, Farben, Quellen, Lizenzen) | teilweise veraltet | Code; Lizenzliste gehört nicht auf die Seite | gekürzt |
| Expeditionen: Teile, Sterne 150/200, 21 Stationen | stimmt (Sterne Server) | Code | stark gekürzt |
| Mischkarten: jede 4. (bis Kl. 6 jede 6.), ab 3 gelandeten Etappen | stimmt noch | Migration | Lernen |
| Wiederholung nach 1, 3, 7, 14, 30 Lerntagen | stimmt noch | Plan wd_s | Lernen |
| Check-in-Runde: Fünftel, min. 6, max. 12 (bis Kl. 6: 10) | **veraltet** (jetzt alle Fälligen bis zur Obergrenze) | Plan wd5/wd6 | Zahl gestrichen, „nie die Zahl aller Fälligen“ bleibt |
| „3 von 9“ im Check-in | stimmt noch | Code | Lernen |
| Abgelegt nach 30 Lerntagen, 30/100 Sterne | stimmt noch (Server) | Plan | gestrichen |
| Flug-Test: eine Bordkarte je Etappe, ohne Tipps | stimmt noch | Code | Lernen |
| Nachtests nach 10/25/60 Lerntagen, 80 % / 60 % | unsicher | nur Plan | gestrichen |
| Sterne 10/5 und Landungs-Bonus 80/40/10 | stimmt (Server) | Migration w176 | Zahlen entfallen („Standard“) |
| Belohnungen (20/30/100 Sterne) | unsicher: sichtbar? `LERN_BELOHNUNGEN_AN` ist false | lernen.js Z. 36 | nur allgemein |
| Inhalte entstehen durch KI, Status „in Prüfung“ | stimmt noch | Code | gestrichen (kein Elternnutzen) |
| Lehrplan-Seite: Filter Inhalt ●◐○, Lernstand ◉ ↻ ▶ ○ + | stimmt noch | Code Z. 6923 | gekürzt |
| „aussortierte“ Bordkarten | stimmt noch | Code Z. 6688 | gestrichen |
| Lehrplan je Kind (Leiste, Klassen, Zeigen, Auswählen …) | stimmt noch | Code | stark gekürzt |
| Fahrplan: Ziehen, ↑ ↓, Rückgängig 5 Sekunden | stimmt noch | Code | Kindseite |
| Reihenfolge-Warnung (Voraussetzung) | stimmt noch | Code | Kindseite |
| Reiter „Was wackelt“: Arbeitsliste „Zu besprechen · Beobachten · Besprochen“, Knöpfe „✓ Besprochen“, „Im Lehrplan“ | **veraltet** | Code `lernCockpitSeite` | ersetzt durch „Besprechen“ |
| „Was wackelt – je Etappe“-Tabelle, „Kurz gesagt“, „Besprochen ✓“ nimmt aus „Zu tun“ | **veraltet** | Code | ersetzt |
| Startseite: Zu tun rot/gelb/blau, Tabelle je Kind | **veraltet** (Kacheln „Wer lernt heute?“) | Code Z. 1420–1500 | neu |
| Reisetage und Pausen | stimmt noch | Code Einstellen-Blatt | Kindseite |
| Seite des Kindes: Überblick-Karten (Sprünge) | **veraltet** | Code `lernKindseite` | neu, kürzer |
| Einstellen: Hauptschulart, „Stand messen gegen“, Notizen, Neuer Plan | stimmt noch | Code ~2257–2340 | Kindseite |
| „Lernen starten“ / Lehrer: „Lernreise ansehen“ | stimmt noch | Code | Erste Schritte |
| „Neue Antworten“ auf der Startseite | **veraltet** | Code Z. 1472 | gestrichen |
| Änderung beauftragen („✎ Ändern lassen“) | stimmt noch | Code | Verwalten |
| Lern-Code, Kind-Code | stimmt noch | Code `viewZugaenge` | Verwalten |
| Zieldatum | **fehlt** | Code Z. 9130–9480 | neu |
| Besprechen | **fehlt** | Code ~8215–8385 | neu |
| Einstellungen (0.99.8) | **fehlt** | Code ~9501–9784 | kurz erwähnt |
| Adventskalender (Elternseite) | **fehlt** | `lernen-advent.js` Z. 801 | kurz erwähnt |

Zählung: 22 stimmt noch (davon einige mit Serverzahlen), 8 veraltet, 0 falsch, 9 unsicher, 4 fehlt. (Zählweise: nach Zeilen der Tabelle, grob.)

## Neu aufgenommen

- Besprechen (a bis g), Nachprüfung-Kasten, Planungs-Tipp.
- Ziel und Zieldatum.
- Inhaltsverzeichnis, Begriffe A–Z.
- Einstellungen und Adventskalender als kurzer Verweis.

## Unsicher – bitte entscheiden

1. `cockpit_lerntage`: Katalog sagt Standard 20, die Schnittstelle nennt 10 als Rückfallwert im SQL. Im Text steht „Standard: 20“. Bitte bestätigen.
2. Server: Cockpit-S2 (Besprechung) und die Nachprüfung sind als „gebaut, nicht eingespielt“ beschrieben. Ist der Server live auf dem Stand?
3. „Etappe herausnehmen“ gibt es auf dem Server (`entfernen`), aber keinen Knopf. Im Text steht, dass die App das nicht kann. Soll das so bleiben?
4. Nachprüfungs-Zahlen (3 / 2 / 10 / 3 je Lerntag) sind laut Katalog Stufe 3 und noch nicht einstellbar. Sie stehen mit „Standard“.
5. Belohnungen: sichtbar oder nicht (`LERN_BELOHNUNGEN_AN` false)? Der Text bleibt allgemein.
6. Nachtests (10/25/60 Lerntage, 80 %/60 %) und Status „sicher“ sind nicht neu belegt und gestrichen. Wieder aufnehmen?
7. Adventskalender (Tausch, Krampus) nicht nachgeprüft, nur genannt.
8. Lehrplan-Seite nicht Zeile für Zeile gegen den Code geprüft.
9. Flugtest: Anzahl Bordkarten je Etappe im Text nur „eine je Etappe“.
10. Einstellungen Stufe 2/3 gibt es noch nicht und sind nicht beschrieben. Der Absatz „Einstellungen“ ist so allgemein, dass er auch gilt, wenn die Seite vorher erscheint.
11. Die Zählung in der Tabelle ist grob, mehrere Zeilen fassen mehrere Aussagen zusammen.
