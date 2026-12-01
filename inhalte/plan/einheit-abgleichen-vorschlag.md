# Vorschlag: `schule.einheit_abgleichen` erkennt Vorgänger und erzeugt keine Dubletten (Teil C, Werkstatt 1295/1297/1304)

Nur Vorschlag mit Testplan – keine Migration ohne Auftrag.

## Befund

`schule.einheit_abgleichen(p, p_fehlende)` (Migration 20261114_w150_einheit_abgleichen, ergänzt durch 20261118_w150_f_stufen_typ_bonus und
20261119_abgleich_ohne_expeditionen) erkennt eine Aufgabe nur über **Frage-JSON + Antworten** in derselben Einheit:

- Gleiche Frage → Lösung, Tipp, Lösungsweg, Stufe, Lernkarte, Pool, Typ werden nachgezogen (gut).
- **Geänderte Frage** (Tippfehler, Name entfernt, Satz ergänzt, Schablone/Hinweis geändert, Grafik berichtigt) → die neue Fassung wird als
  NEUE Zeile eingefügt; die alte bleibt mit `p_fehlende = 'lassen'` **freigegeben** (so laut `inhalte/AUFTRAEGE.md` Zeilen 772, 820, 912, 1478).
  Beispiel: `T:sonder.graphentheorie` – Commit 2434d843 hat in einer Aufgabe einen Vornamen ersetzt; live steht die alte Fassung (id 30971) noch frei.
- Mit `'sperren'` werden ALLE Zeilen gesperrt, deren Frage nicht in der Datei steht – auch Aufgaben aus Vorrats-Runden, vtest-Wellen und
  Berichtigungen, die nie in der Themen-Datei standen (die Expeditionen sind seit 20261119 ausgenommen, die Runden nicht).
- Eine bereits **gesperrte** Fassung mit derselben Frage zählt als „vorhanden“: Sie wird nachgezogen (Lösung …), bleibt aber gesperrt; eine
  zurückgekehrte Fassung (Datei wieder auf alten Text) wird also nicht wieder freigegeben – und umgekehrt entsteht keine Dublette nur, wenn Frage
  UND Antworten gleich sind; eine gesperrte Fassung mit anderen Antworten führt zu einer neuen Zeile, die der gesperrten bis auf die Antworten gleicht.

Folge (Abgleich 01.12.): 33 117 Zeilen live, 3 642 ohne Entsprechung im Register, 405 Inhalte mit beiden Freigabeständen.

## Vorschlag

1. **Herkunft je Zeile.** Neue Spalte `schule.aufgabe.quelle_schluessel text` (Repo-Schlüssel aus dem Register: `T:<thema>#<Index>`,
   `R:<Kennung>`, `V:<Kennung>`, `B:<Kennung>`). Die Pakete und der Abgleich schreiben sie mit; alte Zeilen bekommen sie einmalig über den
   Register-Abgleich (`tools/aufgaben_register_freigabe.sql` liefert die Zuordnung, ein Paket trägt sie nach).
2. **Abgleich über den Schlüssel statt über den Text.** `einheit_abgleichen` bekommt je Aufgabe das Feld `k` (Repo-Schlüssel, von
   `tools/inhalt_sql.py`/neuem Abgleich-Werkzeug aus dem Register gesetzt). Reihenfolge der Erkennung:
   a) Zeile mit gleichem `quelle_schluessel` in der Einheit (auch gesperrt): Frage/Antworten gleich → nachziehen wie bisher; Frage oder Antworten
      anders → **neue Fassung einfügen, die alte gezielt sperren** (`freigegeben = false`), neue bekommt denselben `quelle_schluessel` und einen
      Verweis `vorgaenger_id`. Kein Sperren anderer Zeilen.
   b) Kein Schlüssel-Treffer: Frage + Antworten wie bisher; gibt es eine **gesperrte** Zeile mit gleicher Frage (Antworten gleich oder nicht),
      wird sie NICHT verdoppelt: gleiche Antworten → wieder freigeben nur mit `p_wieder_freigeben = true`, sonst melden („gesperrte Fassung
      vorhanden, Datei bringt sie zurück“) und nichts einfügen.
   c) Sonst neu einfügen.
3. **`'sperren'` nur innerhalb der eigenen Quelle.** Fehlende werden nur gesperrt, wenn ihr `quelle_schluessel` mit `T:<dieses Thema>#` beginnt
   (Themen-Datei); Runden-, vtest-, Berichtigungs- und Expeditionszeilen bleiben unberührt. Zeilen ohne Schlüssel: nur zählen und melden.
4. **Bericht** als jsonb: neu, nachgezogen, neue Fassung + gesperrter Vorgänger (Paare), gesperrt (fehlend), gemeldet (gesperrte Fassung
   vorhanden, Zeilen ohne Schlüssel). Kein stilles Verhalten.

## Testplan (lokales Postgres wie `tools/tests/regelbezug_sql_test.py`)

| Fall | Datei | Erwartet |
|---|---|---|
| T1 unverändert | gleiche Aufgabe | 0 neu, 0 gesperrt |
| T2 nur Lösung/Tipp geändert | gleiche Frage | nachgezogen, keine neue Zeile |
| T3 Fragetext geändert (Name ersetzt) | gleicher Schlüssel, neue Frage | 1 neu (frei, vorgaenger_id = alt), alt gesperrt, Lernstände der alten Zeile unverändert |
| T4 Antworten geändert (Option berichtigt) | gleicher Schlüssel | wie T3 |
| T5 zweiter Lauf von T3 | dieselbe Datei | 0 neu, 0 gesperrt (idempotent) |
| T6 Datei bringt alte Fassung zurück | Text wie gesperrte Zeile | keine Dublette; Meldung; mit `p_wieder_freigeben` wird die gesperrte frei und die zwischenzeitliche gesperrt |
| T7 `'sperren'` mit Runden-Aufgaben in der Einheit | Themen-Datei ohne Runden | nur fehlende `T:`-Zeilen gesperrt; `R:`/`V:`/`B:`/Expedition unberührt |
| T8 Zeilen ohne Schlüssel (Altbestand) | — | nur gemeldet |
| T9 gleiche Frage in zwei Lernkarten | zwei Schlüssel | je Schlüssel richtig zugeordnet (heute verwechselbar) |
| T10 Teil-Einheit (TL-S) | Aufgabe liegt in der Teil-Einheit | Erkennung über Schlüssel auch über die Teil-Einheit des Themas |
| T11 Kinder-Lernstand | Versuch an alter Zeile | bleibt an der alten id; Karten-Stand unverändert |

Gegenprobe danach: `tools/aufgaben_register_freigabe.sql` – nach einem Abgleich darf es zu den betroffenen Schlüsseln nur noch den Normalfall
(genau eine freigegebene Zeile) geben.
