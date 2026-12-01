# SJ-S3 „Prozent überall“ – Schnittstelle für die App

Stand 01.12.2026, Fassung 2 (nach Urteil 1314: Basisquelle auch für IB) · Zweig `helfer-sj2` · Migration `supabase/migrations/20261201_sj_s3_prozent_alle.sql` (nicht eingespielt)
Pakete: `tools/tests/aus/sj_s3_probe.sql`, `tools/tests/aus/sj_s3_einspielen.sql` (= Migration), Lese-Abfragen `sj_s3_md5_lesen.sql`,
`sj_s3_plausi.sql`. Erzeuger: `tools/tests/sj_s3_einspielen.py`, Test: `tools/tests/sj_s3_test.py`.

Entscheidung des Nutzers: **Prozent überall.** Jeder Ring und jede der drei Kopfkacheln zeigt die Etappen-Prozentzahl der Klasse
(gelandete Etappen ÷ alle Etappen der Pflicht-Flüge der Klasse) – gerechnet am **Lehrplan der jeweiligen Schulart**, nicht nur für die
Schulart, in der das Kind geführt wird.

## 1. Befund: Woher kommen die Zahlen heute?

| Stelle (lernen.js) | Quelle der Zahl |
|---|---|
| `lernMiniLinien` (Z. 1263, Kopfkacheln „Mein Weg → Stand“) | `lernEtappenInfo(sj, y, kl)` → `lernLwRingAusStand` → `schuljahr_stand.klassen[]`; liefert es `null`, dann `m.zahl(sa, kl)` = Flüge |
| `lernLinienplan` (Z. 1286 ff., Ringe je Klasse) | dieselbe Weiche: `prozent` aus `klassen[]`, sonst Bruch `c.f/c.n` aus `m.zahl` |
| `lernWegStand` (Z. 5303, Karte der Haltestelle) | dieselbe Weiche |
| `lernLsSchuljahr` (Z. 1573, Lehrer-Kachel „Schuljahr“, „andere Schularten“) | eigene Schulart: `lernLwRingAusStand`; andere: `lernStandZellen` → `m.zahl` (Flüge) |
| Lehrer-Übersicht Ringe (Z. 1791, `lw-rk2`) | eigene Schulart aus `klassen[]`, sonst `lernLwRing` (in der App gerechnet aus der Lehrplan-Matrix) |

- `lernLwRingAusStand` (Z. 6638) gibt `null` zurück, **wenn `sj.schulart ≠ sa`** (fremde Schulart) **oder die Klasse in `sj.klassen` fehlt.**
- Die Flug-Zahl „3/10 Flüge“ kommt aus `lernStandModell(u, k).zahl(sa, kl)` (Z. 1207–1231): **alle** Mathe-Themen aus
  `schule_uebersicht.themen` mit `Number(t.jahrgang[sa]) === kl` (IB: MYP-Jahr). `jahrgang` = `schule.thema_jahrgang(t.id)`
  (20261117_w150_d_stufen_stand.sql Z. 132; Basis-Lehrplanquelle je Schulart, `min(jahr_von)`, übersteuert durch `thema.klasse_fest`).
  Kein Filter auf Einheit, Pflicht oder Zusatz. „Gelandet“ ist dort der App-Zustand `ok` (Pflicht-Etappen fertig, Ort fertig oder „kann schon“).

**Warum fehlen Prozentwerte für Klassen der eigenen Schulart (Beispiel Klasse 8: Klassen 5, 6, 10)?**
`schule.schuljahr_fluege` (supabase/migrations/20261127_sj_s_schuljahr.sql Z. 41) filtert
`… between greatest(k.kl - 1, 5) and least(k.kl + 1, 10)` – nur Hauptklasse −1/+1 (für Klasse 8: 7, 8, 9).
`schule.schuljahr_stand` (Z. 55–56) baut `klassen` nur aus den Klassen, die in diesen Zeilen vorkommen (`kl as (select distinct x.klasse from x)`),
und nur für die Schulart des Kindes (`k.sa`, Z. 25 und Z. 32: Basis-Quelle `ql.schulart = k.sa`). Für 5, 6, 10 gibt es also keinen
Eintrag → `lernLwRingAusStand` `null` → die App zeigt Flüge (14/15, 9/11, 0/10). Für Realschule und MYP liefert der Server gar nichts.

