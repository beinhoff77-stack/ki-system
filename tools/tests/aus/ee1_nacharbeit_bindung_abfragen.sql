-- EE1-Nacharbeit: Bindungsabfrage. NUR LESEND (ein SELECT, keine Schreib- und keine DDL-Befehle). Liefert genau EINE Zeile mit EINER Spalte "bindung" (JSON).
-- Der Projektleiter führt dieses eine Statement unverändert aus und speichert den JSON-Wert der Spalte (ohne Umhüllung, ohne Kürzung) unverändert als
-- tools/ee1_nacharbeit_bindung.json. Danach: python3 -I tools/ee1_nacharbeit.py --pakete
-- Je Feld: alle Einheiten des Themas (und _teil2/_teil3, Status nicht 'ersetzt') mit der Etappe; erwartet genau 1 Treffer. alt = jsonb-Wert des Feldes, md5 = md5 seines Textes.
with ziele(k, thema, lz, feld) as (values
  ('26', 'groessen.indirekt', 'unterscheiden', 'woerter'),
  ('29', 'funktionen.trig', 'bogenmass', 'regel'),
  ('32', 'trigo.rechtwinklig', 'seite', 'schritte'),
  ('33', 'zahlen.schranken', 'produkt', 'regel'),
  ('33', 'zahlen.schranken', 'produkt', 'schritte'),
  ('12', 'messen.prisma_zylinder', 'prisma_volumen', 'woerter'),
  ('20', 'funktionen.gebrochen', 'asymptoten', 'regel'),
  ('30', 'raum.pyramide_kegel_kugel', 'kugel', 'woerter'),
  ('33', 'zahlen.schranken', 'produkt', 'fehler'),
  ('33', 'zahlen.schranken', 'produkt', 'einstieg')
), treffer as (
  select z.k, z.feld, e.id as einheit_id, t.schluessel, e.status, to_jsonb(e)->>'version' as version, x.o - 1 as idx, e.inhalt->'etappen'->(x.o::int - 1)->z.feld as alt
  from ziele z
  join schule.thema t on t.schluessel in (z.thema, z.thema || '_teil2', z.thema || '_teil3')
  join schule.einheit e on e.thema_id = t.id and e.status <> 'ersetzt'
  cross join lateral jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality x(et, o)
  where x.et->>'lernziel' = z.lz
)
select jsonb_build_object('format', 'ee1_nacharbeit_bindung_v1', 'felder', (
  select jsonb_agg(jsonb_build_object('k', z.k, 'thema', z.thema, 'lernziel', z.lz, 'feld', z.feld, 'treffer', coalesce((
    select jsonb_agg(jsonb_build_object('einheit_id', tr.einheit_id, 'thema_schluessel', tr.schluessel, 'status', tr.status, 'version', tr.version,
                                        'etappe_idx', tr.idx, 'alt', tr.alt, 'md5', md5(tr.alt::text)) order by tr.einheit_id)
    from treffer tr where tr.k = z.k and tr.feld = z.feld), '[]'::jsonb)) order by z.k, z.feld)
  from ziele z)) as bindung;
