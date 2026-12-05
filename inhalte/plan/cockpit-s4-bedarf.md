# COCKPIT-S4 – was vor dem Bau von der echten Datenbank gebraucht wird

Stand 05.12.2026 (Gegenprüfung 1437). Noch nichts gebaut. Ablage der gelesenen Dateien: `/home/claude/arbeit/s4-eingang/` (außerhalb des Repos).

## Funktionen: `pg_get_functiondef` und `md5(prosrc)`
Annahme = prosrc-md5 laut Erzeuger `tools/tests/cockpit_s2_einspielen.py` bzw. `cockpit_s3_einspielen.py` (seither fasst keine Migration sie an). **Zu prüfen.**

| Funktion | Annahme md5 | wird geändert? |
|---|---|---|
| `api.schule_cockpit_besprechung_etappe(text, jsonb)` | c9de98bea32c5ef36de6819a342b6663 | ja (besprechung_id, etappen[], Wiederholung mit ursprünglichem geaendert) |
| `schule.cockpit_besprechung_etappe_setzen(bigint, bigint, text, boolean, text)` | de68c83a9c09e423f66072b4e0ec16b5 | ja (rest, abgelegt, leere Besprechung auflösen) |
| `schule.cockpit_besprechung_ablegen(bigint)` | c00e996aff65349f68bc1e4549ac4a6d | wahrscheinlich nein (nur lesen) |
| `schule.cockpit_besprechung_lesen(bigint, bigint)` | 22ad96ae26222728547c8bac835abd00 | ja (leer aufgelöste nicht unter „frühere“) |
| `schule.cockpit_besprochen_setzen(bigint, bigint, bigint, text, boolean, text)` | 9ce6a0fb61968dbf4f2a935ac6d9f98f | ja („zuletzt angelegte Besprechung“ ohne leer aufgelöste) |
| `schule.cockpit_lesen(bigint)` | 3d6dd3d3c2512b4c7b963f6cfad08eb4 (live laut COCKPIT-S3) | ja (`besprechung.offen.von`, `fruehere` ohne leer aufgelöste) |
| `schule.cockpit_besprochen_stand(bigint)` | 0f71a11c532d715db3cc90cf53569150 | nur lesen (Nachprüfungs-Grundlage, Nebenwirkung prüfen) |
| `schule.mischkarten(bigint, bigint, integer)` | 80b789692ad6c1dc2ae53adab1280cb9 | nur lesen (nutzt besprochene Etappen) |
| `api.schule_cockpit_besprechung_lesen(text, jsonb)`, `api.schule_cockpit_besprochen(text, jsonb)` | f6b95cfe…, 9e596fdd… | nur lesen (gemeinsamer Anfrage-Kopf) |

Dazu je Funktion: `proconfig`, `prosecdef`, Eigentümer, Rechte (`proacl`).

## Tabellen: Spalten, Schlüssel, Indizes, Trigger, RLS, Rechte, Zeilenzahl
- `schule.cockpit_besprechung` (Annahme: id, lernender_id, angelegt_am, von, abgelegt_am; Index `cockpit_besprechung_offen`).
- `schule.cockpit_besprechung_etappe` (alle Spalten; Unique-Bedingungen).
- `schule.cockpit_anfrage` (Annahme: lernender_id, anfrage_id, aktion, daten_md5, antwort; Schlüssel?).
- Je Kind (nur IDs): Zahl der Besprechungen offen/abgelegt, offene mit 0 nicht entfernten Etappen, größte Etappenzahl einer Besprechung; Werte von `von` (nur die verschiedenen Rollen-Präfixe, keine Namen).

## Sonst
- Wer ruft `cockpit_besprechung_ablegen` und die drei Tabellen sonst noch? Liste aller Funktionen, deren prosrc `cockpit_besprechung` enthält (Name + md5).
- Die Edge-Liste ist im Repo (0.10.4): `schule_cockpit_besprechung_etappe` ist dort mit festen Parametern geführt; `besprechung_id?` und `etappen?` brauchen einen Edge-Nachtrag (Deploy).