## 2. Das neue Feld `schuljahr_stand.schularten`

`schuljahr_stand` steht unverändert in `schule_konto` (oben) und je Kind in `schule_uebersicht.lernende[]`. Neu ist **nur** der Schlüssel
`schularten`; `schulart`, `klasse`, `rechnung` und `klassen` bleiben byte-gleich (geprüft für alle Lernenden in beiden Paketen).

```
schuljahr_stand.schularten = {
  "gym_by": { "eigen": true|false, "gruppe": "gym_by", "klassen": [Baustein, …] },
  "rs_by":  { "eigen": …, "gruppe": "rs_I" | "rs_II_III", "klassen": [ … ] },
  "ib_myp": { "eigen": …, "gruppe": "myp_standard" | "myp_extended", "klassen": [ … ] }
}
```
- `klassen`: **immer** Klasse 5–10 (Gymnasium, Realschule) bzw. 6–10 (IB, MYP-Jahr 1–5), aufsteigend; dazu jede weitere Klasse 5–10,
  in der es Themen gibt (z. B. IB mit MYP-Jahr 0 → Klasse 5).
- **Baustein** = genau die Felder von `klassen[]` (gleiche Namen, gleiche Rechnung) **plus** `lehrplan`:

| Feld | Bedeutung |
|---|---|
| `klasse` | Klasse 5–10 (IB: MYP-Jahr + 5) |
| `myp_jahr` | nur IB: `klasse − 5`, sonst `null` |
| `haupt` | `klasse = Klasse des Kindes` (in jeder Schulart dieselbe Zahl; `null`, wenn keine Klasse gesetzt) |
| `fluege` `{gesamt, fertig, offen}` | Pflicht-Flüge der Klasse **mit Inhalt** (Nenner-Flüge des Hauptrings) |
| `etappen` `{gesamt, gelandet, offen}` | alle Etappen dieser Flüge / davon gelandet |
| `prozent` | `round(100 · gelandet ÷ gesamt)`; **`null`, wenn `etappen.gesamt = 0`** |
| `etappen_pflicht`, `prozent_pflicht`, `kuer` | **getrennte Pflichtkennzahl**: nur die Etappen der Pflichtliste der Gruppe dieser Schulart / Kür (nicht für den Ring) |
| `ring` `{kann, wdh, an}` | Etappen in „kann er“, in Wiederholung, sonst gelandet |
| `zusatz` | übrige Flüge mit Inhalt (zählen nicht), wie bisher |
| `lehrplan` `{fluege, ohne_inhalt, ohne_basisquelle, pflicht, pflicht_ohne_inhalt}` | **nur in `schularten`**: `fluege` = Lehrplan-Menge = **die heutige App-Zahl** (alle Themen mit `thema_jahrgang[sa]` = Klasse); `ohne_inhalt` = davon ohne Einheit (geprüft/freigegeben); `ohne_basisquelle` = davon ohne aktive Basis-Lehrplanquelle dieser Schulart (nur `klasse_fest`; zählen als Zusatz); `pflicht` = Pflicht-Themen (auch ohne Inhalt) |

**Die zwei Kennzahlen (nicht verwechseln):**
- **Hauptring** = `etappen` / `prozent`: alle Etappen der Pflicht-Flüge. Fertiger Flug (Stufe des Kindes `komplett` oder `wiederholung`)
  zählt vollständig; unfertiger Flug zählt `thema_stufe.gelandet` des Kindes (höchstens alle Etappen). Diese Zahl zeigen Ringe und Kacheln.
- **Pflichtkennzahl** = `etappen_pflicht` / `prozent_pflicht`: nur die Pflichtliste der Gruppe (`einheit.inhalt.bewertung.pflicht_je_schulart`
  der Gruppe, sonst der Schulart, sonst `lernziele_pflicht`, sonst alle). Gruppe: eigene Schulart = Gruppe des Kindes; fremde = `gym_by`,
  `rs_I`, `myp_standard`. Nur für Erklärungen/Lehreransicht, nicht für den Ring.

