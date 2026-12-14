# Stammformen · R1 · Gegenprüfung vom 14.12.2026

**Ergebnis** – Die Unterschiede der zwei Verbpaare sind erklärbar. Belege je Feld ergänzen, keine automatische Änderung im Wortbestand. Die vorliegende Prüfung ist keine Freigabe für Aufgaben, Import oder Benotung.

## Vier konkrete Entscheidungen

| Kennung | Schulangabe und Beleg | Vorschlag |
|---|---|---|
| L-intueri | W-B3-L58-10, zusätzlich Verweis in Druckprüfung Block 2 Nr. 132, Band 3 S. 205 | *intuitus sum* ist im erfassten Buchwortschatz ausdrücklich belegt. Im Vorschlag fehlt der Verweis. Ergänzen. [Lewis & Short](https://alatius.com/ls/index.php?l=intueor) stützt die Partizipform. |
| L-tueri | W-B3-L63-02, Block 2 Nr. 132, Band 3 S. 205 | Perfekt im Lernbestand leer lassen. [Lewis & Short](https://alatius.com/ls/index.php?l=tueor) belegt späteren Gebrauch. „Keine Buchangabe“ ist die richtige Aussage. |
| L-manere | W-B2-L41-09, Block 2 Nr. 70, Band 2 S. 261 | PPP leer lassen. *māns* als externen Stamm kennzeichnen. [Lewis & Short](https://alatius.com/ls/index.php?l=maneo) nennt eine Supinform. Collatinus liefert den Stamm mit Längenzeichen. |
| L-remanere | W-B2-L39-23, Block 2 Nr. 68, Band 2 S. 261 | PPP leer lassen. [Lewis & Short](https://alatius.com/ls/index.php?l=remaneo) nennt im Kopf kein Supin, Collatinus gibt *remāns* an. Als Zusatzkandidat ablegen, bis zur fachlichen Entscheidung kein Supin im Generator. |

B2.132 bedeutet hier Prüfblock 2, nicht Band 2. Buchbelege sind gespeicherte Transkriptionen in `bestand/lemmata.json` und `bestand/feinarbeit12_vorschlaege/druckpruefung_block2_ergebnis.json`. Kein erneuter Zugriff auf das Druckbild.

## Tatsächlicher Vergleich

- Unter `bestand/feinarbeit12_vorschlaege/` wurden `stamm.json` und `stamm03.json` zeilenweise verglichen. 219 eindeutige Kennungen, unveränderte Reihenfolge, Infinitive, Präsensangaben, Vergleichsklassen und bisherige Beleglisten. Alle 118 belegten PPP-Kandidaten entsprechen dem Supinstamm plus *um*. Die Formgleichheit beweist keinen zulässigen passiven Gebrauch.
- Neun Zeilen mit fachlichen Änderungen oder Ergänzungen. Sieben zusätzliche Supinstämme ohne persönlichen PPP-Kandidaten, dazu L-saevire mit geändertem Perfekt und zusätzlichem Supinstamm sowie L-odisse mit korrigierter Länge. Alle Einzelabweichungen stehen in der JSON-Beilage. Für den Vergleich wurde die alte -um-Angabe um die letzten zwei Buchstaben gekürzt.
- Von 214 gefüllten Perfektfeldern stimmen 79 mit einem dritten Kommafeld des erfassten Buchwortschatzes überein. Das ist eine enge Belegsuche, keine Fehlerquote. Fünf leere Perfektfelder bleiben gesperrt, insbesondere L-ardere mit abweichenden Druckstellen.

## Fremdvergleich aller 76 als nicht regulär markierten Verben

[Collatinus, lemmes.la](https://github.com/biblissima/collatinus/blob/e1fef78818b5c5f8e7f9754cf58f50062b30abff/bin/data/lemmes.la), Blob 1983252c8764f941513b8cf5635d0ccc3d0eb3bd. Suche nach der Präsensform, ersatzweise dem Perfekt bei fehlendem Präsens. Erster Schlüssel vor = oder |, ohne Homonymziffer, Großschreibung und diakritische Zeichen vereinheitlicht, v/u und j/i zusammengelegt. Expliziter Stamm in Spalte 3 plus i bzw. Spalte 4 plus us sum. Keine Vokallängenprüfung. Die Vergleichsquelle war bei L-saevire schon an der Erarbeitung beteiligt.

- 64 einfache kompatible Treffer. Drei bewusst leere Felder bei L-ardere, L-cernere und L-tueri. L-occidere-2 liefert zwei Kandidaten. Nur die Form mit kurzem i im Präsensstamm passt zum Sinn „untergehen“.
- Acht ohne direkten Treffer. Für alle acht ist die F10-Form im dritten Feld der Buchdaten belegt. Bei L-adesse liegen adf- und aff- vor, bei [L-alloqui](https://alatius.com/ls/index.php?l=alloquor) adl- und all-. L-accidere ist als dritte Person angesetzt, L-videri als Passivform zu [videō](https://alatius.com/ls/index.php?l=video).
- Weitere vier Sonderfälle stützt Lewis & Short. [L-restare](https://alatius.com/ls/index.php?l=resto) hat einen abweichenden Perfektstamm, [L-reverti](https://alatius.com/ls/index.php?l=revertor) kennt aktives Perfekt, [L-sapere](https://alatius.com/ls/index.php?l=sapio) kennt mehrere Perfektvarianten und [L-frui](https://alatius.com/ls/index.php?l=fruor) kennt *fructus* neben *fruitus*. Keine automatische Ersetzung.
- 69 der 76 weisen einen Buchfeldtreffer auf. Die vier befüllten Perfektfelder ohne diesen Treffer sind L-tenere, L-meminisse, L-odisse und L-saevire. Alle vier haben einen vereinfachten Collatinus-Treffer. Die übrigen 143 Verbzeilen wurden strukturell und gegen das Buchfeld geprüft, nicht extern einzeln bestätigt.

**Nächster Schritt** – Feldquellen in der JSON-Beilage unabhängig abnehmen lassen. Vor einer Verwendung von *remāns* als Produktionsstamm sind Form und Verwendungszweck gesondert zu prüfen.
