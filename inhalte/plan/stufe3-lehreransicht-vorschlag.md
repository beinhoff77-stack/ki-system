# Vorschlag (nicht gebaut, nicht Teil des Einschalt-Pakets): Lehrer-Aufgabenansicht "Stufe 3" statt "schwer"

lernen.js Z. 8119 (`stufeText`, Lehrer-Ansicht der Bordkarten eines Flugs) zeigt für Übungen `['', 'leicht', 'mittel', 'schwer'][a.stufe]`; eine gelistete (zu leichte) Stufe-3-Aufgabe hieße dort weiter "schwer", obwohl sie ab Schalter 1 nicht mehr als schwer zählt.

Diff-Beschreibung: wie in Z. 529 (Kind-Ansicht): `const wort = a.stufe === 3 && lernSchwerFeld(a) && !a.schwer_zaehlt ? 'Stufe 3' : ['', 'leicht', 'mittel', 'schwer'][a.stufe];` und in Z. 8119 `... el('span', {}, wort(a) || '–', ...)` statt des Direktzugriffs. Nur Text; Sortierung und Filter unverändert.
Vorbehalt (Vermutung, nicht geprüft): `d.aufgaben` der Lehrer-Ansicht stammt aus einer anderen Server-Funktion als einheit_lesen_intern und trägt vermutlich kein Feld `schwer_zaehlt`; ohne das Feld bleibt `lernSchwerFeld(a)` false und es ändert sich nichts. Dann müsste die Lehrer-Funktion das Feld über schule.stufe3_uebungen_markieren(jsonb) ergänzen (eigenes Paket).