**`lehrplan.fluege` und `fluege.gesamt` dürfen auseinanderlaufen** – nachvollziehbar über
`lehrplan.fluege = fluege.gesamt + zusatz.fluege.gesamt + lehrplan.ohne_inhalt`. Bei IB ist der Unterschied oft groß, weil viele Themen
ein MYP-Jahr nur über `klasse_fest` haben (`lehrplan.ohne_basisquelle`); diese zählen als Zusatz.

### Beispiel (erfundene Zahlen, Kind 1: Gymnasium Klasse 8)

```json
"schularten": {
  "gym_by": { "eigen": true, "gruppe": "gym_by", "klassen": [
    { "klasse": 5, "myp_jahr": null, "haupt": false, "prozent": 93,
      "fluege": {"gesamt": 13, "fertig": 12, "offen": 1}, "etappen": {"gesamt": 84, "gelandet": 78, "offen": 6},
      "ring": {"kann": 40, "wdh": 33, "an": 5}, "zusatz": {"fluege": {"gesamt": 1, "fertig": 0, "offen": 1, "eingeplant": 0}, "etappen": {"gesamt": 5, "gelandet": 0, "offen": 5}},
      "etappen_pflicht": {"gesamt": 80, "gelandet": 76, "offen": 4}, "prozent_pflicht": 95, "kuer": {"gesamt": 4, "gelandet": 2, "offen": 2},
      "lehrplan": {"fluege": 15, "ohne_inhalt": 1, "pflicht": 14, "pflicht_ohne_inhalt": 1} },
    …,
    { "klasse": 10, "haupt": false, "prozent": 0, "fluege": {"gesamt": 8, "fertig": 0, "offen": 8}, "etappen": {"gesamt": 52, "gelandet": 0, "offen": 52},
      "lehrplan": {"fluege": 10, "ohne_inhalt": 2, "pflicht": 10, "pflicht_ohne_inhalt": 2}, … } ] },
  "rs_by": { "eigen": false, "gruppe": "rs_I", "klassen": [
    { "klasse": 8, "haupt": true, "prozent": 34, "fluege": {"gesamt": 7, "fertig": 2, "offen": 5}, "etappen": {"gesamt": 41, "gelandet": 14, "offen": 27},
      "lehrplan": {"fluege": 10, "ohne_inhalt": 2, "pflicht": 9, "pflicht_ohne_inhalt": 2}, … }, … ] },
  "ib_myp": { "eigen": false, "gruppe": "myp_standard", "klassen": [ { "klasse": 6, "myp_jahr": 1, … }, … ] }
}
```

**Rechnung Schritt für Schritt (Kind der Klasse 8, Gymnasium; Realschule Klasse 8 im Beispiel):**
1. Lehrplan-Menge: alle Mathe-Themen mit `thema_jahrgang.rs_by = 8` → 10 Themen (= heutige App-Zahl „x/10 Flüge“).
2. Pflicht in dieser Schulart: Thema hat eine aktive Basis-Lehrplanquelle der Realschule (nicht nur `klasse_fest`) und ist nicht
   Zusatz der Gruppe `rs_I` (`thema.zusatz`) → 9 Themen; 1 Thema ist nur über `klasse_fest` eingeordnet → `lehrplan.ohne_basisquelle = 1`, zählt als `zusatz`.
3. Mit Inhalt (Einheit geprüft oder freigegeben): 2 der 9 haben noch keine → **7 Nenner-Flüge** (`fluege.gesamt`).
   Kontrolle: 10 = 7 (`fluege`) + 1 (`zusatz`) + 2 (`ohne_inhalt`).
4. Etappen je Flug = alle Etappen der Einheit: 6 + 5 + 8 + 4 + 7 + 6 + 5 = **41**.
5. Gelandet je Flug (Stufe des Kindes aus `thema_stufe`, gleich in jeder Schulart):
   Flug A in Wiederholung → alle 6; Flug B „kann er“ → alle 5; Flug C: 3 Pflicht-Etappen sitzen → 3; die übrigen 4 Flüge: 0. Summe **14**.
6. `prozent = round(100 · 14 / 41) = round(34,1) = 34`; `fluege.fertig = 2` (A, B).
Dass das Kind im Gymnasium geführt wird und Flug C über die Gymnasium-Linie gelernt hat, spielt keine Rolle: gelandet ist gelandet.

