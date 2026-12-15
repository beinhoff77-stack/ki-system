-- Ganz-subtrahieren-Nacharbeit: Bindungsabfrage. NUR LESEND (ein SELECT, keine Schreib- und keine DDL-Befehle). Liefert genau EINE Zeile mit EINER Spalte "bindung" (JSON).
-- Der Projektleiter führt dieses eine Statement unverändert aus und speichert den JSON-Wert der Spalte (ohne Umhüllung, ohne Kürzung) unverändert als
-- tools/ganz_subtrahieren_bindung.json. Danach: python3 -I tools/ganz_subtrahieren.py --pakete
-- Je Feld: alle Einheiten des Themas zahlen.ganz (und _teil2/_teil3, Status nicht 'ersetzt') mit der Etappe subtrahieren; erwartet genau 1 Treffer, Einheit 39. alt = jsonb-Wert des Feldes, md5 = md5 seines Textes.
with ziele(k, thema, lz, feld) as (values
  ('GS', 'zahlen.ganz', 'subtrahieren', 'einstieg'),
  ('GS', 'zahlen.ganz', 'subtrahieren', 'regel'),
  ('GS', 'zahlen.ganz', 'subtrahieren', 'schritte'),
  ('GS', 'zahlen.ganz', 'subtrahieren', 'fehler'),
  ('GS', 'zahlen.ganz', 'subtrahieren', 'woerter')
), treffer as (
  select z.k, z.feld, e.id as einheit_id, t.schluessel, e.status, to_jsonb(e)->>'version' as version, x.o - 1 as idx, e.inhalt->'etappen'->(x.o::int - 1)->z.feld as alt
  from ziele z
  join schule.thema t on t.schluessel in (z.thema, z.thema || '_teil2', z.thema || '_teil3')
  join schule.einheit e on e.thema_id = t.id and e.status <> 'ersetzt'
  cross join lateral jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality x(et, o)
  where x.et->>'lernziel' = z.lz
)
select jsonb_build_object('format', 'ganz_subtrahieren_bindung_v1', 'felder', (
  select jsonb_agg(jsonb_build_object('k', z.k, 'thema', z.thema, 'lernziel', z.lz, 'feld', z.feld, 'treffer', coalesce((
    select jsonb_agg(jsonb_build_object('einheit_id', tr.einheit_id, 'thema_schluessel', tr.schluessel, 'status', tr.status, 'version', tr.version,
                                        'etappe_idx', tr.idx, 'alt', tr.alt, 'md5', md5(tr.alt::text)) order by tr.einheit_id)
    from treffer tr where tr.k = z.k and tr.feld = z.feld), '[]'::jsonb)) order by z.k, z.feld)
  from ziele z)) as bindung;
