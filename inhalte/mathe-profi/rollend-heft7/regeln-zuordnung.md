# Runde heft7: Regel-Kennung je Aufgabe (Selbstkontrolle der Zuordnung)

Maßstab: die Regel, die das Kind zum Lösen braucht (tragender Lösungsschritt), nicht das Thema. Jede Kennung wurde gegen `inhalte/mathe-profi/regeln-uebersicht/kennungen.json` gelesen; `bauen.py` prüft, dass sie im Katalog steht und das Thema in der Themenliste der Regel steht (Ausnahmen unten). Quelle der Daten: die Angaben `regel` / `ohne` / `zweifel` in `th_*.py`; `regeln.py` und diese Tabelle werden von `bauen.py` erzeugt.

**61 Aufgaben mit Regel, 2 ohne.**

## Verteilung

| Regel | Name | Aufgaben |
|---|---|---|
| `id.geometrie.abstand` | Gleicher Abstand | 28 |
| `id.geometrie.deckungsgleich` | Deckungsgleich | 26 |
| `id.geometrie.winkel` | Winkel an Geraden | 7 |
| – (ohne Regel) |  | 2 |

## Ausnahmen von der Themenliste des Katalogs (von Hand gelesen)

- `abbildungen.kongruenz` mit `id.geometrie.winkel`: 
- `geometrie.konstruktion` mit `id.geometrie.winkel`: V015, V016, V017, V018, V019, V020, V021

## Aufgaben ohne Regel (mit Begründung)

| Aufgabe | Einheit.Lernkarte | Begründung |
|---|---|---|
| HK7-V030 | geometrie.konstruktion.konstruierbar | Dreiecksungleichung (zwei Seiten zusammen länger als die dritte): keine Regel des Katalogs trägt den Lösungsweg |
| HK7-V034 | geometrie.konstruktion.konstruierbar | Dreiecksungleichung (zwei Seiten zusammen länger als die dritte): keine Regel des Katalogs trägt den Lösungsweg |

## Zweifelsfälle

| Aufgabe | Einheit.Lernkarte | gewählt | Bemerkung |
|---|---|---|---|

## Alle Aufgaben