**Dasselbe Kind, IB MYP-Jahr 3 (= Klasse 8), erfunden:** 25 Themen mit MYP-Jahr 3 (`lehrplan.fluege`, heutige App-Zahl). Nur 16 haben eine
MYP-Basisquelle (`ohne_basisquelle = 9` → Zusatz), alle 16 mit Inhalt, 120 Etappen; gelandet 11 → **9 %** (`fluege` 16, `zusatz` 9).
Nach der früheren IB-Ausnahme wären es 25 Flüge mit 174 Etappen und 38 gelandeten gewesen (22 %) – das war zu hoch, weil die 9
`klasse_fest`-Themen mitzählten.

## 3. Regeln (entschieden, mit Begründung)

1. **Klasse eines Flugs in einer Schulart** = `thema_jahrgang(t)[sa]` (IB + 5) – dieselbe Quelle wie Lehrplan-Matrix, `schuljahr_stand` und
   die heutige App-Zahl. Ein Thema, das in mehreren Schularten vorkommt, zählt in jeder mit seinen Etappen.
2. **Pflicht-Flug** (Nenner) = aktive Basis-Lehrplanquelle **dieser** Schulart (`quelle.aktiv`, `rolle = 'basis'`, Eintrag nicht archiviert) –
   **auch für IB** (Urteil 1314, Maßstab „am echten Lehrplan“): eine gesetzte Klassenstufe allein (`thema.klasse_fest`) ist keine
   Pflichtzuordnung, solche Themen zählen als Zusatz (`lehrplan.ohne_basisquelle`). Nicht Zusatz der Gruppe (`thema.zusatz`).
   **Mit Inhalt** = es gibt eine Einheit im Status `geprueft` oder `freigegeben` (neueste Version; `schule.thema_einheit`). Genau diese
   Einheiten zeigt die App Kindern (`lernStandModell` blendet nur `entwurf` aus). Themen ohne solche Einheit haben keine Etappen und können
   nicht in den Nenner; sie stehen in `lehrplan.ohne_inhalt`.
   *Ausnahme `klassen`:* Das alte Feld behält seine Regel (IB: jedes Thema mit MYP-Jahr ist Pflicht), damit die laufende App unverändert
   bleibt. Für ein Kind der Schulart IB weichen `klassen` und `schularten.ib_myp` deshalb ab; für alle anderen sind sie gleich (geprüft).
3. **Gruppe** (Wahlpflichtfächergruppe/Zweig): eigene Schulart = Gruppe des Kindes (`kind_gruppe`, unverändert). Fremde Schulart =
   Standard-Gruppe: Realschule **`rs_I`** (mathematisch-naturwissenschaftlicher Zweig, umfasst den meisten Mathe-Stoff; gleiche Vorgabe wie
   `kind_zweig` ohne Zweig und `lernKindGruppe` in der App), IB **`myp_standard`**, Gymnasium `gym_by`. Die Gruppe steht in `schularten[sa].gruppe`.
4. **Etappen je Flug = alle Etappen der Einheit** (Entscheidung des Nutzers vom 23.11., AUFTRAEGE „alle Etappen der Pflicht-Flüge“).
   Unterschiedlicher Umfang je Schulart ist in den Daten nur als Pflichtliste je Gruppe/Schulart hinterlegt
   (`einheit.inhalt.bewertung.pflicht_je_schulart`, sonst `lernziele_pflicht`). Diese Zählung steht getrennt in `etappen_pflicht`/`prozent_pflicht`
   (mit der Gruppe der jeweiligen Schulart) – nicht im Ring.
5. **Fertig** = Stufe des Kindes `komplett` („kann er“, auch gesetzt) oder `wiederholung` → zählt mit allen Etappen, in jeder Schulart gleich.
   Sonst gelandet = `thema_stufe.gelandet` (höchstens alle) – wie bisher.
6. **Zusatz-Flüge** zählen nicht (stehen in `zusatz`), auch wenn eingeplant. Ob ein Flug eingeplant ist, spielt für den Nenner keine Rolle.
7. **Klasse ohne Pflicht-Etappen**: `prozent = null` → Anzeige „–“, nie „0 %“ und nie „geschafft“ (0/0 ist nicht geschafft).
8. **MYP**: MYP-Jahr 1–5 = Klasse 6–10 (`myp_jahr` mitgeliefert); Pflicht nur mit MYP-Basisquelle (Regel 2).

## 4. Anzeige-Regeln für die App

