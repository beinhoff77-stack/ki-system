# P-PILOT-03 · Nacharbeit zu 1845 · Basis 100a95b

## Probe
P1/P2 · Tag 1 enthält 13 Lernpaare einschließlich zweier Vorproben. Zweitaufgabe ohne Hilfe. Grundform, Plurale, Befehle und Anrede werden vor dem Transfer eingeübt. Kein Regelblatt vor der Auswertung.
P3 · Nach dem zweiten Fehlversuch erscheint die erklärte Lösung und eine neue Aufgabe. Die zweite Aufgabe führt nach Rückmeldung weiter. Kein endloses Wiederholen.
P4 · Je Versuch Kartenkennung, Antwort, Tipp und Sekunden im Arbeitsspeicher, am Ende je Tag freiwillig kopierbar, einschließlich freier Antworten. Keine automatische Speicherung oder Übertragung. Freitext bleibt fachlich unbewertet. Ohne Kopie geht der Verlauf beim Schließen verloren.
P5 · Eigenständige Datei ohne document.write. Edge im 360-px-Rahmen mit eingebetteter lokaler Seite getestet. Karte 12 neu geladen, Startseite statt leerem Bildschirm. Kein echtes Smartphone, keine Wiederaufnahme des Lernstands.
P6/P7 · Antwort abgeben, Wache statt irreführender Überschrift, laudā! angenommen. Acht Wörter am Vortag, Abruf ab Folgetag über eigenen Einstieg. Pause empfohlen, ohne Zeitkontrolle.
Test · Erzwungener Doppelfehler mit Parallelaufgabe, alle Lernkarten, Protokoll und Neustart. Tag 2 im technischen Test unmittelbar simuliert, 6/6, 4/4, 2/2, 15 Protokollzeilen. Keine Aussage über Lernerfolg. Blind03.md vor HTML lesen.

## Formen
[Filter und Tests](../formen_erzeugung/formen03.md) ergänzen die Vorschlagsfassung. Keine Änderung von F9. Der [Außenabgleich](../../skripte/formen_b1/abgleich03.cjs) prüft die ursprünglichen 2.115 Datensätze, nicht die neu gebildete Variante mit 2.118 Zeilen.
Externe Quelle [Collatinus](https://github.com/biblissima/collatinus/tree/e1fef78818b5c5f8e7f9754cf58f50062b30abff/bin/data), Dateien lemmes.la und modeles.la als lokale Eingaben. Eigene Teilimplementierung für die benötigten Paradigmen. Aufruf aus latein/ mit eingesetzten Dateipfaden:

    node skripte/formen_b1/abgleich03.cjs plan/formen_erzeugung/formen_L01-L12.json lemmes.la modeles.la bestand/feinarbeit12_vorschlaege/stamm03.json

1.844 einfache und 267 mehrfache Kandidatentreffer für Schreibbild und angefragte grammatische Position. Vier weitere Formen mit angehängtem cum werden vom Teilparser nicht gebildet. Alle vier sind bei den [National Archives](https://www.nationalarchives.gov.uk/latin/stage-2-latin/lessons/lesson-17-pronouns/) belegt. Keine Änderung nötig.
Grenzen: keine Vokallängenprüfung. U/V, I/J, Akzente und Aff-/Adf- normalisiert. Bei Mehrdeutigkeit genügt ein passender Kandidat. Keine Prüfung von Bedeutung, fehlenden Formen, Stoffgrenzen oder natürlichem Sprachgebrauch. Collatinus unterstützt bei dea beide Varianten, für gladius ergibt das Modell filius zwar gladī, aber kein Beleg für Gebrauch. Aufgabe bleibt ausgeschlossen. Keine Freigabe des gesamten Generators.

## Stammformen
[219 Vorschläge](../../bestand/feinarbeit12_vorschlaege/stamm03.json), alle 15 K-Zeilen bearbeitet. Supinstamm getrennt von persönlichem PPP. Für saevīre extern saeviī und saevīt- gemäß Collatinus und [Lexikon](https://adfonteslibrary.org/lexicon-la-saeuio), kein persönliches PPP daraus ableiten. Keine Buchangabe.
76 nicht reguläre Zeilen auf Perfektbildung gegen Collatinus abgeglichen. 64 Treffer, 5 mit mehreren Kandidaten, 3 absichtlich ausgelassene Perfekte (ārdēre, cernere, tuērī), 3 fehlende Belege und eine abweichende Variante. Angleichungen affu-/adfu- und alloc-/adloc-, videor über video. Der Vergleich prüft die Perfektbasis, keine pauschale Abnahme aller Felder. Bei den folgenden vier Befunden spricht die Zusatzquelle gegen ein automatisches Verwerfen:
- [restāre](https://latin-dictionary.net/definition/33487/resto-restare-restiti) · restitī
- [revertī](https://www.daimon.org/lib/ebooks/New-Latin-Grammar.pdf#page=100) · aktives Perfekt beim Deponens
- [sapere](https://thrax.mpiwg-berlin.mpg.de/mpiwg-mpdl-cms-web/lt/GetDictionaryEntries?dictionary=ls&inputType=lemma&language=lat&outputFormat=html&outputType=dictFull&query=sapio) · sapīvī als Variante
- [fruī](https://upload.wikimedia.org/wikipedia/commons/c/c5/The_beginner%27s_Latin_book_%28IA_beginnerslatinb02storgoog%29.pdf#page=130) · frūctus sum beibehalten, fruitus nicht automatisch ablehnen.

Prüfpriorität: neue Lernkarten und mögliche Fehlbewertungen. Seltene ausgeschlossene Aufgaben erst bei konkretem Bedarf erneut prüfen.