| Aufgabe | Einheit.Lernkarte | Regel |
|---|---|---|
| HK7-V001 | abbildungen.kongruenz.mittelsenkrechte | `id.geometrie.abstand` |
| HK7-V002 | abbildungen.kongruenz.mittelsenkrechte | `id.geometrie.abstand` |
| HK7-V003 | abbildungen.kongruenz.mittelsenkrechte | `id.geometrie.abstand` |
| HK7-V004 | abbildungen.kongruenz.mittelsenkrechte | `id.geometrie.abstand` |
| HK7-V005 | abbildungen.kongruenz.mittelsenkrechte | `id.geometrie.abstand` |
| HK7-V006 | abbildungen.kongruenz.mittelsenkrechte | `id.geometrie.abstand` |
| HK7-V007 | abbildungen.kongruenz.mittelsenkrechte | `id.geometrie.abstand` |
| HK7-V008 | abbildungen.kongruenz.winkelhalbierende | `id.geometrie.abstand` |
| HK7-V009 | abbildungen.kongruenz.winkelhalbierende | `id.geometrie.abstand` |
| HK7-V010 | abbildungen.kongruenz.winkelhalbierende | `id.geometrie.abstand` |
| HK7-V011 | abbildungen.kongruenz.winkelhalbierende | `id.geometrie.abstand` |
| HK7-V012 | abbildungen.kongruenz.winkelhalbierende | `id.geometrie.abstand` |
| HK7-V013 | abbildungen.kongruenz.winkelhalbierende | `id.geometrie.abstand` |
| HK7-V014 | abbildungen.kongruenz.winkelhalbierende | `id.geometrie.abstand` |
| HK7-V015 | geometrie.konstruktion.gleichschenklig | `id.geometrie.winkel` |
| HK7-V016 | geometrie.konstruktion.gleichschenklig | `id.geometrie.winkel` |
| HK7-V017 | geometrie.konstruktion.gleichschenklig | `id.geometrie.winkel` |
| HK7-V018 | geometrie.konstruktion.gleichschenklig | `id.geometrie.winkel` |
| HK7-V019 | geometrie.konstruktion.gleichschenklig | `id.geometrie.winkel` |
| HK7-V020 | geometrie.konstruktion.gleichschenklig | `id.geometrie.winkel` |
| HK7-V021 | geometrie.konstruktion.gleichschenklig | `id.geometrie.winkel` |
| HK7-V022 | geometrie.konstruktion.kongruenzsatz | `id.geometrie.deckungsgleich` |
| HK7-V023 | geometrie.konstruktion.kongruenzsatz | `id.geometrie.deckungsgleich` |
| HK7-V024 | geometrie.konstruktion.kongruenzsatz | `id.geometrie.deckungsgleich` |
| HK7-V025 | geometrie.konstruktion.kongruenzsatz | `id.geometrie.deckungsgleich` |
| HK7-V026 | geometrie.konstruktion.kongruenzsatz | `id.geometrie.deckungsgleich` |
| HK7-V027 | geometrie.konstruktion.kongruenzsatz | `id.geometrie.deckungsgleich` |
| HK7-V028 | geometrie.konstruktion.kongruenzsatz | `id.geometrie.deckungsgleich` |
| HK7-V029 | geometrie.konstruktion.konstruierbar | `id.geometrie.deckungsgleich` |
| HK7-V030 | geometrie.konstruktion.konstruierbar | – |
| HK7-V031 | geometrie.konstruktion.konstruierbar | `id.geometrie.deckungsgleich` |
| HK7-V032 | geometrie.konstruktion.konstruierbar | `id.geometrie.deckungsgleich` |
| HK7-V033 | geometrie.konstruktion.konstruierbar | `id.geometrie.deckungsgleich` |
| HK7-V034 | geometrie.konstruktion.konstruierbar | – |
| HK7-V035 | geometrie.konstruktion.konstruierbar | `id.geometrie.deckungsgleich` |
| HK7-V036 | geometrie.konstruktion.planfigur | `id.geometrie.deckungsgleich` |
| HK7-V037 | geometrie.konstruktion.planfigur | `id.geometrie.deckungsgleich` |
| HK7-V038 | geometrie.konstruktion.planfigur | `id.geometrie.deckungsgleich` |
| HK7-V039 | geometrie.konstruktion.planfigur | `id.geometrie.deckungsgleich` |
| HK7-V040 | geometrie.konstruktion.planfigur | `id.geometrie.deckungsgleich` |
| HK7-V041 | geometrie.konstruktion.planfigur | `id.geometrie.deckungsgleich` |
| HK7-V042 | geometrie.konstruktion.planfigur | `id.geometrie.deckungsgleich` |
| HK7-V043 | geometrie.kreis.thales | `id.geometrie.deckungsgleich` |
| HK7-V044 | geometrie.kreis.thales | `id.geometrie.deckungsgleich` |
| HK7-V045 | geometrie.kreis.thales | `id.geometrie.deckungsgleich` |
| HK7-V046 | geometrie.kreis.thales | `id.geometrie.deckungsgleich` |
| HK7-V047 | geometrie.kreis.thales | `id.geometrie.deckungsgleich` |
| HK7-V048 | geometrie.kreis.thales | `id.geometrie.deckungsgleich` |
| HK7-V049 | geometrie.kreis.thales | `id.geometrie.deckungsgleich` |
| HK7-V050 | geometrie.kreis.tangente | `id.geometrie.abstand` |
| HK7-V051 | geometrie.kreis.tangente | `id.geometrie.abstand` |
| HK7-V052 | geometrie.kreis.tangente | `id.geometrie.abstand` |
| HK7-V053 | geometrie.kreis.tangente | `id.geometrie.abstand` |
| HK7-V054 | geometrie.kreis.tangente | `id.geometrie.abstand` |
| HK7-V055 | geometrie.kreis.tangente | `id.geometrie.abstand` |
| HK7-V056 | geometrie.kreis.tangente | `id.geometrie.abstand` |
| HK7-V057 | geometrie.kreis.umkreis_inkreis | `id.geometrie.abstand` |
| HK7-V058 | geometrie.kreis.umkreis_inkreis | `id.geometrie.abstand` |
| HK7-V059 | geometrie.kreis.umkreis_inkreis | `id.geometrie.abstand` |
| HK7-V060 | geometrie.kreis.umkreis_inkreis | `id.geometrie.abstand` |
| HK7-V061 | geometrie.kreis.umkreis_inkreis | `id.geometrie.abstand` |
| HK7-V062 | geometrie.kreis.umkreis_inkreis | `id.geometrie.abstand` |
| HK7-V063 | geometrie.kreis.umkreis_inkreis | `id.geometrie.abstand` |
