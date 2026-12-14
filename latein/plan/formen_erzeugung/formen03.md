# P-FORMEN-03 · Vorschlag zu Werkstatt 1845

Stand 100a95bb1135c2e512e46c01a3fd4907f8562b08. Die Prüfungen liefen mit der echten Formendatei und deren Rückwärtssuche. Die Basis bleibt unverändert. SHA-256 über die kanonisch serialisierten Formenzeilen verhindert die versehentliche Anwendung auf geänderte Daten.

- dea erhält im Dativ und Ablativ Plural deābus als Sollform und deīs als zulässige Nebenform. Dativ ab L6, Ablativ ab L8. Buchabgleich offen.
- gladius erhält vorerst keine Vokativaufgabe im Singular. Weder gladī noch gladie sind für diesen Zweck aktiv.
- locus behält locī und locōs. Für räumliche Orte kommt loca im Nominativ und Akkusativ Plural als Neutrum ab Wortlektion 6 hinzu. Der Vokativ Plural liegt außerhalb des bisherigen Generators.

Ergebnis des Testlaufs mit Python im isolierten Modus: 2.115 Ausgangszeilen, eine gesperrt, vier ergänzt, 2.118 im Testindex. Rückwärtssuche, Mehrdeutigkeit von locī, Lektionsgrenzen, Eingaben ohne Makron und Gegenbeispiele mit abweichenden Längenzeichen bestanden.

Aufruf aus latein/ bei Ablage des Skripts unter skripte/formen_b1/

```
python -I skripte/formen_b1/formen03.py plan/formen_erzeugung/formen_L01-L12.json skripte/formen_b1/erkenne_form.py
```

Optionaler dritter Pfad schreibt eine neue JSON-Datei ohne Überschreiben. Der Vorschlag bleibt von der Benotung ausgeschlossen. Die alte Rückwärtssuche erkennt grammatische Lesarten, entscheidet aber weder über Satzkontext noch Sollform. Ein späterer Aufgabenprüfer muss die Felder verwendung, kontext und freigabe ausdrücklich berücksichtigen. Keine Freigabe der restlichen Formen aus diesem Test ableiten.