- **Ring** (Linienplan, Haltestelle, Lehrer-Ringe): `prozent` des Bausteins `schularten[sa].klassen[klasse = y.kl(n)]`;
  `null` → „–“ (Ring leer, Klasse `lr-lp-flug` wie heute). `100` → ✓ nur, wenn `etappen.gesamt > 0`.
- **Kopfkachel je Schulart** (`lernMiniLinien`): Baustein der **gewählten Stufe** `m.stufe(sa)` dieser Schulart (IB: MYP-Jahr n → Klasse n + 5).
  Zeile: „`{prozent} %` · `{fluege.fertig}/{fluege.gesamt}` Pflichtflüge“; Balken = `prozent || 0`. Keine `m.zahl`-Flüge mehr unter demselben
  Etikett. Wer die Lehrplan-Menge zeigen will: „`{lehrplan.fluege}` Flüge im Lehrplan, davon `{lehrplan.ohne_inhalt}` noch ohne Inhalt“.
- **Mein Schuljahr / Hauptzeile** (`lernSjKarte`, `lernSjHaupt`): unverändert aus `klassen[]` (eigene Schulart, Hauptklasse).
- **Vorlesetext** (aria-label), Vorschlag:
  - mit Nenner: „Realschule Klasse 8: 34 Prozent der Etappen, 2 von 7 Pflichtflügen gelandet“
  - ohne Nenner: „Realschule Klasse 10: keine Pflicht-Etappen“
  - IB: „IB MYP-Jahr 3: … “
- **Rückfall**: fehlt `schularten` (Server noch alt), bleibt das heutige Verhalten (eigene Schulart aus `klassen`, sonst Flüge).
- `eingestuft` wie heute aus der gewählten Stufe; `haupt` des Bausteins ist nur „Klasse des Kindes“, nicht die gewählte Stufe.
- Erklärtext unter dem Linienplan (Z. 5332) anpassen: „Prozent = gelandete Etappen der Pflicht-Flüge dieser Klasse im Lehrplan der jeweiligen
  Schulart. Ein Flug zählt in jeder Schulart, in der er vorkommt.“

## 5. Stellen in lernen.js, die sich ändern müssten (nur beschrieben)

1. `lernLwRingAusStand(sj, sa, k)` (Z. 6638): statt `sj.schulart !== sa → null` den Baustein aus `sj.schularten?.[sa]?.klassen` nehmen;
   ohne `schularten` wie bisher `sj.klassen` (nur eigene Schulart). Rückgabe um `lehrplan` ergänzen.
2. `lernEtappenInfo(sj, y, n)` (Z. 1252): `haupt` aus demselben Baustein lesen (nicht aus `sj.klassen`).
3. `lernMiniLinien` (Z. 1263): Text/aria ohne `m.zahl`-Zweig, sobald `schularten` da ist; `eingestuft` unverändert.
4. `lernLinienplan` (Z. 1294–1303): Ringwert und Beschriftung nur noch aus `inf`; Bruch `c.f/c.n` nur im Rückfall.
5. `lernWegStand` Haltestellen-Karte (Z. 5303): Text aus `inf` (Prozent, Pflichtflüge); Kontinent-Zeilen (Z. 5308 ff.) bleiben Flüge je Kontinent.
6. Erklärtext Z. 5332 („„Flüge“ alle Flüge der Klasse“) anpassen.
7. `lernLsSchuljahr` (Z. 1573–1584): „andere Schularten“ mit Prozent aus `schularten` statt `x.f/x.n Flüge`.
8. Lehrer-Übersicht `lw-rk2` (Z. 1795): Ringe der anderen Schularten aus `lernLwRingAusStand` statt `lernLwRing(M.themen, …)` (gleiche Zahl wie beim Kind).
9. `lernLwStandTabelle` (Z. 1803) und Lehrer-Ringe (Z. 1791): Rückfall `lernLwRing` bleibt, Hauptweg über Punkt 1 deckt jetzt alle Klassen.
10. `lernStandSchularten` (Z. 1234, Startseite E-2) und `lernStandZellen` (Z. 1490): liefern weiter Flüge (`n`, `f`); wenn dort Prozent
    gezeigt werden soll, um `pz` aus `schularten` ergänzen.
