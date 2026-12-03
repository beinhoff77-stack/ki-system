-- COCKPIT-S2: Diagnose der Probe-Lage „Nachprüfungskarte“ – REINE SELECT-Abfrage (ein JSON), schreibt nichts, keine temporären Objekte.
-- Erzeugt von tools/tests/cockpit_s2_einspielen.py. Braucht nur COCKPIT-S1 (live): die Größen von schule.cockpit_np_karten sind hier ausgeschrieben,
-- weil die S2-Funktionen live noch fehlen. Testkind = erstes aktives Kind mit ist_test (nur ID).
-- probe_alt: die Etappe, die die Probe bis Stand ea3d995a wählte (erste gelandete Etappe mit einer Übungsaufgabe Stufe 2/3);
-- je Etappe: Status, heute dran, offene Mischkarte, Fehlerstufe, Fehler-Aufgaben (seit Beginn, wie beim ersten „Besprochen“), Neue Aufgabe, Aufgaben mit
-- freigegeben / zählt / Stufe / Fehler / Neu / Kandidat; dazu wie viele Etappen eine Karte zuließen und welche die Probe jetzt wählt.
with kind as (select l.id from schule.lernender l where l.ist_test and l.aktiv order by l.id limit 1),
  et as (select k.einheit_id e, k.lernziel lz, e.status, (k.einheit_id, k.lernziel) = (select x.einheit_id, x.lernziel from schule.karte_stand x join schule.einheit y on y.id = x.einheit_id
                   where x.lernender_id = kind.id and x.sitzt and y.status in ('geprueft', 'freigegeben')
                     and exists (select 1 from schule.aufgabe a where a.einheit_id = x.einheit_id and a.variante_gruppe = x.lernziel and a.pool = 'uebung' and a.freigegeben and a.stufe in (2, 3))
                   order by x.einheit_id, x.lernziel limit 1) probe_alt
           from kind join schule.karte_stand k on k.lernender_id = kind.id and k.sitzt join schule.einheit e on e.id = k.einheit_id),
  b as (select b.einheit_id, b.lernziel, b.aufgabe_id, max(b.stufe) stufe from kind cross join lateral schule.cockpit_bearbeitungen(kind.id, date '2000-01-01') b
         where b.falsch or b.selbst_berichtigt group by 1, 2, 3),
  e2 as (select et.*, (select coalesce(array_agg(b.aufgabe_id order by b.aufgabe_id), '{}') from b where b.einheit_id = et.e and b.lernziel = et.lz) fa,
                (select coalesce(max(b.stufe), 2) from b where b.einheit_id = et.e and b.lernziel = et.lz) st,
                schule.etappe_heute_beantwortet((select id from kind), et.e, et.lz) heute_dran,
                (select count(*) from schule.misch_ausgabe m join schule.aufgabe a on a.id = m.aufgabe_id, kind
                  where m.lernender_id = kind.id and m.eingeloest_am is null and m.verfallen_am is null and a.einheit_id = et.e and a.variante_gruppe = et.lz) offene_misch
           from et),
  e3 as (select e2.*, (select a.id from schule.aufgabe a, kind
                        where a.einheit_id = e2.e and a.variante_gruppe = e2.lz and a.pool = 'uebung' and a.freigegeben and schule.aufgabe_zaehlt(a)
                          and least(greatest(coalesce(a.stufe, 2), 1), 3) >= e2.st and not (a.id = any(e2.fa))
                        order by (select max(v.am) from schule.versuch v where v.lernender_id = kind.id and v.aufgabe_id = a.id) nulls first, a.stufe, a.id limit 1) neu
           from e2),
  e4 as (select e3.*, (select count(*) from schule.aufgabe a where a.einheit_id = e3.e and a.variante_gruppe = e3.lz and a.pool = 'uebung' and a.freigegeben
                          and schule.aufgabe_zaehlt(a) and a.stufe in (2, 3) and not (a.id = any(e3.fa)) and a.id is distinct from e3.neu) kandidaten
           from e3)
select jsonb_build_object(
  'kind_id', (select id from kind),
  'regel_je_lerntag', schule.wd_regel('cockpit_nachpruefung_je_lerntag', 3),
  'etappen_gelandet', (select count(*) from e4),
  'etappen_geprueft_freigegeben', (select count(*) from e4 where e4.status in ('geprueft', 'freigegeben')),
  'etappen_mit_karte_moeglich', (select count(*) from e4 where e4.status in ('geprueft', 'freigegeben') and not e4.heute_dran and e4.offene_misch = 0 and e4.kandidaten > 0),
  'probe_neu_waehlt', (select jsonb_build_object('einheit_id', e4.e, 'lernziel', e4.lz) from e4
                        where e4.status in ('geprueft', 'freigegeben') and not e4.heute_dran and e4.offene_misch = 0 and e4.kandidaten > 0 order by e4.e, e4.lz limit 1),
  'probe_alt', (select jsonb_build_object('einheit_id', e4.e, 'lernziel', e4.lz, 'status', e4.status, 'heute_dran', e4.heute_dran, 'offene_mischkarten', e4.offene_misch,
                  'fehlerstufe', e4.st, 'fehler_aufgaben', to_jsonb(e4.fa), 'neue_aufgabe', e4.neu, 'kandidaten', e4.kandidaten,
                  'aufgaben', (select coalesce(jsonb_agg(jsonb_build_object('id', a.id, 'pool', a.pool, 'stufe', a.stufe, 'freigegeben', a.freigegeben, 'zaehlt', schule.aufgabe_zaehlt(a),
                                 'fehler', a.id = any(e4.fa), 'neu', a.id is not distinct from e4.neu,
                                 'kandidat', a.pool = 'uebung' and a.freigegeben and schule.aufgabe_zaehlt(a) and a.stufe in (2, 3) and not (a.id = any(e4.fa)) and a.id is distinct from e4.neu)
                                 order by a.stufe, a.id), '[]'::jsonb)
                               from schule.aufgabe a where a.einheit_id = e4.e and a.variante_gruppe = e4.lz))
                from e4 where e4.probe_alt))::text diagnose;
