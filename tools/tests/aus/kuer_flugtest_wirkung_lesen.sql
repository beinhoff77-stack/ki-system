-- KF Wirkung (NUR LESEN, keine Aenderung): je echtem Kind (Nummer nach id, keine Namen) a) Einheiten, deren ERSTER Flugtest durch KF sofort startbar wuerde,
-- b) Kuer-Etappen, betroffene Einheiten und wegfallende Testfragen (Auswahl wie test_starten_intern je Verstehens-Schalter des Kindes). Stand der Messung 18.12.2026: siehe inhalte/plan/kuer-flugtest.md.
with k as (select l.id, row_number() over (order by l.id) nr from schule.lernender l where not l.ist_test and l.aktiv),
e as (select id, inhalt from schule.einheit where status = 'freigegeben'),
b as (select k.nr, k.id lid, e.id eid, e.inhalt, schule.test_bereit(k.id, e.id) tb, coalesce(schule.stufe_etappen(k.id, e.id), '{}') st, schule.verstehen_an(k.id, 'verstehen_test_an') vt from k cross join e),
ku as (select b.*, (b.tb->>'blocktest_fertig')::boolean bf, (b.tb->>'laeuft')::boolean or (b.tb->>'ohne_test')::boolean aus,
        (select count(*) from jsonb_array_elements(b.tb->'offene_etappen') o) n_off_alt,
        (select count(*) from jsonb_array_elements(b.tb->'offene_etappen') o where cardinality(b.st) = 0 or (o->>'lernziel') = any(b.st)) n_off_neu,
        array(select distinct et.lz from (select o.x->>'lernziel' lz from jsonb_array_elements(coalesce(b.inhalt->'etappen', '[]'::jsonb)) o(x)) et
          left join schule.lernziel_stand s on s.lernender_id = b.lid and s.einheit_id = b.eid and s.lernziel = et.lz
          left join schule.karte_stand kk on kk.lernender_id = b.lid and kk.einheit_id = b.eid and kk.lernziel = et.lz
         where cardinality(b.st) > 0 and coalesce(et.lz, '') <> '' and not (et.lz = any(b.st)) and not coalesce(schule.etappe_fertig(kk, s.status), false)) v_ku,
        (select count(*) from jsonb_array_elements(coalesce(b.inhalt->'etappen', '[]'::jsonb)) o(x) where cardinality(b.st) > 0 and not ((o.x->>'lernziel') = any(b.st))) n_kuer
      from b),
sel as (select ku.*, q.n_alt, q.n_weg from ku cross join lateral (
   select count(*) n_alt, count(*) filter (where coalesce(z.lz = any(ku.v_ku), false)) n_weg from (
     select a.variante_gruppe lz, k2.ersetzt_test is not null ist_v, k2.aufgabe_id is not null ist_neu,
            bool_or(k2.ersetzt_test is not null) over (partition by a.variante_gruppe) ev,
            row_number() over (partition by a.variante_gruppe, k2.ersetzt_test is not null order by a.reihenfolge, a.id) rn
       from schule.aufgabe a left join schule.aufgabe_vtest k2 on k2.aufgabe_id = a.id where a.einheit_id = ku.eid and a.pool = 'test' and a.freigegeben) z
    where case when ku.vt then (case when z.ev then z.ist_v and z.rn = 1 else not z.ist_neu end) else not z.ist_neu end) q)
select nr,
  count(*) filter (where not bf and not aus and n_off_alt > 0 and n_off_neu = 0) sofort_startbar,
  count(*) filter (where not bf and not aus and n_off_alt > 0 and n_off_neu > 0 and n_off_neu < n_off_alt) weniger_offen,
  count(*) filter (where n_kuer > 0) einheiten_mit_kuer, sum(n_kuer) kuer_etappen,
  count(*) filter (where not bf and n_weg > 0) einheiten_mit_wegfall, sum(n_weg) filter (where not bf) fragen_weg, sum(n_alt) filter (where not bf and n_weg > 0) fragen_bisher_dort,
  count(*) filter (where not bf and n_alt > 0 and n_alt = n_weg) ohne_jede_frage,
  count(*) filter (where n_off_alt > 0 and cardinality(st) = 0 and not bf and not aus) leere_pflichtliste_gesperrt
from sel group by nr order by nr;