11. Tests `tests/lernen.test.cjs`: nachgestellte Antworten um `schularten` ergänzen (mit `prozent: null`-Klasse, IB-Klasse, fremde Schulart).

## 6. Laufzeit

`schuljahr_stand` läuft bei jedem Konto-Abruf und je Kind in `schule_uebersicht`. Teuer ist `thema_stufe` je Thema. Die neue Fassung rechnet
jedes Thema **einmal** für alle Schularten und ruft `thema_stufe` nur für die bisherigen Klassen (−1/+1 der eigenen Schulart, wie heute) und für
Flüge, in denen das Kind eine Spur hat (Karte der Einheit; Plan-Eintrag mit „kann schon“/„kann wiederholen“; Plan-Eintrag eines Zusatz-Themas
der eigenen Gruppe). Ohne Spur kann ein Flug nach `thema_stufe` weder „kann er“ noch Wiederholung sein, hat 0 gelandete Etappen und ist kein
eingeplanter Zusatz – die Zeile ist ohne Aufruf dieselbe. Der Probelauf prüft das für alle Lernenden gegen die volle Rechnung und misst die
Laufzeit je Abruf vorher/nachher auf dem echten Stand (Meldung am Ende).

Nachbau (lokales PostgreSQL 16, 170 erfundene Themen, 6 erfundene Kinder; Rechner während der Messung durch andere Tests belastet, Werte streuen stark):
- `thema_stufe`-Aufrufe je Abruf: vorher 63 / 47 / 72 / 66 / 144 / 64, nachher 100 / 53 / 78 / 113 / 145 / 117, ohne Abkürzung je 149.
- ein `thema_stufe`-Aufruf ≈ 1,4–1,8 ms → Mehrkosten ≈ 0–70 ms je Abruf (Mittel ≈ +35 ms), Mehrkosten ohne Abkürzung ≈ +100–150 ms.
- Gesamtzeit je Abruf (Mittel über 6 Kinder): vorher ≈ 310–440 ms, nachher ≈ 380–430 ms (Streuung größer als der Unterschied).
- Alles andere (Jahrgang, Basis-Quellen, Zusammenzählen über drei Schularten) ist gegenüber `thema_stufe` klein.
Echte Zahl: Meldung des Probelaufs („Laufzeit schuljahr_stand je Abruf: vorher … nachher …“).

## 7. Lese-Abfragen (vor dem Einspielen)

- `tools/tests/aus/sj_s3_md5_lesen.sql`: md5 der Funktionskörper live (erwartet `schuljahr_stand` = `f65ea53a8b5dfb2a96cb6fd30ed5fb31`,
  `schuljahr_fluege` = `bcbc2a453fb4d5c66f1552b01d211642`, die neuen Funktionen fehlen).
- `tools/tests/aus/sj_s3_plausi.sql`: Kind-ID in `par` eintragen; je Schulart/Klasse `app_fluege` (heutige Flug-Zahl), `ohne_inhalt`,
  `pflicht_fluege`, `fertig`, `zusatz_fluege`, Etappen, `prozent_neu` und `prozent_heute` (nur eigene Schulart −1/+1). Rechnet mit demselben
  Text wie die neue Funktion, ändert nichts.

## 8. Offene Fragen an den Nutzer

1. **Gruppe Realschule für Kinder anderer Schularten**: `rs_I` (Vorgabe) oder `rs_II_III`? Ebenso IB `myp_standard` oder `myp_extended`.
2. **Themen ohne Inhalt** zählen nicht im Prozent (keine Etappen). Soll die Kachel sie als „noch ohne Inhalt“ nennen?
3. **Gelandet bei nicht fertigen Flügen** = `thema_stufe.gelandet` (sitzende Etappen der Pflichtliste der eigenen Gruppe; bisherige Regel,
   damit `klassen` gleich bleibt). Gelandete Kür-Etappen zählen erst, wenn der Flug fertig ist. So lassen oder überall alle gelandeten Etappen zählen
   (würde auch `klassen` ändern)?
4. ~~klasse_fest ohne Basisquelle~~ entschieden (Urteil 1314): Zusatz, in allen Schularten einschließlich IB.
5. Soll das alte Feld `klassen` für IB-Kinder später auf dieselbe Regel umgestellt werden (eigene App-Änderung)? Heute betrifft das kein Kind.
